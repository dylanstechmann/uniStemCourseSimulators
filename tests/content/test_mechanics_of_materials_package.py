"""Mechanics of Materials 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/mechanics-of-materials"
CID = "mechanics-of-materials"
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

NU_SHARED = 0.30


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_lab_row(row: dict[str, str]) -> dict[str, float]:
    ro = float(row["outer_radius_mm"]) * 1e-3
    ri = float(row["inner_radius_mm"]) * 1e-3
    length_m = float(row["length_m"])
    k_factor = float(row["k_factor"])
    e_gpa = float(row["modulus_gpa"])
    nu = float(row["poisson_ratio"])
    moi = (math.pi / 4.0) * (ro**4 - ri**4)
    pcr_kn = (math.pi**2 * (e_gpa * 1e9) * moi) / ((k_factor * length_m) ** 2) / 1e3
    out: dict[str, float] = {"pcr_kn": pcr_kn}
    if row["eps_45_ustrain"]:
        e0 = float(row["eps_0_ustrain"]) * 1e-6
        e45 = float(row["eps_45_ustrain"]) * 1e-6
        e90 = float(row["eps_90_ustrain"]) * 1e-6
        gxy = 2.0 * e45 - (e0 + e90)
        e_avg = 0.5 * (e0 + e90)
        rad = math.sqrt((0.5 * (e0 - e90)) ** 2 + (0.5 * gxy) ** 2)
        e1 = e_avg + rad
        e2 = e_avg - rad
        s1_mpa = (e_gpa * 1e3) / (1.0 - nu**2) * (e1 + nu * e2)
        out["gamma_ustrain"] = gxy * 1e6
        out["sigma1_mpa"] = s1_mpa
    return out


def eval_struct_row(row: dict[str, str]) -> dict[str, float]:
    ro = float(row["outer_radius_mm"]) * 1e-3
    t = float(row["wall_thickness_mm"]) * 1e-3
    ri = ro - t
    rm = ro - 0.5 * t
    length_m = float(row["length_m"])
    k_factor = float(row["k_factor"])
    e_pa = float(row["modulus_gpa"]) * 1e9
    sy = float(row["yield_strength_mpa"])
    p_mpa = float(row["pressure_mpa"])
    p_kw = float(row["power_kw"])
    omega = float(row["omega_rad_s"])
    m_knm = float(row["moment_knm"])
    fc_kn = float(row["axial_comp_kn"])
    area = math.pi * (ro**2 - ri**2)
    moi = (math.pi / 4.0) * (ro**4 - ri**4)
    polar_j = 2.0 * moi
    g_pa = e_pa / (2.0 * (1.0 + NU_SHARED))
    torque = (p_kw * 1e3) / omega
    tau_mpa = (torque * ro) / polar_j / 1e6
    sig_theta = (p_mpa * rm) / t
    sig_xp = (p_mpa * rm) / (2.0 * t)
    sig_x = sig_xp - (fc_kn * 1e3) / area / 1e6 - (m_knm * 1e3 * ro) / moi / 1e6
    sig_vm = math.sqrt(sig_x**2 - sig_x * sig_theta + sig_theta**2 + 3.0 * tau_mpa**2)
    s_avg = 0.5 * (sig_x + sig_theta)
    r_mohr = math.sqrt((0.5 * (sig_x - sig_theta)) ** 2 + tau_mpa**2)
    s1, s2 = s_avg + r_mohr, s_avg - r_mohr
    s_tresca = max(abs(s1 - s2), abs(s1), abs(s2))
    return {
        "sf_vm": sy / sig_vm,
        "sf_tresca": sy / s_tresca,
        "phi_rad": (torque * length_m) / (g_pa * polar_j),
        "pcr_kn": (math.pi**2 * e_pa * moi) / ((k_factor * length_m) ** 2) / 1e3,
        "sf_buck": ((math.pi**2 * e_pa * moi) / ((k_factor * length_m) ** 2) / 1e3) / fc_kn,
        "rm_t": rm / t,
        "sig_vm": sig_vm,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/strain-rosette-buckling-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/shaft-beam-pressure-rehearsal.csv")}
    cand = {r["candidate_id"]: r for r in load_csv("assessment-specs/shaft-beam-pressure-candidates.csv")}

    # L1
    a1 = math.pi * 24.0**2 / 4.0
    eps1_ax = (38.0e3 / a1) / 70.0e3
    dd1 = 0.33 * eps1_ax * 24.0
    k1 = 210.0 / (3.0 * (1.0 - 2.0 * 0.28))
    lam1_w6 = (180.0 * 0.30) / ((1.0 + 0.30) * (1.0 - 2.0 * 0.30))

    # L2
    delta2 = (120.0e3 * 800.0) / (200.0e3 * 600.0) + (70.0e3 * 1200.0) / (200.0e3 * 400.0)
    free_exp2 = (12.0e-6 * 0.60 + 19.0e-6 * 0.40) * 65.0
    comp2 = 0.60 / (200.0e9 * 800.0e-6) + 0.40 / (100.0e9 * 1000.0e-6)
    f2_th = free_exp2 / comp2
    sig2_brass = (f2_th / 1000.0e-6) / 1e6
    delta2_frustum = (4.0 * 85.0e3 * 1400.0) / (math.pi * 70.0e3 * 40.0 * 20.0)

    # L3
    omega3 = 2.0 * math.pi * (1500.0 / 60.0)
    t3 = 220.0e3 / omega3
    j3 = (math.pi / 2.0) * (40.0e-3**4 - 28.0e-3**4)
    phi3 = (t3 * 2.40) / (77.0e9 * j3)
    tau3_bredt = (6.40e3 / (2.0 * (0.120 * 0.080) * 0.004)) / 1e6
    am3_w6 = 0.100 * 0.060
    phi3_bredt = (1.20e3 * 1.80 * (2.0 * 0.100 / 0.0040 + 2.0 * 0.060 / 0.0025)) / (
        4.0 * 26.0e9 * am3_w6**2
    )

    # L4
    af4, aw4 = 160.0 * 20.0, 20.0 * 140.0
    yc4 = (af4 * 150.0 + aw4 * 70.0) / (af4 + aw4)
    i4_t = (160.0 * 20.0**3 / 12.0 + af4 * (150.0 - yc4) ** 2) + (
        20.0 * 140.0**3 / 12.0 + aw4 * (70.0 - yc4) ** 2
    )
    sig4_t = (28.0e6 * yc4) / i4_t
    rb4 = (12.0 * 8.0 * 4.0 + 20.0 * 8.0) / 6.0
    ra4 = (12.0 * 8.0 + 20.0) - rb4
    x4_peak = ra4 / 12.0
    m4_max = ra4 * x4_peak - 0.5 * 12.0 * x4_peak**2
    af4_p, aw4_p = 160.0 * 20.0, 20.0 * 180.0
    ypna4 = (0.5 * (af4_p + aw4_p)) / 20.0
    z4_p = (
        (20.0 * ypna4) * (ypna4 / 2.0)
        + (20.0 * (180.0 - ypna4)) * ((180.0 - ypna4) / 2.0)
        + af4_p * (180.0 - ypna4 + 10.0)
    )
    mp4_knm = (250.0 * z4_p) / 1e6

    # L5
    hw5 = 300.0 - 32.0
    i5 = (10.0 * hw5**3) / 12.0 + 2.0 * (150.0 * 16.0**3 / 12.0 + (150.0 * 16.0) * 142.0**2)
    q5 = (150.0 * 16.0) * 142.0 + (10.0 * (hw5 / 2.0)) * (hw5 / 4.0)
    tau5 = (180.0e3 * q5) / (i5 * 10.0)
    i5_box = 2.0 * (20.0 * 200.0**3 / 12.0) + 2.0 * (180.0 * 20.0**3 / 12.0 + (180.0 * 20.0) * 110.0**2)
    q5_flow = (64.0e3 * 180.0 * 20.0 * 110.0) / i5_box
    s5_bolt = (2.0 * 9.0e3) / q5_flow
    iz5_ch = (6.0 * 180.0**3) / 12.0 + 2.0 * (90.0 * 6.0) * (90.0**2)
    e5_sc = (90.0**2 * 180.0**2 * 6.0) / (4.0 * iz5_ch)

    # L6
    n6 = 210.0 / 70.0
    a6_1, a6_2t = 80.0 * 40.0, (n6 * 80.0) * 60.0
    ybar6 = (a6_1 * 80.0 + a6_2t * 30.0) / (a6_1 + a6_2t)
    i6_tr = (80.0 * 40.0**3 / 12.0 + a6_1 * (80.0 - ybar6) ** 2) + (
        (n6 * 80.0) * 60.0**3 / 12.0 + a6_2t * (30.0 - ybar6) ** 2
    )
    sig6_steel = n6 * (18.0e6 * ybar6 / i6_tr)
    mz6 = 12.0e6 * math.cos(math.radians(25.0))
    my6 = 12.0e6 * math.sin(math.radians(25.0))
    iz6 = (80.0 * 160.0**3) / 12.0
    iy6 = (160.0 * 80.0**3) / 12.0
    sig6_skew = mz6 * 80.0 / iz6 + my6 * 40.0 / iy6
    beta6_na = math.degrees(
        math.atan(((60.0 * 120.0**3 / 12.0) / (120.0 * 60.0**3 / 12.0)) * math.tan(math.radians(20.0)))
    )

    # L7
    dv7 = (
        (math.pi * 450.0e-3**2 * 2.50)
        * (3.20e6 * 450.0e-3 / (200.0e9 * 9.0e-3))
        * (2.5 - 2.0 * 0.30)
        * 1e3
    )
    a7 = math.pi * (82.5**2 - 77.5**2)
    j7 = (math.pi / 2.0) * (82.5**4 - 77.5**4)
    sx7 = (4.0 * 80.0) / (2.0 * 5.0) - (60.0e3 / a7)
    sy7 = (4.0 * 80.0) / 5.0
    tau7 = (7.50e6 * 82.5) / j7
    tmax7 = math.sqrt((0.5 * (sx7 - sy7)) ** 2 + tau7**2)
    sig7_lame = 24.0 * (125.0**2 + 100.0**2) / (125.0**2 - 100.0**2)

    # L8
    s1_8 = 0.5 * (85.0 - 35.0) + math.sqrt((0.5 * (85.0 + 35.0)) ** 2 + 45.0**2)
    sx8_rot = 0.5 * (90.0 + 20.0) + 0.5 * (90.0 - 20.0) * math.cos(math.radians(60.0)) + (-40.0) * math.sin(math.radians(60.0))
    thp8_deg = 0.5 * math.degrees(math.atan2(2.0 * 45.0, 140.0 - 20.0))

    # L9
    g9 = 2.0 * 580.0 - (420.0 - 140.0)
    e9_1 = 0.5 * (420.0 - 140.0) + math.sqrt((0.5 * (420.0 + 140.0)) ** 2 + (0.5 * g9) ** 2)
    ex9, ey9, g9d = 360.0, (2.0 * (120.0 - 240.0) - 360.0) / 3.0, (2.0 / math.sqrt(3.0)) * (120.0 + 240.0)
    e9d_1 = 0.5 * (ex9 + ey9) + math.sqrt((0.5 * (ex9 - ey9)) ** 2 + (0.5 * g9d) ** 2)
    e9d_2 = 0.5 * (ex9 + ey9) - math.sqrt((0.5 * (ex9 - ey9)) ** 2 + (0.5 * g9d) ** 2)
    s9d_1 = (72.0e3 / (1.0 - 0.33**2)) * (e9d_1 + 0.33 * e9d_2) * 1e-6
    ez9_mag = abs(-(0.33 / (1.0 - 0.33)) * (540.0 + 160.0))

    # L10 & L11 & L12
    v10_beam = (18.0e3 * 3600.0**3) / (48.0 * 200.0e3 * 45.0e6)
    v10_cant = (4.0 * 2500.0**4) / (8.0 * 70.0e3 * 18.0e6)
    v10_partial = (41.0 / 384.0) * (8.0 * 4.0**4 / 12.0e3) * 1e3
    u11_ax = (180.0e3**2 * 1.60) / (2.0 * 200.0e9 * 1.2e-3)
    r11_prop = (3.0 / 8.0) * 12.0 * 4.0
    r11_fix = 20.0 * 9.0 * (3.0 + 3.0) / 64.0
    v11_stepped = (3.0 / 16.0) * (20.0 * 3.0**3 / 12.0e3) * 1e3
    i12 = (math.pi / 4.0) * (40.0**4 - 30.0**4)
    a12 = math.pi * (40.0**2 - 30.0**2)
    pcr12 = (math.pi**2 * 200.0e3 * i12) / (3200.0**2) / 1e3
    r12sq = i12 / a12
    sig12_sec = (120.0e3 / a12) * (
        1.0 + ((8.0 * 40.0) / r12sq) / math.cos(1600.0 * math.sqrt(120.0e3 / (200.0e3 * i12)))
    )
    sig12_johnson = 320.0 * (1.0 - (320.0 * 75.0**2) / (4.0 * math.pi**2 * 200.0e3))

    # L13..L17
    mm01_out = eval_lab_row(traces["MM01"])
    mm02_out = eval_lab_row(traces["MM02"])
    vm14 = math.sqrt(180.0**2 - 180.0 * (-90.0) + (-90.0) ** 2 + 3.0 * 75.0**2)
    n14_goodman = 1.0 / (140.0 / 240.0 + 80.0 / 520.0)
    r1_out = eval_struct_row(reh["R_STRUCT_1"])
    r2_out = eval_struct_row(reh["R_STRUCT_2"])
    pm1_out = eval_struct_row(cand["P_M1"])
    pm2_out = eval_struct_row(cand["P_M2"])
    j17 = (math.pi / 2.0) * (40.0**4 - 36.0**4)
    t17 = (77.0e3 * j17 * 0.018) / 1500.0 / 1e6
    v17_q = 15.0 * (11.0 / 16.0)

    return {
        f"{CID}-1:uniaxial-strain-lateral": (dd1, "mm"),
        f"{CID}-1:shear-bulk-modulus": (k1, ""),
        f"{CID}-1:lame-first-parameter": (lam1_w6, ""),
        f"{CID}-2:stepped-bar-elongation": (delta2, "mm"),
        f"{CID}-2:thermal-constrained-stress": (sig2_brass, "MPa"),
        f"{CID}-2:tapered-frustum-elongation": (delta2_frustum, "mm"),
        f"{CID}-3:hollow-shaft-twist": (phi3, "rad"),
        f"{CID}-3:bredt-box-shear": (tau3_bredt, "MPa"),
        f"{CID}-3:bredt-closed-tube-twist": (phi3_bredt, "rad"),
        f"{CID}-4:t-beam-bending-stress": (sig4_t, "MPa"),
        f"{CID}-4:overhanging-beam-mmax": (m4_max, ""),
        f"{CID}-4:t-beam-plastic-moment": (mp4_knm, "kN·m"),
        f"{CID}-5:ibeam-web-shear": (tau5, "MPa"),
        f"{CID}-5:builtup-bolt-spacing": (s5_bolt, "mm"),
        f"{CID}-5:c-channel-shear-center-distance": (e5_sc, "mm"),
        f"{CID}-6:composite-beam-stress": (sig6_steel, "MPa"),
        f"{CID}-6:skew-bending-peak": (sig6_skew, "MPa"),
        f"{CID}-6:unsymmetric-neutral-axis-angle": (beta6_na, ""),
        f"{CID}-7:cylinder-volume-expansion": (dv7, "L"),
        f"{CID}-7:combined-pipe-shear-normal": (tmax7, "MPa"),
        f"{CID}-7:lame-thick-wall-inner-hoop": (sig7_lame, "MPa"),
        f"{CID}-8:mohr-principal-sigma1": (s1_8, "MPa"),
        f"{CID}-8:plane-stress-rotated-normal": (sx8_rot, "MPa"),
        f"{CID}-8:principal-plane-angle-deg": (thp8_deg, ""),
        f"{CID}-9:rect-rosette-gamma": (e9_1, ""),
        f"{CID}-9:delta-rosette-stress1": (s9d_1, "MPa"),
        f"{CID}-9:plane-stress-out-of-plane-strain": (ez9_mag, ""),
        f"{CID}-10:simply-supported-midspan": (v10_beam, "mm"),
        f"{CID}-10:cantilever-udl-tip": (v10_cant, "mm"),
        f"{CID}-10:macaulay-partial-udl-deflection": (v10_partial, "mm"),
        f"{CID}-11:axial-strain-energy": (u11_ax, "J"),
        f"{CID}-11:propped-cantilever-udl": (r11_prop, "kN"),
        f"{CID}-11:fixed-fixed-reaction-a": (r11_fix, "kN"),
        f"{CID}-11:castigliano-stepped-cantilever": (v11_stepped, "mm"),
        f"{CID}-12:euler-pinned-tube": (pcr12, "kN"),
        f"{CID}-12:secant-max-stress": (sig12_sec, "MPa"),
        f"{CID}-12:johnson-parabola-critical-stress": (sig12_johnson, "MPa"),
        f"{CID}-13:mm01-euler-pcr": (mm01_out["pcr_kn"], "kN"),
        f"{CID}-13:mm02-sigma1-mpa": (mm02_out["sigma1_mpa"], "MPa"),
        f"{CID}-14:von-mises-3d-2d": (vm14, "MPa"),
        f"{CID}-14:goodman-fatigue-factor": (n14_goodman, ""),
        f"{CID}-project-guide:rehearsal-r1-sf-vm": (r1_out["sf_vm"], ""),
        f"{CID}-project-guide:rehearsal-r1-phi": (r1_out["phi_rad"], "rad"),
        f"{CID}-project-guide:rehearsal-r2-phi": (r2_out["phi_rad"], "rad"),
        f"{CID}-15:synth-pm1-sf-vm": (pm1_out["sf_vm"], ""),
        f"{CID}-15:synth-pm2-phi": (pm2_out["phi_rad"], "rad"),
        f"{CID}-16:discrim-torque-twist": (t17, ""),
        f"{CID}-16:discrim-quarter-span": (v17_q, "mm"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    cand = {r["candidate_id"]: r for r in load_csv("assessment-specs/shaft-beam-pressure-candidates.csv")}
    pm4_out = eval_struct_row(cand["P_M4"])

    dd1v = 0.30 * ((65.0e3 / (math.pi * 20.0**2 / 4.0)) / 200.0e3) * 20.0
    delta2v = (95.0e3 * 1000.0) / (200.0e3 * 500.0) + (55.0e3 * 900.0) / (200.0e3 * 300.0)
    phi3v = ((180.0e3 / (2.0 * math.pi * 20.0)) * 1.80) / (80.0e9 * (math.pi / 2.0) * (35.0e-3**4 - 22.0e-3**4))
    af4v, aw4v = 180.0 * 25.0, 25.0 * 150.0
    yc4v = (af4v * 162.5 + aw4v * 75.0) / (af4v + aw4v)
    i4v = (180.0 * 25.0**3 / 12.0 + af4v * (162.5 - yc4v) ** 2) + (25.0 * 150.0**3 / 12.0 + aw4v * (75.0 - yc4v) ** 2)
    hw5v = 260.0 - 28.0
    i5v = (9.0 * hw5v**3) / 12.0 + 2.0 * (140.0 * 14.0**3 / 12.0 + (140.0 * 14.0) * 123.0**2)
    q5v = (140.0 * 14.0) * 123.0 + (9.0 * (hw5v / 2.0)) * (hw5v / 4.0)
    a6v1, a6v2t = 100.0 * 50.0, 300.0 * 50.0
    y6v = (a6v1 * 75.0 + a6v2t * 25.0) / (a6v1 + a6v2t)
    i6v = (100.0 * 50.0**3 / 12.0 + a6v1 * (75.0 - y6v) ** 2) + (300.0 * 50.0**3 / 12.0 + a6v2t * (25.0 - y6v) ** 2)
    dv7v = (math.pi * 500.0e-3**2 * 3.00) * (2.80e6 * 500.0e-3 / (200.0e9 * 10.0e-3)) * (2.5 - 2.0 * 0.30) * 1e3
    s1_8v = 0.5 * (-20.0 + 60.0) + math.sqrt((0.5 * (-20.0 - 60.0)) ** 2 + (-30.0) ** 2)
    g9v = 2.0 * 310.0 - (-180.0 + 520.0)
    e9v_1 = 0.5 * (-180.0 + 520.0) + math.sqrt((0.5 * (-180.0 - 520.0)) ** 2 + (0.5 * g9v) ** 2)
    i12v = (math.pi / 4.0) * (45.0**4 - 35.0**4)
    j17 = (math.pi / 2.0) * (40.0**4 - 36.0**4)

    return {
        (f"{CID}-1:uniaxial-strain-lateral", "v-02"): (dd1v, "mm"),
        (f"{CID}-2:stepped-bar-elongation", "v-02"): (delta2v, "mm"),
        (f"{CID}-3:hollow-shaft-twist", "v-02"): (phi3v, "rad"),
        (f"{CID}-4:t-beam-bending-stress", "v-02"): (40.0e6 * yc4v / i4v, "MPa"),
        (f"{CID}-5:ibeam-web-shear", "v-02"): ((150.0e3 * q5v) / (i5v * 9.0), "MPa"),
        (f"{CID}-6:composite-beam-stress", "v-02"): (3.0 * (22.0e6 * y6v / i6v), "MPa"),
        (f"{CID}-7:cylinder-volume-expansion", "v-02"): (dv7v, "L"),
        (f"{CID}-8:mohr-principal-sigma1", "v-02"): (s1_8v, "MPa"),
        (f"{CID}-9:rect-rosette-gamma", "v-02"): (e9v_1, ""),
        (f"{CID}-10:simply-supported-midspan", "v-02"): ((24.0e3 * 4200.0**3) / (48.0 * 210.0e3 * 60.0e6), "mm"),
        (f"{CID}-10:cantilever-udl-tip", "v-02"): ((5.0 * 3000.0**4) / (8.0 * 70.0e3 * 24.0e6), "mm"),
        (f"{CID}-11:axial-strain-energy", "v-02"): ((220.0e3**2 * 2.00) / (2.0 * 210.0e9 * 1.5e-3), "J"),
        (f"{CID}-11:propped-cantilever-udl", "v-02"): ((3.0 / 8.0) * 15.0 * 5.0, "kN"),
        (f"{CID}-12:euler-pinned-tube", "v-02"): ((math.pi**2 * 200.0e3 * i12v) / (3600.0**2) / 1e3, "kN"),
        (f"{CID}-14:von-mises-3d-2d", "v-02"): (math.sqrt(210.0**2 - 210.0 * (-60.0) + (-60.0) ** 2 + 3.0 * 80.0**2), "MPa"),
        (f"{CID}-14:goodman-fatigue-factor", "v-02"): (1.0 / (160.0 / 260.0 + 90.0 / 540.0), ""),
        (f"{CID}-15:synth-pm1-sf-vm", "v-02"): (pm4_out["sf_vm"], ""),
        (f"{CID}-16:discrim-torque-twist", "v-02"): ((77.0e3 * j17 * 0.020) / 2000.0 / 1e6, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/strain-rosette-buckling-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/shaft-beam-pressure-rehearsal.csv")}
    cand = {r["candidate_id"]: r for r in load_csv("assessment-specs/shaft-beam-pressure-candidates.csv")}

    # L1..L5
    ex1 = (120.0 - 0.30 * (-60.0 + 40.0)) / 200.0e3 * 1e6
    ev1 = ((1.0 - 2.0 * 0.30) * (120.0 - 60.0 + 40.0)) / 200.0e3 * 1e6
    k2_stiff = (200.0e3 * 500.0) / 500.0 + (110.0e3 * 900.0) / 500.0
    th2_eq = (200.0e3 * 500.0 * 12.0e-6 + 110.0e3 * 900.0 * 17.0e-6) * 40.0
    dl2 = (180.0e3 + th2_eq) / k2_stiff
    fs2 = (200.0e3 * 500.0) * (dl2 / 500.0 - 12.0e-6 * 40.0) / 1e3
    sc2 = (180.0e3 - fs2 * 1e3) / 900.0
    j3_1, j3_2 = math.pi * 60.0**4 / 32.0, math.pi * 40.0**4 / 32.0
    k3_1, k3_2 = j3_1 / 600.0, j3_2 / 900.0
    t3_1 = 4.50 * (k3_1 / (k3_1 + k3_2))
    t3_2 = 4.50 - t3_1
    tau3_max = max((t3_1 * 1e6 * 30.0) / j3_1, (t3_2 * 1e6 * 20.0) / j3_2)
    rb4 = (10.0 * 5.0 * 2.5 + 30.0 * 2.0) / 5.0
    ra4 = 10.0 * 5.0 + 30.0 - rb4
    m4_p = ra4 * 2.0 - 0.5 * 10.0 * 2.0**2
    i5_c = (8.0 * 160.0**3) / 12.0 + 2.0 * (80.0 * 8.0 * 80.0**2)
    q5_c = (80.0 * 8.0) * 80.0

    # L6..L9
    a6, i6 = 200.0 * 300.0, (200.0 * 300.0**3) / 12.0
    r7_a = math.pi * 25.0**2
    r7_i = math.pi * 25.0**4 / 4.0
    r7_j = 2.0 * r7_i
    r8 = math.sqrt(30.0**2 + 25.0**2)
    s8_1, s8_2 = 110.0 + r8, 110.0 - r8
    g9 = 2.0 * 450.0 - (300.0 - 100.0)
    r9 = math.sqrt(200.0**2 + (0.5 * g9) ** 2)
    e9_1, e9_2 = 100.0 + r9, 100.0 - r9

    # L10..L12
    v10_udl = (5.0 * 6.0 * 3000.0**4) / (384.0 * 200.0e3 * 50.0e6)
    v10_pt = (30.0e3 * 3000.0**3) / (48.0 * 200.0e3 * 50.0e6)
    th10 = (30.0e3 * 3000.0**2) / (16.0 * 200.0e3 * 50.0e6) + (6.0 * 3000.0**3) / (24.0 * 200.0e3 * 50.0e6)
    v11_b = (32.0e3 * 1800.0**3) / (3.0 * 200.0e3 * (60.0 * 120.0**3 / 12.0))
    v11_s = (1.2 * 32.0e3 * 1800.0) / (77.0e3 * 7200.0)
    i12 = (math.pi / 4.0) * (40.0**4 - 30.0**4)
    a12 = math.pi * (40.0**2 - 30.0**2)
    r12 = math.sqrt(i12 / a12)
    pcr12 = (math.pi**2 * 200.0e3 * i12) / (3200.0**2) / 1e3

    # L13..L17
    mm03_out = eval_lab_row(traces["MM03"])
    mm04_out = eval_lab_row(traces["MM04"])
    r1_out = eval_struct_row(reh["R_STRUCT_1"])
    r2_out = eval_struct_row(reh["R_STRUCT_2"])
    pm1_out = eval_struct_row(cand["P_M1"])
    pm2_out = eval_struct_row(cand["P_M2"])
    pm3_out = eval_struct_row(cand["P_M3"])
    pm4_out = eval_struct_row(cand["P_M4"])
    j17 = (math.pi / 2.0) * (40.0**4 - 36.0**4)

    return {
        f"{CID}-1:generalized-hooke-table": {
            "eps_x_ustrain": ex1,
            "dilatation_ustrain": ev1,
            "shear_g_gpa": 200.0 / 2.6,
            "incompressible_limit": "1",
        },
        f"{CID}-2:indeterminate-thermal-table": {
            "core_force_kn": fs2,
            "sleeve_stress_mpa": sc2,
            "assembly_elong_mm": dl2,
            "compatibility_rule": "1",
        },
        f"{CID}-3:torsion-indeterminate-table": {
            "left_torque_knm": t3_1,
            "right_torque_knm": t3_2,
            "max_shear_mpa": tau3_max,
            "hollow_efficiency": "0",
        },
        f"{CID}-4:flexure-diagram-table": {
            "reaction_a_kn": ra4,
            "m_max_knm": m4_p,
            "sigma_max_mpa": m4_p * 1e6 * 125.0 / 8.00e7,
            "neutral_axis_rule": "0",
        },
        f"{CID}-5:shear-flow-channel-table": {
            "flange_q_max_n_mm": (40.0e3 * q5_c) / i5_c,
            "shear_center_e_mm": (80.0**2 * 160.0**2 * 8.0) / (4.0 * i5_c),
            "tau_web_max_mpa": (40.0e3 * (q5_c + 8.0 * 80.0 * 40.0)) / (i5_c * 8.0),
            "shear_center_meaning": "1",
        },
        f"{CID}-6:eccentric-kern-table": {
            "sigma_max_comp_mpa": (240.0e3 / a6) + (240.0e3 * 65.0 * 150.0 / i6),
            "sigma_min_fiber_mpa": -(240.0e3 / a6) + (240.0e3 * 65.0 * 150.0 / i6),
            "kern_limit_mm": 300.0 / 6.0,
            "na_shift_effect": "0",
        },
        f"{CID}-7:combined-cantilever-table": {
            "sigma_top_mpa": (35.0e3 / r7_a) + (2.50e3 * 800.0 * 25.0 / r7_i),
            "tau_torsion_mpa": (1.20e6 * 25.0) / r7_j,
            "tau_side_transverse_mpa": (4.0 / 3.0) * (2.50e3 / r7_a),
            "critical_point_loc": "0",
        },
        f"{CID}-8:mohr-3d-abs-shear-table": {
            "sigma1_mpa": s8_1,
            "sigma2_mpa": s8_2,
            "tau_abs_max_mpa": max(s8_1 - s8_2, s8_1, s8_2) / 2.0,
            "inplane_vs_abs": "0",
        },
        f"{CID}-9:strain-rosette-table": {
            "gamma_xy_ustrain": g9,
            "eps2_ustrain": e9_2,
            "sigma1_mpa": (200.0e3 / (1.0 - 0.30**2)) * (e9_1 + 0.30 * e9_2) * 1e-6,
            "out_of_plane_strain": "1",
        },
        f"{CID}-10:superposition-beam-table": {
            "v_udl_mm": v10_udl,
            "v_pt_mm": v10_pt,
            "v_total_mm": v10_udl + v10_pt,
            "end_slope_rad": th10,
            "linearity_req": "0",
        },
        f"{CID}-11:castigliano-shear-bending-table": {
            "v_bend_mm": v11_b,
            "v_shear_mm": v11_s,
            "v_total_mm": v11_b + v11_s,
            "shear_share_pct": (v11_s / (v11_b + v11_s)) * 100.0,
            "slender_limit": "0",
        },
        f"{CID}-12:column-slenderness-table": {
            "radius_gyration_mm": r12,
            "slenderness_pinned": 3200.0 / r12,
            "sigma_cr_pinned_mpa": (pcr12 * 1e3) / a12,
            "pcr_fixed_pinned_kn": (math.pi**2 * 200.0e3 * i12) / ((0.7 * 3200.0) ** 2) / 1e3,
            "elastic_validity": "0",
        },
        f"{CID}-13:lab-reconciliation-table": {
            "mm03_gamma_ustrain": mm03_out["gamma_ustrain"],
            "mm03_sigma1_mpa": mm03_out["sigma1_mpa"],
            "mm04_euler_pcr_kn": mm04_out["pcr_kn"],
            "mm04_discrepancy_pct": abs(24.5 - mm04_out["pcr_kn"]) / mm04_out["pcr_kn"] * 100.0,
            "mm05_status": "0",
        },
        f"{CID}-14:failure-theories-table": {
            "sf_tresca_shear": 320.0 / (2.0 * 140.0),
            "sf_vm_shear": 320.0 / (math.sqrt(3.0) * 140.0),
            "sf_soderberg": 1.0 / (140.0 / 240.0 + 80.0 / 360.0),
            "sf_coulomb_mohr": 1.0 / (90.0 / 200.0 + 260.0 / 650.0),
            "pure_shear_ratio": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_sf_tresca": r1_out["sf_tresca"],
            "r1_sf_buck": r1_out["sf_buck"],
            "r2_rm_over_t": r2_out["rm_t"],
            "r2_sf_buck": r2_out["sf_buck"],
            "r2_verdict": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "pm1_pcr_kn": pm1_out["pcr_kn"],
            "pm2_sf_vm": pm2_out["sf_vm"],
            "pm3_sf_buck": pm3_out["sf_buck"],
            "pm4_sf_tresca": pm4_out["sf_tresca"],
            "pm2_binding_gate": "1",
        },
        f"{CID}-16:model-identifiability-table": {
            "v_mid_m1_mm": (12.0e3 * 3000.0**3) / (48.0 * 4.50e12),
            "theta0_m1_rad": (12.0e3 * 3000.0**2) / (16.0 * 4.50e12),
            "v_quarter_m2_mm": 7.50,
            "shaft_tau_max_mpa": (((77.0e3 * j17 * 0.018) / 1500.0) * 40.0) / j17,
            "breaking_degeneracy": "0",
        },
    }


def test_mechanics_of_materials_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.1", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["statics"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["materials-science"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") >= 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") >= 2
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-8:plane-stress-mohr-3d-shear-audit-structured",
        f"{CID}-14:multiaxial-yield-goodman-fatigue-audit-structured",
    }
    for assess in MANIFEST["assessments"]:
        assert sum(BANK[qid]["points"] for qid in assess["question_ids"]) == assess["points"]
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 18
    assert not list((COURSE / "assessment-specs").glob("*-candidate.json"))

    expected_sources = {
        "mechanics-of-materials-ref-mit-2-001",
        "mechanics-of-materials-ref-mit-2-001-syllabus",
        "mechanics-of-materials-ref-mit-2-001-notes",
        "mechanics-of-materials-ref-mit-2-002",
        "mechanics-of-materials-ref-mit-2-002-syllabus",
        "mechanics-of-materials-ref-mit-2-002-notes",
        "mechanics-of-materials-ref-mit-3-11-syllabus",
        "mechanics-of-materials-ref-mit-1-050-notes",
        "mechanics-of-materials-ref-libretexts-roylance",
        "mechanics-of-materials-ref-openstax-stress-strain",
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
    for term in ("unreviewed", "formative-only", "asme", "aisc"):
        assert term in scope_text

    ctrl_re = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
    forbidden_operational = re.compile(
        r"\b(?:stamp(?:ed|ing) approval|human dosing|clinical trial|phase [123] trial|"
        r"fda approval|ema approval|license-to-build sign-off)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not ctrl_re.search(raw), f"Control character found in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


def test_mechanics_of_materials_recomputed_maps_cover_every_item():
    assert set(expected_numeric_map()) == {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_variant_map()) == {
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_di_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "data_interpretation"
    }


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_mechanics_of_materials_numeric_items_recompute_and_grade(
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
def test_mechanics_of_materials_variant_items_recompute_and_grade(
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
def test_mechanics_of_materials_data_interpretation_items_recompute_and_grade(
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


def test_mechanics_of_materials_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_mechanics_of_materials_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/strain-rosette-buckling-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"torque-sweep", "slender-sweep"}

    for row in traces:
        res = eval_lab_row(row)
        if row["evidence_status"] == "buckling-load-mismatch":
            assert abs(float(row["measured_pcr_kn"]) - res["pcr_kn"]) > 10.0
        else:
            assert float(row["measured_pcr_kn"]) == pytest.approx(res["pcr_kn"], abs=0.02)
        if row["evidence_status"] == "rosette-45-channel-unrecorded":
            assert row["eps_45_ustrain"] == "" and row["measured_sigma1_mpa"] == ""
        else:
            assert float(row["measured_sigma1_mpa"]) == pytest.approx(res["sigma1_mpa"], abs=0.05)

    for row in load_csv("assignments/shaft-beam-pressure-rehearsal.csv"):
        m = eval_struct_row(row)
        passes = (
            m["rm_t"] >= 10.0
            and m["phi_rad"] <= 0.0350
            and m["sf_vm"] >= 1.80
            and m["sf_tresca"] >= 1.60
            and m["sf_buck"] >= 2.20
        )
        assert passes is (row["candidate_id"] == "R_STRUCT_1")

    passing = []
    for row in load_csv("assessment-specs/shaft-beam-pressure-candidates.csv"):
        m = eval_struct_row(row)
        passes = (
            m["rm_t"] >= 10.0
            and m["phi_rad"] <= 0.0350
            and m["sf_vm"] >= 1.80
            and m["sf_tresca"] >= 1.60
            and m["sf_buck"] >= 2.20
        )
        if passes:
            passing.append(row["candidate_id"])
    assert passing == ["P_M1", "P_M4"]

    guide = (COURSE / "assignments/shaft-beam-pressure-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_M1", "P_M2", "P_M3", "P_M4"):
        assert cid in guide
    assert "0.04685" in guide


def test_mechanics_of_materials_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (f"{CID}-1:symbolic-axial-elongation", "(P / A) * (L / E)", "(P * E) / (L * A)"),
        (f"{CID}-4:symbolic-flexure-bending-stress", "M / (I / y)", "(M * I) / y"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-2:graph-axial-load-elongation",
        f"{CID}-10:graph-cantilever-cubic-deflection",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        bad = {
            **{f"{p['id']}_x": str(p["x"] + 100) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + 100) for p in pts},
        }
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_mechanics_of_materials_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-8:plane-stress-mohr-3d-shear-audit-structured",
            f"{CID}-14:multiaxial-yield-goodman-fatigue-audit-structured",
        ),
    )
