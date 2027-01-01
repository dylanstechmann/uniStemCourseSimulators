"""Engineering Design & Experimental Methods 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/engineering-design-experimental-methods"
CID = "engineering-design-experimental-methods"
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

KB_EV_K = 8.6173e-5


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_vv_candidate(row: dict[str, str]) -> dict[str, float]:
    u_des = (
        0.40 * float(row["s1_score"])
        + 0.35 * float(row["s2_score"])
        + 0.25 * float(row["s3_score"])
    )
    da = float(row["delta_allow_mm"])
    uc = math.hypot(float(row["u_type_a_mm"]), float(row["u_type_b_mm"]))
    r_u = 2.0 * uc / da
    s_grr = math.hypot(float(row["sigma_repeat_mm"]), float(row["sigma_reprod_mm"]))
    pct_tol = 100.0 * 3.0 * s_grr / da
    cpk = (da - abs(float(row["mu_shift_mm"]))) / (3.0 * float(row["sigma_proc_mm"]))
    b10 = float(row["weibull_eta_h"]) * ((-math.log(0.90)) ** (1.0 / float(row["weibull_beta"])))
    return {"u_des": u_des, "r_u": r_u, "pct_tol": pct_tol, "cpk": cpk, "b10": b10}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/experimental-doe-msa-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/prototype-vv-rehearsal.csv")}

    # L1
    t1 = 0.45 * 9 + 0.35 * 3 + 0.20 * 3
    i1 = math.log2(1.0 / (2.0 / 5.0))
    sem1 = (4.0 / math.hypot(4.0, 3.0)) * (4.0 / math.hypot(0.0, 4.0))

    # L2
    u2 = 0.50 * ((320.0 - 100.0) / 300.0) + 0.30 * ((6.0 - 2.4) / 4.0) + 0.20 * ((50.0 - 20.0) / 40.0)
    dw2 = (0.760 - 0.680) / (0.250 + 0.150)
    ub2_rev = 0.60 * ((60.0 - 20.0) / (80.0 - 20.0)) + 0.40 * ((100.0 - 40.0) / (100.0 - 40.0))

    # L3
    vm3 = 2.20 * 5.0
    dpp3 = 64.0 * ((1.50 / 6.00) ** 2)
    re_dist3 = 9.0 ** 1.5

    # L4
    uc4 = math.sqrt((2.00 * 0.050) ** 2 + (10.0 * 0.015) ** 2 + 2.0 * (2.00 * 0.050) * (10.0 * 0.015) * 0.60)
    uc4_2 = math.hypot(0.080 / math.sqrt(16.0), 0.030 / math.sqrt(3.0))
    nu_eff4 = (math.hypot(0.080, 0.060) ** 4) / ((0.080 ** 4) / 4.0)

    # L5
    bias5 = 0.5 * 2.0 * (0.20 ** 2)
    se5 = 1.50 / math.sqrt(2500.0)
    stack_ratio5 = (0.050 + 0.100 + 0.100 + 0.200) / math.sqrt(
        0.050 ** 2 + 0.100 ** 2 + 0.100 ** 2 + 0.200 ** 2
    )

    # L6
    sgrr6 = math.hypot(0.015, 0.020)
    pct6 = 100.0 * (6.0 * sgrr6) / 1.500
    ndc6 = float(math.floor(1.41 * (0.090 / sgrr6)))
    sreprod6 = math.sqrt((0.000260 - 0.000100) / 2.0 + (0.003160 - 0.000260) / (10.0 * 2.0))

    # L7
    ca7 = -12.0 + 20.0 - 16.0 + 28.0
    ea7 = ca7 / 2.0
    ssa7 = (ca7 ** 2) / 4.0
    n_pow7 = float(math.ceil(2.0 * ((1.96 + 0.84) ** 2) * (2.50 ** 2) / (2.00 ** 2)))

    # L8
    runs8 = float(2 ** (6 - 2))
    words8 = float((2 ** 3) - 1)
    ebd8 = (14.0 - (-2.0)) / 2.0

    # L9
    dx2_9 = (1.5 / 3.0) * 1.0
    alpha9 = 8.0 ** 0.25
    tr9 = -2.0 + 1.0
    det9 = (-2.0) * 1.0 - (4.0 / 2.0) ** 2
    lmax9 = 0.5 * (tr9 + math.sqrt(tr9 ** 2 - 4.0 * det9))

    # L10
    el10 = (100.0 / (4.0 ** 2)) * ((21.0 - 20.0) ** 2 + 0.50 ** 2)
    sn10 = -10.0 * math.log10((2.0 ** 2 + 4.0 ** 2) / 2.0)
    el_adj10 = 2.00 * (40.0 ** 2) * ((1.00 / 50.0) ** 2)

    # L11
    cp11 = (10.12 - 9.88) / (6.0 * 0.025)
    cpk11 = min((10.12 - 10.03) / (3.0 * 0.025), (10.03 - 9.88) / (3.0 * 0.025))
    cpm11 = (10.300 - 9.700) / (6.0 * math.hypot(0.060, 10.080 - 10.000))

    # L12
    r12 = math.exp(-((1500.0 / 3000.0) ** 2.0))
    b10_12 = 5000.0 * ((-math.log(0.90)) ** (1.0 / 2.5))
    rtmr12 = 0.980 * (3.0 * (0.900 ** 2) - 2.0 * (0.900 ** 3))

    # L13
    ed02, ed03 = traces["ED02"], traces["ED03"]
    ed02_pct = (
        100.0
        * 6.0
        * math.hypot(float(ed02["sigma_repeat_mm"]), float(ed02["sigma_reprod_mm"]))
        / float(ed02["tolerance_width_mm"])
    )
    ed03_rel = math.exp(
        -((float(ed03["test_time_h"]) / float(ed03["weibull_eta_h"])) ** float(ed03["weibull_beta"]))
    )

    # L14
    ru14 = (2.0 * math.hypot(0.024, 0.032)) / 0.400
    cpk14 = (0.400 - 0.040) / (3.0 * 0.080)

    # L15 (project guide)
    r1m = eval_vv_candidate(reh["R_DES_1"])

    # L16 (15)
    cp_ratio15 = 0.080 / math.hypot(0.080, 0.060)
    u95_15 = 2.0 * math.hypot(0.030, 0.040)

    # L17 (16)
    eab16 = (12.0 + 4.0) / 2.0
    ecd16 = (12.0 - 4.0) / 2.0

    return {
        f"{CID}-1:qfd-importance": (t1, ""),
        f"{CID}-1:axiomatic-info": (i1, ""),
        f"{CID}-1:axiomatic-semangularity": (sem1, ""),
        f"{CID}-2:weighted-utility": (u2, ""),
        f"{CID}-2:weight-sensitivity": (dw2, ""),
        f"{CID}-2:minmax-rank-reversal": (ub2_rev, ""),
        f"{CID}-3:reynolds-velocity": (vm3, "m/s"),
        f"{CID}-3:euler-pressure": (dpp3, ""),
        f"{CID}-3:froude-reynolds-distortion": (re_dist3, ""),
        f"{CID}-4:gum-correlated-rss": (uc4, "W"),
        f"{CID}-4:type-ab-combine": (uc4_2, "N"),
        f"{CID}-4:welch-satterthwaite-dof": (nu_eff4, ""),
        f"{CID}-5:second-order-bias": (bias5, ""),
        f"{CID}-5:mc-standard-error": (se5, "mm"),
        f"{CID}-5:rss-vs-worstcase-stack": (stack_ratio5, ""),
        f"{CID}-6:grr-pct-tolerance": (pct6, ""),
        f"{CID}-6:grr-ndc": (ndc6, ""),
        f"{CID}-6:anova-reproducibility-sigma": (sreprod6, "mm"),
        f"{CID}-7:factorial-effect": (ea7, ""),
        f"{CID}-7:factorial-ss": (ssa7, ""),
        f"{CID}-7:two-sample-power-n": (n_pow7, ""),
        f"{CID}-8:fraction-runs": (runs8, ""),
        f"{CID}-8:defining-words-count": (words8, ""),
        f"{CID}-8:foldover-dealias-interaction": (ebd8, ""),
        f"{CID}-9:steepest-ascent-step": (dx2_9, ""),
        f"{CID}-9:ccd-alpha": (alpha9, ""),
        f"{CID}-9:canonical-eigenvalue-saddle": (lmax9, ""),
        f"{CID}-10:taguchi-loss": (el10, ""),
        f"{CID}-10:sn-smaller-better": (sn10, ""),
        f"{CID}-10:two-step-recentered-loss": (el_adj10, ""),
        f"{CID}-11:process-cp": (cp11, ""),
        f"{CID}-11:process-cpk": (cpk11, ""),
        f"{CID}-11:taguchi-cpm-capability": (cpm11, ""),
        f"{CID}-12:weibull-survival": (r12, ""),
        f"{CID}-12:weibull-b10": (b10_12, "h"),
        f"{CID}-12:tmr-k-out-of-n-reliability": (rtmr12, ""),
        f"{CID}-13:ed02-pct-tol": (ed02_pct, ""),
        f"{CID}-13:ed03-reliability": (ed03_rel, ""),
        f"{CID}-14:coupled-gum-ratio": (ru14, ""),
        f"{CID}-14:coupled-cpk": (cpk14, ""),
        f"{CID}-project-guide:rehearsal-r1-utility": (r1m["u_des"], ""),
        f"{CID}-project-guide:rehearsal-r1-b10": (r1m["b10"], "h"),
        f"{CID}-15:synth-cp-attenuation": (cp_ratio15, ""),
        f"{CID}-15:synth-u95": (u95_15, "mm"),
        f"{CID}-16:foldover-eab": (eab16, ""),
        f"{CID}-16:foldover-ecd": (ecd16, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/experimental-doe-msa-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/prototype-vv-rehearsal.csv")}

    ed06 = traces["ED06"]
    ed06_pct = (
        100.0
        * 6.0
        * math.hypot(float(ed06["sigma_repeat_mm"]), float(ed06["sigma_reprod_mm"]))
        / float(ed06["tolerance_width_mm"])
    )
    r2m = eval_vv_candidate(reh["R_DES_2"])

    return {
        (f"{CID}-1:qfd-importance", "qfd-02"): (0.40 * 9 + 0.40 * 3 + 0.20 * 1, ""),
        (f"{CID}-2:weighted-utility", "util-02"): (
            0.50 * ((280.0 - 100.0) / 300.0) + 0.30 * ((6.0 - 2.0) / 4.0) + 0.20 * ((50.0 - 30.0) / 40.0),
            "",
        ),
        (f"{CID}-3:reynolds-velocity", "vel-02"): (1.80 * 4.0, "m/s"),
        (f"{CID}-4:gum-correlated-rss", "gum-02"): (
            math.sqrt((3.00 * 0.040) ** 2 + (8.0 * 0.010) ** 2 + 2.0 * (3.00 * 0.040) * (8.0 * 0.010) * 0.50),
            "W",
        ),
        (f"{CID}-5:second-order-bias", "nl-02"): (0.5 * 3.0 * (0.30 ** 2), ""),
        (f"{CID}-6:grr-pct-tolerance", "grr-02"): (
            100.0 * 6.0 * math.hypot(0.012, 0.016) / 1.000,
            "",
        ),
        (f"{CID}-7:factorial-effect", "doe-02"): ((-10.0 + 22.0 - 14.0 + 30.0) / 2.0, ""),
        (f"{CID}-8:fraction-runs", "frac-02"): (float(2 ** (7 - 3)), ""),
        (f"{CID}-9:steepest-ascent-step", "rsm-02"): ((2.4 / 4.0) * 1.0, ""),
        (f"{CID}-10:taguchi-loss", "tag-02"): (
            (80.0 / (2.0 ** 2)) * ((10.5 - 10.0) ** 2 + 0.25 ** 2),
            "",
        ),
        (f"{CID}-11:process-cp", "spc-02"): ((25.15 - 24.85) / (6.0 * 0.030), ""),
        (f"{CID}-12:weibull-survival", "rel-02"): (math.exp(-((1200.0 / 4000.0) ** 2.0)), ""),
        (f"{CID}-13:ed02-pct-tol", "ed06-tol"): (ed06_pct, ""),
        (f"{CID}-14:coupled-gum-ratio", "coup-02"): ((2.0 * math.hypot(0.030, 0.040)) / 0.500, ""),
        (f"{CID}-project-guide:rehearsal-r1-utility", "r2-util"): (r2m["u_des"], ""),
        (f"{CID}-15:synth-cp-attenuation", "synth-02"): (0.120 / math.hypot(0.120, 0.050), ""),
        (f"{CID}-16:foldover-eab", "id-02"): ((14.0 + 2.0) / 2.0, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/experimental-doe-msa-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/prototype-vv-rehearsal.csv")}

    t1a = 0.50 * 9 + 0.30 * 3 + 0.20 * 0
    t1b = 0.50 * 3 + 0.30 * 9 + 0.20 * 3
    uc_ws = math.hypot(0.040, 0.030)
    var5 = (8.0 * 0.20) ** 2 + 0.5 * (2.0 ** 2) * (0.20 ** 4)
    ed03, ed04 = traces["ED03"], traces["ED04"]
    r1m, r2m = eval_vv_candidate(reh["R_DES_1"]), eval_vv_candidate(reh["R_DES_2"])

    return {
        f"{CID}-1:qfd-axiomatic-table": {
            "share_a": t1a / (t1a + t1b),
            "info_half": math.log2(4.0),
            "matrix_type": "0",
        },
        f"{CID}-2:pugh-pareto-table": {
            "pugh_net": 3.0,
            "util_p": 0.55 * 0.80 + 0.45 * 0.60,
            "util_q": 0.55 * 0.60 + 0.45 * 0.90,
            "pareto_status": "0",
        },
        f"{CID}-3:similitude-table": {
            "pi_count": 3.0,
            "froude_vm": 2.00 * math.sqrt(0.25),
            "nu_ratio": 0.25 ** 1.5,
            "conflict": "0",
        },
        f"{CID}-4:gum-budget-table": {
            "u_tri": 0.060 / math.sqrt(6.0),
            "u_norm": 0.080 / 2.0,
            "nu_eff": (uc_ws ** 4) / ((0.040 ** 4) / 4.0),
            "corr_sign": "0",
        },
        f"{CID}-5:nonlinear-budget-table": {
            "exact_std": math.sqrt(var5),
            "var_share1": (0.60 ** 2) / ((0.60 ** 2) + (0.20 ** 2)),
            "mc_factor": 25.0,
            "zero_sens": "0",
        },
        f"{CID}-6:msa-table": {
            "sigma_grr": math.hypot(0.009, 0.012),
            "pct_study": 100.0 * 0.015 / math.hypot(0.080, 0.015),
            "pct_tol": 100.0 * 6.0 * 0.015 / 0.750,
            "attenuation": "0",
        },
        f"{CID}-7:doe-center-table": {
            "e_ab": (12.0 - 20.0 - 16.0 + 28.0) / 2.0,
            "ss_curv": (4.0 * 3.0 * ((19.0 - 23.0) ** 2)) / 7.0,
            "ms_pe": 1.0,
            "curv_diag": "0",
        },
        f"{CID}-8:aliasing-table": {
            "res_num": 4.0,
            "alias_2fi_len": 2.0,
            "alias_a_check": "0",
            "fold_choice": "0",
        },
        f"{CID}-9:rsm-stationary-table": {
            "ccd_runs": 13.0,
            "xs1": 0.80,
            "ys": 90.0 + 0.5 * (6.0 * 0.80 + (-4.0) * (-0.60)),
            "canon_type": "0",
        },
        f"{CID}-10:taguchi-sn-table": {
            "sn_a": 10.0 * math.log10((40.0 ** 2) / 4.0),
            "sn_b": 10.0 * math.log10((44.0 ** 2) / 1.0),
            "sn_lb": -10.0 * math.log10(0.5 * (1.0 / 400.0 + 1.0 / 400.0)),
            "two_step": "0",
        },
        f"{CID}-11:spc-arl-table": {
            "ucl_x": 50.00 + 0.729 * 0.4118,
            "ucl_r": 2.282 * 0.4118,
            "arl_1": 1.0 / (0.5 * (1.0 + math.erf(0.0)) + 0.5 * (1.0 + math.erf(-6.0 / math.sqrt(2.0)))),
            "limit_rule": "0",
        },
        f"{CID}-12:reliability-alt-table": {
            "r_series": 0.90 * 0.90,
            "r_parallel": 1.0 - (1.0 - 0.90) ** 2,
            "arr_af": math.exp((0.650 / KB_EV_K) * (1.0 / 300.0 - 1.0 / 350.0)),
            "beta_regime": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ed03_ndc": float(
                math.floor(
                    1.41
                    * float(ed03["sigma_part_mm"])
                    / math.hypot(float(ed03["sigma_repeat_mm"]), float(ed03["sigma_reprod_mm"]))
                )
            ),
            "ed04_pct_pred": 100.0
            * 6.0
            * math.hypot(float(ed04["sigma_repeat_mm"]), float(ed04["sigma_reprod_mm"]))
            / float(ed04["tolerance_width_mm"]),
            "ed04_eff": 2.0 * float(ed04["doe_contrast_sum"]) / float(ed04["doe_total_runs"]),
            "ed04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "pct_tol_14": 100.0 * 3.0 * math.hypot(0.015, 0.020) / 0.400,
            "b10_14": 3800.0 * ((-math.log(0.90)) ** (1.0 / 2.20)),
            "lever_14": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ru": r1m["r_u"],
            "r1_pct": r1m["pct_tol"],
            "r2_cpk": r2m["cpk"],
            "r2_b10": r2m["b10"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "dpp": 45.0 / 9.0,
            "ea": 2.0 * 24.0 / 8.0,
            "ndc": float(math.floor(1.41 * 0.100 / 0.025)),
            "b10": 3000.0 * ((-math.log(0.90)) ** 0.50),
        },
        f"{CID}-16:identifiability-table": {
            "res_df": 0.0,
            "r_sq": 1.0,
            "op_probe": "0",
        },
    }


def test_engineering_design_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["statistics", "programming"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["physics-mechanics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert all(c["points"] == 0 for case in CASES for c in case["rubric"])

    numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert numeric_ids == set(expected_numeric_map())
    di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert di_ids == set(expected_di_map())

    for a in MANIFEST["assessments"]:
        if a["question_ids"]:
            assert a["points"] == sum(BANK[qid]["points"] for qid in a["question_ids"])
        else:
            assert a["points"] == 0

    expected_sources = {
        f"{CID}-ref-mit-2-007-spring-2009",
        f"{CID}-ref-mit-2-007-spring-2009-syllabus",
        f"{CID}-ref-mit-2-008-spring-2025-syllabus",
        f"{CID}-ref-mit-2-830j-spring-2008-syllabus",
        f"{CID}-ref-mit-16-881-summer-1998-syllabus",
        f"{CID}-ref-mit-esd-33-summer-2010-syllabus",
        f"{CID}-ref-mit-16-842-fall-2015-syllabus",
        f"{CID}-ref-nist-tn1297-uncertainty",
        f"{CID}-ref-nist-handbook-mpc",
        f"{CID}-ref-nist-handbook-pri",
        f"{CID}-ref-nist-handbook-pmc",
        f"{CID}-ref-nist-handbook-apr",
        f"{CID}-ref-eng-libretexts",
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
    for term in ("unreviewed", "formative-only", "fda", "ema", "clinical", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:patient dosing|human dosing regimen|phase [123] clinical|ind submission|"
        r"nda submission|510\(k\) clearance granted|commercial launch authorization)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_engineering_design_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_engineering_design_variant_items_recompute_and_grade(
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
def test_engineering_design_data_interpretation_items_recompute_and_grade(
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


def test_engineering_design_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == len(set(item["options"])) == 4
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == len(set(item["options"]))
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_engineering_design_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/experimental-doe-msa-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"block-A", "block-B"}

    for row in traces:
        sgrr = math.hypot(float(row["sigma_repeat_mm"]), float(row["sigma_reprod_mm"]))
        pct_pred = 100.0 * 6.0 * sgrr / float(row["tolerance_width_mm"])
        if row["evidence_status"] == "grr-tolerance-mismatch":
            assert abs(float(row["measured_pct_tol_grr"]) - pct_pred) > 10.0
        else:
            assert float(row["measured_pct_tol_grr"]) == pytest.approx(pct_pred, abs=0.02)

        eff_pred = 2.0 * float(row["doe_contrast_sum"]) / float(row["doe_total_runs"])
        assert float(row["measured_effect_mm"]) == pytest.approx(eff_pred, abs=0.002)

        if row["evidence_status"] == "reliability-channel-unrecorded":
            assert row["measured_reliability"] == ""
        else:
            r_pred = math.exp(
                -((float(row["test_time_h"]) / float(row["weibull_eta_h"])) ** float(row["weibull_beta"]))
            )
            assert float(row["measured_reliability"]) == pytest.approx(r_pred, abs=1e-5)

    for row in load_csv("assignments/prototype-vv-rehearsal.csv"):
        m = eval_vv_candidate(row)
        passes = (
            m["u_des"] >= 0.750
            and m["r_u"] <= 0.250
            and m["pct_tol"] <= 15.0
            and m["cpk"] >= 1.33
            and m["b10"] >= 1000.0
        )
        assert passes is (row["candidate_id"] == "R_DES_1")

    project_passing = []
    for row in load_csv("assessment-specs/prototype-vv-candidates.csv"):
        m = eval_vv_candidate(row)
        passes = (
            m["u_des"] >= 0.750
            and m["r_u"] <= 0.250
            and m["pct_tol"] <= 15.0
            and m["cpk"] >= 1.33
            and m["b10"] >= 1000.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_D1", "P_D4"]

    guide = (COURSE / "assignments/prototype-vv-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4"):
        assert cid in guide
    assert "18.00" in guide


def test_engineering_design_experimental_methods_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-10:symbolic-taguchi-expected-loss",
                "A_0 * (mu**2 - 2 * mu * m + m**2 + sigma**2) / d_0**2",
                "(A_0 / d_0**2) * (mu - m)**2",
            ),
            (
                f"{CID}-11:symbolic-process-capability-cp",
                "USL / (6 * sigma) - LSL / (6 * sigma)",
                "(USL - LSL) / (3 * sigma)",
            ),
        ],
        (
            f"{CID}-6:graph-grr-pct-tolerance-vs-sigma",
            f"{CID}-5:graph-nonlinear-taylor-bias",
        ),
    )


def test_engineering_design_experimental_methods_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:doe-msa-trace-audit-structured",
            f"{CID}-16:confounding-identifiability-structured",
        ),
    )
