"""Computational Biology, Bioinformatics & Systems Modeling 0.2.0 package validation,
provenance, CSV recalculations, symbolic/graph grading, and non-clinical scope tests.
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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/computational-biology-bioinformatics"
CID = "computational-biology-bioinformatics"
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
    "cbb-mit-7-91j",
    "cbb-mit-7-91j-syllabus",
    "cbb-mit-6-047",
    "cbb-mit-20-320",
    "cbb-ncbi-blast",
    "cbb-ncbi-handbook",
}
LN2 = math.log(2.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def solve_core_fba(u_max: float, o_max: float, atpm: float) -> dict[str, float | str] | None:
    """Independent exact solver for the 3-metabolite, 5-flux core FBA linear program."""
    max_atp = 2.0 * u_max + 10.0 * min(o_max, 2.0 * u_max)
    if max_atp < atpm - 1e-12:
        return None
    v_bio_o2 = (2.0 * u_max + 10.0 * o_max - atpm) / 20.0
    v_ferm_o2 = 2.0 * u_max - o_max - v_bio_o2
    if v_ferm_o2 >= -1e-12:
        return {
            "v_bio": v_bio_o2,
            "v_resp": o_max,
            "v_ferm": max(0.0, v_ferm_o2),
            "regime": "oxygen-limited-overflow" if o_max > 0 else "anaerobic-fermentative",
        }
    v_bio_c = (22.0 * u_max - atpm) / 30.0
    return {
        "v_bio": v_bio_c,
        "v_resp": 2.0 * u_max - v_bio_c,
        "v_ferm": 0.0,
        "regime": "carbon-limited-respiratory",
    }


def bh_reject_count(pvalues: list[float], q: float) -> int:
    ordered = sorted(pvalues)
    m = len(ordered)
    return next((k for k in range(m, 0, -1) if ordered[k - 1] <= (k / m) * q + 1e-12), 0)


def calc(family: str, p: list) -> float:
    if family == "log_odds_bits":
        p_ab, q_a, q_b = p
        return math.log2(p_ab / (q_a * q_b))
    if family == "half_bit":
        p_ab, q_a, q_b = p
        return 2.0 * math.log2(p_ab / (q_a * q_b))
    if family == "entropy":
        return -sum(x * math.log2(x) for x in p[0] if x > 0)
    if family == "info_content":
        counts = p[0]
        total = sum(counts)
        probs = [c / total for c in counts]
        return 2.0 + sum(x * math.log2(x) for x in probs if x > 0)
    if family == "dinuc_odds":
        p_ab, q_a, q_b = p
        return p_ab / (q_a * q_b)
    if family == "exact":
        return float(p[0])
    if family == "affine_gap":
        g_open, g_ext, k = p
        return g_open + (k - 1) * g_ext
    if family == "bit_score":
        lam, K, S = p
        return (lam * S - math.log(K)) / LN2
    if family == "evalue_bits":
        m_eff, n_eff, bits = p
        return m_eff * n_eff * (2.0 ** (-bits))
    if family == "ka_pvalue":
        return 1.0 - math.exp(-p[0])
    if family == "seed_bound_pct":
        prob, w, blocks = p
        return 100.0 * (1.0 - (1.0 - prob**w) ** blocks)
    if family == "sojourn":
        return 1.0 / (1.0 - p[0])
    if family == "logsumexp_pair":
        u1, u2 = p
        m = max(u1, u2)
        return m + math.log(math.exp(u1 - m) + math.exp(u2 - m))
    if family == "phred_err":
        return 10.0 ** (-p[0] / 10.0)
    if family == "coverage":
        N, L, G = p
        return N * L / G
    if family == "lw_uncovered_pct":
        return 100.0 * math.exp(-p[0])
    if family == "lw_contigs":
        N, c, L, T = p
        return N * math.exp(-c * (1.0 - T / L))
    if family == "cpm":
        C, L = p
        return C / L * 1e6
    if family == "log2fc_cpm":
        cc, lc, ct, lt = p
        return math.log2((ct / lt) / (cc / lc))
    if family == "nb_var":
        mu, alpha = p
        return mu + alpha * mu * mu
    if family == "bcv_pct":
        return 100.0 * math.sqrt(p[0])
    if family == "bonf":
        alpha, m = p
        return alpha / m
    if family == "fwer_pct":
        alpha, m = p
        return 100.0 * (1.0 - (1.0 - alpha) ** m)
    if family == "bh_count":
        return float(bh_reject_count(p[0], p[1]))
    if family == "bh_padj_rank":
        pvals, rank = p
        ordered = sorted(pvals)
        m = len(ordered)
        adj = [0.0] * m
        running = 1.0
        for idx in range(m - 1, -1, -1):
            running = min(running, ordered[idx] * m / (idx + 1))
            adj[idx] = running
        return adj[rank - 1]
    if family == "sc_log_norm":
        U, L, s = p
        return math.log(1.0 + s * U / L)
    if family == "pca_eig":
        sv, N = p
        return (sv * sv) / (N - 1)
    if family == "pca_pve_pct":
        svs, k = p
        sq = [s * s for s in svs]
        return 100.0 * sum(sq[:k]) / sum(sq)
    if family == "fba_vbio":
        res = solve_core_fba(*p)
        assert res is not None
        return float(res["v_bio"])
    if family == "fba_vferm":
        res = solve_core_fba(*p)
        assert res is not None
        return float(res["v_ferm"])
    if family == "hill_act":
        x, K, n = p
        return (x**n) / (K**n + x**n)
    if family == "hill_rep_ss":
        y0, K, r, n = p
        return y0 * (K**n) / (K**n + r**n)
    if family == "halftime":
        return LN2 / p[0]
    if family == "toggle_lam1":
        n, u = p
        return -1.0 + n * (u**n) / (1.0 + u**n)
    if family == "gamma_eff":
        gamma, n, theta = p
        return gamma * (1.0 + n * theta)
    if family == "burst_fano":
        kp, gm, gp = p
        return 1.0 + (kp / gm) / (1.0 + gp / gm)
    if family == "poisson_cv_pct":
        return 100.0 / math.sqrt(p[0])
    if family == "jc_dist":
        return -0.75 * math.log(1.0 - (4.0 / 3.0) * p[0])
    if family == "nj_q":
        N, d_ab, r_a, r_b = p
        return (N - 2) * d_ab - r_a - r_b
    if family == "nj_dist":
        d_ac, d_bc, d_ab = p
        return 0.5 * (d_ac + d_bc - d_ab)
    if family == "het_log10_lr":
        D, k, eps = p
        return math.log10((0.5**D) / (((1.0 - eps) ** (D - k)) * (eps**k)))
    if family == "mae":
        yt, yp = p
        return sum(abs(a - b) for a, b in zip(yt, yp)) / len(yt)
    if family == "r2":
        yt, yp = p
        mean_y = sum(yt) / len(yt)
        sse = sum((a - b) ** 2 for a, b in zip(yt, yp))
        sst = sum((a - mean_y) ** 2 for a in yt)
        return 1.0 - sse / sst
    if family == "ridge_df":
        svs, lam = p
        return sum((d * d) / (d * d + lam) for d in svs)
    if family == "mutant_k":
        k_wt, delta_s = p
        return k_wt * (2.0 ** (-delta_s))
    if family == "hill_sep_pp":
        x, K = p
        return 100.0 * abs((x * x) / (K * K + x * x) - x / (K + x))
    if family == "transient_sep":
        y_ss, g1, g2, t = p
        return y_ss * abs((1.0 - math.exp(-g2 * t)) - (1.0 - math.exp(-g1 * t)))
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:log-odds-bits", "log_odds_bits", [0.0090, 0.015, 0.015]),
    (f"{CID}-1:half-bit-score", "half_bit", [0.00192, 0.015, 0.032]),
    (f"{CID}-1:shannon-entropy", "entropy", [[0.50, 0.25, 0.125, 0.125]]),
    (f"{CID}-1:information-content", "info_content", [[16, 2, 1, 1]]),
    (f"{CID}-2:nw-global-score", "exact", [6.0]),
    (f"{CID}-2:sw-local-score", "exact", [8.0]),
    (f"{CID}-2:affine-gap-cost", "affine_gap", [11.0, 1.0, 8]),
    (f"{CID}-2:dp-table-cells", "exact", [400.0 * 500.0]),
    (f"{CID}-3:bit-score-from-raw", "bit_score", [0.318, 0.134, 110.0]),
    (f"{CID}-3:evalue-from-bitscore", "evalue_bits", [200.0, 5_000_000.0, 35.0]),
    (f"{CID}-3:pvalue-from-evalue", "ka_pvalue", [0.50]),
    (f"{CID}-3:seed-block-sensitivity", "seed_bound_pct", [0.85, 10, 6]),
    (f"{CID}-4:hmm-sojourn-length", "sojourn", [0.92]),
    (f"{CID}-4:viterbi-joint-prob", "exact", [0.5 * 0.8 * 0.8 * 0.2]),
    (f"{CID}-4:forward-total-likelihood", "exact", [0.196]),
    (f"{CID}-4:posterior-state-prob", "exact", [100.0 * 0.128 / 0.196]),
    (f"{CID}-5:phred-error-prob", "phred_err", [20.0]),
    (f"{CID}-5:coverage-depth", "coverage", [200_000.0, 150.0, 3_000_000.0]),
    (f"{CID}-5:lander-waterman-uncovered-pct", "lw_uncovered_pct", [5.0]),
    (f"{CID}-5:lander-waterman-contigs", "lw_contigs", [160_000.0, 6.0, 150.0, 30.0]),
    (f"{CID}-6:cpm-calculation", "cpm", [450.0, 2_500_000.0]),
    (f"{CID}-6:log2-fold-change", "log2fc_cpm", [300.0, 2_000_000.0, 900.0, 3_000_000.0]),
    (f"{CID}-6:nb-variance", "nb_var", [400.0, 0.05]),
    (f"{CID}-7:bonferroni-threshold", "bonf", [0.05, 250.0]),
    (f"{CID}-7:fwer-unadjusted-pct", "fwer_pct", [0.05, 15]),
    (f"{CID}-7:bh-discovery-count", "bh_count", [[0.001, 0.004, 0.014, 0.019, 0.024, 0.042, 0.18, 0.35, 0.61, 0.88], 0.05]),
    (f"{CID}-7:bh-adjusted-pvalue", "bh_padj_rank", [[0.001, 0.004, 0.014, 0.019, 0.024, 0.042, 0.18, 0.35, 0.61, 0.88], 4]),
    (f"{CID}-8:sc-log-norm", "sc_log_norm", [15.0, 5_000.0, 10_000.0]),
    (f"{CID}-8:pca-eigenvalue-from-sv", "pca_eig", [40.0, 101]),
    (f"{CID}-8:pca-pve-pc1", "pca_pve_pct", [[40.0, 20.0, 10.0, 10.0], 1]),
    (f"{CID}-8:pca-cumulative-pve", "pca_pve_pct", [[30.0, 20.0, 10.0, 10.0], 2]),
    (f"{CID}-9:fba-oxygen-limited", "fba_vbio", [10.0, 12.0, 4.0]),
    (f"{CID}-9:fba-carbon-limited", "fba_vbio", [5.0, 12.0, 4.0]),
    (f"{CID}-9:fba-overflow-flux", "fba_vferm", [10.0, 12.0, 4.0]),
    (f"{CID}-9:nullspace-dimension", "exact", [5.0]),
    (f"{CID}-10:hill-activation-occupancy", "hill_act", [30.0, 20.0, 2]),
    (f"{CID}-10:hill-repression-rate", "hill_rep_ss", [200.0, 10.0, 20.0, 2]),
    (f"{CID}-10:simple-response-halftime", "halftime", [0.020]),
    (f"{CID}-10:toggle-jacobian-eigenvalue", "toggle_lam1", [2, 2.0]),
    (f"{CID}-11:burst-fano-factor", "burst_fano", [3.0, 0.25, 0.05]),
    (f"{CID}-11:poisson-cv-percent", "poisson_cv_pct", [25.0]),
    (f"{CID}-11:gillespie-mean-wait", "exact", [1.0 / 12.0]),
    (f"{CID}-11:gillespie-reaction-prob", "exact", [50.0]),
    (f"{CID}-12:jukes-cantor-distance", "jc_dist", [120.0 / 400.0]),
    (f"{CID}-12:nj-q-criterion", "nj_q", [4, 0.20, 1.30, 1.30]),
    (f"{CID}-12:nj-reduced-distance", "nj_dist", [0.50, 0.50, 0.20]),
    (f"{CID}-12:variant-allele-balance", "exact", [100.0 * 18.0 / 40.0]),
    (f"{CID}-13:eval-mae-calc", "mae", [[30.0, 40.0, 50.0, 60.0], [33.0, 38.0, 52.0, 55.0]]),
    (f"{CID}-13:ridge-effective-df", "ridge_df", [[10.0, 6.0, 2.0, 1.0], 16.0]),
    (f"{CID}-14:lab-syn-g01-tpm", "exact", [100.0 / 1510.0 * 1e6]),
    (f"{CID}-14:lab-fba-4-overflow", "fba_vferm", [8.0, 6.0, 4.0]),
    (f"{CID}-15:capstone-rbio1-hill", "hill_act", [30.0, 20.0, 2]),
    (f"{CID}-15:capstone-pbio2-fba", "fba_vbio", [6.0, 12.0, 4.0]),
    (f"{CID}-16:synthesis-mutant-k", "mutant_k", [20.0, -1.0]),
    (f"{CID}-16:synthesis-mutant-vbio", "fba_vbio", [6.25, 12.0, 4.0]),
    (f"{CID}-17:case-hill-separation", "hill_sep_pp", [40.0, 20.0]),
    (f"{CID}-17:case-transient-sep", "transient_sep", [100.0, 0.020, 0.080, 20.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:log-odds-bits", "q-02", "log_odds_bits", [0.0128, 0.040, 0.040]),
    (f"{CID}-2:nw-global-score", "q-02", "exact", [13.0]),
    (f"{CID}-3:bit-score-from-raw", "q-02", "bit_score", [0.267, 0.041, 150.0]),
    (f"{CID}-4:hmm-sojourn-length", "q-02", "sojourn", [0.80]),
    (f"{CID}-5:phred-error-prob", "q-02", "phred_err", [30.0]),
    (f"{CID}-6:cpm-calculation", "q-02", "cpm", [960.0, 4_000_000.0]),
    (f"{CID}-7:bonferroni-threshold", "q-02", "bonf", [0.05, 500.0]),
    (f"{CID}-8:sc-log-norm", "q-02", "sc_log_norm", [24.0, 6_000.0, 10_000.0]),
    (f"{CID}-9:fba-oxygen-limited", "q-02", "fba_vbio", [8.0, 6.0, 4.0]),
    (f"{CID}-10:hill-activation-occupancy", "q-02", "hill_act", [50.0, 25.0, 2]),
    (f"{CID}-11:burst-fano-factor", "q-02", "burst_fano", [4.0, 0.20, 0.05]),
    (f"{CID}-12:jukes-cantor-distance", "q-02", "jc_dist", [90.0 / 600.0]),
    (f"{CID}-13:eval-mae-calc", "q-02", "mae", [[25.0, 35.0, 45.0, 55.0], [29.0, 32.0, 47.0, 51.0]]),
    (f"{CID}-14:lab-syn-g01-tpm", "q-02", "exact", [400.0 / 1510.0 * 1e6]),
    (f"{CID}-15:capstone-rbio1-hill", "q-02", "hill_act", [12.0, 20.0, 2]),
    (f"{CID}-16:synthesis-mutant-k", "q-02", "mutant_k", [15.0, -2.0]),
    (f"{CID}-17:case-hill-separation", "q-02", "hill_sep_pp", [60.0, 20.0]),
]

DI_CASES = [
    (f"{CID}-1:dinucleotide-odds-trace", "rho_cg", "dinuc_odds", [0.012, 0.20, 0.20]),
    (f"{CID}-2:affine-vs-linear-trace", "single_gap_cost", "affine_gap", [8.0, 1.0, 6]),
    (f"{CID}-3:database-scaling-trace", "new_evalue", "exact", [4.0 * 0.0025]),
    (f"{CID}-4:logsumexp-underflow-trace", "log_prob_sum", "logsumexp_pair", [-100.0, -100.0]),
    (f"{CID}-5:read-trim-qc-trace", "expected_errors", "exact", [120.0 * 0.001 + 30.0 * 0.10]),
    (f"{CID}-6:tpm-normalization-multi", "rpk_gene1", "exact", [200.0]),
    (f"{CID}-6:tpm-normalization-multi", "sum_rpk", "exact", [425.0]),
    (f"{CID}-6:tpm-normalization-multi", "tpm_gene1", "exact", [200.0 / 425.0 * 1e6]),
    (f"{CID}-6:nb-dispersion-vs-depth-trace", "bcv_percent", "bcv_pct", [0.04]),
    (f"{CID}-7:bh-vs-bonferroni-trace", "expected_false_positives", "exact", [100.0]),
    (f"{CID}-8:batch-confounding-trace", "mito_fraction_pct", "exact", [18.0]),
    (f"{CID}-9:fba-anaerobic-trace", "anaerobic_vbio", "fba_vbio", [10.0, 0.0, 4.0]),
    (f"{CID}-10:nar-speedup-trace", "gamma_eff", "gamma_eff", [0.020, 2, 0.50]),
    (f"{CID}-11:dual-reporter-noise-trace", "cv_tot_sq", "exact", [0.13]),
    (f"{CID}-12:het-likelihood-ratio-trace", "log10_lr", "het_log10_lr", [10, 5, 0.01]),
    (f"{CID}-13:eval-r2-leakage-trace", "eval_r2", "r2", [[30.0, 40.0, 50.0, 60.0], [33.0, 38.0, 52.0, 55.0]]),
    (f"{CID}-14:lab-bh-reconciliation", "bh_rejections", "exact", [4.0]),
    (f"{CID}-15:capstone-rehearsal-trace", "rbio2_pcrit", "exact", [3.0 / 20.0 * 0.05]),
    (f"{CID}-16:synthesis-elasticity-trace", "hill_elasticity", "exact", [-0.40]),
    (f"{CID}-17:case-snr-discrimination-trace", "snr_40nm", "exact", [(0.80 - 2.0 / 3.0) / 0.040]),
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


def test_package_structure_sources_objectives_and_non_clinical_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Computational Biology, Bioinformatics & Systems Modeling"
    assert MANIFEST["domain"] == "Life sciences"
    assert MANIFEST["level"] == "Year 3"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == ["programming", "statistics", "genetics"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "molecular-biology",
        "linear-algebra",
        "differential-equations",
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
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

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
        "numeric": 57,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 18,
        "structured": 5,
    }
    assert len(NUM_CASES) == 57
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # All numeric units supported by courselab.units
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])

    # 80 cards, 6 Case Studio prompts, 19 assessments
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

    # Source provenance: ONLY vetted link-only cbb-* IDs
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

    # Explicit non-clinical, non-diagnostic, synthetic-only disclaimers & zero raw E-notation
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/13-aging-clock-regression-leakage-audit.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-diagnostic",
        "synthetic-original",
    ):
        assert term in scope_text, term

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

    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(p for p in code_span.split(path.read_text(encoding="utf-8")) if not code_span.fullmatch(p))
        assert not raw_exp_any_case.search(prose), path
        assert not long_dec.search(prose), path
    for path in sorted(COURSE.rglob("*.json")):
        walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-6)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-6)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_numeric_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-6)), (qid, fid)
    lookup = {(c[0], c[1]): c for c in DI_CASES}
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{calc(lookup[(qid, other['id'])][2], lookup[(qid, other['id'])][3]):.12g}"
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
            if not wrong:
                wrong = ans[:-1]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            good = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            bad = {f["id"]: str((f["answer"] + 1) % 4) for f in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_items_grade_via_symbolic_and_grading():
    cases = [
        (
            f"{CID}-7:symbolic-bh-threshold",
            ["k * alpha / m", "(k / m) * alpha", "alpha * k / m"],
            ["alpha / m", "k * alpha", "m * alpha / k"],
            "exp(k) * alpha / m",
        ),
        (
            f"{CID}-10:symbolic-hill-activation",
            ["x**2 / (K**2 + x**2)", "1 / (1 + (K / x)**2)", "x^2 / (x^2 + K^2)"],
            ["x / (K + x)", "K**2 / (K**2 + x**2)", "x**3 / (K**3 + x**3)"],
            "log(x) / K",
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
        f"{CID}-7:graph-bh-cutoff-line",
        f"{CID}-10:graph-hill-occupancy-curve",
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


def test_lab_csvs_recalculate_and_preserve_edge_cases():
    rna = {r["gene_id"]: r for r in load_csv("labs/rnaseq-counts-fdr-synthetic.csv")}
    assert len(rna) == 10
    assert all(r["data_status"] == "synthetic-original" for r in rna.values())
    assert rna["SYN_G09"]["length_kb"] == "" and rna["SYN_G09"]["raw_p_value"] == ""
    assert rna["SYN_G10"]["batch_confounded"] == "yes"
    complete_len = [r for r in rna.values() if r["length_kb"] != ""]
    assert len(complete_len) == 9
    sum_rpk_ctrl = sum(float(r["raw_count_ctrl"]) / float(r["length_kb"]) for r in complete_len)
    sum_rpk_trt = sum(float(r["raw_count_trt"]) / float(r["length_kb"]) for r in complete_len)
    assert sum_rpk_ctrl == pytest.approx(1510.0)
    assert sum_rpk_trt == pytest.approx(2676.5)
    unconfounded_p = [
        float(r["raw_p_value"])
        for r in rna.values()
        if r["raw_p_value"] != "" and r["batch_confounded"] == "no"
    ]
    assert len(unconfounded_p) == 8
    assert sum(p <= 0.05 / 8.0 for p in unconfounded_p) == 2
    assert bh_reject_count(unconfounded_p, 0.05) == 4

    fba = {r["condition_id"]: r for r in load_csv("labs/metabolic-flux-fba-synthetic.csv")}
    assert len(fba) == 6
    assert all(r["data_status"] == "synthetic-original" for r in fba.values())
    for cid in ("FBA_1", "FBA_2", "FBA_3", "FBA_4"):
        row = fba[cid]
        res = solve_core_fba(float(row["u_max_mmol_gh"]), float(row["o_max_mmol_gh"]), float(row["atpm_mmol_gh"]))
        assert res is not None
        assert float(row["optimal_v_bio_mmol_gh"]) == pytest.approx(res["v_bio"], abs=1e-4)
        assert float(row["optimal_v_resp_mmol_gh"]) == pytest.approx(res["v_resp"], abs=1e-4)
        assert float(row["optimal_v_ferm_mmol_gh"]) == pytest.approx(res["v_ferm"], abs=1e-4)
        assert row["regime"] == res["regime"]
    assert solve_core_fba(
        float(fba["FBA_5"]["u_max_mmol_gh"]),
        float(fba["FBA_5"]["o_max_mmol_gh"]),
        float(fba["FBA_5"]["atpm_mmol_gh"]),
    ) is None
    assert fba["FBA_5"]["regime"] == "infeasible" and fba["FBA_5"]["optimal_v_bio_mmol_gh"] == ""
    assert fba["FBA_6"]["o_max_mmol_gh"] == "" and fba["FBA_6"]["regime"] == "missing-bound"

    clk = {r["split_id"]: r for r in load_csv("labs/aging-clock-cv-synthetic.csv")}
    assert len(clk) == 8
    assert all(r["data_status"] == "synthetic-original" for r in clk.values())
    nested_mae = sum(float(clk[f"CV_{i}"]["eval_mae"]) for i in (1, 2, 3)) / 3.0
    leaked_mae = sum(float(clk[f"LEAK_{i}"]["eval_mae"]) for i in (1, 2, 3)) / 3.0
    assert nested_mae == pytest.approx(4.50)
    assert leaked_mae == pytest.approx(1.70)
    assert float(clk["LEAK_EXT"]["eval_mae"]) - leaked_mae == pytest.approx(5.10)
    assert float(clk["BATCH_1"]["eval_mae"]) == pytest.approx(7.40)


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    cpm_c = float(row["raw_count_ctrl"]) / float(row["lib_size_ctrl"]) * 1e6
    cpm_t = float(row["raw_count_trt"]) / float(row["lib_size_trt"]) * 1e6
    lfc = math.log2(cpm_t / cpm_c)
    pcrit = (float(row["bh_rank_k"]) / float(row["bh_total_m"])) * 0.05
    p_raw = float(row["raw_p_value"]) if row["raw_p_value"] != "" else None
    fba = solve_core_fba(
        float(row["u_max_mmol_gh"]),
        float(row["o_max_mmol_gh"]),
        float(row["atpm_mmol_gh"]),
    )
    vbio = float(fba["v_bio"]) if fba is not None else None
    x = float(row["activator_nM"])
    K = float(row["hill_K_nM"])
    theta = (x * x) / (K * K + x * x)
    mae = float(row["clock_nested_mae"])
    leak = row["leakage_status"]

    failed: set[str] = set()
    if abs(lfc) < 1.0:
        failed.add("expression")
    if p_raw is None:
        failed.add("missing-p")
    elif p_raw > pcrit:
        failed.add("fdr")
    if vbio is None:
        failed.add("fba-infeasible")
    elif vbio < 2.0:
        failed.add("fba")
    if theta < 0.50:
        failed.add("hill")
    if leak != "clean" or mae > 5.0:
        failed.add("clock-audit")
    return {"log2fc": lfc, "pcrit": pcrit, "vbio": vbio, "theta": theta}, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("labs/capstone-rehearsal-synthetic.csv")}
    assert set(rehearsal) == {"R_BIO_1", "R_BIO_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_BIO_1"])
    assert m1["log2fc"] == pytest.approx(2.0, abs=1e-4)
    assert m1["vbio"] == pytest.approx(6.8, abs=1e-4)
    assert m1["theta"] == pytest.approx(900.0 / 1300.0, abs=1e-4)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_BIO_2"])
    assert m2["vbio"] == pytest.approx(0.8, abs=1e-4)
    assert f2 == {"fdr", "fba", "clock-audit"}

    candidates = {r["candidate_id"]: r for r in load_csv("labs/capstone-candidates-synthetic.csv")}
    assert set(candidates) == {"P_BIO_1", "P_BIO_2", "P_BIO_3", "P_BIO_4"}
    expected_fails = {
        "P_BIO_1": set(),
        "P_BIO_2": {"fdr", "hill"},
        "P_BIO_3": {"expression", "clock-audit"},
        "P_BIO_4": {"missing-p", "fba-infeasible"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)
    assert eval_capstone_row(candidates["P_BIO_2"])[0]["vbio"] == pytest.approx(128.0 / 30.0, abs=1e-4)
    assert eval_capstone_row(candidates["P_BIO_4"])[0]["vbio"] is None

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("6.8000", "0.6923", "0.8000", "4.2667", "0.2647", "0.7538", "infeasible"):
        assert token in worked
