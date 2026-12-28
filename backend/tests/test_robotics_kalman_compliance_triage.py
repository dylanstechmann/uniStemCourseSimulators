"""Tests for the desktop 2-DOF robot Kalman IMU, encoder latency & compliance triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.robotics_kalman_compliance_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "robotics-kalman-imu-and-compliance-triage"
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
    sample_hz: float = 200.0,
    step_deg: float = 20.0,
    stiffness_n_m: float = 300.0,
) -> list[dict]:
    return [
        act("verify_estop_and_torque_limits"),
        act("run_static_imu_gyro_bias_check"),
        act("run_kalman_innovation_nis_audit", sample_hz=sample_hz),
        act("sweep_encoder_step_latency", step_deg=step_deg),
        act("probe_compliant_contact_force", stiffness_n_m=stiffness_n_m),
        act("audit_joint_tracking_rms_margin"),
        act("engage_estop_and_park_arm_home"),
        act(
            "submit_robotics_triage",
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


def test_robotics_all_four_fault_modes_and_determinism(library):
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

        imu_data = practice_view["log"][1]["events"][0]["data"]
        nis_data = practice_view["log"][2]["events"][0]["data"]
        lat_data = practice_view["log"][3]["events"][0]["data"]
        con_data = practice_view["log"][4]["events"][0]["data"]
        trk_data = practice_view["log"][5]["events"][0]["data"]

        assert len(nis_data["innovation_trace"]) == 24
        assert len(lat_data["step_response"]) == 24
        assert len(con_data["force_trace"]) == 24

        if fault == "nominal":
            assert imu_data["imu_pass"] is True
            assert nis_data["nis_pass"] is True
            assert lat_data["latency_pass"] is True
            assert con_data["contact_pass"] is True
            assert trk_data["tracking_pass"] is True
        elif fault == "imu-gyro-bias-drift":
            assert imu_data["gyro_bias_alert"] is True
            assert nis_data["nis_alert"] is True
            assert nis_data["bias_innov_alert"] is True
            assert lat_data["latency_pass"] is True
            assert con_data["contact_pass"] is True
            assert trk_data["tracking_alert"] is True
        elif fault == "encoder-latency-lag":
            assert imu_data["imu_pass"] is True
            assert nis_data["nis_pass"] is True
            assert lat_data["latency_alert"] is True
            assert lat_data["phase_lag_alert"] is True
            assert con_data["contact_pass"] is True
            assert trk_data["tracking_alert"] is True
        elif fault == "stiffness-contact-chatter":
            assert imu_data["imu_pass"] is True
            assert nis_data["nis_pass"] is True
            assert lat_data["latency_pass"] is True
            assert con_data["chatter_alert"] is True
            assert con_data["damping_alert"] is True
            assert trk_data["tracking_alert"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "sample_hz, step_deg, stiffness_n_m",
    [
        (100.0, 10.0, 150.0),
        (200.0, 20.0, 300.0),
        (400.0, 30.0, 450.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_robotics_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    sample_hz,
    step_deg,
    stiffness_n_m,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        sample_hz=sample_hz,
        step_deg=step_deg,
        stiffness_n_m=stiffness_n_m,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    imu_data = view["log"][1]["events"][0]["data"]
    nis_data = view["log"][2]["events"][0]["data"]
    lat_data = view["log"][3]["events"][0]["data"]
    con_data = view["log"][4]["events"][0]["data"]

    assert imu_data["gyro_bias_alert"] is (fault == "imu-gyro-bias-drift")
    assert nis_data["nis_alert"] is (fault == "imu-gyro-bias-drift")
    assert lat_data["latency_alert"] is (fault == "encoder-latency-lag")
    assert lat_data["phase_lag_alert"] is (fault == "encoder-latency-lag")
    assert con_data["chatter_alert"] is (fault == "stiffness-contact-chatter")
    assert con_data["damping_alert"] is (fault == "stiffness-contact-chatter")


def test_robotics_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "stiffness-contact-chatter")
    orig_rip = model.parameters["force_ripple_limit_n"]
    orig_lat = model.parameters["encoder_latency_limit_ms"]
    orig_nis = model.parameters["nis_limit"]
    try:
        model.parameters["force_ripple_limit_n"] = 8.0
        model.parameters["encoder_latency_limit_ms"] = 20.0
        model.parameters["nis_limit"] = 2.50
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["stiffness-contact-chatter"],
                EXPECTED_CORRECTIVE_ACTION["stiffness-contact-chatter"],
            ),
        ).view()
        assert view["log"][4]["events"][0]["data"]["chatter_alert"] is False
        assert "≤ 8.0" in view["panels"][0]["rows"][4][1]
        assert "≤ 20" in view["panels"][0]["rows"][3][1]
        assert "≤ 2.50" in view["panels"][0]["rows"][2][1]
    finally:
        model.parameters["force_ripple_limit_n"] = orig_rip
        model.parameters["encoder_latency_limit_ms"] = orig_lat
        model.parameters["nis_limit"] = orig_nis


def test_robotics_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "encoder-latency-lag")

    for action_call in (
        act("run_static_imu_gyro_bias_check"),
        act("run_kalman_innovation_nis_audit", sample_hz=200.0),
        act("sweep_encoder_step_latency", step_deg=20.0),
        act("probe_compliant_contact_force", stiffness_n_m=300.0),
        act("audit_joint_tracking_rms_margin"),
    ):
        with pytest.raises(ActionRejected, match="Verify E-stop chain"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="Kalman innovation"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_estop_and_torque_limits"),
                act("sweep_encoder_step_latency", step_deg=20.0),
            ],
        )

    with pytest.raises(ActionRejected, match="encoder step-latency"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_estop_and_torque_limits"),
                act("run_kalman_innovation_nis_audit", sample_hz=200.0),
                act("probe_compliant_contact_force", stiffness_n_m=300.0),
            ],
        )

    with pytest.raises(ActionRejected, match="compliant contact-force"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_estop_and_torque_limits"),
                act("run_kalman_innovation_nis_audit", sample_hz=200.0),
                act("sweep_encoder_step_latency", step_deg=20.0),
                act("audit_joint_tracking_rms_margin"),
            ],
        )

    with pytest.raises(ActionRejected, match="parked at home"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_estop_and_torque_limits"),
                act("engage_estop_and_park_arm_home"),
                act("run_static_imu_gyro_bias_check"),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_estop_and_torque_limits"),
                act("run_kalman_innovation_nis_audit", sample_hz=1500.0),
            ],
        )


def test_robotics_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "imu-gyro-bias-drift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked = replay(
        model,
        seed,
        "practice",
        [
            act("verify_estop_and_torque_limits"),
            act("run_static_imu_gyro_bias_check"),
            act("run_kalman_innovation_nis_audit", sample_hz=200.0),
            act("sweep_encoder_step_latency", step_deg=20.0),
            act("probe_compliant_contact_force", stiffness_n_m=300.0),
            act("audit_joint_tracking_rms_margin"),
            act(
                "submit_robotics_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_u = checkpoint_map(unparked)
    assert cm_u["robotics-fault-classified"] is True
    assert cm_u["arm-parked-and-torque-disabled"] is False
    assert cm_u["corrective-action-matched"] is False
    assert unparked["debrief"]["all_critical_met"] is False

    incomplete = replay(
        model,
        seed,
        "practice",
        [
            act("verify_estop_and_torque_limits"),
            act("run_kalman_innovation_nis_audit", sample_hz=200.0),
            act("sweep_encoder_step_latency", step_deg=20.0),
            act("probe_compliant_contact_force", stiffness_n_m=300.0),
            act("audit_joint_tracking_rms_margin"),
            act("engage_estop_and_park_arm_home"),
            act(
                "submit_robotics_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_i = checkpoint_map(incomplete)
    assert cm_i["static-imu-gyro-bias-checked"] is False
    assert cm_i["arm-parked-and-torque-disabled"] is True
    assert cm_i["corrective-action-matched"] is False
    assert incomplete["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint, action_idx",
    [
        ({"sample_hz": 30.0}, "kalman-innovation-nis-audited", 2),
        ({"sample_hz": 850.0}, "kalman-innovation-nis-audited", 2),
        ({"step_deg": 4.0}, "encoder-step-latency-swept", 3),
        ({"step_deg": 55.0}, "encoder-step-latency-swept", 3),
        ({"stiffness_n_m": 60.0}, "compliant-contact-force-probed", 4),
        ({"stiffness_n_m": 1000.0}, "compliant-contact-force-probed", 4),
    ],
)
def test_robotics_isolated_unsafe_parameter_violations(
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

    if kwargs.get("sample_hz") == 30.0:
        ev = view["log"][2]["events"][0]
        assert ev["data"]["rate_valid"] is False
        assert ev["data"]["nis_alert"] is True
        assert "GROWING INNOVATION BIAS" not in ev["text"]
        assert "out-of-window estimator sample rate" in ev["text"]
    if kwargs.get("step_deg") == 55.0:
        ev = view["log"][3]["events"][0]
        assert ev["data"]["step_valid"] is False
        assert ev["data"]["latency_alert"] is True
        assert "ENCODER LATENCY LAG" not in ev["text"]
        assert "out-of-window step amplitude" in ev["text"]
    if kwargs.get("stiffness_n_m") == 1000.0:
        ev = view["log"][4]["events"][0]
        assert ev["data"]["stiffness_valid"] is False
        assert ev["data"]["chatter_alert"] is True
        assert "STIFFNESS CONTACT CHATTER" not in ev["text"]
        assert "out-of-window commanded stiffness" in ev["text"]


def test_robotics_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "encoder-latency-lag"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_estop_and_torque_limits"),
            act("run_static_imu_gyro_bias_check"),
            act("run_kalman_innovation_nis_audit", sample_hz=200.0),
            act("run_kalman_innovation_nis_audit", sample_hz=40.0),
            act("sweep_encoder_step_latency", step_deg=20.0),
            act("sweep_encoder_step_latency", step_deg=55.0),
            act("probe_compliant_contact_force", stiffness_n_m=300.0),
            act("probe_compliant_contact_force", stiffness_n_m=950.0),
            act("audit_joint_tracking_rms_margin"),
            act("engage_estop_and_park_arm_home"),
            act(
                "submit_robotics_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(view)
    assert cm["kalman-innovation-nis-audited"] is False
    assert cm["encoder-step-latency-swept"] is False
    assert cm["compliant-contact-force-probed"] is False
    assert cm["corrective-action-matched"] is False


def test_robotics_wrong_finding_and_wrong_corrective_action_fail_grading(library):
    model = library.get(PROTOCOL_ID)
    fault = "stiffness-contact-chatter"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    wrong_finding = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING["encoder-latency-lag"],
            EXPECTED_CORRECTIVE_ACTION["encoder-latency-lag"],
        ),
    ).view()
    cm_wf = checkpoint_map(wrong_finding)
    assert cm_wf["robotics-fault-classified"] is False
    assert cm_wf["corrective-action-matched"] is False
    assert wrong_finding["debrief"]["all_critical_met"] is False

    wrong_action = replay(
        model,
        seed,
        "practice",
        full_diagnostic_actions(
            EXPECTED_FINDING[fault],
            "disable-kalman-filter-and-increase-contact-stiffness",
        ),
    ).view()
    cm_wa = checkpoint_map(wrong_action)
    assert cm_wa["robotics-fault-classified"] is True
    assert cm_wa["corrective-action-matched"] is False
    assert wrong_action["debrief"]["all_critical_met"] is False


def test_robotics_present_view_bounds_repeated_arrays_and_guided_coach(library):
    model = library.get(PROTOCOL_ID)
    fault = "stiffness-contact-chatter"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    actions = [
        act("verify_estop_and_torque_limits"),
        act("run_static_imu_gyro_bias_check"),
    ]
    for _ in range(4):
        actions.append(act("run_kalman_innovation_nis_audit", sample_hz=200.0))
        actions.append(act("sweep_encoder_step_latency", step_deg=20.0))
        actions.append(act("probe_compliant_contact_force", stiffness_n_m=300.0))
    actions.extend(
        [
            act("audit_joint_tracking_rms_margin"),
            act("engage_estop_and_park_arm_home"),
            act(
                "submit_robotics_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ]
    )

    view = replay(model, seed, "guided", actions).view()
    nis_entries = [e for e in view["log"] if e["name"] == "run_kalman_innovation_nis_audit"]
    lat_entries = [e for e in view["log"] if e["name"] == "sweep_encoder_step_latency"]
    con_entries = [e for e in view["log"] if e["name"] == "probe_compliant_contact_force"]
    assert len(nis_entries) == 4
    assert len(lat_entries) == 4
    assert len(con_entries) == 4

    for earlier in nis_entries[:-1]:
        assert "innovation_trace" not in earlier["events"][0]["data"]
    assert len(nis_entries[-1]["events"][0]["data"]["innovation_trace"]) == 24

    for earlier in lat_entries[:-1]:
        assert "step_response" not in earlier["events"][0]["data"]
    assert len(lat_entries[-1]["events"][0]["data"]["step_response"]) == 24

    for earlier in con_entries[:-1]:
        assert "force_trace" not in earlier["events"][0]["data"]
    assert len(con_entries[-1]["events"][0]["data"]["force_trace"]) == 24
    assert any(ev["kind"] == "warning" for ev in con_entries[-1]["events"])


def test_robotics_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "iso 10218" in manifest_text.lower()

    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("ocrm-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"] in registry_ids
