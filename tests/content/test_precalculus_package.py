"""Precalculus 0.3.0 package validation, provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.symbolic import equivalent

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/precalculus"
CID = "precalculus"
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
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_trajectory_candidate(row: dict[str, str]) -> dict[str, float]:
    h_max = float(row["quad_c"]) + (float(row["quad_b"]) ** 2) / (4.0 * float(row["quad_a"]))
    env = float(row["amp_a0"]) * math.exp(-float(row["decay_k"]) * float(row["t_chk"]))
    pv = (
        float(row["u_x"]) * float(row["v_x"]) + float(row["u_y"]) * float(row["v_y"])
    ) / math.hypot(float(row["v_x"]), float(row["v_y"]))
    ecc = math.sqrt(float(row["ell_a"]) ** 2 - float(row["ell_b"]) ** 2) / float(row["ell_a"])
    s_inf = float(row["geom_s1"]) / (1.0 - float(row["geom_r"]))
    return {"h_max": h_max, "env": env, "pv": pv, "ecc": ecc, "s_inf": s_inf}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/function-signal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/trajectory-envelope-rehearsal.csv")}

    # L1
    dq1 = 3.0 * (2.0 * 4.0 + 0.25) - 5.0
    inv1 = 20.0 / 6.0
    rad_dq1 = 4.0 / (math.sqrt(4.0 * 4.25 + 9.0) + math.sqrt(4.0 * 4.0 + 9.0))

    # L2
    perp2 = -3.0 - (4.0 / 3.0) * (12.0 - 6.0)
    pw2 = (2.0 * 9.0 - 5.0 - 4.0) / 3.0
    dist2 = abs(8.0 * 6.0 - 15.0 * (-5.0) - 21.0) / math.hypot(8.0, -15.0)

    # L3
    qmax3 = 14.5 + (27.0**2) / (4.0 * 4.5)
    rem3 = 2.0 * (3.0**4) - 5.0 * (3.0**3) + 3.0 * (3.0**2) - 7.0 * 3.0 + 9.0
    vieta3 = (10.0 / 2.0) ** 2 - 2.0 * (11.0 / 2.0)

    # L4
    hole4 = (2.0 * (3.0 - 2.0)) / (3.0 + 3.0)
    slant4 = 2.0 * 10.0 + 9.0
    cross4 = 14.0 / 4.0

    # L5
    hl5 = math.log(2.0) / 0.035
    logx5 = 5.0
    logi5 = math.log((800.0 - 50.0) / 50.0) / 0.25

    # L6
    linv6 = 0.45 * (180.0 * 2.0 * math.pi / 60.0)
    sect6 = 0.5 * (12.0**2) * (5.0 * math.pi / 6.0)
    seg6 = 0.5 * (10.0**2) * (2.0 * math.pi / 3.0 - math.sin(2.0 * math.pi / 3.0))

    # L7
    per7 = (2.0 * math.pi) / (3.0 * math.pi / 4.0)
    tanarc7 = -24.0 / 7.0
    damp7 = math.log(18.0 / 12.0) / (2.0 * math.pi / (4.0 * math.pi))

    # L8
    sinsum8 = (3.0 / 5.0) * (5.0 / 13.0) + (-4.0 / 5.0) * (-12.0 / 13.0)
    aux8 = math.hypot(5.0, 12.0)
    phasor8 = math.atan2(3.0 * math.sqrt(3.0), -3.0)

    # L9
    loc9 = math.sqrt(14.0**2 + 10.0**2 - 2.0 * 14.0 * 10.0 * math.cos(math.pi / 3.0))
    proj9 = (18.0 * 3.0 + (-6.0) * 4.0) / math.hypot(3.0, 4.0)
    comp9 = (13.0 * 3.0 + 9.0 * 4.0) / math.hypot(3.0, 4.0)
    perp_res9 = math.sqrt(13.0**2 + 9.0**2 - comp9**2)

    # L10
    zmod10 = (math.hypot(math.sqrt(3.0), -1.0)) ** 5
    rng10 = 24.0 * (18.0 / 4.9)
    z10_r = math.hypot(-8.0, 8.0 * math.sqrt(3.0))
    z10_th = math.atan2(8.0 * math.sqrt(3.0), -8.0)
    root_im10 = (z10_r**0.25) * math.sin((z10_th + 2.0 * math.pi) / 4.0)

    # L11
    ecc11 = math.sqrt(25.0 - 9.0) / 5.0
    pf11 = (7.0 * 1.0 + 11.0) / (1.0 + 5.0)
    det11 = 5.0 * 4.05 - 4.0 * 5.0
    shift11 = abs((5.0 / det11) * 0.10)

    # L12
    geom12 = 27.0 / (1.0 - (-2.0 / 3.0))
    bin12 = math.comb(5, 2) * (2.0**3) * ((-3.0) ** 2)
    tele12 = sum(6.0 / ((2 * k - 1) * (2 * k + 1)) for k in range(1, 13))

    # L13 (Lab)
    pc02, pc06 = traces["PC02"], traces["PC06"]
    pc02_env = float(pc02["initial_amplitude_y0"]) * math.exp(
        -float(pc02["decay_k_per_s"]) * float(pc02["t_sample_s"])
    )
    pc06_sig = (
        float(pc06["initial_amplitude_y0"])
        * math.exp(-float(pc06["decay_k_per_s"]) * float(pc06["t_sample_s"]))
        * math.cos(float(pc06["omega_rad_s"]) * float(pc06["t_sample_s"]) - float(pc06["phase_rad"]))
    )

    # L14
    apex14 = 6.0 + (14.0**2) / (4.0 * 2.0)
    env14 = 12.0 * math.exp(-0.250 * 8.0)

    # L15 (Project Guide)
    r1m = eval_trajectory_candidate(reh["R_PATH_1"])

    # L16 (Limits)
    lim16 = 1.0 / (math.sqrt(4.0 + 5.0) + 3.0)
    inf16 = 6.0 / 2.0

    # L17 (Identifiability)
    gap17 = abs(10.0 * (2.0**2) - (10.0 + (10.0 / 3.0) * 6.0))
    alias17 = abs(math.cos(math.pi * 0.25) - math.cos(3.0 * math.pi * 0.25))

    return {
        f"{CID}-1:diff-quotient-quad": (dq1, ""),
        f"{CID}-1:rational-inverse-eval": (inv1, ""),
        f"{CID}-1:radical-diff-quotient": (rad_dq1, ""),
        f"{CID}-2:perp-line-eval": (perp2, ""),
        f"{CID}-2:piecewise-continuity-k": (pw2, ""),
        f"{CID}-2:point-line-distance": (dist2, ""),
        f"{CID}-3:quad-vertex-max": (qmax3, ""),
        f"{CID}-3:poly-remainder-eval": (rem3, ""),
        f"{CID}-3:vieta-cubic-sum-squares": (vieta3, ""),
        f"{CID}-4:rational-hole-y": (hole4, ""),
        f"{CID}-4:slant-asymptote-eval": (slant4, ""),
        f"{CID}-4:slant-asymptote-crossing": (cross4, ""),
        f"{CID}-5:exp-half-life-h": (hl5, "h"),
        f"{CID}-5:log-equation-domain": (logx5, ""),
        f"{CID}-5:logistic-inflection-time": (logi5, "h"),
        f"{CID}-6:wheel-linear-speed": (linv6, "m/s"),
        f"{CID}-6:sector-area-cm2": (sect6, "cm^2"),
        f"{CID}-6:circular-segment-area": (seg6, "cm^2"),
        f"{CID}-7:sinusoid-period-s": (per7, "s"),
        f"{CID}-7:tan-arccos-exact": (tanarc7, ""),
        f"{CID}-7:damped-log-decrement": (damp7, "1/s"),
        f"{CID}-8:sum-angle-sin": (sinsum8, ""),
        f"{CID}-8:auxiliary-amplitude": (aux8, ""),
        f"{CID}-8:phasor-phase-shift-rad": (phasor8, "rad"),
        f"{CID}-9:law-of-cosines-m": (loc9, "m"),
        f"{CID}-9:scalar-projection-n": (proj9, "N"),
        f"{CID}-9:orthogonal-residual-norm": (perp_res9, ""),
        f"{CID}-10:demoivre-modulus-power": (zmod10, ""),
        f"{CID}-10:parametric-projectile-range": (rng10, "m"),
        f"{CID}-10:demoivre-root-imag-part": (root_im10, ""),
        f"{CID}-11:ellipse-eccentricity": (ecc11, ""),
        f"{CID}-11:partial-fraction-a": (pf11, ""),
        f"{CID}-11:matrix-perturbation-shift": (shift11, ""),
        f"{CID}-12:infinite-geom-sum": (geom12, ""),
        f"{CID}-12:binomial-x6-coeff": (bin12, ""),
        f"{CID}-12:telescoping-partial-sum": (tele12, ""),
        f"{CID}-13:pc02-envelope": (pc02_env, ""),
        f"{CID}-13:pc06-damped-signal": (pc06_sig, ""),
        f"{CID}-14:coupled-apex-m": (apex14, "m"),
        f"{CID}-14:coupled-envelope": (env14, ""),
        f"{CID}-project-guide:rehearsal-r1-apex": (r1m["h_max"], "m"),
        f"{CID}-project-guide:rehearsal-r1-sinf": (r1m["s_inf"], ""),
        f"{CID}-15:radical-limit-eval": (lim16, ""),
        f"{CID}-15:limit-at-infinity-rat": (inf16, ""),
        f"{CID}-16:discrim-growth-gap": (gap17, ""),
        f"{CID}-16:aliasing-separation": (alias17, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/function-signal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/trajectory-envelope-rehearsal.csv")}

    pc06 = traces["PC06"]
    pc06_env = float(pc06["initial_amplitude_y0"]) * math.exp(
        -float(pc06["decay_k_per_s"]) * float(pc06["t_sample_s"])
    )
    r2m = eval_trajectory_candidate(reh["R_PATH_2"])

    return {
        (f"{CID}-1:diff-quotient-quad", "dq-02"): (2.0 * (2.0 * 5.0 + 0.40) - 7.0, ""),
        (f"{CID}-2:perp-line-eval", "perp-02"): (1.0 + (2.0 / 5.0) * (25.0 - 10.0), ""),
        (f"{CID}-3:quad-vertex-max", "quad-02"): (11.2 + (19.2**2) / (4.0 * 3.2), ""),
        (f"{CID}-4:rational-hole-y", "hole-02"): ((3.0 * (4.0 + 1.0)) / (4.0 + 4.0), ""),
        (f"{CID}-5:exp-half-life-h", "hl-02"): (math.log(2.0) / 0.050, "h"),
        (f"{CID}-6:wheel-linear-speed", "linv-02"): (0.60 * (150.0 * 2.0 * math.pi / 60.0), "m/s"),
        (f"{CID}-7:sinusoid-period-s", "per-02"): ((2.0 * math.pi) / (5.0 * math.pi / 6.0), "s"),
        (f"{CID}-8:sum-angle-sin", "trigid-02"): ((8.0 / 17.0) * (-3.0 / 5.0) + (15.0 / 17.0) * (-4.0 / 5.0), ""),
        (f"{CID}-9:law-of-cosines-m", "loc-02"): (
            math.sqrt(16.0**2 + 9.0**2 - 2.0 * 16.0 * 9.0 * math.cos(math.pi / 3.0)),
            "m",
        ),
        (f"{CID}-10:demoivre-modulus-power", "demoivre-02"): (math.hypot(3.0, 4.0) ** 4, ""),
        (f"{CID}-11:ellipse-eccentricity", "ell-02"): (math.sqrt(169.0 - 25.0) / 13.0, ""),
        (f"{CID}-12:infinite-geom-sum", "geom-02"): (45.0 / (1.0 - 0.25), ""),
        (f"{CID}-13:pc02-envelope", "pc06-env"): (pc06_env, ""),
        (f"{CID}-14:coupled-apex-m", "apex-02"): (7.0 + (18.0**2) / (4.0 * 2.5), "m"),
        (f"{CID}-project-guide:rehearsal-r1-apex", "r2-apex"): (r2m["h_max"], "m"),
        (f"{CID}-15:radical-limit-eval", "lim-02"): (1.0 / (math.sqrt(7.0 + 9.0) + 4.0), ""),
        (f"{CID}-16:discrim-growth-gap", "discrim-02"): (
            abs(12.0 * (2.0**2) - (12.0 + 3.0 * 8.0)),
            "",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/function-signal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/trajectory-envelope-rehearsal.csv")}

    pc01, pc03, pc04 = traces["PC01"], traces["PC03"], traces["PC04"]
    pc01_hl = math.log(2.0) / float(pc01["decay_k_per_s"])
    pc03_sig = (
        float(pc03["initial_amplitude_y0"])
        * math.exp(-float(pc03["decay_k_per_s"]) * float(pc03["t_sample_s"]))
        * math.cos(float(pc03["omega_rad_s"]) * float(pc03["t_sample_s"]) - float(pc03["phase_rad"]))
    )
    pc04_env_pred = float(pc04["initial_amplitude_y0"]) * math.exp(
        -float(pc04["decay_k_per_s"]) * float(pc04["t_sample_s"])
    )
    pc04_diff = abs(float(pc04["measured_envelope"]) - pc04_env_pred)

    r1m = eval_trajectory_candidate(reh["R_PATH_1"])
    r2m = eval_trajectory_candidate(reh["R_PATH_2"])

    return {
        f"{CID}-1:transform-domain-table": {
            "xmin": 7.0 / 3.0,
            "g5": -2.0 * math.sqrt(8.0) + 5.0,
            "inv_check": "0",
        },
        f"{CID}-2:aroc-abs-table": {
            "aroc": ((1.8 * 36.0 + 24.0 + 10.0) - (1.8 * 4.0 + 8.0 + 10.0)) / 4.0,
            "x_upper": 8.0,
            "empty_abs": "0",
        },
        f"{CID}-3:cubic-complex-roots-table": {
            "complex_mod": math.sqrt(5.0),
            "root_product": 10.0,
            "end_behavior": "0",
        },
        f"{CID}-4:rational-asymptote-table": {
            "horiz_asym": 3.0,
            "vert_asym": 3.0,
            "hole_y": (3.0 * (-4.0)) / (-5.0),
            "sign_chart": "0",
        },
        f"{CID}-5:compounding-semilog-table": {
            "cont_bal": 5000.0 * math.exp(0.48),
            "qtr_bal": 5000.0 * (1.015**32),
            "semilog_k": math.log(10.0 / 40.0) / 4.0,
            "loglog_slope": "0",
        },
        f"{CID}-6:unit-circle-arc-table": {
            "cos_theta": 12.0 / 13.0,
            "tan_theta": -5.0 / 12.0,
            "arc_len": 8.0 * (7.0 * math.pi / 4.0),
            "ref_q3": "0",
        },
        f"{CID}-7:sinusoid-extrema-table": {
            "amp": 7.0,
            "midline": 12.0,
            "period": 12.0,
            "arcsin_comp": "0",
        },
        f"{CID}-8:double-half-angle-table": {
            "sin2u": 2.0 * (4.0 / 5.0) * (-3.0 / 5.0),
            "cos2u": (9.0 - 16.0) / 25.0,
            "cos_half": math.sqrt((1.0 - 3.0 / 5.0) / 2.0),
            "mult_sols": "0",
        },
        f"{CID}-9:heron-angle-table": {
            "semiperim": 12.0,
            "heron_area": math.sqrt(12.0 * 5.0 * 4.0 * 3.0),
            "angle_c_rad": math.acos((49.0 + 64.0 - 81.0) / 112.0),
            "ssa_ambig": "0",
        },
        f"{CID}-10:polar-cartesian-table": {
            "cart_x": 6.0 * math.cos(2.0 * math.pi / 3.0),
            "cart_y": 6.0 * math.sin(2.0 * math.pi / 3.0),
            "circle_r": 2.0,
            "arg_q2": "0",
        },
        f"{CID}-11:hyperbola-matrix-table": {
            "hyp_c": 5.0,
            "asym_slope": 0.75,
            "mat_det": 26.0,
            "ecc_class": "0",
        },
        f"{CID}-12:sequence-series-table": {
            "arith_a20": 7.0 + 19.0 * 4.0,
            "arith_s20": 10.0 * (7.0 + 83.0),
            "geom_s6": 3.0 * (2.0**6 - 1.0),
            "geom_conv": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "pc01_hl": pc01_hl,
            "pc03_sig": pc03_sig,
            "pc04_diff": pc04_diff,
            "pc04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "pv_m": (15.0 * 3.0 + 8.0 * 4.0) / 5.0,
            "ell_eps": math.sqrt(100.0 - 36.0) / 10.0,
            "geom_sinf": 24.0 / (1.0 - 0.72),
            "decoupled_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_env": r1m["env"],
            "r1_pv": r1m["pv"],
            "r2_ecc": r2m["ecc"],
            "r2_sinf": r2m["s_inf"],
            "decision": "0",
        },
        f"{CID}-15:limits-continuity-table": {
            "cont_c": 5.0,
            "secant_slope": ((3.01**2 + 2.0 * 3.01) - 15.0) / 0.01,
            "rat_lim": 4.0 / 5.0,
            "ivt_hyp": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "lin_t4": 30.0,
            "exp_t4": 40.0,
            "alias_gap": math.sqrt(2.0),
            "nyquist_probe": "0",
        },
    }


def test_precalculus_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == []
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert actual_numeric_ids == set(expected_numeric_map())
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert actual_di_ids == set(expected_di_map())
    actual_variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert actual_variant_keys == set(expected_variant_map())

    expected_sources = {
        "precalculus-ref-openstax-precalc-home",
        "precalculus-ref-openstax-ch1-functions",
        "precalculus-ref-openstax-ch2-linear",
        "precalculus-ref-openstax-ch3-poly-rational",
        "precalculus-ref-openstax-ch4-exp-log",
        "precalculus-ref-openstax-ch5-trig",
        "precalculus-ref-openstax-ch6-periodic",
        "precalculus-ref-openstax-ch7-identities",
        "precalculus-ref-openstax-ch8-vectors-polar",
        "precalculus-ref-openstax-ch9-systems",
        "precalculus-ref-openstax-ch10-conics",
        "precalculus-ref-openstax-ch11-sequences",
        "precalculus-ref-openstax-ch12-limits",
        "precalculus-ref-mit-ocw-18-01sc-syllabus",
        "precalculus-ref-libretexts-precalc",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids:
        for sid in expected_sources:
            src = REGISTRY[sid]
            assert src["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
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

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "calculus-1", "calculus-2", "differential-equations", "credit"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"centrifuge cascade design|weapons[- ]grade|scram recipe|control-rod pull sequence)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in ("\n", "\r", "\t") for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_precalculus_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_precalculus_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_precalculus_data_interpretation_items_recompute_and_grade(
    qid: str, expected_fields: dict[str, object]
):
    item = BANK[qid]
    response: dict[str, str] = {}
    for spec in item["solution_spec"]["field_specs"]:
        fid = spec["id"]
        exp = expected_fields[fid]
        if spec["type"] == "single_choice":
            assert str(spec["answer"]) == exp
            response[fid] = str(exp)
        else:
            assert spec["answer"] == pytest.approx(float(exp), abs=spec["tolerance"])
            response[fid] = f"{float(exp):.12g}"
    assert grade(item, AttemptRequest(response=response)).correct, qid
    first_fid = next(iter(response))
    bad = "1" if response[first_fid] == "0" else "9.99e8"
    assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_precalculus_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            opts = item["options"]
            assert len(opts) == len(set(opts)) >= 4, qid
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(opts)
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            opts = item["options"]
            assert len(opts) == len(set(opts)) >= 4, qid
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(opts), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(opts)) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_precalculus_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/function-signal-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"alpha-sweep", "beta-sweep"}

    for row in traces:
        y0 = float(row["initial_amplitude_y0"])
        k = float(row["decay_k_per_s"])
        omega = float(row["omega_rad_s"])
        phi = float(row["phase_rad"])
        ts = float(row["t_sample_s"])
        hl_pred = math.log(2.0) / k
        per_pred = (2.0 * math.pi) / omega
        env_pred = y0 * math.exp(-k * ts)
        sig_pred = env_pred * math.cos(omega * ts - phi)

        assert hl_pred == pytest.approx(float(row["measured_half_life_s"]), abs=1e-4)
        assert per_pred == pytest.approx(float(row["measured_period_s"]), abs=1e-4)
        if row["evidence_status"] == "envelope-decay-mismatch":
            assert abs(float(row["measured_envelope"]) - env_pred) > 2.0
        else:
            assert float(row["measured_envelope"]) == pytest.approx(env_pred, abs=1e-4)
        if row["evidence_status"] == "signal-channel-unrecorded":
            assert row["measured_signal"] == ""
        else:
            assert float(row["measured_signal"]) == pytest.approx(sig_pred, abs=1e-4)

    for row in load_csv("assignments/trajectory-envelope-rehearsal.csv"):
        m = eval_trajectory_candidate(row)
        passes = (
            m["h_max"] >= 25.0
            and m["env"] <= 1.50
            and m["pv"] >= 12.0
            and m["ecc"] <= 0.800
            and m["s_inf"] <= 100.0
        )
        assert passes is (row["candidate_id"] == "R_PATH_1")

    project_passing = []
    p_t2_metrics = None
    for row in load_csv("assessment-specs/trajectory-envelope-candidates.csv"):
        m = eval_trajectory_candidate(row)
        if row["candidate_id"] == "P_T2":
            p_t2_metrics = m
        passes = (
            m["h_max"] >= 25.0
            and m["env"] <= 1.50
            and m["pv"] >= 12.0
            and m["ecc"] <= 0.800
            and m["s_inf"] <= 100.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_T1", "P_T4"]
    assert p_t2_metrics is not None and p_t2_metrics["ecc"] > 0.800

    guide = (COURSE / "assignments/trajectory-envelope-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_T1", "P_T2", "P_T3", "P_T4", "R_PATH_1", "R_PATH_2"):
        assert cid in guide
    assert "0.8660" in guide


def test_precalculus_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-3:symbolic-quadratic-vertex-x",
            "-b * (2 * a)**(-1)",
            "b / (2 * a)",
        ),
        (
            f"{CID}-2:symbolic-average-rate-of-change",
            "(y1 - y2) / (x1 - x2)",
            "(x2 - x1) / (y2 - y1)",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(2.0), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(2.0), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-3:graph-quadratic-parabola-vertex-intercepts",
        f"{CID}-4:graph-shifted-hyperbola",
    ):
        item = BANK[qid]
        assert item["type"] == "graph" and item["points"] == 3
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(3.0)
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 50.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 50.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{
                f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
            **{
                f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
