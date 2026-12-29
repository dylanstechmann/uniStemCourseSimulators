"""Polymer Physics, Hydrogels & Biofabrication Additive Manufacturing 0.2.0
package validation, provenance, independent physics recalculations, CSV/file_upload,
symbolic/graph/variant/structured grading, PostgreSQL ID-length bounds, and
strictly computational/synthetic non-clinical, non-implant, non-GMP scope tests.
"""

from __future__ import annotations

import base64
import csv
import io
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
CID = "polymer-science-hydrogels-biofabrication-3d-printing"
COURSE = ROOT / "content/courses" / CID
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
    "pshb-mit-3-063",
    "pshb-mit-3-051j",
    "pshb-nist-bbd",
}

R_GAS = 8.314462618
NA_AVOGADRO = 6.02214076e23
EPS0 = 8.8541878128e-12
G_GRAV = 9.81
T_PHYS = 310.15


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_dossier_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    rho_p = float(row["rho_p_kg_m3"])
    mc = float(row["Mc_kg_mol"])
    phi2 = float(row["phi2"])
    r0 = float(row["r0_nm"])
    rs = float(row["rs_nm"])
    q_vol = 1.0 / phi2
    g_sw = (rho_p * R_GAS * T_PHYS / mc) * (phi2 ** (1.0 / 3.0))
    xi = (q_vol ** (1.0 / 3.0)) * r0
    dg_d0 = (1.0 - rs / xi) * math.exp(-1.0 / (q_vol - 1.0))

    tau_y = float(row["tau_y_Pa"])
    k_hb = float(row["K_Pa_sn"])
    n_idx = float(row["n_index"])
    q_flow = float(row["Q_mm3_s"])
    r_noz = float(row["R_nozzle_mm"])
    h_con = float(row["H_construct_mm"])
    gamma_app = 4.0 * q_flow / (math.pi * (r_noz**3))
    gamma_w = ((3.0 * n_idx + 1.0) / (4.0 * n_idx)) * gamma_app
    tau_w = tau_y + k_hb * (gamma_w**n_idx)
    sf_slump = tau_y / (1050.0 * G_GRAV * (h_con * 1e-3))

    dp = float(row["Dp_um"])
    ec = float(row["Ec_J_m2"])
    i0 = float(row["I0_W_m2"])
    texp = float(row["texp_s"])
    h_lay = float(row["h_layer_um"])
    e0 = i0 * texp
    cd = dp * math.log(e0 / ec)
    cd_ratio = cd / h_lay

    d_o2 = float(row["D_O2_um2_s"]) * 1e-12
    c0 = float(row["C0_mol_m3"])
    rmet = float(row["Rmet_mol_m3_s"])
    l_half = float(row["L_half_um"])
    s_lin = float(row["s_lin"])
    l_o2_um = math.sqrt(2.0 * d_o2 * c0 / rmet) * 1e6
    dp_amp = 1.0 / (s_lin**4)

    cap = float(row["cap_CU"])
    batches = float(row["batches_per_yr"])
    bioink = float(row["bioink_CU"])
    c_construct = cap / batches + bioink

    failed: set[str] = set()
    if g_sw < 5000.0 or dg_d0 < 0.400:
        failed.add("network_mesh")
    if tau_w > 1200.0 or sf_slump < 1.25:
        failed.add("extrusion_rheology")
    if cd_ratio < 1.20 or cd_ratio > 1.80:
        failed.add("photocuring")
    if l_half > l_o2_um or s_lin < 0.900:
        failed.add("vascular_shrinkage")
    if cap > 8000.0 or c_construct > 60.0:
        failed.add("economics")

    return {
        "Q": q_vol,
        "G_sw": g_sw,
        "xi": xi,
        "Dg_D0": dg_d0,
        "Dg_D0_pct": 100.0 * dg_d0,
        "gamma_w": gamma_w,
        "tau_w": tau_w,
        "SF_slump": sf_slump,
        "Cd": cd,
        "Cd_ratio": cd_ratio,
        "L_O2": l_o2_um,
        "dP_amp": dp_amp,
        "C_construct": c_construct,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "bimodal_mn":
        return p[0] * p[1] + p[2] * p[3]
    if family == "bimodal_mw":
        mn = p[0] * p[1] + p[2] * p[3]
        return (p[0] * (p[1] ** 2) + p[2] * (p[3] ** 2)) / mn
    if family == "harmonic_mn":
        return 1.0 / (p[0] / p[1] + p[2] / p[3])
    if family == "mhs":
        return p[0] * (p[1] ** p[2])
    if family == "mwd_sd":
        return p[0] * math.sqrt(p[1] - 1.0)
    if family == "carothers":
        r_val, p_val = p
        return (1.0 + r_val) / (1.0 + r_val - 2.0 * r_val * p_val)
    if family == "fs_gel_pct":
        r_val, f_val = p
        return 100.0 / math.sqrt(r_val * (f_val - 1.0))
    if family == "frp_rp_mm_s":
        kp, m_conc, eff, kd, i_conc, kt = p
        return kp * m_conc * math.sqrt(eff * kd * i_conc / kt) * 1000.0
    if family == "wlc_rms":
        lp, contour = p
        return math.sqrt(2.0 * lp * contour - 2.0 * (lp**2) * (1.0 - math.exp(-contour / lp)))
    if family == "c_star_g_l":
        m_val, rg_nm = p
        return (3.0 * m_val) / (4.0 * math.pi * NA_AVOGADRO * ((rg_nm * 1e-9) ** 3) * 1000.0)
    if family == "fh_phi_c_pct":
        return 100.0 / (1.0 + math.sqrt(p[0]))
    if family == "fh_chi_c":
        return 0.5 * ((1.0 + 1.0 / math.sqrt(p[0])) ** 2)
    if family == "fh_chi_s":
        n_val, phi = p
        return 0.5 * (1.0 / (n_val * phi) + 1.0 / (1.0 - phi))
    if family == "fh_df":
        n_val, phi, chi = p
        return (phi / n_val) * math.log(phi) + (1.0 - phi) * math.log(1.0 - phi) + chi * phi * (1.0 - phi)
    if family == "g_aff":
        rho, temp, mc = p
        return rho * R_GAS * temp / mc
    if family == "flory_rehner_mc":
        phi2, chi, rho_p, v1 = p
        lhs = -(math.log(1.0 - phi2) + phi2 + chi * (phi2**2))
        return (rho_p * v1) * ((phi2 ** (1.0 / 3.0)) - phi2 / 2.0) / lhs
    if family == "lustig_peppas":
        d0, rs, xi, q_vol, y_fac = p
        return d0 * (1.0 - rs / xi) * math.exp(-y_fac / (q_vol - 1.0))
    if family == "g_sw":
        rho_p, mc, temp, phi2 = p
        return (rho_p * R_GAS * temp / mc) * (phi2 ** (1.0 / 3.0))
    if family == "maxwell_gp":
        g0, w_val, tau = p
        wt = w_val * tau
        return g0 * (wt**2) / (1.0 + wt**2)
    if family == "kv_creep_pct":
        sig0, g0, t_val, tau = p
        return 100.0 * (sig0 / g0) * (1.0 - math.exp(-t_val / tau))
    if family == "fox_tg":
        w1, tg1, w2, tg2 = p
        return 1.0 / (w1 / tg1 + w2 / tg2)
    if family == "wlf_log":
        c1, c2, dt = p
        return -c1 * dt / (c2 + dt)
    if family == "thix_rec":
        g0, geq, t_val, tau = p
        return geq - (geq - g0) * math.exp(-t_val / tau)
    if family == "rm_shear_rate":
        n_val, q_flow, r_mm = p
        return ((3.0 * n_val + 1.0) / (4.0 * n_val)) * (4.0 * q_flow / (math.pi * (r_mm**3)))
    if family == "jacobs_cd":
        dp, e0, ec = p
        return dp * math.log(e0 / ec)
    if family == "jacobs_texp":
        cd, dp, ec, i0 = p
        return (ec / i0) * math.exp(cd / dp)
    if family == "taylor_vc":
        gamma, r_m, h_m = p
        return math.sqrt(gamma * r_m / (2.0 * EPS0)) * math.log(4.0 * h_m / r_m)
    if family == "cap_ec_mv_m":
        gamma, r_m = p
        return math.sqrt(4.0 * gamma / (EPS0 * r_m)) / 1e6
    if family == "exp_decay":
        g0, k_d, t_val = p
        return g0 * math.exp(-k_d * t_val)
    if family == "lo2_um":
        d_o2, c0, rmet = p
        return math.sqrt(2.0 * d_o2 * c0 / rmet) * 1e6
    raise AssertionError(f"Unknown calc family: {family}")


DOSSIER_MAP = {r["candidate_id"]: r for r in load_csv("data/biofab-dossier-candidates-synthetic.csv")}
M_R1, _ = eval_dossier_row(DOSSIER_MAP["R_BIOFAB_1"])
M_R2, _ = eval_dossier_row(DOSSIER_MAP["R_BIOFAB_2"])
M_P2, _ = eval_dossier_row(DOSSIER_MAP["P_BIOFAB_2"])
M_P4, _ = eval_dossier_row(DOSSIER_MAP["P_BIOFAB_4"])

NUM_CASES = [
    ("pshb-1:bimodal-mn", "bimodal_mn", [0.600, 20000.0, 0.400, 80000.0]),
    ("pshb-1:bimodal-mw", "bimodal_mw", [0.600, 20000.0, 0.400, 80000.0]),
    ("pshb-1:equal-mass-mn", "harmonic_mn", [0.500, 10000.0, 0.500, 50000.0]),
    ("pshb-1:mark-houwink-viscosity", "mhs", [0.0125, 10000.0, 0.750]),
    ("pshb-2:carothers-equimolar-dp", "carothers", [1.0, 0.980]),
    ("pshb-2:carothers-imbalance-dp", "carothers", [0.960, 0.980]),
    ("pshb-2:carothers-gel-point", "exact", [100.0 * 2.0 / 2.400]),
    ("pshb-2:flory-stockmayer-gel-point", "fs_gel_pct", [1.0, 4.0]),
    ("pshb-3:frp-propagation-rate", "frp_rp_mm_s", [400.0, 2.50, 0.600, 1.50e-5, 0.0100, 3.60e7]),
    ("pshb-3:kinetic-chain-length", "exact", [5.00e-5 / 1.80e-7]),
    ("pshb-3:raft-target-mn", "exact", [300.0 + 100.0 * 200.0 * 0.800]),
    ("pshb-3:mayo-chain-transfer", "exact", [1.0 / (0.001 + 0.0200 * 0.200)]),
    ("pshb-4:fjc-rms-distance", "exact", [0.800 * math.sqrt(900.0)]),
    ("pshb-4:ideal-radius-of-gyration", "exact", [24.0 / math.sqrt(6.0)]),
    ("pshb-4:wlc-rms-distance", "wlc_rms", [50.0, 200.0]),
    ("pshb-4:flory-good-solvent-radius", "exact", [0.500 * (1024.0**0.60)]),
    ("pshb-5:fh-critical-phi", "fh_phi_c_pct", [100.0]),
    ("pshb-5:fh-critical-chi", "fh_chi_c", [100.0]),
    ("pshb-5:fh-spinodal-chi", "fh_chi_s", [100.0, 0.200]),
    ("pshb-5:lcst-transition-temp", "exact", [305.0 / (1.600 - 0.600)]),
    ("pshb-6:affine-shear-modulus", "g_aff", [1000.0, 300.0, 10.0]),
    ("pshb-6:phantom-shear-modulus", "exact", [0.500 * 24000.0]),
    ("pshb-6:neohookean-uniaxial-stress", "exact", [20000.0 * (2.00 - 0.25)]),
    ("pshb-6:incompressible-youngs-modulus", "exact", [3.0 * 8500.0]),
    ("pshb-7:volumetric-swelling-ratio", "exact", [1.0 + 1.20 * 9.0]),
    ("pshb-7:flory-rehner-mc", "flory_rehner_mc", [0.100, 0.450, 1.20e6, 1.80e-5]),
    ("pshb-7:canal-peppas-mesh-size", "exact", [(27.0 ** (1.0 / 3.0)) * 4.50]),
    ("pshb-7:lustig-peppas-diffusivity", "lustig_peppas", [80.0, 3.00, 12.0, 11.0, 1.0]),
    ("pshb-8:maxwell-relaxation-time", "exact", [500.0 / 2000.0]),
    ("pshb-8:maxwell-storage-modulus", "maxwell_gp", [2000.0, 8.00, 0.250]),
    ("pshb-8:loss-tangent", "exact", [800.0 / 1600.0]),
    ("pshb-8:kelvin-voigt-creep", "kv_creep_pct", [100.0, 1000.0, 2.00, 2.00]),
    ("pshb-9:fox-copolymer-tg", "fox_tg", [0.500, 330.0, 0.500, 310.0]),
    ("pshb-9:flory-fox-mn-tg", "exact", [335.0 - 1.00e5 / 10000.0]),
    ("pshb-9:wlf-log-shift", "wlf_log", [12.0, 51.6, 17.2]),
    ("pshb-9:wlf-relaxation-speedup", "exact", [40.0 * (10.0**-3.0) * 1000.0]),
    ("pshb-10:power-law-viscosity", "exact", [24.0 * (100.0**-0.500)]),
    ("pshb-10:herschel-bulkley-stress", "exact", [65.0 + 15.0 * math.sqrt(25.0)]),
    ("pshb-10:slump-yield-stress", "exact", [1050.0 * G_GRAV * 0.0150]),
    ("pshb-10:thixotropy-recovery", "thix_rec", [120.0, 920.0, 5.00, 5.00]),
    ("pshb-11:capillary-wall-shear", "exact", [120000.0 * 0.200 / (2.0 * 12.0)]),
    ("pshb-11:rabinowitsch-wall-shear-rate", "rm_shear_rate", [0.500, 1.00, 0.200]),
    ("pshb-11:extruded-filament-diameter", "exact", [math.sqrt(4.0 * (math.pi / 2.0) / (math.pi * 8.00)) * 1000.0]),
    ("pshb-12:jacobs-cure-depth", "jacobs_cd", [120.0, 600.0, 120.0]),
    ("pshb-12:dlp-exposure-time", "jacobs_texp", [150.0, 100.0, 150.0, 200.0]),
    ("pshb-12:photoabsorber-dp-tuning", "exact", [1.0 / (1.0 / 400.0 + 0.00500 * 1.50)]),
    ("pshb-13:taylor-onset-voltage", "taylor_vc", [0.0350, 0.250e-3, 0.150]),
    ("pshb-13:fridrikh-fiber-scaling", "exact", [600.0 * ((0.500 / 4.00) ** (2.0 / 3.0))]),
    ("pshb-13:mew-direct-write-diameter", "exact", [math.sqrt(4.0 * (4.0 * math.pi * 1e-4) / (math.pi * 16.0)) * 1000.0]),
    ("pshb-13:capillary-critical-field", "cap_ec_mv_m", [0.0400, 0.200e-3]),
    ("pshb-14:hydrolytic-modulus-decay", "exp_decay", [12000.0, 0.0500, 20.0]),
    ("pshb-14:erosion-critical-thickness", "exact", [math.sqrt(1.00e-10 / 1.00e-3) * 1e6]),
    ("pshb-14:mmp-enzymatic-cleavage", "exact", [2.00 * 50.0 * 150.0 / 200.0]),
    ("pshb-15:oxygen-diffusion-limit", "lo2_um", [2.00e-9, 0.200, 0.0200]),
    ("pshb-15:cad-shrinkage-precompensation", "exact", [450.0 / (0.729 ** (1.0 / 3.0))]),
    ("pshb-15:vascular-wall-shear", "exact", [4.0 * 0.00100 * (0.500 * math.pi * 1e-9) / (math.pi * (2.00e-4**3))]),
    ("pshb-16:dossier-rbiofab1-dg-ratio", "exact", [M_R1["Dg_D0_pct"]]),
    ("pshb-16:dossier-rbiofab2-tau-w", "exact", [M_R2["tau_w"]]),
    ("pshb-16:dossier-rbiofab2-overcure-ratio", "exact", [M_R2["Cd_ratio"]]),
    ("pshb-16:dossier-pbiofab4-cost", "exact", [M_P4["C_construct"]]),
]

VARIANT_CASES = [
    ("pshb-1:bimodal-mn", "q-02", "bimodal_mn", [0.500, 20000.0, 0.500, 80000.0]),
    ("pshb-2:carothers-equimolar-dp", "q-02", "carothers", [1.0, 0.992]),
    ("pshb-3:frp-propagation-rate", "q-02", "frp_rp_mm_s", [400.0, 2.50, 0.600, 1.50e-5, 0.0400, 3.60e7]),
    ("pshb-4:fjc-rms-distance", "q-02", "exact", [0.800 * math.sqrt(2500.0)]),
    ("pshb-5:fh-critical-phi", "q-02", "fh_phi_c_pct", [400.0]),
    ("pshb-6:affine-shear-modulus", "q-02", "g_aff", [1000.0, 300.0, 20.0]),
    ("pshb-7:volumetric-swelling-ratio", "q-02", "exact", [1.0 + 1.20 * 15.0]),
    ("pshb-8:maxwell-relaxation-time", "q-02", "exact", [1200.0 / 2000.0]),
    ("pshb-9:fox-copolymer-tg", "q-02", "fox_tg", [0.750, 330.0, 0.250, 310.0]),
    ("pshb-10:power-law-viscosity", "q-02", "exact", [24.0 * (400.0**-0.500)]),
    ("pshb-11:capillary-wall-shear", "q-02", "exact", [144000.0 * 0.250 / (2.0 * 12.0)]),
    ("pshb-11:rabinowitsch-wall-shear-rate", "q-02", "rm_shear_rate", [0.250, 1.00, 0.200]),
    ("pshb-12:jacobs-cure-depth", "q-02", "jacobs_cd", [120.0, 360.0, 120.0]),
    ("pshb-13:taylor-onset-voltage", "q-02", "taylor_vc", [0.0700, 0.250e-3, 0.150]),
    ("pshb-14:hydrolytic-modulus-decay", "q-02", "exp_decay", [12000.0, 0.0500, 10.0]),
    ("pshb-15:oxygen-diffusion-limit", "q-02", "lo2_um", [2.00e-9, 0.200, 0.0800]),
    ("pshb-16:dossier-rbiofab1-dg-ratio", "q-02", "exact", [M_P2["Dg_D0_pct"]]),
    ("pshb-16:dossier-pbiofab4-cost", "q-02", "exact", [M_R1["C_construct"]]),
]

DI_CASES = [
    ("pshb-1:dispersity-variance-audit", "molar_mass_std", "mwd_sd", [40000.0, 1.640]),
    ("pshb-2:stoichiometric-ceiling-audit", "xn_ceiling", "exact", [(1.0 + 0.980) / (1.0 - 0.980)]),
    ("pshb-3:atrp-persistent-radical-audit", "active_radical_nm", "exact", [1.00e-7 * 0.0200 * 5.00 * 1e9]),
    ("pshb-4:overlap-concentration-audit", "c_star_g_l", "c_star_g_l", [100000.0, 10.0]),
    ("pshb-5:fh-free-energy-audit", "df_mix_kbt", "fh_df", [100.0, 0.500, 0.400]),
    ("pshb-6:entropic-stiffening-audit", "warm_stress_pa", "exact", [20000.0 * 319.0 / 290.0]),
    ("pshb-7:swollen-modulus-audit", "swollen_g_pa", "g_sw", [1200.0, 100.0, T_PHYS, 0.125]),
    ("pshb-8:complex-viscosity-audit", "complex_visc_pas", "exact", [math.hypot(600.0, 800.0) / 10.0]),
    ("pshb-9:water-plasticization-audit", "hydrated_tg_k", "fox_tg", [0.100, 136.0, 0.900, 360.0]),
    ("pshb-10:printability-index-audit", "pr_index", "exact", [(4.40**2) / (16.0 * 1.10)]),
    ("pshb-11:nozzle-residence-time-audit", "res_time_s", "exact", [math.pi * (0.200**2) * 10.0 / (0.200 * math.pi)]),
    ("pshb-12:overcure-bleedthrough-audit", "overcure_um", "exact", [200.0 - 50.0]),
    ("pshb-13:mew-cts-stretching-audit", "stretched_d_um", "exact", [15.0 / math.sqrt(18.0 / 12.0)]),
    ("pshb-14:calcium-gelation-front-audit", "gel_front_um", "exact", [math.sqrt(2.0 * 400.0 * 200.0)]),
    ("pshb-15:tolerance-cpk-audit", "cpk_value", "exact", [min((530.0 - 506.0) / 18.0, (506.0 - 470.0) / 18.0)]),
    ("pshb-16:jacobs-identifiability-snr-audit", "discrim_snr", "exact", [100.0 * math.log(2.0) / 3.00]),
]

STRUCTURED_QIDS = [
    "pshb-7:structured-swelling-mesh-audit",
    "pshb-11:structured-extrusion-viability-audit",
    "pshb-12:structured-dlp-working-curve-audit",
    "pshb-14:structured-crosslinking-degradation-audit",
    "pshb-16:structured-dossier-scope-audit",
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 16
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


def test_package_structure_ids_sources_objectives_and_nonclinical_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Polymer Physics, Hydrogels & Biofabrication Additive Manufacturing"
    assert MANIFEST["domain"] == "Bioengineering"
    assert MANIFEST["level"] == "Year 4 / Graduate"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "biomaterials",
        "organic-chemistry",
        "physical-chemistry",
        "fluid-mechanics",
        "materials-engineering-fabrication",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 16
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 16
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 48
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    # Strict PostgreSQL VARCHAR(100) safety: every identifier <= 85 chars
    all_ids = [
        MANIFEST["id"],
        *[m["id"] for m in MANIFEST["modules"]],
        *[lesson["id"] for m in MANIFEST["modules"] for lesson in m["lessons"]],
        *[o["id"] for o in MANIFEST["outcomes"]],
        *[o["id"] for o in MANIFEST["lesson_objectives"]],
        *[a["id"] for a in MANIFEST["assessments"]],
        *BANK.keys(),
        *[c["id"] for c in CARDS],
        *[c["id"] for c in CASES],
    ]
    assert all(len(ident) <= 85 for ident in all_ids), [i for i in all_ids if len(i) > 85]

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in MANIFEST["prerequisites"]["course_ids"]:
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for wk in range(1, 15):
        assert f"| {wk} |" in syllabus_text, wk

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
                and "project guide" in lesson["title"].lower()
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

    assert lesson_ids == {f"pshb-{i}" for i in range(1, 17)}
    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/biofabrication-dossier-project-guide.md"
    week14 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 14)
    assert guides[0]["id"] in week14["lesson_ids"]

    assert set(MANIFEST["learner_resources"]) == {
        "data/bioink-rheology-extrusion-synthetic.csv",
        "data/photocuring-swelling-audit-synthetic.csv",
        "data/biofab-dossier-candidates-synthetic.csv",
    }

    # ContentRepository runtime load check across all 16 lessons and 3 learner resources
    repo = ContentRepository(ROOT / "content")
    course_summary = repo.course(CID)
    assert course_summary.lesson_count == 16
    for lid in sorted(lesson_ids):
        assert repo.lesson(CID, lid).markdown
    for res_path in MANIFEST["learner_resources"]:
        assert repo.learner_resource(CID, res_path)

    assert len(BANK) == 120
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
        "file_upload": sum(q["type"] == "file_upload" for q in BANK.values()),
    } == {
        "numeric": 60,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 16,
        "data_interpretation": 16,
        "structured": 5,
        "file_upload": 2,
    }
    assert len(NUM_CASES) == 60
    assert len(VARIANT_CASES) == 18
    assert len(DI_CASES) == 16

    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 18
    assert len({qid for qid, _ in variants}) == 18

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
        elif q["type"] == "file_upload":
            for chk in q["solution_spec"]["validation_spec"]["checks"]:
                parse_unit(chk["unit"])

    # 80 retrieval cards (5 per lesson, plain-text fronts with zero $ or \)
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert card["objective_ids"] and set(card["objective_ids"]) <= all_lo_ids, card["id"]
        assert "$" not in card["front"] and "\\" not in card["front"], card["id"]
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    # 6 zero-point Case Studio prompts (5 project milestones + 1 identifiability case)
    assert len(CASES) == 6
    milestones = [c for c in CASES if ":project-m" in c["id"]]
    assert len(milestones) == 5
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert all(crit["points"] == 0 for crit in case["rubric"])

    # Source provenance: ONLY the 3 pre-registered link-only pshb-* IDs and all 3 used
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

    # Non-clinical / non-implant / non-GMP disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/biofabrication-dossier-project-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "non-implant",
        "non-gmp",
        "synthetic-original",
        "iso 10993",
        "fda",
        "irb",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero 9+ decimal digits, zero CRLF, zero ]( in Markdown/CSV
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

    for path in sorted(p for p in COURSE.rglob("*") if p.is_file()):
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
                "pshb-2:symbolic-carothers-dp",
                "1 / (1 - 2 * r * p / (1 + r))",
                "1 / (1 - r * p)",
            ),
            (
                "pshb-8:symbolic-maxwell-storage-modulus",
                "G_0 / (1 + 1 / (w**2 * tau**2))",
                "(G_0 * w * tau) / (1 + w**2 * tau**2)",
            ),
        ],
        graph_qids=[
            "pshb-4:graph-flory-radius-scaling",
            "pshb-12:graph-jacobs-working-curve",
        ],
    )


