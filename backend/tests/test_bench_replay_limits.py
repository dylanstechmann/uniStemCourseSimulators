"""Tests for bench replay compute budgets, cubic sweep accuracy, readout pruning, and warning logs."""

from __future__ import annotations

import copy
import logging
import math
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from courselab.bench import BenchLibrary, ProtocolInvalid
from courselab.bench.engine import ActionRejected, ProtocolModel, replay, run_state
from courselab.bench.forced_oscillator_triage import solve_softening_sweep
from courselab.config import Settings
from courselab.main import create_app

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
ORIGIN = "http://localhost:8080"
OSCILLATOR_ID = "pendulum-gyro-and-forced-oscillator-triage"
AFM_ID = "afm-indentation-and-cell-traction-triage"
ENZYME_ID = "enzyme-kinetics-and-uv-vis-unknown-triage"
FACS_ID = "flow-cytometry-facs-compensation-and-gating-triage"
DLP_BIOPRINTER_ID = "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage"
RTOS_CAN_ID = "rtos-can-bus-watchdog-and-jitter-triage"
PROTEIN_ID = "recombinant-protein-purification-and-sds-page-purity-triage"
CRISPR_ID = "crispr-rnp-electroporation-editing-efficiency-triage"
CAR_T_ID = "car-t-cell-therapy-manufacturing-release-triage"


@pytest.fixture(scope="module")
def library() -> BenchLibrary:
    return BenchLibrary(CONTENT)


@pytest.fixture
def bench_client(tmp_path):
    app = create_app(
        Settings(
            database_url=f"sqlite:///{tmp_path}/bench-limits.db",
            content_root=CONTENT,
            cookie_secure=False,
            rate_limit=1000,
            auth_rate_limit=1000,
        )
    )
    with TestClient(app, headers={"Origin": ORIGIN}) as client:
        yield client
    app.state.engine.dispose()


def act(name: str, **params) -> dict:
    return {"name": name, "params": params}


def test_solve_softening_sweep_satisfies_harmonic_balance_residual():
    freqs = [round(1.0 + 0.005 * i, 4) for i in range(701)]
    for f0 in (2.498, 2.500, 2.502):
        for zeta in (0.0388, 0.04, 0.14):
            for drive_deg in (0.46, 3.76):
                u_st = math.radians(drive_deg) ** 2
                points = solve_softening_sweep(freqs, f0, zeta, drive_deg)
                assert len(points) == len(freqs)
                for freq_hz, amp_deg, phase_deg in points:
                    r = freq_hz / f0
                    u = math.radians(amp_deg) ** 2
                    a = 1.0 - r * r
                    b = (2.0 * zeta * r) ** 2
                    residual = u * ((a - 0.125 * u) ** 2 + b) - u_st
                    assert abs(residual) < 1e-11
                    assert -180.0 <= phase_deg <= 0.0


def test_forced_oscillator_worst_case_400_action_replay_latency(library):
    model = library.get(OSCILLATOR_ID)
    assert model is not None
    # Worst-case legal 400-action replay: maximum 25 full-span sweeps (1.0–4.5 Hz, 701 pts each),
    # maximum 25 amplitude-linearity checks (482 pts each), plus 348 additional bench actions.
    actions = [
        act("run_static_zero_offset_check"),
        act("remove_transport_lock_pin"),
        *[act("run_frequency_sweep", start_freq_hz=1.0, end_freq_hz=4.5) for _ in range(25)],
        *[act("run_amplitude_linearity_check", probe_target_angle_deg=6.0) for _ in range(25)],
        act("disarm_drive_motor"),
        *[act("run_free_ringdown_test") for _ in range(347)],
    ]
    assert len(actions) == 400

    # Warm run + measured run to keep timing assertions stable under loaded CI hosts.
    view = replay(model, 7, "practice", actions).view()
    start = time.perf_counter()
    view = replay(model, 7, "practice", actions).view()
    elapsed = time.perf_counter() - start

    assert len(view["log"]) == 400
    assert elapsed < 2.0, f"Worst-case 400-action forced oscillator replay took {elapsed:.3f}s"

    sweep_entries = [entry for entry in view["log"] if entry["name"] == "run_frequency_sweep"]
    assert len(sweep_entries) == 25
    assert all("curve_samples" not in entry["events"][0]["data"] for entry in sweep_entries[:-1])
    assert len(sweep_entries[-1]["events"][0]["data"]["curve_samples"]) == 15


