"""Ensure Statics & Materials 0.10.0 matches its archive, KaTeX parity, and seeded variants."""

from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import issue_variant_token, resolve_variant, verify_variant_token

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/statics-materials"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}

VARIANT_SECRET = b"0123456789abcdef0123456789abcdef"


def expected_alternate_variants() -> dict[str, tuple[float, str]]:
    """Independent first-principles recalculation for all 20 authored-variants-v1 numeric items."""
    return {
        "statics-materials-1:reaction-force": (300.0 * 2.0 / 5.0, "N"),
        "statics-materials-2:parallel-load-share": ((210.0 / (210.0 + 70.0)) * 48.0, "kN"),
        "statics-materials-3:bending-stress": (
            (640.0 * 0.040) / (0.040 * 0.080**3 / 12.0) / 1e6,
            "MPa",
        ),
        "statics-materials-3:torsion-stress": (
            16.0 * (25.0 * 1000.0) / (math.pi * 25.0**3),
            "MPa",
        ),
        "statics-materials-4:factor-of-safety": (360.0 / 120.0, ""),
        "statics-materials-5:second-moment": ((math.pi / 4.0) * (15.0**4 - 9.0**4), ""),
        "statics-materials-6:muscle-force": ((18.0 * 0.15 + 40.0 * 0.30) / 0.05, "N"),
        "statics-materials-7:notch-kt": (1.0 + 2.0 * math.sqrt(1.8 / 0.2), ""),
        "statics-materials-8:goodman-amplitude": (180.0 * (1.0 - 240.0 / 720.0), "MPa"),
        "statics-materials-9:critical-load": (
            (math.pi**2 * 2500.0 * (math.pi * 0.6**4 / 64.0)) / (6.0**2),
            "N",
        ),
        "statics-materials-10:mohr-radius": (math.hypot((110.0 - 30.0) / 2.0, 30.0), "MPa"),
        "statics-materials-10:von-mises": (
            math.sqrt(100.0**2 - 100.0 * (-20.0) + (-20.0) ** 2 + 3.0 * 40.0**2),
            "MPa",
        ),
        "statics-materials-11:central-deflection": (
            (3.0 * 30.0**3) / (48.0 * 2500.0 * (6.0 * 1.5**3 / 12.0)),
            "mm",
        ),
        "statics-materials-11:flexural-modulus": (
            (20.0**3 * 12.0) / (4.0 * 8.0 * 1.0**3),
            "MPa",
        ),
        "statics-materials-12:failure-probability": (
            1.0 - math.exp(-((90.0 / 120.0) ** 8)),
            "",
        ),
        "statics-materials-14:reactions": ((3.0 * 8.0) / 2.0, "kN"),
        "statics-materials-15:constrained-thermal-stress": (-200_000.0 * 12e-6 * 35.0, ""),
        "statics-materials-15:gap-thermal-stress": (
            -200_000.0 * (1500.0 * 12e-6 * 50.0 - 0.45) / 1500.0,
            "",
        ),
        "statics-materials-15:hoop-stress": (1.6 * 0.50 / 0.010, ""),
        "statics-materials-21:member-elongation": (
            (48_000.0 * 3.0) / (400e-6 * 200e9) * 1000.0,
            "",
        ),
    }


def _format_response(value: float, unit: str, significant_figures: int | None, unit_required: bool) -> str:
    if significant_figures == 3:
        number = f"{float(value):.3g}" if abs(value) >= 100 else f"{float(value):#.3g}"
    else:
        number = f"{float(value):.6g}"
    return f"{number} {unit}".strip() if unit_required else number


def test_statics_materials_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "statics-materials",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    snapshot = (ROOT / "docs/STATICS_MATERIALS_REVIEW_SNAPSHOT.md").read_text(encoding="utf-8")

    assert actual["course_id"] == "statics-materials"
    assert actual["content_version"] == "0.10.0"
    assert MANIFEST["version"] == "0.10.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert "`statics-materials` 0.10.0" in snapshot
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

    tools_dir = str(ROOT / "tools")
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    import course_review_evidence  # noqa: PLC0415

    packet = course_review_evidence.current_packet(ROOT, "statics-materials")
    assert packet["course_version"] == "0.10.0"
    assert packet["public_package_sha256"] == actual["package_sha256"]
    assert packet["manifest_sha256"] == actual["manifest_sha256"]


