"""Engineering Thermodynamics 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/thermodynamics"
CID = "thermodynamics"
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

RU = 8.31446
CP_AIR = 1.005
CV_AIR = 0.718
R_AIR = 0.287
K_AIR = 1.400
EXP_AIR = (K_AIR - 1.0) / K_AIR


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_brayton(row: dict[str, str]) -> dict[str, float]:
    t1 = float(row["t1_k"])
    t3 = float(row["t3_k"])
    rp = float(row["pressure_ratio"])
    ec = float(row["eta_comp"])
    et = float(row["eta_turb"])
    eps = float(row["regen_eff"])
    t0 = float(row["t0_k"])

    t2s = t1 * (rp**EXP_AIR)
    t2a = t1 + (t2s - t1) / ec
    t4s = t3 * (rp ** (-EXP_AIR))
    t4a = t3 - et * (t3 - t4s)
    wc = CP_AIR * (t2a - t1)
    wt = CP_AIR * (t3 - t4a)
    wnet = wt - wc
    bwr = wc / wt
    t5 = t2a + eps * (t4a - t2a)
    qin = CP_AIR * (t3 - t5)
    eta_th = wnet / qin
    s_gen_tm = CP_AIR * (math.log(t2a / t2s) + math.log(t4a / t4s))
    x_dest_tm = t0 * s_gen_tm
    return {
        "t2a": t2a,
        "t4a": t4a,
        "wnet": wnet,
        "bwr": bwr,
        "eta_th": eta_th,
        "x_dest_tm": x_dest_tm,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/cycle-exergy-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cycle-design-rehearsal.csv")}

    # Lesson 1 void fraction from lever rule
    alpha_g_1d = (0.0500 * 0.3157) / (0.9500 * 0.00110 + 0.0500 * 0.3157)

    # Lesson 2 vdW
    a_vdw = 233.32
    b_vdw = 0.04157
    p_vdw = (RU * 280.0) / (0.400 - b_vdw) - a_vdw / (0.400**2)
    vc_2d = 3.0 * RU * 200.0 / (8.0 * 5000.0)
    vr_2d = 0.250 / vc_2d
    pr_2d = (8.0 * (250.0 / 200.0)) / (3.0 * vr_2d - 1.0) - 3.0 / (vr_2d**2)

    # Lesson 3 polytropic
    t2_poly = 450.0 * ((100.0 / 500.0) ** (0.25 / 1.25))
    wb_poly = (1.20 * R_AIR * (t2_poly - 450.0)) / (1.0 - 1.25)
    cn_3d = 0.720 * (1.25 - 1.400) / (1.25 - 1.00)
    q_poly_3d = 1.50 * cn_3d * (360.0 - 520.0)

    # Lesson 4 choked nozzle throat velocity
    tstar_4d = 2.0 * 600.0 / (K_AIR + 1.0)
    vstar_4d = math.sqrt(K_AIR * 287.0 * tstar_4d)

    # Lesson 5 Carnot ideal-gas cycle net work
    wnet_5d = 0.500 * R_AIR * (800.0 - 320.0) * math.log(3.00)

    # Lesson 6 compressor
    t2s_6 = 300.0 * (6.0**EXP_AIR)
    t2a_6 = 300.0 + (t2s_6 - 300.0) / 0.800
    sgen_6 = 2.00 * (CP_AIR * math.log(t2a_6 / 300.0) - R_AIR * math.log(6.0))
    eta_c_6d = (12.0**EXP_AIR - 1.0) / (12.0 ** (EXP_AIR / 0.880) - 1.0)

    # Lesson 7 turbine exergy & closed-system non-flow exergy
    sgen_7 = 3.00 * (6.950 - 6.750) - (-60.0 / 420.0)
    xdest_7 = 298.0 * sgen_7
    v1_7d = R_AIR * 600.0 / 500.0
    v0_7d = R_AIR * 300.0 / 100.0
    phi_7d = 2.00 * (
        CV_AIR * (600.0 - 300.0)
        + 100.0 * (v1_7d - v0_7d)
        - 300.0 * (CV_AIR * math.log(600.0 / 300.0) + R_AIR * math.log(v1_7d / v0_7d))
    )

    # Lesson 8 Rankine
    h4a_8 = 3350.0 - 0.850 * (3350.0 - 2120.0)
    eta_8 = ((3350.0 - h4a_8) - (200.0 - 192.0)) / (3350.0 - 200.0)
    eta_8d = 1.0 - 320.0 / ((3420.0 - 205.0) / (6.780 - 0.680))

    # Lesson 9 Diesel & Brayton optimal pressure ratio
    eta_diesel = 1.0 - (18.0 ** (-0.400)) * ((2.20**1.400 - 1.0) / (1.400 * (2.20 - 1.0)))
    rp_opt_9d = (0.850 * 0.880 * (1400.0 / 300.0)) ** (K_AIR / (2.0 * (K_AIR - 1.0)))

    # Lesson 10 VCRC & throttling Gouy-Stodola exergy loss
    h2a_10 = 250.0 + (286.0 - 250.0) / 0.800
    cop_10 = (250.0 - 102.0) / (h2a_10 - 250.0)
    x4_10d = (108.0 - 36.0) / 200.0
    s4_10d = 0.145 + x4_10d * 0.775
    xdest_valve_10d = 300.0 * 0.150 * (s4_10d - 0.390)

    # Lesson 11 Clausius-Clapeyron & vdW inversion temperature
    r_11 = RU / 44.0
    p2_11 = 180.0 * math.exp(-(320.0 / r_11) * (1.0 / 370.0 - 1.0 / 350.0))
    t_inv_11d = (27.0 / 4.0) * 150.0 * ((1.0 - 0.200) ** 2)

    # Lesson 12 humidity ratio & adiabatic saturation
    pv_12 = 0.550 * 4.246
    w_12 = 0.622 * pv_12 / (100.0 - pv_12)
    w2_12d = 0.622 * 2.645 / (100.0 - 2.645)
    w1_12d = (CP_AIR * (22.0 - 35.0) + w2_12d * 2448.7) / (2564.6 - 92.3)

    # Lesson 13 Lab CSV
    tc2 = traces["TC02"]
    tc3 = traces["TC03"]
    tc3_sgen = float(tc3["m_dot_kg_s"]) * (
        float(tc3["s_out_kj_kg_k"]) - float(tc3["s_in_kj_kg_k"])
    ) - (float(tc3["q_in_kw"]) / float(tc3["t_bound_k"]))

    # Lesson 14 Combustion
    dh_comb = (2.0 * (-393520.0) + 3.0 * (-241820.0)) - (-84680.0)
    c_prod = 2.0 * 54.0 + 3.0 * 41.0 + 13.16 * 33.0
    t_ad = 298.15 + (-dh_comb) / c_prod

    # Project rehearsal R_CYCLE_1
    r1_m = eval_brayton(reh["R_CYCLE_1"])

    # Lesson 15 Equilibrium
    kp2_15 = 0.400 * math.exp(-(96000.0 / RU) * (1.0 / 1150.0 - 1.0 / 950.0))
    alpha_15 = math.sqrt(2.40 / (4.0 * 3.00 + 2.40))

    # Lesson 16 Synthesis
    h2a_m2 = 3200.0 - (1620.0 + 80.0) / 4.00
    eta_m2 = (3200.0 - h2a_m2) / (3200.0 - 2680.0)
    xdest_m2 = 298.0 * (4.00 * (6.940 - 6.780) - (-80.0 / 420.0))

    return {
        "thermodynamics-1:mixture-quality": ((0.1800 - 0.00110) / (0.3157 - 0.00110), ""),
        "thermodynamics-1:superheated-interp": (2860.0 + 0.625 * (2948.0 - 2860.0), "kJ/kg"),
        "thermodynamics-1:vapor-void-fraction": (alpha_g_1d, ""),
        "thermodynamics-2:vdw-pressure-mpa": (p_vdw / 1000.0, "MPa"),
        "thermodynamics-2:compressibility-z": ((4500.0 * 0.0450) / (0.250 * 400.0), ""),
        "thermodynamics-2:vdw-reduced-pressure": (pr_2d, ""),
        "thermodynamics-3:polytropic-work": (wb_poly, "kJ"),
        "thermodynamics-3:isothermal-work": (0.500 * R_AIR * 320.0 * math.log(120.0 / 480.0), "kJ"),
        "thermodynamics-3:polytropic-heat-transfer": (q_poly_3d, "kJ"),
        "thermodynamics-4:nozzle-exit-velocity": (math.sqrt(50.0**2 + 2000.0 * 250.0), "m/s"),
        "thermodynamics-4:mixing-chamber-h": ((2.40 * 2900.0 + 1.60 * 500.0) / 4.00, "kJ/kg"),
        "thermodynamics-4:choked-nozzle-velocity": (vstar_4d, "m/s"),
        "thermodynamics-5:carnot-efficiency": (1.0 - 300.0 / 1000.0, ""),
        "thermodynamics-5:carnot-hp-cop": (315.0 / (315.0 - 270.0), ""),
        "thermodynamics-5:carnot-isothermal-work": (wnet_5d, "kJ"),
        "thermodynamics-6:compressor-t2a": (t2a_6, "K"),
        "thermodynamics-6:compressor-sgen": (sgen_6, "kW/K"),
        "thermodynamics-6:polytropic-comp-eta": (eta_c_6d, ""),
        "thermodynamics-7:gouy-stodola-xdest": (xdest_7, "kW"),
        "thermodynamics-7:specific-flow-exergy-drop": ((3100.0 - 2600.0) - 298.0 * (6.750 - 6.950), "kJ/kg"),
        "thermodynamics-7:closed-system-exergy": (phi_7d, "kJ"),
        "thermodynamics-8:ofwh-extraction-y": ((762.80 - 193.00) / (2820.0 - 193.00), ""),
        "thermodynamics-8:actual-rankine-eta": (eta_8, ""),
        "thermodynamics-8:rankine-mean-temp-eta": (eta_8d, ""),
        "thermodynamics-9:otto-efficiency": (1.0 - (9.50 ** (-0.400)), ""),
        "thermodynamics-9:diesel-efficiency": (eta_diesel, ""),
        "thermodynamics-9:brayton-optimal-rp": (rp_opt_9d, ""),
        "thermodynamics-10:vcrc-cop": (cop_10, ""),
        "thermodynamics-10:cascade-mass-ratio": (0.250 * (275.0 - 115.0) / (260.0 - 100.0), "kg/s"),
        "thermodynamics-10:throttling-exergy-loss": (xdest_valve_10d, "kW"),
        "thermodynamics-11:clapeyron-slope": (340.0 / (360.0 * (0.3000 - 0.00120)), ""),
        "thermodynamics-11:clausius-clapeyron-p2": (p2_11, ""),
        "thermodynamics-11:vdw-inversion-temp": (t_inv_11d, "K"),
        "thermodynamics-12:humidity-ratio": (w_12, ""),
        "thermodynamics-12:apparent-molar-mass": (0.30 * 44.0 + 0.70 * 28.0, ""),
        "thermodynamics-12:adiabatic-saturation-w1": (w1_12d, ""),
        "thermodynamics-13:tc03-xdest": (float(tc3["t0_k"]) * tc3_sgen, "kW"),
        "thermodynamics-13:tc02-eta-c": (
            (float(tc2["h_out_is_kj_kg"]) - float(tc2["h_in_kj_kg"]))
            / (float(tc2["h_out_kj_kg"]) - float(tc2["h_in_kj_kg"])),
            "",
        ),
        "thermodynamics-14:adiabatic-flame-temp": (t_ad, "K"),
        "thermodynamics-14:combustion-exergy-loss": (298.15 * (4210.0 - 3320.0), ""),
        "thermodynamics-project-guide:rehearsal-r1-wnet": (r1_m["wnet"], "kJ/kg"),
        "thermodynamics-project-guide:rehearsal-r1-xdest": (r1_m["x_dest_tm"], "kJ/kg"),
        "thermodynamics-15:vant-hoff-kp": (kp2_15, ""),
        "thermodynamics-15:dissociation-extent": (alpha_15, ""),
        "thermodynamics-16:ident-eta-m2": (eta_m2, ""),
        "thermodynamics-16:ident-xdest-m2": (xdest_m2, "kW"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/cycle-exergy-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cycle-design-rehearsal.csv")}
    tc6 = traces["TC06"]
    tc6_xdest = float(tc6["t0_k"]) * float(tc6["m_dot_kg_s"]) * (
        float(tc6["s_out_kj_kg_k"]) - float(tc6["s_in_kj_kg_k"])
    )
    r2_m = eval_brayton(reh["R_CYCLE_2"])
    t2_3 = 400.0 * ((150.0 / 600.0) ** (0.30 / 1.30))
    wb_3 = (0.900 * R_AIR * (t2_3 - 400.0)) / (1.0 - 1.30)
    t2s_6 = 310.0 * (5.0**EXP_AIR)
    t2a_6 = 310.0 + (t2s_6 - 310.0) / 0.850
    sgen_7v = 2.50 * (7.100 - 6.850) - (-50.0 / 400.0)
    h2a_10v = 240.0 + (272.0 - 240.0) / 0.850
    dh_14v = (1.0 * (-393520.0) + 2.0 * (-241820.0)) - (-90000.0)
    c_14v = 1.0 * 54.0 + 2.0 * 41.0 + 7.52 * 33.0
    pv_12v = 0.700 * 3.169

    return {
        ("thermodynamics-1:mixture-quality", "tank-02"): ((0.0950 - 0.00105) / (0.4200 - 0.00105), ""),
        ("thermodynamics-2:vdw-pressure-mpa", "vdw-02"): (
            ((RU * 360.0) / (0.500 - 0.07795) - 656.22 / (0.500**2)) / 1000.0,
            "MPa",
        ),
        ("thermodynamics-3:polytropic-work", "poly-02"): (wb_3, "kJ"),
        ("thermodynamics-4:nozzle-exit-velocity", "nozzle-02"): (math.sqrt(30.0**2 + 2000.0 * 180.0), "m/s"),
        ("thermodynamics-5:carnot-efficiency", "carnot-02"): (1.0 - 290.0 / 870.0, ""),
        ("thermodynamics-6:compressor-t2a", "comp-02"): (t2a_6, "K"),
        ("thermodynamics-7:gouy-stodola-xdest", "exergy-02"): (300.0 * sgen_7v, "kW"),
        ("thermodynamics-8:ofwh-extraction-y", "ofwh-02"): ((670.40 - 190.80) / (2790.0 - 190.80), ""),
        ("thermodynamics-9:otto-efficiency", "otto-02"): (1.0 - (11.0 ** (-0.400)), ""),
        ("thermodynamics-10:vcrc-cop", "vcrc-02"): ((240.0 - 96.0) / (h2a_10v - 240.0), ""),
        ("thermodynamics-11:clapeyron-slope", "clap-02"): (280.0 / (340.0 * (0.2500 - 0.00110)), ""),
        ("thermodynamics-12:humidity-ratio", "psychro-02"): (0.622 * pv_12v / (101.325 - pv_12v), ""),
        ("thermodynamics-13:tc03-xdest", "lab-tc06"): (tc6_xdest, "kW"),
        ("thermodynamics-14:adiabatic-flame-temp", "flame-02"): (298.15 + (-dh_14v) / c_14v, "K"),
        ("thermodynamics-project-guide:rehearsal-r1-wnet", "rehearsal-r2-wnet"): (r2_m["wnet"], "kJ/kg"),
        ("thermodynamics-15:vant-hoff-kp", "vh-02"): (
            0.300 * math.exp(-(110000.0 / RU) * (1.0 / 1200.0 - 1.0 / 1000.0)),
            "",
        ),
        ("thermodynamics-16:ident-eta-m2", "ident-02"): ((3200.0 - (3200.0 - 1620.0 / 4.00)) / (3200.0 - 2680.0), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/cycle-exergy-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cycle-design-rehearsal.csv")}

    h_mix_1 = 670.4 + 0.400 * 2086.0
    v_mix_1 = 0.00110 + 0.400 * (0.3157 - 0.00110)
    u_mix_1 = h_mix_1 - 600.0 * v_mix_1

    p_vdw_2 = (RU * 280.0) / (0.400 - 0.04157) - 233.32 / (0.400**2)
    z_vdw_2 = p_vdw_2 * 0.400 / (RU * 280.0)

    t2_3 = 450.0 * ((100.0 / 500.0) ** (0.25 / 1.25))
    du_3 = 1.20 * CV_AIR * (t2_3 - 450.0)
    wb_3 = (1.20 * R_AIR * (t2_3 - 450.0)) / (1.0 - 1.25)

    v2_4 = math.sqrt(50.0**2 + 2000.0 * 250.0)
    a2_4 = (3.00 * 0.500 / v2_4) * 1e4

    dpsi_7 = 3.00 * ((3100.0 - 2600.0) - 298.0 * (6.750 - 6.950))
    wact_7 = 3.00 * 500.0 - 60.0

    wp_8 = 0.00102 * (10000.0 - 20.0)
    q_8 = (3400.0 - 260.0) + (3420.0 - 2950.0)
    wt_8 = (3400.0 - 2950.0) + (3420.0 - 2280.0)

    c9 = eval_brayton({"t1_k": "300", "t3_k": "1400", "pressure_ratio": "9", "eta_comp": "0.85", "eta_turb": "0.88", "regen_eff": "0.75", "t0_k": "298"})

    cop_10 = (250.0 - 102.0) / (250.0 + (286.0 - 250.0) / 0.800 - 250.0)
    cop_abs_10 = (1.0 - 305.0 / 410.0) * (255.0 / (305.0 - 255.0))

    mu_11 = (320.0 * 1.10e-5 - (-0.00120)) / 1.050

    pv_12 = 0.550 * 4.246
    w1_12 = 0.622 * pv_12 / (100.0 - pv_12)
    w2_12 = 0.622 * 1.402 / (100.0 - 1.402)
    mw_12 = 1.50 * (w1_12 - w2_12)
    h1_12 = 1.005 * 30.0 + w1_12 * (2500.9 + 1.82 * 30.0)
    h2_12 = 1.005 * 12.0 + w2_12 * (2500.9 + 1.82 * 12.0)
    q_12 = 1.50 * (h1_12 - h2_12) - mw_12 * 50.4
    dsmix_12 = -RU * (0.30 * math.log(0.30) + 0.70 * math.log(0.70))

    tc2, tc3, tc4 = traces["TC02"], traces["TC03"], traces["TC04"]
    tc2_xd = float(tc2["t0_k"]) * float(tc2["m_dot_kg_s"]) * (
        float(tc2["s_out_kj_kg_k"]) - float(tc2["s_in_kj_kg_k"])
    )
    tc3_dpsi = float(tc3["m_dot_kg_s"]) * (
        (float(tc3["h_in_kj_kg"]) - float(tc3["h_out_kj_kg"]))
        - float(tc3["t0_k"]) * (float(tc3["s_in_kj_kg_k"]) - float(tc3["s_out_kj_kg_k"]))
    )
    tc3_eta_ii = float(tc3["w_shaft_kw"]) / tc3_dpsi
    tc4_sgen = float(tc4["m_dot_kg_s"]) * (
        float(tc4["s_out_kj_kg_k"]) - float(tc4["s_in_kj_kg_k"])
    )

    dh_14 = (2.0 * (-393520.0) + 3.0 * (-241820.0)) - (-84680.0)
    r1_m = eval_brayton(reh["R_CYCLE_1"])
    r2_m = eval_brayton(reh["R_CYCLE_2"])

    return {
        "thermodynamics-1:mixture-table": {"h_mix": h_mix_1, "u_mix": u_mix_1, "state_postulate": "0"},
        "thermodynamics-2:eos-table": {"tr": 280.0 / 200.0, "z_vdw": z_vdw_2, "force_regime": "0"},
        "thermodynamics-3:first-law-balance": {"du_kj": du_3, "q_kj": du_3 + wb_3, "paddle_sign": "0"},
        "thermodynamics-4:sfee-devices": {
            "a2_cm2": a2_4,
            "wturb_kw": 4.50 * (3200.0 - 2700.0) - 45.0,
            "throttle_ideal": "0",
        },
        "thermodynamics-5:clausius-audit": {
            "cop_r": 250.0 / 50.0,
            "clausius_int": 600.0 / 800.0 - 420.0 / 300.0,
            "cycle_class": "0",
        },
        "thermodynamics-6:entropy-tds-table": {
            "eta_t": (1100.0 - 800.0) / (1100.0 - 740.0),
            "ds_liq": 4.18 * math.log(310.0 / 350.0),
            "neg_ds_validity": "0",
        },
        "thermodynamics-7:exergy-reconciliation": {
            "x_loss_q": (1.0 - 298.0 / 420.0) * 60.0,
            "eta_ii": wact_7 / dpsi_7,
            "throttle_exergy": "0",
        },
        "thermodynamics-8:reheat-rankine-table": {
            "wp_ideal": wp_8,
            "eta_reheat": (wt_8 - wp_8) / q_8,
            "reheat_benefit": "0",
        },
        "thermodynamics-9:brayton-regen-table": {
            "wnet": c9["wnet"],
            "bwr": c9["bwr"],
            "eta_th": c9["eta_th"],
            "regen_cond": "0",
        },
        "thermodynamics-10:vcrc-absorption-table": {
            "ql_kw": 0.120 * (250.0 - 102.0),
            "cop_hp": cop_10 + 1.0,
            "cop_abs_rev": cop_abs_10,
            "valve_vs_turbine": "0",
        },
        "thermodynamics-11:maxwell-jt-table": {
            "mu_jt_mk": mu_11 * 1000.0,
            "dt_drop": mu_11 * (-400.0),
            "maxwell_ds_dp": "0",
        },
        "thermodynamics-12:psychro-coil-table": {
            "mdot_cond": mw_12,
            "q_coil_kw": q_12,
            "ds_mixing": dsmix_12,
            "sensible_heat_rh": "0",
        },
        "thermodynamics-13:lab-reconciliation": {
            "tc02_xdest": tc2_xd,
            "tc03_eta_ii": tc3_eta_ii,
            "tc04_sgen": tc4_sgen,
            "tc04_diag": "0",
        },
        "thermodynamics-14:combustion-metrics-table": {
            "lhv_mol": -dh_14,
            "hhv_lhv_gap": 3.0 * 44010.0,
            "equiv_ratio": 17.2 / 21.5,
            "lean_rich_class": "0",
        },
        "thermodynamics-project-guide:rehearsal-full-reconcile": {
            "r1_bwr": r1_m["bwr"],
            "r1_eta": r1_m["eta_th"],
            "r2_eta": r2_m["eta_th"],
            "r2_xdest": r2_m["x_dest_tm"],
            "rehearsal_decision": "0",
        },
        "thermodynamics-15:equilibrium-shifts-table": {
            "alpha_6atm": math.sqrt(2.40 / (4.0 * 6.00 + 2.40)),
            "y_raoult": 0.40 * 150.0 / 100.0,
            "inert_dilution": "0",
        },
        "thermodynamics-16:model-identifiability": {
            "h2a_m1": 3200.0 - 1620.0 / 4.00,
            "h2a_m2": 3200.0 - (1620.0 + 80.0) / 4.00,
            "break_degen": "0",
        },
    }


def test_thermodynamics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == ("thermodynamics", "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["general-chemistry-2", "calculus-2"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6

    item_types = {q["type"] for q in BANK.values()}
    assert item_types == {
        "numeric",
        "data_interpretation",
        "single_choice",
        "multiple_select",
        "structured",
        "symbolic",
        "graph",
    }
    assert sum(1 for q in BANK.values() if "randomization" in q) == 17

    expected_sources = {
        "thermo-mit-ocw-16-050-fall-2002-syllabus",
        "thermo-mit-ocw-5-60-spring-2008-syllabus",
        "thermo-mit-ocw-10-40-fall-2003-syllabus",
        "thermo-mit-ocw-3-020-spring-2021-syllabus",
        "thermo-openstax-uphy2-ch3-first-law",
        "thermo-openstax-uphy2-ch4-second-law",
        "thermo-nist-webbook-fluid",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    # When integrated (promoted out of catalog_only), all new source IDs must be registered link-only in registry.json.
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
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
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
    for term in ("unreviewed", "formative-only", "boiler", "asme", "fda/ema"):
        assert term in scope_text

    # Verify R4 non-operational / non-clinical exclusions across instructional prompts, CSVs, and cases.
    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"boiler startup checklist|pressure[- ]vessel stamp|refrigerant charging procedure)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv"} and path.name != "course.json":
            assert not forbidden_operational.search(path.read_text(encoding="utf-8")), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_thermodynamics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_thermodynamics_variant_items_recompute_and_grade(key: tuple[str, str], expected: tuple[float, str]):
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
def test_thermodynamics_data_interpretation_items_recompute_and_grade(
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


def test_thermodynamics_structured_item_grades():
    item = BANK["thermodynamics-project-guide:rehearsal-scope-boundary"]
    assert grade(item, AttemptRequest(response={"missing_physics": "0", "non_operational": "0"})).correct
    assert not grade(item, AttemptRequest(response={"missing_physics": "1", "non_operational": "0"})).correct


def test_thermodynamics_choice_items_and_completeness():
    assert set(expected_numeric_map()) == {
        qid for qid, item in BANK.items() if item["type"] == "numeric"
    }
    assert set(expected_variant_map()) == {
        (qid, v["id"])
        for qid, item in BANK.items()
        if item["type"] == "numeric"
        for v in item.get("randomization", {}).get("variants", [])
    }
    assert set(expected_di_map()) == {
        qid for qid, item in BANK.items() if item["type"] == "data_interpretation"
    }
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid


def test_thermodynamics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/cycle-exergy-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert all(r["record_relation"] == "correlated-within-scenario-not-independent-replicate" for r in traces)

    for row in traces:
        if row["evidence_status"] == "complete":
            mdot = float(row["m_dot_kg_s"])
            w_calc = mdot * (float(row["h_in_kj_kg"]) - float(row["h_out_kj_kg"])) + float(row["q_in_kw"])
            assert w_calc == pytest.approx(float(row["w_shaft_kw"]), abs=1e-9)
            sgen = mdot * (float(row["s_out_kj_kg_k"]) - float(row["s_in_kj_kg_k"])) - (
                float(row["q_in_kw"]) / float(row["t_bound_k"])
            )
            assert sgen > 0

    tc04 = next(r for r in traces if r["record_id"] == "TC04")
    assert tc04["evidence_status"] == "entropy-balance-mismatch"
    assert float(tc04["s_out_kj_kg_k"]) < float(tc04["s_in_kj_kg_k"]) and float(tc04["q_in_kw"]) == 0.0

    tc05 = next(r for r in traces if r["record_id"] == "TC05")
    assert tc05["h_out_kj_kg"] == "" and tc05["s_out_kj_kg_k"] == ""
    assert tc05["evidence_status"] == "outlet-state-unrecorded"

    for row in load_csv("assignments/cycle-design-rehearsal.csv"):
        m = eval_brayton(row)
        passes = (
            m["wnet"] >= 220.0
            and m["bwr"] <= 0.550
            and m["eta_th"] >= 0.400
            and m["t4a"] <= 900.0
            and m["x_dest_tm"] <= 50.0
        )
        assert passes is (row["candidate_id"] == "R_CYCLE_1")

    project_passing = []
    for row in load_csv("assessment-specs/cycle-design-candidates.csv"):
        m = eval_brayton(row)
        passes = (
            m["wnet"] >= 240.0
            and m["bwr"] <= 0.550
            and m["eta_th"] >= 0.440
            and m["t4a"] <= 900.0
            and m["x_dest_tm"] <= 45.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_CYCLE_A", "P_CYCLE_D"]

    guide = (COURSE / "assignments/thermodynamic-cycle-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_CYCLE_A", "P_CYCLE_B", "P_CYCLE_C", "P_CYCLE_D"):
        assert cid in guide
    assert "0.4123" in guide


def test_thermodynamics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        ("thermodynamics-5:symbolic-carnot-efficiency", "1 - Tc / Th", "Tc / Th"),
        ("thermodynamics-4:symbolic-nozzle-enthalpy-drop", "0.5 * v2^2 - 0.5 * v1^2", "v2^2 - v1^2"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        "thermodynamics-3:graph-isothermal-pv-curve",
        "thermodynamics-5:graph-carnot-efficiency-ratio",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid
