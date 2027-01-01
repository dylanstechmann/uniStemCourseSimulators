"""Metallurgy and Materials Processing 0.1.0 package validation, provenance, independent
recalculations, CSV dossier screening, structured-rubric grading and strict non-operational scope tests."""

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
CID = "metallurgy-materials-processing"
COURSE = ROOT / "content/courses" / CID
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]
}

VETTED_SOURCE_IDS = {
    "mmp-mit-3-091",
    "mmp-mit-3-012",
    "mmp-mit-3-032",
    "mmp-mit-3-37",
    "mmp-nist-mml",
    "mmp-doe-material-science",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_dossier_row(row):
    """Five-link synthetic alloy and process screening for one candidate row."""
    c = float(row["C_wt"])
    mn = float(row["Mn_wt"])
    ni = float(row["Ni_wt"])
    cr = float(row["Cr_wt"])
    mo = float(row["Mo_wt"])
    vv = float(row["V_wt"])
    cu = float(row["Cu_wt"])
    ce = c + mn / 6.0 + (cr + mo + vv) / 5.0 + (ni + cu) / 15.0
    ms = 539.0 - 423.0 * c - 30.4 * mn - 17.7 * ni - 12.1 * cr - 7.5 * mo
    di = 40.0 + 400.0 * (ce - 0.20)
    section = float(row["section_mm"])
    severity = float(row["quench_severity"])
    d_req = section / severity
    temper_c = float(row["temper_C"])
    temper_h = float(row["temper_h"])
    p_hj = (temper_c + 273.15) * (20.0 + math.log10(temper_h))
    hv = 1250.0 - 0.05 * p_hj
    hb = hv / 1.05
    uts = 3.45 * hb
    sigma = float(row["service_stress_MPa"])
    d_sigma = float(row["delta_sigma_MPa"])
    a0 = float(row["a0_mm"])
    k_ic = float(row["K_IC"])
    y_factor = float(row["Y_factor"])
    paris_c = float(row["paris_C_per_1e13"]) * 1e-13
    sigma_max = sigma + d_sigma / 2.0
    a_c = (k_ic / (y_factor * sigma_max)) ** 2 / math.pi * 1000.0
    life = 0.0
    if a_c > a0:
        life = 2.0 * (math.sqrt(a_c * 1e-3) - math.sqrt(a0 * 1e-3)) / (
            paris_c * (y_factor * d_sigma * math.sqrt(math.pi)) ** 3
        )
    t_service = float(row["service_T_K"])
    lm_stress = float(row["lm_stress_MPa"])
    p_lm = 21000.0 - 5.0 * lm_stress
    t_rupture = 10.0 ** (p_lm / t_service - 20.0)
    kp = float(row["kp_um2_h"])
    ox_allow = float(row["oxidation_allow_um"])
    x_ox = math.sqrt(kp * 20000.0)
    volume = float(row["volume_cm3"])
    density = float(row["density_g_cm3"])
    price = float(row["price_CU_kg"])
    batch_cost = float(row["ht_batch_CU"])
    batch_n = float(row["batch_size"])
    budget = float(row["budget_CU"])
    mass = volume * density / 1000.0
    c_material = mass * price
    c_process = batch_cost / batch_n
    c_unit = c_material + c_process
    fails = set()
    if not (0.30 <= ce <= 0.55) or ms < 250.0 or di < d_req:
        fails.add("composition")
    if not (900.0 <= uts <= 1250.0):
        fails.add("tempering")
    if a_c <= a0 or life < 100000.0:
        fails.add("fatigue")
    if t_rupture < 20000.0 or x_ox > ox_allow:
        fails.add("creep_oxidation")
    if c_unit > budget:
        fails.add("cost")
    return {
        "CE": ce, "Ms": ms, "DI": di, "D_req": d_req, "P_hj": p_hj, "HV": hv, "HB": hb, "UTS": uts,
        "a_c": a_c, "life": life, "P_lm": p_lm, "t_rupture": t_rupture, "x_ox": x_ox, "mass": mass,
        "C_material": c_material, "C_process": c_process, "C_unit": c_unit,
    }, fails

def calc(family: str, p: list) -> float:
    """Recompute each authored numerical answer from its documented formula."""
    if family == "density_fcc":
        n, A, a_nm = p
        return n * A / ((a_nm * 1e-7) ** 3 * 6.02214076e23)
    if family == "planar_density_100":
        (a_nm,) = p
        return 2.0 / (a_nm ** 2)
    if family == "dislocation_density":
        L_m, V_m3 = p
        return L_m / V_m3
    if family == "schmid_resolved":
        sigma, phi_deg, lam_deg = p
        return sigma * math.cos(math.radians(phi_deg)) * math.cos(math.radians(lam_deg))
    if family == "burgers_fcc":
        (a_nm,) = p
        return a_nm / math.sqrt(2.0)
    if family == "misfit_pct":
        r_s, r_h = p
        return 100.0 * abs(r_s - r_h) / r_h
    if family == "vacancy_1e6":
        Qv_ev, T = p
        return math.exp(-(Qv_ev * 96485.33212) / (8.314462618 * T)) * 1e6
    if family == "lever_alpha_pct":
        C0, Ca, Cb = p
        return 100.0 * (Cb - C0) / (Cb - Ca)
    if family == "lever_liquid_pct":
        C0, Cs, Cl = p
        return 100.0 * (C0 - Cs) / (Cl - Cs)
    if family == "inverse_lever_c0":
        Ca, Cb, f = p
        return Ca + f * (Cb - Ca)
    if family == "phase_rule_f":
        C, P = p
        return C - P + 1
    if family == "lever_beta_pct":
        C0, Ca, Cb = p
        return 100.0 * (C0 - Ca) / (Cb - Ca)
    if family == "arrhenius_log10_d":
        D0, Q, T = p
        return math.log10(D0 * math.exp(-Q / (8.314462618 * T)))
    if family == "fick_flux":
        D, dC, dx_m = p
        return D * dC / dx_m
    if family == "carburized_c":
        Cs, C0, x_m, D, t_s = p
        return Cs - (Cs - C0) * math.erf(x_m / (2.0 * math.sqrt(D * t_s)))
    if family == "diffusion_time_h":
        x_m, D = p
        return x_m ** 2 / D / 3600.0
    if family == "arrhenius_d_ratio":
        Q, T1, T2 = p
        return math.exp(-Q / 8.314462618 * (1.0 / T1 - 1.0 / T2))
    if family == "critical_radius_nm":
        gamma, dGv = p
        return 2.0 * gamma / dGv * 1e9
    if family == "nucleation_barrier_1e18":
        gamma, dGv = p
        return 16.0 * math.pi * gamma ** 3 / (3.0 * dGv ** 2) * 1e18
    if family == "hetero_factor":
        (theta_deg,) = p
        return (2.0 + math.cos(math.radians(theta_deg))) * (1.0 - math.cos(math.radians(theta_deg))) ** 2 / 4.0
    if family == "jmak_fraction":
        k, n, t = p
        return 1.0 - math.exp(-k * t ** n)
    if family == "grain_growth_um":
        d0_um, k, t = p
        return math.sqrt(d0_um ** 2 + k * t)
    if family == "hall_petch":
        sigma0, k, d_um = p
        return sigma0 + k / math.sqrt(d_um)
    if family == "proeutectoid_ferrite_pct":
        (C0,) = p
        return 100.0 * (0.76 - C0) / (0.76 - 0.022)
    if family == "cementite_pct":
        (C0,) = p
        return 100.0 * (C0 - 0.022) / (6.70 - 0.022)
    if family == "pearlite_spacing_nm":
        gamma, Te, dHv, dT = p
        return 2.0 * gamma * Te / (dHv * dT) * 1e9
    if family == "cooling_rate_at":
        Tq, Tinf, tau_s = p
        return (Tq - Tinf) / tau_s
    if family == "ms_temp":
        C, Mn, Ni, Cr, Mo = p
        return 539.0 - 423.0 * C - 30.4 * Mn - 17.7 * Ni - 12.1 * Cr - 7.5 * Mo
    if family == "martensite_pct":
        Ms, Tq = p
        return 100.0 * (1.0 - math.exp(-0.011 * (Ms - Tq)))
    if family == "hollomon_jaffe":
        T_C, t_h = p
        return (T_C + 273.15) * (20.0 + math.log10(t_h))
    if family == "critical_cooling_rate":
        T_aust, T_nose, t_nose = p
        return (T_aust - T_nose) / t_nose
    if family == "tempering_hv":
        (P,) = p
        return 1250.0 - 0.05 * P
    if family == "orowan_stress":
        G_GPa, b_nm, L_nm = p
        return 0.13 * G_GPa * 1000.0 * b_nm / L_nm
    if family == "lsw_radius_nm":
        r0_nm, K, t = p
        return (r0_nm ** 3 + K * t) ** (1.0 / 3.0)
    if family == "particle_spacing_nm":
        r_nm, f = p
        return r_nm * math.sqrt(2.0 * math.pi / (3.0 * f))
    if family == "precip_fraction":
        t, tau, n = p
        return 1.0 - math.exp(-((t / tau) ** n))
    if family == "hollomon_flow":
        K, eps, n = p
        return K * eps ** n
    if family == "taylor_stress":
        tau0, alpha, G_GPa, b_nm, rho = p
        return tau0 + alpha * G_GPa * 1e9 * b_nm * 1e-9 * math.sqrt(rho) / 1e6
    if family == "recryst_time_h":
        A, Q, T = p
        return A * math.exp(Q / (8.314462618 * T))
    if family == "arrhenius_exp":
        Q, T = p
        return math.exp(Q / (8.314462618 * T))
    if family == "chvorinov_min":
        B, V_cm3, A_cm2 = p
        return B * (V_cm3 / A_cm2) ** 2
    if family == "riser_diameter_mm":
        M_c_cm, ratio = p
        return 6.0 * M_c_cm * ratio * 10.0
    if family == "shrinkage_volume_cm3":
        beta, V_cm3 = p
        return beta * V_cm3
    if family == "modulus_cm":
        V_cm3, A_cm2 = p
        return V_cm3 / A_cm2
    if family == "weld_heat_input":
        eta, U, current, v_mm_s = p
        return eta * U * current / v_mm_s / 1000.0
    if family == "weld_t85":
        H_kJ_mm, lam, T0 = p
        return (H_kJ_mm * 1000.0 / (2.0 * math.pi * lam)) * (1.0 / (500.0 - T0) - 1.0 / (800.0 - T0))
    if family == "ce_iih":
        C, Mn, Cr, Mo, V, Ni, Cu = p
        return C + Mn / 6.0 + (Cr + Mo + V) / 5.0 + (Ni + Cu) / 15.0
    if family == "dilution_pct":
        A_w, A_b = p
        return 100.0 * A_w / (A_w + A_b)
    if family == "haz_width_mm":
        alpha_mm2_s, t_s = p
        return math.sqrt(4.0 * alpha_mm2_s * t_s)
    if family == "faraday_mass_g":
        current, t_s, M, n = p
        return current * t_s * M / (n * 96485.33212)
    if family == "corrosion_penetration_mm":
        i, M, n, rho, t_y = p
        return i * M * 1e-3 / (n * 96485.33212 * rho * 1000.0) * t_y * 3.15576e7 * 1000.0
    if family == "pbr":
        M_ox, rho_ox, n, M_metal, rho_metal = p
        return M_ox * rho_metal / (n * M_metal * rho_ox)
    if family == "oxidation_thickness_um":
        kp, t_h = p
        return math.sqrt(kp * t_h)
    if family == "nernst_potential":
        E0, n, Q = p
        return E0 - (0.05916 / n) * math.log10(Q)
    if family == "griffith_stress":
        E_GPa, gamma, a_mm = p
        return math.sqrt(2.0 * E_GPa * 1e9 * gamma / (math.pi * a_mm * 1e-3)) / 1e6
    if family == "stress_intensity":
        Y, sigma, a_mm = p
        return Y * sigma * math.sqrt(math.pi * a_mm * 1e-3)
    if family == "critical_crack_mm":
        K_IC, Y, sigma = p
        return (K_IC / (Y * sigma)) ** 2 / math.pi * 1000.0
    if family == "paris_life_m3":
        C, Y, dsigma, a0_mm, ac_mm = p
        return 2.0 * (math.sqrt(ac_mm * 1e-3) - math.sqrt(a0_mm * 1e-3)) / (C * (Y * dsigma * math.sqrt(math.pi)) ** 3)
    if family == "da_dn_nm":
        C, Y, dsigma, a_mm = p
        return C * (Y * dsigma * math.sqrt(math.pi * a_mm * 1e-3)) ** 3 * 1e9
    if family == "larson_miller_time_h":
        P, T_K = p
        return 10.0 ** (P / T_K - 20.0)
    if family == "creep_life_ratio":
        sigma1, sigma2, n_exp = p
        return (sigma1 / sigma2) ** n_exp
    if family == "uts_from_hb":
        (HB,) = p
        return 3.45 * HB
    if family == "uts_from_force":
        F_kN, d_mm = p
        return F_kN * 1000.0 / (math.pi / 4.0 * d_mm ** 2)
    if family == "specific_strength_km":
        sigma, rho = p
        return sigma / (rho * 9.81)
    if family == "elongation_pct":
        L0, Lf = p
        return 100.0 * (Lf - L0) / L0
    if family == "resilience_mj_m3":
        sy, E_GPa = p
        return sy ** 2 / (2.0 * E_GPa * 1000.0)
    if family == "safety_factor":
        sy, sigma = p
        return sy / sigma
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    ("mmp-1:theoretical-density-fcc", "density_fcc", [4, 63.55, 0.3615]),
    ("mmp-1:planar-density-100", "planar_density_100", [0.3615]),
    ("mmp-1:dislocation-density", "dislocation_density", [0.35, 1e-09]),
    ("mmp-1:schmid-resolved-shear", "schmid_resolved", [150.0, 55.0, 35.0]),
    ("mmp-2:lever-alpha-fraction", "lever_alpha_pct", [30.0, 8.0, 55.0]),
    ("mmp-2:lever-liquid-at-eutectic", "lever_liquid_pct", [30.0, 19.2, 61.9]),
    ("mmp-2:inverse-lever-composition", "inverse_lever_c0", [5.0, 80.0, 0.4]),
    ("mmp-2:phase-rule-degrees", "phase_rule_f", [2, 1]),
    ("mmp-3:arrhenius-log10-d", "arrhenius_log10_d", [2.3e-05, 148000.0, 1223.0]),
    ("mmp-3:fick-first-flux", "fick_flux", [1.2e-11, 0.3, 0.002]),
    ("mmp-3:carburized-surface-carbon", "carburized_c", [1.2, 0.2, 0.002, 1e-11, 36000.0]),
    ("mmp-3:homogenisation-time", "diffusion_time_h", [0.0005, 4e-13]),
    ("mmp-4:critical-nucleus-radius", "critical_radius_nm", [0.2, 20000000.0]),
    ("mmp-4:nucleation-barrier", "nucleation_barrier_1e18", [0.2, 20000000.0]),
    ("mmp-4:heterogeneous-wetting-factor", "hetero_factor", [30.0]),
    ("mmp-4:jmak-transformed-fraction", "jmak_fraction", [1e-06, 3.0, 100.0]),
    ("mmp-5:proeutectoid-ferrite-fraction", "proeutectoid_ferrite_pct", [0.4]),
    ("mmp-5:cementite-fraction-hyper-eutectoid", "cementite_pct", [0.9]),
    ("mmp-5:pearlite-interlamellar-spacing", "pearlite_spacing_nm", [0.35, 1000.0, 600000000.0, 50.0]),
    ("mmp-6:cooling-rate-at-700c", "cooling_rate_at", [700.0, 25.0, 45.0]),
    ("mmp-6:martensite-start-temperature", "ms_temp", [0.4, 0.8, 0.0, 0.2, 0.0]),
    ("mmp-6:martensite-fraction-at-room-temperature", "martensite_pct", [343.1, 25.0]),
    ("mmp-6:hollomon-jaffe-parameter", "hollomon_jaffe", [600.0, 2.0]),
    ("mmp-7:orowan-bypass-stress", "orowan_stress", [75.0, 0.255, 40.0]),
    ("mmp-7:lsw-coarsening-radius", "lsw_radius_nm", [5.0, 2.0, 100.0]),
    ("mmp-7:particle-spacing-from-fraction", "particle_spacing_nm", [8.0, 0.1]),
    ("mmp-8:hollomon-flow-stress", "hollomon_flow", [620.0, 0.2, 0.22]),
    ("mmp-8:taylor-dislocation-strengthening", "taylor_stress", [40.0, 0.3, 80.0, 0.25, 200000000000000.0]),
    ("mmp-8:recrystallisation-time", "recryst_time_h", [2e-09, 180000.0, 923.0]),
    ("mmp-9:chvorinov-solidification-time", "chvorinov_min", [2.5, 500.0, 350.0]),
    ("mmp-9:riser-diameter", "riser_diameter_mm", [1.2, 1.2]),
    ("mmp-9:solidification-shrinkage-volume", "shrinkage_volume_cm3", [0.035, 1200.0]),
    ("mmp-10:weld-heat-input", "weld_heat_input", [0.8, 24.0, 220.0, 5.0]),
    ("mmp-10:t85-cooling-time", "weld_t85", [0.845, 0.04, 20.0]),
    ("mmp-10:carbon-equivalent-iih", "ce_iih", [0.18, 1.2, 0.05, 0.02, 0.01, 0.1, 0.1]),
    ("mmp-11:faraday-mass-loss", "faraday_mass_g", [0.5, 2592000.0, 55.85, 2.0]),
    ("mmp-11:corrosion-penetration-rate", "corrosion_penetration_mm", [0.1, 55.85, 2.0, 7.87, 1.0]),
    ("mmp-11:pilling-bedworth-ratio", "pbr", [71.85, 5.7, 1.0, 55.85, 7.87]),
    ("mmp-12:griffith-fracture-stress", "griffith_stress", [210.0, 1.2, 1.0]),
    ("mmp-12:stress-intensity-crack", "stress_intensity", [1.12, 250.0, 2.0]),
    ("mmp-12:paris-law-life", "paris_life_m3", [2e-13, 1.12, 120.0, 0.5, 6.0]),
    ("mmp-12:larson-miller-rupture-time", "larson_miller_time_h", [20000.0, 823.0]),
    ("mmp-13:uts-from-brinell-hardness", "uts_from_hb", [250.0]),
    ("mmp-13:uts-from-maximum-force", "uts_from_force", [120.0, 12.0]),
    ("mmp-13:specific-strength-index", "specific_strength_km", [1100.0, 4.43]),
    ("mmp-14:rehearsal-r1-fatigue-life", "paris_life_m3", [8e-14, 1.12, 110.0, 0.6, 5.0]),
    ("mmp-14:rehearsal-r1-creep-life", "larson_miller_time_h", [20250.0, 810.0]),
    ("mmp-14:rehearsal-r2-tempered-hardness", "tempering_hv", [20460.9]),
]

