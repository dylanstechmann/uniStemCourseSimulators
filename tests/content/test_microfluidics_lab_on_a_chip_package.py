"""Microfluidics, BioMEMS & Lab-on-a-Chip Systems 0.2.0 package validation, provenance, CSV checks, and independent recalculations."""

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
COURSE = ROOT / "content/courses/microfluidics-lab-on-a-chip"
CID = "microfluidics-lab-on-a-chip"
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

G_ACCEL = 9.81
EPS_0 = 8.854187817e-12
ALLOWED_MLOC_SOURCES = {
    "mloc-mit-6-777j",
    "mloc-mit-6-777j-syllabus",
    "mloc-mit-2-25",
    "mloc-mit-10-302",
    "mloc-nih-ncats-chip",
    "mloc-nist-fluid",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "sv_rect_mm":
        w_um, h_um = p
        w_mm, h_mm = w_um * 1e-3, h_um * 1e-3
        return 2.0 * (w_mm + h_mm) / (w_mm * h_mm)
    if family == "re_rect":
        rho, Q_uLmin, mu_mPas, w_um, h_um = p
        return 2.0 * rho * (Q_uLmin * 1e-9 / 60.0) / ((mu_mPas * 1e-3) * ((w_um + h_um) * 1e-6))
    if family == "bond_number":
        drho, L_um, gamma = p
        return drho * G_ACCEL * ((L_um * 1e-6) ** 2) / gamma
    if family == "stokes_settling_um_s":
        drho, a_um, mu_mPas = p
        return (2.0 * drho * G_ACCEL * ((a_um * 1e-6) ** 2) / (9.0 * mu_mPas * 1e-3)) * 1e6
    if family == "entrance_length_um":
        rho, Q_uLmin, mu_mPas, w_um, h_um = p
        re_val = calc("re_rect", p)
        dh_um = 2.0 * w_um * h_um / (w_um + h_um)
        return 0.06 * re_val * dh_um
    if family == "rh_slit_pa_min_uL":
        mu_mPas, L_mm, w_um, h_um = p
        rh_si = 12.0 * (mu_mPas * 1e-3) * (L_mm * 1e-3) / ((w_um * 1e-6) * ((h_um * 1e-6) ** 3))
        return rh_si * 1e-9 / 60.0
    if family == "rh_rect_pa_min_uL":
        mu_mPas, L_mm, w_um, h_um = p
        return calc("rh_slit_pa_min_uL", p) / (1.0 - 0.630 * (h_um / w_um))
    if family == "dp_rect_pa":
        mu_mPas, L_mm, w_um, h_um, Q_uLmin = p
        return calc("rh_rect_pa_min_uL", [mu_mPas, L_mm, w_um, h_um]) * Q_uLmin
    if family == "rh_circ_pa_min_uL":
        mu_mPas, L_mm, r_um = p
        rh_si = 8.0 * (mu_mPas * 1e-3) * (L_mm * 1e-3) / (math.pi * ((r_um * 1e-6) ** 4))
        return rh_si * 1e-9 / 60.0
    if family == "dp_circ_pa":
        mu_mPas, L_mm, r_um, Q_uLmin = p
        return calc("rh_circ_pa_min_uL", [mu_mPas, L_mm, r_um]) * Q_uLmin
    if family == "parallel_rh":
        return 1.0 / sum(1.0 / r for r in p)
    if family == "flow_divider_q1":
        Qtot, R1, R2 = p
        return Qtot * R2 / (R1 + R2)
    if family == "trunk_branch1_flow":
        dP, Rtrunk, R1, R2 = p
        rpar = (R1 * R2) / (R1 + R2)
        qtot = dP / (Rtrunk + rpar)
        return (dP - qtot * Rtrunk) / R1
    if family == "node_mix_conc":
        Qa, ca, Qb, cb = p
        return (Qa * ca + Qb * cb) / (Qa + Qb)
    if family == "ladder_stage_conc":
        c0, Qs, Qb, n = p
        return c0 * ((Qs / (Qs + Qb)) ** n)
    if family == "peclet_w":
        U_mm_s, w_um, D_um2_s = p
        return (U_mm_s * 1e3) * w_um / D_um2_s
    if family == "mix_time_s":
        w_um, N_lam, D_um2_s = p
        w_diff = w_um / (2.0 * N_lam)
        return (w_diff**2) / (2.0 * D_um2_s)
    if family == "mix_length_mm":
        U_mm_s, w_um, N_lam, D_um2_s = p
        return U_mm_s * calc("mix_time_s", [w_um, N_lam, D_um2_s])
    if family == "taylor_aris_circ_um2_s":
        U_mm_s, R_um, D_um2_s = p
        pe_r = (U_mm_s * 1e3) * R_um / D_um2_s
        return D_um2_s * (1.0 + (pe_r**2) / 48.0)
    if family == "taylor_aris_slit_um2_s":
        U_mm_s, h_um, D_um2_s = p
        pe_h = (U_mm_s * 1e3) * h_um / D_um2_s
        return D_um2_s * (1.0 + (pe_h**2) / 210.0)
    if family == "plug_sigma_x_mm":
        Deff_um2_s, L_mm, U_mm_s = p
        return math.sqrt(2.0 * (Deff_um2_s * 1e-6) * (L_mm / U_mm_s))
    if family == "hetp_mm":
        Deff_um2_s, U_mm_s = p
        return 2.0 * (Deff_um2_s * 1e-6) / U_mm_s
    if family == "tau_slit_pa":
        mu_mPas, Q_uLmin, w_um, h_um = p
        return 6.0 * (mu_mPas * 1e-3) * (Q_uLmin * 1e-9 / 60.0) / ((w_um * 1e-6) * ((h_um * 1e-6) ** 2))
    if family == "tau_circ_pa":
        mu_mPas, Q_uLmin, r_um = p
        return 4.0 * (mu_mPas * 1e-3) * (Q_uLmin * 1e-9 / 60.0) / (math.pi * ((r_um * 1e-6) ** 3))
    if family == "shear_rate_slit":
        Q_uLmin, w_um, h_um = p
        return 6.0 * (Q_uLmin * 1e-9 / 60.0) / ((w_um * 1e-6) * ((h_um * 1e-6) ** 2))
    if family == "tau_force_balance_pa":
        h_um, dP_Pa, L_mm = p
        return 0.5 * (h_um * 1e-6) * dP_Pa / (L_mm * 1e-3)
    if family == "laplace_circ_pa":
        gamma, theta_deg, r_um = p
        return 2.0 * gamma * math.cos(math.radians(theta_deg)) / (r_um * 1e-6)
    if family == "burst_hydrophobic_rect_pa":
        gamma, theta_deg, w_um, h_um = p
        return -2.0 * gamma * math.cos(math.radians(theta_deg)) * (1.0 / (h_um * 1e-6) + 1.0 / (w_um * 1e-6))
    if family == "washburn_time_s":
        mu_mPas, L_mm, gamma, r_um, theta_deg = p
        return 2.0 * (mu_mPas * 1e-3) * ((L_mm * 1e-3) ** 2) / (gamma * (r_um * 1e-6) * math.cos(math.radians(theta_deg)))
    if family == "bubble_pin_rect_pa":
        gamma, theta_r, theta_a, w_um, h_um = p
        return 2.0 * gamma * (math.cos(math.radians(theta_r)) - math.cos(math.radians(theta_a))) * (
            1.0 / (h_um * 1e-6) + 1.0 / (w_um * 1e-6)
        )
    if family == "capillary_number":
        mu_c_mPas, Qc_uLmin, w_um, h_um, gamma = p
        uc = (Qc_uLmin * 1e-9 / 60.0) / ((w_um * 1e-6) * (h_um * 1e-6))
        return (mu_c_mPas * 1e-3) * uc / gamma
    if family == "garstecki_length_um":
        w_um, alpha, Qd, Qc = p
        return w_um * (1.0 + alpha * (Qd / Qc))
    if family == "droplet_freq_hz":
        Qd_uLmin, Ld_um, w_um, h_um = p
        return (Qd_uLmin * 1e-9 / 60.0) / ((Ld_um * 1e-6) * (w_um * 1e-6) * (h_um * 1e-6))
    if family == "droplet_vol_uL":
        Ld_um, w_um, h_um = p
        return (Ld_um * 1e-6) * (w_um * 1e-6) * (h_um * 1e-6) * 1e9
    if family == "eof_vel_mm_s":
        eps_r, zeta_mV, mu_mPas, E_V_m = p
        return (-(eps_r * EPS_0) * (zeta_mV * 1e-3) / (mu_mPas * 1e-3)) * E_V_m * 1e3
    if family == "joule_power_W":
        sigma, E_V_m, w_um, h_um, L_mm = p
        return sigma * (E_V_m**2) * (w_um * 1e-6) * (h_um * 1e-6) * (L_mm * 1e-3)
    if family == "dep_cm_low_freq":
        sp, sm = p
        return (sp - sm) / (sp + 2.0 * sm)
    if family == "dep_vel_um_s":
        eps_r, rp_um, re_fcm, gradE2, mu_mPas = p
        f_dep = 2.0 * math.pi * (eps_r * EPS_0) * ((rp_um * 1e-6) ** 3) * abs(re_fcm) * gradE2
        return (f_dep / (6.0 * math.pi * (mu_mPas * 1e-3) * (rp_um * 1e-6))) * 1e6
    if family == "pdms_o2_flux":
        P_val, dpO2, delta_um = p
        return P_val * dpO2 / (delta_um * 1e-6)
    if family == "depletion_length_mm":
        Q_uLmin, cin_uM, q_umol, w_um = p
        return ((Q_uLmin * 1e-9 / 60.0) * (cin_uM * 1e-3) / ((q_umol * 1e-6) * (w_um * 1e-6))) * 1e3
    if family == "o2_supply_ratio":
        P_val, dpO2, delta_um, Q_uLmin, cin_uM, q_umol, w_um, L_mm = p
        area = (w_um * 1e-6) * (L_mm * 1e-3)
        s_pdms = calc("pdms_o2_flux", [P_val, dpO2, delta_um]) * area * 1e3
        s_conv = (Q_uLmin * 1e-9 / 60.0) * (cin_uM * 1e-3) * 1e9
        dem = q_umol * area * 1e3
        return (s_pdms + s_conv) / dem
    if family == "pdms_surviving_percent":
        Kpw, Vratio = p
        return 100.0 / (1.0 + Kpw * Vratio)
    if family == "rh_rel_unc_percent":
        u_mu, u_L, u_w, u_h = p
        return math.sqrt(u_mu**2 + u_L**2 + u_w**2 + 9.0 * (u_h**2))
    if family == "tau_rel_unc_percent":
        u_mu, u_Q, u_w, u_h = p
        return math.sqrt(u_mu**2 + u_Q**2 + u_w**2 + 4.0 * (u_h**2))
    if family == "dp_rel_unc_percent":
        u_mu, u_L, u_Q, u_w, u_h = p
        return math.sqrt(u_mu**2 + u_L**2 + u_Q**2 + u_w**2 + 9.0 * (u_h**2))
    if family == "air_compliance_uL_MPa":
        Vair_uL, P0_Pa = p
        return Vair_uL * 1e6 / P0_Pa
    if family == "rc_tau_s":
        Rh_pa_min_uL, Ch_uL_MPa = p
        return (Rh_pa_min_uL * 60.0e9) * (Ch_uL_MPa * 1e-15)
    if family == "rc_t95_s":
        return -math.log(0.05) * calc("rc_tau_s", p)
    if family == "active_vol_uL":
        w_um, h_um, L_mm = p
        return (w_um * 1e-6) * (h_um * 1e-6) * (L_mm * 1e-3) * 1e9
    if family == "effective_fold_savings":
        Vref, Vact, Vdead = p
        return Vref / (Vact + Vdead)
    if family == "utilization_percent":
        Vact, Vdead = p
        return 100.0 * Vact / (Vact + Vdead)
    if family == "breakeven_runs":
        Cmold, pr, Vref, cplate, Vper, cchip = p
        return Cmold / ((pr * Vref + cplate) - (pr * Vper + cchip))
    if family == "gravimetric_Q_uL_min":
        dm_g, rho, dt_s = p
        return ((dm_g * 1e-3) / (rho * dt_s)) * 60.0e9
    if family == "height_variance_share_percent":
        u_mu, u_L, u_Q, u_w, u_h = p
        tot2 = u_mu**2 + u_L**2 + u_Q**2 + u_w**2 + 9.0 * (u_h**2)
        return 100.0 * (9.0 * (u_h**2)) / tot2
    if family == "bulge_flow_uL_min":
        dP, Rh0, beta = p
        return (dP / Rh0) * ((1.0 + beta * dP) ** 3)
    if family == "percent_separation":
        q1, q2 = p
        return 100.0 * abs(q2 - q1) / q1
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:sv-ratio-rect", "sv_rect_mm", [200.0, 50.0]),
    (f"{CID}-1:reynolds-rect", "re_rect", [1000.0, 10.0, 1.0, 200.0, 50.0]),
    (f"{CID}-1:bond-number-water", "bond_number", [1000.0, 100.0, 0.072]),
    (f"{CID}-1:stokes-settling-cell", "stokes_settling_um_s", [50.0, 5.0, 1.0]),
    (f"{CID}-2:rh-slit-baseline", "rh_slit_pa_min_uL", [1.0, 20.0, 200.0, 50.0]),
    (f"{CID}-2:dp-rect-corrected", "dp_rect_pa", [1.0, 20.0, 200.0, 50.0, 10.0]),
    (f"{CID}-2:rh-circular-capillary", "rh_circ_pa_min_uL", [1.0, 50.0, 50.0]),
    (f"{CID}-2:dp-circular-halved", "dp_circ_pa", [1.0, 10.0, 25.0, 2.0]),
    (f"{CID}-3:parallel-rh-pair", "parallel_rh", [200.0, 300.0]),
    (f"{CID}-3:flow-divider-branch", "flow_divider_q1", [20.0, 150.0, 450.0]),
    (f"{CID}-3:merging-node-concentration", "node_mix_conc", [6.0, 100.0, 14.0, 20.0]),
    (f"{CID}-3:ladder-serial-dilution", "ladder_stage_conc", [810.0, 2.0, 4.0, 3]),
    (f"{CID}-4:peclet-coflow", "peclet_w", [2.0, 100.0, 500.0]),
    (f"{CID}-4:diffusive-mixing-time", "mix_time_s", [100.0, 1, 500.0]),
    (f"{CID}-4:mixing-length-plain", "mix_length_mm", [2.0, 100.0, 1, 500.0]),
    (f"{CID}-4:mixing-length-multilam", "mix_length_mm", [2.0, 100.0, 5, 50.0]),
    (f"{CID}-5:taylor-aris-slit", "taylor_aris_slit_um2_s", [2.0, 50.0, 500.0]),
    (f"{CID}-5:taylor-aris-circular", "taylor_aris_circ_um2_s", [1.5, 40.0, 500.0]),
    (f"{CID}-5:plug-broadening-sigma", "plug_sigma_x_mm", [95738.1, 40.0, 2.0]),
    (f"{CID}-5:plate-height-hetp", "hetp_mm", [150500.0, 1.5]),
    (f"{CID}-6:wall-shear-slit", "tau_slit_pa", [1.0, 5.0, 200.0, 50.0]),
    (f"{CID}-6:wall-shear-circular", "tau_circ_pa", [1.0, 3.0, 50.0]),
    (f"{CID}-6:wall-shear-rate", "shear_rate_slit", [12.0, 400.0, 80.0]),
    (f"{CID}-6:shear-from-dp-balance", "tau_force_balance_pa", [60.0, 1500.0, 30.0]),
    (f"{CID}-7:burst-valve-hydrophobic", "burst_hydrophobic_rect_pa", [0.072, 110.0, 80.0, 40.0]),
    (f"{CID}-7:laplace-capillary-pull", "laplace_circ_pa", [0.072, 30.0, 25.0]),
    (f"{CID}-7:washburn-wick-time", "washburn_time_s", [1.0, 20.0, 0.072, 25.0, 30.0]),
    (f"{CID}-7:bubble-pinning-barrier", "bubble_pin_rect_pa", [0.072, 60.0, 105.0, 80.0, 40.0]),
    (f"{CID}-8:capillary-number-tjunction", "capillary_number", [5.0, 4.0, 100.0, 50.0, 0.025]),
    (f"{CID}-8:garstecki-plug-length", "garstecki_length_um", [100.0, 1.20, 6.0, 4.0]),
    (f"{CID}-8:droplet-generation-freq", "droplet_freq_hz", [4.0, 220.0, 100.0, 50.0]),
    (f"{CID}-8:droplet-volume-ul", "droplet_vol_uL", [340.0, 100.0, 50.0]),
    (f"{CID}-9:eof-velocity", "eof_vel_mm_s", [78.5, -50.0, 1.0, 20000.0]),
    (f"{CID}-9:joule-heating-power", "joule_power_W", [0.050, 20000.0, 100.0, 50.0, 20.0]),
    (f"{CID}-9:dep-clausius-mossotti-dc", "dep_cm_low_freq", [0.010, 0.100]),
    (f"{CID}-9:dep-lateral-speed", "dep_vel_um_s", [78.5, 5.0, -0.40, 1.0e14, 1.0]),
    (f"{CID}-10:pdms-o2-flux", "pdms_o2_flux", [0.20, 0.015, 200.0]),
    (f"{CID}-10:impermeable-depletion-length", "depletion_length_mm", [5.0, 200.0, 10.0, 200.0]),
    (f"{CID}-10:pdms-drug-sorption-fraction", "pdms_surviving_percent", [4.0, 6.0]),
    (f"{CID}-11:rh-tolerance-quadrature", "rh_rel_unc_percent", [2.0, 0.5, 1.0, 3.0]),
    (f"{CID}-11:tau-tolerance-quadrature", "tau_rel_unc_percent", [2.0, 2.0, 1.5, 4.0]),
    (f"{CID}-11:bubble-compliance-ul-mpa", "air_compliance_uL_MPa", [12.0, 100000.0]),
    (f"{CID}-11:hydraulic-rc-settling-t95", "rc_t95_s", [500.0, 1000.0]),
    (f"{CID}-12:active-channel-vol", "active_vol_uL", [200.0, 50.0, 25.0]),
    (f"{CID}-12:effective-volume-fold", "effective_fold_savings", [200.0, 0.25, 1.75]),
    (f"{CID}-12:reagent-utilization-eff", "utilization_percent", [0.25, 0.75]),
    (f"{CID}-12:breakeven-assay-count", "breakeven_runs", [420.0, 0.050, 200.0, 0.10, 1.00, 1.60]),
    (f"{CID}-13:lab-m3-pressure", "dp_rect_pa", [1.20, 15.0, 200.0, 40.0, 8.0]),
    (f"{CID}-13:lab-d5-freq", "droplet_freq_hz", [8.0, 340.0, 100.0, 50.0]),
    (f"{CID}-14:budget-dp-combined", "dp_rel_unc_percent", [2.2, 0.5, 2.0, 1.5, 3.0]),
    (f"{CID}-14:gravimetric-flow-check", "gravimetric_Q_uL_min", [0.150, 998.2, 1800.0]),
    (f"{CID}-15:capstone-rchip1-dp", "dp_rect_pa", [1.0, 25.0, 200.0, 50.0, 5.0]),
    (f"{CID}-15:capstone-rchip2-o2", "o2_supply_ratio", [0.20, 0.015, 750.0, 10.0, 200.0, 10.0, 250.0, 20.0]),
    (f"{CID}-16:synthesis-perturbed-dp", "dp_rect_pa", [1.0, 25.0, 200.0, 45.0, 5.0]),
    (f"{CID}-16:synthesis-rc-perturbed", "rc_tau_s", [237.3887, 1000.0]),
    (f"{CID}-17:case-model-m2-high-dp", "bulge_flow_uL_min", [20000.0, 266.2, 1.0e-5]),
    (f"{CID}-17:case-model-m2-low-dp", "bulge_flow_uL_min", [2000.0, 266.2, 1.0e-5]),
]

