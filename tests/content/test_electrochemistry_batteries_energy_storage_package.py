"""Electrochemistry, Batteries & Facility Energy Storage 0.2.0 package validation, provenance, CSV checks, and independent recalculations."""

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
COURSE = ROOT / "content/courses/electrochemistry-batteries-energy-storage"
CID = "electrochemistry-batteries-energy-storage"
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

F_CONST = 96485.33212
R_GAS = 8.314462618
T_STD = 298.15
LN10 = math.log(10.0)
NERNST_298 = R_GAS * T_STD * LN10 / F_CONST

ALLOWED_EBES_SOURCES = {
    "ebes-mit-10-626",
    "ebes-mit-10-626-syllabus",
    "ebes-mit-10-626-notes",
    "ebes-mit-3-012",
    "ebes-doe-oe-storage",
    "ebes-nist-electrochem",
    "ebes-openstax-electrochem",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list[float]) -> float:
    if family == "gibbs_kj_mol":
        n, e0 = p
        return -n * F_CONST * e0 / 1000.0
    if family == "nernst_emf_v":
        e0, n, q_val, temp = p
        return e0 - (R_GAS * temp / (n * F_CONST)) * math.log(q_val)
    if family == "dEdT_mV_K":
        ds_val, n = p
        return (ds_val / (n * F_CONST)) * 1000.0
    if family == "faraday_mass_g":
        curr, t_s, molar_mass, n = p
        return (curr * t_s * molar_mass) / (n * F_CONST)
    if family == "thermoneutral_v":
        e0, temp, dedt_mv = p
        return e0 - temp * (dedt_mv * 1e-3)
    if family == "pourbaix_her_v":
        (ph_val,) = p
        return 0.0 - NERNST_298 * ph_val
    if family == "pourbaix_oer_v":
        (ph_val,) = p
        return 1.229 - NERNST_298 * ph_val
    if family == "pourbaix_slope_mv_ph":
        m_val, n = p
        return -(m_val / n) * NERNST_298 * 1000.0
    if family == "metal_immunity_v":
        e0, n, log10_a = p
        return e0 + (NERNST_298 / n) * log10_a
    if family == "corrosion_rate_um_yr":
        i_a_m2, molar_mass_kg, n, rho = p
        m_s = (i_a_m2 * molar_mass_kg) / (n * F_CONST * rho)
        return m_s * 365.25 * 86400.0 * 1e6
    if family == "rct_ohm_cm2":
        temp, alpha_sum, i0_ma_cm2 = p
        return (R_GAS * temp) / (alpha_sum * F_CONST * (i0_ma_cm2 * 1e-3))
    if family == "tafel_slope_mv_dec":
        temp, alpha = p
        return (LN10 * R_GAS * temp / (alpha * F_CONST)) * 1000.0
    if family == "bv_sym_eta_mv":
        temp, i_val, i0_val = p
        return (2.0 * R_GAS * temp / F_CONST) * math.asinh(i_val / (2.0 * i0_val)) * 1000.0
    if family == "tafel_eta_mv":
        b_mv, i_val, i0_val = p
        return b_mv * math.log10(i_val / i0_val)
    if family == "linear_v_term":
        eoc, curr, rs, rct = p
        return eoc - curr * (rs + rct)
    if family == "limiting_i_mA_cm2":
        n, diff_m2_s, cb_mol_m3, delta_um = p
        return (n * F_CONST * diff_m2_s * cb_mol_m3 / (delta_um * 1e-6)) * 0.1
    if family == "conc_overpot_mv":
        temp, n, frac = p
        return -(R_GAS * temp / (n * F_CONST)) * math.log(1.0 - frac) * 1000.0
    if family == "cottrell_i_mA_cm2":
        n, cb_mol_m3, diff_m2_s, t_s = p
        return (n * F_CONST * cb_mol_m3 * math.sqrt(diff_m2_s / (math.pi * t_s))) * 0.1
    if family == "sand_time_s":
        diff_m2_s, n, cb_mol_m3, i_a_m2 = p
        return (math.pi * diff_m2_s / 4.0) * ((n * F_CONST * cb_mol_m3) / i_a_m2) ** 2
    if family == "levich_scaled_i":
        i1, w1, w2 = p
        return i1 * math.sqrt(w2 / w1)
    if family == "randles_fstar_hz":
        rct, cdl = p
        return 1.0 / (2.0 * math.pi * rct * cdl)
    if family == "randles_zreal_ohm":
        rs, rct, ratio = p
        return rs + rct / (1.0 + ratio**2)
    if family == "randles_neg_zimag_ohm":
        rct, ratio = p
        return rct * ratio / (1.0 + ratio**2)
    if family == "warburg_part_ohm":
        sigma_w, f_hz = p
        return sigma_w / math.sqrt(2.0 * math.pi * f_hz)
    if family == "theo_cap_mAh_g":
        n, molar_mass = p
        return (n * F_CONST) / (3.6 * molar_mass)
    if family == "active_cap_mAh_g":
        qc, qa, r_np = p
        return qc / (1.0 + r_np * (qc / qa))
    if family == "cell_spec_energy_Wh_kg":
        qc, qa, r_np, f_act, v_avg = p
        return f_act * calc("active_cap_mAh_g", [qc, qa, r_np]) * v_avg
    if family == "soc_err_pct":
        dv_mv, slope_v = p
        return 100.0 * (dv_mv * 1e-3) / slope_v
    if family == "reg_sol_omega_crit_kJ":
        (temp,) = p
        return 2.0 * R_GAS * temp / 1000.0
    if family == "peukert_q_Ah":
        q_ref, i_ref, curr, k_exp = p
        return q_ref * ((i_ref / curr) ** (k_exp - 1.0))
    if family == "rt_dc_eff_pct":
        eta_c, vd, vc = p
        return 100.0 * eta_c * (vd / vc)
    if family == "rt_ac_eff_pct":
        eta_c, vd, vc, eta_inv = p
        return 100.0 * eta_c * (vd / vc) * (eta_inv**2)
    if family == "ragone_pmax_W":
        eoc, r_int = p
        return (eoc**2) / (4.0 * r_int)
    if family == "parabolic_soh_pct":
        k_cyc, n_cyc = p
        return 100.0 - k_cyc * math.sqrt(n_cyc)
    if family == "parabolic_n80":
        (k_cyc,) = p
        return (20.0 / k_cyc) ** 2
    if family == "arrhenius_factor":
        ea_kj, t1, t2 = p
        return math.exp(-(ea_kj * 1000.0 / R_GAS) * (1.0 / t2 - 1.0 / t1))
    if family == "coul_n80":
        (eta_c,) = p
        return math.log(0.80) / math.log(eta_c)
    if family == "vrfb_tank_kWh":
        c_v, v_tank_l, dsoc, vd = p
        return (F_CONST * c_v * v_tank_l * dsoc * vd) / 3.6e6
    if family == "vrfb_flow_L_min":
        lam, n_cell, curr, c_v, soc_min = p
        return (lam * n_cell * curr / (F_CONST * c_v * soc_min)) * 60.0
    if family == "vrfb_pump_W":
        dp_pa, vdot_l_min, eta_p = p
        return 2.0 * dp_pa * ((vdot_l_min / 60.0) * 1e-3) / eta_p
    if family == "vrfb_shunt_W":
        n_cell, v_cell, rp = p
        return n_cell * (n_cell**2 - 1.0) * (v_cell**2) / (12.0 * rp)
    if family == "pem_elec_V":
        e_rev, b_v, i_a, i0_a, r_asr = p
        return e_rev + b_v * math.log10(i_a / i0_a) + i_a * r_asr
    if family == "pem_h2_spec_kWh_kg":
        v_elec, eta_f = p
        return (2.0 * F_CONST * v_elec) / (3.6e6 * eta_f * 2.01588e-3)
    if family == "pem_h2_rate_kg_h":
        n_cell, curr, eta_f = p
        return (eta_f * n_cell * curr * 2.01588e-3 / (2.0 * F_CONST)) * 3600.0
    if family == "pem_p2g2p_pct":
        v_fc, v_elec, eta_comp = p
        return 100.0 * eta_comp * (v_fc / v_elec)
    if family == "pem_fc_V":
        e_rev, eta_act, i_a, r_asr, eta_conc = p
        return e_rev - eta_act - i_a * r_asr - eta_conc
    if family == "bernardi_Q_W":
        curr, r_int, temp, dedt_v_k = p
        return (curr**2) * r_int - curr * temp * dedt_v_k
    if family == "thermal_dT_ss_K":
        q_w, g_th = p
        return q_w / g_th
    if family == "thermal_tau_min":
        m_kg, cp, g_th = p
        return (m_kg * cp / g_th) / 60.0
    if family == "adiabatic_rate_K_min":
        q_w, m_kg, cp = p
        return (q_w / (m_kg * cp)) * 60.0
    if family == "bleed_time_h":
        dq_ah, v_cell, r_bleed = p
        return dq_ah / (v_cell / r_bleed)
    if family == "autonomy_nameplate_kWh":
        e_day, n_aut, dod, eta_inv, eta_temp, soh_eol = p
        return (e_day * n_aut) / (dod * eta_inv * eta_temp * soh_eol)
    if family == "peak_dc_current_A":
        p_peak_kw, eta_inv, v_bus = p
        return (1000.0 * p_peak_kw) / (eta_inv * v_bus)
    if family == "voltage_sag_pct":
        curr_a, r_pack, v_bus = p
        return 100.0 * (curr_a * r_pack) / v_bus
    if family == "lcos_CU_kWh":
        capex, n_life, e_nom, dod, eta_inv, soh_pred_pct = p
        soh_avg = 0.5 * (1.0 + soh_pred_pct / 100.0)
        return capex / (n_life * e_nom * dod * eta_inv * soh_avg)
    if family == "kelvin_R_ohm":
        v_sense, i_force = p
        return v_sense / i_force
    if family == "unc_dT_ohm_pct":
        u_i, u_r, u_g = p
        return math.sqrt(4.0 * u_i**2 + u_r**2 + u_g**2)
    if family == "unc_current_var_share_pct":
        u_i, u_r, u_g = p
        return 100.0 * (4.0 * u_i**2) / (4.0 * u_i**2 + u_r**2 + u_g**2)
    if family == "capstone_psi_E":
        e_nom, dod, eta_inv, soh_eol, e_day, n_aut = p
        return (e_nom * dod * eta_inv * soh_eol) / (e_day * n_aut)
    if family == "case_dv_m2_v":
        curr_a, rs2, i0, temp = p
        return curr_a * rs2 + (2.0 * R_GAS * temp / F_CONST) * math.asinh(curr_a / (2.0 * i0))
    if family == "case_snr":
        dv1, dv2, sigma_mv = p
        return abs(dv2 - dv1) * 1000.0 / sigma_mv
    raise AssertionError(f"Unknown family: {family}")


