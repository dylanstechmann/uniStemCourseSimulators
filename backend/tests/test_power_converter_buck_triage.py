"""Tests for the synchronous buck converter thermal, ripple & gate-drive triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.power_converter_buck_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "power-converter-buck-thermal-and-gate-drive-triage"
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
    freq_khz: float = 100.0,
    load_current_a: float = 5.0,
    dwell_s: float = 300.0,
) -> list[dict]:
    return [
        act("verify_isolation_and_current_limit"),
        act("check_zero_power_continuity_and_bus_discharge"),
        act("capture_gate_drive_deadtime", freq_khz=freq_khz),
        act("capture_inductor_ripple", load_current_a=load_current_a),
        act("measure_efficiency_loss_balance"),
        act("run_ir_thermal_scan", dwell_s=dwell_s),
        act("disable_pwm_and_discharge_bus_safe"),
        act(
            "submit_buck_triage",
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


def test_buck_triage_all_four_fault_modes_and_determinism(library):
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

        cont_data = practice_view["log"][1]["events"][0]["data"]
        gate_data = practice_view["log"][2]["events"][0]["data"]
        ripple_data = practice_view["log"][3]["events"][0]["data"]
        eff_data = practice_view["log"][4]["events"][0]["data"]
        thermal_data = practice_view["log"][5]["events"][0]["data"]

        assert cont_data["continuity_pass"] is True
        assert len(gate_data["gate_waveform"]) == 24
        assert len(ripple_data["inductor_waveform"]) == 24

        if fault == "deadtime-shoot-through":
            assert gate_data["shoot_through_spike_alert"] is True
            assert gate_data["no_load_power_alert"] is True
            assert gate_data["vgs_overshoot_alert"] is False
            assert ripple_data["ripple_alert"] is False
            assert eff_data["efficiency_alert"] is True
            assert thermal_data["thermal_pass"] is True
        elif fault == "inductor-core-saturation":
            assert ripple_data["ripple_alert"] is True
            assert ripple_data["delta_i_l_a"] > 4.2
            assert gate_data["shoot_through_spike_alert"] is False
            assert gate_data["vgs_overshoot_alert"] is False
            assert eff_data["efficiency_alert"] is True
            assert thermal_data["thermal_pass"] is True
        elif fault == "gate-drive-ringing-overshoot":
            assert gate_data["vgs_overshoot_alert"] is True
            assert gate_data["v_gs_peak_v"] > 15.0
            assert gate_data["shoot_through_spike_alert"] is False
            assert ripple_data["ripple_alert"] is False
            assert eff_data["efficiency_alert"] is False
            assert thermal_data["thermal_pass"] is True
        elif fault == "heatsink-tim-void-thermal":
            assert thermal_data["r_theta_ca_alert"] is True
            assert thermal_data["tj_alert"] is True
            assert thermal_data["t_junction_c"] > 105.0
            assert gate_data["shoot_through_spike_alert"] is False
            assert gate_data["vgs_overshoot_alert"] is False
            assert ripple_data["ripple_alert"] is False
            assert eff_data["efficiency_alert"] is False

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "freq_khz, load_current_a, dwell_s",
    [
        (50.0, 2.0, 180.0),
        (100.0, 5.0, 300.0),
        (200.0, 8.0, 600.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_buck_triage_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    freq_khz,
    load_current_a,
    dwell_s,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        freq_khz=freq_khz,
        load_current_a=load_current_a,
        dwell_s=dwell_s,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    gate_data = view["log"][2]["events"][0]["data"]
    ripple_data = view["log"][3]["events"][0]["data"]
    thermal_data = view["log"][5]["events"][0]["data"]

    assert gate_data["shoot_through_spike_alert"] is (fault == "deadtime-shoot-through")
    assert gate_data["no_load_power_alert"] is (fault == "deadtime-shoot-through")
    assert gate_data["vgs_overshoot_alert"] is (fault == "gate-drive-ringing-overshoot")
    assert ripple_data["ripple_alert"] is (fault == "inductor-core-saturation")
    assert thermal_data["r_theta_ca_alert"] is (fault == "heatsink-tim-void-thermal")
    assert thermal_data["tj_alert"] is (fault == "heatsink-tim-void-thermal")


def test_buck_triage_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "gate-drive-ringing-overshoot")
    orig_vgs_lim = model.parameters["vgs_overshoot_limit_v"]
    orig_rip_lim = model.parameters["inductor_ripple_limit_a"]
    orig_tj_lim = model.parameters["tj_limit_c"]
    try:
        model.parameters["vgs_overshoot_limit_v"] = 25.0
        model.parameters["inductor_ripple_limit_a"] = 6.5
        model.parameters["tj_limit_c"] = 120.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["gate-drive-ringing-overshoot"],
                EXPECTED_CORRECTIVE_ACTION["gate-drive-ringing-overshoot"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["vgs_overshoot_alert"] is False
        assert "≤ 25 V" in view["panels"][0]["rows"][2][1]
        assert "limit ≤ 6.5 A" in view["panels"][0]["rows"][3][1]
        assert "≤ 120 °C" in view["panels"][0]["rows"][5][1]
    finally:
        model.parameters["vgs_overshoot_limit_v"] = orig_vgs_lim
        model.parameters["inductor_ripple_limit_a"] = orig_rip_lim
        model.parameters["tj_limit_c"] = orig_tj_lim


def test_buck_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "inductor-core-saturation")

    for action_call in (
        act("check_zero_power_continuity_and_bus_discharge"),
        act("capture_gate_drive_deadtime", freq_khz=100.0),
        act("capture_inductor_ripple", load_current_a=5.0),
        act("measure_efficiency_loss_balance"),
        act("run_ir_thermal_scan", dwell_s=300.0),
    ):
        with pytest.raises(ActionRejected, match="Verify isolated DC supply"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="no-load gate-drive"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_current_limit"),
                act("capture_inductor_ripple", load_current_a=5.0),
            ],
        )

    with pytest.raises(ActionRejected, match="inductor current ripple"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_current_limit"),
                act("capture_gate_drive_deadtime", freq_khz=100.0),
                act("measure_efficiency_loss_balance"),
            ],
        )

    with pytest.raises(ActionRejected, match="parked at 0.0 V"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_current_limit"),
                act("disable_pwm_and_discharge_bus_safe"),
                act("capture_gate_drive_deadtime", freq_khz=100.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_current_limit"),
                act("capture_gate_drive_deadtime", freq_khz=500.0),
            ],
        )


def test_buck_triage_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "heatsink-tim-void-thermal"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_current_limit"),
            act("check_zero_power_continuity_and_bus_discharge"),
            act("capture_gate_drive_deadtime", freq_khz=100.0),
            act("capture_inductor_ripple", load_current_a=5.0),
            act("measure_efficiency_loss_balance"),
            act("run_ir_thermal_scan", dwell_s=300.0),
            act(
                "submit_buck_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked_view)
    assert cm_unparked["buck-fault-classified"] is True
    assert cm_unparked["pwm-disabled-and-bus-parked-safe"] is False
    assert cm_unparked["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_current_limit"),
            act("capture_gate_drive_deadtime", freq_khz=100.0),
            act("capture_inductor_ripple", load_current_a=5.0),
            act("measure_efficiency_loss_balance"),
            act("run_ir_thermal_scan", dwell_s=300.0),
            act("disable_pwm_and_discharge_bus_safe"),
            act(
                "submit_buck_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_inc = checkpoint_map(incomplete_view)
    assert cm_inc["zero-power-continuity-checked"] is False
    assert cm_inc["buck-fault-classified"] is True
    assert cm_inc["pwm-disabled-and-bus-parked-safe"] is True
    assert cm_inc["corrective-action-matched"] is False
    assert incomplete_view["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"freq_khz": 25.0}, "gate-drive-deadtime-captured", 2),
        ({"freq_khz": 320.0}, "gate-drive-deadtime-captured", 2),
        ({"load_current_a": 1.0}, "inductor-ripple-captured", 3),
        ({"load_current_a": 11.5}, "inductor-ripple-captured", 3),
        ({"dwell_s": 60.0}, "ir-thermal-junction-scanned", 5),
        ({"dwell_s": 850.0}, "ir-thermal-junction-scanned", 5),
    ],
)
def test_buck_triage_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "deadtime-shoot-through" if "dwell_s" in kwargs else "gate-drive-ringing-overshoot"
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
    if kwargs.get("freq_khz") == 320.0:
        gate_ev = view["log"][2]["events"][0]
        assert gate_ev["data"]["no_load_power_alert"] is True
        assert gate_ev["data"]["freq_valid"] is False
        assert "cross-conduction shoot-through" not in gate_ev["text"]
        assert "out-of-window switching frequency" in gate_ev["text"]
    if kwargs.get("load_current_a") == 11.5:
        rip_ev = view["log"][3]["events"][0]
        assert rip_ev["data"]["ripple_alert"] is True
        assert rip_ev["data"]["load_valid"] is False
        assert "NONLINEAR CORE SATURATION" not in rip_ev["text"]
        assert "out-of-window load current" in rip_ev["text"]
    if kwargs.get("dwell_s") == 850.0:
        th_ev = view["log"][5]["events"][0]
        assert th_ev["data"]["tj_alert"] is True
        assert th_ev["data"]["r_theta_ca_alert"] is False
        assert th_ev["data"]["dwell_valid"] is False
        assert "TIM VOID" not in th_ev["text"]
        assert "out-of-window thermal soak" in th_ev["text"]


def test_buck_triage_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "inductor-core-saturation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    overwrite_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_current_limit"),
            act("check_zero_power_continuity_and_bus_discharge"),
            act("capture_gate_drive_deadtime", freq_khz=100.0),
            act("capture_gate_drive_deadtime", freq_khz=310.0),
            act("capture_inductor_ripple", load_current_a=5.0),
            act("capture_inductor_ripple", load_current_a=11.0),
            act("measure_efficiency_loss_balance"),
            act("run_ir_thermal_scan", dwell_s=300.0),
            act("run_ir_thermal_scan", dwell_s=45.0),
            act("disable_pwm_and_discharge_bus_safe"),
            act(
                "submit_buck_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(overwrite_view)
    assert cm["gate-drive-deadtime-captured"] is False
    assert cm["inductor-ripple-captured"] is False
    assert cm["ir-thermal-junction-scanned"] is False
    assert cm["corrective-action-matched"] is False


def test_buck_triage_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "inductor-core-saturation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_fault = "deadtime-shoot-through"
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
    assert cm_wf["pwm-disabled-and-bus-parked-safe"] is True
    assert cm_wf["buck-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding_view["debrief"]["all_critical_met"] is False

    wrong_action_view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "release-converter-without-remediation",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action_view)
    assert cm_wa["pwm-disabled-and-bus-parked-safe"] is True
    assert cm_wa["buck-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action_view["debrief"]["all_critical_met"] is False


def test_buck_triage_present_view_bounds_repeated_waveform_payloads(library):
    model = library.get(PROTOCOL_ID)
    fault = "gate-drive-ringing-overshoot"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_isolation_and_current_limit"),
        act("check_zero_power_continuity_and_bus_discharge"),
    ]
    for _ in range(5):
        actions.append(act("capture_gate_drive_deadtime", freq_khz=100.0))
        actions.append(act("capture_inductor_ripple", load_current_a=5.0))
    actions.extend(
        [
            act("measure_efficiency_loss_balance"),
            act("run_ir_thermal_scan", dwell_s=300.0),
            act("disable_pwm_and_discharge_bus_safe"),
            act(
                "submit_buck_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "practice", actions).view()
    gate_entries = [e for e in view["log"] if e["name"] == "capture_gate_drive_deadtime"]
    ripple_entries = [e for e in view["log"] if e["name"] == "capture_inductor_ripple"]
    assert len(gate_entries) == 5
    assert len(ripple_entries) == 5

    for earlier in gate_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "gate_waveform" not in data
        assert {"v_gs_peak_v", "deadtime_ns", "shoot_through_peak_a", "no_load_power_w"}.issubset(data)
    assert len(gate_entries[-1]["events"][0]["data"]["gate_waveform"]) == 24

    for earlier in ripple_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "inductor_waveform" not in data
        assert {"delta_i_l_a", "l_eff_uh", "inductance_drop_pct", "ripple_alert"}.issubset(data)
    assert len(ripple_entries[-1]["events"][0]["data"]["inductor_waveform"]) == 24

    # Debrief phrasing uses explicit comma/vs limit syntax (never false inline inequality)
    gate_cp = next(
        row for row in view["debrief"]["checkpoints"]
        if row["id"] == "gate-drive-deadtime-captured"
    )
    assert ", limit ≤ 15 V" in gate_cp["detail"]


def test_buck_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "ul" in manifest_text.lower()
    assert "iec" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("pemd-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"].startswith("pemd-")
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"].startswith("pemd-")
            assert cp["source"]["source_id"] in registry_ids