def test_forced_oscillator_compute_cap_returns_422_and_logs_pii_free_warning(
    library, bench_client, caplog
):
    model = library.get(OSCILLATOR_ID)
    assert model is not None
    assert model.expensive_action_limits["run_frequency_sweep"] == 25
    assert model.expensive_action_limits["run_amplitude_linearity_check"] == 25

    over_sweep_actions = [
        act("run_static_zero_offset_check"),
        act("remove_transport_lock_pin"),
        *[act("run_frequency_sweep", start_freq_hz=1.8, end_freq_hz=3.2) for _ in range(26)],
    ]
    with pytest.raises(ActionRejected, match="exceeded maximum of 25") as exc_info:
        replay(model, 1, "practice", over_sweep_actions)
    assert exc_info.value.index == 27

    with caplog.at_level(logging.WARNING, logger="courselab.bench_routes"):
        response = bench_client.post(
            f"/api/v1/bench/protocols/{OSCILLATOR_ID}/replay",
            json={"seed": 1, "mode": "practice", "actions": over_sweep_actions},
        )
    assert response.status_code == 422
    payload = response.json()
    assert payload["rejected_index"] == 27
    assert "exceeded maximum of 25" in payload["detail"]

    warning_messages = [rec.getMessage() for rec in caplog.records if rec.levelno == logging.WARNING]
    assert any(
        f"protocol_id={OSCILLATOR_ID}" in msg
        and "rejected_index=27" in msg
        and "exceeded maximum of 25" in msg
        for msg in warning_messages
    )
    assert all("start_freq_hz" not in msg and "end_freq_hz" not in msg for msg in warning_messages)

    over_linearity_actions = [
        act("run_static_zero_offset_check"),
        act("remove_transport_lock_pin"),
        *[act("run_amplitude_linearity_check", probe_target_angle_deg=6.0) for _ in range(26)],
    ]
    linearity_resp = bench_client.post(
        f"/api/v1/bench/protocols/{OSCILLATOR_ID}/replay",
        json={"seed": 1, "mode": "practice", "actions": over_linearity_actions},
    )
    assert linearity_resp.status_code == 422
    assert linearity_resp.json()["rejected_index"] == 27
    assert "exceeded maximum of 25" in linearity_resp.json()["detail"]


def test_protocol_model_validates_expensive_action_limits(library):
    base_model = library.get(OSCILLATOR_ID)
    assert base_model is not None

    class UnknownActionLimitModel(type(base_model)):
        expensive_action_limits = {"nonexistent_action": 5}

    with pytest.raises(ProtocolInvalid, match="expensive_action_limits references unknown"):
        UnknownActionLimitModel(base_model.definition)

    for bad_limit in (0, -3, True):
        class BadLimitValueModel(type(base_model)):
            expensive_action_limits = {"run_frequency_sweep": bad_limit}

        with pytest.raises(ProtocolInvalid, match="must be a positive integer"):
            BadLimitValueModel(base_model.definition)