B_BV_STD = 2.0 * R_GAS * T_STD / F_CONST
RS1_CASE = (2.0 * 0.0200 + B_BV_STD * math.asinh(2.0)) / 2.0
I_PEAK_RESS1 = 40000.0 / (0.94 * 400.0)

NUM_CASES = [
    (f"{CID}-1:nernst-cell-emf", "nernst_emf_v", [1.100, 2.0, 5.00, 298.15]),
    (f"{CID}-1:standard-gibbs-kj", "gibbs_kj_mol", [2.0, 1.100]),
    (f"{CID}-1:entropic-coeff-mv-k", "dEdT_mV_K", [-15.0, 2.0]),
    (f"{CID}-1:faraday-zn-mass", "faraday_mass_g", [2.00, 3600.0, 65.38, 2.0]),
    (f"{CID}-2:pourbaix-her-neutral", "pourbaix_her_v", [7.00]),
    (f"{CID}-2:pourbaix-oer-neutral", "pourbaix_oer_v", [7.00]),
    (f"{CID}-2:pourbaix-hematite-slope", "pourbaix_slope_mv_ph", [6.0, 2.0]),
    (f"{CID}-2:iron-immunity-potential", "metal_immunity_v", [-0.440, 2.0, -6.0]),
    (f"{CID}-3:charge-transfer-resistance", "rct_ohm_cm2", [298.15, 1.0, 2.00]),
    (f"{CID}-3:tafel-slope-298", "tafel_slope_mv_dec", [298.15, 0.50]),
    (f"{CID}-3:symmetric-bv-overpotential", "bv_sym_eta_mv", [298.15, 20.0, 2.00]),
    (f"{CID}-3:linearized-terminal-v", "linear_v_term", [3.600, 15.0, 0.015, 0.025]),
    (f"{CID}-4:fickian-limiting-current", "limiting_i_mA_cm2", [1.0, 6.0e-10, 100.0, 50.0]),
    (f"{CID}-4:concentration-overpotential", "conc_overpot_mv", [298.15, 1.0, 0.90]),
    (f"{CID}-4:cottrell-step-current", "cottrell_i_mA_cm2", [1.0, 100.0, 6.0e-10, 4.00]),
    (f"{CID}-4:sand-transition-time", "sand_time_s", [6.0e-10, 1.0, 100.0, 200.0]),
    (f"{CID}-5:randles-summit-freq", "randles_fstar_hz", [0.075, 0.020]),
    (f"{CID}-5:randles-off-apex-zreal", "randles_zreal_ohm", [0.025, 0.075, 2.0]),
    (f"{CID}-5:randles-off-apex-zimag", "randles_neg_zimag_ohm", [0.075, 2.0]),
    (f"{CID}-5:warburg-real-part", "warburg_part_ohm", [0.040, 0.10]),
    (f"{CID}-6:lfp-theo-capacity", "theo_cap_mAh_g", [1.0, 157.756]),
    (f"{CID}-6:active-balanced-capacity", "active_cap_mAh_g", [160.0, 350.0, 1.10]),
    (f"{CID}-6:cell-specific-energy", "cell_spec_energy_Wh_kg", [160.0, 350.0, 1.10, 0.55, 3.25]),
    (f"{CID}-6:regular-solution-omega-crit", "reg_sol_omega_crit_kJ", [298.15]),
    (f"{CID}-7:peukert-lfp-capacity", "peukert_q_Ah", [100.0, 5.00, 100.0, 1.08]),
    (f"{CID}-7:round-trip-dc-eff", "rt_dc_eff_pct", [0.995, 3.22, 3.38]),
    (f"{CID}-7:round-trip-ac-eff", "rt_ac_eff_pct", [0.995, 3.22, 3.38, 0.94]),
    (f"{CID}-7:ragone-pmax-cell", "ragone_pmax_W", [3.30, 0.0020]),
    (f"{CID}-8:parabolic-soh-1600", "parabolic_soh_pct", [0.250, 1600.0]),
    (f"{CID}-8:parabolic-n80-cycles", "parabolic_n80", [0.250]),
    (f"{CID}-8:arrhenius-calendar-factor", "arrhenius_factor", [45.0, 298.15, 318.15]),
    (f"{CID}-8:coulombic-n80-cycles", "coul_n80", [0.9990]),
    (f"{CID}-9:vrfb-tank-energy", "vrfb_tank_kWh", [1.60, 5000.0, 0.80, 1.30]),
    (f"{CID}-9:vrfb-stoich-flow", "vrfb_flow_L_min", [5.0, 40.0, 100.0, 1.60, 0.20]),
    (f"{CID}-9:vrfb-pumping-power", "vrfb_pump_W", [80000.0, 38.866, 0.70]),
    (f"{CID}-9:vrfb-shunt-power", "vrfb_shunt_W", [40.0, 1.40, 800.0]),
    (f"{CID}-10:pem-electrolyzer-voltage", "pem_elec_V", [1.230, 0.070, 1.00, 1e-5, 0.180]),
    (f"{CID}-10:pem-h2-specific-energy", "pem_h2_spec_kWh_kg", [1.760, 1.00]),
    (f"{CID}-10:pem-stack-h2-rate", "pem_h2_rate_kg_h", [50.0, 200.0, 1.00]),
    (f"{CID}-11:bernardi-discharge-heat", "bernardi_Q_W", [100.0, 0.0020, 298.15, -0.00020]),
    (f"{CID}-11:lumped-thermal-tau", "thermal_tau_min", [1.85, 1000.0, 1.50]),
    (f"{CID}-11:steady-state-dt", "thermal_dT_ss_K", [25.963, 1.50]),
    (f"{CID}-11:passive-bleed-duration", "bleed_time_h", [4.00, 3.30, 33.0]),
    (f"{CID}-12:autonomy-nameplate-sizing", "autonomy_nameplate_kWh", [120.0, 2.0, 0.85, 0.94, 1.00, 0.80]),
    (f"{CID}-12:peak-dc-bus-current", "peak_dc_current_A", [40.0, 0.94, 400.0]),
    (f"{CID}-12:pack-ohmic-sag-pct", "voltage_sag_pct", [I_PEAK_RESS1, 0.120, 400.0]),
    (f"{CID}-12:synthetic-lcos-capex", "lcos_CU_kWh", [220000.0, 3600.0, 400.0, 0.85, 0.94, 85.0]),
    (f"{CID}-13:lab-eis-e4-pred", "randles_zreal_ohm", [0.0250, 0.0750, 0.50]),
    (f"{CID}-13:lab-pem-p4-pred", "pem_elec_V", [1.230, 0.070, 1.50, 1e-5, 0.180]),
    (f"{CID}-14:budget-dt-ohm-unc", "unc_dT_ohm_pct", [3.0, 5.0, 4.0]),
    (f"{CID}-14:kelvin-four-wire-check", "kelvin_R_ohm", [0.0840, 20.0]),
    (f"{CID}-15:capstone-ress1-psi-e", "capstone_psi_E", [400.0, 0.85, 0.94, 0.80, 120.0, 2.0]),
    (f"{CID}-15:capstone-ress2-eta-rt", "rt_ac_eff_pct", [0.960, 3.05, 3.55, 0.88]),
    (
        f"{CID}-16:synthesis-aged-dt",
        "thermal_dT_ss_K",
        [calc("bernardi_Q_W", [I_PEAK_RESS1, 0.180, T_STD, -0.020]), 220.0],
    ),
    (f"{CID}-16:synthesis-aged-arrhenius", "arrhenius_factor", [45.0, 307.21, 310.29]),
    (f"{CID}-17:case-m2-high-current", "case_dv_m2_v", [6.00, 0.0200, 0.500, 298.15]),
    (f"{CID}-17:case-m2-low-current", "case_dv_m2_v", [0.40, 0.0200, 0.500, 298.15]),
]

