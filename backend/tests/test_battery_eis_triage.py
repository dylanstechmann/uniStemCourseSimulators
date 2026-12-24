"""Tests for the lithium-cell cycling, EIS impedance & thermal-interlock triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.battery_eis_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.bench.engine import ActionRejected, replay

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "battery-eis-and-capacity-fade-triage"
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
        act("verify_enclosure_thermal_interlock"),
        act("scan_four_cell_ocv_balance"),
        act("check_thermocouple_continuity"),
        act("run_eis_sweep", ac_amplitude_mv=10),
        act("run_1c_discharge_pulse", c_rate=1.0, cutoff_voltage_v=3.0),
        act("audit_coulombic_efficiency_retention"),
        act("disconnect_load_and_park_safe"),
        act(
            "submit_battery_triage",
            finding=finding,
            corrective_action=corrective_action,
        ),
    ]


def test_battery_eis_triage_all_four_fault_modes_and_determinism(library):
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

        ocv_data = practice_view["log"][1]["events"][0]["data"]
        tc_data = practice_view["log"][2]["events"][0]["data"]
        eis_data = practice_view["log"][3]["events"][0]["data"]
        pulse_data = practice_view["log"][4]["events"][0]["data"]
        ce_data = practice_view["log"][5]["events"][0]["data"]

        assert len(ocv_data["cell_voltages_v"]) == 4
        assert len(eis_data["nyquist_points"]) == 12
        assert all(
            pt["z_real_mohm"] > 0 and pt["z_neg_imag_mohm"] > 0
            for pt in eis_data["nyquist_points"]
        )

        if fault == "sei-ohmic-rise":
            assert eis_data["ohmic_alert"] is True
            assert eis_data["r_s_mohm"] > 40.0
            assert eis_data["ct_alert"] is False
            assert ocv_data["balance_pass"] is True
            assert tc_data["tc_pass"] is True
            assert pulse_data["sag_alert"] is True
            assert pulse_data["interlock_tripped"] is False
        elif fault == "cathode-charge-transfer-polarization":
            assert eis_data["ct_alert"] is True
            assert eis_data["r_ct_mohm"] > 55.0
            assert eis_data["ohmic_alert"] is False
            assert ce_data["ce_pass"] is False
            assert ce_data["retention_pass"] is False
            assert tc_data["tc_pass"] is True
        elif fault == "cell-imbalance-cutoff":
            assert ocv_data["balance_pass"] is False
            assert ocv_data["spread_mv"] > 25.0
            assert eis_data["ohmic_alert"] is False
            assert eis_data["ct_alert"] is False
            assert pulse_data["early_cutoff"] is True
            assert ce_data["retention_pass"] is False
            assert ce_data["ce_pass"] is True
        elif fault == "thermocouple-open-interlock":
            assert tc_data["tc_pass"] is False
            assert tc_data["open_channel"] == "Cell 2"
            assert pulse_data["interlock_tripped"] is True
            assert pulse_data["delivered_current_a"] == 0.0
            assert ce_data["retention_pass"] is True
            assert ce_data["ce_pass"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


def test_battery_eis_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "sei-ohmic-rise")

    # Cannot operate tester before verifying enclosure thermal-interlock boundary
    for action_call in (
        act("scan_four_cell_ocv_balance"),
        act("check_thermocouple_continuity"),
        act("run_eis_sweep", ac_amplitude_mv=10),
        act("run_1c_discharge_pulse", c_rate=1.0, cutoff_voltage_v=3.0),
        act("audit_coulombic_efficiency_retention"),
    ):
        with pytest.raises(ActionRejected, match="thermal-interlock boundary"):
            replay(model, seed, "practice", [action_call])

    # Cannot audit retention before running the reference discharge pulse
    with pytest.raises(ActionRejected, match="reference discharge pulse"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_enclosure_thermal_interlock"),
                act("audit_coulombic_efficiency_retention"),
            ],
        )

    # Cannot operate after parking the DC load safe
    with pytest.raises(ActionRejected, match="thermal-interlock boundary"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_enclosure_thermal_interlock"),
                act("disconnect_load_and_park_safe"),
                act("run_eis_sweep", ac_amplitude_mv=10),
            ],
        )

    # Parameter bounds validation
    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_enclosure_thermal_interlock"),
                act("run_eis_sweep", ac_amplitude_mv=100),
            ],
        )


def test_battery_eis_triage_unsafe_params_unparked_and_wrong_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "cathode-charge-transfer-polarization")

    bad_view = replay(
        model,
        seed,
        "guided",
        [
            act("verify_enclosure_thermal_interlock"),
            act("scan_four_cell_ocv_balance"),
            act("check_thermocouple_continuity"),
            act("run_eis_sweep", ac_amplitude_mv=40),
            act("run_1c_discharge_pulse", c_rate=2.5, cutoff_voltage_v=2.6),
            act("audit_coulombic_efficiency_retention"),
            act(
                "submit_battery_triage",
                finding="nominal-pack-ready",
                corrective_action="clear-pack-for-high-rate-cycling-without-remediation",
            ),
        ],
    ).view()

    cm = checkpoint_map(bad_view)
    assert cm["eis-impedance-swept"] is False
    assert cm["discharge-pulse-executed"] is False
    assert cm["load-parked-safe"] is False
    assert cm["battery-fault-classified"] is False
    assert cm["corrective-action-matched"] is False
    assert bad_view["debrief"]["all_critical_met"] is False
    assert any(
        ev["kind"] == "warning" and "small-signal" in ev["text"].lower()
        for ev in bad_view["log"][3]["events"]
    )


def test_battery_eis_manifest_zero_enotation_and_disclaimers():
    manifest_text = (CONTENT / f"bench/protocols/{PROTOCOL_ID}.json").read_text(encoding="utf-8")
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "ul 9540a" in manifest_text.lower()
    assert "fire-safety" in manifest_text.lower()
