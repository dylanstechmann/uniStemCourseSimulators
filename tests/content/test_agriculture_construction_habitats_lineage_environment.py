"""Agriculture/habitat 0.16.0 crop lineage-by-environment evidence lesson.

Every environment mean, lineage warm-minus-cool contrast, marker contrast and water or
nitrogen intensity below is recomputed independently from the eight-row synthetic CSV,
not read from the lesson. All twenty-four prior course CSV pins are checked unchanged.
These are agent-run structural and arithmetic checks, not field, agronomic, statistical
or owner review.
"""

from __future__ import annotations

import csv
import json
import re
from hashlib import sha256
from pathlib import Path

import pytest

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/agriculture-construction-habitats"
CID = "agriculture-construction-habitats"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    item["id"]: item
    for item in json.loads(
        (COURSE / "question-banks/practice.json").read_text(encoding="utf-8")
    )["questions"]
}
CARDS = json.loads(
    (COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8")
)["cards"]
OBJECTIVES = {item["id"]: item for item in MANIFEST["lesson_objectives"]}

RESOURCE = "labs/crop-lineage-environment.csv"
MODULE = COURSE / "modules/18-crop-lineage-by-environment-evidence.md"
LAB = COURSE / "labs/crop-lineage-environment-lab.md"
RESOURCE_BYTES = 966
RESOURCE_SHA256 = "ece2b801b145fc1cf262d97b85af3cd307bda3ccac1da1a2f2406e3183aa875a"
HEADER = [
    "row_id", "lineage_id", "marker_class", "environment_id", "mean_temp_c",
    "co2_ppm", "phenotype_score_0_4", "yield_g_per_plant", "water_l_per_plant",
    "n_g_per_plant", "observation_basis", "data_status",
]
PRIOR_CSV_PINS = {
    "labs/habitat-audit.csv": "2036d8c11714e6abc1af7809166e57a896eb09d856bbd7780cb6546c2ef14837",
    "assignments/habitat-project-rehearsal.csv": "37941052e0466ec5abe4a5785480f75e2ecc1f376342459f555535f1495c4e09",
    "labs/site-comparison.csv": "ec984419617fc72127f8889967b484be6713ad871fa2a2be1d29d64f276fa6f1",
    "labs/habitat-outage-budget.csv": "8bc3a0834d2859bc9ab4c627e5ea5314e23a8f6b9db13f9e90c4c112c9858e20",
    "labs/sustainability-replay.csv": "01271bb09c08b8beb99b8e8d2cde0d7f178f28d741cdcaec19f3405b2f0b9be3",
    "labs/cross-ledger-reconciliation.csv": "aadce82df65b1be696c14072d2da99b8805f1c62572c2cac213c29c3af3c61de",
    "labs/farm-dispatch-recovery.csv": "8e6c84239471431f1bbe546919bf672d4e7019fbd05f9ce642ea93d23b756db7",
    "labs/construction-gate-sequence.csv": "0b15b11201548603a568446a0689a4139cf3422fbeda71101766e5b2f3a3f421",
    "labs/settlement-001-balance.csv": "1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594",
    "labs/settlement-002-site-summary.csv": "69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5",
    "labs/settlement-002-multisite-balance.csv": "69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133",
    "labs/settlement-003-site-summary.csv": "5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74",
    "labs/settlement-003-humanoid-gaps.csv": "da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605",
    "labs/settlement-003-task-assignments.csv": "0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12",
    "labs/settlement-004-deep-space-ledgers.csv": "d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a",
    "labs/settlement-004-site-summary.csv": "14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2",
    "labs/settlement-004-counterfactual-cap-inc.csv": "dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776",
    "labs/settlement-005-site-summary.csv": "e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98",
    "labs/settlement-005-counterfactual-cap-inc.csv": "2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4",
    "labs/settlement-005-energy-thermal-overlay.csv": "ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3",
    "labs/settlement-006-site-summary.csv": "1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34",
    "labs/settlement-006-closure-trade-summary.csv": "35b575569169488e8d92e5d7fadd0c59c5988b72dbea6f9f9d8eb27b41210338",
    "labs/settlement-006-energy-thermal-overlay.csv": "91258a6c29a733860122159c8f7932dad87f58c2677cd7331429af1a7cfe512c",
    "labs/settlement-006-counterfactual-cap-inc.csv": "bc39b6f51908caf6dbcbe7c8473b204e8fa582f126d1e1a22d8274f9923d794f",
}


def load_csv() -> list[dict[str, str]]:
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def means(rows: list[dict[str, str]], environment: str) -> dict[str, float]:
    subset = [row for row in rows if row["environment_id"] == environment]
    return {
        field: sum(float(row[field]) for row in subset) / len(subset)
        for field in ("yield_g_per_plant", "water_l_per_plant", "n_g_per_plant", "phenotype_score_0_4")
    }


def test_manifest_version_history_lesson_23_placement_objectives_and_assessment() -> None:
    assert MANIFEST["version"] == "0.16.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert [entry["version"] for entry in MANIFEST["history"]] == [
        "0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.4.1", "0.5.0", "0.6.0", "0.6.1",
        "0.7.0", "0.8.0", "0.9.0", "0.10.0", "0.11.0", "0.12.0", "0.13.0",
        "0.14.0", "0.15.0", "0.16.0",
        "0.16.1",
    ]
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "lineage" in history_by_version["0.16.0"]["summary"].lower()
    assert "intensity" in history_by_version["0.16.0"]["summary"].lower()

    all_lessons = [lesson for module in MANIFEST["modules"] for lesson in module["lessons"]]
    ids = [lesson["id"] for lesson in all_lessons]
    assert len(ids) == 23 and len(set(ids)) == 23
    assert ids.index(f"{CID}-23") == ids.index(f"{CID}-4") + 1
    assert [len(module["lessons"]) for module in MANIFEST["modules"]] == [
        1, 1, 1, 2, 1, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1
    ]
    module_4 = next(module for module in MANIFEST["modules"] if module["id"] == f"{CID}-module-4")
    assert module_4["title"] == "Plant base-editing and lineage-by-environment evidence"
    assert [lesson["id"] for lesson in module_4["lessons"]] == [f"{CID}-4", f"{CID}-23"]

    lesson = all_lessons[ids.index(f"{CID}-23")]
    assert (
        lesson["title"]
        == "Crop lineage-by-environment evidence: from molecular and phenotypic observations to bounded yield and resource-use claims"
    )
    assert lesson["reading"] == "modules/18-crop-lineage-by-environment-evidence.md"
    assert lesson["objectives"] == [f"{CID}-23-objective-{n}" for n in range(1, 5)]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-23-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-4"]
    assert OBJECTIVES[f"{CID}-23-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-23-objective-3"]["course_outcome_ids"] == [f"{CID}-outcome-3"]
    assert OBJECTIVES[f"{CID}-23-objective-4"]["course_outcome_ids"] == [f"{CID}-outcome-4", f"{CID}-outcome-7"]

    assessment = next(item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-23-practice")
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"], f"{CID}-outcome-4", f"{CID}-outcome-7", f"{CID}-outcome-3"
    }
    assessment_ids = [item["id"] for item in MANIFEST["assessments"]]
    assert assessment_ids.index(f"{CID}-23-practice") == assessment_ids.index(f"{CID}-4-practice") + 1

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 4)
    assert week["title"] == "Plant base-editing and crop lineage-by-environment evidence"
    assert week["lesson_ids"] == [f"{CID}-4", f"{CID}-23"]
    assert week["assessment_ids"] == [f"{CID}-4-practice", f"{CID}-23-practice"]

    assert len(MANIFEST["lesson_objectives"]) == 70
    assert len(BANK) == 138 and sum(item["points"] for item in BANK.values()) == 161
    assert len(CARDS) == 69
    assert sum(1 for item in BANK.values() if item["type"] == "numeric") == 80
    assert len(MANIFEST["learner_resources"]) == 28 and RESOURCE in MANIFEST["learner_resources"]
    assert "crop lineage-by-environment evidence" in MANIFEST["description"]
    assert "twenty-three-route" in MANIFEST["description"]
    assert "twenty-three-route" in MANIFEST["limitations"][0]
    assert "Of the 80 numerical answers" in MANIFEST["limitations"][7]
    assert any("one plant and one harvest" in item for item in MANIFEST["limitations"])
    assert any("mixed models" in item for item in MANIFEST["intentionally_omitted"])

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "twenty-three lesson routes in sixteen thematic blocks" in syllabus
    assert "C>A>B>D" in syllabus
    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk and "twenty-three-route" in crosswalk
    assert "Lesson 23" in crosswalk