VARIANT_CASES = [
    (f"{CID}-1:nernst-cell-emf", "q-02", "nernst_emf_v", [1.260, 2.0, 10.0, 298.15]),
    (f"{CID}-2:pourbaix-her-neutral", "q-02", "pourbaix_her_v", [10.00]),
    (f"{CID}-3:charge-transfer-resistance", "q-02", "rct_ohm_cm2", [298.15, 1.0, 5.00]),
    (f"{CID}-4:fickian-limiting-current", "q-02", "limiting_i_mA_cm2", [1.0, 8.0e-10, 150.0, 40.0]),
    (f"{CID}-5:randles-summit-freq", "q-02", "randles_fstar_hz", [0.050, 0.010]),
    (f"{CID}-6:lfp-theo-capacity", "q-02", "theo_cap_mAh_g", [1.0, 72.066]),
    (f"{CID}-7:peukert-lfp-capacity", "q-02", "peukert_q_Ah", [100.0, 5.00, 100.0, 1.25]),
    (f"{CID}-8:parabolic-soh-1600", "q-02", "parabolic_soh_pct", [0.220, 2500.0]),
    (f"{CID}-9:vrfb-tank-energy", "q-02", "vrfb_tank_kWh", [1.80, 4000.0, 0.80, 1.32]),
    (f"{CID}-10:pem-electrolyzer-voltage", "q-02", "pem_elec_V", [1.230, 0.070, 0.50, 1e-5, 0.180]),
    (f"{CID}-11:bernardi-discharge-heat", "q-02", "bernardi_Q_W", [-100.0, 0.0020, 298.15, -0.00020]),
    (f"{CID}-12:autonomy-nameplate-sizing", "q-02", "autonomy_nameplate_kWh", [120.0, 2.0, 0.85, 0.94, 0.85, 0.80]),
    (f"{CID}-13:lab-eis-e4-pred", "q-02", "randles_zreal_ohm", [0.0250, 0.0750, 0.10]),
    (f"{CID}-14:budget-dt-ohm-unc", "q-02", "unc_dT_ohm_pct", [1.0, 5.0, 4.0]),
    (f"{CID}-15:capstone-ress1-psi-e", "q-02", "capstone_psi_E", [450.0, 0.85, 0.95, 0.80, 120.0, 2.0]),
    (
        f"{CID}-16:synthesis-aged-dt",
        "q-02",
        "thermal_dT_ss_K",
        [calc("bernardi_Q_W", [I_PEAK_RESS1, 0.0960, T_STD, -0.020]), 220.0],
    ),
    (f"{CID}-17:case-m2-high-current", "q-02", "case_dv_m2_v", [4.00, 0.0200, 0.500, 298.15]),
]

