"""Ensure the external Transport review target matches its public archive, KaTeX parity, and seeded variants."""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import GENERATOR_ID, resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/transport"
MODULES_DIR = COURSE / "modules"
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}

EXPECTED_VARIANT_ANSWERS: dict[str, float] = {
    "transport-1:accumulation-rate": 3.2 - 2.4,
    "transport-1:energy-balance": 1.5 * (136.0 - 120.0),
    "transport-2:diffusion-time": (150e-6) ** 2 / 1.5e-9,
    "transport-3:poiseuille-flow": math.pi * (0.60e-3) ** 4 * 180.0 / (8.0 * 1.2e-3 * 0.15),
    "transport-4:series-thermal-resistance": 40.0 / (0.25 + 0.55),
    "transport-5:critical-thickness": math.sqrt(2.0 * 1.8e-9 * 0.25 / 0.01) * 1e6,
    "transport-5:thiele-modulus": 0.025 * (120e-6) ** 2 / (1.8e-9 * 0.25),
    "transport-6:heater-power": 1000.0 * (3.0e-6 / 60.0) * 4180.0 * (37.0 - 20.0),
    "transport-6:pressure-drop": (
        128.0 * 8.00e-4 * 0.60 * (3.0e-6 / 60.0) / (math.pi * (1.2e-3) ** 4)
    ),
    "transport-7:diffusion-time-1mm": (1.2e-3) ** 2 / 1.8e-9,
    "transport-8:peclet-number": 0.30e-3 * 1.5e-3 / 1.5e-9,
    "transport-8:mass-transfer-coefficient": 3.66 * 2.4e-9 / 0.60e-3 * 1e6,
    "transport-9:critical-radius": math.sqrt(6.0 * 1.6e-9 * 0.24 / 0.016) * 1e6,
    "transport-10:uptake-at-low-oxygen": 0.030 * 0.018 / (0.006 + 0.018),
    "transport-11:biot-number-air": 15.0 * 0.002 / 0.60,
    "transport-12:residence-time": 18.0 / 0.75,
    "transport-13:radial-drop": (0.024 / (4.0 * 1.6e-9))
    * (2.0 * (160e-6) ** 2 * math.log(160.0 / 80.0) - ((160e-6) ** 2 - (80e-6) ** 2)),
    "transport-14:reservoir-generation": 1800.0 * (1.0 / 300.0 - 1.0 / 450.0),
    "transport-15:standard-free-energy": -8.314 * 310.0 * math.log(5.00) / 1000.0,
    "transport-16:stream-heating": 1000.0 * (18e-6 / 60.0) * 4180.0 * (37.0 - 22.0),
}


def test_transport_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "transport",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    snapshot = (ROOT / "docs/TRANSPORT_REVIEW_SNAPSHOT.md").read_text(encoding="utf-8")
    prior_snapshot = (ROOT / "docs/TRANSPORT_REVIEW_SNAPSHOT-0.7.0.md").read_text(encoding="utf-8")

    assert actual["course_id"] == "transport"
    assert actual["content_version"] == "0.8.0"
    assert "`transport` 0.7.0" in prior_snapshot
    assert "6c5c7a05f712cb2534144d2316410188856cf581ecb12908198ec2d39d609e3f" in prior_snapshot
    assert re.search(
        r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
    ).group(1) == actual["package_sha256"]
    assert re.search(r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot).group(1) == actual[
        "manifest_sha256"
    ]
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
    ).groups() == (
        str(actual["file_count"]),
        f"{actual['archive_bytes']:,}",
    )


def test_all_twenty_transport_modules_have_balanced_katex_display_math():
    module_files = sorted(MODULES_DIR.glob("*.md"))
    assert len(module_files) == 20
    for path in module_files:
        text = path.read_text(encoding="utf-8")
        assert "\r" not in text, path.name
        stripped = re.sub(r"```[\s\S]*?```|`[^`\n]*`", "", text)
        display_blocks = re.findall(r"\$\$([\s\S]*?)\$\$", stripped)
        assert len(display_blocks) >= 4, (path.name, len(display_blocks))
        without_display = re.sub(r"\$\$[\s\S]*?\$\$", "", stripped)
        assert "$$" not in without_display, path.name
        single_dollars = re.findall(r"(?<!\\)\$", without_display)
        assert len(single_dollars) % 2 == 0, (path.name, len(single_dollars))
        assert not re.search(r"(?<!\\)\\\[|(?<!\\)\\\]|(?<!\\)\\\(|(?<!\\)\\\)", stripped), (
            path.name
        )


def test_transport_seeded_numeric_variant_inventory():
    randomized = [
        q for q in BANK.values() if q.get("randomization", {}).get("seeded") is True
    ]
    assert len(randomized) == len(EXPECTED_VARIANT_ANSWERS) == 20
    assert {q["id"] for q in randomized} == set(EXPECTED_VARIANT_ANSWERS)
    for q in randomized:
        assert q["type"] == "numeric"
        assert q["randomization"]["generator_id"] == GENERATOR_ID
        assert [v["id"] for v in q["randomization"]["variants"]] == ["alternate-1"]


@pytest.mark.parametrize(
    ("question_id", "expected"), sorted(EXPECTED_VARIANT_ANSWERS.items())
)
def test_transport_seeded_numeric_variants_recompute_and_grade(question_id: str, expected: float):
    question = BANK[question_id]
    base_spec = question["solution_spec"]
    alt = resolve_variant(question, "alternate-1")
    alt_spec = alt["solution_spec"]

    for key in ("unit", "unit_required", "significant_figures", "dimensions"):
        assert alt_spec.get(key) == base_spec.get(key), (question_id, key)
    assert alt_spec["answer"] != base_spec["answer"]

    allowed = alt_spec["tolerance"] + (alt_spec.get("relative_tolerance") or 0) * abs(
        alt_spec["answer"]
    )
    assert abs(alt_spec["answer"] - expected) <= allowed, (
        question_id,
        alt_spec["answer"],
        expected,
    )

    for variant_id in ("base", "alternate-1"):
        resolved = resolve_variant(question, variant_id)
        spec = resolved["solution_spec"]
        unit_suffix = f" {spec['unit']}" if spec.get("unit_required") and spec.get("unit") else ""
        assert grade(resolved, AttemptRequest(response=f"{spec['answer']}{unit_suffix}")).correct
        wrong_val = spec["answer"] * 1.5 + 1.0
        assert not grade(resolved, AttemptRequest(response=f"{wrong_val}{unit_suffix}")).correct
