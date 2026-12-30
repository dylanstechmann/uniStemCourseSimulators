"""Tests for the hydrogel DLP bioprinter cure-depth, working-curve & nozzle shear triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.hydrogel_dlp_bioprinter_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
    jacobs_cure_depth_um,
    poiseuille_wall_shear_pa,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage"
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
    layer_exposure_s: float = 6.0,
    dispense_flow_ul_s: float = 10.0,
    headspace_purge_l_min: float = 2.0,
) -> list[dict]:
    return [
        act("verify_uv_eye_safety_and_scope"),
        act("measure_dlp_uv_irradiance"),
        act("run_working_curve_cure_sweep", layer_exposure_s=layer_exposure_s),
        act("inspect_perfusable_channel_patency"),
        act("measure_nozzle_shear_viability", dispense_flow_ul_s=dispense_flow_ul_s),
        act(
            "audit_surface_oxygen_inhibition",
            headspace_purge_l_min=headspace_purge_l_min,
        ),
        act("disable_uv_projector_and_park_bioprinter"),
        act(
            "submit_dlp_bioprinter_triage",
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


def test_dlp_physics_helpers_exactness():
    assert jacobs_cure_depth_um(100.0, 20.0, 15.0) == 0.0
    assert jacobs_cure_depth_um(100.0, 20.0, 20.0 * 2.718281828459045) == pytest.approx(100.0, rel=1e-6)
    shear_low = poiseuille_wall_shear_pa(0.01, 10.0)
    shear_high = poiseuille_wall_shear_pa(0.06, 10.0)
    assert shear_high == pytest.approx(6.0 * shear_low, rel=1e-6)
    assert 50.0 < shear_low < 65.0
    assert 300.0 < shear_high < 390.0


def test_dlp_bioprinter_all_four_fault_modes_and_determinism(library):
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

        irr_data = practice_view["log"][1]["events"][0]["data"]
        wc_data = practice_view["log"][2]["events"][0]["data"]
        pat_data = practice_view["log"][3]["events"][0]["data"]
        shear_data = practice_view["log"][4]["events"][0]["data"]
        ox_data = practice_view["log"][5]["events"][0]["data"]

        assert len(wc_data["working_curve_points"]) == 24

        if fault == "photoinitiator-overcure-channel-occlusion":
            assert irr_data["irradiance_pass"] is True
            assert wc_data["overcure_alert"] is True
            assert wc_data["undercure_alert"] is False
            assert pat_data["occlusion_alert"] is True
            assert pat_data["delamination_alert"] is False
            assert shear_data["shear_pass"] is True
            assert ox_data["oxygen_pass"] is True
        elif fault == "underexposed-delamination-low-ec":
            assert irr_data["irradiance_alert"] is True
            assert wc_data["undercure_alert"] is True
            assert wc_data["overcure_alert"] is False
            assert pat_data["delamination_alert"] is True
            assert pat_data["occlusion_alert"] is False
            assert shear_data["shear_pass"] is True
            assert ox_data["oxygen_pass"] is True
        elif fault == "high-viscosity-nozzle-shear-lysis":
            assert irr_data["irradiance_pass"] is True
            assert wc_data["working_curve_pass"] is True
            assert pat_data["patency_pass"] is True
            assert shear_data["shear_alert"] is True
            assert ox_data["oxygen_pass"] is True
        elif fault == "oxygen-inhibition-surface-tack":
            assert irr_data["irradiance_pass"] is True
            assert wc_data["working_curve_pass"] is True
            assert pat_data["patency_pass"] is True
            assert shear_data["shear_pass"] is True
            assert ox_data["tack_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "layer_exposure_s, dispense_flow_ul_s, headspace_purge_l_min",
    [
        (5.0, 6.0, 1.0),
        (6.0, 10.0, 2.0),
        (7.0, 14.0, 3.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_dlp_bioprinter_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    layer_exposure_s,
    dispense_flow_ul_s,
    headspace_purge_l_min,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        layer_exposure_s=layer_exposure_s,
        dispense_flow_ul_s=dispense_flow_ul_s,
        headspace_purge_l_min=headspace_purge_l_min,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    irr_data = view["log"][1]["events"][0]["data"]
    wc_data = view["log"][2]["events"][0]["data"]
    pat_data = view["log"][3]["events"][0]["data"]
    shear_data = view["log"][4]["events"][0]["data"]
    ox_data = view["log"][5]["events"][0]["data"]

    assert irr_data["irradiance_alert"] is (fault == "underexposed-delamination-low-ec")
    assert wc_data["overcure_alert"] is (fault == "photoinitiator-overcure-channel-occlusion")
    assert wc_data["undercure_alert"] is (fault == "underexposed-delamination-low-ec")
    assert pat_data["occlusion_alert"] is (fault == "photoinitiator-overcure-channel-occlusion")
    assert pat_data["delamination_alert"] is (fault == "underexposed-delamination-low-ec")
    assert shear_data["shear_alert"] is (fault == "high-viscosity-nozzle-shear-lysis")
    assert ox_data["tack_alert"] is (fault == "oxygen-inhibition-surface-tack")


def test_dlp_bioprinter_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "photoinitiator-overcure-channel-occlusion")
    orig_cd_max = model.parameters["cure_depth_max_um"]
    orig_shear = model.parameters["wall_shear_limit_pa"]
    try:
        model.parameters["cure_depth_max_um"] = 600.0
        model.parameters["wall_shear_limit_pa"] = 250.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["photoinitiator-overcure-channel-occlusion"],
                EXPECTED_CORRECTIVE_ACTION["photoinitiator-overcure-channel-occlusion"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["overcure_alert"] is False
        assert "105–600" in view["panels"][0]["rows"][2][1]
        assert "≤ 250 Pa" in view["panels"][0]["rows"][4][1]
    finally:
        model.parameters["cure_depth_max_um"] = orig_cd_max
        model.parameters["wall_shear_limit_pa"] = orig_shear


def test_dlp_bioprinter_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "high-viscosity-nozzle-shear-lysis")

    for action_call in (
        act("measure_dlp_uv_irradiance"),
        act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
        act("inspect_perfusable_channel_patency"),
        act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
        act("audit_surface_oxygen_inhibition", headspace_purge_l_min=2.0),
    ):
        with pytest.raises(ActionRejected, match="Verify 405 nm UV"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="UV irradiance"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uv_eye_safety_and_scope"),
                act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            ],
        )

    with pytest.raises(ActionRejected, match="working-curve"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                act("inspect_perfusable_channel_patency"),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uv_eye_safety_and_scope"),
                act("disable_uv_projector_and_park_bioprinter"),
                act("measure_dlp_uv_irradiance"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uv_eye_safety_and_scope"),
                act("measure_dlp_uv_irradiance"),
                act("run_working_curve_cure_sweep", layer_exposure_s=30.0),
            ],
        )


def test_dlp_bioprinter_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "oxygen-inhibition-surface-tack"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_uv_eye_safety_and_scope"),
            act("measure_dlp_uv_irradiance"),
            act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            act("inspect_perfusable_channel_patency"),
            act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
            act("audit_surface_oxygen_inhibition", headspace_purge_l_min=2.0),
            act(
                "submit_dlp_bioprinter_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["bioprinter-fault-classified"] is True
    assert cm_u["bioprinter-uv-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_uv_eye_safety_and_scope"),
            act("measure_dlp_uv_irradiance"),
            act("run_working_curve_cure_sweep", layer_exposure_s=6.0),
            act("inspect_perfusable_channel_patency"),
            act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
            act("disable_uv_projector_and_park_bioprinter"),
            act(
                "submit_dlp_bioprinter_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["oxygen-inhibition-surface-audited"] is False
    assert cm_i["bioprinter-uv-parked-safe"] is True
    assert cm_i["bioprinter-fault-classified"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"layer_exposure_s": 1.5}, "working-curve-cure-depth-swept", 2),
        ({"layer_exposure_s": 13.0}, "working-curve-cure-depth-swept", 2),
        ({"dispense_flow_ul_s": 2.5}, "nozzle-shear-viability-measured", 4),
        ({"dispense_flow_ul_s": 32.0}, "nozzle-shear-viability-measured", 4),
        ({"headspace_purge_l_min": 0.1}, "oxygen-inhibition-surface-audited", 5),
        ({"headspace_purge_l_min": 6.5}, "oxygen-inhibition-surface-audited", 5),
    ],
)
def test_dlp_bioprinter_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "photoinitiator-overcure-channel-occlusion"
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

    if kwargs.get("dispense_flow_ul_s") == 32.0:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["flow_valid"] is False
        assert ev["data"]["shear_alert"] is True
        assert "HIGH-VISCOSITY NOZZLE SHEAR LYSIS" not in ev["text"]
        assert "out-of-window dispense flow rate" in ev["text"]
    if kwargs.get("headspace_purge_l_min") == 0.1:
        ev = view["log"][5]["events"][0]
        assert ev["data"]["purge_valid"] is False
        assert ev["data"]["tack_alert"] is True
        assert "OXYGEN INHIBITION SURFACE TACK" not in ev["text"]
        assert "out-of-window N₂ purge rate" in ev["text"]


def test_dlp_bioprinter_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "underexposed-delamination-low-ec"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["oxygen-inhibition-surface-tack"],
            EXPECTED_CORRECTIVE_ACTION["oxygen-inhibition-surface-tack"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["bioprinter-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "triple-uv-exposure-and-boost-dispense-pressure-without-recalibration",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["bioprinter-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False


def test_dlp_bioprinter_present_view_bounds_repeated_arrays(library):
    model = library.get(PROTOCOL_ID)
    fault = "photoinitiator-overcure-channel-occlusion"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_uv_eye_safety_and_scope"),
        act("measure_dlp_uv_irradiance"),
        *[act("run_working_curve_cure_sweep", layer_exposure_s=6.0) for _ in range(4)],
        act("inspect_perfusable_channel_patency"),
        act("measure_nozzle_shear_viability", dispense_flow_ul_s=10.0),
        act("audit_surface_oxygen_inhibition", headspace_purge_l_min=2.0),
        act("disable_uv_projector_and_park_bioprinter"),
        act(
            "submit_dlp_bioprinter_triage",
            finding=EXPECTED_FINDING[fault],
            corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
        ),
    ]

    view = replay(model, seed, "guided", actions).view()
    wc_entries = [e for e in view["log"] if e["name"] == "run_working_curve_cure_sweep"]
    assert len(wc_entries) == 4
    for earlier in wc_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "working_curve_points" not in data
        assert {"dp_um", "ec_mj_cm2", "cure_depth_um"}.issubset(data)
    assert len(wc_entries[-1]["events"][0]["data"]["working_curve_points"]) == 24
    assert any(ev["kind"] == "warning" for ev in wc_entries[-1]["events"])


def test_dlp_bioprinter_manifest_sources_enotation_and_disclaimers():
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
