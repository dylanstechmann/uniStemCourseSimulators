"""Building Thermal Envelopes, HVAC, Cleanrooms & Lab Environmental Control 0.2.0 package validation, provenance, CSV checks, and independent recalculations."""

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
COURSE = ROOT / "content/courses/hvac-cleanrooms-environmental-control"
CID = "hvac-cleanrooms-environmental-control"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}

RHO_AIR = 1.20
CP_AIR = 1006.0
CP_AIR_KJ = 1.006
CP_MOIST_KJ = 1.02
CP_VAPOR_KJ = 1.86
HFG_KJ = 2501.0
P_ATM = 101325.0
G_ACCEL = 9.81
CD_ORIFICE = 0.61

ALLOWED_HCEC_SOURCES = {
    "hcec-mit-4-401",
    "hcec-mit-4-401-syllabus",
    "hcec-mit-4-42j",
    "hcec-mit-4-42j-syllabus",
    "hcec-mit-2-51",
    "hcec-doe-bto",
    "hcec-nist-buildings",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "series_u":
        r_tot = p[0] + p[1] + sum(length / cond for length, cond in p[2:])
        return 1.0 / r_tot
    if family == "parallel_u":
        f_stud, r_stud, r_cav = p
        return f_stud / r_stud + (1.0 - f_stud) / r_cav
    if family == "q_cond_w":
        u_val, area, dt = p
        return u_val * area * dt
    if family == "t_si_c":
        t_i, t_o, r_si, r_tot = p
        return t_i - (r_si / r_tot) * (t_i - t_o)
    if family == "h_tr_w_k":
        u_w, a_w, u_g, a_g, psi1, l1, psi2, l2, n_pt, chi = p
        return u_w * a_w + u_g * a_g + psi1 * l1 + psi2 * l2 + n_pt * chi
    if family == "u_eff_bridge":
        u0, psi, l_br, a_wall = p
        return u0 + (psi * l_br) / a_wall
    if family == "q_solar_w":
        shgc, a_g, i_inc, f_sh = p
        return shgc * a_g * i_inc * f_sh
    if family == "q_win_net_kw":
        shgc, u_g, a_g, i_inc, f_sh, t_o, t_i = p
        return (shgc * a_g * i_inc * f_sh + u_g * a_g * (t_o - t_i)) / 1000.0
    if family == "t_si_frsi_c":
        t_o, t_i, f_rsi = p
        return t_o + f_rsi * (t_i - t_o)
    if family == "ach50":
        c_val, n_exp, vol = p
        q50 = c_val * (50.0 ** n_exp)
        return 3600.0 * q50 / vol
    if family == "ela_cm2":
        c_val, n_exp, dp_ref, cd, rho = p
        q_ref = c_val * (dp_ref ** n_exp)
        return (q_ref / cd) * math.sqrt(rho / (2.0 * dp_ref)) * 1.0e4
    if family == "dp_stack_pa":
        rho_o, h_m, t_i_c, t_o_c = p
        return rho_o * G_ACCEL * h_m * ((t_i_c - t_o_c) / (t_i_c + 273.15))
    if family == "q_inf_sens_kw":
        rho_o, q_stack, q_wind, dt = p
        return rho_o * CP_AIR * math.hypot(q_stack, q_wind) * dt / 1000.0
    if family == "dp_wind_pa":
        rho_o, dcp, v_w = p
        return 0.5 * rho_o * dcp * (v_w ** 2)
    if family == "psat_pa":
        t_c = p[0]
        return 610.94 * math.exp((17.625 * t_c) / (t_c + 243.04))
    if family == "w_g_kg":
        t_c, rh, p_atm = p
        pv = rh * calc("psat_pa", [t_c])
        return 1000.0 * 0.62198 * pv / (p_atm - pv)
    if family == "enthalpy_kj_kg":
        t_c, w_g_kg = p
        w = w_g_kg * 1e-3
        return CP_AIR_KJ * t_c + w * (HFG_KJ + CP_VAPOR_KJ * t_c)
    if family == "dew_point_c":
        t_c, rh = p
        pv = rh * calc("psat_pa", [t_c])
        gamma = math.log(pv / 610.94)
        return 243.04 * gamma / (17.625 - gamma)
    if family == "coil_t_out_c":
        t_in, t_adp, bf = p
        return bf * t_in + (1.0 - bf) * t_adp
    if family == "coil_qs_kw":
        m_a, t_in, t_out, cp_m = p
        return m_a * cp_m * (t_in - t_out)
    if family == "coil_ql_kw":
        m_a, w_in_g, w_out_g = p
        return m_a * HFG_KJ * ((w_in_g - w_out_g) * 1e-3)
    if family == "coil_shr":
        m_a, t_in, t_out, w_in_g, w_out_g, cp_m = p
        qs = calc("coil_qs_kw", [m_a, t_in, t_out, cp_m])
        ql = calc("coil_ql_kw", [m_a, w_in_g, w_out_g])
        return qs / (qs + ql)
    if family == "reheat_kw":
        m_a, t_req, t_coil, cp_m = p
        return m_a * cp_m * (t_req - t_coil)
    if family == "mix_val":
        f_oa, x_o, x_r = p
        return f_oa * x_o + (1.0 - f_oa) * x_r
    if family == "hrv_ts_c":
        t_o, t_r, eps_s = p
        return t_o + eps_s * (t_r - t_o)
    if family == "erv_q_rec_kw":
        m_o, h_o, h_r, eps_h = p
        return eps_h * m_o * abs(h_o - h_r)
    if family == "erv_net_elec_kw":
        q_o, rho, h_o, h_r, eps_h, cop, dp_core, eta_f = p
        q_rec = eps_h * (rho * q_o) * abs(h_o - h_r)
        p_fan = (2.0 * q_o * dp_core) / (1000.0 * eta_f)
        return q_rec / cop - p_fan
    if family == "duct_dh_m":
        a, b = p
        return 2.0 * a * b / (a + b)
    if family == "duct_dp_pa":
        f_val, length, a, b, sum_k, flow_q, rho = p
        vel = flow_q / (a * b)
        dh = 2.0 * a * b / (a + b)
        return (f_val * length / dh + sum_k) * 0.5 * rho * (vel ** 2)
    if family == "fan_elec_kw":
        flow_q, dp_tot, eta_tot = p
        return (flow_q * dp_tot) / (1000.0 * eta_tot)
    if family == "fan_affinity_kw":
        p1, ratio = p
        return p1 * (ratio ** 3)
    if family == "fan_dt_k":
        dp_tot, rho, eta_tot = p
        return dp_tot / (rho * CP_AIR * eta_tot)
    if family == "iso_conc_m3":
        n_idx, d_um = p
        return (10.0 ** n_idx) * ((0.1 / d_um) ** 2.08)
    if family == "filter_fom":
        eta, dp = p
        return -math.log(1.0 - eta) / dp
    if family == "series_penetration_pct":
        p_tot = 1.0
        for eta in p:
            p_tot *= 1.0 - eta
        return 100.0 * (1.0 - p_tot)
    if family == "bypass_eff_pct":
        eta_media, f_byp = p
        p_eff = (1.0 - f_byp) * (1.0 - eta_media) + f_byp
        return 100.0 * (1.0 - p_eff)
    if family == "bypass_pen_ratio":
        eta_media, f_byp = p
        p_media = 1.0 - eta_media
        return ((1.0 - f_byp) * p_media + f_byp) / p_media
    if family == "cleanroom_css":
        gen, q_sup, eta = p
        return gen / (q_sup * eta)
    if family == "cleanroom_thalf_min":
        ach, eta, k_mix = p
        return (60.0 * math.log(2.0)) / (k_mix * ach * eta)
    if family == "cleanroom_t100_min":
        ach, eta, k_mix = p
        return (60.0 * math.log(100.0)) / (k_mix * ach * eta)
    if family == "cleanroom_decay_conc":
        c0, ach, eta, k_mix, t_min = p
        return c0 * math.exp(-k_mix * ach * eta * (t_min / 60.0))
    if family == "orifice_q_m3_s":
        cd, a_crack, dp, rho = p
        return cd * a_crack * math.sqrt(2.0 * dp / rho)
    if family == "orifice_dp_pa":
        dq, cd, a_crack, rho = p
        return 0.5 * rho * ((dq / (cd * a_crack)) ** 2)
    if family == "buoyancy_v_ex_m_s":
        h_door, dt, t_avg_k = p
        return (1.0 / 3.0) * math.sqrt(G_ACCEL * h_door * dt / t_avg_k)
    if family == "fh_flow_m3_s":
        v_face, w, h = p
        return v_face * w * h
    if family == "vav_avg_flow":
        q_open, h_open, q_closed, h_closed = p
        return (q_open * h_open + q_closed * h_closed) / (h_open + h_closed)
    if family == "mua_heat_kwh":
        rho, flow_q, dt_avg, hours = p
        return rho * CP_AIR * flow_q * dt_avg * hours / 1000.0
    if family == "mua_cool_kwh":
        rho, flow_q, dh_avg, hours = p
        return rho * flow_q * dh_avg * hours
    if family == "mua_fuel_saved_kwh":
        rho, flow_q, dt_avg, hours, eps_ra, eta_h = p
        return (rho * CP_AIR * flow_q * dt_avg * hours / 1000.0 / eta_h) * eps_ra
    if family == "ffu_count":
        ach, vol, q_unit = p
        return float(math.ceil((ach * vol / 3600.0) / q_unit))
    if family == "enc_dt_k":
        n_ffu, p_unit, q_equip, rho, q_cool = p
        return (n_ffu * p_unit + q_equip) / (rho * CP_AIR * q_cool)
    if family == "dehum_kw":
        rho, q_inf, w_lab_g, w_enc_g, m_occ, m_perm, smer = p
        m_inf = 3600.0 * rho * q_inf * ((w_lab_g - w_enc_g) * 1e-3)
        return (m_inf + m_occ + m_perm) / smer
    if family == "payback_yr":
        dk, dp_kw, hours, price = p
        return dk / (dp_kw * hours * price)
    if family == "lab_k_mix":
        c_meas, c0, ach, eta, t_min = p
        n_app = -(60.0 / t_min) * math.log(c_meas / c0)
        return n_app / (ach * eta)
    if family == "lab_bd_flow":
        c_bd, dp, n_bd = p
        return c_bd * (dp ** n_bd)
    if family == "pitot_v_m_s":
        dp_dyn, rho = p
        return math.sqrt(2.0 * dp_dyn / rho)
    if family == "quad_fan_unc_pct":
        u_q, u_k, u_eta = p
        return math.sqrt(9.0 * (u_q ** 2) + (u_k ** 2) + (u_eta ** 2))
    if family == "fan_q_var_share_pct":
        u_q, u_k, u_eta = p
        tot2 = 9.0 * (u_q ** 2) + (u_k ** 2) + (u_eta ** 2)
        return 100.0 * (9.0 * (u_q ** 2)) / tot2
    if family == "cap_mua_kw":
        rho, q_oa, eps_h, dh_oa = p
        return rho * q_oa * (1.0 - eps_h) * dh_oa
    if family == "cap_fpi":
        ach, vol, dp_sys, eta_fan, a_floor = p
        return ((ach * vol / 3600.0) * dp_sys) / (eta_fan * a_floor)
    if family == "site_power_kw":
        q_env_kw, q_eq_kw, p_fan_kw, q_mua_kw, cop = p
        return p_fan_kw + (q_env_kw + q_eq_kw + p_fan_kw + q_mua_kw) / cop
    if family == "model_power_q":
        q50, dp, n_exp = p
        return q50 * ((dp / 50.0) ** n_exp)
    if family == "disc_snr":
        q50, dp, n1, n2, sigma = p
        return abs(q50 * ((dp / 50.0) ** n2) - q50 * ((dp / 50.0) ** n1)) / sigma
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:series-wall-uvalue", "series_u", [0.13, 0.04, (0.015, 0.25), (0.140, 0.040), (0.018, 0.12)]),
    (f"{CID}-1:parallel-composite-uvalue", "parallel_u", [0.15, 1.38, 3.88]),
    (f"{CID}-1:envelope-conduction-loss", "q_cond_w", [0.3278, 120.0, 25.0]),
    (f"{CID}-1:interior-surface-temp", "t_si_c", [21.0, -4.0, 0.13, 1.38]),
    (f"{CID}-2:facade-htr-total", "h_tr_w_k", [0.24, 140.0, 1.60, 60.0, 0.35, 40.0, 0.08, 80.0, 10, 0.50]),
    (f"{CID}-2:bridge-effective-u", "u_eff_bridge", [0.22, 0.60, 40.0, 160.0]),
    (f"{CID}-2:glazing-solar-gain", "q_solar_w", [0.42, 60.0, 550.0, 1.0]),
    (f"{CID}-2:cold-corner-frsi", "t_si_frsi_c", [-9.0, 21.0, 0.68]),
    (f"{CID}-3:blower-door-ach50", "ach50", [0.040, 0.65, 400.0]),
    (f"{CID}-3:effective-leakage-area", "ela_cm2", [0.040, 0.65, 4.0, 1.0, 1.20]),
    (f"{CID}-3:stack-pressure-winter", "dp_stack_pa", [1.31, 4.0, 21.0, -4.0]),
    (f"{CID}-3:infiltration-sensible-load", "q_inf_sens_kw", [1.31, 0.045, 0.060, 25.0]),
    (f"{CID}-4:magnus-psat-22c", "psat_pa", [22.0]),
    (f"{CID}-4:humidity-ratio-room", "w_g_kg", [22.0, 0.50, P_ATM]),
    (f"{CID}-4:moist-air-enthalpy", "enthalpy_kj_kg", [22.0, 8.206]),
    (f"{CID}-4:dew-point-room", "dew_point_c", [22.0, 0.50]),
    (f"{CID}-5:coil-sensible-load", "coil_qs_kw", [2.00, 26.0, 12.40, CP_MOIST_KJ]),
    (f"{CID}-5:coil-latent-load", "coil_ql_kw", [2.00, 14.0, 8.6025]),
    (f"{CID}-5:coil-shr-ratio", "coil_shr", [2.00, 26.0, 12.40, 14.0, 8.6025, CP_MOIST_KJ]),
    (f"{CID}-5:coil-leaving-temp-bf", "coil_t_out_c", [26.0, 10.0, 0.15]),
    (f"{CID}-6:mixing-box-temp", "mix_val", [0.20, 34.0, 22.0]),
    (f"{CID}-6:mixing-box-humidity", "mix_val", [0.20, 18.0, 8.0]),
    (f"{CID}-6:hrv-supply-temp", "hrv_ts_c", [34.0, 22.0, 0.75]),
    (f"{CID}-6:erv-recovered-power", "erv_q_rec_kw", [1.80, 80.36, 42.47, 0.70]),
    (f"{CID}-7:duct-hydraulic-diameter", "duct_dh_m", [0.80, 0.50]),
    (f"{CID}-7:duct-friction-fittings-dp", "duct_dp_pa", [0.018, 40.0, 0.80, 0.50, 3.20, 2.40, 1.20]),
    (f"{CID}-7:fan-electrical-power", "fan_elec_kw", [2.40, 614.4, 0.60]),
    (f"{CID}-7:fan-affinity-turndown", "fan_affinity_kw", [8.00, 0.80]),
    (f"{CID}-8:iso-powerlaw-conc", "iso_conc_m3", [5, 0.5]),
    (f"{CID}-8:filter-figure-of-merit", "filter_fom", [0.99995, 220.0]),
    (f"{CID}-8:series-filtration-eff", "series_penetration_pct", [0.85, 0.9995]),
    (f"{CID}-8:gasket-bypass-eff", "bypass_eff_pct", [0.99995, 0.0020]),
    (f"{CID}-9:cleanroom-steady-conc", "cleanroom_css", [800.0, 1200.0 / 3600.0, 0.99995]),
    (f"{CID}-9:recovery-half-time", "cleanroom_thalf_min", [20.0, 0.99995, 1.0]),
    (f"{CID}-9:recovery-100to1-time", "cleanroom_t100_min", [20.0, 0.99995, 1.0]),
    (f"{CID}-9:decay-concentration-6min", "cleanroom_decay_conc", [100000.0, 30.0, 0.99995, 1.0, 6.0]),
    (f"{CID}-10:orifice-crack-flow", "orifice_q_m3_s", [0.61, 0.020, 15.0, 1.20]),
    (f"{CID}-10:negative-containment-dp", "orifice_dp_pa", [0.100, 0.61, 0.030, 1.20]),
    (f"{CID}-10:doorway-thermal-exchange-vel", "buoyancy_v_ex_m_s", [2.10, 2.0, 295.0]),
    (f"{CID}-11:fume-hood-exhaust-open", "fh_flow_m3_s", [0.50, 1.50, 0.45]),
    (f"{CID}-11:vav-annual-avg-flow", "vav_avg_flow", [0.3375, 2000.0, 0.1125, 6760.0]),
    (f"{CID}-11:mua-annual-heating-kwh", "mua_heat_kwh", [1.20, 0.3375, 15.0, 4000.0]),
    (f"{CID}-11:mua-annual-cooling-kwh", "mua_cool_kwh", [1.20, 0.3375, 20.0, 2000.0]),
    (f"{CID}-12:ffu-unit-count", "ffu_count", [48.0, 120.0, 0.20]),
    (f"{CID}-12:enclosure-temp-rise", "enc_dt_k", [1, 110.0, 450.0, 1.20, 0.200]),
    (f"{CID}-12:dehumidifier-power-smer", "dehum_kw", [1.20, 0.040, 10.0, 6.0, 0.070, 0.020, 1.80]),
    (f"{CID}-12:seam-sealing-payback", "payback_yr", [360.0, 0.217, 8000.0, 0.15]),
    (f"{CID}-13:lab-p2-decay-pred", "cleanroom_decay_conc", [100000.0, 20.0, 0.99995, 1.0, 3.0]),
    (f"{CID}-13:lab-b6-blower-flow", "lab_bd_flow", [0.040, 60.0, 0.65]),
    (f"{CID}-14:pitot-duct-velocity", "pitot_v_m_s", [29.40, 1.20]),
    (f"{CID}-14:fan-power-quadrature-unc", "quad_fan_unc_pct", [4.0, 3.0, 2.5]),
    (f"{CID}-15:capstone-rlab1-dp", "orifice_dp_pa", [0.080, 0.61, 0.025, 1.20]),
    (f"{CID}-15:capstone-rlab2-mua", "cap_mua_kw", [1.20, 0.35, 0.00, 45.0]),
    (f"{CID}-16:synthesis-perturbed-fpi", "fan_affinity_kw", [25.00, 1.20]),
    (f"{CID}-16:synthesis-coupled-site-power", "site_power_kw", [0.960, 2.000, 1.250, 4.050, 4.0]),
    (f"{CID}-17:case-m1-natural-4pa", "model_power_q", [0.500, 4.0, 0.50]),
    (f"{CID}-17:case-m2-natural-4pa", "model_power_q", [0.500, 4.0, 0.80]),
]