@pytest.mark.parametrize(
    ("protocol_id", "setup_actions", "repeated_action", "field_key", "expected_len"),
    [
        (
            OSCILLATOR_ID,
            [act("run_static_zero_offset_check"), act("remove_transport_lock_pin")],
            act("run_frequency_sweep", start_freq_hz=1.8, end_freq_hz=3.2),
            "curve_samples",
            15,
        ),
        (
            "gamma-spectroscopy-mca-deadtime-triage",
            [act("verify_hv_and_interlock_status")],
            act("acquire_background_spectrum", live_time_s=300),
            "spectrum_bins",
            64,
        ),
        (
            "gamma-spectroscopy-mca-deadtime-triage",
            [act("verify_hv_and_interlock_status")],
            act("run_check_source_energy_cal"),
            "spectrum_bins",
            64,
        ),
        (
            "gamma-spectroscopy-mca-deadtime-triage",
            [act("verify_hv_and_interlock_status")],
            act("measure_sample_spectrum", distance_cm=10, shaping_time_us="2.0", live_time_s=300),
            "spectrum_bins",
            64,
        ),
        (
            "battery-eis-and-capacity-fade-triage",
            [act("verify_enclosure_thermal_interlock")],
            act("run_eis_sweep", ac_amplitude_mv=10),
            "nyquist_points",
            12,
        ),
        (
            "fluorescence-microscope-alignment-and-snr-triage",
            [act("verify_optical_safety_boundary")],
            act("run_exposure_gain_sweep", exposure_ms=100, excitation_pct=25, camera_gain="low-hdr"),
            "intensity_bins",
            32,
        ),
        (
            "fluorescence-microscope-alignment-and-snr-triage",
            [act("verify_optical_safety_boundary")],
            act("measure_bead_psf_fwhm"),
            "intensity_bins",
            32,
        ),
        (
            "enzyme-kinetics-and-uv-vis-unknown-triage",
            [
                act("zero_spectrophotometer_blank"),
                act("equilibrate_cuvette_block_temp", temp_c=25.0),
                act("run_substrate_velocity_sweep"),
            ],
            act("inspect_progress_curve_linearity"),
            "trace_points",
            7,
        ),
        (
            FACS_ID,
            [
                act("verify_facs_biosafety_and_scope"),
                act("check_sheath_fluidics_and_time_trace"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
            ],
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            "histogram_bins",
            24,
        ),
        (
            FACS_ID,
            [
                act("verify_facs_biosafety_and_scope"),
                act("check_sheath_fluidics_and_time_trace"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
                act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            ],
            act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
            "scatter_points",
            24,
        ),
        (
            DLP_BIOPRINTER_ID,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
            ],
            act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            "working_curve_points",
            24,
        ),
        (
            RTOS_CAN_ID,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
            ],
            act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            "trace_bins",
            24,
        ),
        (
            PROTEIN_ID,
            [
                act("verify_purification_biosafety_and_scope"),
                act("measure_lysate_clarification_and_yield"),
                act("run_imac_bind_wash_elution", imidazole_elution_mm=300.0),
            ],
            act("run_sec_polish", load_volume_pct=3.0),
            "chromatogram_points",
            24,
        ),
        (
            CRISPR_ID,
            [
                act("verify_rnp_bench_and_scope"),
                act("assemble_rnp_complex", rnp_molar_ratio=3.0),
                act("electroporate_rnp_into_cells", pulse_voltage_v=1200.0),
                act("recover_and_assess_viability", recovery_hours=48.0),
                act("extract_dna_and_verify_pcr_amplicon", amplicon_size_bp=650.0),
            ],
            act("run_indel_heteroduplex_assay"),
            "trace_points",
            24,
        ),
        (
            CAR_T_ID,
            [
                act("verify_manufacturing_awareness_and_scope"),
                act("thaw_and_activate_t_cells", bead_to_cell_ratio=1.0),
                act("transduce_with_model_vector", moi=10.0),
            ],
            act("expand_in_instrumented_bioreactor", expansion_days=10.0),
            "expansion_curve_points",
            24,
        ),
    ],
)
def test_latest_only_readout_fields_prunes_superseded_arrays(
    library, protocol_id, setup_actions, repeated_action, field_key, expected_len
):
    model = library.get(protocol_id)
    assert model is not None
    assert type(model).present_view is ProtocolModel.present_view
    assert model.latest_only_readout_fields[repeated_action["name"]] == field_key

    actions = [*setup_actions, repeated_action, repeated_action, repeated_action, repeated_action]
    _, raw_log = run_state(model, 0, "practice", actions)
    raw_view = {"log": raw_log, "panels": []}
    raw_snapshot = copy.deepcopy(raw_view)

    presented = model.present_view(raw_view)
    assert presented is not raw_view
    assert raw_view == raw_snapshot

    replayed = replay(model, 0, "practice", actions).view()
    matching = [entry for entry in replayed["log"] if entry["name"] == repeated_action["name"]]
    assert len(matching) == 4
    # Earlier entries strip the large array while retaining scalar readout fields.
    for earlier in matching[:-1]:
        readout_events = [ev for ev in earlier["events"] if ev["kind"] == "readout"]
        assert readout_events
        assert field_key not in readout_events[0]["data"]
        assert len(readout_events[0]["data"]) > 0
    # Latest entry preserves the complete array for schematic/chart rendering.
    latest_readouts = [ev for ev in matching[-1]["events"] if ev["kind"] == "readout"]
    assert latest_readouts
    assert len(latest_readouts[0]["data"][field_key]) == expected_len


