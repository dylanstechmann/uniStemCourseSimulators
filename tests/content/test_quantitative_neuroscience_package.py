"""Quantitative Neuroscience, Neural Engineering & Brain Aging Biophysics 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant/structured grading,
and strictly computational/synthetic non-clinical, non-diagnostic, non-implant scope tests.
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

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/quantitative-neuroscience-neural-engineering"
CID = "quantitative-neuroscience-neural-engineering"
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
    "qnne-mit-9-40",
    "qnne-mit-9-40-syl",
    "qnne-mit-9-29j",
    "qnne-mit-9-01",
    "qnne-mit-6-021j",
    "qnne-ncbi-neuro",
    "qnne-nih-nia",
}

R_GAS = 8.314462618
F_FARADAY = 96485.33212
KB = 1.380649e-23
T_PHYS = 310.15
VT_PHYS_MV = 1000.0 * R_GAS * T_PHYS / F_FARADAY
LN10_VT_PHYS_MV = VT_PHYS_MV * math.log(10.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    a_m = float(row["cab_a_um"]) * 1e-6
    rm = float(row["cab_Rm_ohm_m2"])
    ri = float(row["cab_Ri_ohm_m"])
    cm = float(row["cab_Cm_F_m2"])
    xsyn = float(row["cab_xsyn_um"])
    lam_um = math.sqrt(a_m * rm / (2.0 * ri)) * 1e6
    vfrac = 100.0 * math.exp(-xsyn / lam_um)
    taum = 1000.0 * rm * cm

    re_ohm = float(row["rec_Re_ohm"])
    df = float(row["rec_df_Hz"])
    temp = float(row["rec_T_K"])
    vafe = float(row["rec_vAFE_mV"])
    i0 = float(row["rec_I0_nA"]) * 1e-9
    sig = float(row["rec_sigma_S_m"])
    dist = float(row["rec_r_um"]) * 1e-6
    vne = 1000.0 * math.sqrt(4.0 * KB * temp * re_ohm * df)
    vtot = math.hypot(vne, vafe)
    vpk = 1000.0 * i0 / (4.0 * math.pi * sig * dist)
    snr = vpk / vtot

    zmax = math.log(float(row["opt_I0_W_cm2"]) / float(row["opt_Ith_W_cm2"])) / float(
        row["opt_mueff_mm_inv"]
    )
    dt_k = float(row["opt_P_W"]) * float(row["opt_Rth_K_W"])

    ktot = float(row["age_kglym_h_inv"]) + float(row["age_kbbb_h_inv"])
    css = float(row["age_Sprod_nM_h"]) / ktot
    thalf = math.log(2.0) / ktot
    ccrit = float(row["age_Ccrit_nM"])

    cap_bom = float(row["cap_BOM_CU"])
    c_var = float(row["var_CU_per_sess"])
    n_sess = float(row["annual_sessions"])
    bench = float(row["core_benchmark_CU"])
    csess = cap_bom / n_sess + c_var

    failed: set[str] = set()
    if vfrac < 45.0 or taum > 25.0:
        failed.add("cable")
    if snr < 6.00 or vtot > 0.0150:
        failed.add("recording")
    if zmax < 0.800 or dt_k > 1.00:
        failed.add("optogenetics")
    if css > ccrit or thalf > 3.00:
        failed.add("aging_clearance")
    if cap_bom > 6000.0 or csess > bench:
        failed.add("economics")

    return {
        "lam_um": lam_um,
        "vfrac": vfrac,
        "taum": taum,
        "vne": vne,
        "vtot": vtot,
        "vpk": vpk,
        "snr": snr,
        "zmax": zmax,
        "dt_k": dt_k,
        "ktot": ktot,
        "css": css,
        "thalf": thalf,
        "csess": csess,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "nernst":
        co, ci, z = p
        return (VT_PHYS_MV / z) * math.log(co / ci)
    if family == "ghk":
        pk, pna, pcl, ko, ki, nao, nai, clo, cli = p
        return VT_PHYS_MV * math.log((pk * ko + pna * nao + pcl * cli) / (pk * ki + pna * nai + pcl * clo))
    if family == "parallel_vm":
        gk, gna, gl, ek, ena, el = p
        return (gk * ek + gna * ena + gl * el) / (gk + gna + gl)
    if family == "soma_charge_pc":
        r_um, cm, dv_mv = p
        return 4.0 * math.pi * ((r_um * 1e-6) ** 2) * cm * (dv_mv * 1e-3) * 1e12
    if family == "cable_lambda_um":
        a_um, rm, ri = p
        return math.sqrt((a_um * 1e-6) * rm / (2.0 * ri)) * 1e6
    if family == "exp_decay":
        v0, x, lam = p
        return v0 * math.exp(-x / lam)
    if family == "rall_d0":
        return (2.0 ** (2.0 / 3.0)) * p[0]
    if family == "cable_rinf_mv_na":
        a_um, rm, ri = p
        return math.sqrt(rm * ri / (2.0 * (math.pi**2) * ((a_um * 1e-6) ** 3))) * 1e-6
    if family == "hh_minf_pct":
        return 100.0 * p[0] / (p[0] + p[1])
    if family == "hh_tau":
        return 1.0 / (p[0] + p[1])
    if family == "hh_ina":
        gbar, m, h, dv = p
        return gbar * (m**3) * h * dv
    if family == "lif_hz":
        taum, dvth, tref, rmi = p
        return 1000.0 / (tref + taum * math.log(rmi / (rmi - dvth)))
    if family == "binom_success_pct":
        n, prob = p
        return 100.0 * (1.0 - (1.0 - prob) ** n)
    if family == "alpha_g":
        gmax, t, tau = p
        return gmax * (t / tau) * math.exp(1.0 - t / tau)
    if family == "stp_xinf_pct":
        u_val, freq, taud = p
        return 100.0 / (1.0 + u_val * freq * taud)
    if family == "binom_sd":
        n, prob, q_val = p
        return q_val * math.sqrt(n * prob * (1.0 - prob))
    if family == "pois_ge1_pct":
        return 100.0 * (1.0 - math.exp(-p[0] * p[1]))
    if family == "cox_fano":
        t_win, mu_r, sig_r = p
        return 1.0 + (sig_r**2 / mu_r) * t_win
    if family == "binary_ent_rate":
        rate, dt_s = p
        prob = rate * dt_s
        return (-prob * math.log2(prob) - (1.0 - prob) * math.log2(1.0 - prob)) / dt_s
    if family == "wc_e":
        he, wee, wei, wie = p
        return he / (1.0 - wee + wei * wie)
    if family == "wc_gamma_hz":
        tau, wee, wii, loop = p
        det = ((1.0 - wee) * (1.0 + wii) + loop) / (tau**2)
        return math.sqrt(det) / (2.0 * math.pi)
    if family == "isn_di":
        wee, wei, wie, dhi = p
        return (1.0 - wee) * dhi / (1.0 - wee + wei * wie)
    if family == "jn_mv":
        res, df = p
        return 1000.0 * math.sqrt(4.0 * KB * T_PHYS * res * df)
    if family == "point_v_mv":
        i_na, sig, r_um = p
        return 1000.0 * (i_na * 1e-9) / (4.0 * math.pi * sig * (r_um * 1e-6))
    if family == "opt_zmax":
        i0, ith, mu = p
        return math.log(i0 / ith) / mu
    if family == "rc_ext_pct":
        ps, q_flow = p
        return 100.0 * (1.0 - math.exp(-ps / q_flow))
    if family == "tlag":
        t1, c1, c2, gamma = p
        return t1 * ((c1 / c2) ** gamma)
    if family == "pmf_mv":
        dpsi, dph = p
        return dpsi + LN10_VT_PHYS_MV * dph
    if family == "case_m2":
        return 0.0000400 * (p[0] ** 3)
    if family == "case_snr":
        c_nm, sig_r = p
        return abs(0.000400 * (c_nm**2) - 0.0000400 * (c_nm**3)) / sig_r
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_NEURO_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_NEURO_2"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_NEURO_2"])
M_P4, _ = eval_capstone_row(CAND_MAP["P_NEURO_4"])

NUM_CASES = [
    (f"{CID}-1:nernst-potassium-potential", "nernst", [4.0, 140.0, 1.0]),
    (f"{CID}-1:nernst-calcium-potential", "nernst", [2.0, 0.000100, 2.0]),
    (f"{CID}-1:ghk-resting-voltage", "ghk", [1.0, 0.040, 0.450, 4.0, 140.0, 145.0, 12.0, 115.0, 8.0]),
    (f"{CID}-1:parallel-conductance-vm", "parallel_vm", [0.800, 0.050, 0.150, -90.0, 60.0, -60.0]),
    (f"{CID}-2:cable-length-constant", "cable_lambda_um", [2.00, 2.00, 1.00]),
    (f"{CID}-2:membrane-time-constant", "exact", [25.00]),
    (f"{CID}-2:dendritic-steady-attenuation", "exp_decay", [20.0, 350.0, 500.0]),
    (f"{CID}-2:rall-branch-diameter", "rall_d0", [1.50]),
    (f"{CID}-3:hh-gating-steady-state", "hh_minf_pct", [3.20, 0.800]),
    (f"{CID}-3:hh-gating-time-constant", "hh_tau", [0.160, 0.090]),
    (f"{CID}-3:hh-sodium-current-density", "hh_ina", [120.0, 0.800, 0.500, 70.0]),
    (f"{CID}-3:hh-upstroke-dvdt", "exact", [320.0]),
    (f"{CID}-4:lif-firing-rate", "lif_hz", [20.0, 20.0, 2.00, 30.0]),
    (f"{CID}-4:unmyelinated-velocity-scaling", "exact", [0.800 * math.sqrt(16.0)]),
    (f"{CID}-4:myelinated-saltatory-velocity", "exact", [1.20e-3 / 0.0250e-3]),
    (f"{CID}-4:rushton-gratio-thickness", "exact", [2.00]),
    (f"{CID}-5:quantal-mean-epsp", "exact", [8.0 * 0.350 * 0.400]),
    (f"{CID}-5:quantal-success-probability", "binom_success_pct", [6.0, 0.400]),
    (f"{CID}-5:alpha-synapse-peak-conductance", "alpha_g", [4.00, 4.00, 2.00]),
    (f"{CID}-5:stp-steady-state-depression", "stp_xinf_pct", [0.500, 20.0, 0.400]),
    (f"{CID}-6:stdp-ltp-weight-change", "exp_decay", [1.20, 10.0, 20.0]),
    (f"{CID}-6:stdp-net-window-integral", "exact", [0.0100 * 20.0 - 0.0120 * 25.0]),
    (f"{CID}-6:oja-weight-norm", "exact", [1.0 / math.sqrt(0.250)]),
    (f"{CID}-6:bcm-sliding-threshold", "exact", [225.0 / 10.0]),
    (f"{CID}-7:poisson-zero-spike-prob", "pois_ge1_pct", [25.0, 0.0800]),
    (f"{CID}-7:refractory-poisson-cv", "exact", [16.0 / 20.0]),
    (f"{CID}-7:refractory-fano-factor", "exact", [0.25]),
    (f"{CID}-7:doubly-stochastic-fano", "cox_fano", [0.500, 20.0, 6.00]),
    (f"{CID}-8:wilson-cowan-ei-gain", "wc_e", [16.0, 0.600, 1.200, 1.000]),
    (f"{CID}-8:wilson-cowan-gamma-freq", "wc_gamma_hz", [0.0100, 2.00, 0.00, 7.25]),
    (f"{CID}-8:isn-paradoxical-shift", "isn_di", [1.50, 1.00, 1.00, 5.0]),
    (f"{CID}-8:hopfield-memory-capacity", "exact", [138.0]),
    (f"{CID}-9:johnson-nyquist-thermal-noise", "jn_mv", [500000.0, 6000.0]),
    (f"{CID}-9:disk-spreading-resistance", "exact", [3.00 / (4.0 * 10.0e-6)]),
    (f"{CID}-9:randles-impedance-magnitude", "exact", [math.hypot(60000.0, 80000.0)]),
    (f"{CID}-9:shannon-charge-index", "exact", [math.log10(4.0)]),
    (f"{CID}-10:point-source-extracellular-v", "point_v_mv", [40.0, 0.300, 50.0]),
    (f"{CID}-10:spike-sorting-snr", "exact", [0.0960 / 0.0120]),
    (f"{CID}-10:optogenetics-activation-depth", "opt_zmax", [2.00, 0.100, 5.00]),
    (f"{CID}-10:bioheat-temperature-rise", "exact", [0.00500 * 140.0]),
    (f"{CID}-11:renkin-crone-extraction", "rc_ext_pct", [1.20, 0.800]),
    (f"{CID}-11:starling-bbb-filtration", "exact", [(2800.0 - 800.0) - 0.950 * (3400.0 - 200.0)]),
    (f"{CID}-11:glymphatic-washout-halflife", "exact", [math.log(2.0) / 0.300]),
    (f"{CID}-11:glymphatic-steady-state-conc", "exact", [4.50 / 0.300]),
    (f"{CID}-12:amyloid-nucleation-lag-time", "tlag", [40.0, 10.0, 20.0, 1.50]),
    (f"{CID}-12:spike-atp-cost", "exact", [18.0 / 3.0]),
    (f"{CID}-12:mitochondrial-pmf", "pmf_mv", [150.0, 0.600]),
    (f"{CID}-12:proteostasis-monomer-clearance-fraction", "exact", [100.0 * 0.285 / 0.300]),
    (f"{CID}-13:lab-cable-c4-pred", "exp_decay", [20.0, 600.0, 500.0]),
    (f"{CID}-13:lab-snr-s4-pred", "exact", [300.0 / 40.0]),
    (f"{CID}-14:afe-cmrr-mains-residual", "exact", [200.0 / 10000.0]),
    (f"{CID}-14:total-input-referred-noise", "exact", [math.hypot(0.00600, 0.00800)]),
    (f"{CID}-15:capstone-rneuro1-snr", "exact", [M_R1["snr"]]),
    (f"{CID}-15:capstone-rneuro2-clearance-conc", "exact", [M_R2["css"]]),
    (
        f"{CID}-16:synthesis-glial-scar-snr",
        "exact",
        [(M_R1["vpk"] / 2.0) / math.hypot(2.0 * M_R1["vne"], 0.0060)],
    ),
    (f"{CID}-16:synthesis-perivascular-aging-conc", "exact", [3.60 / (0.180 * (0.75**4) + 0.120)]),
    (f"{CID}-17:case-m2-high-conc", "case_m2", [16.0]),
    (f"{CID}-17:case-m2-near-crossover", "case_m2", [10.5]),
]

VARIANT_CASES = [
    (f"{CID}-1:nernst-potassium-potential", "q-02", "nernst", [8.0, 140.0, 1.0]),
    (f"{CID}-2:cable-length-constant", "q-02", "cable_lambda_um", [0.500, 2.00, 1.00]),
    (f"{CID}-3:hh-gating-steady-state", "q-02", "hh_minf_pct", [5.70, 0.300]),
    (f"{CID}-4:lif-firing-rate", "q-02", "lif_hz", [20.0, 20.0, 2.00, 40.0]),
    (f"{CID}-5:quantal-mean-epsp", "q-02", "exact", [8.0 * 0.550 * 0.400]),
    (f"{CID}-6:stdp-ltp-weight-change", "q-02", "exp_decay", [1.20, 30.0, 20.0]),
    (f"{CID}-7:poisson-zero-spike-prob", "q-02", "pois_ge1_pct", [25.0, 0.1200]),
    (f"{CID}-8:wilson-cowan-ei-gain", "q-02", "wc_e", [16.0, 1.200, 1.200, 1.000]),
    (f"{CID}-9:johnson-nyquist-thermal-noise", "q-02", "jn_mv", [2000000.0, 6000.0]),
    (f"{CID}-10:point-source-extracellular-v", "q-02", "point_v_mv", [40.0, 0.300, 100.0]),
    (f"{CID}-11:renkin-crone-extraction", "q-02", "rc_ext_pct", [2.40, 0.800]),
    (f"{CID}-12:amyloid-nucleation-lag-time", "q-02", "tlag", [40.0, 10.0, 40.0, 1.50]),
    (f"{CID}-13:lab-cable-c4-pred", "q-02", "exp_decay", [20.0, 800.0, 500.0]),
    (f"{CID}-14:afe-cmrr-mains-residual", "q-02", "exact", [200.0 / 100000.0]),
    (f"{CID}-15:capstone-rneuro1-snr", "q-02", "exact", [M_P2["snr"]]),
    (
        f"{CID}-16:synthesis-glial-scar-snr",
        "q-02",
        "exact",
        [M_R1["vpk"] / math.hypot(2.0 * M_R1["vne"], 0.0060)],
    ),
    (f"{CID}-17:case-m2-high-conc", "q-02", "case_m2", [14.0]),
]

DI_CASES = [
    (f"{CID}-1:membrane-charge-stoichiometry-audit", "transmembrane_charge_pc", "soma_charge_pc", [10.0, 0.010, 100.0]),
    (f"{CID}-2:semi-infinite-cable-rin-audit", "semi_infinite_rin_mv_na", "cable_rinf_mv_na", [1.00, 2.00, 1.00]),
    (f"{CID}-3:hh-q10-gating-speedup-audit", "tau_n_warm_ms", "exact", [1.50]),
    (f"{CID}-4:fhn-bifurcation-trace-audit", "jacobian_trace", "exact", [1.0 - 0.64 - 0.064]),
    (f"{CID}-5:quantal-variance-mean-audit", "epsp_std_mv", "binom_sd", [10.0, 0.300, 0.500]),
    (f"{CID}-6:homeostatic-multiplicative-scaling-audit", "scaled_strongest_weight", "exact", [1.92]),
    (f"{CID}-7:binary-spike-entropy-rate-audit", "entropy_rate_bits_per_s", "binary_ent_rate", [25.0, 0.00200]),
    (f"{CID}-8:ei-stability-hopf-audit", "w_ee_critical", "exact", [2.50]),
    (f"{CID}-9:voltage-divider-attenuation-audit", "signal_transfer_pct", "exact", [100.0 * 19.50 / 20.00]),
    (f"{CID}-10:blue-vs-red-penetration-audit", "depth_expansion_fold", "exact", [2.50]),
    (f"{CID}-11:perivascular-poiseuille-scaling-audit", "retained_flux_pct", "exact", [100.0 * (0.800**4)]),
    (f"{CID}-12:clearance-decline-tipping-audit", "aged_monomer_conc_nm", "exact", [3.60 / 0.180]),
    (f"{CID}-13:lab-glymphatic-g4-g6-audit", "g4_conc_nm", "exp_decay", [100.0, 4.00, 4.00]),
    (f"{CID}-14:afe-rig-breakeven-audit", "breakeven_sessions", "exact", [2400.0 / 40.0]),
    (f"{CID}-15:capstone-pneuro4-amortization-audit", "pneuro4_csess_cu", "exact", [M_P4["csess"]]),
    (f"{CID}-16:synthesis-optogenetic-thermal-audit", "perturbed_dt_k", "exact", [0.700 * 1.60]),
    (f"{CID}-17:case-probe-discrimination-snr", "snr_high_conc", "case_snr", [16.0, 0.0020]),
]

STRUCTURED_QIDS = [
    f"{CID}-13:lab-reconciliation-structured",
    f"{CID}-14:open-hardware-afe-structured",
    f"{CID}-15:capstone-audit-structured",
    f"{CID}-16:synthesis-coupling-structured",
    f"{CID}-17:case-identifiability-structured",
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    lo_outcomes = {o["id"]: set(o["course_outcome_ids"]) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    all_claimed_outcomes = set()
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed = {
            oid
            for qid in assessment["question_ids"]
            for lo_id in by_id[qid]["objective_ids"]
            for oid in lo_outcomes[lo_id]
        }
        claimed = set(assessment["objective_ids"]) & outcomes
        assert claimed == assessed, assessment["id"]
        all_claimed_outcomes |= claimed
    assert all_claimed_outcomes == outcomes


def test_package_structure_sources_objectives_and_non_clinical_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Quantitative Neuroscience, Neural Engineering & Brain Aging Biophysics"
    assert MANIFEST["domain"] == "Biomedical Engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "physiology",
        "biophysics",
        "differential-equations",
        "signals-and-systems",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 16
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "physiology",
        "biophysics",
        "differential-equations",
        "signals-and-systems",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for w in range(1, 15):
        assert f"| {w} |" in syllabus_text, w

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS
        for sid in module["source_ids"]:
            assert module["id"] in REGISTRY[sid]["mapped_modules"], (module["id"], sid)
        for lesson in module["lessons"]:
            assert "*" not in lesson["worked_example"], lesson["id"]
            lesson_ids.add(lesson["id"])
            assert len(lesson["objectives"]) == 3
            assert set(lesson["objectives"]) <= all_lo_ids
            if (
                lesson["reading"].startswith("assignments/")
                and "capstone project guide:" in lesson["title"].lower()
            ):
                guides.append(lesson)
            reading = COURSE / lesson["reading"]
            assert reading.is_file(), lesson["reading"]
            text = reading.read_text(encoding="utf-8")
            assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
            assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
            assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
            assert "](" not in text, lesson["reading"]

    assert len(lesson_ids) == 17
    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-neural-biophysics-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    assert set(MANIFEST["learner_resources"]) == {
        "labs/cable-attenuation-synthetic.csv",
        "labs/spike-sorting-snr-synthetic.csv",
        "labs/glymphatic-clearance-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

    # ContentRepository runtime load check across all 17 lessons and 5 learner resources
    repo = ContentRepository(ROOT / "content")
    course_summary = repo.course(CID)
    assert course_summary.lesson_count == 17
    for lid in sorted(lesson_ids):
        loaded_lesson = repo.lesson(CID, lid)
        assert loaded_lesson.markdown
    for res_path in MANIFEST["learner_resources"]:
        assert repo.learner_resource(CID, res_path)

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
    assert len(VARIANT_CASES) == 17
    assert len(DI_CASES) == 17
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    near_100_checked = 0
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)
        elif q["type"] == "structured":
            assert len(q["response_fields"]) == 4, q["id"]
        elif q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                near_100_checked += 1
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    near_100_checked += 1
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (
                        q["id"],
                        v["id"],
                    )
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        near_100_checked += 1
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])
                        resp_100 = {
                            other["id"]: ("100 %" if other["id"] == f["id"] else str(other["answer"]))
                            for other in q["solution_spec"]["field_specs"]
                        }
                        assert not grade(q, AttemptRequest(response=resp_100)).correct, (
                            q["id"],
                            f["id"],
                        )
    assert near_100_checked >= 6

    # 80 retrieval cards (plain-text fronts with zero $ or \)
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert card["objective_ids"] and set(card["objective_ids"]) <= all_lo_ids, card["id"]
        assert "$" not in card["front"] and "\\" not in card["front"], card["id"]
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

    # Source provenance: ONLY the 7 vetted link-only qnne-* IDs and all 7 used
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

    # JSON schema validation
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

    # Non-clinical / non-diagnostic / non-implant disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-neural-biophysics-audit-guide.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (
            COURSE / "modules/16-case-analysis-artifact-discrimination-identifiability-and-scope.md"
        ).read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "non-diagnostic",
        "non-implant",
        "synthetic-original",
        "computational",
        "clinical neurology",
        "fda",
        "irb",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero 9+ decimal digits ANYWHERE, zero CRLF, zero ](
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label: str) -> None:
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

    for path in all_files:
        assert b"\r" not in path.read_bytes(), path
        text = path.read_text(encoding="utf-8")
        assert not long_dec.search(text), path
        if path.suffix in {".md", ".csv"}:
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(text), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))
    ).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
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

    assert_structured_rubric_items(BANK, STRUCTURED_QIDS)


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        symbolic_cases=[
            (
                f"{CID}-1:symbolic-parallel-conductance-vm",
                "E_K + (g_Na * (E_Na - E_K) + g_L * (E_L - E_K)) / (g_K + g_Na + g_L)",
                "(E_K + E_Na + E_L) / 3",
            ),
            (
                f"{CID}-5:symbolic-stp-effective-release",
                "1 / (1 / U + f * tau_D)",
                "U * (1 + f * tau_D)",
            ),
        ],
        graph_qids=[
            f"{CID}-2:graph-cable-voltage-decay",
            f"{CID}-10:graph-optogenetics-light-attenuation",
        ],
    )


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Passive cable attenuation CSV
    cab = {r["run_id"]: r for r in load_csv("labs/cable-attenuation-synthetic.csv")}
    assert len(cab) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cab.values())
    assert cab["C4"]["voltage_mV"] == "" and cab["C4"]["ln_voltage"] == ""
    for rid in ("C1", "C2", "C3", "C5"):
        row = cab[rid]
        dist = float(row["distance_um"])
        v_mod = 20.0 * math.exp(-dist / 500.0)
        assert float(row["voltage_mV"]) == pytest.approx(v_mod, abs=1e-2), rid
        assert float(row["ln_voltage"]) == pytest.approx(math.log(v_mod), abs=1e-3), rid
    c6_passive = 20.0 * math.exp(-float(cab["C6"]["distance_um"]) / 500.0)
    assert float(cab["C6"]["voltage_mV"]) == pytest.approx(6.400, abs=1e-3)
    assert float(cab["C6"]["voltage_mV"]) > c6_passive * 3.0

    # 2. Extracellular spike-sorting SNR CSV
    snr = {r["run_id"]: r for r in load_csv("labs/spike-sorting-snr-synthetic.csv")}
    assert len(snr) == 6
    assert all(r["data_status"] == "synthetic-original" for r in snr.values())
    assert snr["S4"]["peak_voltage_mV"] == "" and snr["S4"]["snr"] == ""
    for rid in ("S1", "S2", "S3", "S5"):
        row = snr[rid]
        r_um = float(row["distance_um"])
        assert float(row["inv_r_mm_inv"]) == pytest.approx(1000.0 / r_um, abs=1e-3), rid
        assert float(row["peak_voltage_mV"]) == pytest.approx(3.600 / r_um, abs=1e-4), rid
        assert float(row["snr"]) == pytest.approx(300.0 / r_um, abs=1e-2), rid
    s6_point = 3.600 / float(snr["S6"]["distance_um"])
    assert float(snr["S6"]["peak_voltage_mV"]) == pytest.approx(0.2400, abs=1e-4)
    assert float(snr["S6"]["peak_voltage_mV"]) < s6_point * 0.4

    # 3. Glymphatic solute clearance CSV
    gly = {r["run_id"]: r for r in load_csv("labs/glymphatic-clearance-synthetic.csv")}
    assert len(gly) == 6
    assert all(r["data_status"] == "synthetic-original" for r in gly.values())
    assert gly["G4"]["conc_nM"] == "" and gly["G4"]["ln_conc"] == ""
    for rid in ("G1", "G2", "G3", "G5"):
        row = gly[rid]
        t_h = float(row["time_h"])
        c_mod = 100.0 * math.exp(-0.250 * t_h)
        assert float(row["conc_nM"]) == pytest.approx(c_mod, abs=0.02), rid
        assert float(row["ln_conc"]) == pytest.approx(math.log(c_mod), abs=1e-3), rid
    g6_mono = 100.0 * math.exp(-0.250 * float(gly["G6"]["time_h"]))
    assert float(gly["G6"]["conc_nM"]) == pytest.approx(22.00, abs=0.05)
    assert float(gly["G6"]["conc_nM"]) > g6_mono * 4.0


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_NEURO_1", "R_NEURO_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_NEURO_1"])
    assert f1 == set()
    assert m1["vfrac"] == pytest.approx(58.47, abs=0.02)
    assert m1["taum"] == pytest.approx(20.00, abs=0.01)
    assert m1["vtot"] == pytest.approx(0.008781, abs=1e-5)
    assert m1["snr"] == pytest.approx(13.59, abs=0.02)
    assert m1["zmax"] == pytest.approx(1.198, abs=0.002)
    assert m1["dt_k"] == pytest.approx(0.700, abs=0.002)
    assert m1["css"] == pytest.approx(12.00, abs=0.02)
    assert m1["thalf"] == pytest.approx(2.310, abs=0.002)
    assert m1["csess"] == pytest.approx(33.00, abs=0.02)

    m2, f2 = eval_capstone_row(REH_MAP["R_NEURO_2"])
    assert f2 == {"recording", "aging_clearance", "economics"}
    assert m2["vtot"] == pytest.approx(0.017115, abs=1e-5)
    assert m2["snr"] == pytest.approx(3.99, abs=0.02)
    assert m2["css"] == pytest.approx(20.00, abs=0.02)
    assert m2["thalf"] == pytest.approx(3.851, abs=0.002)
    assert m2["csess"] == pytest.approx(55.50, abs=0.02)

    assert set(CAND_MAP) == {"P_NEURO_1", "P_NEURO_2", "P_NEURO_3", "P_NEURO_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_NEURO_1": {"cable", "economics"},
        "P_NEURO_2": set(),
        "P_NEURO_3": {"optogenetics", "aging_clearance"},
        "P_NEURO_4": {"recording", "optogenetics", "economics"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "58.47",
        "20.00",
        "0.008781",
        "13.59",
        "1.198",
        "0.700",
        "12.00",
        "2.310",
        "33.00",
        "3.99",
        "3.851",
        "55.50",
        "36.71",
        "62.29",
        "18.26",
        "10.59",
        "29.00",
        "55.00",
    ):
        assert token in worked, token