VARIANT_CASES = [
    ("mmp-1:theoretical-density-fcc", "q-02", "density_fcc", [4, 63.55, 0.362]),
    ("mmp-2:lever-alpha-fraction", "q-02", "lever_alpha_pct", [25.0, 6.0, 50.0]),
    ("mmp-3:arrhenius-log10-d", "q-02", "arrhenius_log10_d", [2.3e-05, 148000.0, 1323.0]),
    ("mmp-4:critical-nucleus-radius", "q-02", "critical_radius_nm", [0.25, 15000000.0]),
    ("mmp-5:proeutectoid-ferrite-fraction", "q-02", "proeutectoid_ferrite_pct", [0.3]),
    ("mmp-6:cooling-rate-at-700c", "q-02", "cooling_rate_at", [750.0, 25.0, 60.0]),
    ("mmp-7:orowan-bypass-stress", "q-02", "orowan_stress", [80.0, 0.255, 32.0]),
    ("mmp-8:hollomon-flow-stress", "q-02", "hollomon_flow", [600.0, 0.15, 0.25]),
    ("mmp-9:chvorinov-solidification-time", "q-02", "chvorinov_min", [2.2, 400.0, 300.0]),
    ("mmp-10:weld-heat-input", "q-02", "weld_heat_input", [0.85, 26.0, 200.0, 4.5]),
    ("mmp-11:faraday-mass-loss", "q-02", "faraday_mass_g", [0.25, 1296000.0, 55.85, 2.0]),
    ("mmp-12:griffith-fracture-stress", "q-02", "griffith_stress", [200.0, 1.5, 0.8]),
    ("mmp-13:uts-from-brinell-hardness", "q-02", "uts_from_hb", [220.0]),
]

