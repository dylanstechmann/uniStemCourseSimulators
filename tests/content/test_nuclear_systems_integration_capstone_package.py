"""Nuclear Systems Integration Capstone 0.4.0 package, provenance, CSV, variants and recalculations."""

from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.units import parse_unit
from courselab.variants import assignment_form_ids, resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/nuclear-systems-integration-capstone"
CID = "nuclear-systems-integration-capstone"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))
SOURCE_IDS = {
    "nsic-mit-ocw-22-02",
    "nsic-nrc-reactor-concepts",
    "nsic-iaea-nuclear-energy",
    "nsic-doe-nuclear-physics-v1",
    "nsic-doe-reactor-theory-v2",
    "nsic-doe-thermodynamics-heat-transfer",
    "nsic-doe-material-science",
    "nsic-nist-xcom",
}
MEV_TO_J = 1.602176634e-13


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value: float, unit: str = "") -> str:
    return f"{value:.12g}" + (f" {unit}" if unit else "")


def audit_row(row: dict[str, str]) -> dict[str, float | str | None]:
    tg = float(row["gross_time_s"])
    tb = float(row["background_time_s"])
    gross = float(row["gross_counts"])
    background = float(row["background_counts"])
    net = gross / tg - background / tb
    transmission = (
        float(row["layer1_buildup"])
        * math.exp(-float(row["layer1_mu_per_cm"]) * float(row["layer1_thickness_cm"]))
        * float(row["layer2_buildup"])
        * math.exp(-float(row["layer2_mu_per_cm"]) * float(row["layer2_thickness_cm"]))
    )
    activity = None
    heat = None
    if net > 0:
        activity = net / (
            float(row["efficiency"]) * float(row["emission_probability"]) * transmission
        )
        heat = (
            float(row["heat_scale_S"])
            * activity
            * float(row["gamma_energy_MeV"])
            * float(row["gamma_multiplicity"])
            * MEV_TO_J
        )
    q = float(row["linear_heat_kW_m"]) * 1000.0
    r_co = float(row["clad_outer_radius_mm"]) / 1000.0
    r_ci = float(row["clad_inner_radius_mm"]) / 1000.0
    r_f = float(row["fuel_radius_mm"]) / 1000.0
    k_clad = float(row["clad_k_W_mK"])
    h_gap = float(row["gap_conductance_kW_m2K"]) * 1000.0
    k_fuel = float(row["fuel_k_W_mK"])
    h_film = float(row["film_h_kW_m2K"]) * 1000.0
    centerline = (
        float(row["coolant_temp_C"])
        + q / (2.0 * math.pi * r_co * h_film)
        + q * math.log(r_co / r_ci) / (2.0 * math.pi * k_clad)
        + q / (2.0 * math.pi * r_f * h_gap)
        + q / (4.0 * math.pi * k_fuel)
    )
    return {
        "net": net,
        "transmission": transmission,
        "activity": activity,
        "heat": heat,
        "centerline": centerline,
    }


def failed_screens(values: dict[str, float | str | None]) -> set[str]:
    failed: set[str] = set()
    if values["net"] is None or float(values["net"]) < 0.80:
        failed.add("rate")
    if values["activity"] is None or float(values["activity"]) > 10.0:
        failed.add("activity")
    if values["transmission"] is None or float(values["transmission"]) > 0.60:
        failed.add("transmission")
    if values["centerline"] is None or float(values["centerline"]) > 900.0:
        failed.add("thermal")
    if values["heat"] is None or float(values["heat"]) > 4.0:
        failed.add("heat")
    return failed


