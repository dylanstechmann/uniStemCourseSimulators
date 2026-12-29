"""Tests for the cryopreservation vitrification, critical warming & osmotic-shock triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.cryopreservation_vitrification_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.bench.engine import ActionRejected, replay

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "cryopreservation-vitrification-and-warming-triage"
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
    step_duration_min: float = 6.0,
    warming_bath_c: float = 37.0,
    dilution_steps: int = 4,
) -> list[dict]:
    return [
        act("verify_cryo_ppe_and_scope"),
        act("read_dewar_thermal_gradient"),
        act("run_cpa_equilibration_osmotic_probe", step_duration_min=step_duration_min),
        act("run_vitrification_cooling_warming_sweep", warming_bath_c=warming_bath_c),
        act("run_stepwise_cpa_dilution_recovery", dilution_steps=dilution_steps),
        act("audit_storage_vitreous_ice_nucleation"),
        act("secure_dewar_and_park_cryo_standby"),
        act(
            "submit_cryo_vitrification_triage",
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


def test_cryo_vitrification_all_four_fault_modes_and_determinism(library):
    model = library.get(PROTOCOL_ID)
    assert model is not None
    assert len(FAULTS) == 4
    assert "none" in FAULTS
    assert len(model.action_specs) == 8
    assert len(model.checkpoint_ids()) == 9

    initial_panels_by_fault = []
    for fault in FAULTS:
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)

        init_view = replay(model, seed, "practice", []).view()
        initial_panels_by_fault.append(init_view["panels"])
        if fault != "none":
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

        dewar_data = practice_view["log"][1]["events"][0]["data"]
        cpa_data = practice_view["log"][2]["events"][0]["data"]
        warm_data = practice_view["log"][3]["events"][0]["data"]
        dil_data = practice_view["log"][4]["events"][0]["data"]
        clar_data = practice_view["log"][5]["events"][0]["data"]

        assert len(cpa_data["osmotic_volume_curve"]) == 24
        assert len(warm_data["thermal_trace"]) == 24

        if fault == "none":
            assert dewar_data["dewar_pass"] is True
            assert cpa_data["cpa_pass"] is True
            assert warm_data["warming_pass"] is True
            assert dil_data["dilution_pass"] is True
            assert clar_data["clarity_pass"] is True
        elif fault == "cpa-equilibration-osmotic-shock":
            assert dewar_data["dewar_pass"] is True
            assert cpa_data["osmotic_alert"] is True
            assert warm_data["warming_pass"] is True
            assert dil_data["swell_alert"] is True
            assert dil_data["integrity_alert"] is True
            assert clar_data["clarity_pass"] is True
        elif fault == "subcritical-warming-devitrification":
            assert dewar_data["dewar_pass"] is True
            assert cpa_data["cpa_pass"] is True
            assert warm_data["warming_rate_alert"] is True
            assert warm_data["devit_alert"] is True
            assert dil_data["dilution_pass"] is True
            assert clar_data["clarity_pass"] is True
        elif fault == "dewar-thermal-gradient-ice-nucleation":
            assert dewar_data["dewar_alert"] is True
            assert cpa_data["cpa_pass"] is True
            assert warm_data["warming_pass"] is True
            assert dil_data["dilution_pass"] is True
            assert clar_data["ice_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "step_duration_min, warming_bath_c, dilution_steps",
    [
        (4.0, 35.0, 3),
        (6.0, 37.0, 4),
        (10.0, 39.0, 6),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_cryo_vitrification_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    step_duration_min,
    warming_bath_c,
    dilution_steps,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        step_duration_min=step_duration_min,
        warming_bath_c=warming_bath_c,
        dilution_steps=dilution_steps,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    dewar_data = view["log"][1]["events"][0]["data"]
    cpa_data = view["log"][2]["events"][0]["data"]
    warm_data = view["log"][3]["events"][0]["data"]
    dil_data = view["log"][4]["events"][0]["data"]
    clar_data = view["log"][5]["events"][0]["data"]

    assert dewar_data["dewar_alert"] is (fault == "dewar-thermal-gradient-ice-nucleation")
    assert cpa_data["osmotic_alert"] is (fault == "cpa-equilibration-osmotic-shock")
    assert warm_data["warming_rate_alert"] is (fault == "subcritical-warming-devitrification")
    assert warm_data["devit_alert"] is (fault == "subcritical-warming-devitrification")
    assert dil_data["swell_alert"] is (fault == "cpa-equilibration-osmotic-shock")
    assert clar_data["ice_alert"] is (fault == "dewar-thermal-gradient-ice-nucleation")


def test_cryo_vitrification_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "subcritical-warming-devitrification")
    orig_warm = model.parameters["warming_rate_min_c_min"]
    orig_devit = model.parameters["devit_opacity_limit"]
    orig_grad = model.parameters["dewar_gradient_limit_c"]
    try:
        model.parameters["warming_rate_min_c_min"] = 500.0
        model.parameters["devit_opacity_limit"] = 0.90
        model.parameters["dewar_gradient_limit_c"] = 25.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["subcritical-warming-devitrification"],
                EXPECTED_CORRECTIVE_ACTION["subcritical-warming-devitrification"],
            ),
        ).view()
        assert view["log"][3]["events"][0]["data"]["warming_rate_alert"] is False
        assert view["log"][3]["events"][0]["data"]["devit_alert"] is False
        assert "≥ 500" in view["panels"][0]["rows"][3][1]
        assert "≤ 25 °C" in view["panels"][0]["rows"][1][1]
    finally:
        model.parameters["warming_rate_min_c_min"] = orig_warm
        model.parameters["devit_opacity_limit"] = orig_devit
        model.parameters["dewar_gradient_limit_c"] = orig_grad


def test_cryo_vitrification_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "cpa-equilibration-osmotic-shock")

    for action_call in (
        act("read_dewar_thermal_gradient"),
        act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
        act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
        act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
        act("audit_storage_vitreous_ice_nucleation"),
    ):
        with pytest.raises(ActionRejected, match="Verify cryogenic PPE"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="CPA equilibration"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_cryo_ppe_and_scope"),
                act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
            ],
        )

    with pytest.raises(ActionRejected, match="cooling and warming"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_cryo_ppe_and_scope"),
                act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
                act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_cryo_ppe_and_scope"),
                act("secure_dewar_and_park_cryo_standby"),
                act("read_dewar_thermal_gradient"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_cryo_ppe_and_scope"),
                act("run_cpa_equilibration_osmotic_probe", step_duration_min=45.0),
            ],
        )


def test_cryo_vitrification_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "dewar-thermal-gradient-ice-nucleation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_cryo_ppe_and_scope"),
            act("read_dewar_thermal_gradient"),
            act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
            act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
            act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
            act("audit_storage_vitreous_ice_nucleation"),
            act(
                "submit_cryo_vitrification_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["cryo-fault-classified"] is True
    assert cm_u["dewar-secured-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_cryo_ppe_and_scope"),
            act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
            act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
            act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
            act("audit_storage_vitreous_ice_nucleation"),
            act("secure_dewar_and_park_cryo_standby"),
            act(
                "submit_cryo_vitrification_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["dewar-vapor-gradient-checked"] is False
    assert cm_i["dewar-secured-and-parked-safe"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"step_duration_min": 1.5}, "cpa-equilibration-osmotic-probed", 2),
        ({"step_duration_min": 18.0}, "cpa-equilibration-osmotic-probed", 2),
        ({"warming_bath_c": 22.0}, "cooling-and-warming-rates-swept", 3),
        ({"warming_bath_c": 48.0}, "cooling-and-warming-rates-swept", 3),
        ({"dilution_steps": 1}, "stepwise-dilution-recovery-measured", 4),
        ({"dilution_steps": 8}, "stepwise-dilution-recovery-measured", 4),
    ],
)
def test_cryo_vitrification_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "none"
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

    if kwargs.get("step_duration_min") == 1.5:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["duration_valid"] is False
        assert ev["data"]["osmotic_alert"] is True
        assert "CPA OSMOTIC SHOCK" not in ev["text"]
        assert "out-of-window equilibration duration" in ev["text"]
    if kwargs.get("warming_bath_c") == 22.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["bath_valid"] is False
        assert ev["data"]["warming_rate_alert"] is True
        assert "SUBCRITICAL WARMING DEVITRIFICATION" not in ev["text"]
        assert "out-of-window warming bath temperature" in ev["text"]
    if kwargs.get("dilution_steps") == 1:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["steps_valid"] is False
        assert ev["data"]["swell_alert"] is True
        assert "OSMOTIC SWELLING INJURY" not in ev["text"]
        assert "out-of-window dilution step count" in ev["text"]


def test_cryo_vitrification_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "subcritical-warming-devitrification"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_cryo_ppe_and_scope"),
            act("read_dewar_thermal_gradient"),
            act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0),
            act("run_cpa_equilibration_osmotic_probe", step_duration_min=1.5),
            act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0),
            act("run_vitrification_cooling_warming_sweep", warming_bath_c=22.0),
            act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
            act("run_stepwise_cpa_dilution_recovery", dilution_steps=1),
            act("audit_storage_vitreous_ice_nucleation"),
            act("secure_dewar_and_park_cryo_standby"),
            act(
                "submit_cryo_vitrification_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["cpa-equilibration-osmotic-probed"] is False
    assert cm["cooling-and-warming-rates-swept"] is False
    assert cm["stepwise-dilution-recovery-measured"] is False
    assert cm["corrective-action-matched"] is False


def test_cryo_vitrification_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "cpa-equilibration-osmotic-shock"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["subcritical-warming-devitrification"],
            EXPECTED_CORRECTIVE_ACTION["subcritical-warming-devitrification"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["cryo-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "store-vials-in-standard-minus-80-freezer-and-skip-warming-audit",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["cryo-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_cryo_vitrification_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "subcritical-warming-devitrification"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_cryo_ppe_and_scope"),
        act("read_dewar_thermal_gradient"),
    ]
    for _ in range(4):
        actions.append(act("run_cpa_equilibration_osmotic_probe", step_duration_min=6.0))
        actions.append(act("run_vitrification_cooling_warming_sweep", warming_bath_c=37.0))
    actions.extend(
        [
            act("run_stepwise_cpa_dilution_recovery", dilution_steps=4),
            act("audit_storage_vitreous_ice_nucleation"),
            act("secure_dewar_and_park_cryo_standby"),
            act(
                "submit_cryo_vitrification_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    cpa_entries = [e for e in view["log"] if e["name"] == "run_cpa_equilibration_osmotic_probe"]
    warm_entries = [e for e in view["log"] if e["name"] == "run_vitrification_cooling_warming_sweep"]
    assert len(cpa_entries) == 4
    assert len(warm_entries) == 4

    for earlier in cpa_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "osmotic_volume_curve" not in data
        assert {"min_volume_frac", "cpa_permeation_pct"}.issubset(data)
    assert len(cpa_entries[-1]["events"][0]["data"]["osmotic_volume_curve"]) == 24

    for earlier in warm_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "thermal_trace" not in data
        assert {"warming_rate_c_min", "devit_opacity_idx"}.issubset(data)
    assert len(warm_entries[-1]["events"][0]["data"]["thermal_trace"]) == 24
    assert any(ev["kind"] == "warning" for ev in warm_entries[-1]["events"])


def test_cryo_vitrification_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert LONG_DECIMAL_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "not clinical" in manifest_text.lower()
    assert "cryogen safety" in manifest_text.lower()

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
