"""Water Treatment, Membrane Desalination, Nutrient Recovery & Closed-Loop Lab Utilities 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
near-100% tight-tolerance checks, and non-operational scope tests.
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
COURSE = ROOT / "content/courses/water-resources-closed-loop-environmental-engineering"
CID = "water-resources-closed-loop-environmental-engineering"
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

ALLOWED_WCEE_SOURCES = {
    "wcee-mit-1-061",
    "wcee-mit-1-061-syllabus",
    "wcee-mit-1-85",
    "wcee-mit-1-85-syllabus",
    "wcee-mit-1-020",
    "wcee-epa-water",
    "wcee-nist-water",
}

R_GAS = 8.3145
G_ACCEL = 9.81
RHO_W = 998.0
MU_W = 0.00100
FARADAY = 96485.0
M_CA = 40.08
M_MG = 24.305
M_CACO3 = 100.09
M_NACL = 58.44
M_STRUVITE = 245.41
M_P = 30.974
M_N = 14.007
M_MGCL2 = 95.21
M_ALUM = 594.4


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "th_caco3":
        ca_mg, mg_mg = p
        return (ca_mg / M_CA + mg_mg / M_MG) * M_CACO3
    if family == "nch_caco3":
        th_mg, alk_meq = p
        alk_mg = alk_meq * (M_CACO3 / 2.0)
        return max(0.0, th_mg - alk_mg)
    if family == "alpha1":
        ph = p[0]
        h = 10.0 ** (-ph)
        k1, k2 = 10.0 ** (-6.35), 10.0 ** (-10.33)
        return (k1 * h) / (h * h + k1 * h + k1 * k2)
    if family == "lsi":
        ph, ca_m, hco3_m, ionic = p
        dh = 2.545 * math.sqrt(ionic) / (1.0 + math.sqrt(ionic))
        return ph - (1.85 - math.log10(ca_m) - math.log10(hco3_m) + dh)
    if family == "velocity_g":
        power, mu, vol = p
        return math.sqrt(power / (mu * vol))
    if family == "paddle_power":
        cd, rho, area, vp, slip = p
        vr = (1.0 - slip) * vp
        return 0.5 * cd * rho * area * (vr**3)
    if family == "camp_gt":
        power, mu, vol, flow = p
        return math.sqrt(power / (mu * vol)) * (vol / flow)
    if family == "alum_alk":
        dose = p[0]
        return dose * (3.0 * M_CACO3 / M_ALUM)
    if family == "power_from_g":
        mu, vol, g_val = p
        return mu * vol * (g_val**2)
    if family == "stokes_mm_s":
        d_um, rho_p, rho_w, mu = p
        d_m = d_um * 1e-6
        return 1000.0 * G_ACCEL * (rho_p - rho_w) * (d_m**2) / (18.0 * mu)
    if family == "sor_mh":
        flow, length, width = p
        return flow / (length * width)
    if family == "discrete_removal_pct":
        vc, bins = p
        return 100.0 * sum(w * min(1.0, vs / vc) for w, vs in bins)
    if family == "lamella_area":
        n_p, l_p, w_p, deg = p
        return n_p * l_p * w_p * math.cos(math.radians(deg))
    if family == "reynolds_p":
        rho_w, vs_mm, d_um, mu = p
        return rho_w * (vs_mm * 1e-3) * (d_um * 1e-6) / mu
    if family == "ck_headloss":
        depth, vf, dg_mm, eps, psi = p
        dg_m = dg_mm * 1e-3
        return (
            180.0
            * MU_W
            * ((1.0 - eps) ** 2)
            * depth
            * vf
            / (RHO_W * G_ACCEL * (eps**3) * ((psi * dg_m) ** 2))
        )
    if family == "mf_headloss":
        depth, eps, rho_s, rho_w = p
        return depth * (1.0 - eps) * (rho_s - rho_w) / rho_w
    if family == "expanded_height":
        depth, eps, eps_e = p
        return depth * (1.0 - eps) / (1.0 - eps_e)
    if family == "backwash_pct":
        v_bw, t_bw, v_f, t_run = p
        return 100.0 * (v_bw * t_bw) / (v_f * t_run)
    if family == "osmotic_mpa":
        c_mg, mw, i_fac, temp_k = p
        molar_m3 = c_mg / mw
        return i_fac * molar_m3 * R_GAS * temp_k / 1e6
    if family == "ro_flux":
        aw, dp, dpi = p
        return aw * (dp - dpi)
    if family == "ro_rej_pct":
        jw, bs, cp = p
        return 100.0 * jw / (jw + cp * bs)
    if family == "ro_sec_min":
        pi_f, rec = p
        return (pi_f / rec) * math.log(1.0 / (1.0 - rec)) / 3.6
    if family == "ro_sec_erd":
        dp_f, eta_p, rec, eta_erd = p
        return (dp_f / (3.6 * eta_p)) * ((1.0 - eta_erd * (1.0 - rec)) / rec)
    if family == "cp_mod":
        jw, km = p
        return math.exp(jw / km)
    if family == "ndp_eff":
        dp, pi_b, cp = p
        return dp - cp * pi_b
    if family == "cake_flux":
        j0, kc, t_hr = p
        return 1.0 / math.sqrt(1.0 / (j0 * j0) + kc * t_hr)
    if family == "sdi15":
        ti, tf = p
        return 100.0 * (1.0 - ti / tf) / 15.0
    if family == "ix_qop":
        q_tot, l_bed, l_mtz = p
        return q_tot * (1.0 - l_mtz / (2.0 * l_bed))
    if family == "ix_vbt_m3":
        q_op, v_bed_l, c_in_eq = p
        return (q_op * v_bed_l / c_in_eq) / 1000.0
    if family == "edi_current":
        q_m3_h, dc_eq, eta_c, n_cell = p
        q_l_s = 1000.0 * q_m3_h / 3600.0
        return FARADAY * q_l_s * dc_eq / (eta_c * n_cell)
    if family == "edi_sec":
        curr, volt, q_m3_h = p
        return (curr * volt) / (1000.0 * q_m3_h)
    if family == "water_rho":
        k_base, nacl_mg = p
        k_nacl = (nacl_mg / (M_NACL * 1000.0)) * 126400.0
        return 1.0 / (k_base + k_nacl)
    if family == "uv_eavg":
        e0, uvt, b_cm = p
        alpha = -math.log(uvt)
        return e0 * (1.0 - math.exp(-alpha * b_cm)) / (alpha * b_cm)
    if family == "uv_fluence":
        e0, uvt, b_cm, tau_s = p
        return calc("uv_eavg", [e0, uvt, b_cm]) * tau_s
    if family == "uv_inact_pct":
        lrv = p[0]
        return 100.0 * (1.0 - 10.0 ** (-lrv))
    if family == "uv_cstr_lrv":
        pfr_lrv = p[0]
        return math.log10(1.0 + pfr_lrv * math.log(10.0))
    if family == "cmas_se":
        mu_m, ks, kd, srt = p
        return ks * (1.0 + kd * srt) / (srt * (mu_m - kd) - 1.0)
    if family == "cmas_srt_min":
        mu_m, ks, kd, s0 = p
        return (ks + s0) / (mu_m * s0 - kd * (ks + s0))
    if family == "cmas_mlvss":
        srt, hrt, y_bio, kd, s0, se = p
        y_obs = y_bio / (1.0 + kd * srt)
        return (srt / hrt) * y_obs * (s0 - se)
    if family == "cmas_px":
        flow, y_bio, kd, srt, s0, se = p
        y_obs = y_bio / (1.0 + kd * srt)
        return flow * y_obs * (s0 - se) / 1000.0
    if family == "cmas_o2":
        flow, y_bio, kd, srt, s0, se = p
        px = calc("cmas_px", [flow, y_bio, kd, srt, s0, se])
        return flow * (s0 - se) / 1000.0 - 1.42 * px
    if family == "ad_ch4":
        flow, cod_kg, rem, y_an = p
        return flow * cod_kg * rem * (1.0 - 1.42 * y_an) * (22.414 / 64.0)
    if family == "chp_kw":
        v_ch4, eta_chp = p
        return eta_chp * v_ch4 * (35.8 / 3.6) / 24.0
    if family == "struvite_kg":
        flow, p_mg, rec_p = p
        mol_p = flow * p_mg / M_P
        return (rec_p * mol_p) * M_STRUVITE / 1000.0
    if family == "struvite_n_kg":
        flow, p_mg, rec_p = p
        mol_p = flow * p_mg / M_P
        return (rec_p * mol_p) * M_N / 1000.0
    if family == "mgcl2_kg":
        flow, p_mg, ratio = p
        mol_p = flow * p_mg / M_P
        return (ratio * mol_p) * M_MGCL2 / 1000.0
    if family == "rain_yield":
        cr, area, p_mm, hff_mm = p
        return cr * area * max(0.0, (p_mm - hff_mm) * 1e-3)
    if family == "gw_makeup":
        q_dem, rgw, ytr = p
        return q_dem * (1.0 - rgw * ytr)
    if family == "coc_salinity":
        q_evap, q_bleed, c_mu = p
        return ((q_evap + q_bleed) / q_bleed) * c_mu
    if family == "rinse_salinity":
        c_mu, m_kg, q_bleed = p
        return c_mu + (m_kg * 1000.0) / q_bleed
    if family == "crf_ann":
        capex, rate, years = p
        crf = rate * ((1.0 + rate) ** years) / (((1.0 + rate) ** years) - 1.0)
        return capex * crf
    if family == "rss_weighted":
        return math.sqrt(sum((s * u) ** 2 for s, u in p))
    if family == "var_share_pct":
        target_sq = (p[0][0] * p[0][1]) ** 2
        tot_sq = sum((s * u) ** 2 for s, u in p)
        return 100.0 * target_sq / tot_sq
    if family == "cap_lsi_brine":
        ph_f, ph_s0, rec = p
        return (ph_f - ph_s0) + 2.0 * math.log10(1.0 / (1.0 - rec))
    if family == "cap_jcap":
        qp, rec, a_mem, km, pi_f, aw, dp_f = p
        j_nom = 1000.0 * qp / a_mem
        cp = math.exp(j_nom / km)
        cf = 1.0 / (1.0 - rec)
        pi_m = cp * pi_f * 0.5 * (1.0 + cf)
        return aw * (dp_f - pi_m)
    if family == "cap_dp_min":
        qp, rec, a_mem, km, pi_f, aw = p
        j_nom = 1000.0 * qp / a_mem
        cp = math.exp(j_nom / km)
        cf = 1.0 / (1.0 - rec)
        pi_m = cp * pi_f * 0.5 * (1.0 + cf)
        return j_nom / aw + pi_m
    if family == "cap_lcow":
        qp, rec, dp_f, eta_p, eta_erd, sec_aux, c_fix, c_cart = p
        q_br = (1.0 - rec) / rec
        sec_tot = calc("ro_sec_erd", [dp_f, eta_p, rec, eta_erd]) + sec_aux
        return c_fix / (6000.0 * qp) + 0.15 * sec_tot + c_cart + 1.20 * q_br
    raise AssertionError(f"Unknown calc family: {family}")


SE_9_BASE = calc("cmas_se", [3.0, 60.0, 0.06, 8.0])
CP_6_BASE = calc("cp_mod", [24.0, 60.0])
I_EDI_7_BASE = calc("edi_current", [1.00, 0.00025, 0.35, 20])
CCAP_12_BASE = calc("crf_ann", [18000.0, 0.06, 8])
S_EPS_14 = (3.0 - 0.42) / (1.0 - 0.42)

NUM_CASES = [
    (f"{CID}-1:total-hardness-caco3", "th_caco3", [80.16, 24.305]),
    (f"{CID}-1:non-carbonate-hardness", "nch_caco3", [calc("th_caco3", [80.16, 24.305]), 3.00]),
    (f"{CID}-1:carbonate-alpha1-fraction", "alpha1", [7.85]),
    (f"{CID}-1:feed-lsi-index", "lsi", [7.85, 2.0e-3, 3.0e-3, 0.010]),
    (f"{CID}-2:rapid-mix-velocity-gradient", "velocity_g", [864.0, MU_W, 1.20]),
    (f"{CID}-2:paddle-drag-power", "paddle_power", [1.80, RHO_W, 4.50, 0.60, 0.25]),
    (f"{CID}-2:flocculation-camp-number", "camp_gt", [calc("paddle_power", [1.80, RHO_W, 4.50, 0.60, 0.25]), MU_W, 72.0, 0.040]),
    (f"{CID}-2:alum-alkalinity-consumed", "alum_alk", [45.0]),
    (f"{CID}-3:stokes-settling-velocity", "stokes_mm_s", [40.0, 2650.0, RHO_W, MU_W]),
    (f"{CID}-3:clarifier-surface-overflow-rate", "sor_mh", [360.0, 20.0, 6.0]),
    (f"{CID}-3:discrete-bin-overall-removal", "discrete_removal_pct", [3.000, [(0.40, 5.186), (0.35, 2.026), (0.25, 0.729)]]),
    (f"{CID}-3:inclined-plate-effective-area", "lamella_area", [40.0, 1.50, 2.00, 60.0]),
    (f"{CID}-4:carman-kozeny-clean-headloss", "ck_headloss", [0.75, 0.0025, 0.60, 0.42, 0.85]),
    (f"{CID}-4:minimum-fluidization-headloss", "mf_headloss", [0.75, 0.42, 2650.0, RHO_W]),
    (f"{CID}-4:backwash-expanded-height", "expanded_height", [0.75, 0.42, 0.58]),
    (f"{CID}-4:backwash-water-fraction", "backwash_pct", [36.0, 0.25, 9.0, 24.0]),
    (f"{CID}-5:vant-hoff-osmotic-pressure", "osmotic_mpa", [3000.0, M_NACL, 2.0, 298.15]),
    (f"{CID}-5:ro-permeate-flux", "ro_flux", [25.0, 1.40, 0.40]),
    (f"{CID}-5:ro-salt-rejection-pct", "ro_rej_pct", [25.0, 0.150, 1.0]),
    (f"{CID}-5:ro-thermodynamic-min-sec", "ro_sec_min", [calc("osmotic_mpa", [3000.0, M_NACL, 2.0, 298.15]), 0.75]),
    (f"{CID}-6:concentration-polarization-modulus", "cp_mod", [24.0, 60.0]),
    (f"{CID}-6:polarized-effective-ndp", "ndp_eff", [1.80, 0.50, CP_6_BASE]),
    (f"{CID}-6:polarized-observed-rejection-pct", "ro_rej_pct", [24.0, 0.150, CP_6_BASE]),
    (f"{CID}-6:cake-fouling-flux-decline", "cake_flux", [24.0, 0.0001302, 24.0]),
    (f"{CID}-7:ix-operating-capacity", "ix_qop", [1.80, 1.20, 0.24]),
    (f"{CID}-7:ix-breakthrough-volume", "ix_vbt_m3", [1.620, 50.0, 0.00030]),
    (f"{CID}-7:edi-faraday-current", "edi_current", [1.00, 0.00025, 0.35, 20]),
    (f"{CID}-7:edi-specific-energy", "edi_sec", [I_EDI_7_BASE, 60.0, 1.00]),
    (f"{CID}-8:uvc-mean-irradiance", "uv_eavg", [120.0, 0.90, 3.00]),
    (f"{CID}-8:uvc-delivered-fluence", "uv_fluence", [120.0, 0.90, 3.00, 4.00]),
    (f"{CID}-8:chick-watson-inactivation-pct", "uv_inact_pct", [2.30]),
    (f"{CID}-8:cstr-short-circuit-lrv", "uv_cstr_lrv", [4.00]),
    (f"{CID}-9:cmas-effluent-substrate", "cmas_se", [3.0, 60.0, 0.06, 8.0]),
    (f"{CID}-9:washout-minimum-srt", "cmas_srt_min", [3.0, 60.0, 0.06, 250.0]),
    (f"{CID}-9:cmas-mlvss-concentration", "cmas_mlvss", [8.0, 0.25, 0.50, 0.06, 250.0, SE_9_BASE]),
    (f"{CID}-9:aeration-oxygen-demand", "cmas_o2", [1000.0, 0.50, 0.06, 8.0, 250.0, SE_9_BASE]),
    (f"{CID}-10:anaerobic-methane-yield-stp", "ad_ch4", [50.0, 8.0, 0.80, 0.08]),
    (f"{CID}-10:biogas-chp-electric-power", "chp_kw", [calc("ad_ch4", [50.0, 8.0, 0.80, 0.08]), 0.36]),
    (f"{CID}-10:struvite-crystal-yield", "struvite_kg", [20.0, 180.0, 0.90]),
    (f"{CID}-10:struvite-nitrogen-captured", "struvite_n_kg", [20.0, 180.0, 0.90]),
    (f"{CID}-11:rainwater-storm-yield", "rain_yield", [0.85, 600.0, 28.0, 2.0]),
    (f"{CID}-11:greywater-makeup-flow", "gw_makeup", [40.0, 0.80, 0.75]),
    (f"{CID}-11:cooling-tower-coc-salinity", "coc_salinity", [7.50, 2.50, 150.0]),
    (f"{CID}-11:storage-volumetric-reliability", "exact", [100.0 * (1.0 - 5.0 / 120.0)]),
    (f"{CID}-12:capital-recovery-annualized", "crf_ann", [18000.0, 0.06, 8]),
    (f"{CID}-12:lcow-ultrapure-cu-per-l", "exact", [(CCAP_12_BASE + 1350.0 + 180.0 + 120.0 + 600.0) / 12000.0]),
    (f"{CID}-12:make-vs-buy-breakeven-vol", "exact", [(CCAP_12_BASE + 600.0) / (2.50 - 0.1375)]),
    (f"{CID}-12:ro-prestage-simple-payback", "exact", [6000.0 / (5400.0 - 1400.0)]),
    (f"{CID}-13:lab-ro-permeability-aw", "exact", [(30.00 - 10.00) / (1.45 - 0.65)]),
    (f"{CID}-13:lab-sc6-stokes-velocity", "stokes_mm_s", [80.0, 2650.0, RHO_W, MU_W]),
    (f"{CID}-14:stokes-quadrature-uncertainty", "rss_weighted", [(1.0, 2.0), (2.0, 4.0), (1.0, 2.5)]),
    (f"{CID}-14:ck-headloss-uncertainty", "rss_weighted", [(S_EPS_14, 3.0), (2.0, 2.5), (1.0, 2.0)]),
    (f"{CID}-15:capstone-rwtr1-lsi-brine", "cap_lsi_brine", [6.90, 7.30, 0.75]),
    (f"{CID}-15:capstone-rwtr1-obs-rejection", "ro_rej_pct", [20.0, 0.150, calc("cp_mod", [20.0, 80.0])]),
    (f"{CID}-16:synthesis-high-y-flux-cap", "cap_jcap", [2.0, 0.85, 100.0, 80.0, 0.25, 25.0, 1.75]),
    (f"{CID}-16:synthesis-uvt-upset-fluence", "uv_fluence", [130.0, 0.78, 2.50, 3.60]),
    (f"{CID}-17:case-m1-low-tmp-flux", "ro_flux", [20.0, 1.00, 0.40]),
    (f"{CID}-17:case-m2-low-tmp-flux", "ro_flux", [30.0, 1.00, 0.80]),
]

VARIANT_CASES = [
    (f"{CID}-1:total-hardness-caco3", "q-02", "th_caco3", [120.24, 36.4575]),
    (f"{CID}-2:rapid-mix-velocity-gradient", "q-02", "velocity_g", [1280.0, MU_W, 2.00]),
    (f"{CID}-3:stokes-settling-velocity", "q-02", "stokes_mm_s", [60.0, 2650.0, RHO_W, MU_W]),
    (f"{CID}-4:carman-kozeny-clean-headloss", "q-02", "ck_headloss", [0.90, 0.0030, 0.60, 0.42, 0.85]),
    (f"{CID}-5:vant-hoff-osmotic-pressure", "q-02", "osmotic_mpa", [35000.0, M_NACL, 2.0, 298.15]),
    (f"{CID}-6:concentration-polarization-modulus", "q-02", "cp_mod", [30.0, 50.0]),
    (f"{CID}-7:ix-operating-capacity", "q-02", "ix_qop", [2.00, 1.50, 0.30]),
    (f"{CID}-8:uvc-mean-irradiance", "q-02", "uv_eavg", [120.0, 0.70, 3.00]),
    (f"{CID}-9:cmas-effluent-substrate", "q-02", "cmas_se", [3.0, 60.0, 0.06, 4.0]),
    (f"{CID}-10:anaerobic-methane-yield-stp", "q-02", "ad_ch4", [80.0, 6.0, 0.75, 0.08]),
    (f"{CID}-11:rainwater-storm-yield", "q-02", "rain_yield", [0.90, 800.0, 22.0, 2.0]),
    (f"{CID}-12:capital-recovery-annualized", "q-02", "crf_ann", [24000.0, 0.05, 10]),
    (f"{CID}-13:lab-ro-permeability-aw", "q-02", "exact", [(36.00 - 12.00) / (1.60 - 0.80)]),
    (f"{CID}-14:stokes-quadrature-uncertainty", "q-02", "rss_weighted", [(1.0, 2.0), (2.0, 2.0), (1.0, 2.5)]),
    (f"{CID}-15:capstone-rwtr1-lsi-brine", "q-02", "cap_lsi_brine", [7.85, 7.30, 0.75]),
    (f"{CID}-16:synthesis-high-y-flux-cap", "q-02", "cap_jcap", [2.0, 0.80, 100.0, 80.0, 0.25, 25.0, 1.75]),
    (f"{CID}-17:case-m1-low-tmp-flux", "q-02", "ro_flux", [20.0, 2.40, 0.40]),
]

G_FLOC_2 = calc("velocity_g", [calc("paddle_power", [1.80, RHO_W, 4.50, 0.60, 0.25]), MU_W, 72.0])

DI_CASES = [
    (f"{CID}-1:brine-lsi-scaling-audit", "lsi_brine", "lsi", [7.85, 8.0e-3, 12.0e-3, 0.040]),
    (f"{CID}-2:cold-water-viscosity-audit", "p_cold_w", "power_from_g", [0.00152, 72.0, G_FLOC_2]),
    (f"{CID}-3:reynolds-regime-settling-audit", "re_40", "reynolds_p", [RHO_W, calc("stokes_mm_s", [40.0, 2650.0, RHO_W, MU_W]), 40.0, MU_W]),
    (f"{CID}-4:porosity-clogging-headloss-audit", "hl_clogged", "ck_headloss", [0.75, 0.0025, 0.60, 0.36, 0.85]),
    (f"{CID}-5:erd-pumping-sec-audit", "sec_erd", "ro_sec_erd", [1.40, 0.78, 0.75, 0.80]),
    (f"{CID}-6:sdi15-fouling-screen-audit", "sdi15", "sdi15", [25.0, 50.0]),
    (f"{CID}-7:pure-water-resistivity-audit", "rho_contaminated", "water_rho", [0.0550, 0.50]),
    (f"{CID}-8:uvt-upset-lrv-audit", "lrv_turbid", "exact", [0.010 * calc("uv_fluence", [120.0, 0.70, 3.00, 4.00])]),
    (f"{CID}-9:srt-sludge-oxygen-audit", "px_kg_d", "cmas_px", [1000.0, 0.50, 0.06, 8.0, 250.0, SE_9_BASE]),
    (f"{CID}-10:magnesium-dosing-nutrient-audit", "mgcl2_kg_d", "mgcl2_kg", [20.0, 180.0, 1.20]),
    (f"{CID}-11:rinse-loop-bleed-audit", "c_rinse_ss", "rinse_salinity", [50.0, 1.00, 2.50]),
    (f"{CID}-12:calendar-cap-breakeven-audit", "v_be_cal", "exact", [(CCAP_12_BASE + 600.0 + 900.0) / (2.50 - 0.025)]),
    (f"{CID}-13:lab-ro5-flux-deficit-audit", "flux_deficit_pct", "exact", [100.0 * (40.00 - 26.50) / 40.00]),
    (f"{CID}-14:variance-share-porosity-audit", "porosity_var_share_pct", "var_share_pct", [(S_EPS_14, 3.0), (2.0, 2.5), (1.0, 2.0)]),
    (f"{CID}-15:capstone-pwtr4-lcow-audit", "pwtr4_lcow", "cap_lcow", [2.0, 0.55, 2.30, 0.68, 0.00, 0.90, 21600.0, 1.40]),
    (f"{CID}-16:synthesis-min-tmp-restore-audit", "dp_min_mpa", "cap_dp_min", [2.0, 0.85, 100.0, 80.0, 0.25, 25.0]),
    (f"{CID}-17:case-probe-snr-audit", "snr_100", "exact", [abs(6.00 - 12.00) / 0.80]),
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


def test_package_structure_provenance_sources_units_and_scope_disclaimers():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Water Treatment, Membrane Desalination, Nutrient Recovery & Closed-Loop Lab Utilities"
    )
    assert MANIFEST["domain"] == "Civil and construction engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "fluid-mechanics",
        "general-chemistry-2",
        "thermodynamics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "heat-mass-transfer",
        "chemical-engineering-foundations",
        "hvac-cleanrooms-environmental-control",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert sum(1 for p in COURSE.rglob("*") if p.is_file()) == 30

    # Verify capstone guide is Lesson 15 in Week 13
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert f"{CID}-15" in week13["lesson_ids"]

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
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if lesson["reading"].startswith("assignments/") and "capstone project guide:" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(text.split()) >= 1100, lesson["reading"]
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= ALLOWED_WCEE_SOURCES

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-water-utility-audit-guide.md"

    # Exact 118 questions and type breakdown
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

    # Units valid, multiple_select has false distractor, near-100% items use tight tolerance
    for qid, q in BANK.items():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), qid
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, qid
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, qid
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (qid, v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (qid, v["id"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])
                    if fs["unit"] == "%" and fs["answer"] < 100.0:
                        assert fs["answer"] + fs["tolerance"] < 100.0, (qid, fs["id"])
                        if fs["answer"] >= 80.0:
                            bad_resp = {
                                other["id"]: (
                                    "100 %"
                                    if other["id"] == fs["id"]
                                    else (
                                        format_numeric(other["answer"], other["unit"])
                                        if other["type"] == "numeric"
                                        else str(other["answer"])
                                    )
                                )
                                for other in q["solution_spec"]["field_specs"]
                            }
                            assert not grade(q, AttemptRequest(response=bad_resp)).correct, (qid, fs["id"])

    # 80 retrieval cards, 6 Case Studio prompts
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

    # Source provenance: ONLY vetted link-only wcee-* IDs and all 7 used
    assert len(SOURCE_MAP["modules"]) == 17
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_WCEE_SOURCES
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

    # All 5 CSVs registered in learner_resources
    assert set(MANIFEST["learner_resources"]) == {
        "labs/ro-flux-rejection-synthetic.csv",
        "labs/settling-column-synthetic.csv",
        "labs/uvc-fluence-inactivation-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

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

    # Explicit non-operational scope disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-water-utility-audit-guide.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "potable",
        "permit",
        "pe",
        "wfi",
        "credit",
        "credentialing",
    ):
        assert term in scope_text, term

    # LF-only endings, zero raw E-notation, zero long floats across entire package
    raw_exp = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label):
        if isinstance(obj, str):
            assert not raw_exp.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk_json(item, f"{path_label}[{idx}]")
        elif isinstance(obj, dict):
            for key, val in obj.items():
                if key not in skip_keys:
                    walk_json(val, f"{path_label}.{key}")

    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            part for part in code_span.split(path.read_text(encoding="utf-8")) if not code_span.fullmatch(part)
        )
        assert not raw_exp.search(prose), path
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
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


def test_near_100_percent_items_reject_100_and_unmodified_baselines():
    tight_cases = [
        (f"{CID}-5:ro-salt-rejection-pct", ["100 %", "99.0 %", "99.5 %"]),
        (f"{CID}-6:polarized-observed-rejection-pct", ["100 %", "99.38 %", "99.0 %"]),
        (f"{CID}-8:chick-watson-inactivation-pct", ["100 %", "99.0 %", "99.9 %"]),
        (f"{CID}-15:capstone-rwtr1-obs-rejection", ["100 %", "99.26 %", "98.5 %"]),
    ]
    for qid, rejected_inputs in tight_cases:
        raw_item = BANK[qid]
        item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
        spec = item["solution_spec"]
        assert spec["tolerance"] <= 0.05, qid
        assert spec["answer"] + spec["tolerance"] < 100.0, qid
        for bad in rejected_inputs:
            assert not grade(item, AttemptRequest(response=bad)).correct, (qid, bad)


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_variant_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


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
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert wrong, qid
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


def test_symbolic_items_grade_equivalent_wrong_and_disallowed():
    cases = [
        (
            f"{CID}-3:symbolic-clarifier-overflow-velocity",
            ["Q / A_surf", "Q * A_surf**(-1)", "Q * A_surf^(-1)", "(1 / A_surf) * Q"],
            ["A_surf / Q", "Q * A_surf", "Q / (2 * A_surf)"],
            "sqrt(Q / A_surf)",
        ),
        (
            f"{CID}-5:symbolic-ro-net-permeate-flux",
            ["A_w * (dP - dPi)", "A_w * dP - A_w * dPi", "(dP - dPi) * A_w", "-A_w * (dPi - dP)"],
            ["A_w * (dP + dPi)", "(dP - dPi) / A_w", "A_w * dP"],
            "A_w * exp(dP - dPi)",
        ),
    ]
    for qid, good_exprs, wrong_exprs, disallowed_expr in cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        spec = item["solution_spec"]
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


def test_graph_items_recompute_and_grade_full_partial_and_zero():
    for qid in (
        f"{CID}-5:graph-ro-permeate-flux-vs-tmp",
        f"{CID}-8:graph-uvc-log-inactivation-vs-fluence",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        # Partial credit: first point exact, remaining points shifted far off
        partial = dict(good)
        for p in pts[1:]:
            partial[f"{p['id']}_x"] = str(p["x"] + 999)
            partial[f"{p['id']}_y"] = str(p["y"] + 999)
        bad = {**{f"{p['id']}_x": str(p["x"] + 999) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 999) for p in pts}}

        full_res = grade(item, AttemptRequest(response=good))
        partial_res = grade(item, AttemptRequest(response=partial))
        zero_res = grade(item, AttemptRequest(response=bad))

        assert full_res.correct and full_res.score == pytest.approx(item["points"]), qid
        assert not partial_res.correct
        assert 0.0 < partial_res.score < item["points"], qid
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial", qid
        assert not zero_res.correct and zero_res.score == 0.0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. RO flux-rejection CSV
    ro = {r["run_id"]: r for r in load_csv("labs/ro-flux-rejection-synthetic.csv")}
    assert len(ro) == 6
    assert all(r["data_status"] == "synthetic-original" for r in ro.values())
    assert ro["RO4"]["measured_flux_LMH"] == "" and ro["RO4"]["measured_cp_mg_L"] == ""
    for rid in ("RO1", "RO2", "RO3", "RO6"):
        row = ro[rid]
        jw_pred = 25.0 * (float(row["tmp_MPa"]) - float(row["osmotic_dp_MPa"]))
        cp_pred = float(row["feed_nacl_mg_L"]) * 0.15 / (jw_pred + 0.15)
        assert float(row["measured_flux_LMH"]) == pytest.approx(jw_pred, abs=0.05), rid
        assert float(row["measured_cp_mg_L"]) == pytest.approx(cp_pred, abs=0.05), rid
    ro5_pred = 25.0 * (float(ro["RO5"]["tmp_MPa"]) - float(ro["RO5"]["osmotic_dp_MPa"]))
    assert float(ro["RO5"]["measured_flux_LMH"]) < ro5_pred * 0.70

    # 2. Settling column CSV
    sc = {r["run_id"]: r for r in load_csv("labs/settling-column-synthetic.csv")}
    assert len(sc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in sc.values())
    assert sc["SC4"]["measured_vs_mm_s"] == ""
    for rid in ("SC1", "SC2", "SC3", "SC6"):
        row = sc[rid]
        vs_pred = calc(
            "stokes_mm_s",
            [float(row["diameter_um"]), float(row["particle_density_kg_m3"]), float(row["water_density_kg_m3"]), float(row["viscosity_Pa_s"])],
        )
        assert float(row["measured_vs_mm_s"]) == pytest.approx(vs_pred, abs=0.002), rid
    sc5_stokes = calc("stokes_mm_s", [300.0, 2650.0, RHO_W, MU_W])
    assert float(sc["SC5"]["measured_vs_mm_s"]) == pytest.approx(0.50 * sc5_stokes, abs=0.2)

    # 3. UV-C fluence inactivation CSV
    uv = {r["run_id"]: r for r in load_csv("labs/uvc-fluence-inactivation-synthetic.csv")}
    assert len(uv) == 6
    assert all(r["data_status"] == "synthetic-original" for r in uv.values())
    assert uv["UV4"]["measured_lrv"] == ""
    for rid in ("UV1", "UV2", "UV3", "UV6"):
        row = uv[rid]
        assert float(row["measured_lrv"]) == pytest.approx(0.010 * float(row["fluence_J_m2"]), abs=0.01), rid
    assert float(uv["UV5"]["measured_lrv"]) < 0.010 * float(uv["UV5"]["fluence_J_m2"]) * 0.70


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    qp = float(row["permeate_flow_m3_h"])
    rec = float(row["recovery_Y"])
    a_clar = float(row["clarifier_area_m2"])
    ph_f = float(row["feed_pH"])
    ph_s0 = float(row["feed_pHs0"])
    a_mem = float(row["membrane_area_m2"])
    km = float(row["mass_transfer_km_LMH"])
    pi_f = float(row["feed_osmotic_MPa"])
    aw = float(row["permeability_Aw_LMH_MPa"])
    dp_f = float(row["feed_tmp_MPa"])
    bs = float(row["salt_perm_Bs_LMH"])
    uvt = float(row["uvt_1cm"])
    e0 = float(row["uv_wall_irrad_W_m2"])
    b_cm = float(row["uv_path_cm"])
    v_uv = float(row["uv_volume_m3"])
    rgw = float(row["greywater_capture_rgw"])
    eta_p = float(row["pump_eff"])
    eta_erd = float(row["erd_eff"])
    sec_aux = float(row["aux_sec_kWh_m3"])
    c_fix = float(row["fixed_cost_CU_yr"])
    c_cart = float(row["cartridge_cost_CU_m3"])

    vc = (qp / rec) / a_clar
    lsi_b = calc("cap_lsi_brine", [ph_f, ph_s0, rec])
    j_nom = 1000.0 * qp / a_mem
    cp = calc("cp_mod", [j_nom, km])
    j_cap = calc("cap_jcap", [qp, rec, a_mem, km, pi_f, aw, dp_f])
    r_obs = calc("ro_rej_pct", [j_nom, bs, cp])
    tau_uv = 3600.0 * v_uv / qp
    f_uv = calc("uv_fluence", [e0, uvt, b_cm, tau_uv])
    lrv = 0.010 * f_uv
    r_loop = rgw * rec
    q_brine = (1.0 - rec) / rec
    sec_tot = calc("ro_sec_erd", [dp_f, eta_p, rec, eta_erd]) + sec_aux
    lcow = calc("cap_lcow", [qp, rec, dp_f, eta_p, eta_erd, sec_aux, c_fix, c_cart])

    fails: set[str] = set()
    if vc > 1.20 or lsi_b > 1.50:
        fails.add("pretreatment")
    if j_cap < j_nom or r_obs < 98.50:
        fails.add("membrane")
    if f_uv < 400.0 or lrv < 4.00:
        fails.add("disinfection")
    if r_loop < 0.60 or q_brine > 0.45:
        fails.add("closure")
    if sec_tot > 2.50 or lcow > 4.00:
        fails.add("energy_cost")

    return {
        "vc": vc,
        "lsi_b": lsi_b,
        "j_nom": j_nom,
        "j_cap": j_cap,
        "r_obs": r_obs,
        "f_uv": f_uv,
        "lrv": lrv,
        "r_loop": r_loop,
        "q_brine": q_brine,
        "sec_tot": sec_tot,
        "lcow": lcow,
    }, fails


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_WTR_1", "R_WTR_2"}
    m1, f1 = eval_capstone(rehearsal["R_WTR_1"])
    assert m1["vc"] == pytest.approx(0.889, abs=0.002)
    assert m1["lsi_b"] == pytest.approx(0.804, abs=0.002)
    assert m1["j_cap"] == pytest.approx(23.69, abs=0.05)
    assert m1["r_obs"] == pytest.approx(99.046, abs=0.01)
    assert m1["f_uv"] == pytest.approx(433.6, abs=0.5)
    assert m1["sec_tot"] == pytest.approx(1.315, abs=0.005)
    assert m1["lcow"] == pytest.approx(3.297, abs=0.01)
    assert f1 == set()

    m2, f2 = eval_capstone(rehearsal["R_WTR_2"])
    assert m2["f_uv"] == pytest.approx(256.7, abs=0.5)
    assert m2["sec_tot"] == pytest.approx(2.618, abs=0.01)
    assert m2["lcow"] == pytest.approx(4.893, abs=0.01)
    assert f2 == {"membrane", "disinfection", "energy_cost"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_WTR_1", "P_WTR_2", "P_WTR_3", "P_WTR_4"}
    expected_fails = {
        "P_WTR_1": {"pretreatment", "energy_cost"},
        "P_WTR_2": set(),
        "P_WTR_3": {"membrane", "disinfection"},
        "P_WTR_4": {"closure", "energy_cost"},
    }
    for cid, exp in expected_fails.items():
        metrics, fails = eval_capstone(candidates[cid])
        assert fails == exp, (cid, fails, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("0.889", "+0.804", "23.69", "99.046", "433.6", "3.297", "256.7", "4.893", "+1.754", "3.127", "4.573"):
        assert token in worked, token
