"""Tests for the UHV pumpdown, RGA leak diagnostics & cryostat MLI boil-off triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.uhv_rga_cryostat_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "uhv-pumpdown-rga-leak-and-cryostat-triage"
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
    crossover_mtorr: float = 30.0,
    ionizer_ev: float = 70.0,
    bakeout_temp_c: float = 130.0,
) -> list[dict]:
    return [
        act("verify_uhv_interlocks_and_cryo_scope"),
        act("run_roughing_turbo_crossover", crossover_mtorr=crossover_mtorr),
        act("scan_rga_residual_gas_spectrum", ionizer_ev=ionizer_ev),
        act("run_chamber_bakeout_ramp", bakeout_temp_c=bakeout_temp_c),
        act("audit_cryostat_mli_thermal_shield"),
        act("run_isolation_rate_of_rise_test"),
        act("isolate_rga_and_park_uhv_standby"),
        act(
            "submit_uhv_cryostat_triage",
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


def test_uhv_rga_cryostat_all_four_fault_modes_and_determinism(library):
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

        cross_data = practice_view["log"][1]["events"][0]["data"]
        rga_data = practice_view["log"][2]["events"][0]["data"]
        bake_data = practice_view["log"][3]["events"][0]["data"]
        cryo_data = practice_view["log"][4]["events"][0]["data"]
        ror_data = practice_view["log"][5]["events"][0]["data"]

        assert len(cross_data["pumpdown_curve"]) == 24
        assert len(rga_data["rga_spectrum"]) == 24

        if fault == "none":
            assert cross_data["crossover_pass"] is True
            assert rga_data["rga_pass"] is True
            assert bake_data["bakeout_pass"] is True
            assert cryo_data["cryostat_pass"] is True
            assert ror_data["ror_pass"] is True
        elif fault == "flange-real-air-leak":
            assert cross_data["pressure_alert"] is True
            assert rga_data["real_leak_alert"] is True
            assert rga_data["virtual_leak_alert"] is False
            assert bake_data["bakeout_alert"] is True
            assert cryo_data["cryostat_pass"] is True
            assert ror_data["ror_alert"] is True
            assert ror_data["ror_profile"] == "linear-sustained"
        elif fault == "trapped-bolt-virtual-leak":
            assert cross_data["pressure_alert"] is True
            assert rga_data["real_leak_alert"] is False
            assert rga_data["virtual_leak_alert"] is True
            assert bake_data["bakeout_alert"] is True
            assert cryo_data["cryostat_pass"] is True
            assert ror_data["ror_alert"] is True
            assert ror_data["ror_profile"] == "saturating-plateau"
        elif fault == "cryostat-mli-radiation-short":
            assert cross_data["crossover_pass"] is True
            assert rga_data["rga_pass"] is True
            assert bake_data["bakeout_pass"] is True
            assert cryo_data["cryostat_alert"] is True
            assert ror_data["ror_pass"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "crossover_mtorr, ionizer_ev, bakeout_temp_c",
    [
        (10.0, 50.0, 110.0),
        (30.0, 70.0, 130.0),
        (80.0, 90.0, 150.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_uhv_rga_cryostat_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    crossover_mtorr,
    ionizer_ev,
    bakeout_temp_c,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        crossover_mtorr=crossover_mtorr,
        ionizer_ev=ionizer_ev,
        bakeout_temp_c=bakeout_temp_c,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    cross_data = view["log"][1]["events"][0]["data"]
    rga_data = view["log"][2]["events"][0]["data"]
    cryo_data = view["log"][4]["events"][0]["data"]
    ror_data = view["log"][5]["events"][0]["data"]

    assert cross_data["pressure_alert"] is (
        fault in ("flange-real-air-leak", "trapped-bolt-virtual-leak")
    )
    assert rga_data["real_leak_alert"] is (fault == "flange-real-air-leak")
    assert rga_data["virtual_leak_alert"] is (fault == "trapped-bolt-virtual-leak")
    assert cryo_data["cryostat_alert"] is (fault == "cryostat-mli-radiation-short")
    assert ror_data["ror_alert"] is (
        fault in ("flange-real-air-leak", "trapped-bolt-virtual-leak")
    )


def test_uhv_rga_cryostat_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "flange-real-air-leak")
    orig_base = model.parameters["base_pressure_limit_ntorr"]
    orig_he = model.parameters["he_mz4_limit_ntorr"]
    orig_n2 = model.parameters["n2_mz28_limit_ntorr"]
    try:
        model.parameters["base_pressure_limit_ntorr"] = 120.0
        model.parameters["he_mz4_limit_ntorr"] = 50.0
        model.parameters["n2_mz28_limit_ntorr"] = 80.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["flange-real-air-leak"],
                EXPECTED_CORRECTIVE_ACTION["flange-real-air-leak"],
            ),
        ).view()
        assert view["log"][1]["events"][0]["data"]["pressure_alert"] is False
        assert view["log"][2]["events"][0]["data"]["real_leak_alert"] is False
        assert "≤ 120" in view["panels"][0]["rows"][1][1]
        assert "≤ 50" in view["panels"][0]["rows"][2][1]
    finally:
        model.parameters["base_pressure_limit_ntorr"] = orig_base
        model.parameters["he_mz4_limit_ntorr"] = orig_he
        model.parameters["n2_mz28_limit_ntorr"] = orig_n2


def test_uhv_rga_cryostat_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "trapped-bolt-virtual-leak")

    for action_call in (
        act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
        act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
        act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
        act("audit_cryostat_mli_thermal_shield"),
        act("run_isolation_rate_of_rise_test"),
    ):
        with pytest.raises(ActionRejected, match="Verify UHV viewport"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="roughing-to-turbo"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
            ],
        )

    with pytest.raises(ActionRejected, match="chamber bakeout"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
                act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
                act("run_isolation_rate_of_rise_test"),
            ],
        )

    with pytest.raises(ActionRejected, match="safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("isolate_rga_and_park_uhv_standby"),
                act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_uhv_interlocks_and_cryo_scope"),
                act("run_roughing_turbo_crossover", crossover_mtorr=900.0),
            ],
        )


def test_uhv_rga_cryostat_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "cryostat-mli-radiation-short"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_uhv_interlocks_and_cryo_scope"),
            act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
            act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
            act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
            act("audit_cryostat_mli_thermal_shield"),
            act("run_isolation_rate_of_rise_test"),
            act(
                "submit_uhv_cryostat_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["uhv-fault-classified"] is True
    assert cm_u["uhv-valves-closed-and-parked-safe"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_uhv_interlocks_and_cryo_scope"),
            act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
            act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
            act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
            act("run_isolation_rate_of_rise_test"),
            act("isolate_rga_and_park_uhv_standby"),
            act(
                "submit_uhv_cryostat_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["cryostat-mli-shield-audited"] is False
    assert cm_i["uhv-valves-closed-and-parked-safe"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"crossover_mtorr": 3.0}, "roughing-turbo-crossover-checked", 1),
        ({"crossover_mtorr": 250.0}, "roughing-turbo-crossover-checked", 1),
        ({"ionizer_ev": 30.0}, "rga-mass-spectrum-scanned", 2),
        ({"ionizer_ev": 120.0}, "rga-mass-spectrum-scanned", 2),
        ({"bakeout_temp_c": 75.0}, "chamber-bakeout-ramp-verified", 3),
        ({"bakeout_temp_c": 200.0}, "chamber-bakeout-ramp-verified", 3),
    ],
)
def test_uhv_rga_cryostat_isolated_unsafe_parameter_violations(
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

    if kwargs.get("crossover_mtorr") == 250.0:
        ev = view["log"][1]["events"][0]
        assert ev["data"]["crossover_valid"] is False
        assert ev["data"]["pressure_alert"] is True
        assert "APPARENT HIGH BASE PRESSURE" in ev["text"]
        assert "out-of-window roughing crossover" in ev["text"]
    if kwargs.get("ionizer_ev") == 120.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["ev_valid"] is False
        assert ev["data"]["virtual_leak_alert"] is True
        assert "TRAPPED VIRTUAL LEAK" not in ev["text"]
        assert "out-of-window ionizer energy" in ev["text"]
    if kwargs.get("bakeout_temp_c") == 75.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["temp_valid"] is False
        assert ev["data"]["bakeout_alert"] is True
        assert "PERSISTENT LEAK LOAD" not in ev["text"]
        assert "out-of-window bakeout temperature" in ev["text"]


def test_uhv_rga_cryostat_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "flange-real-air-leak"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_uhv_interlocks_and_cryo_scope"),
            act("run_roughing_turbo_crossover", crossover_mtorr=30.0),
            act("run_roughing_turbo_crossover", crossover_mtorr=250.0),
            act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0),
            act("scan_rga_residual_gas_spectrum", ionizer_ev=120.0),
            act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
            act("run_chamber_bakeout_ramp", bakeout_temp_c=75.0),
            act("audit_cryostat_mli_thermal_shield"),
            act("run_isolation_rate_of_rise_test"),
            act("isolate_rga_and_park_uhv_standby"),
            act(
                "submit_uhv_cryostat_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["roughing-turbo-crossover-checked"] is False
    assert cm["rga-mass-spectrum-scanned"] is False
    assert cm["chamber-bakeout-ramp-verified"] is False
    assert cm["corrective-action-matched"] is False


def test_uhv_rga_cryostat_wrong_finding_and_wrong_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "trapped-bolt-virtual-leak"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["flange-real-air-leak"],
            EXPECTED_CORRECTIVE_ACTION["flange-real-air-leak"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["uhv-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "increase-bakeout-temperature-above-rating-and-ignore-rga-air-peaks",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["uhv-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_uhv_rga_cryostat_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "flange-real-air-leak"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [act("verify_uhv_interlocks_and_cryo_scope")]
    for _ in range(4):
        actions.append(act("run_roughing_turbo_crossover", crossover_mtorr=30.0))
        actions.append(act("scan_rga_residual_gas_spectrum", ionizer_ev=70.0))
    actions.extend(
        [
            act("run_chamber_bakeout_ramp", bakeout_temp_c=130.0),
            act("audit_cryostat_mli_thermal_shield"),
            act("run_isolation_rate_of_rise_test"),
            act("isolate_rga_and_park_uhv_standby"),
            act(
                "submit_uhv_cryostat_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    cross_entries = [e for e in view["log"] if e["name"] == "run_roughing_turbo_crossover"]
    rga_entries = [e for e in view["log"] if e["name"] == "scan_rga_residual_gas_spectrum"]
    assert len(cross_entries) == 4
    assert len(rga_entries) == 4

    for earlier in cross_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "pumpdown_curve" not in data
        assert {"base_pressure_ntorr", "turbo_current_a"}.issubset(data)
    assert len(cross_entries[-1]["events"][0]["data"]["pumpdown_curve"]) == 24

    for earlier in rga_entries[:-1]:
        data = earlier["events"][0]["data"]
        assert "rga_spectrum" not in data
        assert {"he_mz4_ntorr", "n2_mz28_ntorr", "o2_mz32_ntorr"}.issubset(data)
    assert len(rga_entries[-1]["events"][0]["data"]["rga_spectrum"]) == 24
    assert any(ev["kind"] == "warning" for ev in rga_entries[-1]["events"])


def test_uhv_rga_cryostat_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert LONG_DECIMAL_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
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
