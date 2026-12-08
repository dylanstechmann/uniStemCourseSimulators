"""Agriculture/habitat survey: independent keys, source links, synthetic ledgers and honest boundaries.

All 80 numeric answers are recomputed here from displayed inputs, independently of the
question-bank formulas. CSV residuals are also recomputed row by row. These are
agent-run structural/arithmetic checks, not scientific, engineering or owner review.
"""
from __future__ import annotations

import csv
import json
import re
from hashlib import sha256
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/agriculture-construction-habitats"
CID = "agriculture-construction-habitats"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {q["id"]: q for q in json.loads((COURSE / "question-banks/practice.json").read_text())["questions"]}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text())["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text())["cases"]
REGISTRY = {s["id"]: s for s in json.loads((ROOT / "content/sources/registry.json").read_text())["sources"]}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text())
LESSONS = [lesson for module in MANIFEST["modules"] for lesson in module["lessons"]]
READINGS = {lesson["id"]: (COURSE / lesson["reading"]).read_text(encoding="utf-8") for lesson in LESSONS}
OBJECTIVES = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
OUTCOMES = {o["id"] for o in MANIFEST["outcomes"]}


def load_csv(relative):
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def item_id(key):
    lesson, slug = key.split(":")
    return f"{CID}-{lesson}:{slug}"


