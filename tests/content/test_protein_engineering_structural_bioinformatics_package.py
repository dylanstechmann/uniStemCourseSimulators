"""Protein Engineering, Structural Biology & Computational Drug Design 0.2.0 package
validation, provenance, CSV recalculations, symbolic/graph/variant grading, and
non-clinical/biosafety scope tests.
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
COURSE = ROOT / "content/courses/protein-engineering-structural-bioinformatics"
CID = "protein-engineering-structural-bioinformatics"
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
    "pesb-mit-20-320",
    "pesb-mit-20-320-syllabus",
    "pesb-mit-7-88j",
    "pesb-mit-7-88j-syllabus",
    "pesb-rcsb-pdb",
    "pesb-rcsb-101",
    "pesb-ncbi-structure",
}
R_KJ = 8.3145e-3
RT298 = R_KJ * 298.15


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def dgu_gh(temp_k: float, tm_k: float, dhm: float, dcp: float) -> float:
    return dhm * (1.0 - temp_k / tm_k) - dcp * ((tm_k - temp_k) - temp_k * math.log(tm_k / temp_k))


def fn_boltz(dgu: float, temp_k: float) -> float:
    return 1.0 / (1.0 + math.exp(-dgu / (R_KJ * temp_k)))


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "helix_len":
        return p[0] * 0.15
    if family == "cis_pct":
        return 100.0 / (1.0 + math.exp(p[0] / RT298))
    if family == "omega_strain":
        v2, deg = p
        return 0.5 * v2 * (1.0 - math.cos(2.0 * math.radians(deg)))
    if family == "entropy_pen":
        n_res, omega = p
        return n_res * RT298 * math.log(omega)
    if family == "gh_dgu":
        return dgu_gh(p[0], p[1], p[2], p[3])
    if family == "fn_pct":
        return 100.0 * fn_boltz(p[0], p[1])
    if family == "ts_max":
        tm_k, dhm, dcp = p
        return tm_k * math.exp(-dhm / (tm_k * dcp))
    if family == "dh_vh":
        tm_k, slope = p
        return -4.0 * R_KJ * (tm_k**2) * slope
    if family == "ddg_int":
        wt, a, b, ab = p
        return wt + ab - a - b
    if family == "bs_dtm":
        ddgu, tm_k, dhm = p
        return ddgu * tm_k / dhm
    if family == "exp_ratio":
        return math.exp(p[0] / RT298)
    if family == "ddg_ts":
        return -RT298 * math.log(p[0])
    if family == "ts_cat":
        return RT298 * math.log(p[0])
    if family == "mm_vel":
        kcat, km, s_conc = p
        return kcat * s_conc / (km + s_conc)
    if family == "kd_nm":
        kon, koff = p
        return (koff / kon) * 1e9
    if family == "dg_bind":
        return RT298 * math.log(p[0] * 1e-9)
    if family == "kobs":
        kon, koff, l_nm = p
        return kon * (l_nm * 1e-9) + koff
    if family == "thalf":
        return math.log(2.0) / p[0]
    if family == "theta_pct":
        kd_nm, l_nm = p
        return 100.0 * l_nm / (kd_nm + l_nm)
    if family == "poisson_cov_pct":
        n_clones, lib_size = p
        return 100.0 * (1.0 - math.exp(-n_clones / lib_size))
    if family == "stop_free_pct":
        p_stop, sites = p
        return 100.0 * ((1.0 - p_stop) ** sites)
    if family == "double_space":
        return float(math.comb(p[0], 2) * (19**2))
    if family == "rarest_clones":
        p_min, target_p = p
        return -math.log(1.0 - target_p) / p_min
    if family == "pssm_bits":
        return math.log2(p[0] / p[1])
    if family == "info_bits":
        return math.log2(20.0) - p[0]
    if family == "mi_binary":
        p_match, p_mis = p
        return 2.0 * p_match * math.log2(p_match / 0.25) + 2.0 * p_mis * math.log2(p_mis / 0.25)
    if family == "apc_mi":
        raw, mi_i, mi_j, mi_bar = p
        return raw - (mi_i * mi_j) / mi_bar
    if family == "pseudocount_p":
        n_obs, n_tot, alpha, q_bg = p
        return (n_obs + alpha * q_bg) / (n_tot + alpha)
    if family == "lj_pot":
        eps, sigma, dist = p
        return 4.0 * eps * ((sigma / dist) ** 12 - (sigma / dist) ** 6)
    if family == "bond_strain":
        k_b, dr = p
        return 0.5 * k_b * (dr**2)
    if family == "coulomb":
        q1, q2, eps_r, dist = p
        return 138.935 * q1 * q2 / (eps_r * dist)
    if family == "debye_huckel":
        q1, q2, eps_r, dist, lam_d = p
        return (138.935 * q1 * q2 / (eps_r * dist)) * math.exp(-dist / lam_d)
    if family == "lb_rmin":
        return (2.0 ** (1.0 / 6.0)) * 0.5 * (p[0] + p[1])
    if family == "born_hyd":
        q_chg, rad, eps_out = p
        return -138.935 * (q_chg**2) / (2.0 * rad) * (1.0 - 1.0 / eps_out)
    if family == "ef1":
        n_tot, n_act, n_sel, hits = p
        return (hits / n_sel) / (n_act / n_tot)
    if family == "dock_emp":
        nc, nhb, nrot = p
        return -0.45 * nc - 3.20 * nhb + 1.50 * nrot
    if family == "roc_trap":
        pts = [(0.0, 0.0), *p, (1.0, 1.0)]
        return sum(
            0.5 * (pts[i][0] - pts[i - 1][0]) * (pts[i][1] + pts[i - 1][1])
            for i in range(1, len(pts))
        )
    if family == "rmsd_blocks":
        w1, r1, w2, r2 = p
        return math.sqrt(w1 * r1 * r1 + w2 * r2 * r2)
    if family == "tm_d0":
        return 1.24 * ((p[0] - 15.0) ** (1.0 / 3.0)) - 1.8
    if family == "tm_blocks":
        l_tot, n1, ratio1, n2, ratio2 = p
        return (n1 / (1.0 + ratio1**2) + n2 / (1.0 + ratio2**2)) / l_tot
    if family == "rmsd_list":
        return math.sqrt(sum(d * d for d in p) / len(p))
    if family == "thermal_ret_pct":
        k_inact, t_min = p
        return 100.0 * math.exp(-k_inact * t_min)
    if family == "ddg_inact":
        temp_k, ratio = p
        return R_KJ * temp_k * math.log(ratio)
    if family == "rss_hypot":
        return math.hypot(p[0], p[1])
    if family == "var_share_pct":
        r_target, r_other = p
        return 100.0 * (r_target**2) / (r_target**2 + r_other**2)
    if family == "feff":
        dgu, f_sol, l_nm, kd_nm = p
        return fn_boltz(dgu, 298.15) * f_sol * (l_nm / (kd_nm + l_nm))
    if family == "spr_washout_sep":
        r0, koff_fast, koff_slow, t_s = p
        return r0 * (math.exp(-koff_slow * t_s) - math.exp(-koff_fast * t_s))
    if family == "melt_sep":
        t1, tm_k, dh1, dh2 = p
        return fn_boltz(dh1 * (1.0 - t1 / tm_k), t1) - fn_boltz(dh2 * (1.0 - t1 / tm_k), t1)
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:backbone-helix-length", "helix_len", [24]),
    (f"{CID}-1:peptide-cis-fraction", "cis_pct", [2.00]),
    (f"{CID}-1:peptide-omega-twist-energy", "omega_strain", [80.0, 15.0]),
    (f"{CID}-1:backbone-entropy-penalty", "entropy_pen", [10, 8]),
    (f"{CID}-2:folding-gibbs-helmholtz-dgu", "gh_dgu", [298.15, 340.0, 280.0, 4.50]),
    (f"{CID}-2:folding-native-fraction-pct", "fn_pct", [6.20, 298.15]),
    (f"{CID}-2:folding-denaturant-cm", "exact", [24.0 / 6.40]),
    (f"{CID}-2:folding-ts-max-stability", "ts_max", [340.0, 280.0, 4.50]),
    (f"{CID}-3:ddg-double-mutant-coupling", "ddg_int", [-28.0, -21.0, -23.0, -20.5]),
    (f"{CID}-3:ddg-becktel-schellman-tm", "bs_dtm", [5.60, 335.0, 280.0]),
    (f"{CID}-3:ddg-unfolded-ratio", "exp_ratio", [7.44]),
    (f"{CID}-3:ddg-additive-prediction", "exact", [-25.5 + (-32.5) - (-30.0)]),
    (f"{CID}-4:enzyme-specificity-constant", "exact", [120.0 / 40.0e-6]),
    (f"{CID}-4:enzyme-ddg-transition-state", "ddg_ts", [1.0 / 50.0]),
    (f"{CID}-4:enzyme-selectivity-ratio", "exact", [(4.0e5 * 10.0) / (5.0e4 * 20.0)]),
    (f"{CID}-4:enzyme-ts-binding-enhancement", "ts_cat", [1.0e7]),
    (f"{CID}-5:spr-kd-from-rates", "kd_nm", [2.5e5, 5.0e-3]),
    (f"{CID}-5:binder-dg-standard", "dg_bind", [20.0]),
    (f"{CID}-5:spr-kobs-rate", "kobs", [2.5e5, 5.0e-3, 60.0]),
    (f"{CID}-5:spr-dissociation-halftime", "thalf", [5.0e-3]),
    (f"{CID}-6:library-poisson-coverage-pct", "poisson_cov_pct", [3000.0, 1000.0]),
    (f"{CID}-6:library-stop-free-fraction-pct", "stop_free_pct", [1.0 / 32.0, 4]),
    (f"{CID}-6:library-double-mutant-space", "double_space", [100]),
    (f"{CID}-6:library-rarest-variant-screen", "rarest_clones", [1.0 / 1024.0, 0.95]),
    (f"{CID}-7:pssm-log-odds-bits", "pssm_bits", [0.40, 0.05]),
    (f"{CID}-7:shannon-info-content-bits", "info_bits", [2.00]),
    (f"{CID}-7:coevolution-mi-binary", "mi_binary", [0.45, 0.05]),
    (f"{CID}-7:coevolution-apc-corrected", "apc_mi", [0.420, 0.180, 0.150, 0.100]),
    (f"{CID}-8:ff-lj-potential", "lj_pot", [0.80, 0.35, 0.40]),
    (f"{CID}-8:ff-harmonic-bond-strain", "bond_strain", [250000.0, 0.012]),
    (f"{CID}-8:ff-coulomb-buried-vs-water", "coulomb", [1.0, -1.0, 4.0, 0.30]),
    (f"{CID}-8:ff-debye-huckel-screened", "debye_huckel", [1.0, -1.0, 78.4, 0.40, 0.80]),
    (f"{CID}-9:solvation-born-energy", "born_hyd", [1.0, 0.20, 78.4]),
    (f"{CID}-9:solvation-sasa-burial", "exact", [2.50 * (-6.40)]),
    (f"{CID}-9:mmpbsa-net-dgbind", "exact", [-145.0 - 180.0 + 245.0 - 18.0 + 62.0]),
    (f"{CID}-9:solvation-saltbridge-desolv", "exact", [-92.0 + 108.0 - 12.0]),
    (f"{CID}-10:vs-ef1-enrichment", "ef1", [10000.0, 100.0, 100.0, 32.0]),
    (f"{CID}-10:docking-empirical-score", "dock_emp", [40.0, 4.0, 6.0]),
    (f"{CID}-10:docking-ligand-efficiency", "exact", [39.6 / 24.0]),
    (f"{CID}-10:vs-trapezoid-roc-auc", "roc_trap", [(0.10, 0.60), (0.30, 0.85), (0.60, 0.95)]),
    (f"{CID}-11:struct-rmsd-weighted-tail", "rmsd_blocks", [0.90, 1.00, 0.10, 15.0]),
    (f"{CID}-11:struct-tm-d0-scale", "tm_d0", [140.0]),
    (f"{CID}-11:struct-tm-score-block", "tm_blocks", [140.0, 112.0, 0.25, 28.0, 2.00]),
    (f"{CID}-11:struct-lddt-fraction", "exact", [100.0 * (10 + 9 + 8 + 5) / 40.0]),
    (f"{CID}-12:reagent-thermal-retention-pct", "thermal_ret_pct", [0.0080, 60.0]),
    (f"{CID}-12:reagent-soluble-active-yield", "exact", [240.0 * 0.65]),
    (f"{CID}-12:reagent-cost-reduction-fold", "exact", [3.0 * 0.80 * (0.90 / 0.40)]),
    (f"{CID}-12:reagent-inactivation-barrier", "ddg_inact", [340.0, 12.0]),
    (f"{CID}-13:pareto-kd-rss-rel-pct", "rss_hypot", [6.0, 8.0]),
    (f"{CID}-13:pareto-dg-uncertainty", "exact", [RT298 * 0.20]),
    (f"{CID}-14:lab-tm02-dgu", "gh_dgu", [325.0, 340.0, 280.0, 4.50]),
    (f"{CID}-14:lab-spr04-kobs", "kobs", [2.5e5, 5.0e-3, 40.0]),
    (f"{CID}-15:capstone-reng1-kd", "kd_nm", [2.5e5, 4.0e-3]),
    (f"{CID}-15:capstone-peng2-thalf", "thalf", [0.0150]),
    (f"{CID}-16:synthesis-mutant-occupancy-pct", "theta_pct", [5.0, 25.0]),
    (f"{CID}-16:synthesis-coupled-effective-yield", "feff", [12.0, 0.72, 25.0, 6.25]),
    (f"{CID}-17:case-spr-washout-separation", "spr_washout_sep", [100.0, 0.020, 0.0020, 100.0]),
    (f"{CID}-17:case-melting-offmidpoint-sep", "melt_sep", [334.0, 340.0, 280.0, 140.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:backbone-helix-length", "q-02", "helix_len", [36]),
    (f"{CID}-2:folding-gibbs-helmholtz-dgu", "q-02", "gh_dgu", [298.15, 350.0, 300.0, 4.00]),
    (f"{CID}-3:ddg-double-mutant-coupling", "q-02", "ddg_int", [-32.0, -24.0, -26.5, -22.5]),
    (f"{CID}-4:enzyme-specificity-constant", "q-02", "exact", [180.0 / 25.0e-6]),
    (f"{CID}-5:spr-kd-from-rates", "q-02", "kd_nm", [4.0e5, 2.0e-3]),
    (f"{CID}-6:library-poisson-coverage-pct", "q-02", "poisson_cov_pct", [5000.0, 1000.0]),
    (f"{CID}-7:pssm-log-odds-bits", "q-02", "pssm_bits", [0.32, 0.08]),
    (f"{CID}-8:ff-lj-potential", "q-02", "lj_pot", [1.00, 0.36, 0.32]),
    (f"{CID}-9:solvation-born-energy", "q-02", "born_hyd", [1.0, 0.25, 78.4]),
    (f"{CID}-10:vs-ef1-enrichment", "q-02", "ef1", [5000.0, 50.0, 50.0, 18.0]),
    (f"{CID}-11:struct-rmsd-weighted-tail", "q-02", "rmsd_blocks", [0.80, 1.20, 0.20, 10.0]),
    (f"{CID}-12:reagent-thermal-retention-pct", "q-02", "thermal_ret_pct", [0.0050, 90.0]),
    (f"{CID}-13:pareto-kd-rss-rel-pct", "q-02", "rss_hypot", [5.0, 12.0]),
    (f"{CID}-14:lab-tm02-dgu", "q-02", "gh_dgu", [332.0, 340.0, 280.0, 4.50]),
    (f"{CID}-15:capstone-reng1-kd", "q-02", "kd_nm", [3.0e5, 3.0e-3]),
    (f"{CID}-16:synthesis-mutant-occupancy-pct", "q-02", "theta_pct", [6.25, 25.0]),
    (f"{CID}-17:case-spr-washout-separation", "q-02", "spr_washout_sep", [100.0, 0.020, 0.0020, 50.0]),
]

DI_CASES = [
    (f"{CID}-1:ramachandran-gly-pro-trace", "beta_alpha_ratio", "exact", [0.34 / 0.15]),
    (f"{CID}-2:vanthoff-cooperativity-trace", "dh_vh", "dh_vh", [330.0, -0.0650]),
    (f"{CID}-3:epistasis-sign-cycle-trace", "ddg_int_sign", "ddg_int", [-20.0, -18.0, -17.5, -22.5]),
    (f"{CID}-4:enzyme-uniform-binding-trace", "v_per_e", "mm_vel", [120.0, 40.0, 120.0]),
    (f"{CID}-5:spr-residence-depletion-trace", "theta_80", "theta_pct", [20.0, 80.0]),
    (f"{CID}-6:codon-scheme-comparison-trace", "nnn_nnk_ratio", "exact", [(64**3) / (32**3)]),
    (f"{CID}-7:pssm-pseudocount-trace", "p_smooth", "pseudocount_p", [15.0, 20.0, 5.0, 0.05]),
    (f"{CID}-8:ff-lorentz-berthelot-trace", "r_min_nm", "lb_rmin", [0.34, 0.38]),
    (f"{CID}-9:mmpbsa-cancellation-trace", "pb_error_shift", "exact", [0.05 * 240.0]),
    (f"{CID}-10:vs-decoy-bias-trace", "ef1_ceiling", "exact", [min(100.0, 2000.0 / 40.0)]),
    (f"{CID}-11:pae-hinge-trap-trace", "rmsd_4", "rmsd_list", [0.8, 1.0, 1.2, 6.0]),
    (f"{CID}-12:reagent-tradeoff-trace", "u_eff", "exact", [120.0 * 500.0 * 0.85]),
    (f"{CID}-13:pareto-variance-share-trace", "koff_var_share", "var_share_pct", [8.0, 6.0]),
    (f"{CID}-14:lab-vs03-reconciliation", "vs03_ef1", "ef1", [10000.0, 100.0, 100.0, 32.0]),
    (f"{CID}-15:capstone-rehearsal-trace", "reng2_ysol", "exact", [180.0 * 0.40]),
    (f"{CID}-16:synthesis-elasticity-trace", "kd_elasticity", "exact", [-(1.0 - 25.0 / 30.0)]),
    (
        f"{CID}-17:case-snr-discrimination-trace",
        "snr_334",
        "exact",
        [calc("melt_sep", [334.0, 340.0, 280.0, 140.0]) / 0.030],
    ),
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
    assert MANIFEST["title"] == "Protein Engineering, Structural Biology & Computational Drug Design"
    assert MANIFEST["domain"] == "Bioengineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "biochemistry",
        "molecular-biology",
        "physical-chemistry",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "biophysics",
        "computational-biology-bioinformatics",
        "synthetic-biology-genetic-circuits",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert f"{CID}-15" in MANIFEST["duration"]["weeks"][12]["lesson_ids"]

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
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-binder-audit-guide.md"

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
    # and near-100% percentage tolerances never accept >= 100%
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
                            assert not grade(q, AttemptRequest(response=bad_resp)).correct, (q["id"], f["id"])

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
    assert len(MANIFEST["learner_resources"]) == 5
    for rel in MANIFEST["learner_resources"]:
        assert (COURSE / rel).is_file(), rel

    # Exactly 30 files in package
    assert len([p for p in COURSE.rglob("*") if p.is_file()]) == 30

    # Source provenance: ONLY vetted link-only pesb-* IDs and all 7 used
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

    # Explicit non-clinical, non-GMP, synthetic-only, zero-wet-lab/biosafety disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/10-docking-scoring-virtual-screening-enrichment.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/12-thermostability-solubility-reagent-enzymes.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/16-case-analysis-identifiability-biosafety-audit.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-gmp",
        "synthetic-original",
        "human dosing",
        "gain-of-function",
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


def test_near_100_percent_items_reject_100_percent():
    checks = [
        (BANK[f"{CID}-2:folding-native-fraction-pct"], None),
        (BANK[f"{CID}-6:library-poisson-coverage-pct"], "base"),
        (BANK[f"{CID}-6:library-poisson-coverage-pct"], "q-02"),
    ]
    for item, vid in checks:
        resolved = resolve_variant(item, vid) if vid is not None else item
        spec = resolved["solution_spec"]
        assert spec["unit"] == "%"
        assert spec["answer"] + spec["tolerance"] < 100.0
        assert not grade(resolved, AttemptRequest(response="100 %")).correct
        assert not grade(resolved, AttemptRequest(response="100.0 %")).correct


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
            response[other["id"]] = format_numeric(expected, other["unit"])
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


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
            f"{CID}-5:symbolic-binding-occupancy",
            ["L / (K_d + L)", "1 / (1 + K_d / L)", "L * (L + K_d)**(-1)"],
            ["K_d / (K_d + L)", "L / (K_d - L)", "L**2 / (K_d**2 + L**2)"],
            "1 - exp(-L / K_d)",
        ),
        (
            f"{CID}-3:symbolic-double-mutant-coupling",
            [
                "dG_wt + dG_ab - dG_a - dG_b",
                "(dG_ab - dG_wt) - (dG_a - dG_wt) - (dG_b - dG_wt)",
                "(dG_ab - dG_b) - (dG_a - dG_wt)",
            ],
            [
                "dG_ab - dG_a - dG_b",
                "dG_a + dG_b - dG_ab - dG_wt",
                "dG_wt + dG_a + dG_b - dG_ab",
            ],
            "log(dG_ab / dG_wt)",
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


def test_graph_items_recompute_and_grade_full_partial_zero():
    for qid in (
        f"{CID}-5:graph-binding-isotherm",
        f"{CID}-10:graph-roc-enrichment-curve",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        partial = dict(good)
        partial[f"{pts[-1]['id']}_y"] = str(pts[-1]["y"] + 0.5)
        bad = {**{f"{p['id']}_x": str(p["x"] + 500) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 500) for p in pts}}

        res_full = grade(item, AttemptRequest(response=good))
        assert res_full.correct and res_full.score == pytest.approx(item["points"]), qid

        res_partial = grade(item, AttemptRequest(response=partial))
        assert not res_partial.correct
        assert 0.0 < res_partial.score < item["points"]
        assert res_partial.feedback.diagnosis == "graph_coordinates_partial"

        res_zero = grade(item, AttemptRequest(response=bad))
        assert not res_zero.correct and res_zero.score == 0.0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_edge_cases():
    # 1. Thermal melting stability CSV
    tm = {r["sample_id"]: r for r in load_csv("labs/thermal-melting-stability-synthetic.csv")}
    assert len(tm) == 10
    assert all(r["data_status"] == "synthetic-original" for r in tm.values())
    assert tm["TM_09"]["rep_2_fn"] == "" and tm["TM_09"]["rep_3_fn"] == ""
    assert tm["TM_10"]["qc_status"] == "aggregation-precipitated" and tm["TM_10"]["dgu_kJ_mol"] == ""
    for sid in [f"TM_0{i}" for i in range(1, 9)]:
        row = tm[sid]
        assert row["qc_status"] == "ok"
        temp_k = float(row["temp_K"])
        expected_dgu = dgu_gh(temp_k, 340.0, 280.0, 4.50)
        expected_fn = fn_boltz(expected_dgu, temp_k)
        mean_fn = (float(row["rep_1_fn"]) + float(row["rep_2_fn"]) + float(row["rep_3_fn"])) / 3.0
        assert float(row["dgu_kJ_mol"]) == pytest.approx(expected_dgu, abs=1e-3), sid
        assert mean_fn == pytest.approx(expected_fn, abs=1e-3), sid

    # 2. SPR binding kinetics CSV
    spr = {r["run_id"]: r for r in load_csv("labs/spr-binding-kinetics-synthetic.csv")}
    assert len(spr) == 8
    assert all(r["data_status"] == "synthetic-original" for r in spr.values())
    for rid in [f"SPR_0{i}" for i in range(1, 7)]:
        row = spr[rid]
        assert row["qc_status"] == "ok"
        l_nm = float(row["analyte_nM"])
        assert float(row["k_obs_1_s"]) == pytest.approx(2.5e5 * (l_nm * 1e-9) + 5.0e-3, abs=1e-5), rid
        theta = l_nm / (20.0 + l_nm)
        assert float(row["theta_occ"]) == pytest.approx(theta, abs=1e-4), rid
        assert float(row["r_eq_ru"]) == pytest.approx(100.0 * theta, abs=0.02), rid
    assert spr["SPR_07"]["qc_status"] == "mass-transport-limited" and spr["SPR_07"]["theta_occ"] == ""
    assert spr["SPR_08"]["qc_status"] == "missing-injection" and spr["SPR_08"]["k_obs_1_s"] == ""

    # 3. Docking enrichment benchmark CSV
    vs = {r["protocol_id"]: r for r in load_csv("labs/docking-enrichment-benchmark-synthetic.csv")}
    assert len(vs) == 8
    assert all(r["data_status"] == "synthetic-original" for r in vs.values())
    for pid in [f"VS_0{i}" for i in range(1, 8)]:
        row = vs[pid]
        ef1 = (float(row["top1_actives"]) / float(row["top1_selected"])) / (
            float(row["n_actives"]) / float(row["n_total"])
        )
        assert float(row["ef1_fold"]) == pytest.approx(ef1, abs=1e-4), pid
    assert vs["VS_06"]["decoy_status"] == "property-mismatched"
    assert vs["VS_07"]["decoy_status"] == "analog-biased"
    assert vs["VS_08"]["decoy_status"] == "missing-benchmark-split" and vs["VS_08"]["top1_actives"] == ""


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    tm_k = float(row["tm_K"])
    dhm = float(row["dhm_kJ_mol"])
    dcp = float(row["dcp_kJ_mol_K"])
    dgu310 = dgu_gh(310.0, tm_k, dhm, dcp)
    kon = float(row["kon_1_Ms"])
    koff = float(row["koff_1_s"])
    kd_nm = (koff / kon) * 1e9
    thalf = math.log(2.0) / koff
    ytot = float(row["ytot_mg_L"])
    fsol = float(row["f_sol"])
    ysol = ytot * fsol

    failed: set[str] = set()
    if tm_k < 320.0:
        failed.add("stability-unfolded")
    elif tm_k < 335.0 or dgu310 < 15.0:
        failed.add("stability")

    if kd_nm > 25.0 or thalf < 100.0:
        failed.add("affinity-kinetics")

    if row["plddt_core"] == "" or row["pae_interface_A"] == "":
        failed.add("missing-structure-audit")
    else:
        plddt = float(row["plddt_core"])
        pae = float(row["pae_interface_A"])
        if plddt < 80.0:
            failed.add("low-plddt")
        elif pae > 8.0:
            failed.add("hinge-pae-trap")

    if fsol < 0.25:
        failed.add("aggregation-collapsed")
    elif fsol < 0.50 or ysol < 80.0:
        failed.add("solubility")

    ef1: float | None = None
    if row["top1_actives"] == "":
        failed.add("missing-enrichment")
    else:
        ef1 = (float(row["top1_actives"]) / float(row["top1_selected"])) / (
            float(row["n_actives"]) / float(row["n_total"])
        )
        if row["decoy_status"] != "property-matched":
            failed.add("decoy-biased")
        elif ef1 < 20.0:
            failed.add("low-enrichment")

    return {"dgu310": dgu310, "kd_nm": kd_nm, "thalf": thalf, "ysol": ysol, "ef1": ef1}, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_ENG_1", "R_ENG_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_ENG_1"])
    assert m1["dgu310"] == pytest.approx(22.161, abs=1e-2)
    assert m1["kd_nm"] == pytest.approx(16.0, abs=1e-3)
    assert m1["thalf"] == pytest.approx(173.29, abs=0.05)
    assert m1["ysol"] == pytest.approx(150.0, abs=1e-3)
    assert m1["ef1"] == pytest.approx(30.0, abs=1e-3)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_ENG_2"])
    assert m2["ysol"] == pytest.approx(72.0, abs=1e-3)
    assert f2 == {"hinge-pae-trap", "solubility", "decoy-biased"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_ENG_1", "P_ENG_2", "P_ENG_3", "P_ENG_4"}
    expected_fails = {
        "P_ENG_1": set(),
        "P_ENG_2": {"affinity-kinetics", "hinge-pae-trap"},
        "P_ENG_3": {"stability", "decoy-biased"},
        "P_ENG_4": {"aggregation-collapsed", "missing-structure-audit", "missing-enrichment"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "22.161",
        "173.29",
        "20.177",
        "24.801",
        "231.05",
        "46.21",
        "12.367",
        "aggregation-collapsed",
        "missing-benchmark-split",
    ):
        assert token in worked