def test_csv_bytes_header_shape_and_independent_recomputation() -> None:
    raw = (COURSE / RESOURCE).read_bytes()
    assert len(raw) == RESOURCE_BYTES
    assert sha256(raw).hexdigest() == RESOURCE_SHA256
    assert b"\r" not in raw
    rows = load_csv()
    assert list(rows[0]) == HEADER
    assert len(rows) == 8 and len({row["row_id"] for row in rows}) == 8
    assert {row["lineage_id"] for row in rows} == {"L1", "L2", "L3", "L4"}
    assert {row["environment_id"] for row in rows} == {"E1_cool_22c_400ppm", "E2_warm_28c_700ppm"}
    assert len({(row["lineage_id"], row["environment_id"]) for row in rows}) == 8
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    assert all(row["observation_basis"] == "one_plant_one_harvest" for row in rows)
    assert {(row["lineage_id"], row["marker_class"]) for row in rows} == {
        ("L1", "carrier_A"), ("L2", "carrier_B"), ("L3", "carrier_A"), ("L4", "carrier_B")
    }

    cool = means(rows, "E1_cool_22c_400ppm")
    warm = means(rows, "E2_warm_28c_700ppm")
    assert cool["yield_g_per_plant"] == pytest.approx(39.0)
    assert cool["water_l_per_plant"] == pytest.approx(5.6)
    assert cool["n_g_per_plant"] == pytest.approx(1.175)
    assert cool["phenotype_score_0_4"] == pytest.approx(2.25)
    assert warm["yield_g_per_plant"] == pytest.approx(41.75)
    assert warm["water_l_per_plant"] == pytest.approx(6.9)
    assert warm["n_g_per_plant"] == pytest.approx(1.3275)
    assert warm["phenotype_score_0_4"] == pytest.approx(2.75)

    cool_water_intensity = cool["water_l_per_plant"] / cool["yield_g_per_plant"] * 1000
    warm_water_intensity = warm["water_l_per_plant"] / warm["yield_g_per_plant"] * 1000
    cool_n_intensity = cool["n_g_per_plant"] / cool["yield_g_per_plant"] * 1000
    warm_n_intensity = warm["n_g_per_plant"] / warm["yield_g_per_plant"] * 1000
    assert cool_water_intensity == pytest.approx(143.5897, abs=1e-4)
    assert warm_water_intensity == pytest.approx(165.2695, abs=1e-4)
    assert cool_n_intensity == pytest.approx(30.1282, abs=1e-4)
    assert warm_n_intensity == pytest.approx(31.7964, abs=1e-4)
    water_delta = warm_water_intensity - cool_water_intensity
    n_delta = warm_n_intensity - cool_n_intensity
    assert water_delta == pytest.approx(21.6797, abs=1e-4)
    assert water_delta / cool_water_intensity * 100 == pytest.approx(15.0984, abs=1e-4)
    assert n_delta == pytest.approx(1.6682, abs=1e-4)
    assert n_delta / cool_n_intensity * 100 == pytest.approx(5.5370, abs=1e-4)

    by_lineage = {
        lineage: {row["environment_id"]: float(row["yield_g_per_plant"]) for row in rows if row["lineage_id"] == lineage}
        for lineage in ("L1", "L2", "L3", "L4")
    }
    deltas = {
        lineage: values["E2_warm_28c_700ppm"] - values["E1_cool_22c_400ppm"]
        for lineage, values in by_lineage.items()
    }
    assert deltas == {"L1": -4.0, "L2": 11.0, "L3": -5.0, "L4": 9.0}
    assert sum(deltas.values()) / 4 == pytest.approx(2.75)
    cool_order = "".join(
        row["lineage_id"][1] for row in sorted(rows, key=lambda row: float(row["yield_g_per_plant"]), reverse=True)
        if row["environment_id"] == "E1_cool_22c_400ppm"
    )
    warm_order = "".join(
        row["lineage_id"][1] for row in sorted(rows, key=lambda row: float(row["yield_g_per_plant"]), reverse=True)
        if row["environment_id"] == "E2_warm_28c_700ppm"
    )
    assert cool_order == "3124" and warm_order == "2431"

    def marker_contrast(environment: str) -> float:
        a = [float(row["yield_g_per_plant"]) for row in rows if row["marker_class"] == "carrier_A" and row["environment_id"] == environment]
        b = [float(row["yield_g_per_plant"]) for row in rows if row["marker_class"] == "carrier_B" and row["environment_id"] == environment]
        return sum(a) / len(a) - sum(b) / len(b)
    assert marker_contrast("E1_cool_22c_400ppm") == pytest.approx(8.0)
    assert marker_contrast("E2_warm_28c_700ppm") == pytest.approx(-6.5)


