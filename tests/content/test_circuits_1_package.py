"""Electrical Circuits I 0.2.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/circuits-1"
CID = "circuits-1"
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


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_power_candidate(row: dict[str, str]) -> dict[str, float]:
    vth = float(row["v_th_v"])
    rth = float(row["r_th_ohm"])
    rl = float(row["r_load_ohm"])
    req = float(row["r_eq_ohm"])
    c_uf = float(row["c_uf"])
    l_mh = float(row["l_mh"])
    omega = float(row["omega_ac_rad_s"])
    vl = vth * rl / (rth + rl)
    ploss = ((vth / (rth + rl)) ** 2) * rth
    t_settle = req * (c_uf * 1.0e-6) * math.log(100.0) * 1.0e3
    zeta = (req / 2.0) * math.sqrt((c_uf * 1.0e-6) / (l_mh * 1.0e-3))
    reactance = omega * (l_mh * 1.0e-3) - 1.0 / (omega * (c_uf * 1.0e-6))
    pf = req / math.hypot(req, reactance)
    return {"vl": vl, "ploss": ploss, "t_settle": t_settle, "zeta": zeta, "pf": pf}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-lab-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/power-interface-rehearsal.csv")}

    # L1
    i_l1 = 30.0 / (5.0 + 7.0 + 3.0)
    p_l1_psc = -15.0 * 2.40
    f_max1 = (3.00e8 / math.sqrt(3.61)) / (10.0 * 0.0600) / 1.0e6

    # L2
    r_eff2 = (60.0 * 60.0) / (60.0 + 60.0)
    vl2 = 18.0 * r_eff2 / (30.0 + r_eff2)
    ra2 = (20.0 * 50.0) / (20.0 + 30.0 + 50.0)
    r_out2 = (12.0 * 18.0) / (12.0 + 18.0)
    rl_min2 = r_out2 * (1.0 - 0.025) / 0.025

    # L3
    # (e1/2 + (e1-e2)/4)=3 => 3e1-e2=12; (e2-e1)/4 + e2/2 = 1.25e1 => 3e2=6e1 => e2=2e1 => e1=12
    g11_3 = 1.0 / 2.0 + 1.0 / 4.0
    g12_3 = -1.0 / 4.0
    g21_3 = -1.0 / 4.0 - 1.25
    g22_3 = 1.0 / 4.0 + 1.0 / 2.0
    det3 = g11_3 * g22_3 - g12_3 * g21_3
    e1_3 = (3.0 * g22_3) / det3
    e2_sup3 = (10.0 + 6.0) / 2.0
    gc11_3, gc12_3, gc22_3 = 1.0 / 4.0 + 1.0 / 2.0, -1.0 / 2.0, 1.0 / 2.0 + 1.0 / 5.0
    gm_crit3 = (gc11_3 * gc22_3 - gc12_3**2) / (-gc12_3)

    # L4
    i1_m4 = (48.0 - 12.0 - 8.0 * 3.0) / (4.0 + 8.0)
    i2_m4 = i1_m4 + 3.0
    v_tr4 = (24.0 / 6.0) * ((6.0 * 3.0) / (6.0 + 3.0))
    i2_ccvs4 = (10.0 * 0.0 - (-8.0) * 24.0) / (10.0 * 14.0 - (-6.0) * (-8.0))

    # L5
    g_port5 = 1.0 / 6.0 + 1.0 / 12.0 - 0.050
    vth5 = (18.0 / 6.0) / g_port5
    v_is5 = 2.0 * ((4.0 * 12.0) / (4.0 + 12.0))
    p_tot5 = 10.0 * (1.80 - 0.600) ** 2

    # L6
    pmax6 = (24.0**2) / (4.0 * 12.0)
    vab6 = 20.0 * (300.0 / 400.0 - 200.0 / 400.0)
    vab_qb6_mv = abs(10.0 * (0.5 - 132.0 / 252.0)) * 1000.0

    # L7
    vout7 = (-38.0 / 2.0 / (1.0 + (1.0 + 38.0 / 2.0) / 2000.0)) * 0.800
    vout7_sum = -20.0 * (1.50 / 10.0 + (-2.00) / 5.00)
    rout_cl7 = 150.0 / (1.0 + 5000.0 * (2.0 / (2.0 + 18.0)))

    # L8
    vc8 = 24.0 * 8.0 / (4.0 + 8.0)
    il8 = vc8 / 8.0
    wtot8 = 0.5 * 100.0e-6 * vc8**2 + 0.5 * 30.0e-3 * il8**2
    ic_jump8 = -(vc8 / 4.0 + il8)
    dw_share8 = 0.5 * ((40.0e-6 * 60.0e-6) / (40.0e-6 + 60.0e-6)) * 30.0**2

    # L9
    tau9 = 50.0 * 40.0e-6
    vc9 = 20.0 + (5.0 - 20.0) * math.exp(-2.0e-3 / tau9)
    tau_rl9 = 60.0e-3 / 15.0
    il9 = (30.0 / 15.0) * (1.0 - math.exp(-4.0e-3 / tau_rl9))
    eta_step9 = (22.0 + 14.0) / (2.0 * 22.0)

    # L10
    w0_10 = 1.0 / math.sqrt(0.020 * 50.0e-6)
    alpha10 = 16.0 / (2.0 * 0.020)
    wd10 = math.sqrt(w0_10**2 - alpha10**2)
    vc_peak10 = 25.0 * (1.0 + math.exp(-alpha10 * math.pi / wd10))
    w0_od10 = 1.0 / math.sqrt(0.010 * 100.0e-6)
    alpha_od10 = 50.0 / (2.0 * 0.010)
    tau_slow_ms10 = 1000.0 / (alpha_od10 - math.sqrt(alpha_od10**2 - w0_od10**2))

    # L11
    y_p11 = 1.0 / (1j * 1000.0 * 0.040) + 1.0 / (40.0 + 1.0 / (1j * 1000.0 * 25.0e-6))
    z_p11 = 1.0 / y_p11
    va_mag11 = abs(30.0 * z_p11 / (20.0 + z_p11))
    x11_2 = 2000.0 * 0.030 - 1.0 / (2000.0 * 50.0e-6)
    zmag11_2 = math.hypot(18.0, x11_2)
    w0_res11 = 1.0 / math.sqrt(0.025 * 40.0e-6)
    vc_res11 = (12.0 / 8.0) / (w0_res11 * 40.0e-6)

    # L12
    c_uf12 = (3600.0 * (math.tan(math.acos(0.600)) - math.tan(math.acos(0.960))) / (500.0 * 120.0**2)) * 1.0e6
    pmax12 = (24.0**2) / (4.0 * 16.0)
    dp_line12 = 0.800 * ((3600.0 / (120.0 * 0.600)) ** 2 - (3600.0 / (120.0 * 0.960)) ** 2)

    # L13 (Lab)
    ck02, ck03 = traces["CK02"], traces["CK03"]
    ck02_vl = float(ck02["v_oc_v"]) * float(ck02["r_load_ohm"]) / (float(ck02["r_th_ohm"]) + float(ck02["r_load_ohm"]))
    ck03_x = float(ck03["omega_rad_s"]) * float(ck03["l_mh"]) * 1.0e-3 - 1.0 / (float(ck03["omega_rad_s"]) * float(ck03["c_uf"]) * 1.0e-6)
    ck03_p = (float(ck03["v_rms_v"]) ** 2 * float(ck03["r_series_ohm"])) / (float(ck03["r_series_ohm"]) ** 2 + ck03_x**2)

    # L14
    ts14 = 60.0 * 30.0e-6 * math.log(100.0) * 1.0e3
    zeta14 = (60.0 / 2.0) * math.sqrt(30.0e-6 / 0.015)

    # L15 (Project Guide)
    r1 = eval_power_candidate(reh["R_CKT_1"])

    # L16 (Lesson 15)
    pl15 = (30.0 * 100.0 / 120.0) ** 2 / 100.0
    wdiss15 = 0.5 * 80.0e-6 * 20.0**2

    # L17 (Lesson 16)
    zm1_2000 = math.hypot(20.0, 2000.0 * 0.030 - 1.0 / (2000.0 * 50.0e-6))
    zm2_2000 = math.hypot(20.0, 2000.0 * 0.050 - 1.0 / (2000.0 * 25.0e-6))

    return {
        f"{CID}-1:loop-kvl-current": (i_l1, "A"),
        f"{CID}-1:psc-power-sign": (p_l1_psc, "W"),
        f"{CID}-1:lumped-max-frequency": (f_max1, ""),
        f"{CID}-2:loaded-divider-v": (vl2, "V"),
        f"{CID}-2:delta-to-wye-ra": (ra2, "Ω"),
        f"{CID}-2:divider-loading-droop-rmin": (rl_min2, ""),
        f"{CID}-3:nodal-vccs-v1": (e1_3, "V"),
        f"{CID}-3:supernode-potential": (e2_sup3, "V"),
        f"{CID}-3:nodal-critical-gm": (gm_crit3, ""),
        f"{CID}-4:supermesh-current": (i2_m4, "A"),
        f"{CID}-4:source-transform-voc": (v_tr4, "V"),
        f"{CID}-4:active-mesh-ccvs-current": (i2_ccvs4, "A"),
        f"{CID}-5:thevenin-vth-vccs": (vth5, "V"),
        f"{CID}-5:superposition-partial-v": (v_is5, "V"),
        f"{CID}-5:superposition-power-crossterm": (p_tot5, "W"),
        f"{CID}-6:max-power-dc": (pmax6, "W"),
        f"{CID}-6:bridge-voc-v": (vab6, "V"),
        f"{CID}-6:quarter-bridge-nonlinearity": (vab_qb6_mv, "mV"),
        f"{CID}-7:finite-gain-inverting": (vout7, "V"),
        f"{CID}-7:ideal-summing-vout": (vout7_sum, "V"),
        f"{CID}-7:feedback-output-resistance": (rout_cl7, "Ω"),
        f"{CID}-8:dc-steady-energy": (wtot8, "J"),
        f"{CID}-8:continuity-ic-jump": (ic_jump8, "A"),
        f"{CID}-8:charge-sharing-energy-loss": (dw_share8, "J"),
        f"{CID}-9:rc-step-voltage": (vc9, "V"),
        f"{CID}-9:rl-step-current": (il9, "A"),
        f"{CID}-9:rc-partial-step-efficiency": (eta_step9, ""),
        f"{CID}-10:rlc-damped-omega": (wd10, "rad/s"),
        f"{CID}-10:rlc-step-peak": (vc_peak10, "V"),
        f"{CID}-10:overdamped-slow-pole-tau": (tau_slow_ms10, "ms"),
        f"{CID}-11:ac-node-phasor-mag": (va_mag11, "V"),
        f"{CID}-11:series-impedance-mag": (zmag11_2, "Ω"),
        f"{CID}-11:series-resonance-capacitor-q-voltage": (vc_res11, "V"),
        f"{CID}-12:pf-correction-cap": (c_uf12, ""),
        f"{CID}-12:ac-conjugate-pmax": (pmax12, "W"),
        f"{CID}-12:pf-feeder-loss-reduction": (dp_line12, "W"),
        f"{CID}-13:ck02-vload": (ck02_vl, "V"),
        f"{CID}-13:ck03-ac-power": (ck03_p, "W"),
        f"{CID}-14:coupled-tsettle-ms": (ts14, ""),
        f"{CID}-14:coupled-zeta": (zeta14, ""),
        f"{CID}-project-guide:rehearsal-r1-vl": (r1["vl"], "V"),
        f"{CID}-project-guide:rehearsal-r1-tsettle": (r1["t_settle"], ""),
        f"{CID}-15:synth-dc-load-power": (pl15, "W"),
        f"{CID}-15:synth-rc-heat-j": (wdiss15, "J"),
        f"{CID}-16:discrim-m1-z2000": (zm1_2000, "Ω"),
        f"{CID}-16:discrim-delta-z": (abs(zm2_2000 - zm1_2000), "Ω"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-lab-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/power-interface-rehearsal.csv")}

    r_eff2v = (40.0 * 120.0) / (40.0 + 120.0)
    g11_3, g12_3, g21_3, g22_3 = 0.75, -0.25, -1.50, 0.75
    e1_3v = (4.5 * g22_3) / (g11_3 * g22_3 - g12_3 * g21_3)
    vc8_v = 36.0 * 8.0 / 12.0
    il8_v = vc8_v / 8.0
    wtot8_v = 0.5 * 100.0e-6 * vc8_v**2 + 0.5 * 30.0e-3 * il8_v**2
    wd10_v = math.sqrt((1.0 / math.sqrt(0.020 * 50.0e-6)) ** 2 - (12.0 / (2.0 * 0.020)) ** 2)
    z_p11 = 1.0 / (1.0 / (1j * 40.0) + 1.0 / (40.0 - 1j * 40.0))
    va11_v = abs(45.0 * z_p11 / (20.0 + z_p11))
    c_uf12_v = (4800.0 * (math.tan(math.acos(0.600)) - math.tan(math.acos(0.960))) / (500.0 * 120.0**2)) * 1.0e6
    ck06 = traces["CK06"]
    ck06_vl = float(ck06["v_oc_v"]) * float(ck06["r_load_ohm"]) / (float(ck06["r_th_ohm"]) + float(ck06["r_load_ohm"]))
    r2 = eval_power_candidate(reh["R_CKT_2"])

    return {
        (f"{CID}-1:loop-kvl-current", "loop-kvl-02"): (36.0 / (4.0 + 5.0 + 3.0), "A"),
        (f"{CID}-2:loaded-divider-v", "loaded-divider-02"): (24.0 * r_eff2v / (30.0 + r_eff2v), "V"),
        (f"{CID}-3:nodal-vccs-v1", "nodal-vccs-02"): (e1_3v, "V"),
        (f"{CID}-4:supermesh-current", "supermesh-02"): ((60.0 - 12.0 - 8.0 * 3.0) / 12.0, "A"),
        (f"{CID}-5:thevenin-vth-vccs", "thevenin-vth-02"): ((24.0 / 6.0) / (1.0 / 6.0 + 1.0 / 12.0 - 0.050), "V"),
        (f"{CID}-6:max-power-dc", "max-power-02"): ((30.0**2) / (4.0 * 15.0), "W"),
        (f"{CID}-7:finite-gain-inverting", "finite-gain-02"): ((-19.0 / (1.0 + 20.0 / 1000.0)) * 0.800, "V"),
        (f"{CID}-8:dc-steady-energy", "dc-energy-02"): (wtot8_v, "J"),
        (f"{CID}-9:rc-step-voltage", "rc-step-02"): (25.0 + (5.0 - 25.0) * math.exp(-1.0), "V"),
        (f"{CID}-10:rlc-damped-omega", "rlc-wd-02"): (wd10_v, "rad/s"),
        (f"{CID}-11:ac-node-phasor-mag", "ac-phasor-02"): (va11_v, "V"),
        (f"{CID}-12:pf-correction-cap", "pf-cap-02"): (c_uf12_v, ""),
        (f"{CID}-13:ck02-vload", "ck06-vload"): (ck06_vl, "V"),
        (f"{CID}-14:coupled-tsettle-ms", "tsettle-02"): (80.0 * 30.0e-6 * math.log(100.0) * 1.0e3, ""),
        (f"{CID}-project-guide:rehearsal-r1-vl", "r2-vl"): (r2["vl"], "V"),
        (f"{CID}-15:synth-dc-load-power", "synth-dc-02"): ((24.0 * 100.0 / 120.0) ** 2 / 100.0, "W"),
        (f"{CID}-16:discrim-m1-z2000", "discrim-02"): (math.hypot(20.0, 2500.0 * 0.030 - 1.0 / (2500.0 * 50.0e-6)), "Ω"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-lab-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/power-interface-rehearsal.csv")}

    i_l1 = 42.0 / (6.0 + 8.0)
    s2 = 30.0 + 60.0 + 10.0
    rt2, ra2, rb2 = (30.0 * 60.0) / s2, (30.0 * 10.0) / s2, (60.0 * 10.0) / s2
    rtb2 = rt2 + ((ra2 + 40.0) * (rb2 + 20.0)) / (ra2 + 40.0 + rb2 + 20.0)
    i1_4, i2_4 = (24.0 * 9.0) / 72.0, (24.0 * 3.0) / 72.0
    vth5 = (18.0 / 6.0) / (1.0 / 6.0 + 1.0 / 12.0 - 0.050)
    rth5 = 1.0 / (1.0 / 6.0 + 1.0 / 12.0 - 0.050)
    rth_br6 = (100.0 * 300.0) / 400.0 + (200.0 * 200.0) / 400.0
    vab6 = 20.0 * (300.0 / 400.0 - 200.0 / 400.0)
    acl_non7 = 10.0 / (1.0 + 10.0 / 1000.0)
    z_p11 = 40.0 + 40.0j
    va11 = 30.0 * z_p11 / (20.0 + z_p11)
    is11 = 30.0 / (20.0 + z_p11)

    ck04, ck05 = traces["CK04"], traces["CK05"]
    ck04_tau = float(ck04["r_series_ohm"]) * float(ck04["c_uf"]) * 1.0e-3
    ck05_x = float(ck05["omega_rad_s"]) * float(ck05["l_mh"]) * 1.0e-3 - 1.0 / (float(ck05["omega_rad_s"]) * float(ck05["c_uf"]) * 1.0e-6)
    ck05_th = math.atan2(ck05_x, float(ck05["r_series_ohm"]))
    ck05_p = (float(ck05["v_rms_v"]) ** 2 * float(ck05["r_series_ohm"])) / (float(ck05["r_series_ohm"]) ** 2 + ck05_x**2)

    x14 = 2000.0 * 0.015 - 1.0 / (2000.0 * 30.0e-6)
    r1, r2 = eval_power_candidate(reh["R_CKT_1"]), eval_power_candidate(reh["R_CKT_2"])
    x15 = 1000.0 * 0.025 - 1.0 / (1000.0 * 50.0e-6)
    zmag15 = math.hypot(12.0, x15)

    return {
        f"{CID}-1:tellegen-audit-table": {
            "p_source": -42.0 * i_l1,
            "p_r1": 6.0 * i_l1**2,
            "tellegen": "0",
        },
        f"{CID}-2:bridge-delta-wye-table": {
            "rt_ohm": rt2,
            "rtb_ohm": rtb2,
            "power_eq": "0",
        },
        f"{CID}-3:nodal-matrix-table": {
            "g11_ms": 0.75,
            "i_vccs_ma": 1.25 * 12.0,
            "sym": "0",
        },
        f"{CID}-4:mesh-duality-table": {
            "r11_ohm": 9.0,
            "i_shared_a": i1_4 - i2_4,
            "dual": "0",
        },
        f"{CID}-5:thevenin-norton-table": {
            "rth_ohm": rth5,
            "in_a": vth5 / rth5,
            "dep_rule": "0",
        },
        f"{CID}-6:bridge-port-table": {
            "rth_ab_ohm": rth_br6,
            "pmax_mw": ((vab6**2) / (4.0 * rth_br6)) * 1000.0,
            "eff_match": "0",
        },
        f"{CID}-7:opamp-feedback-table": {
            "acl_gain": acl_non7,
            "gain_err_pct": abs(acl_non7 - 10.0) / 10.0 * 100.0,
            "vs_rule": "0",
        },
        f"{CID}-8:storage-equiv-table": {
            "ceq_uf": (20.0 * 60.0) / 80.0,
            "leq_mh": (12.0 * 24.0) / 36.0,
            "jump_var": "0",
        },
        f"{CID}-9:zir-zsr-table": {
            "v_zir_v": 5.0 * math.exp(-1.0),
            "v_zsr_v": 20.0 * (1.0 - math.exp(-1.0)),
            "t_1pct_ms": 2.0 * math.log(100.0),
            "linearity_split": "0",
        },
        f"{CID}-10:parallel-rlc-table": {
            "alpha_par": 1.0 / (2.0 * 25.0 * 100.0e-6),
            "zeta_par": (1.0 / (2.0 * 25.0)) * math.sqrt(0.010 / 100.0e-6),
            "r_crit_ohm": 0.5 * math.sqrt(0.010 / 100.0e-6),
            "r_dir": "0",
        },
        f"{CID}-11:phasor-admittance-table": {
            "is_mag_a": abs(is11),
            "va_phase_rad": math.atan2(va11.imag, va11.real),
            "multi_freq": "0",
        },
        f"{CID}-12:complex-power-table": {
            "q1_var": 3600.0 * math.tan(math.acos(0.600)),
            "s1_va": 3600.0 / 0.600,
            "irms_after_a": (3600.0 / 0.960) / 120.0,
            "p_change": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ck04_tau_pred": ck04_tau,
            "ck05_theta_rad": ck05_th,
            "ck05_p_pred": ck05_p,
            "ck04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "vl_v": 20.0 * 80.0 / 100.0,
            "ploss_w": ((20.0 / 100.0) ** 2) * 20.0,
            "pf_val": 60.0 / math.hypot(60.0, x14),
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ploss": r1["ploss"],
            "r1_pf": r1["pf"],
            "r2_zeta": r2["zeta"],
            "r2_pf": r2["pf"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "p_ac_w": ((130.0 / zmag15) ** 2) * 12.0,
            "q_ac_var": ((130.0 / zmag15) ** 2) * x15,
            "pf_ac": 12.0 / zmag15,
            "limit_dc": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "vth_id_v": 20.0,
            "rth_id_ohm": 50.0,
            "zm1_1000_ohm": math.hypot(20.0, 1000.0 * 0.030 - 1.0 / (1000.0 * 50.0e-6)),
            "probe_design": "0",
        },
    }


def test_circuits_1_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["physics-em"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["calculus-1"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variant_keys
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "circuits-1-ref-mit-6002-home",
        "circuits-1-ref-mit-6002-syllabus",
        "circuits-1-ref-mit-6002-calendar",
        "circuits-1-ref-mit-6002-notes",
        "circuits-1-ref-mit-6007-syllabus",
        "circuits-1-ref-openstax-kirchhoff",
        "circuits-1-ref-openstax-rc",
        "circuits-1-ref-openstax-ac-rlc",
        "circuits-1-ref-openstax-ac-power",
        "circuits-1-ref-libretexts-dc",
        "circuits-1-ref-libretexts-ac",
        "circuits-1-ref-libretexts-opamp",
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
    for term in ("unreviewed", "formative-only", "ul/iec", "mains", "clinical"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient stimulation protocol|mains wiring recipe|ul certification granted)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_bytes()
            assert b"\r" not in raw, path
            text = raw.decode("utf-8")
            assert not control_chars.search(text), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_circuits_1_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_circuits_1_variant_items_recompute_and_grade(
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
def test_circuits_1_data_interpretation_items_recompute_and_grade(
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


def test_circuits_1_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_circuits_1_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/circuits-lab-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"r-sweep", "c-sweep"}

    for row in traces:
        vl_pred = float(row["v_oc_v"]) * float(row["r_load_ohm"]) / (float(row["r_th_ohm"]) + float(row["r_load_ohm"]))
        assert vl_pred == pytest.approx(float(row["measured_v_load_v"]), abs=1e-3)
        tau_pred = float(row["r_series_ohm"]) * float(row["c_uf"]) * 1.0e-3
        if row["evidence_status"] == "rc-tau-mismatch":
            assert abs(float(row["measured_rc_tau_ms"]) - tau_pred) > 0.30
        else:
            assert float(row["measured_rc_tau_ms"]) == pytest.approx(tau_pred, abs=1e-3)
        x = float(row["omega_rad_s"]) * float(row["l_mh"]) * 1.0e-3 - 1.0 / (float(row["omega_rad_s"]) * float(row["c_uf"]) * 1.0e-6)
        theta_pred = math.atan2(x, float(row["r_series_ohm"]))
        assert float(row["pf_angle_rad"]) == pytest.approx(theta_pred, abs=1e-4)
        if row["evidence_status"] != "power-channel-unrecorded":
            p_pred = (float(row["v_rms_v"]) ** 2 * float(row["r_series_ohm"])) / (float(row["r_series_ohm"]) ** 2 + x**2)
            assert float(row["measured_real_power_w"]) == pytest.approx(p_pred, abs=1e-3)

    ck05 = next(r for r in traces if r["record_id"] == "CK05")
    assert ck05["measured_real_power_w"] == ""
    assert ck05["evidence_status"] == "power-channel-unrecorded"

    for row in load_csv("assignments/power-interface-rehearsal.csv"):
        m = eval_power_candidate(row)
        passes = (
            m["vl"] >= 10.0
            and m["ploss"] <= 1.20
            and m["t_settle"] <= 15.0
            and m["zeta"] >= 0.700
            and m["pf"] >= 0.850
        )
        assert passes is (row["candidate_id"] == "R_CKT_1")

    project_passing = []
    for row in load_csv("assessment-specs/power-interface-candidates.csv"):
        m = eval_power_candidate(row)
        passes = (
            m["vl"] >= 10.0
            and m["ploss"] <= 1.20
            and m["t_settle"] <= 15.0
            and m["zeta"] >= 0.700
            and m["pf"] >= 0.850
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_E1", "P_E4"]

    guide = (COURSE / "assignments/power-interface-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_E1", "P_E2", "P_E3", "P_E4"):
        assert cid in guide
    assert "0.4138" in guide


def test_circuits_1_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:thevenin-rc-phasor-trace-audit-structured",
            f"{CID}-16:blackbox-identifiability-audit-structured",
        ),
    )