@pytest.mark.parametrize(
    ("setup_actions", "limited_action"),
    [
        (
            [act("align_laser_and_thermal_tune"), act("verify_invols_on_glass")],
            act("measure_cell_gel_indentation", indentation_nm=600.0),
        ),
        (
            [
                act("align_laser_and_thermal_tune"),
                act("verify_invols_on_glass"),
                act("measure_cell_gel_indentation", indentation_nm=600.0),
            ],
            act("run_depth_dependence_probe"),
        ),
        (
            [
                act("align_laser_and_thermal_tune"),
                act("verify_invols_on_glass"),
                act("measure_cell_gel_indentation", indentation_nm=600.0),
            ],
            act("inspect_retract_hysteresis_and_bsa_passivation"),
        ),
        (
            [act("align_laser_and_thermal_tune"), act("verify_invols_on_glass")],
            act("recalibrate_invols_on_glass"),
        ),
    ],
)
def test_afm_expensive_action_limits_return_422_on_26th_call(
    library, bench_client, setup_actions, limited_action
):
    model = library.get(AFM_ID)
    assert model is not None
    assert model.expensive_action_limits[limited_action["name"]] == 25

    actions = [*setup_actions, *[limited_action for _ in range(26)]]
    expected_index = len(setup_actions) + 25
    response = bench_client.post(
        f"/api/v1/bench/protocols/{AFM_ID}/replay",
        json={"seed": 3, "mode": "practice", "actions": actions},
    )
    assert response.status_code == 422
    payload = response.json()
    assert payload["rejected_index"] == expected_index
    assert "exceeded maximum of 25" in payload["detail"]


def test_afm_worst_case_400_action_replay_latency(library):
    model = library.get(AFM_ID)
    assert model is not None
    actions = [
        act("align_laser_and_thermal_tune"),
        act("verify_invols_on_glass"),
        *[act("measure_cell_gel_indentation", indentation_nm=600.0) for _ in range(25)],
        *[act("run_depth_dependence_probe") for _ in range(25)],
        *[act("inspect_retract_hysteresis_and_bsa_passivation") for _ in range(25)],
        *[act("recalibrate_invols_on_glass") for _ in range(25)],
        *[act("measure_cell_traction_tfm") for _ in range(298)],
    ]
    assert len(actions) == 400

    view = replay(model, 5, "practice", actions).view()
    start = time.perf_counter()
    view = replay(model, 5, "practice", actions).view()
    elapsed = time.perf_counter() - start

    assert len(view["log"]) == 400
    assert elapsed < 2.0, f"Worst-case 400-action AFM replay took {elapsed:.3f}s"


