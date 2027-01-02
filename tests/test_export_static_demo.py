"""Unit tests for scripts/export_static_demo.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import export_static_demo as exporter  # noqa: E402


def _make_synthetic_content(root: Path) -> Path:
    content = root / "content"
    course_dir = content / "courses" / "demo-bio"
    (course_dir / "modules").mkdir(parents=True)
    (course_dir / "question-banks").mkdir(parents=True)
    (course_dir / "rubrics").mkdir(parents=True)
    (course_dir / "data").mkdir(parents=True)
    (content / "sources").mkdir(parents=True)
    (content / "bench" / "protocols").mkdir(parents=True)

    (course_dir / "data" / "replicates.csv").write_text(
        "condition,mean\ncontrol,10.5\n", encoding="utf-8"
    )
    (course_dir / "syllabus.md").write_text(
        "# Demo Bio\n\nSee [Lesson 1](modules/01-intro.md) and [Data](data/replicates.csv) and [Unserved](notes.json).\n",
        encoding="utf-8",
    )
    (course_dir / "modules" / "01-intro.md").write_text(
        "## Overview\n\nEnergy equation: $E = mc^2$. Download [CSV](../data/replicates.csv).\n",
        encoding="utf-8",
    )
    (course_dir / "course.json").write_text(
        json.dumps(
            {
                "id": "demo-bio",
                "title": "Demo Biology",
                "description": "Synthetic course fixture for static export testing.",
                "domain": "Life sciences",
                "level": "Foundations",
                "maturity": "partial",
                "version": "0.2.0",
                "license": "CC-BY-4.0",
                "syllabus": "syllabus.md",
                "practice_question_bank": "question-banks/practice.json",
                "retrieval_cards": "question-banks/retrieval-cards.json",
                "case_rubrics": "rubrics/case-studio.json",
                "learner_resources": ["data/replicates.csv"],
                "limitations": ["Synthetic fixture only."],
                "prerequisites": {
                    "course_ids": [],
                    "recommended_course_ids": [],
                    "concurrent_course_ids": [],
                    "knowledge": ["Basic algebra"],
                    "statement": "No formal prerequisites.",
                },
                "outcomes": [
                    {
                        "id": "demo-bio-outcome-1",
                        "description": "Explain basic concepts.",
                        "bloom": "understand",
                    }
                ],
                "lesson_objectives": [
                    {
                        "id": "demo-bio-1-obj-1",
                        "description": "Recall core definitions.",
                        "bloom": "remember",
                    }
                ],
                "modules": [
                    {
                        "id": "mod-1",
                        "title": "Foundations",
                        "source_ids": ["src-1"],
                        "lessons": [
                            {
                                "id": "demo-bio-1",
                                "title": "Intro Lesson",
                                "reading": "modules/01-intro.md",
                                "objectives": ["demo-bio-1-obj-1"],
                                "worked_example": "Compute 2 + 2 = 4.",
                                "question_ids": ["q-choice", "q-num", "q-hidden"],
                                "card_ids": ["c-1"],
                            }
                        ],
                    }
                ],
                "duration": {
                    "weeks": [
                        {
                            "week": 1,
                            "title": "Week 1",
                            "lesson_ids": ["demo-bio-1"],
                            "assessment_ids": ["demo-bio-1-practice"],
                        }
                    ]
                },
                "assessments": [
                    {
                        "id": "demo-bio-1-practice",
                        "title": "Week 1 Practice",
                        "type": "practice",
                        "mode": "practice",
                        "path": "question-banks/practice.json",
                        "question_ids": ["q-choice", "q-num"],
                        "objective_ids": ["demo-bio-1-obj-1"],
                        "points": 3,
                    }
                ],
                "review": {"status": "unreviewed"},
            }
        ),
        encoding="utf-8",
    )
    (course_dir / "question-banks" / "practice.json").write_text(
        json.dumps(
            {
                "course_id": "demo-bio",
                "questions": [
                    {
                        "id": "q-choice",
                        "type": "single_choice",
                        "visibility": "public-practice-authoring",
                        "prompt": "Pick option B.",
                        "options": ["Option A", "Option B"],
                        "points": 1,
                        "objective_ids": ["demo-bio-1-obj-1"],
                        "solution_spec": {"answer": 1},
                        "feedback": {
                            "hint": "Look closely at B.",
                            "lesson_ids": ["demo-bio-1"],
                        },
                    },
                    {
                        "id": "q-num",
                        "type": "numeric",
                        "visibility": "public-practice-authoring",
                        "prompt": "Compute concentration.",
                        "points": 2,
                        "objective_ids": ["demo-bio-1-obj-1"],
                        "solution_spec": {
                            "answer": 5.0,
                            "unit": "mM",
                            "unit_required": True,
                            "tolerance": 0.1,
                            "significant_figures": 2,
                        },
                        "feedback": {"lesson_ids": ["demo-bio-1"]},
                    },
                    {
                        "id": "q-hidden",
                        "type": "single_choice",
                        "visibility": "restricted-exam",
                        "prompt": "Must never be exported.",
                        "options": ["X", "Y"],
                        "points": 1,
                        "objective_ids": [],
                        "solution_spec": {"answer": 0},
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    (course_dir / "question-banks" / "retrieval-cards.json").write_text(
        json.dumps(
            {
                "course_id": "demo-bio",
                "cards": [
                    {
                        "id": "c-1",
                        "lesson_id": "demo-bio-1",
                        "front": "What is ATP?",
                        "back": "Adenosine triphosphate.",
                        "objective_ids": ["demo-bio-1-obj-1"],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (course_dir / "rubrics" / "case-studio.json").write_text(
        json.dumps(
            {
                "course_id": "demo-bio",
                "cases": [
                    {
                        "id": "case-1",
                        "prompt": "Evaluate a synthetic replicate table.",
                        "mode": "self-assessment",
                        "objective_ids": ["demo-bio-1-obj-1"],
                        "rubric": [
                            {
                                "id": "crit-1",
                                "criterion": "Identifies replicate variance clearly.",
                                "points": 0,
                            }
                        ],
                        "limitations": ["Self-check only."],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (content / "curriculum-map.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "description": "Synthetic curriculum",
                "catalog_only": [],
                "pathways": [],
                "alignment_maps": [],
                "degree_tracks": [],
            }
        ),
        encoding="utf-8",
    )
    (content / "sources" / "registry.json").write_text(
        json.dumps(
            {
                "sources": [
                    {
                        "id": "src-1",
                        "title": "Synthetic Reference",
                        "url": "https://example.invalid/ref",
                        "institution": "Open",
                        "license": "CC-BY-4.0",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    (content / "bench" / "protocols" / "demo-bench.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "id": "demo-bench",
                "version": "0.1.0",
                "title": "Demo Bench Protocol",
                "layer": 0,
                "summary": "Synthetic bench protocol.",
                "scenario": "Run a synthetic calibration step.",
                "guided_steps": ["Step 1: measure."],
                "parameters": [
                    {
                        "name": "target_ul",
                        "value": 100,
                        "unit": "µL",
                        "label": "Target volume",
                        "source": {"kind": "simulation-typical"},
                    }
                ],
                "actions": [
                    {"name": "measure", "label": "Measure", "params": []},
                    {"name": "submit_report", "label": "Submit", "params": []},
                ],
                "checkpoints": [
                    {
                        "id": "cp-1",
                        "severity": "critical",
                        "description": "Complete measurement.",
                        "rationale": "Verification requires a measurement.",
                        "source": {"kind": "simulation-typical"},
                    }
                ],
                "sources": [{"source_id": "src-1", "use": "Reference"}],
                "limitations": ["Synthetic only."],
            }
        ),
        encoding="utf-8",
    )
    return content


def test_export_static_demo_roundtrip_and_determinism(tmp_path: Path) -> None:
    content_root = _make_synthetic_content(tmp_path)
    out_dir = tmp_path / "demo-data"

    rc = exporter.main(
        [
            "--content-root",
            str(content_root),
            "--output",
            str(out_dir),
            "--bench-models-dir",
            str(tmp_path / "no-models"),
        ]
    )
    assert rc == 0

    # Deterministic check mode must pass immediately.
    assert (
        exporter.main(
            [
                "--content-root",
                str(content_root),
                "--output",
                str(out_dir),
                "--bench-models-dir",
                str(tmp_path / "no-models"),
                "--check",
            ]
        )
        == 0
    )

    manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["counts"]["courses"] == 1
    assert manifest["counts"]["lessons"] == 1
    assert manifest["counts"]["questions"] == 2  # restricted question excluded
    assert manifest["counts"]["bench_protocols"] == 1
    assert manifest["counts"]["resources"] == 1

    # Verify per-course lazy chunk contents and link rewriting.
    chunk = json.loads(
        (out_dir / "courses" / "demo-bio.json").read_text(encoding="utf-8")
    )
    assert "q-hidden" not in chunk["questions"]
    assert "q-hidden" not in chunk["grading_keys"]
    assert chunk["questions"]["q-num"]["unit_required"] is True
    assert "#/course/demo-bio/lesson/demo-bio-1" in chunk["course"]["syllabus_markdown"]
    assert (
        "__DEMO_RESOURCE__/demo-bio/data/replicates.csv"
        in chunk["course"]["syllabus_markdown"]
    )
    assert "notes.json" not in chunk["course"]["syllabus_markdown"]
    assert (out_dir / "resources" / "demo-bio" / "data" / "replicates.csv").is_file()

    # Security boundary: zero forbidden markers across every exported file.
    for path in out_dir.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for marker in exporter.FORBIDDEN_BUNDLE_MARKERS:
                assert marker not in text, f"Forbidden marker {marker} in {path}"

    # Drift detection: tampering with a file causes --check to fail.
    (out_dir / "sources.json").write_text("[]\n", encoding="utf-8")
    assert (
        exporter.main(
            [
                "--content-root",
                str(content_root),
                "--output",
                str(out_dir),
                "--bench-models-dir",
                str(tmp_path / "no-models"),
                "--check",
            ]
        )
        == 1
    )


def test_real_repo_export_produces_compact_catalog_and_all_courses(
    tmp_path: Path,
) -> None:
    out_dir = tmp_path / "real-demo-data"
    rc = exporter.main(
        [
            "--content-root",
            str(ROOT / "content"),
            "--output",
            str(out_dir),
            "--bench-models-dir",
            str(ROOT / "backend" / "courselab" / "bench"),
        ]
    )
    assert rc == 0
    assert (
        exporter.main(
            [
                "--content-root",
                str(ROOT / "content"),
                "--output",
                str(out_dir),
                "--bench-models-dir",
                str(ROOT / "backend" / "courselab" / "bench"),
                "--check",
            ]
        )
        == 0
    )

    manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["counts"]["courses"] >= 106
    assert manifest["counts"]["bench_protocols"] >= 47
    # Initial catalog payload stays compact (< 1.5 MB uncompressed vs ~70 MB full content).
    catalog_size = (out_dir / "catalog.json").stat().st_size
    assert catalog_size < 1_500_000

    # Verify authentic initial panels exported from pure-stdlib bench models.
    pipette = json.loads(
        (
            out_dir
            / "bench"
            / "protocols"
            / "micropipette-gravimetric-verification.json"
        ).read_text(encoding="utf-8")
    )
    assert pipette["has_dedicated_engine"] is True
    assert any(panel["title"] == "Pipette" for panel in pipette["initial_panels"])

    shielding = json.loads(
        (
            out_dir
            / "bench"
            / "protocols"
            / "synthetic-radiation-shielding-interlock-audit.json"
        ).read_text(encoding="utf-8")
    )
    assert any(
        panel["title"] == "Synthetic test-bay status"
        for panel in shielding["initial_panels"]
    )
