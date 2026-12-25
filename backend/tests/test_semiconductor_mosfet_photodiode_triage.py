"""Tests for the semiconductor MOSFET I-V, gate-leakage & photodiode responsivity triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.semiconductor_mosfet_photodiode_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)
from courselab.config import Settings
from courselab.main import create_app

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
ORIGIN = "http://localhost:8080"
PROTOCOL_ID = "semiconductor-mosfet-iv-and-photodiode-triage"
RAW_ENOTATION_RE = re.compile(r"\b\d+(?:\.\d+)?[eE][+-]?\d+\b")


@pytest.fixture(scope="module")
def library():
    return BenchLibrary(CONTENT)


@pytest.fixture(scope="module")
def api(tmp_path_factory):
    tmp_dir = tmp_path_factory.mktemp("semi_api")
    settings = Settings(
        database_url=f"sqlite:///{tmp_dir / 'bench.db'}",
        content_root=CONTENT,
        private_assessments_root=tmp_dir / "private",
        allowed_origins=(ORIGIN,),
        cookie_secure=False,
    )
    from courselab.db import Base

    app = create_app(settings)
    Base.metadata.create_all(app.state.engine)
    with TestClient(app) as client:
        yield client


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
    v_gs_stress_v: float = 2.0,
    v_ds_bias_v: float = 2.5,
    v_gs_step_v: float = 2.5,
    optical_power_uw: float = 50.0,
) -> list[dict]:
    return [
        act("verify_esd_and_smu_compliance"),
        act("check_probe_continuity_zero_bias"),
        act("measure_gate_leakage", v_gs_stress_v=v_gs_stress_v),
        act("sweep_mosfet_transfer", v_ds_bias_v=v_ds_bias_v),
        act("sweep_mosfet_output", v_gs_step_v=v_gs_step_v),
        act("measure_photodiode_responsivity", optical_power_uw=optical_power_uw),
        act("disable_smu_outputs_park_safe"),
        act(
            "submit_semiconductor_triage",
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


def test_semiconductor_triage_all_four_fault_modes_and_determinism(library):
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
        transfer_data = practice_view["log"][3]["events"][0]["data"]
        output_data = practice_view["log"][4]["events"][0]["data"]
        pd_data = practice_view["log"][5]["events"][0]["data"]

        assert cont_data["continuity_pass"] is True
        assert len(transfer_data["transfer_points"]) == 13
        assert len(output_data["output_points"]) == 10

        if fault == "gate-oxide-leakage":
            assert gate_data["gate_leakage_alert"] is True
            assert gate_data["i_g_na"] > 50.0
            assert transfer_data["vth_alert"] is False
            assert output_data["ron_alert"] is False
            assert pd_data["dark_alert"] is False
        elif fault == "series-contact-resistance":
            assert output_data["ron_alert"] is True
            assert output_data["r_on_ohm"] > 120.0
            assert gate_data["gate_leakage_alert"] is False
            assert transfer_data["vth_alert"] is False
            assert pd_data["dark_alert"] is False
        elif fault == "threshold-voltage-shift":
            assert transfer_data["vth_alert"] is True
            assert not (0.65 <= transfer_data["v_th_v"] <= 0.95)
            assert gate_data["gate_leakage_alert"] is False
            assert output_data["ron_alert"] is False
            assert pd_data["dark_alert"] is False
        elif fault == "photodiode-dark-current-saturation":
            assert pd_data["dark_alert"] is True
            assert pd_data["i_dark_na"] > 200.0
            assert pd_data["snr_alert"] is True
            assert gate_data["gate_leakage_alert"] is False
            assert transfer_data["vth_alert"] is False
            assert output_data["ron_alert"] is False

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


@pytest.mark.parametrize(
    "v_gs_stress_v, v_ds_bias_v, v_gs_step_v, optical_power_uw",
    [
        (1.0, 1.5, 1.5, 20.0),
        (3.0, 3.5, 3.0, 150.0),
    ],
)
@pytest.mark.parametrize("seed_idx", range(20))
@pytest.mark.parametrize("fault", FAULTS)
def test_semiconductor_triage_multi_seed_safe_corners(
    library,
    fault_seeds,
    fault,
    seed_idx,
    v_gs_stress_v,
    v_ds_bias_v,
    v_gs_step_v,
    optical_power_uw,
):
    model = library.get(PROTOCOL_ID)
    seed = fault_seeds[fault][seed_idx]
    actions = full_diagnostic_actions(
        EXPECTED_FINDING[fault],
        EXPECTED_CORRECTIVE_ACTION[fault],
        v_gs_stress_v=v_gs_stress_v,
        v_ds_bias_v=v_ds_bias_v,
        v_gs_step_v=v_gs_step_v,
        optical_power_uw=optical_power_uw,
    )
    view = replay(model, seed, "practice", actions).view()
    assert view["finished"] is True
    assert view["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(view).values())

    gate_data = view["log"][2]["events"][0]["data"]
    transfer_data = view["log"][3]["events"][0]["data"]
    output_data = view["log"][4]["events"][0]["data"]
    pd_data = view["log"][5]["events"][0]["data"]

    assert gate_data["gate_leakage_alert"] is (fault == "gate-oxide-leakage")
    assert transfer_data["vth_alert"] is (fault == "threshold-voltage-shift")
    assert output_data["ron_alert"] is (fault == "series-contact-resistance")
    assert output_data["compliance_tripped"] is False
    assert pd_data["dark_alert"] is (fault == "photodiode-dark-current-saturation")
    assert pd_data["snr_alert"] is (fault == "photodiode-dark-current-saturation")


def test_semiconductor_triage_parameters_read_from_self_parameters(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "gate-oxide-leakage")
    orig_ig_lim = model.parameters["gate_leakage_limit_na"]
    orig_comp = model.parameters["smu_compliance_ma"]
    try:
        model.parameters["gate_leakage_limit_na"] = 900.0
        model.parameters["smu_compliance_ma"] = 250.0
        view = replay(
            model,
            seed,
            "practice",
            full_diagnostic_actions(
                EXPECTED_FINDING["gate-oxide-leakage"],
                EXPECTED_CORRECTIVE_ACTION["gate-oxide-leakage"],
            ),
        ).view()
        assert view["log"][0]["events"][0]["data"]["smu_compliance_ma"] == pytest.approx(250.0)
        assert view["log"][2]["events"][0]["data"]["gate_leakage_alert"] is False
        assert "limit ≤ 900 nA" in view["panels"][0]["rows"][2][1]
    finally:
        model.parameters["gate_leakage_limit_na"] = orig_ig_lim
        model.parameters["smu_compliance_ma"] = orig_comp


def test_semiconductor_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "gate-oxide-leakage")

    for action_call in (
        act("check_probe_continuity_zero_bias"),
        act("measure_gate_leakage", v_gs_stress_v=2.0),
        act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
        act("sweep_mosfet_output", v_gs_step_v=2.5),
        act("measure_photodiode_responsivity", optical_power_uw=50.0),
    ):
        with pytest.raises(ActionRejected, match="Verify the ESD wrist-strap and SMU compliance boundary"):
            replay(model, seed, "practice", [action_call])

    with pytest.raises(ActionRejected, match="MOSFET transfer sweep"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esd_and_smu_compliance"),
                act("sweep_mosfet_output", v_gs_step_v=2.5),
            ],
        )

    with pytest.raises(ActionRejected, match="parked in safe standby"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esd_and_smu_compliance"),
                act("disable_smu_outputs_park_safe"),
                act("measure_gate_leakage", v_gs_stress_v=2.0),
            ],
        )

    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_esd_and_smu_compliance"),
                act("measure_gate_leakage", v_gs_stress_v=8.0),
            ],
        )


def test_semiconductor_triage_unparked_and_incomplete_reject_correct_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    fault = "series-contact-resistance"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    unparked_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esd_and_smu_compliance"),
            act("check_probe_continuity_zero_bias"),
            act("measure_gate_leakage", v_gs_stress_v=2.0),
            act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
            act("sweep_mosfet_output", v_gs_step_v=2.5),
            act("measure_photodiode_responsivity", optical_power_uw=50.0),
            act(
                "submit_semiconductor_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_unparked = checkpoint_map(unparked_view)
    assert cm_unparked["semiconductor-fault-classified"] is True
    assert cm_unparked["smu-outputs-parked-safe"] is False
    assert cm_unparked["corrective-action-matched"] is False
    assert unparked_view["debrief"]["all_critical_met"] is False

    incomplete_view = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esd_and_smu_compliance"),
            act("measure_gate_leakage", v_gs_stress_v=2.0),
            act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
            act("sweep_mosfet_output", v_gs_step_v=2.5),
            act("measure_photodiode_responsivity", optical_power_uw=50.0),
            act("disable_smu_outputs_park_safe"),
            act(
                "submit_semiconductor_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm_inc = checkpoint_map(incomplete_view)
    assert cm_inc["probe-continuity-checked"] is False
    assert cm_inc["semiconductor-fault-classified"] is True
    assert cm_inc["smu-outputs-parked-safe"] is True
    assert cm_inc["corrective-action-matched"] is False
    assert incomplete_view["debrief"]["all_critical_met"] is False


@pytest.mark.parametrize(
    "kwargs, failed_checkpoint",
    [
        ({"v_gs_stress_v": 0.6}, "gate-leakage-measured"),
        ({"v_gs_stress_v": 4.2}, "gate-leakage-measured"),
        ({"v_ds_bias_v": 0.8}, "mosfet-transfer-swept"),
        ({"v_ds_bias_v": 4.5}, "mosfet-transfer-swept"),
        ({"v_gs_step_v": 1.0}, "mosfet-output-swept"),
        ({"v_gs_step_v": 4.0}, "mosfet-output-swept"),
        ({"optical_power_uw": 5.0}, "photodiode-responsivity-measured"),
        ({"optical_power_uw": 350.0}, "photodiode-responsivity-measured"),
    ],
)
def test_semiconductor_triage_isolated_unsafe_parameter_violations(
    library, kwargs, failed_checkpoint
):
    model = library.get(PROTOCOL_ID)
    fault = "gate-oxide-leakage"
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
    if kwargs.get("v_gs_step_v") == 4.0:
        assert view["log"][4]["events"][0]["data"]["compliance_tripped"] is True


def test_semiconductor_triage_latest_run_overwrites_valid_sweeps(library):
    model = library.get(PROTOCOL_ID)
    fault = "photodiode-dark-current-saturation"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    # Overwrite valid gate leakage with over-stress
    gate_overwrite = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esd_and_smu_compliance"),
            act("check_probe_continuity_zero_bias"),
            act("measure_gate_leakage", v_gs_stress_v=2.0),
            act("measure_gate_leakage", v_gs_stress_v=4.5),
            act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
            act("sweep_mosfet_output", v_gs_step_v=2.5),
            act("measure_photodiode_responsivity", optical_power_uw=50.0),
            act("disable_smu_outputs_park_safe"),
            act(
                "submit_semiconductor_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    assert checkpoint_map(gate_overwrite)["gate-leakage-measured"] is False
    assert checkpoint_map(gate_overwrite)["corrective-action-matched"] is False

    # Overwrite valid output sweep and photodiode test with out-of-spec runs
    output_pd_overwrite = replay(
        model,
        seed,
        "practice",
        [
            act("verify_esd_and_smu_compliance"),
            act("check_probe_continuity_zero_bias"),
            act("measure_gate_leakage", v_gs_stress_v=2.0),
            act("sweep_mosfet_transfer", v_ds_bias_v=2.5),
            act("sweep_mosfet_output", v_gs_step_v=2.5),
            act("sweep_mosfet_output", v_gs_step_v=4.0),
            act("measure_photodiode_responsivity", optical_power_uw=50.0),
            act("measure_photodiode_responsivity", optical_power_uw=400.0),
            act("disable_smu_outputs_park_safe"),
            act(
                "submit_semiconductor_triage",
                finding=EXPECTED_FINDING[fault],
                corrective_action=EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        ],
    ).view()
    cm = checkpoint_map(output_pd_overwrite)
    assert cm["mosfet-output-swept"] is False
    assert cm["photodiode-responsivity-measured"] is False
    assert cm["corrective-action-matched"] is False


def test_semiconductor_triage_fastapi_http_integration(library, api):
    list_resp = api.get("/api/v1/bench/protocols")
    assert list_resp.status_code == 200
    ids = {item["id"] for item in list_resp.json()}
    assert PROTOCOL_ID in ids

    detail_resp = api.get(f"/api/v1/bench/protocols/{PROTOCOL_ID}")
    assert detail_resp.status_code == 200
    detail = detail_resp.json()
    assert detail["id"] == PROTOCOL_ID
    assert "checkpoints" not in detail and "parameters" not in detail and "guided_steps" not in detail
    assert len(detail["actions"]) == 8

    model = library.get(PROTOCOL_ID)
    fault = "threshold-voltage-shift"
    seed = seed_where(model, lambda h: h["fault"] == fault)

    running = api.post(
        f"/api/v1/bench/protocols/{PROTOCOL_ID}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": seed,
            "mode": "guided",
            "actions": [act("verify_esd_and_smu_compliance")],
        },
    )
    assert running.status_code == 200
    running_json = running.json()
    assert running_json["finished"] is False
    assert running_json["debrief"] is None
    assert "hidden" not in json.dumps(running_json)

    finished = api.post(
        f"/api/v1/bench/protocols/{PROTOCOL_ID}/replay",
        headers={"Origin": ORIGIN},
        json={
            "seed": seed,
            "mode": "practice",
            "actions": full_diagnostic_actions(
                EXPECTED_FINDING[fault],
                EXPECTED_CORRECTIVE_ACTION[fault],
            ),
        },
    )
    assert finished.status_code == 200
    finished_json = finished.json()
    assert finished_json["finished"] is True
    assert finished_json["debrief"]["all_critical_met"] is True
    assert all(v is True for v in checkpoint_map(finished_json).values())


def test_semiconductor_manifest_sources_enotation_and_disclaimers():
    manifest_path = CONTENT / f"bench/protocols/{PROTOCOL_ID}.json"
    manifest_text = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_text)
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "jedec" in manifest_text.lower()
    assert "iec 60825" in manifest_text.lower()

    # Sources strictly from sdpm-* in registry.json
    registry_ids = {
        item["id"]
        for item in json.loads((CONTENT / "sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    used_sources = {s["source_id"] for s in manifest["sources"]}
    assert used_sources and all(sid.startswith("sdpm-") for sid in used_sources)
    assert used_sources <= registry_ids
    for param in manifest["parameters"]:
        if param["source"]["kind"] == "cited":
            assert param["source"]["source_id"].startswith("sdpm-")
            assert param["source"]["source_id"] in registry_ids
    for cp in manifest["checkpoints"]:
        if cp["source"]["kind"] == "cited":
            assert cp["source"]["source_id"].startswith("sdpm-")
            assert cp["source"]["source_id"] in registry_ids
