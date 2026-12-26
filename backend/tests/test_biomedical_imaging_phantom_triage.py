"""Tests for the biomedical imaging CT HU, MRI B0/RF SNR & ultrasound phantom QA triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.biomedical_imaging_phantom_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.bench.engine import ActionRejected, replay

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "biomedical-imaging-phantom-ct-mri-snr-triage"
RAW_ENOTATION_RE = re.compile(r"\b\d+(?:\.\d+)?[eE][+-]?\d+\b")


@pytest.fixture(scope="module")
def library():
    return BenchLibrary(CONTENT)


def act(name: str, **params) -> dict:
    return {"name": name, "params": params}


def hidden(model, seed: int) -> dict:
    rng = random.Random(f"{model.protocol_id}:{model.definition['version']}:{seed}")
    return model.start(rng)["hidden"]


def seed_where(model, predicate, limit: int = 500) -> int:
    for seed in range(limit):
        if predicate(hidden(model, seed)):
            return seed
    raise AssertionError("No matching seed found within search limit")


def checkpoint_map(view: dict) -> dict[str, bool | None]:
    return {row["id"]: row["met"] for row in view["debrief"]["checkpoints"]}


def full_diagnostic_actions(
    finding: str,
    corrective_action: str,
    *,
    tube_kv: float = 100.0,
    echo_ms: float = 20.0,
    flip_deg: float = 60.0,
    gain_db: float = 35.0,
) -> list[dict]:
    return [
        act("verify_phantom_scope_and_interlocks"),
        act("inspect_phantom_alignment_and_temp"),
        act("acquire_ct_hu_linearity_scan", tube_kv=tube_kv),
        act("measure_mri_b0_shim_homogeneity", echo_ms=echo_ms),
        act("measure_mri_rf_coil_snr", flip_deg=flip_deg),
        act("acquire_ultrasound_coupling_scan", gain_db=gain_db),
        act("park_imaging_bench_standby"),
        act(
            "submit_imaging_triage",
            finding=finding,
            corrective_action=corrective_action,
        ),
    ]


@pytest.fixture(scope="module")
def fault_seeds(library) -> dict[str, list[int]]:
    model = library.get(PROTOCOL_ID)
    assert model is not None
    collected: dict[str, list[int]] = {fault: [] for fault in FAULTS}
    seed = 0
    while any(len(seeds) < 20 for seeds in collected.values()):
        fault = hidden(model, seed)["fault"]
        if len(collected[fault]) < 20:
            collected[fault].append(seed)
        seed += 1
        assert seed < 2000, "Could not collect 20 seeds per fault"
    return collected


def test_imaging_triage_all_four_fault_modes_and_determinism(library):
    model = library.get(PROTOCOL_ID)
    assert model is not None
    assert len(FAULTS) == 4
    assert len(model.action_specs) == 8
    assert len(model.checkpoint_ids()) == 9

    initial_panels_by_fault = []
    for fault in FAULTS:
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)

        init_view = replay(model, seed, "practice", []).view()
        initial_panels_by_fault.append(init_view["panels"])
        assert fault not in json.dumps(init_view["panels"])
        assert fault not in json.dumps(init_view["log"])

        actions = full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
        )
        practice_view = replay(model, seed, "practice", actions).view()
        guided_view = replay(model, seed, "guided", actions).view()

        assert practice_view == replay(model, seed, "practice", actions).view()
        assert guided_view == replay(model, seed, "guided", actions).view()
        assert practice_view["guidance"] is None
        assert guided_view["guidance"] and len(guided_view["guidance"]) == 8

        for view in (practice_view, guided_view):
            assert view["finished"] is True
            assert view["debrief"]["all_critical_met"] is True
            assert all(v is True for v in checkpoint_map(view).values())
            assert any(fault in line for line in view["debrief"]["revealed"])

            visible_blob = json.dumps(
                {
                    "panels": view["panels"],
                    "events": [e["text"] for entry in view["log"] for e in entry["events"]],
                    "debrief": view["debrief"],
                },
                ensure_ascii=False,
            )
            assert RAW_ENOTATION_RE.search(visible_blob) is None

        align_data = practice_view["log"][1]["events"][0]["data"]
        ct_data = practice_view["log"][2]["events"][0]["data"]
        b0_data = practice_view["log"][3]["events"][0]["data"]
        rf_data = practice_view["log"][4]["events"][0]["data"]
        us_data = practice_view["log"][5]["events"][0]["data"]

        assert align_data["alignment_pass"] is True
        assert len(b0_data["b0_spectrum"]) == 24
        assert len(us_data["echo_profile"]) == 24

        if fault == "ct-water-hu-calibration-drift":
            assert ct_data["water_hu_alert"] is True
            assert ct_data["air_hu_alert"] is True
            assert b0_data["b0_pass"] is True
            assert rf_data["rf_pass"] is True
            assert us_data["us_pass"] is True
        elif fault == "mri-b0-shim-inhomogeneity":
            assert b0_data["fwhm_alert"] is True
            assert b0_data["distortion_alert"] is True
            assert ct_data["ct_pass"] is True
            assert rf_data["rf_pass"] is True
            assert us_data["us_pass"] is True
        elif fault == "mri-rf-coil-snr-degradation":
            assert rf_data["snr_alert"] is True
            assert rf_data["uniformity_alert"] is True
            assert ct_data["ct_pass"] is True
            assert b0_data["b0_pass"] is True
            assert us_data["us_pass"] is True
        elif fault == "ultrasound-acoustic-coupling-airgap":
            assert us_data["reflection_alert"] is True
            assert us_data["snr_alert"] is True
            assert us_data["penetration_alert"] is True
            assert ct_data["ct_pass"] is True
            assert b0_data["b0_pass"] is True
            assert rf_data["rf_pass"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "tube_kv, echo_ms, flip_deg, gain_db",
    [
        (80.0, 10.0, 15.0, 20.0),
        (100.0, 20.0, 60.0, 35.0),
        (120.0, 40.0, 90.0, 50.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_imaging_triage_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    tube_kv,
    echo_ms,
    flip_deg,
    gain_db,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        tube_kv=tube_kv,
        echo_ms=echo_ms,
        flip_deg=flip_deg,
        gain_db=gain_db,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    ct_data = view["log"][2]["events"][0]["data"]
    b0_data = view["log"][3]["events"][0]["data"]
    rf_data = view["log"][4]["events"][0]["data"]
    us_data = view["log"][5]["events"][0]["data"]

    assert ct_data["water_hu_alert"] is (fault == "ct-water-hu-calibration-drift")
    assert b0_data["fwhm_alert"] is (fault == "mri-b0-shim-inhomogeneity")
    assert rf_data["snr_alert"] is (fault == "mri-rf-coil-snr-degradation")
    assert us_data["reflection_alert"] is (fault == "ultrasound-acoustic-coupling-airgap")


def test_imaging_triage_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "ct-water-hu-calibration-drift")
    orig_hu_lim = model.parameters["ct_water_hu_limit"]
    orig_fwhm_lim = model.parameters["mri_fwhm_limit_hz"]
    orig_snr_min = model.parameters["mri_snr_min"]
    try:
        model.parameters["ct_water_hu_limit"] = 40.0
        model.parameters["mri_fwhm_limit_hz"] = 35.0
        model.parameters["mri_snr_min"] = 45.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["ct-water-hu-calibration-drift"],
                EXPECTED_CORRECTIVE_ACTION["ct-water-hu-calibration-drift"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["water_hu_alert"] is False
        assert "±40 HU" in view["panels"][0]["rows"][2][1]
        assert "≤ 35 Hz" in view["panels"][0]["rows"][3][1]
        assert "≥ 45" in view["panels"][0]["rows"][4][1]
    finally:
        model.parameters["ct_water_hu_limit"] = orig_hu_lim
        model.parameters["mri_fwhm_limit_hz"] = orig_fwhm_lim
        model.parameters["mri_snr_min"] = orig_snr_min


def test_imaging_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "mri-b0-shim-inhomogeneity")

    for action_call in (
        act("inspect_phantom_alignment_and_temp"),
        act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
        act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
        act("measure_mri_rf_coil_snr", flip_deg=60.0),
        act("acquire_ultrasound_coupling_scan", gain_db=35.0),
    ):
        with pytest.raises(ActionRejected, match="Verify phantom-only non-clinical scope"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="MRI B0 field homogeneity"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_phantom_scope_and_interlocks"),
                act("measure_mri_rf_coil_snr", flip_deg=60.0),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_phantom_scope_and_interlocks"),
                act("park_imaging_bench_standby"),
                act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_phantom_scope_and_interlocks"),
                act("acquire_ct_hu_linearity_scan", tube_kv=220.0),
            ],
        )


def test_imaging_triage_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "ultrasound-acoustic-coupling-airgap"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_phantom_scope_and_interlocks"),
            act("inspect_phantom_alignment_and_temp"),
            act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
            act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
            act("measure_mri_rf_coil_snr", flip_deg=60.0),
            act("acquire_ultrasound_coupling_scan", gain_db=35.0),
            act(
                "submit_imaging_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked_view)
    assert cm_unparked["imaging-fault-classified"] is True
    assert cm_unparked["imaging-bench-parked-safe"] is False
    assert cm_unparked["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_phantom_scope_and_interlocks"),
            act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
            act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
            act("measure_mri_rf_coil_snr", flip_deg=60.0),
            act("acquire_ultrasound_coupling_scan", gain_db=35.0),
            act("park_imaging_bench_standby"),
            act(
                "submit_imaging_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_inc = checkpoint_map(incomplete_view)
    assert cm_inc["phantom-alignment-and-temp-checked"] is False
    assert cm_inc["imaging-fault-classified"] is True
    assert cm_inc["imaging-bench-parked-safe"] is True
    assert cm_inc["corrective-action-matched"] is False
    assert incomplete_view["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"tube_kv": 55.0}, "ct-water-air-hu-scanned", 2),
        ({"tube_kv": 145.0}, "ct-water-air-hu-scanned", 2),
        ({"echo_ms": 4.0}, "mri-b0-shim-measured", 3),
        ({"echo_ms": 70.0}, "mri-b0-shim-measured", 3),
        ({"flip_deg": 5.0}, "mri-rf-coil-snr-measured", 4),
        ({"flip_deg": 130.0}, "mri-rf-coil-snr-measured", 4),
        ({"gain_db": 8.0}, "ultrasound-coupling-scanned", 5),
        ({"gain_db": 70.0}, "ultrasound-coupling-scanned", 5),
    ],
)
def test_imaging_triage_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "ultrasound-acoustic-coupling-airgap" if "gain_db" not in kwargs else "ct-water-hu-calibration-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)
    view = replay(
        model,
        seed,
        "guided",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
            **kwargs,
        ),
    ).view()
    cm = checkpoint_map(view)
    assert cm[failed_checkpoint] is False
    assert cm["corrective-action-matched"] is False
    assert view["debrief"]["all_critical_met"] is False
    assert any(
        ev["kind"] == "warning" for ev in view["log"][action_idx]["events"]
    )
    if kwargs.get("tube_kv") == 55.0:
        ct_ev = view["log"][2]["events"][0]
        assert ct_ev["data"]["water_hu_alert"] is True
        assert ct_ev["data"]["kv_valid"] is False
        assert "CT HU CALIBRATION DRIFT" not in ct_ev["text"]
        assert "out-of-window tube kV" in ct_ev["text"]
    if kwargs.get("echo_ms") == 70.0:
        b0_ev = view["log"][3]["events"][0]
        assert b0_ev["data"]["fwhm_alert"] is True
        assert b0_ev["data"]["te_valid"] is False
        assert "MRI B0 SHIM INHOMOGENEITY" not in b0_ev["text"]
        assert "out-of-window echo time TE" in b0_ev["text"]
    if kwargs.get("flip_deg") == 5.0:
        rf_ev = view["log"][4]["events"][0]
        assert rf_ev["data"]["snr_alert"] is True
        assert rf_ev["data"]["flip_valid"] is False
        assert "RF COIL SNR DEGRADATION" not in rf_ev["text"]
        assert "out-of-window flip angle" in rf_ev["text"]
    if kwargs.get("gain_db") == 8.0:
        us_ev = view["log"][5]["events"][0]
        assert us_ev["data"]["snr_alert"] is True
        assert us_ev["data"]["reflection_alert"] is False
        assert us_ev["data"]["gain_valid"] is False
        assert "ACOUSTIC COUPLING AIR GAP" not in us_ev["text"]
        assert "out-of-window receiver gain" in us_ev["text"]


def test_imaging_triage_latest_run_overwrites_valid_scans(library):
    model = library.get(PROTOCOL_ID)
    fault = "mri-rf-coil-snr-degradation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    overwrite_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_phantom_scope_and_interlocks"),
            act("inspect_phantom_alignment_and_temp"),
            act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
            act("acquire_ct_hu_linearity_scan", tube_kv=145.0),
            act("measure_mri_b0_shim_homogeneity", echo_ms=20.0),
            act("measure_mri_b0_shim_homogeneity", echo_ms=70.0),
            act("measure_mri_rf_coil_snr", flip_deg=60.0),
            act("measure_mri_rf_coil_snr", flip_deg=130.0),
            act("acquire_ultrasound_coupling_scan", gain_db=35.0),
            act("acquire_ultrasound_coupling_scan", gain_db=70.0),
            act("park_imaging_bench_standby"),
            act(
                "submit_imaging_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(overwrite_view)
    assert cm["ct-water-air-hu-scanned"] is False
    assert cm["mri-b0-shim-measured"] is False
    assert cm["mri-rf-coil-snr-measured"] is False
    assert cm["ultrasound-coupling-scanned"] is False
    assert cm["corrective-action-matched"] is False


def test_imaging_triage_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "mri-b0-shim-inhomogeneity"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_fault = "mri-rf-coil-snr-degradation"
    wrong_finding_view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[wrong_fault],
            EXPECTED_CORRECTIVE_ACTION[wrong_fault],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding_view)
    assert cm_wf["imaging-bench-parked-safe"] is True
    assert cm_wf["imaging-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding_view["debrief"]["all_critical_met"] is False

    wrong_action_view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "release-imaging-bench-without-remediation",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action_view)
    assert cm_wa["imaging-bench-parked-safe"] is True
    assert cm_wa["imaging-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action_view["debrief"]["all_critical_met"] is False


def test_imaging_triage_present_view_bounds_repeated_spectrum_payloads(library):
    model = library.get(PROTOCOL_ID)
    fault = "mri-b0-shim-inhomogeneity"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_phantom_scope_and_interlocks"),
        act("inspect_phantom_alignment_and_temp"),
        act("acquire_ct_hu_linearity_scan", tube_kv=100.0),
    ]
    for _ in range(5):
        actions.append(act("measure_mri_b0_shim_homogeneity", echo_ms=20.0))
        actions.append(act("acquire_ultrasound_coupling_scan", gain_db=35.0))
    actions.extend(
        [
            act("measure_mri_rf_coil_snr", flip_deg=60.0),
            act("park_imaging_bench_standby"),
            act(
                "submit_imaging_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "practice", actions).view()
    b0_entries = [e for e in view["log"] if e["name"] == "measure_mri_b0_shim_homogeneity"]
    us_entries = [e for e in view["log"] if e["name"] == "acquire_ultrasound_coupling_scan"]
    assert len(b0_entries) == 5
    assert len(us_entries) == 5

    for earlier in b0_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "b0_spectrum" not in data
        assert {"fwhm_hz", "distortion_mm", "fwhm_alert", "b0_pass"}.issubset(data)
    assert len(b0_entries[-1]["events"][0]["data"]["b0_spectrum"]) == 24

    for earlier in us_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "echo_profile" not in data
        assert {"echo_snr_db", "penetration_cm", "interface_reflection_pct", "us_pass"}.issubset(data)
    assert len(us_entries[-1]["events"][0]["data"]["echo_profile"]) == 24

    b0_cp = next(
        row for row in view["debrief"]["checkpoints"]
        if row["id"] == "mri-b0-shim-measured"
    )
    assert ", limit ≤ 25 Hz" in b0_cp["detail"]


def test_imaging_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-clinical" in manifest_text.lower()
    assert "fda 510(k)" in manifest_text.lower()
    assert "acr" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("bimp-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"].startswith("bimp-")
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"].startswith("bimp-")
            assert cp["source"]["source_id"] in registry_ids