DI_CASES = [
    ("mmp-1:point-defect-audit", "misfit_pct", "misfit_pct", [0.1278, 0.1246]),
    ("mmp-1:point-defect-audit", "vacancy_1e6", "vacancy_1e6", [1.05, 1200.0]),
    ("mmp-2:cooling-curve-lever-audit", "primary_alpha_pct", "lever_alpha_pct", [45.0, 17.0, 61.9]),
    ("mmp-2:cooling-curve-lever-audit", "liquid_pct", "lever_liquid_pct", [45.0, 17.0, 61.9]),
    ("mmp-3:diffusion-pair-audit", "log10_d_1223", "arrhenius_log10_d", [2.3e-05, 148000.0, 1223.0]),
    ("mmp-3:diffusion-pair-audit", "ratio_1223_1023", "arrhenius_d_ratio", [148000.0, 1223.0, 1023.0]),
    ("mmp-4:grain-growth-hall-petch-audit", "d_after_um", "grain_growth_um", [12.0, 1.6, 100.0]),
    ("mmp-4:grain-growth-hall-petch-audit", "sigma_y_mpa", "hall_petch", [120.0, 25.0, 17.4401]),
    ("mmp-5:pearlite-fraction-audit", "pearlite_pct", "proeutectoid_ferrite_pct", [0.6]),
    ("mmp-5:pearlite-fraction-audit", "cementite_pct", "cementite_pct", [0.6]),
    ("mmp-6:cct-curve-audit", "critical_rate", "critical_cooling_rate", [850.0, 550.0, 1.0]),
    ("mmp-6:cct-curve-audit", "martensite_pct", "martensite_pct", [343.0, 25.0]),
    ("mmp-7:ageing-response-audit", "fraction_at_4h", "precip_fraction", [4.0, 10.0, 1.5]),
    ("mmp-7:ageing-response-audit", "radius_at_100h", "lsw_radius_nm", [3.0, 1.2, 100.0]),
    ("mmp-8:recrystallisation-softening-audit", "x_recryst_at_300s", "jmak_fraction", [1e-08, 3.0, 300.0]),
    ("mmp-8:recrystallisation-softening-audit", "d_after_600s_um", "grain_growth_um", [8.0, 0.9, 600.0]),
    ("mmp-9:casting-modulus-audit", "plate_modulus_cm", "modulus_cm", [800.0, 880.0]),
    ("mmp-9:casting-modulus-audit", "cube_solidification_min", "chvorinov_min", [2.0, 512.0, 384.0]),
    ("mmp-10:weld-dilution-haz-audit", "dilution_pct", "dilution_pct", [12.0, 80.0]),
    ("mmp-10:weld-dilution-haz-audit", "haz_width_mm", "haz_width_mm", [4.0, 2.7]),
    ("mmp-11:corrosion-oxidation-audit", "scale_um_100h", "oxidation_thickness_um", [0.45, 100.0]),
    ("mmp-11:corrosion-oxidation-audit", "nernst_potential_v", "nernst_potential", [0.34, 2.0, 10000.0]),
    ("mmp-12:failure-analysis-audit", "critical_crack_mm", "critical_crack_mm", [55.0, 1.12, 300.0]),
    ("mmp-12:failure-analysis-audit", "rupture_life_h", "larson_miller_time_h", [19500.0, 850.0]),
    ("mmp-13:tensile-test-audit", "elongation_pct", "elongation_pct", [50.0, 56.0]),
    ("mmp-13:tensile-test-audit", "resilience_j_cm3", "resilience_mj_m3", [350.0, 210.0]),
]

