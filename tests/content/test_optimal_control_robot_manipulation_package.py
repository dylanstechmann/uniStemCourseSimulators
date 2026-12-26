"""Optimal Control, Nonlinear State Estimation, MPC & Compliant Robot Manipulation 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-operational ISO 10218 / ISO/TS 15066 cobot safety and physical actuation scope tests.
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
COURSE = ROOT / "content/courses/optimal-control-state-estimation-robot-manipulation"
CID = "optimal-control-state-estimation-robot-manipulation"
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

VETTED_SOURCE_IDS = {
    "ocrm-mit-6-832",
    "ocrm-mit-6-832-syl",
    "ocrm-mit-16-322",
    "ocrm-mit-16-323",
    "ocrm-mit-6-241j",
    "ocrm-mit-2-12",
    "ocrm-nist-robotics",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    omega_c = float(row["omega_c_rad_s"])
    pm0 = float(row["PM0_deg"])
    ts_ms = float(row["Ts_ms"])
    tau_comp_ms = float(row["tau_comp_ms"])
    t_qp_ms = float(row["t_qp_ms"])

    tau_eff_s = (0.5 * ts_ms + tau_comp_ms) * 1e-3
    dphi_deg = omega_c * tau_eff_s * (180.0 / math.pi)
    pm_eff_deg = pm0 - dphi_deg
    u_qp_pct = 100.0 * t_qp_ms / ts_ms

    a_e = float(row["a_e_s_inv"])
    q_w = float(row["q_w_mm2_s"])
    r_v = float(row["r_v_mm2_s"])
    l_inf = -a_e + math.sqrt(a_e**2 + q_w / r_v)
    p_inf_mm2 = r_v * l_inf
    sigma_x_mm = math.sqrt(p_inf_mm2)

    m_x = float(row["M_x_kg"])
    k_v = float(row["K_v_N_m"])
    b_v = float(row["B_v_Ns_m"])
    k_e = float(row["K_e_N_m"])
    x_d_m = float(row["x_d_mm"]) * 1e-3
    k_eq = (k_v * k_e) / (k_v + k_e)
    f_ss = k_eq * x_d_m
    zeta_imp = b_v / (2.0 * math.sqrt(m_x * k_v))

    f_n = float(row["F_n_N"])
    f_t = float(row["F_t_N"])
    mu_s = float(row["mu_s"])
    l_arm = float(row["L_arm_m"])
    tau_ext = float(row["tau_ext_Nm"])
    tau_max = float(row["tau_max_Nm"])
    sf_slip = (mu_s * f_n) / f_t
    tau_req = tau_ext + l_arm * f_ss
    u_tau_pct = 100.0 * tau_req / tau_max

    c_bom = (
        float(row["C_qdd_act_CU"])
        + float(row["C_sensors_CU"])
        + float(row["C_compute_CU"])
        + float(row["C_struct_CU"])
    )
    rho_tau = tau_max / float(row["m_arm_kg"])

    failed: set[str] = set()
    if pm_eff_deg < 40.0 or u_qp_pct > 70.0:
        failed.add("control_margins")
    if sigma_x_mm > 1.50 or l_inf < 10.0:
        failed.add("estimation")
    if f_ss > 25.0 or zeta_imp < 0.700:
        failed.add("compliance")
    if sf_slip < 1.50 or u_tau_pct > 80.0:
        failed.add("grasp_actuation")
    if c_bom > 950.0 or rho_tau < 4.00:
        failed.add("economics")

    return {
        "PM_eff_deg": pm_eff_deg,
        "u_QP_pct": u_qp_pct,
        "L_inf_s_inv": l_inf,
        "P_inf_mm2": p_inf_mm2,
        "sigma_x_mm": sigma_x_mm,
        "K_eq_N_m": k_eq,
        "F_ss_N": f_ss,
        "zeta_imp": zeta_imp,
        "SF_slip": sf_slip,
        "tau_req_Nm": tau_req,
        "u_tau_pct": u_tau_pct,
        "C_bom_CU": c_bom,
        "rho_tau_Nm_kg": rho_tau,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "wc_scalar":
        a, b, t = p
        return (b**2 / (2.0 * a)) * (1.0 - math.exp(-2.0 * a * t))
    if family == "bang_time":
        p0, umax = p
        return 2.0 * math.sqrt(p0 / umax)
    if family == "care_scalar":
        a, b, q, r = p
        return (r / b**2) * (a + math.sqrt(a**2 + (b**2 * q) / r))
    if family == "kalman_post":
        p_prior, r = p
        return (p_prior * r) / (p_prior + r)
    if family == "kalman_care_l":
        a_e, q_w, r_v = p
        return -a_e + math.sqrt(a_e**2 + q_w / r_v)
    if family == "kalman_care_rmse":
        a_e, q_w, r_v = p
        l_inf = -a_e + math.sqrt(a_e**2 + q_w / r_v)
        return math.sqrt(r_v * l_inf)
    if family == "trap_defect":
        xk, xk1, h, fk, fk1 = p
        return xk1 - xk - 0.5 * h * (fk + fk1)
    if family == "mpc_1step":
        a, b, q, r, x0 = p
        return abs((q * a * b * x0) / (q * b**2 + r))
    if family == "series_force":
        kv, ke, xd_m = p
        return ((kv * ke) / (kv + ke)) * xd_m
    if family == "pinch_fn":
        m, mu_s, sf = p
        return sf * (m * 9.81) / (2.0 * mu_s)
    if family == "pm_rad":
        pm0, wc, ts_ms, tc_ms = p
        return pm0 - wc * (0.5 * ts_ms + tc_ms) * 1e-3
    if family == "pm_deg":
        pm0, wc, ts_ms, tc_ms = p
        return pm0 - wc * (0.5 * ts_ms + tc_ms) * 1e-3 * (180.0 / math.pi)
    if family == "case_force":
        keq, fc, x_m = p
        return keq * x_m + fc
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_MAN_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_MAN_2"])
M_P1, _ = eval_capstone_row(CAND_MAP["P_MAN_1"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_MAN_2"])

NUM_CASES = [
    (f"{CID}-1:scalar-controllability-gramian", "wc_scalar", [2.0, 4.0, 0.5]),
    (f"{CID}-1:infinite-observability-gramian", "exact", [36.0 / 6.0]),
    (f"{CID}-1:minimum-energy-integrator-cost", "exact", [(1.20**2) / (4.0 * 0.60)]),
    (f"{CID}-1:gramian-condition-number", "exact", [12.0 / 0.15]),
    (f"{CID}-2:bang-bang-minimum-time", "bang_time", [2.00, 2.00]),
    (f"{CID}-2:bang-bang-switching-velocity", "exact", [math.sqrt(3.20 * 5.00)]),
    (f"{CID}-2:pontryagin-hamiltonian-stationarity", "exact", [-(3.0 / 0.50) * (-2.0)]),
    (f"{CID}-2:hjb-quadratic-value-function", "exact", [0.5 * 4.0 * 1.50**2]),
    (f"{CID}-3:scalar-care-riccati-solution", "care_scalar", [3.0, 1.0, 16.0, 1.0]),
    (f"{CID}-3:double-integrator-lqr-velocity-gain", "exact", [math.sqrt(2.0 * 4.0 + 1.0)]),
    (f"{CID}-3:scalar-dare-feedback-gain", "exact", [6.0 / 12.0]),
    (f"{CID}-3:brysons-rule-weight-ratio", "exact", [(12.0 / 0.20) ** 2]),
    (f"{CID}-4:kalman-posterior-variance", "kalman_post", [4.00, 1.00]),
    (f"{CID}-4:kalman-state-measurement-update", "exact", [10.0 + 0.75 * 2.4]),
    (f"{CID}-4:steady-state-kalman-rmse", "kalman_care_rmse", [6.0, 64.0, 1.0]),
    (f"{CID}-4:normalized-innovation-squared", "exact", [(1.50**2) / 1.00]),
    (f"{CID}-5:lqg-separation-pole-ratio", "exact", [abs(2.0 - 12.0) / abs(2.0 - 6.0)]),
    (f"{CID}-5:lqg-doyle-upper-gain-limit", "exact", [6.0 / 5.0]),
    (f"{CID}-5:ltr-fictitious-process-noise", "exact", [2.0 + 25.0 * 4.0]),
    (f"{CID}-5:lqg-steady-state-cost-decomposition", "exact", [4.0 * 0.5 + 0.8 * 9.0 * 0.25]),
    (f"{CID}-6:ekf-range-jacobian-entry", "exact", [3.0 / 5.0]),
    (f"{CID}-6:ukf-quadratic-mean-capture", "exact", [2.0**2 + 0.5**2]),
    (f"{CID}-6:particle-filter-effective-sample-size", "exact", [1.0 / (0.36 + 0.04)]),
    (f"{CID}-6:ukf-sigma-point-count", "exact", [25.0]),
    (f"{CID}-7:trapezoidal-collocation-defect", "trap_defect", [1.00, 1.65, 0.20, 2.00, 4.00]),
    (f"{CID}-7:collocation-nlp-variable-count", "exact", [41.0 * 9.0]),
    (f"{CID}-7:ilqr-regularized-feedforward-step", "exact", [6.0 / 2.0]),
    (f"{CID}-7:single-shooting-sensitivity-growth", "exact", [math.exp(6.0)]),
    (f"{CID}-8:one-step-mpc-qp-torque", "mpc_1step", [1.0, 1.0, 4.0, 1.0, 2.0]),
    (f"{CID}-8:mpc-slew-rate-constraint-clamp", "exact", [3.70]),
    (f"{CID}-8:terminal-invariant-set-radius", "exact", [6.0 / 12.0]),
    (f"{CID}-8:dense-qp-horizon-scaling-factor", "exact", [8.0]),
    (f"{CID}-9:jacobian-transpose-static-torque", "exact", [0.20 * 10.0 + 0.30 * 20.0]),
    (f"{CID}-9:operational-space-effective-inertia", "exact", [0.500]),
    (f"{CID}-9:manipulator-coupled-kinetic-energy", "exact", [0.5 * (4.8 + 1.6 + 0.5)]),
    (f"{CID}-9:yoshikawa-manipulability-measure", "exact", [0.50 * 0.40 * 0.50]),
    (f"{CID}-10:impedance-series-contact-force", "series_force", [600.0, 1800.0, 0.020]),
    (f"{CID}-10:impedance-damping-design", "exact", [2.0 * 0.80 * math.sqrt(2500.0)]),
    (f"{CID}-10:contact-coupled-damping-drop", "exact", [64.0 / (2.0 * math.sqrt(6400.0))]),
    (f"{CID}-10:colgate-sampled-passivity-stiffness", "exact", [3.0 / 0.005]),
    (f"{CID}-11:antipodal-grasp-normal-force", "pinch_fn", [1.20, 0.600, 1.50]),
    (f"{CID}-11:3d-friction-cone-safety-factor", "exact", [8.0 / 5.0]),
    (f"{CID}-11:inscribed-friction-pyramid-capacity", "exact", [12.0 / math.sqrt(2.0)]),
    (f"{CID}-11:grasp-matrix-couple-moment", "exact", [0.400]),
    (f"{CID}-12:sampled-data-phase-margin-rad", "pm_rad", [1.05, 25.0, 4.00, 4.00]),
    (f"{CID}-12:null-space-projected-posture-torque", "exact", [2.00]),
    (f"{CID}-12:weighted-wbc-qp-compromise", "exact", [3.60]),
    (f"{CID}-12:actuator-torque-utilization-pct", "exact", [75.0]),
    (f"{CID}-13:lab-kalman-k4-variance-pred", "exact", [math.sqrt(16.0 * 0.25)]),
    (f"{CID}-13:lab-mpc-h4-runtime-pred", "exact", [0.400 + 0.120 * 20.0]),
    (f"{CID}-14:qdd-arm-amortized-unit-cost", "exact", [820.0 + 3600.0 / 20.0]),
    (f"{CID}-14:qdd-reflected-rotor-inertia", "exact", [64.0 * 0.00025]),
    (f"{CID}-15:capstone-rman1-phase-margin", "exact", [M_R1["PM_eff_deg"]]),
    (f"{CID}-15:capstone-rman2-contact-force", "exact", [M_R2["F_ss_N"]]),
    (f"{CID}-16:synthesis-latency-surge-pm", "pm_deg", [60.0, 25.0, 4.00, 13.0]),
    (
        f"{CID}-16:synthesis-stiff-workpiece-torque-util",
        "exact",
        [100.0 * (2.50 + 0.300 * calc("series_force", [800.0, 12000.0, 0.025])) / 10.0],
    ),
    (f"{CID}-17:case-m1-double-penetration-force", "case_force", [750.0, 3.00, 0.040]),
    (f"{CID}-17:case-kalman-qr-scale-innovation", "exact", [4.00 * 0.800]),
]

VARIANT_CASES = [
    (f"{CID}-1:scalar-controllability-gramian", "q-02", "wc_scalar", [1.5, 3.0, 1.0]),
    (f"{CID}-2:bang-bang-minimum-time", "q-02", "bang_time", [4.50, 2.00]),
    (f"{CID}-3:scalar-care-riccati-solution", "q-02", "care_scalar", [4.0, 2.0, 9.0, 4.0]),
    (f"{CID}-4:kalman-posterior-variance", "q-02", "kalman_post", [6.00, 4.00]),
    (f"{CID}-5:lqg-separation-pole-ratio", "q-02", "exact", [abs(1.0 - 13.0) / abs(1.0 - 5.0)]),
    (f"{CID}-6:ekf-range-jacobian-entry", "q-02", "exact", [8.0 / 10.0]),
    (
        f"{CID}-7:trapezoidal-collocation-defect",
        "q-02",
        "trap_defect",
        [2.00, 2.92, 0.20, 3.00, 5.00],
    ),
    (f"{CID}-8:one-step-mpc-qp-torque", "q-02", "mpc_1step", [1.0, 2.0, 3.0, 4.0, 2.0]),
    (f"{CID}-9:jacobian-transpose-static-torque", "q-02", "exact", [0.25 * 12.0 + 0.40 * 15.0]),
    (f"{CID}-10:impedance-series-contact-force", "q-02", "series_force", [500.0, 2000.0, 0.030]),
    (f"{CID}-11:antipodal-grasp-normal-force", "q-02", "pinch_fn", [0.800, 0.400, 2.00]),
    (f"{CID}-12:sampled-data-phase-margin-rad", "q-02", "pm_rad", [1.05, 30.0, 6.00, 7.00]),
    (f"{CID}-13:lab-kalman-k4-variance-pred", "q-02", "exact", [math.sqrt(16.0 * 0.36)]),
    (f"{CID}-14:qdd-arm-amortized-unit-cost", "q-02", "exact", [820.0 + 3600.0 / 60.0]),
    (f"{CID}-15:capstone-rman1-phase-margin", "q-02", "exact", [M_P2["PM_eff_deg"]]),
    (f"{CID}-16:synthesis-latency-surge-pm", "q-02", "pm_deg", [60.0, 25.0, 4.00, 7.00]),
    (f"{CID}-17:case-m1-double-penetration-force", "q-02", "case_force", [750.0, 3.00, 0.030]),
]

DI_CASES = [
    (f"{CID}-1:double-integrator-gramian-pbh-audit", "det_wc", "exact", [(2.0**4) / 12.0]),
    (f"{CID}-2:switching-curve-pmp-hjb-audit", "p_switch_m", "exact", [9.0 / 5.0]),
    (f"{CID}-3:lqr-return-difference-margin-audit", "rd_mag", "exact", [math.sqrt(2.0)]),
    (f"{CID}-4:joseph-form-innovation-whiteness-audit", "p_joseph_mm2", "exact", [1.50]),
    (f"{CID}-5:lqg-margin-ltr-nmp-audit", "m_min", "exact", [0.750]),
    (f"{CID}-6:ekf-polar-projection-multimodal-audit", "var_y_m2", "exact", [0.160]),
    (f"{CID}-7:ilqr-cost-reduction-ddp-audit", "delta_j_red", "exact", [4.00]),
    (f"{CID}-8:mpc-lyapunov-decrease-feasibility-audit", "stage_drop", "exact", [1.30]),
    (f"{CID}-9:gravity-compensation-passivity-audit", "tau_grav_nm", "exact", [2.0 * 9.81 * 0.25]),
    (f"{CID}-10:admittance-velocity-hybrid-control-audit", "v_ss_ms", "exact", [15.0 / 75.0]),
    (f"{CID}-11:friction-cone-angle-lcp-audit", "cone_angle_rad", "exact", [math.atan(0.500)]),
    (f"{CID}-12:latency-budget-anti-windup-audit", "tau_comp_max_ms", "exact", [12.0]),
    (f"{CID}-13:lab-contact-c4-c6-audit", "c4_f_ss_n", "series_force", [800.0, 2400.0, 0.020]),
    (f"{CID}-14:qdd-vs-cots-breakeven-audit", "n_breakeven", "exact", [6400.0 / 1600.0]),
    (f"{CID}-15:capstone-pman1-pm-and-pman3-audit", "pman1_pm_deg", "exact", [M_P1["PM_eff_deg"]]),
    (f"{CID}-16:synthesis-sensor-noise-degradation-audit", "l_inf_deg", "kalman_care_l", [5.0, 30.0, 0.200]),
    (
        f"{CID}-17:case-probe-discrimination-snr",
        "snr_disc_40",
        "exact",
        [abs(calc("case_force", [750.0, 3.0, 0.040]) - calc("case_force", [250.0, 13.0, 0.040])) / 0.250],
    ),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    links = {o["id"]: set(o.get("course_outcome_ids", [])) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    listed_outcomes = set()
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed_outcomes = {
            cid_out
            for qid in assessment["question_ids"]
            for oid in by_id[qid]["objective_ids"]
            for cid_out in links.get(oid, set())
        }
        claimed_outcomes = set(assessment["objective_ids"]) & outcomes
        assert claimed_outcomes == assessed_outcomes, assessment["id"]
        listed_outcomes |= claimed_outcomes
    assert listed_outcomes == outcomes


def test_package_structure_sources_objectives_and_non_operational_scope():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Optimal Control, Nonlinear State Estimation, MPC & Compliant Robot Manipulation"
    )
    assert MANIFEST["domain"] == "Robotics & Control Engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "linear-algebra",
        "feedback-control",
        "robotics-mechatronics",
        "statistics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "dynamics",
        "numerical-methods",
        "computer-vision-perception-autonomous-robotics",
        "power-electronics-motor-drives-actuation",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    expected_resources = {
        "labs/lqr-kalman-riccati-synthetic.csv",
        "labs/mpc-horizon-qp-synthetic.csv",
        "labs/impedance-contact-force-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }
    assert set(MANIFEST["learner_resources"]) == expected_resources

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "linear-algebra",
        "feedback-control",
        "robotics-mechatronics",
        "statistics",
        "dynamics",
        "numerical-methods",
        "computer-vision-perception-autonomous-robotics",
        "power-electronics-motor-drives-actuation",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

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
        assert "*" not in lesson["worked_example"], lesson["id"]
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if (
            lesson["reading"].startswith("assignments/")
            and "capstone project guide:" in lesson["title"].lower()
        ):
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        for line in text.splitlines():
            if "$$" in line:
                assert line.strip() == "$$", (lesson["reading"], line)
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-manipulator-control-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    # 118 practice items, exact breakdown, 0 unpracticed objectives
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
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)

    # 80 cards with plain-text fronts, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"] and "\\" not in card["front"] and "*" not in card["front"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Source provenance: ONLY the 7 vetted link-only ocrm-* IDs and all 7 used
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == VETTED_SOURCE_IDS
    for sid in sorted(used_sources):
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    # JSON schema validation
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

    # Non-operational disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-manipulator-control-audit-guide.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (
            COURSE / "modules/16-case-analysis-stiffness-friction-qr-identifiability-and-safety-audit.md"
        ).read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "synthetic-original",
        "iso 10218",
        "iso/ts 15066",
        "physical robot actuation",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, zero CRLF (LF-only files), zero ](
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label: str) -> None:
        if isinstance(obj, str):
            assert not raw_exp_any_case.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for i, x in enumerate(obj):
                walk_json(x, f"{path_label}[{i}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k not in skip_keys:
                    walk_json(v, f"{path_label}.{k}")

    for path in all_files:
        assert b"\r" not in path.read_bytes(), path
        if path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert not long_dec.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    # Negative out-of-tolerance perturbation check
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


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
            good = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            bad = {
                f["id"]: str(
                    (f["answer"] + 1)
                    % len(next(rf["options"] for rf in item["response_fields"] if rf["id"] == f["id"]))
                )
                for f in item["solution_spec"]["field_specs"]
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-4:symbolic-scalar-kalman-gain",
                "H / (H^2 + R_m / P_prior)",
                "P_prior / (P_prior + R_m)",
            ),
            (
                f"{CID}-10:symbolic-impedance-contact-force",
                "x_d / (1 / K_v + 1 / K_e)",
                "(K_v + K_e) * x_d",
            ),
        ],
        (
            f"{CID}-3:graph-lqr-gain-vs-control-weight",
            f"{CID}-12:graph-phase-margin-vs-loop-delay",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    extra_sym = [
        (
            f"{CID}-4:symbolic-scalar-kalman-gain",
            ["(P_prior * H) / (R_m + P_prior * H**2)", "1 / (H + R_m / (H * P_prior))"],
            ["H * P_prior / R_m", "P_prior / (H**2 * P_prior + R_m)"],
            ["exp(P_prior / R_m)"],
        ),
        (
            f"{CID}-10:symbolic-impedance-contact-force",
            ["(K_e * K_v * x_d) / (K_e + K_v)", "K_v * x_d / (1 + K_v / K_e)"],
            ["K_v * x_d", "K_e * x_d / (K_v + K_e)"],
            ["log(K_v) * x_d"],
        ),
    ]
    for qid, good_list, bad_list, disallowed in extra_sym:
        spec = BANK[qid]["solution_spec"]
        for expr in good_list:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for expr in bad_list:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for bad_fn in disallowed:
            with pytest.raises(SymbolicExpressionError):
                equivalent(bad_fn, spec["expression"], spec["variables"], spec["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Kalman Riccati CSV
    kal = {r["run_id"]: r for r in load_csv("labs/lqr-kalman-riccati-synthetic.csv")}
    assert len(kal) == 6
    assert all(r["data_status"] == "synthetic-original" for r in kal.values())
    assert kal["K4"]["P_inf_mm2"] == "" and kal["K4"]["L_inf_s_inv"] == ""
    for rid in ("K1", "K2", "K3", "K5"):
        row = kal[rid]
        qw = float(row["q_w_mm2_s"])
        rv = float(row["r_v_mm2_s"])
        assert float(row["P_inf_mm2"]) == pytest.approx(math.sqrt(qw * rv), abs=1e-3), rid
        assert float(row["L_inf_s_inv"]) == pytest.approx(math.sqrt(qw / rv), abs=2e-3), rid
    # Unmodeled 2.50 mm bias breakdown row K6: MSE = Var + Bias^2 = 1.60 + 6.25 = 7.85
    k6 = kal["K6"]
    k6_care = math.sqrt(float(k6["q_w_mm2_s"]) * float(k6["r_v_mm2_s"]))
    assert float(k6["P_inf_mm2"]) == pytest.approx(k6_care + float(k6["bias_mm"]) ** 2, abs=1e-3)
    assert float(k6["P_inf_mm2"]) > k6_care + 5.0

    # 2. MPC Horizon & QP Runtime CSV
    mpc = {r["run_id"]: r for r in load_csv("labs/mpc-horizon-qp-synthetic.csv")}
    assert len(mpc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in mpc.values())
    assert mpc["H4"]["t_qp_ms"] == "" and mpc["H4"]["J_cl"] == ""
    for rid in ("H1", "H2", "H3", "H5"):
        row = mpc[rid]
        n = float(row["horizon_N"])
        assert float(row["t_qp_ms"]) == pytest.approx(0.400 + 0.120 * n, abs=1e-3), rid
        assert float(row["J_cl"]) == pytest.approx(12.00, abs=0.05), rid
    assert mpc["H6"]["terminal_P"] == "no"
    assert float(mpc["H6"]["J_cl"]) == pytest.approx(48.60, abs=0.01)
    assert float(mpc["H6"]["J_cl"]) > 4.0 * 12.00

    # 3. Compliant Contact-Force CSV
    cnt = {r["run_id"]: r for r in load_csv("labs/impedance-contact-force-synthetic.csv")}
    assert len(cnt) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cnt.values())
    assert cnt["C4"]["F_ss_N"] == "" and cnt["C4"]["F_t_max_N"] == ""
    for rid in ("C1", "C2", "C3", "C5"):
        row = cnt[rid]
        f_ss = calc(
            "series_force",
            [float(row["K_v_N_m"]), float(row["K_e_N_m"]), float(row["x_d_mm"]) * 1e-3],
        )
        assert float(row["F_ss_N"]) == pytest.approx(f_ss, abs=2e-3), rid
        assert float(row["F_t_max_N"]) == pytest.approx(float(row["mu_s"]) * f_ss, abs=2e-3), rid
    c6 = cnt["C6"]
    c6_static = calc("series_force", [800.0, 50000.0, 0.020])
    assert float(c6["F_ss_N"]) == pytest.approx(34.800, abs=1e-3)
    assert float(c6["F_ss_N"]) > c6_static + 15.0
    assert float(c6["F_t_max_N"]) == pytest.approx(4.200, abs=1e-3)
    assert float(c6["F_t_max_N"]) < float(c6["mu_s"]) * c6_static - 3.0


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_MAN_1", "R_MAN_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_MAN_1"])
    assert f1 == set()
    assert m1["PM_eff_deg"] == pytest.approx(52.84, abs=0.02)
    assert m1["u_QP_pct"] == pytest.approx(50.0, abs=0.05)
    assert m1["sigma_x_mm"] == pytest.approx(1.000, abs=0.002)
    assert m1["L_inf_s_inv"] == pytest.approx(20.00, abs=0.02)
    assert m1["F_ss_N"] == pytest.approx(15.00, abs=0.02)
    assert m1["zeta_imp"] == pytest.approx(0.800, abs=0.002)
    assert m1["SF_slip"] == pytest.approx(2.00, abs=0.01)
    assert m1["u_tau_pct"] == pytest.approx(70.00, abs=0.05)
    assert m1["C_bom_CU"] == pytest.approx(820.0, abs=0.1)
    assert m1["rho_tau_Nm_kg"] == pytest.approx(5.00, abs=0.01)

    m2, f2 = eval_capstone_row(REH_MAP["R_MAN_2"])
    assert f2 == {"control_margins", "estimation", "compliance", "economics"}
    assert m2["PM_eff_deg"] == pytest.approx(34.08, abs=0.02)
    assert m2["u_QP_pct"] == pytest.approx(78.0, abs=0.05)
    assert m2["L_inf_s_inv"] == pytest.approx(6.18, abs=0.02)
    assert m2["F_ss_N"] == pytest.approx(30.00, abs=0.02)
    assert m2["C_bom_CU"] == pytest.approx(1020.0, abs=0.1)

    assert set(CAND_MAP) == {"P_MAN_1", "P_MAN_2", "P_MAN_3", "P_MAN_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_MAN_1": {"control_margins", "compliance"},
        "P_MAN_2": set(),
        "P_MAN_3": {"grasp_actuation", "economics"},
        "P_MAN_4": {"estimation", "grasp_actuation", "economics"},
    }
    for cid_key, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid_key])
        assert failed == exp, (cid_key, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "52.84",
        "20.00",
        "1.000",
        "15.00",
        "70.00",
        "820.0",
        "34.08",
        "30.00",
        "1020.0",
        "37.37",
        "53.81",
        "0.894",
        "3.20",
        "1.581",
        "93.33",
    ):
        assert token in worked, token