def test_archived_090_snapshot_is_preserved_verbatim():
    archive = ROOT / "docs/STATICS_MATERIALS_REVIEW_SNAPSHOT-0.9.0.md"
    current = ROOT / "docs/STATICS_MATERIALS_REVIEW_SNAPSHOT.md"
    text = archive.read_text(encoding="utf-8")
    assert (
        hashlib.sha256(archive.read_bytes()).hexdigest()
        == "bca3015b340731afe21712591246d693ec2830de0a91073e35db0e5e97f40147"
    )
    assert "`statics-materials` 0.9.0" in text
    assert "84f46a4e37d58fe7a5dc553aab56fb8e6c57cdb850d67fed19e9bb2776cb1375" in text
    assert "d5abf53b167d6ad750cba85b5d251fd036aa23eb661a51998854e0d9d31f4e40" in text
    assert "35 files, 605,042 bytes" in text
    assert "STATICS_MATERIALS_REVIEW_SNAPSHOT-0.9.0.md" in current.read_text(encoding="utf-8")


def test_all_21_modules_have_balanced_katex_display_math():
    module_files = sorted((COURSE / "modules").glob("*.md"))
    assert len(module_files) == 21
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    for path in module_files:
        text = path.read_text(encoding="utf-8")
        display_delims = re.findall(r"\$\$", text)
        assert len(display_delims) >= 4 and len(display_delims) % 2 == 0, path.name
        display_blocks = re.findall(r"\$\$([\s\S]*?)\$\$", text)
        assert len(display_blocks) >= 2, path.name
        assert all(block.strip() for block in display_blocks), path.name
        stripped = re.sub(r"\$\$[\s\S]*?\$\$", " ", text)
        inline_delims = re.findall(r"(?<!\\)\$", stripped)
        assert len(inline_delims) % 2 == 0, path.name
        assert not re.search(r"[A-Za-z0-9]\*[A-Za-z0-9]", text), path.name


def test_seeded_authored_variants_inventory():
    seeded_numeric = [
        q["id"]
        for q in BANK.values()
        if q["type"] == "numeric"
        and q.get("randomization", {}).get("seeded") is True
        and q.get("randomization", {}).get("generator_id") == "authored-variants-v1"
    ]
    expected = expected_alternate_variants()
    assert len(seeded_numeric) >= 16
    assert set(seeded_numeric) == set(expected)


@pytest.mark.parametrize("qid,expected", sorted(expected_alternate_variants().items()))
def test_alternate_variants_recompute_and_grade(qid: str, expected: tuple[float, str]):
    expected_value, expected_unit = expected
    question = BANK[qid]
    base_spec = question["solution_spec"]
    token, variant_id, issued = issue_variant_token(
        question,
        "statics-materials",
        "0.10.0",
        VARIANT_SECRET,
        preferred_variant_id="alternate-1",
    )
    assert variant_id == "alternate-1"
    verified, verified_id = verify_variant_token(
        question, "statics-materials", "0.10.0", token, VARIANT_SECRET
    )
    assert verified_id == "alternate-1"
    assert verified == resolve_variant(question, "alternate-1")

    spec = verified["solution_spec"]
    assert spec["unit"] == expected_unit == base_spec["unit"]
    assert spec["unit_required"] is base_spec["unit_required"]
    assert spec["significant_figures"] == base_spec["significant_figures"]
    assert spec["dimensions"] == base_spec["dimensions"]
    assert spec["answer"] == pytest.approx(expected_value, abs=spec["tolerance"])
    assert verified["prompt"] != question["prompt"]
    assert spec["answer"] != pytest.approx(base_spec["answer"], abs=1e-9)

    correct_resp = _format_response(
        expected_value, spec["unit"], spec["significant_figures"], spec["unit_required"]
    )
    assert grade(verified, AttemptRequest(response=correct_resp)).correct, (qid, correct_resp)

    wrong_value = expected_value * 1.45 + max(spec["tolerance"] * 6.0, 2.0)
    wrong_resp = _format_response(
        wrong_value, spec["unit"], spec["significant_figures"], spec["unit_required"]
    )
    assert not grade(verified, AttemptRequest(response=wrong_resp)).correct, (qid, wrong_resp)

    if spec["unit_required"]:
        bare = _format_response(expected_value, "", spec["significant_figures"], False)
        assert not grade(verified, AttemptRequest(response=bare)).correct, (qid, bare)
