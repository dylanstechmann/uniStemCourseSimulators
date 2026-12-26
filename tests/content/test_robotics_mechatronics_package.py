"""Robotics and Mechatronics 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/robotics-mechatronics"
CID = "robotics-mechatronics"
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


def eval_drive_candidate(row: dict[str, str]) -> dict[str, float]:
    l_m = float(row["link_length_m"])
    q2 = float(row["elbow_q2_rad"])
    jm = float(row["motor_inertia_kg_m2"])
    jl = float(row["load_inertia_kg_m2"])
    n_g = float(row["gear_ratio"])
    eta = float(row["gear_efficiency"])
    kt = float(row["kt_nm_per_a"])
    ra = float(row["winding_res_ohm"])
    t_grav = float(row["gravity_torque_nm"])
    t_rms = float(row["rms_load_torque_nm"])
    ddq = float(row["peak_accel_rad_s2"])
    dq = float(row["peak_vel_rad_s"])

    manip = (l_m**2) * abs(math.sin(q2))
    j_refl = jl / (n_g**2)
    gamma_j = j_refl / jm
    tau_m = jm * n_g * ddq + (t_grav + jl * ddq) / (n_g * eta)
    i_rms = t_rms / (n_g * eta * kt)
    p_cu = (i_rms**2) * ra
    v_req = (tau_m / kt) * ra + kt * n_g * dq
    return {
        "manip": manip,
        "j_eff": jm + j_refl,
        "gamma_j": gamma_j,
        "tau_m": tau_m,
        "p_cu": p_cu,
        "v_req": v_req,
    }


def eval_lab_row(row: dict[str, str]) -> dict[str, float]:
    n_g = float(row["gear_ratio"])
    eta = float(row["gear_efficiency"])
    jm = float(row["motor_inertia_kg_m2"])
    jl = float(row["load_inertia_kg_m2"])
    kt = float(row["kt_nm_per_a"])
    ra = float(row["winding_res_ohm"])
    bm = float(row["viscous_damping_nms_per_rad"])
    wm = float(row["motor_omega_rad_s"])
    tl = float(row["load_torque_nm"])
    pp = float(row["ekf_prior_var_m2"])
    qq = float(row["ekf_process_var_m2"])
    rr = float(row["ekf_meas_var_m2"])
    jeff = jm + jl / (n_g**2)
    ipred = (tl / (n_g * eta) + bm * wm) / kt
    p_pred = pp + qq
    k_ekf = p_pred / (p_pred + rr)
    p_post = (1.0 - k_ekf) * p_pred
    return {
        "jeff": jeff,
        "ipred": ipred,
        "loss": (ipred**2) * ra,
        "k_ekf": k_ekf,
        "p_post": p_post,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechatronic-telemetry-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/mechatronic-drive-rehearsal.csv")}

    # L1
    py1 = 0.80 * math.sin(math.pi / 3.0)
    qw1 = math.cos(math.pi / 6.0)
    dqx1 = 0.5 * (0.60 * 1.50 + 0.80 * 3.00)

    # L2
    pax2 = -0.20 + 0.60
    pitch2 = (2.0 * 0.30) / (2.0**2)
    th2 = math.pi / 2.0
    px2 = -(1.0 - math.cos(th2)) * (-0.50)
    py2 = math.sin(th2) * (-0.50)
    pz2 = th2 * 0.30
    pnorm2 = math.sqrt(px2**2 + py2**2 + pz2**2)

    # L3
    x3 = 0.60 * math.cos(math.pi / 6.0) + 0.40 * math.cos(math.pi / 2.0)
    z3 = 0.30 + 0.50 * math.sin(math.pi / 4.0) + 0.40 * math.sin(0.0)
    dshift3 = 0.45 / math.tan(0.0120)

    # L4
    detj4 = 0.50 * 0.40 * abs(math.sin(math.pi / 3.0))
    ydot4 = 0.50 * 1.20 + 0.40 * math.cos(math.pi / 3.0) * (1.20 - 0.50)
    tr4 = 0.60**2 + 2.0 * (0.40**2) + 2.0 * 0.60 * 0.40 * math.cos(math.pi / 6.0)
    det4 = (0.60 * 0.40 * math.sin(math.pi / 6.0)) ** 2
    lam_max4 = 0.5 * (tr4 + math.sqrt(tr4**2 - 4.0 * det4))
    lam_min4 = 0.5 * (tr4 - math.sqrt(tr4**2 - 4.0 * det4))
    kappa4 = math.sqrt(lam_max4 / lam_min4)

    # L5
    dls5 = (0.050 / (0.050**2 + 0.100**2)) * 0.025
    tau1_5 = -0.40 * 20.0 + 0.50 * (-30.0)
    q1dot5 = 0.80 * 0.60 + (1.0 - 0.80**2) * 1.50 + (-0.80 * 0.60) * (-0.50)

    # L6
    m11_6 = 0.040 + 2.0 * (0.25**2) + 0.020 + 1.5 * (0.50**2 + 0.20**2)
    g1_6 = (2.0 * 0.25 + 1.5 * 0.50) * 9.81 * math.cos(0.0) + 1.5 * 0.20 * 9.81 * math.cos(math.pi / 2.0)
    h6 = -2.0 * 0.60 * 0.25 * math.sin(math.pi / 6.0)
    c1_6 = h6 * (2.0 * 2.50 * (-2.00) + (-2.00) ** 2)

    # L7
    nopt7 = math.sqrt(0.180 / 2.00e-4)
    im7 = 18.0 / (30.0 * 0.90 * 0.200)
    pcu7 = (im7**2) * 0.80
    tau_cont7 = 0.280 * math.sqrt(90.0 / 2.50)
    ddq_max7 = tau_cont7 / (2.0 * math.sqrt(1.60e-4 * 0.400))

    # L8
    phi_zoh8 = 50.0 * (1.0 / 200.0) / 2.0
    vel_res8 = (2.0 * math.pi / 4000.0) / 0.0050
    sigma_w8 = (2.0 * math.pi / 10000.0) / (math.sqrt(6.0) * 0.0020)

    # L9
    vmax_c9 = 1.5 * 1.20 / 0.80
    t_trap9 = 2.00 / 1.60 + 1.60 / 3.20
    t_min9 = max(1.875 * 2.40 / 4.00, math.sqrt((10.0 / math.sqrt(3.0)) * 2.40 / 9.00))

    # L10
    kp10 = 15.0**2
    ess10 = 12.0 / 150.0
    zeta_eff10 = 1.0 * math.sqrt(0.45 / 0.75)

    # L11
    f11 = (400.0 * 1200.0) / (400.0 + 1200.0) * 0.030
    kq00_11 = (-0.40) ** 2 * 500.0 + (0.50) ** 2 * 800.0
    zeta_c11 = 60.0 / (2.0 * math.sqrt(2.00 * (500.0 + 2000.0)))

    # L12
    v12 = 0.10 * (8.00 + 6.00) / 2.0
    k12 = 0.0800 / (0.0800 + 0.0200)
    ppost12 = (1.0 - k12) * 0.0800
    pyy12 = 0.030 + (2.00 * 1.50) ** 2 * 0.025 + 0.018

    # L13
    m02 = eval_lab_row(traces["RM02"])
    m06 = eval_lab_row(traces["RM06"])

    # L14
    tau_n25 = 1.50e-4 * 25.0 * 10.0 + (30.0 + 0.250 * 10.0) / (25.0 * 0.90)
    tau_m50 = 1.50e-4 * 50.0 * 10.0 + (30.0 + 0.250 * 10.0) / (50.0 * 0.90)
    v_n50 = (tau_m50 / 0.220) * 0.65 + 0.220 * 50.0 * 4.00

    # L15 (project guide)
    r1 = eval_drive_candidate(reh["R_DRV_1"])

    # L16 (lesson 15)
    tau_s16 = 0.60 * 40.0
    a_q16 = (10.0 / math.sqrt(3.0)) * 1.00 / (0.50**2)

    # L17 (lesson 16)
    i_d1_100 = (0.220 + 100.0 * 2.00e-3) / 0.200
    i_d2_100 = (0.220 + 100.0 * 2.75e-3) / 0.220

    return {
        f"{CID}-1:rodrigues-y-component": (py1, "m"),
        f"{CID}-1:quaternion-scalar-part": (qw1, ""),
        f"{CID}-1:deep-deriv-calc": (dqx1, ""),
        f"{CID}-2:se3-point-map-x": (pax2, "m"),
        f"{CID}-2:screw-helical-pitch": (pitch2, ""),
        f"{CID}-2:deep-deriv-calc": (pnorm2, "m"),
        f"{CID}-3:planar-2r-fk-x": (x3, "m"),
        f"{CID}-3:spatial-3r-z-height": (z3, "m"),
        f"{CID}-3:deep-deriv-calc": (dshift3, "m"),
        f"{CID}-4:planar-2r-manipulability": (detj4, ""),
        f"{CID}-4:planar-tip-vy": (ydot4, "m/s"),
        f"{CID}-4:deep-deriv-calc": (kappa4, ""),
        f"{CID}-5:dls-ik-step": (dls5, "rad"),
        f"{CID}-5:static-torque-joint1": (tau1_5, "N*m"),
        f"{CID}-5:deep-deriv-calc": (q1dot5, "rad/s"),
        f"{CID}-6:inertia-m11": (m11_6, "kg*m^2"),
        f"{CID}-6:gravity-torque-g1": (g1_6, "N*m"),
        f"{CID}-6:deep-deriv-calc": (c1_6, "N*m"),
        f"{CID}-7:optimal-gear-ratio": (nopt7, ""),
        f"{CID}-7:winding-copper-loss": (pcu7, "W"),
        f"{CID}-7:deep-deriv-calc": (ddq_max7, ""),
        f"{CID}-8:zoh-phase-lag": (phi_zoh8, "rad"),
        f"{CID}-8:encoder-velocity-step": (vel_res8, "rad/s"),
        f"{CID}-8:deep-deriv-calc": (sigma_w8, "rad/s"),
        f"{CID}-9:cubic-peak-velocity": (vmax_c9, "rad/s"),
        f"{CID}-9:trapezoidal-total-time": (t_trap9, "s"),
        f"{CID}-9:deep-deriv-calc": (t_min9, "s"),
        f"{CID}-10:computed-torque-kp": (kp10, ""),
        f"{CID}-10:pd-gravity-sag": (ess10, "rad"),
        f"{CID}-10:deep-deriv-calc": (zeta_eff10, ""),
        f"{CID}-11:impedance-contact-force": (f11, "N"),
        f"{CID}-11:joint-stiffness-k11": (kq00_11, ""),
        f"{CID}-11:deep-deriv-calc": (zeta_c11, ""),
        f"{CID}-12:diff-drive-linear-vel": (v12, "m/s"),
        f"{CID}-12:ekf-posterior-variance": (ppost12, ""),
        f"{CID}-12:deep-deriv-calc": (pyy12, ""),
        f"{CID}-13:rm02-reflected-inertia": (m02["jeff"] * 1.0e4, ""),
        f"{CID}-13:rm06-ekf-gain": (m06["k_ekf"], ""),
        f"{CID}-14:coupled-motor-torque": (tau_n25, "N*m"),
        f"{CID}-14:coupled-bus-voltage": (v_n50, "V"),
        f"{CID}-project-guide:rehearsal-r1-manip": (r1["manip"], ""),
        f"{CID}-project-guide:rehearsal-r1-taum": (r1["tau_m"], "N*m"),
        f"{CID}-15:synth-static-tau1": (tau_s16, "N*m"),
        f"{CID}-15:synth-quintic-apeak": (a_q16, ""),
        f"{CID}-16:discrim-d1-current": (i_d1_100, "A"),
        f"{CID}-16:discrim-delta-amp": (abs(i_d2_100 - i_d1_100), "A"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechatronic-telemetry-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/mechatronic-drive-rehearsal.csv")}

    m06 = eval_lab_row(traces["RM06"])
    r2 = eval_drive_candidate(reh["R_DRV_2"])

    return {
        (f"{CID}-1:rodrigues-y-component", "rod-02"): (0.80 * math.sin(math.pi / 2.0), "m"),
        (f"{CID}-2:se3-point-map-x", "se3-02"): (0.10 + 0.50, "m"),
        (f"{CID}-3:planar-2r-fk-x", "fk-02"): (0.70 * math.cos(math.pi / 4.0) + 0.30 * math.cos(math.pi / 2.0), "m"),
        (f"{CID}-4:planar-2r-manipulability", "man-02"): (0.60 * 0.50 * abs(math.sin(math.pi / 4.0)), ""),
        (f"{CID}-5:dls-ik-step", "dls-02"): ((0.040 / (0.040**2 + 0.080**2)) * 0.020, "rad"),
        (f"{CID}-6:inertia-m11", "m11-02"): (0.040 + 2.0 * (0.25**2) + 0.020 + 1.5 * (0.50**2 + 0.20**2 + 2.0 * 0.50 * 0.20), "kg*m^2"),
        (f"{CID}-7:optimal-gear-ratio", "nopt-02"): (math.sqrt(0.320 / 2.00e-4), ""),
        (f"{CID}-8:zoh-phase-lag", "zoh-02"): (60.0 * (1.0 / 250.0) / 2.0, "rad"),
        (f"{CID}-9:cubic-peak-velocity", "cub-02"): (1.5 * 1.60 / 1.00, "rad/s"),
        (f"{CID}-10:computed-torque-kp", "kp-02"): (20.0**2, ""),
        (f"{CID}-11:impedance-contact-force", "imp-02"): ((600.0 * 1200.0) / (600.0 + 1200.0) * 0.030, "N"),
        (f"{CID}-12:diff-drive-linear-vel", "dd-02"): (0.12 * (8.00 + 6.00) / 2.0, "m/s"),
        (f"{CID}-13:rm02-reflected-inertia", "rm06-jeff"): (m06["jeff"] * 1.0e4, ""),
        (f"{CID}-14:coupled-motor-torque", "ctau-02"): (1.50e-4 * 35.0 * 10.0 + (30.0 + 0.250 * 10.0) / (35.0 * 0.90), "N*m"),
        (f"{CID}-project-guide:rehearsal-r1-manip", "r2-manip"): (r2["manip"], ""),
        (f"{CID}-15:synth-static-tau1", "stau-02"): (0.75 * 40.0, "N*m"),
        (f"{CID}-16:discrim-d1-current", "d1-02"): ((0.220 + 80.0 * 2.00e-3) / 0.200, "A"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechatronic-telemetry-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/mechatronic-drive-rehearsal.csv")}

    x3 = 0.60 * math.cos(math.pi / 6.0) + 0.40 * math.cos(math.pi / 2.0)
    y3 = 0.60 * math.sin(math.pi / 6.0) + 0.40 * math.sin(math.pi / 2.0)
    xdot4 = -0.40 * math.sin(math.pi / 3.0) * (1.20 - 0.50)
    m12_6 = 0.020 + 1.5 * (0.20**2)
    c2_6 = 1.5 * 0.50 * 0.20 * math.sin(math.pi / 2.0) * (2.00**2)
    im7 = 18.0 / (30.0 * 0.90 * 0.200)
    vreq7 = im7 * 0.80 + 0.200 * (30.0 * 4.00)
    tau10 = 0.50 * (4.00 + 30.0 * (-0.100) + 225.0 * 0.020) + 0.80 + 6.00
    f11 = (400.0 * 1200.0) / (400.0 + 1200.0) * 0.030
    k12 = 0.0800 / (0.0800 + 0.0200)

    m02 = eval_lab_row(traces["RM02"])
    m04 = eval_lab_row(traces["RM04"])
    m06 = eval_lab_row(traces["RM06"])

    tau_n25 = 1.50e-4 * 25.0 * 10.0 + (30.0 + 0.250 * 10.0) / (25.0 * 0.90)
    r1 = eval_drive_candidate(reh["R_DRV_1"])
    r2 = eval_drive_candidate(reh["R_DRV_2"])

    i16 = 24.0 / (40.0 * 0.90 * 0.250)
    pcu16 = (i16**2) * 0.90
    kv16 = 2.0 * 0.80 * 18.0
    ppost16 = (0.0900 * 0.0300) / (0.0900 + 0.0300)

    return {
        f"{CID}-1:so3-quaternion-table": {
            "rx_coord": 2.0 * math.cos(math.pi / 6.0),
            "quat_angle": 2.0 * math.acos(0.80),
            "gimbal_cause": "0",
        },
        f"{CID}-2:se3-inverse-adjoint-table": {
            "tinv_x": 0.30,
            "ma_x": -0.30 * 10.0,
            "adjoint_power": "0",
        },
        f"{CID}-3:dh-poe-table": {
            "ee_y": y3,
            "radial_reach": math.hypot(x3, y3),
            "poe_order": "0",
        },
        f"{CID}-4:jacobian-singularity-table": {
            "vx_tip": xdot4,
            "max_manip": 0.50 * 0.40,
            "sing_effect": "0",
        },
        f"{CID}-5:statics-nullspace-table": {
            "tau2_val": -0.40 * 20.0,
            "null_z3": 0.60,
            "null_effect": "0",
        },
        f"{CID}-6:dynamics-terms-table": {
            "m12_val": m12_6,
            "c2_centrifugal": c2_6,
            "skew_sym": "0",
        },
        f"{CID}-7:actuator-budget-table": {
            "jeff_1e4": (2.00e-4 + 0.180 / (30.0**2)) * 1.0e4,
            "bus_v": vreq7,
            "reflected_scale": "0",
        },
        f"{CID}-8:sampled-sensor-table": {
            "f_alias": 200.0 - 135.0,
            "comp_alpha": 0.495 / (0.495 + 0.0050),
            "aliasing_fix": "0",
        },
        f"{CID}-9:trajectory-profiles-table": {
            "cubic_a0": 6.0 * 1.20 / (0.80**2),
            "quintic_vmax": 1.875 * 1.20 / 0.80,
            "jerk_step": "0",
        },
        f"{CID}-10:computed-torque-table": {
            "kv_gain": 2.0 * 1.0 * 15.0,
            "tau_cmd": tau10,
            "model_error": "0",
        },
        f"{CID}-11:interaction-control-table": {
            "surf_deflect": f11 / 1200.0,
            "kq_22": (-0.40) ** 2 * 500.0,
            "hybrid_rule": "0",
        },
        f"{CID}-12:ekf-mobile-table": {
            "yaw_rate": 0.10 * (8.00 - 6.00) / 0.50,
            "ekf_xpost": 5.20 + k12 * (5.45 - 5.20),
            "nonholonomic_rule": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "rm02_ipred": m02["ipred"],
            "rm04_ipred": m04["ipred"],
            "rm06_ppost": m06["p_post"],
            "rm04_diag": "0",
        },
        f"{CID}-14:coupled-tradeoff-table": {
            "gamma_25": 0.250 / (25.0**2 * 1.50e-4),
            "pcu_25": ((tau_n25 / 0.220) ** 2) * 0.65,
            "lever_choice": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_gamma": r1["gamma_j"],
            "r1_pcu": r1["p_cu"],
            "r2_pcu": r2["p_cu"],
            "r2_vreq": r2["v_req"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "motor_curr": i16,
            "copper_w": pcu16,
            "kv_ct": kv16,
            "ekf_p": ppost16,
        },
        f"{CID}-16:model-identifiability-table": {
            "d2_i100": (0.220 + 100.0 * 2.75e-3) / 0.220,
            "e1_nis": (0.300**2) / (0.080 + 0.020),
            "ekf_probe": "0",
        },
    }


def test_robotics_mechatronics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "calculus-3",
        "linear-algebra",
        "dynamics",
        "embedded-systems",
        "feedback-control",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["mechanical-design"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert {qid for qid, q in BANK.items() if q["type"] == "symbolic"} == {
        f"{CID}-7:symbolic-reflected-inertia",
        f"{CID}-7:symbolic-motor-speed-torque",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "graph"} == {
        f"{CID}-7:motor-torque-speed-graph",
        f"{CID}-9:trapezoidal-velocity-graph",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-11:impedance-damping-passivity-audit-structured",
        f"{CID}-14:manipulability-torque-saturation-budget-structured",
    }
    assert set(expected_numeric_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "numeric"
    }
    assert set(expected_variant_map()) == {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_di_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "data_interpretation"
    }

    expected_sources = {
        "robotics-mechatronics-ref-mit-212",
        "robotics-mechatronics-ref-mit-212-syllabus",
        "robotics-mechatronics-ref-mit-212-notes",
        "robotics-mechatronics-ref-mit-6832",
        "robotics-mechatronics-ref-mit-6832-readings",
        "robotics-mechatronics-ref-mit-16410",
        "robotics-mechatronics-ref-mit-16410-notes",
        "robotics-mechatronics-ref-mr-foundations",
        "robotics-mechatronics-ref-mr-numerical-ik",
        "robotics-mechatronics-ref-mr-lagrangian",
        "robotics-mechatronics-ref-mr-force-control",
        "robotics-mechatronics-ref-libretexts-mech",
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
    for term in ("unreviewed", "formative-only", "iso 10218", "iso/ts 15066", "certification", "regulatory"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:iso 10218 certified|iso/ts 15066 certified|fda approved|ce certified|"
        r"human dosing|clinical trial|phase [123] trial|safety-plc approved)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv", ".md"}:
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in raw), path
            if path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_robotics_mechatronics_numeric_items_recompute_and_grade(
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
def test_robotics_mechatronics_variant_items_recompute_and_grade(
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
def test_robotics_mechatronics_data_interpretation_items_recompute_and_grade(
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


def test_robotics_mechatronics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert len(set(item["options"])) == len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_robotics_mechatronics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/mechatronic-telemetry-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"gear-sweep", "ekf-sweep"}

    for row in traces:
        m = eval_lab_row(row)
        assert float(row["measured_ekf_gain"]) == pytest.approx(m["k_ekf"], abs=1e-5)
        assert float(row["measured_post_var_m2"]) == pytest.approx(m["p_post"], abs=1e-5)
        if row["evidence_status"] == "motor-current-mismatch":
            assert float(row["measured_current_a"]) > m["ipred"] * 1.35
        else:
            assert float(row["measured_current_a"]) == pytest.approx(m["ipred"], abs=1e-5)
        if row["evidence_status"] == "thermal-channel-unrecorded":
            assert row["measured_i2r_loss_w"] == ""
        else:
            expected_loss = (float(row["measured_current_a"]) ** 2) * float(row["winding_res_ohm"])
            assert float(row["measured_i2r_loss_w"]) == pytest.approx(expected_loss, abs=1e-5)

    for row in load_csv("assignments/mechatronic-drive-rehearsal.csv"):
        m = eval_drive_candidate(row)
        passes = (
            m["manip"] >= 0.140
            and m["gamma_j"] <= 4.00
            and m["tau_m"] <= 2.50
            and m["p_cu"] <= 45.0
            and m["v_req"] <= 48.0
        )
        assert passes is (row["candidate_id"] == "R_DRV_1")

    project_passing = []
    pm2_fails_only_v = False
    for row in load_csv("assessment-specs/mechatronic-drive-candidates.csv"):
        m = eval_drive_candidate(row)
        checks = {
            "manip": m["manip"] >= 0.140,
            "gamma_j": m["gamma_j"] <= 4.00,
            "tau_m": m["tau_m"] <= 2.50,
            "p_cu": m["p_cu"] <= 45.0,
            "v_req": m["v_req"] <= 48.0,
        }
        if all(checks.values()):
            project_passing.append(row["candidate_id"])
        if row["candidate_id"] == "P_M2":
            pm2_fails_only_v = (
                checks["manip"]
                and checks["gamma_j"]
                and checks["tau_m"]
                and checks["p_cu"]
                and not checks["v_req"]
            )
    assert project_passing == ["P_M1", "P_M4"]
    assert pm2_fails_only_v

    guide = (COURSE / "assignments/mechatronic-drive-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_M1", "P_M2", "P_M3", "P_M4"):
        assert cid in guide
    assert "49.75" in guide


@pytest.mark.parametrize(
    "qid,equivalent_expr,wrong_expr",
    [
        (
            f"{CID}-7:symbolic-reflected-inertia",
            "(Jm * N^2 + JL) / N^2",
            "Jm + JL * N^2",
        ),
        (
            f"{CID}-7:symbolic-motor-speed-torque",
            "(tau_s - tau) / tau_s",
            "1 + tau / tau_s",
        ),
    ],
)
def test_robotics_mechatronics_symbolic_items_grade(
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
        f"{CID}-7:motor-torque-speed-graph",
        f"{CID}-9:trapezoidal-velocity-graph",
    ],
)
def test_robotics_mechatronics_graph_items_grade(qid: str):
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
        f"{CID}-11:impedance-damping-passivity-audit-structured",
        f"{CID}-14:manipulability-torque-saturation-budget-structured",
    ],
)
def test_robotics_mechatronics_structured_items_grade(qid: str):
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