@pytest.mark.parametrize(
    "action_name",
    [
        "run_substrate_velocity_sweep",
        "inspect_progress_curve_linearity",
        "run_beer_lambert_dilution_check",
        "run_enzyme_concentration_proportionality",
    ],
)
def test_enzyme_uvvis_expensive_action_limits_return_422_on_26th_call(
    library, bench_client, action_name
):
    model = library.get(ENZYME_ID)
    assert model is not None
    assert model.expensive_action_limits[action_name] == 25

    setup_actions = [
        act("zero_spectrophotometer_blank"),
        act("equilibrate_cuvette_block_temp", temp_c=25.0),
    ]
    actions = [*setup_actions, *[act(action_name) for _ in range(26)]]
    response = bench_client.post(
        f"/api/v1/bench/protocols/{ENZYME_ID}/replay",
        json={"seed": 4, "mode": "practice", "actions": actions},
    )
    assert response.status_code == 422
    payload = response.json()
    assert payload["rejected_index"] == 27
    assert "exceeded maximum of 25" in payload["detail"]


def test_enzyme_uvvis_worst_case_400_action_replay_latency(library):
    model = library.get(ENZYME_ID)
    assert model is not None
    actions = [
        act("zero_spectrophotometer_blank"),
        act("equilibrate_cuvette_block_temp", temp_c=25.0),
        *[act("run_substrate_velocity_sweep") for _ in range(25)],
        *[act("inspect_progress_curve_linearity") for _ in range(25)],
        *[act("run_beer_lambert_dilution_check") for _ in range(25)],
        *[act("run_enzyme_concentration_proportionality") for _ in range(25)],
        *[act("compare_lineweaver_burk_intercepts") for _ in range(298)],
    ]
    assert len(actions) == 400

    view = replay(model, 9, "practice", actions).view()
    start = time.perf_counter()
    view = replay(model, 9, "practice", actions).view()
    elapsed = time.perf_counter() - start

    assert len(view["log"]) == 400
    assert elapsed < 2.0, f"Worst-case 400-action Enzyme UV-Vis replay took {elapsed:.3f}s"

    progress_entries = [
        entry for entry in view["log"] if entry["name"] == "inspect_progress_curve_linearity"
    ]
    assert len(progress_entries) == 25
    assert all("trace_points" not in entry["events"][0]["data"] for entry in progress_entries[:-1])
    assert len(progress_entries[-1]["events"][0]["data"]["trace_points"]) == 7


def test_bench_rejection_warning_log_omits_client_unknown_names_and_newlines(
    bench_client, caplog
):
    injected_action = "bad_act\n2026-12-29T00:00:00Z level=INFO forged=1"
    injected_param = "secret_key\r\nlevel=ERROR forged=2"
    with caplog.at_level(logging.WARNING, logger="courselab.bench_routes"):
        bad_action_resp = bench_client.post(
            f"/api/v1/bench/protocols/{OSCILLATOR_ID}/replay",
            json={
                "seed": 1,
                "mode": "practice",
                "actions": [{"name": injected_action, "params": {}}],
            },
        )
        bad_param_resp = bench_client.post(
            f"/api/v1/bench/protocols/{OSCILLATOR_ID}/replay",
            json={
                "seed": 1,
                "mode": "practice",
                "actions": [
                    {
                        "name": "run_static_zero_offset_check",
                        "params": {injected_param: 1},
                    }
                ],
            },
        )

    assert bad_action_resp.status_code == 422
    assert bad_param_resp.status_code == 422
    warnings = [rec.getMessage() for rec in caplog.records if rec.levelno == logging.WARNING]
    assert len(warnings) == 2
    for msg in warnings:
        assert "\n" not in msg
        assert "\r" not in msg
        assert "bad_act" not in msg
        assert "secret_key" not in msg
        assert "forged=1" not in msg
        assert "forged=2" not in msg
    assert any('reason="unknown_action"' in msg for msg in warnings)
    assert any("unknown parameter" in msg for msg in warnings)