def test_package_inventory_provenance_sources_and_curriculum():
    assert MANIFEST["id"] == CID
    assert MANIFEST["version"] == "0.4.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert any("AI-assisted" in item for item in MANIFEST["content_origin"]["modifications"])
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "nuclear-engineering",
        "nuclear-thermal-hydraulics-materials",
        "radiation-detection-measurement",
    ]
    assert len(MANIFEST["modules"]) == 10
    assert len(MANIFEST["lesson_objectives"]) == 30
    assert len(MANIFEST["outcomes"]) == 7
    assert len(MANIFEST["assessments"]) == 10
    assert len(BANK) == 76
    assert sum(q["type"] == "symbolic" for q in BANK.values()) >= 3
    assert sum(q["type"] == "graph" for q in BANK.values()) >= 3
    assert sum(q["type"] == "structured" for q in BANK.values()) == 4
    assert sum("randomization" in q for q in BANK.values()) == 25
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 50
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            form_ids = assignment_form_ids([BANK[qid] for qid in assessment["question_ids"]])
            if form_ids:
                assert form_ids == ["base", "v1", "v2"], assessment["id"]
    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
    )
    for schema_name, doc in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {
                "schema_version": "1.0",
                "course_id": CID,
                "license": "CC-BY-4.0",
                "questions": list(BANK.values()),
            },
        ),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=reg,
        ).validate(doc)
    assert len(CARDS) == 48
    assert len(CASES) == 7
    assert len(SOURCE_MAP["modules"]) == 10
    assert MANIFEST["duration"]["instructional_weeks"] == 8
    assert len(MANIFEST["duration"]["weeks"]) == 8

    all_lessons = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        all_lessons.append(lesson)
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        assert len(lesson["objectives"]) == 3
        if lesson["id"].rsplit("-", 1)[-1] in {"9", "10"}:
            assert len(lesson["card_ids"]) == 4
            assert len(lesson["question_ids"]) == 12
        else:
            assert len(lesson["card_ids"]) == 5
            assert len(lesson["question_ids"]) in {6, 7}
        assert (COURSE / lesson["reading"]).is_file()
        assert (COURSE / lesson["reading"]).stat().st_size > 1000
    assert len({lesson["id"] for lesson in all_lessons}) == 10

    objective_ids = {objective["id"] for objective in MANIFEST["lesson_objectives"]}
    counts = Counter(objective for q in BANK.values() for objective in q["objective_ids"])
    assert set(counts) == objective_ids
    assert set(counts.values()) == {2, 3, 4}
    assert all(set(q["objective_ids"]) <= objective_ids for q in BANK.values())
    assert all(q["points"] > 0 for q in BANK.values())

    card_ids = {card["id"] for card in CARDS}
    for lesson in all_lessons:
        assert set(lesson["card_ids"]) <= card_ids
        assert len({card["lesson_id"] for card in CARDS if card["id"] in lesson["card_ids"]}) == 1
    for lesson_number in range(1, 9):
        assert len([c for c in CARDS if c["lesson_id"] == f"{CID}-{lesson_number}"]) == 5
    for lesson_number in (9, 10):
        assert len([c for c in CARDS if c["lesson_id"] == f"{CID}-{lesson_number}"]) == 4

    assert all(
        s["reuse_mode"] == "link-only-reference"
        and s["permissions"]["linking"] is True
        and not any(s["permissions"][k] for k in ("quotation", "adaptation", "redistribution"))
        and not s["imported_assets"]
        for sid, s in REGISTRY.items()
        if sid in SOURCE_IDS
    )
    assert {tuple(REGISTRY[sid]["mapped_courses"]) for sid in SOURCE_IDS} == {(CID,)}
    assert all(set(module["source_ids"]) <= SOURCE_IDS for module in MANIFEST["modules"])
    assert all(set(entry["source_ids"]) <= SOURCE_IDS for entry in SOURCE_MAP["modules"])

    source_map_modules = {
        module_id: set(entry["source_ids"])
        for entry in SOURCE_MAP["modules"]
        for module_id in [entry["module_id"]]
    }
    assert {
        module["id"]: set(module["source_ids"]) for module in MANIFEST["modules"]
    } == source_map_modules
    added_modules = {f"{CID}-module-9", f"{CID}-module-10"}
    for sid in SOURCE_IDS:
        expected_modules = {
            module_id
            for module_id, ids in source_map_modules.items()
            if sid in ids
        }
        assert set(REGISTRY[sid]["mapped_modules"]) == expected_modules - added_modules, sid


