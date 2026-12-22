"""Ensure the Geroscience review target matches its public archive, KaTeX parity, and 0.13.0 variants."""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

import pytest
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/geroscience"
SNAPSHOT_012_SHA256 = (
    "6b2bb888e63df813fe87d50e16a17c9629c6a0289e19cb7baddcffb01a83ed09"
)


def test_geroscience_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "geroscience",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    snapshot = (ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT.md").read_text(
        encoding="utf-8"
    )

    assert actual["course_id"] == "geroscience"
    assert actual["content_version"] == "0.13.0"
    assert re.search(
        r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
    ).group(1) == actual["package_sha256"]
    assert re.search(
        r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
    ).group(1) == actual["manifest_sha256"]
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
    ).groups() == (str(actual["file_count"]), f"{actual['archive_bytes']:,}")

    # Prior 0.12.0 review snapshot is archived verbatim alongside 0.7.0..0.11.0.
    for ver in ("0.7.0", "0.8.0", "0.9.0", "0.10.0", "0.11.0", "0.12.0"):
        assert (ROOT / f"docs/GEROSCIENCE_REVIEW_SNAPSHOT-{ver}.md").is_file()
    snap_012 = ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.12.0.md"
    assert sha256(snap_012.read_bytes()).hexdigest() == SNAPSHOT_012_SHA256
    snap_012_text = snap_012.read_text(encoding="utf-8")
    assert "`geroscience` 0.12.0" in snap_012_text
    assert "8fcdf4391c68412ea8de0d97c9bd4a5292f716f2bf5fe22ea2d8900a27445968" in snap_012_text
    assert "86c76d23d9a2fc738a2a18c993a4afe179f7240d1f042d608c1e7a0a071f31c9" in snap_012_text


def test_geroscience_all_23_modules_have_balanced_katex_display_math():
    manifest = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
    assert manifest["version"] == "0.13.0"
    assert manifest["history"][-1]["version"] == "0.13.0"
    assert manifest["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert manifest["maturity"] == "partial"
    assert manifest["review"]["status"] == "unreviewed"
    assert manifest["grading_policy"]["mode"] == "formative-only"
    assert manifest["workload"]["estimated_total_hours"] is None

    modules = sorted((COURSE / "modules").glob("*.md"))
    assert len(modules) == 23

    forbidden_host = "/" + "workspace/"
    for path in modules:
        text = path.read_text(encoding="utf-8")
        assert forbidden_host not in text, path.name
        assert r"\[" not in text and r"\]" not in text, path.name
        dd_count = text.count("$$")
        assert dd_count >= 2 and dd_count % 2 == 0, (path.name, dd_count)
        blocks = re.findall(r"\$\$(.*?)\$\$", text, flags=re.S)
        assert len(blocks) >= 2, path.name
        for block in blocks:
            assert block.count("{") == block.count("}"), (path.name, block)
            assert not re.search(r"(?<!\^)\*", block), (path.name, block)
        stripped = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
        stripped = re.sub(r"`[^`]*`", "", stripped)
        assert stripped.count("$") % 2 == 0, path.name
        for inline in re.findall(r"\$([^$\n]+)\$", stripped):
            assert inline.count("{") == inline.count("}"), (path.name, inline)
            assert not re.search(r"(?<!\^)\*", inline), (path.name, inline)


def test_geroscience_013_seeded_numeric_variants_recalculated_and_graded():
    bank = json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))
    by_id = {q["id"]: q for q in bank["questions"]}

    randomized_numeric = [
        q
        for q in bank["questions"]
        if q["type"] == "numeric" and "randomization" in q
    ]
    assert len(randomized_numeric) >= 27
    assert len(randomized_numeric) == 31
    for q in randomized_numeric:
        assert q["randomization"]["seeded"] is True
        assert q["randomization"]["generator_id"] == "authored-variants-v1"

    # Independent Python recalculations for all 16 newly added 0.13.0 alternate-1 variants.
    expected_new_variants = {
        "geroscience-5:interval-death-probability": (47 - 35) / 47,
        "geroscience-5:doubling-time": math.log(2) / (math.log(0.096 / 0.012) / (38 - 20)),
        "geroscience-7:vaf-clone-size": 2 * 72 / 800,
        "geroscience-8:age-acceleration": 62 - (5 + 0.90 * 60),
        "geroscience-9:accumulation-rate": (1670 - 320) / (75 - 25),
        "geroscience-10:young-flux": 2.4 - 1.8,
        "geroscience-10:cells-above-threshold": 55 / 250 * 100,
        "geroscience-11:median-percent-change": (840 - 750) / 750 * 100,
        "geroscience-12:mean-scar-day1": sum([18, 21, 16, 20, 17]) / 5,
        "geroscience-13:sample-size-d05": math.ceil(2 * (1.96 + 0.84) ** 2 / (0.4**2)),
        "geroscience-13:multiplicity": 1 - (1 - 0.05) ** 8,
        "geroscience-14:nnt": 1 / (0.12 - 0.08),
        "geroscience-15:icc": (6**2) / (6**2 + 2**2),
        "geroscience-16:events-hr08": 4 * (1.96 + 0.8416) ** 2 / (math.log(0.75) ** 2),
        "geroscience-17:extrinsic-survival": math.exp(-0.25 * 6),
        "geroscience-17:baseline-lifetime-reproduction": 0.75 / (1 - 0.75),
    }

    for qid, expected_alt in expected_new_variants.items():
        item = by_id[qid]
        base = resolve_variant(item, "base")
        alt = resolve_variant(item, "alternate-1")

        base_spec = base["solution_spec"]
        alt_spec = alt["solution_spec"]
        for key in ("unit", "tolerance", "unit_required", "significant_figures", "dimensions"):
            assert alt_spec[key] == base_spec[key], (qid, key)
        assert alt["prompt"] != base["prompt"], qid
        assert alt_spec["answer"] != base_spec["answer"], qid
        assert alt_spec["answer"] == pytest.approx(expected_alt, abs=alt_spec["tolerance"]), qid

        for resolved in (base, alt):
            spec = resolved["solution_spec"]
            unit = spec["unit"]
            ok_resp = f"{spec['answer']} {unit}".strip() if spec["unit_required"] else str(spec["answer"])
            assert grade(resolved, AttemptRequest(response=ok_resp)).correct, (qid, ok_resp)
            bad_val = spec["answer"] + max(spec["tolerance"] * 10, 1.0)
            bad_resp = f"{bad_val} {unit}".strip() if spec["unit_required"] else str(bad_val)
            assert not grade(resolved, AttemptRequest(response=bad_resp)).correct, (qid, bad_resp)