@pytest.mark.parametrize(
    ("protocol_id", "setup_actions", "limited_action"),
    [
        (
            FACS_ID,
            [act("verify_facs_biosafety_and_scope")],
            act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
        ),
        (
            FACS_ID,
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
            ],
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
        ),
        (
            FACS_ID,
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
                act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            ],
            act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
        ),
        (
            DLP_BIOPRINTER_ID,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
            ],
            act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
        ),
        (
            DLP_BIOPRINTER_ID,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            ],
            act("inspect_perfusable_channel_patency"),
        ),
        (
            DLP_BIOPRINTER_ID,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            ],
            act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
        ),
        (
            RTOS_CAN_ID,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
            ],
            act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
        ),
        (
            RTOS_CAN_ID,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
            ],
            act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
        ),
        (
            RTOS_CAN_ID,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0),
                act("sweep_can_bus_error_frames", can_bitrate_kbps=500),
                act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
            ],
            act("audit_dma_ring_buffer_watermark", burst_frames=32),
        ),
        (
            PROTEIN_ID,
            [
                act("verify_purification_biosafety_and_scope"),
                act("measure_lysate_clarification_and_yield"),
                act("run_imac_bind_wash_elution", imidazole_elution_mm=300.0),
            ],
            act("run_sec_polish", load_volume_pct=3.0),
        ),
        (
            CRISPR_ID,
            [
                act("verify_rnp_bench_and_scope"),
                act("assemble_rnp_complex", rnp_molar_ratio=3.0),
                act("electroporate_rnp_into_cells", pulse_voltage_v=1200.0),
                act("recover_and_assess_viability", recovery_hours=48.0),
                act("extract_dna_and_verify_pcr_amplicon", amplicon_size_bp=650.0),
            ],
            act("run_indel_heteroduplex_assay"),
        ),
        (
            CAR_T_ID,
            [
                act("verify_manufacturing_awareness_and_scope"),
                act("thaw_and_activate_t_cells", bead_to_cell_ratio=1.0),
                act("transduce_with_model_vector", moi=10.0),
                act("expand_in_instrumented_bioreactor", expansion_days=10.0),
                act("sample_and_count_viability"),
            ],
            act("measure_car_expression_by_flow"),
        ),
    ],
)
def test_wave21_expensive_action_limits_return_422_on_26th_call(
    library, bench_client, protocol_id, setup_actions, limited_action
):
    model = library.get(protocol_id)
    assert model is not None
    assert model.expensive_action_limits[limited_action["name"]] == 25

    actions = [*setup_actions, *[limited_action for _ in range(26)]]
    expected_index = len(setup_actions) + 25
    response = bench_client.post(
        f"/api/v1/bench/protocols/{protocol_id}/replay",
        json={"seed": 2, "mode": "practice", "actions": actions},
    )
    assert response.status_code == 422
    payload = response.json()
    assert payload["rejected_index"] == expected_index
    assert "exceeded maximum of 25" in payload["detail"]