def test_assessments_cover_objectives_and_guided_project():
    assessments = {a["id"]: a for a in MANIFEST["assessments"]}
    assert {a["week"] for a in assessments.values()} == set(range(1, 9))
    expected_points = {1: 9, 2: 10, 3: 8, 4: 12, 5: 9, 6: 12, 7: 22, 8: 38}
    week_points = Counter()
    for assessment in assessments.values():
        week_points[assessment["week"]] += assessment["points"]
    assert dict(week_points) == expected_points
    assert sum(a["points"] for a in assessments.values()) == 120
    for assessment in assessments.values():
        assert assessment["question_ids"] or assessment["type"] == "project"
        assert set(assessment["question_ids"]) <= set(BANK)
        if assessment["question_ids"]:
            assert sum(BANK[q]["points"] for q in assessment["question_ids"]) == assessment["points"]

    weeks = {week["week"]: week for week in MANIFEST["duration"]["weeks"]}
    guide_lesson = next(
        lesson
        for module in MANIFEST["modules"]
        for lesson in module["lessons"]
        if "project guide" in lesson["title"].casefold()
    )
    assert guide_lesson["reading"].startswith("assignments/")
    assert guide_lesson["id"] == f"{CID}-7"
    rehearsal = next(a for a in assessments.values() if a["id"].endswith("project-rehearsal"))
    assert set(guide_lesson["question_ids"]) <= set(rehearsal["question_ids"])
    assert set(BANK[q]["objective_ids"][0] for q in rehearsal["question_ids"]) == {
        f"{CID}-7-objective-1",
        f"{CID}-7-objective-2",
        f"{CID}-7-objective-3",
        f"{CID}-8-objective-1",
        f"{CID}-8-objective-2",
        f"{CID}-8-objective-3",
    }
    assert weeks[7]["assessment_ids"] == [rehearsal["id"]]
    project = assessments[f"{CID}-integrative-project"]
    assert project["type"] == "project"
    assert project["mode"] == "self-assessment"
    assert project["points"] == 0
    assert project["question_ids"] == []
    assert weeks[8]["assessment_ids"] == [
        f"{CID}-9-practice",
        f"{CID}-10-practice",
        project["id"],
    ]

    milestone_ids = {case["id"] for case in CASES if ":project-m" in case["id"]}
    assert milestone_ids == {f"{CID}:project-m{i}-{suffix}" for i, suffix in [
        (1, "pipeline"), (2, "rehearsal"), (3, "candidates"), (4, "identifiability"), (5, "scope")
    ]}
    for case in CASES:
        if ":project-m" in case["id"]:
            assert sum(criterion["points"] for criterion in case["rubric"]) == 0
            assert len(case["rubric"]) >= 3

    track = next(
        node
        for node in CURRICULUM["degree_tracks"]
        if node["id"] == "track-lab-facilities-energy-nuclear-materials"
    )
    assert CID in track["advanced_or_queued_course_ids"]
    project_track = next(
        project
        for project in track["hands_on_projects"]
        if project["id"] == "nuclear-ex-core-detector-shield-decay-heat-integration"
    )
    assert CID in project_track["course_ids"]


def period_from_rho(rho: float, beta: float = 0.0065, lam: float = 0.08, prompt_life: float = 1.0e-4) -> float:
    a = rho * lam
    b = rho - beta - prompt_life * lam
    c = -prompt_life
    return (-b + math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)


def rho_pcm_from_period(period_s: float, beta: float = 0.0065, lam: float = 0.08, prompt_life: float = 1.0e-4) -> float:
    return (prompt_life / period_s + beta / (1.0 + lam * period_s)) * 1e5


def integral_worth(z_cm: float, dmax: float = 6.0, length_cm: float = 200.0) -> float:
    return dmax * length_cm / math.pi * (1.0 - math.cos(math.pi * z_cm / length_cm))


def stuck_rod_shutdown_margin(rods: float, bank_worth_pcm: float, excess_pcm: float) -> float:
    return bank_worth_pcm * (rods - 1.0) / rods - excess_pcm