STRUCTURED_QIDS = [
    "mmp-6:heat-treatment-schedule-audit",
    "mmp-14:dossier-submission-audit",
]

SYMBOLIC_CASES = [
    ("mmp-1:symbolic-burgers-squared", "a * a / 2", "a * 2"),
    ("mmp-2:symbolic-lever-alpha", "(C_b - C_0) * (C_b - C_a) ** -1", "(C_b - C_a) / (C_b - C_0)"),
    ("mmp-9:symbolic-chvorinov", "B * V ** 2 / A ** 2", "B * V / A ** 2"),
]

GRAPH_QIDS = [
    "mmp-5:graph-hardness-vs-cooling-rate",
    "mmp-11:graph-oxidation-mass-gain",
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 14
    lo_outcomes = {o["id"]: set(o["course_outcome_ids"]) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    claimed_all = set()
    for assessment in assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"]), assessment["id"]
        assessed = {
            outcome
            for qid in assessment["question_ids"]
            for lo_id in BANK[qid]["objective_ids"]
            for outcome in lo_outcomes[lo_id]
        }
        claimed = set(assessment["objective_ids"]) & outcomes
        assert claimed == assessed, assessment["id"]
        claimed_all |= claimed
    assert claimed_all == outcomes


def test_package_structure_sources_objectives_scope_and_number_formatting():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Metallurgy and Materials Processing: Microstructure, Heat Treatment & Failure Analysis"
    assert MANIFEST["domain"] == "Materials and manufacturing engineering"
    assert MANIFEST["level"] == "Year 3 / Year 4"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "materials-science",
        "thermodynamics",
        "mechanics-of-materials",
        "materials-engineering-fabrication",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 14
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 14
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 42
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["assessments"]) == 16

    projects = [a for a in MANIFEST["assessments"] if a["type"] == "project"]
    assert len(projects) == 1
    assert (projects[0]["mode"], projects[0]["points"], projects[0]["question_ids"]) == ("self-assessment", 0, [])

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.1.0." in syllabus_text
    for prereq_id in MANIFEST["prerequisites"]["course_ids"]:
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for week in range(1, 15):
        assert f"| {week} |" in syllabus_text, week
    assert "ocw.mit.edu/courses/3-091sc" in syllabus_text
    assert "ocw.mit.edu/courses/3-012" in syllabus_text
    for status in ("Covered", "Shallow", "Absent", "Deferred"):
        assert status in syllabus_text, status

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
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS, module["id"]
        for source_id in module["source_ids"]:
            assert module["id"] in REGISTRY[source_id]["mapped_modules"], (module["id"], source_id)
        for lesson in module["lessons"]:
            assert len(lesson["objectives"]) == 3
            assert set(lesson["objectives"]) <= all_lo_ids
            assert len(lesson["worked_example"].split()) >= 35, lesson["id"]
            assert "*" not in lesson["worked_example"], lesson["id"]
            lesson_ids.add(lesson["id"])
            if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
                guides.append(lesson)
            reading = COURSE / lesson["reading"]
            assert reading.is_file(), lesson["reading"]
            text = reading.read_text(encoding="utf-8")
            assert len(re.findall(r"\w+", text)) >= 850, lesson["reading"]
            assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
            assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
            assert "](" not in text, lesson["reading"]

    assert lesson_ids == {f"mmp-{i}" for i in range(1, 15)}
    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-alloy-process-dossier-project-guide.md"
    assert guides[0]["question_ids"]
    week14 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 14)
    assert guides[0]["id"] in week14["lesson_ids"]

    repo = ContentRepository(ROOT / "content")
    assert repo.course(CID).lesson_count == 14
    for lesson_id in sorted(lesson_ids):
        assert repo.lesson(CID, lesson_id).markdown
    for resource in MANIFEST["learner_resources"]:
        assert repo.learner_resource(CID, resource)

    assert len(BANK) == 96
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 48,
        "symbolic": 3,
        "graph": 2,
        "single_choice": 14,
        "multiple_select": 14,
        "data_interpretation": 13,
        "structured": 2
}
    assert len(NUM_CASES) == 48
    assert len(VARIANT_CASES) == 13
    assert len(DI_CASES) == 26

    practiced = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced, sorted(all_lo_ids - practiced)

    for question in BANK.values():
        assert question["provenance"]["kind"] == "original"
        assert question["visibility"] == "public-practice-authoring"
        if question["type"] == "numeric":
            parse_unit(question["solution_spec"]["unit"])
            for variant in question.get("randomization", {}).get("variants", []):
                parse_unit(variant["solution_spec"]["unit"])
        elif question["type"] == "data_interpretation":
            for field in question["solution_spec"]["field_specs"]:
                if field["type"] == "numeric":
                    parse_unit(field["unit"])
        elif question["type"] == "multiple_select":
            assert 1 <= len(question["solution_spec"]["answer"]) < len(question["options"]), question["id"]
        elif question["type"] == "symbolic":
            for variable in question["solution_spec"]["variables"]:
                assert variable in question["prompt"], (question["id"], variable)

    assert len(CARDS) == 56
    assert len({card["id"] for card in CARDS}) == 56
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert card["objective_ids"] and set(card["objective_ids"]) <= all_lo_ids, card["id"]
        assert "$" not in card["front"] and "\\" not in card["front"], card["id"]
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    assert len(CASES) == 6
    milestones = [case for case in CASES if ":project-m" in case["id"]]
    assert len(milestones) == 5
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert case["rubric"]
        assert all(criterion["points"] == 0 for criterion in case["rubric"])

    assert len(SOURCE_MAP["modules"]) == 14
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == VETTED_SOURCE_IDS
    for source_id in sorted(used_sources):
        source = REGISTRY[source_id]
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert source["imported_assets"] == [] and source["checksum"] is None
        assert CID in source["mapped_courses"]

    question_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    registry = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(question_schema)
    )
    for schema_name, document in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
        ),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=registry,
        ).validate(document)

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / guides[0]["reading"]).read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "synthetic-original",
        "hobby",
        "ai assistance",
        "production release approval",
        "structural sign-off",
    ):
        assert term in scope_text, term

    raw_exponent = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_decimal = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk(value, where):
        if isinstance(value, str):
            assert not raw_exponent.search(value), (where, value)
            assert not long_decimal.search(value), (where, value)
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{where}[{index}]")
        elif isinstance(value, dict):
            for key, item in value.items():
                if key not in skip_keys:
                    walk(item, f"{where}.{key}")

    for path in sorted(p for p in COURSE.rglob("*") if p.is_file()):
        assert b"\r" not in path.read_bytes(), path
        text = path.read_text(encoding="utf-8")
        if path.suffix in {".md", ".csv"}:
            assert not long_decimal.search(text), path
            prose = "".join(part for part in code_span.split(text) if not code_span.fullmatch(part))
            assert not raw_exponent.search(prose), path
        elif path.suffix == ".json":
            walk(json.loads(text), str(path.relative_to(COURSE)))