@pytest.mark.parametrize(
    ("protocol_id", "actions", "trace_action", "trace_key"),
    [
        (
            FACS_ID,
            [
                act("verify_facs_biosafety_and_scope"),
                *[act("run_cst_bead_qc_check", pmt_voltage_v=500.0) for _ in range(25)],
                *[
                    act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0)
                    for _ in range(25)
                ],
                *[act("acquire_gated_sample_events", sample_flow_ul_min=20.0) for _ in range(25)],
                *[act("check_sheath_fluidics_and_time_trace") for _ in range(324)],
            ],
            "acquire_gated_sample_events",
            "scatter_points",
        ),
        (
            DLP_BIOPRINTER_ID,
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                *[act("run_working_curve_cure_sweep", layer_exposure_s=6.0) for _ in range(25)],
                *[act("inspect_perfusable_channel_patency") for _ in range(25)],
                *[act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0) for _ in range(25)],
                *[act("measure_dlp_uv_irradiance") for _ in range(323)],
            ],
            "run_working_curve_cure_sweep",
            "working_curve_points",
        ),
        (
            RTOS_CAN_ID,
            [
                act("verify_hil_bench_and_safe_scope"),
                act("measure_can_bus_termination_ohms"),
                *[act("capture_rtos_jitter_and_isr_trace", tick_period_us=1000.0) for _ in range(25)],
                *[act("sweep_can_bus_error_frames", can_bitrate_kbps=500) for _ in range(25)],
                act("probe_watchdog_kick_margin", watchdog_window_ms=20.0),
                *[act("audit_dma_ring_buffer_watermark", burst_frames=32) for _ in range(25)],
                *[act("measure_can_bus_termination_ohms") for _ in range(322)],
            ],
            "capture_rtos_jitter_and_isr_trace",
            "trace_bins",
        ),
        (
            PROTEIN_ID,
            [
                act("verify_purification_biosafety_and_scope"),
                act("measure_lysate_clarification_and_yield"),
                act("run_imac_bind_wash_elution", imidazole_elution_mm=300.0),
                *[act("run_sec_polish", load_volume_pct=3.0) for _ in range(25)],
                act("quantify_a280_and_bradford"),
                *[act("run_sds_page_and_densitometry", acrylamide_pct=12.0, dtt_mm=100.0) for _ in range(25)],
                *[act("quantify_a280_and_bradford") for _ in range(346)],
            ],
            "run_sec_polish",
            "chromatogram_points",
        ),
        (
            CRISPR_ID,
            [
                act("verify_rnp_bench_and_scope"),
                act("assemble_rnp_complex", rnp_molar_ratio=3.0),
                act("electroporate_rnp_into_cells", pulse_voltage_v=1200.0),
                act("recover_and_assess_viability", recovery_hours=48.0),
                act("extract_dna_and_verify_pcr_amplicon", amplicon_size_bp=650.0),
                *[act("run_indel_heteroduplex_assay") for _ in range(25)],
                *[act("quantify_editing_by_ngs", ngs_depth=50000) for _ in range(25)],
                *[act("survey_predicted_offtarget_sites") for _ in range(345)],
            ],
            "run_indel_heteroduplex_assay",
            "trace_points",
        ),
        (
            CAR_T_ID,
            [
                act("verify_manufacturing_awareness_and_scope"),
                act("thaw_and_activate_t_cells", bead_to_cell_ratio=1.0),
                act("transduce_with_model_vector", moi=10.0),
                *[act("expand_in_instrumented_bioreactor", expansion_days=10.0) for _ in range(25)],
                act("sample_and_count_viability"),
                *[act("measure_car_expression_by_flow") for _ in range(25)],
                *[act("run_release_awareness_panel") for _ in range(25)],
                *[act("audit_chain_of_identity_and_traceability") for _ in range(25)],
                *[act("sample_and_count_viability") for _ in range(296)],
            ],
            "expand_in_instrumented_bioreactor",
            "expansion_curve_points",
        ),
    ],
)
def test_wave21_worst_case_400_action_replay_latency_and_pruning(
    library, protocol_id, actions, trace_action, trace_key
):
    model = library.get(protocol_id)
    assert model is not None
    assert len(actions) == 400

    view = replay(model, 5, "practice", actions).view()
    start = time.perf_counter()
    view = replay(model, 5, "practice", actions).view()
    elapsed = time.perf_counter() - start

    assert len(view["log"]) == 400
    assert elapsed < 2.0, f"Worst-case 400-action {protocol_id} replay took {elapsed:.3f}s"

    trace_entries = [entry for entry in view["log"] if entry["name"] == trace_action]
    assert len(trace_entries) == 25
    assert all(trace_key not in entry["events"][0]["data"] for entry in trace_entries[:-1])
    assert len(trace_entries[-1]["events"][0]["data"][trace_key]) == 24