# (independently recomputed answer, one independently recomputed misconception).
NUMERIC_KEYS = {
    "1:reclaimed-share": (32 / (18 + 32 + 50) * 100, 32 / 50 * 100),
    "1:production-area": (120 + 80 - 30, 120 + 80),
    "1:closing-water-stock": (240 + 60 - 180, 240 + 60),
    "2:dli-from-ppfd": (200 * 14 * 3600 / 1e6, 200 * 14 * 3600 / 1000),
    "2:ppfd-from-dli": (12e6 / (16 * 3600), 12e6 / (16 * 60)),
    "2:fixture-energy": (4 * 0.12 * 14, 4 * 0.12 * 14 * 60),
    "3:tank-closing-stock": (180 + 40 + 30 - 70, 180 + 40 - 70),
    "3:material-inventory": (12 - 3 - 4, 12 - 3),
    "3:sensor-mean": ((22 + 24 + 23) / 3, 22 + 24 + 23),
    "4:molecular-outcome-percent": (18 / 72 * 100, 18 / 72),
    "4:phenotype-percentage-points": ((14 / 60 - 6 / 60) * 100, 14 / 60 * 100 - 6),
    "4:excess-variant-count": (10 - 4, 10 + 4),
    "5:equal-support-reaction": (12 / 2, 12),
    "5:parallel-then-review": (max(3, 4) + 2, 3 + 4 + 2),
    "5:critical-path-duration": (max(2 + 5 + 3, 2 + 4 + 3), 2 + 4 + 3),
    "6:outage-critical-energy": (0.35 * 8, 0.35 * 8 * 60),
    "6:outage-water-stock": (150 + 0 + 12 - 30, 150 + 12),
    "6:recovery-share": (36 / (36 + 24) * 100, 36 / 24 * 100),
    "7:a03-energy-residual": (30 - (14.4 + 9.6 + 4.8), 30 - 14.4),
    "7:a03-water-residual": (138 + 30 + 40 - 50 - 156, 138 + 30 + 40 - 50),
    "7:outage-backup-total": (3.6 + 2.4, 3.6 * 2.4),
    "8:r02-rehearsal-dli": (220 * 14 * 3600 / 1e6, 220 * 14 * 3600 / 1000),
    "8:r03-closing-water": (90 + 20 + 28 - 46, 90 + 20 + 28),
    "8:r04-outage-energy": (0.30 * 6, 0.30 * 6 * 60),
    "9:o01-unserved-energy": (0.40 * 6 - min(3.0, min(0.40, 0.25) * 6), 0.40 * 6 - 0.25),
    "9:o02-unserved-energy": (0.50 * 8 - min(2.0, min(0.50, 0.60) * 8), 0.50 * 8 - 0.60 * 8),
    "9:o03-remaining-storage": (3.0 - min(3.0, min(0.30, 0.75) * 4), 3.0 - 0.75 * 4),
    "10:s01-i2-energy-end": (14.5 + 8 - (25 * 0.10 + 6 + 2), 14.5 + 8 - (25 * 0.10 + 6)),
    "10:s02-total-unserved": (2 * 1.0 + 2 * 1.0 + 1 * 1.0, 2 + 2),
    "10:s02-i3-water-end": (23 + 6 - 20, 23 + 6),
    "11:s02-i2-food-served": (min(4, (1.0 + 3.0 - 20 * 0.10) / 1.0), 4),
    "11:s02-i2-spares-unserved": (2 - min(2, max(0, 1.0 + 3.0 - 20 * 0.10 - 4 * 1.0)), 0),
    "11:s01-i3-storage-end": (12 + 6 - (20 * 0.10 + 5 + 2), 12 + 6 - (2 + 5)),
    "12:campaign-total": (36 + 15 * 2.4, 36 + 15 * 2.4 * 24),
    "12:construction-break-even-days": (36 / 2.4, 36 / 2.4 / 24),
    "12:amortized-construction-share": (36 / 30, 36 / 30 * 24),
    "13:habitat-stress-daily-unserved": (787.515 / 6, 787.515 / 144),
    "13:equipment-daily-operating": (52.799999 / 7, 52.799999 / 7 / 24),
    "13:farm-declared-record-days": (3 - 1, 3),
    "13:drone-mean-interfix-gap": (12 / 9, 12 / 10),
    "14:dispatch-delivered": (min(3.5 + 0.0 + 2.0, 6.0), 6.0),
    "14:dispatch-spill": (max(0, 6.0 + 5.0 + 0.0 - 1.0 - 8.0), 6.0 + 5.0 + 0.0 - 1.0),
    "14:water-shortfall": (9 - min(4 + 2 + 1, 9), 9 - (4 + 2)),
    "14:water-closing": (min(12, 4 + 1 + 8 - 4), 4 + 1 + 8),
    "15:critical-path-days": (3 + 4 + 3 + 2 + 2 + 4 + 2 + 3 + 2, 3 + 4 + 3 + 2 + 2 + 4 + 2 + 3),
    "15:dependency-levels": (9, 15),
    "15:bg011-earliest-finish": (4 + max(13, 14), 4 + 13),
    "15:eligible-fabrication-count": (0, 15),
    "16:electricity-net-deficit": (144 - 982.747419, 982.747419 - 144),
    "16:deficit-resource-count": (6, 7),
    "16:water-net-balance": (48 - 216.8884, 216.8884 - 48),
    "16:operational-not-assessed-electricity": (4 - 3, 4),
    "17:mars-oxygen-net": (1.65 - 1.680005, 1.680005 - 1.65),
    "17:earth-crew-hours-net": (144 - 50.599524, 50.599524 - 144),
    "17:mars-electricity-modules": (8, 7),
    "17:satellite-not-applicable-repos": (14 - 0 - 3, 3),
    "18:florida-automation-percent": (56.75 / 84.75 * 100, 28 / 84.75 * 100),
    "18:earth-subsurface-humanoid-excess": (27.25 - 24.581718, 24.581718 - 27.25),
    "18:humanoid-gap-overlap-hours": (375.1875 - 330.1875, 375.1875),
    "18:top-humanoid-gap-hours": (152.1875, 81),
    "19:radiator-area-ratio": ((86.478916 - 45.953428) / 45.953428 * 100, 45.953428),
    "19:propellant-mass-tsiolkovsky": (586761.155423 - 139860.0, 586761.155423),
    "19:shielding-mass-areal-density": (281486.701762 - 70371.67544, 281486.701762),
    "19:fleet-relief-automation-gain": ((0.808126 - 0.697274) * 100, 80.8126),
    "20:targeted-relief-charging-savings": ((588 - 210) / 588 * 100, 210 / 588 * 100),
    "20:florida-compound-midday-share": (31.351548 / 78 * 100, 43.351548 / 78 * 100),
    "20:deep-space-thermal-delta": (15.651524 - 15.360326, 15.360326),
    "20:fabrication-bay-displacement": (77.652354 - 29.652354, 77.652354),
    "21:passive-radiator-mass-delta": ((69.630994 - 50) * 10, 69.630994),
    "21:o2-breakeven-and-stoich-ceiling": ((1 - (2400 / 258.116556) / 20.16) * 100, 83.095825),
    "21:bus-closure-led-and-dehum-share": ((37.677582 - 34.372782) / 37.677582 * 100, 37.959039),
    "21:stationary-first-charging-and-florida-rop": (693 - 591, 591),
    "22:ppa-o2-closure-law": (1 / (2 - 0.75) * 100, 75.0),
    "22:solid-carbon-and-non-co2-makeup": (1131.818699 - 901.572941, 901.572941),
    "22:transient-bus-li-ion-reduction": ((1 - 14225.861431 / 104915.722958) * 100, 14.225861),
    "22:florida-multiday-storm-and-prefill": (52.386762 * 0.3, 52.386762),
    "23:warm-environment-mean-yield": (41.75, 39.0),
    "23:warm-water-intensity-change": (15.0984, 143.5897),
    "23:marker-warm-yield-contrast": (-6.5, 6.5),
    "23:l2-nitrogen-intensity-reduction": (4.2849, 31.7964),
}


