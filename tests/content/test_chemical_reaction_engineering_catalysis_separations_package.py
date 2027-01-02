"""Heterogeneous Catalysis, Non-Ideal Reactors & Advanced Separation Processes 0.3.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
near-100% tight-tolerance checks, and non-operational safety scope tests.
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
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/chemical-reaction-engineering-catalysis-separations"
CID = "chemical-reaction-engineering-catalysis-separations"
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

ALLOWED_CREC_SOURCES = {
    "crec-mit-10-37",
    "crec-mit-10-34",
    "crec-mit-10-490",
    "crec-mit-2-51",
    "crec-nist-kinetics",
    "crec-nist-webbook",
    "crec-openstax-kinetics",
}

R_GAS = 8.3145
G_ACCEL = 9.81
BET_FACTOR = (6.02214076e23 * 0.162e-18) / 22414.0


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eta_sphere(phi: float) -> float:
    return (3.0 / (phi * phi)) * (phi / math.tanh(phi) - 1.0)


def ergun_dp(length_m: float, mu: float, rho: float, eps: float, dp_m: float, us: float) -> float:
    visc = 150.0 * mu * ((1.0 - eps) ** 2) * us / ((eps**3) * (dp_m**2))
    inert = 1.75 * rho * (1.0 - eps) * (us**2) / ((eps**3) * dp_m)
    return length_m * (visc + inert)


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "langmuir":
        ka, pa = p
        return (ka * pa) / (1.0 + ka * pa)
    if family == "langmuir_dissoc":
        kd, pd = p
        root = math.sqrt(kd * pd)
        return root / (1.0 + root)
    if family == "langmuir_comp":
        kpa, kpi = p
        return kpa / (1.0 + kpa + kpi)
    if family == "bet_area":
        slope, intercept = p
        return (1.0 / (slope + intercept)) * BET_FACTOR
    if family == "tof":
        rate, wt_frac, mw, disp = p
        c_sites = (wt_frac * 1000.0 / mw) * disp
        return rate / c_sites
    if family == "lhhw1":
        krxn, ka, ca, kb_cb = p
        return (krxn * ka * ca) / (1.0 + ka * ca + kb_cb)
    if family == "lhhw2":
        k2, ka_ca, kb_cb = p
        return (k2 * ka_ca * kb_cb) / ((1.0 + ka_ca + kb_cb) ** 2)
    if family == "eley_rideal":
        ker, ka, ca, cb = p
        return (ker * ka * ca * cb) / (1.0 + ka * ca)
    if family == "frossling_kc":
        rep, sc, dab, dp = p
        sh = 2.0 + 0.6 * math.sqrt(rep) * (sc ** (1.0 / 3.0))
        return sh * dab / dp
    if family == "film_cas":
        cab, ks, kc = p
        return cab / (1.0 + ks / kc)
    if family == "mears_cm":
        robs, rhob, rp, order, kc, cab = p
        return (robs * rhob * rp * order) / (kc * cab)
    if family == "film_dt":
        dhr, robs, rhop, rp, h = p
        return (dhr * robs * rhop * rp) / (3.0 * h)
    if family == "mears_chih":
        ea, dt, tb = p
        return (ea * dt) / (R_GAS * tb * tb)
    if family == "bosanquet_de":
        dab, dk, epsp, taup = p
        dpore = 1.0 / (1.0 / dab + 1.0 / dk)
        return (epsp / taup) * dpore
    if family == "knudsen_cm2_s":
        dpore_m, temp_k, mw_kg = p
        return 1e4 * (dpore_m / 3.0) * math.sqrt(8.0 * R_GAS * temp_k / (math.pi * mw_kg))
    if family == "thiele":
        rp, kv, de = p
        return rp * math.sqrt(kv / de)
    if family == "eta_sphere":
        return eta_sphere(p[0])
    if family == "weisz_prater":
        robs, rhop, rp, de, cas = p
        return (robs * rhop * rp * rp) / (de * cas)
    if family == "prater_dt":
        dhr, de, cas, lam = p
        return (dhr * de * cas) / lam
    if family == "wheeler_diff_pct":
        s_ratio = p[0]
        rs = math.sqrt(s_ratio)
        return 100.0 * (rs / (1.0 + rs)) * (rs ** (1.0 / (1.0 - rs)))
    if family == "exp_decay":
        kd, t = p
        return math.exp(-kd * t)
    if family == "sint_decay":
        ks, t = p
        return 1.0 / (1.0 + ks * t)
    if family == "temp_ramp":
        t0, ea, act = p
        return 1.0 / (1.0 / t0 + (R_GAS / ea) * math.log(act))
    if family == "cyc_act":
        kd, trun, treg = p
        return (1.0 - math.exp(-kd * trun)) / (kd * (trun + treg))
    if family == "pfr_x_pct":
        return 100.0 * (1.0 - math.exp(-p[0]))
    if family == "ergun":
        return ergun_dp(*p)
    if family == "mf_dp":
        eps_mf, rhop, rhog, l_mf = p
        return (1.0 - eps_mf) * (rhop - rhog) * G_ACCEL * l_mf
    if family == "umf_mm_s":
        rhop, rhog, dp_m, eps_mf, mu = p
        return 1000.0 * (rhop - rhog) * G_ACCEL * (dp_m**2) * (eps_mf**3) / (
            150.0 * mu * (1.0 - eps_mf)
        )
    if family == "fb_x_pct":
        nbe, dae = p
        neff = (nbe * dae) / (nbe + dae)
        return 100.0 * (1.0 - math.exp(-neff))
    if family == "trickle_keff":
        klagl, klsals, etakv, fw = p
        return 1.0 / (1.0 / klagl + 1.0 / klsals + 1.0 / (etakv * fw))
    if family == "cstr_tc":
        t0, ta, kappa = p
        return (t0 + kappa * ta) / (1.0 + kappa)
    if family == "cstr_xeb_pct":
        kappa, temp, tc, dt_ad = p
        return 100.0 * (1.0 + kappa) * (temp - tc) / dt_ad
    if family == "semenov_dt":
        ta, ea = p
        return R_GAS * (ta**2) / ea
    if family == "semenov_psi":
        qgen, ua, ta, ea = p
        return qgen / (ua * calc("semenov_dt", [ta, ea]))
    if family == "tis_x_pct":
        da, n_tanks = p
        return 100.0 * (1.0 - (1.0 + da / n_tanks) ** (-n_tanks))
    if family == "closed_pe_var":
        pe = p[0]
        return (2.0 / pe) - (2.0 / (pe * pe)) * (1.0 - math.exp(-pe))
    if family == "ads_langmuir":
        qm, kl, c0 = p
        return (qm * kl * c0) / (1.0 + kl * c0)
    if family == "ads_freundlich":
        kf, c0, inv_n = p
        return kf * (c0**inv_n)
    if family == "ads_tst":
        rhob, q0, length_m, us, c0 = p
        return (rhob * q0 * length_m) / (us * c0)
    if family == "ads_tb":
        tst, lub, length_m = p
        return tst * (1.0 - lub / length_m)
    if family == "bohart_adams":
        kba_c0, tst, t = p
        return 1.0 / (1.0 + math.exp(kba_c0 * (tst - t)))
    if family == "hetp_min":
        a_t, b_t, c_t = p
        return a_t + 2.0 * math.sqrt(b_t * c_t)
    if family == "purnell_rs":
        n_p, alpha, k2 = p
        return (math.sqrt(n_p) / 4.0) * ((alpha - 1.0) / alpha) * (k2 / (1.0 + k2))
    if family == "pv_beta":
        xw, yw = p
        return (yw / (1.0 - yw)) / (xw / (1.0 - xw))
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
    if family == "psa_working_capacity":
        qf, qp = p
        return qf - qp
    if family == "psa_capture":
        m, qf, qp = p
        return m * (qf - qp)
    if family == "psa_cycle_time":
        ncap, ff, yf = p
        return ncap / (ff * yf)
    if family == "quotient":
        return p[0] / p[1]
    if family == "psa_repress":
        v, dp, temp = p
        return v * dp / (R_GAS * temp)
    if family == "b_recovery_pct":
        nf, yf, np_, yp = p
        return 100.0 * np_ * (1.0 - yp) / (nf * (1.0 - yf))
    if family == "langmuir_wc":
        qm, kf, kp, pres = p
        return qm * (kf * pres / (1.0 + kf * pres) - kp * pres / (1.0 + kp * pres))
    if family == "product":
        return p[0] * p[1]
    if family == "retentate_x":
        z, theta, yp = p
        return (z - theta * yp) / (1.0 - theta)
    if family == "permeate_y":
        z, theta, xr = p
        return (z - (1.0 - theta) * xr) / theta
    if family == "permeate_recovery_pct":
        theta, yp, z = p
        return 100.0 * theta * yp / z
    if family == "crossflow_x":
        alpha, z, theta = p
        lo, hi = 0.0, z
        target = math.log(1.0 - theta) * (alpha - 1.0)
        for _ in range(200):
            mid = (lo + hi) / 2.0
            val = math.log((mid / z) / (((1.0 - mid) / (1.0 - z)) ** alpha))
            if val < target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0
    if family == "membrane_area_mid":
        f0, theta, z, xr, pres, kb, ka = p
        xavg = (z + xr) / 2.0
        return f0 * theta / (pres * (kb + (ka - kb) * xavg))
    if family == "purity_drop_pp":
        alpha, z, t_hi, t_lo = p
        def y_at(theta):
            xr = calc("crossflow_x", [alpha, z, theta])
            return (z - (1.0 - theta) * xr) / theta
        return 100.0 * (y_at(t_hi) - y_at(t_lo))
    if family == "cap_metric":
        key, kwargs = p
        m, _ = eval_capstone_kwargs(**kwargs)
        return m[key]
    raise AssertionError(f"Unknown calc family: {family}")


def eval_capstone_kwargs(**overrides) -> tuple[dict[str, float], set[str]]:
    base = dict(
        rp=0.0020, kv=1.20, de=1.0e-6, kc=0.025, kd=0.0020, trun=200.0, lbed=2.00, us=0.30,
        eps=0.40, mu=2.5e-5, rhof=1.20, ntis=8.0, vbed=0.40, ca0=5.0, dhr=45000.0, ea=80000.0,
        ta=480.0, ua=9000.0, rhoads=500.0, q0=80.0, lads=1.20, uads=8.0, cimp=80.0, lub=0.20,
        rsolv=95.0, sec_rxn=0.55, sec_sep=0.75, cfix=24000.0, mcat=100.0, mprod=12000.0, sratio=5.0,
    )
    base.update(overrides)
    phi = base["rp"] * math.sqrt(base["kv"] / base["de"])
    eta = eta_sphere(phi)
    c_wp = eta * phi * phi
    da_ext = (eta * base["kv"] * base["rp"]) / (3.0 * base["kc"])
    eta_ov = eta / (1.0 + da_ext)
    a_bar = (1.0 - math.exp(-base["kd"] * base["trun"])) / (base["kd"] * base["trun"])
    da_eff = eta_ov * a_bar * base["kv"] * (1.0 - base["eps"]) * (base["lbed"] / base["us"])
    x_rxn = 100.0 * (1.0 - (1.0 + da_eff / base["ntis"]) ** (-base["ntis"]))
    dp_bed = ergun_dp(base["lbed"], base["mu"], base["rhof"], base["eps"], 2.0 * base["rp"], base["us"])
    dt_crit = R_GAS * (base["ta"] ** 2) / base["ea"]
    q_rxn0 = base["vbed"] * (1.0 - base["eps"]) * eta_ov * base["kv"] * base["ca0"] * base["dhr"]
    psi_th = q_rxn0 / (base["ua"] * dt_crit)
    t_st = (base["rhoads"] * base["q0"] * base["lads"]) / (base["uads"] * base["cimp"])
    t_b = t_st * (1.0 - base["lub"] / base["lads"])
    sec_tot = base["sec_rxn"] + base["sec_sep"]
    lprc = (
        (base["cfix"] + base["mcat"] * 40.0) / base["mprod"]
        + sec_tot * 0.15
        + base["sratio"] * (1.0 - base["rsolv"] / 100.0) * 2.00
    )
    fails: set[str] = set()
    if eta_ov < 0.55 or da_ext > 0.15:
        fails.add("transport")
    if x_rxn < 80.0 or dp_bed > 25000.0:
        fails.add("reactor")
    if psi_th > 0.300:
        fails.add("thermal")
    if t_b < 48.0 or base["rsolv"] < 92.0:
        fails.add("separation")
    if sec_tot > 2.00 or lprc > 4.50:
        fails.add("economics")
    return {
        "phi": phi, "eta": eta, "c_wp": c_wp, "da_ext": da_ext, "eta_ov": eta_ov,
        "a_bar": a_bar, "da_eff": da_eff, "x_rxn": x_rxn, "dp_bed": dp_bed,
        "dt_crit": dt_crit, "q_rxn0": q_rxn0, "psi_th": psi_th,
        "t_st": t_st, "t_b": t_b, "sec_tot": sec_tot, "lprc": lprc,
    }, fails


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    return eval_capstone_kwargs(
        rp=float(row["pellet_radius_m"]),
        kv=float(row["intrinsic_kv_1_s"]),
        de=float(row["eff_diffusivity_m2_s"]),
        kc=float(row["film_kc_m_s"]),
        kd=float(row["deact_kd_1_h"]),
        trun=float(row["run_time_h"]),
        lbed=float(row["bed_length_m"]),
        us=float(row["superficial_vel_m_s"]),
        eps=float(row["bed_voidage"]),
        mu=float(row["fluid_visc_Pa_s"]),
        rhof=float(row["fluid_density_kg_m3"]),
        ntis=float(row["tis_tanks_N"]),
        vbed=float(row["bed_volume_m3"]),
        ca0=float(row["feed_conc_mol_m3"]),
        dhr=float(row["rxn_enthalpy_J_mol"]),
        ea=float(row["activation_ea_J_mol"]),
        ta=float(row["coolant_temp_K"]),
        ua=float(row["jacket_UA_W_K"]),
        rhoads=float(row["ads_density_kg_m3"]),
        q0=float(row["ads_loading_mg_g"]),
        lads=float(row["ads_length_m"]),
        uads=float(row["ads_vel_m_h"]),
        cimp=float(row["imp_conc_mg_L"]),
        lub=float(row["ads_lub_m"]),
        rsolv=float(row["solvent_rec_pct"]),
        sec_rxn=float(row["rxn_sec_kWh_kg"]),
        sec_sep=float(row["sep_sec_kWh_kg"]),
        cfix=float(row["fixed_cost_CU_yr"]),
        mcat=float(row["cat_mass_kg"]),
        mprod=float(row["annual_prod_kg_yr"]),
        sratio=float(row["solvent_ratio_kg_kg"]),
    )


NUM_CASES = [
    (f"{CID}-1:langmuir-fractional-coverage", "langmuir", [4.00, 0.50]),
    (f"{CID}-1:dissociative-langmuir-coverage", "langmuir_dissoc", [16.0, 0.25]),
    (f"{CID}-1:bet-specific-surface-area", "bet_area", [0.01960, 0.00040]),
    (f"{CID}-1:active-site-turnover-frequency", "tof", [0.0150, 0.020, 100.0, 0.250]),
    (f"{CID}-2:lhhw-single-site-rate", "lhhw1", [0.080, 2.50, 0.80, 0.0]),
    (f"{CID}-2:lhhw-dual-site-rate", "lhhw2", [0.400, 2.00, 1.00]),
    (f"{CID}-2:eley-rideal-rate", "eley_rideal", [0.050, 4.00, 0.75, 1.20]),
    (f"{CID}-2:apparent-activation-energy-ads", "exact", [92.0 - 38.0]),
    (f"{CID}-3:frossling-film-kc", "frossling_kc", [64.0, 1.00, 2.0e-5, 0.0040]),
    (f"{CID}-3:external-damkohler-surface-conc", "film_cas", [10.0, 0.0680, 0.0340]),
    (f"{CID}-3:mears-mass-transfer-index", "mears_cm", [0.0120, 850.0, 0.0020, 1.0, 0.0340, 10.0]),
    (f"{CID}-3:external-film-temp-rise", "film_dt", [60000.0, 0.0120, 1500.0, 0.0020, 120.0]),
    (f"{CID}-4:bosanquet-effective-diffusivity", "bosanquet_de", [0.200, 0.0500, 0.450, 3.00]),
    (f"{CID}-4:knudsen-pore-diffusivity", "knudsen_cm2_s", [20.0e-9, 500.0, 0.04401]),
    (f"{CID}-4:spherical-thiele-modulus", "thiele", [0.200, 1.35, 0.00600]),
    (f"{CID}-4:spherical-effectiveness-factor", "eta_sphere", [3.000]),
    (f"{CID}-5:weisz-prater-modulus", "weisz_prater", [0.0250, 1400.0, 0.0020, 5.0e-7, 10.0]),
    (f"{CID}-5:falsified-activation-energy", "exact", [(110.0 + 6.0) / 2.0]),
    (f"{CID}-5:prater-max-core-temp-rise", "prater_dt", [80000.0, 6.0e-7, 15.0, 0.240]),
    (f"{CID}-5:wheeler-diffusive-peak-yield", "wheeler_diff_pct", [16.0]),
    (f"{CID}-6:first-order-coking-activity", "exp_decay", [0.0040, 200.0]),
    (f"{CID}-6:second-order-sintering-activity", "sint_decay", [0.0050, 400.0]),
    (f"{CID}-6:constant-activity-temp-ramp", "temp_ramp", [500.0, 80000.0, 0.40]),
    (f"{CID}-6:cycle-average-activity-regen", "cyc_act", [0.0050, 200.0, 20.0]),
    (f"{CID}-7:ergun-packed-bed-dp", "ergun", [2.00, 2.5e-5, 1.20, 0.40, 0.0040, 0.40]),
    (f"{CID}-7:isothermal-pbr-pressure-ratio", "exact", [math.sqrt(1.0 - 0.0060 * 60.0)]),
    (f"{CID}-7:variable-molar-volumetric-expansion", "exact", [(1.0 + 0.50 * 2.0 * 0.60) / 0.80]),
    (f"{CID}-7:adiabatic-temperature-rise-dilute", "exact", [(50000.0 * 0.080) / 40.0]),
    (f"{CID}-8:fluidized-bed-mf-dp", "mf_dp", [0.450, 1800.0, 1.20, 1.50]),
    (f"{CID}-8:viscous-minimum-fluidization-vel", "umf_mm_s", [1800.0, 1.20, 1.0e-4, 0.450, 2.0e-5]),
    (f"{CID}-8:bubbling-two-phase-conversion", "fb_x_pct", [2.00, 8.00]),
    (f"{CID}-8:trickle-bed-effective-rate", "trickle_keff", [0.250, 0.500, 0.200, 0.800]),
    (f"{CID}-9:cstr-effective-coolant-temp", "cstr_tc", [320.0, 300.0, 3.00]),
    (f"{CID}-9:cstr-energy-balance-conversion", "cstr_xeb_pct", [3.00, 365.0, 305.0, 300.0]),
    (f"{CID}-9:semenov-critical-temp-scale", "semenov_dt", [400.0, 80000.0]),
    (f"{CID}-9:semenov-runaway-number", "semenov_psi", [120.0, 30.0, 400.0, 80000.0]),
    (f"{CID}-10:tis-effective-tank-count", "exact", [(40.0**2) / 320.0]),
    (f"{CID}-10:tis-first-order-conversion", "tis_x_pct", [2.50, 5.00]),
    (f"{CID}-10:closed-closed-axial-dispersion-var", "closed_pe_var", [10.0]),
    (f"{CID}-10:rtd-dead-volume-fraction", "exact", [100.0 * (1.0 - 40.0 / 50.0)]),
    (f"{CID}-11:langmuir-adsorber-loading", "ads_langmuir", [120.0, 0.040, 50.0]),
    (f"{CID}-11:freundlich-adsorber-loading", "ads_freundlich", [12.0, 64.0, 0.50]),
    (f"{CID}-11:stoichiometric-breakthrough-time", "ads_tst", [500.0, 80.0, 1.20, 7.20, 50.0]),
    (f"{CID}-11:lub-breakthrough-time", "ads_tb", [48000.0 / 360.0, 0.150, 1.20]),
    (f"{CID}-12:van-deemter-min-hetp", "hetp_min", [0.200, 0.090, 0.040]),
    (f"{CID}-12:purnell-chromatographic-resolution", "purnell_rs", [1600.0, 1.25, 3.00]),
    (f"{CID}-12:smb-triangle-feed-flow", "exact", [0.500 * (2.40 - 1.50)]),
    (f"{CID}-12:pervaporation-separation-factor", "pv_beta", [0.100, 0.960]),
    (f"{CID}-13:lab-adsorption-lub-extract", "exact", [0.60 - 40.0 / ((120.0 - 40.0) / (1.40 - 0.60))]),
    (f"{CID}-13:lab-pe6-isothermal-rate", "exact", [eta_sphere(4.0) * 10.0]),
    (f"{CID}-14:crf-annualized-rig-capex", "crf_ann", [24000.0, 0.06, 8]),
    (f"{CID}-14:gum-thiele-quadrature-uncertainty", "rss_weighted", [(1.0, 3.0), (0.5, 6.0), (-0.5, 8.0)]),
    (f"{CID}-15:capstone-rcat1-overall-eta", "cap_metric", ["eta_ov", {}]),
    (f"{CID}-15:capstone-rcat1-conversion-pct", "cap_metric", ["x_rxn", {}]),
    (f"{CID}-16:synthesis-hot-upset-psi", "cap_metric", ["psi_th", {"kv": 2.40, "kd": 0.0060}]),
    (f"{CID}-16:synthesis-hot-upset-conversion-pct", "cap_metric", ["x_rxn", {"kv": 2.40, "kd": 0.0060}]),
    (f"{CID}-17:case-m2-crushed-rate", "exact", [12.0 / 1.0]),
    (f"{CID}-17:case-koros-nowak-snr", "exact", [abs(3.00 - 1.50) / 0.40]),
    (f"{CID}-18:psa-working-capacity", "psa_working_capacity", [2.40, 0.400]),
    (f"{CID}-18:psa-cycle-capture", "psa_capture", [25.0, 2.40, 0.400]),
    (f"{CID}-18:psa-cycle-time", "psa_cycle_time", [50.0, 0.0500, 0.110]),
    (f"{CID}-18:psa-purge-to-feed-ratio", "quotient", [20.0, 500.0]),
    (f"{CID}-18:psa-repressurization-moles", "psa_repress", [0.0500, 105000.0, 300.0]),
    (f"{CID}-18:psa-b-recovery-pct", "b_recovery_pct", [400.0, 0.120, 340.0, 0.015]),
    (f"{CID}-18:tsa-langmuir-working-capacity", "langmuir_wc", [4.00, 8.00, 0.800, 0.500]),
    (f"{CID}-19:membrane-permeate-flow", "product", [100.0, 0.400]),
    (f"{CID}-19:membrane-retentate-composition", "retentate_x", [0.300, 0.500, 0.550]),
    (f"{CID}-19:membrane-permeate-recovery-pct", "permeate_recovery_pct", [0.500, 0.550, 0.300]),
    (f"{CID}-19:membrane-crossflow-retentate", "crossflow_x", [4.00, 0.300, 0.500]),
    (f"{CID}-19:membrane-area-midpoint", "membrane_area_mid", [100.0, 0.500, 0.300, 0.1017, 500.0, 2.0e-4, 8.0e-4]),
    (f"{CID}-19:membrane-purity-drop-tradeoff", "purity_drop_pp", [4.00, 0.300, 0.400, 0.600]),
]

VARIANT_CASES = [
    (f"{CID}-1:langmuir-fractional-coverage", "q-02", "langmuir", [6.00, 0.50]),
    (f"{CID}-2:lhhw-single-site-rate", "q-02", "lhhw1", [0.080, 2.50, 1.60, 0.0]),
    (f"{CID}-3:frossling-film-kc", "q-02", "frossling_kc", [100.0, 1.00, 2.0e-5, 0.0040]),
    (f"{CID}-4:bosanquet-effective-diffusivity", "q-02", "bosanquet_de", [0.300, 0.0600, 0.500, 2.50]),
    (f"{CID}-5:weisz-prater-modulus", "q-02", "weisz_prater", [0.0250, 1400.0, 0.00025, 5.0e-7, 10.0]),
    (f"{CID}-6:first-order-coking-activity", "q-02", "exp_decay", [0.0040, 300.0]),
    (f"{CID}-7:ergun-packed-bed-dp", "q-02", "ergun", [2.00, 2.5e-5, 1.20, 0.40, 0.0040, 0.60]),
    (f"{CID}-8:fluidized-bed-mf-dp", "q-02", "mf_dp", [0.450, 1800.0, 1.20, 2.00]),
    (f"{CID}-9:cstr-effective-coolant-temp", "q-02", "cstr_tc", [320.0, 300.0, 1.00]),
    (f"{CID}-10:tis-effective-tank-count", "q-02", "exact", [(40.0**2) / 160.0]),
    (f"{CID}-11:langmuir-adsorber-loading", "q-02", "ads_langmuir", [120.0, 0.040, 75.0]),
    (f"{CID}-12:van-deemter-min-hetp", "q-02", "hetp_min", [0.150, 0.160, 0.040]),
    (f"{CID}-13:lab-adsorption-lub-extract", "q-02", "exact", [0.80 - 55.0 / ((135.0 - 55.0) / (1.60 - 0.80))]),
    (f"{CID}-14:crf-annualized-rig-capex", "q-02", "crf_ann", [30000.0, 0.05, 10]),
    (f"{CID}-15:capstone-rcat1-overall-eta", "q-02", "cap_metric", ["eta_ov", {"rp": 0.0018, "kv": 1.35, "kc": 0.030}]),
    (f"{CID}-16:synthesis-hot-upset-psi", "q-02", "cap_metric", ["psi_th", {"kv": 1.80, "kd": 0.0040}]),
    (f"{CID}-17:case-m2-crushed-rate", "q-02", "exact", [12.0 / 4.0]),
    (f"{CID}-18:psa-working-capacity", "q-02", "psa_working_capacity", [2.80, 0.500]),
    (f"{CID}-18:psa-working-capacity", "q-03", "psa_working_capacity", [3.00, 0.600]),
    (f"{CID}-18:psa-purge-to-feed-ratio", "q-02", "quotient", [24.0, 480.0]),
    (f"{CID}-18:psa-purge-to-feed-ratio", "q-03", "quotient", [15.0, 500.0]),
    (f"{CID}-18:psa-repressurization-moles", "q-02", "psa_repress", [0.0400, 90000.0, 300.0]),
    (f"{CID}-18:psa-repressurization-moles", "q-03", "psa_repress", [0.0600, 120000.0, 300.0]),
    (f"{CID}-19:membrane-permeate-flow", "q-02", "product", [120.0, 0.350]),
    (f"{CID}-19:membrane-permeate-flow", "q-03", "product", [80.0, 0.450]),
    (f"{CID}-19:membrane-retentate-composition", "q-02", "retentate_x", [0.360, 0.500, 0.600]),
    (f"{CID}-19:membrane-retentate-composition", "q-03", "retentate_x", [0.240, 0.400, 0.450]),
    (f"{CID}-19:membrane-crossflow-retentate", "q-02", "crossflow_x", [4.00, 0.360, 0.500]),
    (f"{CID}-19:membrane-crossflow-retentate", "q-03", "crossflow_x", [4.00, 0.240, 0.500]),
]

HOT_CAP, _ = eval_capstone_kwargs(kv=2.40, kd=0.0060)

DI_CASES = [
    (f"{CID}-1:competitive-spectator-coverage-audit", "theta_a_inh", "langmuir_comp", [2.0, 3.0]),
    (f"{CID}-2:product-inhibition-lhhw-audit", "r_inhibited", "lhhw1", [0.080, 1.0, 1.0, 4.0]),
    (f"{CID}-3:mears-heat-transfer-audit", "chi_h", "mears_chih", [80000.0, 6.00, 500.0]),
    (f"{CID}-4:pellet-crushing-effectiveness-audit", "eta_crushed", "eta_sphere", [1.500]),
    (f"{CID}-5:arrhenius-bend-order-audit", "n_app_strong", "exact", [(2.0 + 1.0) / 2.0]),
    (f"{CID}-6:tos-pfr-conversion-decay-audit", "x_200h_pct", "pfr_x_pct", [2.50 * math.exp(-0.80)]),
    (f"{CID}-7:pellet-halving-ergun-audit", "dp_crushed_pa", "ergun", [2.00, 2.5e-5, 1.20, 0.40, 0.0020, 0.40]),
    (f"{CID}-8:bubble-bypass-coalescence-audit", "x_bypass_pct", "fb_x_pct", [0.80, 8.00]),
    (f"{CID}-9:jacket-fouling-runaway-audit", "psi_fouled", "semenov_psi", [120.0, 15.0, 400.0, 80000.0]),
    (f"{CID}-10:pfr-vs-tis-shortfall-audit", "x_pfr_pct", "pfr_x_pct", [2.50]),
    (f"{CID}-11:bohart-adams-effluent-audit", "c_ratio_120h", "bohart_adams", [0.150, 48000.0 / 360.0, 120.0]),
    (f"{CID}-12:pervaporation-psi-azeotrope-audit", "psi_pv", "exact", [1.50 * (216.0 - 1.0)]),
    (f"{CID}-13:lab-pe5-film-starvation-audit", "pe5_deficit_pct", "exact", [100.0 * (eta_sphere(5.0) * 10.0 - 2.65) / (eta_sphere(5.0) * 10.0)]),
    (f"{CID}-14:gum-variance-share-de-audit", "de_var_share_pct", "var_share_pct", [(-0.5, 8.0), (1.0, 3.0), (0.5, 6.0)]),
    (f"{CID}-15:capstone-pcat4-lprc-audit", "pcat4_lprc", "cap_metric", ["lprc", {"lads": 0.70, "lub": 0.25, "rsolv": 82.0, "sec_sep": 1.60, "cfix": 30000.0}]),
    (f"{CID}-16:synthesis-cooling-restore-audit", "ua_min_w_k", "exact", [HOT_CAP["q_rxn0"] / (0.300 * HOT_CAP["dt_crit"])]),
    (f"{CID}-17:case-crush-probe-snr-audit", "snr_crush", "exact", [abs(12.00 - 6.00) / 0.40]),
    (f"{CID}-18:psa-cycle-balance-audit", "q_wc", "psa_working_capacity", [2.10, 0.300]),
    (f"{CID}-19:membrane-stage-balance-audit", "y_p", "permeate_y", [0.300, 0.500, 0.0500]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 19
    for assessment in assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(
            BANK[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_provenance_sources_units_and_non_operational_safety():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Heterogeneous Catalysis, Non-Ideal Reactors & Advanced Separation Processes"
    )
    assert MANIFEST["domain"] == "Chemical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.3.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "chemical-engineering-foundations",
        "thermodynamics",
        "heat-mass-transfer",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "physical-chemistry",
        "chemical-process-design-scale-up",
        "fluid-mechanics",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 19
    assert len(MANIFEST["outcomes"]) == 7
    assert len(MANIFEST["lesson_objectives"]) == 57
    assert sum(1 for p in COURSE.rglob("*") if p.is_file()) == 32

    # Backticked prerequisite course IDs in syllabus.md
    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.3.0." in syllabus_text
    for prereq_id in (
        MANIFEST["prerequisites"]["course_ids"] + MANIFEST["prerequisites"]["recommended_course_ids"]
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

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
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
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
        assert set(module["source_ids"]) <= ALLOWED_CREC_SOURCES

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-catalysis-separations-audit-guide.md"

    # Exact 118 questions and type breakdown
    assert len(BANK) == 142
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 71,
        "symbolic": 4,
        "graph": 3,
        "single_choice": 19,
        "multiple_select": 19,
        "data_interpretation": 19,
        "structured": 7,
    }
    assert len(NUM_CASES) == 71
    assert len(VARIANT_CASES) == 29
    assert len(DI_CASES) == 19

    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 29
    assert len({qid for qid, _ in variants}) == 23

    # Units valid, multiple_select has false distractor, near-100% numeric AND DI guard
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
                        if fs["answer"] >= 90.0:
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
    assert len(CARDS) == 88
    assert len({c["id"] for c in CARDS}) == 88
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
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(crit["points"] == 0 for c in CASES for crit in c["rubric"])

    # Source provenance: ONLY vetted link-only crec-* IDs and all 7 used
    assert len(SOURCE_MAP["modules"]) == 19
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_CREC_SOURCES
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
        "labs/pellet-effectiveness-synthetic.csv",
        "labs/rtd-tracer-synthetic.csv",
        "labs/adsorption-breakthrough-synthetic.csv",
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

    # Explicit non-operational safety and scope disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-catalysis-separations-audit-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "hazardous",
        "pressure-vessel",
        "asme",
        "pe",
        "credit",
        "credentialing",
        "hobby",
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
            part
            for part in code_span.split(path.read_text(encoding="utf-8"))
            if not code_span.fullmatch(part)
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


def test_near_100_percent_items_reject_100_and_out_of_tolerance():
    tight_cases = [
        (f"{CID}-15:capstone-rcat1-conversion-pct", ["100 %", "95.0 %", "90.0 %"]),
        (f"{CID}-16:synthesis-hot-upset-conversion-pct", ["100 %", "92.21 %", "96.5 %"]),
        (f"{CID}-19:membrane-permeate-recovery-pct", ["100 %", "95.0 %", "85.0 %"]),
    ]
    for qid, rejected_inputs in tight_cases:
        item = BANK[qid]
        spec = item["solution_spec"]
        assert spec["answer"] > 90.0 and spec["answer"] + spec["tolerance"] < 100.0, qid
        for bad in rejected_inputs:
            assert not grade(item, AttemptRequest(response=bad)).correct, (qid, bad)


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_variant_recompute_and_grade(
    qid: str, vid: str, family: str, params: list
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade_with_negative_perturbation(
    qid: str, fid: str, family: str, params: list
):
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
    wrong_high = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_low = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_high, spec["unit"])})
    ).correct, (qid, fid)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_low, spec["unit"])})
    ).correct, (qid, fid)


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
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-2:symbolic-lhhw-single-site-rate",
                "(K_A * C_A * k_rxn) / (K_A * C_A + 1)",
                "k_rxn * C_A / (1 + K_A * C_A)",
            ),
            (
                f"{CID}-3:symbolic-cstr-damkohler-conversion",
                "1 - 1 / (1 + Da)",
                "1 / (1 + Da)",
            ),
            (
                f"{CID}-18:symbolic-langmuir-working-capacity",
                "q_m * b * (p_H / (1 + b * p_H) - p_L / (1 + b * p_L))",
                "q_m * b * p_H / (1 + b * p_H)",
            ),
            (
                f"{CID}-19:symbolic-stagecut-retentate",
                "(z - y_p * theta) / (1 - theta)",
                "(z + theta * y_p) / (1 - theta)",
            ),
        ],
        (
            f"{CID}-4:graph-spherical-effectiveness-vs-thiele",
            f"{CID}-11:graph-breakthrough-vs-bed-volumes",
            f"{CID}-19:graph-membrane-purity-vs-stage-cut",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    # Verify explicit transcendental rejection via courselab.symbolic.equivalent
    lhhw = BANK[f"{CID}-2:symbolic-lhhw-single-site-rate"]["solution_spec"]
    with pytest.raises(SymbolicExpressionError):
        equivalent("exp(k_rxn * K_A * C_A)", lhhw["expression"], lhhw["variables"], lhhw["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Pellet effectiveness CSV
    pe = {r["run_id"]: r for r in load_csv("labs/pellet-effectiveness-synthetic.csv")}
    assert len(pe) == 6
    assert all(r["data_status"] == "synthetic-original" for r in pe.values())
    assert pe["PE4"]["measured_rate_mol_m3_s"] == ""
    for rid in ("PE1", "PE2", "PE3", "PE6"):
        row = pe[rid]
        phi = (float(row["pellet_radius_mm"]) / 10.0) * math.sqrt(
            float(row["intrinsic_kv_1_s"]) / float(row["effective_diffusivity_cm2_s"])
        )
        assert float(row["thiele_phi"]) == pytest.approx(phi, abs=0.01), rid
        r_pred = eta_sphere(phi) * float(row["intrinsic_kv_1_s"]) * float(row["surface_conc_mol_m3"])
        assert float(row["measured_rate_mol_m3_s"]) == pytest.approx(r_pred, abs=0.02), rid
    pe5_iso = eta_sphere(5.0) * 10.0
    assert float(pe["PE5"]["measured_rate_mol_m3_s"]) < pe5_iso * 0.60

    # 2. RTD tracer CSV
    rt = {r["run_id"]: r for r in load_csv("labs/rtd-tracer-synthetic.csv")}
    assert len(rt) == 6
    assert all(r["data_status"] == "synthetic-original" for r in rt.values())
    assert rt["RT4"]["measured_conversion_pct"] == ""
    for rid in ("RT1", "RT2", "RT3", "RT6"):
        row = rt[rid]
        tm = float(row["measured_tm_s"])
        n_tanks = (tm * tm) / float(row["measured_variance_s2"])
        da = float(row["first_order_k_1_s"]) * tm
        x_pred = calc("tis_x_pct", [da, n_tanks])
        assert float(row["measured_conversion_pct"]) == pytest.approx(x_pred, abs=0.03), rid
    rt5_naive = calc("tis_x_pct", [0.050 * 28.0, (28.0**2) / 392.0])
    assert float(rt["RT5"]["measured_conversion_pct"]) < rt5_naive - 10.0

    # 3. Adsorption breakthrough CSV
    ab = {r["run_id"]: r for r in load_csv("labs/adsorption-breakthrough-synthetic.csv")}
    assert len(ab) == 6
    assert all(r["data_status"] == "synthetic-original" for r in ab.values())
    assert ab["AB4"]["measured_tb_h"] == ""
    for rid in ("AB1", "AB2", "AB3", "AB6"):
        row = ab[rid]
        tst = calc(
            "ads_tst",
            [
                float(row["bulk_density_kg_m3"]),
                float(row["eq_loading_mg_g"]),
                float(row["bed_length_m"]),
                float(row["superficial_vel_m_h"]),
                float(row["feed_conc_mg_L"]),
            ],
        )
        tb_pred = calc("ads_tb", [tst, float(row["lub_m"]), float(row["bed_length_m"])])
        assert float(row["measured_tb_h"]) == pytest.approx(tb_pred, abs=0.05), rid
    assert float(ab["AB5"]["measured_tb_h"]) == pytest.approx(52.00, abs=0.05)


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_CAT_1", "R_CAT_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())

    m1, f1 = eval_capstone_row(rehearsal["R_CAT_1"])
    assert m1["phi"] == pytest.approx(2.191, abs=0.002)
    assert m1["eta_ov"] == pytest.approx(0.7600, abs=0.001)
    assert m1["x_rxn"] == pytest.approx(92.21, abs=0.05)
    assert m1["dp_bed"] == pytest.approx(1677.0, abs=1.0)
    assert m1["psi_th"] == pytest.approx(0.2285, abs=0.001)
    assert m1["t_b"] == pytest.approx(62.50, abs=0.05)
    assert m1["lprc"] == pytest.approx(3.028, abs=0.005)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_CAT_2"])
    assert m2["eta_ov"] == pytest.approx(0.4109, abs=0.001)
    assert m2["x_rxn"] == pytest.approx(58.51, abs=0.05)
    assert m2["psi_th"] == pytest.approx(0.1236, abs=0.001)
    assert m2["sec_tot"] == pytest.approx(2.300, abs=0.005)
    assert m2["lprc"] == pytest.approx(4.878, abs=0.005)
    assert f2 == {"transport", "reactor", "economics"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_CAT_1", "P_CAT_2", "P_CAT_3", "P_CAT_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_CAT_1": {"transport", "reactor"},
        "P_CAT_2": set(),
        "P_CAT_3": {"reactor", "thermal"},
        "P_CAT_4": {"separation", "economics"},
    }
    for cid, exp in expected_fails.items():
        metrics, fails = eval_capstone_row(candidates[cid])
        assert fails == exp, (cid, fails, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "2.191", "0.7600", "92.21", "1677.0", "0.2285", "62.50", "3.028",
        "0.4109", "58.51", "4.878", "2.813", "26957.8", "0.6959", "4.956",
    ):
        assert token in worked, token
