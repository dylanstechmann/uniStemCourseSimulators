"""Cryobiology, Biopreservation, Vitrification & Low-Temperature Biophysics 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and strictly computational/synthetic non-clinical scope tests.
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
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/cryobiology-biopreservation-low-temperature-biophysics"
CID = "cryobiology-biopreservation-low-temperature-biophysics"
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
    "cblb-mit-2-51",
    "cblb-mit-2-51-syl",
    "cblb-mit-20-320",
    "cblb-mit-5-60",
    "cblb-nist-fluids",
    "cblb-ncbi-membrane",
    "cblb-openstax-thermo",
}

R_GAS = 8.314462618
KB = 1.380649e-23
TM = 273.15
KF = 1.86
LF = 333500.0
RHO_I = 917.0
KI = 2.22
DH_F = 6008.0
DH_SUB = 51130.0
L_SUB = 2838000.0
P_TP = 611.657
T_TP = 273.16
V_LH_LN2 = 160953.6


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    vb = float(row["osm_Vb"])
    c0 = float(row["osm_C0_M"])
    ce = float(row["osm_Ce_step_M"])
    vmin = float(row["osm_Vmin_frac"])
    ps = float(row["osm_Ps_um_min"])
    rad = float(row["osm_r_um"])
    tmax = float(row["osm_tmax_load_min"])
    veq = vb + (1.0 - vb) * (c0 / ce)
    tau_s = (1.0 - vb) * rad / (3.0 * ps)

    k_ref = float(row["tox_k_ref_M2_min_inv"])
    ea_j = float(row["tox_Ea_kJ_mol"]) * 1000.0
    t_ref = float(row["tox_T_ref_K"])
    t_load = float(row["tox_T_load_K"])
    conc = float(row["tox_C_M"])
    t_exp = float(row["tox_t_exp_min"])
    k_t = k_ref * math.exp(-(ea_j / R_GAS) * (1.0 / t_load - 1.0 / t_ref))
    j_tox = k_t * (conc**2) * t_exp
    s_tox = 100.0 * math.exp(-j_tox)

    w1 = float(row["vit_w1"])
    tg1 = float(row["vit_Tg1_K"])
    tg2 = float(row["vit_Tg2_K"])
    kg = float(row["vit_kg"])
    ccr = float(row["vit_CCR_K_min"])
    b_cool = float(row["vit_B_cool_K_min"])
    tg = (w1 * tg1 + kg * (1.0 - w1) * tg2) / (w1 + kg * (1.0 - w1))
    m_cool = b_cool / ccr

    c_np = float(row["nw_cNP_kg_m3"])
    sar = float(row["nw_SAR_W_kg"])
    rho = float(row["nw_rho_kg_m3"])
    cp = float(row["nw_cp_J_kgK"])
    cwr = float(row["nw_CWR_K_min"])
    bw = 60.0 * (c_np * sar) / (rho * cp)

    e_mod = float(row["fr_E_MPa"])
    alpha_t = float(row["fr_alphaT_ppm_K_inv"]) * 1e-6
    nu = float(row["fr_nu"])
    dt_k = float(row["fr_dT_K"])
    sig_lim = float(row["fr_sigma_lim_MPa"])
    sig = e_mod * alpha_t * dt_k / (1.0 - nu)

    cap_bom = float(row["cap_BOM_CU"])
    c_var = float(row["var_CU_per_batch"])
    n_bat = float(row["annual_batches"])
    bench = float(row["core_benchmark_CU"])
    c_batch = cap_bom / n_bat + c_var

    failed: set[str] = set()
    if veq < vmin or tau_s > tmax:
        failed.add("osmotic")
    if s_tox < 90.0:
        failed.add("toxicity")
    if tg < 145.0 or m_cool < 1.25:
        failed.add("vitrification")
    if bw < cwr or sig > sig_lim:
        failed.add("warming_fracture")
    if cap_bom > 18000.0 or c_batch > bench:
        failed.add("economics")

    return {
        "veq": veq,
        "tau_s": tau_s,
        "j_tox": j_tox,
        "s_tox": s_tox,
        "tg": tg,
        "m_cool": m_cool,
        "bw": bw,
        "sig": sig,
        "c_batch": c_batch,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "dtf":
        return KF * p[0]
    if family == "unfrozen_pct":
        m0, dt = p
        return 100.0 * KF * m0 / dt
    if family == "dmu":
        return DH_F * (1.0 - p[0] / TM)
    if family == "aw_pct":
        return 100.0 * math.exp(-(DH_F / R_GAS) * (1.0 / p[0] - 1.0 / TM))
    if family == "meq":
        return p[0] / KF
    if family == "bvh_pct":
        vb, c0, ce = p
        return 100.0 * (vb + (1.0 - vb) * (c0 / ce))
    if family == "bvh_inv":
        vb, c0, vlim = p
        return c0 * (1.0 - vb) / (vlim - vb)
    if family == "pi_mpa":
        c_m, temp = p
        return c_m * R_GAS * temp / 1000.0
    if family == "kk_jv":
        lp, sig, c_m, temp = p
        return lp * sig * (c_m * R_GAS * temp / 1000.0)
    if family == "tau_s":
        vb, r_um, ps = p
        return (1.0 - vb) * r_um / (3.0 * ps)
    if family == "arrhenius":
        k_ref, ea_kj, t_ref, temp = p
        return k_ref * math.exp(-(ea_kj * 1000.0 / R_GAS) * (1.0 / temp - 1.0 / t_ref))
    if family == "arrhenius_ratio":
        ea_kj, t_cold, t_warm = p
        return math.exp((ea_kj * 1000.0 / R_GAS) * (1.0 / t_cold - 1.0 / t_warm))
    if family == "uptake_m":
        ce, t_min, tau = p
        return ce * (1.0 - math.exp(-t_min / tau))
    if family == "biot":
        h_c, lc_mm, k_th = p
        return h_c * (lc_mm * 1e-3) / k_th
    if family == "stefan_mm":
        dt, t_s = p
        return math.sqrt(2.0 * KI * dt * t_s / (RHO_I * LF)) * 1000.0
    if family == "ste":
        cp, dt = p
        return cp * dt / LF
    if family == "tau_th":
        rho, cp, lc_mm, h_c = p
        return rho * cp * (lc_mm * 1e-3) / h_c
    if family == "cnt_rstar_nm":
        gamma, dt = p
        return 2.0 * gamma * TM / (RHO_I * LF * dt) * 1e9
    if family == "cnt_barrier_kbt":
        gamma, dt, temp = p
        dgv = RHO_I * LF * dt / TM
        dg_hom = 16.0 * math.pi * (gamma**3) / (3.0 * (dgv**2))
        return dg_hom / (KB * temp)
    if family == "cnt_f_theta_pct":
        ct = math.cos(math.radians(p[0]))
        return 100.0 * 0.25 * (2.0 + ct) * ((1.0 - ct) ** 2)
    if family == "exp_surv_pct":
        return 100.0 * math.exp(-p[0])
    if family == "exp_prob_pct":
        return 100.0 * (1.0 - math.exp(-p[0]))
    if family == "mazur_bopt":
        return math.sqrt(p[0] / p[1])
    if family == "mazur_smax_pct":
        return 100.0 * math.exp(-2.0 * math.sqrt(p[0] * p[1]))
    if family == "mazur_s_pct":
        a_p, b_p, rate = p
        return 100.0 * math.exp(-a_p / rate - b_p * rate)
    if family == "jtox":
        k_t, conc, t_min = p
        return k_t * (conc**2) * t_min
    if family == "tmax_tox":
        s_min, k_t, conc = p
        return -math.log(s_min) / (k_t * (conc**2))
    if family == "gordon_taylor":
        w1, tg1, tg2, kg = p
        return (w1 * tg1 + kg * (1.0 - w1) * tg2) / (w1 + kg * (1.0 - w1))
    if family == "vft_eta":
        eta0, d_vft, t0, temp = p
        return eta0 * math.exp(d_vft * t0 / (temp - t0))
    if family == "ccr_cpa":
        ccr_ref, beta, c_m, c_ref = p
        return ccr_ref * math.exp(-beta * (c_m - c_ref))
    if family == "nanowarm_bw":
        c_np, sar, rho, cp = p
        return 60.0 * (c_np * sar) / (rho * cp)
    if family == "biaxial_sig":
        e_mod, alpha_t, dt, nu = p
        return e_mod * alpha_t * dt / (1.0 - nu)
    if family == "parabolic_dt":
        b_s, a_mm, alpha_th = p
        return b_s * ((a_mm * 1e-3) ** 2) / (2.0 * alpha_th)
    if family == "lefm_ac_mm":
        kic, y_fac, sig = p
        return (1.0 / math.pi) * ((kic / (y_fac * sig)) ** 2) * 1000.0
    if family == "bmax_k_min":
        nu, alpha_th, sig_lim, e_mod, alpha_t, a_mm = p
        b_s = 3.0 * (1.0 - nu) * alpha_th * sig_lim / (e_mod * alpha_t * ((a_mm * 1e-3) ** 2))
        return 60.0 * b_s
    if family == "pice_pa":
        return P_TP * math.exp(-(DH_SUB / R_GAS) * (1.0 / p[0] - 1.0 / T_TP))
    if family == "lyo_msub_mg_s":
        ap, pice, pc, rp = p
        return ap * (pice - pc) / rp * 1e6
    if family == "lyo_dt_shelf":
        msub_kg_s, kv, av = p
        return msub_kg_s * L_SUB / (kv * av)
    if family == "sec_dry_pct":
        w0, weq, kd, t_h = p
        return weq + (w0 - weq) * math.exp(-kd * t_h)
    if family == "q10_pct":
        q10, dt_k = p
        return 100.0 * (q10 ** (dt_k / 10.0))
    if family == "ln2_boil_ml_h":
        return p[0] * 3600.0 * 1000.0 / V_LH_LN2
    if family == "carnot_cop":
        tc, th = p
        return tc / (th - tc)
    if family == "stirling_w":
        qc, eta2, tc, th = p
        return qc / (eta2 * (tc / (th - tc)))
    if family == "case_m2":
        return (0.0320 / (4.0**3)) * (p[0] ** 3)
    if family == "case_snr":
        c_m, sig_r = p
        r1 = 0.00200 * (c_m**2)
        r2 = calc("case_m2", [c_m])
        return abs(r1 - r2) / sig_r
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_CRYO_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_CRYO_2"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_CRYO_2"])

NUM_CASES = [
    (f"{CID}-1:freezing-point-depression", "dtf", [1.50]),
    (f"{CID}-1:unfrozen-water-fraction", "unfrozen_pct", [0.300, 10.0]),
    (f"{CID}-1:crystallization-driving-force", "dmu", [253.15]),
    (f"{CID}-1:equilibrium-water-activity", "aw_pct", [268.15]),
    (f"{CID}-2:bvh-hypertonic-volume", "bvh_pct", [0.250, 0.300, 0.900]),
    (f"{CID}-2:osmotic-max-hypertonic", "bvh_inv", [0.250, 0.300, 0.450]),
    (f"{CID}-2:osmotic-min-hypotonic", "bvh_inv", [0.250, 0.300, 1.500]),
    (f"{CID}-2:vant-hoff-osmotic-pressure", "pi_mpa", [1.20, 293.15]),
    (f"{CID}-3:kk-initial-water-flux", "kk_jv", [0.400, 0.800, 1.50, 293.15]),
    (f"{CID}-3:cpa-equilibration-tau", "tau_s", [0.250, 12.0, 1.50]),
    (f"{CID}-3:arrhenius-lp-cooling", "arrhenius", [0.500, 50.0, 295.15, 273.15]),
    (f"{CID}-3:kk-diffusive-cpa-flux", "exact", [2.0e-7 * 1500.0 * 1000.0]),
    (f"{CID}-4:cryo-slab-biot-number", "biot", [45.0, 4.00, 0.600]),
    (f"{CID}-4:stefan-front-depth", "stefan_mm", [30.0, 60.0]),
    (f"{CID}-4:stefan-number-ice", "ste", [2050.0, 40.0]),
    (f"{CID}-4:lumped-straw-time-constant", "tau_th", [1050.0, 3600.0, 0.500, 90.0]),
    (f"{CID}-5:cnt-critical-radius", "cnt_rstar_nm", [0.0280, 20.0]),
    (f"{CID}-5:cnt-homogeneous-barrier", "cnt_barrier_kbt", [0.0280, 40.0, 233.15]),
    (f"{CID}-5:cnt-heterogeneous-wetting", "cnt_f_theta_pct", [60.0]),
    (f"{CID}-5:cnt-microdroplet-survival", "exp_surv_pct", [0.050]),
    (f"{CID}-6:mazur-optimal-cooling-rate", "mazur_bopt", [0.080, 0.020]),
    (f"{CID}-6:mazur-peak-survival", "mazur_smax_pct", [0.080, 0.020]),
    (f"{CID}-6:mazur-fast-cooling-penalty", "mazur_s_pct", [0.080, 0.020, 20.0]),
    (f"{CID}-6:mazur-cell-radius-scaling", "exact", [50.0 / 5.00]),
    (f"{CID}-7:cpa-toxicity-integral", "jtox", [0.00200, 4.00, 5.00]),
    (f"{CID}-7:cpa-toxicity-survival", "exp_surv_pct", [0.1600]),
    (f"{CID}-7:arrhenius-toxicity-suppression", "arrhenius_ratio", [75.0, 273.15, 295.15]),
    (f"{CID}-7:cpa-max-hold-time", "tmax_tox", [0.900, 0.00150, 5.00]),
    (f"{CID}-8:gordon-taylor-tg", "gordon_taylor", [0.500, 165.0, 136.0, 2.00]),
    (f"{CID}-8:ttt-critical-cooling-rate", "exact", [(250.0 - 210.0) / 1.60]),
    (f"{CID}-8:vft-fragile-viscosity", "vft_eta", [0.00100, 8.00, 120.0, 200.0]),
    (f"{CID}-8:cpa-ccr-exponential-suppression", "ccr_cpa", [80.0, 1.10, 6.50, 5.00]),
    (f"{CID}-9:nanowarming-rate-bw", "nanowarm_bw", [10.0, 400000.0, 1080.0, 2500.0]),
    (f"{CID}-9:nanowarming-power-density", "exact", [1080.0 * 2500.0 * 2.00 / 1000.0]),
    (f"{CID}-9:devitrification-transit-time", "exact", [60.0 * 90.0 / 180.0]),
    (f"{CID}-9:convective-warming-collapse", "exact", [(16.0 / 2.00) ** 2]),
    (f"{CID}-10:biaxial-thermal-stress", "biaxial_sig", [3000.0, 1.0e-4, 15.0, 0.250]),
    (f"{CID}-10:parabolic-slab-gradient", "parabolic_dt", [0.400, 5.00, 5.0e-7]),
    (f"{CID}-10:lefm-critical-crack-depth", "lefm_ac_mm", [0.120, 1.12, 3.20]),
    (f"{CID}-10:max-crack-free-cooling-rate", "bmax_k_min", [0.250, 5.0e-7, 3.20, 3000.0, 1.0e-4, 4.00]),
    (f"{CID}-11:clausius-clapeyron-pice", "pice_pa", [243.15]),
    (f"{CID}-11:primary-drying-sublimation-rate", "lyo_msub_mg_s", [4.0e-4, 38.0, 13.0, 2.0e5]),
    (f"{CID}-11:primary-drying-duration", "exact", [1800.0 / (0.0500 * 3600.0)]),
    (f"{CID}-11:lyo-shelf-elevation", "lyo_dt_shelf", [5.0e-8, 20.0, 5.0e-4]),
    (f"{CID}-12:hypothermic-q10-rate", "q10_pct", [2.50, -33.0]),
    (f"{CID}-12:ln2-dewar-boiloff-rate", "ln2_boil_ml_h", [2.50]),
    (f"{CID}-12:ln2-dewar-hold-time", "exact", [30.0 / 0.0500]),
    (f"{CID}-12:mli-radiation-shield-factor", "exact", [20.0]),
    (f"{CID}-13:lab-bvh-o4-pred", "bvh_pct", [0.250, 0.300, 0.750]),
    (f"{CID}-13:lab-arrhenius-a4-pred", "arrhenius", [0.00200, 72.0, 277.15, 288.15]),
    (f"{CID}-14:carnot-cryocooler-cop", "carnot_cop", [120.0, 300.0]),
    (f"{CID}-14:stirling-electrical-power", "stirling_w", [12.0, 0.250, 120.0, 300.0]),
    (f"{CID}-15:capstone-rcryo1-stox", "exact", [M_R1["s_tox"]]),
    (f"{CID}-15:capstone-rcryo2-nanowarming", "exact", [M_R2["bw"]]),
    (f"{CID}-16:synthesis-warm-load-stox", "exp_surv_pct", [calc("arrhenius", [0.00150, 72.0, 277.15, 289.15]) * 16.0 * 2.50]),
    (f"{CID}-16:synthesis-slab-thickness-stress", "exact", [2.40 * (1.50**2)]),
    (f"{CID}-17:case-m2-high-conc", "case_m2", [6.00]),
    (f"{CID}-17:case-m2-near-crossover", "case_m2", [4.20]),
]

VARIANT_CASES = [
    (f"{CID}-1:freezing-point-depression", "q-02", "dtf", [2.50]),
    (f"{CID}-2:bvh-hypertonic-volume", "q-02", "bvh_pct", [0.250, 0.300, 1.500]),
    (f"{CID}-3:kk-initial-water-flux", "q-02", "kk_jv", [0.400, 0.800, 3.00, 293.15]),
    (f"{CID}-4:cryo-slab-biot-number", "q-02", "biot", [300.0, 4.00, 0.600]),
    (f"{CID}-5:cnt-critical-radius", "q-02", "cnt_rstar_nm", [0.0280, 40.0]),
    (f"{CID}-6:mazur-optimal-cooling-rate", "q-02", "mazur_bopt", [0.045, 0.080]),
    (f"{CID}-7:cpa-toxicity-integral", "q-02", "jtox", [0.00200, 6.00, 5.00]),
    (f"{CID}-8:gordon-taylor-tg", "q-02", "gordon_taylor", [0.650, 165.0, 136.0, 2.00]),
    (f"{CID}-9:nanowarming-rate-bw", "q-02", "nanowarm_bw", [15.0, 400000.0, 1080.0, 2500.0]),
    (f"{CID}-10:biaxial-thermal-stress", "q-02", "biaxial_sig", [3000.0, 1.0e-4, 25.0, 0.250]),
    (f"{CID}-11:clausius-clapeyron-pice", "q-02", "pice_pa", [253.15]),
    (f"{CID}-12:hypothermic-q10-rate", "q-02", "q10_pct", [2.00, -33.0]),
    (f"{CID}-13:lab-bvh-o4-pred", "q-02", "bvh_pct", [0.250, 0.300, 1.500]),
    (f"{CID}-14:carnot-cryocooler-cop", "q-02", "carnot_cop", [80.0, 300.0]),
    (f"{CID}-15:capstone-rcryo1-stox", "q-02", "exact", [M_P2["s_tox"]]),
    (f"{CID}-16:synthesis-warm-load-stox", "q-02", "exp_surv_pct", [calc("arrhenius", [0.00150, 72.0, 277.15, 273.15]) * 16.0 * 2.50]),
    (f"{CID}-17:case-m2-high-conc", "q-02", "case_m2", [5.50]),
]

DI_CASES = [
    (f"{CID}-1:freeze-concentration-audit", "equilibrium_osmolality_mol_kg", "meq", [15.0]),
    (f"{CID}-2:bvh-vb-extraction-audit", "vb_percent", "exact", [25.0]),
    (f"{CID}-3:shrink-swell-washout-audit", "intracellular_cpa_m", "uptake_m", [1.50, 3.00, 1.50]),
    (f"{CID}-4:cryovial-scaleup-conduction-audit", "conduction_time_ratio", "exact", [100.0]),
    (f"{CID}-5:microdroplet-seeding-audit", "picoliter_unfrozen_pct", "exp_surv_pct", [0.040]),
    (f"{CID}-6:iif-probability-cpa-audit", "iif_probability_pct", "exp_prob_pct", [0.350]),
    (f"{CID}-7:differential-ea-loading-audit", "net_toxicity_drop_fold", "arrhenius_ratio", [25.0, 273.15, 295.15]),
    (f"{CID}-8:ttt-amorphous-fraction-audit", "amorphous_vitrified_pct", "exp_surv_pct", [0.040]),
    (f"{CID}-9:cwr-ccr-asymmetry-audit", "cwr_to_ccr_ratio", "exact", [180.0 / 12.0]),
    (f"{CID}-10:vial-wall-mismatch-audit", "mismatch_stress_mpa", "exact", [3000.0 * (1.05e-4 - 5.0e-6) * 50.0]),
    (f"{CID}-11:secondary-drying-collapse-audit", "residual_moisture_pct", "sec_dry_pct", [8.00, 0.50, 0.500, 4.00]),
    (f"{CID}-12:ion-pump-leak-decoupling-audit", "leak_to_pump_ratio_fold", "exact", [(2.50 / 1.40) ** 3.0]),
    (f"{CID}-13:lab-dewar-d4-d6-audit", "d4_boiloff_ml_h", "ln2_boil_ml_h", [4.50]),
    (f"{CID}-14:cryostorage-breakeven-audit", "breakeven_years", "exact", [(8400.0 - 3600.0) / (1800.0 - 600.0)]),
    (f"{CID}-15:capstone-pcryo2-warming-audit", "pcryo2_bw_k_min", "exact", [M_P2["bw"]]),
    (f"{CID}-16:synthesis-cnp-cut-audit", "perturbed_bw_k_min", "nanowarm_bw", [7.80, 400000.0, 1080.0, 2500.0]),
    (f"{CID}-17:case-probe-discrimination-snr", "snr_high_conc", "case_snr", [6.00, 0.0010]),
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
    assert MANIFEST["title"] == "Cryobiology, Biopreservation, Vitrification & Low-Temperature Biophysics"
    assert MANIFEST["domain"] == "Biomedical Engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "biophysics",
        "thermodynamics",
        "heat-mass-transfer",
        "cell-culture-practice",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "biophysics",
        "thermodynamics",
        "heat-mass-transfer",
        "cell-culture-practice",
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
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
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
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS
        for sid in module["source_ids"]:
            assert module["id"] in REGISTRY[sid]["mapped_modules"], (module["id"], sid)

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-biopreservation-protocol-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    assert set(MANIFEST["learner_resources"]) == {
        "labs/boyle-vant-hoff-osmotic-synthetic.csv",
        "labs/cpa-toxicity-arrhenius-synthetic.csv",
        "labs/cryogenic-dewar-boiloff-cooling-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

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

    # Source provenance: ONLY the 7 vetted link-only cblb-* IDs and all 7 used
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

    # Non-clinical/non-transplant disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-biopreservation-protocol-audit-guide.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (COURSE / "modules/16-case-analysis-parameter-identifiability-drift-and-scope.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "synthetic-original",
        "computational",
        "clinical preservation",
        "human organ transplant",
        "fda",
        "tissue-bank",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, zero CRLF, zero ](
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
        if path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert not long_dec.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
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
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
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
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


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
            bad = {
                f["id"]: str(
                    (f["answer"] + 1)
                    % len(next(rf["options"] for rf in item["response_fields"] if rf["id"] == f["id"]))
                )
                for f in item["solution_spec"]["field_specs"]
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid
            first_id = item["solution_spec"]["field_specs"][0]["id"]
            partial = {**good, first_id: bad[first_id]}
            res_partial = grade(item, AttemptRequest(response=partial))
            assert not res_partial.correct and 0 < res_partial.score < item["points"], qid


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        symbolic_cases=[
            (
                f"{CID}-2:symbolic-boyle-vant-hoff",
                "(V_b * C_e + C_0 - V_b * C_0) / C_e",
                "V_b + (1 - V_b) * C_e / C_0",
            ),
            (
                f"{CID}-8:symbolic-gordon-taylor",
                "(w_1 * T_g1 + k_g * T_g2 - k_g * w_1 * T_g2) / (k_g + w_1 - k_g * w_1)",
                "w_1 * T_g1 + (1 - w_1) * T_g2",
            ),
        ],
        graph_qids=[
            f"{CID}-4:graph-stefan-front-progression",
            f"{CID}-12:graph-hypothermic-q10-curve",
        ],
    )


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Boyle-van 't Hoff osmotic CSV
    osm = {r["run_id"]: r for r in load_csv("labs/boyle-vant-hoff-osmotic-synthetic.csv")}
    assert len(osm) == 6
    assert all(r["data_status"] == "synthetic-original" for r in osm.values())
    assert osm["O4"]["norm_volume_V_over_V0"] == ""
    for rid in ("O1", "O2", "O3", "O5"):
        row = osm[rid]
        c_ext = float(row["C_ext_M"])
        assert float(row["C0_over_Ce"]) == pytest.approx(0.300 / c_ext, abs=1e-4)
        assert float(row["norm_volume_V_over_V0"]) == pytest.approx(
            0.250 + 0.750 * (0.300 / c_ext), abs=1e-4
        )
    o6_ideal = 0.250 + 0.750 * (0.300 / float(osm["O6"]["C_ext_M"]))
    assert float(osm["O6"]["norm_volume_V_over_V0"]) == pytest.approx(1.5800, abs=1e-4)
    assert float(osm["O6"]["norm_volume_V_over_V0"]) < o6_ideal - 0.50

    # 2. CPA toxicity Arrhenius CSV
    arr = {r["run_id"]: r for r in load_csv("labs/cpa-toxicity-arrhenius-synthetic.csv")}
    assert len(arr) == 6
    assert all(r["data_status"] == "synthetic-original" for r in arr.values())
    assert arr["A4"]["rate_k_M2_min_inv"] == "" and arr["A4"]["ln_k"] == ""
    for rid in ("A1", "A2", "A3", "A5"):
        row = arr[rid]
        temp = float(row["temp_K"])
        k_model = calc("arrhenius", [0.00200, 72.0, 277.15, temp])
        assert float(row["inv_T_1000_K_inv"]) == pytest.approx(1000.0 / temp, abs=1e-5)
        assert float(row["rate_k_M2_min_inv"]) == pytest.approx(k_model, abs=1e-5), rid
        assert float(row["ln_k"]) == pytest.approx(math.log(k_model), abs=1e-3), rid
    a6_ideal = calc("arrhenius", [0.00200, 72.0, 277.15, float(arr["A6"]["temp_K"])])
    assert float(arr["A6"]["rate_k_M2_min_inv"]) == pytest.approx(0.1450, abs=1e-4)
    assert float(arr["A6"]["rate_k_M2_min_inv"]) > a6_ideal * 2.5

    # 3. Cryogenic dewar boil-off CSV
    dew = {r["run_id"]: r for r in load_csv("labs/cryogenic-dewar-boiloff-cooling-synthetic.csv")}
    assert len(dew) == 6
    assert all(r["data_status"] == "synthetic-original" for r in dew.values())
    assert dew["D4"]["boiloff_mL_h"] == ""
    for rid in ("D1", "D2", "D3", "D5"):
        row = dew[rid]
        q_tot = 1.50 + float(row["heat_load_W"])
        assert float(row["boiloff_mL_h"]) == pytest.approx(
            calc("ln2_boil_ml_h", [q_tot]), abs=0.05
        ), rid
    d6_lin = calc("ln2_boil_ml_h", [1.50 + float(dew["D6"]["heat_load_W"])])
    assert float(dew["D6"]["boiloff_mL_h"]) == pytest.approx(295.00, abs=0.1)
    assert float(dew["D6"]["boiloff_mL_h"]) > d6_lin + 80.0


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_CRYO_1", "R_CRYO_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_CRYO_1"])
    assert f1 == set()
    assert m1["veq"] == pytest.approx(0.5500, abs=1e-4)
    assert m1["tau_s"] == pytest.approx(2.00, abs=1e-2)
    assert m1["s_tox"] == pytest.approx(94.18, abs=0.02)
    assert m1["tg"] == pytest.approx(148.14, abs=0.02)
    assert m1["m_cool"] == pytest.approx(1.60, abs=0.01)
    assert m1["bw"] == pytest.approx(106.67, abs=0.02)
    assert m1["sig"] == pytest.approx(2.40, abs=0.01)
    assert m1["c_batch"] == pytest.approx(63.00, abs=0.02)

    m2, f2 = eval_capstone_row(REH_MAP["R_CRYO_2"])
    assert f2 == {"toxicity", "warming_fracture", "economics"}
    assert m2["s_tox"] == pytest.approx(76.37, abs=0.02)
    assert m2["bw"] == pytest.approx(62.22, abs=0.02)
    assert m2["sig"] == pytest.approx(4.00, abs=0.01)
    assert m2["c_batch"] == pytest.approx(108.00, abs=0.02)

    assert set(CAND_MAP) == {"P_CRYO_1", "P_CRYO_2", "P_CRYO_3", "P_CRYO_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_CRYO_1": {"osmotic", "economics"},
        "P_CRYO_2": set(),
        "P_CRYO_3": {"vitrification", "warming_fracture"},
        "P_CRYO_4": {"toxicity", "warming_fracture", "economics"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "0.5500",
        "2.00",
        "94.18",
        "148.14",
        "1.60",
        "106.67",
        "2.40",
        "63.00",
        "76.37",
        "62.22",
        "4.00",
        "108.00",
        "0.5714",
        "96.25",
        "149.71",
        "124.44",
        "59.00",
        "100.00",
    ):
        assert token in worked, token
