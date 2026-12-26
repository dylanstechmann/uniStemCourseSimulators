"""Fluid Mechanics 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/fluid-mechanics"
CID = "fluid-mechanics"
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

G_ACCEL = 9.81
RHO_WATER = 998.0
P_ATM_PA = 101325.0
P_VAPOR_PA = 2338.0
A_WAVE_M_S = 1200.0
GAMMA_AIR = 1.40


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def haaland_friction(eps_over_d: float, re_d: float) -> float:
    return 1.0 / ((-1.8 * math.log10((eps_over_d / 3.7) ** 1.11 + 6.9 / re_d)) ** 2)


def normal_shock_m2(m1: float, gamma: float = GAMMA_AIR) -> float:
    return math.sqrt((m1**2 + 2.0 / (gamma - 1.0)) / ((2.0 * gamma / (gamma - 1.0)) * m1**2 - 1.0))


def normal_shock_p0_ratio(m1: float, gamma: float = GAMMA_AIR) -> float:
    t1 = ((gamma + 1.0) * m1**2) / ((gamma - 1.0) * m1**2 + 2.0)
    t2 = (gamma + 1.0) / (2.0 * gamma * m1**2 - (gamma - 1.0))
    return (t1 ** (gamma / (gamma - 1.0))) * (t2 ** (1.0 / (gamma - 1.0)))


def eval_pump_loop(row: dict[str, str]) -> dict[str, float]:
    d = float(row["pipe_diameter_m"])
    length = float(row["pipe_length_m"])
    f = float(row["darcy_f"])
    k_sum = float(row["minor_k_sum"])
    dz = float(row["static_lift_m"])
    h_pump = float(row["pump_head_m"])
    q = float(row["flow_rate_m3_s"])
    eta = float(row["pump_eff"])
    h_ls = float(row["suction_loss_m"])
    z_s = float(row["suction_lift_m"])
    v = q / (math.pi * d**2 / 4.0)
    h_sys = dz + (f * (length / d) + k_sum) * (v**2 / (2.0 * G_ACCEL))
    npsh_a = (P_ATM_PA - P_VAPOR_PA) / (RHO_WATER * G_ACCEL) - z_s - h_ls
    p_shaft_kw = (RHO_WATER * G_ACCEL * q * h_pump) / (eta * 1000.0)
    dp_surge_mpa = (RHO_WATER * A_WAVE_M_S * v) / 1.0e6
    return {
        "v": v,
        "h_sys": h_sys,
        "npsh_a": npsh_a,
        "p_shaft_kw": p_shaft_kw,
        "dp_surge_mpa": dp_surge_mpa,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/fluid-flow-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pump-loop-rehearsal.csv")}

    # L1
    tau1 = 0.0480 * 2.40 / 0.00150
    cap1 = (4.0 * 0.0728 / (RHO_WATER * G_ACCEL * 0.00160)) * 1000.0
    torque1 = (4.0 * math.pi * 0.250 * 30.0 * 0.150 * (0.0400**2) * (0.0440**2)) / (
        0.0440**2 - 0.0400**2
    )

    # L2
    fr2 = 1000.0 * G_ACCEL * (1.20 + 0.5 * 2.50 * 0.800) * (1.80 * 2.50) / 1000.0
    gm2 = 1.50 / 2.0 + (4.00**2) / (12.0 * 1.50) - 1.20
    yc2_cp = 1.60 / 0.800 + 3.60 / 2.0
    ycp2 = yc2_cp + (3.60**2) / (12.0 * yc2_cp)

    # L3
    ax3 = 4.00 * (1.0 + 0.250 / 0.500) * (4.00 / 0.500)
    vort3 = 2.0 * 12.0
    gamma3 = 2.0 * math.pi * 16.0 * (0.250**2)

    # L4
    a1_4 = math.pi * 0.160**2 / 4.0
    rx4 = 180000.0 * a1_4 + RHO_WATER * 0.0500 * (0.0500 / a1_4)
    fx4 = RHO_WATER * (math.pi * 0.040**2 / 4.0) * ((22.0 - 8.00) ** 2) * (1.0 - math.cos(math.radians(120.0)))
    mflux4 = (4.0 / 3.0) * 900.0 * (math.pi * 0.0800**2 / 4.0) * (1.50**2)

    # L5
    u2_5 = 150.0 * 0.180
    hi5 = (u2_5 * (u2_5 - 3.20 / math.tan(math.radians(30.0)))) / G_ACCEL
    q5 = 0.980 * (math.pi * 0.075**2 / 4.0) * math.sqrt(2.0 * 32000.0 / (RHO_WATER * (1.0 - 0.5**4)))
    vr2_5t = 0.0450 / (2.0 * math.pi * 0.160 * 0.0250)
    vth2_5t = 120.0 * 0.160 - vr2_5t / math.tan(math.radians(30.0))
    torque5 = RHO_WATER * 0.0450 * 0.160 * vth2_5t

    # L6
    q6 = 0.250 * ((1.20 * 0.004) / 2.0 - (0.004**3 / (12.0 * 0.0300)) * (-600.0))
    dp6 = (128.0 * 0.00400 * 2.40 * 1.50e-5) / (math.pi * 0.00800**4)
    tau6_stokes = (0.0480 * 1.20) / math.sqrt(math.pi * (0.0480 / 960.0) * 2.00)

    # L7
    vm7 = 25.0 * 8.00 / 4.00
    fp7 = 18.0 * (1025.0 / 1000.0) * (25.0**3) / 1000.0
    re_dist7 = (25.0**1.5) * (1.00e-6 / 1.05e-6)

    # L8
    f8 = haaland_friction(0.00015 / 0.100, 2.80 * 0.100 / 1.00e-6)
    hl8 = (f8 * (150.0 / 0.100) + 4.50) * (2.80**2 / (2.0 * G_ACCEL))
    re_dh8 = 8.50 * (2.0 * 0.400 * 0.200 / (0.400 + 0.200)) / 1.50e-5
    hl8_bc = ((1.0 - (0.0800 / 0.160) ** 2) ** 2) * (4.00**2 / (2.0 * G_ACCEL))

    # L9
    delta9 = 5.0 * 0.800 / math.sqrt(4.00 * 0.800 / 1.50e-5) * 1000.0
    rel9 = 20.0 * 3.00 / 1.50e-5
    fd9 = 0.5 * 1.20 * (20.0**2) * (3.00 * 1.50) * (0.074 / (rel9**0.2))
    tau9_bl = 0.5 * RHO_WATER * (1.50**2) * (0.664 / math.sqrt(1.50 * 0.200 / 1.00e-6))

    # L10
    vt10 = (2650.0 - RHO_WATER) * G_ACCEL * (80.0e-6**2) / (18.0 * 1.00e-3)
    d10 = 0.5 * 1.225 * (55.0**2) * 18.0 * (0.018 + (0.90**2) / (math.pi * 0.85 * (12.0**2 / 18.0)))
    wi10 = (45.0 * 0.800) / (math.pi * (12.0**2 / 18.0))

    # L11
    a11 = (3.00 + 1.50 * 1.40) * 1.40
    pw11 = 3.00 + 2.0 * 1.40 * math.sqrt(1.0 + 1.50**2)
    q11 = (1.0 / 0.014) * a11 * ((a11 / pw11) ** (2.0 / 3.0)) * math.sqrt(0.00090)
    fr11 = 7.50 / math.sqrt(G_ACCEL * 0.450)
    y2_11 = 0.5 * 0.450 * (math.sqrt(1.0 + 8.0 * fr11**2) - 1.0)
    hl11 = ((y2_11 - 0.450) ** 3) / (4.0 * 0.450 * y2_11)
    dz11_choke = (2.00 + (4.20**2) / (2.0 * G_ACCEL * 2.00**2)) - 1.5 * (((4.20**2) / G_ACCEL) ** (1.0 / 3.0))

    # L12
    p0_12 = (65.0 * ((1.0 + 0.2 * 1.80**2) ** 3.5)) / 1000.0
    m2_12 = normal_shock_m2(2.20)
    mdot12_choke = (
        (450000.0 * 2.50e-3 / math.sqrt(320.0))
        * math.sqrt(GAMMA_AIR / 287.0)
        * ((2.0 / (GAMMA_AIR + 1.0)) ** ((GAMMA_AIR + 1.0) / (2.0 * (GAMMA_AIR - 1.0))))
    )

    # L13
    fm02, fm06 = traces["FM02"], traces["FM06"]
    fm02_hl = (
        float(fm02["darcy_f"]) * (float(fm02["pipe_length_m"]) / float(fm02["pipe_diameter_m"]))
        + float(fm02["minor_k_sum"])
    ) * (float(fm02["velocity_m_s"]) ** 2 / (2.0 * G_ACCEL))
    fm06_fr1 = float(fm06["upstream_velocity_m_s"]) / math.sqrt(G_ACCEL * float(fm06["upstream_depth_m"]))
    fm06_y2 = 0.5 * float(fm06["upstream_depth_m"]) * (math.sqrt(1.0 + 8.0 * fm06_fr1**2) - 1.0)

    # L14
    q14 = math.sqrt((36.0 - 12.0) / (10000.0 + 30000.0))
    hp14 = 36.0 - 10000.0 * q14**2
    pshaft14 = (RHO_WATER * G_ACCEL * q14 * hp14) / (0.76 * 1000.0)

    # L15 (project guide)
    r1m = eval_pump_loop(reh["R_LOOP_1"])

    # L16
    v15 = math.sqrt((2.0 * G_ACCEL * 18.0) / (1.0 + 0.022 * (60.0 / 0.100) + 3.00))
    fjet15 = RHO_WATER * (v15 * math.pi * 0.100**2 / 4.0) * v15

    # L17
    vh16 = 2.83**2 / (2.0 * G_ACCEL)
    hla16 = (0.020 * 200.0 + 4.00) * vh16
    hlb16 = (0.024 * 200.0 + 2.00) * vh16

    return {
        f"{CID}-1:couette-shear-stress": (tau1, "Pa"),
        f"{CID}-1:capillary-rise-mm": (cap1, "mm"),
        f"{CID}-1:rotational-viscometer-torque": (torque1, "N·m"),
        f"{CID}-2:planar-gate-force": (fr2, "kN"),
        f"{CID}-2:metacentric-height-gm": (gm2, "m"),
        f"{CID}-2:inclined-gate-center-of-pressure": (ycp2, "m"),
        f"{CID}-3:convective-acceleration": (ax3, "m/s^2"),
        f"{CID}-3:vortex-vorticity": (vort3, "1/s"),
        f"{CID}-3:rankine-vortex-circulation": (gamma3, "m^2/s"),
        f"{CID}-4:pipe-bend-anchor-force": (rx4, "N"),
        f"{CID}-4:moving-vane-jet-force": (fx4, "N"),
        f"{CID}-4:poiseuille-momentum-flux-beta": (mflux4, "N"),
        f"{CID}-5:euler-pump-head": (hi5, "m"),
        f"{CID}-5:venturi-flow-rate": (q5, "m^3/s"),
        f"{CID}-5:euler-impeller-shaft-torque": (torque5, "N·m"),
        f"{CID}-6:couette-poiseuille-flux": (q6, "m^3/s"),
        f"{CID}-6:hagen-poiseuille-dp": (dp6, "Pa"),
        f"{CID}-6:stokes-startup-wall-shear": (tau6_stokes, "Pa"),
        f"{CID}-7:reynolds-wind-tunnel-speed": (vm7, "m/s"),
        f"{CID}-7:froude-ship-drag": (fp7, "kN"),
        f"{CID}-7:froude-reynolds-distortion-ratio": (re_dist7, ""),
        f"{CID}-8:haaland-friction-headloss": (hl8, "m"),
        f"{CID}-8:noncircular-hydraulic-diameter": (re_dh8, ""),
        f"{CID}-8:borda-carnot-expansion-loss": (hl8_bc, "m"),
        f"{CID}-9:blasius-boundary-thickness": (delta9, "mm"),
        f"{CID}-9:turbulent-bl-drag": (fd9, "N"),
        f"{CID}-9:blasius-local-wall-shear": (tau9_bl, "Pa"),
        f"{CID}-10:stokes-terminal-settling": (vt10, "m/s"),
        f"{CID}-10:finite-wing-induced-drag": (d10, "N"),
        f"{CID}-10:elliptic-wing-downwash-speed": (wi10, "m/s"),
        f"{CID}-11:manning-channel-discharge": (q11, "m^3/s"),
        f"{CID}-11:hydraulic-jump-loss": (hl11, "m"),
        f"{CID}-11:open-channel-choking-bump": (dz11_choke, "m"),
        f"{CID}-12:isentropic-stagnation-pressure": (p0_12, "MPa"),
        f"{CID}-12:normal-shock-downstream-mach": (m2_12, ""),
        f"{CID}-12:choked-nozzle-mass-flow": (mdot12_choke, "kg/s"),
        f"{CID}-13:fm02-head-loss": (fm02_hl, "m"),
        f"{CID}-13:fm06-conjugate-depth": (fm06_y2, "m"),
        f"{CID}-14:coupled-pump-operating-q": (q14, "m^3/s"),
        f"{CID}-14:coupled-shaft-power": (pshaft14, "kW"),
        f"{CID}-project-guide:rehearsal-r1-hsys": (r1m["h_sys"], "m"),
        f"{CID}-project-guide:rehearsal-r1-npsh": (r1m["npsh_a"], "m"),
        f"{CID}-15:synth-orifice-discharge": (v15, "m/s"),
        f"{CID}-15:synth-nozzle-thrust": (fjet15, "N"),
        f"{CID}-16:discrim-model-a-headloss": (hla16, "m"),
        f"{CID}-16:discrim-head-separation": (abs(hla16 - hlb16), "m"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/fluid-flow-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pump-loop-rehearsal.csv")}

    a1_4v = math.pi * 0.150**2 / 4.0
    u2_5v = 120.0 * 0.200
    f8_v = haaland_friction(0.00012 / 0.080, 3.20 * 0.080 / 1.00e-6)
    rel9_v = 25.0 * 4.00 / 1.50e-5
    a11_v = (4.00 + 2.00 * 1.60) * 1.60
    pw11_v = 4.00 + 2.0 * 1.60 * math.sqrt(1.0 + 2.00**2)
    fr11_v = 8.20 / math.sqrt(G_ACCEL * 0.500)
    y2_11v = 0.5 * 0.500 * (math.sqrt(1.0 + 8.0 * fr11_v**2) - 1.0)
    fm06, fm01 = traces["FM06"], traces["FM01"]
    fm06_hl = (
        float(fm06["darcy_f"]) * (float(fm06["pipe_length_m"]) / float(fm06["pipe_diameter_m"]))
        + float(fm06["minor_k_sum"])
    ) * (float(fm06["velocity_m_s"]) ** 2 / (2.0 * G_ACCEL))
    fm01_fr1 = float(fm01["upstream_velocity_m_s"]) / math.sqrt(G_ACCEL * float(fm01["upstream_depth_m"]))
    fm01_y2 = 0.5 * float(fm01["upstream_depth_m"]) * (math.sqrt(1.0 + 8.0 * fm01_fr1**2) - 1.0)
    r2m = eval_pump_loop(reh["R_LOOP_2"])
    vh16_v = 3.10**2 / (2.0 * G_ACCEL)
    hla16_v = (0.018 * 150.0 + 3.60) * vh16_v
    hlb16_v = (0.022 * 150.0 + 2.20) * vh16_v

    return {
        (f"{CID}-1:couette-shear-stress", "couette-v2"): (0.0640 * 1.80 / 0.00120, "Pa"),
        (f"{CID}-1:capillary-rise-mm", "capillary-v2"): (
            4.0 * 0.0728 / (RHO_WATER * G_ACCEL * 0.00120) * 1000.0,
            "mm",
        ),
        (f"{CID}-2:planar-gate-force", "gate-v2"): (
            1000.0 * G_ACCEL * (1.50 + 0.5 * 3.00 * 0.600) * (2.00 * 3.00) / 1000.0,
            "kN",
        ),
        (f"{CID}-2:metacentric-height-gm", "gm-v2"): (1.80 / 2.0 + (5.00**2) / (12.0 * 1.80) - 1.40, "m"),
        (f"{CID}-3:convective-acceleration", "conv-acc-v2"): (
            3.00 * (1.0 + 0.400 / 0.800) * (3.00 / 0.800),
            "m/s^2",
        ),
        (f"{CID}-3:vortex-vorticity", "vorticity-v2"): (2.0 * 18.5, "1/s"),
        (f"{CID}-4:pipe-bend-anchor-force", "bend-v2"): (
            160000.0 * a1_4v + RHO_WATER * 0.0450 * (0.0450 / a1_4v),
            "N",
        ),
        (f"{CID}-4:moving-vane-jet-force", "vane-v2"): (
            RHO_WATER * (math.pi * 0.050**2 / 4.0) * ((26.0 - 10.0) ** 2) * (1.0 - math.cos(math.radians(120.0))),
            "N",
        ),
        (f"{CID}-5:euler-pump-head", "euler-v2"): (
            (u2_5v * (u2_5v - 2.80 / math.tan(math.radians(35.0)))) / G_ACCEL,
            "m",
        ),
        (f"{CID}-5:venturi-flow-rate", "venturi-v2"): (
            0.975 * (math.pi * 0.060**2 / 4.0) * math.sqrt(2.0 * 40000.0 / (RHO_WATER * (1.0 - 0.5**4))),
            "m^3/s",
        ),
        (f"{CID}-6:couette-poiseuille-flux", "couette-flux-v2"): (
            0.300 * ((1.50 * 0.005) / 2.0 - (0.005**3 / (12.0 * 0.0400)) * (-800.0)),
            "m^3/s",
        ),
        (f"{CID}-6:hagen-poiseuille-dp", "hp-dp-v2"): (
            (128.0 * 0.00500 * 3.00 * 1.20e-5) / (math.pi * 0.00600**4),
            "Pa",
        ),
        (f"{CID}-7:reynolds-wind-tunnel-speed", "re-wt-v2"): (30.0 * 5.00 / 3.00, "m/s"),
        (f"{CID}-7:froude-ship-drag", "froude-v2"): (12.0 * (1025.0 / 1000.0) * (20.0**3) / 1000.0, "kN"),
        (f"{CID}-8:haaland-friction-headloss", "haaland-v2"): (
            (f8_v * (120.0 / 0.080) + 3.50) * (3.20**2 / (2.0 * G_ACCEL)),
            "m",
        ),
        (f"{CID}-8:noncircular-hydraulic-diameter", "duct-re-v2"): (
            7.20 * (2.0 * 0.500 * 0.250 / (0.500 + 0.250)) / 1.50e-5,
            "",
        ),
        (f"{CID}-9:blasius-boundary-thickness", "blasius-v2"): (
            5.0 * 0.600 / math.sqrt(5.00 * 0.600 / 1.50e-5) * 1000.0,
            "mm",
        ),
        (f"{CID}-9:turbulent-bl-drag", "turb-bl-v2"): (
            0.5 * 1.20 * (25.0**2) * (4.00 * 1.20) * (0.074 / (rel9_v**0.2)),
            "N",
        ),
        (f"{CID}-10:stokes-terminal-settling", "stokes-v2"): (
            (2650.0 - RHO_WATER) * G_ACCEL * (50.0e-6**2) / (18.0 * 1.00e-3),
            "m/s",
        ),
        (f"{CID}-10:finite-wing-induced-drag", "wing-drag-v2"): (
            0.5 * 1.225 * (60.0**2) * 15.0 * (0.015 + (0.80**2) / (math.pi * 0.85 * (10.0**2 / 15.0))),
            "N",
        ),
        (f"{CID}-11:manning-channel-discharge", "manning-v2"): (
            (1.0 / 0.015) * a11_v * ((a11_v / pw11_v) ** (2.0 / 3.0)) * math.sqrt(0.00120),
            "m^3/s",
        ),
        (f"{CID}-11:hydraulic-jump-loss", "jump-v2"): (
            ((y2_11v - 0.500) ** 3) / (4.0 * 0.500 * y2_11v),
            "m",
        ),
        (f"{CID}-12:isentropic-stagnation-pressure", "stag-p0-v2"): (
            (80.0 * ((1.0 + 0.2 * 2.20**2) ** 3.5)) / 1000.0,
            "MPa",
        ),
        (f"{CID}-12:normal-shock-downstream-mach", "shock-m2-v2"): (normal_shock_m2(2.50), ""),
        (f"{CID}-13:fm02-head-loss", "fm06-hl"): (fm06_hl, "m"),
        (f"{CID}-13:fm06-conjugate-depth", "fm01-y2"): (fm01_y2, "m"),
        (f"{CID}-14:coupled-pump-operating-q", "op-q-v2"): (math.sqrt((40.0 - 15.0) / (12000.0 + 28000.0)), "m^3/s"),
        (f"{CID}-14:coupled-shaft-power", "shaft-p-v2"): ((RHO_WATER * G_ACCEL * 0.02500 * 32.5) / (0.80 * 1000.0), "kW"),
        (f"{CID}-project-guide:rehearsal-r1-hsys", "r2-hsys"): (r2m["h_sys"], "m"),
        (f"{CID}-project-guide:rehearsal-r1-npsh", "r2-npsh"): (r2m["npsh_a"], "m"),
        (f"{CID}-15:synth-orifice-discharge", "orifice-v2"): (
            math.sqrt((2.0 * G_ACCEL * 24.0) / (1.0 + 0.020 * (80.0 / 0.100) + 2.50)),
            "m/s",
        ),
        (f"{CID}-15:synth-nozzle-thrust", "thrust-v2"): (
            RHO_WATER * (math.pi * 0.100**2 / 4.0) * (4.911457644**2),
            "N",
        ),
        (f"{CID}-16:discrim-model-a-headloss", "discrim-a-v2"): (hla16_v, "m"),
        (f"{CID}-16:discrim-head-separation", "discrim-sep-v2"): (abs(hla16_v - hlb16_v), "m"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/fluid-flow-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pump-loop-rehearsal.csv")}

    tau_pl1 = 0.450 * (120.0**0.720)
    umax6 = (4800.0 * (0.00600**2)) / (4.0 * 0.0250 * 3.00)
    vm7 = 15.0 * (0.400 / 0.080) * (1.0 / 15.0)
    v1_par8 = math.sqrt((6.00 * 2.0 * G_ACCEL * 0.100) / (0.0200 * 100.0))
    v2_par8 = math.sqrt((6.00 * 2.0 * G_ACCEL * 0.050) / (0.0240 * 100.0))
    rex9 = 3.00 * 0.150 / 1.00e-6
    fr_11 = (12.0 / (2.50 * 1.20)) / math.sqrt(G_ACCEL * 1.20)
    yc_11 = (((12.0 / 2.50) ** 2) / G_ACCEL) ** (1.0 / 3.0)
    exp12 = (GAMMA_AIR + 1.0) / (2.0 * (GAMMA_AIR - 1.0))
    a_astar12 = (1.0 / 2.00) * (((2.0 / (GAMMA_AIR + 1.0)) * (1.0 + 0.2 * 4.0)) ** exp12)

    fm03, fm04 = traces["FM03"], traces["FM04"]
    fm03_fr1 = float(fm03["upstream_velocity_m_s"]) / math.sqrt(G_ACCEL * float(fm03["upstream_depth_m"]))
    fm03_y2 = 0.5 * float(fm03["upstream_depth_m"]) * (math.sqrt(1.0 + 8.0 * fm03_fr1**2) - 1.0)
    fm03_hjump = ((fm03_y2 - float(fm03["upstream_depth_m"])) ** 3) / (4.0 * float(fm03["upstream_depth_m"]) * fm03_y2)
    fm04_m2 = normal_shock_m2(float(fm04["upstream_mach"]), float(fm04["gamma_gas"]))
    fm04_p02 = float(fm04["upstream_total_kpa"]) * normal_shock_p0_ratio(
        float(fm04["upstream_mach"]), float(fm04["gamma_gas"])
    )

    v14 = 0.0250 / (math.pi * 0.120**2 / 4.0)
    r1m = eval_pump_loop(reh["R_LOOP_1"])
    r2m = eval_pump_loop(reh["R_LOOP_2"])
    v15 = math.sqrt((2.0 * G_ACCEL * 18.0) / (1.0 + 0.022 * (60.0 / 0.100) + 3.00))

    return {
        f"{CID}-1:rheology-capillary-table": {
            "tau_pl": tau_pl1,
            "eta_app": tau_pl1 / 120.0,
            "rheo_class": "0",
        },
        f"{CID}-2:hydrostatic-manometry-table": {
            "dp_kpa": (13600.0 - RHO_WATER) * G_ACCEL * 0.280 / 1000.0,
            "ycp_offset": (2.00 * 3.00**3 / 12.0) / (3.50 * 6.00),
            "stab_cond": "0",
        },
        f"{CID}-3:kinematics-streamfunction-table": {
            "u_vel": 3.00 * 0.400,
            "v_vel": -3.00 * 0.600,
            "speed": math.hypot(1.20, -1.80),
            "irrot": "0",
        },
        f"{CID}-4:rtt-momentum-table": {
            "v2_exit": 2.00 * ((0.120 / 0.040) ** 2),
            "mdot": RHO_WATER * (math.pi * 0.120**2 / 4.0) * 2.00,
            "rx_mag": abs(
                RHO_WATER * (math.pi * 0.120**2 / 4.0) * 2.00 * (18.0 - 2.00)
                - 95000.0 * (math.pi * 0.120**2 / 4.0)
            ),
            "beta_fact": "0",
        },
        f"{CID}-5:bernoulli-egl-hgl-table": {
            "v2": 10.0,
            "p2_kpa": (140000.0 + 0.5 * RHO_WATER * (2.50**2 - 10.0**2)) / 1000.0,
            "vh2_m": 10.0**2 / (2.0 * G_ACCEL),
            "egl_hgl": "0",
        },
        f"{CID}-6:navier-stokes-poiseuille-table": {
            "umax": umax6,
            "tau_w": 4800.0 * 0.0120 / (4.0 * 3.00),
            "re_d": 900.0 * (0.5 * umax6) * 0.0120 / 0.0250,
            "laminar_ok": "0",
        },
        f"{CID}-7:similitude-scaling-table": {
            "vm": vm7,
            "fp_hz": 0.210 * 15.0 / 0.400,
            "dpp_pa": 320.0 * (1.20 / RHO_WATER) * ((15.0 / vm7) ** 2),
            "fr_re_conflict": "0",
        },
        f"{CID}-8:pipe-network-parallel-table": {
            "v1": v1_par8,
            "v2": v2_par8,
            "q_tot": v1_par8 * (math.pi * 0.100**2 / 4.0) + v2_par8 * (math.pi * 0.050**2 / 4.0),
            "moody_rough": "0",
        },
        f"{CID}-9:boundary-layer-integral-table": {
            "rex": rex9,
            "dstar_mm": 1.721 * 0.150 / math.sqrt(rex9) * 1000.0,
            "theta_mm": 0.664 * 0.150 / math.sqrt(rex9) * 1000.0,
            "shape_sep": "0",
        },
        f"{CID}-10:drag-lift-aerodynamics-table": {
            "lift_per_span": 1.20 * 40.0 * 18.0,
            "cl_val": (2.0 * 18.0) / (40.0 * 1.20),
            "ar_val": 8.0 / 1.20,
            "drag_crisis": "0",
        },
        f"{CID}-11:open-channel-energy-table": {
            "fr": fr_11,
            "yc_m": yc_11,
            "emin_m": 1.5 * yc_11,
            "bump_resp": "0",
        },
        f"{CID}-12:compressible-nozzle-shock-table": {
            "a_astar": a_astar12,
            "p2_p1": 1.0 + (2.0 * GAMMA_AIR / (GAMMA_AIR + 1.0)) * (2.00**2 - 1.0),
            "p02_p01": normal_shock_p0_ratio(2.00),
            "shock_entropy": "0",
        },
        f"{CID}-13:lab-trace-reconciliation": {
            "fm03_hjump": fm03_hjump,
            "fm04_m2": fm04_m2,
            "fm04_p02_kpa": fm04_p02,
            "fm04_diag": "0",
        },
        f"{CID}-14:coupled-hydraulics-table": {
            "npsh_a": (P_ATM_PA - P_VAPOR_PA) / (RHO_WATER * G_ACCEL) - 2.40 - 1.50,
            "surge_mpa": (RHO_WATER * A_WAVE_M_S * v14) / 1.0e6,
            "head_margin": 29.0 - (14.0 + 0.020 * (90.0 / 0.120) * (v14**2 / (2.0 * G_ACCEL))),
            "decoupled_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_power_kw": r1m["p_shaft_kw"],
            "r2_power_kw": r2m["p_shaft_kw"],
            "r1_surge_mpa": r1m["dp_surge_mpa"],
            "r2_npsh": r2m["npsh_a"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "gate_kn": 1000.0 * G_ACCEL * 3.00 * 4.00 / 1000.0,
            "pipe_hf_m": 0.022 * (60.0 / 0.100) * (v15**2 / (2.0 * G_ACCEL)),
            "bl_mm": 5.0 * 0.400 / math.sqrt(2.50 * 0.400 / 1.50e-5) * 1000.0,
            "yc_m": (((6.00 / 2.00) ** 2) / G_ACCEL) ** (1.0 / 3.0),
        },
        f"{CID}-16:model-identifiability-table": {
            "hl_b": (0.024 * 200.0 + 2.00) * (2.83**2 / (2.0 * G_ACCEL)),
            "sens_ratio": 1.0 / 200.0,
            "probe_choice": "0",
        },
    }


def test_fluid_mechanics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["physics-mechanics", "calculus-2"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["thermodynamics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-9:boundary-layer-reynolds-drag-regime-audit-structured",
        f"{CID}-14:darcy-weisbach-pump-npsh-margin-audit-structured",
    }
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    expected_num = expected_numeric_map()
    actual_num = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_num) == actual_num

    expected_var = expected_variant_map()
    actual_var = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_var) == actual_var

    expected_di = expected_di_map()
    actual_di = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di) == actual_di

    expected_sources = {
        "fluid-mechanics-ref-mit-2-06-syllabus",
        "fluid-mechanics-ref-mit-2-06-readings",
        "fluid-mechanics-ref-mit-1-060-syllabus",
        "fluid-mechanics-ref-mit-1-060-notes",
        "fluid-mechanics-ref-mit-2-25-syllabus",
        "fluid-mechanics-ref-mit-2-016-syllabus",
        "fluid-mechanics-ref-mit-16-100-notes",
        "fluid-mechanics-ref-openstax-uphy1-ch14",
        "fluid-mechanics-ref-libretexts-bar-meir",
        "fluid-mechanics-ref-nist-webbook-fluid",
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
    for term in ("unreviewed", "formative-only", "asme", "airworthiness", "clinical", "heat-mass-transfer"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"asme stamp|pe stamp authorization|flight certification approval)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_bytes()
            assert not any(b < 32 and b not in (9, 10, 13) for b in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw.decode("utf-8")), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_fluid_mechanics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_fluid_mechanics_variant_items_recompute_and_grade(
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
def test_fluid_mechanics_data_interpretation_items_recompute_and_grade(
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


def test_fluid_mechanics_choice_items_grade():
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


def test_fluid_mechanics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/fluid-flow-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"pipe-loop", "shock-channel"}

    for row in traces:
        hl_pred = (
            float(row["darcy_f"]) * (float(row["pipe_length_m"]) / float(row["pipe_diameter_m"]))
            + float(row["minor_k_sum"])
        ) * (float(row["velocity_m_s"]) ** 2 / (2.0 * G_ACCEL))
        assert float(row["measured_head_loss_m"]) == pytest.approx(hl_pred, abs=0.002)

        y1 = float(row["upstream_depth_m"])
        fr1 = float(row["upstream_velocity_m_s"]) / math.sqrt(G_ACCEL * y1)
        y2_pred = 0.5 * y1 * (math.sqrt(1.0 + 8.0 * fr1**2) - 1.0)
        assert float(row["measured_conjugate_depth_m"]) == pytest.approx(y2_pred, abs=0.002)

        m1 = float(row["upstream_mach"])
        gam = float(row["gamma_gas"])
        assert float(row["measured_downstream_mach"]) == pytest.approx(normal_shock_m2(m1, gam), abs=0.001)
        p02_pred = float(row["upstream_total_kpa"]) * normal_shock_p0_ratio(m1, gam)
        if row["evidence_status"] == "shock-total-pressure-mismatch":
            assert abs(float(row["measured_total_kpa"]) - p02_pred) > 30.0
        else:
            assert float(row["measured_total_kpa"]) == pytest.approx(p02_pred, abs=0.05)

    fm05 = next(r for r in traces if r["record_id"] == "FM05")
    assert fm05["measured_jump_loss_m"] == ""
    assert fm05["evidence_status"] == "jump-channel-unrecorded"

    for row in load_csv("assignments/pump-loop-rehearsal.csv"):
        m = eval_pump_loop(row)
        passes = (
            float(row["flow_rate_m3_s"]) >= 0.020
            and float(row["pump_head_m"]) >= m["h_sys"]
            and m["npsh_a"] >= float(row["npsh_required_m"])
            and m["p_shaft_kw"] <= 18.0
            and m["dp_surge_mpa"] <= 3.50
        )
        assert passes is (row["candidate_id"] == "R_LOOP_1")

    project_passing = []
    for row in load_csv("assessment-specs/pump-loop-candidates.csv"):
        m = eval_pump_loop(row)
        passes = (
            float(row["flow_rate_m3_s"]) >= 0.020
            and float(row["pump_head_m"]) >= m["h_sys"]
            and m["npsh_a"] >= float(row["npsh_required_m"])
            and m["p_shaft_kw"] <= 18.0
            and m["dp_surge_mpa"] <= 3.50
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_F1", "P_F4"]

    guide = (COURSE / "assignments/pump-loop-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_F1", "P_F2", "P_F3", "P_F4"):
        assert cid in guide
    assert "2.41" in guide


def test_fluid_mechanics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        ("fluid-mechanics-8:symbolic-laminar-darcy-friction", "64 * Re^(-1)", "16 / Re"),
        (
            "fluid-mechanics-5:symbolic-bernoulli-velocity-squared",
            "(rho * v1^2 + 2 * P1 - 2 * P2) / rho",
            "v1^2 + (P1 - P2) / rho",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        "fluid-mechanics-6:graph-laminar-velocity-profile",
        "fluid-mechanics-8:graph-laminar-darcy-friction",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 1000) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 1000) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-9:boundary-layer-reynolds-drag-regime-audit-structured",
        f"{CID}-14:darcy-weisbach-pump-npsh-margin-audit-structured",
    ],
)
def test_fluid_mechanics_structured_items_grade(qid: str):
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