VARIANT_CASES = [
    (f"{CID}-1:series-wall-uvalue", "q-02", "series_u", [0.13, 0.04, (0.015, 0.25), (0.200, 0.040), (0.018, 0.12)]),
    (f"{CID}-2:facade-htr-total", "q-02", "h_tr_w_k", [0.20, 150.0, 1.40, 50.0, 0.10, 40.0, 0.06, 70.0, 8, 0.25]),
    (f"{CID}-3:blower-door-ach50", "q-02", "ach50", [0.015, 0.65, 400.0]),
    (f"{CID}-4:magnus-psat-22c", "q-02", "psat_pa", [32.0]),
    (f"{CID}-5:coil-sensible-load", "q-02", "coil_qs_kw", [3.00, 28.0, 13.0, CP_MOIST_KJ]),
    (f"{CID}-6:mixing-box-temp", "q-02", "mix_val", [0.35, -6.0, 22.0]),
    (f"{CID}-7:duct-hydraulic-diameter", "q-02", "duct_dh_m", [1.20, 0.40]),
    (f"{CID}-8:iso-powerlaw-conc", "q-02", "iso_conc_m3", [6, 0.5]),
    (f"{CID}-9:cleanroom-steady-conc", "q-02", "cleanroom_css", [1200.0, 0.500, 0.99995]),
    (f"{CID}-10:orifice-crack-flow", "q-02", "orifice_q_m3_s", [0.61, 0.025, 15.0, 1.20]),
    (f"{CID}-11:fume-hood-exhaust-open", "q-02", "fh_flow_m3_s", [0.45, 1.80, 0.40]),
    (f"{CID}-12:ffu-unit-count", "q-02", "ffu_count", [96.0, 15.0, 0.20]),
    (f"{CID}-13:lab-p2-decay-pred", "q-02", "cleanroom_decay_conc", [100000.0, 20.0, 0.99995, 1.0, 6.0]),
    (f"{CID}-14:pitot-duct-velocity", "q-02", "pitot_v_m_s", [15.00, 1.20]),
    (f"{CID}-15:capstone-rlab1-dp", "q-02", "orifice_dp_pa", [0.082, 0.61, 0.025, 1.20]),
    (f"{CID}-16:synthesis-perturbed-fpi", "q-02", "fan_affinity_kw", [25.00, 0.85]),
    (f"{CID}-17:case-m1-natural-4pa", "q-02", "model_power_q", [0.500, 15.0, 0.50]),
]