NUM_CASES = [
    (f"{CID}-1:mission-energy", 48.0 / 0.40 * 30.0 * 86400.0 / 1e6, ""),
    (f"{CID}-1:coolant-flow", 120e6 / (5500.0 * 35.0), "kg/s"),
    (f"{CID}-2:six-factor", 1.90 * 0.72 * 0.78 * 1.04 * 0.96 * 0.97, ""),
    (f"{CID}-2:reactivity-pcm", (1.0025 - 1.0) / 1.0025 * 1e5, ""),
    (f"{CID}-2:burnup", 900000.0 / 30000.0, ""),
    (f"{CID}-3:surface-heat-flux", 18000.0 / (math.pi * 0.0095) / 1e6, ""),
    (f"{CID}-3:channel-delta-t", 50000.0 / (0.350 * 5500.0), "K"),
    (
        f"{CID}-3:way-wigner",
        0.0622 * (86400.0 ** -0.2 - (86400.0 + 365.0 * 86400.0) ** -0.2) * 100.0,
        "%",
    ),
    (
        f"{CID}-4:centerline-temp",
        290.0
        + 18000.0 / (2.0 * math.pi * 0.00475 * 30000.0)
        + 18000.0 * math.log(0.00475 / 0.00420) / (2.0 * math.pi * 16.0)
        + 18000.0 / (2.0 * math.pi * 0.00410 * 6000.0)
        + 18000.0 / (4.0 * math.pi * 3.5),
        "",
    ),
    (f"{CID}-4:gap-rise", 18000.0 / (2.0 * math.pi * 0.00410 * 6000.0), "K"),
    (f"{CID}-4:dpa", 2.0e22 * 3000.0 * 1e-24, ""),
    (
        f"{CID}-5:multilayer-transmission",
        1.05 * math.exp(-0.20 * 5.0) * 1.02 * math.exp(-0.25 * 2.0),
        "",
    ),
    (
        f"{CID}-5:inferred-activity",
        1.5 / (0.35 * 0.85 * 1.05 * math.exp(-1.0) * 1.02 * math.exp(-0.5)),
        "Bq",
    ),
    (
        f"{CID}-5:source-term-proxy",
        21.098741003874796 * 0.23897240151896837 * 1e-4,
        "Bq/s",
    ),
    (f"{CID}-6:product-mass", 1000.0 * (0.0071 - 0.0025) / (0.045 - 0.0025), "kg"),
    (f"{CID}-6:feed-factor", 100.0 * (0.045 - 0.0025) / (0.0071 - 0.0025), "kg"),
    (f"{CID}-6:burnup-energy", 30.0 * 30000.0 * 8.64e10 / 1e15, ""),
    (
        f"{CID}-7:audit-activity",
        1.2 / (0.35 * 0.85 * (1.05 * math.exp(-0.4) * 1.02 * math.exp(-0.25))),
        "Bq",
    ),
    (
        f"{CID}-7:audit-transmission",
        1.05 * math.exp(-0.4) * 1.02 * math.exp(-0.25),
        "",
    ),
    (
        f"{CID}-7:audit-heat",
        1e12
        * (1.2 / (0.35 * 0.85 * (1.05 * math.exp(-0.4) * 1.02 * math.exp(-0.25))))
        * 1.25
        * MEV_TO_J,
        "W",
    ),
    (
        f"{CID}-8:memo-margin",
        (10.0 - 7.214333560299964)
        / (
            7.214333560299964
            * math.sqrt((0.05 / 1.2) ** 2 + 0.02**2 + 0.005**2 + 0.03**2)
        ),
        "",
    ),
    (f"{CID}-9:prompt-jump-ratio", 0.0065 / (0.0065 - 0.0020), ""),
    (f"{CID}-9:prompt-jump-percent", 100.0 * 0.0015 / (0.0060 - 0.0015), ""),
    (f"{CID}-9:inhour-period", period_from_rho(0.002505), ""),
    (f"{CID}-9:inhour-reactivity", rho_pcm_from_period(25.0), ""),
    (f"{CID}-10:differential-worth", 6.0 * math.sin(math.pi * 50.0 / 200.0), ""),
    (f"{CID}-10:integral-worth", integral_worth(50.0), ""),
    (f"{CID}-10:average-vs-peak-worth", 2.0 * 6.0 / math.pi, ""),
    (f"{CID}-10:stuck-rod-shutdown-margin", stuck_rod_shutdown_margin(12, 4800.0, 2500.0), ""),
]


@pytest.mark.parametrize("qid,expected,unit", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, expected: float, unit: str):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    parse_unit(spec["unit"])
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=fmt(expected, unit))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=fmt(wrong, unit))).correct, qid


VARIANT_CASES = [
    (f"{CID}-1:mission-energy", "v1", (60.0 / 0.36) * 45.0 * 86400.0 / 1e6, ""),
    (f"{CID}-1:mission-energy", "v2", (75.0 / 0.42) * 21.0 * 86400.0 / 1e6, ""),
    (f"{CID}-1:coolant-flow", "v1", 150e6 / (5200.0 * 40.0), "kg/s"),
    (f"{CID}-1:coolant-flow", "v2", 90e6 / (5000.0 * 36.0), "kg/s"),
    (f"{CID}-2:six-factor", "v1", 1.92 * 0.75 * 0.80 * 1.04 * 0.96 * 0.97, ""),
    (f"{CID}-2:six-factor", "v2", 1.82 * 0.70 * 0.80 * 1.03 * 0.95 * 0.96, ""),
    (f"{CID}-2:reactivity-pcm", "v1", (1.0040 - 1.0) / 1.0040 * 1e5, ""),
    (f"{CID}-2:reactivity-pcm", "v2", (1.0018 - 1.0) / 1.0018 * 1e5, ""),
    (f"{CID}-2:burnup", "v1", 1260000.0 / 35000.0, ""),
    (f"{CID}-2:burnup", "v2", 1080000.0 / 24000.0, ""),
    (f"{CID}-3:surface-heat-flux", "v1", 22000.0 / (math.pi * 0.010) / 1e6, ""),
    (f"{CID}-3:surface-heat-flux", "v2", 15000.0 / (math.pi * 0.0085) / 1e6, ""),
    (f"{CID}-3:channel-delta-t", "v1", 65000.0 / (0.400 * 5200.0), "K"),
    (f"{CID}-3:channel-delta-t", "v2", 42000.0 / (0.320 * 5600.0), "K"),
    (
        f"{CID}-3:way-wigner",
        "v1",
        0.0622 * ((0.5 * 86400.0) ** -0.2 - (180.5 * 86400.0) ** -0.2) * 100.0,
        "%",
    ),
    (
        f"{CID}-3:way-wigner",
        "v2",
        0.0622 * ((2.0 * 86400.0) ** -0.2 - (502.0 * 86400.0) ** -0.2) * 100.0,
        "%",
    ),
    (
        f"{CID}-4:centerline-temp",
        "v1",
        295.0
        + 15000.0 / (2.0 * math.pi * 0.00475 * 30000.0)
        + 15000.0 * math.log(0.00475 / 0.00420) / (2.0 * math.pi * 16.0)
        + 15000.0 / (2.0 * math.pi * 0.00410 * 6500.0)
        + 15000.0 / (4.0 * math.pi * 3.6),
        "",
    ),
    (
        f"{CID}-4:centerline-temp",
        "v2",
        285.0
        + 21000.0 / (2.0 * math.pi * 0.00475 * 28000.0)
        + 21000.0 * math.log(0.00475 / 0.00420) / (2.0 * math.pi * 16.0)
        + 21000.0 / (2.0 * math.pi * 0.00410 * 5500.0)
        + 21000.0 / (4.0 * math.pi * 3.4),
        "",
    ),
    (f"{CID}-4:gap-rise", "v1", 21000.0 / (2.0 * math.pi * 0.00420 * 5000.0), "K"),
    (f"{CID}-4:gap-rise", "v2", 15000.0 / (2.0 * math.pi * 0.00400 * 7500.0), "K"),
    (f"{CID}-4:dpa", "v1", 2.5e22 * 2800.0 * 1e-24, ""),
    (f"{CID}-4:dpa", "v2", 1.6e22 * 2500.0 * 1e-24, ""),
    (
        f"{CID}-5:multilayer-transmission",
        "v1",
        1.04 * math.exp(-0.20 * 3.0) * 1.02 * math.exp(-0.25 * 2.0),
        "",
    ),
    (
        f"{CID}-5:multilayer-transmission",
        "v2",
        1.08 * math.exp(-0.22 * 6.0) * 1.03 * math.exp(-0.24 * 3.0),
        "",
    ),
    (f"{CID}-5:inferred-activity", "v1", 2.10 / (0.30 * 0.80 * 0.320), "Bq"),
    (f"{CID}-5:inferred-activity", "v2", 1.35 / (0.30 * 0.90 * 0.320), "Bq"),
    (f"{CID}-6:product-mass", "v1", 1200.0 * (0.0071 - 0.0020) / (0.040 - 0.0020), "kg"),
    (f"{CID}-6:product-mass", "v2", 750.0 * (0.0071 - 0.0025) / (0.050 - 0.0025), "kg"),
    (f"{CID}-6:burnup-energy", "v1", 40.0 * 25000.0 * 8.64e10 / 1e15, ""),
    (f"{CID}-6:burnup-energy", "v2", 45.0 * 24000.0 * 8.64e10 / 1e15, ""),
    (
        f"{CID}-7:audit-transmission",
        "v1",
        1.06 * math.exp(-0.22 * 3.0) * 1.02 * math.exp(-0.20 * 1.5),
        "",
    ),
    (
        f"{CID}-7:audit-transmission",
        "v2",
        1.04 * math.exp(-0.16 * 1.5) * 1.02 * math.exp(-0.20 * 1.0),
        "",
    ),
    (f"{CID}-8:memo-margin", "v1", 1.950 / 0.325, ""),
    (f"{CID}-8:memo-margin", "v2", 1.440 / 0.450, ""),
    (f"{CID}-9:prompt-jump-ratio", "v1", 0.0070 / (0.0070 - 0.0021), ""),
    (f"{CID}-9:prompt-jump-ratio", "v2", 0.0062 / (0.0062 - 0.0015), ""),
    (f"{CID}-9:prompt-jump-percent", "v1", 100.0 * 0.0021 / (0.0070 - 0.0021), ""),
    (f"{CID}-9:prompt-jump-percent", "v2", 100.0 * 0.0012 / (0.0058 - 0.0012), ""),
    (f"{CID}-9:inhour-period", "v1", period_from_rho(0.0019), ""),
    (f"{CID}-9:inhour-period", "v2", period_from_rho(0.0030), ""),
    (f"{CID}-9:inhour-reactivity", "v1", rho_pcm_from_period(15.0), ""),
    (f"{CID}-9:inhour-reactivity", "v2", rho_pcm_from_period(40.0), ""),
    (f"{CID}-10:differential-worth", "v1", 6.0 * math.sin(math.pi * 60.0 / 200.0), ""),
    (f"{CID}-10:differential-worth", "v2", 6.0 * math.sin(math.pi * 40.0 / 200.0), ""),
    (f"{CID}-10:integral-worth", "v1", integral_worth(100.0), ""),
    (f"{CID}-10:integral-worth", "v2", integral_worth(150.0), ""),
    (f"{CID}-10:average-vs-peak-worth", "v1", 2.0 * 5.0 / math.pi, ""),
    (f"{CID}-10:average-vs-peak-worth", "v2", 2.0 * 7.0 / math.pi, ""),
    (f"{CID}-10:stuck-rod-shutdown-margin", "v1", stuck_rod_shutdown_margin(10, 4200.0, 2200.0), ""),
    (f"{CID}-10:stuck-rod-shutdown-margin", "v2", stuck_rod_shutdown_margin(16, 6400.0, 3300.0), ""),
]


