"""Tests for the cleanroom positive-pressure cascade, HEPA integrity & particle-count triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.cleanroom_hepa_cascade_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.bench.engine import ActionRejected, replay

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "cleanroom-hepa-pressure-cascade-triage"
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


def full_diagnostic_actions(finding: str, corrective_action: str) -> list[dict]:
    return [
        act("zero_manometer_and_verify_scope"),
        act("scan_zone_pressure_cascade"),
        act("read_filter_static_pressure_drops"),
        act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
        act("sweep_optical_particle_counter", sample_volume_l=28.3),
        act("inspect_door_seal_and_interlock"),
        act("verify_damper_blower_safe_standby"),
        act(
            "submit_cleanroom_triage",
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


def test_cleanroom_hepa_triage_all_four_fault_modes_and_determinism(library):
    model = library.get(PROTOCOL_ID)
    assert model is not None
    assert len(FAULTS) == 4
    assert len(model.action_specs) == 8
    assert len(model.checkpoint_ids()) == 9

    initial_panels_by_fault = []
    for fault in FAULTS:
        seed = seed_where(model, lambda h, f=fault: h["fault"] == f)

        # Initial panels must be identical across all 4 fault modes (zero hidden-fault leakage)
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

        # Exact replay determinism in both practice and guided modes
        assert practice_view == replay(model, seed, "practice", actions).view()
        assert guided_view == replay(model, seed, "guided", actions).view()
        assert practice_view["guidance"] is None
        assert guided_view["guidance"] and len(guided_view["guidance"]) == 8

        # All 9 checkpoints pass and critical gates pass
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

        cascade_data = practice_view["log"][1]["events"][0]["data"]
        filter_data = practice_view["log"][2]["events"][0]["data"]
        hepa_data = practice_view["log"][3]["events"][0]["data"]
        particle_data = practice_view["log"][4]["events"][0]["data"]
        door_data = practice_view["log"][5]["events"][0]["data"]

        assert particle_data["iso7_pass"] is False
        assert particle_data["particles_05_per_m3"] > 352000

        if fault == "hepa-gasket-bypass":
            assert hepa_data["leak_alert"] is True
            assert hepa_data["perimeter_leak_pct"] > 0.01
            assert cascade_data["cascade_pass"] is True
            assert filter_data["filters_pass"] is True
            assert door_data["door_pass"] is True
        elif fault == "exhaust-damper-reversal":
            assert cascade_data["reversal_alert"] is True
            assert cascade_data["dp_suite_to_airlock_pa"] < 0.0
            assert filter_data["filters_pass"] is True
            assert hepa_data["leak_alert"] is False
            assert door_data["door_pass"] is True
        elif fault == "prefilter-loading-drop":
            assert filter_data["prefilter_alert"] is True
            assert filter_data["prefilter_dp_pa"] > 250.0
            assert hepa_data["velocity_alert"] is True
            assert hepa_data["face_velocity_m_s"] < 0.36
            assert cascade_data["reversal_alert"] is False
            assert cascade_data["cascade_pass"] is False
            assert door_data["door_pass"] is True
        elif fault == "door-interlock-leak":
            assert door_data["door_pass"] is False
            assert door_data["door_interlock_ok"] is False
            assert door_data["door_gap_mm"] > 1.0
            assert cascade_data["reversal_alert"] is False
            assert cascade_data["cascade_pass"] is False
            assert filter_data["filters_pass"] is True
            assert hepa_data["leak_alert"] is False

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_cleanroom_hepa_triage_multi_seed_across_faults(
    library, fault_seeds, fault, seed_idx
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    cascade_data = view["log"][1]["events"][0]["data"]
    filter_data = view["log"][2]["events"][0]["data"]
    hepa_data = view["log"][3]["events"][0]["data"]
    particle_data = view["log"][4]["events"][0]["data"]
    door_data = view["log"][5]["events"][0]["data"]

    assert particle_data["iso7_pass"] is False
    if fault == "hepa-gasket-bypass":
        assert hepa_data["leak_alert"] is True
        assert cascade_data["cascade_pass"] is True
    elif fault == "exhaust-damper-reversal":
        assert cascade_data["reversal_alert"] is True
        assert cascade_data["dp_suite_to_airlock_pa"] < 0.0
    elif fault == "prefilter-loading-drop":
        assert filter_data["prefilter_alert"] is True
        assert hepa_data["velocity_alert"] is True
    elif fault == "door-interlock-leak":
        assert door_data["door_pass"] is False
        assert door_data["door_interlock_ok"] is False


def test_cleanroom_hepa_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "hepa-gasket-bypass")

    # Cannot probe zones before zeroing manometer & verifying scope
    for action_call in (
        act("scan_zone_pressure_cascade"),
        act("read_filter_static_pressure_drops"),
        act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
        act("sweep_optical_particle_counter", sample_volume_l=28.3),
        act("inspect_door_seal_and_interlock"),
    ):
        with pytest.raises(ActionRejected, match="Zero the differential manometer"):
            replay(model, seed, "practice", [action_call])

    # Distinct error when probing after placing AHU into safe standby
    with pytest.raises(ActionRejected, match="maintenance safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("zero_manometer_and_verify_scope"),
                act("verify_damper_blower_safe_standby"),
                act("scan_zone_pressure_cascade"),
            ],
        )

    # Parameter bounds validation
    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("zero_manometer_and_verify_scope"),
                act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=25.0),
            ],
        )


def test_cleanroom_hepa_triage_bad_sampling_no_standby_and_wrong_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "exhaust-damper-reversal")

    bad_view = replay(
        model,
        seed,
        "guided",
        [
            act("zero_manometer_and_verify_scope"),
            act("scan_zone_pressure_cascade"),
            act("read_filter_static_pressure_drops"),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=12.0),
            act("sweep_optical_particle_counter", sample_volume_l=2.0),
            act("inspect_door_seal_and_interlock"),
            act(
                "submit_cleanroom_triage",
                finding="nominal-cleanroom-ready",
                corrective_action="certify-and-release-suite-without-remediation",
            ),
        ],
    ).view()

    cm = checkpoint_map(bad_view)
    assert cm["hepa-integrity-and-velocity-scanned"] is False
    assert cm["particle-counter-sweep-completed"] is False
    assert cm["ahu-safe-standby-verified"] is False
    assert cm["cleanroom-fault-classified"] is False
    assert cm["corrective-action-matched"] is False
    assert bad_view["debrief"]["all_critical_met"] is False
    assert any(
        ev["kind"] == "warning" and "scan speed" in ev["text"].lower()
        for ev in bad_view["log"][3]["events"]
    )
    assert any(
        ev["kind"] == "warning" and "sample volume" in ev["text"].lower()
        for ev in bad_view["log"][4]["events"]
    )


def test_cleanroom_hepa_triage_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "hepa-gasket-bypass"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    # Unparked AHU (skipped standby) with exact expected diagnosis/action
    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("zero_manometer_and_verify_scope"),
            act("scan_zone_pressure_cascade"),
            act("read_filter_static_pressure_drops"),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
            act("sweep_optical_particle_counter", sample_volume_l=28.3),
            act("inspect_door_seal_and_interlock"),
            act(
                "submit_cleanroom_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked_view)
    assert cm_unparked["cleanroom-fault-classified"] is True
    assert cm_unparked["ahu-safe-standby-verified"] is False
    assert cm_unparked["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    # Incomplete diagnostics (skipped filter ΔP read) with AHU standby and exact expected diagnosis/action
    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("zero_manometer_and_verify_scope"),
            act("scan_zone_pressure_cascade"),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
            act("sweep_optical_particle_counter", sample_volume_l=28.3),
            act("inspect_door_seal_and_interlock"),
            act("verify_damper_blower_safe_standby"),
            act(
                "submit_cleanroom_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_incomplete = checkpoint_map(incomplete_view)
    assert cm_incomplete["filter-pressure-drops-read"] is False
    assert cm_incomplete["cleanroom-fault-classified"] is True
    assert cm_incomplete["ahu-safe-standby-verified"] is True
    assert cm_incomplete["corrective-action-matched"] is False
    assert incomplete_view["debrief"]["all_critical_met"] is False


def test_cleanroom_hepa_triage_latest_run_overwrites_previous_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "prefilter-loading-drop"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    # Valid HEPA scan overwritten by too-fast scan
    hepa_overwrite_view = replay(
        model,
        seed,
        "practice",
        [
            act("zero_manometer_and_verify_scope"),
            act("scan_zone_pressure_cascade"),
            act("read_filter_static_pressure_drops"),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=12.0),
            act("sweep_optical_particle_counter", sample_volume_l=28.3),
            act("inspect_door_seal_and_interlock"),
            act("verify_damper_blower_safe_standby"),
            act(
                "submit_cleanroom_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_hepa = checkpoint_map(hepa_overwrite_view)
    assert cm_hepa["hepa-integrity-and-velocity-scanned"] is False
    assert cm_hepa["corrective-action-matched"] is False
    assert hepa_overwrite_view["debrief"]["all_critical_met"] is False

    # Valid 28.3 L particle sweep overwritten by under-sampled 2.0 L sweep
    particle_overwrite_view = replay(
        model,
        seed,
        "practice",
        [
            act("zero_manometer_and_verify_scope"),
            act("scan_zone_pressure_cascade"),
            act("read_filter_static_pressure_drops"),
            act("scan_hepa_face_and_perimeter_leak", scan_speed_cm_s=3.0),
            act("sweep_optical_particle_counter", sample_volume_l=28.3),
            act("sweep_optical_particle_counter", sample_volume_l=2.0),
            act("inspect_door_seal_and_interlock"),
            act("verify_damper_blower_safe_standby"),
            act(
                "submit_cleanroom_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_pt = checkpoint_map(particle_overwrite_view)
    assert cm_pt["particle-counter-sweep-completed"] is False
    assert cm_pt["corrective-action-matched"] is False
    assert particle_overwrite_view["debrief"]["all_critical_met"] is False


def test_cleanroom_hepa_manifest_zero_enotation_and_disclaimers():
    manifest_text = (CONTENT / f"bench/protocols/{PROTOCOL_ID}.json").read_text(encoding="utf-8")
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "non-gmp" in manifest_text.lower()
    assert "iso 14644" in manifest_text.lower()
