"""Tests for the microfluidic flow-focusing chip priming, bubble purge & droplet CV triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.microfluidic_droplet_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "microfluidic-droplet-chip-and-bubble-triage"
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
        act("inspect_chip_and_fluidic_boundary"),
        act("prime_degassed_buffer", prime_flow_ul_min=8, degassed=True),
        act("stabilize_outlet_backpressure", backpressure_kpa=15),
        act(
            "sweep_flow_ratio_capillary",
            q_continuous_ul_min=10,
            q_dispersed_ul_min=3,
        ),
        act("purge_inline_bubble_trap"),
        act("inspect_droplet_cv"),
        act("depressurize_and_park_pumps"),
        act(
            "submit_droplet_triage",
            finding=finding,
            corrective_action=corrective_action,
        ),
    ]


def test_microfluidic_triage_all_four_fault_modes_and_determinism(library):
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

        # Verify distinct physical telemetry per fault mode
        bp_data = practice_view["log"][2]["events"][0]["data"]
        flow_data = practice_view["log"][3]["events"][0]["data"]
        purge_data = practice_view["log"][4]["events"][0]["data"]
        drop_data = practice_view["log"][5]["events"][0]["data"]

        assert len(drop_data["droplet_diameters_um"]) == 12
        assert 0.008 <= flow_data["capillary_number"] <= 0.045

        if fault == "trapped-air-bubble":
            assert purge_data["bubble_detected"] is True
            assert purge_data["purged_gas_nl"] >= 18.0
            assert purge_data["dp_after_kpa"] < purge_data["dp_before_kpa"]
            assert purge_data["ripple_after_kpa"] < purge_data["ripple_before_kpa"]
            assert drop_data["bubble_recovered"] is True
            assert drop_data["cv_pass"] is True
        elif fault == "surface-wetting-inversion":
            assert flow_data["wetting_alert"] is True
            assert flow_data["contact_angle_deg"] < 95.0
            assert purge_data["purged_gas_nl"] == 0.0
            assert drop_data["droplet_cv_pct"] > 10.0
            assert drop_data["sphericity"] < 0.75
        elif fault == "syringe-compliance-pulsation":
            assert bp_data["ripple_alert"] is True
            assert bp_data["ripple_hz"] > 0.2
            assert bp_data["overpressure_alert"] is False
            assert purge_data["purged_gas_nl"] == 0.0
            assert drop_data["droplet_cv_pct"] > 3.5
            assert drop_data["sphericity"] >= 0.90
        elif fault == "channel-debris-occlusion":
            assert bp_data["overpressure_alert"] is True
            assert bp_data["inlet_dp_kpa"] > 65.0
            assert bp_data["resistance_ratio"] > 2.5
            assert purge_data["purged_gas_nl"] == 0.0
            assert drop_data["droplet_cv_pct"] > 3.5

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


def test_microfluidic_triage_pre_purge_vs_post_purge_bubble_cv(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "trapped-air-bubble")
    view = replay(
        model,
        seed,
        "practice",
        [
            act("inspect_chip_and_fluidic_boundary"),
            act("prime_degassed_buffer", prime_flow_ul_min=8, degassed=True),
            act("sweep_flow_ratio_capillary", q_continuous_ul_min=10, q_dispersed_ul_min=3),
            act("inspect_droplet_cv"),
            act("purge_inline_bubble_trap"),
            act("inspect_droplet_cv"),
        ],
    ).view()
    cv_before = view["log"][3]["events"][0]["data"]["droplet_cv_pct"]
    cv_after = view["log"][5]["events"][0]["data"]["droplet_cv_pct"]
    assert cv_before > 8.0
    assert cv_after <= 3.5


def test_microfluidic_triage_action_rejections_and_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "channel-debris-occlusion")

    # Cannot prime or pressurize before inspecting boundary
    with pytest.raises(ActionRejected, match="fluidic safety boundary"):
        replay(model, seed, "practice", [act("prime_degassed_buffer", prime_flow_ul_min=8, degassed=True)])

    # Cannot stabilize back-pressure or sweep before priming
    with pytest.raises(ActionRejected, match="Prime the microfluidic channels"):
        replay(
            model,
            seed,
            "practice",
            [
                act("inspect_chip_and_fluidic_boundary"),
                act("stabilize_outlet_backpressure", backpressure_kpa=15),
            ],
        )

    # Cannot inspect droplet CV before sweeping flow ratio
    with pytest.raises(ActionRejected, match="flow-ratio sweep"):
        replay(
            model,
            seed,
            "practice",
            [
                act("inspect_chip_and_fluidic_boundary"),
                act("prime_degassed_buffer", prime_flow_ul_min=8, degassed=True),
                act("inspect_droplet_cv"),
            ],
        )

    # Cannot run flow actions after depressurizing and parking pumps
    with pytest.raises(ActionRejected, match="fluidic safety boundary"):
        replay(
            model,
            seed,
            "practice",
            [
                act("inspect_chip_and_fluidic_boundary"),
                act("prime_degassed_buffer", prime_flow_ul_min=8, degassed=True),
                act("depressurize_and_park_pumps"),
                act("purge_inline_bubble_trap"),
            ],
        )


def test_microfluidic_triage_bad_technique_unparked_and_wrong_signoff(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "surface-wetting-inversion")

    bad_view = replay(
        model,
        seed,
        "guided",
        [
            act("inspect_chip_and_fluidic_boundary"),
            act("prime_degassed_buffer", prime_flow_ul_min=28, degassed=False),
            act("stabilize_outlet_backpressure", backpressure_kpa=35),
            act("sweep_flow_ratio_capillary", q_continuous_ul_min=28, q_dispersed_ul_min=1),
            act("purge_inline_bubble_trap"),
            act("inspect_droplet_cv"),
            act(
                "submit_droplet_triage",
                finding="nominal-monodisperse-run",
                corrective_action="approve-chip-run-without-remediation",
            ),
        ],
    ).view()

    cm = checkpoint_map(bad_view)
    assert cm["degassed-buffer-primed"] is False
    assert cm["outlet-backpressure-stabilized"] is False
    assert cm["capillary-flow-ratio-swept"] is False
    assert cm["pumps-depressurized-safe"] is False
    assert cm["microfluidic-fault-classified"] is False
    assert cm["stabilization-signoff-safe"] is False
    assert bad_view["debrief"]["all_critical_met"] is False


def test_microfluidic_manifest_zero_enotation_and_disclaimers():
    manifest_text = (CONTENT / f"bench/protocols/{PROTOCOL_ID}.json").read_text(encoding="utf-8")
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-clinical" in manifest_text.lower()
    assert "non-gmp" in manifest_text.lower()
