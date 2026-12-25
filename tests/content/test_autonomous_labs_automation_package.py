"""Autonomous Laboratories 0.3.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/autonomous-labs-automation"
CID = "autonomous-labs-automation"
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

G_ACCEL = 9.80665
P_ATM_PA = 101325.0
RHO_AIR = 1.20
RHO_CAL = 8000.0


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def rss_positioning_mm(sigma_stage: float, sigma_fid: float, l_arm: float, sigma_theta: float) -> float:
    return math.sqrt(sigma_stage**2 + sigma_fid**2 + (l_arm * sigma_theta) ** 2)


def boyle_deficit_ul(vd_ul: float, rho_kg_m3: float, height_mm: float) -> float:
    dph = rho_kg_m3 * G_ACCEL * (height_mm * 1e-3)
    return vd_ul * dph / (P_ATM_PA - dph)


def boyle_deficit_pct(vd_ul: float, vt_ul: float, rho_kg_m3: float, height_mm: float) -> float:
    return 100.0 * boyle_deficit_ul(vd_ul, rho_kg_m3, height_mm) / vt_ul


def hagen_poiseuille_pa(mu_mpa_s: float, length_mm: float, q_ul_s: float, r_tip_mm: float) -> float:
    return (8.0 * (mu_mpa_s * 1e-3) * (length_mm * 1e-3) * (q_ul_s * 1e-9)) / (
        math.pi * ((r_tip_mm * 1e-3) ** 4)
    )


def gravimetric_true_ul(m_app_mg: float, rho_g_ml: float) -> float:
    rho_kg_m3 = rho_g_ml * 1000.0
    buoyancy = (1.0 - RHO_AIR / RHO_CAL) / (1.0 - RHO_AIR / rho_kg_m3)
    return (m_app_mg / rho_g_ml) * buoyancy


def beer_lambert_conc_m(absorbance: float, eps_m_cm: float, path_cm: float) -> float:
    return absorbance / (eps_m_cm * path_cm)


def bottleneck_tp_pph(t_pip: float, t_read: float, t_inc: float, slots: int) -> float:
    return 3600.0 / max(t_pip, t_read, t_inc / slots)


def watchdog_margin_s(t_wd: float, t_poll: float, t_act: float) -> float:
    return t_wd - (t_poll + t_act)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/liquid-handling-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/autolab-workcell-rehearsal.csv")}

    k02 = math.exp(-2.0)
    k10 = math.exp(-0.5)
    w_gp = k10 / (1.10 + k02)
    mu_7 = w_gp * (0.30 + 0.90)
    z_ei = (0.750 - 0.800) / 0.400
    ei_7 = (0.750 - 0.800) * norm_cdf(z_ei) + 0.400 * norm_pdf(z_ei)

    r_hyd_3 = (8.0 * 0.012 * 0.014) / (math.pi * (2.5e-4) ** 4)
    tau_3 = r_hyd_3 * (250e-9 / P_ATM_PA)

    c1 = max(0.0, 101.0 - 100.40)
    c2 = max(0.0, 101.6 - 100.40 + c1)
    c3 = max(0.0, 101.4 - 100.40 + c2)

    vals_11 = [99.2, 100.4, 99.8, 100.6]
    mean_11 = sum(vals_11) / 4.0
    sd_11 = math.sqrt(sum((x - mean_11) ** 2 for x in vals_11) / 3.0)
    cv_11 = 100.0 * sd_11 / mean_11

    bad_vals_11 = vals_11 + [0.0]
    bad_mean_11 = sum(bad_vals_11) / 5.0
    bad_sd_11 = math.sqrt(sum((x - bad_mean_11) ** 2 for x in bad_vals_11) / 4.0)
    bad_cv_11 = 100.0 * bad_sd_11 / bad_mean_11

    lh02 = traces["LH02"]
    ra, rb = reh["R_ALPHA"], reh["R_BETA"]

    r_hyd_13 = (8.0 * 0.008 * 0.012) / (math.pi * (0.00025**4))
    q_max_13 = (5000.0 / r_hyd_13) * 1e9

    r_hyd_15 = (8.0 * 0.006 * 0.012) / (math.pi * (0.00030**4))
    wait_15 = 4.0 * r_hyd_15 * (200e-9 / P_ATM_PA)

    sig_reg_sq_1 = (0.040**2) * (0.25 + (180.0**2) / (4.0 * (120.0**2)))
    deep_margin_1 = 1.65 - 0.70 - 85.0 * math.sin(0.0020) - 3.0 * math.sqrt(0.045**2 + sig_reg_sq_1)
    deep_vol_2 = boyle_deficit_ul(200.0, 920.0, 48.0) + 200.0 * 4200.0 / (P_ATM_PA - 4200.0)
    dp_allow_3 = P_ATM_PA - (1080.0 * G_ACCEL * 0.040) - 3200.0 - 85000.0
    r_hyd_deep_3 = (8.0 * 0.025 * 0.012) / (math.pi * (0.00020**4))
    deep_qmax_3 = (dp_allow_3 / r_hyd_deep_3) * 1e9
    deep_vgrav_4 = gravimetric_true_ul(48.60 + 0.0320 * 25.0, 0.9970)
    deep_wq_6 = (0.850 * 120.0 / (1.0 - 0.850)) * ((1.0 + 0.50) / 2.0)
    z_deep_7 = (0.720 - 0.800) / 0.200
    deep_kappa_7 = norm_pdf(z_deep_7) / norm_cdf(z_deep_7)
    deep_mi_8 = 0.5 * math.log((1.0 + 0.400 / 0.100) ** 2 - (0.080 / 0.100) ** 2)
    deep_ewma_sd_9 = 0.90 * math.sqrt((0.20 / (2.0 - 0.20)) * (1.0 - (1.0 - 0.20) ** 6))
    q_ind_10 = (1.0 - 0.040) * 0.020
    deep_pfd_10 = 3.0 * (q_ind_10**2) * (1.0 - q_ind_10) + (q_ind_10**3) + 0.040 * 0.020
    mean_imp_11 = (7.0 / 8.0) * 80.00
    var_imp_11 = (6.0 * (0.600**2) + (7.0 * 1.0 / 8.0) * (80.00**2)) / 7.0
    deep_cv_11 = 100.0 * math.sqrt(var_imp_11) / mean_imp_11
    deep_qopt_13 = min((12000.0 / (2.0 * 25.0 * 0.00040)) ** (1.0 / 3.0), 110.0, 120.0)

    return {
        f"{CID}-1:rss-tip-error": (rss_positioning_mm(0.050, 0.045, 250.0, 0.00032), "mm"),
        f"{CID}-1:well-clearance-margin": (1.65 - 0.70 - 3.0 * 0.110, "mm"),
        f"{CID}-1:deep-deriv-calc": (deep_margin_1, "mm"),
        f"{CID}-2:boyle-deficit": (boyle_deficit_ul(250.0, 1000.0, 50.0), "μL"),
        f"{CID}-2:thermal-cushion-drift": (240.0 * (8.0 / 298.0), "μL"),
        f"{CID}-2:deep-deriv-calc": (deep_vol_2, "μL"),
        f"{CID}-3:hp-pressure-drop": (hagen_poiseuille_pa(10.0, 12.0, 50.0, 0.25), "Pa"),
        f"{CID}-3:rc-lag-tau": (tau_3, "s"),
        f"{CID}-3:deep-deriv-calc": (deep_qmax_3, ""),
        f"{CID}-4:gravimetric-buoyancy": (gravimetric_true_ul(124.50, 1.050), "μL"),
        f"{CID}-4:z-prime-factor": (1.0 - (3.0 * (0.040 + 0.020)) / abs(1.20 - 0.10), ""),
        f"{CID}-4:deep-deriv-calc": (deep_vgrav_4, "μL"),
        f"{CID}-5:banker-free-slots": (0.0, ""),
        f"{CID}-5:petri-invariant-bound": (1.0, ""),
        f"{CID}-5:deep-deriv-calc": (10.0 - 1.0 - 2.0 - 2.0 * 2.0, ""),
        f"{CID}-6:bottleneck-throughput": (bottleneck_tp_pph(195.0, 140.0, 1350.0, 6), ""),
        f"{CID}-6:gantt-makespan": ((180.0 + 900.0 + 120.0) + 9.0 * 180.0, "s"),
        f"{CID}-6:deep-deriv-calc": (deep_wq_6, "s"),
        f"{CID}-7:gp-posterior-mean": (mu_7, ""),
        f"{CID}-7:expected-improvement": (ei_7, ""),
        f"{CID}-7:deep-deriv-calc": (deep_kappa_7, ""),
        f"{CID}-8:local-penalization": (0.250 * (1.0 - math.exp(-(0.30**2) / (2.0 * (0.40**2)))), ""),
        f"{CID}-8:regret-bound": ((0.920 + 2.0 * 0.080) - (0.900 - 2.0 * 0.050), ""),
        f"{CID}-8:deep-deriv-calc": (deep_mi_8, ""),
        f"{CID}-9:ewma-ucl": (50.0 + 3.0 * 0.60 * math.sqrt(0.20 / 1.80), "μL"),
        f"{CID}-9:cusum-step3": (c3, "μL"),
        f"{CID}-9:deep-deriv-calc": (deep_ewma_sd_9, "μL"),
        f"{CID}-10:watchdog-margin": (watchdog_margin_s(0.550, 0.140, 0.110), "s"),
        f"{CID}-10:fault-tree-ccf": (((1.0 - 0.080) ** 2) * (0.025**2) + 0.080 * 0.025, ""),
        f"{CID}-10:deep-deriv-calc": (deep_pfd_10, ""),
        f"{CID}-11:missing-preserving-cv": (cv_11, "%"),
        f"{CID}-11:zero-imputation-cv": (bad_cv_11, "%"),
        f"{CID}-11:deep-deriv-calc": (deep_cv_11, "%"),
        f"{CID}-12:lh02-boyle-deficit": (
            boyle_deficit_ul(float(lh02["dead_vol_ul"]), float(lh02["fluid_density_kg_m3"]), float(lh02["head_height_mm"])),
            "μL",
        ),
        f"{CID}-12:lh02-hp-pressure": (
            hagen_poiseuille_pa(float(lh02["viscosity_mpa_s"]), float(lh02["tip_length_mm"]), float(lh02["flow_rate_ul_s"]), float(lh02["tip_radius_mm"])),
            "Pa",
        ),
        f"{CID}-13:coupled-pipette-cycle": (3600.0 / max(200.0, 190.0), ""),
        f"{CID}-13:max-feasible-flow": (q_max_13, ""),
        f"{CID}-13:deep-deriv-calc": (deep_qopt_13, ""),
        f"{CID}-14:syringe-step-vol": (math.pi * (3.00**2) * (2.00 / (200.0 * 16.0)), "μL"),
        f"{CID}-14:lead-screw-torque-margin": (0.250 / ((60.0 * 0.0040) / (2.0 * math.pi * 0.45)), ""),
        f"{CID}-project-guide:rehearsal-rss": (
            rss_positioning_mm(float(ra["sigma_stage_mm"]), float(ra["sigma_fid_mm"]), float(ra["arm_length_mm"]), float(ra["sigma_theta_rad"])),
            "mm",
        ),
        f"{CID}-project-guide:rehearsal-boyle": (
            boyle_deficit_pct(float(rb["dead_vol_ul"]), float(rb["target_vol_ul"]), float(rb["fluid_density_kg_m3"]), float(rb["head_height_mm"])),
            "%",
        ),
        f"{CID}-15:coupled-conc-uncertainty": (math.sqrt(1.50**2 + 0.80**2 + 1.20**2), "%"),
        f"{CID}-15:synthesis-4tau-wait": (wait_15, "s"),
        f"{CID}-16:case-opt-conc": ((0.720 / (16000.0 * 0.500)) * 1e6, ""),
        f"{CID}-16:case-imputation-ratio": (0.80, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/liquid-handling-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/autolab-workcell-rehearsal.csv")}
    lh06 = traces["LH06"]
    rb = reh["R_BETA"]

    w_gp_v1 = math.exp(-0.5) / (1.20 + math.exp(-2.0))
    vals_11_v1 = [49.6, 50.2, 49.8, 50.4]
    m11_v1 = sum(vals_11_v1) / 4.0
    sd11_v1 = math.sqrt(sum((x - m11_v1) ** 2 for x in vals_11_v1) / 3.0)

    return {
        (f"{CID}-1:rss-tip-error", "v1"): (rss_positioning_mm(0.060, 0.040, 200.0, 0.00030), "mm"),
        (f"{CID}-2:boyle-deficit", "v1"): (boyle_deficit_ul(300.0, 1100.0, 45.0), "μL"),
        (f"{CID}-3:hp-pressure-drop", "v1"): (hagen_poiseuille_pa(15.0, 10.0, 40.0, 0.25), "Pa"),
        (f"{CID}-4:gravimetric-buoyancy", "v1"): (gravimetric_true_ul(84.20, 1.020), "μL"),
        (f"{CID}-5:banker-free-slots", "v1"): (1.0, ""),
        (f"{CID}-6:bottleneck-throughput", "v1"): (bottleneck_tp_pph(240.0, 150.0, 1000.0, 5), ""),
        (f"{CID}-7:gp-posterior-mean", "v1"): (w_gp_v1 * (0.50 + 1.10), ""),
        (f"{CID}-8:local-penalization", "v1"): (0.180 * (1.0 - math.exp(-(0.60**2) / (2.0 * (0.40**2)))), ""),
        (f"{CID}-9:ewma-ucl", "v1"): (100.0 + 3.0 * 0.50 * math.sqrt(0.25 / 1.75), "μL"),
        (f"{CID}-10:watchdog-margin", "v1"): (watchdog_margin_s(0.750, 0.160, 0.150), "s"),
        (f"{CID}-11:missing-preserving-cv", "v1"): (100.0 * sd11_v1 / m11_v1, "%"),
        (f"{CID}-12:lh02-boyle-deficit", "v1"): (
            boyle_deficit_ul(float(lh06["dead_vol_ul"]), float(lh06["fluid_density_kg_m3"]), float(lh06["head_height_mm"])),
            "μL",
        ),
        (f"{CID}-13:coupled-pipette-cycle", "v1"): (3600.0 / 225.0, ""),
        (f"{CID}-14:syringe-step-vol", "v1"): (math.pi * (2.50**2) * (4.00 / (200.0 * 32.0)), "μL"),
        (f"{CID}-project-guide:rehearsal-rss", "v1"): (
            rss_positioning_mm(float(rb["sigma_stage_mm"]), float(rb["sigma_fid_mm"]), float(rb["arm_length_mm"]), float(rb["sigma_theta_rad"])),
            "mm",
        ),
        (f"{CID}-15:coupled-conc-uncertainty", "v1"): (math.sqrt(2.40**2 + 0.60**2 + 1.00**2), "%"),
        (f"{CID}-16:case-opt-conc", "v1"): ((0.540 / (12000.0 * 0.600)) * 1e6, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/liquid-handling-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/autolab-workcell-rehearsal.csv")}
    lh03, lh04 = traces["LH03"], traces["LH04"]
    ra, rb = reh["R_ALPHA"], reh["R_BETA"]

    k02, k10 = math.exp(-2.0), math.exp(-0.5)
    w_gp = k10 / (1.10 + k02)
    mu_7 = w_gp * (0.30 + 0.90)
    var_7 = 1.0 - 2.0 * k10 * w_gp
    sd_7 = math.sqrt(var_7)

    z1 = 0.25 * 101.5 + 0.75 * 100.0
    z2 = 0.25 * 102.0 + 0.75 * z1

    ell_4 = 0.100 / (math.pi * (0.310**2))

    return {
        f"{CID}-1:affine-fiducial-table": {
            "dof": 4.0,
            "rot_err": 280.0 * 0.00025,
            "rss": rss_positioning_mm(0.045, 0.035, 280.0, 0.00025),
            "collinear": "0",
        },
        f"{CID}-2:air-displacement-table": {
            "dph": 1260.0 * G_ACCEL * 0.060,
            "dv_ul": boyle_deficit_ul(200.0, 1260.0, 60.0),
            "pct_err": boyle_deficit_pct(200.0, 50.0, 1260.0, 60.0),
            "altitude": "0",
        },
        f"{CID}-3:capillary-bond-table": {
            "hc_mm": ((2.0 * 0.072 * math.cos(math.radians(60.0))) / (1000.0 * G_ACCEL * 0.00030)) * 1000.0,
            "bo": (1000.0 * G_ACCEL * (0.00030**2)) / 0.072,
            "regime": "0",
        },
        f"{CID}-4:metrology-settling-bl": {
            "settling_s": 4.0 / (0.65 * 2.0 * math.pi * 8.0),
            "path_cm": ell_4,
            "conc_um": (0.780 / (16000.0 * ell_4)) * 1e6,
            "meniscus": "0",
        },
        f"{CID}-5:fsm-deadlock-table": {"avail": 2.0, "need_a": 3.0, "safe_seq": "0"},
        f"{CID}-6:littles-law-table": {"w_min": 30.0, "util_pct": 93.75, "speedup": "0"},
        f"{CID}-7:gp-variance-ucb-table": {
            "post_var": var_7,
            "post_sd": sd_7,
            "ucb": mu_7 + 2.0 * sd_7,
            "var_dep": "0",
        },
        f"{CID}-8:stopping-mismatch-table": {"ei_ratio": 0.70, "noise_ratio": 40.0, "action": "0"},
        f"{CID}-9:anomaly-ewma-mad": {
            "z2": z2,
            "mod_z": (0.850 - 0.500) / (1.4826 * 0.020),
            "waveform": "0",
        },
        f"{CID}-10:interlock-fault-table": {
            "p_ind": 0.015 * 0.015,
            "p_ccf": ((1.0 - 0.050) ** 2) * (0.015**2) + 0.050 * 0.015,
            "tray_margin": 30.0,
            "broken_wire": "0",
        },
        f"{CID}-11:provenance-audit-table": {"wells_total": 1536.0, "corrupt_mean": 80.0, "pseudorep": "0"},
        f"{CID}-12:lab-reconciliation": {
            "lh04_vgrav": gravimetric_true_ul(
                float(lh04["gravimetric_delta_mg"]), float(lh04["fluid_density_kg_m3"]) / 1000.0
            ),
            "lh03_c_um": beer_lambert_conc_m(
                float(lh03["absorbance_au"]),
                float(lh03["molar_absorptivity_m_cm"]),
                float(lh03["pathlength_cm"]),
            )
            * 1e6,
            "lh03_wres": float(lh03["cycle_time_s"]) * float(lh03["incubator_wip_plates"]),
            "lh04_diag": "0",
        },
        f"{CID}-13:pareto-tradeoff-table": {
            "p1_tp": 18.0,
            "upgraded_tp": 3600.0 / 210.0,
            "pareto": "0",
        },
        f"{CID}-14:bom-cost-table": {
            "c_open": 2400.0 / 3000.0 + 15.0 / 50.0 + 1.20,
            "c_base": 60000.0 / 3000.0 + 600.0 / 200.0 + 1.20,
            "microstep": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "alpha_hp": hagen_poiseuille_pa(float(ra["viscosity_mpa_s"]), float(ra["tip_length_mm"]), float(ra["flow_rate_ul_s"]), float(ra["tip_radius_mm"])),
            "beta_hp": hagen_poiseuille_pa(float(rb["viscosity_mpa_s"]), float(rb["tip_length_mm"]), float(rb["flow_rate_ul_s"]), float(rb["tip_radius_mm"])),
            "alpha_tp": bottleneck_tp_pph(float(ra["t_pipette_s"]), float(ra["t_reader_s"]), float(ra["t_inc_s"]), int(ra["incubator_slots"])),
            "beta_wd": watchdog_margin_s(float(rb["t_wd_s"]), float(rb["t_poll_s"]), float(rb["t_actuate_s"])),
            "decision": "0",
        },
        f"{CID}-15:end-to-end-table": {
            "boyle_pct": boyle_deficit_pct(220.0, 100.0, 1020.0, 50.0),
            "hp_pa": hagen_poiseuille_pa(6.00, 12.0, 50.0, 0.30),
            "tp_pph": bottleneck_tp_pph(220.0, 150.0, 1100.0, 5),
            "dominant": "0",
        },
        f"{CID}-16:case-identifiability-table": {
            "true_mean": 0.800,
            "corrupt_mean": 0.600,
            "root_cause": "0",
        },
    }


def test_autonomous_labs_automation_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "robotics-mechatronics",
        "instrumentation-and-sensors",
        "programming",
        "statistics",
        "lab-measurement",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6
    assert len({q["type"] for q in BANK.values()}) == 7
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    expected_sources = {
        "autolab-mit-ocw-2-12-syllabus",
        "autolab-mit-ocw-2-12-notes",
        "autolab-mit-ocw-2-017j-syllabus",
        "autolab-mit-ocw-16-410-syllabus",
        "autolab-mit-ocw-16-842-syllabus",
        "autolab-mit-ocw-20-109-syllabus",
        "autolab-mit-ocw-5-310-syllabus",
        "autolab-mit-ocw-2-25-syllabus",
        "autolab-mit-ocw-15-053-syllabus",
        "autolab-mit-ocw-6-867-syllabus",
        "autolab-nist-tn1297-uncertainty",
        "autolab-nist-handbook-pmc",
        "autolab-openstax-uphy1-ch14",
        "autolab-scikit-learn-gp",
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
    for term in ("safety certification", "21 cfr part 11", "clinical", "human dosing", "unreviewed", "formative-only"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_autonomous_labs_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    bare = {k: v for k, v in item.items() if k != "randomization"}
    assert grade(bare, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 0.5, unit)
    assert not grade(bare, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_autonomous_labs_variants_recompute_and_grade(key: tuple[str, str], expected: tuple[float, str]):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0 + 0.5, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_autonomous_labs_data_interpretation_items_recompute_and_grade(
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


def test_autonomous_labs_choice_and_structured_items_grade():
    for qid, item in BANK.items():
        if item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=key)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in key][:1]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=str(ans))).correct, qid
            wrong = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=str(wrong))).correct, qid
        elif item["type"] == "structured":
            good = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=good)).correct, qid
            first = next(iter(good))
            bad = "1" if good[first] == "0" else "0"
            assert not grade(item, AttemptRequest(response={**good, first: bad})).correct, qid


def test_autonomous_labs_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/liquid-handling-traces.csv")
    assert len(traces) == 6
    lh05 = next(r for r in traces if r["record_id"] == "LH05")
    assert lh05["gravimetric_delta_mg"] == "" and lh05["absorbance_au"] == ""
    assert lh05["evidence_status"] == "gravimetric-optical-unrecorded"

    lh04 = next(r for r in traces if r["record_id"] == "LH04")
    v_asp_04 = float(lh04["target_vol_ul"]) - boyle_deficit_ul(
        float(lh04["dead_vol_ul"]), float(lh04["fluid_density_kg_m3"]), float(lh04["head_height_mm"])
    )
    v_grav_04 = gravimetric_true_ul(float(lh04["gravimetric_delta_mg"]), float(lh04["fluid_density_kg_m3"]) / 1000.0)
    assert abs(v_asp_04 - v_grav_04) > 9.0
    assert lh04["evidence_status"] == "boyle-gravimetric-mismatch"

    for r in load_csv("assignments/autolab-workcell-rehearsal.csv"):
        passes = (
            rss_positioning_mm(float(r["sigma_stage_mm"]), float(r["sigma_fid_mm"]), float(r["arm_length_mm"]), float(r["sigma_theta_rad"])) <= 0.120
            and boyle_deficit_pct(float(r["dead_vol_ul"]), float(r["target_vol_ul"]), float(r["fluid_density_kg_m3"]), float(r["head_height_mm"])) <= 2.00
            and hagen_poiseuille_pa(float(r["viscosity_mpa_s"]), float(r["tip_length_mm"]), float(r["flow_rate_ul_s"]), float(r["tip_radius_mm"])) <= 6000.0
            and bottleneck_tp_pph(float(r["t_pipette_s"]), float(r["t_reader_s"]), float(r["t_inc_s"]), int(r["incubator_slots"])) >= 15.0
            and watchdog_margin_s(float(r["t_wd_s"]), float(r["t_poll_s"]), float(r["t_actuate_s"])) >= 0.300
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    for r in load_csv("assessment-specs/autolab-workcell-candidates.csv"):
        passes = (
            rss_positioning_mm(float(r["sigma_stage_mm"]), float(r["sigma_fid_mm"]), float(r["arm_length_mm"]), float(r["sigma_theta_rad"])) <= 0.150
            and boyle_deficit_pct(float(r["dead_vol_ul"]), float(r["target_vol_ul"]), float(r["fluid_density_kg_m3"]), float(r["head_height_mm"])) <= 2.50
            and hagen_poiseuille_pa(float(r["viscosity_mpa_s"]), float(r["tip_length_mm"]), float(r["flow_rate_ul_s"]), float(r["tip_radius_mm"])) <= 8000.0
            and bottleneck_tp_pph(float(r["t_pipette_s"]), float(r["t_reader_s"]), float(r["t_inc_s"]), int(r["incubator_slots"])) >= 12.0
            and watchdog_margin_s(float(r["t_wd_s"]), float(r["t_poll_s"]), float(r["t_actuate_s"])) >= 0.250
        )
        if passes:
            project_passing.append(r["candidate_id"])
    assert project_passing == ["C_A", "C_D"]

    guide = (COURSE / "assignments/closed-loop-assay-project-guide.md").read_text(encoding="utf-8")
    assert "C_A" in guide and "C_D" in guide
    assert "C_B" in guide and "11029.4" in guide


def test_autonomous_labs_automation_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-6:symbolic-batch-liquid-handler-throughput",
            "1 / (t_setup / N + t_well)",
            "N / t_setup + 1 / t_well",
        ),
        (
            f"{CID}-2:symbolic-dilution-stock-volume",
            "(C2 / C1) * V2",
            "C1 * V2 / C2",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True
        assert canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True
        assert equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-6:graph-assay-throughput-vs-batch-size",
        f"{CID}-4:graph-gravimetric-dispense-linearity",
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
        assert full_res.score == pytest.approx(item["points"])
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 100.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 100.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0) for p in pts},
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
