"""Tests for the reverse-osmosis membrane fouling, salt-rejection & UV-C fluence triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.water_ro_uv_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "water-ro-membrane-fouling-and-uv-triage"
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
    feed_pressure_bar: float = 12.0,
    flow_lpm: float = 5.0,
) -> list[dict]:
    return [
        act("verify_isolation_and_non_potable_scope"),
        act("check_conductivity_probe_cal"),
        act("scan_ro_feed_and_dp"),
        act("run_ro_permeate_flux_test", feed_pressure_bar=feed_pressure_bar),
        act("audit_permeate_salt_rejection"),
        act("measure_uvc_fluence_and_uvt", flow_lpm=flow_lpm),
        act("depressurize_and_park_ro_standby"),
        act(
            "submit_water_triage",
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


def test_water_ro_uv_triage_all_four_fault_modes_and_determinism(library):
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

        cal_data = practice_view["log"][1]["events"][0]["data"]
        feed_data = practice_view["log"][2]["events"][0]["data"]
        flux_data = practice_view["log"][3]["events"][0]["data"]
        rej_data = practice_view["log"][4]["events"][0]["data"]
        uv_data = practice_view["log"][5]["events"][0]["data"]

        if fault == "membrane-scaling-flux-drop":
            assert feed_data["dp_alert"] is True
            assert feed_data["membrane_dp_bar"] > 2.2
            assert flux_data["flux_alert"] is True
            assert flux_data["flux_lmh"] < 18.0
            assert rej_data["rejection_pass"] is True
            assert rej_data["salt_rejection_pct"] >= 98.5
            assert uv_data["uv_pass"] is True
            assert cal_data["cal_pass"] is True
        elif fault == "o-ring-permeate-bypass":
            assert rej_data["bypass_alert"] is True
            assert rej_data["salt_rejection_pct"] < 94.0
            assert rej_data["permeate_cond_us_cm"] > 30.0
            assert feed_data["dp_alert"] is False
            assert flux_data["flux_alert"] is False
            assert uv_data["uv_pass"] is True
            assert cal_data["cal_pass"] is True
        elif fault == "uv-quartz-sleeve-fouling":
            assert uv_data["uvt_alert"] is True
            assert uv_data["uvt_254_pct"] < 75.0
            assert uv_data["fluence_alert"] is True
            assert uv_data["delivered_fluence_mj_cm2"] < 40.0
            assert feed_data["dp_alert"] is False
            assert flux_data["flux_alert"] is False
            assert rej_data["rejection_pass"] is True
            assert cal_data["cal_pass"] is True
        elif fault == "feed-conductivity-probe-drift":
            assert cal_data["cal_pass"] is False
            assert cal_data["max_abs_error_pct"] > 5.0
            assert feed_data["dp_alert"] is False
            assert flux_data["flux_alert"] is False
            assert rej_data["rejection_pass"] is True
            assert uv_data["uv_pass"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "feed_pressure_bar, flow_lpm",
    [
        (10.0, 3.0),
        (12.0, 5.0),
        (16.0, 8.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_water_ro_uv_triage_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    feed_pressure_bar,
    flow_lpm,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        feed_pressure_bar=feed_pressure_bar,
        flow_lpm=flow_lpm,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    cal_data = view["log"][1]["events"][0]["data"]
    feed_data = view["log"][2]["events"][0]["data"]
    flux_data = view["log"][3]["events"][0]["data"]
    rej_data = view["log"][4]["events"][0]["data"]
    uv_data = view["log"][5]["events"][0]["data"]

    assert (not cal_data["cal_pass"]) is (fault == "feed-conductivity-probe-drift")
    assert feed_data["dp_alert"] is (fault == "membrane-scaling-flux-drop")
    assert flux_data["flux_alert"] is (fault == "membrane-scaling-flux-drop")
    assert rej_data["bypass_alert"] is (fault == "o-ring-permeate-bypass")
    assert uv_data["uvt_alert"] is (fault == "uv-quartz-sleeve-fouling")
    assert uv_data["fluence_alert"] is (fault == "uv-quartz-sleeve-fouling")


def test_water_ro_uv_triage_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "membrane-scaling-flux-drop")
    orig_dp_lim = model.parameters["ro_dp_limit_bar"]
    orig_flux_min = model.parameters["ro_flux_min_lmh"]
    orig_perm_lim = model.parameters["permeate_cond_limit_us_cm"]
    orig_bypass_lim = model.parameters["ro_bypass_rejection_alert_pct"]
    try:
        model.parameters["ro_dp_limit_bar"] = 6.0
        model.parameters["ro_flux_min_lmh"] = 4.0
        model.parameters["permeate_cond_limit_us_cm"] = 45.0
        model.parameters["ro_bypass_rejection_alert_pct"] = 92.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["membrane-scaling-flux-drop"],
                EXPECTED_CORRECTIVE_ACTION["membrane-scaling-flux-drop"],
            ),
        ).view()
        assert view["log"][2]["events"][0]["data"]["dp_alert"] is False
        assert view["log"][3]["events"][0]["data"]["flux_alert"] is False
        assert "limit ≤ 6.0 bar" in view["panels"][0]["rows"][2][1]
        rej_cp = next(
            row for row in view["debrief"]["checkpoints"]
            if row["id"] == "permeate-salt-rejection-audited"
        )
        assert "vs ≤ 45 µS/cm" in rej_cp["detail"]

        bypass_seed = seed_where(model, lambda h: h["fault"] == "o-ring-permeate-bypass")
        bypass_view = replay(
            model,
            bypass_seed,
            "guided",
            full_diagnostic_actions(
                EXPECTED_FINDING["o-ring-permeate-bypass"],
                EXPECTED_CORRECTIVE_ACTION["o-ring-permeate-bypass"],
            ),
        ).view()
        assert any(
            ev["kind"] == "warning" and "below 92%" in ev["text"] and "above 45 µS/cm" in ev["text"]
            for ev in bypass_view["log"][4]["events"]
        )
    finally:
        model.parameters["ro_dp_limit_bar"] = orig_dp_lim
        model.parameters["ro_flux_min_lmh"] = orig_flux_min
        model.parameters["permeate_cond_limit_us_cm"] = orig_perm_lim
        model.parameters["ro_bypass_rejection_alert_pct"] = orig_bypass_lim


def test_water_ro_uv_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "o-ring-permeate-bypass")

    for action_call in (
        act("check_conductivity_probe_cal"),
        act("scan_ro_feed_and_dp"),
        act("run_ro_permeate_flux_test", feed_pressure_bar=12.0),
        act("audit_permeate_salt_rejection"),
        act("measure_uvc_fluence_and_uvt", flow_lpm=5.0),
    ):
        with pytest.raises(ActionRejected, match="Verify skid bypass isolation"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="RO permeate flux test"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_non_potable_scope"),
                act("audit_permeate_salt_rejection"),
            ],
        )

    with pytest.raises(ActionRejected, match="depressurized in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_non_potable_scope"),
                act("depressurize_and_park_ro_standby"),
                act("scan_ro_feed_and_dp"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_isolation_and_non_potable_scope"),
                act("run_ro_permeate_flux_test", feed_pressure_bar=30.0),
            ],
        )


def test_water_ro_uv_triage_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "uv-quartz-sleeve-fouling"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_non_potable_scope"),
            act("check_conductivity_probe_cal"),
            act("scan_ro_feed_and_dp"),
            act("run_ro_permeate_flux_test", feed_pressure_bar=12.0),
            act("audit_permeate_salt_rejection"),
            act("measure_uvc_fluence_and_uvt", flow_lpm=5.0),
            act(
                "submit_water_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked_view)
    assert cm_unparked["water-fault-classified"] is True
    assert cm_unparked["ro-skid-depressurized-safe"] is False
    assert cm_unparked["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_non_potable_scope"),
            act("scan_ro_feed_and_dp"),
            act("run_ro_permeate_flux_test", feed_pressure_bar=12.0),
            act("audit_permeate_salt_rejection"),
            act("measure_uvc_fluence_and_uvt", flow_lpm=5.0),
            act("depressurize_and_park_ro_standby"),
            act(
                "submit_water_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_inc = checkpoint_map(incomplete_view)
    assert cm_inc["conductivity-probe-cal-checked"] is False
    assert cm_inc["water-fault-classified"] is True
    assert cm_inc["ro-skid-depressurized-safe"] is True
    assert cm_inc["corrective-action-matched"] is False
    assert incomplete_view["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"feed_pressure_bar": 6.0}, "ro-permeate-flux-tested", 3),
        ({"feed_pressure_bar": 20.0}, "ro-permeate-flux-tested", 3),
        ({"flow_lpm": 1.5}, "uvc-fluence-and-uvt-measured", 5),
        ({"flow_lpm": 14.0}, "uvc-fluence-and-uvt-measured", 5),
    ],
)
def test_water_ro_uv_triage_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint, action_idx
):
    model = library.get(PROTOCOL_ID)
    fault = "o-ring-permeate-bypass"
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
    if kwargs.get("flow_lpm") == 14.0:
        uv_ev = view["log"][5]["events"][0]
        assert uv_ev["data"]["fluence_alert"] is True
        assert uv_ev["data"]["uvt_alert"] is False
        assert uv_ev["data"]["flow_valid"] is False
        assert "quartz sleeve fouled" not in uv_ev["text"]
        assert "out-of-window flow" in uv_ev["text"]


def test_water_ro_uv_triage_latest_run_overwrites_valid_runs(library):
    model = library.get(PROTOCOL_ID)
    fault = "feed-conductivity-probe-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    overwrite_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_isolation_and_non_potable_scope"),
            act("check_conductivity_probe_cal"),
            act("scan_ro_feed_and_dp"),
            act("run_ro_permeate_flux_test", feed_pressure_bar=12.0),
            act("run_ro_permeate_flux_test", feed_pressure_bar=21.0),
            act("audit_permeate_salt_rejection"),
            act("measure_uvc_fluence_and_uvt", flow_lpm=5.0),
            act("measure_uvc_fluence_and_uvt", flow_lpm=16.0),
            act("depressurize_and_park_ro_standby"),
            act(
                "submit_water_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(overwrite_view)
    assert cm["ro-permeate-flux-tested"] is False
    assert cm["uvc-fluence-and-uvt-measured"] is False
    assert cm["corrective-action-matched"] is False
    assert overwrite_view["debrief"]["all_critical_met"] is False


def test_water_ro_uv_triage_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "membrane-scaling-flux-drop"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_fault = "uv-quartz-sleeve-fouling"
    wrong_finding_view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[wrong_fault],
            EXPECTED_CORRECTIVE_ACTION[wrong_fault],
        ),
    ).view()
    cm_wrong_finding = checkpoint_map(wrong_finding_view)
    assert cm_wrong_finding["ro-skid-depressurized-safe"] is True
    assert cm_wrong_finding["water-fault-classified"] is False
    assert cm_wrong_finding["corrective-action-matched"] is False
    assert wrong_finding_view["debrief"]["all_critical_met"] is False

    wrong_action_view = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "return-skid-to-service-without-remediation",
        ),
    ).view()
    cm_wrong_action = checkpoint_map(wrong_action_view)
    assert cm_wrong_action["ro-skid-depressurized-safe"] is True
    assert cm_wrong_action["water-fault-classified"] is True
    assert cm_wrong_action["corrective-action-matched"] is False
    assert wrong_action_view["debrief"]["all_critical_met"] is False


def test_water_ro_uv_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "non-potable" in manifest_text.lower()
    assert "nsf/ansi" in manifest_text.lower()

    # Sources strictly from wcee-* in registry.json
    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("wcee-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"].startswith("wcee-")
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"].startswith("wcee-")
            assert cp["source"]["source_id"] in registry_ids
