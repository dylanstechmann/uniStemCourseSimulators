"""Engineering Dynamics 0.2.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/dynamics"
CID = "dynamics"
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


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_rotor_candidate(row: dict[str, str]) -> dict[str, float]:
    md = float(row["disk_mass_kg"])
    rd = float(row["disk_radius_m"])
    ma = float(row["arm_mass_kg"])
    la = float(row["arm_length_m"])
    tau = float(row["drive_torque_n_m"])
    me = float(row["unbalance_me_kg_m"])
    w = float(row["operating_omega_rad_s"])
    k = float(row["isolator_k_n_m"])
    c = float(row["isolator_c_n_s_m"])
    io = 0.5 * md * rd**2 + (1.0 / 3.0) * ma * la**2
    atip = (tau / io) * la
    mtot = md + ma
    wn = math.sqrt(k / mtot)
    zeta = c / (2.0 * math.sqrt(mtot * k))
    r = w / wn
    denom = math.sqrt((1.0 - r**2) ** 2 + (2.0 * zeta * r) ** 2)
    tr = math.sqrt(1.0 + (2.0 * zeta * r) ** 2) / denom
    xss_mm = ((me / mtot) * r**2 / denom) * 1000.0
    return {"io": io, "atip": atip, "r": r, "tr": tr, "xss_mm": xss_mm, "zeta": zeta}


def eval_x3_trace(row: dict[str, str]) -> float:
    m = float(row["mass_kg"])
    k = float(row["stiffness_n_m"])
    c = float(row["damping_n_s_m"])
    x0 = float(row["x0_mm"])
    zeta = c / (2.0 * math.sqrt(m * k))
    delta = (2.0 * math.pi * zeta) / math.sqrt(1.0 - zeta**2)
    return x0 * math.exp(-3.0 * delta)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/dynamics-motion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/rotor-isolator-rehearsal.csv")}

    # L1
    v1 = math.sqrt(4.0**2 + 2.0 * (6.0 * 5.0 - 0.40 * 5.0**2))
    a1 = math.sqrt(2.70**2 + (12.0**2 / 40.0) ** 2)
    s_drag1 = math.log(12.0 / 3.0) / 0.0500

    # L2
    ar2 = 2.40 - 0.80 * 3.0**2
    at2 = 0.80 * 2.0 + 2.0 * 1.50 * 3.0
    aa2_compound = 4.50 / 6.0

    # L3
    v3 = math.sqrt(120.0 * G_ACCEL * math.tan(math.radians(22.0)))
    n3 = 1.50 * (2.0 * 2.00 * 4.0)
    th3_max = math.radians(15.0)
    vmax3 = math.sqrt(
        90.0 * G_ACCEL * (math.sin(th3_max) + 0.350 * math.cos(th3_max))
        / (math.cos(th3_max) - 0.350 * math.sin(th3_max))
    )

    # L4
    fnet4 = 5.00 * G_ACCEL * (math.sin(math.radians(30.0)) - 0.200 * math.cos(math.radians(30.0)))
    d4 = (fnet4 + math.sqrt(fnet4**2 + 2.0 * 1400.0 * fnet4 * 1.80)) / 1400.0
    pin4 = (800.0 * (G_ACCEL + 1.20) * 3.50 / 0.84) / 1000.0
    xstar4 = math.sqrt(24.0 / (2.0 * 3.00))
    w0_4 = math.sqrt((12.0 * 3.00 * xstar4**2 - 2.0 * 24.0) / 2.50)

    # L5
    van5 = 6.00 * math.cos(math.radians(30.0))
    vat5 = 6.00 * math.sin(math.radians(30.0))
    vbn5_p = (2.00 * van5 * (1.0 + 0.750)) / 5.00
    van5_p = vbn5_p - 0.750 * van5
    va5_p = math.sqrt(van5_p**2 + vat5**2)
    v2_5 = 2.40 * (0.90 / 0.45)
    dv5_rocket = 2400.0 * math.log(600.0 / 240.0)

    # L6
    wbc6 = (12.0 * 0.200) / (0.500 * math.cos(math.radians(30.0)))
    vg6 = (2.40 / (0.40 + 0.16)) * 0.40
    ri_a_x6, ri_a_y6 = -4.80 / 4.00, 3.60 / 4.00
    rbi6 = math.hypot(0.40 - ri_a_x6, 1.50 - ri_a_y6)

    # L7
    ac7 = math.sqrt((2.00 - 5.00**2 * 0.40) ** 2 + (2.0 * 5.00 * 1.60) ** 2)
    at7 = math.sqrt((2.0 * 2.40) ** 2 + (1.80**2 / 0.30) ** 2)
    acurv7 = math.hypot(-(3.00**2) * 0.600, 2.0 * 3.00 * 2.00 + 2.00**2 / 0.400)

    # L8
    io8 = (1.0 / 3.0) * 3.00 * 0.80**2 + 0.5 * 4.00 * 0.20**2 + 4.00 * 0.80**2
    mh8 = 8.00 * (0.10 / 0.40) ** 2
    ih8 = 0.5 * 8.00 * 0.40**2 - mh8 * (0.5 * 0.10**2 + 0.20**2)
    imax8 = 0.5 * (0.580 + 0.300) + math.hypot(0.5 * (0.580 - 0.300), 0.110)

    # L9
    ag9 = (2.0 / 3.0) * G_ACCEL * math.sin(math.radians(25.0))
    oy9 = 0.25 * 6.00 * G_ACCEL
    mus9_min = ((2.0 / 5.0) / (1.0 + 2.0 / 5.0)) * math.tan(math.radians(35.0))

    # L10
    w10 = math.sqrt(3.0 * G_ACCEL / 1.50)
    wc10 = (0.50 * 8.00 * 1.20) / ((1.0 / 3.0) * 4.00 * 1.20**2 + 0.50 * 1.20**2)
    io10_loss = (1.0 / 3.0) * 3.60 * 1.20**2
    itot10_loss = io10_loss + 0.800 * 0.800**2
    w10_loss = (0.800 * 7.00 * 0.800) / itot10_loss
    dt10_loss = 0.5 * 0.800 * 7.00**2 - 0.5 * itot10_loss * w10_loss**2

    # L11
    m11 = 0.0450 * 120.0 * 2.50
    ixz11 = 2.0 * 0.50 * 0.25**2 * math.sin(math.radians(30.0)) * math.cos(math.radians(30.0))
    rb11 = (ixz11 * 40.0**2) / 0.80
    lam11_dz = 6.00 * math.sqrt((2.00 - 1.20) * (3.60 - 2.00) / (1.20 * 3.60))

    # L12
    wn12 = math.sqrt(1600.0 / 4.00)
    z12 = 32.0 / (2.0 * math.sqrt(4.00 * 1600.0))
    wd12 = wn12 * math.sqrt(1.0 - z12**2)
    del12 = 0.25 * math.log(18.0 / 4.50)
    zeta12 = del12 / math.sqrt(4.0 * math.pi**2 + del12**2)
    x2_12_coulomb = 60.0 - 2.0 * (4.0 * 0.0800 * 4.00 * G_ACCEL / 800.0) * 1000.0

    # L13
    dy02, dy06 = traces["DY02"], traces["DY06"]
    acor_dy02 = 2.0 * float(dy02["angular_vel_rad_s"]) * float(dy02["radial_vel_m_s"])
    x3_dy06 = eval_x3_trace(dy06)

    # L14
    r14 = 30.0 / math.sqrt(8000.0 / 20.0)
    x14 = ((60.0 / 8000.0) / math.sqrt((1.0 - r14**2) ** 2 + (2.0 * 0.15 * r14) ** 2)) * 1000.0
    tr14 = math.sqrt(1.0 + (2.0 * 0.12 * 2.50) ** 2) / math.sqrt(
        (1.0 - 2.50**2) ** 2 + (2.0 * 0.12 * 2.50) ** 2
    )

    # L15 (project rehearsal)
    r1m = eval_rotor_candidate(reh["R_DYN_1"])

    # L16
    w0_15 = (0.60 * 10.0 * 1.20) / ((1.0 / 3.0) * 3.00 * 1.20**2 + 0.60 * 1.20**2)
    r15 = 60.0 / math.sqrt(12000.0 / 30.0)
    tr15 = math.sqrt(1.0 + (2.0 * 0.15 * r15) ** 2) / math.sqrt(
        (1.0 - r15**2) ** 2 + (2.0 * 0.15 * r15) ** 2
    )
    ft15 = (0.0150 * 60.0**2) * tr15

    # L17
    r_m1_30 = 30.0 / math.sqrt(8000.0 / 20.0)
    x_m1_30 = ((50.0 / 8000.0) / math.sqrt((1.0 - r_m1_30**2) ** 2 + (2.0 * 0.15 * r_m1_30) ** 2)) * 1000.0
    r_m2_30 = 30.0 / math.sqrt(9000.0 / 20.0)
    x_m2_30 = ((50.0 / 9000.0) / math.sqrt((1.0 - r_m2_30**2) ** 2 + (2.0 * 0.10 * r_m2_30) ** 2)) * 1000.0

    return {
        f"{CID}-1:vdv-rectilinear": (v1, "m/s"),
        f"{CID}-1:path-total-accel": (a1, "m/s^2"),
        f"{CID}-1:quadratic-drag-stopping-distance": (s_drag1, "m"),
        f"{CID}-2:polar-radial-accel": (ar2, "m/s^2"),
        f"{CID}-2:polar-transverse-accel": (at2, "m/s^2"),
        f"{CID}-2:compound-pulley-accel-ratio": (aa2_compound, "m/s^2"),
        f"{CID}-3:banked-curve-speed": (v3, "m/s"),
        f"{CID}-3:slotted-arm-normal": (n3, "N"),
        f"{CID}-3:banked-curve-vmax-friction": (vmax3, "m/s"),
        f"{CID}-4:spring-incline-compression": (d4, "m"),
        f"{CID}-4:hoist-motor-power": (pin4, "kW"),
        f"{CID}-4:potential-well-small-omega": (w0_4, "rad/s"),
        f"{CID}-5:oblique-impact-speed": (va5_p, "m/s"),
        f"{CID}-5:angular-momentum-orbit": (v2_5, "m/s"),
        f"{CID}-5:rocket-tsiolkovsky-dv": (dv5_rocket, "m/s"),
        f"{CID}-6:slider-crank-omega": (wbc6, "rad/s"),
        f"{CID}-6:ic-wheel-top-speed": (vg6, "m/s"),
        f"{CID}-6:ic-vector-distance": (rbi6, "m"),
        f"{CID}-7:coriolis-magnitude": (ac7, "m/s^2"),
        f"{CID}-7:rolling-wheel-top-accel": (at7, "m/s^2"),
        f"{CID}-7:curved-slot-rotating-accel": (acurv7, "m/s^2"),
        f"{CID}-8:composite-pendulum-inertia": (io8, "kg*m^2"),
        f"{CID}-8:disk-with-cutout-inertia": (ih8, "kg*m^2"),
        f"{CID}-8:principal-inertia-max": (imax8, "kg*m^2"),
        f"{CID}-9:rolling-incline-accel": (ag9, "m/s^2"),
        f"{CID}-9:rod-release-pin-force": (oy9, "N"),
        f"{CID}-9:rolling-min-static-friction": (mus9_min, ""),
        f"{CID}-10:hinged-rod-swing-omega": (w10, "rad/s"),
        f"{CID}-10:eccentric-bar-impact-omega": (wc10, "rad/s"),
        f"{CID}-10:eccentric-impact-ke-loss": (dt10_loss, "J"),
        f"{CID}-11:gyro-steady-precession-moment": (m11, "N*m"),
        f"{CID}-11:dynamic-unbalance-reaction": (rb11, "N"),
        f"{CID}-11:dzhanibekov-growth-rate": (lam11_dz, ""),
        f"{CID}-12:damped-natural-freq": (wd12, "rad/s"),
        f"{CID}-12:log-decrement-zeta": (zeta12, ""),
        f"{CID}-12:coulomb-decay-peak-x2": (x2_12_coulomb, "mm"),
        f"{CID}-13:dy02-coriolis": (acor_dy02, "m/s^2"),
        f"{CID}-13:dy06-x3-mm": (x3_dy06, "mm"),
        f"{CID}-14:forced-amplitude-mm": (x14, "mm"),
        f"{CID}-14:transmissibility-ratio": (tr14, ""),
        f"{CID}-project-guide:rehearsal-r1-inertia": (r1m["io"], "kg*m^2"),
        f"{CID}-project-guide:rehearsal-r1-tr": (r1m["tr"], ""),
        f"{CID}-15:synth-impact-post-omega": (w0_15, "rad/s"),
        f"{CID}-15:synth-isolator-force": (ft15, "N"),
        f"{CID}-16:discrim-m1-amp": (x_m1_30, "mm"),
        f"{CID}-16:discrim-delta-amp": (abs(x_m1_30 - x_m2_30), "mm"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/dynamics-motion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/rotor-isolator-rehearsal.csv")}

    fnet4v = 4.00 * G_ACCEL * (math.sin(math.radians(35.0)) - 0.150 * math.cos(math.radians(35.0)))
    d4v = (fnet4v + math.sqrt(fnet4v**2 + 2.0 * 1200.0 * fnet4v * 1.50)) / 1200.0
    van5v = 8.00 * math.cos(math.radians(35.0))
    vat5v = 8.00 * math.sin(math.radians(35.0))
    vbn5v_p = (1.50 * van5v * (1.0 + 0.800)) / 4.00
    van5v_p = vbn5v_p - 0.800 * van5v
    mh8v = 10.0 * (0.15 / 0.50) ** 2
    ixz11v = 2.0 * 0.60 * 0.20**2 * math.sin(math.radians(35.0)) * math.cos(math.radians(35.0))
    wn12v = math.sqrt(2000.0 / 5.00)
    z12v = 60.0 / (2.0 * math.sqrt(5.00 * 2000.0))
    del12v = 0.20 * math.log(24.0 / 3.00)
    dy01, dy06 = traces["DY01"], traces["DY06"]
    r14v = 36.0 / math.sqrt(10000.0 / 25.0)
    r2m = eval_rotor_candidate(reh["R_DYN_2"])
    r15v = 50.0 / math.sqrt(10000.0 / 25.0)
    tr15v = math.sqrt(1.0 + (2.0 * 0.12 * r15v) ** 2) / math.sqrt(
        (1.0 - r15v**2) ** 2 + (2.0 * 0.12 * r15v) ** 2
    )
    r_m1_35 = 35.0 / math.sqrt(8000.0 / 20.0)
    x_m1_35 = ((50.0 / 8000.0) / math.sqrt((1.0 - r_m1_35**2) ** 2 + (2.0 * 0.15 * r_m1_35) ** 2)) * 1000.0
    r_m2_35 = 35.0 / math.sqrt(9000.0 / 20.0)
    x_m2_35 = ((50.0 / 9000.0) / math.sqrt((1.0 - r_m2_35**2) ** 2 + (2.0 * 0.10 * r_m2_35) ** 2)) * 1000.0

    return {
        (f"{CID}-1:vdv-rectilinear", "v-02"): (
            math.sqrt(3.0**2 + 2.0 * (8.0 * 4.0 - 0.60 * 4.0**2)),
            "m/s",
        ),
        (f"{CID}-1:path-total-accel", "a-02"): (
            math.sqrt(3.00**2 + (10.0**2 / 25.0) ** 2),
            "m/s^2",
        ),
        (f"{CID}-2:polar-radial-accel", "ar-02"): (3.00 - 1.20 * 2.50**2, "m/s^2"),
        (f"{CID}-2:polar-transverse-accel", "at-02"): (1.20 * 1.50 + 2.0 * 2.00 * 2.50, "m/s^2"),
        (f"{CID}-3:banked-curve-speed", "v-02"): (
            math.sqrt(85.0 * G_ACCEL * math.tan(math.radians(18.0))),
            "m/s",
        ),
        (f"{CID}-3:slotted-arm-normal", "n-02"): (2.00 * (2.0 * 1.80 * 3.50), "N"),
        (f"{CID}-4:spring-incline-compression", "d-02"): (d4v, "m"),
        (f"{CID}-4:hoist-motor-power", "p-02"): (
            (650.0 * (G_ACCEL + 1.50) * 4.00 / 0.80) / 1000.0,
            "kW",
        ),
        (f"{CID}-5:oblique-impact-speed", "va-02"): (math.sqrt(van5v_p**2 + vat5v**2), "m/s"),
        (f"{CID}-5:angular-momentum-orbit", "v2-02"): (1.80 * (1.20 / 0.40), "m/s"),
        (f"{CID}-6:slider-crank-omega", "w-02"): (
            (10.0 * 0.250) / (0.600 * math.cos(math.radians(25.0))),
            "rad/s",
        ),
        (f"{CID}-6:ic-wheel-top-speed", "vg-02"): ((2.80 / (0.50 + 0.20)) * 0.50, "m/s"),
        (f"{CID}-7:coriolis-magnitude", "ac-02"): (
            math.sqrt((3.00 - 4.00**2 * 0.50) ** 2 + (2.0 * 4.00 * 1.50) ** 2),
            "m/s^2",
        ),
        (f"{CID}-7:rolling-wheel-top-accel", "at-02"): (
            math.sqrt((2.0 * 2.00) ** 2 + (1.50**2 / 0.25) ** 2),
            "m/s^2",
        ),
        (f"{CID}-8:composite-pendulum-inertia", "io-02"): (
            (1.0 / 3.0) * 2.40 * 1.00**2 + 0.5 * 5.00 * 0.25**2 + 5.00 * 1.00**2,
            "kg*m^2",
        ),
        (f"{CID}-8:disk-with-cutout-inertia", "ih-02"): (
            0.5 * 10.0 * 0.50**2 - mh8v * (0.5 * 0.15**2 + 0.25**2),
            "kg*m^2",
        ),
        (f"{CID}-9:rolling-incline-accel", "ag-02"): (
            0.5 * G_ACCEL * math.sin(math.radians(30.0)),
            "m/s^2",
        ),
        (f"{CID}-9:rod-release-pin-force", "oy-02"): (0.25 * 8.00 * G_ACCEL, "N"),
        (f"{CID}-10:hinged-rod-swing-omega", "w-02"): (math.sqrt(3.0 * G_ACCEL / 0.90), "rad/s"),
        (f"{CID}-10:eccentric-bar-impact-omega", "wc-02"): (
            (0.40 * 7.50 * 1.00) / ((1.0 / 3.0) * 3.00 * 1.00**2 + 0.40 * 1.00**2),
            "rad/s",
        ),
        (f"{CID}-11:gyro-steady-precession-moment", "mg-02"): (0.0600 * 90.0 * 3.00, "N*m"),
        (f"{CID}-11:dynamic-unbalance-reaction", "rb-02"): ((ixz11v * 50.0**2) / 0.60, "N"),
        (f"{CID}-12:damped-natural-freq", "wd-02"): (
            wn12v * math.sqrt(1.0 - z12v**2),
            "rad/s",
        ),
        (f"{CID}-12:log-decrement-zeta", "zeta-02"): (
            del12v / math.sqrt(4.0 * math.pi**2 + del12v**2),
            "",
        ),
        (f"{CID}-13:dy02-coriolis", "dy06-coriolis"): (
            2.0 * float(dy06["angular_vel_rad_s"]) * float(dy06["radial_vel_m_s"]),
            "m/s^2",
        ),
        (f"{CID}-13:dy06-x3-mm", "dy01-x3-mm"): (eval_x3_trace(dy01), "mm"),
        (f"{CID}-14:forced-amplitude-mm", "x-02"): (
            ((80.0 / 10000.0) / math.sqrt((1.0 - r14v**2) ** 2 + (2.0 * 0.20 * r14v) ** 2)) * 1000.0,
            "mm",
        ),
        (f"{CID}-14:transmissibility-ratio", "tr-02"): (
            math.sqrt(1.0 + (2.0 * 0.15 * 3.00) ** 2)
            / math.sqrt((1.0 - 3.00**2) ** 2 + (2.0 * 0.15 * 3.00) ** 2),
            "",
        ),
        (f"{CID}-project-guide:rehearsal-r1-inertia", "r2-inertia"): (r2m["io"], "kg*m^2"),
        (f"{CID}-project-guide:rehearsal-r1-tr", "r2-tr"): (r2m["tr"], ""),
        (f"{CID}-15:synth-impact-post-omega", "w0-02"): (
            (0.80 * 9.00 * 1.50) / ((1.0 / 3.0) * 4.00 * 1.50**2 + 0.80 * 1.50**2),
            "rad/s",
        ),
        (f"{CID}-15:synth-isolator-force", "ft-02"): ((0.0120 * 50.0**2) * tr15v, "N"),
        (f"{CID}-16:discrim-m1-amp", "x1-02"): (x_m1_35, "mm"),
        (f"{CID}-16:discrim-delta-amp", "dx-02"): (abs(x_m1_35 - x_m2_35), "mm"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/dynamics-motion-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/rotor-isolator-rehearsal.csv")}

    yp1 = 2.0 * 0.050 * 6.0
    rho1 = (1.0 + yp1**2) ** 1.5 / abs(2.0 * 0.050)
    spd1 = 4.0 * math.sqrt(1.0 + yp1**2)

    r2 = 0.25 + 0.10 * 2.0
    rdot2 = 0.10 * 4.0

    del1_4 = math.sqrt(0.60**2 + 0.80**2) - 0.40
    del2_4 = 0.60 - 0.40

    vrel5 = 5.00 - (-2.00)
    vb_p5 = (3.00 * 5.00 + 2.00 * (-2.00) + 3.00 * 0.600 * vrel5) / 5.00
    va_p5 = vb_p5 - 0.600 * vrel5

    wbar6 = 3.00 / (2.50 * 0.60)

    m1_8, m2_8 = 4.00 * 0.60, 4.00 * 0.80
    mt8 = m1_8 + m2_8
    ycm8 = (m1_8 * 0.30 + m2_8 * 0.60) / mt8
    ig8 = (
        (1.0 / 12.0) * m1_8 * 0.60**2
        + m1_8 * (ycm8 - 0.30) ** 2
        + (1.0 / 12.0) * m2_8 * 0.80**2
        + m2_8 * (0.60 - ycm8) ** 2
    )

    vb10 = math.sqrt((4.0 / 3.0) * G_ACCEL * 1.80)
    wb10 = vb10 / 0.25

    wnt12 = math.sqrt(32.0 / 0.080)
    zt12 = 0.480 / (2.0 * math.sqrt(0.080 * 32.0))

    dy02, dy03, dy04 = traces["DY02"], traces["DY03"], traces["DY04"]

    r14t = 50.0 / math.sqrt(16000.0 / 40.0)
    den14t = math.sqrt((1.0 - r14t**2) ** 2 + (2.0 * 0.10 * r14t) ** 2)

    r1m = eval_rotor_candidate(reh["R_DYN_1"])
    r2m = eval_rotor_candidate(reh["R_DYN_2"])

    io15t = (1.0 / 3.0) * 4.00 * 1.00**2

    r_m2_30 = 30.0 / math.sqrt(9000.0 / 20.0)
    r_m1_30 = 30.0 / math.sqrt(8000.0 / 20.0)

    return {
        f"{CID}-1:nt-curvature-table": {
            "rho": rho1,
            "speed": spd1,
            "a_normal": spd1**2 / rho1,
            "direction": "0",
        },
        f"{CID}-2:polar-pulley-table": {
            "r_val": r2,
            "speed": math.sqrt(rdot2**2 + (r2 * 4.0) ** 2),
            "a_mag": math.sqrt((-r2 * 4.0**2) ** 2 + (2.0 * rdot2 * 4.0) ** 2),
            "coriolis_term": "0",
        },
        f"{CID}-3:nt-polar-kinetics-table": {
            "n_bottom": 4.00 * (G_ACCEL + 7.00**2 / 2.50),
            "n_top": 4.00 * (5.50**2 / 2.50 - G_ACCEL),
            "v_min_top": math.sqrt(G_ACCEL * 2.50),
            "fbd_rule": "0",
        },
        f"{CID}-4:work-energy-table": {
            "delta_1": del1_4,
            "delta_2": del2_4,
            "v2": math.sqrt(2.0 * G_ACCEL * 0.80 + (300.0 / 2.00) * (del1_4**2 - del2_4**2)),
            "path_indep": "0",
        },
        f"{CID}-5:impact-table": {
            "va_prime": va_p5,
            "vb_prime": vb_p5,
            "ke_loss": 0.5 * (3.00 * 2.00 / 5.00) * (vrel5**2) * (1.0 - 0.600**2),
            "momentum_check": "0",
        },
        f"{CID}-6:ic-bar-table": {
            "omega": wbar6,
            "vb": wbar6 * 2.50 * 0.80,
            "vg": wbar6 * 1.25,
            "ic_location": "0",
        },
        f"{CID}-7:rotating-frame-table": {
            "a_r": 0.80 - 3.00**2 * 0.50,
            "a_theta": 0.50 * 4.00 + 2.0 * 3.00 * 1.20,
            "coriolis_mag": 2.0 * 3.00 * 1.20,
            "coriolis_dir": "0",
        },
        f"{CID}-8:inertia-composite-table": {
            "y_cm": ycm8,
            "i_g": ig8,
            "k_g": math.sqrt(ig8 / mt8),
            "parallel_min": "0",
        },
        f"{CID}-9:rolling-slip-table": {
            "a_g_noslip": (5.0 / 7.0) * (35.0 / 5.00),
            "f_req": (2.0 / 7.0) * 35.0,
            "f_max": 0.25 * 5.00 * G_ACCEL,
            "regime": "0",
        },
        f"{CID}-10:energy-impact-table": {
            "v_bottom": vb10,
            "omega_bottom": wb10,
            "t_rot": 0.5 * (0.5 * 6.00 * 0.25**2) * wb10**2,
            "friction_work": "0",
        },
        f"{CID}-11:euler-3d-table": {
            "h_mag": math.sqrt((0.20 * 10.0) ** 2 + (0.50 * 4.0) ** 2 + (0.60 * 2.0) ** 2),
            "t_rot": 0.5 * (0.20 * 10.0**2 + 0.50 * 4.0**2 + 0.60 * 2.0**2),
            "w1_dot": ((0.50 - 0.60) / 0.20) * 4.0 * 2.0,
            "axis_stability": "0",
        },
        f"{CID}-12:sdof-free-table": {
            "omega_n": wnt12,
            "zeta": zt12,
            "t_d": (2.0 * math.pi) / (wnt12 * math.sqrt(1.0 - zt12**2)),
            "damping_regime": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "dy03_keloss": 0.5
            * float(dy03["mass_kg"])
            * float(dy03["impact_v_in_m_s"]) ** 2
            * (1.0 - float(dy03["impact_e"]) ** 2),
            "dy04_keloss_pred": 0.5
            * float(dy04["mass_kg"])
            * float(dy04["impact_v_in_m_s"]) ** 2
            * (1.0 - float(dy04["impact_e"]) ** 2),
            "dy02_x3": eval_x3_trace(dy02),
            "dy04_diag": "0",
        },
        f"{CID}-14:forced-tradeoff-table": {
            "freq_ratio": r14t,
            "x_ss_mm": ((0.0240 / 40.0) * r14t**2 / den14t) * 1000.0,
            "tr_val": math.sqrt(1.0 + (2.0 * 0.10 * r14t) ** 2) / den14t,
            "damping_crossover": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_atip": r1m["atip"],
            "r1_xss": r1m["xss_mm"],
            "r2_r": r2m["r"],
            "r2_xss": r2m["xss_mm"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "rise_h": (0.5 * io15t * 4.50**2) / (4.00 * G_ACCEL),
            "pin_force_bottom": 4.00 * G_ACCEL + 4.00 * 4.50**2 * 0.50,
            "tr_iso": math.sqrt(1.0 + (2.0 * 0.20 * 2.50) ** 2)
            / math.sqrt((1.0 - 2.50**2) ** 2 + (2.0 * 0.20 * 2.50) ** 2),
            "limit_check": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "m2_amp_30": (
                (50.0 / 9000.0)
                / math.sqrt((1.0 - r_m2_30**2) ** 2 + (2.0 * 0.10 * r_m2_30) ** 2)
            )
            * 1000.0,
            "m1_tr_30": math.sqrt(1.0 + (2.0 * 0.15 * r_m1_30) ** 2)
            / math.sqrt((1.0 - r_m1_30**2) ** 2 + (2.0 * 0.15 * r_m1_30) ** 2),
            "m2_tr_30": math.sqrt(1.0 + (2.0 * 0.10 * r_m2_30) ** 2)
            / math.sqrt((1.0 - r_m2_30**2) ** 2 + (2.0 * 0.10 * r_m2_30) ** 2),
            "probe_design": "0",
        },
    }


def test_dynamics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["physics-mechanics", "calculus-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34

    expected_sources = {
        "dynamics-ref-mit-ocw-2-003sc",
        "dynamics-ref-mit-ocw-2-003sc-syllabus",
        "dynamics-ref-mit-ocw-2-003sc-vibration",
        "dynamics-ref-mit-ocw-2-003j-notes",
        "dynamics-ref-mit-ocw-16-07-notes",
        "dynamics-ref-openstax-uphy1-ch10",
        "dynamics-ref-openstax-uphy1-ch11",
        "dynamics-ref-openstax-uphy1-ch15",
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
    for term in ("unreviewed", "formative-only", "certification", "clinical", "crashworthiness"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient dosing|ind/nda|drug commercialization|weapons[- ]grade)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path

    assert {qid for qid, q in BANK.items() if q["type"] == "numeric"} == set(expected_numeric_map())
    assert {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    } == set(expected_variant_map())
    assert {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"} == set(
        expected_di_map()
    )


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_dynamics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_dynamics_variant_items_recompute_and_grade(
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
def test_dynamics_data_interpretation_items_recompute_and_grade(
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


def test_dynamics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == len(set(item["options"])) == 4, qid
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == len(set(item["options"])) == 4, qid
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_dynamics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/dynamics-motion-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"mass-sweep", "stiffness-sweep"}

    for row in traces:
        acor_pred = 2.0 * float(row["angular_vel_rad_s"]) * float(row["radial_vel_m_s"])
        assert acor_pred == pytest.approx(float(row["measured_coriolis_accel_m_s2"]), abs=1e-3)
        keloss_pred = (
            0.5
            * float(row["mass_kg"])
            * float(row["impact_v_in_m_s"]) ** 2
            * (1.0 - float(row["impact_e"]) ** 2)
        )
        if row["evidence_status"] == "impact-loss-mismatch":
            assert abs(float(row["measured_rebound_ke_loss_j"]) - keloss_pred) > 10.0
        else:
            assert float(row["measured_rebound_ke_loss_j"]) == pytest.approx(keloss_pred, abs=1e-2)
        if row["evidence_status"] != "decay-channel-unrecorded":
            assert float(row["measured_x3_mm"]) == pytest.approx(eval_x3_trace(row), abs=2e-3)

    dy05 = next(r for r in traces if r["record_id"] == "DY05")
    assert dy05["measured_x3_mm"] == ""
    assert dy05["evidence_status"] == "decay-channel-unrecorded"

    for row in load_csv("assignments/rotor-isolator-rehearsal.csv"):
        m = eval_rotor_candidate(row)
        passes = (
            m["io"] <= 4.50
            and m["atip"] <= 18.0
            and m["r"] >= 2.00
            and m["tr"] <= 0.350
            and m["xss_mm"] <= 0.800
        )
        assert passes is (row["candidate_id"] == "R_DYN_1")

    project_passing = []
    for row in load_csv("assessment-specs/rotor-isolator-candidates.csv"):
        m = eval_rotor_candidate(row)
        passes = (
            m["io"] <= 4.50
            and m["atip"] <= 18.0
            and m["r"] >= 2.00
            and m["tr"] <= 0.350
            and m["xss_mm"] <= 0.800
        )
        if row["candidate_id"] == "P_D2":
            assert m["io"] <= 4.50 and m["atip"] <= 18.0 and m["r"] >= 2.00 and m["xss_mm"] <= 0.800
            assert m["tr"] > 0.350
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_D1", "P_D4"]

    guide = (COURSE / "assignments/rotor-isolator-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4"):
        assert cid in guide
    assert "0.6940" in guide


def test_dynamics_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:kinetics-vibration-trace-audit-structured",
            f"{CID}-16:mechanical-identifiability-audit-structured",
        ),
    )