DI_CASES = [
    (f"{CID}-1:continuous-insulation-upgrade", "u_upgraded", "parallel_u", [0.15, 3.38, 5.88]),
    (f"{CID}-2:exterior-louver-shading-audit", "q_win_shaded_kw", "q_win_net_kw", [0.42, 1.60, 60.0, 550.0, 0.30, 34.0, 22.0]),
    (f"{CID}-3:wind-pressure-stack-comparison", "dp_wind", "dp_wind_pa", [1.31, 0.65, 6.0]),
    (f"{CID}-4:summer-outdoor-dewpoint-audit", "w_out_g_kg", "w_g_kg", [32.0, 0.65, P_ATM]),
    (f"{CID}-5:part-load-reheat-audit", "q_reheat_kw", "reheat_kw", [2.00, 17.40, 12.40, CP_MOIST_KJ]),
    (f"{CID}-6:erv-net-power-and-hazard-audit", "p_net_kw", "erv_net_elec_kw", [1.50, 1.20, 80.36, 42.47, 0.70, 4.0, 180.0, 0.60]),
    (f"{CID}-7:fan-heat-and-throttling-audit", "fan_dt_k", "fan_dt_k", [1000.0, 1.20, 0.60]),
    (f"{CID}-8:hepa-bypass-amplification-audit", "pen_ratio", "bypass_pen_ratio", [0.99995, 0.0010]),
    (f"{CID}-9:short-circuiting-kmix-audit", "t100_degraded", "cleanroom_t100_min", [20.0, 0.99995, 0.55]),
    (f"{CID}-10:unsealed-ceiling-gap-collapse", "dp_degraded_pa", "orifice_dp_pa", [0.100, 0.61, 0.045, 1.20]),
    (f"{CID}-10:airlock-topology-audit", "q_ext_seam", "orifice_q_m3_s", [0.61, 0.005, 30.0, 1.20]),
    (f"{CID}-11:runaround-coil-and-bsc-audit", "fuel_saved_kwh", "mua_fuel_saved_kwh", [1.20, 0.3375, 15.0, 4000.0, 0.50, 0.85]),
    (f"{CID}-12:desiccant-vs-refrigerant-audit", "p_desiccant_kw", "dehum_kw", [1.20, 0.040, 10.0, 6.0, 0.070, 0.020, 0.65]),
    (f"{CID}-13:lab-p5-kmix-reconciliation", "kmix_p5", "lab_k_mix", [11081.5, 100000.0, 20.0, 0.99995, 12.0]),
    (f"{CID}-14:variance-share-metrology-audit", "q_var_share_pct", "fan_q_var_share_pct", [4.0, 3.0, 2.5]),
    (f"{CID}-15:capstone-plab4-fpi-audit", "plab4_fpi", "cap_fpi", [42.0, 150.0, 1250.0, 0.58, 50.0]),
    (f"{CID}-16:synthesis-crack-expansion-audit", "dp_expanded_pa", "orifice_dp_pa", [0.080, 0.61, 0.03125, 1.20]),
    (f"{CID}-17:case-probe-snr-audit", "snr_15pa", "disc_snr", [0.500, 15.0, 0.50, 0.80, 0.015]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"]), assessment["id"]


def test_package_structure_provenance_sources_units_and_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Building Thermal Envelopes, HVAC, Cleanrooms & Lab Environmental Control"
    assert MANIFEST["domain"] == "Civil and construction engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {"thermodynamics", "heat-mass-transfer", "fluid-mechanics"}
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {
        "construction-engineering",
        "lab-biosafety",
        "power-systems-lab-energy",
    }
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51

    lesson_ids = set()
    guide_count = 0
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        if "Capstone Project Guide:" in lesson["title"] and lesson["reading"].startswith("assignments/"):
            guide_count += 1
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert set(module["source_ids"]) <= ALLOWED_HCEC_SOURCES
    assert guide_count == 1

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
    variants = [(q["id"], v["id"]) for q in BANK.values() for v in q.get("randomization", {}).get("variants", [])]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Every multiple_select must have at least one false distractor
    for qid, q in BANK.items():
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), qid

    # Zero unpracticed / unmapped objectives
    all_lo_ids = {lo["id"] for lo in MANIFEST["lesson_objectives"]}
    practiced_objs = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objs, sorted(all_lo_ids - practiced_objs)
    for lo in MANIFEST["lesson_objectives"]:
        assert lo["course_outcome_ids"]

    # Every unit in practice bank parses in courselab.units
    for q in BANK.values():
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])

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
    assert used_sources == ALLOWED_HCEC_SOURCES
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
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
        ),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=reg,
        ).validate(doc)

    # Disclaimers, LF line endings, zero raw E-notation, and no stray ]( in prose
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
        "pe",
        "iso-14644",
        "bsl",
        "synthetic",
    ):
        assert term in scope_text, term
    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), f"CRLF detected in {path}"
            if path.suffix in {".md", ".csv"}:
                text = path.read_text(encoding="utf-8")
                assert not raw_e.search(text), f"Raw E-notation in {path}: {raw_e.findall(text)}"


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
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
def test_data_interpretation_numeric_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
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
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            good = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            bad = {
                fs["id"]: str((fs["answer"] + 1) % len(next(f["options"] for f in item["response_fields"] if f["id"] == fs["id"])))
                for fs in item["solution_spec"]["field_specs"]
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-6:symbolic-hrv-sensible-effectiveness",
            "(T_o - T_s) / (T_o - T_r)",
            "(T_r - T_o) / (T_s - T_o)",
        ),
        (
            f"{CID}-9:symbolic-cleanroom-steady-concentration",
            "G * Q^(-1) * eta^(-1)",
            "G * eta / Q",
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
        f"{CID}-1:graph-envelope-heat-loss-vs-r-value",
        f"{CID}-7:graph-fan-power-vs-airflow-ratio",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 999) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 999) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # Lab 1: cleanroom-particle-decay
    pd = {r["run_id"]: r for r in load_csv("labs/cleanroom-particle-decay-synthetic.csv")}
    assert len(pd) == 6
    assert all(r["data_status"] == "synthetic-original" for r in pd.values())
    assert pd["P4"]["measured_conc_m3"] == ""
    for rid in ("P1", "P2", "P3", "P6"):
        r = pd[rid]
        ach = float(r["supply_flow_m3_h"]) / float(r["room_volume_m3"])
        pred = calc("cleanroom_decay_conc", [float(r["initial_conc_m3"]), ach, float(r["hepa_efficiency"]), 1.0, float(r["elapsed_min"])])
        assert float(r["measured_conc_m3"]) == pytest.approx(pred, abs=0.2), rid
    p5 = pd["P5"]
    kmix_p5 = calc("lab_k_mix", [float(p5["measured_conc_m3"]), float(p5["initial_conc_m3"]), 20.0, float(p5["hepa_efficiency"]), float(p5["elapsed_min"])])
    assert kmix_p5 == pytest.approx(0.55, abs=0.005)

    # Lab 2: blower-door-leakage
    bd = {r["run_id"]: r for r in load_csv("labs/blower-door-leakage-synthetic.csv")}
    assert len(bd) == 6
    assert all(r["data_status"] == "synthetic-original" for r in bd.values())
    assert bd["B4"]["measured_flow_m3_s"] == ""
    for rid in ("B1", "B2", "B3", "B6"):
        r = bd[rid]
        pred = calc("lab_bd_flow", [0.040, float(r["delta_P_Pa"]), 0.65])
        assert float(r["measured_flow_m3_s"]) == pytest.approx(pred, abs=0.0005), rid
    b5 = bd["B5"]
    b5_pred = calc("lab_bd_flow", [0.040, float(b5["delta_P_Pa"]), 0.65])
    assert float(b5["measured_flow_m3_s"]) > b5_pred * 1.45

    # Lab 3: thermal-envelope-uvalue
    ev = {r["run_id"]: r for r in load_csv("labs/thermal-envelope-uvalue-synthetic.csv")}
    assert len(ev) == 6
    assert all(r["data_status"] == "synthetic-original" for r in ev.values())
    assert ev["E4"]["measured_flux_W_m2"] == ""
    for rid in ("E1", "E2", "E3", "E6"):
        r = ev[rid]
        r_tot = float(r["r_base_m2K_W"]) + float(r["insulation_m"]) / float(r["insulation_k_W_mK"])
        q_pred = float(r["delta_T_K"]) / r_tot
        assert float(r["measured_flux_W_m2"]) == pytest.approx(q_pred, abs=0.005), rid
    e5 = ev["E5"]
    e5_pred = float(e5["delta_T_K"]) / (float(e5["r_base_m2K_W"]) + float(e5["insulation_m"]) / float(e5["insulation_k_W_mK"]))
    assert float(e5["measured_flux_W_m2"]) > e5_pred * 1.45


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    u_wall = float(row["u_wall_W_m2K"])
    psi = float(row["psi_bridge_W_mK"])
    l_br = float(row["bridge_length_m"])
    a_env = float(row["envelope_area_m2"])
    dt_des = float(row["delta_T_design_K"])
    vol = float(row["room_volume_m3"])
    a_floor = float(row["floor_area_m2"])
    ach = float(row["ach_1_h"])
    eta_hepa = float(row["hepa_efficiency"])
    f_byp = float(row["bypass_fraction"])
    gen = float(row["particle_gen_s"])
    dq_off = float(row["offset_flow_m3_s"])
    a_crack = float(row["crack_area_m2"])
    q_oa = float(row["oa_flow_m3_s"])
    eps_h = float(row["erv_enthalpy_eff"])
    dh_oa = float(row["delta_h_oa_kJ_kg"])
    dp_sys = float(row["system_dp_Pa"])
    eta_fan = float(row["fan_total_eff"])

    u_eff = calc("u_eff_bridge", [u_wall, psi, l_br, a_env])
    q_env = calc("q_cond_w", [u_eff, a_env, dt_des])
    q_sup = ach * vol / 3600.0
    eta_eff = (1.0 - f_byp) * eta_hepa
    c_ss = calc("cleanroom_css", [gen, q_sup, eta_eff])
    t_half = calc("cleanroom_thalf_min", [ach, eta_eff, 1.0])
    dp_room = calc("orifice_dp_pa", [dq_off, CD_ORIFICE, a_crack, RHO_AIR])
    q_mua = calc("cap_mua_kw", [RHO_AIR, q_oa, eps_h, dh_oa])
    fpi = calc("cap_fpi", [ach, vol, dp_sys, eta_fan, a_floor])

    fails: set[str] = set()
    if u_eff > 0.35 or q_env > 2500.0:
        fails.add("envelope")
    if c_ss > 3520.0 or t_half > 2.50:
        fails.add("cleanliness")
    if not (12.0 <= dp_room <= 30.0):
        fails.add("pressure")
    if q_mua > 8.00:
        fails.add("mua")
    if fpi > 35.0:
        fails.add("fpi")
    return {
        "u_eff": u_eff,
        "q_env": q_env,
        "c_ss": c_ss,
        "t_half": t_half,
        "dp_room": dp_room,
        "q_mua": q_mua,
        "fpi": fpi,
    }, fails


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_LAB_1", "R_LAB_2"}
    m1, f1 = eval_capstone(rehearsal["R_LAB_1"])
    assert m1["u_eff"] == pytest.approx(0.2400, abs=1e-4)
    assert m1["q_env"] == pytest.approx(960.0, abs=0.2)
    assert m1["c_ss"] == pytest.approx(2000.5, abs=0.5)
    assert m1["t_half"] == pytest.approx(1.733, abs=0.005)
    assert m1["dp_room"] == pytest.approx(16.51, abs=0.05)
    assert m1["q_mua"] == pytest.approx(4.050, abs=0.01)
    assert m1["fpi"] == pytest.approx(25.00, abs=0.05)
    assert f1 == set()

    m2, f2 = eval_capstone(rehearsal["R_LAB_2"])
    assert m2["u_eff"] == pytest.approx(0.2750, abs=1e-4)
    assert m2["c_ss"] == pytest.approx(4504.8, abs=0.5)
    assert m2["t_half"] == pytest.approx(2.788, abs=0.005)
    assert m2["dp_room"] == pytest.approx(18.64, abs=0.05)
    assert m2["q_mua"] == pytest.approx(18.900, abs=0.01)
    assert m2["fpi"] == pytest.approx(37.50, abs=0.05)
    assert f2 == {"cleanliness", "mua", "fpi"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_LAB_1", "P_LAB_2", "P_LAB_3", "P_LAB_4"}
    expected_fails = {
        "P_LAB_1": {"envelope", "mua"},
        "P_LAB_2": set(),
        "P_LAB_3": {"cleanliness", "pressure"},
        "P_LAB_4": {"pressure", "fpi"},
    }
    for cid, exp_fail in expected_fails.items():
        _, fails = eval_capstone(candidates[cid])
        assert fails == exp_fail, cid

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for number in ("0.2400", "960.0", "2000.5", "16.51", "4.050", "25.00", "4504.8", "18.900", "0.5075", "75.43"):
        assert number in worked, number