@pytest.mark.parametrize("qid,vid,expected,unit", VARIANT_CASES)
def test_seeded_variants_resolve_recompute_and_grade(
    qid: str, vid: str, expected: float, unit: str
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    parse_unit(spec["unit"])
    assert spec["unit"] == unit, (qid, vid)
    assert 0 < spec["tolerance"] < abs(spec["answer"]), (qid, vid)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=fmt(expected, unit))).correct, (qid, vid)
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=fmt(wrong, unit))).correct, (qid, vid)


def test_seeded_variant_inventory_matches_parametrized_cases():
    actual = {
        (qid, variant["id"])
        for qid, item in BANK.items()
        for variant in item.get("randomization", {}).get("variants", [])
    }
    expected = {(qid, vid) for qid, vid, _, _ in VARIANT_CASES}
    assert actual == expected
    assert len({qid for qid, _ in actual}) == 25
    assert len(actual) == 50


def test_data_interpretation_recompute_and_grade():
    t5 = 1.05 * math.exp(-1.0) * 1.02 * math.exp(-0.5)
    t7 = 1.05 * math.exp(-0.4) * 1.02 * math.exp(-0.25)
    a7 = 1.2 / (0.35 * 0.85 * t7)
    u = math.sqrt((0.05 / 1.2) ** 2 + 0.02**2 + 0.005**2 + 0.03**2)
    expected = {
        f"{CID}-1:unit-ledger": {"thermal_power_mw": 120.0, "energy_tj": 311.04},
        f"{CID}-2:reactivity-units": {
            "rho": (1.0025 - 1.0) / 1.0025,
            "pcm": (1.0025 - 1.0) / 1.0025 * 1e5,
            "dollars": ((1.0025 - 1.0) / 1.0025) / 0.0065,
        },
        f"{CID}-3:decay-heat-energy": {
            "fraction_percent": NUM_CASES[7][1],
            "power_mw": NUM_CASES[7][1] / 100.0 * 3000.0,
        },
        f"{CID}-4:thermal-resistance": {
            "film_rise_k": 18000.0 / (2.0 * math.pi * 0.00475 * 30000.0),
            "clad_rise_k": 18000.0 * math.log(0.00475 / 0.00420) / (2.0 * math.pi * 16.0),
            "total_rise_k": NUM_CASES[8][1] - 290.0,
        },
        f"{CID}-5:transmission-tradeoff": {
            "layer1_t": 1.05 * math.exp(-1.0),
            "layer2_t": 1.02 * math.exp(-0.5),
            "total_t": t5,
        },
        f"{CID}-6:mass-balance": {
            "product_kg": 1000.0 * (0.0071 - 0.0025) / (0.045 - 0.0025),
            "tails_kg": 1000.0 - 1000.0 * (0.0071 - 0.0025) / (0.045 - 0.0025),
            "closure_kg": 0.0,
        },
        f"{CID}-7:audit-uncertainty": {
            "combined_rel_percent": u * 100.0,
            "activity_sigma_bq": u * a7,
            "screen_margin_bq": 10.0 - a7,
        },
        f"{CID}-8:memo-classify": {"activity_class": 0, "gap_class": 2, "mu_b_class": 3},
        f"{CID}-9:load-following-ledger": {
            "net_reactivity_pcm": 150.5,
            "prompt_jump_ratio": 0.0065 / (0.0065 - 0.002505),
            "budget_margin_pcm": 49.5,
        },
        f"{CID}-10:rod-worth-ledger": {
            "differential_at_50": 6.0 * math.sin(math.pi * 50.0 / 200.0),
            "integral_full_bank": 2.0 * 6.0 * 200.0 / math.pi,
            "stuck_rod_sm": stuck_rod_shutdown_margin(12, 4800.0, 2500.0),
        },
    }
    for qid, fields in expected.items():
        item = BANK[qid]
        specs = {spec["id"]: spec for spec in item["solution_spec"]["field_specs"]}
        response = {}
        for fid, spec in specs.items():
            value = fields[fid]
            if spec["type"] == "numeric":
                assert spec["answer"] == pytest.approx(value, abs=spec["tolerance"]), (qid, fid)
                response[fid] = fmt(value)
            else:
                assert spec["answer"] == value, (qid, fid)
                response[fid] = str(value)
        assert grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            assert {field["id"] for field in item["response_fields"]} == {
                criterion["id"] for criterion in item["solution_spec"]["rubric"]
            }
            for field in item["solution_spec"]["field_specs"]:
                if field["type"] == "single_choice":
                    response = {}
                    for other in item["solution_spec"]["field_specs"]:
                        response[other["id"]] = str(other["answer"])
                    assert grade(item, AttemptRequest(response=response)).correct, qid


