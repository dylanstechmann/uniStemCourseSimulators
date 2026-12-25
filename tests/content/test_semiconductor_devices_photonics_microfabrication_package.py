"""Semiconductor Devices, Photodetectors, MEMS & Cleanroom Microfabrication 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-operational cleanroom/tape-out/safety scope tests.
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
COURSE = ROOT / "content/courses/semiconductor-devices-photonics-microfabrication"
CID = "semiconductor-devices-photonics-microfabrication"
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
    "sdpm-mit-6-012",
    "sdpm-mit-6-012-syllabus",
    "sdpm-mit-6-152j",
    "sdpm-mit-6-152j-syllabus",
    "sdpm-mit-6-777j",
    "sdpm-openstax-uphy3-ch9",
    "sdpm-nist-semiconductors",
}

Q_ELEM = 1.602176634e-19
KB_EV = 8.617333262e-5
T300 = 300.0
VT = KB_EV * T300
LN10 = math.log(10.0)
EPS0_CM = 8.8541878128e-14
EPS_SI = 11.7 * EPS0_CM
EPS_OX = 3.9 * EPS0_CM
HC_Q_NM = 1239.841984
E_SI_PA = 169.0e9
RHO_SI = 2329.0
NI_300 = 1.0e10


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def solve_m2_id(v_gs: float, v_th: float = 0.60, kn2: float = 2.00, rs_kohm: float = 0.400) -> float:
    vov = v_gs - v_th
    a = 0.5 * kn2 * (rs_kohm**2)
    b = -(1.0 + kn2 * vov * rs_kohm)
    c = 0.5 * kn2 * (vov**2)
    return (-b - math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    resp = float(row["EQE"]) * float(row["lambda_nm"]) / HC_Q_NM
    i_ph_a = resp * float(row["P_opt_pW"]) * 1e-12
    t_s = float(row["t_int_ms"]) * 1e-3
    ns = i_ph_a * t_s / Q_ELEM
    nd = (float(row["I_dark_pA"]) * 1e-12) * t_s / Q_ELEM
    snr = ns / math.sqrt(ns + nd + float(row["sigma_read_e"]) ** 2)

    vov = float(row["V_gs_V"]) - float(row["V_th_V"])
    v_ds = float(row["V_ds_V"])
    in_sat = v_ds >= vov > 0.0
    id_ua = 0.5 * float(row["k_n_uA_V2"]) * (vov**2) * (1.0 + float(row["lambda_ch_per_V"]) * v_ds)

    lam_litho = float(row["litho_lambda_nm"])
    na = float(row["NA"])
    r_min = float(row["k_1"]) * lam_litho / na
    dof = float(row["k_2"]) * lam_litho / (na**2)

    w = float(row["beam_w_um"]) * 1e-6
    t = float(row["beam_t_um"]) * 1e-6
    length = float(row["beam_L_um"]) * 1e-6
    k_mems = E_SI_PA * w * (t**3) / (4.0 * length**3)
    f0_khz = (
        (1.87510407**2 / (2.0 * math.pi))
        * (t / length**2)
        * math.sqrt(E_SI_PA / (12.0 * RHO_SI))
        / 1e3
    )

    ad = float(row["die_area_cm2"]) * float(row["D0_per_cm2"])
    ym = ((1.0 - math.exp(-ad)) / ad) ** 2
    ym_pct = 100.0 * ym
    c_good = float(row["wafer_cost_CU"]) / (float(row["N_gross"]) * ym)

    failed: set[str] = set()
    if snr < 20.0:
        failed.add("snr")
    if (not in_sat) or id_ua < 150.0:
        failed.add("mosfet")
    if r_min > float(row["CD_req_nm"]) or dof < float(row["topo_req_nm"]):
        failed.add("litho")
    if k_mems > 25.0 or f0_khz < 15.0:
        failed.add("mems")
    if ym_pct < 55.0 or c_good > 25.0:
        failed.add("yield_cost")
    return {
        "ns": ns,
        "nd": nd,
        "snr": snr,
        "id_ua": id_ua,
        "r_min": r_min,
        "dof": dof,
        "k_mems": k_mems,
        "f0_khz": f0_khz,
        "ym_pct": ym_pct,
        "c_good": c_good,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "mass_action_min":
        return (NI_300**2) / p[0]
    if family == "fermi_offset_ev":
        return VT * math.log(p[0] / NI_300)
    if family == "fd_pct":
        return 100.0 / (1.0 + math.exp(p[0]))
    if family == "einstein_d":
        return p[0] * VT
    if family == "resistivity":
        mu, nd = p
        return 1.0 / (Q_ELEM * mu * nd)
    if family == "sheet_r":
        rho, xj_um = p
        return rho / (xj_um * 1e-4)
    if family == "j_diff":
        d_n, n_high, w_um = p
        return Q_ELEM * d_n * (n_high / (w_um * 1e-4))
    if family == "pn_vbi":
        na, nd = p
        return VT * math.log((na * nd) / (NI_300**2))
    if family == "pn_w_um":
        na, nd, vr = p
        vbi = VT * math.log((na * nd) / (NI_300**2))
        w_cm = math.sqrt((2.0 * EPS_SI / Q_ELEM) * (1.0 / na + 1.0 / nd) * (vbi + vr))
        return w_cm * 1e4
    if family == "pn_emax_mv_m":
        na, nd, vr = p
        vbi = VT * math.log((na * nd) / (NI_300**2))
        w_cm = calc("pn_w_um", [na, nd, vr]) * 1e-4
        return (2.0 * (vbi + vr) / w_cm) * 1e-4
    if family == "pn_cj_pc_v":
        area_cm2, na, nd, vr = p
        w_cm = calc("pn_w_um", [na, nd, vr]) * 1e-4
        return (area_cm2 * EPS_SI / w_cm) * 1e12
    if family == "pn_xn_um":
        na, nd, vr = p
        return calc("pn_w_um", [na, nd, vr]) * (na / (na + nd))
    if family == "shockley_ma":
        i0, vd = p
        return i0 * (math.exp(vd / VT) - 1.0) * 1e3
    if family == "pv_voc":
        jsc_ma, j0_a = p
        return VT * math.log((jsc_ma * 1e-3) / j0_a + 1.0)
    if family == "pv_ff_pct":
        vmp, jmp, voc, jsc = p
        return 100.0 * (vmp * jmp) / (voc * jsc)
    if family == "pv_pnet_wm2":
        vmp, jmp_ma, rs_ohm_cm2 = p
        p_ideal_mw = vmp * jmp_ma
        p_loss_mw = ((jmp_ma * 1e-3) ** 2) * rs_ohm_cm2 * 1e3
        return (p_ideal_mw - p_loss_mw) * 10.0
    if family == "pd_resp":
        eqe, lam_nm = p
        return eqe * lam_nm / HC_Q_NM
    if family == "pd_eqe_pct":
        resp, lam_nm = p
        return 100.0 * resp * HC_Q_NM / lam_nm
    if family == "dark_temp":
        i0, t_k, t0_k = p
        return i0 * (2.0 ** ((t_k - t0_k) / 10.0))
    if family == "cmos_snr":
        ns, nd, sig_r = p
        return ns / math.sqrt(ns + nd + sig_r**2)
    if family == "mos_cg_pc_v":
        area_cm2, tox_nm = p
        return (area_cm2 * EPS_OX / (tox_nm * 1e-7)) * 1e12
    if family == "mos_phi_f":
        return VT * math.log(p[0] / NI_300)
    if family == "mos_vfb":
        phi_ms, qf_n, tox_nm = p
        cox = EPS_OX / (tox_nm * 1e-7)
        return phi_ms - (qf_n * Q_ELEM) / cox
    if family == "mos_vth":
        phi_ms, qf_n, na, tox_nm = p
        cox = EPS_OX / (tox_nm * 1e-7)
        phi_f = VT * math.log(na / NI_300)
        vfb = phi_ms - (qf_n * Q_ELEM) / cox
        qdep = math.sqrt(2.0 * EPS_SI * Q_ELEM * na * (2.0 * phi_f))
        return vfb + 2.0 * phi_f + qdep / cox
    if family == "mos_body_dvth":
        na, tox_nm, vsb = p
        cox = EPS_OX / (tox_nm * 1e-7)
        phi_f = VT * math.log(na / NI_300)
        gamma = math.sqrt(2.0 * EPS_SI * Q_ELEM * na) / cox
        return gamma * (math.sqrt(2.0 * phi_f + vsb) - math.sqrt(2.0 * phi_f))
    if family == "mosfet_sat":
        kn, vgs, vth = p
        return 0.5 * kn * ((vgs - vth) ** 2)
    if family == "mosfet_triode":
        kn, vgs, vth, vds = p
        return kn * ((vgs - vth) * vds - 0.5 * (vds**2))
    if family == "mosfet_gm":
        kn, vgs, vth = p
        return kn * (vgs - vth)
    if family == "subthresh_ss_mv":
        return p[0] * VT * LN10 * 1e3
    if family == "ioff_fold":
        dv_th, s_v = p
        return 10.0 ** (dv_th / s_v)
    if family == "clm_ro":
        lam_c, id0_ma = p
        return 1.0 / (lam_c * id0_ma * 1e-3)
    if family == "vsat_id_ma":
        w_um, cox_si, vsat_si, vov = p
        return (w_um * 1e-6) * cox_si * vsat_si * vov * 1e3
    if family == "cmos_pdyn":
        alpha, c_nf, vdd, f_mhz = p
        return alpha * (c_nf * 1e-9) * (vdd**2) * (f_mhz * 1e6)
    if family == "dg_xo":
        a_um, b_um2_h, t_h = p
        return 0.5 * a_um * (math.sqrt(1.0 + 4.0 * b_um2_h * t_h / (a_um**2)) - 1.0)
    if family == "dg_time":
        a_um, b_um2_h, xo_um = p
        return (xo_um**2 + a_um * xo_um) / b_um2_h
    if family == "rayleigh_r":
        k1, lam_nm, na = p
        return k1 * lam_nm / na
    if family == "rayleigh_dof":
        k2, lam_nm, na = p
        return k2 * lam_nm / (na**2)
    if family == "implant_xj":
        rp, drp, ratio = p
        return rp + drp * math.sqrt(2.0 * math.log(ratio))
    if family == "diff_ld_nm":
        d_cm2_s, t_s = p
        return 2.0 * math.sqrt(d_cm2_s * t_s) * 1e7
    if family == "mems_k":
        w_um, t_um, l_um = p
        return E_SI_PA * (w_um * 1e-6) * ((t_um / l_um) ** 3) / 4.0
    if family == "mems_f0_khz":
        t_um, l_um = p
        return (
            (1.87510407**2 / (2.0 * math.pi))
            * ((t_um * 1e-6) / ((l_um * 1e-6) ** 2))
            * math.sqrt(E_SI_PA / (12.0 * RHO_SI))
            / 1e3
        )
    if family == "poisson_yield_pct":
        ad, d0 = p
        return 100.0 * math.exp(-ad * d0)
    if family == "murphy_yield_pct":
        ad, d0 = p
        u = ad * d0
        return 100.0 * (((1.0 - math.exp(-u)) / u) ** 2)
    if family == "case_m2_id":
        return solve_m2_id(p[0])
    if family == "case_snr":
        vgs, sig_ma = p
        kn1 = 2.0 / (1.40**2)
        id1 = 0.5 * kn1 * ((vgs - 0.60) ** 2)
        id2 = solve_m2_id(vgs)
        return abs(id1 - id2) / sig_ma
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_DEV_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_DEV_2"])
M_P1, _ = eval_capstone_row(CAND_MAP["P_DEV_1"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_DEV_2"])

NUM_CASES = [
    (f"{CID}-1:mass-action-minority-holes", "mass_action_min", [2.5e16]),
    (f"{CID}-1:fermi-offset-n-type", "fermi_offset_ev", [1.0e16]),
    (f"{CID}-1:fermi-dirac-occupancy-2kt", "fd_pct", [2.0]),
    (f"{CID}-1:compensated-silicon-minority", "mass_action_min", [5.0e16]),
    (f"{CID}-2:einstein-diffusivity", "einstein_d", [1350.0]),
    (f"{CID}-2:n-type-resistivity", "resistivity", [1250.0, 1.0e16]),
    (f"{CID}-2:sheet-resistance-layer", "sheet_r", [0.0200, 2.00]),
    (f"{CID}-2:drift-current-density", "exact", [15.0 / 0.500]),
    (f"{CID}-3:pn-builtin-potential", "pn_vbi", [1.0e17, 1.0e16]),
    (f"{CID}-3:pn-depletion-width", "pn_w_um", [1.0e17, 1.0e16, 4.00]),
    (f"{CID}-3:pn-peak-electric-field", "pn_emax_mv_m", [1.0e17, 1.0e16, 4.00]),
    (f"{CID}-3:pn-junction-capacitance", "pn_cj_pc_v", [0.0100, 1.0e17, 1.0e16, 4.00]),
    (f"{CID}-4:shockley-forward-current", "shockley_ma", [2.0e-12, 0.620]),
    (f"{CID}-4:solar-pv-voc", "pv_voc", [35.0, 1.0e-11]),
    (f"{CID}-4:solar-fill-factor", "pv_ff_pct", [0.540, 35.2, 0.640, 38.0]),
    (f"{CID}-4:solar-conversion-efficiency", "exact", [100.0 * 0.540 * 35.2 / 100.0]),
    (f"{CID}-5:photodiode-responsivity", "pd_resp", [0.780, 532.0]),
    (f"{CID}-5:photodiode-eqe-near-unity", "pd_eqe_pct", [0.420, 550.0]),
    (f"{CID}-5:dark-current-cooling", "dark_temp", [4.00, 280.0, 300.0]),
    (f"{CID}-5:cmos-pixel-snr", "cmos_snr", [1600.0, 100.0, 10.0]),
    (f"{CID}-6:mos-gate-capacitance", "mos_cg_pc_v", [1.0e-4, 10.0]),
    (f"{CID}-6:mos-bulk-fermi-potential", "mos_phi_f", [1.0e17]),
    (f"{CID}-6:mos-flatband-voltage", "mos_vfb", [-0.850, 1.0e11, 10.0]),
    (f"{CID}-6:mos-threshold-voltage", "mos_vth", [-0.850, 1.0e11, 1.0e17, 10.0]),
    (f"{CID}-7:mosfet-sat-drain-current", "mosfet_sat", [2.00, 1.60, 0.60]),
    (f"{CID}-7:mosfet-triode-drain-current", "mosfet_triode", [2.00, 1.60, 0.60, 0.40]),
    (f"{CID}-7:mosfet-transconductance", "mosfet_gm", [2.00, 1.60, 0.60]),
    (f"{CID}-7:mosfet-subthreshold-swing", "subthresh_ss_mv", [1.30]),
    (f"{CID}-8:clm-output-resistance", "clm_ro", [0.050, 1.00]),
    (f"{CID}-8:velocity-saturation-current", "vsat_id_ma", [10.0, 0.0100, 1.0e5, 0.80]),
    (f"{CID}-8:cmos-dynamic-power", "cmos_pdyn", [0.20, 50.0, 1.20, 500.0]),
    (f"{CID}-8:cmos-voltage-scaling-power", "cmos_pdyn", [0.20, 50.0, 0.90, 500.0]),
    (f"{CID}-9:deal-grove-thickness", "dg_xo", [0.300, 0.360, 1.50]),
    (f"{CID}-9:deal-grove-target-time", "dg_time", [0.300, 0.360, 0.900]),
    (f"{CID}-9:deal-grove-second-step-time", "exact", [calc("dg_time", [0.300, 0.360, 0.600]) - calc("dg_time", [0.300, 0.360, 0.300])]),
    (f"{CID}-9:silicon-consumption-depth", "exact", [0.44 * 0.600]),
    (f"{CID}-10:rayleigh-min-pitch", "rayleigh_r", [0.40, 193.0, 0.85]),
    (f"{CID}-10:rayleigh-dof", "rayleigh_dof", [0.50, 193.0, 0.85]),
    (f"{CID}-10:i-line-mems-resolution", "rayleigh_r", [0.50, 365.0, 0.50]),
    (f"{CID}-10:photoresist-exposure-time", "exact", [0.120 / 0.040]),
    (f"{CID}-11:implant-junction-depth", "implant_xj", [120.0, 40.0, 1000.0]),
    (f"{CID}-11:drive-in-diffusion-length", "diff_ld_nm", [2.0e-13, 3600.0]),
    (f"{CID}-11:etch-selectivity-mask-loss", "exact", [600.0 * 1.20 / 6.00]),
    (f"{CID}-11:etch-anisotropy-degree", "exact", [100.0 * (1.0 - 60.0 / 400.0)]),
    (f"{CID}-12:mems-cantilever-stiffness", "mems_k", [40.0, 4.0, 200.0]),
    (f"{CID}-12:mems-cantilever-resonance", "mems_f0_khz", [4.0, 200.0]),
    (f"{CID}-12:mems-tip-deflection", "exact", [13.52 / calc("mems_k", [40.0, 4.0, 200.0])]),
    (f"{CID}-12:ald-thickness-cycles", "exact", [0.110 * 250.0]),
    (f"{CID}-13:lab-mosfet-m4-pred", "mosfet_sat", [2.00, 2.20, 0.60]),
    (f"{CID}-13:lab-oxidation-x4-pred", "dg_xo", [0.300, 0.360, 5.00]),
    (f"{CID}-14:poisson-die-yield", "poisson_yield_pct", [0.400, 0.500]),
    (f"{CID}-14:murphy-die-yield", "murphy_yield_pct", [1.00, 1.00]),
    (f"{CID}-15:capstone-rdev1-snr", "exact", [M_R1["snr"]]),
    (f"{CID}-15:capstone-rdev2-cost", "exact", [M_R2["c_good"]]),
    (f"{CID}-16:synthesis-oxide-scale-id", "exact", [M_R1["id_ua"] * (10.0 / 8.0)]),
    (f"{CID}-16:synthesis-warm-head-snr", "cmos_snr", [M_R1["ns"], 4.0 * M_R1["nd"], 6.0]),
    (f"{CID}-17:case-m2-high-vgs", "case_m2_id", [3.60]),
    (f"{CID}-17:case-m2-low-vgs", "case_m2_id", [1.10]),
]

VARIANT_CASES = [
    (f"{CID}-1:mass-action-minority-holes", "q-02", "mass_action_min", [5.0e15]),
    (f"{CID}-2:einstein-diffusivity", "q-02", "einstein_d", [480.0]),
    (f"{CID}-3:pn-builtin-potential", "q-02", "pn_vbi", [1.0e18, 1.0e16]),
    (f"{CID}-4:shockley-forward-current", "q-02", "shockley_ma", [2.0e-12, 0.580]),
    (f"{CID}-5:photodiode-responsivity", "q-02", "pd_resp", [0.650, 650.0]),
    (f"{CID}-6:mos-gate-capacitance", "q-02", "mos_cg_pc_v", [1.0e-4, 8.00]),
    (f"{CID}-7:mosfet-sat-drain-current", "q-02", "mosfet_sat", [2.00, 2.10, 0.60]),
    (f"{CID}-8:clm-output-resistance", "q-02", "clm_ro", [0.080, 2.00]),
    (f"{CID}-9:deal-grove-thickness", "q-02", "dg_xo", [0.300, 0.360, 3.00]),
    (f"{CID}-10:rayleigh-min-pitch", "q-02", "rayleigh_r", [0.35, 193.0, 1.35]),
    (f"{CID}-11:implant-junction-depth", "q-02", "implant_xj", [150.0, 50.0, 100.0]),
    (f"{CID}-12:mems-cantilever-stiffness", "q-02", "mems_k", [50.0, 3.0, 150.0]),
    (f"{CID}-13:lab-mosfet-m4-pred", "q-02", "mosfet_sat", [2.00, 2.00, 0.60]),
    (f"{CID}-14:poisson-die-yield", "q-02", "poisson_yield_pct", [0.250, 0.200]),
    (f"{CID}-15:capstone-rdev1-snr", "q-02", "exact", [M_P2["snr"]]),
    (f"{CID}-16:synthesis-oxide-scale-id", "q-02", "exact", [M_R1["id_ua"] * (10.0 / 12.5)]),
    (f"{CID}-17:case-m2-high-vgs", "q-02", "case_m2_id", [3.00]),
]

DI_CASES = [
    (f"{CID}-1:boltzmann-vs-fd-audit", "fd_3kt_pct", "fd_pct", [3.0]),
    (f"{CID}-2:diffusion-flux-audit", "j_diff_mag", "j_diff", [25.0, 2.0e16, 4.00]),
    (f"{CID}-3:one-sided-depletion-audit", "xn_um", "pn_xn_um", [1.0e17, 1.0e16, 4.00]),
    (f"{CID}-4:pv-series-resistance-loss", "p_net_wm2", "pv_pnet_wm2", [0.540, 35.2, 1.50]),
    (f"{CID}-5:shot-vs-read-noise-audit", "snr_lowlight", "cmos_snr", [25.0, 10.0, 12.0]),
    (f"{CID}-6:mos-body-effect-audit", "dv_th_v", "mos_body_dvth", [1.0e17, 10.0, 1.20]),
    (f"{CID}-7:subthreshold-leakage-audit", "ioff_factor", "ioff_fold", [0.240, 0.080]),
    (f"{CID}-8:static-vs-dynamic-power-audit", "p_tot_w", "exact", [calc("cmos_pdyn", [0.20, 50.0, 1.20, 500.0]) + 1.20 * 1.50]),
    (f"{CID}-9:parabolic-vs-linear-audit", "parab_over_exact", "exact", [math.sqrt(0.360 * 0.50) / 0.300]),
    (f"{CID}-10:na-dof-tradeoff-audit", "dof_high_na_nm", "rayleigh_dof", [0.50, 365.0, 1.00]),
    (f"{CID}-11:implant-anneal-channeling-audit", "sigma_eff_nm", "exact", [math.sqrt(40.0**2 + 30.0**2)]),
    (f"{CID}-12:step-coverage-trench-audit", "step_cov_pct", "exact", [100.0 * 144.0 / 180.0]),
    (f"{CID}-13:lab-photodiode-d4-d6-audit", "d4_resp_aw", "pd_resp", [0.800, 750.0]),
    (f"{CID}-14:make-vs-buy-breakeven-audit", "n_breakeven_dies", "exact", [60000.0 / (50.0 - 2400.0 / (200.0 * 0.60))]),
    (f"{CID}-15:capstone-pdev1-yield-audit", "pdev1_ym_pct", "exact", [M_P1["ym_pct"]]),
    (f"{CID}-16:synthesis-die-shrink-cost", "c_good_shrunk", "exact", [2400.0 / (375.0 * (calc("murphy_yield_pct", [0.40, 0.50]) / 100.0))]),
    (f"{CID}-17:case-probe-discrimination-snr", "snr_high_vgs", "case_snr", [3.60, 0.050]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_sources_objectives_and_non_operational_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Semiconductor Devices, Photodetectors, MEMS & Cleanroom Microfabrication"
    assert MANIFEST["domain"] == "Electrical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "physics-em",
        "circuits-1",
        "materials-science",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "statistical-quantum-physics",
        "analog-electronics",
        "optics-photonics-microscopy",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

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
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-microdevice-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    # 118 practice items, exact breakdown, 0 unpracticed objectives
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

    # Units, distractors, and tight complement-scaled tolerances on near-100% items
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (q["id"], v["id"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])

    # 80 cards, 6 Case Studio prompts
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

    # Source provenance: ONLY the 7 vetted link-only sdpm-* IDs and all 7 used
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

    # Non-operational disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-microdevice-audit-guide.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/16-case-analysis-parameter-identifiability-and-scope-audit.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "synthetic-original",
        "hydrofluoric",
        "tape-out",
        "laser",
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
            prose = "".join(
                p for p in code_span.split(text) if not code_span.fullmatch(p)
            )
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
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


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


def test_symbolic_items_grade_equivalent_wrong_and_disallowed_functions():
    cases = [
        (
            f"{CID}-7:symbolic-mosfet-saturation-current",
            [
                "0.5 * k_n * (V_gs - V_th)^2",
                "(k_n / 2) * (V_gs**2 - 2 * V_gs * V_th + V_th**2)",
                "k_n * (V_th - V_gs)**2 / 2",
            ],
            [
                "k_n * (V_gs - V_th)**2",
                "k_n * (V_gs - V_th) / 2",
                "k_n * (V_gs + V_th)**2 / 2",
            ],
            ["k_n * sin(V_gs - V_th)", "k_n * exp(V_gs - V_th)"],
        ),
        (
            f"{CID}-10:symbolic-rayleigh-resolution",
            [
                "lam * k_1 * NA**(-1)",
                "(k_1 / NA) * lam",
                "k_1 * lam * NA^(-1)",
            ],
            [
                "k_1 * lam / NA**2",
                "k_1 * NA / lam",
                "lam / (k_1 * NA)",
            ],
            ["k_1 * lam / sin(NA)", "k_1 * exp(lam / NA)"],
        ),
    ]
    for qid, good_exprs, wrong_exprs, disallowed_exprs in cases:
        item = BANK[qid]
        spec = item["solution_spec"]
        assert item["type"] == "symbolic"
        for expr in good_exprs:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        for expr in wrong_exprs:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert not grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        for bad_fn in disallowed_exprs:
            with pytest.raises(SymbolicExpressionError):
                equivalent(bad_fn, spec["expression"], spec["variables"], spec["assumptions"])
            res = grade(item, AttemptRequest(response=bad_fn))
            assert not res.correct and res.feedback.diagnosis == "malformed_response"


def test_graph_items_verify_full_partial_and_zero_credit():
    for qid in (
        f"{CID}-4:graph-illuminated-photodiode-pv-iv",
        f"{CID}-7:graph-mosfet-saturation-transfer",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))

        # Full credit
        good = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=good))
        assert full_res.correct and full_res.score == pytest.approx(item["points"]), qid

        # Partial credit (keep first point exact, shift remaining points far off)
        partial = {}
        for idx, p in enumerate(pts):
            if idx == 0:
                partial[f"{p['id']}_x"] = str(p["x"])
                partial[f"{p['id']}_y"] = str(p["y"])
            else:
                partial[f"{p['id']}_x"] = str(p["x"] + 50.0)
                partial[f"{p['id']}_y"] = str(p["y"] + 50.0)
        partial_res = grade(item, AttemptRequest(response=partial))
        assert not partial_res.correct
        assert 0.0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        # Zero credit
        bad = {
            **{f"{p['id']}_x": str(p["x"] + 100.0) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + 100.0) for p in pts},
        }
        zero_res = grade(item, AttemptRequest(response=bad))
        assert not zero_res.correct and zero_res.score == 0.0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. MOSFET transfer CSV
    mos = {r["run_id"]: r for r in load_csv("labs/mosfet-transfer-output-synthetic.csv")}
    assert len(mos) == 6
    assert all(r["data_status"] == "synthetic-original" for r in mos.values())
    assert mos["M4"]["I_d_mA"] == "" and mos["M4"]["sqrt_Id_mA_half"] == ""
    for rid in ("M1", "M2", "M3", "M5"):
        row = mos[rid]
        vgs = float(row["V_gs_V"])
        id_model = calc("mosfet_sat", [2.00, vgs, 0.60])
        assert float(row["I_d_mA"]) == pytest.approx(id_model, abs=1e-3), rid
        assert float(row["sqrt_Id_mA_half"]) == pytest.approx(math.sqrt(id_model), abs=1e-3), rid
    m6_model = calc("mosfet_sat", [2.00, float(mos["M6"]["V_gs_V"]), 0.60])
    assert float(mos["M6"]["I_d_mA"]) == pytest.approx(5.450, abs=1e-3)
    assert float(mos["M6"]["I_d_mA"]) < m6_model - 2.0

    # 2. Photodiode spectral QE & dark current CSV
    pd = {r["run_id"]: r for r in load_csv("labs/photodiode-qe-dark-current-synthetic.csv")}
    assert len(pd) == 6
    assert all(r["data_status"] == "synthetic-original" for r in pd.values())
    assert pd["D4"]["responsivity_A_W"] == "" and pd["D4"]["I_ph_uA"] == ""
    for rid in ("D1", "D2", "D3", "D5"):
        row = pd[rid]
        resp = calc("pd_resp", [0.800, float(row["wavelength_nm"])])
        assert float(row["responsivity_A_W"]) == pytest.approx(resp, abs=5e-4), rid
        assert float(row["I_ph_uA"]) == pytest.approx(resp * float(row["P_opt_uW"]), abs=0.02), rid
        assert float(row["I_dark_nA"]) == pytest.approx(2.00, abs=1e-3), rid
    assert float(pd["D6"]["wavelength_nm"]) == 1150.0
    assert float(pd["D6"]["responsivity_A_W"]) == pytest.approx(0.0150, abs=1e-4)
    assert float(pd["D6"]["I_dark_nA"]) == pytest.approx(calc("dark_temp", [2.00, 330.0, 300.0]), abs=0.05)

    # 3. Deal-Grove oxidation CSV
    ox = {r["run_id"]: r for r in load_csv("labs/deal-grove-oxidation-synthetic.csv")}
    assert len(ox) == 6
    assert all(r["data_status"] == "synthetic-original" for r in ox.values())
    assert ox["X4"]["x_o_um"] == "" and ox["X4"]["t_over_xo_h_per_um"] == ""
    for rid in ("X1", "X2", "X3", "X5"):
        row = ox[rid]
        t_h = float(row["time_h"])
        xo = calc("dg_xo", [0.300, 0.360, t_h])
        assert float(row["x_o_um"]) == pytest.approx(xo, abs=5e-4), rid
        assert float(row["t_over_xo_h_per_um"]) == pytest.approx(t_h / xo, abs=5e-4), rid
    x6_dg = calc("dg_xo", [0.300, 0.360, float(ox["X6"]["time_h"])])
    assert float(ox["X6"]["x_o_um"]) == pytest.approx(0.0420, abs=5e-4)
    assert float(ox["X6"]["x_o_um"]) > x6_dg + 0.015


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_DEV_1", "R_DEV_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_DEV_1"])
    assert f1 == set()
    assert m1["snr"] == pytest.approx(36.94, abs=0.02)
    assert m1["id_ua"] == pytest.approx(220.00, abs=0.05)
    assert m1["r_min"] == pytest.approx(365.0, abs=0.1)
    assert m1["dof"] == pytest.approx(730.0, abs=0.1)
    assert m1["k_mems"] == pytest.approx(13.52, abs=0.02)
    assert m1["f0_khz"] == pytest.approx(137.61, abs=0.05)
    assert m1["ym_pct"] == pytest.approx(78.29, abs=0.02)
    assert m1["c_good"] == pytest.approx(10.22, abs=0.02)

    m2, f2 = eval_capstone_row(REH_MAP["R_DEV_2"])
    assert f2 == {"mosfet", "litho", "yield_cost"}
    assert m2["dof"] == pytest.approx(285.2, abs=0.1)
    assert m2["c_good"] == pytest.approx(36.93, abs=0.02)

    assert set(CAND_MAP) == {"P_DEV_1", "P_DEV_2", "P_DEV_3", "P_DEV_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_DEV_1": {"snr", "yield_cost"},
        "P_DEV_2": set(),
        "P_DEV_3": {"litho", "mems"},
        "P_DEV_4": {"mosfet", "mems", "yield_cost"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "36.94",
        "220.00",
        "365.0",
        "730.0",
        "13.52",
        "137.61",
        "78.29",
        "10.22",
        "285.2",
        "36.93",
        "39.05",
        "8.78",
        "26.17",
    ):
        assert token in worked, token