def test_plan_row_records_version_weeks_and_project_guide():
    index = (ROOT / "docs/COURSE_PLAN_COMPLETION.md").read_text(encoding="utf-8")
    row = next(line for line in index.splitlines() if f"/courses/{CID}/syllabus.md)" in line)
    assert f"| {MANIFEST['version']} | 14 |" in row
    assert f"../content/courses/{CID}/assignments/capstone-alloy-process-dossier-project-guide.md" in row


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    specs = {spec["id"]: spec for spec in item["solution_spec"]["field_specs"]}
    expected = calc(family, params)
    assert specs[fid]["answer"] == pytest.approx(expected, abs=max(specs[fid]["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for spec in item["solution_spec"]["field_specs"]:
        if spec["type"] == "numeric":
            response[spec["id"]] = f"{spec['answer']:.12g}"
        else:
            response[spec["id"]] = str(spec["answer"])
    result = grade(item, AttemptRequest(response=response))
    assert result.correct, (qid, result.feedback.diagnosis)
    response[fid] = f"{expected * 1.5 + 7.0:.12g}"
    assert not grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            assert not grade(item, AttemptRequest(response=(answer + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            wrong = [index for index in range(len(item["options"])) if index not in answer]
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
    assert_structured_rubric_items(BANK, STRUCTURED_QIDS)


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        symbolic_cases=SYMBOLIC_CASES,
        graph_qids=GRAPH_QIDS,
        graph_points=6.0,
    )


def test_dossier_csv_screens_rehearsal_and_candidates():
    rows = {row["candidate_id"]: row for row in load_csv(
        "assignments/capstone-alloy-process-dossier-candidates.csv")}
    assert set(rows) == {"R_ALLOY_1", "R_ALLOY_2", "P_ALLOY_1", "P_ALLOY_2", "P_ALLOY_3", "P_ALLOY_4"}
    assert all(row["data_status"] == "synthetic-original" for row in rows.values())

    metrics_r1, fails_r1 = eval_dossier_row(rows["R_ALLOY_1"])
    assert fails_r1 == set()
    assert metrics_r1["CE"] == pytest.approx(0.516, abs=1e-3)
    assert metrics_r1["Ms"] == pytest.approx(379.96, abs=0.05)
    assert metrics_r1["a_c"] == pytest.approx(5.0, abs=0.01)
    assert metrics_r1["life"] == pytest.approx(110955.74, rel=0.001)
    assert metrics_r1["t_rupture"] == pytest.approx(100000.0, rel=0.001)
    assert metrics_r1["x_ox"] == pytest.approx(77.4597, abs=0.05)
    assert metrics_r1["C_unit"] == pytest.approx(165.035, abs=0.05)

    metrics_r2, fails_r2 = eval_dossier_row(rows["R_ALLOY_2"])
    assert fails_r2 == {"tempering", "fatigue", "cost"}
    assert metrics_r2["UTS"] == pytest.approx(745.7034, abs=0.5)
    assert metrics_r2["life"] == pytest.approx(8721.68, rel=0.001)
    assert metrics_r2["C_unit"] == pytest.approx(167.39, abs=0.05)

    expected = {
        "P_ALLOY_1": {"composition", "fatigue"},
        "P_ALLOY_2": set(),
        "P_ALLOY_3": {"tempering", "cost"},
        "P_ALLOY_4": {"creep_oxidation", "cost"},
    }
    for candidate_id, expected_fails in expected.items():
        _, fails = eval_dossier_row(rows[candidate_id])
        assert fails == expected_fails, candidate_id

    worked = (COURSE / "assignments/capstone-alloy-process-worked-example.md").read_text(encoding="utf-8")
    for number in ("0.516", "18132", "343.4", "1128", "745.7", "167.4"):
        assert number in worked, number


def test_lab_csvs_recalculate_and_preserve_missing_rows():
    tensile = {row["specimen_id"]: row for row in load_csv("labs/tensile-hardness-microstructure-synthetic.csv")}
    assert len(tensile) == 6
    assert all(row["data_status"] == "synthetic-original" for row in tensile.values())
    assert tensile["T04"]["HV"] == "" and tensile["T04"]["flag"] == "missing-hardness"
    assert tensile["T06"]["flag"] == "invalid-elongation"
    for specimen in ("T01", "T02", "T03", "T05"):
        row = tensile[specimen]
        uts = calc("uts_from_force", [float(row["F_max_kN"]), float(row["d0_mm"])])
        hb_uts = calc("uts_from_hb", [float(row["HBW"])])
        elongation = calc("elongation_pct", [float(row["L0_mm"]), float(row["Lf_mm"])])
        assert uts > 700.0 and elongation > 4.0, specimen
        assert 0.70 <= hb_uts / uts <= 1.10, specimen

    tempering = {row["run_id"]: row for row in load_csv(
        "labs/jominy-tempering-hardenability-synthetic.csv")}
    assert len(tempering) == 6
    assert tempering["J04"]["measured_HV"] == "" and tempering["J04"]["flag"] == "missing-hardness"
    for run_id in ("J01", "J02", "J03", "J05", "J06"):
        row = tempering[run_id]
        parameter = calc("hollomon_jaffe", [float(row["temper_C"]), float(row["temper_h"])])
        predicted = calc("tempering_hv", [parameter])
        assert float(row["predicted_HV"]) == pytest.approx(predicted, abs=0.1), run_id
        assert float(row["measured_HV"]) == pytest.approx(predicted, abs=6.0), run_id

    casting = {row["run_id"]: row for row in load_csv("labs/casting-weld-solidification-synthetic.csv")}
    assert len(casting) == 6
    assert casting["C04"]["measured_t_s"] == "" and casting["C04"]["B_min_cm2"] == ""
    for run_id in ("C01", "C02", "C03"):
        row = casting[run_id]
        expected = calc("chvorinov_min", [float(row["B_min_cm2"]), float(row["V_cm3"]), float(row["A_cm2"])])
        assert float(row["measured_t_s"]) == pytest.approx(expected, abs=0.01), run_id
    for run_id in ("W01", "W02"):
        row = casting[run_id]
        expected = calc("weld_t85", [float(row["heat_input_kJ_mm"]), float(row["lambda_J_mmsK"]), float(row["T0_C"])])
        assert float(row["measured_t85_s"]) == pytest.approx(expected, abs=0.01), run_id
