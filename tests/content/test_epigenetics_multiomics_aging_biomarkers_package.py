"""Epigenetics, Chromatin Dynamics, Single-Cell Multi-Omics & Quantitative Aging Biomarkers
0.2.0 package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-clinical/biosafety scope tests.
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
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/epigenetics-multiomics-aging-biomarkers"
CID = "epigenetics-multiomics-aging-biomarkers"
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
    "emab-mit-7-91j",
    "emab-mit-7-91j-cal",
    "emab-mit-2-787j",
    "emab-nhgri-epigenomics",
    "emab-nia-biology",
    "emab-ncbi-epigenetics",
    "emab-ncbi-chromatin",
}
R_KJ = 8.3145e-3
RT298 = R_KJ * 298.15


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def cpg_drift(m0: float, em: float, ed: float, n_div: int) -> float:
    m_star = ed / (1.0 - em + ed)
    return m_star + (m0 - m_star) * ((em - ed) ** n_div)


def shannon_bits(m: float) -> float:
    return -m * math.log2(m) - (1.0 - m) * math.log2(1.0 - m)


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "wlc_bend":
        lp, l_wrap, rw = p
        return (lp * l_wrap / (2.0 * rw * rw)) * RT298
    if family == "boltz_open_pct":
        return 100.0 / (1.0 + math.exp(p[0] / RT298))
    if family == "acet_fold":
        return math.exp((p[0] * p[1]) / RT298)
    if family == "hill_pct":
        conc, ka, n_hill = p
        ratio = (conc / ka) ** n_hill
        return 100.0 * ratio / (1.0 + ratio)
    if family == "wre_root":
        kf, ke, sign = p
        return 0.5 * (1.0 + sign * math.sqrt(1.0 - 4.0 * ke / kf))
    if family == "wre_sep_pct":
        kf, ke = p
        return 50.0 * (1.0 - math.sqrt(1.0 - 4.0 * ke / kf))
    if family == "wre_ke_eff":
        k_enz, t_div = p
        return k_enz + math.log(2.0) / t_div
    if family == "kramers_fold":
        dn, dphi = p
        return math.exp(dn * dphi)
    if family == "cpg_eq_pct":
        em, ed = p
        return 100.0 * ed / (1.0 - em + ed)
    if family == "cpg_drift_pct":
        return 100.0 * cpg_drift(p[0], p[1], p[2], p[3])
    if family == "cpg_halflife":
        em, ed = p
        return -math.log(2.0) / math.log(em - ed)
    if family == "shannon":
        return shannon_bits(p[0])
    if family == "m_value":
        return math.log2(p[0] / (1.0 - p[0]))
    if family == "binom_se":
        prob, depth = p
        return math.sqrt(prob * (1.0 - prob) / depth)
    if family == "conv_corr_pct":
        obs, eps = p
        return 100.0 * (obs - eps) / (1.0 - eps)
    if family == "poisson_z":
        k_obs, lam = p
        return (k_obs - lam) / math.sqrt(lam)
    if family == "dropout_pct":
        return 100.0 * math.exp(-p[0])
    if family == "idf":
        n_cells, n_i = p
        return math.log(1.0 + n_cells / n_i)
    if family == "wnn_pct":
        s_rna, s_atac = p
        return 100.0 / (1.0 + math.exp(-(s_rna - s_atac)))
    if family == "moran_line4":
        z = p
        num = 2.0 * (z[0] * z[1] + z[1] * z[2] + z[2] * z[3])
        den = sum(v * v for v in z)
        return (4.0 / 6.0) * (num / den)
    if family == "decay_len":
        return math.sqrt(p[0] / p[1])
    if family == "lr_score":
        lig, rec, dist, lam = p
        return lig * rec * math.exp(-dist / lam)
    if family == "cells_spot":
        d_spot, a_cell = p
        return math.pi * ((d_spot / 2.0) ** 2) / a_cell
    if family == "two_type_pct":
        b_bulk, b1, b2 = p
        return 100.0 * (b_bulk - b2) / (b1 - b2)
    if family == "icc":
        sb, st = p
        return (sb * sb) / (sb * sb + st * st)
    if family == "icc_pct":
        sb, st = p
        return 100.0 * (sb * sb) / (sb * sb + st * st)
    if family == "pace_sd":
        st, dt = p
        return math.sqrt(2.0) * st / dt
    if family == "enet":
        w_ols, lam, alpha = p
        return max(0.0, w_ols - lam * alpha) / (1.0 + lam * (1.0 - alpha))
    if family == "mrdt":
        return math.log(2.0) / p[0]
    if family == "gomp_surv_pct":
        h0, alpha, t1, t2 = p
        dh = (h0 / alpha) * (math.exp(alpha * t2) - math.exp(alpha * t1))
        return 100.0 * math.exp(-dh)
    if family == "exp_val":
        return math.exp(p[0])
    if family == "sen_xstar":
        kap, beta, eta = p
        return kap * eta / (beta - eta)
    if family == "sen_thalf":
        k_clear, gamma = p
        return math.log(2.0) / (k_clear - gamma)
    if family == "sen_eta_crit":
        beta, kap, gamma = p
        return (math.sqrt(beta) - math.sqrt(gamma * kap)) ** 2
    if family == "sen_xcrit":
        beta, kap, gamma = p
        return math.sqrt(beta * kap / gamma) - kap
    if family == "tau_max":
        i0, icrit, ki = p
        return math.log(i0 / icrit) / ki
    if family == "age_reset_pct":
        ka, tau = p
        return 100.0 * (1.0 - math.exp(-ka * tau))
    if family == "pareto_reset_pct":
        ratio, s_sel = p
        return 100.0 * (1.0 - (ratio**s_sel))
    if family == "escape_pct":
        n_cells, p_esc = p
        return 100.0 * (1.0 - math.exp(-n_cells * p_esc))
    if family == "ln_gomp":
        h0, alpha, age = p
        return math.log(h0) + alpha * age
    if family == "pace_icc_dt_pct":
        sb, sc, st, dt = p
        vb = sb * sb
        vc = sc * sc
        vt = 2.0 * (st * st) / (dt * dt)
        return 100.0 * vb / (vb + vc + vt)
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:nuc-dna-bending-energy", "wlc_bend", [50.0, 50.0, 4.30]),
    (f"{CID}-1:nuc-site-exposure-pct", "boltz_open_pct", [6.00]),
    (f"{CID}-1:histone-acetylation-fold-access", "acet_fold", [3.0, 2.50]),
    (f"{CID}-1:chromatin-hill-open-pct", "hill_pct", [60.0, 40.0, 4.0]),
    (f"{CID}-2:wre-high-fixed-point", "wre_root", [0.60, 0.12, 1.0]),
    (f"{CID}-2:wre-effective-erasure-rate", "wre_ke_eff", [0.015, 24.0]),
    (f"{CID}-2:wre-kramers-dwell-ratio", "kramers_fold", [20.0, 0.18]),
    (f"{CID}-2:wre-separatrix-threshold-pct", "wre_sep_pct", [0.60, 0.12]),
    (f"{CID}-3:cpg-equilibrium-methylation-pct", "cpg_eq_pct", [0.960, 0.010]),
    (f"{CID}-3:cpg-drift-after-divisions-pct", "cpg_drift_pct", [0.900, 0.980, 0.005, 40]),
    (f"{CID}-3:cpg-relaxation-halflife-div", "cpg_halflife", [0.985, 0.005]),
    (f"{CID}-3:cpg-shannon-entropy-bits", "shannon", [0.20]),
    (f"{CID}-4:bs-array-mvalue", "m_value", [0.800]),
    (f"{CID}-4:bs-binomial-se-frac", "binom_se", [0.50, 100.0]),
    (f"{CID}-4:bs-conversion-corrected-pct", "conv_corr_pct", [0.1180, 0.0200]),
    (f"{CID}-4:bs-required-read-depth", "exact", [0.25 / (0.025**2)]),
    (f"{CID}-5:atac-tss-enrichment-score", "exact", [16.8 / 2.1]),
    (f"{CID}-5:chip-poisson-zscore", "poisson_z", [45.0, 9.0]),
    (f"{CID}-5:atac-frip-pct", "exact", [100.0 * 3_600_000 / 15_000_000]),
    (f"{CID}-5:peak-bh-qvalue", "exact", [(50_000 / 200) * 0.00012]),
    (f"{CID}-6:scmo-poisson-dropout-pct", "dropout_pct", [0.25]),
    (f"{CID}-6:scatac-idf-weight", "idf", [10_000.0, 200.0]),
    (f"{CID}-6:scmo-wnn-rna-weight-pct", "wnn_pct", [2.40, 1.20]),
    (f"{CID}-6:scmo-joint-variance-explained-pct", "exact", [100.0 * (1.0 - 110.0 / 500.0)]),
    (f"{CID}-7:spatial-morans-i", "moran_line4", [3.0, 1.0, -1.0, -3.0]),
    (f"{CID}-7:spatial-paracrine-decay-length", "decay_len", [36.0, 0.0025]),
    (f"{CID}-7:spatial-lr-proximity-score", "lr_score", [0.80, 0.75, 60.0, 120.0]),
    (f"{CID}-7:spatial-cells-per-spot", "cells_spot", [55.0, 220.0]),
    (f"{CID}-8:deconv-two-type-fraction-pct", "two_type_pct", [0.560, 0.800, 0.200]),
    (f"{CID}-8:deconv-simpson-bulk-shift", "exact", [(0.70 - 0.45) * (0.850 - 0.150)]),
    (f"{CID}-8:deconv-three-type-residual-pct", "exact", [30.0]),
    (f"{CID}-8:deconv-collinearity-se-pct", "exact", [100.0 * 0.015 / 0.10]),
    (f"{CID}-9:clock-icc-reliability", "icc", [4.0, 2.0]),
    (f"{CID}-9:clock-pace-slope-noise", "pace_sd", [1.50, 1.00]),
    (f"{CID}-9:clock-elastic-net-coef", "enet", [2.60, 0.50, 0.40]),
    (f"{CID}-9:clock-attenuated-slope", "exact", [0.080 * 0.65]),
    (f"{CID}-10:surv-gompertz-mrdt", "mrdt", [0.085]),
    (f"{CID}-10:surv-gompertz-ten-year-prob-pct", "gomp_surv_pct", [0.00010, 0.080, 60.0, 70.0]),
    (f"{CID}-10:surv-cox-hazard-ratio", "exp_val", [0.35 * 2.0]),
    (f"{CID}-10:surv-harrell-cindex", "exact", [(296.0 + 8.0) / 400.0]),
    (f"{CID}-11:sen-sr-steady-burden", "sen_xstar", [2.00, 0.50, 0.30]),
    (f"{CID}-11:sen-low-burden-halflife", "sen_thalf", [0.25, 0.05]),
    (f"{CID}-11:sen-sasp-concentration-ratio", "exact", [16.0]),
    (f"{CID}-11:sen-paracrine-tipping-eta", "sen_eta_crit", [0.64, 2.00, 0.08]),
    (f"{CID}-12:reprog-max-safe-pulse", "tau_max", [1.00, 0.70, 0.080]),
    (f"{CID}-12:reprog-age-reset-pct", "age_reset_pct", [0.25, 3.00]),
    (f"{CID}-12:reprog-pareto-reset-ceiling-pct", "pareto_reset_pct", [0.75, 3.00]),
    (f"{CID}-12:reprog-escape-prob-pct", "escape_pct", [10_000.0, 0.00005]),
    (f"{CID}-13:lab-cpg05-drift-pct", "cpg_drift_pct", [0.900, 0.980, 0.005, 40]),
    (f"{CID}-13:lab-dec05-spurious-shift", "exact", [40.0 * (0.5900 - 0.4400)]),
    (f"{CID}-14:amp-max-multiplex-samples", "exact", [(40_000_000 * 0.80) / (200 * 500)]),
    (f"{CID}-14:amp-unit-cost-reduction-fold", "exact", [280.0 / 25.0]),
    (f"{CID}-15:capstone-rbio1-icc-pct", "icc_pct", [4.0, 0.60]),
    (f"{CID}-15:capstone-pbio2-comp-shift", "exact", [0.20 * 0.65]),
    (f"{CID}-16:synth-pace-icc-dt-pct", "pace_icc_dt_pct", [0.25, 0.15, 0.50, 2.0]),
    (f"{CID}-16:synth-attenuated-hr-ratio", "exp_val", [0.50 * 0.60]),
    (f"{CID}-17:case-orthogonal-marker-snr", "exact", [0.160 / 0.020]),
    (f"{CID}-17:case-batch-inflation-fold", "exact", [(0.024 + 0.60 * 0.060) / 0.024]),
]

VARIANT_CASES = [
    (f"{CID}-1:nuc-dna-bending-energy", "q-02", "wlc_bend", [60.0, 50.0, 4.30]),
    (f"{CID}-2:wre-high-fixed-point", "q-02", "wre_root", [0.80, 0.12, 1.0]),
    (f"{CID}-3:cpg-equilibrium-methylation-pct", "q-02", "cpg_eq_pct", [0.970, 0.020]),
    (f"{CID}-4:bs-array-mvalue", "q-02", "m_value", [0.200]),
    (f"{CID}-5:atac-tss-enrichment-score", "q-02", "exact", [25.2 / 2.8]),
    (f"{CID}-6:scmo-poisson-dropout-pct", "q-02", "dropout_pct", [0.60]),
    (f"{CID}-7:spatial-morans-i", "q-02", "moran_line4", [4.0, 2.0, -2.0, -4.0]),
    (f"{CID}-8:deconv-two-type-fraction-pct", "q-02", "two_type_pct", [0.410, 0.800, 0.200]),
    (f"{CID}-9:clock-icc-reliability", "q-02", "icc", [3.0, 3.0]),
    (f"{CID}-10:surv-gompertz-mrdt", "q-02", "mrdt", [0.070]),
    (f"{CID}-11:sen-sr-steady-burden", "q-02", "sen_xstar", [2.00, 0.50, 0.40]),
    (f"{CID}-12:reprog-max-safe-pulse", "q-02", "tau_max", [1.00, 0.75, 0.080]),
    (f"{CID}-13:lab-cpg05-drift-pct", "q-02", "cpg_drift_pct", [0.900, 0.980, 0.005, 60]),
    (f"{CID}-14:amp-max-multiplex-samples", "q-02", "exact", [(60_000_000 * 0.75) / (250 * 500)]),
    (f"{CID}-15:capstone-rbio1-icc-pct", "q-02", "icc_pct", [4.5, 0.50]),
    (f"{CID}-16:synth-pace-icc-dt-pct", "q-02", "pace_icc_dt_pct", [0.25, 0.15, 0.50, 5.0]),
    (f"{CID}-17:case-orthogonal-marker-snr", "q-02", "exact", [0.160 / 0.032]),
]

DI_CASES = [
    (f"{CID}-1:nucleosome-repeat-periodicity-trace", "linker_bp", "exact", [192.0 - 147.0]),
    (f"{CID}-2:wre-bifurcation-trace", "critical_kf", "exact", [4.0 * 0.080]),
    (f"{CID}-3:cpg-island-vs-open-sea-trace", "m_after_20", "cpg_drift_pct", [0.050, 0.990, 0.010, 20]),
    (f"{CID}-4:bs-beta-heteroscedasticity-trace", "var_ratio_mid_vs_edge", "exact", [0.25 / (0.05 * 0.95)]),
    (f"{CID}-5:atac-fdr-peak-trace", "nfr_mono_ratio", "exact", [420_000 / 280_000]),
    (f"{CID}-6:scmo-modality-lag-trace", "matrix_sparsity_pct", "exact", [97.0]),
    (f"{CID}-7:spatial-nyquist-segmentation-trace", "nyquist_wavelength_um", "exact", [200.0]),
    (f"{CID}-8:deconv-clock-confounding-trace", "spurious_clock_years", "exact", [40.0 * 0.15 * 0.60]),
    (f"{CID}-9:clock-pc-denoising-trace", "pc_icc_pct", "icc_pct", [4.0, 0.50]),
    (f"{CID}-10:surv-makeham-calibration-trace", "age_equiv_years", "exact", [0.400 / 0.080]),
    (f"{CID}-11:sen-clearance-saturation-trace", "x_crit_pct", "sen_xcrit", [0.64, 2.00, 0.08]),
    (f"{CID}-12:reprog-selectivity-tradeoff-trace", "selectivity_ratio_s", "exact", [0.30 / 0.075]),
    (f"{CID}-13:lab-surv04-reconciliation", "surv04_ln_h", "ln_gomp", [0.00010, 0.080, 65.0]),
    (f"{CID}-14:amp-bom-pareto-trace", "effective_cost_per_pass", "exact", [25.0 / 0.80]),
    (f"{CID}-15:capstone-rehearsal-trace", "rbio1_hr_1sd", "exp_val", [0.32]),
    (f"{CID}-16:synth-variance-share-trace", "tech_var_share_pct", "exact", [100.0 * 0.125 / 0.210]),
    (f"{CID}-17:case-prentice-surrogate-trace", "predicted_hr_misleading", "exp_val", [-0.32]),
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


def test_package_structure_sources_objectives_and_nonclinical_disclaimers():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Epigenetics, Chromatin Dynamics, Single-Cell Multi-Omics & Quantitative Aging Biomarkers"
    )
    assert MANIFEST["domain"] == "Life sciences"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "molecular-biology",
        "genetics",
        "statistics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "computational-biology-bioinformatics",
        "geroscience",
        "stem-cell-biology",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert f"{CID}-15" in MANIFEST["duration"]["weeks"][12]["lesson_ids"]

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    for prereq_id in (
        "molecular-biology",
        "genetics",
        "statistics",
        "computational-biology-bioinformatics",
        "geroscience",
        "stem-cell-biology",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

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
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-epigenetic-biomarker-audit-guide.md"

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

    # All units valid in courselab.units, multiple_select has >= 1 false distractor,
    # and near-100% percentage tolerances never accept >= 100% (both numeric AND DI fields!)
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] < 100.0:
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])
                        if f["answer"] >= 80.0:
                            bad_resp = {
                                other["id"]: (
                                    "100 %"
                                    if other["id"] == f["id"]
                                    else (
                                        format_numeric(other["answer"], other["unit"])
                                        if other["type"] == "numeric"
                                        else str(other["answer"])
                                    )
                                )
                                for other in q["solution_spec"]["field_specs"]
                            }
                            assert not grade(q, AttemptRequest(response=bad_resp)).correct, (
                                q["id"],
                                f["id"],
                            )

    # 80 cards, 6 Case Studio prompts, 5 learner_resources CSVs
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
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(cr["points"] == 0 for c in CASES for cr in c["rubric"])
    assert len(MANIFEST["learner_resources"]) == 5
    for rel in MANIFEST["learner_resources"]:
        assert (COURSE / rel).is_file(), rel

    # Exactly 30 files in package
    assert len([p for p in COURSE.rglob("*") if p.is_file()]) == 30

    # Source provenance: ONLY vetted link-only emab-* IDs and all 7 used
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

    # Explicit non-clinical, non-diagnostic, synthetic-only, zero-human-dosing/wet-lab disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/12-partial-reprogramming-identity-attractor-bounds.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (COURSE / "modules/14-low-cost-targeted-amplicon-economics.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (COURSE / "modules/16-case-analysis-identifiability-nonclinical-audit.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-diagnostic",
        "synthetic-original",
        "human dosing",
        "biohazard",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, and zero CRLF (LF-only!) across package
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
    raw_item = BANK[qid]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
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


def test_near_100_percent_numeric_and_di_items_reject_100_percent():
    # Numeric / variant near-100% checks
    for item, vid in (
        (BANK[f"{CID}-15:capstone-rbio1-icc-pct"], "base"),
        (BANK[f"{CID}-15:capstone-rbio1-icc-pct"], "q-02"),
    ):
        resolved = resolve_variant(item, vid)
        spec = resolved["solution_spec"]
        assert spec["unit"] == "%"
        assert spec["answer"] + spec["tolerance"] < 100.0
        assert not grade(resolved, AttemptRequest(response="100 %")).correct
        assert not grade(resolved, AttemptRequest(response="100.0 %")).correct

    # Data-interpretation near-100% checks
    for qid, fid in (
        (f"{CID}-6:scmo-modality-lag-trace", "matrix_sparsity_pct"),
        (f"{CID}-9:clock-pc-denoising-trace", "pc_icc_pct"),
    ):
        item = BANK[qid]
        fspecs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
        spec = fspecs[fid]
        assert spec["unit"] == "%" and spec["answer"] > 90.0
        assert spec["answer"] + spec["tolerance"] < 100.0
        bad = {
            s["id"]: (
                "100 %"
                if s["id"] == fid
                else (
                    format_numeric(s["answer"], s["unit"])
                    if s["type"] == "numeric"
                    else str(s["answer"])
                )
            )
            for s in item["solution_spec"]["field_specs"]
        }
        assert not grade(item, AttemptRequest(response=bad)).correct, (qid, fid)


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = format_numeric(expected, other["unit"])
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    # Negative out-of-tolerance perturbation check (both upward and downward!)
    wrong_hi = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_lo = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_hi, spec["unit"])})
    ).correct, (qid, fid, "hi")
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_lo, spec["unit"])})
    ).correct, (qid, fid, "lo")


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(
                item, AttemptRequest(response=(ans + 1) % len(item["options"]))
            ).correct, qid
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


def test_epigenetics_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-4:symbolic-methylation-beta-value",
                "1 / (1 + (U + alpha) / M)",
                "U / (M + U + alpha)",
            ),
            (
                f"{CID}-8:symbolic-two-cell-mixing",
                "b_2 + f_1 * (b_1 - b_2)",
                "f_1 * b_2 + (1 - f_1) * b_1",
            ),
        ],
        (
            f"{CID}-8:graph-bulk-beta-immune-confounding",
            f"{CID}-10:graph-gompertz-log-hazard",
        ),
    )

    # Extra symbolic algebraic forms and disallowed function checks
    beta_item = BANK[f"{CID}-4:symbolic-methylation-beta-value"]
    bspec = beta_item["solution_spec"]
    assert equivalent("M * (M + U + alpha)**(-1)", bspec["expression"], bspec["variables"], bspec["assumptions"])
    with pytest.raises(SymbolicExpressionError):
        equivalent("log(M / (U + alpha))", bspec["expression"], bspec["variables"], bspec["assumptions"])

    mix_item = BANK[f"{CID}-8:symbolic-two-cell-mixing"]
    mspec = mix_item["solution_spec"]
    assert equivalent("f_1 * b_1 + b_2 - f_1 * b_2", mspec["expression"], mspec["variables"], mspec["assumptions"])
    with pytest.raises(SymbolicExpressionError):
        equivalent("exp(f_1 * b_1)", mspec["expression"], mspec["variables"], mspec["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_edge_cases():
    # 1. CpG epimutation drift CSV
    cpg = {r["sample_id"]: r for r in load_csv("labs/cpg-epimutation-drift-synthetic.csv")}
    assert len(cpg) == 10
    assert all(r["data_status"] == "synthetic-original" for r in cpg.values())
    assert cpg["CPG_09"]["rep_2_beta"] == "" and cpg["CPG_09"]["rep_3_beta"] == ""
    assert cpg["CPG_10"]["qc_status"] == "incomplete-bisulfite-conversion"
    assert cpg["CPG_10"]["model_beta"] == "" and cpg["CPG_10"]["shannon_H_bits"] == ""
    for sid in [f"CPG_0{i}" for i in range(1, 9)]:
        row = cpg[sid]
        assert row["qc_status"] == "ok"
        n_div = int(row["divisions_n"])
        exp_m = cpg_drift(0.900, 0.980, 0.005, n_div)
        exp_h = shannon_bits(exp_m)
        mean_b = (float(row["rep_1_beta"]) + float(row["rep_2_beta"]) + float(row["rep_3_beta"])) / 3.0
        assert float(row["model_beta"]) == pytest.approx(exp_m, abs=1e-3), sid
        assert mean_b == pytest.approx(exp_m, abs=1e-3), sid
        assert float(row["shannon_H_bits"]) == pytest.approx(exp_h, abs=1e-3), sid

    # 2. Bulk deconvolution panel CSV
    dec = {r["sample_id"]: r for r in load_csv("labs/bulk-deconvolution-panel-synthetic.csv")}
    assert len(dec) == 8
    assert all(r["data_status"] == "synthetic-original" for r in dec.values())
    for sid in [f"DEC_0{i}" for i in range(1, 7)]:
        row = dec[sid]
        assert row["qc_status"] == "ok"
        f_imm = float(row["true_f_imm"])
        exp_b = 0.2000 + 0.6000 * f_imm
        exp_shift = 40.0 * (exp_b - 0.4400)
        assert float(row["beta_bulk"]) == pytest.approx(exp_b, abs=1e-4), sid
        assert float(row["inferred_f_imm"]) == pytest.approx(f_imm, abs=1e-4), sid
        assert float(row["spurious_clock_shift_yr"]) == pytest.approx(exp_shift, abs=0.02), sid
        assert float(row["nnls_residual"]) <= 0.020, sid
    assert dec["DEC_07"]["qc_status"] == "unmodeled-stromal-infiltration"
    assert dec["DEC_07"]["inferred_f_imm"] == "" and float(dec["DEC_07"]["nnls_residual"]) > 0.15
    assert dec["DEC_08"]["qc_status"] == "missing-beta-readout" and dec["DEC_08"]["beta_bulk"] == ""

    # 3. Gompertz hazard cohort CSV
    surv = {r["bin_id"]: r for r in load_csv("labs/gompertz-hazard-cohort-synthetic.csv")}
    assert len(surv) == 8
    assert all(r["data_status"] == "synthetic-original" for r in surv.values())
    for bid in [f"SURV_0{i}" for i in range(1, 7)]:
        row = surv[bid]
        assert row["qc_status"] == "ok"
        age = float(row["age_yr"])
        exp_h = 0.00010 * math.exp(0.080 * age)
        assert float(row["annual_hazard_1_yr"]) == pytest.approx(exp_h, abs=1e-5), bid
        assert float(row["ln_hazard"]) == pytest.approx(math.log(exp_h), abs=1e-3), bid
        assert float(row["mrdt_yr"]) == pytest.approx(math.log(2.0) / 0.080, abs=1e-3), bid
    assert surv["SURV_07"]["qc_status"] == "makeham-extrinsic-floor" and surv["SURV_07"]["mrdt_yr"] == ""
    assert surv["SURV_08"]["qc_status"] == "right-censored-sparse" and surv["SURV_08"]["ln_hazard"] == ""


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    failed: set[str] = set()

    # Link 1: Bisulfite conversion & read depth
    p_corr: float | None = None
    se_max: float | None = None
    if row["conv_eff_pct"] == "" or row["read_depth_n"] == "":
        failed.add("missing-bisulfite-qc")
    else:
        conv = float(row["conv_eff_pct"])
        eps = 1.0 - conv / 100.0
        p_corr = (float(row["obs_beta_low"]) - eps) / (1.0 - eps)
        depth = float(row["read_depth_n"])
        se_max = 0.5 / math.sqrt(depth)
        if conv < 98.5:
            failed.add("low-conversion")
        if depth < 400.0:
            failed.add("low-read-depth")

    # Link 2: Bulk deconvolution & composition confounding
    nnls_res = float(row["nnls_residual"])
    delta_beta_comp = abs(float(row["delta_f_imm"])) * abs(float(row["beta_imm_diff"]))
    if nnls_res > 0.050:
        failed.add("unmodeled-celltype-residual")
    if delta_beta_comp > 0.040:
        failed.add("composition-confounded")

    # Link 3: Technical ICC & longitudinal pace noise
    icc: float | None = None
    if row["sigma_tech_yr"] == "":
        failed.add("missing-reliability-audit")
    else:
        sb = float(row["sigma_bio_yr"])
        st = float(row["sigma_tech_yr"])
        icc = (sb * sb) / (sb * sb + st * st)
        if icc < 0.90 or st > 0.80:
            failed.add("low-icc-noise")

    # Link 4: Cox & Gompertz survival calibration
    cox_b = float(row["cox_beta_per_sd"])
    alpha_g = float(row["gompertz_alpha_yr"])
    hr_1sd = math.exp(cox_b)
    dt_eq = cox_b / alpha_g
    if row["c_index"] == "":
        failed.add("missing-survival-audit")
    else:
        c_idx = float(row["c_index"])
        if hr_1sd < 1.25 or c_idx < 0.70:
            failed.add("weak-survival-calibration")

    # Link 5: Somatic identity preservation & age reset
    ident = float(row["identity_score"])
    reset = float(row["pulse_age_reset_pct"])
    if ident < 0.60:
        failed.add("identity-collapsed")
    elif ident < 0.75:
        failed.add("identity-erosion")
    if reset < 20.0:
        failed.add("insufficient-reset")

    return {
        "p_corr": p_corr,
        "se_max": se_max,
        "delta_beta_comp": delta_beta_comp,
        "icc": icc,
        "hr_1sd": hr_1sd,
        "dt_eq": dt_eq,
    }, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_BIO_1", "R_BIO_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_BIO_1"])
    assert m1["p_corr"] == pytest.approx(0.1000, abs=1e-4)
    assert m1["se_max"] == pytest.approx(0.0200, abs=1e-4)
    assert m1["delta_beta_comp"] == pytest.approx(0.030, abs=1e-4)
    assert m1["icc"] == pytest.approx(0.97800, abs=1e-4)
    assert m1["hr_1sd"] == pytest.approx(1.3771, abs=1e-3)
    assert m1["dt_eq"] == pytest.approx(4.00, abs=1e-3)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_BIO_2"])
    assert m2["p_corr"] == pytest.approx(0.1000, abs=1e-4)
    assert m2["delta_beta_comp"] == pytest.approx(0.090, abs=1e-4)
    assert m2["icc"] == pytest.approx(0.86207, abs=1e-4)
    assert f2 == {"low-conversion", "composition-confounded", "low-icc-noise"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_BIO_1", "P_BIO_2", "P_BIO_3", "P_BIO_4"}
    expected_fails = {
        "P_BIO_1": set(),
        "P_BIO_2": {"composition-confounded", "low-icc-noise"},
        "P_BIO_3": {"low-read-depth", "weak-survival-calibration"},
        "P_BIO_4": {
            "unmodeled-celltype-residual",
            "missing-reliability-audit",
            "missing-survival-audit",
            "identity-collapsed",
        },
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "97.80",
        "1.3771",
        "86.21",
        "98.78",
        "1.4333",
        "0.130",
        "1.1735",
        "identity-collapsed",
        "missing-reliability-audit",
        "missing-survival-audit",
    ):
        assert token in worked
