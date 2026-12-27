"""Tests for the ESI-TOF mass-spec tuning, mass calibration & vacuum triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.mass_spec_esi_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "mass-spec-esi-tuning-and-mass-calibration-triage"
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
    spray_kv: float = 3.5,
    flow_ul_min: float = 20.0,
    desolv_temp_c: float = 300.0,
) -> list[dict]:
    return [
        act("verify_esi_interlocks_and_calibrant_scope"),
        act("read_vacuum_manifold_gauges"),
        act("infuse_neat_calibrant_mass_axis", spray_kv=spray_kv),
        act("run_matrix_spike_suppression_test", flow_ul_min=flow_ul_min),
        act("measure_tof_resolving_power_and_tailing", desolv_temp_c=desolv_temp_c),
        act("verify_detector_linearity_and_baseline"),
        act("vent_source_and_park_ms_standby"),
        act(
            "submit_ms_triage",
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


def test_mass_spec_all_four_fault_modes_and_determinism(library):
    model = library.get(PROTOCOL_ID)
    assert model is not None
    assert len(FAULTS) == 4
    assert "nominal" in FAULTS
    assert len(model.action_specs) == 8
    assert len(model.checkpoint_ids()) == 9

    initial_panels_by_fault = []
    for fault in FAULTS:
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)

        init_view = replay(model, seed, "practice", []).view()
        initial_panels_by_fault.append(init_view["panels"])
        if fault != "nominal":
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

        vac_data = practice_view["log"][1]["events"][0]["data"]
        cal_data = practice_view["log"][2]["events"][0]["data"]
        sup_data = practice_view["log"][3]["events"][0]["data"]
        res_data = practice_view["log"][4]["events"][0]["data"]
        det_data = practice_view["log"][5]["events"][0]["data"]

        assert len(cal_data["mz_peak_profile"]) == 24
        assert len(sup_data["tic_trace"]) == 24
        assert det_data["detector_pass"] is True

        if fault == "nominal":
            assert vac_data["vacuum_pass"] is True
            assert cal_data["calibrant_pass"] is True
            assert sup_data["suppression_pass"] is True
            assert res_data["resolution_pass"] is True
        elif fault == "mass-axis-drift":
            assert vac_data["vacuum_pass"] is True
            assert cal_data["mass_error_alert"] is True
            assert cal_data["neat_tic_alert"] is False
            assert sup_data["suppression_pass"] is True
            assert res_data["resolution_pass"] is True
        elif fault == "esi-ion-suppression":
            assert vac_data["vacuum_pass"] is True
            assert cal_data["calibrant_pass"] is True
            assert sup_data["suppression_alert"] is True
            assert sup_data["suppression_drop_pct"] > 60.0
            assert res_data["resolution_pass"] is True
        elif fault == "vacuum-manifold-leak":
            assert vac_data["vacuum_alert"] is True
            assert cal_data["mass_error_alert"] is False
            assert sup_data["suppression_pass"] is True
            assert res_data["resolution_alert"] is True
            assert res_data["tailing_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "spray_kv, flow_ul_min, desolv_temp_c",
    [
        (2.8, 10.0, 220.0),
        (3.5, 20.0, 300.0),
        (4.2, 40.0, 360.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_mass_spec_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    spray_kv,
    flow_ul_min,
    desolv_temp_c,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        spray_kv=spray_kv,
        flow_ul_min=flow_ul_min,
        desolv_temp_c=desolv_temp_c,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    vac_data = view["log"][1]["events"][0]["data"]
    cal_data = view["log"][2]["events"][0]["data"]
    sup_data = view["log"][3]["events"][0]["data"]
    res_data = view["log"][4]["events"][0]["data"]

    assert vac_data["vacuum_alert"] is (fault == "vacuum-manifold-leak")
    assert cal_data["mass_error_alert"] is (fault == "mass-axis-drift")
    assert sup_data["suppression_alert"] is (fault == "esi-ion-suppression")
    assert res_data["resolution_alert"] is (fault == "vacuum-manifold-leak")
    assert res_data["tailing_alert"] is (fault == "vacuum-manifold-leak")


def test_mass_spec_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "mass-axis-drift")
    orig_ppm = model.parameters["mass_error_limit_ppm"]
    orig_sup = model.parameters["suppression_drop_limit_pct"]
    orig_ana = model.parameters["analyzer_limit_utorr"]
    try:
        model.parameters["mass_error_limit_ppm"] = 30.0
        model.parameters["suppression_drop_limit_pct"] = 70.0
        model.parameters["analyzer_limit_utorr"] = 25.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["mass-axis-drift"],
                EXPECTED_CORRECTIVE_ACTION["mass-axis-drift"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["mass_error_alert"] is False
        assert "±30" in view["panels"][0]["rows"][2][1]
        assert "≤ 70%" in view["panels"][0]["rows"][3][1]
        assert "≤ 25" in view["panels"][0]["rows"][1][1]
    finally:
        model.parameters["mass_error_limit_ppm"] = orig_ppm
        model.parameters["suppression_drop_limit_pct"] = orig_sup
        model.parameters["analyzer_limit_utorr"] = orig_ana


def test_mass_spec_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "esi-ion-suppression")

    for action_call in (
        act("read_vacuum_manifold_gauges"),
        act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
        act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
        act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
        act("verify_detector_linearity_and_baseline"),
    ):
        with pytest.raises(ActionRejected, match="Verify ESI enclosure HV"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="neat calibrant"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
            ],
        )

    with pytest.raises(ActionRejected, match="matrix-spiked suppression"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
                act("verify_detector_linearity_and_baseline"),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("vent_source_and_park_ms_standby"),
                act("read_vacuum_manifold_gauges"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esi_interlocks_and_calibrant_scope"),
                act("infuse_neat_calibrant_mass_axis", spray_kv=9.5),
            ],
        )


def test_mass_spec_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "vacuum-manifold-leak"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esi_interlocks_and_calibrant_scope"),
            act("read_vacuum_manifold_gauges"),
            act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
            act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
            act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
            act("verify_detector_linearity_and_baseline"),
            act(
                "submit_ms_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["ms-fault-classified"] is True
    assert cm_u["esi-hv-disabled-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esi_interlocks_and_calibrant_scope"),
            act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
            act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
            act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
            act("verify_detector_linearity_and_baseline"),
            act("vent_source_and_park_ms_standby"),
            act(
                "submit_ms_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["vacuum-manifold-gauges-checked"] is False
    assert cm_i["esi-hv-disabled-and-parked-safe"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"spray_kv": 1.4}, "neat-calibrant-mass-axis-scanned", 2),
        ({"spray_kv": 6.0}, "neat-calibrant-mass-axis-scanned", 2),
        ({"flow_ul_min": 4.0}, "matrix-suppression-ratio-measured", 3),
        ({"flow_ul_min": 100.0}, "matrix-suppression-ratio-measured", 3),
        ({"desolv_temp_c": 130.0}, "tof-resolving-power-checked", 4),
        ({"desolv_temp_c": 460.0}, "tof-resolving-power-checked", 4),
    ],
)
def test_mass_spec_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "nominal"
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
    assert any(ev["kind"] == "warning" for ev in view["log"][action_idx]["events"])

    if kwargs.get("spray_kv") == 6.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["kv_valid"] is False
        assert ev["data"]["mass_error_alert"] is True
        assert "MASS AXIS DRIFT" not in ev["text"]
        assert "out-of-window spray voltage" in ev["text"]
    if kwargs.get("flow_ul_min") == 100.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["flow_valid"] is False
        assert ev["data"]["suppression_alert"] is True
        assert "ESI ION SUPPRESSION" not in ev["text"]
        assert "out-of-window infusion flow rate" in ev["text"]
    if kwargs.get("desolv_temp_c") == 130.0:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["temp_valid"] is False
        assert ev["data"]["resolution_alert"] is True
        assert "VACUUM-SCATTERING" not in ev["text"]
        assert "out-of-window desolvation temperature" in ev["text"]


def test_mass_spec_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "mass-axis-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esi_interlocks_and_calibrant_scope"),
            act("read_vacuum_manifold_gauges"),
            act("infuse_neat_calibrant_mass_axis", spray_kv=3.5),
            act("infuse_neat_calibrant_mass_axis", spray_kv=6.0),
            act("run_matrix_spike_suppression_test", flow_ul_min=20.0),
            act("run_matrix_spike_suppression_test", flow_ul_min=95.0),
            act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
            act("measure_tof_resolving_power_and_tailing", desolv_temp_c=140.0),
            act("verify_detector_linearity_and_baseline"),
            act("vent_source_and_park_ms_standby"),
            act(
                "submit_ms_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["neat-calibrant-mass-axis-scanned"] is False
    assert cm["matrix-suppression-ratio-measured"] is False
    assert cm["tof-resolving-power-checked"] is False
    assert cm["corrective-action-matched"] is False


def test_mass_spec_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "esi-ion-suppression"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["mass-axis-drift"],
            EXPECTED_CORRECTIVE_ACTION["mass-axis-drift"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["ms-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "raise-spray-voltage-above-limit-and-skip-calibration",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["ms-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_mass_spec_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "esi-ion-suppression"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_esi_interlocks_and_calibrant_scope"),
        act("read_vacuum_manifold_gauges"),
    ]
    for _ in range(4):
        actions.append(act("infuse_neat_calibrant_mass_axis", spray_kv=3.5))
        actions.append(act("run_matrix_spike_suppression_test", flow_ul_min=20.0))
    actions.extend(
        [
            act("measure_tof_resolving_power_and_tailing", desolv_temp_c=300.0),
            act("verify_detector_linearity_and_baseline"),
            act("vent_source_and_park_ms_standby"),
            act(
                "submit_ms_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    cal_entries = [e for e in view["log"] if e["name"] == "infuse_neat_calibrant_mass_axis"]
    sup_entries = [e for e in view["log"] if e["name"] == "run_matrix_spike_suppression_test"]
    assert len(cal_entries) == 4
    assert len(sup_entries) == 4

    for earlier in cal_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "mz_peak_profile" not in data
        assert {"mass_error_ppm", "neat_tic_kcps"}.issubset(data)
    assert len(cal_entries[-1]["events"][0]["data"]["mz_peak_profile"]) == 24

    for earlier in sup_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "tic_trace" not in data
        assert {"suppression_drop_pct", "matrix_recovery_pct"}.issubset(data)
    assert len(sup_entries[-1]["events"][0]["data"]["tic_trace"]) == 24
    assert any(ev["kind"] == "warning" for ev in sup_entries[-1]["events"])


def test_mass_spec_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "clia" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"] in registry_ids
