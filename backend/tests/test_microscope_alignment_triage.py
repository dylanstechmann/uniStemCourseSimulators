"""Tests for the fluorescence microscope Köhler alignment, bleaching & SNR triage simulator."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, replay
from courselab.bench.microscope_alignment_triage import (
    EXPECTED_CORRECTIVE_ACTION,
    EXPECTED_FINDING,
    FAULTS,
)

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
PROTOCOL_ID = "fluorescence-microscope-alignment-and-snr-triage"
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
        act("verify_optical_safety_boundary"),
        act("align_koehler_field_diaphragm"),
        act("inspect_objective_immersion_oil"),
        act("verify_filter_cube_channels"),
        act(
            "run_exposure_gain_sweep",
            exposure_ms=100,
            excitation_pct=25,
            camera_gain="low-hdr",
        ),
        act("measure_bead_psf_fwhm"),
        act("park_excitation_shutter_safe"),
        act(
            "submit_microscope_triage",
            finding=finding,
            corrective_action=corrective_action,
        ),
    ]


def test_microscope_triage_all_four_fault_modes_and_determinism(library):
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

            # Zero raw E-notation in learner-visible panels, event text, or debrief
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
        koehler_data = practice_view["log"][1]["events"][0]["data"]
        oil_data = practice_view["log"][2]["events"][0]["data"]
        cube_data = practice_view["log"][3]["events"][0]["data"]
        sweep_data = practice_view["log"][4]["events"][0]["data"]
        psf_data = practice_view["log"][5]["events"][0]["data"]

        assert len(sweep_data["intensity_bins"]) == 32
        assert len(psf_data["intensity_bins"]) == 32
        assert all(isinstance(b, int) and b >= 1 for b in sweep_data["intensity_bins"])

        if fault == "koehler-misalignment":
            assert koehler_data["koehler_pass"] is False
            assert koehler_data["uniformity_cv_pct"] > 8.0
            assert oil_data["bubble_present"] is False
            assert cube_data["cube_pass"] is True
            assert sweep_data["clipped_alert"] is False
        elif fault == "filter-cube-bleedthrough":
            assert cube_data["cube_pass"] is False
            assert cube_data["bleedthrough_pct"] > 4.0
            assert cube_data["blank_floor_adu"] > 1500.0
            assert koehler_data["koehler_pass"] is True
            assert oil_data["bubble_present"] is False
        elif fault == "objective-immersion-bubble":
            assert oil_data["bubble_present"] is True
            assert oil_data["bubble_diameter_mm"] > 0.5
            assert psf_data["psf_fwhm_nm"] > 260.0
            assert koehler_data["koehler_pass"] is True
            assert cube_data["cube_pass"] is True
        elif fault == "detector-saturation-clip":
            assert sweep_data["clipped_alert"] is True
            assert sweep_data["clipped_pixels_pct"] > 0.2
            assert sweep_data["linearity_ratio"] < 1.85
            assert psf_data["bead_clipped"] is True

    assert all(panels == initial_panels_by_fault[0] for panels in initial_panels_by_fault)


def test_microscope_triage_action_rejections_and_safety_guards(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "koehler-misalignment")

    # Cannot operate optics before verifying optical safety boundary
    for action_call in (
        act("align_koehler_field_diaphragm"),
        act("inspect_objective_immersion_oil"),
        act("verify_filter_cube_channels"),
        act("run_exposure_gain_sweep", exposure_ms=100, excitation_pct=25, camera_gain="low-hdr"),
        act("measure_bead_psf_fwhm"),
    ):
        with pytest.raises(ActionRejected, match="optical safety boundary"):
            replay(model, seed, "practice", [action_call])

    # Cannot image after parking the shutter safe
    with pytest.raises(ActionRejected, match="optical safety boundary"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_optical_safety_boundary"),
                act("park_excitation_shutter_safe"),
                act("measure_bead_psf_fwhm"),
            ],
        )

    # Parameter bounds validation
    with pytest.raises(ActionRejected, match="between"):
        replay(
            model,
            seed,
            "practice",
            [
                act("verify_optical_safety_boundary"),
                act("run_exposure_gain_sweep", exposure_ms=2, excitation_pct=25, camera_gain="low-hdr"),
            ],
        )


def test_microscope_triage_bleaching_penalty_unparked_shutter_and_wrong_diagnosis(library):
    model = library.get(PROTOCOL_ID)
    seed = seed_where(model, lambda h: h["fault"] == "detector-saturation-clip")

    # Reckless high-power excitation (> 40%) without safe sweep fails exposure-linearity-and-bleaching-checked
    overbleached = replay(
        model,
        seed,
        "guided",
        [
            act("verify_optical_safety_boundary"),
            act("align_koehler_field_diaphragm"),
            act("inspect_objective_immersion_oil"),
            act("verify_filter_cube_channels"),
            act(
                "run_exposure_gain_sweep",
                exposure_ms=300,
                excitation_pct=90,
                camera_gain="high-sensitivity",
            ),
            act("measure_bead_psf_fwhm"),
            act(
                "submit_microscope_triage",
                finding="nominal-optics-ready",
                corrective_action="release-microscope-without-remediation",
            ),
        ],
    ).view()

    cm = checkpoint_map(overbleached)
    assert cm["exposure-linearity-and-bleaching-checked"] is False
    assert cm["excitation-shutter-parked-safe"] is False
    assert cm["microscope-fault-classified"] is False
    assert cm["corrective-action-matched"] is False
    assert overbleached["debrief"]["all_critical_met"] is False
    # Guided mode warns about photobleaching
    assert any(
        ev["kind"] == "warning" and "photobleaching" in ev["text"].lower()
        for ev in overbleached["log"][4]["events"]
    )


def test_microscope_manifest_zero_enotation_and_disclaimers():
    manifest_text = (CONTENT / f"bench/protocols/{PROTOCOL_ID}.json").read_text(encoding="utf-8")
    assert RAW_ENOTATION_RE.search(manifest_text) is None
    assert "non-operational" in manifest_text.lower()
    assert "non-clinical" in manifest_text.lower()
    assert "laser-safety" in manifest_text.lower()
