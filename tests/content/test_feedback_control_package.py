"""Feedback Control Systems 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/feedback-control"
CID = "feedback-control"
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


def eval_compensator_candidate(row: dict[str, str]) -> dict[str, float]:
    kp = float(row["plant_dc_gain"])
    ap = float(row["plant_pole_rad_s"])
    k_p = float(row["prop_gain"])
    k_i = float(row["int_gain"])
    wgc = float(row["omega_gc_rad_s"])
    pm0 = float(row["base_pm_deg"])
    tau_d = float(row["loop_delay_s"])
    ts_samp = float(row["sample_period_s"])
    wn = math.sqrt(kp * k_i)
    zeta = (ap + kp * k_p) / (2.0 * wn)
    ts_2pct = 8.0 / (ap + kp * k_p)
    ess_ramp = ap / (kp * k_i)
    pm_eff = pm0 - (180.0 / math.pi) * wgc * (tau_d + 0.5 * ts_samp)
    u0 = k_p
    return {
        "wn": wn,
        "zeta": zeta,
        "ts_2pct": ts_2pct,
        "ess_ramp": ess_ramp,
        "pm_eff": pm_eff,
        "u0": u0,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/loop-frequency-step-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/compensator-audit-rehearsal.csv")}

    # L1
    beff1 = 0.030 + (0.50 * 0.50) / 2.50
    taum1 = 0.026 / beff1
    delta1 = 1.0 - (-0.40 - 0.25) + (-0.40) * (-0.25)
    tmason1 = (2.40 * (1.0 - (-0.25)) + 0.60 * 1.0) / delta1
    wn1_jac = math.sqrt((4.00 * math.cos(math.radians(60.0))) / 0.250)

    # L2
    os2 = 100.0 * math.exp(-math.pi * 0.480 / math.sqrt(1.0 - 0.480**2))
    ts2 = 4.0 / (0.480 * 12.0)
    os2_under = 100.0 * ((1.0 + 9.00 / 6.00) * math.exp(-9.00 / (6.00 + 9.00)) - 1.0)

    # L3
    kv3 = (36.0 * 2.0) / (4.0 * 6.0)
    ess3_ramp = 1.0 / kv3
    kp3 = (15.0 * 2.0) / (3.0 * 5.0)
    ess3_step = 1.0 / (1.0 + kp3)
    gp3_dc = 15.0 / (2.0 * 3.0)
    ydss3 = (gp3_dc * 2.40) / (1.0 + 3.40 * gp3_dc)

    # L4
    kmax4 = 8.0 * 20.0
    wcross4 = math.sqrt(20.0)
    # Shift P(s) = s^3 + 12 s^2 + 44 s + (48 + K) by s = s_tilde - 1.0
    # Expanded coeffs: a2 = 12 - 3 = 9, a1 = 44 - 24 + 3 = 23, a0 = 48 - 44 + 12 - 1 + K = 15 + K
    kmax4_shift = (12.0 - 3.0) * (44.0 - 24.0 + 3.0) - (48.0 - 44.0 + 12.0 - 1.0)

    # L5
    sigma_a5 = -(0.0 + 3.0 + 9.0) / 3.0
    sb5 = -4.0 + math.sqrt(16.0 - 9.0)
    phidep5 = (
        180.0
        + math.degrees(math.atan2(3.0, -2.0 - (-4.0)))
        - math.degrees(math.atan2(3.0, -2.0 - 0.0))
        - 90.0
    )

    # L6
    kp6 = 3.0 * (1.0 + 0.20 / 0.80)
    pf6 = 12.0 / 0.200
    kp6_imc = 24.0 / (1.60 * (3.50 + 2.50))

    # L7
    alpha7 = 2.0 / 18.0
    phim7 = math.degrees(math.asin((1.0 - alpha7) / (1.0 + alpha7)))
    wm7 = math.sqrt(2.0 * 18.0)
    alpha7_lead = (1.0 - math.sin(math.radians(45.0))) / (1.0 + math.sin(math.radians(45.0)))
    zc7_lead = 8.00 * math.sqrt(alpha7_lead)

    # L8
    wpc8 = math.sqrt(3.0 * 4.0)
    gm8 = math.sqrt(12.0 * (12.0 + 9.0) * (12.0 + 16.0)) / 48.0
    zeta8 = 0.400
    pm8_exact = math.degrees(
        math.atan((2.0 * zeta8) / math.sqrt(math.sqrt(1.0 + 4.0 * zeta8**4) - 2.0 * zeta8**2))
    )

    # L9
    kmin9 = 2.0 / 3.0
    ms9 = 1.0 / 0.400
    # L(s) = K(s + 6)/((s - 1)(s - 2)): Im[(6 + jw)((2 - w^2) + j3w)] = w(2 - w^2 + 18) = 0
    wpc9_p2 = math.sqrt(2.0 + 6.0 * 3.0)

    # L10
    tmax10 = math.radians(56.0) / 7.00
    gmlb10 = 1.60 / (1.60 - 1.0)
    ms10_wb = math.exp((math.pi * 1.50 + 5.00 * math.log(1.0 / 0.200)) / (20.0 - 5.00))

    # L11
    detc11 = 1.0 * 4.0 - (-1.0) * 2.0
    deto11 = 4.0 * (-1.0) - 1.0 * (-6.0)
    x1_11_jordan = math.exp(-2.0 * 0.500) * (1.00 + 0.500 * 4.00)

    # L12
    k1_12 = 4.0**2 + 3.0**2
    l2_12 = 15.0**2
    # Non-canonical Ackermann: A = [[2, 1], [0, -2]], B = [[1], [1]], alpha_c(s) = s^2 + 8 s + 15
    c12_mat = [[1.0, 2.0 * 1.0 + 1.0 * 1.0], [1.0, 0.0 * 1.0 + (-2.0) * 1.0]]
    det_c12 = c12_mat[0][0] * c12_mat[1][1] - c12_mat[0][1] * c12_mat[1][0]
    e2_cinv = [-c12_mat[1][0] / det_c12, c12_mat[0][0] / det_c12]
    # A^2 = [[4, 0], [0, 4]], so alpha_c(A) column 0 is [4 + 16 + 15, 0]^T = [35, 0]^T
    k1_12_ack = e2_cinv[0] * (4.0 + 8.0 * 2.0 + 15.0) + e2_cinv[1] * 0.0

    # L13 (Lab)
    fc02, fc06 = traces["FC02"], traces["FC06"]
    fc02_os = 100.0 * math.exp(
        -math.pi * float(fc02["zeta"]) / math.sqrt(1.0 - float(fc02["zeta"]) ** 2)
    )
    fc06_pm = float(fc06["uncompensated_pm_deg"]) - (180.0 / math.pi) * float(
        fc06["omega_gc_rad_s"]
    ) * float(fc06["loop_delay_s"])

    # L14 (Digital)
    zp14 = math.exp(-0.40)
    k_zoh14 = (1.0 + zp14) / (1.0 - zp14)
    kw14 = 8.00 / math.tan(8.00 * 0.050 / 2.0)

    # Project guide (Rehearsal)
    r1m = eval_compensator_candidate(reh["R_CTRL_1"])

    # L15 (Cumulative synthesis)
    wn15 = math.sqrt(3.0 * 12.0)
    zeta15 = (2.0 + 3.0 * 2.0) / (2.0 * wn15)
    kv15 = (3.0 * 12.0) / 2.0

    # L16 (Model identifiability)
    pm_match16 = 90.0 - (180.0 / math.pi) * 5.00 * 0.140
    pf16 = 5.00 / math.tan(math.radians((180.0 / math.pi) * 5.00 * 0.140))
    ang_m1_15 = -90.0 - (180.0 / math.pi) * 15.0 * 0.140
    ang_m2_15 = -90.0 - math.degrees(math.atan(15.0 / pf16))
    phase_sep16 = abs(ang_m1_15 - ang_m2_15)

    return {
        f"{CID}-1:motor-time-constant": (taum1, "s"),
        f"{CID}-1:mason-nontouching-gain": (tmason1, ""),
        f"{CID}-1:jacobian-pendulum-pole": (wn1_jac, "rad/s"),
        f"{CID}-2:second-order-overshoot": (os2, "%"),
        f"{CID}-2:second-order-settling": (ts2, "s"),
        f"{CID}-2:rhp-zero-undershoot-pct": (os2_under, "%"),
        f"{CID}-3:ramp-steady-state-error": (ess3_ramp, "s"),
        f"{CID}-3:type0-step-error": (ess3_step, ""),
        f"{CID}-3:disturbance-sensitivity-offset": (ydss3, ""),
        f"{CID}-4:routh-cubic-max-gain": (kmax4, ""),
        f"{CID}-4:routh-boundary-freq": (wcross4, "rad/s"),
        f"{CID}-4:routh-shifted-alpha-gain": (kmax4_shift, ""),
        f"{CID}-5:root-locus-centroid": (sigma_a5, ""),
        f"{CID}-5:root-locus-breakaway": (sb5, ""),
        f"{CID}-5:complex-pole-departure-angle": (phidep5, ""),
        f"{CID}-6:series-to-parallel-kp": (kp6, ""),
        f"{CID}-6:derivative-filter-pole": (pf6, "rad/s"),
        f"{CID}-6:imc-pi-gain-tuning": (kp6_imc, ""),
        f"{CID}-7:lead-max-phase-deg": (phim7, ""),
        f"{CID}-7:lead-center-freq": (wm7, "rad/s"),
        f"{CID}-7:lead-crossover-zero-freq": (zc7_lead, "rad/s"),
        f"{CID}-8:bode-phase-crossover": (wpc8, "rad/s"),
        f"{CID}-8:bode-gain-margin-linear": (gm8, ""),
        f"{CID}-8:second-order-exact-pm": (pm8_exact, ""),
        f"{CID}-9:nyquist-unstable-plant-kmin": (kmin9, ""),
        f"{CID}-9:nyquist-dmin-to-ms": (ms9, ""),
        f"{CID}-9:nyquist-p2-crossing-freq": (wpc9_p2, "rad/s"),
        f"{CID}-10:max-tolerable-delay": (tmax10, "s"),
        f"{CID}-10:ms-guaranteed-gm": (gmlb10, ""),
        f"{CID}-10:waterbed-peak-lower-bound": (ms10_wb, ""),
        f"{CID}-11:kalman-controllability-det": (detc11, ""),
        f"{CID}-11:kalman-observability-det": (deto11, ""),
        f"{CID}-11:matrix-exponential-state-response": (x1_11_jordan, ""),
        f"{CID}-12:state-fb-k1": (k1_12, ""),
        f"{CID}-12:observer-l2-gain": (l2_12, ""),
        f"{CID}-12:ackermann-gain-noncanonical": (k1_12_ack, ""),
        f"{CID}-13:fc02-overshoot": (fc02_os, "%"),
        f"{CID}-13:fc06-delay-pm": (fc06_pm, ""),
        f"{CID}-14:zoh-proportional-kmax": (k_zoh14, ""),
        f"{CID}-14:tustin-prewarp-factor": (kw14, "rad/s"),
        f"{CID}-project-guide:rehearsal-r1-zeta": (r1m["zeta"], ""),
        f"{CID}-project-guide:rehearsal-r1-pm-eff": (r1m["pm_eff"], ""),
        f"{CID}-15:synth-pi-zeta": (zeta15, ""),
        f"{CID}-15:synth-kv": (kv15, ""),
        f"{CID}-16:discrim-pm-at-crossover": (pm_match16, ""),
        f"{CID}-16:discrim-phase-separation": (phase_sep16, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/loop-frequency-step-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/compensator-audit-rehearsal.csv")}

    beff1v = 0.020 + (0.60 * 0.60) / 3.00
    taum1v = 0.028 / beff1v
    os2v = 100.0 * math.exp(-math.pi * 0.550 / math.sqrt(1.0 - 0.550**2))
    ess3v = 1.0 / ((48.0 * 3.0) / (4.0 * 9.0))
    kmax4v = 7.0 * 18.0
    sigma_a5v = -(0.0 + 4.0 + 11.0) / 3.0
    kp6v = 4.0 * (1.0 + 0.15 / 0.60)
    alpha7v = 3.0 / 15.0
    phim7v = math.degrees(math.asin((1.0 - alpha7v) / (1.0 + alpha7v)))
    gm8v = math.sqrt(12.0 * (12.0 + 9.0) * (12.0 + 16.0)) / 42.0
    kmin9v = 2.0 / 5.0
    tmax10v = math.radians(48.0) / 8.00
    detc11v = 1.0 * 6.0 - (-2.0) * 2.0
    k1_12v = 5.0**2 + 2.0**2
    fc03 = traces["FC03"]
    fc03_os = 100.0 * math.exp(
        -math.pi * float(fc03["zeta"]) / math.sqrt(1.0 - float(fc03["zeta"]) ** 2)
    )
    zp14v = math.exp(-0.25)
    k_zoh14v = (1.0 + zp14v) / (1.0 - zp14v)
    r2m = eval_compensator_candidate(reh["R_CTRL_2"])
    zeta15v = (2.0 + 4.0 * 2.0) / (2.0 * math.sqrt(4.0 * 16.0))
    pm_match16v = 90.0 - (180.0 / math.pi) * 4.00 * 0.160

    return {
        (f"{CID}-1:motor-time-constant", "tau-02"): (taum1v, "s"),
        (f"{CID}-2:second-order-overshoot", "os-02"): (os2v, "%"),
        (f"{CID}-3:ramp-steady-state-error", "ramp-02"): (ess3v, "s"),
        (f"{CID}-4:routh-cubic-max-gain", "routh-02"): (kmax4v, ""),
        (f"{CID}-5:root-locus-centroid", "cent-02"): (sigma_a5v, ""),
        (f"{CID}-6:series-to-parallel-kp", "pid-02"): (kp6v, ""),
        (f"{CID}-7:lead-max-phase-deg", "lead-02"): (phim7v, ""),
        (f"{CID}-8:bode-gain-margin-linear", "gm-02"): (gm8v, ""),
        (f"{CID}-9:nyquist-unstable-plant-kmin", "nyq-02"): (kmin9v, ""),
        (f"{CID}-10:max-tolerable-delay", "delay-02"): (tmax10v, "s"),
        (f"{CID}-11:kalman-controllability-det", "ctrl-02"): (detc11v, ""),
        (f"{CID}-12:state-fb-k1", "pole-02"): (k1_12v, ""),
        (f"{CID}-13:fc02-overshoot", "fc03-os"): (fc03_os, "%"),
        (f"{CID}-14:zoh-proportional-kmax", "zoh-02"): (k_zoh14v, ""),
        (f"{CID}-project-guide:rehearsal-r1-zeta", "r2-zeta"): (r2m["zeta"], ""),
        (f"{CID}-15:synth-pi-zeta", "synth-02"): (zeta15v, ""),
        (f"{CID}-16:discrim-pm-at-crossover", "disc-02"): (pm_match16v, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/loop-frequency-step-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/compensator-audit-rehearsal.csv")}

    beff1 = 0.030 + (0.50 * 0.50) / 2.50
    km1 = (0.50 / 2.50) / beff1
    b1_4 = (5.0 * 12.0 - 20.0) / 5.0
    k_q4 = (b1_4 * 20.0) / 5.0
    sb5 = -4.0 + math.sqrt(16.0 - 9.0)
    kb5 = -(sb5**3 + 12.0 * sb5**2 + 27.0 * sb5)
    ang_s7 = 180.0 - math.degrees(math.atan2(4.0, 3.0))
    ang_sp2_7 = 180.0 - math.degrees(math.atan2(4.0, 1.0))
    phi_req7 = (ang_s7 + ang_sp2_7) - 180.0
    pc7 = 3.0 + 4.0 / math.tan(math.radians(90.0 - phi_req7))

    fc04, fc05 = traces["FC04"], traces["FC05"]
    fc04_ts = 4.0 / (float(fc04["zeta"]) * float(fc04["omega_n_rad_s"]))
    fc04_pm = float(fc04["uncompensated_pm_deg"]) - (180.0 / math.pi) * float(
        fc04["omega_gc_rad_s"]
    ) * float(fc04["loop_delay_s"])
    fc05_pm = float(fc05["uncompensated_pm_deg"]) - (180.0 / math.pi) * float(
        fc05["omega_gc_rad_s"]
    ) * float(fc05["loop_delay_s"])

    r1m = eval_compensator_candidate(reh["R_CTRL_1"])
    r2m = eval_compensator_candidate(reh["R_CTRL_2"])
    wgc15 = math.sqrt(16.0 + math.sqrt(16.0**2 + 36.0 * 36.0))
    pm0_15 = 90.0 + math.degrees(math.atan(wgc15 / 6.0)) - math.degrees(math.atan(wgc15 / 2.0))
    pf16 = 5.00 / math.tan(math.radians((180.0 / math.pi) * 5.00 * 0.140))

    return {
        f"{CID}-1:modeling-mason-table": {
            "km_dc": km1,
            "tfb_dc": 12.0 / (1.0 + 12.0 * 0.25),
            "mason_rule": "0",
        },
        f"{CID}-2:transient-specs-table": {
            "tp_sec": math.pi / (12.0 * math.sqrt(1.0 - 0.480**2)),
            "zeta_8pct": -math.log(0.08) / math.sqrt(math.pi**2 + math.log(0.08) ** 2),
            "rhp_zero": "0",
        },
        f"{CID}-3:error-constants-table": {
            "ka_val": (45.0 * 2.0) / (5.0 * 3.0),
            "ess_parab": (5.0 * 3.0) / (45.0 * 2.0),
            "dist_int": "0",
        },
        f"{CID}-4:routh-quartic-table": {
            "b1_pivot": b1_4,
            "k_qmax": k_q4,
            "wq_cross": math.sqrt(20.0 / b1_4),
            "internal_cancel": "0",
        },
        f"{CID}-5:root-locus-metrics-table": {
            "kb_break": kb5,
            "sigma_4p1z": (-10.0 - (-8.0)) / 3.0,
            "asym_angle": "0",
        },
        f"{CID}-6:pid-tuning-antiwindup-table": {
            "zn_kp": 0.60 * 18.0,
            "aw_rate": 6.0 * 0.50 + (1.0 / 0.25) * (10.0 - 14.5),
            "deriv_kick": "0",
        },
        f"{CID}-7:lead-lag-design-table": {
            "phi_req": phi_req7,
            "pc_loc": pc7,
            "lag_goal": "0",
        },
        f"{CID}-8:bode-margins-table": {
            "wpc_l2": math.sqrt(2.0 * 8.0),
            "gm_l2": (4.0 * math.sqrt(20.0) * math.sqrt(80.0)) / 18.0,
            "mr_peak": 1.0 / (2.0 * 0.35 * math.sqrt(1.0 - 0.35**2)),
            "pm_rule": "0",
        },
        f"{CID}-9:nyquist-encirclement-table": {
            "n_req": -2.0,
            "z_unstable": 2.0,
            "gm_nyq": 6.0 / 3.0,
            "cond_stab": "0",
        },
        f"{CID}-10:robustness-delay-table": {
            "pm_lb_ms": 2.0 * math.degrees(math.asin(1.0 / (2.0 * 1.60))),
            "wm_bound": 1.0 / 1.15,
            "pm_with_td": 60.0 - (180.0 / math.pi) * 8.0 * 0.045,
            "waterbed_rule": "0",
        },
        f"{CID}-11:state-space-modal-table": {
            "det_c_di": -2.0,
            "det_o_di": 2.0,
            "ss_dc_gain": 0.50,
            "hidden_pole": "0",
        },
        f"{CID}-12:pole-placement-observer-table": {
            "k1_gain": 25.0,
            "k2_gain": 7.0,
            "l1_obs": 17.0,
            "l2_obs": 45.0,
            "sep_prin": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "fc04_ts": fc04_ts,
            "fc04_pm_pred": fc04_pm,
            "fc05_pm_pred": fc05_pm,
            "fc04_diag": "0",
        },
        f"{CID}-14:digital-jury-table": {
            "jury_p1": 1.0 - 1.30 + 0.50,
            "jury_pm1": 1.0 + 1.30 + 0.50,
            "zoh_lag_deg": (180.0 / math.pi) * 6.0 * (0.05 / 2.0),
            "jury_verdict": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ts": r1m["ts_2pct"],
            "r1_ess": r1m["ess_ramp"],
            "r2_pm_eff": r2m["pm_eff"],
            "r2_ess": r2m["ess_ramp"],
            "reh_decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "wgc_15": wgc15,
            "pm0_15": pm0_15,
            "tmax_15": math.radians(pm0_15) / wgc15,
            "zmag_15": math.exp(-4.0 * 0.05),
        },
        f"{CID}-16:model-identifiability-table": {
            "pf_match": pf16,
            "ang_m1_hi": -90.0 - (180.0 / math.pi) * 15.0 * 0.140,
            "ang_m2_hi": -90.0 - math.degrees(math.atan(15.0 / pf16)),
            "probe_rule": "0",
        },
    }


def test_feedback_control_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "signals-and-systems",
        "differential-equations",
        "linear-algebra",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["circuits-1"]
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
        f"{CID}-1:symbolic-unity-closed-loop-tf",
        f"{CID}-3:symbolic-step-tracking-error",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "graph"} == {
        f"{CID}-2:first-order-step-graph",
        f"{CID}-5:real-pole-locus-graph",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-7:lead-lag-phase-margin-budget-structured",
        f"{CID}-10:sensitivity-peak-waterbed-diagnostic-structured",
    }

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_variant_ids = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variant_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "feedback-control-ref-mit-2-004-spring-2008",
        "feedback-control-ref-mit-2-004-spring-2008-syllabus",
        "feedback-control-ref-mit-2-004-spring-2008-calendar",
        "feedback-control-ref-mit-2-004-fall-2007",
        "feedback-control-ref-mit-16-30-fall-2010",
        "feedback-control-ref-mit-16-30-fall-2010-syllabus",
        "feedback-control-ref-mit-16-30-fall-2010-notes",
        "feedback-control-ref-mit-6-302-spring-2007",
        "feedback-control-ref-mit-6-302-spring-2007-syllabus",
        "feedback-control-ref-mit-2-171-fall-2006",
        "feedback-control-ref-mit-2-171-fall-2006-syllabus",
        "feedback-control-ref-libretexts-iqbal-control",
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
    for term in ("unreviewed", "formative-only", "commissioning", "fda", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"commissioning recipe|plc safety bypass)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_feedback_control_numeric_items_recompute_and_grade(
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
def test_feedback_control_variant_items_recompute_and_grade(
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
def test_feedback_control_data_interpretation_items_recompute_and_grade(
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


def test_feedback_control_choice_items_grade():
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


def test_feedback_control_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/loop-frequency-step-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"lead-sweep", "delay-sweep"}

    for row in traces:
        wn = float(row["omega_n_rad_s"])
        zeta = float(row["zeta"])
        kv = float(row["kv_per_s"])
        os_pred = 100.0 * math.exp(-math.pi * zeta / math.sqrt(1.0 - zeta**2))
        ts_pred = 4.0 / (zeta * wn)
        ess_pred = 1.0 / kv
        assert float(row["measured_overshoot_pct"]) == pytest.approx(os_pred, abs=0.01)
        assert float(row["measured_settling_s"]) == pytest.approx(ts_pred, abs=0.001)
        assert float(row["measured_ramp_ess"]) == pytest.approx(ess_pred, abs=1e-4)

        pm_pred = float(row["uncompensated_pm_deg"]) - (180.0 / math.pi) * float(
            row["omega_gc_rad_s"]
        ) * float(row["loop_delay_s"])
        if row["evidence_status"] == "pm-channel-unrecorded":
            assert row["measured_pm_deg"] == ""
        elif row["evidence_status"] == "phase-margin-mismatch":
            assert abs(float(row["measured_pm_deg"]) - pm_pred) > 10.0
        else:
            assert float(row["measured_pm_deg"]) == pytest.approx(pm_pred, abs=0.02)

    for row in load_csv("assignments/compensator-audit-rehearsal.csv"):
        m = eval_compensator_candidate(row)
        passes = (
            m["zeta"] >= 0.550
            and m["ts_2pct"] <= 2.00
            and m["ess_ramp"] <= 0.080
            and m["pm_eff"] >= 40.0
            and m["u0"] <= 6.00
        )
        assert passes is (row["candidate_id"] == "R_CTRL_1")

    project_passing = []
    for row in load_csv("assessment-specs/compensator-audit-candidates.csv"):
        m = eval_compensator_candidate(row)
        passes = (
            m["zeta"] >= 0.550
            and m["ts_2pct"] <= 2.00
            and m["ess_ramp"] <= 0.080
            and m["pm_eff"] >= 40.0
            and m["u0"] <= 6.00
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_C1", "P_C4"]

    guide = (COURSE / "assignments/compensator-design-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_C1", "P_C2", "P_C3", "P_C4"):
        assert cid in guide
    assert "32.79" in guide


@pytest.mark.parametrize(
    "qid,equivalent_expr,wrong_expr",
    [
        (
            f"{CID}-1:symbolic-unity-closed-loop-tf",
            "(K / (s + a)) / (1 + K / (s + a))",
            "K / (s + a - K)",
        ),
        (
            f"{CID}-3:symbolic-step-tracking-error",
            "(1 + Kp)^(-1)",
            "Kp / (1 + Kp)",
        ),
    ],
)
def test_feedback_control_symbolic_items_grade(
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
        f"{CID}-2:first-order-step-graph",
        f"{CID}-5:real-pole-locus-graph",
    ],
)
def test_feedback_control_graph_items_grade(qid: str):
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
        f"{CID}-7:lead-lag-phase-margin-budget-structured",
        f"{CID}-10:sensitivity-peak-waterbed-diagnostic-structured",
    ],
)
def test_feedback_control_structured_items_grade(qid: str):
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
