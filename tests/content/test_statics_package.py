"""Engineering Statics 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
from courselab.symbolic import equivalent

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/statics"
CID = "statics"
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

RHO_WATER = 1000.0
G_STD = 9.81


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_rig_candidate(row: dict[str, str]) -> dict[str, float]:
    span = float(row["span_m"])
    udl = float(row["udl_kn_m"])
    point_load = float(row["point_load_kn"])
    angle_rad = math.radians(float(row["truss_angle_deg"]))
    brace_v = float(row["brace_vertical_kn"])
    mu_s = float(row["wall_friction_mu"])
    normal_sled = float(row["sled_normal_kn"])
    drag = float(row["applied_drag_kn"])
    half_width = float(row["base_half_width_m"])
    weight = float(row["stabilizing_weight_kn"])
    overturn_f = float(row["overturn_force_kn"])
    overturn_h = float(row["overturn_height_m"])
    return {
        "ra": (udl * span + point_load) / 2.0,
        "mmax": (udl * span * span) / 8.0 + (point_load * span) / 4.0,
        "fbrace": brace_v / math.sin(angle_rad),
        "eta_slip": drag / (mu_s * normal_sled),
        "sf_ot": (weight * half_width) / (overturn_f * overturn_h),
    }


def eval_lab_trace(row: dict[str, str]) -> dict[str, float]:
    span = float(row["truss_span_m"])
    height = float(row["truss_height_m"])
    load_p = float(row["applied_midspan_load_kn"])
    sin_theta = height / math.hypot(span / 2.0, height)
    t1 = float(row["capstan_t1_kn"])
    mu_s = float(row["capstan_mu_s"])
    beta = float(row["capstan_wrap_rad"])
    beam_len = float(row["beam_length_m"])
    w0 = float(row["uniform_load_kn_m"])
    return {
        "ra": load_p / 2.0,
        "fdiag": load_p / (2.0 * sin_theta),
        "t2": t1 * math.exp(mu_s * beta),
        "mmax": w0 * beam_len * beam_len / 8.0,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/equilibrium-friction-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/truss-frame-rig-rehearsal.csv")}

    # L1
    r1_len = math.hypot(math.hypot(3.0, -4.0), 12.0)
    res1 = (
        650.0 * 3.0 / r1_len + 120.0,
        650.0 * (-4.0) / r1_len + 200.0,
        650.0 * 12.0 / r1_len - 100.0,
    )
    mag1 = math.sqrt(sum(c * c for c in res1))
    proj1 = (400.0 * 4.0 + (-300.0) * 3.0 + 500.0 * 12.0) / math.hypot(
        math.hypot(4.0, 3.0), 12.0
    )
    ca1_d = math.cos(math.radians(50.0))
    cb1_d = math.cos(math.radians(60.0))
    cg1_d = -math.sqrt(1.0 - ca1_d * ca1_d - cb1_d * cb1_d)
    fpar1_d = 900.0 * (ca1_d * (2.0 / 3.0) + cb1_d * (1.0 / 3.0) + cg1_d * (-2.0 / 3.0))
    fperp1_d = math.sqrt(900.0**2 - fpar1_d**2)

    # L2
    tac2 = 900.0 * math.sin(math.radians(60.0))
    dx2 = (600.0 * (3.0 / 4.0)) / 1500.0
    t_shallow2 = 0.5 * 480.0 * math.sqrt(1.0 + (6.00 / 0.250) ** 2)

    # L3
    mom3 = (
        1.0 * 300.0 - (-2.0) * 200.0,
        (-2.0) * 100.0 - 2.0 * 300.0,
        2.0 * 200.0 - 1.0 * 100.0,
    )
    mom3_mag = math.sqrt(sum(c * c for c in mom3))
    mom3_axis = mom3[0] * (2.0 / 3.0) + mom3[1] * (2.0 / 3.0) + mom3[2] * (-1.0 / 3.0)
    r3_ap = (1.0, -2.0, 3.0)
    f3_d = (180.0, 240.0, -300.0)
    u3_d = (2.0 / 3.0, -2.0 / 3.0, 1.0 / 3.0)
    rx_f3 = (
        r3_ap[1] * f3_d[2] - r3_ap[2] * f3_d[1],
        r3_ap[2] * f3_d[0] - r3_ap[0] * f3_d[2],
        r3_ap[0] * f3_d[1] - r3_ap[1] * f3_d[0],
    )
    ux_f3 = (
        u3_d[1] * f3_d[2] - u3_d[2] * f3_d[1],
        u3_d[2] * f3_d[0] - u3_d[0] * f3_d[2],
        u3_d[0] * f3_d[1] - u3_d[1] * f3_d[0],
    )
    dskew3 = abs(sum(a * b for a, b in zip(u3_d, rx_f3))) / math.sqrt(sum(c * c for c in ux_f3))

    # L4
    xbar4 = (2.0 * 6.0 * 3.0 + 0.5 * 6.0 * 6.0 * 4.0) / (2.0 * 6.0 + 0.5 * 6.0 * 6.0)
    pitch4 = (300.0 * 150.0 + 400.0 * 200.0) / (300.0**2 + 400.0**2)
    rxm4 = (
        0.0 * 120.0 - 400.0 * 150.0,
        400.0 * 240.0 - 300.0 * 120.0,
        300.0 * 150.0 - 0.0 * 240.0,
    )
    dc4 = math.sqrt(sum(c * c for c in rxm4)) / (300.0**2 + 400.0**2)

    # L5
    by5 = (3.0 * 4.0 * 2.0 + 8.0 * 6.0) / 4.0
    flink5 = (300.0 * 0.40) / 0.25
    nb5_d = (12.0 * 3.00) / (4.00 * math.sin(math.radians(18.0)))

    # L6
    mo6 = math.hypot(2.0 * 400.0, 1.5 * 400.0)
    td6 = (600.0 * 2.0) / 4.0
    len_cd6 = math.sqrt((-1.20) ** 2 + (-1.50) ** 2 + 1.60**2)
    tcd6_d = (600.0 * 0.75) / (1.50 * (1.60 / len_cd6) - 0.25 * (-1.50 / len_cd6))

    # L7
    fad7 = (60.0 / 2.0) * (math.hypot(4.0, 3.0) / 3.0)
    ay7 = (90.0 * 8.0) / 12.0
    fef7 = (ay7 * 8.0 - 90.0 * 4.0) / 3.0
    ffc7_d = (36.0 * 3.0) * math.hypot(3.0, 1.5) / (6.0 * 1.5)

    # L8
    # sum Fx = 450 + 0.6*(Ta - Tb) = 0 -> Tb - Ta = 750
    # sum Fz = -1200 - 0.8*(Ta + 2*Tb) = 0 -> Ta + 2*Tb = -1500 -> 3*Ta = -3000 -> |Ta| = 1000
    tad8 = abs((-1500.0 - 2.0 * 750.0) / 3.0)
    bars8 = 3 * 8 - 6
    # Asymmetric tripod: uA=(0.8,0,-0.6), uB=(0,0.8,-0.6), uC=(-2/7,-3/7,-6/7), P=(520,0,-1560)
    # Elimination: Fa=(5/14)*Fc - 650, Fb=(15/28)*Fc -> -(39/28)*Fc = 1170 -> |Fc| = 840
    fdc8_d = abs(-((1560.0 - 0.6 * 650.0) * 28.0) / 39.0)

    # L9
    tbd9 = ((1200.0 / 2.0) * 2.0) / 1.5
    fjaw9 = (80.0 * 0.180) / 0.030
    fout9_d = 180.0 / (2.0 * math.tan(math.radians(12.0)))

    # L10
    by10 = (6.0 * 8.0 * 4.0 + 12.0 * 2.0) / 8.0
    ay10 = 6.0 * 8.0 + 12.0 - by10
    v2_plus10 = ay10 - 6.0 * 2.0 - 12.0
    x_zero10 = 2.0 + v2_plus10 / 6.0
    m2_10 = ay10 * 2.0 - 6.0 * 2.0 * 1.0
    mmax10 = m2_10 + 0.5 * v2_plus10 * (x_zero10 - 2.0)
    mwall10 = (0.5 * 12.0 * 5.0) * ((2.0 / 3.0) * 5.0)
    mtri10_d = (12.0 * 9.00**2) / (9.0 * math.sqrt(3.0))

    # L11
    pmin11 = min(0.35 * 500.0, (500.0 * 0.40) / 1.25)
    t2_11 = 200.0 * math.exp(0.28 * 1.5 * math.pi)
    lam11_d = math.atan(0.0120 / (2.0 * math.pi * 0.0250))
    mraise11_d = 8000.0 * 0.0250 * math.tan(lam11_d + math.atan(0.180))

    # L12
    ybar12 = (20.0 * 100.0 * 50.0 + 120.0 * 20.0 * 110.0) / (20.0 * 100.0 + 120.0 * 20.0)
    vol12 = 2.0 * math.pi * 0.50 * (math.pi * 0.20**2)
    ycp12_d = 3.50 + (3.00**2) / (12.0 * 3.50)

    # L13
    st02_m = eval_lab_trace(traces["ST02"])
    st06_m = eval_lab_trace(traces["ST06"])

    # L14
    yb14 = (20.0 * 5.0 + 24.0 * 11.0) / 44.0
    ix14 = (
        (2.0 * 10.0**3) / 12.0
        + 20.0 * (5.0 - yb14) ** 2
        + (12.0 * 2.0**3) / 12.0
        + 24.0 * (11.0 - yb14) ** 2
    )
    kcrit14 = (40.0 * 1.20) / (2.0 * 0.80**2)

    # L15 (project guide)
    r1_m = eval_rig_candidate(reh["R_RIG_1"])

    # L16 (statics-15)
    tcd16 = (2400.0 * 4.80) / 2.40
    ra16 = math.hypot(tcd16, 2400.0)
    sf16 = (0.55 * 10000.0) / tcd16

    # L17 (statics-16)
    mc1_17 = 10.0 * 6.0**2 / 8.0
    mc2_17 = 30.0 * 3.0 - (0.5 * 3.0 * 20.0) * 1.0

    return {
        f"{CID}-1:3d-resultant-mag": (mag1, "N"),
        f"{CID}-1:axis-projection": (proj1, "N"),
        f"{CID}-1:cosines-transverse-projection": (fperp1_d, "N"),
        f"{CID}-2:cable-tension-2d": (tac2, "N"),
        f"{CID}-2:spring-elongation": (dx2, "m"),
        f"{CID}-2:shallow-cable-tension": (t_shallow2, "N"),
        f"{CID}-3:3d-moment-mag": (mom3_mag, "N*m"),
        f"{CID}-3:axis-moment-scalar": (mom3_axis, "N*m"),
        f"{CID}-3:skew-axis-moment-distance": (dskew3, "m"),
        f"{CID}-4:trapezoid-centroid": (xbar4, "m"),
        f"{CID}-4:wrench-pitch": (pitch4, "m"),
        f"{CID}-4:wrench-central-axis-offset": (dc4, "m"),
        f"{CID}-5:overhang-roller-reaction": (by5, "kN"),
        f"{CID}-5:bellcrank-link-force": (flink5, "N"),
        f"{CID}-5:inclined-roller-sensitivity": (nb5_d, "kN"),
        f"{CID}-6:3d-fixed-moment-mag": (mo6, "N*m"),
        f"{CID}-6:hinged-plate-cable": (td6, "N"),
        f"{CID}-6:3d-ball-socket-cable-tension": (tcd6_d, "N"),
        f"{CID}-7:truss-joint-diagonal": (fad7, "kN"),
        f"{CID}-7:truss-section-chord": (fef7, "kN"),
        f"{CID}-7:ritter-section-diagonal": (ffc7_d, "kN"),
        f"{CID}-8:space-tripod-force": (tad8, "N"),
        f"{CID}-8:space-truss-bars": (float(bars8), ""),
        f"{CID}-8:space-truss-asymmetric-leg": (fdc8_d, "N"),
        f"{CID}-9:a-frame-tie-tension": (tbd9, "N"),
        f"{CID}-9:pliers-mechanical-advantage": (fjaw9, "N"),
        f"{CID}-9:toggle-clamp-output-force": (fout9_d, "N"),
        f"{CID}-10:beam-max-moment": (mmax10, "kN*m"),
        f"{CID}-10:cantilever-triangular-moment": (mwall10, "kN*m"),
        f"{CID}-10:triangular-beam-peak-moment": (mtri10_d, "kN*m"),
        f"{CID}-11:slip-vs-tip-threshold": (pmin11, "N"),
        f"{CID}-11:capstan-belt-tension": (t2_11, "N"),
        f"{CID}-11:power-screw-raising-torque": (mraise11_d, "N*m"),
        f"{CID}-12:t-section-centroid": (ybar12, "mm"),
        f"{CID}-12:pappus-torus-volume": (vol12, "m^3"),
        f"{CID}-12:submerged-gate-center-pressure": (ycp12_d, "m"),
        f"{CID}-13:st02-diagonal-force": (st02_m["fdiag"], "kN"),
        f"{CID}-13:st06-capstan-t2": (st06_m["t2"], "kN"),
        f"{CID}-14:parallel-axis-t-ix": (ix14, "cm^4"),
        f"{CID}-14:virtual-work-k-crit": (kcrit14, "N/m"),
        f"{CID}-project-guide:rehearsal-r1-reaction": (r1_m["ra"], "kN"),
        f"{CID}-project-guide:rehearsal-r1-moment": (r1_m["mmax"], "kN*m"),
        f"{CID}-15:synth-pin-resultant": (ra16, "N"),
        f"{CID}-15:synth-slip-factor": (sf16, ""),
        f"{CID}-16:discrim-c1-moment": (mc1_17, "kN*m"),
        f"{CID}-16:discrim-delta-moment": (abs(mc2_17 - mc1_17), "kN*m"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/equilibrium-friction-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/truss-frame-rig-rehearsal.csv")}

    res1v = (520.0 * 3.0 / 13.0 + 80.0, 520.0 * (-4.0) / 13.0 + 160.0, 520.0 * 12.0 / 13.0 - 180.0)
    mom3v = (
        (-2.0) * (-50.0) - 2.0 * 100.0,
        2.0 * 150.0 - 1.0 * (-50.0),
        1.0 * 100.0 - (-2.0) * 150.0,
    )
    by10v = (8.0 * 8.0 * 4.0 + 16.0 * 2.0) / 8.0
    ay10v = 8.0 * 8.0 + 16.0 - by10v
    v2pv = ay10v - 8.0 * 2.0 - 16.0
    mmax10v = (ay10v * 2.0 - 8.0 * 2.0 * 1.0) + 0.5 * v2pv * (v2pv / 8.0)

    yb14v = (20.0 * 5.0 + 32.0 * 11.0) / 52.0
    ix14v = (
        (2.0 * 10.0**3) / 12.0
        + 20.0 * (5.0 - yb14v) ** 2
        + (16.0 * 2.0**3) / 12.0
        + 32.0 * (11.0 - yb14v) ** 2
    )
    st03_m = eval_lab_trace(traces["ST03"])
    r2_m = eval_rig_candidate(reh["R_RIG_2"])

    return {
        (f"{CID}-1:3d-resultant-mag", "vec-02"): (math.sqrt(sum(c * c for c in res1v)), "N"),
        (f"{CID}-2:cable-tension-2d", "eq-02"): (1200.0 * math.sin(math.radians(60.0)), "N"),
        (f"{CID}-3:3d-moment-mag", "mom-02"): (math.sqrt(sum(c * c for c in mom3v)), "N*m"),
        (f"{CID}-4:trapezoid-centroid", "dist-02"): ((18.0 * 3.0 + 18.0 * 4.0) / 36.0, "m"),
        (f"{CID}-5:overhang-roller-reaction", "beam-02"): ((16.0 * 2.0 + 10.0 * 6.0) / 4.0, "kN"),
        (f"{CID}-6:3d-fixed-moment-mag", "3d-02"): (math.hypot(1.8 * 500.0, 2.4 * 500.0), "N*m"),
        (f"{CID}-7:truss-joint-diagonal", "truss-02"): (45.0 * (5.0 / 3.0), "kN"),
        (f"{CID}-8:space-tripod-force", "space-02"): (abs((-1500.0 - 2.0 * 500.0) / 3.0), "N"),
        (f"{CID}-9:a-frame-tie-tension", "frame-02"): ((900.0 * 2.0) / 1.5, "N"),
        (f"{CID}-10:beam-max-moment", "bm-02"): (mmax10v, "kN*m"),
        (f"{CID}-11:slip-vs-tip-threshold", "fric-02"): (min(0.35 * 500.0, 500.0 * 0.40 / 0.80), "N"),
        (f"{CID}-12:t-section-centroid", "cent-02"): ((2000.0 * 50.0 + 3200.0 * 110.0) / 5200.0, "mm"),
        (f"{CID}-13:st02-diagonal-force", "st03-diag"): (st03_m["fdiag"], "kN"),
        (f"{CID}-14:parallel-axis-t-ix", "moi-02"): (ix14v, "cm^4"),
        (f"{CID}-project-guide:rehearsal-r1-reaction", "r2-reaction"): (r2_m["ra"], "kN"),
        (f"{CID}-15:synth-pin-resultant", "synth-02"): (math.hypot(6000.0, 3000.0), "N"),
        (f"{CID}-16:discrim-c1-moment", "ident-02"): (12.0 * 6.0**2 / 8.0, "kN*m"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/equilibrium-friction-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/truss-frame-rig-rehearsal.csv")}

    mag_di1 = math.sqrt(240.0**2 + 320.0**2 + 600.0**2)
    phi_11 = math.atan(0.22)
    f_gate12 = 0.5 * RHO_WATER * G_STD * 3.0 * (2.0 * 3.0) / 1000.0
    st03_m = eval_lab_trace(traces["ST03"])
    st04_m = eval_lab_trace(traces["ST04"])
    area_box14 = 10.0 * 20.0 - 6.0 * 14.0
    ix_box14 = (10.0 * 20.0**3 - 6.0 * 14.0**3) / 12.0
    r1_m = eval_rig_candidate(reh["R_RIG_1"])
    r2_m = eval_rig_candidate(reh["R_RIG_2"])

    return {
        f"{CID}-1:direction-cosines-table": {
            "mag_n": mag_di1,
            "cos_alpha": 240.0 / mag_di1,
            "cos_gamma": 600.0 / mag_di1,
            "quadrant_check": "0",
        },
        f"{CID}-2:3d-tripod-table": {
            "cable_len": math.hypot(3.0, 4.0),
            "tz_each": 2400.0 / 3.0,
            "tension_each": (2400.0 / 3.0) * (5.0 / 4.0),
            "sym_rule": "0",
        },
        f"{CID}-3:varignon-lever-table": {
            "m_fx": -400.0 * 0.40,
            "m_fy": 300.0 * 0.60,
            "m_net": 300.0 * 0.60 - 400.0 * 0.40,
            "varignon_sign": "0",
        },
        f"{CID}-4:force-couple-table": {
            "ry_n": -40.0 + 100.0 - 20.0,
            "mo_nm": -40.0 * 1.0 + 100.0 * 3.0 - 20.0 * 6.0,
            "x_eq_m": 140.0 / 40.0,
            "reduction_type": "0",
        },
        f"{CID}-5:cantilever-support-table": {
            "ax_n": -300.0,
            "ay_n": 500.0,
            "ma_nm": 500.0 * 4.0 + 200.0,
            "support_count": "0",
        },
        f"{CID}-6:shaft-bearings-table": {
            "az_n": 800.0 * 1.50 / 2.0,
            "bz_n": 800.0 * 0.50 / 2.0,
            "bx_n": -400.0 * 1.50 / 2.0,
            "bearing_check": "0",
        },
        f"{CID}-7:truss-section-table": {
            "f_ec_kn": 30.0 * (5.0 / 3.0),
            "f_bc_kn": (60.0 * 4.0) / 3.0,
            "ec_sense": "0",
        },
        f"{CID}-8:space-tripod-table": {
            "fbd_mag": 250.0,
            "az_react": 1000.0 * (4.0 / 5.0),
            "bz_react": 250.0 * (4.0 / 5.0),
            "spatial_zero": "0",
        },
        f"{CID}-9:a-frame-pin-table": {
            "cx_mag": 800.0,
            "cy_mag": 600.0,
            "c_res": math.hypot(800.0, 600.0),
            "action_reaction": "0",
        },
        f"{CID}-10:shear-moment-audit-table": {
            "v_2_left": 33.0 - 6.0 * 2.0,
            "v_2_right": 33.0 - 6.0 * 2.0 - 12.0,
            "x_zero_v": 2.0 + 9.0 / 6.0,
            "couple_jump": "0",
        },
        f"{CID}-11:wedge-belt-table": {
            "phi_deg": math.degrees(phi_11),
            "p_drive": 1000.0 * math.tan(math.radians(10.0) + phi_11) + 1000.0 * 0.22,
            "p_retract": 1000.0 * math.tan(phi_11 - math.radians(10.0)) + 1000.0 * 0.22,
            "self_lock": "0",
        },
        f"{CID}-12:hydrostatic-gate-table": {
            "f_res_kn": f_gate12,
            "y_cp_m": (2.0 / 3.0) * 3.0,
            "hinge_moment_knm": f_gate12 * 2.0,
            "pressure_shape": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "st03_mmax": st03_m["mmax"],
            "st04_t2_pred": st04_m["t2"],
            "st04_ratio": float(traces["ST04"]["measured_t2_kn"]) / st04_m["t2"],
            "st04_diag": "0",
        },
        f"{CID}-14:inertia-gyration-table": {
            "area_cm2": area_box14,
            "ix_cm4": ix_box14,
            "kx_cm": math.sqrt(ix_box14 / area_box14),
            "parallel_rule": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_fbrace": r1_m["fbrace"],
            "r1_eta": r1_m["eta_slip"],
            "r2_sf": r2_m["sf_ot"],
            "r2_eta": r2_m["eta_slip"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "t_cable_n": 4800.0,
            "axial_ac_n": 4800.0 * 0.8 + 2400.0 * 0.6,
            "moment_c_nm": 2400.0 * 1.60,
            "dim_check": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "mc2_mid": 60.0,
            "pct_diff": 100.0 * (60.0 - 45.0) / 45.0,
            "f_static_max": 0.40 * 500.0,
            "probe_choice": "0",
        },
    }


def test_statics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["physics-mechanics", "calculus-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "statics-ref-mit-ocw-1-050-fall-2007",
        "statics-ref-mit-ocw-1-050-fall-2007-syllabus",
        "statics-ref-mit-ocw-1-050-fall-2007-notes",
        "statics-ref-mit-ocw-2-001-fall-2006",
        "statics-ref-mit-ocw-2-001-fall-2006-syllabus",
        "statics-ref-mit-ocw-2-001-fall-2006-notes",
        "statics-ref-openstax-uphy1-ch12",
        "statics-ref-openstax-uphy1-ch12-1",
        "statics-ref-openstax-uphy1-ch6-2",
        "statics-ref-openstax-uphy1-ch10-5",
        "statics-ref-libretexts-statics",
        "statics-ref-libretexts-mechanics-map",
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
    for term in ("unreviewed", "formative-only", "construction approval", "mechanics-of-materials"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"pe seal stamp|construction permit granted)\b",
        re.IGNORECASE,
    )
    ctrl_re = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not ctrl_re.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_statics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_statics_variant_items_recompute_and_grade(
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
def test_statics_data_interpretation_items_recompute_and_grade(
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


def test_statics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == 4 and len(set(item["options"])) == 4, qid
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(set(item["options"])) == len(item["options"]), qid
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_statics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/equilibrium-friction-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"truss-sweep", "friction-sweep"}

    for row in traces:
        pred = eval_lab_trace(row)
        assert float(row["measured_support_reaction_kn"]) == pytest.approx(pred["ra"], abs=0.01)
        assert float(row["measured_diagonal_force_kn"]) == pytest.approx(pred["fdiag"], abs=0.01)
        assert float(row["measured_max_moment_kn_m"]) == pytest.approx(pred["mmax"], abs=0.01)
        if row["evidence_status"] == "capstan-channel-unrecorded":
            assert row["measured_t2_kn"] == ""
        elif row["evidence_status"] == "capstan-slip-mismatch":
            assert abs(float(row["measured_t2_kn"]) - pred["t2"]) > 2.0
        else:
            assert float(row["measured_t2_kn"]) == pytest.approx(pred["t2"], abs=0.01)

    for row in load_csv("assignments/truss-frame-rig-rehearsal.csv"):
        m = eval_rig_candidate(row)
        passes = (
            m["ra"] <= 120.0
            and m["mmax"] <= 260.0
            and m["fbrace"] <= 110.0
            and m["eta_slip"] <= 0.850
            and m["sf_ot"] >= 1.500
        )
        assert passes is (row["candidate_id"] == "R_RIG_1")

    project_passing = []
    for row in load_csv("assessment-specs/truss-frame-rig-candidates.csv"):
        m = eval_rig_candidate(row)
        passes = (
            m["ra"] <= 120.0
            and m["mmax"] <= 260.0
            and m["fbrace"] <= 110.0
            and m["eta_slip"] <= 0.850
            and m["sf_ot"] >= 1.500
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_S1", "P_S4"]

    guide = (COURSE / "assignments/truss-frame-rig-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_S1", "P_S2", "P_S3", "P_S4"):
        assert cid in guide
    assert "0.9545" in guide


def test_statics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-5:symbolic-beam-right-reaction",
            "(a / L) * P",
            "P * (L - a) / L",
        ),
        (
            f"{CID}-11:symbolic-impending-slip-friction",
            "N * mu_s",
            "N / mu_s",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(2.0), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(2.0), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-10:graph-beam-shear-force-diagram",
        f"{CID}-5:graph-support-reaction-vs-load-position",
    ):
        item = BANK[qid]
        assert item["type"] == "graph" and item["points"] == 3
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(3.0)
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 50.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 50.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{
                f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
            **{
                f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
