"""Heat and Mass Transfer 0.4.0 package validation, provenance, CSV & independent recalculations."""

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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/heat-mass-transfer"
CID = "heat-mass-transfer"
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
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))

SIGMA_SB = 5.67037e-8
T_INF_PROJ = 300.0
T_HOT_IN_PROJ = 420.0
T_COLD_IN_PROJ = 300.0
RHO_CP_PROJ = 1200.0
LE_PROJ = 1.15
DELTA_CA_PROJ = 0.0400


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eps_counterflow(ntu: float, cr: float) -> float:
    if abs(cr - 1.0) < 1e-12:
        return ntu / (1.0 + ntu)
    exp_term = math.exp(-ntu * (1.0 - cr))
    return (1.0 - exp_term) / (1.0 - cr * exp_term)


def eval_lab_trace(row: dict[str, str]) -> dict[str, float]:
    re_d = float(row["reynolds_d"])
    pr = float(row["prandtl"])
    kf = float(row["k_fluid_w_m_k"])
    diam = float(row["tube_d_m"])
    cmin = float(row["c_min_w_k"])
    cmax = float(row["c_max_w_k"])
    ua = float(row["ua_w_k"])
    t_hin = float(row["t_hot_in_k"])
    t_cin = float(row["t_cold_in_k"])
    rho_cp = float(row["rho_cp_j_m3_k"])
    lewis = float(row["lewis_number"])
    delta_ca = float(row["delta_c_a_mol_m3"])
    nu_d = 0.023 * (re_d ** 0.8) * (pr ** 0.4)
    h_pred = nu_d * kf / diam
    eps = eps_counterflow(ua / cmin, cmin / cmax)
    q_pred = eps * cmin * (t_hin - t_cin)
    hm_pred = h_pred / (rho_cp * (lewis ** (2.0 / 3.0)))
    na_pred = hm_pred * delta_ca
    return {"nu": nu_d, "h": h_pred, "eps": eps, "q": q_pred, "hm": hm_pred, "na": na_pred}