VARIANT_CASES = [
    (f"{CID}-1:sv-ratio-rect", "q-02", "sv_rect_mm", [400.0, 80.0]),
    (f"{CID}-2:rh-slit-baseline", "q-02", "rh_slit_pa_min_uL", [1.0, 30.0, 250.0, 50.0]),
    (f"{CID}-3:parallel-rh-pair", "q-02", "parallel_rh", [150.0, 600.0]),
    (f"{CID}-4:peclet-coflow", "q-02", "peclet_w", [3.0, 150.0, 600.0]),
    (f"{CID}-5:taylor-aris-slit", "q-02", "taylor_aris_slit_um2_s", [1.5, 40.0, 400.0]),
    (f"{CID}-6:wall-shear-slit", "q-02", "tau_slit_pa", [1.0, 10.8, 300.0, 60.0]),
    (f"{CID}-7:burst-valve-hydrophobic", "q-02", "burst_hydrophobic_rect_pa", [0.072, 115.0, 100.0, 50.0]),
    (f"{CID}-8:capillary-number-tjunction", "q-02", "capillary_number", [6.0, 9.0, 100.0, 50.0, 0.030]),
    (f"{CID}-9:eof-velocity", "q-02", "eof_vel_mm_s", [78.5, -60.0, 1.0, 15000.0]),
    (f"{CID}-10:pdms-o2-flux", "q-02", "pdms_o2_flux", [0.20, 0.018, 150.0]),
    (f"{CID}-11:rh-tolerance-quadrature", "q-02", "rh_rel_unc_percent", [2.0, 0.5, 2.5, 6.0]),
    (f"{CID}-12:active-channel-vol", "q-02", "active_vol_uL", [240.0, 50.0, 28.0]),
    (f"{CID}-13:lab-m3-pressure", "q-02", "dp_rect_pa", [1.00, 25.0, 300.0, 60.0, 15.0]),
    (f"{CID}-14:budget-dp-combined", "q-02", "dp_rel_unc_percent", [2.2, 0.5, 1.0, 1.5, 1.5]),
    (f"{CID}-15:capstone-rchip1-dp", "q-02", "dp_rect_pa", [1.0, 28.0, 240.0, 50.0, 6.0]),
    (f"{CID}-16:synthesis-perturbed-dp", "q-02", "dp_rect_pa", [1.0, 25.0, 200.0, 55.0, 5.0]),
    (f"{CID}-17:case-model-m2-high-dp", "q-02", "bulge_flow_uL_min", [25000.0, 266.2, 1.0e-5]),
]

