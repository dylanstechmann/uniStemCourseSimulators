"""Tests for the flow cytometry & FACS compensation, doublet gating & fluidics triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.flow_cytometry_facs_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "flow-cytometry-facs-compensation-and-gating-triage"
RAW_ENOTATION_RE = re.compile(r"\b\d+(?:\.\d+)?[eE][+-]?\d+\b")
LONG_DECIMAL_RE = re.compile(r"\.\d{9,}")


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
    pmt_voltage_v: float = 500.0,
    fitc_to_pe_comp_pct: float = 22.0,
    sample_flow_ul_min: float = 20.0,
) -> list[dict]:
    return [
        act("verify_facs_biosafety_and_scope"),
        act("check_sheath_fluidics_and_time_trace"),
        act("run_cst_bead_qc_check", pmt_voltage_v=pmt_voltage_v),
        act(
            "run_single_stain_compensation_sweep",
            fitc_to_pe_comp_pct=fitc_to_pe_comp_pct,
        ),
        act("acquire_gated_sample_events", sample_flow_ul_min=sample_flow_ul_min),
        act("audit_time_channel_and_gate_yield"),
        act("flush_fluidics_and_park_cytometer_standby"),
        act(
            "submit_facs_triage",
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


def test_facs_all_four_fault_modes_and_determinism(library):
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
            assert LONG_DECIMAL_RE.search(visible_blob) is None

        sheath_data = practice_view["log"][1]["events"][0]["data"]
        bead_data = practice_view["log"][2]["events"][0]["data"]
        comp_data = practice_view["log"][3]["events"][0]["data"]
        acq_data = practice_view["log"][4]["events"][0]["data"]
        audit_data = practice_view["log"][5]["events"][0]["data"]

        assert len(comp_data["histogram_bins"]) == 24
        assert len(acq_data["scatter_points"]) == 24

        if fault == "uncompensated-fitc-pe-spillover":
            assert sheath_data["sheath_pass"] is True
            assert bead_data["bead_qc_pass"] is True
            assert comp_data["spillover_alert"] is True
            assert acq_data["false_dp_alert"] is True
            assert acq_data["doublet_alert"] is False
            assert audit_data["audit_pass"] is True
            acq_panel_row = practice_view["panels"][0]["rows"][4][1]
            assert "FALSE DOUBLE-POSITIVE SPILLOVER" in acq_panel_row
            assert "(PASS)" not in acq_panel_row
        elif fault == "pmt-voltage-detector-saturation":
            assert sheath_data["sheath_pass"] is True
            assert bead_data["pmt_sat_alert"] is True
            assert comp_data["comp_pass"] is True
            assert acq_data["doublet_alert"] is False
            assert audit_data["clipped_audit_alert"] is True
        elif fault == "high-flow-rate-doublet-swarm":
            assert sheath_data["sheath_pass"] is True
            assert bead_data["bead_qc_pass"] is True
            assert comp_data["comp_pass"] is True
            assert acq_data["doublet_alert"] is True
            assert audit_data["audit_pass"] is True
        elif fault == "sheath-fluid-microbubble-drift":
            assert sheath_data["sheath_alert"] is True
            assert bead_data["bead_qc_pass"] is True
            assert comp_data["comp_pass"] is True
            assert acq_data["doublet_alert"] is False
            assert audit_data["time_audit_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "pmt_voltage_v, fitc_to_pe_comp_pct, sample_flow_ul_min",
    [
        (400.0, 15.0, 10.0),
        (500.0, 22.0, 20.0),
        (620.0, 30.0, 35.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_facs_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    pmt_voltage_v,
    fitc_to_pe_comp_pct,
    sample_flow_ul_min,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        pmt_voltage_v=pmt_voltage_v,
        fitc_to_pe_comp_pct=fitc_to_pe_comp_pct,
        sample_flow_ul_min=sample_flow_ul_min,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    sheath_data = view["log"][1]["events"][0]["data"]
    bead_data = view["log"][2]["events"][0]["data"]
    comp_data = view["log"][3]["events"][0]["data"]
    acq_data = view["log"][4]["events"][0]["data"]
    audit_data = view["log"][5]["events"][0]["data"]

    assert sheath_data["sheath_alert"] is (fault == "sheath-fluid-microbubble-drift")
    assert bead_data["pmt_sat_alert"] is (fault == "pmt-voltage-detector-saturation")
    assert comp_data["spillover_alert"] is (fault == "uncompensated-fitc-pe-spillover")
    assert acq_data["doublet_alert"] is (fault == "high-flow-rate-doublet-swarm")
    assert audit_data["time_audit_alert"] is (fault == "sheath-fluid-microbubble-drift")
    assert audit_data["clipped_audit_alert"] is (fault == "pmt-voltage-detector-saturation")


def test_facs_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "uncompensated-fitc-pe-spillover")
    orig_mfi = model.parameters["comp_median_limit_mfi"]
    orig_res = model.parameters["spillover_residual_limit_pct"]
    orig_sheath = model.parameters["sheath_cv_limit_pct"]
    try:
        model.parameters["comp_median_limit_mfi"] = 5000.0
        model.parameters["spillover_residual_limit_pct"] = 50.0
        model.parameters["sheath_cv_limit_pct"] = 9.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["uncompensated-fitc-pe-spillover"],
                EXPECTED_CORRECTIVE_ACTION["uncompensated-fitc-pe-spillover"],
            ),
        ).view()
        assert view["log"][3]["events"][0]["data"]["spillover_alert"] is False
        assert "≤ 5000" in view["panels"][0]["rows"][3][1]
        assert "≤ 9.0%" in view["panels"][0]["rows"][1][1]
    finally:
        model.parameters["comp_median_limit_mfi"] = orig_mfi
        model.parameters["spillover_residual_limit_pct"] = orig_res
        model.parameters["sheath_cv_limit_pct"] = orig_sheath


def test_facs_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "pmt-voltage-detector-saturation")

    for action_call in (
        act("check_sheath_fluidics_and_time_trace"),
        act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
        act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
        act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
        act("audit_time_channel_and_gate_yield"),
    ):
        with pytest.raises(ActionRejected, match="Verify FACS aerosol containment"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="8-peak CS&T bead"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            ],
        )

    with pytest.raises(ActionRejected, match="compensation sweep"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
                act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_facs_biosafety_and_scope"),
                act("flush_fluidics_and_park_cytometer_standby"),
                act("check_sheath_fluidics_and_time_trace"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_facs_biosafety_and_scope"),
                act("run_cst_bead_qc_check", pmt_voltage_v=1200.0),
            ],
        )


def test_facs_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "sheath-fluid-microbubble-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_facs_biosafety_and_scope"),
            act("check_sheath_fluidics_and_time_trace"),
            act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
            act("audit_time_channel_and_gate_yield"),
            act(
                "submit_facs_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["facs-fault-classified"] is True
    assert cm_u["cytometer-flushed-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_facs_biosafety_and_scope"),
            act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0),
            act("acquire_gated_sample_events", sample_flow_ul_min=20.0),
            act("audit_time_channel_and_gate_yield"),
            act("flush_fluidics_and_park_cytometer_standby"),
            act(
                "submit_facs_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["sheath-fluidics-stability-checked"] is False
    assert cm_i["cytometer-flushed-and-parked-safe"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"pmt_voltage_v": 280.0}, "cst-bead-pmt-qc-verified", 2),
        ({"pmt_voltage_v": 780.0}, "cst-bead-pmt-qc-verified", 2),
        ({"fitc_to_pe_comp_pct": 4.0}, "fitc-pe-compensation-swept", 3),
        ({"fitc_to_pe_comp_pct": 52.0}, "fitc-pe-compensation-swept", 3),
        ({"sample_flow_ul_min": 5.0}, "singlet-gating-sample-acquired", 4),
        ({"sample_flow_ul_min": 95.0}, "singlet-gating-sample-acquired", 4),
    ],
)
def test_facs_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "sheath-fluid-microbubble-drift"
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

    if kwargs.get("pmt_voltage_v") == 780.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["voltage_valid"] is False
        assert ev["data"]["pmt_sat_alert"] is True
        assert "PMT DETECTOR SATURATION" not in ev["text"]
        assert "out-of-window PMT voltage" in ev["text"]
    if kwargs.get("fitc_to_pe_comp_pct") == 4.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["comp_valid"] is False
        assert ev["data"]["spillover_alert"] is True
        assert "UNCOMPENSATED FITC→PE SPILLOVER" not in ev["text"]
        assert "out-of-window compensation probe" in ev["text"]
    if kwargs.get("sample_flow_ul_min") == 95.0:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["flow_valid"] is False
        assert ev["data"]["doublet_alert"] is True
        assert "HIGH-FLOW DOUBLET SWARM" not in ev["text"]
        assert "out-of-window sample flow rate" in ev["text"]


@pytest.mark.parametrize("sample_flow_ul_min", [5.0, 95.0])
def test_facs_spillover_out_of_window_flow_omits_false_dp_label_from_panel(
    library, sample_flow_ul_min
):
    model = library.get(PROTOCOL_ID)
    fault = "uncompensated-fitc-pe-spillover"
    seed = seed_where(model, lambda h: h["fault"] == fault)
    view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
            sample_flow_ul_min=sample_flow_ul_min,
        ),
    ).view()
    acq_data = view["log"][4]["events"][0]["data"]
    assert acq_data["flow_valid"] is False
    assert acq_data["false_dp_alert"] is True
    acq_panel_row = view["panels"][0]["rows"][4][1]
    assert "FALSE DOUBLE-POSITIVE SPILLOVER" not in acq_panel_row
    assert "FLOW SHIFT (OUT-OF-WINDOW)" in acq_panel_row


def test_facs_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "high-flow-rate-doublet-swarm"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["pmt-voltage-detector-saturation"],
            EXPECTED_CORRECTIVE_ACTION["pmt-voltage-detector-saturation"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["facs-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "bypass-compensation-and-widen-gates-to-recover-missing-events",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["facs-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_facs_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "uncompensated-fitc-pe-spillover"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_facs_biosafety_and_scope"),
        act("check_sheath_fluidics_and_time_trace"),
        act("run_cst_bead_qc_check", pmt_voltage_v=500.0),
    ]
    for _ in range(4):
        actions.append(
            act("run_single_stain_compensation_sweep", fitc_to_pe_comp_pct=22.0)
        )
        actions.append(act("acquire_gated_sample_events", sample_flow_ul_min=20.0))
    actions.extend(
        [
            act("audit_time_channel_and_gate_yield"),
            act("flush_fluidics_and_park_cytometer_standby"),
            act(
                "submit_facs_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    comp_entries = [e for e in view["log"] if e["name"] == "run_single_stain_compensation_sweep"]
    acq_entries = [e for e in view["log"] if e["name"] == "acquire_gated_sample_events"]
    assert len(comp_entries) == 4
    assert len(acq_entries) == 4

    for earlier in comp_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "histogram_bins" not in data
        assert {"compensated_pe_median_mfi", "spillover_residual_pct"}.issubset(data)
    assert len(comp_entries[-1]["events"][0]["data"]["histogram_bins"]) == 24
    assert any(ev["kind"] == "warning" for ev in comp_entries[-1]["events"])

    for earlier in acq_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "scatter_points" not in data
        assert {"singlet_purity_pct", "target_gate_count"}.issubset(data)
    assert len(acq_entries[-1]["events"][0]["data"]["scatter_points"]) == 24


def test_facs_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert LONG_DECIMAL_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "not clinical" in manifest_text.lower()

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
