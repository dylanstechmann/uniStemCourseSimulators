"""Nanomedicine 0.3.0 package validation, non-clinical boundaries, CSV & recalculation checks."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/nanomedicine"
CID = "nanomedicine"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))[
    "cards"
]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def renkin(lam: float) -> float:
    return ((1.0 - lam) ** 2) * (1.0 - 2.104 * lam + 2.09 * (lam**3) - 0.95 * (lam**5))


def brush_ratio(sigma: float, rf: float) -> float:
    return (sigma**-0.5) / rf


def escape_yield(k_esc: float, k_deg: float) -> float:
    return k_esc / (k_esc + k_deg)


def serial_net_yield(row: dict[str, float]) -> float:
    return (
        (1.0 - row["f_burst"])
        * row["f_circ"]
        * row["f_extr"]
        * row["f_exposed"]
        * escape_yield(row["k_escape_h_inv"], row["k_deg_h_inv"])
    )


def expected_numeric_map() -> dict[str, float]:
    metrology = load_csv("labs/nanoparticle-metrology.csv")
    b02 = [r for r in metrology if r["batch_id"] == "nm-b02"]
    b03 = [r for r in metrology if r["batch_id"] == "nm-b03"]
    b02_ee = sum(100.0 * float(r["encap_drug_mg"]) / float(r["feed_drug_mg"]) for r in b02) / len(b02)
    b03_dl = sum(float(r["encap_drug_mg"]) / float(r["lipid_mg"]) for r in b03) / len(b03)

    candidates = {
        r["candidate_id"]: {k: float(v) for k, v in r.items() if k not in {"candidate_id", "role", "data_status"}}
        for r in load_csv("assignments/nanocarrier-candidates.csv")
    }
    nr01, nr02 = candidates["NR-01"], candidates["NR-02"]

    d_stokes = 4.28e-21 / (6.0 * math.pi * 1.2e-3 * 40e-9)
    dlvo_vdw = -(6.0e-21 * 50e-9) / (12.0 * 2.0e-9)
    dlvo_el = 2.0 * math.pi * 6.95e-10 * 50e-9 * ((-0.030) ** 2) * math.exp(-2.0 / 4.30)

    lk_m1 = 2.0 * 0.030 * 2.0e-4 / (8.314 * 310.0)
    n_p_m3 = 1.50e-3 / 330.0
    m_lip_m3 = 5.0 * n_p_m3 * (720.0 + 640.0) * 1e3
    m_enc_m3 = 0.880 * 1.50
    n_peg34 = 3400.0 / 44.0
    rf_peg34 = 0.35 * (n_peg34**0.6)
    kon_ca_m5 = 2.0e4 * 4.0e-4
    theta_a_t_m5 = (kon_ca_m5 / (kon_ca_m5 + 2.0)) * (1.0 - math.exp(-(kon_ca_m5 + 2.0) * 0.15))
    theta_a_eq_m5 = (kon_ca_m5 / 2.0) / (1.0 + kon_ca_m5 / 2.0 + 40.0)
    gamma_w_m6 = 4.0 * 4.0e-11 / (math.pi * (50e-6**3))
    d_m6 = 4.28e-21 / (6.0 * math.pi * 1.2e-3 * 60e-9)
    q_m8 = (1.0 + 1.0) ** 6 - 1.0
    theta_m8 = (0.005 * q_m8) / (1.0 + 0.005 * q_m8)
    k_esc_m9 = 0.25 / (1.0 + 10.0 ** (5.50 - 6.30))
    tr_m11 = 0.40 + 0.30 + 0.25 + 0.05
    det_m11 = 0.40 * (0.25 + 0.05) + 0.30 * 0.05
    q_vec_m12 = (4.0 * math.pi * 1.333 / 632.8e-9) * math.sin(math.radians(45.0))
    d_m12 = 1850.0 / (q_vec_m12**2)

    return {
        "nanomedicine-1:surface-area-mass": (3.0 / (1200.0 * 30e-9)) / 1000.0,
        "nanomedicine-1:kelvin-ratio": math.exp(2.0 * 0.030 * 2.0e-4 / (8.314 * 310.0 * 25e-9)),
        "nanomedicine-1:laplace-pressure": (2.0 * 0.025 / 50e-9) / 1e6,
        "nanomedicine-1:shell-fraction": 100.0 * 3.0 * 0.50 / 10.0,
        "nanomedicine-1:deep-deriv-calc": 0.020 * (math.exp(lk_m1 / 15e-9) - math.exp(lk_m1 / 150e-9)) * 1000.0,
        "nanomedicine-2:debye-divalent": 0.5 * (10.0 * 4 + 20.0 * 1),
        "nanomedicine-2:debye-length-physio": 0.304 / math.sqrt(0.150),
        "nanomedicine-2:dlvo-net-5mm": (dlvo_vdw + dlvo_el) / 4.11e-21,
        "nanomedicine-2:kappa-r-ratio": 50.0 / 0.785,
        "nanomedicine-2:deep-deriv-calc": (math.e * 8.0e-21 / (24.0 * math.pi * 6.95e-10 * ((-0.025) ** 2))) * 1e9,
        "nanomedicine-3:liposome-lipid-count": 4.0 * math.pi * (50.0**2 + 45.5**2) / 0.65,
        "nanomedicine-3:lnp-np-ratio": (2.0e-3 / 330.0) * 6.0 * 1e6,
        "nanomedicine-3:encap-efficiency": 100.0 * 6.5 / (6.5 + 32.5),
        "nanomedicine-3:mass-balance-closure": 100.0 * (6.5 + 2.0) / 10.0,
        "nanomedicine-3:deep-deriv-calc": 100.0 * m_enc_m3 / (m_enc_m3 + m_lip_m3),
        "nanomedicine-4:flory-peg5k": 0.35 * ((5000.0 / 44.0) ** 0.6),
        "nanomedicine-4:anchor-spacing": 0.16**-0.5,
        "nanomedicine-4:brush-thickness": 45.45 * 0.35 * ((0.35 / 1.667) ** (2.0 / 3.0)),
        "nanomedicine-4:overlap-parameter": 0.040 * math.pi * (3.458**2),
        "nanomedicine-4:deep-deriv-calc": n_peg34 * 0.35 * ((0.35 / (rf_peg34 / 2.0)) ** (2.0 / 3.0)),
        "nanomedicine-5:competitive-langmuir-b": 100.0 * 50.0 / (1.0 + 3.0 + 50.0),
        "nanomedicine-5:empty-sites": 100.0 * 1.0 / (1.0 + 3.0 + 50.0),
        "nanomedicine-5:vroman-ratio": (1.0e4 * 6.0e-4) / (5.0e5 * 1.0e-6),
        "nanomedicine-5:tau-relaxation": 1.0 / (6.0 + 2.0),
        "nanomedicine-5:deep-deriv-calc": theta_a_t_m5 / theta_a_eq_m5,
        "nanomedicine-6:stokes-einstein": d_stokes * 1e12,
        "nanomedicine-6:rms-diffusion": math.sqrt(2.0 * 4.73e-12 * 10.0) * 1e6,
        "nanomedicine-6:shear-peclet": 400.0 * ((40e-9) ** 2) / 4.73e-12,
        "nanomedicine-6:drag-scaling": (100.0 / 50.0) ** 2,
        "nanomedicine-6:competing-clearance": 100.0 * 0.030 / (0.020 + 0.350 + 0.030),
        "nanomedicine-6:deep-deriv-calc": gamma_w_m6 * ((60e-9) ** 2) / d_m6,
        "nanomedicine-7:steric-partition": (1.0 - 0.30) ** 2,
        "nanomedicine-7:renkin-pappenheimer": renkin(0.30),
        "nanomedicine-7:darcy-velocity": (1.0e-12 / 1.0e-3) * 5000.0 * 1e6,
        "nanomedicine-7:interstitial-peclet": (5.0e-6 * 100e-6) / 2.0e-12,
        "nanomedicine-7:deep-deriv-calc": (2.0e-10 * 50.0 * 120e-6) / (6.0e-12 * renkin(30.0 / 75.0)),
        "nanomedicine-8:avidity-n3": (2.0e-5 * ((2.0e-5 / 1.0e-3) ** 2)) * 1e9,
        "nanomedicine-8:avidity-n4": (1.0e-4 * ((1.0e-4 / 2.0e-3) ** 3)) * 1e9,
        "nanomedicine-8:deep-deriv-calc": (1.0 - theta_m8) * (6.0 * 1.0 * (2.0**5)) / q_m8,
        "nanomedicine-9:escape-asymptotic": 100.0 * 0.040 / (0.040 + 0.760),
        "nanomedicine-9:escape-at-2h": 100.0 * (0.040 / 0.800) * (1.0 - math.exp(-0.800 * 2.0)),
        "nanomedicine-9:henderson-74": 100.0 / (1.0 + 10.0 ** (7.4 - 6.3)),
        "nanomedicine-9:henderson-55": 100.0 / (1.0 + 10.0 ** (5.5 - 6.3)),
        "nanomedicine-9:deep-deriv-calc": 100.0 * (k_esc_m9 / (k_esc_m9 + 0.80)) * (1.0 - math.exp(-(k_esc_m9 + 0.80) * 2.0)),
        "nanomedicine-10:first-order-half": math.log(2.0) / 0.35,
        "nanomedicine-10:korsmeyer-peppas": 100.0 * 0.12 * (9.0**0.45),
        "nanomedicine-10:baseline-leakage": 100.0 * (1.0 - math.exp(-0.0050 * 24.0)),
        "nanomedicine-10:switching-ratio": 0.50 / 0.0050,
        "nanomedicine-10:deep-deriv-calc": 100.0 * (0.20 + 0.80 * 0.15 * (4.0**0.43)),
        "nanomedicine-11:biexp-auc": 24.0 / 1.20 + 16.0 / 0.10,
        "nanomedicine-11:clearance-cl": 90.0 / 180.0,
        "nanomedicine-11:terminal-auc-share": 100.0 * 160.0 / 180.0,
        "nanomedicine-11:targeting-efficiency": 100.0 * (0.050 * 0.025 / (0.075 + 0.025)) * (2.25 / 0.500),
        "nanomedicine-11:deep-deriv-calc": 0.5 * (tr_m11 - math.sqrt(tr_m11**2 - 4.0 * det_m11)),
        "nanomedicine-12:rayleigh-skew": 100.0 * (250.0**6) / (999 * (50.0**6) + 250.0**6),
        "nanomedicine-12:pdi-variance": (30.0 / 100.0) ** 2,
        "nanomedicine-12:mbr-theory": 100.0 * (7.20 + 1.80) / 10.0,
        "nanomedicine-12:deep-deriv-calc": (4.114e-21 / (3.0 * math.pi * 0.890e-3 * d_m12)) * 1e9,
        "nanomedicine-lab1:b02-ee": b02_ee,
        "nanomedicine-lab1:b03-dl-ratio": b03_dl,
        "nanomedicine-13:serial-yield-c1": 100.0 * 0.90 * 0.60 * 0.50 * 0.80 * 0.15,
        "nanomedicine-13:serial-yield-c2": 100.0 * 0.85 * 0.50 * 0.45 * 0.75 * 0.30,
        "nanomedicine-13:relative-gain": 4.303125 / 3.240,
        "nanomedicine-13:deep-deriv-calc": 100.0 * 0.90 * 0.65 * renkin(35.0 / 100.0) * 0.80 * (0.25 / (0.25 + 0.75)),
        "nanomedicine-project:rehearsal-nr01-brush": brush_ratio(nr01["peg_sigma_nm2"], nr01["flory_rf_nm"]),
        "nanomedicine-project:rehearsal-nr01-escape": 100.0 * escape_yield(nr01["k_escape_h_inv"], nr01["k_deg_h_inv"]),
        "nanomedicine-project:rehearsal-nr02-brush": brush_ratio(nr02["peg_sigma_nm2"], nr02["flory_rf_nm"]),
        "nanomedicine-project:rehearsal-nr02-net-yield": 100.0 * serial_net_yield(nr02),
        "nanomedicine-14:nominal-cascade": 100.0 * 0.90 * 0.60 * 0.50 * 0.85 * 0.25,
        "nanomedicine-14:degraded-cascade": 100.0 * 0.65 * 0.42 * 0.50 * 0.35 * 0.08,
        "nanomedicine-14:collapse-factor": 5.7375 / 0.3822,
        "nanomedicine-14:deep-deriv-calc": 100.0 * (0.35**2 + 0.40**2) / (0.08**2 + 0.15**2 + 0.20**2 + 0.35**2 + 0.40**2),
        "nanomedicine-15:fail09-mbr": 100.0 * (11.0 + 4.0) / 20.0,
        "nanomedicine-15:fail09-dl": 11.0 / 55.0,
        "nanomedicine-15:fail09-peg-spacing": 0.0625**-0.5,
        "nanomedicine-15:fail09-renkin": renkin(0.80),
        "nanomedicine-15:fail09-auc-cl": 100.0 / (40.0 / 2.0 + 10.0 / 0.20),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    b05 = [r for r in load_csv("labs/nanoparticle-metrology.csv") if r["batch_id"] == "nm-b05"]
    b05_mbr = sum(100.0 * (float(r["encap_drug_mg"]) + float(r["free_drug_mg"])) / float(r["feed_drug_mg"]) for r in b05) / len(b05)
    b05_missing = sum(float(r["feed_drug_mg"]) - float(r["encap_drug_mg"]) - float(r["free_drug_mg"]) for r in b05) / len(b05)
    return {
        "nanomedicine-2:henry-regime-di": {"kr_small": 5.0 / 9.61, "regime_choice": "0"},
        "nanomedicine-5:corona-masking-di": {"new_dh_nm": 2.0 * (45.0 + 8.0), "identity_conclusion": "0"},
        "nanomedicine-8:avidity-slope-di": {"alpha_multi": math.log(8.0) / math.log(2.0), "regime_label": "0"},
        "nanomedicine-lab1:b05-deficit-audit": {
            "b05_mbr_pct": b05_mbr,
            "b05_unrecovered_mg": b05_missing,
            "b05_zeta_handling": "0",
        },
    }


def test_nanomedicine_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == ("nanomedicine", "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 68 and len(CASES) == 6

    expected_sources = {
        "nanomedicine-mit-ocw-20-380j-spring-2010",
        "nanomedicine-mit-ocw-3-052-spring-2007",
        "nanomedicine-mit-ocw-3-051j-spring-2006",
        "nanomedicine-mit-ocw-20-441j-fall-2009",
        "nanomedicine-mit-ocw-2-674-spring-2016",
    }
    for sid in expected_sources:
        src = REGISTRY[sid]
        assert src["reuse_mode"] == "link-only-comparator"
        assert src["imported_assets"] == [] and src["checksum"] is None
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["mapped_courses"] == [CID]

    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
    )
    jsonschema.Draft202012Validator(
        json.loads((ROOT / "content/schemas/course.schema.json").read_text(encoding="utf-8")),
        registry=reg,
    ).validate(MANIFEST)

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("clinical trial", "human dosing", "regulatory", "gmp", "commercialization"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_nanomedicine_numeric_items_recompute_and_grade(qid: str, expected: float):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if raw.get("randomization") is not None else raw
    spec = item["solution_spec"]
    allowed = spec["tolerance"] + (spec.get("relative_tolerance") or 0.0) * abs(spec["answer"])
    assert abs(spec["answer"] - expected) <= allowed, (qid, spec["answer"], expected)
    assert grade(item, AttemptRequest(response=f"{expected:.12g}")).correct, qid
    assert not grade(item, AttemptRequest(response=f"{expected * 1.40 + allowed * 3.0:.12g}")).correct, qid


def test_nanomedicine_data_interpretation_items_recompute_and_grade():
    di = expected_di_map()
    for qid, expected_fields in di.items():
        item = BANK[qid]
        response: dict[str, str] = {}
        for spec in item["solution_spec"]["field_specs"]:
            fid = spec["id"]
            exp = expected_fields[fid]
            if spec["type"] == "single_choice":
                assert str(spec["answer"]) == exp
                response[fid] = str(exp)
            else:
                unit = spec.get("unit") or ""
                assert spec["answer"] == pytest.approx(float(exp), abs=spec["tolerance"])
                response[fid] = f"{float(exp):.12g}" if not unit else f"{float(exp):.12g} {unit}"
        assert grade(item, AttemptRequest(response=response)).correct, qid
        first_fid = next(iter(response))
        bad = "1" if response[first_fid] == "0" else "9.99e8"
        assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_nanomedicine_csv_metrology_and_candidate_screening():
    metrology = load_csv("labs/nanoparticle-metrology.csv")
    assert len(metrology) == 15
    b05 = [r for r in metrology if r["batch_id"] == "nm-b05"]
    assert len(b05) == 3 and all(r["zeta_mv"] == "" for r in b05)
    assert all(r["evidence_status"] == "zeta-probe-unvalidated-mass-deficit" for r in b05)

    rows = load_csv("assignments/nanocarrier-candidates.csv")
    assert {r["candidate_id"] for r in rows} == {"NR-01", "NR-02", "NP-A", "NP-B", "NP-C"}
    rehearsal_pass, project_pass = [], []
    for raw in rows:
        row = {k: float(v) for k, v in raw.items() if k not in {"candidate_id", "role", "data_status"}}
        d_rf = brush_ratio(row["peg_sigma_nm2"], row["flory_rf_nm"])
        y_esc = escape_yield(row["k_escape_h_inv"], row["k_deg_h_inv"])
        y_net = serial_net_yield(row)
        if raw["role"] == "rehearsal":
            if (
                row["radius_nm"] <= 60.0
                and d_rf <= 0.70
                and abs(row["zeta_mv"]) >= 15.0
                and row["dl_ratio"] >= 0.12
                and y_esc >= 0.20
                and y_net >= 0.030
            ):
                rehearsal_pass.append(raw["candidate_id"])
        else:
            if (
                row["radius_nm"] <= 55.0
                and d_rf <= 0.65
                and abs(row["zeta_mv"]) >= 15.0
                and row["dl_ratio"] >= 0.14
                and y_esc >= 0.22
                and y_net >= 0.040
            ):
                project_pass.append(raw["candidate_id"])
    assert rehearsal_pass == ["NR-02"]
    assert project_pass == ["NP-B"]


def test_nanomedicine_core_modules_katex_derivations_and_case_rubric():
    core_modules = sorted((COURSE / "modules").glob("*.md"))
    assert len(core_modules) == 14
    for path in core_modules:
        text = path.read_text(encoding="utf-8")
        assert "## First-Principles Derivation" in text, path.name
        assert "## Quantitative Scaling & Design Trade-Off Table" in text, path.name
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, path.name
        assert len(text.split()) >= 1200, (path.name, len(text.split()))
    integrative = next(c for c in CASES if c["id"] == "nanomedicine:case")
    assert integrative["mode"] == "self-assessment"
    assert len(integrative["rubric"]) == 6
    assert all(r["points"] == 0 for r in integrative["rubric"])


def test_nanomedicine_symbolic_and_graph_items_grade():
    symbolic_cases = [
        ("nanomedicine-1:symbolic-laplace-excess-pressure", "(2*gamma)/R", "gamma / R"),
        ("nanomedicine-5:symbolic-langmuir-corona-coverage", "1 / (1 + 1/(K*c))", "K * c"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        "nanomedicine-2:graph-dlvo-energy-profile",
        "nanomedicine-11:graph-compartment-decay",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid
