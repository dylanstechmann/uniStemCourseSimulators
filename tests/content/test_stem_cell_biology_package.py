"""Stem Cell Biology 0.4.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import os
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/stem-cell-biology"
CID = "stem-cell-biology"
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
REGISTRY_PATH = Path(
    os.environ.get("COURSELAB_SOURCE_REGISTRY") or (ROOT / "content/sources/registry.json")
)
REGISTRY = {
    s["id"]: s for s in json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["sources"]
}
EXPECTED_SOURCES = {
    "stemcell-mit-ocw-7-016-syllabus",
    "stemcell-mit-ocw-7-06x-landing",
    "stemcell-mit-ocw-20-320-syllabus",
    "stemcell-mit-ocw-20-430j-syllabus",
    "stemcell-mit-ocw-2-787j-syllabus",
    "stemcell-openstax-bio2e-ch16",
    "stemcell-openstax-bio2e-ch43",
    "stemcell-nih-stem-cell-basics",
    "stemcell-isscr-guidelines",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def shannon_h(ps: list[float]) -> float:
    return -sum(p * math.log2(p) for p in ps if p > 0)


def k_eff(ps: list[float]) -> float:
    return 2.0 ** shannon_h(ps)


def branch_pext(p: float, q: float) -> float:
    return 1.0 if p <= q else min(1.0, q / p)


def saddle_roots(a: float) -> tuple[float, float]:
    disc = math.sqrt(a * a - 4.0)
    return ((a - disc) / 2.0, (a + disc) / 2.0)


def grn_barrier(a: float) -> float:
    xm, xp = saddle_roots(a)

    def anti(u: float) -> float:
        return a * (u - math.atan(u)) - 0.5 * u * u

    return anti(xp) - anti(xm)


def meth_steady(fm: float, fd: float) -> float:
    return fd / (1.0 - fm + fd)


def meth_at_n(m0: float, fm: float, fd: float, n: int) -> float:
    minf = meth_steady(fm, fd)
    return minf + (m0 - minf) * ((fm - fd) ** n)


def esc_n_star(
    alpha_n: float,
    gamma_n: float,
    sigma_s: float,
    w_b: float,
    s_b: float,
    g0: float,
    gb: float,
    i_gsk: float,
    w_e: float,
    kappa: float,
    i_mek: float,
) -> tuple[float, float, float]:
    ep = (kappa * (1.0 - i_mek)) / (1.0 + kappa * (1.0 - i_mek))
    beta = s_b / (g0 + gb * (1.0 - i_gsk))
    n_star = (alpha_n / gamma_n) * ((sigma_s + w_b * beta) / (1.0 + w_e * ep))
    return ep, beta, n_star


def ipsc_competing(k_rep: float, k_sen: float, t: float) -> tuple[float, float]:
    f_inf = k_rep / (k_rep + k_sen)
    return f_inf, f_inf * (1.0 - math.exp(-(k_rep + k_sen) * t))


def hsc_flux(n_lt: float, k_qa: float, k_aq: float, lam_a: float, m_ta: int) -> tuple[float, float, float]:
    f_q = k_aq / (k_qa + k_aq)
    lam_eff = lam_a * (1.0 - f_q)
    return f_q, lam_eff, n_lt * lam_eff * (2.0 ** m_ta)


def rd_lambda(d: float, k: float) -> float:
    return math.sqrt(d / k)


def neutral_tau_fix(n_eff: int, rep_rate: float) -> float:
    return (n_eff ** 2 - 1) / (6.0 * rep_rate)


def yap_nc(r0: float, dr: float, e_kpa: float, ec_kpa: float, n: int = 2) -> float:
    return r0 + dr * (e_kpa ** n) / (ec_kpa ** n + e_kpa ** n)


def turing_lambda(da: float, di: float, det_j: float) -> float:
    qc = math.sqrt(math.sqrt(det_j / (da * di)))
    return 2.0 * math.pi / qc


def rna_vel(beta: float, u: float, gamma: float, s: float) -> float:
    return beta * u - gamma * s


def sweep_frac(f0: float, dr: float, t: float) -> float:
    return 1.0 / (1.0 + ((1.0 - f0) / f0) * math.exp(-dr * t))


def bayes_ppv(prior: float, se: float, sp: float) -> float:
    return (prior * se) / (prior * se + (1.0 - prior) * (1.0 - sp))


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/lineage-kinetics-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/lineage-potency-rehearsal.csv")}

    sc02 = traces["SC02"]
    sc03 = traces["SC03"]
    rd = rehearsal["R_DRIFT"]
    rn = rehearsal["R_NAIVE"]

    _, _, n5_main = esc_n_star(1.20, 0.40, 0.70, 0.50, 1.00, 0.25, 0.75, 0.80, 2.00, 4.00, 0.85)
    _, f6_t = ipsc_competing(0.020, 0.180, 10.0)
    _, _, flux7 = hsc_flux(3000.0, 0.020, 0.080, 0.50, 9)
    p_coll_1 = 0.60**2 + 0.20**2 + 0.15**2 + 0.05**2
    ppv_seq1 = bayes_ppv(0.050, 0.95, 0.85)
    ppv_seq2 = bayes_ppv(ppv_seq1, 0.90, 0.98)

    # Independent first-principles recalculations for 0.2.0 deepening items
    kl_1 = sum(
        p * math.log2(p / q)
        for p, q in zip([0.70, 0.15, 0.10, 0.05], [0.40, 0.30, 0.20, 0.10], strict=True)
    )
    exp_2 = math.exp(0.80 * (0.40 - 0.25) * 10.0)
    pext_t_2 = (0.25 * (exp_2 - 1.0)) / (0.40 * exp_2 - 0.25)
    alpha_c_3 = 0.60 * (3.0 / (2.0 ** (2.0 / 3.0)))
    n_mem_4 = -1.0 / math.log(0.920 - 0.020)
    f_atp_ox_5 = (30.0 * 0.180) / (2.0 * (1.0 - 0.180) + 30.0 * 0.180)
    x_erl_6 = 0.200 * 8.00
    f3_erl_6 = 1.0 - math.exp(-x_erl_6) * (1.0 + x_erl_6 + 0.5 * (x_erl_6**2))
    c_eff_7 = 1.0 / sum(x * x for x in [0.50, 0.20, 0.15, 0.10, 0.05])
    theta_k_8 = (5.0 * (16.0 - 5.0)) / (2.0 * 0.20)
    e_thresh_9 = 12.0 * math.sqrt((2.60 - 0.50) / (0.50 + 3.50 - 2.60))
    det_j_10 = 0.25 * (-0.60) - (-0.80) * 0.50
    d_c_10 = ((math.sqrt(det_j_10) + math.sqrt(-(-0.80) * 0.50)) / 0.25) ** 2
    s_ind_11 = (30.0 / 0.60) * (
        1.0
        - (1.80 * math.exp(-0.60 * 1.50) - 0.60 * math.exp(-1.80 * 1.50)) / (1.80 - 0.60)
    )
    p_fix_moran_13 = (1.0 - math.exp(-0.040)) / (1.0 - math.exp(-60.0 * 0.040))

    return {
        "stem-cell-biology-1:shannon-entropy": (shannon_h([0.50, 0.25, 0.25, 0.00]), ""),
        "stem-cell-biology-1:effective-lineages": (k_eff([0.70, 0.15, 0.10, 0.05]), ""),
        "stem-cell-biology-1:kl-commitment-divergence": (kl_1, ""),
        "stem-cell-biology-2:extinction-prob": (branch_pext(0.40, 0.25), ""),
        "stem-cell-biology-2:branch-variance": (0.30 + 0.30, ""),
        "stem-cell-biology-2:finite-time-extinction": (pext_t_2, ""),
        "stem-cell-biology-3:saddle-attractor": (saddle_roots(1.16 / 0.40)[1], ""),
        "stem-cell-biology-3:waddington-barrier": (grn_barrier(2.50), ""),
        "stem-cell-biology-3:hill-saddle-node-threshold": (alpha_c_3, ""),
        "stem-cell-biology-4:meth-steady-state": (meth_steady(0.970, 0.015), ""),
        "stem-cell-biology-4:meth-after-n-divs": (meth_at_n(0.900, 0.950, 0.0, 15), ""),
        "stem-cell-biology-4:epigenetic-memory-divisions": (n_mem_4, ""),
        "stem-cell-biology-5:naive-n-star": (n5_main, ""),
        "stem-cell-biology-5:erk-attenuation": (1.0 - 1.0 / 9.0, ""),
        "stem-cell-biology-5:naive-oxphos-atp-fraction": (f_atp_ox_5, ""),
        "stem-cell-biology-6:competing-conversion": (f6_t, ""),
        "stem-cell-biology-6:division-dilution-ipsc": (1.0 - 0.960**12, ""),
        "stem-cell-biology-6:erlang-3step-cdf": (f3_erl_6, ""),
        "stem-cell-biology-7:hsc-mature-flux": (flux7, ""),
        "stem-cell-biology-7:hsc-clonal-competition": (sweep_frac(0.050, 0.040, 40.0), ""),
        "stem-cell-biology-7:simpson-effective-clones": (c_eff_7, ""),
        "stem-cell-biology-8:neutral-fixation-time": (neutral_tau_fix(16, 0.25), ""),
        "stem-cell-biology-8:wnt-niche-depth": (rd_lambda(18.0, 0.020) * math.log(4.0), "μm"),
        "stem-cell-biology-8:unconditional-absorption-time": (theta_k_8, ""),
        "stem-cell-biology-9:yap-nc-ratio": (yap_nc(0.50, 3.50, 20.0, 10.0, 2), ""),
        "stem-cell-biology-9:clutch-traction": ((8.00 * 4.00 / 16.0) * 1000.0, "Pa"),
        "stem-cell-biology-9:lineage-stiffness-threshold": (e_thresh_9, ""),
        "stem-cell-biology-10:turing-wavelength": (turing_lambda(2.0, 162.0, 0.040), "μm"),
        "stem-cell-biology-10:thiele-modulus": (150.0 / rd_lambda(25.0, 0.090), ""),
        "stem-cell-biology-10:turing-critical-diffusivity-ratio": (d_c_10, ""),
        "stem-cell-biology-11:rna-velocity-calc": (rna_vel(1.40, 20.0, 0.50, 32.0), ""),
        "stem-cell-biology-11:crispr-collision": (p_coll_1**2, ""),
        "stem-cell-biology-11:induction-spliced-transient": (s_ind_11, ""),
        "stem-cell-biology-12:sc03-pext": (branch_pext(float(sc03["p_sym_self"]), float(sc03["q_sym_diff"])), ""),
        "stem-cell-biology-12:sc02-tau-fix": (neutral_tau_fix(int(sc02["n_eff_niches"]), float(sc02["rep_rate_per_day"])), ""),
        "stem-cell-biology-13:sweep-fraction-t": (sweep_frac(0.020, 0.10, 25.0), ""),
        "stem-cell-biology-13:neutral-passage-snvs": (60.0 + 1.5 * 3.2 * 30.0, ""),
        "stem-cell-biology-13:moran-fixation-probability": (p_fix_moran_13, ""),
        "stem-cell-biology-project-guide:rehearsal-entropy-drift": (shannon_h([float(rd[f"p_state_{i}"]) for i in range(1, 5)]), ""),
        "stem-cell-biology-project-guide:rehearsal-tau-naive": (neutral_tau_fix(int(rn["n_eff_niches"]), float(rn["rep_rate_per_day"])), ""),
        "stem-cell-biology-14:bayes-ppv-marker": (bayes_ppv(0.040, 0.96, 0.88), ""),
        "stem-cell-biology-14:sequential-bayes-ppv": (ppv_seq2, ""),
        "stem-cell-biology-15:jensen-shannon-excess": (shannon_h([0.40, 0.30, 0.30, 0.00]), ""),
        "stem-cell-biology-15:euploid-decay-masking": (1.0 - sweep_frac(0.020, 0.090, 30.0), ""),
    }


def expected_variant_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/lineage-kinetics-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/lineage-potency-rehearsal.csv")}
    sc05 = traces["SC05"]
    rn = rehearsal["R_NAIVE"]

    _, _, n5_alt = esc_n_star(1.20, 0.40, 0.80, 0.60, 1.00, 0.20, 0.80, 0.75, 2.00, 5.00, 0.80)
    _, f6_alt = ipsc_competing(0.030, 0.120, 10.0)
    _, _, flux7_alt = hsc_flux(4000.0, 0.015, 0.085, 0.40, 10)

    return {
        "stem-cell-biology-1:shannon-entropy": (shannon_h([0.40, 0.40, 0.20, 0.00]), ""),
        "stem-cell-biology-2:extinction-prob": (branch_pext(0.45, 0.30), ""),
        "stem-cell-biology-3:saddle-attractor": (saddle_roots(1.30 / 0.50)[1], ""),
        "stem-cell-biology-4:meth-steady-state": (meth_steady(0.980, 0.005), ""),
        "stem-cell-biology-5:naive-n-star": (n5_alt, ""),
        "stem-cell-biology-6:competing-conversion": (f6_alt, ""),
        "stem-cell-biology-7:hsc-mature-flux": (flux7_alt, ""),
        "stem-cell-biology-8:neutral-fixation-time": (neutral_tau_fix(20, 0.30), ""),
        "stem-cell-biology-9:yap-nc-ratio": (yap_nc(0.40, 3.60, 15.0, 15.0, 2), ""),
        "stem-cell-biology-10:turing-wavelength": (turing_lambda(4.0, 144.0, 0.025), "μm"),
        "stem-cell-biology-11:rna-velocity-calc": (rna_vel(1.80, 15.0, 0.60, 30.0), ""),
        "stem-cell-biology-12:sc03-pext": (branch_pext(float(sc05["p_sym_self"]), float(sc05["q_sym_diff"])), ""),
        "stem-cell-biology-13:sweep-fraction-t": (sweep_frac(0.015, 0.12, 25.0), ""),
        "stem-cell-biology-project-guide:rehearsal-entropy-drift": (shannon_h([float(rn[f"p_state_{i}"]) for i in range(1, 5)]), ""),
        "stem-cell-biology-14:bayes-ppv-marker": (bayes_ppv(0.100, 0.90, 0.85), ""),
        "stem-cell-biology-15:jensen-shannon-excess": (shannon_h([0.50, 0.25, 0.25, 0.00]), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/lineage-kinetics-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/lineage-potency-rehearsal.csv")}

    ep5, b5, n5_0 = esc_n_star(1.50, 0.50, 0.80, 0.50, 1.20, 0.20, 1.00, 0.00, 2.00, 4.00, 0.90)
    f6_inf2, f6_t2 = ipsc_competing(0.020, 0.060, 15.0)
    fq7, lam7, flux7 = hsc_flux(2500.0, 0.012, 0.108, 0.60, 10)
    r9_d = yap_nc(0.30, 2.70, 24.0, 12.0, 2)
    lam10_d = rd_lambda(40.0, 0.040)

    sc03, sc04, sc06 = traces["SC03"], traces["SC04"], traces["SC06"]
    rn, rd = rehearsal["R_NAIVE"], rehearsal["R_DRIFT"]

    ppv15_d1 = bayes_ppv(0.060, 0.92, 0.80)
    ppv15_d2 = bayes_ppv(ppv15_d1, 0.85, 0.98)

    h16_b = shannon_h([0.50, 0.25, 0.25, 0.00])
    h16_c = 0.50 * shannon_h([0.80, 0.20, 0.00, 0.00]) + 0.50 * shannon_h([0.20, 0.30, 0.50, 0.00])

    return {
        "stem-cell-biology-1:mixture-concavity-table": {
            "h_bulk": shannon_h([0.60, 0.40, 0.00, 0.00]),
            "h_clone_avg": 0.0,
            "interp": "0",
        },
        "stem-cell-biology-2:branching-table": {
            "mu": 2.0 * 0.38 + 0.42,
            "export_flux": 0.50 * (1.0 - 0.38 + 0.20),
            "ext_two": branch_pext(0.38, 0.20) ** 2,
            "regime": "0",
        },
        "stem-cell-biology-3:toggle-bifurcation-table": {
            "scrit": (3 - 1) ** (-1.0 / 3.0),
            "acrit": ((3 - 1) ** (-1.0 / 3.0)) * 1.50,
            "status": "0",
        },
        "stem-cell-biology-4:bivalent-methylation-table": {
            "p_act": 0.30 / 0.50,
            "tau_res": 1.0 / 0.50,
            "m_10": meth_at_n(0.850, 0.950, 0.010, 10),
            "x_state": "0",
        },
        "stem-cell-biology-5:lif-2i-comparison-table": {
            "ep_mek": ep5,
            "beta_mek": b5,
            "n_mek": n5_0,
            "synergy": "0",
        },
        "stem-cell-biology-6:roadblock-attenuation-table": {
            "finf_new": f6_inf2,
            "tau_cond": 1.0 / 0.080,
            "f15": f6_t2,
            "paradox": "0",
        },
        "stem-cell-biology-7:hsc-quiescence-table": {
            "fq": fq7,
            "lam_eff": lam7,
            "jmat": flux7,
            "caveat": "0",
        },
        "stem-cell-biology-8:crypt-drift-table": {
            "p_fix": 0.10,
            "tau_fix": neutral_tau_fix(10, 0.20),
            "x_niche": 24.0 * math.log(6.0),
            "scaling": "0",
        },
        "stem-cell-biology-9:mechano-table": {
            "sigma": 5.00 * 24.0 / 32.0,
            "r_nc": r9_d,
            "f_nuc": r9_d / (1.0 + r9_d),
            "visco": "0",
        },
        "stem-cell-biology-10:organoid-morphogen-table": {
            "lam": lam10_d,
            "x_theta": lam10_d * math.log(6.0),
            "err_x": lam10_d * 0.10,
            "regime": "0",
        },
        "stem-cell-biology-11:scrna-velocity-barcoding-table": {
            "u_eq": (0.30 / 1.20) * 40.0,
            "vel": rna_vel(1.20, 8.0, 0.30, 40.0),
            "p_bday": 1.0 - math.exp(-(100.0 * 99.0) / 20000.0),
            "phase": "0",
        },
        "stem-cell-biology-12:lab-reconciliation": {
            "sc03_vel": rna_vel(float(sc03["beta_splicing_per_h"]), float(sc03["unspliced_u"]), float(sc03["gamma_decay_per_h"]), float(sc03["spliced_s"])),
            "sc04_vcalc": rna_vel(float(sc04["beta_splicing_per_h"]), float(sc04["unspliced_u"]), float(sc04["gamma_decay_per_h"]), float(sc04["spliced_s"])),
            "sc06_tau": neutral_tau_fix(int(sc06["n_eff_niches"]), float(sc06["rep_rate_per_day"])),
            "sc04_diag": "0",
        },
        "stem-cell-biology-13:sweep-takeover-table": {
            "t50": math.log(99.0) / 0.15,
            "f20": sweep_frac(0.010, 0.15, 20.0),
            "m20": 40.0 + 60.0,
            "discrim": "0",
        },
        "stem-cell-biology-project-guide:rehearsal-full-reconcile": {
            "rn_pext": branch_pext(float(rn["p_sym_self"]), float(rn["q_sym_diff"])),
            "rn_m": float(rn["methylation_fidelity"]) ** int(rn["n_divisions"]),
            "rn_f": sweep_frac(float(rn["f0_aneuploid"]), float(rn["delta_r_per_day"]), float(rn["sweep_days"])),
            "rd_m": float(rd["methylation_fidelity"]) ** int(rd["n_divisions"]),
            "rd_f": sweep_frac(float(rd["f0_aneuploid"]), float(rd["delta_r_per_day"]), float(rd["sweep_days"])),
            "decision": "0",
        },
        "stem-cell-biology-14:assay-bayes-table": {
            "lr1": 0.92 / 0.20,
            "lr2": 0.85 / 0.02,
            "ppv2": ppv15_d2,
            "corr": "0",
        },
        "stem-cell-biology-15:artifact-audit-table": {
            "h_bulk": h16_b,
            "h_mean": h16_c,
            "dh": h16_b - h16_c,
            "audit": "0",
        },
    }


def test_stem_cell_biology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 114 and len(CARDS) == 76 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    # Check 100% objective coverage in retrieval cards
    card_objs = {oid for c in CARDS for oid in c["objective_ids"]}
    assert card_objs == {o["id"] for o in MANIFEST["lesson_objectives"]}

    # Check source registry when merged/override registry is active
    curriculum = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))
    is_promoted = all(n.get("id") != CID for n in curriculum.get("catalog_only", []))
    if os.environ.get("COURSELAB_SOURCE_REGISTRY") or is_promoted or EXPECTED_SOURCES <= set(REGISTRY):
        assert EXPECTED_SOURCES <= set(REGISTRY)
        for sid in EXPECTED_SOURCES:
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
    for term in ("dosing", "fda/ema", "gmp", "unreviewed", "formative-only"):
        assert term in scope_text

    # Guardrail against operational culture recipe leaks across all authored files
    forbidden_recipe = re.compile(
        r"\b(?:trypsin(?:ize)?\s+for\s+\d+|incubator\s+at\s+\d+|5%\s*co2|ml\s+of\s+medium|passage\s+at\s+\d+%)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert not forbidden_recipe.search(path.read_text(encoding="utf-8")), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_stem_cell_biology_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.45 + spec["tolerance"] * 5.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected", sorted(expected_variant_map().items()))
def test_stem_cell_biology_authored_variants_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    base = BANK[qid]
    variant = base["randomization"]["variants"][0]
    resolved = {k: v for k, v in base.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.45 + spec["tolerance"] * 5.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_stem_cell_biology_data_interpretation_items_recompute_and_grade(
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


def test_stem_cell_biology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/lineage-kinetics-traces.csv")
    assert len(traces) == 6
    sc05 = next(r for r in traces if r["record_id"] == "SC05")
    assert sc05["unspliced_u"] == "" and sc05["spliced_s"] == "" and sc05["reported_velocity_per_h"] == ""
    assert sc05["evidence_status"] == "rna-velocity-unrecorded"
    sc04 = next(r for r in traces if r["record_id"] == "SC04")
    assert sc04["evidence_status"] == "velocity-reconciliation-mismatch"
    sc04_vcalc = rna_vel(float(sc04["beta_splicing_per_h"]), float(sc04["unspliced_u"]), float(sc04["gamma_decay_per_h"]), float(sc04["spliced_s"]))
    assert sc04_vcalc == pytest.approx(6.0, abs=1e-6)
    assert float(sc04["reported_velocity_per_h"]) == pytest.approx(-4.0, abs=1e-6)

    for r in load_csv("assignments/lineage-potency-rehearsal.csv"):
        ps = [float(r[f"p_state_{i}"]) for i in range(1, 5)]
        passes = (
            shannon_h(ps) >= 1.80
            and branch_pext(float(r["p_sym_self"]), float(r["q_sym_diff"])) <= 0.65
            and (float(r["methylation_fidelity"]) ** int(r["n_divisions"])) >= 0.70
            and neutral_tau_fix(int(r["n_eff_niches"]), float(r["rep_rate_per_day"])) >= 80.0
            and sweep_frac(float(r["f0_aneuploid"]), float(r["delta_r_per_day"]), float(r["sweep_days"])) <= 0.08
        )
        assert passes is (r["candidate_id"] == "R_NAIVE")

    project_passing = []
    for r in load_csv("assessment-specs/lineage-potency-candidates.csv"):
        ps = [float(r[f"p_state_{i}"]) for i in range(1, 5)]
        passes = (
            shannon_h(ps) >= 1.75
            and branch_pext(float(r["p_sym_self"]), float(r["q_sym_diff"])) <= 0.70
            and (float(r["methylation_fidelity"]) ** int(r["n_divisions"])) >= 0.65
            and neutral_tau_fix(int(r["n_eff_niches"]), float(r["rep_rate_per_day"])) >= 60.0
            and sweep_frac(float(r["f0_aneuploid"]), float(r["delta_r_per_day"]), float(r["sweep_days"])) <= 0.10
        )
        if passes:
            project_passing.append(r["candidate_id"])
    assert project_passing == ["P_A", "P_D"]

    guide = (COURSE / "assignments/lineage-potency-audit-project-guide.md").read_text(encoding="utf-8")
    assert "P_A" in guide and "P_D" in guide
    assert "P_B" in guide and "0.2342" in guide


def test_stem_cell_biology_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-4:symbolic-cpg-methylation-steady-state",
                "1 / (1 + (1 - f_m) / f_d)",
                "f_d / (f_m + f_d)",
            ),
            (
                f"{CID}-8:symbolic-crypt-neutral-fixation-time",
                "((N_eff - 1) * (N_eff + 1)) / (6 * lam_rep)",
                "(N_eff - 1) / (6 * lam_rep)",
            ),
        ],
        (
            f"{CID}-2:graph-critical-clone-survival-vs-time",
            f"{CID}-9:graph-yap-nc-ratio-vs-matrix-stiffness",
        ),
    )


def test_stem_cell_biology_structured_items_grade_full_partial_and_wrong():
    expected_ids = (
        f"{CID}-12:clonal-kinetics-audit-structured",
        f"{CID}-15:potency-artifact-audit-structured",
    )
    for qid in expected_ids:
        item = BANK[qid]
        assert item["type"] == "structured"
        specs = item["solution_spec"]["field_specs"]
        fields = {f["id"]: f for f in item["response_fields"]}
        good = {s["id"]: str(s["answer"]) for s in specs}
        bad = {
            s["id"]: str((s["answer"] + 1) % len(fields[s["id"]]["options"]))
            for s in specs
        }
        partial_one = {**bad, specs[0]["id"]: good[specs[0]["id"]]}
        partial_two = {**good, specs[-1]["id"]: bad[specs[-1]["id"]]}

        res_full = grade(item, AttemptRequest(response=good))
        assert res_full.correct and res_full.score == pytest.approx(float(item["points"])), qid
        assert res_full.feedback.diagnosis == "structured_rubric_complete", qid

        res_p1 = grade(item, AttemptRequest(response=partial_one))
        assert not res_p1.correct and res_p1.score == pytest.approx(1.0), qid
        assert res_p1.feedback.diagnosis == "structured_rubric_partial", qid

        res_p2 = grade(item, AttemptRequest(response=partial_two))
        assert not res_p2.correct and res_p2.score == pytest.approx(2.0), qid
        assert res_p2.feedback.diagnosis == "structured_rubric_partial", qid

        res_bad = grade(item, AttemptRequest(response=bad))
        assert not res_bad.correct and res_bad.score == pytest.approx(0.0), qid
        assert res_bad.feedback.diagnosis == "structured_rubric_incorrect", qid

        res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
        assert not res_malformed.correct and res_malformed.score == pytest.approx(0.0), qid
        assert res_malformed.feedback.diagnosis == "malformed_response", qid