DI_CASES = [
    (f"{CID}-1:thermoneutral-entropy-audit", "e_th_v", "thermoneutral_v", [1.100, 298.15, -0.07773]),
    (f"{CID}-2:steel-corrosion-rate-audit", "corr_um_yr", "corrosion_rate_um_yr", [0.100, 0.055845, 2.0, 7870.0]),
    (f"{CID}-3:tafel-vs-linear-audit", "eta_tafel_mv", "tafel_eta_mv", [60.0, 0.100, 1e-5]),
    (f"{CID}-4:levich-rde-scaling-audit", "il_high_ma_cm2", "levich_scaled_i", [12.0, 400.0, 1600.0]),
    (f"{CID}-5:nyquist-rc-warburg-diagnosis", "z_tail_real_ohm", "warburg_part_ohm", [0.040, 0.10]),
    (f"{CID}-6:lfp-soc-observability-audit", "soc_err_pct", "soc_err_pct", [5.0, 0.040]),
    (f"{CID}-7:ragone-matched-load-audit", "pmax_w", "ragone_pmax_W", [2.70, 0.0045]),
    (f"{CID}-8:coulombic-precision-audit", "n80_improved", "coul_n80", [0.9998]),
    (f"{CID}-9:vrfb-stack-doubling-audit", "shunt_80_w", "vrfb_shunt_W", [80.0, 1.40, 800.0]),
    (f"{CID}-10:pemfc-polarization-audit", "v_fc_v", "pem_fc_V", [1.200, 0.360, 0.80, 0.150, 0.020]),
    (f"{CID}-10:p2g2p-roundtrip-audit", "p2g2p_pct", "pem_p2g2p_pct", [0.700, 1.760, 0.90]),
    (f"{CID}-11:adiabatic-pulse-audit", "ad_rate_k_min", "adiabatic_rate_K_min", [25.963, 1.85, 1000.0]),
    (f"{CID}-12:string-topology-lcos-audit", "lcos_high", "lcos_CU_kWh", [360000.0, 3600.0, 420.0, 0.85, 0.88, 76.0]),
    (f"{CID}-13:lab-c6-knee-reconciliation", "c6_parab_soh", "parabolic_soh_pct", [0.250, 3600.0]),
    (f"{CID}-14:variance-share-shunt-upgrade", "i_var_share_pct", "unc_current_var_share_pct", [3.0, 5.0, 4.0]),
    (
        f"{CID}-15:capstone-pess1-thermal-audit",
        "pess1_dt_k",
        "thermal_dT_ss_K",
        [calc("bernardi_Q_W", [I_PEAK_RESS1, 0.180, T_STD, -0.030]), 150.0],
    ),
    (f"{CID}-16:synthesis-oversize-sag-audit", "sag_oversize_pct", "voltage_sag_pct", [I_PEAK_RESS1, 0.0960, 400.0]),
    (
        f"{CID}-17:case-discrimination-snr",
        "snr_high",
        "case_snr",
        [6.0 * RS1_CASE, calc("case_dv_m2_v", [6.0, 0.0200, 0.500, 298.15]), 2.00],
    ),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(
            BANK[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_provenance_sources_units_and_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Electrochemistry, Batteries & Facility Energy Storage"
    assert MANIFEST["domain"] == "Chemical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {
        "general-chemistry-2",
        "thermodynamics",
        "circuits-1",
    }
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {
        "physical-chemistry",
        "power-systems-lab-energy",
    }
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51

    lesson_ids = set()
    guide_lessons = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        if lesson["reading"].startswith("assignments/") and "Capstone Project Guide:" in lesson["title"]:
            guide_lessons.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert set(module["source_ids"]) <= ALLOWED_EBES_SOURCES
    assert len(guide_lessons) == 1
    assert guide_lessons[0]["reading"] == "assignments/capstone-storage-audit-guide.md"

    # 118 practice items with exact breakdown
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
    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Zero unpracticed / unmapped objectives
    all_lo_ids = {lo["id"] for lo in MANIFEST["lesson_objectives"]}
    practiced_objs = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objs, sorted(all_lo_ids - practiced_objs)
    for lo in MANIFEST["lesson_objectives"]:
        assert lo["course_outcome_ids"]

    # Every unit parses in courselab.units and every multiple_select has at least 1 false distractor
    for q in BANK.values():
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])
        elif q["type"] == "multiple_select":
            assert len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]

    # Retrieval cards (80) and Case Studio (6)
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    assert {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    } == {c["id"] for c in CASES}

    # Source map & vetted link-only registry checks
    assert len(SOURCE_MAP["modules"]) == 17
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_EBES_SOURCES
    for sid in sorted(used_sources):
        assert sid in REGISTRY
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    # JSON Schema validation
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

    # Disclaimers, zero raw E-notation, zero CRLF, and forbidden-claim checks
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "ul 9540",
        "fire-safety",
        "battery-pack certification",
        "grid-interconnection",
        "synthetic",
    ):
        assert term in scope_text, term
    forbidden = re.compile(
        r"\b(?:safe operating procedure|certified for installation|utility approved|ul listed)\b",
        re.IGNORECASE,
    )
    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".csv", ".json"}:
            assert b"\r" not in path.read_bytes(), f"CRLF detected in {path}"
        if path.is_file() and path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            assert not forbidden.search(text), path
            assert not raw_e.search(text), f"Raw E-notation in {path}: {raw_e.findall(text)}"
            assert "](" not in text, f"Unexpected ]( in {path}"


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list[float]):
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_numeric_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{other['answer']:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid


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
            assert len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            good = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            bad = {
                fs["id"]: str(
                    (fs["answer"] + 1)
                    % len(next(f["options"] for f in item["response_fields"] if f["id"] == fs["id"]))
                )
                for fs in item["solution_spec"]["field_specs"]
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-3:symbolic-linearized-terminal-voltage",
            "E_oc - I * R_s - I * R_ct",
            "E_oc + I * (R_s + R_ct)",
        ),
        (
            f"{CID}-7:symbolic-round-trip-efficiency",
            "(V_d * eta_c) * V_c^(-1)",
            "eta_c * V_c / V_d",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        spec = item["solution_spec"]
        assert equivalent(spec["expression"], spec["expression"], spec["variables"], spec["assumptions"])
        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])
        with pytest.raises(SymbolicExpressionError):
            equivalent("exp(1)", spec["expression"], spec["variables"], spec["assumptions"])
        assert grade(item, AttemptRequest(response=spec["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv_expr)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong_expr)).correct, qid

    for qid in (
        f"{CID}-3:graph-cell-polarization-curve",
        f"{CID}-5:graph-randles-nyquist-points",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for pt in pts:
            assert pt["x"] == obs[pt["id"]]["x"]
            assert pt["y"] == pytest.approx(sum(obs[pt["id"]]["values"]) / len(obs[pt["id"]]["values"]))
        good = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        bad = {
            **{f"{p['id']}_x": str(p["x"] + 999) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + 999) for p in pts},
        }
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # Lab 1: EIS Randles Nyquist
    eis = {r["run_id"]: r for r in load_csv("labs/eis-randles-nyquist-synthetic.csv")}
    assert len(eis) == 6
    assert all(r["data_status"] == "synthetic-original" for r in eis.values())
    assert eis["E4"]["z_real_ohm"] == "" and eis["E4"]["neg_z_imag_ohm"] == ""
    rs, rct, cdl = 0.025, 0.075, 0.020
    tau = rct * cdl
    for rid in ("E1", "E2", "E3", "E5"):
        row = eis[rid]
        ratio = 2.0 * math.pi * float(row["frequency_Hz"]) * tau
        assert float(row["z_real_ohm"]) == pytest.approx(
            calc("randles_zreal_ohm", [rs, rct, ratio]), abs=5e-5
        ), rid
        assert float(row["neg_z_imag_ohm"]) == pytest.approx(
            calc("randles_neg_zimag_ohm", [rct, ratio]), abs=5e-5
        ), rid
    e6 = eis["E6"]
    zw = calc("warburg_part_ohm", [0.040, float(e6["frequency_Hz"])])
    assert float(e6["z_real_ohm"]) == pytest.approx(rs + rct + zw, abs=1e-4)
    assert float(e6["neg_z_imag_ohm"]) > 0.050

    # Lab 2: Cycling capacity fade
    cyc = {r["run_id"]: r for r in load_csv("labs/cycling-capacity-fade-synthetic.csv")}
    assert len(cyc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cyc.values())
    assert cyc["C4"]["measured_cap_Ah"] == "" and cyc["C4"]["soh_pct"] == ""
    for rid in ("C1", "C2", "C3", "C5"):
        row = cyc[rid]
        soh = calc("parabolic_soh_pct", [0.250, float(row["cycle_count_N"])])
        assert float(row["soh_pct"]) == pytest.approx(soh, abs=0.05), rid
        assert float(row["measured_cap_Ah"]) == pytest.approx(soh, abs=0.05), rid
    c6 = cyc["C6"]
    assert float(c6["temp_K"]) < 273.15
    assert float(c6["soh_pct"]) == pytest.approx(74.00, abs=0.05)
    assert float(c6["soh_pct"]) < calc("parabolic_soh_pct", [0.250, 3600.0]) - 10.0

    # Lab 3: PEM electrolyzer polarization
    pem = {r["run_id"]: r for r in load_csv("labs/pem-polarization-curve-synthetic.csv")}
    assert len(pem) == 5
    assert all(r["data_status"] == "synthetic-original" for r in pem.values())
    assert pem["P4"]["cell_voltage_V"] == "" and pem["P4"]["hhv_efficiency_pct"] == ""
    for rid in ("P1", "P2", "P3"):
        row = pem[rid]
        v_pred = calc(
            "pem_elec_V",
            [float(row["E_rev_V"]), 0.070, float(row["current_density_A_cm2"]), 1e-5, float(row["ASR_ohm_cm2"])],
        )
        assert float(row["cell_voltage_V"]) == pytest.approx(v_pred, abs=5e-4), rid
        assert float(row["hhv_efficiency_pct"]) == pytest.approx(100.0 * 1.481 / v_pred, abs=0.05), rid
    p5 = pem["P5"]
    v_tafel_p5 = calc("pem_elec_V", [1.230, 0.070, 2.00, 1e-5, 0.180])
    assert float(p5["cell_voltage_V"]) == pytest.approx(v_tafel_p5 + 0.150, abs=5e-4)


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    e_nom = float(row["E_nameplate_kWh"])
    dod = float(row["DoD_max"])
    eta_inv = float(row["eta_inv"])
    soh_eol = float(row["SOH_EOL"])
    v_bus = float(row["V_bus_V"])
    r_pack = float(row["R_pack_ohm"])
    c_max = float(row["C_max_per_h"])
    eta_c = float(row["eta_coul"])
    vd = float(row["V_dis_avg_V"])
    vc = float(row["V_chg_avg_V"])
    dedt = float(row["dEdT_pack_V_per_K"])
    g_th = float(row["G_th_W_per_K"])
    k_cyc = float(row["k_cyc_pct_sqrtN"])
    n_life = float(row["N_life_cycles"])
    capex = float(row["capex_CU"])
    e_day = float(row["E_day_kWh"])
    n_aut = float(row["N_aut_days"])
    p_peak = float(row["P_peak_kW"])

    psi_e = calc("capstone_psi_E", [e_nom, dod, eta_inv, soh_eol, e_day, n_aut])
    i_peak = calc("peak_dc_current_A", [p_peak, eta_inv, v_bus])
    c_peak = p_peak / (eta_inv * e_nom)
    sag = calc("voltage_sag_pct", [i_peak, r_pack, v_bus])
    eta_rt = calc("rt_ac_eff_pct", [eta_c, vd, vc, eta_inv])
    q_peak = calc("bernardi_Q_W", [i_peak, r_pack, T_STD, dedt])
    dt_ss = calc("thermal_dT_ss_K", [q_peak, g_th])
    soh_pred = calc("parabolic_soh_pct", [k_cyc, n_life])
    lcos = calc("lcos_CU_kWh", [capex, n_life, e_nom, dod, eta_inv, soh_pred])

    fails: set[str] = set()
    if psi_e < 1.00:
        fails.add("autonomy")
    if c_peak > c_max or sag > 8.0:
        fails.add("power_sag")
    if eta_rt < 70.0:
        fails.add("efficiency")
    if dt_ss > 15.0:
        fails.add("thermal")
    if soh_pred < 80.0 or lcos > 0.350:
        fails.add("lifecycle_lcos")
    return {
        "psi_e": psi_e,
        "i_peak": i_peak,
        "c_peak": c_peak,
        "sag": sag,
        "eta_rt": eta_rt,
        "dt_ss": dt_ss,
        "soh_pred": soh_pred,
        "lcos": lcos,
    }, fails


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_ESS_1", "R_ESS_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())

    m1, f1 = eval_capstone(rehearsal["R_ESS_1"])
    assert m1["psi_e"] == pytest.approx(1.0653, abs=1e-3)
    assert m1["sag"] == pytest.approx(3.19, abs=0.02)
    assert m1["eta_rt"] == pytest.approx(83.76, abs=0.05)
    assert m1["dt_ss"] == pytest.approx(9.06, abs=0.05)
    assert m1["soh_pred"] == pytest.approx(85.00, abs=0.05)
    assert m1["lcos"] == pytest.approx(0.2067, abs=1e-3)
    assert f1 == set()

    m2, f2 = eval_capstone(rehearsal["R_ESS_2"])
    assert m2["psi_e"] == pytest.approx(1.0472, abs=1e-3)
    assert m2["sag"] == pytest.approx(8.52, abs=0.02)
    assert m2["eta_rt"] == pytest.approx(63.87, abs=0.05)
    assert m2["dt_ss"] == pytest.approx(12.52, abs=0.05)
    assert m2["soh_pred"] == pytest.approx(76.00, abs=0.05)
    assert m2["lcos"] == pytest.approx(0.3617, abs=1e-3)
    assert f2 == {"power_sag", "efficiency", "lifecycle_lcos"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_ESS_1", "P_ESS_2", "P_ESS_3", "P_ESS_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_ESS_1": {"autonomy", "thermal"},
        "P_ESS_2": set(),
        "P_ESS_3": {"power_sag", "efficiency", "lifecycle_lcos"},
        "P_ESS_4": {"power_sag", "lifecycle_lcos"},
    }
    for cid, exp_fail in expected_fails.items():
        _, fails = eval_capstone(candidates[cid])
        assert fails == exp_fail, cid

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for number in (
        "1.0653",
        "3.19",
        "83.76",
        "9.06",
        "0.2067",
        "1.0472",
        "8.52",
        "63.87",
        "12.52",
        "0.3617",
        "19.92",
        "1.2112",
        "0.1964",
        "0.3871",
        "74.80",
    ):
        assert number in worked, number
