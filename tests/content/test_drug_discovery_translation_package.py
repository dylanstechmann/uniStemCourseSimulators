"""Drug Discovery & Translational Science 0.3.0 validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/drug-discovery-translation"
CID = "drug-discovery-translation"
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

R_GAS_KJ = 8.31446e-3
T_STD_K = 298.15
RT_STD_KJ = R_GAS_KJ * T_STD_K
LE_FACTOR = 1.364


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def eval_triage_candidate(row: dict[str, str]) -> dict[str, float]:
    zp = 1.0 - 3.0 * (float(row["pos_sd_rfu"]) + float(row["neg_sd_rfu"])) / abs(
        float(row["pos_mean_rfu"]) - float(row["neg_mean_rfu"])
    )
    ki = float(row["ic50_nm"]) / (1.0 + float(row["substrate_um"]) / float(row["km_um"]))
    pki = 9.0 - math.log10(ki)
    lle = pki - float(row["log_d74"])
    papp_a_1e6 = (
        float(row["flux_a_to_b_pmol_s"]) / (float(row["area_cm2"]) * float(row["c0_um"]))
    ) * 1000.0
    er = float(row["papp_b_to_a_1e6_cm_s"]) / papp_a_1e6
    cl_int_u = (float(row["k_dep_per_min"]) * 1000.0) / (
        float(row["cell_conc_1e6_per_ml"]) * float(row["f_u_inc"])
    )
    return {
        "zp": zp,
        "ki": ki,
        "pki": pki,
        "lle": lle,
        "papp_a_1e6": papp_a_1e6,
        "er": er,
        "cl_int_u": cl_int_u,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/discovery-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/discovery-triage-rehearsal.csv")}

    # L1
    lfc1 = math.log2(18.0 / 144.0)
    ppv1 = (0.80 * 0.025) / (0.80 * 0.025 + 0.020 * 0.975)
    o_post1 = (0.020 / (1.0 - 0.020)) * (0.80 / 0.020) * (0.90 / 0.050)
    ppv2_1 = o_post1 / (1.0 + o_post1)

    # L2
    zp2 = 1.0 - 3.0 * (750.0 + 450.0) / (14000.0 - 2000.0)
    act2 = 100.0 * (5600.0 - 2000.0) / (14000.0 - 2000.0)
    zp_sb2 = 1.0 - 3.0 * (0.050 * 3.00 + 0.070) / abs(3.00 - 1.00)

    # L3
    nh3 = math.log(16.0) / math.log(3.20 / 0.800)
    purity3 = (80.0 * 0.90) / (80.0 * 0.90 + 160.0 * 0.05 + 60.0 * 0.05) * 100.0
    if_inh3 = 100.0 * (1.0 - 10.0 ** (-(3.00e4 * 0.500 + 1.00e4 * 0.500) * 20.0e-6 / 2.0))

    # L4
    kd4 = (3.00e-3 / 2.50e5) * 1.0e9
    kobs4 = 2.50e5 * 40.0e-9 + 3.00e-3
    koff_app4 = 3.00e-3 / (1.0 + (6.00e5 * 450.0) / 1.80e8)

    # L5
    dg5 = RT_STD_KJ * math.log(1.00e-7)
    c5 = (1.00 * 25.0) / 0.100
    n_h5 = (-10.0 - (-32.0)) / (48.0 - 4.00)
    dh_bind5 = -32.0 - n_h5 * 4.00

    # L6
    ki6 = 250.0 / (1.0 + 150.0 / 30.0)
    ic50_morr6 = 3.00 * (1.0 + 4.00) + 50.0 / 2.0
    ic50_mix6 = (50.0 + 100.0) / (50.0 / 25.0 + 100.0 / 75.0)

    # L7
    le7 = (LE_FACTOR * 7.50) / 30.0
    lle7 = (9.0 - math.log10(25.0)) - 2.40
    logd_hh7 = 4.20 - math.log10(1.0 + 10.0 ** (8.40 - 7.40))
    lle_hh7 = (9.0 - math.log10(50.0)) - logd_hh7

    # L8
    papp8 = 9.60e-14 / (1.20 * 1.00e-8)
    rmb8 = (0.500 * 7.60 + 1.50 * 0.230) / (0.500 * 10.0) * 100.0
    c_eq8 = (0.300 * 20.0) / (0.300 + 0.300)
    papp_ns8 = -(0.300 * 0.300 / ((0.300 + 0.300) * 0.500 * 3600.0)) * math.log(1.0 - 5.00 / c_eq8)

    # L9
    cl9 = (0.0240 * 1000.0) / (1.00 * 0.60)
    thalf9 = math.log(2.0) / 0.0240
    kapp9 = 0.0400 / (1.0 + 6.00 / 2.00)

    # L10
    occ10 = 24.0 / (24.0 + 6.00)
    ctot10 = 24.0 / 0.120
    kd_eff10 = ((4.00e-4 + 1.60e-3) / 2.00e5) * 1.0e9
    cu_turn10 = kd_eff10 * (0.750 / (1.0 - 0.750))

    # L11
    cv11 = math.hypot(3.00, 4.00) / 50.0 * 100.0
    spike11 = (46.0 - 14.0) / 40.0 * 100.0
    b_att11 = 2.50 * (12.0**2) / (12.0**2 + 9.00**2)

    # L12
    icc12 = 36.0 / (36.0 + 64.0)
    se12 = math.sqrt(36.0 / 5.0 + 64.0 / 30.0)
    m_star12 = math.sqrt((90.0 / 10.0) * (1.0 - 0.360) / 0.360)

    # L13 (Lab)
    dd02, dd03 = traces["DD02"], traces["DD03"]
    dd02_zp = 1.0 - 3.0 * (float(dd02["pos_sd_rfu"]) + float(dd02["neg_sd_rfu"])) / abs(
        float(dd02["pos_mean_rfu"]) - float(dd02["neg_mean_rfu"])
    )
    dd03_cl = (float(dd03["k_dep_per_min"]) * 1000.0) / (
        float(dd03["cell_conc_1e6_per_ml"]) * float(dd03["f_u_inc"])
    )

    # L14
    ki14 = 160.0 / (1.0 + 3.00)
    cl14 = (0.0210 * 1000.0) / (1.00 * 0.70)

    # L15 (project-guide)
    r1m = eval_triage_candidate(reh["R_LEAD_1"])

    # L16 (id: drug-discovery-translation-15)
    ki16 = (55.0 - 10.0 / 2.0) / (1.0 + 4.00)
    cl16 = (0.0150 * 1000.0) / (1.00 * 0.50)

    # L17 (id: drug-discovery-translation-16)
    kobs_m1_17 = 2.00e5 * 50.0e-9 + 4.00e-3
    kobs_m2_17 = 1.00e6 * 50.0e-9 + 2.00e-2

    return {
        f"{CID}-1:crispr-lfc": (lfc1, ""),
        f"{CID}-1:bayesian-ppv": (ppv1, ""),
        f"{CID}-1:two-stage-rescue-ppv": (ppv2_1, ""),
        f"{CID}-2:hts-z-prime": (zp2, ""),
        f"{CID}-2:plate-percent-activity": (act2, "%"),
        f"{CID}-2:zprime-from-sb-cv": (zp_sb2, ""),
        f"{CID}-3:hill-slope-ratio": (nh3, ""),
        f"{CID}-3:triage-funnel-purity": (purity3, "%"),
        f"{CID}-3:inner-filter-transmission": (if_inh3, "%"),
        f"{CID}-4:spr-kd-nm": (kd4, "nM"),
        f"{CID}-4:spr-kobs-rate": (kobs4, "1/s"),
        f"{CID}-4:spr-rebinding-apparent-koff": (koff_app4, "1/s"),
        f"{CID}-5:itc-gibbs-energy": (dg5, "kJ/mol"),
        f"{CID}-5:itc-wiseman-c": (c5, ""),
        f"{CID}-5:itc-buffer-protonation-dh": (dh_bind5, "kJ/mol"),
        f"{CID}-6:cheng-prusoff-ki": (ki6, "nM"),
        f"{CID}-6:morrison-ic50-floor": (ic50_morr6, "nM"),
        f"{CID}-6:mixed-inhibition-ic50": (ic50_mix6, "nM"),
        f"{CID}-7:ligand-efficiency-le": (le7, ""),
        f"{CID}-7:lipophilic-lle": (lle7, ""),
        f"{CID}-7:henderson-hasselbalch-lle": (lle_hh7, ""),
        f"{CID}-8:caco2-papp-cms": (papp8, "cm/s"),
        f"{CID}-8:transwell-mass-balance": (rmb8, "%"),
        f"{CID}-8:nonsink-papp-inversion": (papp_ns8, "cm/s"),
        f"{CID}-9:hepatocyte-cl-int-u": (cl9, ""),
        f"{CID}-9:depletion-half-life": (thalf9, "min"),
        f"{CID}-9:km-saturation-apparent-kdep": (kapp9, "1/min"),
        f"{CID}-10:equilibrium-occupancy": (occ10, ""),
        f"{CID}-10:serum-shifted-total": (ctot10, "nM"),
        f"{CID}-10:turnover-shifted-kd-eff": (cu_turn10, "nM"),
        f"{CID}-11:biomarker-total-cv": (cv11, "%"),
        f"{CID}-11:spike-recovery": (spike11, "%"),
        f"{CID}-11:biomarker-attenuation-slope": (b_att11, ""),
        f"{CID}-12:cluster-icc": (icc12, ""),
        f"{CID}-12:true-cluster-se": (se12, ""),
        f"{CID}-12:optimal-cluster-allocation": (m_star12, ""),
        f"{CID}-13:dd02-z-prime": (dd02_zp, ""),
        f"{CID}-13:dd03-cl-int-u": (dd03_cl, ""),
        f"{CID}-14:coupled-ki-nm": (ki14, "nM"),
        f"{CID}-14:coupled-cl-int": (cl14, ""),
        f"{CID}-project-guide:rehearsal-r1-ki": (r1m["ki"], "nM"),
        f"{CID}-project-guide:rehearsal-r1-clint": (r1m["cl_int_u"], ""),
        f"{CID}-15:synth-morrison-ki": (ki16, "nM"),
        f"{CID}-15:synth-cl-int": (cl16, ""),
        f"{CID}-16:discrim-m1-kobs": (kobs_m1_17, "1/s"),
        f"{CID}-16:discrim-delta-kobs": (abs(kobs_m2_17 - kobs_m1_17), "1/s"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/discovery-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/discovery-triage-rehearsal.csv")}
    dd06 = traces["DD06"]
    dd06_zp = 1.0 - 3.0 * (float(dd06["pos_sd_rfu"]) + float(dd06["neg_sd_rfu"])) / abs(
        float(dd06["pos_mean_rfu"]) - float(dd06["neg_mean_rfu"])
    )
    r2m = eval_triage_candidate(reh["R_LEAD_2"])

    return {
        (f"{CID}-1:crispr-lfc", "lfc-02"): (math.log2(36.0 / 144.0), ""),
        (f"{CID}-2:hts-z-prime", "zp-02"): (1.0 - 3.0 * (900.0 + 600.0) / 12000.0, ""),
        (f"{CID}-3:hill-slope-ratio", "nh-02"): (math.log(16.0) / math.log(4.80 / 0.300), ""),
        (f"{CID}-4:spr-kd-nm", "kd-02"): ((1.80e-3 / 4.50e5) * 1.0e9, "nM"),
        (f"{CID}-5:itc-gibbs-energy", "dg-02"): (RT_STD_KJ * math.log(5.00e-8), "kJ/mol"),
        (f"{CID}-6:cheng-prusoff-ki", "ki-02"): (180.0 / (1.0 + 150.0 / 30.0), "nM"),
        (f"{CID}-7:ligand-efficiency-le", "le-02"): ((LE_FACTOR * 8.00) / 34.0, ""),
        (f"{CID}-8:caco2-papp-cms", "papp-02"): (6.00e-14 / (1.20 * 1.00e-8), "cm/s"),
        (f"{CID}-9:hepatocyte-cl-int-u", "clint-02"): ((0.0300 * 1000.0) / (1.00 * 0.50), ""),
        (f"{CID}-10:equilibrium-occupancy", "occ-02"): (12.0 / (12.0 + 6.00), ""),
        (f"{CID}-11:biomarker-total-cv", "cv-02"): (math.hypot(4.50, 6.00) / 50.0 * 100.0, "%"),
        (f"{CID}-12:cluster-icc", "icc-02"): (64.0 / (64.0 + 36.0), ""),
        (f"{CID}-13:dd02-z-prime", "dd06-zp"): (dd06_zp, ""),
        (f"{CID}-14:coupled-ki-nm", "cki-02"): (80.0 / (1.0 + 3.00), "nM"),
        (f"{CID}-project-guide:rehearsal-r1-ki", "r2-ki"): (r2m["ki"], "nM"),
        (f"{CID}-15:synth-morrison-ki", "ski-02"): ((30.0 - 10.0 / 2.0) / (1.0 + 4.00), "nM"),
        (f"{CID}-16:discrim-m1-kobs", "m1-02"): (2.00e5 * 100.0e-9 + 4.00e-3, "1/s"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/discovery-assay-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/discovery-triage-rehearsal.csv")}

    dd03, dd04, dd06 = traces["DD03"], traces["DD04"], traces["DD06"]
    r1m = eval_triage_candidate(reh["R_LEAD_1"])
    r2m = eval_triage_candidate(reh["R_LEAD_2"])

    dg5 = RT_STD_KJ * math.log(1.00e-7)
    kd_app5 = 0.400 * (1.0 + 150.0 / 0.750)
    kb6 = 120.0 / (16.0 - 1.0)
    zc12 = (10.0 - 8.0) / 4.0
    ewc12 = 8.0 + 4.0 * norm_pdf(zc12) / (1.0 - norm_cdf(zc12))

    return {
        f"{CID}-1:screen-fdr-table": {
            "ssmd": (30.0 - 110.0) / math.hypot(9.0, 12.0),
            "bh_q2": (400.0 / 2.0) * 2.80e-4,
            "fdr_gate": "0",
        },
        f"{CID}-2:hts-metrics-table": {
            "sb_ratio": 14000.0 / 2000.0,
            "ssmd_ctrl": (14000.0 - 2000.0) / math.hypot(750.0, 450.0),
            "robust_z": (11200.0 - 10000.0) / (1.4826 * 400.0),
            "window_class": "0",
        },
        f"{CID}-3:aggregation-counterscreen-table": {
            "r_det": 36.0 / 1.50,
            "si": 45.0 / 0.750,
            "span_80_20": 1.00 * (4.0 ** (1.0 / 2.0)),
            "mechanism_call": "0",
        },
        f"{CID}-4:spr-transport-table": {
            "tau_s": 1.0 / 3.00e-3,
            "thalf_s": math.log(2.0) / 3.00e-3,
            "mtl_ratio": (2.50e5 * 60.0) / 1.50e8,
            "mtl_regime": "0",
        },
        f"{CID}-5:itc-displacement-table": {
            "neg_t_ds": dg5 - (-48.0),
            "kd_app_nm": kd_app5,
            "c_app": (1.00 * 20.0e3) / kd_app5,
            "thermo_drive": "0",
        },
        f"{CID}-6:potency-schild-table": {
            "naive_ki_nm": 40.0 / 5.0,
            "schild_kb_nm": kb6,
            "pa2_val": 9.0 - math.log10(kb6),
            "uncomp_shift": "0",
        },
        f"{CID}-7:mpo-mmp-table": {
            "mmp_slope": (8.10 - 7.30) / (3.80 - 2.20),
            "delta_lle": (8.10 - 3.80) - (7.30 - 2.20),
            "d_add": (0.80 + 0.50 + 0.20) / 3.0,
            "d_geom": (0.80 * 0.50 * 0.20) ** (1.0 / 3.0),
        },
        f"{CID}-8:efflux-uwl-table": {
            "er_ratio": 24.0 / 8.00,
            "papp_net_1e6": 1.0 / (1.0 / 30.0 + 1.0 / 15.0),
            "efflux_flag": "0",
        },
        f"{CID}-9:perfusion-extraction-table": {
            "eh_ws": (0.250 * 100.0) / (15.0 + 0.250 * 100.0),
            "eh_pt": 1.0 - math.exp(-(0.250 * 100.0) / 15.0),
            "clh_ws": 15.0 * ((0.250 * 100.0) / (15.0 + 0.250 * 100.0)),
            "model_order": "0",
        },
        f"{CID}-10:occupancy-kinetics-table": {
            "theta_1500s": 0.800 * math.exp(-(8.00e-4 + 2.00e-4) * 1500.0),
            "cu_90_nm": 9.0 * 6.00,
            "ctot_depl_nm": 10.0 * (1.0 + 1.50) + 40.0 * (10.0 / (10.0 + 10.0)),
            "hysteresis_dir": "0",
        },
        f"{CID}-11:surrogate-mediation-table": {
            "indirect_ab": (-20.0) * (-0.35),
            "total_tau": (-10.0) + (-20.0) * (-0.35),
            "strat_ppv": (0.90 * 0.10) / (0.90 * 0.10 + 0.10 * 0.90),
            "surrogate_decision": "0",
        },
        f"{CID}-12:cluster-winners-table": {
            "deff": 1.0 + (6.0 - 1.0) * 0.360,
            "n_eff": 30.0 / (1.0 + 5.0 * 0.360),
            "wc_mean": ewc12,
            "pseudorep_risk": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "dd03_kd": (float(dd03["k_off_per_s"]) / float(dd03["k_on_per_m_s"])) * 1.0e9,
            "dd04_kd_pred": (float(dd04["k_off_per_s"]) / float(dd04["k_on_per_m_s"])) * 1.0e9,
            "dd04_tau": 1.0 / float(dd04["k_off_per_s"]),
            "dd06_cl": (float(dd06["k_dep_per_min"]) * 1000.0)
            / (float(dd06["cell_conc_1e6_per_ml"]) * float(dd06["f_u_inc"])),
            "dd04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "base_lle": (9.0 - math.log10(40.0)) - 2.60,
            "pert_lle": (9.0 - math.log10(20.0)) - 3.60,
            "pert_cl": (0.0210 * 1000.0) / (1.00 * 0.35),
            "pert_outcome": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_zp": r1m["zp"],
            "r1_lle": r1m["lle"],
            "r2_er": r2m["er"],
            "r2_cl": r2m["cl_int_u"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "lle_val": (9.0 - math.log10(10.0)) - 2.30,
            "er_val": 16.0 / 8.00,
            "eh_ws": (0.20 * 60.0) / (18.0 + 0.20 * 60.0),
            "theta_occ": 20.0 / (20.0 + 10.0),
        },
        f"{CID}-16:model-identifiability-table": {
            "cl_u1": (0.0200 * 1000.0) / (1.00 * 0.80),
            "cl_u2": (0.0200 * 1000.0) / (1.00 * 0.20),
            "eh_1000": (0.50 * 1000.0) / (15.0 + 0.50 * 1000.0),
            "probe_choice": "0",
        },
    }


def test_drug_discovery_translation_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "medicinal-chemistry",
        "pharmacology",
        "statistics",
        "engineering-design-experimental-methods",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["biotherapeutic-manufacturing"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert len(CASES[0]["rubric"]) == 6
    assert all(crit["points"] == 0 for case in CASES for crit in case["rubric"])
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert actual_numeric_ids == set(expected_numeric_map())
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert actual_di_ids == set(expected_di_map())
    actual_variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert actual_variant_keys == set(expected_variant_map())

    for assessment in MANIFEST["assessments"]:
        expected_pts = sum(BANK[qid]["points"] for qid in assessment["question_ids"])
        assert assessment["points"] == expected_pts

    expected_sources = {
        "drug-discovery-translation-ref-nih-agm-root",
        "drug-discovery-translation-ref-nih-agm-sar",
        "drug-discovery-translation-ref-nih-agm-data",
        "drug-discovery-translation-ref-nih-agm-ppi",
        "drug-discovery-translation-ref-nih-agm-enzyme-qc",
        "drug-discovery-translation-ref-nih-agm-viability",
        "drug-discovery-translation-ref-mit-ocw-20-320",
        "drug-discovery-translation-ref-mit-ocw-20-320-syllabus",
        "drug-discovery-translation-ref-mit-ocw-18-650-syllabus",
        "drug-discovery-translation-ref-ebi-chembl",
        "drug-discovery-translation-ref-nih-pubchem",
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

    # Zero raw ASCII control characters (except \n, \r, \t) across every file in the course package
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in raw), path

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "clinical trial",
        "fda",
        "ema",
        "human dosing",
        "commercialization",
    ):
        assert term in scope_text

    # Strict R3 negative guardrail across JSON/CSV payloads (excluding manifest limitations)
    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dose|therapeutic dose|mg/kg|clinical trial|phase [123] trial|"
        r"fda approval|ema approval|ind submission|nda submission|bla submission|"
        r"commercial distribution|commercialization)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv"} and path.name != "course.json":
            assert not forbidden_operational.search(path.read_text(encoding="utf-8")), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_drug_discovery_translation_numeric_items_recompute_and_grade(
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
def test_drug_discovery_translation_variant_items_recompute_and_grade(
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
def test_drug_discovery_translation_data_interpretation_items_recompute_and_grade(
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


def test_drug_discovery_translation_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            options = item["options"]
            assert len(options) == len(set(options)) == 4
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(options)
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            options = item["options"]
            assert len(options) == len(set(options))
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(options)
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(options)) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_drug_discovery_translation_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/discovery-assay-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"scaffold-alpha", "scaffold-beta"}

    for row in traces:
        zp = 1.0 - 3.0 * (float(row["pos_sd_rfu"]) + float(row["neg_sd_rfu"])) / abs(
            float(row["pos_mean_rfu"]) - float(row["neg_mean_rfu"])
        )
        assert zp == pytest.approx(float(row["measured_z_prime"]), abs=1e-4)
        kd_pred = (float(row["k_off_per_s"]) / float(row["k_on_per_m_s"])) * 1.0e9
        if row["evidence_status"] == "spr-kd-mismatch":
            assert abs(float(row["measured_kd_nm"]) - kd_pred) > 20.0
        else:
            assert float(row["measured_kd_nm"]) == pytest.approx(kd_pred, abs=0.05)
        if row["evidence_status"] != "hepatocyte-channel-unrecorded":
            cl_pred = (float(row["k_dep_per_min"]) * 1000.0) / (
                float(row["cell_conc_1e6_per_ml"]) * float(row["f_u_inc"])
            )
            assert float(row["measured_cl_int_u_ul_min_1e6"]) == pytest.approx(cl_pred, abs=0.05)

    dd05 = next(r for r in traces if r["record_id"] == "DD05")
    assert dd05["measured_cl_int_u_ul_min_1e6"] == ""
    assert dd05["evidence_status"] == "hepatocyte-channel-unrecorded"

    for row in load_csv("assignments/discovery-triage-rehearsal.csv"):
        m = eval_triage_candidate(row)
        passes = (
            m["zp"] >= 0.500
            and m["ki"] <= 50.0
            and m["lle"] >= 4.50
            and m["papp_a_1e6"] >= 5.00
            and m["er"] <= 2.50
            and m["cl_int_u"] <= 40.0
        )
        assert passes is (row["candidate_id"] == "R_LEAD_1")

    project_passing = []
    for row in load_csv("assessment-specs/discovery-triage-candidates.csv"):
        m = eval_triage_candidate(row)
        passes = (
            m["zp"] >= 0.500
            and m["ki"] <= 50.0
            and m["lle"] >= 4.50
            and m["papp_a_1e6"] >= 5.00
            and m["er"] <= 2.50
            and m["cl_int_u"] <= 40.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_D1", "P_D4"]

    guide = (COURSE / "assignments/discovery-triage-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4"):
        assert cid in guide
    assert "64.0" in guide


def test_drug_discovery_translation_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-6:symbolic-morrison-competitive-ic50",
                "(2 * K_i * (K_m + S) + E_T * K_m) / (2 * K_m)",
                "K_i * (1 + S / K_m) + E_T",
            ),
            (
                f"{CID}-12:symbolic-cluster-effective-sample-size",
                "N / (rho + (1 - rho) / m)",
                "N * m / (1 + m * rho)",
            ),
        ],
        (
            f"{CID}-2:graph-hts-zprime-vs-signal-to-background",
            f"{CID}-8:graph-uwl-series-permeability-vs-membrane-pm",
        ),
    )


def test_drug_discovery_translation_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:assay-trace-reconcile-structured",
            f"{CID}-16:qsp-identifiability-audit-structured",
        ),
    )
