"""Synthetic Biology, Genetic Circuits & Genome Engineering 0.2.0 package validation,
provenance, CSV recalculations, symbolic/graph/variant grading, and biosafety/non-clinical scope tests.
"""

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
from courselab.symbolic import SymbolicExpressionError, equivalent
from courselab.units import parse_unit
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/synthetic-biology-genetic-circuits"
CID = "synthetic-biology-genetic-circuits"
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

VETTED_SOURCE_IDS = {
    "sbgc-mit-20-109",
    "sbgc-mit-20-109-syllabus",
    "sbgc-mit-20-180",
    "sbgc-mit-20-320",
    "sbgc-mit-7-91j",
    "sbgc-ncbi-synbio",
    "sbgc-nist-bio",
}
LN2 = math.log(2.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def bh_reject_count(pvalues: list[float], q: float) -> int:
    ordered = sorted(pvalues)
    m = len(ordered)
    return next((k for k in range(m, 0, -1) if ordered[k - 1] <= (k / m) * q + 1e-12), 0)


def effective_containment(decades: list[float], common_mode_decade: float | None) -> tuple[float, float]:
    p_ind = 10.0 ** (-sum(decades))
    if common_mode_decade is None:
        p_eff = p_ind
    else:
        p_cm = 10.0 ** (-common_mode_decade)
        p_eff = 1.0 - (1.0 - p_cm) * (1.0 - p_ind)
    return p_eff, -math.log10(p_eff)


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "pops_mrna":
        pops, gamma_m = p
        return 60.0 * pops / gamma_m
    if family == "rips_protein":
        rips, gamma_p = p
        return 60.0 * rips / gamma_p
    if family == "serial_term_pct":
        t1, t2 = p
        return 100.0 * (1.0 - (1.0 - t1) * (1.0 - t2))
    if family == "burst_size":
        k_rbs, gamma_m = p
        return 60.0 * k_rbs / gamma_m
    if family == "hill_rep":
        ymin, ymax, K, R, n = p
        return ymin + (ymax - ymin) * (K**n) / (K**n + R**n)
    if family == "ultrasens_span":
        return 81.0 ** (1.0 / p[0])
    if family == "geom_mean":
        return math.sqrt(p[0] * p[1])
    if family == "nar_gamma_eff":
        gamma, n, theta = p
        return gamma * (1.0 + n * theta)
    if family == "nar_sens":
        n, theta = p
        return 1.0 / (1.0 + n * theta)
    if family == "par_high":
        ratio, K = p
        return 0.5 * (ratio + math.sqrt(ratio * ratio - 4.0 * K * K))
    if family == "toggle_lam1_n2":
        u = p[0]
        return (u * u - 1.0) / (u * u + 1.0)
    if family == "toggle_u_plus":
        alpha = p[0]
        return 0.5 * (alpha + math.sqrt(alpha * alpha - 4.0))
    if family == "toggle_tsw":
        u, alpha, gamma = p
        return -math.log(1.0 - u / alpha) / gamma
    if family == "toggle_acrit":
        n = p[0]
        return n / ((n - 1.0) ** (1.0 + 1.0 / n))
    if family == "rep3_real":
        n, pstar = p
        s = n * (pstar**n) / (1.0 + pstar**n)
        return -1.0 + 0.5 * s
    if family == "rep6_rhs":
        s = p[0]
        return 3.0 * s * s / (4.0 - 2.0 * s)
    if family == "rep6_lhs":
        beta = p[0]
        return ((1.0 + beta) ** 2) / beta
    if family == "delay_tauc":
        gamma, k = p
        return math.acos(-gamma / k) / math.sqrt(k * k - gamma * gamma)
    if family == "delay_period":
        gamma, k = p
        return 2.0 * math.pi / math.sqrt(k * k - gamma * gamma)
    if family == "c1ffl_ton":
        gamma_y, ratio = p
        return math.log(1.0 / (1.0 - ratio)) / gamma_y
    if family == "pulse_tpeak":
        g1, g2 = p
        return math.log(g2 / g1) / (g2 - g1)
    if family == "pulse_zpeak":
        bz, gy, gz = p
        tp = math.log(gz / gy) / (gz - gy)
        return (bz / gz) * math.exp(-gy * tp)
    if family == "burden_g":
        g0, b, c = p
        return g0 / (1.0 + b * c)
    if family == "burden_prod":
        kprod, g0, b, c = p
        u = b * c
        return kprod * g0 * u / ((1.0 + u) ** 2)
    if family == "burden_s":
        b, c = p
        return (b * c) / (1.0 + b * c)
    if family == "runaway_y":
        beta, g0, kg = p
        return (beta / g0) / (1.0 - beta / (g0 * kg))
    if family == "t50":
        s, f0 = p
        return math.log((1.0 - f0) / f0) / s
    if family == "plasmid_loss_pct":
        return 100.0 * (2.0 ** (1 - 2 * p[0]))
    if family == "logistic_f_pct":
        s, f0, T = p
        e = math.exp(s * T)
        return 100.0 * (f0 * e) / (1.0 - f0 + f0 * e)
    if family == "crispri_fr":
        D_tot, w, K_d, eps = p
        c = D_tot * w / (1.0 + w)
        return (1.0 + c / K_d) / (1.0 + eps * c / K_d)
    if family == "crispri_mux_c":
        D_tot, w1, w2 = p
        return D_tot * w1 / (1.0 + w1 + w2)
    if family == "exp_val":
        return math.exp(p[0])
    if family == "be_pure_pct":
        et, eb = p
        return 100.0 * et * (1.0 - eb)
    if family == "be_purity_pct":
        et, eb = p
        pure = et * (1.0 - eb)
        mod = et + eb - et * eb
        return 100.0 * pure / mod
    if family == "lod_depth":
        beta, f_ot = p
        return -math.log(beta) / f_ot
    if family == "zero_upper_pct":
        alpha, N = p
        return 100.0 * (1.0 - alpha ** (1.0 / N))
    if family == "txtl_tx_yield":
        ktl, am, gm, kdep = p
        return (ktl * am) / (gm * kdep)
    if family == "txtl_coupled_yield":
        ktl, am, gm, kdep = p
        return (ktl * am) / (2.0 * kdep * (gm + kdep))
    if family == "mm_rate":
        vmax, D, Kd = p
        return vmax * D / (Kd + D)
    if family == "retro_R":
        ptot, Kd, x = p
        return ptot * Kd / ((Kd + x) ** 2)
    if family == "poisson_risk_pct":
        N, dsum = p
        return 100.0 * (1.0 - math.exp(-N * (10.0 ** (-dsum))))
    if family == "cm_decades":
        decs, dcm = p
        _, d_eff = effective_containment(decs, dcm)
        return d_eff
    if family == "cm_escapers":
        N, decs, dcm = p
        p_eff, _ = effective_containment(decs, dcm)
        return N * p_eff
    if family == "zero_esc_millions":
        alpha, p_target = p
        return (-math.log(alpha) / p_target) / 1e6
    if family == "rpu_bgsub":
        fs, fr, fa = p
        return (fs - fa) / (fr - fa)
    if family == "rss":
        return math.sqrt(sum(x * x for x in p))
    if family == "var_share_pct":
        r_target, r_other = p
        return 100.0 * (r_target**2) / (r_target**2 + r_other**2)
    if family == "hill_rep_sep":
        vmax, K, R = p
        y1 = vmax * K / (K + R)
        y2 = vmax * (K * K) / (K * K + R * R)
        return abs(y1 - y2)
    if family == "decay_sep":
        x0, g1, g2, t = p
        return abs(x0 * math.exp(-g1 * t) - x0 * math.exp(-g2 * t))
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:pops-steady-mrna", "pops_mrna", [0.20, 0.24]),
    (f"{CID}-1:rips-steady-protein", "rips_protein", [6.0, 0.020]),
    (f"{CID}-1:serial-terminator-efficiency", "serial_term_pct", [0.95, 0.90]),
    (f"{CID}-1:rpu-normalization", "exact", [1800.0 / 2400.0]),
    (f"{CID}-2:hill-repression-output", "hill_rep", [2.0, 102.0, 20.0, 40.0, 2]),
    (f"{CID}-2:dynamic-range-ratio", "exact", [102.0 / 2.0]),
    (f"{CID}-2:ultrasensitivity-span", "ultrasens_span", [4]),
    (f"{CID}-2:cascade-optimal-k", "geom_mean", [4.0, 80.0]),
    (f"{CID}-3:nar-effective-rate", "nar_gamma_eff", [0.020, 2, 0.50]),
    (f"{CID}-3:nar-ballistic-halftime", "exact", [20.0 / (2.0 * 10.0)]),
    (f"{CID}-3:nar-sensitivity-buffering", "nar_sens", [3, 8.0 / 9.0]),
    (f"{CID}-3:par-high-steady-state", "par_high", [50.0, 20.0]),
    (f"{CID}-4:toggle-saddle-eigenvalue", "toggle_lam1_n2", [2.0]),
    (f"{CID}-4:toggle-high-attractor", "toggle_u_plus", [10.0]),
    (f"{CID}-4:toggle-switching-pulse", "toggle_tsw", [2.0, 10.0, 0.020]),
    (f"{CID}-4:toggle-critical-alpha-n3", "toggle_acrit", [3]),
    (f"{CID}-5:repressilator-3ode-realpart", "rep3_real", [3, 2.0]),
    (f"{CID}-5:repressilator-6ode-rhs", "rep6_rhs", [1.60]),
    (f"{CID}-5:delay-oscillator-tauc", "delay_tauc", [0.050, 0.100]),
    (f"{CID}-5:delay-oscillator-period", "delay_period", [0.050, 0.100]),
    (f"{CID}-6:c1ffl-turn-on-delay", "c1ffl_ton", [0.040, 0.50]),
    (f"{CID}-6:i1ffl-pulse-tpeak", "pulse_tpeak", [0.050, 0.150]),
    (f"{CID}-6:i1ffl-pulse-zpeak", "pulse_zpeak", [12.0, 0.050, 0.150]),
    (f"{CID}-6:i1ffl-adapted-setpoint", "exact", [(200.0 * 0.050) / (2.0 * 0.250)]),
    (f"{CID}-7:burden-growth-rate", "burden_g", [1.20, 0.05, 10.0]),
    (f"{CID}-7:burden-productivity-peak", "burden_prod", [100.0, 1.20, 0.05, 20.0]),
    (f"{CID}-7:ribosome-crosstalk-drop", "exact", [100.0 * 1.25 / 1.75]),
    (f"{CID}-7:growth-runaway-ceiling", "runaway_y", [36.0, 1.20, 50.0]),
    (f"{CID}-8:evolutionary-t50", "t50", [0.200, 0.001]),
    (f"{CID}-8:binomial-plasmid-loss-pct", "plasmid_loss_pct", [5]),
    (f"{CID}-8:logistic-mutant-fraction-pct", "logistic_f_pct", [0.200, 0.001, 20.0]),
    (f"{CID}-8:mutation-selection-eq-pct", "exact", [100.0 * 0.0002 / 0.050]),
    (f"{CID}-9:crispri-single-fr", "crispri_fr", [100.0, 19.0, 5.0, 0.0]),
    (f"{CID}-9:crispri-leaky-fr", "crispri_fr", [100.0, 19.0, 5.0, 0.020]),
    (f"{CID}-9:crispri-mux-complex", "crispri_mux_c", [100.0, 19.0, 20.0]),
    (f"{CID}-9:crispri-opt-concentration", "geom_mean", [5.0, 500.0]),
    (f"{CID}-10:base-edit-pure-yield", "be_pure_pct", [0.60, 0.25]),
    (f"{CID}-10:base-edit-product-purity", "be_purity_pct", [0.60, 0.25]),
    (f"{CID}-10:offtarget-lod-depth", "lod_depth", [0.05, 0.0020]),
    (f"{CID}-10:zero-read-upper-bound-pct", "zero_upper_pct", [0.05, 1000]),
    (f"{CID}-11:txtl-tx-limited-yield", "txtl_tx_yield", [0.50, 4.0, 0.080, 0.020]),
    (f"{CID}-11:txtl-coupled-yield", "txtl_coupled_yield", [0.50, 4.0, 0.080, 0.020]),
    (f"{CID}-11:txtl-template-saturation", "mm_rate", [6.0, 10.0, 5.0]),
    (f"{CID}-11:retroactivity-loading-factor", "retro_R", [40.0, 10.0, 10.0]),
    (f"{CID}-12:biocontainment-poisson-risk-pct", "poisson_risk_pct", [1e8, 8.0]),
    (f"{CID}-12:common-mode-effective-decades", "cm_decades", [[4.0, 4.0, 4.0], 5.0]),
    (f"{CID}-12:common-mode-expected-escapers", "cm_escapers", [1e8, [5.0, 5.0], 7.0]),
    (f"{CID}-12:zero-escaper-sample-size-millions", "zero_esc_millions", [0.05, 1e-8]),
    (f"{CID}-13:metrology-rpu-bgsub", "rpu_bgsub", [5200.0, 2700.0, 200.0]),
    (f"{CID}-13:uncertainty-type-ab-combined", "rss", [1.00, 2.40]),
    (f"{CID}-14:lab-tc04-mefl", "exact", [22.0 * 1000.0]),
    (f"{CID}-14:lab-bg04-productivity", "burden_prod", [100.0, 1.20, 0.05, 20.0]),
    (f"{CID}-15:capstone-rsyn1-t50", "t50", [0.200, 0.001]),
    (f"{CID}-15:capstone-psyn2-t50", "t50", [0.35 / 1.35, 0.010]),
    (f"{CID}-16:synthesis-upgraded-output", "hill_rep", [0.0, 100.0, 20.0, 80.0, 2]),
    (f"{CID}-16:synthesis-upgraded-t50", "t50", [2.0 / 3.0, 0.001]),
    (f"{CID}-17:case-hill-separation", "hill_rep_sep", [100.0, 20.0, 40.0]),
    (f"{CID}-17:case-retroactivity-probe-sep", "decay_sep", [100.0, 0.020, 0.060, 20.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:pops-steady-mrna", "q-02", "pops_mrna", [0.30, 0.20]),
    (f"{CID}-2:hill-repression-output", "q-02", "hill_rep", [4.0, 84.0, 20.0, 60.0, 2]),
    (f"{CID}-3:nar-effective-rate", "q-02", "nar_gamma_eff", [0.030, 3, 0.80]),
    (f"{CID}-4:toggle-saddle-eigenvalue", "q-02", "toggle_lam1_n2", [1.50]),
    (f"{CID}-5:repressilator-3ode-realpart", "q-02", "rep3_real", [4, 2.0]),
    (f"{CID}-6:c1ffl-turn-on-delay", "q-02", "c1ffl_ton", [0.050, 0.75]),
    (f"{CID}-7:burden-growth-rate", "q-02", "burden_g", [1.20, 0.05, 40.0]),
    (f"{CID}-8:evolutionary-t50", "q-02", "t50", [0.500, 0.001]),
    (f"{CID}-9:crispri-single-fr", "q-02", "crispri_fr", [100.0, 9.0, 4.0, 0.0]),
    (f"{CID}-10:base-edit-pure-yield", "q-02", "be_pure_pct", [0.80, 0.20]),
    (f"{CID}-11:txtl-tx-limited-yield", "q-02", "txtl_tx_yield", [0.40, 6.0, 0.100, 0.025]),
    (f"{CID}-12:biocontainment-poisson-risk-pct", "q-02", "poisson_risk_pct", [1e8, 10.0]),
    (f"{CID}-13:metrology-rpu-bgsub", "q-02", "rpu_bgsub", [7800.0, 2200.0, 200.0]),
    (f"{CID}-14:lab-tc04-mefl", "q-02", "exact", [52.0 * 1000.0]),
    (f"{CID}-15:capstone-rsyn1-t50", "q-02", "t50", [1.0 / 6.0, 0.001]),
    (f"{CID}-16:synthesis-upgraded-output", "q-02", "hill_rep", [0.0, 100.0, 20.0, 60.0, 2]),
    (f"{CID}-17:case-hill-separation", "q-02", "hill_rep_sep", [100.0, 20.0, 60.0]),
]

DI_CASES = [
    (f"{CID}-1:burst-size-parts-trace", "burst_size", "burst_size", [0.12, 0.24]),
    (f"{CID}-2:cascade-leakiness-trace", "theta_high", "hill_rep", [0.0, 1.0, 20.0, 4.0, 2]),
    (f"{CID}-3:par-threshold-trace", "relax_ratio", "exact", [1.0 - 2.0 * (1.0 - 1600.0 / 2000.0)]),
    (f"{CID}-4:toggle-monostable-trace", "lambda_1", "toggle_lam1_n2", [0.80]),
    (f"{CID}-5:repressilator-beta-ratio-trace", "lhs_stable", "rep6_lhs", [0.10]),
    (f"{CID}-6:i1ffl-fcd-invariance-trace", "z_transient", "exact", [20.0 * (4.0 / 2.50)]),
    (f"{CID}-7:overload-tradeoff-trace", "selective_cost", "burden_s", [0.05, 60.0]),
    (f"{CID}-8:burden-vs-f0-lever-trace", "t50_option_b", "t50", [0.200, 0.0001]),
    (f"{CID}-9:crispri-mismatch-specificity-trace", "spec_ratio", "exp_val", [3.0]),
    (f"{CID}-10:offtarget-bh-audit-trace", "bh_hits", "exact", [float(bh_reject_count([0.0005, 0.0040, 0.0150, 0.0320, 0.1200, 0.4100, 0.6500, 0.8900], 0.05))]),
    (f"{CID}-11:txtl-mrna-peak-trace", "mrna_tpeak", "pulse_tpeak", [0.020, 0.080]),
    (f"{CID}-12:biocontainment-scaling-trace", "min_decades", "exact", [-math.log10(0.01005 / 1e8)]),
    (f"{CID}-13:dr-uncertainty-budget-trace", "leak_var_share_pct", "var_share_pct", [0.10, 0.03]),
    (f"{CID}-14:lab-bc05-reconciliation", "bc05_escapers", "cm_escapers", [1e8, [4.0, 4.0, 4.0], 5.0]),
    (f"{CID}-15:capstone-rehearsal-trace", "psyn2_lambda1", "toggle_lam1_n2", [0.80]),
    (f"{CID}-16:synthesis-elasticity-trace", "prod_elasticity", "exact", [(1.0 - 0.50) / (1.0 + 0.50)]),
    (f"{CID}-17:case-snr-discrimination-trace", "snr_40nm", "exact", [calc("hill_rep_sep", [100.0, 20.0, 40.0]) / 3.20]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_sources_objectives_and_biosafety_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Synthetic Biology, Genetic Circuits & Genome Engineering"
    assert MANIFEST["domain"] == "Bioengineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "molecular-biology",
        "genetics",
        "differential-equations",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "computational-biology-bioinformatics",
        "biochemistry",
        "bioreactors",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(set(o["course_outcome_ids"]) <= outcome_ids for o in MANIFEST["lesson_objectives"])

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if lesson["reading"].startswith("assignments/") and "capstone project guide:" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-circuit-audit-guide.md"

    # 118 questions, exact type breakdown, 0 unpracticed objectives
    assert len(BANK) == 118
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 58,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 17,
        "structured": 5,
    }
    assert len(NUM_CASES) == 58
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # All units valid in courselab.units and every multiple_select has >= 1 false distractor
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])

    # 80 cards, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Source provenance: ONLY vetted link-only sbgc-* IDs and all 7 used
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == VETTED_SOURCE_IDS
    for sid in sorted(used_sources):
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    # Validate JSON schemas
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

    # Explicit non-clinical, non-GMP, synthetic-only, zero-wet-lab disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/10-base-editing-offtarget-statistical-auditing.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/12-biocontainment-escape-probability-analysis.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-gmp",
        "synthetic-original",
        "defensive",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, and zero CRLF across package
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label):
        if isinstance(obj, str):
            assert not raw_exp_any_case.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for i, x in enumerate(obj):
                walk_json(x, f"{path_label}[{i}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k not in skip_keys:
                    walk_json(v, f"{path_label}.{k}")

    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            p for p in code_span.split(path.read_text(encoding="utf-8")) if not code_span.fullmatch(p)
        )
        assert not raw_exp_any_case.search(prose), path
        assert not long_dec.search(prose), path
    for path in sorted(COURSE.rglob("*.json")):
        walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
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
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            good = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            bad = {f["id"]: str((f["answer"] + 1) % 4) for f in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_items_grade_via_symbolic_and_grading():
    cases = [
        (
            f"{CID}-2:symbolic-hill-repression",
            ["V_max * K**2 / (K**2 + R**2)", "V_max / (1 + (R / K)**2)", "V_max * K^2 / (R^2 + K^2)"],
            ["V_max * R**2 / (K**2 + R**2)", "V_max * K / (K + R)", "V_max * K**2 / (K**2 + R)"],
            "V_max * exp(-R / K)",
        ),
        (
            f"{CID}-7:symbolic-burden-growth",
            ["g_0 / (1 + b * c)", "g_0 * (1 + c * b)**(-1)", "g_0 / (b * c + 1)"],
            ["g_0 * (1 + b * c)", "g_0 / (1 + b + c)", "g_0 * b * c / (1 + b * c)"],
            "g_0 * log(1 + b * c)",
        ),
    ]
    for qid, good_exprs, wrong_exprs, disallowed_expr in cases:
        item = BANK[qid]
        spec = item["solution_spec"]
        assert item["type"] == "symbolic"
        for expr in good_exprs:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        for expr in wrong_exprs:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert not grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        with pytest.raises(SymbolicExpressionError):
            equivalent(disallowed_expr, spec["expression"], spec["variables"], spec["assumptions"])
        disallowed_res = grade(item, AttemptRequest(response=disallowed_expr))
        assert not disallowed_res.correct and disallowed_res.feedback.diagnosis == "malformed_response"


def test_graph_items_recompute_and_grade():
    for qid in (
        f"{CID}-2:graph-hill-repressor-curve",
        f"{CID}-7:graph-burden-growth-curve",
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


def test_virtual_lab_csvs_recalculate_and_preserve_edge_cases():
    # 1. Transfer-curve RPU CSV
    tc = {r["dose_id"]: r for r in load_csv("labs/transfer-curve-rpu-synthetic.csv")}
    assert len(tc) == 10
    assert all(r["data_status"] == "synthetic-original" for r in tc.values())
    assert tc["TC_09"]["rep_2_rpu"] == "" and tc["TC_09"]["rep_3_rpu"] == ""
    assert tc["TC_10"]["qc_status"] == "detector-saturated"
    for did in [f"TC_0{i}" for i in range(1, 9)]:
        row = tc[did]
        assert row["qc_status"] == "ok"
        mean_rpu = (float(row["rep_1_rpu"]) + float(row["rep_2_rpu"]) + float(row["rep_3_rpu"])) / 3.0
        R = float(row["repressor_nM"])
        model = 2.0 + 100.0 * (400.0 / (400.0 + R * R))
        assert mean_rpu == pytest.approx(model, abs=0.01), did

    # 2. Burden growth feedback CSV
    bg = {r["run_id"]: r for r in load_csv("labs/burden-growth-feedback-synthetic.csv")}
    assert len(bg) == 8
    assert all(r["data_status"] == "synthetic-original" for r in bg.values())
    for rid in [f"BG_0{i}" for i in range(1, 7)]:
        row = bg[rid]
        c = float(row["burden_index_c"])
        g0 = float(row["g0_1_h"])
        b = float(row["burden_coeff_b"])
        u = b * c
        assert float(row["observed_growth_1_h"]) == pytest.approx(g0 / (1.0 + u), abs=1e-4)
        assert float(row["selective_cost_s"]) == pytest.approx(u / (1.0 + u), abs=1e-4)
        assert float(row["observed_prod_rpu_h"]) == pytest.approx(100.0 * g0 * u / ((1.0 + u) ** 2), abs=1e-4)
    assert bg["BG_07"]["status"] == "viability-collapsed" and bg["BG_07"]["observed_prod_rpu_h"] == ""
    assert float(bg["BG_07"]["observed_growth_1_h"]) == pytest.approx(0.2000, abs=1e-4)
    assert bg["BG_08"]["status"] == "missing-growth-assay" and bg["BG_08"]["observed_growth_1_h"] == ""

    # 3. Biocontainment escape audit CSV
    bc = {r["arch_id"]: r for r in load_csv("labs/biocontainment-escape-audit-synthetic.csv")}
    assert len(bc) == 8
    assert all(r["data_status"] == "synthetic-original" for r in bc.values())
    for aid in [f"BC_0{i}" for i in range(1, 8)]:
        row = bc[aid]
        decs = [float(row[k]) for k in ("decades_1", "decades_2", "decades_3") if row[k] != ""]
        dcm = float(row["common_mode_decades"]) if row["common_mode_decades"] != "" else None
        p_eff, d_eff = effective_containment(decs, dcm)
        lam = (10.0 ** float(row["n_cells_log10"])) * p_eff
        assert float(row["effective_decades"]) == pytest.approx(d_eff, abs=1e-4), aid
        assert float(row["expected_escapers"]) == pytest.approx(lam, abs=1e-3), aid
    assert bc["BC_08"]["decades_2"] == "" and bc["BC_08"]["independence_status"] == "missing-layer2-assay"


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    dr = float(row["y_max_rpu"]) / float(row["y_min_rpu"])
    alpha = float(row["toggle_alpha"])
    u_star = float(row["toggle_u_star"])
    assert u_star * (1.0 + u_star * u_star) == pytest.approx(alpha, abs=1e-4)
    lam1 = (u_star * u_star - 1.0) / (u_star * u_star + 1.0)
    g0 = float(row["g0_1_h"])
    b = float(row["burden_coeff_b"])
    c = float(row["burden_index_c"])
    g = g0 / (1.0 + b * c)
    retention = g / g0
    s = (b * c) / (1.0 + b * c)
    f0 = float(row["f0_mutant"])
    t50 = math.log((1.0 - f0) / f0) / s

    failed: set[str] = set()
    if dr < 25.0:
        failed.add("dynamic-range")
    if lam1 < 0.25:
        failed.add("bistability")
    if g < 0.25:
        failed.add("burden-collapsed")
    elif retention < 0.70:
        failed.add("burden")
    if t50 < 25.0:
        failed.add("evolution")

    d_eff: float | None = None
    if row["decades_1"] == "" or row["decades_2"] == "":
        failed.add("missing-containment")
    else:
        decs = [float(row["decades_1"]), float(row["decades_2"])]
        dcm = float(row["common_mode_decades"]) if row["common_mode_decades"] != "" else None
        _, d_eff = effective_containment(decs, dcm)
        if row["independence_status"] != "independent" and d_eff < 8.0:
            failed.add("containment-coupled")
        elif d_eff < 8.0:
            failed.add("containment")
    return {"dr": dr, "lam1": lam1, "g": g, "t50": t50, "d_eff": d_eff}, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_SYN_1", "R_SYN_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_SYN_1"])
    assert m1["dr"] == pytest.approx(50.0)
    assert m1["lam1"] == pytest.approx(0.60)
    assert m1["g"] == pytest.approx(0.96)
    assert m1["t50"] == pytest.approx(math.log(999.0) / 0.20, abs=1e-3)
    assert m1["d_eff"] == pytest.approx(9.0)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_SYN_2"])
    assert m2["d_eff"] == pytest.approx(5.50, abs=1e-3)
    assert f2 == {"burden", "evolution", "containment-coupled"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_SYN_1", "P_SYN_2", "P_SYN_3", "P_SYN_4"}
    expected_fails = {
        "P_SYN_1": set(),
        "P_SYN_2": {"bistability", "evolution"},
        "P_SYN_3": {"dynamic-range", "containment-coupled"},
        "P_SYN_4": {"burden-collapsed", "evolution", "missing-containment"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("50.00", "+0.6000", "34.534", "13.814", "41.441", "17.724", "-0.2195", "8.288", "missing-layer2-assay"):
        assert token in worked
