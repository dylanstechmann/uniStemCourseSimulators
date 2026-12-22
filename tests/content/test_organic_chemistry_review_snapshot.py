"""Ensure Organic Chemistry 0.8.0 snapshot, KaTeX math, and seeded variants match."""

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
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/organic-chemistry"
BANK = {
    q["id"]: q
    for q in json.loads(
        (COURSE / "question-banks/practice.json").read_text(encoding="utf-8")
    )["questions"]
}

RT_300 = 8.314 * 300.0
RT_298 = 8.314 * 298.0
ALT_CONFORMER_WEIGHT = math.exp(-3500.0 / RT_300)

EXPECTED_ALTERNATES: dict[str, float] = {
    "organic-chemistry-5:histidine-fraction": 100.0 / (1.0 + 10.0 ** (7.4 - 6.5)),
    "organic-chemistry-5:lysine-unprotonated": 100.0 / (1.0 + 10.0 ** (10.0 - 7.4)),
    "organic-chemistry-5:steady-state-long-lived": 0.02 / (0.02 + math.log(2.0) / 8.0),
    "organic-chemistry-6:sn2-rate": 3.5e-3 * 0.20 * 0.30,
    "organic-chemistry-6:stereoisomers": float(2**4),
    "organic-chemistry-6:enantiomeric-excess": 100.0 * abs(15.6 / 24.0),
    "organic-chemistry-6:major-fraction": (100.0 + 64.0) / 2.0,
    "organic-chemistry-7:electron-budget": float(6 * 4 + 11 * 1 + 5 + 6),
    "organic-chemistry-7:unsaturation": (2 * 7 + 2 + 1 - 9) / 2.0,
    "organic-chemistry-7:proton-transfer": float(10 ** (7 - 4)),
    "organic-chemistry-7:base-fraction": (10.0 ** (7 - 5)) / (1.0 + 10.0 ** (7 - 5)),
    "organic-chemistry-8:conformer-weight": ALT_CONFORMER_WEIGHT,
    "organic-chemistry-8:degenerate-population": (2.0 * ALT_CONFORMER_WEIGHT)
    / (1.0 + 2.0 * ALT_CONFORMER_WEIGHT),
    "organic-chemistry-9:substitution-branch": 0.0045 / (0.0045 + 0.0015),
    "organic-chemistry-9:substrate-half": math.log(2.0) / 0.0060,
    "organic-chemistry-10:adduct-amount": 0.12 * (15.0 * 0.20) / (1.0 + 15.0 * 0.20),
    "organic-chemistry-10:hydrolysis-remaining": 0.200 * math.exp(-0.025 * 40.0),
    "organic-chemistry-11:proton-transfer": float(10 ** (23 - 19)),
    "organic-chemistry-12:integral-fraction": 2.0 / (2.0 + 3.0 + 3.0 + 2.0),
    "organic-chemistry-13:target-branch": 0.060 / (0.060 + 0.020),
    "organic-chemistry-15:limiting-product": min(0.85, 1.30),
    "organic-chemistry-16:complete-hydrogenation": 0.65 * 2.0,
    "organic-chemistry-21:rate-ratio": math.exp(7000.0 / RT_298),
}


def _format_response(value: float, unit: str) -> str:
    formatted = f"{int(value)}" if float(value).is_integer() and abs(value) >= 1 else f"{value:.12g}"
    return f"{formatted} {unit}".strip()


def test_organic_chemistry_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "organic-chemistry",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    snapshot = (ROOT / "docs/ORGANIC_CHEMISTRY_REVIEW_SNAPSHOT.md").read_text(
        encoding="utf-8"
    )
    prior_snapshot = (
        ROOT / "docs/ORGANIC_CHEMISTRY_REVIEW_SNAPSHOT-0.7.0.md"
    ).read_text(encoding="utf-8")

    assert actual["course_id"] == "organic-chemistry"
    assert actual["content_version"] == "0.8.0"
    assert (
        re.search(
            r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
        ).group(1)
        == actual["package_sha256"]
    )
    assert (
        re.search(r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot).group(1)
        == actual["manifest_sha256"]
    )
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
    ).groups() == (str(actual["file_count"]), f"{actual['archive_bytes']:,}")
    assert "`organic-chemistry` 0.7.0" in prior_snapshot
    assert (
        "c3590007082819f0a9221b5046f8e93cbed925a3575ee708630a920df2d25f94"
        in prior_snapshot
    )


