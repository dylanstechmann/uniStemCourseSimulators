"""Plasma Physics, Magnetic Confinement, High-Vacuum & Cryogenic Engineering Systems 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
KaTeX/plain-text/worked-example formatting checks, and non-operational safety scope tests.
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
COURSE = ROOT / "content/courses/plasma-physics-fusion-vacuum-cryogenic-systems"
CID = "plasma-physics-fusion-vacuum-cryogenic-systems"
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

ALLOWED_PPFV_SOURCES = {
    "ppfv-mit-22-611j",
    "ppfv-mit-22-611j-syl",
    "ppfv-mit-22-615",
    "ppfv-mit-22-615-syl",
    "ppfv-doe-fes",
    "ppfv-nist-asd",
    "ppfv-nist-vacuum",
}

E_Q = 1.602176634e-19
EPS0 = 8.8541878128e-12
MU0 = 4.0 * math.pi * 1e-7
ME = 9.1093837e-31
MD = 3.344e-27
MALPHA = 6.645e-27
KB = 1.380649e-23
RG = 8.3145
NA = 6.02214076e23
SIGMA_SB = 5.670374419e-8
E_DT = 17.6e6 * E_Q


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_kwargs(**overrides: float) -> tuple[dict[str, float], set[str]]:
    base = dict(
        R0=3.30, a=1.10, kappa=1.80, B0=9.00, Ip=10.0, n20=1.80, T=14.0, tau_e=1.18,
        zeff=1.50, sv=2.40, A_div=12.0, f_rad=0.60, A_wall=260.0, q_out=0.20, Sp=16.0,
        Cd=12.0, Vvac=140.0, Top=20.0, Tcs=30.0, Jwp=110.0, rho_cu=1.00, tdump=12.0,
        Amli=500.0, qmli=2.0, Qcond=55000.0, eta_c=0.25, eta_th=0.40, Mblk=1.15,
        eta_aux=0.50, Pbop=15.0, Cann=110.0, fcap=0.80,
    )
    base.update(overrides)
    ne = base["n20"] * 1e20
    q95 = (5.0 * base["a"] ** 2 * base["B0"] / (base["R0"] * base["Ip"])) * (
        1.0 + base["kappa"] ** 2
    ) / 2.0
    Vp = 2.0 * math.pi**2 * base["R0"] * base["a"] ** 2 * base["kappa"]
    p = 2.0 * ne * (1e3 * E_Q * base["T"])
    beta_t = 100.0 * 2.0 * MU0 * p / (base["B0"] ** 2)
    beta_n = beta_t * (base["a"] * base["B0"] / base["Ip"])
    f_g = base["n20"] / (base["Ip"] / (math.pi * base["a"] ** 2))
    W_th = 1.5 * p * Vp * 1e-6
    f_dt = (6.0 - base["zeff"]) / 5.0
    P_fus = 0.25 * (f_dt * ne) ** 2 * (base["sv"] * 1e-22) * E_DT * Vp * 1e-6
    P_alpha = 0.20 * P_fus
    P_br = 5.35e-37 * base["zeff"] * ne**2 * math.sqrt(base["T"]) * Vp * 1e-6
    P_trans = W_th / base["tau_e"]
    P_aux = P_trans + P_br - P_alpha
    Q_fus = P_fus / P_aux
    q_div = (1.0 - base["f_rad"]) * P_trans / base["A_div"]
    S_eff = base["Sp"] * base["Cd"] / (base["Sp"] + base["Cd"])
    P_base = base["q_out"] * base["A_wall"] / S_eff
    tau_vac = base["Vvac"] / S_eff
    dT_marg = base["Tcs"] - base["Top"]
    e_quench = 1e-3 * base["rho_cu"] * base["Jwp"] ** 2 * base["tdump"]
    Q_cold = base["qmli"] * base["Amli"] + base["Qcond"]
    P_cryo = (Q_cold / base["eta_c"]) * ((300.0 - base["Top"]) / base["Top"]) * 1e-6
    P_th = base["Mblk"] * 0.80 * P_fus + 0.20 * P_fus + P_aux
    P_gross = base["eta_th"] * P_th
    P_recirc = P_aux / base["eta_aux"] + P_cryo + base["Pbop"]
    P_net = P_gross - P_recirc
    f_recirc = 100.0 * P_recirc / P_gross
    slec = (base["Cann"] * 1e6) / (P_net * 8760.0 * base["fcap"])

    fails: set[str] = set()
    if q95 < 3.00 or beta_n > 2.80 or f_g > 0.85:
        fails.add("mhd_stability")
    if Q_fus < 10.0 or q_div > 10.0:
        fails.add("fusion_divertor")
    if P_base > 10.0 or tau_vac > 30.0:
        fails.add("vacuum")
    if dT_marg < 5.0 or e_quench > 250.0 or P_cryo > 12.0:
        fails.add("magnet_cryo")
    if f_recirc > 30.0 or P_net < 150.0 or slec > 90.0:
        fails.add("plant_econ")

    return {
        "q95": q95, "Vp": Vp, "p": p, "beta_t": beta_t, "beta_n": beta_n, "f_g": f_g,
        "W_th": W_th, "f_dt": f_dt, "P_fus": P_fus, "P_alpha": P_alpha, "P_br": P_br,
        "P_trans": P_trans, "P_aux": P_aux, "Q_fus": Q_fus, "q_div": q_div,
        "S_eff": S_eff, "P_base": P_base, "tau_vac": tau_vac, "dT_marg": dT_marg,
        "e_quench": e_quench, "Q_cold": Q_cold, "P_cryo": P_cryo, "P_th": P_th,
        "P_gross": P_gross, "P_recirc": P_recirc, "P_net": P_net, "f_recirc": f_recirc,
        "slec": slec,
    }, fails


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    return eval_capstone_kwargs(
        R0=float(row["major_radius_m"]),
        a=float(row["minor_radius_m"]),
        kappa=float(row["elongation_kappa"]),
        B0=float(row["toroidal_field_T"]),
        Ip=float(row["plasma_current_MA"]),
        n20=float(row["density_1e20_m3"]),
        T=float(row["temp_keV"]),
        tau_e=float(row["tau_e_s"]),
        zeff=float(row["zeff"]),
        sv=float(row["sigma_v_1e_22_m3_s"]),
        A_div=float(row["divertor_area_m2"]),
        f_rad=float(row["div_rad_frac"]),
        A_wall=float(row["wall_area_m2"]),
        q_out=float(row["outgassing_uPa_m_s"]),
        Sp=float(row["pump_speed_m3_s"]),
        Cd=float(row["duct_cond_m3_s"]),
        Vvac=float(row["vac_volume_m3"]),
        Top=float(row["op_temp_K"]),
        Tcs=float(row["tcs_temp_K"]),
        Jwp=float(row["j_wp_A_mm2"]),
        rho_cu=float(row["rho_cu_nOhm_m"]),
        tdump=float(row["t_dump_s"]),
        Amli=float(row["mli_area_m2"]),
        qmli=float(row["mli_flux_W_m2"]),
        Qcond=float(row["cold_cond_W"]),
        eta_c=float(row["eta_cryo"]),
        eta_th=float(row["eta_th"]),
        Mblk=float(row["blanket_mult"]),
        eta_aux=float(row["eta_aux"]),
        Pbop=float(row["p_bop_MW"]),
        Cann=float(row["ann_cost_MCU_yr"]),
        fcap=float(row["cap_factor"]),
    )


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "debye_um":
        ne, t_ev = p
        return 1e6 * math.sqrt(EPS0 * (t_ev * E_Q) / (ne * E_Q**2))
    if family == "plasma_nd":
        ne, t_ev = p
        ld = calc("debye_um", [ne, t_ev]) * 1e-6
        return (4.0 * math.pi / 3.0) * ne * (ld**3)
    if family == "fpe_ghz":
        return (1.0 / (2.0 * math.pi)) * math.sqrt(p[0] * E_Q**2 / (EPS0 * ME)) * 1e-9
    if family == "vth_e_km":
        return math.sqrt(2.0 * p[0] * E_Q / ME) * 1e-3
    if family == "fcd_mhz":
        return (E_Q * p[0] / (2.0 * math.pi * MD)) * 1e-6
    if family == "rld_mm":
        w_kev, b_t = p
        return math.sqrt(2.0 * MD * w_kev * 1e3 * E_Q) / (E_Q * b_t) * 1e3
    if family == "rla_mm":
        w_mev, b_t = p
        return math.sqrt(2.0 * MALPHA * w_mev * 1e6 * E_Q) / (2.0 * E_Q * b_t) * 1e3
    if family == "vd_tor_km":
        wp, wpar, b_t, r_m = p
        return ((wp + 2.0 * wpar) * 1e3) / (b_t * r_m) * 1e-3
    if family == "loss_cone_deg":
        return math.degrees(math.asin(1.0 / math.sqrt(p[0])))
    if family == "trap_mir_pct":
        return 100.0 * math.sqrt(1.0 - 1.0 / p[0])
    if family == "trap_tok_pct":
        eps = p[0]
        return 100.0 * math.sqrt(2.0 * eps / (1.0 + eps))
    if family == "pb_mpa":
        return (p[0] ** 2 / (2.0 * MU0)) * 1e-6
    if family == "va_km":
        b_t, ni = p
        return (b_t / math.sqrt(MU0 * ni * MD)) * 1e-3
    if family == "tau_r":
        a_m, eta = p
        return MU0 * a_m**2 / eta
    if family == "vstar_km":
        dpdr, ne, b_t = p
        return (dpdr / (E_Q * ne * b_t)) * 1e-3
    if family == "rm_mil":
        length_m, vel, eta = p
        return (MU0 * length_m * vel / eta) * 1e-6
    if family == "beta_tp_pct":
        p_mpa, b_t = p
        return 100.0 * 2.0 * MU0 * (p_mpa * 1e6) / (b_t**2)
    if family == "b_in_tp":
        p_mpa, b_t = p
        return b_t * math.sqrt(1.0 - calc("beta_tp_pct", [p_mpa, b_t]) / 100.0)
    if family == "bennett_ma":
        n_line, t_kev = p
        return math.sqrt(16.0 * math.pi * n_line * (t_kev * 1e3 * E_Q) / MU0) * 1e-6
    if family == "q95":
        r0, a, kappa, b0, ip = p
        return (5.0 * a**2 * b0 / (r0 * ip)) * (1.0 + kappa**2) / 2.0
    if family == "fkr_ms":
        tau_a_us, s_lund = p
        return tau_a_us * 1e-3 * (s_lund**0.6)
    if family == "nc_1e20":
        f_ghz = p[0]
        return (4.0 * math.pi**2 * EPS0 * ME / (E_Q**2)) * ((f_ghz * 1e9) ** 2) * 1e-20
    if family == "spitzer_nohm":
        zeff, ln_l, t_ev = p
        return 5.20e-5 * zeff * ln_l / (t_ev**1.5) * 1e9
    if family == "pfus_dens":
        n20, sv22, fdt = p
        return 0.25 * (fdt * n20 * 1e20) ** 2 * (sv22 * 1e-22) * E_DT * 1e-6
    if family == "pbr_mw":
        zeff, n20, t_kev, vp = p
        return 5.35e-37 * zeff * (n20 * 1e20) ** 2 * math.sqrt(t_kev) * vp * 1e-6
    if family == "cs_km":
        return math.sqrt(p[0] * E_Q / MD) * 1e-3
    if family == "phif_v":
        return 0.5 * p[0] * math.log(3671.0 / (2.0 * math.pi))
    if family == "tritium_g_day":
        return (p[0] * 1e6 / E_DT) * 86400.0 * (3.016 / NA)
    if family == "kn_n2":
        p_pa, d_m = p
        return (KB * 300.0 / (math.sqrt(2.0) * math.pi * (0.370e-9) ** 2 * p_pa)) / d_m
    if family == "ctube_ls":
        d_m, length_m = p
        vbar = math.sqrt(8.0 * RG * 300.0 / (math.pi * 0.02801))
        return (math.pi / 12.0) * vbar * (d_m**3 / length_m) * 1e3
    if family == "seff":
        sp, cd = p
        return sp * cd / (sp + cd)
    if family == "pbase_upa":
        q_out, area, sp, cd = p
        seff_m3 = calc("seff", [sp, cd]) * 1e-3
        return (q_out * area) / seff_m3
    if family == "rough_min":
        v_l, s_ls, p0, pc = p
        return (v_l / s_ls) * math.log(p0 / pc) / 60.0
    if family == "mli_wm2":
        eps_eff, th, tc, n_layers = p
        return eps_eff * SIGMA_SB * (th**4 - tc**4) / (n_layers + 1.0)
    if family == "pcryo_mw":
        q_cold, eta_c, t_op = p
        return (q_cold / eta_c) * ((300.0 - t_op) / t_op) * 1e-6
    if family == "thermal_beta_pct":
        n20, t_kev, b_t = p
        return 100.0 * 2.0 * MU0 * (2.0 * n20 * 1e20 * t_kev * 1e3 * E_Q) / (b_t**2)
    if family == "crf_ann":
        cap, rate, years = p
        crf = rate * ((1.0 + rate) ** years) / (((1.0 + rate) ** years) - 1.0)
        return cap * crf
    if family == "rss_weighted":
        return math.sqrt(sum((s * u) ** 2 for s, u in p))
    if family == "var_share_pct":
        target_sq = (p[0][0] * p[0][1]) ** 2
        tot_sq = sum((s * u) ** 2 for s, u in p)
        return 100.0 * target_sq / tot_sq
    if family == "cap_metric":
        key, kwargs = p
        m, _ = eval_capstone_kwargs(**kwargs)
        return m[key]
    raise AssertionError(f"Unknown calc family: {family}")


RTOK1, _ = eval_capstone_kwargs()
IMP22, _ = eval_capstone_kwargs(zeff=2.20)
LB5_NE = 1.80e20
LB5_PFUS = 0.25 * (0.90 * LB5_NE) ** 2 * 2.40e-22 * E_DT * 140.0 * 1e-6
LB5_WTH = 1.5 * (2.0 * LB5_NE * 14000.0 * E_Q) * 140.0 * 1e-6
LB5_PBR = 5.35e-37 * 1.50 * LB5_NE**2 * math.sqrt(14.0) * 140.0 * 1e-6
LB5_QPRED = LB5_PFUS / (LB5_WTH / 1.15 + LB5_PBR - 0.20 * LB5_PFUS)

NUM_CASES = [
    (f"{CID}-1:debye-length-tokamak", "debye_um", [1e20, 10000.0]),
    (f"{CID}-1:plasma-parameter-nd", "plasma_nd", [1e16, 4.0]),
    (f"{CID}-1:electron-plasma-frequency-ghz", "fpe_ghz", [1e20]),
    (f"{CID}-1:electron-thermal-speed-km-s", "vth_e_km", [9.0]),
    (f"{CID}-2:deuteron-cyclotron-freq-mhz", "fcd_mhz", [5.0]),
    (f"{CID}-2:deuteron-larmor-radius-mm", "rld_mm", [10.0, 5.0]),
    (f"{CID}-2:exb-drift-speed-km-s", "exact", [25000.0 / 5.0 / 1000.0]),
    (f"{CID}-2:toroidal-gradb-curv-drift-km-s", "vd_tor_km", [10.0, 10.0, 5.0, 3.0]),
    (f"{CID}-3:mirror-loss-cone-angle-deg", "loss_cone_deg", [4.0]),
    (f"{CID}-3:mirror-trapped-fraction-pct", "trap_mir_pct", [5.0]),
    (f"{CID}-3:tokamak-trapped-fraction-pct", "trap_tok_pct", [0.25]),
    (f"{CID}-3:banana-orbit-width-mm", "exact", [2.0 * 4.0 / math.sqrt(0.25)]),
    (f"{CID}-4:magnetic-pressure-mpa", "pb_mpa", [10.0]),
    (f"{CID}-4:alfven-speed-km-s", "va_km", [5.0, 1e20]),
    (f"{CID}-4:resistive-diffusion-time-s", "tau_r", [1.0, 5e-8]),
    (f"{CID}-4:diamagnetic-drift-km-s", "vstar_km", [4e5, 1e20, 5.0]),
    (f"{CID}-5:theta-pinch-beta-pct", "beta_tp_pct", [0.60, 2.0]),
    (f"{CID}-5:bennett-zpinch-current-ma", "bennett_ma", [1e20, 1.0]),
    (f"{CID}-5:cylindrical-safety-factor-qa", "q95", [3.0, 1.0, 1.0, 6.0, 4.0]),
    (f"{CID}-5:shaped-tokamak-q95", "q95", [3.30, 1.10, 1.80, 9.0, 10.0]),
    (f"{CID}-6:kruskal-shafranov-max-current-ma", "exact", [5.0 * 1.0**2 * 6.0 / (3.0 * 3.0)]),
    (f"{CID}-6:troyon-beta-limit-pct", "exact", [2.80 * 10.0 / (1.10 * 9.0)]),
    (f"{CID}-6:greenwald-density-limit", "exact", [10.0 / (math.pi * 1.10**2)]),
    (f"{CID}-6:fkr-tearing-growth-time-ms", "fkr_ms", [0.200, 1e6]),
    (f"{CID}-7:omode-cutoff-density", "nc_1e20", [140.0]),
    (f"{CID}-7:upper-hybrid-frequency-ghz", "exact", [math.hypot(90.0, 120.0)]),
    (f"{CID}-7:spitzer-resistivity-nohm-m", "spitzer_nohm", [1.50, 17.0, 10000.0]),
    (f"{CID}-7:ohmic-power-density-ratio", "exact", [10.0**1.5]),
    (f"{CID}-8:dt-fusion-power-density", "pfus_dens", [1.80, 2.40, 1.0]),
    (f"{CID}-8:bremsstrahlung-power-mw", "pbr_mw", [1.50, 1.80, 14.0, 140.0]),
    (f"{CID}-8:lawson-triple-product", "exact", [0.180 * 14.0 * 1.18]),
    (f"{CID}-8:alpha-heating-fraction-pct", "exact", [100.0 * 10.0 / 15.0]),
    (f"{CID}-9:bohm-ion-sound-speed-km-s", "cs_km", [50.0]),
    (f"{CID}-9:floating-sheath-potential-v", "phif_v", [50.0]),
    (f"{CID}-9:divertor-heat-flux", "exact", [0.40 * 150.0 / 10.0]),
    (f"{CID}-9:daily-tritium-burn-mass-g", "tritium_g_day", [500.0]),
    (f"{CID}-10:knudsen-number-nitrogen", "kn_n2", [0.100, 0.100]),
    (f"{CID}-10:molecular-tube-conductance-l-s", "ctube_ls", [0.100, 1.00]),
    (f"{CID}-10:series-effective-pumping-speed-l-s", "seff", [600.0, 300.0]),
    (f"{CID}-10:uhv-outgassing-base-pressure", "exact", [0.200 * 6.00 / 0.240]),
    (f"{CID}-11:turbo-h2-backpressure-limit", "exact", [(2.00 / 5e4) * 1e6]),
    (f"{CID}-11:roughing-pump-crossover-time-min", "rough_min", [600.0, 10.0, 1e5, 10.0]),
    (f"{CID}-11:cryopump-regeneration-hours", "exact", [(1.80e5 / 0.500) / 3600.0]),
    (f"{CID}-11:ion-gauge-helium-correction", "exact", [1.80 / 0.180]),
    (f"{CID}-12:adiabatic-quench-energy-density", "exact", [1e-3 * 1.00 * 110.0**2 * 12.0]),
    (f"{CID}-12:quench-dump-time-constant-s", "exact", [12.0 / 0.800]),
    (f"{CID}-12:mli-radiative-heat-flux", "mli_wm2", [0.030, 300.0, 77.0, 30]),
    (f"{CID}-12:carnot-cryoplant-power-mw", "pcryo_mw", [56000.0, 0.25, 20.0]),
    (f"{CID}-13:lab-db6-thermal-beta-pct", "thermal_beta_pct", [2.00, 12.0, 8.00]),
    (f"{CID}-13:lab-vp6-base-pressure", "pbase_upa", [0.20, 6.00, 600.0, 400.0]),
    (f"{CID}-14:crf-annualized-uhv-rig", "crf_ann", [36000.0, 0.06, 8]),
    (f"{CID}-14:gum-beta-quadrature-uncertainty", "rss_weighted", [(1.0, 3.0), (1.0, 5.0), (-2.0, 1.5)]),
    (f"{CID}-15:capstone-rtok1-qfus", "cap_metric", ["Q_fus", {}]),
    (f"{CID}-15:capstone-rtok1-recirc-pct", "cap_metric", ["f_recirc", {}]),
    (f"{CID}-16:synthesis-impurity-upset-qfus", "cap_metric", ["Q_fus", {"zeff": 2.20}]),
    (f"{CID}-16:synthesis-b4-power-leverage", "exact", [(9.00 / 7.50) ** 4]),
    (f"{CID}-17:case-m1-degraded-tau-e", "exact", [RTOK1["W_th"] / (IMP22["P_aux"] + RTOK1["P_alpha"] - RTOK1["P_br"])]),
    (f"{CID}-17:case-neutron-disc-snr", "exact", [abs(RTOK1["P_fus"] - IMP22["P_fus"]) / 25.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:debye-length-tokamak", "q-02", "debye_um", [4e20, 10000.0]),
    (f"{CID}-2:deuteron-cyclotron-freq-mhz", "q-02", "fcd_mhz", [8.0]),
    (f"{CID}-3:mirror-loss-cone-angle-deg", "q-02", "loss_cone_deg", [2.0]),
    (f"{CID}-4:magnetic-pressure-mpa", "q-02", "pb_mpa", [12.0]),
    (f"{CID}-5:theta-pinch-beta-pct", "q-02", "beta_tp_pct", [0.90, 2.0]),
    (f"{CID}-6:kruskal-shafranov-max-current-ma", "q-02", "exact", [5.0 * 1.0**2 * 9.0 / (3.0 * 3.0)]),
    (f"{CID}-7:omode-cutoff-density", "q-02", "nc_1e20", [170.0]),
    (f"{CID}-8:dt-fusion-power-density", "q-02", "pfus_dens", [1.50, 2.40, 1.0]),
    (f"{CID}-9:bohm-ion-sound-speed-km-s", "q-02", "cs_km", [200.0]),
    (f"{CID}-10:knudsen-number-nitrogen", "q-02", "kn_n2", [0.0100, 0.100]),
    (f"{CID}-11:turbo-h2-backpressure-limit", "q-02", "exact", [(2.00 / 1e5) * 1e6]),
    (f"{CID}-12:adiabatic-quench-energy-density", "q-02", "exact", [1e-3 * 1.00 * 155.0**2 * 13.0]),
    (f"{CID}-13:lab-db6-thermal-beta-pct", "q-02", "thermal_beta_pct", [1.80, 15.0, 9.00]),
    (f"{CID}-14:crf-annualized-uhv-rig", "q-02", "crf_ann", [45000.0, 0.05, 10]),
    (
        f"{CID}-15:capstone-rtok1-qfus",
        "q-02",
        "cap_metric",
        ["Q_fus", {"R0": 3.25, "n20": 1.85, "tau_e": 1.20, "zeff": 1.40}],
    ),
    (f"{CID}-16:synthesis-impurity-upset-qfus", "q-02", "cap_metric", ["Q_fus", {"zeff": 2.00}]),
    (
        f"{CID}-17:case-m1-degraded-tau-e",
        "q-02",
        "exact",
        [RTOK1["W_th"] / (60.0 + RTOK1["P_alpha"] - RTOK1["P_br"])],
    ),
]

DI_CASES = [
    (f"{CID}-1:debye-density-quadrupling-audit", "lambda_d_4x", "debye_um", [4e16, 4.0]),
    (f"{CID}-2:alpha-larmor-confinement-audit", "alpha_rl_mm", "rla_mm", [3.52, 9.0]),
    (f"{CID}-3:mirror-reflection-field-audit", "b_ref_t", "exact", [1.50 / (math.sin(math.radians(30.0)) ** 2)]),
    (f"{CID}-4:magnetic-reynolds-number-audit", "rm_millions", "rm_mil", [1.0, 1e5, 1e-7]),
    (f"{CID}-5:diamagnetic-field-depression-audit", "b_internal_t", "b_in_tp", [0.60, 2.0]),
    (f"{CID}-6:troyon-normalized-beta-audit", "beta_n_val", "exact", [4.804 * 1.10 * 6.50 / 10.5]),
    (f"{CID}-7:spitzer-temp-scaling-audit", "eta_4kev_nohm", "exact", [42.0 / (4.0**1.5)]),
    (f"{CID}-8:impurity-dilution-fusion-penalty-audit", "pfus_drop_pct", "exact", [100.0 * (1.0 - 0.80**2)]),
    (f"{CID}-9:divertor-detachment-rad-frac-audit", "frad_min_pct", "exact", [100.0 * (1.0 - 80.0 / 200.0)]),
    (f"{CID}-10:pumpdown-decades-time-audit", "t_4dec_s", "exact", [math.log(1e4)]),
    (f"{CID}-11:ion-gauge-deuterium-audit", "true_d2_upa", "exact", [4.60 / 0.460]),
    (f"{CID}-12:carnot-4k-vs-20k-penalty-audit", "pcryo_4k_mw", "pcryo_mw", [56000.0, 0.20, 4.20]),
    (f"{CID}-13:lab-lb5-radiation-deficit-audit", "lb5_q_deficit_pct", "exact", [100.0 * (LB5_QPRED - 9.910) / LB5_QPRED]),
    (f"{CID}-14:gum-beta-temp-variance-share-audit", "temp_var_share_pct", "var_share_pct", [(1.0, 5.0), (1.0, 3.0), (-2.0, 1.5)]),
    (f"{CID}-15:capstone-ptok4-cryo-audit", "ptok4_pcryo_mw", "cap_metric", ["P_cryo", {"Top": 4.2, "qmli": 8.0, "eta_c": 0.20}]),
    (f"{CID}-16:synthesis-impurity-tau-restore-audit", "tau_e_min_s", "exact", [RTOK1["W_th"] / (IMP22["P_fus"] * 0.30 - IMP22["P_br"])]),
    (f"{CID}-17:case-brem-disc-snr-audit", "brem_snr", "exact", [abs(IMP22["P_br"] - RTOK1["P_br"]) / 1.20]),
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


def test_package_structure_provenance_sources_units_katex_and_non_operational_safety():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Plasma Physics, Magnetic Confinement, High-Vacuum & Cryogenic Engineering Systems"
    )
    assert MANIFEST["domain"] == "Nuclear & Energy Engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "physics-em",
        "thermodynamics",
        "differential-equations",
        "statistical-quantum-physics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "fluid-mechanics",
        "heat-mass-transfer",
        "materials-science",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert sum(1 for p in COURSE.rglob("*") if p.is_file()) == 30

    # Backticked prerequisite course IDs in syllabus.md
    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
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
        # Zero raw '*' emphasis collisions in worked_example
        assert "*" not in lesson["worked_example"], lesson["id"]
        assert len(re.findall(r"\w+", lesson["worked_example"])) >= 35, lesson["id"]
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(text.split()) >= 1100, lesson["reading"]
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        # Strict multi-line KaTeX $$\n...\n$$
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert all(line == "$$" for line in text.splitlines() if "$$" in line), lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= ALLOWED_PPFV_SOURCES

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-plasma-vacuum-audit-guide.md"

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

    # Zero unpracticed objectives
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Units valid, multiple_select has false distractor, symbolic vars literally in prompt
    for qid, q in BANK.items():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), qid
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert re.search(rf"\b{re.escape(var)}\b", q["prompt"]), (qid, var)
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, qid
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (qid, v["id"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])
                    if fs["unit"] == "%" and fs["answer"] < 100.0:
                        assert fs["answer"] + fs["tolerance"] < 100.0, (qid, fs["id"])

    # 80 retrieval cards with plain-text fronts, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"], card["id"]
        assert "*" not in card["front"], card["id"]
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

    # Source provenance: ONLY vetted link-only ppfv-* IDs and all 7 used
    assert len(SOURCE_MAP["modules"]) == 17
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_PPFV_SOURCES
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
        expected_mods = set(src["mapped_modules"])
        actual_mods = {
            m["id"] for m in MANIFEST["modules"] if sid in m["source_ids"]
        }
        assert actual_mods == expected_mods, (sid, actual_mods, expected_mods)

    # All 5 CSVs registered in learner_resources
    assert set(MANIFEST["learner_resources"]) == {
        "labs/debye-beta-scaling-synthetic.csv",
        "labs/lawson-energy-balance-synthetic.csv",
        "labs/uhv-pumpdown-outgassing-synthetic.csv",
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
        + (COURSE / "assignments/capstone-plasma-vacuum-audit-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "nrc",
        "pressure-vessel",
        "asme",
        "cryogen-safety",
        "high-voltage",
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
                f"{CID}-2:symbolic-combined-toroidal-drift",
                "W_perp / (q * B * R) + 2 * W_par / (q * B * R)",
                "(W_perp + W_par) / (q * B * R)",
            ),
            (
                f"{CID}-5:symbolic-plasma-beta-pressure-ratio",
                "p / (B**2 / (2 * mu_0))",
                "mu_0 * p / B**2",
            ),
        ],
        (
            f"{CID}-4:graph-magnetic-pressure-vs-bfield",
            f"{CID}-11:graph-uhv-pumpdown-pressure-vs-duct",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    drift = BANK[f"{CID}-2:symbolic-combined-toroidal-drift"]["solution_spec"]
    with pytest.raises(SymbolicExpressionError):
        equivalent("exp(W_perp / (q * B * R))", drift["expression"], drift["variables"], drift["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Debye & MHD beta scaling CSV
    db = {r["run_id"]: r for r in load_csv("labs/debye-beta-scaling-synthetic.csv")}
    assert len(db) == 6
    assert all(r["data_status"] == "synthetic-original" for r in db.values())
    assert db["DB4"]["measured_beta_pct"] == ""
    for rid in ("DB1", "DB2", "DB3", "DB6"):
        row = db[rid]
        n20 = float(row["electron_density_1e20_m3"])
        t_kev = float(row["temp_keV"])
        b_t = float(row["bfield_T"])
        assert float(row["debye_um"]) == pytest.approx(calc("debye_um", [n20 * 1e20, t_kev * 1e3]), abs=0.02), rid
        assert float(row["measured_beta_pct"]) == pytest.approx(calc("thermal_beta_pct", [n20, t_kev, b_t]), abs=0.01), rid
    db5_th = calc("thermal_beta_pct", [1.60, 14.0, 7.50])
    assert float(db["DB5"]["measured_beta_pct"]) > db5_th * 1.40

    # 2. Lawson energy balance CSV
    lb = {r["run_id"]: r for r in load_csv("labs/lawson-energy-balance-synthetic.csv")}
    assert len(lb) == 6
    assert all(r["data_status"] == "synthetic-original" for r in lb.values())
    assert lb["LB4"]["measured_q"] == ""
    for rid in ("LB1", "LB2", "LB3", "LB6"):
        row = lb[rid]
        ne = float(row["density_1e20_m3"]) * 1e20
        t_kev = float(row["temp_keV"])
        tau_e = float(row["tau_e_s"])
        zeff = float(row["zeff"])
        sv = float(row["sigma_v_1e_22_m3_s"]) * 1e-22
        vp = float(row["volume_m3"])
        f_dt = (6.0 - zeff) / 5.0
        pfus = 0.25 * (f_dt * ne) ** 2 * sv * E_DT * vp * 1e-6
        wth = 1.5 * (2.0 * ne * t_kev * 1e3 * E_Q) * vp * 1e-6
        pbr = 5.35e-37 * zeff * ne**2 * math.sqrt(t_kev) * vp * 1e-6
        q_pred = pfus / (wth / tau_e + pbr - 0.20 * pfus)
        assert float(row["measured_q"]) == pytest.approx(q_pred, abs=0.01), rid
    assert float(lb["LB5"]["measured_q"]) < LB5_QPRED * 0.65

    # 3. UHV pump-down & outgassing CSV
    vp_rows = {r["run_id"]: r for r in load_csv("labs/uhv-pumpdown-outgassing-synthetic.csv")}
    assert len(vp_rows) == 6
    assert all(r["data_status"] == "synthetic-original" for r in vp_rows.values())
    assert vp_rows["VP4"]["measured_pbase_uPa"] == ""
    for rid in ("VP1", "VP2", "VP3", "VP6"):
        row = vp_rows[rid]
        p_pred = calc(
            "pbase_upa",
            [
                float(row["outgassing_uPa_m_s"]),
                float(row["vessel_area_m2"]),
                float(row["pump_speed_L_s"]),
                float(row["duct_conductance_L_s"]),
            ],
        )
        assert float(row["measured_pbase_uPa"]) == pytest.approx(p_pred, abs=0.01), rid
    assert float(vp_rows["VP5"]["measured_pbase_uPa"]) == pytest.approx(16.80, abs=0.02)


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_TOK_1", "R_TOK_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())

    m1, f1 = eval_capstone_row(rehearsal["R_TOK_1"])
    assert m1["q95"] == pytest.approx(3.498, abs=0.002)
    assert m1["beta_n"] == pytest.approx(2.480, abs=0.002)
    assert m1["Q_fus"] == pytest.approx(18.84, abs=0.02)
    assert m1["q_div"] == pytest.approx(4.854, abs=0.005)
    assert m1["P_base"] == pytest.approx(7.583, abs=0.005)
    assert m1["e_quench"] == pytest.approx(145.2, abs=0.2)
    assert m1["P_cryo"] == pytest.approx(3.136, abs=0.005)
    assert m1["f_recirc"] == pytest.approx(28.76, abs=0.05)
    assert m1["slec"] == pytest.approx(74.54, abs=0.05)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_TOK_2"])
    assert m2["q95"] == pytest.approx(2.406, abs=0.002)
    assert m2["beta_n"] == pytest.approx(3.271, abs=0.002)
    assert m2["Q_fus"] == pytest.approx(5.576, abs=0.01)
    assert m2["f_recirc"] == pytest.approx(75.69, abs=0.05)
    assert m2["slec"] == pytest.approx(313.1, abs=0.2)
    assert f2 == {"mhd_stability", "fusion_divertor", "plant_econ"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_TOK_1", "P_TOK_2", "P_TOK_3", "P_TOK_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_TOK_1": {"mhd_stability"},
        "P_TOK_2": set(),
        "P_TOK_3": {"fusion_divertor", "vacuum", "plant_econ"},
        "P_TOK_4": {"magnet_cryo", "plant_econ"},
    }
    for cid, exp in expected_fails.items():
        metrics, fails = eval_capstone_row(candidates[cid])
        assert fails == exp, (cid, fails, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "3.498", "2.480", "18.84", "4.854", "7.583", "145.2", "3.136", "28.76", "74.54",
        "2.406", "3.271", "5.576", "75.69", "313.1",
        "2.303", "4.217", "3.637", "32.01", "58.80", "44.69", "20.78", "110.9",
    ):
        assert token in worked, token