def eval_project_candidate(row: dict[str, str]) -> dict[str, float]:
    h_conv = float(row["h_conv_w_m2_k"])
    l_char = float(row["l_char_m"])
    k_solid = float(row["k_solid_w_m_k"])
    q_flux = float(row["q_flux_w_m2"])
    wall_t = float(row["wall_thickness_m"])
    k_wall = float(row["k_wall_w_m_k"])
    ua = float(row["ua_w_k"])
    cmin = float(row["c_min_w_k"])
    cmax = float(row["c_max_w_k"])
    fin_ml = float(row["fin_ml"])
    fin_ratio = float(row["fin_area_ratio"])
    bi = h_conv * l_char / k_solid
    t_wall = T_INF_PROJ + q_flux * (wall_t / k_wall + 1.0 / h_conv)
    eps = eps_counterflow(ua / cmin, cmin / cmax)
    q_duty = eps * cmin * (T_HOT_IN_PROJ - T_COLD_IN_PROJ)
    n_a = (h_conv / (RHO_CP_PROJ * (LE_PROJ ** (2.0 / 3.0)))) * DELTA_CA_PROJ
    eta_f = math.tanh(fin_ml) / fin_ml
    eta_o = 1.0 - fin_ratio * (1.0 - eta_f)
    return {"bi": bi, "twall": t_wall, "q": q_duty, "na": n_a, "etao": eta_o}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/convection-exchanger-diffusion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/thermal-mass-rehearsal.csv")}

    # L1
    r1_a = 1.0 / (50.0 * 1.50) + 0.060 / (1.50 * 1.50) + 0.080 / (0.200 * 1.50) + 1.0 / (20.0 * 1.50)
    q1_b = (2.0 * math.pi * 5.00 * 0.400 * 120.0) / math.log(0.060 / 0.030)
    rcr1 = 0.240 / 12.0
    ratio1_cr = (rcr1 / 0.0080) / (1.0 + math.log(rcr1 / 0.0080))

    # L2
    tmax2 = 310.0 + (6.00e5 * 0.025) / 300.0 + (6.00e5 * (0.025 ** 2)) / (2.0 * 25.0)
    m2 = math.sqrt((40.0 * 4.0) / (160.0 * 0.010))
    etaf2 = math.tanh(m2 * 0.080) / (m2 * 0.080)
    bi_d2 = (100.0 * 0.0040) / 100.0
    m2_conv = math.sqrt(100.0 / (100.0 * 0.0040))
    sqrt_bi2 = math.sqrt(bi_d2)
    epsf2_conv = (1.0 / sqrt_bi2) * (
        (math.sinh(m2_conv * 0.040) + sqrt_bi2 * math.cosh(m2_conv * 0.040))
        / (math.cosh(m2_conv * 0.040) + sqrt_bi2 * math.sinh(m2_conv * 0.040))
    )

    # L3
    tau3 = (8000.0 * 450.0 * (0.030 / 6.0)) / 120.0
    t3_a = 300.0 + (700.0 - 300.0) * math.exp(-150.0 / tau3)
    eta3 = 0.030 / (2.0 * math.sqrt(2.00e-6 * 225.0))
    t3_b = 500.0 + (300.0 - 500.0) * math.erf(eta3)
    zeta1_3 = 0.8603335890193797
    c1_3 = (4.0 * math.sin(zeta1_3)) / (2.0 * zeta1_3 + math.sin(2.0 * zeta1_3))
    fo3 = (4.00e-6 * 320.0) / (0.040 ** 2)
    t3_heisler = 300.0 + (580.0 - 300.0) * c1_3 * math.exp(-(zeta1_3 ** 2) * fo3)

    # L4
    t_node4 = (450.0 + 330.0 + 390.0 + 310.0) / 4.0 + (2.00e5 * (0.020 ** 2)) / (4.0 * 20.0)
    bi_dx4 = (150.0 * 0.020) / 15.0
    dt_max4 = ((1.0 / (2.0 * (2.0 + bi_dx4))) * (0.020 ** 2)) / 4.00e-6
    bi_dx4_corner = (180.0 * 0.020) / 12.0
    t_corner4 = (
        410.0 + 390.0 + 2.0 * bi_dx4_corner * 300.0 + (6.00e5 * (0.020 ** 2)) / (2.0 * 12.0)
    ) / (2.0 * (1.0 + bi_dx4_corner))

    # L5
    re5 = (8.00 * 0.400) / 1.60e-5
    h5 = (0.664 * (re5 ** 0.5) * (0.710 ** (1.0 / 3.0)) * 0.0260) / 0.400
    re5_mix = (18.0 * 1.20) / 1.60e-5
    h5_mix = ((0.037 * (re5_mix ** 0.8) - 871.0) * (0.710 ** (1.0 / 3.0)) * 0.0260) / 1.20
    cf5_rc = 0.560 / (0.5 * 1.15 * (16.0 ** 2))
    hx5_rc = ((cf5_rc / 2.0) / (0.710 ** (2.0 / 3.0))) * 1.15 * 1007.0 * 16.0

    # L6
    re6 = (4.0 * 0.150) / (math.pi * 0.025 * 5.00e-4)
    h6 = (0.023 * (re6 ** 0.8) * (3.50 ** 0.4) * 0.600) / 0.025
    tmo6 = 380.0 - (380.0 - 300.0) * math.exp(-(1200.0 * math.pi * 0.020 * 2.50) / (0.100 * 4180.0))
    f6_gn = (0.790 * math.log(6500.0) - 1.64) ** (-2.0)
    nu6_gn = ((f6_gn / 8.0) * (6500.0 - 1000.0) * 5.40) / (
        1.0 + 12.7 * ((f6_gn / 8.0) ** 0.5) * (5.40 ** (2.0 / 3.0) - 1.0)
    )
    h6_gn = (nu6_gn * 0.610) / 0.024

    # L7
    ra7 = (9.81 * (1.0 / 320.0) * 40.0 * (0.500 ** 3)) / (1.80e-5 * 2.55e-5)
    nu7 = (0.825 + (0.387 * (ra7 ** (1.0 / 6.0))) / ((1.0 + (0.492 / 0.706) ** (9.0 / 16.0)) ** (8.0 / 27.0))) ** 2
    h7 = (nu7 * 0.0278) / 0.500
    h7_cond = 0.729 * ((960.0 * 959.4 * 9.81 * 2.26e6 * (0.680 ** 3)) / (3.00e-4 * 15.0 * 0.020)) ** 0.25
    delta7_um = (
        (
            (4.0 * 0.680 * 3.00e-4 * 6.0 * 0.040)
            / (960.0 * (960.0 - 0.600) * 9.81 * 2.26e6)
        )
        ** 0.25
    ) * 1.0e6

    # L8
    lmtd8 = ((440.0 - 340.0) - (360.0 - 300.0)) / math.log((440.0 - 340.0) / (360.0 - 300.0))
    q8 = eps_counterflow(4800.0 / 2400.0, 2400.0 / 3600.0) * 2400.0 * (450.0 - 300.0) / 1000.0
    area8_fouled = (0.720 / (1.0 - 0.720)) * 2800.0 * (1.0 / 1200.0 + 2.50e-4)

    # L9
    lmax9 = 2897.8 / 1200.0
    q9_plate = (SIGMA_SB * (900.0 ** 4 - 400.0 ** 4)) / (1.0 / 0.500 + 1.0 / 0.800 - 1.0)
    q9_n3 = (SIGMA_SB * (900.0 ** 4 - 300.0 ** 4)) / (
        1.0 / 0.600 + 1.0 / 0.600 - 1.0 + 3.0 * (2.0 / 0.080 - 1.0)
    )

    # L10
    n10_stef = ((50.0 * 2.00e-5) / 0.040) * math.log((1.0 - 0.050) / (1.0 - 0.250))
    phi10 = 0.0030 * math.sqrt(0.800 / 2.00e-6)
    eta10_cat = math.tanh(phi10) / phi10
    m10_uptake = 2.0 * 18.0 * math.sqrt((2.00e-9 * 1800.0) / math.pi)

    # L11
    hm11 = 60.0 / (1200.0 * (1.20 ** (2.0 / 3.0)))
    kl11 = 1.0 / (1.0 / 2.00e-4 + 1.0 / (2.50 * 4.00e-3))
    sh11_lam = 0.664 * (((0.250 * 0.400) / 1.00e-6) ** 0.5) * ((1.00e-6 / 1.25e-9) ** (1.0 / 3.0))

    # L12
    mdot12 = (45.0 * (312.0 - 294.0)) / 2.45e6
    t_life12 = (1000.0 * (2.00e-4 ** 2)) / (8.0 * 2.50e-5 * 0.020)
    bm12 = 0.400 / (1.0 - 0.400)
    t_life12_sp = (4.00e-4 ** 2) / ((8.0 * 1.00 * 2.00e-5 / 800.0) * math.log(1.0 + bm12))

    # L13
    hm02 = eval_lab_trace(traces["HM02"])
    hm06 = eval_lab_trace(traces["HM06"])

    # L14
    twall14 = 300.0 + 3800.0 * (0.020 / 20.0 + 1.0 / 46.0)
    na14 = (46.0 / (1200.0 * (1.15 ** (2.0 / 3.0)))) * 0.0400

    # Project guide
    r1m = eval_project_candidate(reh["R_HM_1"])

    # L15
    nu15 = 0.023 * (30000.0 ** 0.8) * (0.710 ** 0.4)
    h15 = (nu15 * 0.0280) / 0.030
    qrad15 = 0.800 * SIGMA_SB * (450.0 ** 4 - 300.0 ** 4)

    # L16
    r16_m1 = 0.060 / 2.00 + 1.0 / 66.6666666667
    r16_m2 = 0.060 / 4.00 + 1.0 / 50.00

    return {
        f"{CID}-1:composite-wall-resistance": (r1_a, "K/W"),
        f"{CID}-1:cylindrical-shell-heat-rate": (q1_b, "W"),
        f"{CID}-1:critical-radius-heat-loss-ratio": (ratio1_cr, ""),
        f"{CID}-2:slab-generation-tmax": (tmax2, "K"),
        f"{CID}-2:pin-fin-efficiency": (etaf2, ""),
        f"{CID}-2:convective-tip-fin-effectiveness": (epsf2_conv, ""),
        f"{CID}-3:lumped-sphere-temp": (t3_a, "K"),
        f"{CID}-3:semi-infinite-erf-temp": (t3_b, "K"),
        f"{CID}-3:heisler-one-term-centerline": (t3_heisler, "K"),
        f"{CID}-4:steady-2d-interior-node": (t_node4, "K"),
        f"{CID}-4:explicit-convective-dt-max": (dt_max4, "s"),
        f"{CID}-4:convective-corner-node-temp": (t_corner4, "K"),
        f"{CID}-5:laminar-flat-plate-h": (h5, "W/(m^2*K)"),
        f"{CID}-5:mixed-flat-plate-h": (h5_mix, "W/(m^2*K)"),
        f"{CID}-5:reynolds-colburn-local-h": (hx5_rc, "W/(m^2*K)"),
        f"{CID}-6:dittus-boelter-tube-h": (h6, "W/(m^2*K)"),
        f"{CID}-6:isothermal-wall-outlet-temp": (tmo6, "K"),
        f"{CID}-6:gnielinski-tube-h": (h6_gn, "W/(m^2*K)"),
        f"{CID}-7:vertical-plate-natural-conv": (h7, "W/(m^2*K)"),
        f"{CID}-7:nusselt-horizontal-condensation": (h7_cond, "W/(m^2*K)"),
        f"{CID}-7:nusselt-film-thickness-delta": (delta7_um, "μm"),
        f"{CID}-8:counterflow-lmtd": (lmtd8, "K"),
        f"{CID}-8:counterflow-ntu-duty": (q8, "kW"),
        f"{CID}-8:balanced-counterflow-fouled-area": (area8_fouled, "m^2"),
        f"{CID}-9:wien-peak-wavelength": (lmax9, "μm"),
        f"{CID}-9:two-plate-radiosity-flux": (q9_plate, "W/m^2"),
        f"{CID}-9:n-shield-radiosity-flux": (q9_n3, "W/m^2"),
        f"{CID}-10:stefan-diffusion-flux": (n10_stef, "mol/(m^2*s)"),
        f"{CID}-10:thiele-effectiveness": (eta10_cat, ""),
        f"{CID}-10:semi-infinite-cumulative-uptake": (m10_uptake, "mol/m^2"),
        f"{CID}-11:chilton-colburn-hm": (hm11, "m/s"),
        f"{CID}-11:two-film-overall-kl": (kl11, "m/s"),
        f"{CID}-11:laminar-liquid-sherwood": (sh11_lam, ""),
        f"{CID}-12:wet-bulb-evap-flux": (mdot12, ""),
        f"{CID}-12:droplet-d2-lifetime": (t_life12, "s"),
        f"{CID}-12:spalding-droplet-d2-lifetime": (t_life12_sp, "s"),
        f"{CID}-13:hm02-h-pred": (hm02["h"], ""),
        f"{CID}-13:hm06-q-pred": (hm06["q"], ""),
        f"{CID}-14:coupled-twall": (twall14, "K"),
        f"{CID}-14:coupled-mass-flux": (na14, ""),
        f"{CID}-project-guide:rehearsal-r1-twall": (r1m["twall"], "K"),
        f"{CID}-project-guide:rehearsal-r1-q": (r1m["q"], "W"),
        f"{CID}-15:synth-h-internal": (h15, "W/(m^2*K)"),
        f"{CID}-15:synth-rad-flux": (qrad15, "W/m^2"),
        f"{CID}-16:discrim-m1-res": (r16_m1, ""),
        f"{CID}-16:discrim-delta-res": (abs(r16_m1 - r16_m2), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/convection-exchanger-diffusion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/thermal-mass-rehearsal.csv")}

    r1_av = 1.0 / (40.0 * 2.00) + 0.080 / (1.60 * 2.00) + 0.120 / (0.300 * 2.00) + 1.0 / (25.0 * 2.00)
    q1_bv = (2.0 * math.pi * 4.00 * 0.500 * 150.0) / math.log(0.080 / 0.040)
    tmax2v = 300.0 + (4.50e5 * 0.020) / 200.0 + (4.50e5 * (0.020 ** 2)) / (2.0 * 18.0)
    m2v = math.sqrt((36.0 * 4.0) / (180.0 * 0.0080))
    etaf2v = math.tanh(m2v * 0.075) / (m2v * 0.075)
    tau3v = (7800.0 * 480.0 * (0.024 / 6.0)) / 90.0
    t3_av = 310.0 + (610.0 - 310.0) * math.exp(-120.0 / tau3v)
    t3_bv = 480.0 + (300.0 - 480.0) * math.erf(0.020 / (2.0 * math.sqrt(1.60e-6 * 100.0)))
    t_node4v = (420.0 + 340.0 + 380.0 + 300.0) / 4.0 + (4.00e5 * (0.015 ** 2)) / (4.0 * 15.0)
    bi_dx4v = (180.0 * 0.025) / 15.0
    dt_max4v = ((1.0 / (2.0 * (2.0 + bi_dx4v))) * (0.025 ** 2)) / 5.00e-6
    h5v = (0.664 * ((10.0 * 0.500 / 2.00e-5) ** 0.5) * (0.700 ** (1.0 / 3.0)) * 0.0280) / 0.500
    h5_mixv = ((0.037 * ((15.0 * 1.60 / 1.60e-5) ** 0.8) - 871.0) * (0.710 ** (1.0 / 3.0)) * 0.0260) / 1.60
    re6v = (4.0 * 0.200) / (math.pi * 0.025 * 5.00e-4)
    h6v = (0.023 * (re6v ** 0.8) * (4.00 ** 0.4) * 0.620) / 0.025
    tmo6v = 390.0 - (390.0 - 310.0) * math.exp(-(1500.0 * math.pi * 0.020 * 2.00) / (0.120 * 4180.0))
    ra7v = (9.81 * (1.0 / 330.0) * 60.0 * (0.400 ** 3)) / (1.90e-5 * 2.68e-5)
    nu7v = (0.825 + (0.387 * (ra7v ** (1.0 / 6.0))) / ((1.0 + (0.492 / 0.709) ** (9.0 / 16.0)) ** (8.0 / 27.0))) ** 2
    h7v = (nu7v * 0.0285) / 0.400
    h7_condv = 0.729 * ((960.0 * 959.4 * 9.81 * 2.26e6 * (0.680 ** 3)) / (3.00e-4 * 20.0 * 0.025)) ** 0.25
    lmtd8v = ((460.0 - 350.0) - (370.0 - 310.0)) / math.log((460.0 - 350.0) / (370.0 - 310.0))
    q8v = eps_counterflow(3600.0 / 2400.0, 2400.0 / 4800.0) * 2400.0 * (460.0 - 300.0) / 1000.0
    lmax9v = 2897.8 / 1600.0
    q9_platev = (SIGMA_SB * (1000.0 ** 4 - 500.0 ** 4)) / (1.0 / 0.400 + 1.0 / 0.800 - 1.0)
    n10_stefv = ((40.0 * 2.50e-5) / 0.050) * math.log((1.0 - 0.100) / (1.0 - 0.300))
    phi10v = 0.0040 * math.sqrt(0.900 / 1.00e-6)
    eta10_catv = math.tanh(phi10v) / phi10v
    hm11v = 72.0 / (1150.0 * (1.10 ** (2.0 / 3.0)))
    kl11v = 1.0 / (1.0 / 3.00e-4 + 1.0 / (2.00 * 6.00e-3))
    mdot12v = (50.0 * (315.0 - 295.0)) / 2.45e6
    t_life12v = (1000.0 * (3.00e-4 ** 2)) / (8.0 * 2.50e-5 * 0.025)
    hm03 = eval_lab_trace(traces["HM03"])
    hm05 = eval_lab_trace(traces["HM05"])
    twall14v = 300.0 + 4000.0 * (0.025 / 25.0 + 1.0 / 50.0)
    na14v = (50.0 / (1200.0 * (1.15 ** (2.0 / 3.0)))) * 0.0400
    r2m = eval_project_candidate(reh["R_HM_2"])
    h15v = (0.023 * (35000.0 ** 0.8) * (0.720 ** 0.4) * 0.0290) / 0.030
    qrad15v = 0.750 * SIGMA_SB * (500.0 ** 4 - 300.0 ** 4)
    r16_m1v = 0.080 / 2.00 + 1.0 / 66.6666666667
    r16_m2v = 0.080 / 4.00 + 1.0 / 50.00

    return {
        (f"{CID}-1:composite-wall-resistance", "r-02"): (r1_av, "K/W"),
        (f"{CID}-1:cylindrical-shell-heat-rate", "cyl-02"): (q1_bv, "W"),
        (f"{CID}-2:slab-generation-tmax", "slab-02"): (tmax2v, "K"),
        (f"{CID}-2:pin-fin-efficiency", "fin-02"): (etaf2v, ""),
        (f"{CID}-3:lumped-sphere-temp", "lump-02"): (t3_av, "K"),
        (f"{CID}-3:semi-infinite-erf-temp", "semi-02"): (t3_bv, "K"),
        (f"{CID}-4:steady-2d-interior-node", "fd-02"): (t_node4v, "K"),
        (f"{CID}-4:explicit-convective-dt-max", "dt-02"): (dt_max4v, "s"),
        (f"{CID}-5:laminar-flat-plate-h", "fp-02"): (h5v, "W/(m^2*K)"),
        (f"{CID}-5:mixed-flat-plate-h", "mix-02"): (h5_mixv, "W/(m^2*K)"),
        (f"{CID}-6:dittus-boelter-tube-h", "db-02"): (h6v, "W/(m^2*K)"),
        (f"{CID}-6:isothermal-wall-outlet-temp", "iso-02"): (tmo6v, "K"),
        (f"{CID}-7:vertical-plate-natural-conv", "nc-02"): (h7v, "W/(m^2*K)"),
        (f"{CID}-7:nusselt-horizontal-condensation", "cond-02"): (h7_condv, "W/(m^2*K)"),
        (f"{CID}-8:counterflow-lmtd", "lmtd-02"): (lmtd8v, "K"),
        (f"{CID}-8:counterflow-ntu-duty", "ntu-02"): (q8v, "kW"),
        (f"{CID}-9:wien-peak-wavelength", "wien-02"): (lmax9v, "μm"),
        (f"{CID}-9:two-plate-radiosity-flux", "rad-02"): (q9_platev, "W/m^2"),
        (f"{CID}-10:stefan-diffusion-flux", "stef-02"): (n10_stefv, "mol/(m^2*s)"),
        (f"{CID}-10:thiele-effectiveness", "cat-02"): (eta10_catv, ""),
        (f"{CID}-11:chilton-colburn-hm", "cc-02"): (hm11v, "m/s"),
        (f"{CID}-11:two-film-overall-kl", "kl-02"): (kl11v, "m/s"),
        (f"{CID}-12:wet-bulb-evap-flux", "wb-02"): (mdot12v, ""),
        (f"{CID}-12:droplet-d2-lifetime", "drop-02"): (t_life12v, "s"),
        (f"{CID}-13:hm02-h-pred", "hm03-h"): (hm03["h"], ""),
        (f"{CID}-13:hm06-q-pred", "hm05-q"): (hm05["q"], ""),
        (f"{CID}-14:coupled-twall", "tw-02"): (twall14v, "K"),
        (f"{CID}-14:coupled-mass-flux", "na-02"): (na14v, ""),
        (f"{CID}-project-guide:rehearsal-r1-twall", "r2-twall"): (r2m["twall"], "K"),
        (f"{CID}-project-guide:rehearsal-r1-q", "r2-q"): (r2m["q"], "W"),
        (f"{CID}-15:synth-h-internal", "syn-h2"): (h15v, "W/(m^2*K)"),
        (f"{CID}-15:synth-rad-flux", "syn-rad2"): (qrad15v, "W/m^2"),
        (f"{CID}-16:discrim-m1-res", "m1-02"): (r16_m1v, ""),
        (f"{CID}-16:discrim-delta-res", "dm-02"): (abs(r16_m1v - r16_m2v), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/convection-exchanger-diffusion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/thermal-mass-rehearsal.csv")}

    r1_a = 1.0 / (50.0 * 1.50) + 0.060 / (1.50 * 1.50) + 0.080 / (0.200 * 1.50) + 1.0 / (20.0 * 1.50)
    m2 = math.sqrt((40.0 * 4.0) / (160.0 * 0.010))
    qf2 = math.sqrt(40.0 * (math.pi * 0.010) * 160.0 * (math.pi * 0.0050 ** 2)) * 50.0 * math.tanh(m2 * 0.080)
    epsf2 = math.sqrt((160.0 * 4.0) / (40.0 * 0.010)) * math.tanh(m2 * 0.080)
    s_buried4 = (2.0 * math.pi * 10.0) / math.log((4.0 * 1.20) / 0.300)
    re5 = (8.00 * 0.400) / 1.60e-5
    re5_sph = (4.00 * 0.020) / 1.60e-5
    nu5_sph = 2.0 + (0.4 * (re5_sph ** 0.5) + 0.06 * (re5_sph ** (2.0 / 3.0))) * (0.710 ** 0.4)
    tmo6 = 380.0 - (380.0 - 300.0) * math.exp(-(1200.0 * math.pi * 0.020 * 2.50) / (0.100 * 4180.0))
    ra7 = (9.81 * (1.0 / 320.0) * 40.0 * (0.500 ** 3)) / (1.80e-5 * 2.55e-5)
    ri7 = (ra7 / 0.706) / ((3.00 * 0.500 / 1.80e-5) ** 2)
    q_chf7 = 0.149 * 2.26e6 * (0.600 ** 0.5) * ((0.059 * 9.81 * 959.4) ** 0.25)
    q9_plate = (SIGMA_SB * (900.0 ** 4 - 400.0 ** 4)) / (1.0 / 0.500 + 1.0 / 0.800 - 1.0)
    q9_shield = q9_plate / (1.0 + (2.0 * (1.0 - 0.100) / 0.100 + 1.0) / (1.0 / 0.500 + 1.0 / 0.800 - 1.0))
    phi10 = 0.0030 * math.sqrt(0.800 / 2.00e-6)
    hm11 = 60.0 / (1200.0 * (1.20 ** (2.0 / 3.0)))
    hm12 = 45.0 / (1160.0 * (0.900 ** (2.0 / 3.0)))
    mdot12 = (45.0 * (312.0 - 294.0)) / 2.45e6
    hm04 = eval_lab_trace(traces["HM04"])
    hm05 = eval_lab_trace(traces["HM05"])
    r1m = eval_project_candidate(reh["R_HM_1"])
    r2m = eval_project_candidate(reh["R_HM_2"])
    h15 = (0.023 * (30000.0 ** 0.8) * (0.710 ** 0.4) * 0.0280) / 0.030

    return {
        f"{CID}-1:resistance-critical-radius-table": {
            "q_wall": 480.0 / r1_a,
            "r_sph": (1.0 / 0.100 - 1.0 / 0.150) / (4.0 * math.pi * 2.50),
            "r_crit": 0.180 / 12.0,
            "crit_regime": "0",
        },
        f"{CID}-2:generation-fin-metrics-table": {
            "cyl_tmax": 320.0 + (8.00e5 * 0.015) / (2.0 * 400.0) + (8.00e5 * (0.015 ** 2)) / (4.0 * 30.0),
            "fin_qf": qf2,
            "fin_eps": epsf2,
            "fin_rule": "0",
        },
        f"{CID}-3:transient-conduction-table": {
            "bi_sph": (120.0 * (0.030 / 6.0)) / 40.0,
            "q_semi": (4.0 * (500.0 - 300.0)) / math.sqrt(math.pi * 2.00e-6 * 225.0),
            "t_contact": (15000.0 * 600.0 + 3000.0 * 300.0) / (15000.0 + 3000.0),
            "heisler_valid": "0",
        },
        f"{CID}-4:shape-factor-boundary-table": {
            "shape_s": s_buried4,
            "q_pipe": s_buried4 * 1.40 * (350.0 - 290.0),
            "t_bnd": (2.0 * 380.0 + 340.0 + 360.0 + 2.0 * 0.200 * 300.0) / (2.0 * (2.0 + 0.200)),
            "ftcs_stab": "0",
        },
        f"{CID}-5:external-bluff-analogy-table": {
            "sph_nu": nu5_sph,
            "sph_h": (nu5_sph * 0.0260) / 0.020,
            "cf_half": 0.332 / (re5 ** 0.5),
            "bl_ratio": "0",
        },
        f"{CID}-6:internal-duct-metrics-table": {
            "dh_rect": (4.0 * 0.040 * 0.020) / (2.0 * (0.040 + 0.020)),
            "q_tube": 0.100 * 4180.0 * (tmo6 - 300.0),
            "ts_lam": 320.0 + (2000.0 * 0.015) / (4.364 * 0.600),
            "entry_scale": "0",
        },
        f"{CID}-7:natural-phase-change-table": {
            "ra_plate": ra7,
            "ri_mixed": ri7,
            "chf_mw": q_chf7 / 1.0e6,
            "chf_crisis": "0",
        },
        f"{CID}-8:exchanger-comparison-table": {
            "ua_fouled": 1.0 / (1.0 / 3000.0 + 0.00020 / 2.00),
            "eps_pf": (1.0 - math.exp(-2.00 * (1.0 + 2400.0 / 3600.0))) / (1.0 + 2400.0 / 3600.0),
            "eps_cond": 1.0 - math.exp(-2.00),
            "flow_choice": "0",
        },
        f"{CID}-9:view-factor-shield-table": {
            "f21_cav": 0.200 / 1.50,
            "f22_cav": 1.0 - 0.200 / 1.50,
            "q_shield": q9_shield,
            "rerad_rule": "0",
        },
        f"{CID}-10:diffusion-comparison-table": {
            "n_equi": ((50.0 * 2.00e-5) / 0.040) * (0.250 - 0.050),
            "phi_val": phi10,
            "c_erf": 2.00 * (1.0 - math.erf(0.0020 / (2.0 * math.sqrt(1.00e-9 * 1000.0)))),
            "drift_sign": "0",
        },
        f"{CID}-11:convective-mass-table": {
            "sh_tube": 0.023 * (20000.0 ** 0.8) * (0.800 ** 0.4),
            "sc_num": 1.50e-5 / 2.00e-5,
            "na_flux": hm11 * 0.0350,
            "film_ctrl": "0",
        },
        f"{CID}-12:evaporative-balance-table": {
            "q_sens": 45.0 * (312.0 - 294.0),
            "hm_wick": hm12,
            "rho_vw": 0.0050 + mdot12 / hm12,
            "lewis_rel": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "hm04_qpred": hm04["q"],
            "hm04_frac_err": abs(float(traces["HM04"]["measured_q_w"]) - hm04["q"]) / hm04["q"],
            "hm05_na_1e3": hm05["na"] * 1000.0,
            "hm04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "bi_mod": (46.0 * 0.014) / 14.0,
            "q_exch": eps_counterflow(600.0 / 300.0, 300.0 / 500.0) * 300.0 * 120.0 / 1000.0,
            "eta_arr": 1.0 - 0.700 * (1.0 - math.tanh(0.800) / 0.800),
            "lever_choice": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_bi": r1m["bi"],
            "r2_na_1e3": r2m["na"] * 1000.0,
            "r1_etao": r1m["etao"],
            "r2_etao": r2m["etao"],
            "rehearsal_decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "hm_syn": h15 / (1160.0 * (1.10 ** (2.0 / 3.0))),
            "q_exch_kw": eps_counterflow(600.0 / 400.0, 400.0 / 800.0) * 400.0 * 100.0 / 1000.0,
            "r_cyl": math.log(0.019 / 0.015) / (2.0 * math.pi * 24.0 * 2.00),
            "lump_frac": 1.0 - math.exp(-0.050 * 0.400),
        },
        f"{CID}-16:model-identifiability-table": {
            "m2_r06": 0.060 / 4.00 + 1.0 / 50.00,
            "m2_slope": 1.0 / 4.00,
            "hrad_600": 0.800 * SIGMA_SB * (600.0 + 300.0) * (600.0 ** 2 + 300.0 ** 2),
            "rad_probe": "0",
        },
    }


def test_heat_mass_transfer_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "differential-equations",
        "thermodynamics",
        "fluid-mechanics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-3:biot-lumped-vs-heisler-transient-audit-structured",
        f"{CID}-8:ntu-effectiveness-fouling-budget-structured",
    }
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert {qid for qid, q in BANK.items() if q["type"] == "symbolic"} == {
        f"{CID}-1:symbolic-composite-wall-flux",
        f"{CID}-8:symbolic-overall-u-plane-wall",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "graph"} == {
        f"{CID}-1:composite-wall-profile-graph",
        f"{CID}-3:lumped-cooling-graph",
    }

    expected_sources = {
        "heat-mass-transfer-ref-mit-ocw-2-51-fall-2008",
        "heat-mass-transfer-ref-mit-ocw-2-51-syllabus",
        "heat-mass-transfer-ref-mit-ocw-2-51-calendar",
        "heat-mass-transfer-ref-mit-ocw-2-51-readings",
        "heat-mass-transfer-ref-mit-ocw-10-302-fall-2004",
        "heat-mass-transfer-ref-mit-ocw-10-302-syllabus",
        "heat-mass-transfer-ref-mit-ocw-10-302-calendar",
        "heat-mass-transfer-ref-mit-ocw-10-302-readings",
        "heat-mass-transfer-ref-lienhard-ahtt",
        "heat-mass-transfer-ref-openstax-uphy2-heat-transfer",
        "heat-mass-transfer-ref-nist-webbook-fluid",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids:
        for sid in expected_sources:
            src = REGISTRY[sid]
            assert src["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
            assert src["imported_assets"] == [] and src["checksum"] is None
            assert src["permissions"] == {
                "linking": True,
                "quotation": False,
                "adaptation": False,
                "redistribution": False,
            }
            assert src["mapped_courses"] == [CID]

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

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "asme", "fda", "clinical"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient ablation protocol|commercial drug release|asme pressure-vessel stamp)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path

    # Completeness assertion on numeric items
    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_heat_mass_transfer_numeric_items_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_heat_mass_transfer_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_heat_mass_transfer_data_interpretation_items_recompute_and_grade(
    qid: str, expected_fields: dict[str, object]
):
    item = BANK[qid]
    response: dict[str, str] = {}
    for spec in item["solution_spec"]["field_specs"]:
        fid = spec["id"]
        exp = expected_fields[fid]
        if spec["type"] == "single_choice":
            assert str(spec["answer"]) == exp
            response[fid] = str(exp)
        else:
            assert spec["answer"] == pytest.approx(float(exp), abs=spec["tolerance"])
            response[fid] = f"{float(exp):.12g}"
    assert grade(item, AttemptRequest(response=response)).correct, qid
    first_fid = next(iter(response))
    bad = "1" if response[first_fid] == "0" else "9.99e8"
    assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_heat_mass_transfer_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert len(set(item["options"])) == len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_heat_mass_transfer_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/convection-exchanger-diffusion-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"reynolds-sweep", "ntu-sweep"}

    for row in traces:
        m = eval_lab_trace(row)
        assert float(row["measured_h_w_m2_k"]) == pytest.approx(m["h"], abs=0.05)
        if row["evidence_status"] == "energy-balance-mismatch":
            assert abs(float(row["measured_q_w"]) - m["q"]) > 3000.0
        else:
            assert float(row["measured_q_w"]) == pytest.approx(m["q"], abs=0.1)
        if row["evidence_status"] == "mass-channel-unrecorded":
            assert row["measured_mass_flux_mol_m2_s"] == ""
        else:
            assert float(row["measured_mass_flux_mol_m2_s"]) == pytest.approx(m["na"], abs=1e-6)

    for row in load_csv("assignments/thermal-mass-rehearsal.csv"):
        m = eval_project_candidate(row)
        passes = (
            m["bi"] <= 0.100
            and m["twall"] <= 390.0
            and m["q"] >= 24000.0
            and m["na"] <= 1.80e-3
            and m["etao"] >= 0.850
        )
        assert passes is (row["candidate_id"] == "R_HM_1")

    project_passing = []
    for row in load_csv("assessment-specs/thermal-mass-candidates.csv"):
        m = eval_project_candidate(row)
        passes = (
            m["bi"] <= 0.100
            and m["twall"] <= 390.0
            and m["q"] >= 24000.0
            and m["na"] <= 1.80e-3
            and m["etao"] >= 0.850
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_H1", "P_H4"]

    guide = (COURSE / "assignments/thermal-mass-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_H1", "P_H2", "P_H3", "P_H4"):
        assert cid in guide
    assert "418.83" in guide


@pytest.mark.parametrize(
    "qid,equivalent_expr,wrong_expr",
    [
        (
            f"{CID}-1:symbolic-composite-wall-flux",
            "k1*k2*(T1 - T3) / (L1*k2 + L2*k1)",
            "(T1 - T3) / (L1*k1 + L2*k2)",
        ),
        (
            f"{CID}-8:symbolic-overall-u-plane-wall",
            "(hi*k*ho) / (k*ho + hi*ho*L + hi*k)",
            "hi + k / L + ho",
        ),
    ],
)
def test_heat_mass_transfer_symbolic_items_grade(
    qid: str, equivalent_expr: str, wrong_expr: str
):
    item = BANK[qid]
    key_expr = item["solution_spec"]["expression"]
    assert grade(item, AttemptRequest(response=key_expr)).correct, qid
    assert grade(item, AttemptRequest(response=equivalent_expr)).correct, qid
    wrong_result = grade(item, AttemptRequest(response=wrong_expr))
    assert not wrong_result.correct and wrong_result.score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-1:composite-wall-profile-graph",
        f"{CID}-3:lumped-cooling-graph",
    ],
)
def test_heat_mass_transfer_graph_items_grade(qid: str):
    item = BANK[qid]
    pts = item["solution_spec"]["points"]
    correct = {
        **{f"{p['id']}_x": str(p["x"]) for p in pts},
        **{f"{p['id']}_y": str(p["y"]) for p in pts},
    }
    wrong = {
        **{f"{p['id']}_x": str(p["x"] + 1000) for p in pts},
        **{f"{p['id']}_y": str(p["y"] + 1000) for p in pts},
    }
    res_ok = grade(item, AttemptRequest(response=correct))
    assert res_ok.correct and res_ok.score == pytest.approx(item["points"]), qid
    res_bad = grade(item, AttemptRequest(response=wrong))
    assert not res_bad.correct and res_bad.score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-3:biot-lumped-vs-heisler-transient-audit-structured",
        f"{CID}-8:ntu-effectiveness-fouling-budget-structured",
    ],
)
def test_heat_mass_transfer_structured_items_grade(qid: str):
    item = BANK[qid]
    assert item["type"] == "structured"
    fields = item["response_fields"]
    specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    full = {f["id"]: str(specs[f["id"]]["answer"]) for f in fields}
    wrong = {
        f["id"]: str((specs[f["id"]]["answer"] + 1) % len(f["options"])) for f in fields
    }
    half_idx = len(fields) // 2
    partial = {
        f["id"]: (full[f["id"]] if idx < half_idx else wrong[f["id"]])
        for idx, f in enumerate(fields)
    }
    expected_partial = sum(float(f["points"]) for f in fields[:half_idx])

    res_full = grade(item, AttemptRequest(response=full))
    assert res_full.correct and res_full.score == pytest.approx(item["points"]), qid
    assert res_full.feedback.diagnosis == "structured_rubric_complete", qid
    assert len(res_full.feedback.components) == len(fields), qid

    res_partial = grade(item, AttemptRequest(response=partial))
    assert not res_partial.correct, qid
    assert res_partial.score == pytest.approx(expected_partial), qid
    assert res_partial.feedback.diagnosis == "structured_rubric_partial", qid
    assert [c.score for c in res_partial.feedback.components] == [
        float(f["points"]) if idx < half_idx else 0.0 for idx, f in enumerate(fields)
    ], qid

    res_wrong = grade(item, AttemptRequest(response=wrong))
    assert not res_wrong.correct and res_wrong.score == 0, qid
    assert res_wrong.feedback.diagnosis == "structured_rubric_incorrect", qid

    res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
    assert not res_malformed.correct and res_malformed.score == 0, qid
    assert res_malformed.feedback.diagnosis == "malformed_response", qid
