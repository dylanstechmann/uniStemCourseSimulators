"""Immunology 0.4.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import base64
import csv
import io
import json
import math
import os
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/immunology"
CID = "immunology"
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
REGISTRY_PATH = Path(
    os.environ.get("COURSELAB_SOURCE_REGISTRY") or (ROOT / "content/sources/registry.json")
)
REGISTRY = {
    s["id"]: s for s in json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["sources"]
}

R_KJ = 8.31446e-3
T_PHYS = 310.0
RT_310 = R_KJ * T_PHYS

EXPECTED_SOURCES = {
    "immuno-mit-ocw-hst-176-fall-2005-syllabus",
    "immuno-mit-ocw-hst-176-fall-2005-calendar",
    "immuno-mit-ocw-hst-176-fall-2005-lectures",
    "immuno-mit-ocw-7-016-fall-2018-syllabus",
    "immuno-mit-ocw-7-05-spring-2020-syllabus",
    "immuno-openstax-microbiology-ch17",
    "immuno-openstax-microbiology-ch18",
    "immuno-openstax-ap2e-ch21",
    "immuno-openstax-biology2e-ch42",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def hill_response(s: float, k_half: float, n: float, r_max: float = 1.0) -> float:
    return r_max * (s ** n) / ((s ** n) + (k_half ** n))


def mac_lysis_prob(lam: float, k_hits: int = 1) -> float:
    surv = sum((lam ** j) * math.exp(-lam) / math.factorial(j) for j in range(k_hits))
    return 1.0 - surv


def dg_from_kd_m(kd_m: float, t_k: float = T_PHYS) -> float:
    return R_KJ * t_k * math.log(kd_m)


def kd_eff_bivalent(kd_mono: float, c_eff: float) -> float:
    return kd_mono / (1.0 + c_eff / kd_mono)


def tcr_discrim_ratio(kp: float, koff_self: float, koff_ag: float, steps: int) -> float:
    return ((kp + koff_self) / (kp + koff_ag)) ** steps


def e_crit_ode(beta_t0_p_over_c: float, delta: float, k_e: float) -> float:
    return (beta_t0_p_over_c - delta) / k_e


def elisa_4pl_x(y: float, a_asym: float, d_asym: float, c_ec50: float, b_slope: float) -> float:
    return c_ec50 * (((a_asym - d_asym) / (y - d_asym) - 1.0) ** (1.0 / b_slope))


def flow_comp_2x2(y1: float, y2: float, s12: float, s21: float) -> tuple[float, float]:
    det = 1.0 - s12 * s21
    return (y1 - s21 * y2) / det, (y2 - s12 * y1) / det


def poisson_extinction_fixed_point(r0: float) -> float:
    q = 0.0
    for _ in range(300):
        q = math.exp(r0 * (q - 1.0))
    return q


def geometric_extinction(r0: float) -> float:
    return 1.0 / r0


def mutant_generation_probability(u: float, burst: float, infected: float) -> float:
    return 1.0 - math.exp(-u * burst * infected)


def logistic_escape_time(delta_r: float, x0: float, x_target: float) -> float:
    return math.log((x_target * (1.0 - x0)) / (x0 * (1.0 - x_target))) / delta_r


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/immune-binding-flow-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/immune-assay-rehearsal.csv")}

    im02 = traces["IM02"]
    im03 = traces["IM03"]
    im02_kd = (float(im02["koff_per_s"]) / float(im02["kon_per_m_s"])) * 1e9
    im03_x4pl = elisa_4pl_x(
        float(im03["elisa_y_obs"]),
        float(im03["elisa_a"]),
        float(im03["elisa_d"]),
        float(im03["elisa_c_nm"]),
        float(im03["elisa_b"]),
    )

    ra = rehearsal["R_ALPHA"]
    ra_kd = (float(ra["koff_ag_per_s"]) / float(ra["kon_per_m_s"])) * 1e9
    ra_kdeff = kd_eff_bivalent(ra_kd, float(ra["ceff_nm"]))
    ra_phi = tcr_discrim_ratio(
        float(ra["kp_per_s"]),
        float(ra["koff_self_per_s"]),
        float(ra["koff_ag_per_s"]),
        int(ra["proofreading_steps"]),
    )

    g11 = 0.30 + 0.090 * 10.0
    a_crit_11 = (12.0 - math.sqrt(12.0 ** 2 - 4.0 * (g11 ** 2) * (4.0 ** 2))) / (2.0 * g11)

    tr1_d = -(0.040 + 0.060)
    det1_d = 0.040 * 0.060 + 0.0040
    td1_d = 2.0 * math.pi / (0.5 * math.sqrt(4.0 * det1_d - tr1_d ** 2))
    h_base_4d = -2.0 * (0.35 * math.log2(0.35) + 0.15 * math.log2(0.15))
    h_mut_5d = (0.750 ** 2) / (0.750 ** 2 + 0.500 ** 2)
    h_wt_5d = (0.250 ** 2) / (0.250 ** 2 + 0.500 ** 2)
    g50_5d = math.log2(1.0 / 0.0050) / ((4.0 - 1.0) * (h_mut_5d - h_wt_5d))
    pe_10d = 0.60 * 120.0 / 48.0
    da_10d = 0.012 * (120.0 ** 2) / 48.0
    geff_11d = 0.25 + 0.050 * 15.0
    acrit_11d = (15.0 - math.sqrt(15.0 ** 2 - 4.0 * (geff_11d ** 2) * (6.0 ** 2))) / (2.0 * geff_11d)
    du_11d = (
        0.5 * geff_11d * (acrit_11d ** 2)
        - 15.0 * acrit_11d
        + 15.0 * 6.0 * math.atan(acrit_11d / 6.0)
    )
    deff_12d = 0.50 + 0.025 * 20.0
    lam_12d = 0.5 * (-(deff_12d + 4.0) + math.sqrt((deff_12d - 4.0) ** 2 + 4.0 * 12.0))

    return {
        "immunology-1:prr-occupancy": (15.0 / (15.0 + 10.0), ""),
        "immunology-1:ikba-halflife": (math.log(2.0) / 0.05776, "min"),
        "immunology-1:nfkb-damped-period": (td1_d, "min"),
        "immunology-2:c3b-amplification": (150.0 * math.exp((0.210 - 0.060) * 16.0), ""),
        "immunology-2:mac-single-hit": (mac_lysis_prob(1.80, 1), ""),
        "immunology-2:factor-h-critical-threshold": ((0.088 / 0.140 - 0.200) / 0.0045, "nM"),
        "immunology-3:mhc-delta-g": (dg_from_kd_m(2.0e-8), "kJ/mol"),
        "immunology-3:competitive-loading": (4.0 / (1.0 + 4.0 + 5.0), ""),
        "immunology-3:cheng-prusoff-kd": (148.0 / (1.0 + 52.0 / 16.0), "nM"),
        "immunology-4:combinatorial-vdj": (45.0 * 20.0 * 6.0 * 30.0 * 4.0, ""),
        "immunology-4:diploid-productive": (1.0 - (1.0 - 0.280) ** 2, ""),
        "immunology-4:tdt-shannon-entropy": (math.log2(1.0e6) + 6.0 * h_base_4d, ""),
        "immunology-5:poisson-shm-p1": (0.50 * math.exp(-0.50), ""),
        "immunology-5:clonal-takeover-ratio": (0.020 * (1.40 ** 12), ""),
        "immunology-5:gc-takeover-cycles": (g50_5d, ""),
        "immunology-6:bivalent-avidity": (kd_eff_bivalent(25.0, 475.0), "nM"),
        "immunology-6:spr-kobs": (3.0e5 * 40.0e-9 + 0.0060, "1/s"),
        "immunology-6:fcr-ai-signaling-ratio": ((4.5e4 / 3.2e4) * ((250.0 + 680.0) / (250.0 + 140.0)), ""),
        "immunology-7:tcr-discrimination": (tcr_discrim_ratio(0.50, 1.90, 0.10, 4), ""),
        "immunology-7:agonist-completion": ((0.60 / (0.60 + 0.15)) ** 3, ""),
        "immunology-7:thymic-selection-survival": ((1.0 - 0.0080) ** 200 - (1.0 - 0.012) ** 200, ""),
        "immunology-8:toggle-rho": (15.0 / (1.20 * 2.50), ""),
        "immunology-8:polarized-ratio": (4.791 / (5.00 / (1.0 + 4.791 ** 2)), ""),
        "immunology-8:pitchfork-jacobian-eigenvalue": (0.80 * ((2.0 * (1.50 ** 2)) / (1.0 + 1.50 ** 2) - 1.0), ""),
        "immunology-9:ctl-surviving-fraction": (math.exp(-2.0e-5 * 2.5e4 * 3.0), ""),
        "immunology-9:nk-missing-self": ((1.20 * 0.75 - 0.15) / 1.50, ""),
        "immunology-9:holling-integrated-clearance-time": (
            (6.0e4 * math.log(1.8e5 / 3.0e4) + (1.8e5 - 3.0e4)) / (2.40 * 1.5e4),
            "",
        ),
        "immunology-10:siga-steady-state": ((0.050 * 80.0 * (90.0 / 120.0)) / (0.060 * 0.50), "nM"),
        "immunology-10:chemokine-lambda": (math.sqrt(72.0 / 0.020), "μm"),
        "immunology-10:barrier-damkohler-attenuation": (
            math.exp(-0.5 * (math.sqrt(pe_10d ** 2 + 4.0 * da_10d) - pe_10d)),
            "",
        ),
        "immunology-11:tolerance-separatrix": (a_crit_11, ""),
        "immunology-11:treg-depletion-shift": (((12.0 / 8.0) - 0.30) / 0.090, ""),
        "immunology-11:tolerance-potential-barrier": (du_11d, ""),
        "immunology-12:ecrit-threshold": (e_crit_ode(3.20, 0.40, 0.040), ""),
        "immunology-12:r-eff-with-effectors": (3.20 / (0.40 + 0.040 * 90.0), ""),
        "immunology-12:exact-early-growth-eigenvalue": (lam_12d, ""),
        "immunology-13:elisa-4pl-invert": (elisa_4pl_x(1.70, 0.10, 2.50, 15.0, 1.00), "nM"),
        "immunology-13:flow-comp-x1": (flow_comp_2x2(1150.0, 440.0, 0.20, 0.15)[0], ""),
        "immunology-14:im02-kd-kin": (im02_kd, "nM"),
        "immunology-14:im03-elisa-x": (im03_x4pl, "nM"),
        "immunology-project-guide:rehearsal-kd-eff": (ra_kdeff, "nM"),
        "immunology-project-guide:rehearsal-phi-disc": (ra_phi, ""),
        "immunology-15:sparse-perturbation-kd": (kd_eff_bivalent(10.0, 25.0), "nM"),
        "immunology-15:identifiability-ratio": (kd_eff_bivalent(25.0, 25.0) / kd_eff_bivalent(10.0, 25.0), ""),
        "immunology-16:poisson-extinction-fixedpoint": (poisson_extinction_fixed_point(1.80), ""),
        "immunology-16:poisson-establishment": (1.0 - poisson_extinction_fixed_point(2.50), ""),
        "immunology-16:geometric-establishment": (1.0 - geometric_extinction(2.40), ""),
        "immunology-16:pgf-second-iterate": (math.exp(2.0 * (math.exp(-2.0) - 1.0)), ""),
        "immunology-16:offspring-variance-extinction-gap": (
            geometric_extinction(2.0) - poisson_extinction_fixed_point(2.0),
            "",
        ),
        "immunology-17:mutant-generation-probability": (
            mutant_generation_probability(1.5e-5, 80.0, 4000.0),
            "",
        ),
        "immunology-17:mutant-emergence-probability": ((1.0 - math.exp(-2.0)) * (2.0 * 0.12), ""),
        "immunology-17:logistic-escape-time": (logistic_escape_time(0.20, 0.001, 0.25), ""),
        "immunology-17:growth-advantage-escape-time": (
            logistic_escape_time(0.40 - 0.10, 0.01, 0.50),
            "",
        ),
        "immunology-17:selective-advantage-ratio": ((0.50 - 0.20) / 0.20, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    return {
        ("immunology-1:prr-occupancy", "v1"): (24.0 / (24.0 + 8.0), ""),
        ("immunology-1:prr-occupancy", "v2"): (5.0 / (5.0 + 20.0), ""),
        ("immunology-1:ikba-halflife", "v1"): (math.log(2.0) / 0.04621, "min"),
        ("immunology-1:ikba-halflife", "v2"): (math.log(2.0) / 0.06931, "min"),
        ("immunology-2:c3b-amplification", "v1"): (100.0 * math.exp(0.150 * 20.0), ""),
        ("immunology-2:c3b-amplification", "v2"): (250.0 * math.exp(0.100 * 15.0), ""),
        ("immunology-2:mac-single-hit", "v1"): (mac_lysis_prob(2.50, 1), ""),
        ("immunology-2:mac-single-hit", "v2"): (mac_lysis_prob(0.90, 1), ""),
        ("immunology-3:mhc-delta-g", "v1"): (dg_from_kd_m(5.0e-9), "kJ/mol"),
        ("immunology-3:mhc-delta-g", "v2"): (dg_from_kd_m(1.0e-7), "kJ/mol"),
        ("immunology-4:combinatorial-vdj", "v1"): (50.0 * 24.0 * 6.0 * 40.0 * 5.0, ""),
        ("immunology-4:combinatorial-vdj", "v2"): (30.0 * 15.0 * 5.0 * 25.0 * 4.0, ""),
        ("immunology-5:poisson-shm-p1", "v1"): (0.60 * math.exp(-0.60), ""),
        ("immunology-5:poisson-shm-p1", "v2"): (0.30 * math.exp(-0.30), ""),
        ("immunology-5:clonal-takeover-ratio", "v1"): (0.010 * (1.50 ** 12), ""),
        ("immunology-5:clonal-takeover-ratio", "v2"): (0.050 * (1.30 ** 10), ""),
        ("immunology-6:bivalent-avidity", "v1"): (kd_eff_bivalent(20.0, 380.0), "nM"),
        ("immunology-6:bivalent-avidity", "v2"): (kd_eff_bivalent(15.0, 435.0), "nM"),
        ("immunology-7:tcr-discrimination", "v1"): (tcr_discrim_ratio(0.50, 1.75, 0.25, 4), ""),
        ("immunology-7:tcr-discrimination", "v2"): (tcr_discrim_ratio(0.40, 1.60, 0.10, 3), ""),
        ("immunology-8:toggle-rho", "v1"): (18.0 / (1.50 * 2.00), ""),
        ("immunology-8:toggle-rho", "v2"): (12.0 / (1.00 * 3.00), ""),
        ("immunology-9:ctl-surviving-fraction", "v1"): (math.exp(-1.5e-5 * 3.0e4 * 4.0), ""),
        ("immunology-9:ctl-surviving-fraction", "v2"): (math.exp(-1.0e-5 * 2.0e4 * 5.0), ""),
        ("immunology-10:siga-steady-state", "v1"): ((0.040 * 100.0 * (60.0 / 80.0)) / (0.050 * 0.50), "nM"),
        ("immunology-10:siga-steady-state", "v2"): ((0.060 * 50.0 * (100.0 / 150.0)) / (0.040 * 0.50), "nM"),
        ("immunology-11:tolerance-separatrix", "v1"): ((10.0 - math.sqrt(100.0 - 64.0)) / 2.0, ""),
        ("immunology-11:tolerance-separatrix", "v2"): ((15.0 - math.sqrt(225.0 - 144.0)) / 2.0, ""),
        ("immunology-12:ecrit-threshold", "v1"): (e_crit_ode(2.40, 0.40, 0.050), ""),
        ("immunology-12:ecrit-threshold", "v2"): (e_crit_ode(3.50, 0.50, 0.030), ""),
        ("immunology-13:elisa-4pl-invert", "v1"): (elisa_4pl_x(0.90, 0.10, 2.50, 12.0, 1.00), "nM"),
        ("immunology-13:elisa-4pl-invert", "v2"): (elisa_4pl_x(1.80, 0.20, 2.20, 10.0, 2.00), "nM"),
        ("immunology-13:flow-comp-x1", "v1"): (flow_comp_2x2(950.0, 400.0, 0.25, 0.10)[0], ""),
        ("immunology-13:flow-comp-x1", "v2"): (flow_comp_2x2(1300.0, 500.0, 0.30, 0.10)[0], ""),
        ("immunology-15:sparse-perturbation-kd", "v1"): (kd_eff_bivalent(25.0, 25.0), "nM"),
        ("immunology-15:sparse-perturbation-kd", "v2"): (kd_eff_bivalent(10.0, 40.0), "nM"),
        ("immunology-16:poisson-extinction-fixedpoint", "v1"): (
            poisson_extinction_fixed_point(2.40),
            "",
        ),
        ("immunology-16:poisson-extinction-fixedpoint", "v2"): (
            poisson_extinction_fixed_point(3.00),
            "",
        ),
        ("immunology-16:poisson-establishment", "v1"): (1.0 - poisson_extinction_fixed_point(2.00), ""),
        ("immunology-16:poisson-establishment", "v2"): (1.0 - poisson_extinction_fixed_point(4.00), ""),
        ("immunology-16:geometric-establishment", "v1"): (1.0 - geometric_extinction(1.50), ""),
        ("immunology-16:geometric-establishment", "v2"): (1.0 - geometric_extinction(4.00), ""),
        ("immunology-16:pgf-second-iterate", "v1"): (
            math.exp(1.5 * (math.exp(-1.5) - 1.0)),
            "",
        ),
        ("immunology-16:pgf-second-iterate", "v2"): (
            math.exp(2.5 * (math.exp(-2.5) - 1.0)),
            "",
        ),
        ("immunology-17:mutant-generation-probability", "v1"): (
            mutant_generation_probability(1.0e-5, 100.0, 5000.0),
            "",
        ),
        ("immunology-17:mutant-generation-probability", "v2"): (
            mutant_generation_probability(2.0e-5, 120.0, 2500.0),
            "",
        ),
        ("immunology-17:mutant-emergence-probability", "v1"): (
            (1.0 - math.exp(-5.0)) * (2.0 * 0.15),
            "",
        ),
        ("immunology-17:mutant-emergence-probability", "v2"): (
            (1.0 - math.exp(-1.5)) * (2.0 * 0.08),
            "",
        ),
        ("immunology-17:logistic-escape-time", "v1"): (logistic_escape_time(0.20, 0.001, 0.50), ""),
        ("immunology-17:logistic-escape-time", "v2"): (logistic_escape_time(0.40, 0.005, 0.50), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/immune-binding-flow-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/immune-assay-rehearsal.csv")}

    im04, im06 = traces["IM04"], traces["IM06"]
    im04_kd = (float(im04["koff_per_s"]) / float(im04["kon_per_m_s"])) * 1e9
    im06_x4pl = elisa_4pl_x(
        float(im06["elisa_y_obs"]),
        float(im06["elisa_a"]),
        float(im06["elisa_d"]),
        float(im06["elisa_c_nm"]),
        float(im06["elisa_b"]),
    )
    im06_x1, _ = flow_comp_2x2(
        float(im06["flow_y1"]), float(im06["flow_y2"]), float(im06["spill_12"]), float(im06["spill_21"])
    )

    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]
    ra_ecrit = e_crit_ode(float(ra["beta_t0_p_over_c"]), float(ra["delta_per_day"]), float(ra["k_e_per_cell_day"]))
    ra_margin = float(ra["e_eff_cells"]) / ra_ecrit
    ra_x1, _ = flow_comp_2x2(float(ra["flow_y1"]), float(ra["flow_y2"]), float(ra["spill_12"]), float(ra["spill_21"]))
    rb_kd = (float(rb["koff_ag_per_s"]) / float(rb["kon_per_m_s"])) * 1e9
    rb_kdeff = kd_eff_bivalent(rb_kd, float(rb["ceff_nm"]))
    rb_x1, _ = flow_comp_2x2(float(rb["flow_y1"]), float(rb["flow_y2"]), float(rb["spill_12"]), float(rb["spill_21"]))

    g11 = 1.20
    a_high_11 = (12.0 + math.sqrt(144.0 - 4.0 * (g11 ** 2) * 16.0)) / (2.0 * g11)

    return {
        "immunology-1:hill-switch-table": {
            "resp": hill_response(0.600, 0.500, 4.0, 120.0),
            "sratio": 81.0 ** 0.25,
            "logic": "0",
        },
        "immunology-2:convertase-and-two-hit": {
            "flux": (3.00 * 15.0 * 10.0) / (5.00 + 10.0),
            "lysis2": mac_lysis_prob(2.00, 2),
            "reg": "0",
        },
        "immunology-3:anchor-mutation-table": {
            "ddg": RT_310 * math.log(160.0 / 8.0),
            "thalf_h": (math.log(2.0) / 5.0e-5) / 3600.0,
            "chaperone": "0",
        },
        "immunology-4:junctional-and-sampling": {
            "ntot": 500000.0 * 1024.0,
            "fsamp": 1.0 - math.exp(-0.30),
            "rss": "0",
        },
        "immunology-5:lz-antigen-capture": {
            "theta_wt": 15.0 / (15.0 + 60.0),
            "theta_mut": 15.0 / (15.0 + 5.0),
            "zone": "0",
        },
        "immunology-6:avidity-and-fcrn": {
            "alpha": 1.0 + 490.0 / 10.0,
            "thalf": math.log(2.0) / (0.3466 * 0.200),
            "ph_salvage": "0",
        },
        "immunology-7:thymic-and-cd28": {
            "fcd28": 2.00 / (1.0 + 2.00 + 7.00),
            "koff_neg": 1.0 / 1.50,
            "fate": "0",
        },
        "immunology-8:bifurcation-and-lineages": {
            "rhocrit": 3.0 / (2.0 ** (4.0 / 3.0)),
            "sym_rho": 2.00 * (1.0 + 2.00 ** 3),
            "th17_treg": "0",
        },
        "immunology-9:serial-killing-and-hits": {
            "vmax": 60.0 / 15.0,
            "plys": mac_lysis_prob(3.00, 1),
            "regime": "0",
        },
        "immunology-10:peclet-and-trm": {
            "pe": (0.30 * 120.0) / 45.0,
            "trm_fold": (0.27 + 0.030) / (0.030 + 0.030),
            "pigr": "0",
        },
        "immunology-11:tolerance-and-hypersensitivity": {
            "ahigh": a_high_11,
            "disc": 12.0 / (2.0 * 1.20 * 4.0),
            "hyper": "0",
        },
        "immunology-12:neutralization-coupling": {
            "r0_base": 3.00 / 0.50,
            "ecrit_neut": e_crit_ode(1.80, 0.50, 0.050),
            "qss": "0",
        },
        "immunology-13:lob-lod-and-spread": {
            "lob": 0.120 + 1.645 * 0.025,
            "lod": 0.120 + 3.0 * 0.025,
            "x2": flow_comp_2x2(1000.0, 400.0, 0.25, 0.10)[1],
            "spread": "0",
        },
        "immunology-14:lab-reconciliation": {
            "im04_kd_kin": im04_kd,
            "im06_x4pl": im06_x4pl,
            "im06_x1": im06_x1,
            "im04_diag": "0",
        },
        "immunology-project-guide:rehearsal-full-reconcile": {
            "alpha_margin": ra_margin,
            "alpha_x1": ra_x1,
            "beta_kd_eff": rb_kdeff,
            "beta_x1": rb_x1,
            "decision": "0",
        },
        "immunology-15:model-identifiability": {
            "raw_y2": 0.25 * 1600.0,
            "ecrit_shift": e_crit_ode(1.80, 0.40, 0.050),
            "correlate": "0",
        },
        "immunology-16:geometric-offspring-table": {
            "q_ext": geometric_extinction(3.00),
            "p_est": 1.0 - geometric_extinction(3.00),
            "offspring_var": 3.00 * (1.0 + 3.00),
            "dist_choice": "0",
        },
        "immunology-17:mutation-supply-table": {
            "n_rep": 200.0 * 3000.0,
            "mean_mutants": 5.0e-6 * 200.0 * 3000.0,
            "p_mut": 1.0 - math.exp(-(5.0e-6 * 200.0 * 3000.0)),
            "supply_choice": "0",
        },
    }


def test_immunology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == ("immunology", "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["grading_policy"]["categories"] == []
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["workload"]["estimated_hours_per_week"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["cell-biology", "molecular-biology"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["physiology"]

    assert len(MANIFEST["modules"]) == 18 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 7 and len(MANIFEST["lesson_objectives"]) == 54
    assert len(BANK) == 136 and len(CARDS) == 84 and len(CASES) == 6
    assert len({q["type"] for q in BANK.values()}) == 8
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 3
    assert sum(1 for q in BANK.values() if q.get("randomization", {}).get("seeded")) == 25
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 50
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    all_card_objs = {oid for c in CARDS for oid in c["objective_ids"]}
    all_lesson_objs = {o["id"] for o in MANIFEST["lesson_objectives"]}
    assert all_card_objs == all_lesson_objs

    assert len(SOURCE_MAP["modules"]) == 18
    assert EXPECTED_SOURCES <= set(REGISTRY)
    for sid in EXPECTED_SOURCES:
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
        ("question-bank.schema.json", {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())}),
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
    for term in ("clinical", "fda/ema", "dosing", "unreviewed", "formative-only"):
        assert term in scope_text

    # Guardrail against accidental R4 operational or clinical trial recipes across readings.
    forbidden_patterns = (
        re.compile(r"\bphase\s+(?:i|ii|iii)\s+(?:clinical\s+)?trial\b", re.IGNORECASE),
        re.compile(r"\bmg/kg\b", re.IGNORECASE),
        re.compile(r"\bmcg/kg\b", re.IGNORECASE),
        re.compile(r"\bpatient\s+diagnostic\s+cutoff\b", re.IGNORECASE),
    )
    for md_path in sorted(COURSE.rglob("*.md")):
        txt = md_path.read_text(encoding="utf-8")
        for rx in forbidden_patterns:
            assert not rx.search(txt), f"Unexpected R4 phrase {rx.pattern} in {md_path.name}"


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_immunology_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_immunology_seeded_variants_recompute_and_grade(key: tuple[str, str], expected: tuple[float, str]):
    qid, vid = key
    val, unit = expected
    base = BANK[qid]
    variant = next(v for v in base["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in base.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_immunology_data_interpretation_items_recompute_and_grade(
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


def test_immunology_choice_structured_and_file_upload_items_grade():
    for item in BANK.values():
        if item["type"] in {"single_choice", "multiple_select"}:
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, item["id"]
            wrong = (
                (ans + 1) % len(item["options"])
                if item["type"] == "single_choice"
                else [i for i in range(len(item["options"])) if i not in ans][:1]
            )
            assert not grade(item, AttemptRequest(response=wrong)).correct, item["id"]
        elif item["type"] == "structured":
            resp = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=resp)).correct, item["id"]
            first_fid = next(iter(resp))
            assert not grade(item, AttemptRequest(response={**resp, first_fid: "1"})).correct

    upload_item = BANK["immunology-14:lab-summary-upload"]
    traces = {r["record_id"]: r for r in load_csv("labs/immune-binding-flow-traces.csv")}
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["record_id", "kd_kin_nm", "elisa_x_nm", "comp_x1", "comp_x2"])
    for rid in ("IM01", "IM02", "IM03", "IM06"):
        row = traces[rid]
        kd_kin = (float(row["koff_per_s"]) / float(row["kon_per_m_s"])) * 1e9
        x4pl = elisa_4pl_x(
            float(row["elisa_y_obs"]),
            float(row["elisa_a"]),
            float(row["elisa_d"]),
            float(row["elisa_c_nm"]),
            float(row["elisa_b"]),
        )
        x1, x2 = flow_comp_2x2(
            float(row["flow_y1"]), float(row["flow_y2"]), float(row["spill_12"]), float(row["spill_21"])
        )
        writer.writerow([rid.lower(), f"{kd_kin:.4f}", f"{x4pl:.4f}", f"{x1:.4f}", f"{x2:.4f}"])
    payload = base64.b64encode(buf.getvalue().encode("utf-8")).decode("ascii")
    res = grade(upload_item, AttemptRequest(response={"content_base64": payload}))
    assert res.correct and res.score == 16.0

    # Mutate one cell and verify rejection
    bad_csv = buf.getvalue().replace("979.4872", "500.0000")
    bad_payload = base64.b64encode(bad_csv.encode("utf-8")).decode("ascii")
    bad_res = grade(upload_item, AttemptRequest(response={"content_base64": bad_payload}))
    assert not bad_res.correct and bad_res.score == 15.0


def test_immunology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/immune-binding-flow-traces.csv")
    assert len(traces) == 6
    im04 = next(r for r in traces if r["record_id"] == "IM04")
    assert im04["evidence_status"] == "spr-equilibrium-mismatch"
    assert (float(im04["koff_per_s"]) / float(im04["kon_per_m_s"])) * 1e9 != float(im04["kd_eq_nm"])
    im05 = next(r for r in traces if r["record_id"] == "IM05")
    assert im05["elisa_y_obs"] == ""
    assert im05["evidence_status"] == "elisa-channel-unrecorded"

    for r in load_csv("assignments/immune-assay-rehearsal.csv"):
        kd = (float(r["koff_ag_per_s"]) / float(r["kon_per_m_s"])) * 1e9
        kdeff = kd_eff_bivalent(kd, float(r["ceff_nm"]))
        phi = tcr_discrim_ratio(
            float(r["kp_per_s"]), float(r["koff_self_per_s"]), float(r["koff_ag_per_s"]), int(r["proofreading_steps"])
        )
        margin = float(r["e_eff_cells"]) / e_crit_ode(
            float(r["beta_t0_p_over_c"]), float(r["delta_per_day"]), float(r["k_e_per_cell_day"])
        )
        x1, _ = flow_comp_2x2(float(r["flow_y1"]), float(r["flow_y2"]), float(r["spill_12"]), float(r["spill_21"]))
        passes = kd <= 20.0 and kdeff <= 0.40 and phi >= 120.0 and margin >= 1.40 and x1 >= 850.0
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    for r in load_csv("assessment-specs/immune-assay-candidates.csv"):
        kd = (float(r["koff_ag_per_s"]) / float(r["kon_per_m_s"])) * 1e9
        kdeff = kd_eff_bivalent(kd, float(r["ceff_nm"]))
        phi = tcr_discrim_ratio(
            float(r["kp_per_s"]), float(r["koff_self_per_s"]), float(r["koff_ag_per_s"]), int(r["proofreading_steps"])
        )
        margin = float(r["e_eff_cells"]) / e_crit_ode(
            float(r["beta_t0_p_over_c"]), float(r["delta_per_day"]), float(r["k_e_per_cell_day"])
        )
        x1, _ = flow_comp_2x2(float(r["flow_y1"]), float(r["flow_y2"]), float(r["spill_12"]), float(r["spill_21"]))
        passes = kd <= 25.0 and kdeff <= 0.50 and phi >= 100.0 and margin >= 1.25 and x1 >= 800.0
        if passes:
            project_passing.append(r["candidate_id"])
    assert project_passing == ["P_A", "P_D"]

    guide = (COURSE / "assignments/immune-assay-design-project-guide.md").read_text(encoding="utf-8")
    assert "P_A" in guide and "P_D" in guide
    assert "P_B" in guide and "59.07" in guide


def test_immunology_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-6:symbolic-bivalent-avidity-kd-eff",
                "K_d1 / (1 + C_eff / K_d1)",
                "K_d1 / (1 + K_d1 / C_eff)",
            ),
            (
                f"{CID}-12:symbolic-host-pathogen-critical-effectors",
                "(beta * T_0 * p - c * delta) / (c * k_E)",
                "(beta * T_0 * p / c + delta) / k_E",
            ),
            (
                f"{CID}-16:symbolic-geometric-establishment",
                "(R_0 - 1) / R_0",
                "1 / R_0",
            ),
            (
                f"{CID}-17:symbolic-selective-advantage",
                "r_M / r_W - 1",
                "r_M / r_W",
            ),
        ],
        (
            f"{CID}-7:graph-tcr-proofreading-completion-vs-off-rate",
            f"{CID}-12:graph-within-host-reff-vs-effector-density",
            f"{CID}-16:graph-establishment-vs-r0",
            f"{CID}-17:graph-escape-time-vs-advantage",
        ),
    )


def test_immunology_structured_rubric_items_grade():
    assert_structured_rubric_items(
        BANK,
        [
            f"{CID}-16:structured-extinction-audit",
            f"{CID}-17:structured-escape-audit",
        ],
    )


def test_immunology_stochastic_extinction_and_escape_arithmetic():
    for r0 in (1.80, 2.40, 3.00):
        q = poisson_extinction_fixed_point(r0)
        assert 0.0 < q < 1.0
        assert q == pytest.approx(math.exp(r0 * (q - 1.0)), abs=1e-12)
    assert geometric_extinction(2.40) == pytest.approx(1.0 / 2.40)
    assert 1.0 - geometric_extinction(2.40) == pytest.approx(0.5833333333333334)
    assert poisson_extinction_fixed_point(2.0) < geometric_extinction(2.0)
    q2 = poisson_extinction_fixed_point(2.0)
    assert q2 == pytest.approx(0.2031878699799799, abs=1e-9)
    assert 1.0 - q2**3 == pytest.approx(0.9916, abs=1e-4)
    for vid, r0 in (("v1", 2.40), ("v2", 3.00)):
        variant = next(
            item
            for item in BANK["immunology-16:poisson-extinction-fixedpoint"]["randomization"]["variants"]
            if item["id"] == vid
        )
        assert variant["solution_spec"]["answer"] == pytest.approx(
            poisson_extinction_fixed_point(r0), abs=1e-9
        )
    t_low = logistic_escape_time(0.10, 0.001, 0.50)
    t_mid = logistic_escape_time(0.20, 0.001, 0.50)
    t_high = logistic_escape_time(0.40, 0.001, 0.50)
    assert t_low > t_mid > t_high > 0.0
    assert t_mid == pytest.approx(math.log(999.0) / 0.20, abs=1e-12)
    assert t_mid == pytest.approx(34.53377389324277, abs=1e-9)
    assert t_high == pytest.approx(t_mid / 2.0, abs=1e-9)
    assert mutant_generation_probability(1.5e-5, 80.0, 4000.0) == pytest.approx(
        0.99177025295098, abs=1e-10
    )
    assert (1.0 - math.exp(-2.0)) * (2.0 * 0.12) == pytest.approx(
        0.20751953202321294, abs=1e-12
    )
