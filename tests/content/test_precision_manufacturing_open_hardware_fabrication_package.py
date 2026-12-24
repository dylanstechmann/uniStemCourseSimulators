"""Precision Manufacturing, CNC Machining & Open-Hardware Fabrication 0.2.0 package validation, provenance, CSV checks, and independent recalculations."""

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
COURSE = ROOT / "content/courses/precision-manufacturing-open-hardware-fabrication"
CID = "precision-manufacturing-open-hardware-fabrication"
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

ALLOWED_PMOH_SOURCES = {
    "pmoh-mit-2-007",
    "pmoh-mit-2-007-syllabus",
    "pmoh-mit-2-75",
    "pmoh-mit-2-75-syllabus",
    "pmoh-nist-mep",
    "pmoh-nist-manufacturing",
    "pmoh-nist-spc",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "unit_cost":
        cv, ct, n = p
        return cv + ct / n
    if family == "crossover_n":
        ct1, cv1, ct2, cv2 = p
        return (ct2 - ct1) / (cv1 - cv2)
    if family == "buy_to_fly":
        l_mm, w_mm, h_mm, rho_g_cm3, m_part_g = p
        return ((l_mm * w_mm * h_mm / 1000.0) * rho_g_cm3) / m_part_g
    if family == "ashby_beam_m1":
        e_gpa, rho_g_cm3 = p
        return math.sqrt(e_gpa * 1000.0) / rho_g_cm3
    if family == "ashby_thermal_mw_m":
        k_w_mk, alpha_ppm = p
        return k_w_mk / alpha_ppm
    if family == "shear_angle_deg":
        t0, tc, alpha_deg = p
        rc = t0 / tc
        a = math.radians(alpha_deg)
        return math.degrees(math.atan((rc * math.cos(a)) / (1.0 - rc * math.sin(a))))
    if family == "shear_strain":
        phi_deg, alpha_deg = p
        phi = math.radians(phi_deg)
        a = math.radians(alpha_deg)
        return 1.0 / math.tan(phi) + math.tan(phi - a)
    if family == "friction_coeff":
        fc, ft, alpha_deg = p
        ta = math.tan(math.radians(alpha_deg))
        return (ft + fc * ta) / (fc - ft * ta)
    if family == "specific_energy_mpa":
        fc, w_mm, t0_mm = p
        return fc / (w_mm * t0_mm)
    if family == "merchant_phi_deg":
        alpha_deg, mu_f = p
        return 45.0 + 0.5 * alpha_deg - 0.5 * math.degrees(math.atan(mu_f))
    if family == "spindle_rpm":
        vc, d_mm = p
        return 1000.0 * vc / (math.pi * d_mm)
    if family == "milling_mrr_cm3_min":
        d_mm, z, vc, fz, w_mm, ap_mm = p
        n_rpm = 1000.0 * vc / (math.pi * d_mm)
        return w_mm * ap_mm * (n_rpm * z * fz) / 1000.0
    if family == "gross_power_w":
        d_mm, z, vc, fz, w_mm, ap_mm, uc_mpa, eta = p
        mrr = calc("milling_mrr_cm3_min", [d_mm, z, vc, fz, w_mm, ap_mm])
        return (uc_mpa * mrr / 60.0) / eta
    if family == "tool_deflection_um":
        d_mm, lo_mm, z, vc, fz, w_mm, ap_mm, uc_mpa, e_gpa = p
        mrr = calc("milling_mrr_cm3_min", [d_mm, z, vc, fz, w_mm, ap_mm])
        pc = uc_mpa * mrr / 60.0
        fr = 0.50 * (60.0 * pc / vc)
        deff = 0.80 * d_mm
        return (64.0 * fr * (lo_mm**3) / (3.0 * math.pi * (e_gpa * 1000.0) * (deff**4))) * 1000.0
    if family == "chip_thin_hmax_mm":
        fz, w_mm, d_mm = p
        r = w_mm / d_mm
        return 2.0 * fz * math.sqrt(r * (1.0 - r))
    if family == "taylor_life_min":
        c_val, v_val, n_exp = p
        return (c_val / v_val) ** (1.0 / n_exp)
    if family == "turning_ra_um":
        f_mm, r_mm = p
        return ((f_mm**2) / (32.0 * r_mm)) * 1000.0
    if family == "ball_scallop_um":
        s_mm, rb_mm = p
        return ((s_mm**2) / (8.0 * rb_mm)) * 1000.0
    if family == "gilbert_vopt":
        c_val, n_exp, tc, ce, co = p
        t_opt = ((1.0 - n_exp) / n_exp) * (tc + ce / co)
        return c_val / (t_opt**n_exp)
    if family == "gilbert_vmax":
        c_val, n_exp, tc = p
        t_max = ((1.0 - n_exp) / n_exp) * tc
        return c_val / (t_max**n_exp)
    if family == "fdm_flow_mm3_s":
        wb, hl, vp = p
        return wb * hl * vp
    if family == "am_warp_mm":
        alpha_ppm, dt_k, l_mm, h_mm = p
        return (alpha_ppm * 1e-6) * dt_k * (l_mm**2) / (8.0 * h_mm)
    if family == "sla_cure_um":
        dp_um, emax, ec = p
        return dp_um * math.log(emax / ec)
    if family == "lpbf_ev_j_mm3":
        power_w, vs, hs, tl = p
        return power_w / (vs * hs * tl)
    if family == "staircase_um":
        hl_mm, theta_deg = p
        return hl_mm * math.cos(math.radians(theta_deg)) * 1000.0
    if family == "flat_pattern_mm":
        l1, l2, theta_deg, ri_mm, k_fac, t_mm = p
        ba = math.radians(theta_deg) * (ri_mm + k_fac * t_mm)
        bd = 2.0 * (ri_mm + t_mm) * math.tan(math.radians(theta_deg) / 2.0) - ba
        return l1 + l2 - bd
    if family == "springback_deg":
        theta_deg, sy_mpa, ri_mm, t_mm, e_gpa, nu = p
        e_prime = (e_gpa * 1000.0) / (1.0 - nu**2)
        return theta_deg * (3.0 * sy_mpa * (ri_mm + 0.5 * t_mm)) / (e_prime * t_mm)
    if family == "vdie_force_kn":
        kbf, uts_mpa, w_mm, t_mm, wd_mm = p
        return (kbf * uts_mpa * w_mm * (t_mm**2) / wd_mm) / 1000.0
    if family == "mold_cavity_mm":
        l_part, s_frac = p
        return l_part / (1.0 - s_frac)
    if family == "chvorinov_min":
        bm, vol_cm3, area_cm2 = p
        return bm * ((vol_cm3 / area_cm2) ** 2)
    if family == "hertz_p0_mpa":
        pn_n, r_mm, e_gpa, nu = p
        e_star = (e_gpa * 1000.0) / (2.0 * (1.0 - nu**2))
        a = (3.0 * pn_n * r_mm / (4.0 * e_star)) ** (1.0 / 3.0)
        return 3.0 * pn_n / (2.0 * math.pi * (a**2))
    if family == "flexure_kx_n_mm":
        nb, e_gpa, bf_mm, tf_mm, lf_mm = p
        return nb * (e_gpa * 1000.0) * bf_mm * (tf_mm**3) / (lf_mm**3)
    if family == "flexure_sigma_mpa":
        e_gpa, tf_mm, dx_mm, lf_mm = p
        return 3.0 * (e_gpa * 1000.0) * tf_mm * dx_mm / (lf_mm**2)
    if family == "flexure_fn_hz":
        kx_n_mm, m_kg = p
        return (1.0 / (2.0 * math.pi)) * math.sqrt((kx_n_mm * 1000.0) / m_kg)
    if family == "flexure_arc_um":
        dx_mm, lf_mm = p
        return (3.0 * (dx_mm**2) / (5.0 * lf_mm)) * 1000.0
    if family == "abbe_um":
        l_mm, theta_urad = p
        return l_mm * theta_urad * 1e-3
    if family == "cosine_um":
        l_mm, psi_rad = p
        return 0.5 * l_mm * (psi_rad**2) * 1000.0
    if family == "thermal_loop_um":
        a1, l1_mm, a2, l2_mm, dt_k = p
        return (a1 * l1_mm - a2 * l2_mm) * dt_k * 1e-3
    if family == "thermal_tau_min":
        m_kg, cp, h_conv, area_m2 = p
        return (m_kg * cp / (h_conv * area_m2)) / 60.0
    if family == "athermal_len_mm":
        l1_mm, a1, a2 = p
        return l1_mm * (a1 / a2)
    if family == "mmc_total_pos_mm":
        t_pos, d_act, d_mmc = p
        return t_pos + abs(d_act - d_mmc)
    if family == "fixed_fastener_tol_mm":
        h_min, f_max = p
        return 0.5 * (h_min - f_max)
    if family == "stack_wc_min_mm":
        g0, tols = p
        return g0 - sum(tols)
    if family == "stack_rss_tol_mm":
        return math.sqrt(sum(t**2 for t in p[0]))
    if family == "stack_z_clear":
        g0, tols = p
        return 3.0 * g0 / math.sqrt(sum(t**2 for t in tols))
    if family == "gum_tur":
        band_um, ua_um, ub_um = p
        return band_um / (4.0 * math.sqrt(ua_um**2 + ub_um**2))
    if family == "grr_pct":
        s_rep, s_repro, band_um = p
        return 100.0 * (6.0 * math.sqrt(s_rep**2 + s_repro**2)) / band_um
    if family == "spc_ucl_xbar":
        xbb, a2, rbar = p
        return xbb + a2 * rbar
    if family == "spc_cpk":
        tol_um, dmu_um, sigma_um = p
        return (tol_um - abs(dmu_um)) / (3.0 * sigma_um)
    if family == "spc_sigma_w_um":
        rbar_mm, d2 = p
        return (rbar_mm / d2) * 1000.0
    if family == "oh_unit_cost":
        cfix, n_batch, cvar, y_frac = p
        return cfix / n_batch + cvar / y_frac
    if family == "oh_fcost":
        pbuy, cfix, n_batch, cvar, y_frac = p
        return pbuy / calc("oh_unit_cost", [cfix, n_batch, cvar, y_frac])
    if family == "oh_breakeven":
        cfix, pbuy, cvar, y_frac = p
        return cfix / (pbuy - cvar / y_frac)
    if family == "oh_fixture_payback":
        cfix, dt_h, rate_h = p
        return cfix / (dt_h * rate_h)
    if family == "clamp_force_kn":
        sf, ft_n, mu_c = p
        return (sf * ft_n / mu_c) / 1000.0
    if family == "wall_bow_um":
        fc_n, l_mm, e_gpa, h_mm, t_mm = p
        i_mm4 = h_mm * (t_mm**3) / 12.0
        return (fc_n * (l_mm**3) / (48.0 * (e_gpa * 1000.0) * i_mm4)) * 1000.0
    if family == "series_k_eff":
        return 1.0 / sum(1.0 / k for k in p)
    if family == "tlusty_blim_mm":
        k_n_mm, zeta, ks_mpa = p
        return 2.0 * k_n_mm * zeta * (1.0 + zeta) / ks_mpa
    if family == "tooth_pass_hz":
        n_rpm, z = p
        return n_rpm * z / 60.0
    if family == "rss_quad_um":
        return math.sqrt(sum(u**2 for u in p))
    if family == "var_share_pct":
        u_target, all_u = p
        return 100.0 * (u_target**2) / sum(u**2 for u in all_u)
    if family == "capstone_sf":
        sy, e_gpa, tf, dx, lf = p
        return sy / calc("flexure_sigma_mpa", [e_gpa, tf, dx, lf])
    if family == "case_m2_um":
        theta_urad, l_abbe, alpha_ppm, x_mm, dt_k = p
        return (theta_urad * l_abbe + alpha_ppm * x_mm * dt_k) * 1e-3
    if family == "case_snr":
        e1, e2, sigma = p
        return abs(e2 - e1) / sigma
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:batch-crossover-n", "crossover_n", [300.0, 45.0, 18300.0, 9.0]),
    (f"{CID}-1:unit-cost-cnc-batch", "unit_cost", [45.0, 300.0, 20.0]),
    (f"{CID}-1:buy-to-fly-plate", "buy_to_fly", [120.0, 80.0, 25.0, 2.70, 162.0]),
    (f"{CID}-1:ashby-beam-index", "ashby_beam_m1", [69.0, 2.70]),
    (f"{CID}-2:orthogonal-shear-angle", "shear_angle_deg", [0.200, 0.400, 10.0]),
    (f"{CID}-2:orthogonal-shear-strain", "shear_strain", [28.34, 10.0]),
    (f"{CID}-2:rake-friction-coeff", "friction_coeff", [960.0, 420.0, 10.0]),
    (f"{CID}-2:specific-cutting-energy", "specific_energy_mpa", [960.0, 3.00, 0.200]),
    (f"{CID}-3:cnc-milling-mrr", "milling_mrr_cm3_min", [10.0, 3, 220.0, 0.050, 4.0, 3.0]),
    (f"{CID}-3:cnc-spindle-rpm", "spindle_rpm", [240.0, 12.0]),
    (f"{CID}-3:cnc-gross-power", "gross_power_w", [10.0, 3, 220.0, 0.060, 5.0, 4.0, 720.0, 0.80]),
    (f"{CID}-3:endmill-deflection-stickout", "tool_deflection_um", [10.0, 50.0, 3, 220.0, 0.050, 4.0, 3.0, 720.0, 600.0]),
    (f"{CID}-4:taylor-tool-life", "taylor_life_min", [300.0, 180.0, 0.25]),
    (f"{CID}-4:turning-ideal-ra", "turning_ra_um", [0.20, 0.80]),
    (f"{CID}-4:ballmill-scallop-height", "ball_scallop_um", [0.40, 4.00]),
    (f"{CID}-4:gilbert-min-cost-speed", "gilbert_vopt", [300.0, 0.25, 2.00, 6.00, 1.50]),
    (f"{CID}-5:am-thermal-warp", "am_warp_mm", [85.0, 70.0, 120.0, 8.0]),
    (f"{CID}-5:fdm-extrusion-flow", "fdm_flow_mm3_s", [0.45, 0.20, 60.0]),
    (f"{CID}-5:sla-jacobs-cure", "sla_cure_um", [120.0, 35.0, 10.0]),
    (f"{CID}-5:lpbf-energy-density", "lpbf_ev_j_mm3", [200.0, 800.0, 0.10, 0.040]),
    (f"{CID}-6:sheet-flat-pattern", "flat_pattern_mm", [40.0, 60.0, 90.0, 3.00, 0.40, 2.00]),
    (f"{CID}-6:sheet-springback-angle", "springback_deg", [90.0, 193.0, 3.00, 2.00, 70.3, 0.33]),
    (f"{CID}-6:vdie-bending-force", "vdie_force_kn", [1.33, 228.0, 100.0, 2.00, 16.0]),
    (f"{CID}-6:mold-cavity-shrinkage", "mold_cavity_mm", [80.00, 0.020]),
    (f"{CID}-7:flexure-stiffness-kx", "flexure_kx_n_mm", [4, 69.0, 12.0, 1.00, 40.0]),
    (f"{CID}-7:flexure-peak-stress", "flexure_sigma_mpa", [69.0, 1.00, 0.80, 40.0]),
    (f"{CID}-7:flexure-natural-freq", "flexure_fn_hz", [51.75, 0.150]),
    (f"{CID}-7:hertz-contact-pressure", "hertz_p0_mpa", [21.21, 6.00, 210.0, 0.30]),
    (f"{CID}-8:abbe-positioning-error", "abbe_um", [120.0, 80.0]),
    (f"{CID}-8:cosine-alignment-error", "cosine_um", [200.0, 0.0050]),
    (f"{CID}-8:differential-thermal-loop", "thermal_loop_um", [23.6, 250.0, 11.6, 250.0, 5.0]),
    (f"{CID}-8:frame-thermal-tau", "thermal_tau_min", [45.0, 460.0, 10.0, 0.80]),
    (f"{CID}-9:mmc-bonus-position", "mmc_total_pos_mm", [0.50, 6.65, 6.50]),
    (f"{CID}-9:fixed-fastener-allocation", "fixed_fastener_tol_mm", [6.50, 6.00]),
    (f"{CID}-9:stackup-worst-case-min", "stack_wc_min_mm", [0.250, [0.08, 0.05, 0.04, 0.03]]),
    (f"{CID}-9:stackup-rss-half-tol", "stack_rss_tol_mm", [[0.08, 0.05, 0.04, 0.03]]),
    (f"{CID}-10:metrology-tur", "gum_tur", [50.0, 0.80, 1.50]),
    (f"{CID}-10:gage-rr-tolerance-pct", "grr_pct", [0.60, 0.80, 50.0]),
    (f"{CID}-10:spc-ucl-xbar", "spc_ucl_xbar", [20.0000, 0.577, 0.0140]),
    (f"{CID}-10:spc-cpk-shifted", "spc_cpk", [25.0, 16.0, 6.02]),
    (f"{CID}-11:oh-amortized-unit-cost", "oh_unit_cost", [1200.0, 12.0, 180.0, 0.90]),
    (f"{CID}-11:oh-cost-reduction-fold", "oh_fcost", [1200.0, 1200.0, 12.0, 180.0, 0.90]),
    (f"{CID}-11:oh-breakeven-units", "oh_breakeven", [1200.0, 1200.0, 180.0, 0.90]),
    (f"{CID}-11:oh-fixture-payback", "oh_fixture_payback", [360.0, 0.45, 40.0]),
    (f"{CID}-12:fixture-clamp-force", "clamp_force_kn", [2.50, 360.0, 0.30]),
    (f"{CID}-12:vise-wall-bow", "wall_bow_um", [600.0, 80.0, 69.0, 30.0, 6.0]),
    (f"{CID}-12:series-loop-stiffness", "series_k_eff", [30.0, 12.0, 20.0]),
    (f"{CID}-12:tlusty-chatter-limit", "tlusty_blim_mm", [25000.0, 0.040, 750.0]),
    (f"{CID}-13:lab-c3-power", "gross_power_w", [12.0, 4, 240.0, 0.050, 6.0, 4.0, 720.0, 0.80]),
    (f"{CID}-13:lab-t4-taylor-predict", "taylor_life_min", [300.0, 160.0, 0.25]),
    (f"{CID}-14:budget-combined-uc", "rss_quad_um", [6.00, 8.00, 3.00, 2.00]),
    (f"{CID}-14:budget-cmm-tur-check", "gum_tur", [120.0, 2.00, 0.0]),
    (f"{CID}-15:capstone-rstage1-rss", "rss_quad_um", [4.80, 5.52, 0.8902, 2.50]),
    (f"{CID}-15:capstone-rstage2-sf", "capstone_sf", [276.0, 69.0, 1.40, 0.80, 30.0]),
    (f"{CID}-16:synthesis-stickout-perturb", "tool_deflection_um", [10.0, 30.0, 3, 220.0, 0.050, 4.0, 3.0, 720.0, 600.0]),
    (f"{CID}-16:synthesis-blade-undercut-kx", "flexure_kx_n_mm", [4, 69.0, 12.0, 1.15, 40.0]),
    (f"{CID}-17:case-m2-short-travel", "case_m2_um", [60.0, 200.0, 12.0, 20.0, 5.0]),
    (f"{CID}-17:case-m2-cold-probe", "case_m2_um", [60.0, 200.0, 12.0, 200.0, 0.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:batch-crossover-n", "q-02", "crossover_n", [400.0, 52.0, 14800.0, 12.0]),
    (f"{CID}-2:orthogonal-shear-angle", "q-02", "shear_angle_deg", [0.180, 0.300, 15.0]),
    (f"{CID}-3:cnc-milling-mrr", "q-02", "milling_mrr_cm3_min", [12.0, 4, 240.0, 0.050, 6.0, 4.0]),
    (f"{CID}-4:taylor-tool-life", "q-02", "taylor_life_min", [300.0, 120.0, 0.25]),
    (f"{CID}-5:am-thermal-warp", "q-02", "am_warp_mm", [85.0, 25.0, 120.0, 8.0]),
    (f"{CID}-6:sheet-flat-pattern", "q-02", "flat_pattern_mm", [35.0, 55.0, 90.0, 2.00, 0.38, 1.50]),
    (f"{CID}-7:flexure-stiffness-kx", "q-02", "flexure_kx_n_mm", [4, 69.0, 12.0, 1.00, 45.0]),
    (f"{CID}-8:abbe-positioning-error", "q-02", "abbe_um", [160.0, 65.0]),
    (f"{CID}-9:mmc-bonus-position", "q-02", "mmc_total_pos_mm", [0.40, 8.58, 8.40]),
    (f"{CID}-10:metrology-tur", "q-02", "gum_tur", [40.0, 0.60, 0.80]),
    (f"{CID}-11:oh-amortized-unit-cost", "q-02", "oh_unit_cost", [1350.0, 15.0, 190.0, 0.92]),
    (f"{CID}-12:fixture-clamp-force", "q-02", "clamp_force_kn", [2.50, 280.0, 0.20]),
    (f"{CID}-13:lab-c3-power", "q-02", "gross_power_w", [8.0, 3, 200.0, 0.045, 3.0, 3.0, 720.0, 0.80]),
    (f"{CID}-14:budget-combined-uc", "q-02", "rss_quad_um", [6.00, 4.00, 3.00, 2.00]),
    (f"{CID}-15:capstone-rstage1-rss", "q-02", "rss_quad_um", [3.75, 4.60, 0.8122, 2.50]),
    (f"{CID}-16:synthesis-stickout-perturb", "q-02", "tool_deflection_um", [10.0, 35.0, 3, 220.0, 0.050, 4.0, 3.0, 720.0, 600.0]),
    (f"{CID}-17:case-m2-short-travel", "q-02", "case_m2_um", [60.0, 200.0, 12.0, 300.0, 8.0]),
]

DI_CASES = [
    (f"{CID}-1:thermal-ashby-screen", "mth_304", "ashby_thermal_mw_m", [16.2, 17.3]),
    (f"{CID}-2:merchant-angle-audit", "phi_merchant", "merchant_phi_deg", [10.0, 0.6651]),
    (f"{CID}-3:radial-chip-thinning-check", "h_max_mm", "chip_thin_hmax_mm", [0.050, 1.00, 10.0]),
    (f"{CID}-4:gilbert-vmax-window", "v_max_m_min", "gilbert_vmax", [300.0, 0.25, 2.00]),
    (f"{CID}-5:am-staircase-anisotropy", "stair_um", "staircase_um", [0.200, 30.0]),
    (f"{CID}-6:chvorinov-riser-audit", "ts_plate_min", "chvorinov_min", [2.50, 200.0, 280.0]),
    (f"{CID}-7:flexure-arc-and-constraint", "arc_error_um", "flexure_arc_um", [0.80, 40.0]),
    (f"{CID}-8:athermal-loop-matching", "steel_len_mm", "athermal_len_mm", [120.0, 23.6, 11.6]),
    (f"{CID}-9:stackup-yield-and-correlation", "z_clear", "stack_z_clear", [0.250, [0.08, 0.05, 0.04, 0.03]]),
    (f"{CID}-10:spc-cp-vs-cpk-diagnosis", "sigma_w_um", "spc_sigma_w_um", [0.0140, 2.326]),
    (f"{CID}-11:oh-yield-collapse-audit", "cunit_low_y", "oh_unit_cost", [1200.0, 12.0, 180.0, 0.50]),
    (f"{CID}-12:stability-lobe-toothpass", "ftp_hz", "tooth_pass_hz", [12000.0, 3]),
    (f"{CID}-13:lab-c5-chatter-reconcile", "pm_rigid_c5", "gross_power_w", [8.0, 3, 180.0, 0.050, 4.0, 10.0, 720.0, 0.80]),
    (f"{CID}-14:budget-variance-share", "th_share_pct", "var_share_pct", [8.00, [6.00, 8.00, 3.00, 2.00]]),
    (f"{CID}-15:capstone-pstage1-audit", "pstage1_dtool", "tool_deflection_um", [8.0, 52.0, 3, 220.0, 0.080, 6.0, 5.0, 720.0, 600.0]),
    (f"{CID}-16:synthesis-pstage1-rescue-rss", "eps_rss_fixed", "rss_quad_um", [3.50, 4.60, 7.404, 2.50]),
    (f"{CID}-17:case-probe-snr", "snr_short", "case_snr", [2.40, 13.20, 1.50]),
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
    assert MANIFEST["title"] == "Precision Manufacturing, CNC Machining & Open-Hardware Fabrication"
    assert MANIFEST["domain"] == "Materials and manufacturing engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {
        "mechanics-of-materials",
        "materials-science",
        "mechanical-design",
    }
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {
        "materials-engineering-fabrication",
        "statistics",
    }
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51

    lesson_ids = set()
    guide_found = False
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        if lesson["reading"].startswith("assignments/") and "Capstone Project Guide:" in lesson["title"]:
            guide_found = True
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert set(module["source_ids"]) <= ALLOWED_PMOH_SOURCES
    assert guide_found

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
        "numeric": 58,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 17,
        "structured": 5,
    }
    variants = [(q["id"], v["id"]) for q in BANK.values() for v in q.get("randomization", {}).get("variants", [])]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Every multiple_select must have at least one false distractor
    for q in BANK.values():
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]

    # Zero unpracticed / unmapped objectives
    all_lo_ids = {lo["id"] for lo in MANIFEST["lesson_objectives"]}
    practiced_objs = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objs, sorted(all_lo_ids - practiced_objs)
    for lo in MANIFEST["lesson_objectives"]:
        assert lo["course_outcome_ids"]

    # Every unit parses in courselab.units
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
    assert used_sources == ALLOWED_PMOH_SOURCES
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

    # Disclaimers, zero raw E-notation, LF-only, and forbidden-claim checks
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
        "machine-safety authorization",
        "production release approval",
        "structural sign-off",
        "synthetic",
    ):
        assert term in scope_text, term
    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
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
        (f"{CID}-3:symbolic-milling-mrr", "v_f * d * w", "w * d / v_f"),
        (f"{CID}-4:symbolic-turning-ra", "(f^2) / (32 * r)", "f**2 / (8 * r)"),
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
        f"{CID}-8:graph-abbe-error-vs-offset",
        f"{CID}-8:graph-thermal-drift-vs-delta-t",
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
    # Lab 1: CNC milling power & deflection
    cnc = {r["run_id"]: r for r in load_csv("labs/cnc-milling-power-deflection-synthetic.csv")}
    assert len(cnc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cnc.values())
    assert cnc["C4"]["measured_power_W"] == "" and cnc["C4"]["wall_taper_um"] == ""
    for rid in ("C1", "C2", "C3", "C6"):
        r = cnc[rid]
        pm = calc(
            "gross_power_w",
            [
                float(r["cutter_diam_mm"]),
                int(r["flutes_z"]),
                float(r["cutting_speed_m_min"]),
                float(r["chip_load_mm_tooth"]),
                float(r["radial_width_mm"]),
                float(r["axial_depth_mm"]),
                float(r["specific_energy_MPa"]),
                float(r["spindle_eff"]),
            ],
        )
        dt = calc(
            "tool_deflection_um",
            [
                float(r["cutter_diam_mm"]),
                float(r["stickout_mm"]),
                int(r["flutes_z"]),
                float(r["cutting_speed_m_min"]),
                float(r["chip_load_mm_tooth"]),
                float(r["radial_width_mm"]),
                float(r["axial_depth_mm"]),
                float(r["specific_energy_MPa"]),
                600.0,
            ],
        )
        assert float(r["measured_power_W"]) == pytest.approx(pm, abs=0.2), rid
        assert float(r["wall_taper_um"]) == pytest.approx(dt, abs=0.02), rid
    c5 = cnc["C5"]
    pm_c5_rigid = calc("gross_power_w", [8.0, 3, 180.0, 0.050, 4.0, 10.0, 720.0, 0.80])
    assert float(c5["measured_power_W"]) > pm_c5_rigid * 1.40
    assert float(c5["wall_taper_um"]) > 200.0

    # Lab 2: Taylor tool life & roughness
    tl = {r["run_id"]: r for r in load_csv("labs/taylor-tool-life-roughness-synthetic.csv")}
    assert len(tl) == 6
    assert all(r["data_status"] == "synthetic-original" for r in tl.values())
    assert tl["T4"]["tool_life_min"] == "" and tl["T4"]["measured_Ra_um"] == ""
    for rid in ("T1", "T2", "T3", "T5"):
        r = tl[rid]
        t_pred = calc("taylor_life_min", [300.0, float(r["cutting_speed_m_min"]), 0.25])
        ra_pred = calc("turning_ra_um", [float(r["feed_mm_rev"]), float(r["nose_radius_mm"])])
        assert float(r["tool_life_min"]) == pytest.approx(t_pred, abs=0.02), rid
        assert float(r["measured_Ra_um"]) == pytest.approx(ra_pred, abs=0.005), rid
    t6 = tl["T6"]
    assert float(t6["tool_life_min"]) < 50.0
    assert float(t6["measured_Ra_um"]) > 3.0 * calc("turning_ra_um", [0.16, 0.80])

    # Lab 3: CMM SPC bore metrology
    spc = {r["subgroup_id"]: r for r in load_csv("labs/cmm-spc-bore-metrology-synthetic.csv")}
    assert len(spc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in spc.values())
    assert spc["S4"]["xbar_mm"] == "" and spc["S4"]["range_R_mm"] == ""
    base = [spc[sid] for sid in ("S1", "S2", "S3", "S5")]
    xbb = sum(float(r["xbar_mm"]) for r in base) / len(base)
    rbar = sum(float(r["range_R_mm"]) for r in base) / len(base)
    ucl_x = calc("spc_ucl_xbar", [xbb, 0.577, rbar])
    assert xbb == pytest.approx(20.0000, abs=1e-5)
    assert rbar == pytest.approx(0.0140, abs=1e-5)
    assert float(spc["S6"]["xbar_mm"]) > ucl_x
    assert float(spc["S6"]["range_R_mm"]) < 2.114 * rbar


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    d_mm = float(row["cutter_diam_mm"])
    lo_mm = float(row["stickout_mm"])
    z = int(row["flutes_z"])
    vc = float(row["cutting_speed_m_min"])
    fz = float(row["chip_load_mm_tooth"])
    w = float(row["radial_width_mm"])
    ap = float(row["axial_depth_mm"])
    uc = float(row["specific_energy_MPa"])
    eta = float(row["spindle_eff"])
    pm = calc("gross_power_w", [d_mm, z, vc, fz, w, ap, uc, eta])
    dtool = calc("tool_deflection_um", [d_mm, lo_mm, z, vc, fz, w, ap, uc, 600.0])
    sf = calc(
        "capstone_sf",
        [
            float(row["alloy_sy_MPa"]),
            float(row["alloy_E_GPa"]),
            float(row["blade_thick_mm"]),
            float(row["req_stroke_mm"]),
            float(row["blade_length_mm"]),
        ],
    )
    abbe = calc("abbe_um", [float(row["abbe_offset_mm"]), float(row["pitch_err_urad"])])
    th = float(row["delta_cte_ppm_K"]) * float(row["thermal_loop_mm"]) * float(row["delta_T_K"]) * 1e-3
    rss = calc("rss_quad_um", [abbe, th, dtool, float(row["cmm_u_um"])])
    cpk = calc("spc_cpk", [float(row["bore_tol_um"]), float(row["bore_mean_shift_um"]), float(row["bore_sigma_um"])])
    fcost = calc(
        "oh_fcost",
        [
            float(row["buy_price_CU"]),
            float(row["fixed_cost_CU"]),
            float(row["batch_N"]),
            float(row["var_cost_CU"]),
            float(row["yield_frac"]),
        ],
    )
    fails = set()
    if pm > 1500.0 or dtool > 15.0:
        fails.add("machining")
    if sf < 2.00:
        fails.add("flexure")
    if rss > 25.0:
        fails.add("error_budget")
    if cpk < 1.33:
        fails.add("capability")
    if fcost < 3.00:
        fails.add("cost")
    return {"Pm": pm, "dtool": dtool, "sf": sf, "rss": rss, "cpk": cpk, "fcost": fcost}, fails


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_STAGE_1", "R_STAGE_2"}
    m1, f1 = eval_capstone(rehearsal["R_STAGE_1"])
    assert m1["Pm"] == pytest.approx(189.08, abs=0.1)
    assert m1["dtool"] == pytest.approx(0.89, abs=0.02)
    assert m1["sf"] == pytest.approx(2.667, abs=0.005)
    assert m1["rss"] == pytest.approx(7.78, abs=0.02)
    assert m1["cpk"] == pytest.approx(1.630, abs=0.005)
    assert m1["fcost"] == pytest.approx(4.00, abs=0.02)
    assert f1 == set()

    m2, f2 = eval_capstone(rehearsal["R_STAGE_2"])
    assert m2["sf"] == pytest.approx(1.071, abs=0.005)
    assert m2["rss"] == pytest.approx(31.71, abs=0.05)
    assert m2["cpk"] == pytest.approx(0.867, abs=0.005)
    assert f2 == {"flexure", "error_budget", "capability"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_STAGE_1", "P_STAGE_2", "P_STAGE_3", "P_STAGE_4"}
    expected_fails = {
        "P_STAGE_1": {"machining", "error_budget"},
        "P_STAGE_2": set(),
        "P_STAGE_3": {"flexure", "capability", "cost"},
        "P_STAGE_4": {"error_budget", "cost"},
    }
    for cid, exp_fail in expected_fails.items():
        _, fails = eval_capstone(candidates[cid])
        assert fails == exp_fail, cid

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for number in ("189.08", "2.667", "7.78", "1.630", "4.00", "31.71", "97.82", "98.03", "6.49", "27.36"):
        assert number in worked, number