def _encode_csv(rows: list[list[object]]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerows(rows)
    return base64.b64encode(buf.getvalue().encode("utf-8")).decode("ascii")


def test_file_upload_items_recompute_from_data_csvs_and_grade():
    # 1. Extrusion rheology CSV + upload item
    ext_rows = load_csv("data/bioink-rheology-extrusion-synthetic.csv")
    assert len(ext_rows) == 11
    assert all(r["data_status"] == "synthetic-original" for r in ext_rows)
    e10 = next(r for r in ext_rows if r["trial_id"] == "E10")
    assert e10["regime_flag"] == "missing-sensor" and e10["tau_w_Pa"] == "" and e10["viability_pct"] == ""
    e11 = next(r for r in ext_rows if r["trial_id"] == "E11")
    assert e11["regime_flag"] == "wall-slip-breakdown"

    clean_ext: dict[str, list[tuple[float, float]]] = {}
    for r in ext_rows:
        if r["regime_flag"] == "clean":
            tau_check = (float(r["delta_p_kPa"]) * 1000.0 * float(r["nozzle_radius_mm"])) / (
                2.0 * float(r["nozzle_length_mm"])
            )
            assert float(r["tau_w_Pa"]) == pytest.approx(tau_check, abs=1e-3), r["trial_id"]
            clean_ext.setdefault(r["formulation"], []).append(
                (float(r["tau_w_Pa"]), float(r["viability_pct"]))
            )

    ext_table: list[list[object]] = [["formulation", "replicates", "mean_tau_w_pa", "mean_viability_pct"]]
    for form in ("alginate_2pct", "gelma_7pct", "pluronic_20pct"):
        vals = clean_ext[form]
        ext_table.append([
            form,
            len(vals),
            round(sum(v[0] for v in vals) / len(vals), 4),
            round(sum(v[1] for v in vals) / len(vals), 4),
        ])

    ext_item = BANK["pshb-11:upload-extrusion-rheology-summary"]
    res_ok = grade(ext_item, AttemptRequest(response={"content_base64": _encode_csv(ext_table)}))
    assert res_ok.correct is True and res_ok.score == pytest.approx(9.0)
    assert res_ok.feedback.diagnosis == "csv_results_complete"

    ext_partial = [row[:] for row in ext_table]
    ext_partial[1][2] = 9999.0
    res_part = grade(ext_item, AttemptRequest(response={"content_base64": _encode_csv(ext_partial)}))
    assert res_part.correct is False and res_part.score == pytest.approx(8.0)
    assert res_part.feedback.diagnosis == "csv_results_partial"

    bad_hdr = _encode_csv([["wrong", "headers"]])
    res_bad = grade(ext_item, AttemptRequest(response={"content_base64": bad_hdr}))
    assert res_bad.correct is False and res_bad.score == 0.0
    assert res_bad.feedback.diagnosis == "malformed_upload"

    # 2. Photocuring + shrinkage CSV + upload item
    dlp_rows = load_csv("data/photocuring-swelling-audit-synthetic.csv")
    assert len(dlp_rows) == 11
    assert all(r["data_status"] == "synthetic-original" for r in dlp_rows)
    d10 = next(r for r in dlp_rows if r["trial_id"] == "D10")
    assert d10["regime_flag"] == "missing-caliper" and d10["cure_depth_um"] == "" and d10["shrinkage_pct"] == ""
    d11 = next(r for r in dlp_rows if r["trial_id"] == "D11")
    assert d11["regime_flag"] == "oxygen-inhibition"

    clean_dlp: dict[str, list[tuple[float, float]]] = {}
    for r in dlp_rows:
        if r["regime_flag"] == "clean":
            clean_dlp.setdefault(r["resin_batch"], []).append(
                (float(r["cure_depth_um"]), float(r["shrinkage_pct"]))
            )

    dlp_table: list[list[object]] = [["resin_batch", "replicates", "mean_cd_um", "mean_shrinkage_pct"]]
    for batch in ("pegda_10pct", "gelma_10pct", "gelma_tartrazine"):
        vals = clean_dlp[batch]
        dlp_table.append([
            batch,
            len(vals),
            round(sum(v[0] for v in vals) / len(vals), 4),
            round(sum(v[1] for v in vals) / len(vals), 4),
        ])

    dlp_item = BANK["pshb-15:upload-photocure-shrinkage-summary"]
    res_dlp_ok = grade(dlp_item, AttemptRequest(response={"content_base64": _encode_csv(dlp_table)}))
    assert res_dlp_ok.correct is True and res_dlp_ok.score == pytest.approx(9.0)
    assert res_dlp_ok.feedback.diagnosis == "csv_results_complete"

    dlp_partial = [row[:] for row in dlp_table]
    dlp_partial[2][3] = 25.0
    res_dlp_part = grade(dlp_item, AttemptRequest(response={"content_base64": _encode_csv(dlp_partial)}))
    assert res_dlp_part.correct is False and res_dlp_part.score == pytest.approx(8.0)
    assert res_dlp_part.feedback.diagnosis == "csv_results_partial"


def test_integrative_dossier_csv_and_worked_example_reconcile():
    assert set(DOSSIER_MAP) == {
        "R_BIOFAB_1",
        "R_BIOFAB_2",
        "P_BIOFAB_1",
        "P_BIOFAB_2",
        "P_BIOFAB_3",
        "P_BIOFAB_4",
    }
    assert all(r["data_status"] == "synthetic-original" for r in DOSSIER_MAP.values())

    expected_fails = {
        "R_BIOFAB_1": set(),
        "R_BIOFAB_2": {"extrusion_rheology", "photocuring", "economics"},
        "P_BIOFAB_1": {"network_mesh", "vascular_shrinkage"},
        "P_BIOFAB_2": set(),
        "P_BIOFAB_3": {"extrusion_rheology", "photocuring"},
        "P_BIOFAB_4": {"vascular_shrinkage", "economics"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_dossier_row(DOSSIER_MAP[cid])
        assert failed == exp, (cid, failed, metrics)

    assert M_R1["G_sw"] == pytest.approx(35457.5, abs=0.5)
    assert M_R1["Dg_D0_pct"] == pytest.approx(65.02, abs=0.02)
    assert M_R1["tau_w"] == pytest.approx(331.4, abs=0.2)
    assert M_R1["Cd_ratio"] == pytest.approx(1.525, abs=0.002)
    assert M_R1["C_construct"] == pytest.approx(48.00, abs=0.01)
    assert M_R2["tau_w"] == pytest.approx(1436.8, abs=0.2)
    assert M_R2["Cd_ratio"] == pytest.approx(4.316, abs=0.002)
    assert M_P4["C_construct"] == pytest.approx(75.00, abs=0.01)

    worked = (COURSE / "assignments/biofabrication-dossier-worked-example.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "35{,}458",
        "65.02",
        "331.4",
        "1.525",
        "48.00",
        "1{,}436.8",
        "4.316",
        "82.00",
        "34.92",
        "66.29",
        "0.769",
        "0.723",
        "141.4",
        "75.00",
    ):
        assert token in worked, token