def test_numeric_variants_answers_tolerances_and_precision() -> None:
    expected = {
        f"{CID}-23:warm-environment-mean-yield": ((41.75, 39.0), (2.75, 11.0)),
        f"{CID}-23:warm-water-intensity-change": ((15.0984, 143.5897), (5.5370, 30.1282)),
        f"{CID}-23:marker-warm-yield-contrast": ((-6.5, 6.5), (8.0, -8.0)),
        f"{CID}-23:l2-nitrogen-intensity-reduction": ((4.2849, 31.7964), (16.4303, 144.6809)),
    }
    for qid, ((base_answer, base_wrong), (alt_answer, alt_wrong)) in expected.items():
        item = BANK[qid]
        assert item["type"] == "numeric" and item["points"] == 1
        for variant_id, answer, wrong in (
            ("base", base_answer, base_wrong), ("alternate-1", alt_answer, alt_wrong)
        ):
            resolved = resolve_variant(item, variant_id)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(answer, abs=spec["tolerance"] + 1e-9), (qid, variant_id)
            assert (spec["unit"], spec["unit_required"], spec["dimensions"], spec["significant_figures"]) == (
                "", False, None, None
            )
            assert 1 <= len(f"{spec['answer']:.3g}".replace("-", "").replace(".", "")) <= 4
            assert float(f"{spec['answer']:.3g}") == pytest.approx(answer, abs=spec["tolerance"] + 1e-9)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(answer))).correct
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct


def test_choice_keys_partial_credit_cards_and_objective_coverage() -> None:
    choice = BANK[f"{CID}-23:lineage-rank-crossover"]
    accepted = [
        index for index in range(len(choice["options"]))
        if grade(choice, AttemptRequest(response=str(index))).correct
    ]
    assert accepted == [0]
    assert "C ranks first in cool and fourth in warm" in choice["options"][0]

    multi = BANK[f"{CID}-23:lineage-environment-boundaries"]
    assert multi["points"] == 2 and multi["solution_spec"]["answer"] == [0, 1, 2]
    assert grade(multi, AttemptRequest(response=[0, 1, 2])).score == pytest.approx(2)
    assert grade(multi, AttemptRequest(response=[0, 1, 2, 3])).score < 2
    assert grade(multi, AttemptRequest(response=[4])).score == 0
    assert "without standard errors" in multi["options"][0]
    assert "L/kg and g/kg" in multi["options"][2]
    assert "proves" in multi["options"][3] and "independent field trials" in multi["options"][4]

    cards = [card for card in CARDS if card["lesson_id"] == f"{CID}-23"]
    assert len(cards) == 3
    assert {oid for card in cards for oid in card["objective_ids"]} == {
        f"{CID}-23-objective-{n}" for n in range(1, 5)
    }
    assert all(card["license"] == "CC-BY-4.0" for card in cards)
    assert "+8.0 cool, -6.5 warm" in cards[2]["front"]

    for question_id in (f"{CID}-23",):
        item = BANK[question_id if ":" in question_id else f"{question_id}:" + "warm-environment-mean-yield"]
        assert item["provenance"]["kind"] == "original"
    for item in BANK.values():
        if item["id"].startswith(f"{CID}-23:"):
            assert "synthetic" in item["provenance"]["modifications"][0]
            assert "no external problem, code or dataset imported" in item["provenance"]["modifications"][0]