def test_structure_assessment_and_generated_schemas():
    assert (MANIFEST["version"], MANIFEST["maturity"], MANIFEST["review"]["status"]) == ("0.16.0", "partial", "unreviewed")
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert len(MANIFEST["modules"]) == 16 and len(LESSONS) == 23
    assert [len(m["lessons"]) for m in MANIFEST["modules"]] == [1, 1, 1, 2, 1, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    assert len(BANK) == 138 and len(CARDS) == 69 and len(CASES) == 6
    assert sum(q["points"] for q in BANK.values()) == 161
    assert len([case for case in CASES if ":project-m" in case["id"]]) == 5
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    scheduled = [lid for week in MANIFEST["duration"]["weeks"] for lid in week["lesson_ids"]]
    assert sorted(scheduled) == sorted(lesson["id"] for lesson in LESSONS)
    expected_lesson_ids = [f"{CID}-{number}" for number in (1, 2, 3, 4, 23, 5, 6, 7)] + [f"{CID}-9", f"{CID}-project-guide", f"{CID}-10", f"{CID}-11", f"{CID}-12", f"{CID}-13", f"{CID}-14", f"{CID}-15", f"{CID}-16", f"{CID}-17", f"{CID}-18", f"{CID}-19", f"{CID}-20", f"{CID}-21", f"{CID}-22"]
    assert [lesson["id"] for lesson in LESSONS] == expected_lesson_ids
    for lesson in LESSONS:
        assert len(lesson["objectives"]) == (4 if lesson["id"] == f"{CID}-23" else 3) and len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    for lesson in LESSONS:
        assessment_id = (
            f"{CID}-project-rehearsal-practice"
            if lesson["id"] == f"{CID}-project-guide"
            else f"{lesson['id']}-practice"
        )
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == assessment_id)
        assert assessment["mode"] == "practice" and assessment["points"] == 7
        assert set(assessment["question_ids"]) == set(lesson["question_ids"])
        outcome_ids = {oid for oid in lesson["objectives"] for oid in OBJECTIVES[oid]["course_outcome_ids"]}
        assert set(assessment["objective_ids"]) == {*lesson["objectives"], *outcome_ids}
    mapped = {oid for a in MANIFEST["assessments"] for oid in a["objective_ids"]}
    assert set(OBJECTIVES) <= mapped and OUTCOMES <= mapped
    practised = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert practised == set(OBJECTIVES)
    for schema, value in [
        ("course.schema.json", MANIFEST),
        ("question-bank.schema.json", {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())}),
        ("curriculum-map.schema.json", CURRICULUM),
        ("source.schema.json", {"schema_version": "1.0", "sources": list(REGISTRY.values())}),
    ]:
        schema_path = ROOT / "content/schemas" / schema
        question_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text())
        registry = Registry().with_resource(
            "urn:uni-stem-course-simulators:schema:question:1.0",
            Resource.from_contents(question_schema),
        )
        validator = jsonschema.Draft202012Validator(json.loads(schema_path.read_text()), registry=registry)
        validator.validate(value)