def test_all_19_organic_chemistry_modules_have_balanced_katex_display_math():
    modules = sorted((COURSE / "modules").glob("*.md"))
    assert len(modules) == 19
    for path in modules:
        text = path.read_text(encoding="utf-8")
        no_code = re.sub(r"```[\s\S]*?```", "", text)
        display_delims = re.findall(r"\$\$", no_code)
        assert len(display_delims) % 2 == 0, f"Unbalanced $$ in {path.name}"
        display_blocks = re.findall(r"\$\$([\s\S]+?)\$\$", no_code)
        assert len(display_blocks) >= 4, (
            f"Expected >= 4 display KaTeX blocks in {path.name}, found {len(display_blocks)}"
        )

        no_display = re.sub(r"\$\$[\s\S]+?\$\$", "", no_code)
        inline_delims = re.findall(r"(?<!\\)\$", no_display)
        assert len(inline_delims) % 2 == 0, f"Unbalanced inline $ in {path.name}"
        inline_blocks = re.findall(r"(?<!\\)\$([^$\n]+?)(?<!\\)\$", no_display)
        assert len(inline_blocks) >= 1, f"Missing inline KaTeX in {path.name}"

        for leftover in (r"\\\[", r"\\\]", r"\\\(", r"\\\)"):
            assert not re.search(leftover, no_code), (
                f"Leftover {leftover} delimiter in {path.name}"
            )

        for block in display_blocks + inline_blocks:
            assert block.count("{") == block.count("}"), (
                f"Unbalanced braces in {path.name}: {block[:60]}"
            )
            assert "*" not in block, f"Raw asterisk in math block in {path.name}: {block[:60]}"


def test_seeded_randomization_inventory_meets_minimum_and_schema():
    randomized = [q for q in BANK.values() if "randomization" in q]
    assert len(randomized) >= 16
    assert {q["id"] for q in randomized} == set(EXPECTED_ALTERNATES)
    for question in randomized:
        cfg = question["randomization"]
        assert question["type"] == "numeric"
        assert cfg["seeded"] is True
        assert cfg["generator_id"] == "authored-variants-v1"
        assert [v["id"] for v in cfg["variants"]] == ["alternate-1"]


@pytest.mark.parametrize(
    "item_id,expected_alt",
    list(EXPECTED_ALTERNATES.items()),
    ids=list(EXPECTED_ALTERNATES),
)
def test_authored_alternate_variant_recomputes_and_grades(
    item_id: str, expected_alt: float
):
    question = BANK[item_id]
    base = resolve_variant(question, "base")
    alt = resolve_variant(question, "alternate-1")

    base_spec = base["solution_spec"]
    alt_spec = alt["solution_spec"]
    for key in ("unit", "unit_required", "significant_figures", "dimensions"):
        assert alt_spec[key] == base_spec[key], f"{item_id}: mismatched {key}"

    allowed = alt_spec["tolerance"] + abs(expected_alt) * alt_spec.get(
        "relative_tolerance", 0.0
    )
    assert abs(alt_spec["answer"] - expected_alt) <= allowed + 1e-12
    assert alt_spec["answer"] != base_spec["answer"]

    base_resp = _format_response(base_spec["answer"], base_spec["unit"])
    alt_resp = _format_response(expected_alt, alt_spec["unit"])

    assert grade(base, AttemptRequest(response=base_resp)).correct
    assert grade(alt, AttemptRequest(response=alt_resp)).correct
    # Reusing the base answer must not pass the alternate variant.
    assert not grade(alt, AttemptRequest(response=base_resp)).correct