def test_lesson_lab_tokens_urls_word_minima_and_serving() -> None:
    module = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(module.split()) >= 1000 and len(lab.split()) >= 450
    assert "synthetic" in module.lower() and "unreviewed" in module and "formative-only" in module
    assert "claim ladder" in module and "claim ladder" in lab
    assert "[Lesson 4](04-plant-base-editing-evidence.md)" in module
    assert "[synthetic observations (CSV)](../labs/crop-lineage-environment.csv)" in module
    assert "labs/crop-lineage-environment-lab.md" in module
    assert "../modules/18-crop-lineage-by-environment-evidence.md" in lab
    assert "one observation per" in module.lower() and "one observation per" in lab.lower()
    assert "no standard error" in module.lower() and "no standard error" in lab.lower()
    assert "mixed model" in module.lower() and "mixed model" in lab.lower()
    for fragment in (
        "C>A>B>D", "B>D>C>A", "+8.0", "−6.5", "143.5897", "30.1282", "165.2695",
        "31.7964", "+15.0984%", "+5.5370%", "4.2849", "16.4303", "40.375",
    ):
        assert fragment in module, fragment
    for fragment in (
        "C>A>B>D", "B>D>C>A", "+8.0", "−6.5", "143.5897", "30.1282", "165.2695",
        "31.7964", "+15.0984%", "+5.5370%", "4.2849", "16.4303", "40.375", "L/kg", "g/kg",
    ):
        assert fragment in lab, fragment
    for url in (
        "https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus/",
        "https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/reconciling-demand-and-supply-i/crop-yield/",
        "https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/food-and-natural-resources/global-variability-in-climate-crop-suitability-and-crop-yield/",
        "https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/reconciling-demand-and-supply-i/new-technologies-and-practices/",
    ):
        assert url in module

    forbidden_host = "/" + "workspace/"
    for path in (MODULE, LAB, Path(__file__)):
        assert forbidden_host not in path.read_text(encoding="utf-8"), path

    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == (COURSE / RESOURCE).read_bytes()
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in repository.lesson(CID, f"{CID}-23").markdown


def test_prior_csv_pins_and_no_raw_exponents_or_float_artifacts() -> None:
    assert len(PRIOR_CSV_PINS) == 24
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    raw_exponent = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
    long_decimal = re.compile(r"\d+\.\d{9,}")
    code = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    for path in (MODULE, LAB):
        prose = "".join(part for part in code.split(path.read_text(encoding="utf-8")) if not code.fullmatch(part))
        assert not raw_exponent.findall(prose), (path, raw_exponent.findall(prose))
        assert not long_decimal.findall(prose), (path, long_decimal.findall(prose))

    for item in BANK.values():
        if not item["id"].startswith(f"{CID}-23:"):
            continue
        for value in (item, *item.get("randomization", {}).get("variants", [])):
            texts = [value["prompt"], value["feedback"]["hint"], value["feedback"]["solution"]]
            for text in texts:
                assert not raw_exponent.findall(text), text
                assert not long_decimal.findall(text), text


def test_source_map_registry_crosswalk_and_syllabus_tokens() -> None:
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-4")
    assert entry["lesson_id"] == f"{CID}-4"
    assert entry["lesson_ids"] == [f"{CID}-4", f"{CID}-23"]
    assert "mit-ocw-1-74-fall-2020" in entry["source_ids"]
    assert entry["original_content"] is True
    assert any("lesson 23" in text and "no source prose" in text.lower() for text in entry["modifications"])
    registry = json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))
    mit = next(item for item in registry["sources"] if item["id"] == "mit-ocw-1-74-fall-2020")
    assert mit["accessed_at"] == "2026-12-08"
    assert "crop-yield" in mit["third_party_notes"] and "suitability" in mit["third_party_notes"]
    assert f"{CID}-module-4" in mit["mapped_modules"]
    sources = (ROOT / "content/SOURCES_AND_LICENSES.md").read_text(encoding="utf-8")
    assert "version 0.16.0" in sources
    assert "crop-yield" in sources and "new-technologies-and-practices" in sources
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    for token in ("143.5897", "30.1282", "no standard error", "Lesson 23", "C>A>B>D"):
        assert token in syllabus, token
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "twenty-three-route interdisciplinary survey" in readme
