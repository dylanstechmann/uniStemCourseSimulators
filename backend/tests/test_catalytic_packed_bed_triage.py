"""Tests for the catalytic packed-bed RTD, pore-diffusion & selectivity triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.catalytic_packed_bed_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.bench.engine import ActionRejected, replay

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "catalytic-packed-bed-rtd-and-selectivity-triage"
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
    flow_ml_min: float = 80.0,
    bed_temp_c: float = 75.0,
    pellet_mm: float = 3.0,
) -> list[dict]:
    return [
        act("verify_containment_and_inert_scope"),
        act("check_baseline_pressure_drop"),
        act("inject_inert_dye_rtd_pulse", flow_ml_min=flow_ml_min),
        act("run_surrogate_conversion_selectivity_test", bed_temp_c=bed_temp_c),
        act("run_pellet_size_effectiveness_probe", pellet_mm=pellet_mm),
        act("measure_bet_dispersion_assay"),
        act("flush_inert_and_park_reactor_safe"),
        act(
            "submit_packed_bed_triage",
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


def test_packed_bed_all_four_fault_modes_and_determinism(library):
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

        dp_data = practice_view["log"][1]["events"][0]["data"]
        rtd_data = practice_view["log"][2]["events"][0]["data"]
        conv_data = practice_view["log"][3]["events"][0]["data"]
        pellet_data = practice_view["log"][4]["events"][0]["data"]
        bet_data = practice_view["log"][5]["events"][0]["data"]

        assert len(rtd_data["rtd_curve"]) == 24
        assert len(conv_data["axial_profile"]) == 24

        if fault == "nominal":
            assert dp_data["dp_pass"] is True
            assert rtd_data["rtd_pass"] is True
            assert conv_data["conv_pass"] is True
            assert pellet_data["pellet_pass"] is True
            assert bet_data["bet_pass"] is True
        elif fault == "channeling-bypass":
            assert dp_data["low_dp_alert"] is True
            assert rtd_data["bypass_alert"] is True
            assert rtd_data["peclet_alert"] is True
            assert conv_data["conversion_alert"] is True
            assert conv_data["selectivity_alert"] is False
            assert pellet_data["pellet_pass"] is True
            assert bet_data["bet_pass"] is True
        elif fault == "pore-diffusion-limitation":
            assert dp_data["dp_pass"] is True
            assert rtd_data["rtd_pass"] is True
            assert conv_data["conversion_alert"] is True
            assert conv_data["selectivity_alert"] is True
            assert pellet_data["effectiveness_alert"] is True
            assert pellet_data["weisz_prater_alert"] is True
            assert bet_data["bet_pass"] is True
        elif fault == "catalyst-sintering-deactivation":
            assert dp_data["dp_pass"] is True
            assert rtd_data["rtd_pass"] is True
            assert conv_data["conversion_alert"] is True
            assert conv_data["selectivity_alert"] is False
            assert pellet_data["pellet_pass"] is True
            assert bet_data["bet_alert"] is True
            assert bet_data["dispersion_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "flow_ml_min, bed_temp_c, pellet_mm",
    [
        (40.0, 55.0, 1.5),
        (80.0, 75.0, 3.0),
        (120.0, 95.0, 4.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_packed_bed_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    flow_ml_min,
    bed_temp_c,
    pellet_mm,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        flow_ml_min=flow_ml_min,
        bed_temp_c=bed_temp_c,
        pellet_mm=pellet_mm,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    dp_data = view["log"][1]["events"][0]["data"]
    rtd_data = view["log"][2]["events"][0]["data"]
    conv_data = view["log"][3]["events"][0]["data"]
    pellet_data = view["log"][4]["events"][0]["data"]
    bet_data = view["log"][5]["events"][0]["data"]

    assert dp_data["low_dp_alert"] is (fault == "channeling-bypass")
    assert rtd_data["bypass_alert"] is (fault == "channeling-bypass")
    assert conv_data["selectivity_alert"] is (fault == "pore-diffusion-limitation")
    assert pellet_data["effectiveness_alert"] is (fault == "pore-diffusion-limitation")
    assert pellet_data["weisz_prater_alert"] is (fault == "pore-diffusion-limitation")
    assert bet_data["bet_alert"] is (fault == "catalyst-sintering-deactivation")
    assert bet_data["dispersion_alert"] is (fault == "catalyst-sintering-deactivation")


def test_packed_bed_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "channeling-bypass")
    orig_byp = model.parameters["bypass_fraction_limit_pct"]
    orig_eta = model.parameters["effectiveness_min"]
    orig_bet = model.parameters["bet_min_m2_g"]
    try:
        model.parameters["bypass_fraction_limit_pct"] = 50.0
        model.parameters["effectiveness_min"] = 0.70
        model.parameters["bet_min_m2_g"] = 120.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["channeling-bypass"],
                EXPECTED_CORRECTIVE_ACTION["channeling-bypass"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["bypass_alert"] is False
        assert "≤ 50%" in view["panels"][0]["rows"][2][1]
        assert "≥ 0.70" in view["panels"][0]["rows"][4][1]
        assert "≥ 120" in view["panels"][0]["rows"][5][1]
    finally:
        model.parameters["bypass_fraction_limit_pct"] = orig_byp
        model.parameters["effectiveness_min"] = orig_eta
        model.parameters["bet_min_m2_g"] = orig_bet


def test_packed_bed_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "pore-diffusion-limitation")

    for action_call in (
        act("check_baseline_pressure_drop"),
        act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
        act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
        act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
        act("measure_bet_dispersion_assay"),
    ):
        with pytest.raises(ActionRejected, match="Verify inert aqueous tracer"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="dye RTD pulse"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_containment_and_inert_scope"),
                act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
            ],
        )

    with pytest.raises(ActionRejected, match="surrogate conversion"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_containment_and_inert_scope"),
                act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
                act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
            ],
        )

    with pytest.raises(ActionRejected, match="pellet-size effectiveness"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_containment_and_inert_scope"),
                act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
                act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
                act("measure_bet_dispersion_assay"),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_containment_and_inert_scope"),
                act("flush_inert_and_park_reactor_safe"),
                act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_containment_and_inert_scope"),
                act("inject_inert_dye_rtd_pulse", flow_ml_min=500.0),
            ],
        )


def test_packed_bed_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "catalyst-sintering-deactivation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_containment_and_inert_scope"),
            act("check_baseline_pressure_drop"),
            act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
            act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
            act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
            act("measure_bet_dispersion_assay"),
            act(
                "submit_packed_bed_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked_view)
    assert cm_u["packed-bed-fault-classified"] is True
    assert cm_u["reactor-flushed-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_containment_and_inert_scope"),
            act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
            act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
            act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
            act("measure_bet_dispersion_assay"),
            act("flush_inert_and_park_reactor_safe"),
            act(
                "submit_packed_bed_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete_view)
    assert cm_i["baseline-pressure-drop-checked"] is False
    assert cm_i["corrective-action-matched"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"flow_ml_min": 15.0}, "rtd-dye-pulse-captured", 2),
        ({"flow_ml_min": 220.0}, "rtd-dye-pulse-captured", 2),
        ({"bed_temp_c": 25.0}, "conversion-selectivity-measured", 3),
        ({"bed_temp_c": 145.0}, "conversion-selectivity-measured", 3),
        ({"pellet_mm": 0.6}, "pellet-effectiveness-probed", 4),
        ({"pellet_mm": 7.5}, "pellet-effectiveness-probed", 4),
    ],
)
def test_packed_bed_isolated_unsafe_parameter_violations(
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

    if kwargs.get("flow_ml_min") == 220.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["flow_valid"] is False
        assert "CHANNELING BYPASS" not in ev["text"]
        assert "out-of-window tracer flow rate" in ev["text"]
    if kwargs.get("bed_temp_c") == 145.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["temp_valid"] is False
        assert ev["data"]["selectivity_alert"] is True
        assert "out-of-window bed temperature" in ev["text"]
    if kwargs.get("pellet_mm") == 7.5:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["pellet_valid"] is False
        assert ev["data"]["effectiveness_alert"] is True
        assert "PORE DIFFUSION LIMITATION" not in ev["text"]
        assert "out-of-window pellet diameter" in ev["text"]


def test_packed_bed_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "channeling-bypass"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_containment_and_inert_scope"),
            act("check_baseline_pressure_drop"),
            act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0),
            act("inject_inert_dye_rtd_pulse", flow_ml_min=230.0),
            act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0),
            act("run_surrogate_conversion_selectivity_test", bed_temp_c=30.0),
            act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
            act("run_pellet_size_effectiveness_probe", pellet_mm=7.5),
            act("measure_bet_dispersion_assay"),
            act("flush_inert_and_park_reactor_safe"),
            act(
                "submit_packed_bed_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["rtd-dye-pulse-captured"] is False
    assert cm["conversion-selectivity-measured"] is False
    assert cm["pellet-effectiveness-probed"] is False
    assert cm["corrective-action-matched"] is False


def test_packed_bed_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "pore-diffusion-limitation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["catalyst-sintering-deactivation"],
            EXPECTED_CORRECTIVE_ACTION["catalyst-sintering-deactivation"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["packed-bed-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "raise-reactor-temperature-without-remediation",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["packed-bed-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_packed_bed_present_view_bounds_repeated_arrays(library):
    model = library.get(PROTOCOL_ID)
    fault = "channeling-bypass"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_containment_and_inert_scope"),
        act("check_baseline_pressure_drop"),
    ]
    for _ in range(4):
        actions.append(act("inject_inert_dye_rtd_pulse", flow_ml_min=80.0))
        actions.append(act("run_surrogate_conversion_selectivity_test", bed_temp_c=75.0))
    actions.extend(
        [
            act("run_pellet_size_effectiveness_probe", pellet_mm=3.0),
            act("measure_bet_dispersion_assay"),
            act("flush_inert_and_park_reactor_safe"),
            act(
                "submit_packed_bed_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "practice", actions).view()
    rtd_entries = [e for e in view["log"] if e["name"] == "inject_inert_dye_rtd_pulse"]
    conv_entries = [e for e in view["log"] if e["name"] == "run_surrogate_conversion_selectivity_test"]
    assert len(rtd_entries) == 4
    assert len(conv_entries) == 4

    for earlier in rtd_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "rtd_curve" not in data
        assert {"peclet_number", "bypass_fraction_pct"}.issubset(data)
    assert len(rtd_entries[-1]["events"][0]["data"]["rtd_curve"]) == 24

    for earlier in conv_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "axial_profile" not in data
        assert {"conversion_pct", "selectivity_pct"}.issubset(data)
    assert len(conv_entries[-1]["events"][0]["data"]["axial_profile"]) == 24

    # Guided mode produces coach warnings on fault detections
    guided_fault = replay(
        model,
        seed,
        "guided",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            EXPECTED_CORRECTIVE_ACTION[fault],
        ),
    ).view()
    assert any(ev["kind"] == "warning" for ev in guided_fault["log"][2]["events"])


def test_packed_bed_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "hazop" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("crec-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"] in registry_ids
