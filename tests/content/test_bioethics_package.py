"""Bioethics 0.3.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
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
COURSE = ROOT / "content/courses/bioethics"
CID = "bioethics"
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
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text(encoding="utf-8"))

EXPECTED_SOURCES = {
    "bioethics-ref-mit-ocw-24-06j-syllabus",
    "bioethics-ref-mit-ocw-24-06j-readings",
    "bioethics-ref-mit-ocw-18-05-syllabus",
    "bioethics-ref-wma-helsinki",
    "bioethics-ref-sep-informed-consent",
    "bioethics-ref-sep-clinical-research",
    "bioethics-ref-sep-privacy",
    "bioethics-ref-nhgri-genomic-privacy",
    "bioethics-ref-sep-ethics-ai",
    "bioethics-ref-who-ai-ethics-health",
    "bioethics-ref-sep-stem-cells",
    "bioethics-ref-isscr-guidelines",
    "bioethics-ref-sep-neuroethics",
    "bioethics-ref-nhgri-genome-editing",
    "bioethics-ref-who-genome-editing",
    "bioethics-ref-nih-osp-biosafety-biosecurity",
    "bioethics-ref-sep-justice-healthcare",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def ppv(r: float, alpha: float, power: float, u: float) -> float:
    beta = 1.0 - power
    return (power * r + u * beta * r) / (power * r + alpha + u * beta * r + u * (1.0 - alpha))


def fpr_chouldechova(p: float, sub_ppv: float, tpr: float) -> float:
    return (p / (1.0 - p)) * ((1.0 - sub_ppv) / sub_ppv) * tpr


def dp_std(n: float, eps: float) -> float:
    return math.sqrt(2.0) / (n * eps)


def u_ede_eta2(u1: float, u2: float) -> float:
    return (2.0 * u1 * u2) / (u1 + u2)


def eval_governance_candidate(row: dict[str, str]) -> dict[str, float]:
    p_val = ppv(
        float(row["pre_study_odds_r"]),
        float(row["alpha_level"]),
        float(row["power_one_minus_beta"]),
        float(row["bias_u"]),
    )
    eps_tot = float(row["dp_queries_k"]) * float(row["dp_epsilon_per_query"])
    dtpr = abs(float(row["tpr_group_a"]) - float(row["tpr_group_b"]))
    el = float(row["p_escape"]) * float(row["cost_escape"]) + float(row["p_misuse"]) * float(
        row["cost_misuse"]
    )
    u_ede = u_ede_eta2(float(row["utility_group_1"]), float(row["utility_group_2"]))
    return {"ppv": p_val, "eps_tot": eps_tot, "dtpr": dtpr, "el": el, "u_ede": u_ede}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/bioethics-governance-traces.csv")}
    reh = {
        r["candidate_id"]: r
        for r in load_csv("assignments/translational-governance-rehearsal.csv")
    }

    z_sum = 1.960 + 0.8416
    eta3_1 = (0.80 * 0.75) / (40.0 * 3.0)
    eta3_2 = (0.80 * 0.90) / (24.0 * 2.0)

    fpr7_a = fpr_chouldechova(0.15, 0.80, 0.85)
    fpr7_b = fpr_chouldechova(0.35, 0.80, 0.85)
    ppr7_a = 0.15 * 0.85 + 0.85 * fpr7_a
    ppr7_b = 0.35 * 0.85 + 0.65 * fpr7_b

    bg02, bg03 = traces["BG02"], traces["BG03"]
    bg02_ppv = ppv(
        float(bg02["pre_study_odds_r"]),
        float(bg02["alpha_level"]),
        float(bg02["power_one_minus_beta"]),
        float(bg02["bias_u"]),
    )
    bg03_std_scaled = dp_std(float(bg03["cohort_size_n"]), float(bg03["dp_epsilon_used"])) * 1.0e3

    rg_a = eval_governance_candidate(reh["RG_ALPHA"])

    r2_17 = 0.80 * (0.05 + 0.40 * 0.95) / (0.20 * (0.80 + 0.40 * 0.20))
    m1_17 = ppv(0.25, 0.005, 0.80, 0.0)
    m2_17 = ppv(r2_17, 0.005, 0.80, 0.40)

    evpi_1 = (0.65 * 78.0 + 0.35 * 22.0) - max(
        0.65 * 42.0 + 0.35 * 22.0, 0.65 * 78.0 + 0.35 * (-26.0)
    )
    tb_2 = (1.0 - 0.30 * (0.50**2)) * (1.0 - 0.25 * (0.50**2)) * (1.0 - 0.20 * (0.50**2))
    seq_3 = (60.0 - (0.40 * 18.0 + 0.60 * 36.0)) / 60.0
    comp_4 = (0.15 * (1.0 - 0.20**5)) / (0.15 * (1.0 - 0.20**5) + (1.0 - 0.95**5))
    hwe_5 = 20.0 * (-(0.49 * math.log2(0.49) + 0.42 * math.log2(0.42) + 0.09 * math.log2(0.09)))
    eps_tot_6 = 4.0 * 0.35
    dp_post_6 = (math.exp(eps_tot_6) * 0.50) / (math.exp(eps_tot_6) * 0.50 + 0.50)
    ppv7_eq_a = (0.15 * 0.80) / (0.15 * 0.80 + 0.85 * 0.10)
    ppv7_eq_b = (0.40 * 0.80) / (0.40 * 0.80 + 0.60 * 0.10)
    kappa_8 = 2.0e-3 / (1.0 - (1.0 - 0.0050) ** (1.0 / 300.0))
    gamma_9 = 0.90 * (1.0 - 0.08)
    harm_9 = (1.0 - gamma_9**15) / (1.0 - gamma_9)
    p_cm_10 = 0.080 * 0.050
    p_sys_10 = p_cm_10 + (1.0 - p_cm_10) * ((0.920 * 0.050) ** 3)
    atk_11 = 1.0 - math.sqrt(0.90 * 0.40) / 0.650
    o_post_12 = (0.08 / 0.92) * ((0.80 / 0.05) ** 2) * (0.20 / 0.95)
    cred_12 = o_post_12 / (1.0 + o_post_12)

    return {
        f"{CID}-1:expected-utility": (0.70 * 50.0 + 0.30 * 10.0, ""),
        f"{CID}-1:moral-uncertainty-ec": (0.45 * 0.70 + 0.55 * 0.88, ""),
        f"{CID}-1:harm-aversion-evpi": (evpi_1, ""),
        f"{CID}-2:joint-comprehension": (0.90 * 0.85 * 0.80 * 0.95, ""),
        f"{CID}-2:teach-back-domain": (1.0 - (1.0 - 0.72) * (1.0 - 0.65), ""),
        f"{CID}-2:iterative-teachback-joint": (tb_2, ""),
        f"{CID}-3:power-sample-size": (2.0 * (z_sum**2) / (0.70**2), ""),
        f"{CID}-3:3rs-efficiency-ratio": (eta3_2 / eta3_1, ""),
        f"{CID}-3:expected-sequential-animals": (seq_3, ""),
        f"{CID}-4:ioannidis-ppv-bias": (ppv(0.20, 0.05, 0.80, 0.15), ""),
        f"{CID}-4:fwer-inflation": (1.0 - (0.95**10), ""),
        f"{CID}-4:competing-teams-ppv": (comp_4, ""),
        f"{CID}-5:snp-shannon-bits": (-30.0 * math.log2(0.45), ""),
        f"{CID}-5:collision-probability": (1.0 - (1.0 - (0.35**18)) ** 99999, ""),
        f"{CID}-5:hwe-snp-entropy-panel": (hwe_5, ""),
        f"{CID}-6:laplace-noise-std": (dp_std(1500.0, 0.40), ""),
        f"{CID}-6:dp-snr": (0.120 / dp_std(1500.0, 0.40), ""),
        f"{CID}-6:dp-posterior-membership-bound": (dp_post_6, ""),
        f"{CID}-7:chouldechova-fpr": (fpr7_b, ""),
        f"{CID}-7:demographic-parity-gap": (abs(ppr7_b - ppr7_a), ""),
        f"{CID}-7:equalized-odds-ppv-divergence": (abs(ppv7_eq_b - ppv7_eq_a), ""),
        f"{CID}-8:chimera-leakage-prob": (1.0 - (1.0 - 2.0e-5) ** 250, ""),
        f"{CID}-8:oversight-weighted-score": (0.40 * 0.15 + 0.35 * 0.78 + 0.25 * 0.20, ""),
        f"{CID}-8:lineage-attenuation-minimum": (kappa_8, ""),
        f"{CID}-9:off-target-accumulation": (1.0 - (1.0 - 2.5e-4) ** 80, ""),
        f"{CID}-9:intergenerational-harm": ((1.0 - (0.90**8)) / (1.0 - 0.90), ""),
        f"{CID}-9:coupled-selection-harm-horizon": (harm_9, ""),
        f"{CID}-10:common-mode-breach": (0.002 + 0.998 * (0.05 * 0.04 * 0.10), ""),
        f"{CID}-10:durc-expected-loss": (0.006 * 100.0 + 0.008 * 250.0, ""),
        f"{CID}-10:beta-factor-redundancy-floor": (p_cm_10 / p_sys_10, ""),
        f"{CID}-11:atkinson-ede": (u_ede_eta2(0.84, 0.56), ""),
        f"{CID}-11:portability-decay": (0.180 * math.exp(-2.40 * 0.25), ""),
        f"{CID}-11:atkinson-geometric-inequality": (atk_11, ""),
        f"{CID}-12:rrr-vs-arr": ((0.032 - 0.020) / 0.032, ""),
        f"{CID}-12:hype-inflation-ratio": (0.72 / 0.24, ""),
        f"{CID}-12:sequential-replication-credibility": (cred_12, ""),
        f"{CID}-13:bg02-ppv": (bg02_ppv, ""),
        f"{CID}-13:bg03-dp-std-scaled": (bg03_std_scaled, ""),
        f"{CID}-14:coupled-ppv": (ppv(0.45, 0.05, 0.86, 0.06), ""),
        f"{CID}-14:coupled-subgroup-dp-noise": (dp_std(500.0, 0.25) * 1.0e3, ""),
        f"{CID}-project-guide:rehearsal-rg-alpha-ppv": (rg_a["ppv"], ""),
        f"{CID}-project-guide:rehearsal-rg-alpha-uede": (rg_a["u_ede"], ""),
        f"{CID}-15:synth-ppv": (ppv(0.50, 0.05, 0.88, 0.04), ""),
        f"{CID}-15:synth-consent": (0.88 * 0.85 * 0.92, ""),
        f"{CID}-16:discrim-m1-ppv-low-alpha": (m1_17, ""),
        f"{CID}-16:discrim-separation-gap": (abs(m1_17 - m2_17), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/bioethics-governance-traces.csv")}
    reh = {
        r["candidate_id"]: r
        for r in load_csv("assignments/translational-governance-rehearsal.csv")
    }
    z_sum = 1.960 + 0.8416
    bg06 = traces["BG06"]
    bg06_ppv = ppv(
        float(bg06["pre_study_odds_r"]),
        float(bg06["alpha_level"]),
        float(bg06["power_one_minus_beta"]),
        float(bg06["bias_u"]),
    )
    bg06_dp_scaled = dp_std(float(bg06["cohort_size_n"]), float(bg06["dp_epsilon_used"])) * 1.0e3
    rg_b = eval_governance_candidate(reh["RG_BETA"])

    return {
        (f"{CID}-1:expected-utility", "eu-02"): (0.65 * 60.0 + 0.35 * 20.0, ""),
        (f"{CID}-1:moral-uncertainty-ec", "ec-02"): (0.35 * 0.82 + 0.65 * 0.60, ""),
        (f"{CID}-2:joint-comprehension", "ceff-02"): (0.88 * 0.82 * 0.85 * 0.92, ""),
        (f"{CID}-2:teach-back-domain", "tb-02"): (1.0 - (1.0 - 0.68) * (1.0 - 0.75), ""),
        (f"{CID}-3:power-sample-size", "n-02"): (2.0 * (z_sum**2) / (0.90**2), ""),
        (f"{CID}-3:3rs-efficiency-ratio", "eff-02"): (
            ((0.80 * 0.90) / (36.0 * 2.5)) / ((0.80 * 0.60) / (60.0 * 4.0)),
            "",
        ),
        (f"{CID}-4:ioannidis-ppv-bias", "ppv-02"): (ppv(0.30, 0.05, 0.85, 0.10), ""),
        (f"{CID}-4:fwer-inflation", "fwer-02"): (1.0 - (0.95**6), ""),
        (f"{CID}-5:snp-shannon-bits", "bits-02"): (-24.0 * math.log2(0.40), ""),
        (f"{CID}-5:collision-probability", "coll-02"): (
            1.0 - (1.0 - (0.38**18)) ** 199999,
            "",
        ),
        (f"{CID}-6:laplace-noise-std", "dp-02"): (dp_std(800.0, 0.50), ""),
        (f"{CID}-6:dp-snr", "snr-02"): (0.150 / dp_std(1000.0, 0.60), ""),
        (f"{CID}-7:chouldechova-fpr", "fpr-02"): (fpr_chouldechova(0.30, 0.75, 0.90), ""),
        (f"{CID}-7:demographic-parity-gap", "dp-gap-02"): (
            abs((0.40 * 0.80 + 0.60 * 0.12) - (0.20 * 0.80 + 0.80 * 0.05)),
            "",
        ),
        (f"{CID}-8:chimera-leakage-prob", "leak-02"): (1.0 - (1.0 - 1.5e-5) ** 400, ""),
        (f"{CID}-8:oversight-weighted-score", "ov-02"): (
            0.40 * 0.30 + 0.35 * 0.60 + 0.25 * 0.40,
            "",
        ),
        (f"{CID}-9:off-target-accumulation", "off-02"): (1.0 - (1.0 - 3.0e-4) ** 50, ""),
        (f"{CID}-9:intergenerational-harm", "hcum-02"): (
            (1.0 - (0.80**12)) / (1.0 - 0.80),
            "",
        ),
        (f"{CID}-10:common-mode-breach", "cm-02"): (
            0.004 + 0.996 * (0.04 * 0.05 * 0.05),
            "",
        ),
        (f"{CID}-10:durc-expected-loss", "el-02"): (0.005 * 120.0 + 0.004 * 200.0, ""),
        (f"{CID}-11:atkinson-ede", "ede-02"): (u_ede_eta2(0.90, 0.45), ""),
        (f"{CID}-11:portability-decay", "r2-02"): (0.200 * math.exp(-2.00 * 0.35), ""),
        (f"{CID}-12:rrr-vs-arr", "rrr-02"): ((0.040 - 0.022) / 0.040, ""),
        (f"{CID}-12:hype-inflation-ratio", "hype-02"): (0.56 / 0.16, ""),
        (f"{CID}-13:bg02-ppv", "bg06-ppv"): (bg06_ppv, ""),
        (f"{CID}-13:bg03-dp-std-scaled", "bg06-dp"): (bg06_dp_scaled, ""),
        (f"{CID}-14:coupled-ppv", "cppv-02"): (ppv(0.38, 0.05, 0.84, 0.08), ""),
        (f"{CID}-14:coupled-subgroup-dp-noise", "cdp-02"): (dp_std(900.0, 0.25) * 1.0e3, ""),
        (f"{CID}-project-guide:rehearsal-rg-alpha-ppv", "rg-beta-ppv"): (rg_b["ppv"], ""),
        (f"{CID}-project-guide:rehearsal-rg-alpha-uede", "rg-beta-uede"): (rg_b["u_ede"], ""),
        (f"{CID}-15:synth-ppv", "sppv-02"): (ppv(0.40, 0.05, 0.90, 0.05), ""),
        (f"{CID}-15:synth-consent", "scon-02"): (0.90 * 0.84 * 0.90, ""),
        (f"{CID}-16:discrim-m1-ppv-low-alpha", "m1-02"): (ppv(0.30, 0.005, 0.80, 0.0), ""),
        (f"{CID}-16:discrim-separation-gap", "gap-02"): (0.7450 - 0.5200, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/bioethics-governance-traces.csv")}
    reh = {
        r["candidate_id"]: r
        for r in load_csv("assignments/translational-governance-rehearsal.csv")
    }

    z_sum = 1.960 + 0.8416
    n_unb3 = 2.0 * (z_sum**2) / (0.70**2)
    ppv4_0 = ppv(0.20, 0.05, 0.80, 0.0)
    ppv4_b = ppv(0.20, 0.05, 0.80, 0.15)
    fpr7_a = fpr_chouldechova(0.15, 0.80, 0.85)
    fpr7_b = fpr_chouldechova(0.35, 0.80, 0.85)
    pleak8_0 = 1.0 - (1.0 - 2.0e-3) ** 250
    pleak8_1 = 1.0 - (1.0 - 2.0e-5) ** 250
    uede11 = u_ede_eta2(0.84, 0.56)

    bg04, bg05 = traces["BG04"], traces["BG05"]
    bg04_fpr_pred = fpr_chouldechova(
        float(bg04["subgroup_base_rate_p"]),
        float(bg04["subgroup_ppv"]),
        float(bg04["subgroup_tpr"]),
    )
    bg05_ppv = ppv(
        float(bg05["pre_study_odds_r"]),
        float(bg05["alpha_level"]),
        float(bg05["power_one_minus_beta"]),
        float(bg05["bias_u"]),
    )
    bg05_fpr = fpr_chouldechova(
        float(bg05["subgroup_base_rate_p"]),
        float(bg05["subgroup_ppv"]),
        float(bg05["subgroup_tpr"]),
    )
    rg_a = eval_governance_candidate(reh["RG_ALPHA"])
    rg_b = eval_governance_candidate(reh["RG_BETA"])

    r2_17 = 0.80 * (0.05 + 0.40 * 0.95) / (0.20 * (0.80 + 0.40 * 0.20))

    return {
        f"{CID}-1:decision-matrix-table": {
            "eu_a1": 0.55 * 45.0 + 0.45 * 25.0,
            "max_reg_a2": 25.0 - (-15.0),
            "mmr_pick": "0",
        },
        f"{CID}-2:framing-enrollment-table": {
            "post_h": (0.90 * 0.15) / (0.90 * 0.15 + 0.40 * 0.85),
            "auto_optout": 0.84 * (1.0 - 0.40),
            "auto_optin": 0.60 * (1.0 - 0.05),
            "consent_diag": "0",
        },
        f"{CID}-3:blocking-audit-table": {
            "var_factor": 1.0 - 0.35,
            "n_blocked": n_unb3 * (1.0 - 0.35),
            "underpower_rule": "0",
        },
        f"{CID}-4:integrity-bias-table": {
            "ppv_unbiased": ppv4_0,
            "ppv_drop": ppv4_0 - ppv4_b,
            "f_obs": (0.85 * 0.20) / (0.85 * 0.20 + 0.10 * 0.80),
            "qrp_class": "0",
        },
        f"{CID}-5:privacy-table-audit": {
            "k_anon": 5.0,
            "l_div_min": 1.0,
            "pop_bits": 20.0,
            "attack_risk": "0",
        },
        f"{CID}-6:dp-composition-table": {
            "eps_tot": 5.0 * 0.25,
            "b_scale": (1.0 / 500.0) / 0.25,
            "snr_rare": 0.020 / dp_std(500.0, 0.25),
            "utility_verdict": "0",
        },
        f"{CID}-7:fairness-impossibility-table": {
            "fpr_a": fpr7_a,
            "fpr_ratio": fpr7_b / fpr7_a,
            "impossibility": "0",
        },
        f"{CID}-8:organoid-chimera-table": {
            "pleak_base": pleak8_0,
            "risk_reduction": pleak8_0 / pleak8_1,
            "trigger_action": "0",
        },
        f"{CID}-9:germline-propagation-table": {
            "tx_prob": 0.20,
            "q_gen5": 0.020 * ((1.0 - 0.10) ** 5),
            "pgt_role": "0",
        },
        f"{CID}-10:durc-mitigation-table": {
            "vnet_open": 8.00 - (0.006 * 100.0 + 0.008 * 250.0),
            "el_mit": 0.004 * 100.0 + 0.002 * 250.0,
            "vnet_mit": 7.60 - (0.004 * 100.0 + 0.002 * 250.0),
            "hazard_distinction": "0",
        },
        f"{CID}-11:equity-comparison-table": {
            "atkinson_loss": 1.0 - (uede11 / 0.70),
            "gini_coeff": abs(0.84 - 0.56) / (2.0 * (0.84 + 0.56)),
            "eta_limit": "0",
        },
        f"{CID}-12:communication-audit-table": {
            "arr_val": 0.032 - 0.020,
            "inv_arr": 1.0 / (0.032 - 0.020),
            "post_cred": (0.85 * 0.12) / (0.85 * 0.12 + 0.05 * 0.88),
            "spin_check": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "bg04_fpr_pred": bg04_fpr_pred,
            "bg04_excess": abs(float(bg04["reported_subgroup_fpr"]) - bg04_fpr_pred),
            "bg05_ppv": bg05_ppv,
            "bg05_fpr": bg05_fpr,
            "bg04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "eps_tot": 1.25,
            "el_durc": 0.009 * 80.0 + 0.006 * 150.0,
            "u_ede": u_ede_eta2(0.82, 0.58),
            "lever_pick": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "alpha_eps": rg_a["eps_tot"],
            "alpha_el": rg_a["el"],
            "beta_dtpr": rg_b["dtpr"],
            "beta_el": rg_b["el"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "dp_std_1e3": dp_std(3000.0, 0.40) * 1.0e3,
            "fpr_b": fpr_chouldechova(0.32, 0.78, 0.86),
            "u_ede": u_ede_eta2(0.84, 0.60),
            "u_limit": 0.50 / 1.50,
        },
        f"{CID}-16:model-identifiability-table": {
            "k1_ede": u_ede_eta2(0.70, 0.60),
            "k2_ede": u_ede_eta2(0.95, 0.35),
            "m2_low_alpha": ppv(r2_17, 0.005, 0.80, 0.40),
            "probe_rule": "0",
        },
    }


def test_bioethics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == []
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []

    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert len(SOURCE_MAP["modules"]) == 17

    numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    ms_ids = {qid for qid, q in BANK.items() if q["type"] == "multiple_select"}
    sc_ids = {qid for qid, q in BANK.items() if q["type"] == "single_choice"}
    sym_ids = {qid for qid, q in BANK.items() if q["type"] == "symbolic"}
    graph_ids = {qid for qid, q in BANK.items() if q["type"] == "graph"}
    struct_ids = {qid for qid, q in BANK.items() if q["type"] == "structured"}
    assert len(numeric_ids) == 46 and len(di_ids) == 17
    assert len(ms_ids) == 17 and len(sc_ids) == 34
    assert len(sym_ids) == 2 and len(graph_ids) == 2 and len(struct_ids) == 2
    assert set(expected_numeric_map()) == numeric_ids
    assert set(expected_di_map()) == di_ids
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 34
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    obj_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    card_covered = {oid for c in CARDS for oid in c["objective_ids"]}
    assert card_covered == obj_ids

    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == EXPECTED_SOURCES

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids or os.environ.get("COURSELAB_SOURCE_REGISTRY"):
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

    # Zero raw ASCII control chars across entire course package
    ctrl = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            assert not ctrl.search(text), f"Control character found in {path}"

    # Scope exclusions and non-operational guardrails
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "clinical trial",
        "fda",
        "ema",
        "dosing",
        "commercialization",
        "irb",
        "unreviewed",
        "formative-only",
    ):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:mg/kg|phase\s+[123i]+\s+trial|fda[- ]approved|ema[- ]approved|"
        r"patient\s+dosage|clinical\s+dosing\s+regimen|gain[- ]of[- ]function\s+recipe|"
        r"blastocyst\s+injection\s+protocol)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".json", ".csv"} and path.name != "course.json":
            assert not forbidden_operational.search(path.read_text(encoding="utf-8")), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_bioethics_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_bioethics_variant_items_recompute_and_grade(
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
def test_bioethics_data_interpretation_items_recompute_and_grade(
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


def test_bioethics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == 4 and len(set(item["options"])) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == 4 and len(set(item["options"])) == 4, qid
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_bioethics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/bioethics-governance-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"cohort-alpha", "cohort-beta"}

    for row in traces:
        p_calc = ppv(
            float(row["pre_study_odds_r"]),
            float(row["alpha_level"]),
            float(row["power_one_minus_beta"]),
            float(row["bias_u"]),
        )
        assert p_calc == pytest.approx(float(row["reported_ppv"]), abs=2e-5)
        f_pred = fpr_chouldechova(
            float(row["subgroup_base_rate_p"]),
            float(row["subgroup_ppv"]),
            float(row["subgroup_tpr"]),
        )
        if row["evidence_status"] == "calibration-disparity-mismatch":
            assert abs(float(row["reported_subgroup_fpr"]) - f_pred) > 0.10
        else:
            assert float(row["reported_subgroup_fpr"]) == pytest.approx(f_pred, abs=2e-5)
        if row["evidence_status"] != "privacy-channel-unrecorded":
            s_pred = dp_std(float(row["cohort_size_n"]), float(row["dp_epsilon_used"]))
            assert float(row["reported_dp_noise_std"]) == pytest.approx(s_pred, abs=2e-6)

    bg05 = next(r for r in traces if r["record_id"] == "BG05")
    assert bg05["dp_epsilon_used"] == "" and bg05["reported_dp_noise_std"] == ""
    assert bg05["evidence_status"] == "privacy-channel-unrecorded"

    for row in load_csv("assignments/translational-governance-rehearsal.csv"):
        m = eval_governance_candidate(row)
        passes = (
            m["ppv"] >= 0.650
            and m["eps_tot"] <= 1.50
            and m["dtpr"] <= 0.050
            and m["el"] <= 2.50
            and m["u_ede"] >= 0.600
        )
        assert passes is (row["candidate_id"] == "RG_ALPHA")

    project_passing = []
    for row in load_csv("assessment-specs/translational-governance-candidates.csv"):
        m = eval_governance_candidate(row)
        passes = (
            m["ppv"] >= 0.650
            and m["eps_tot"] <= 1.50
            and m["dtpr"] <= 0.050
            and m["el"] <= 2.50
            and m["u_ede"] >= 0.600
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["PG_1", "PG_4"]

    guide = (COURSE / "assignments/translational-governance-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("PG_1", "PG_2", "PG_3", "PG_4", "RG_ALPHA", "RG_BETA", "XG_REF"):
        assert cid in guide
    assert "0.110" in guide


def test_bioethics_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-7:symbolic-subgroup-ppv",
                "(sens * p) / (sens * p + (1 - spec) * (1 - p))",
                "p * sens / (p * sens + (1 - p) * spec)",
            ),
            (
                f"{CID}-11:symbolic-incremental-cost-effectiveness",
                "(C_std - C_new) / (E_std - E_new)",
                "(E_new - E_std) / (C_new - C_std)",
            ),
        ],
        (
            f"{CID}-4:graph-ioannidis-ppv-vs-bias",
            f"{CID}-6:graph-dp-laplace-scale-vs-epsilon",
        ),
    )


def test_bioethics_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:governance-trace-reconciliation-structured",
            f"{CID}-16:normative-identifiability-audit-structured",
        ),
    )