DI_CASES = [
    (f"{CID}-1:scaling-entrance-trace", "entrance_um", "entrance_length_um", [1000.0, 15.0, 1.0, 300.0, 60.0]),
    (f"{CID}-2:height-sensitivity-audit", "dp_shallow_pa", "dp_rect_pa", [1.0, 20.0, 200.0, 45.0, 10.0]),
    (f"{CID}-3:trunk-clog-diagnostic", "q1_after_clog", "trunk_branch1_flow", [3000.0, 50.0, 200.0, 600.0]),
    (f"{CID}-4:protein-vs-dye-mixer", "lmix_small_mm", "mix_length_mm", [4.0, 200.0, 1, 400.0]),
    (f"{CID}-5:dispersion-macromolecule-paradox", "deff_protein", "taylor_aris_circ_um2_s", [2.0, 50.0, 50.0]),
    (f"{CID}-6:monolayer-thickness-shear", "tau_lumen_pa", "tau_slit_pa", [1.0, 5.0, 200.0, 45.0]),
    (f"{CID}-7:surfactant-valve-shift", "burst_surf_pa", "burst_hydrophobic_rect_pa", [0.028, 110.0, 80.0, 40.0]),
    (f"{CID}-8:squeezing-to-jetting-check", "ca_high", "capillary_number", [5.0, 180.0, 100.0, 50.0, 0.025]),
    (f"{CID}-9:eof-buffer-conductivity-trap", "power_saline_w", "joule_power_W", [1.50, 20000.0, 100.0, 50.0, 20.0]),
    (f"{CID}-10:coupled-o2-balance", "phi_o2", "o2_supply_ratio", [0.20, 0.015, 200.0, 5.0, 200.0, 10.0, 200.0, 25.0]),
    (f"{CID}-10:thermoplastic-vs-pdms-tradeoff", "dep_len_15", "depletion_length_mm", [15.0, 200.0, 10.0, 200.0]),
    (f"{CID}-11:resin-3d-print-feasibility", "rh_unc_400", "rh_rel_unc_percent", [2.0, 0.5, 2.0, 5.0]),
    (f"{CID}-12:tubing-dead-volume-penalty", "fold_bloated", "effective_fold_savings", [200.0, 0.25, 68.90]),
    (f"{CID}-13:lab-m5-reynolds-reconciliation", "re_m5", "re_rect", [1000.0, 1200.0, 1.0, 100.0, 80.0]),
    (f"{CID}-14:variance-share-upgrade", "height_var_pct", "height_variance_share_percent", [2.2, 0.5, 2.0, 1.5, 3.0]),
    (f"{CID}-15:capstone-pchip1-audit", "pchip1_tau", "tau_slit_pa", [1.0, 7.5, 200.0, 35.0]),
    (f"{CID}-16:synthesis-pareto-mixing-shear", "lmix_wide_mm", "mix_length_mm", [8.3333333333, 400.0, 4, 400.0]),
    (f"{CID}-17:case-discrimination-snr", "rel_sep_high", "percent_separation", [100.0, 129.82719759579263]),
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
    assert MANIFEST["title"] == "Microfluidics, BioMEMS & Lab-on-a-Chip Systems"
    assert MANIFEST["domain"] == "Bioengineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {"fluid-mechanics", "differential-equations"}
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {"heat-mass-transfer", "biomaterials", "bioreactors"}
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        suffix = lesson["id"].rsplit("-", 1)[-1]
        if suffix.isdigit() and 1 <= int(suffix) <= 14:
            assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert set(module["source_ids"]) <= ALLOWED_MLOC_SOURCES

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
    assert used_sources == ALLOWED_MLOC_SOURCES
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

    # Disclaimers, zero raw E-notation, and forbidden-claim checks
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "non-clinical", "non-gmp", "medical-device certification", "synthetic"):
        assert term in scope_text, term
    forbidden = re.compile(
        r"\b(?:human dosing|clinical trial|fda approval|license condition|safe operating procedure)\b",
        re.IGNORECASE,
    )
    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            assert not forbidden.search(text), path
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
            f"{CID}-2:symbolic-slit-hydraulic-resistance",
            "(12 * L * mu) / (h^3 * w)",
            "12 * mu * L / (w * h**2)",
        ),
        (
            f"{CID}-4:symbolic-peclet-number",
            "w * U * D^(-1)",
            "U * D / w",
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
        f"{CID}-2:graph-pressure-drop-vs-flow-rate",
        f"{CID}-4:graph-mixing-length-vs-peclet",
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
    # Lab 1: microchannel-pressure-flow
    pf = {r["run_id"]: r for r in load_csv("labs/microchannel-pressure-flow-synthetic.csv")}
    assert len(pf) == 6
    assert all(r["data_status"] == "synthetic-original" for r in pf.values())
    assert pf["M4"]["height_um"] == "" and pf["M4"]["measured_dP_Pa"] == ""
    for rid in ("M1", "M2", "M3", "M6"):
        r = pf[rid]
        dp_pred = calc("dp_rect_pa", [float(r["viscosity_mPa_s"]), float(r["length_mm"]), float(r["width_um"]), float(r["height_um"]), float(r["flow_rate_uL_min"])])
        assert float(r["measured_dP_Pa"]) == pytest.approx(dp_pred, abs=0.05), rid
        re_val = calc("re_rect", [float(r["density_kg_m3"]), float(r["flow_rate_uL_min"]), float(r["viscosity_mPa_s"]), float(r["width_um"]), float(r["height_um"])])
        assert re_val < 10.0, rid
    m5 = pf["M5"]
    re_m5 = calc("re_rect", [float(m5["density_kg_m3"]), float(m5["flow_rate_uL_min"]), float(m5["viscosity_mPa_s"]), float(m5["width_um"]), float(m5["height_um"])])
    dp_stokes_m5 = calc("dp_rect_pa", [float(m5["viscosity_mPa_s"]), float(m5["length_mm"]), float(m5["width_um"]), float(m5["height_um"]), float(m5["flow_rate_uL_min"])])
    assert re_m5 == pytest.approx(222.222, abs=0.05)
    assert float(m5["measured_dP_Pa"]) > dp_stokes_m5 * 1.40

    # Lab 2: droplet-tjunction-scaling
    dr = {r["run_id"]: r for r in load_csv("labs/droplet-tjunction-scaling-synthetic.csv")}
    assert len(dr) == 6
    assert all(r["data_status"] == "synthetic-original" for r in dr.values())
    assert dr["D4"]["droplet_length_um"] == "" and dr["D4"]["generation_freq_Hz"] == ""
    for rid in ("D1", "D2", "D3", "D5"):
        r = dr[rid]
        ca = calc("capillary_number", [float(r["oil_viscosity_mPa_s"]), float(r["Qc_uL_min"]), float(r["channel_width_um"]), float(r["channel_height_um"]), float(r["interfacial_tension_N_m"])])
        assert ca < 0.01
        ld = calc("garstecki_length_um", [float(r["channel_width_um"]), 1.20, float(r["Qd_uL_min"]), float(r["Qc_uL_min"])])
        freq = calc("droplet_freq_hz", [float(r["Qd_uL_min"]), ld, float(r["channel_width_um"]), float(r["channel_height_um"])])
        assert float(r["droplet_length_um"]) == pytest.approx(ld, abs=0.1), rid
        assert float(r["generation_freq_Hz"]) == pytest.approx(freq, abs=0.05), rid
    d6 = dr["D6"]
    ca6 = calc("capillary_number", [float(d6["oil_viscosity_mPa_s"]), float(d6["Qc_uL_min"]), float(d6["channel_width_um"]), float(d6["channel_height_um"]), float(d6["interfacial_tension_N_m"])])
    assert ca6 == pytest.approx(0.120, abs=1e-4)
    assert float(d6["droplet_length_um"]) < 0.65 * calc("garstecki_length_um", [100.0, 1.20, 36.0, 180.0])

    # Lab 3: diffusion-mixing-gradient
    mx = {r["run_id"]: r for r in load_csv("labs/diffusion-mixing-gradient-synthetic.csv")}
    assert len(mx) == 5
    assert all(r["data_status"] == "synthetic-original" for r in mx.values())
    assert mx["G4"]["mixing_length_mm"] == "" and mx["G4"]["taylor_aris_deff_um2_s"] == ""
    for rid in ("G1", "G2", "G3", "G5"):
        r = mx[rid]
        u_mm = float(r["mean_velocity_mm_s"])
        assert float(r["peclet_w"]) == pytest.approx(calc("peclet_w", [u_mm, float(r["width_um"]), float(r["diffusivity_um2_s"])]), abs=0.1)
        assert float(r["mixing_length_mm"]) == pytest.approx(calc("mix_length_mm", [u_mm, float(r["width_um"]), 1, float(r["diffusivity_um2_s"])]), abs=1e-3)
        assert float(r["taylor_aris_deff_um2_s"]) == pytest.approx(calc("taylor_aris_slit_um2_s", [u_mm, float(r["height_um"]), float(r["diffusivity_um2_s"])]), abs=0.05)


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    w, h, L = float(row["width_um"]), float(row["height_um"]), float(row["length_mm"])
    mu, Q, D, N = float(row["viscosity_mPa_s"]), float(row["flow_rate_uL_min"]), float(row["diffusivity_um2_s"]), float(row["lamellae_N"])
    P, delta, dpO2 = float(row["pdms_perm_umol_m_s_MPa"]), float(row["pdms_thickness_um"]), float(row["delta_pO2_MPa"])
    cin, dem, Vd, Vref = float(row["inlet_O2_uM"]), float(row["cell_O2_demand_umol_m2_s"]), float(row["dead_volume_uL"]), float(row["ref_well_volume_uL"])
    dP = calc("dp_rect_pa", [mu, L, w, h, Q])
    re_val = calc("re_rect", [1000.0, Q, mu, w, h])
    tau = calc("tau_slit_pa", [mu, Q, w, h])
    u_mm_s = ((Q * 1e-9 / 60.0) / ((w * 1e-6) * (h * 1e-6))) * 1e3
    lmix = calc("mix_length_mm", [u_mm_s, w, N, D])
    psi = lmix / L
    phi = calc("o2_supply_ratio", [P, dpO2, delta, Q, cin, dem, w, L])
    vact = calc("active_vol_uL", [w, h, L])
    fvol = calc("effective_fold_savings", [Vref, vact, Vd])
    fails = set()
    if dP > 5000.0 or re_val >= 10.0:
        fails.add("pressure")
    if not (0.50 <= tau <= 2.00):
        fails.add("shear")
    if psi > 1.0:
        fails.add("mixing")
    if phi < 1.50:
        fails.add("oxygen")
    if fvol < 50.0:
        fails.add("volume")
    return {"dP": dP, "Re": re_val, "tau": tau, "psi": psi, "phi": phi, "fvol": fvol}, fails


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_CHIP_1", "R_CHIP_2"}
    m1, f1 = eval_capstone(rehearsal["R_CHIP_1"])
    assert m1["dP"] == pytest.approx(1186.94, abs=0.1)
    assert m1["tau"] == pytest.approx(1.0000, abs=1e-4)
    assert m1["psi"] == pytest.approx(0.2604, abs=1e-3)
    assert m1["phi"] == pytest.approx(1.8333, abs=1e-3)
    assert m1["fvol"] == pytest.approx(72.73, abs=0.05)
    assert f1 == set()

    m2, f2 = eval_capstone(rehearsal["R_CHIP_2"])
    assert m2["dP"] == pytest.approx(2780.25, abs=0.1)
    assert m2["tau"] == pytest.approx(2.5000, abs=1e-4)
    assert m2["psi"] == pytest.approx(8.1380, abs=1e-3)
    assert m2["phi"] == pytest.approx(1.0667, abs=1e-3)
    assert m2["fvol"] == pytest.approx(62.50, abs=0.05)
    assert f2 == {"shear", "mixing", "oxygen"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_CHIP_1", "P_CHIP_2", "P_CHIP_3", "P_CHIP_4"}
    expected_fails = {
        "P_CHIP_1": {"pressure", "shear"},
        "P_CHIP_2": set(),
        "P_CHIP_3": {"mixing", "oxygen", "volume"},
        "P_CHIP_4": {"shear", "oxygen"},
    }
    for cid, exp_fail in expected_fails.items():
        _, fails = eval_capstone(candidates[cid])
        assert fails == exp_fail, cid

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for number in ("1186.94", "1.0000", "0.2604", "1.8333", "72.73", "2780.25", "8.1380", "1.0667", "5898.08", "1289.21"):
        assert number in worked, number
