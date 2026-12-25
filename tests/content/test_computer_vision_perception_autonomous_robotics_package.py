"""Computer Vision, 3D Perception, SLAM & Motion Planning for Autonomous Labs & Robotics 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-operational scope tests.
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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/computer-vision-perception-autonomous-robotics"
CID = "computer-vision-perception-autonomous-robotics"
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
    "cvpr-mit-6-801",
    "cvpr-mit-6-801-syllabus",
    "cvpr-mit-16-410",
    "cvpr-mit-16-410-syllabus",
    "cvpr-mit-2-12",
    "cvpr-opencv-docs",
    "cvpr-nist-robotics",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "pinhole_u":
        f_mm, pitch_um, x_m, z_m, cx = p
        fx = (f_mm * 1000.0) / pitch_um
        return fx * (x_m / z_m) + cx
    if family == "gsd_mm_px":
        z_m, fx = p
        return (1000.0 * z_m) / fx
    if family == "fov_deg":
        width_px, fx = p
        return 2.0 * math.degrees(math.atan(width_px / (2.0 * fx)))
    if family == "radial_shift_px":
        fx, r, k1, k2 = p
        return abs(fx * r * (k1 * (r**2) + k2 * (r**4)))
    if family == "vec_norm":
        return math.sqrt(sum(c * c for c in p))
    if family == "fiducial_extrap_mm":
        sig_c, sm_mm, lext_mm = p
        sig_psi = sig_c / (math.sqrt(2.0) * sm_mm)
        return lext_mm * sig_psi
    if family == "rmse":
        return math.sqrt(sum(v * v for v in p) / len(p))
    if family == "epipolar_dist":
        a, b, c, u2, v2 = p
        return abs(a * u2 + b * v2 + c) / math.hypot(a, b)
    if family == "hartley_1000":
        return 1000.0 * math.sqrt(2.0) / p[0]
    if family == "stereo_z":
        f_px, b_m, d_px = p
        return (f_px * b_m) / d_px
    if family == "stereo_dz_mm":
        z_m, dd_px, f_px, b_m = p
        return 1000.0 * (z_m**2) * dd_px / (f_px * b_m)
    if family == "stereo_breq_mm":
        z_m, dd_px, f_px, dz_mm = p
        return (z_m**2) * dd_px / (f_px * (dz_mm / 1000.0)) * 1000.0
    if family == "sep_speedup":
        return p[0] / 2.0
    if family == "sobel_mag":
        return math.hypot(p[0], p[1])
    if family == "parabolic_du":
        im1, i0, ip1 = p
        return (im1 - ip1) / (2.0 * (im1 - 2.0 * i0 + ip1))
    if family == "centroid":
        coords, weights = p
        return sum(u * w for u, w in zip(coords, weights, strict=True)) / sum(weights)
    if family == "ransac_ceil":
        w, s, conf = p
        return float(math.ceil(math.log(1.0 - conf) / math.log(1.0 - (w**s))))
    if family == "ransac_cont_ms":
        w, s, conf, tau_ms = p
        return (math.log(1.0 - conf) / math.log(1.0 - (w**s))) * tau_ms
    if family == "ransac_psucc_pct":
        w, s, k_trials = p
        return 100.0 * (1.0 - (1.0 - (w**s)) ** k_trials)
    if family == "harris_r":
        l1, l2, kap = p
        return l1 * l2 - kap * ((l1 + l2) ** 2)
    if family == "ibvs_ts":
        e0, etol, lam = p
        return math.log(e0 / etol) / lam
    if family == "ibvs_eta":
        lam, rho_z, ts = p
        return lam * rho_z * ts
    if family == "kalman_gain":
        pbar, q_var = p
        return pbar / (pbar + q_var)
    if family == "kalman_sigma_post":
        pbar, q_var = p
        k_val = pbar / (pbar + q_var)
        return math.sqrt((1.0 - k_val) * pbar)
    if family == "open_drift":
        s0_sq, n_steps, sw_sq = p
        return math.sqrt(s0_sq + n_steps * sw_sq)
    if family == "mahalanobis_d2":
        nu, pbar, q_var = p
        return (nu * nu) / (pbar + q_var)
    if family == "slam_loop_x":
        n_edges, w_o, x_open, w_l, z_loop = p
        w_chain = w_o / n_edges
        return (w_chain * x_open + w_l * z_loop) / (w_chain + w_l)
    if family == "slam_loop_var":
        n_edges, w_o, w_l = p
        return 1.0 / (w_o / n_edges + w_l)
    if family == "slam_cond_open2":
        lmax = (3.0 + math.sqrt(5.0)) / 2.0
        lmin = (3.0 - math.sqrt(5.0)) / 2.0
        return lmax / lmin
    if family == "log_odds":
        prob = p[0]
        return math.log(prob / (1.0 - prob))
    if family == "occ_hits_pct":
        n_hits, p_hit = p
        l_tot = n_hits * math.log(p_hit / (1.0 - p_hit))
        return 100.0 / (1.0 + math.exp(-l_tot))
    if family == "occ_mix_pct":
        n_hit, p_hit, n_miss, p_miss = p
        l_tot = n_hit * math.log(p_hit / (1.0 - p_hit)) + n_miss * math.log(p_miss / (1.0 - p_miss))
        return 100.0 / (1.0 + math.exp(-l_tot))
    if family == "octile":
        dx, dy = p
        return min(dx, dy) * math.sqrt(2.0) + abs(dx - dy)
    if family == "scara_th2_deg":
        l1, l2, r = p
        c2 = (r * r - l1 * l1 - l2 * l2) / (2.0 * l1 * l2)
        return math.degrees(math.acos(c2))
    if family == "scara_detj":
        l1, l2, th2_deg = p
        return l1 * l2 * math.sin(math.radians(th2_deg))
    if family == "narrow_samples_ceil":
        p_pass, p_hit = p
        return float(math.ceil(math.log(1.0 - p_hit) / math.log(1.0 - p_pass)))
    if family == "rrtstar_rn":
        gamma, n_nodes, dim = p
        return gamma * ((math.log(n_nodes) / n_nodes) ** (1.0 / dim))
    if family == "trap_time":
        ds, vmax, amax = p
        return ds / vmax + vmax / amax
    if family == "torque_req":
        i_eff, alpha, grav, fric = p
        return i_eff * alpha + grav + fric
    if family == "oh_fcost":
        p_buy, c_fix, n_batch, c_var, y_frac = p
        return p_buy / (c_fix / n_batch + c_var / y_frac)
    if family == "grasp_rss":
        f_px, b_m, z_m, erms, dd_px, psi_mrad, lext_mm, earm_mm = p
        elat = 1000.0 * z_m * erms / f_px
        dz = 1000.0 * (z_m**2) * dd_px / (f_px * b_m)
        ereg = lext_mm * psi_mrad * 1e-3
        return math.sqrt(elat**2 + dz**2 + ereg**2 + earm_mm**2)
    if family == "dz_var_share_pct":
        f_px, b_m, z_m, erms, dd_px, psi_mrad, lext_mm, earm_mm = p
        dz = 1000.0 * (z_m**2) * dd_px / (f_px * b_m)
        egrasp = calc("grasp_rss", p)
        return 100.0 * (dz**2) / (egrasp**2)
    if family == "case_m2_px":
        x_m, z_m = p
        return 20.0 * (x_m / (z_m**2)) + 125.0 * ((x_m / z_m) ** 3)
    if family == "case_snr":
        u1, u2, sig = p
        return abs(u2 - u1) / sig
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:pinhole-u-pixel", "pinhole_u", [8.0, 5.0, 0.120, 0.800, 640.0]),
    (f"{CID}-1:ground-sampling-distance", "gsd_mm_px", [0.800, 1600.0]),
    (f"{CID}-1:horizontal-fov-deg", "fov_deg", [1280.0, 1600.0]),
    (f"{CID}-1:radial-distortion-shift-px", "radial_shift_px", [1600.0, 0.40, -0.150, 0.020]),
    (f"{CID}-2:se3-base-x-coord", "exact", [0.350]),
    (f"{CID}-2:se3-inverse-translation-norm", "vec_norm", [-0.250, -0.400, 1.000]),
    (f"{CID}-2:fiducial-lever-arm-extrap", "fiducial_extrap_mm", [0.100, 40.0, 300.0]),
    (f"{CID}-2:homography-reproj-rmse", "rmse", [0.30, 0.40, 0.50, 0.60]),
    (f"{CID}-3:epipolar-point-line-dist", "epipolar_dist", [3.0, -4.0, 200.0, 100.0, 128.0]),
    (f"{CID}-3:essential-singular-value", "exact", [0.120]),
    (f"{CID}-3:hartley-scale-factor", "hartley_1000", [350.0]),
    (f"{CID}-3:rectified-search-speedup", "exact", [(1280.0 * 960.0) / 160.0]),
    (f"{CID}-4:stereo-triangulated-depth", "stereo_z", [1000.0, 0.100, 125.0]),
    (f"{CID}-4:stereo-quadratic-dz", "stereo_dz_mm", [1.50, 0.20, 1000.0, 0.100]),
    (f"{CID}-4:stereo-min-range", "stereo_z", [1000.0, 0.100, 250.0]),
    (f"{CID}-4:stereo-required-baseline", "stereo_breq_mm", [1.00, 0.20, 1000.0, 1.00]),
    (f"{CID}-5:separable-gaussian-speedup", "sep_speedup", [9.0]),
    (f"{CID}-5:sobel-gradient-mag", "sobel_mag", [120.0, -160.0]),
    (f"{CID}-5:parabolic-subpixel-offset", "parabolic_du", [180.0, 240.0, 210.0]),
    (f"{CID}-5:intensity-weighted-centroid", "centroid", [[10.0, 11.0, 12.0], [25.0, 100.0, 75.0]]),
    (f"{CID}-6:ransac-p4p-iterations", "ransac_ceil", [0.50, 4, 0.99]),
    (f"{CID}-6:harris-corner-response", "harris_r", [800.0, 500.0, 0.04]),
    (f"{CID}-6:ransac-success-prob-50", "ransac_psucc_pct", [0.50, 4, 50]),
    (f"{CID}-6:lowe-descriptor-ratio", "exact", [42.0 / 70.0]),
    (f"{CID}-7:ibvs-settling-time", "ibvs_ts", [40.0, 0.50, 5.0]),
    (f"{CID}-7:interaction-matrix-l11", "exact", [1.0 / 0.400]),
    (f"{CID}-7:ibvs-discrete-stability-limit", "exact", [2.0 / 0.040]),
    (f"{CID}-7:ibvs-depth-bias-eta", "ibvs_eta", [20.0, 3.00, 0.040]),
    (f"{CID}-8:ekf-scalar-kalman-gain", "kalman_gain", [16.0, 9.0]),
    (f"{CID}-8:ekf-posterior-sigma", "kalman_sigma_post", [16.0, 9.0]),
    (f"{CID}-8:ekf-open-loop-drift", "open_drift", [4.0, 16, 9.0]),
    (f"{CID}-8:ekf-mahalanobis-d2", "mahalanobis_d2", [6.0, 16.0, 9.0]),
    (f"{CID}-9:slam-loop-closed-x3", "slam_loop_x", [3, 1.0, 3.00, 1.0, 2.60]),
    (f"{CID}-9:slam-loop-closed-variance", "slam_loop_var", [3, 1.0, 1.0]),
    (f"{CID}-9:slam-open-condition-number", "slam_cond_open2", []),
    (f"{CID}-9:slam-huber-weight", "exact", [1.0 / 8.0]),
    (f"{CID}-10:occupancy-three-hits-pct", "occ_hits_pct", [3, 0.80]),
    (f"{CID}-10:log-odds-hit-increment", "log_odds", [0.80]),
    (f"{CID}-10:cspace-inflated-radius", "exact", [35.0 + 45.0 + 10.0]),
    (f"{CID}-10:cspace-free-channel-width", "exact", [200.0 - 2.0 * 90.0]),
    (f"{CID}-11:astar-octile-heuristic", "octile", [6.0, 8.0]),
    (f"{CID}-11:scara-elbow-angle", "scara_th2_deg", [0.300, 0.250, 0.400]),
    (f"{CID}-11:scara-manipulability", "scara_detj", [0.300, 0.250, 87.134016]),
    (f"{CID}-11:weighted-astar-bound", "exact", [1.50 * 12.0]),
    (f"{CID}-12:narrow-passage-samples-95", "narrow_samples_ceil", [0.005, 0.95]),
    (f"{CID}-12:rrtstar-rewiring-radius", "rrtstar_rn", [0.80, 1000, 3]),
    (f"{CID}-12:edge-collision-subdivisions", "exact", [30.0]),
    (f"{CID}-12:six-dof-grid-millions", "exact", [(20.0**6) / 1e6]),
    (f"{CID}-13:lab-k4-shift-predict", "radial_shift_px", [1600.0, 0.45, -0.150, 0.0]),
    (f"{CID}-13:lab-s4-dz-predict", "stereo_dz_mm", [1.20, 0.20, 1000.0, 0.100]),
    (f"{CID}-14:trapezoidal-move-time", "trap_time", [0.48, 0.40, 0.80]),
    (f"{CID}-14:shoulder-required-torque", "torque_req", [0.080, 4.00, 1.60, 0.20]),
    (f"{CID}-15:capstone-rcell1-grasp-err", "grasp_rss", [1200.0, 0.120, 0.80, 0.30, 0.20, 1.50, 200.0, 0.25]),
    (f"{CID}-15:capstone-rcell2-ransac-ms", "ransac_cont_ms", [0.35, 4, 0.99, 0.12]),
    (f"{CID}-16:synthesis-standoff-perturb", "grasp_rss", [1200.0, 0.120, 1.00, 0.30, 0.20, 1.50, 200.0, 0.25]),
    (f"{CID}-16:synthesis-occlusion-ransac-ms", "ransac_cont_ms", [0.25, 4, 0.99, 0.12]),
    (f"{CID}-17:case-m2-probe-a", "case_m2_px", [0.20, 1.00]),
    (f"{CID}-17:case-m2-probe-b", "case_m2_px", [0.80, 2.00]),
]

VARIANT_CASES = [
    (f"{CID}-1:pinhole-u-pixel", "q-02", "pinhole_u", [12.0, 6.0, 0.150, 1.000, 640.0]),
    (f"{CID}-2:se3-base-x-coord", "q-02", "exact", [0.400]),
    (f"{CID}-3:epipolar-point-line-dist", "q-02", "epipolar_dist", [5.0, 12.0, -919.0, 80.0, 40.0]),
    (f"{CID}-4:stereo-triangulated-depth", "q-02", "stereo_z", [1200.0, 0.150, 150.0]),
    (f"{CID}-5:separable-gaussian-speedup", "q-02", "sep_speedup", [15.0]),
    (f"{CID}-6:ransac-p4p-iterations", "q-02", "ransac_ceil", [0.40, 4, 0.99]),
    (f"{CID}-7:ibvs-settling-time", "q-02", "ibvs_ts", [25.0, 0.50, 4.0]),
    (f"{CID}-8:ekf-scalar-kalman-gain", "q-02", "kalman_gain", [36.0, 9.0]),
    (f"{CID}-9:slam-loop-closed-x3", "q-02", "slam_loop_x", [4, 1.0, 4.00, 1.0, 3.50]),
    (f"{CID}-10:occupancy-three-hits-pct", "q-02", "occ_hits_pct", [4, 0.75]),
    (f"{CID}-11:astar-octile-heuristic", "q-02", "octile", [5.0, 9.0]),
    (f"{CID}-12:narrow-passage-samples-95", "q-02", "narrow_samples_ceil", [0.010, 0.95]),
    (f"{CID}-13:lab-k4-shift-predict", "q-02", "radial_shift_px", [1200.0, 0.35, -0.120, 0.0]),
    (f"{CID}-14:trapezoidal-move-time", "q-02", "trap_time", [0.75, 0.50, 1.00]),
    (f"{CID}-15:capstone-rcell1-grasp-err", "q-02", "grasp_rss", [1500.0, 0.150, 0.85, 0.25, 0.18, 1.20, 180.0, 0.20]),
    (f"{CID}-16:synthesis-standoff-perturb", "q-02", "grasp_rss", [1200.0, 0.120, 1.20, 0.30, 0.20, 1.50, 200.0, 0.25]),
    (f"{CID}-17:case-m2-probe-a", "q-02", "case_m2_px", [0.20, 0.50]),
]

DI_CASES = [
    (f"{CID}-1:corner-distortion-deck-audit", "deck_err_mm", "exact", [calc("radial_shift_px", [1600.0, 0.40, -0.150, 0.020]) * 0.500]),
    (f"{CID}-2:homography-dof-and-deck-layout", "min_pts", "exact", [4.0]),
    (f"{CID}-3:epipolar-gate-and-cheirality", "e_dof", "exact", [5.0]),
    (f"{CID}-4:stereo-standoff-doubling-audit", "dz_160", "stereo_dz_mm", [1.60, 0.20, 1000.0, 0.100]),
    (f"{CID}-5:pipette-subpixel-and-glare", "shift_mm", "exact", [calc("parabolic_du", [180.0, 240.0, 210.0]) * 0.500]),
    (f"{CID}-6:ransac-subset-explosion-audit", "n_s8", "ransac_ceil", [0.50, 8, 0.99]),
    (f"{CID}-7:ibvs-oscillation-and-retreat", "eta_val", "ibvs_eta", [15.0, 1.80, 0.040]),
    (f"{CID}-8:ekf-update-and-gating-audit", "x_post", "exact", [100.0 + 0.640 * 6.0]),
    (f"{CID}-9:slam-residual-distribution-audit", "x1_hat", "exact", [0.900]),
    (f"{CID}-10:occupancy-mixed-and-clamping", "p_mix_pct", "occ_mix_pct", [2, 0.80, 1, 0.25]),
    (f"{CID}-11:heuristic-admissibility-and-singularity", "h1_val", "exact", [14.0]),
    (f"{CID}-12:rrt-passage-and-tunneling", "exp_n", "exact", [1.0 / 0.005]),
    (f"{CID}-13:lab-b5-starvation-reconcile", "b5_n_req", "ransac_ceil", [0.20, 4, 0.99]),
    (f"{CID}-14:oh-arm-bom-cost-reduction", "f_cost", "oh_fcost", [2600.0, 1500.0, 10.0, 450.0, 0.90]),
    (f"{CID}-15:capstone-pcell1-audit", "pc1_egrasp", "grasp_rss", [1200.0, 0.120, 1.60, 0.30, 0.20, 1.50, 200.0, 0.25]),
    (f"{CID}-16:synthesis-dz-variance-share", "dz_share_pct", "dz_var_share_pct", [1200.0, 0.120, 1.60, 0.30, 0.20, 1.50, 200.0, 0.25]),
    (f"{CID}-17:case-probe-snr-and-rank", "snr_b", "case_snr", [16.00, 12.00, 0.40]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_sources_objectives_and_non_operational_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == (
        "Computer Vision, 3D Perception, SLAM & Motion Planning for Autonomous Labs & Robotics"
    )
    assert MANIFEST["domain"] == "Autonomous labs and robotics"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "linear-algebra",
        "programming",
        "robotics-mechatronics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "machine-learning-autonomous-science",
        "optics-photonics-microscopy",
        "feedback-control",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert MANIFEST["learner_resources"] == [
        "labs/camera-calibration-reprojection-synthetic.csv",
        "labs/stereo-disparity-depth-error-synthetic.csv",
        "labs/ransac-rrt-benchmark-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    ]

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(set(o["course_outcome_ids"]) <= outcome_ids for o in MANIFEST["lesson_objectives"])

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if lesson["reading"].startswith("assignments/") and "capstone project guide:" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-perception-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert f"{CID}-15" in week13["lesson_ids"]

    # 118 questions, exact type breakdown, 0 unpracticed objectives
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

    # Units valid, multiple_select has >= 1 false distractor, and near-100% pct never accepts >= 100%
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                base_q = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(base_q, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved = resolve_variant(q, v["id"])
                    assert not grade(resolved, AttemptRequest(response="100 %")).correct, (q["id"], v["id"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])

    # 80 cards, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Source provenance: ONLY vetted link-only cvpr-* IDs and all 7 used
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

    # Validate JSON schemas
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

    # Explicit non-operational, non-ISO-10218, non-clinical, hobby/learning disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-perception-audit-guide.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/16-case-analysis-calibration-identifiability-and-occlusion-audit.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "iso-10218",
        "live actuator",
        "clinical",
        "hr credentialing",
        "hobby",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, and zero CRLF across package
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label):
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
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            p for p in code_span.split(path.read_text(encoding="utf-8")) if not code_span.fullmatch(p)
        )
        assert not raw_exp_any_case.search(prose), path
        assert not long_dec.search(prose), path
    for path in sorted(COURSE.rglob("*.json")):
        walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw_item = BANK[qid]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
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
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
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


def test_symbolic_items_grade_via_symbolic_and_grading():
    cases = [
        (
            f"{CID}-4:symbolic-stereo-depth",
            ["f * B / d", "B * f / d", "(f * B) * d**(-1)", "B / (d / f)"],
            ["f * d / B", "d / (f * B)", "f * B / d**2"],
            "f * B / sin(d)",
        ),
        (
            f"{CID}-4:symbolic-stereo-depth-uncertainty",
            ["z**2 * dd / (f * B)", "dd * z^2 / (B * f)", "(z / f) * (z / B) * dd", "z**2 * dd * (f * B)**(-1)"],
            ["z * dd / (f * B)", "z**2 / (f * B * dd)", "f * B * dd / z**2"],
            "sqrt(z**2) * dd / (f * B)",
        ),
    ]
    for qid, good_exprs, wrong_exprs, disallowed_expr in cases:
        item = BANK[qid]
        spec = item["solution_spec"]
        assert item["type"] == "symbolic"
        for expr in good_exprs:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        for expr in wrong_exprs:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"]), (qid, expr)
            assert not grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        with pytest.raises(SymbolicExpressionError):
            equivalent(disallowed_expr, spec["expression"], spec["variables"], spec["assumptions"])
        disallowed_res = grade(item, AttemptRequest(response=disallowed_expr))
        assert not disallowed_res.correct and disallowed_res.feedback.diagnosis == "malformed_response"


def test_graph_items_recompute_and_grade_full_partial_zero():
    for qid in (
        f"{CID}-4:graph-stereo-depth-uncertainty",
        f"{CID}-14:graph-trapezoidal-velocity-profile",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        partial = dict(good)
        partial[f"{pts[-1]['id']}_y"] = str(pts[-1]["y"] + 50.0)
        bad = {**{f"{p['id']}_x": str(p["x"] + 100.0) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100.0) for p in pts}}

        full_res = grade(item, AttemptRequest(response=good))
        partial_res = grade(item, AttemptRequest(response=partial))
        zero_res = grade(item, AttemptRequest(response=bad))

        assert full_res.correct and full_res.score == pytest.approx(item["points"]), qid
        assert not partial_res.correct and 0.0 < partial_res.score < item["points"], qid
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial", qid
        assert not zero_res.correct and zero_res.score == 0.0, qid


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdowns():
    # 1. Camera calibration reprojection CSV
    cal = {r["run_id"]: r for r in load_csv("labs/camera-calibration-reprojection-synthetic.csv")}
    assert len(cal) == 6
    assert all(r["data_status"] == "synthetic-original" for r in cal.values())
    assert cal["K4"]["measured_gsd_mm_px"] == ""
    assert cal["K4"]["measured_shift_px"] == ""
    assert cal["K4"]["reproj_rmse_px"] == ""
    for rid in ("K1", "K2", "K3", "K6"):
        row = cal[rid]
        gsd = calc("gsd_mm_px", [float(row["standoff_m"]), float(row["focal_px"])])
        shift = calc("radial_shift_px", [float(row["focal_px"]), float(row["corner_r_norm"]), float(row["radial_k1"]), 0.0])
        assert float(row["measured_gsd_mm_px"]) == pytest.approx(gsd, abs=0.002), rid
        assert float(row["measured_shift_px"]) == pytest.approx(shift, abs=0.02), rid
        assert float(row["reproj_rmse_px"]) <= 0.35, rid
    assert float(cal["K5"]["reproj_rmse_px"]) > 3.0
    assert float(cal["K5"]["measured_shift_px"]) > 1.5 * calc("radial_shift_px", [1600.0, 0.40, -0.150, 0.0])

    # 2. Stereo disparity & depth error CSV
    st = {r["run_id"]: r for r in load_csv("labs/stereo-disparity-depth-error-synthetic.csv")}
    assert len(st) == 6
    assert all(r["data_status"] == "synthetic-original" for r in st.values())
    assert st["S4"]["measured_disp_px"] == ""
    assert st["S4"]["measured_dz_mm"] == ""
    assert st["S4"]["rect_row_err_px"] == ""
    for rid in ("S1", "S2", "S3", "S6"):
        row = st[rid]
        disp = float(row["focal_px"]) * float(row["baseline_m"]) / float(row["standoff_m"])
        dz = calc("stereo_dz_mm", [float(row["standoff_m"]), float(row["disp_noise_px"]), float(row["focal_px"]), float(row["baseline_m"])])
        assert float(row["measured_disp_px"]) == pytest.approx(disp, abs=0.02), rid
        assert float(row["measured_dz_mm"]) == pytest.approx(dz, abs=0.02), rid
        assert float(row["rect_row_err_px"]) <= 0.25, rid
    assert float(st["S5"]["rect_row_err_px"]) > 2.0
    assert float(st["S5"]["measured_dz_mm"]) > 4.0 * calc("stereo_dz_mm", [1.00, 0.20, 1000.0, 0.100])

    # 3. RANSAC / RRT benchmark CSV
    bn = {r["run_id"]: r for r in load_csv("labs/ransac-rrt-benchmark-synthetic.csv")}
    assert len(bn) == 6
    assert all(r["data_status"] == "synthetic-original" for r in bn.values())
    assert bn["B4"]["ransac_iters_obs"] == ""
    assert bn["B4"]["clearance_mm"] == ""
    assert bn["B4"]["path_length_m"] == ""
    for rid in ("B1", "B2", "B3", "B6"):
        row = bn[rid]
        n_req = calc("ransac_ceil", [float(row["inlier_ratio_w"]), int(row["subset_s"]), float(row["target_conf_p"])])
        assert float(row["ransac_iters_obs"]) == pytest.approx(n_req, abs=0.5), rid
        assert float(row["clearance_mm"]) >= 10.0, rid
    b5_req = calc("ransac_ceil", [0.20, 4, 0.99])
    assert float(bn["B5"]["ransac_iters_obs"]) < 0.25 * b5_req
    assert float(bn["B5"]["clearance_mm"]) < 5.0


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    f_px = float(row["focal_px"])
    b_m = float(row["baseline_m"])
    z_m = float(row["standoff_m"])
    erms = float(row["reproj_rmse_px"])
    dd_px = float(row["disp_noise_px"])
    psi_mrad = float(row["tag_psi_mrad"])
    lext_mm = float(row["deck_ext_mm"])
    earm_mm = float(row["arm_rep_mm"])
    w = float(row["inlier_ratio_w"])
    tau_ms = float(row["ransac_ms_per_iter"])
    lam = float(row["ibvs_lambda_s"])
    rho_z = float(row["depth_ratio_rho"])
    ts = float(row["frame_Ts_s"])
    gap_mm = float(row["corridor_gap_mm"])
    r_rob = float(row["robot_rad_mm"])
    ds = float(row["move_span_m"])
    vmax = float(row["vmax_m_s"])
    amax = float(row["amax_m_s2"])
    n_batch = float(row["batch_N"])
    c_fix = float(row["fixed_cost_CU"])
    c_var = float(row["var_cost_CU"])
    y_frac = float(row["yield_frac"])
    p_buy = float(row["buy_price_CU"])

    assert ds >= (vmax * vmax) / amax
    egrasp = calc("grasp_rss", [f_px, b_m, z_m, erms, dd_px, psi_mrad, lext_mm, earm_mm])
    t_ransac = calc("ransac_cont_ms", [w, 4, 0.99, tau_ms])
    eta = calc("ibvs_eta", [lam, rho_z, ts])
    c_margin = 0.5 * gap_mm - r_rob
    t_move = calc("trap_time", [ds, vmax, amax])
    f_cost = calc("oh_fcost", [p_buy, c_fix, n_batch, c_var, y_frac])

    failed: set[str] = set()
    if egrasp > 2.50:
        failed.add("grasp_error")
    if t_ransac > 20.0:
        failed.add("ransac_budget")
    if eta > 1.00:
        failed.add("ibvs_stability")
    if c_margin < 10.0 or t_move > 2.20:
        failed.add("motion_clearance")
    if f_cost < 3.00:
        failed.add("cost")
    return {
        "egrasp": egrasp,
        "t_ransac": t_ransac,
        "eta": eta,
        "c_margin": c_margin,
        "t_move": t_move,
        "f_cost": f_cost,
    }, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_CELL_1", "R_CELL_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())
    m1, f1 = eval_capstone_row(rehearsal["R_CELL_1"])
    assert m1["egrasp"] == pytest.approx(0.991, abs=0.002)
    assert m1["t_ransac"] == pytest.approx(8.56, abs=0.02)
    assert m1["eta"] == pytest.approx(0.400, abs=1e-4)
    assert m1["c_margin"] == pytest.approx(20.0, abs=1e-4)
    assert m1["t_move"] == pytest.approx(1.70, abs=1e-4)
    assert m1["f_cost"] == pytest.approx(4.00, abs=1e-3)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_CELL_2"])
    assert m2["egrasp"] == pytest.approx(4.581, abs=0.003)
    assert m2["t_ransac"] == pytest.approx(36.55, abs=0.02)
    assert m2["eta"] == pytest.approx(1.320, abs=1e-4)
    assert f2 == {"grasp_error", "ransac_budget", "ibvs_stability"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_CELL_1", "P_CELL_2", "P_CELL_3", "P_CELL_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_CELL_1": {"grasp_error"},
        "P_CELL_2": set(),
        "P_CELL_3": {"ransac_budget", "ibvs_stability", "cost"},
        "P_CELL_4": {"motion_clearance", "cost"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)

    # Verify single-knob rescue of P_CELL_1 by lowering Z = 1.60 -> 0.80 m
    rescued = dict(candidates["P_CELL_1"])
    rescued["standoff_m"] = "0.80"
    m_res, f_res = eval_capstone_row(rescued)
    assert f_res == set() and m_res["egrasp"] == pytest.approx(0.991, abs=0.002)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("0.991", "8.56", "0.400", "4.581", "36.55", "1.320", "3.599", "0.664", "67.95", "2.48"):
        assert token in worked