def test_every_objective_has_cards_and_original_practice_provenance():
    card_objectives = {oid for card in CARDS for oid in card["objective_ids"]}
    assert card_objectives == set(OBJECTIVES)
    for card in CARDS:
        assert card["lesson_id"] in READINGS and card["license"] == "CC-BY-4.0"
    for item in BANK.values():
        assert item["visibility"] == "public-practice-authoring"
        assert item["provenance"]["kind"] == "original"
        assert "synthetic" in item["provenance"]["modifications"][0]
        assert "no external problem, code or dataset imported" in item["provenance"]["modifications"][0]


def test_all_numeric_keys_are_independently_recomputed_and_executable():
    numeric = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert numeric == {item_id(key) for key in NUMERIC_KEYS}
    assert len(numeric) == 80
    for key, (expected, wrong) in NUMERIC_KEYS.items():
        item = BANK[item_id(key)]
        resolved = resolve_variant(item, "base") if item.get("randomization") is not None else item
        spec = resolved["solution_spec"]
        assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-9), key
        assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
        assert resolved["prompt"].endswith("Enter the number only.")
        assert grade(resolved, AttemptRequest(response=str(spec["answer"]))).correct, key
        assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, key


def test_choice_keys_and_partial_credit_are_executable():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            accepted = [i for i in range(len(item["options"])) if grade(item, AttemptRequest(response=str(i))).correct]
            assert accepted == [item["solution_spec"]["answer"]], qid
        elif item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in key)
            assert item["points"] == 2
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0


