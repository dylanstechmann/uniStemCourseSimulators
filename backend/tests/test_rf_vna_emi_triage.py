"""Tests for the RF VNA SOLT calibration, S₁₁ stub matching & enclosure EMI triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.rf_vna_emi_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "rf-vna-s11-matching-and-emi-triage"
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
    source_power_dbm: float = -10.0,
    stub_offset_mm: float = 12.5,
    if_bw_hz: float = 300.0,
) -> list[dict]:
    return [
        act("verify_rf_esd_and_scope"),
        act("verify_vna_solt_cal_plane", source_power_dbm=source_power_dbm),
        act("sweep_s11_vswr_stub_match", stub_offset_mm=stub_offset_mm),
        act("measure_coax_fixture_deembed", if_bw_hz=if_bw_hz),
        act("scan_enclosure_emi_ground_loop"),
        act("audit_smith_impedance_margin"),
        act("disable_rf_source_and_park_vna_standby"),
        act(
            "submit_rf_vna_emi_triage",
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


def test_rf_vna_emi_all_four_fault_modes_and_determinism(library):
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

        solt_data = practice_view["log"][1]["events"][0]["data"]
        s11_data = practice_view["log"][2]["events"][0]["data"]
        deemb_data = practice_view["log"][3]["events"][0]["data"]
        emi_data = practice_view["log"][4]["events"][0]["data"]
        imp_data = practice_view["log"][5]["events"][0]["data"]

        assert len(s11_data["s11_sweep"]) == 24
        assert len(emi_data["emi_spectrum"]) == 24

        if fault == "none":
            assert solt_data["solt_pass"] is True
            assert s11_data["s11_pass"] is True
            assert deemb_data["deembed_pass"] is True
            assert emi_data["emi_pass"] is True
            assert imp_data["impedance_pass"] is True
        elif fault == "vna-calibration-plane-drift":
            assert solt_data["solt_alert"] is True
            assert s11_data["s11_pass"] is True
            assert deemb_data["deembed_alert"] is True
            assert emi_data["emi_pass"] is True
            assert imp_data["impedance_pass"] is True
        elif fault == "reactive-stub-impedance-mismatch":
            assert solt_data["solt_pass"] is True
            assert s11_data["mismatch_alert"] is True
            assert deemb_data["deembed_pass"] is True
            assert emi_data["emi_pass"] is True
            assert imp_data["impedance_alert"] is True
        elif fault == "enclosure-shield-ground-loop-emi":
            assert solt_data["solt_pass"] is True
            assert s11_data["s11_pass"] is True
            assert deemb_data["deembed_pass"] is True
            assert emi_data["emi_alert"] is True
            assert imp_data["impedance_pass"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "source_power_dbm, stub_offset_mm, if_bw_hz",
    [
        (-15.0, 8.0, 100.0),
        (-10.0, 12.5, 300.0),
        (0.0, 18.0, 1000.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_rf_vna_emi_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    source_power_dbm,
    stub_offset_mm,
    if_bw_hz,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        source_power_dbm=source_power_dbm,
        stub_offset_mm=stub_offset_mm,
        if_bw_hz=if_bw_hz,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    solt_data = view["log"][1]["events"][0]["data"]
    s11_data = view["log"][2]["events"][0]["data"]
    deemb_data = view["log"][3]["events"][0]["data"]
    emi_data = view["log"][4]["events"][0]["data"]
    imp_data = view["log"][5]["events"][0]["data"]

    assert solt_data["solt_alert"] is (fault == "vna-calibration-plane-drift")
    assert s11_data["mismatch_alert"] is (fault == "reactive-stub-impedance-mismatch")
    assert deemb_data["deembed_alert"] is (fault == "vna-calibration-plane-drift")
    assert emi_data["emi_alert"] is (fault == "enclosure-shield-ground-loop-emi")
    assert imp_data["impedance_alert"] is (fault == "reactive-stub-impedance-mismatch")


def test_rf_vna_emi_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "vna-calibration-plane-drift")
    orig_solt = model.parameters["solt_load_s11_limit_db"]
    orig_phase = model.parameters["solt_phase_limit_deg"]
    orig_deemb = model.parameters["deembed_residual_limit_db"]
    try:
        model.parameters["solt_load_s11_limit_db"] = -15.0
        model.parameters["solt_phase_limit_deg"] = 20.0
        model.parameters["deembed_residual_limit_db"] = 2.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["vna-calibration-plane-drift"],
                EXPECTED_CORRECTIVE_ACTION["vna-calibration-plane-drift"],
            ),
        ).view()
        assert view["log"][1]["events"][0]["data"]["solt_alert"] is False
        assert view["log"][3]["events"][0]["data"]["deembed_alert"] is False
        assert "≤ -15" in view["panels"][0]["rows"][1][1]
        assert "≤ 2.00" in view["panels"][0]["rows"][3][1]
    finally:
        model.parameters["solt_load_s11_limit_db"] = orig_solt
        model.parameters["solt_phase_limit_deg"] = orig_phase
        model.parameters["deembed_residual_limit_db"] = orig_deemb


def test_rf_vna_emi_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "reactive-stub-impedance-mismatch")

    for action_call in (
        act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
        act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
        act("measure_coax_fixture_deembed", if_bw_hz=300.0),
        act("scan_enclosure_emi_ground_loop"),
        act("audit_smith_impedance_margin"),
    ):
        with pytest.raises(ActionRejected, match="Verify ESD strap"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="SOLT calibration"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_rf_esd_and_scope"),
                act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            ],
        )

    with pytest.raises(ActionRejected, match="fixture de-embedding"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_rf_esd_and_scope"),
                act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
                act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
                act("audit_smith_impedance_margin"),
            ],
        )

    with pytest.raises(ActionRejected, match="safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_rf_esd_and_scope"),
                act("disable_rf_source_and_park_vna_standby"),
                act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_rf_esd_and_scope"),
                act("verify_vna_solt_cal_plane", source_power_dbm=25.0),
            ],
        )


def test_rf_vna_emi_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "enclosure-shield-ground-loop-emi"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_rf_esd_and_scope"),
            act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
            act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            act("measure_coax_fixture_deembed", if_bw_hz=300.0),
            act("scan_enclosure_emi_ground_loop"),
            act("audit_smith_impedance_margin"),
            act(
                "submit_rf_vna_emi_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["rf-fault-classified"] is True
    assert cm_u["rf-source-disabled-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_rf_esd_and_scope"),
            act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
            act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            act("measure_coax_fixture_deembed", if_bw_hz=300.0),
            act("scan_enclosure_emi_ground_loop"),
            act("disable_rf_source_and_park_vna_standby"),
            act(
                "submit_rf_vna_emi_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["smith-impedance-stability-audited"] is False
    assert cm_i["rf-source-disabled-and-parked-safe"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"source_power_dbm": -28.0}, "vna-solt-cal-plane-verified", 1),
        ({"source_power_dbm": 12.0}, "vna-solt-cal-plane-verified", 1),
        ({"stub_offset_mm": 3.0}, "s11-vswr-stub-match-swept", 2),
        ({"stub_offset_mm": 28.0}, "s11-vswr-stub-match-swept", 2),
        ({"if_bw_hz": 20.0}, "coax-fixture-deembed-measured", 3),
        ({"if_bw_hz": 8000.0}, "coax-fixture-deembed-measured", 3),
    ],
)
def test_rf_vna_emi_isolated_unsafe_parameter_violations(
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

    if kwargs.get("source_power_dbm") == 12.0:
        ev = view["log"][1]["events"][0]
        assert ev["data"]["power_valid"] is False
        assert ev["data"]["solt_alert"] is True
        assert "VNA CAL PLANE DRIFT" not in ev["text"]
        assert "out-of-window VNA stimulus power" in ev["text"]
    if kwargs.get("stub_offset_mm") == 3.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["stub_valid"] is False
        assert ev["data"]["mismatch_alert"] is True
        assert "REACTIVE STUB IMPEDANCE MISMATCH" not in ev["text"]
        assert "out-of-window stub offset" in ev["text"]
    if kwargs.get("if_bw_hz") == 8000.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["ifbw_valid"] is False
        assert ev["data"]["deembed_alert"] is True
        assert "DE-EMBED CALIBRATION DRIFT" not in ev["text"]
        assert "out-of-window VNA IF bandwidth" in ev["text"]


def test_rf_vna_emi_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "reactive-stub-impedance-mismatch"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_rf_esd_and_scope"),
            act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
            act("verify_vna_solt_cal_plane", source_power_dbm=12.0),
            act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5),
            act("sweep_s11_vswr_stub_match", stub_offset_mm=3.0),
            act("measure_coax_fixture_deembed", if_bw_hz=300.0),
            act("measure_coax_fixture_deembed", if_bw_hz=8000.0),
            act("scan_enclosure_emi_ground_loop"),
            act("audit_smith_impedance_margin"),
            act("disable_rf_source_and_park_vna_standby"),
            act(
                "submit_rf_vna_emi_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["vna-solt-cal-plane-verified"] is False
    assert cm["s11-vswr-stub-match-swept"] is False
    assert cm["coax-fixture-deembed-measured"] is False
    assert cm["corrective-action-matched"] is False


def test_rf_vna_emi_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "vna-calibration-plane-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["reactive-stub-impedance-mismatch"],
            EXPECTED_CORRECTIVE_ACTION["reactive-stub-impedance-mismatch"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["rf-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "increase-vna-source-power-above-port-rating-and-skip-solt-verification",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["rf-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_rf_vna_emi_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "enclosure-shield-ground-loop-emi"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_rf_esd_and_scope"),
        act("verify_vna_solt_cal_plane", source_power_dbm=-10.0),
    ]
    for _ in range(4):
        actions.append(act("sweep_s11_vswr_stub_match", stub_offset_mm=12.5))
        actions.append(act("scan_enclosure_emi_ground_loop"))
    actions.extend(
        [
            act("measure_coax_fixture_deembed", if_bw_hz=300.0),
            act("audit_smith_impedance_margin"),
            act("disable_rf_source_and_park_vna_standby"),
            act(
                "submit_rf_vna_emi_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    s11_entries = [e for e in view["log"] if e["name"] == "sweep_s11_vswr_stub_match"]
    emi_entries = [e for e in view["log"] if e["name"] == "scan_enclosure_emi_ground_loop"]
    assert len(s11_entries) == 4
    assert len(emi_entries) == 4

    for earlier in s11_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "s11_sweep" not in data
        assert {"min_s11_db", "vswr"}.issubset(data)
    assert len(s11_entries[-1]["events"][0]["data"]["s11_sweep"]) == 24

    for earlier in emi_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "emi_spectrum" not in data
        assert {"noise_floor_dbm", "peak_spur_dbm"}.issubset(data)
    assert len(emi_entries[-1]["events"][0]["data"]["emi_spectrum"]) == 24
    assert any(ev["kind"] == "warning" for ev in emi_entries[-1]["events"])


def test_rf_vna_emi_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert LONG_DECIMAL_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "fcc" in manifest_text.lower()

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