def test_csv_fixtures_recompute_and_screen():
    audit = {row["candidate_id"]: audit_row(row) for row in load_csv("labs/integrated-audit-synthetic.csv")}
    assert set(audit) == {"A1", "A2", "A3", "A4"}
    assert audit["A1"]["activity"] == pytest.approx(6.0119, abs=1e-3)
    assert audit["A1"]["centerline"] == pytest.approx(794.75, abs=0.05)
    assert audit["A1"]["heat"] == pytest.approx(1.2040, abs=1e-3)
    assert failed_screens(audit["A1"]) == set()
    assert failed_screens(audit["A2"]) == {"transmission"}
    assert audit["A4"]["activity"] is None and audit["A4"]["heat"] is None
    assert {"rate"} <= failed_screens(audit["A4"])

    rehearsal = {row["candidate_id"]: audit_row(row) for row in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R1", "R2"}
    assert rehearsal["R1"]["activity"] == pytest.approx(6.0119, abs=1e-3)
    assert rehearsal["R1"]["centerline"] == pytest.approx(794.75, abs=0.05)
    assert failed_screens(rehearsal["R1"]) == set()
    assert rehearsal["R2"]["centerline"] == pytest.approx(984.04, abs=0.1)
    assert failed_screens(rehearsal["R2"]) == {"rate", "transmission", "thermal"}

    candidates = {
        row["candidate_id"]: audit_row(row)
        for row in load_csv("assessment-specs/integration-audit-candidates.csv")
    }
    assert set(candidates) == {"P1", "P2", "P3", "P4"}
    assert candidates["P1"]["activity"] == pytest.approx(7.2143, abs=1e-3)
    assert candidates["P1"]["centerline"] == pytest.approx(763.21, abs=0.1)
    assert failed_screens(candidates["P1"]) == set()
    assert failed_screens(candidates["P2"]) == {"activity"}
    assert failed_screens(candidates["P3"]) == {"transmission", "thermal"}
    assert candidates["P4"]["activity"] is None
    assert {"rate"} <= failed_screens(candidates["P4"])

    fuel = {row["case_id"]: row for row in load_csv("labs/fuel-cycle-mass-balance-synthetic.csv")}
    assert set(fuel) == {"FC1", "FC2", "FC3", "FC4"}
    fc1 = fuel["FC1"]
    f = float(fc1["feed_mass_kg"])
    xf = float(fc1["feed_assay_mass_fraction"])
    xp = float(fc1["product_assay_mass_fraction"])
    xw = float(fc1["tails_assay_mass_fraction"])
    product = f * (xf - xw) / (xp - xw)
    assert product == pytest.approx(108.235294, abs=1e-6)
    assert f - product - (f - product) == pytest.approx(0.0, abs=1e-12)
    burnup_energy = float(fc1["burnup_MWd_per_kg"]) * float(fc1["heavy_metal_kg"]) * 8.64e10 / 1e15
    assert burnup_energy == pytest.approx(77.76, abs=1e-9)
    activity0 = float(fc1["specific_activity_Bq_per_kg"]) * float(fc1["heavy_metal_kg"])
    activity = activity0 * math.exp(
        -math.log(2.0) * float(fc1["cooling_days"]) / float(fc1["half_life_days"])
    )
    assert activity == pytest.approx(3.75e13, rel=1e-9)
    heat = activity * float(fc1["decay_energy_MeV"]) * MEV_TO_J
    assert heat == pytest.approx(4.806, abs=1e-3)


def test_tolerances_reject_nonphysical_tiny_answers_and_feedback_matches_solutions():
    for qid, item in BANK.items():
        if item["type"] == "numeric":
            specs = [item["solution_spec"]]
        elif item["type"] == "data_interpretation":
            specs = item["solution_spec"]["field_specs"]
        else:
            continue
        for spec in specs:
            if spec.get("type", "numeric") != "numeric":
                continue
            answer = abs(float(spec["answer"]))
            if answer > 0:
                assert 0 < spec["tolerance"] < answer, (qid, spec["id"])

    rho_spec = BANK[f"{CID}-2:reactivity-units"]["solution_spec"]["field_specs"][0]
    assert rho_spec["tolerance"] == 1e-6
    for bad in ("0", "-0.001", "0.01"):
        assert not grade(
            BANK[f"{CID}-2:reactivity-units"], AttemptRequest(response={"rho": bad, "pcm": "249.3766", "dollars": "0.38366"})
        ).correct
    source_spec = BANK[f"{CID}-5:source-term-proxy"]["solution_spec"]
    assert source_spec["tolerance"] == 5e-7
    for bad in ("0", "-0.0005"):
        response = bad
        assert not grade(BANK[f"{CID}-5:source-term-proxy"], AttemptRequest(response=response)).correct

    assert "7.2143" in BANK[f"{CID}-7:audit-activity"]["feedback"]["solution"]
    assert "16.8790" not in BANK[f"{CID}-7:audit-activity"]["feedback"]["solution"]
    uncertainty = BANK[f"{CID}-7:audit-uncertainty"]["feedback"]["solution"]
    assert "0.39915" in uncertainty and "2.78567" in uncertainty
    assert "0.9339" not in uncertainty and "-6.8790" not in uncertainty
    assert "0.60311" in BANK[f"{CID}-3:surface-heat-flux"]["feedback"]["solution"]
    screens = BANK[f"{CID}-7:audit-screens"]
    assert all(token in screens["prompt"] for token in ("0.6829", "2.461", "0.493"))
    assert "rate, transmission and thermal" in screens["response_fields"][1]["options"][0]
    evidence = screens["solution_spec"]["rubric"][1]["evidence"]
    assert any("0.6829" in item for item in evidence)
    assert any("2.461" in item for item in evidence)
    assert any("0.493" in item for item in evidence)


def test_nuclear_source_rights_and_urls_are_specific_and_current():
    mit = REGISTRY["nsic-mit-ocw-22-02"]
    iaea = REGISTRY["nsic-iaea-nuclear-energy"]
    xcom = REGISTRY["nsic-nist-xcom"]
    assert "CC-BY-NC-SA-4.0" in mit["license"]
    assert "Public domain" not in mit["license"]
    assert "IAEA copyright" in iaea["license"]
    assert xcom["url"] == "https://www.nist.gov/pml/xcom-photon-cross-sections-database"
    for sid in SOURCE_IDS:
        url = REGISTRY[sid]["url"]
        assert "sites/prod/files/2013/06/f2" not in url
        assert url.startswith("https://")


def test_readings_state_boundaries_and_no_imported_assets():
    for module in MANIFEST["modules"]:
        text = (COURSE / module["lessons"][0]["reading"]).read_text(encoding="utf-8")
        assert "## Derivation" in text
        assert "## Fully worked example" in text
        assert "## Limits" in text or "## Out of scope" in text
    for entry in SOURCE_MAP["modules"]:
        text = (COURSE / entry["reading"]).read_text(encoding="utf-8")
        for sid in entry["source_ids"]:
            assert sid in text, (entry["module_id"], sid)
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^\| [1-8] \|", syllabus, flags=re.MULTILINE)) == 8
    assert MANIFEST["version"] in syllabus
    assert "NIST XCOM" in syllabus and "NIST ESTAR" not in syllabus


def test_capstone_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-1:symbolic-mission-coolant-flow",
            "(P_e / eta_th) / (c_p * dT)",
            "(P_e * eta_th) / (c_p * dT)",
        ),
        (
            f"{CID}-2:symbolic-reactivity-dollars",
            "(1 - 1 / k) / beta_eff",
            "(k - 1) / beta_eff",
        ),
        (
            f"{CID}-9:symbolic-prompt-jump-ratio",
            "1 / (1 - rho / beta_eff)",
            "beta_eff / (beta_eff + rho)",
        ),
        (
            f"{CID}-10:symbolic-stuck-rod-margin",
            "W - W / N - rho_ex",
            "W * (N - 1) / N + rho_ex",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-4:graph-pin-centerline-scaling",
        f"{CID}-6:graph-burnup-irradiation-scaling",
        f"{CID}-9:graph-prompt-jump-vs-reactivity",
        f"{CID}-10:graph-integral-worth-vs-insertion",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_point_kinetics_and_shutdown_margin_worked_example_arithmetic():
    assert period_from_rho(0.002505) == pytest.approx(20.0, abs=1e-9)
    assert period_from_rho(0.001505) == pytest.approx(41.5731, abs=1e-3)
    assert 0.0065 / (0.0065 - 0.002505) == pytest.approx(1.6270, abs=1e-4)
    assert 400.0 - (250.5 + 100.0) == pytest.approx(49.5)
    assert integral_worth(50.0) == pytest.approx(111.87697, abs=1e-4)
    assert 2.0 * 6.0 * 200.0 / math.pi == pytest.approx(763.94373, abs=1e-4)
    assert (2.0 * 6.0 / math.pi) == pytest.approx(3.8197186, abs=1e-6)
    assert (6.0 / (2.0 * 6.0 / math.pi)) == pytest.approx(math.pi / 2.0, abs=1e-9)
    assert stuck_rod_shutdown_margin(12, 4800.0, 2500.0) == pytest.approx(1900.0)
    assert 1900.0 - 1200.0 == pytest.approx(700.0)