def test_source_registry_links_identifiers_and_prerequisite_mappings():
    expected = {
        "mit-ocw-1-74-fall-2020", "mit-ocw-1-040-spring-2004",
        "usda-nrcs-urban-agriculture-subpart-t-2024", "nasa-eclss",
        "zong-2017-plant-cbe", "zong-2017-plant-cbe-correction-2025", "jin-2019-rice-base-editor-off-target",
        "owner-rural-florida-agriculture", "owner-iran-vertical-agriculture",
        "owner-open-construction-equipment", "owner-habitat-resource-sandbox",
        "owner-base-editing-evidence",
    }
    for sid in expected:
        source = REGISTRY[sid]
        assert source["url"].startswith("https://") and source["reuse_mode"] == "link-only-reference"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        expected_courses = ([CID, "materials-engineering-fabrication", "robotics"] if sid == "owner-open-construction-equipment" else ([CID, "chemical-process-design-scale-up", "robotics"] if sid == "owner-habitat-resource-sandbox" else ([CID, "chemical-process-design-scale-up"] if sid == "owner-rural-florida-agriculture" else ([CID, "genetics"] if sid == "owner-base-editing-evidence" else [CID]))))
        assert source["mapped_courses"] == expected_courses and source["imported_assets"] == []
        assert source["mapped_modules"]
    assert REGISTRY["zong-2017-plant-cbe"]["version"].endswith("DOI 10.1038/nbt.3811; PMID 28244994")
    assert REGISTRY["zong-2017-plant-cbe-correction-2025"]["version"].endswith("DOI 10.1038/s41587-025-02671-3; PMID 40275090")
    assert REGISTRY["jin-2019-rice-base-editor-off-target"]["version"].endswith("DOI 10.1126/science.aaw7166; PMID 30819931")
    assert REGISTRY["owner-iran-vertical-agriculture"]["title"].endswith("iran_vertical_agriculture")
    assert REGISTRY["owner-iran-vertical-agriculture"]["url"].endswith("/iran-vertical-agriculture")
    for sid, module in [("genetics-703", 4), ("biochemistry", 4), ("mechanics", 5)]:
        assert CID in REGISTRY[sid]["mapped_courses"]
        assert f"{CID}-module-{module}" in REGISTRY[sid]["mapped_modules"]
    for sid in ("owner-follow-me-drone-agent", "owner-humanoid-robotics", "owner-aerial-workload-study"):
        source = REGISTRY[sid]
        assert source["url"].startswith("https://") and source["reuse_mode"] == "link-only-reference"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        expected_courses = (
            [CID, "materials-engineering-fabrication"]
            if sid == "owner-follow-me-drone-agent"
            else [CID]
        )
        assert source["mapped_courses"] == expected_courses and source["imported_assets"] == []
        expected_modules = (
            [f"{CID}-module-7", "materials-engineering-fabrication-module-7", f"{CID}-module-12", f"{CID}-module-13", f"{CID}-module-14", f"{CID}-module-15", f"{CID}-module-16"]
            if sid == "owner-follow-me-drone-agent"
            else (
                [f"{CID}-module-7", f"{CID}-module-9", f"{CID}-module-12", f"{CID}-module-13", f"{CID}-module-14", f"{CID}-module-15", f"{CID}-module-16"]
                if sid == "owner-humanoid-robotics"
                else [f"{CID}-module-7", f"{CID}-module-12", f"{CID}-module-13", f"{CID}-module-14", f"{CID}-module-15", f"{CID}-module-16"]
            )
        )
        assert source["mapped_modules"] == expected_modules
    assert REGISTRY["owner-aerial-workload-study"]["url"] == "https://github.com/dylanstechmann/aerial-workload-study"
    assert f"{CID}-module-7" in REGISTRY["owner-rural-florida-agriculture"]["mapped_modules"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["genetics", "biochemistry", "physics-mechanics"]
    mapping = json.loads((COURSE / "source-map.json").read_text())
    assert len(mapping["modules"]) == 16 and all(m["original_content"] for m in mapping["modules"])
    assert all("no source prose, figure, table, code, protocol or dataset imported" in m["modifications"][0] for m in mapping["modules"])


def test_agriculture_pathway_discovers_course():
    assert len(CURRICULUM["pathways"]) == 10
    pathway = next(p for p in CURRICULUM["pathways"] if p["id"] == "agriculture-construction-habitat-systems")
    assert pathway["id"] == "agriculture-construction-habitat-systems"
    assert CID in pathway["course_ids"]
    assert {"genetics", "biochemistry", "physics-mechanics"} <= set(pathway["course_ids"])


def test_synthetic_audit_csv_and_every_residual():
    rows = load_csv("labs/habitat-audit.csv")
    assert len(rows) == 6 and len({r["record_id"] for r in rows}) == 6
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    expected = {"A01": (0, 0), "A02": (0, 0), "A03": (1.2, 2), "A04": (0, 0), "A05": (0, 0), "A06": (0, 0)}
    for row in rows:
        def value(key):
            return float(row[key])
        energy = value("grid_kwh") + value("backup_kwh") - value("lighting_kwh") - value("climate_kwh") - value("pumps_controls_kwh")
        water = value("water_start_l") + value("water_input_l") + value("water_recovered_l") - value("water_consumed_l") - value("water_end_l")
        assert (energy, water) == pytest.approx(expected[row["record_id"]], abs=1e-9)
    assert next(r for r in rows if r["record_id"] == "A04")["temperature_status"] == "missing"
    assert [r["record_id"] for r in rows if r["human_gate"] == "unresolved"] == ["A03", "A04"]
    assert sum(float(r["backup_kwh"]) for r in rows if r["record_id"] in {"A02", "A05"}) == pytest.approx(6.0)


def test_synthetic_project_csv_recomputes_all_rehearsal_rows():
    rows = load_csv("assignments/habitat-project-rehearsal.csv")
    assert len(rows) == 4 and all(r["data_status"] == "synthetic-original" for r in rows)
    expected_dli = [7.776, 11.088, 11.52, 5.76]
    expected_water = [100, 110, 92, 96]
    expected_outage = [1.0, 1.5, 1.96, 1.8]
    for index, row in enumerate(rows):
        def value(key):
            return float(row[key])
        dli = value("ppfd_umol_m2_s") * value("photoperiod_h") * 3600 / 1e6
        water = value("water_start_l") + value("water_input_l") + value("water_recovered_l") - value("water_consumed_l")
        outage = value("critical_load_kw") * value("outage_h")
        assert dli == pytest.approx(expected_dli[index], abs=1e-9)
        assert water == pytest.approx(expected_water[index], abs=1e-9)
        assert outage == pytest.approx(expected_outage[index], abs=1e-9)
        assert value("fixture_kw") * value("photoperiod_h") > 0
        assert value("predecessor_days") + value("review_days") > 0


def test_original_substantive_readings_have_explicit_honest_boundaries():
    assert len(READINGS) == 23
    for lid, text in READINGS.items():
        assert len(text.split()) >= 400, lid
        assert "synthetic" in text.lower(), lid
        assert "unreviewed" in text and "formative-only" in text, lid
    assert "DOI 10.1038/nbt.3811, PMID 28244994" in READINGS[f"{CID}-4"]
    assert "DOI 10.1038/s41587-025-02671-3, PMID 40275090" in READINGS[f"{CID}-4"]
    assert "DOI 10.1126/science.aaw7166, PMID 30819931" in READINGS[f"{CID}-4"]
    assert "not a life-support design" in READINGS[f"{CID}-6"]
    assert "do not pool" in READINGS[f"{CID}-7"].lower()
    assert "zero-point" in READINGS[f"{CID}-project-guide"]
    limitations = " ".join(MANIFEST["limitations"])
    assert "Of the 80 numerical answers, 0 require units, 0 check significant figures and 0 check dimensions." in limitations
    assert "not independent replicates" in limitations


def test_no_operational_editing_nutrient_construction_or_life_support_protocol():
    combined = "\n".join(p.read_text(encoding="utf-8") for p in COURSE.rglob("*") if p.is_file()).lower()
    forbidden = [
        r"\bsg\s*[- ]?rna\b", r"\bprotospacer\b", r"\bagrobacterium\b", r"\bcallus\b",
        r"\bpeg-mediated\b", r"\bpam\s+sequence\b", r"\bguide\s+rna\b", r"\btarget\s+sequence\b",
        r"\bediting window\b", r"\btransformation protocol\b", r"\btissue[- ]culture protocol\b",
        r"\b\d+(?:\.\d+)?\s*mg\s*/\s*l\b", r"\b\d+(?:\.\d+)?\s*mm\b",
        r"\brebar\b", r"\bformwork\b", r"\bweld(?:ing)?\b", r"\btorque\s+setting\b",
        r"\bcertified\s+habitable\b", r"\bsafe\s+for\s+human\s+occupancy\b", r"\bself-sufficient\s+habitat\b",
    ]
    assert not {pattern: re.findall(pattern, combined) for pattern in forbidden if re.search(pattern, combined)}
    assert "no guide/target design" in combined
    assert "no nutrient formulation" in combined
    assert "no real construction instructions" in combined
    assert "not independent replicates" in combined


def test_site_comparison_resource_fixture_and_course_links():
    repository = ContentRepository(ROOT / "content")
    course_resource = "labs/site-comparison.csv"
    payload = repository.learner_resource(CID, course_resource)
    assert payload == (COURSE / course_resource).read_bytes()

    lab = repository.lesson(CID, f"{CID}-7").markdown
    replay = repository.lesson("programming", "programming-8").markdown
    pairing = repository.lesson("statistics", "statistics-9").markdown
    assert f"/api/v1/courses/{CID}/resources/{course_resource}" in lab
    assert "#/course/programming/lesson/programming-8" in lab
    assert "#/course/statistics/lesson/statistics-9" in lab
    assert f"#/course/{CID}/lesson/{CID}-7" in replay
    assert f"#/course/{CID}/lesson/{CID}-7" in pairing
    assert sha256(payload).hexdigest() in replay

    rows = load_csv(course_resource)
    assert {(row["site"], row["start_h"]) for row in rows} == {
        (site, hour) for site in ("earth", "moon", "mars") for hour in ("0", "6", "12")
    }
    assert len(rows) == 9
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    missing, = [row for row in rows if row["temperature_status"] == "missing"]
    assert (missing["site"], missing["end_h"]) == ("moon", "12")


def test_cross_ledger_reconciliation_worksheet_and_lab():
    rows = load_csv("labs/cross-ledger-reconciliation.csv")
    assert len(rows) == 8 and len({row["stream_id"] for row in rows}) == 8
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    by_id = {row["stream_id"]: row for row in rows}
    assert by_id["S2"]["missing_records"] == "1" and by_id["S2"]["headline_total"] == "3"
    assert by_id["S2"]["readiness_state"] == "incomplete-totals"
    assert (by_id["S3"]["window_value"], by_id["S3"]["window_unit"]) == ("6", "days")
    assert float(by_id["S4"]["headline_total"]) == pytest.approx(787.515)
    assert by_id["S4"]["readiness_state"] == "fail-closed-rejected"
    assert (by_id["S5"]["gates_total"], by_id["S5"]["gates_resolved"]) == ("15", "0")
    assert by_id["S5"]["readiness_state"] == "gates-unresolved"
    for sid in ("S6", "S7"):
        assert by_id[sid]["headline_total"] == "10" and by_id[sid]["skipped_points"] == "2"
        assert by_id[sid]["coverage_confirmed"] == "false"
    assert (by_id["S6"]["window_value"], by_id["S7"]["window_value"]) == ("11", "12")
    assert by_id["S8"]["readiness_state"] == "fabrication-blocked"

    lab = READINGS[f"{CID}-13"]
    for fragment in (
        "no join",
        "missing rather than empty",
        "cannot localize a gap",
        "coverage-unconfirmed",
        "rejected fail-closed",
        "fifteen unresolved human gates",
        "symbolic only",
        "evidence at most",
    ):
        assert fragment in lab, fragment
    assert "131.2525" in lab and "7.542857" in lab
    assert sha256((COURSE / "labs/cross-ledger-reconciliation.csv").read_bytes()).hexdigest() == "aadce82df65b1be696c14072d2da99b8805f1c62572c2cac213c29c3af3c61de"
    assert sha256((COURSE / "modules/08-recurring-operating-energy-and-one-time-construction-energy.md").read_bytes()).hexdigest() == "54da7b063520bf3c37d85a6b61992c593394024fea69e519995c16b84db9ef9c"
    for fragment in (
        "partial version 0.6.1;",
        "gap-cluster-01",
        "gap-spread-01",
        "evidence_recorded",
        "acknowledged_in_simulation",
        "unconfirmed",
        "eligible_inert_custody_receipt",
        "https://github.com/dylanstechmann/aerial-workload-study",
    ):
        assert fragment in lab, fragment
    q_cov = BANK[f"{CID}-13:coverage-gap-unlocated"]
    q_ev = BANK[f"{CID}-13:evidence-not-readiness"]
    assert "acknowledged_in_simulation" in q_cov["prompt"] and "eligible_inert_custody_receipt" in q_cov["prompt"]
    assert "evidence_recorded: false" in q_cov["prompt"] and "unconfirmed" in q_cov["options"][q_cov["solution_spec"]["answer"]]
    assert "acknowledged_in_simulation" in q_ev["options"][0] and "eligible_inert_custody_receipt" in q_ev["options"][2]
    assert "unconfirmed" in q_ev["options"][3] and "evidence_recorded: false" in q_ev["options"][3]
    cards_by_id = {card["id"]: card for card in CARDS}
    assert "acknowledged_in_simulation" in cards_by_id[f"{CID}-13-card-2"]["back"]
    assert "unconfirmed" in cards_by_id[f"{CID}-13-card-2"]["back"]
    assert "eligible_inert_custody_receipt" in cards_by_id[f"{CID}-13-card-3"]["back"]


@pytest.mark.parametrize(("site", "removed_supply", "closes", "first_low", "first_unmet", "total_unmet"), [
    ("earth", set(), (30, 22, 24), None, None, 0),
    ("moon", set(), (12, 0, 0), 12, 12, 12),
    ("mars", set(), (26, 16, 0), 18, None, 0),
    ("earth", {"external_l"}, (16, 8, 0), 18, None, 0),
    ("moon", {"last_reclaimed_l"}, (12, 0, 0), 12, 12, 20),
])
def test_site_comparison_self_check(site, removed_supply, closes, first_low, first_unmet, total_unmet):
    rows = [row for row in load_csv("labs/site-comparison.csv") if row["site"] == site]
    stock = int(rows[0]["initial_l"])
    observed = []
    low = []
    shortages = []
    for row in rows:
        time = int(row["end_h"])
        external = 0 if "external_l" in removed_supply else int(row["external_l"])
        reclaimed = 0 if time == 18 and "last_reclaimed_l" in removed_supply else int(row["reclaimed_l"])
        stock += external + reclaimed - int(row["demand_l"])
        if stock < 0:
            shortages.append((time, -stock))
            stock = 0
        observed.append(stock)
        if stock < 8:
            low.append(time)
    assert tuple(observed) == closes
    assert next(iter(low), None) == first_low
    assert next((time for time, _ in shortages), None) == first_unmet
    assert sum(litres for _, litres in shortages) == total_unmet
