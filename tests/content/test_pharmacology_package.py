"""Pharmacology 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/pharmacology"
CID = "pharmacology"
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


def gaddum_occupancy(a: float, kd: float, b: float, kb: float) -> float:
    return (a / kd) / (1.0 + a / kd + b / kb)


def eval_pkpd_candidate(row: dict[str, str]) -> dict[str, float]:
    cuss = float(row["fu"]) * float(row["r0_nmol_h"]) / float(row["cl_l_h"])
    theta_target = cuss / (float(row["kd_target_nm"]) + cuss)
    theta_off = cuss / (float(row["kd_off_nm"]) + cuss)
    fm = float(row["fm"])
    iu_ki = float(row["inhibitor_u_um"]) / float(row["ki_um"])
    aucr = 1.0 / (fm / (1.0 + iu_ki) + (1.0 - fm))
    t_half = math.log(2.0) * float(row["vd_l"]) / float(row["cl_l_h"])
    return {
        "cuss": cuss,
        "theta_target": theta_target,
        "theta_off": theta_off,
        "aucr": aucr,
        "t_half": t_half,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/receptor-compartment-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pkpd-rehearsal.csv")}

    # L1
    b1 = 120.0 * 18.0 / (6.0 + 18.0)
    s1 = 10.0 + 8.0 + 2.0
    rl1 = (s1 - math.sqrt(s1**2 - 4.0 * 10.0 * 8.0)) / 2.0
    kobs1 = 0.025 * 18.0 + 0.15

    # L2
    kb2 = 45.0 / (120.0 / 12.0 - 1.0)
    ki2 = 32.0 / (1.0 + 9.0 / 3.0)
    dr2 = 1.0 + 10.0 ** (-7.0 + 7.50)

    # L3
    ec50_3 = 180.0 / (1.0 + 8.0)
    easym_3 = 100.0 * 1.50 / (1.0 + 1.50)
    ec50_hill3 = 100.0 / (math.sqrt(2.0 + 3.0**2) - 1.0)

    # L4
    kapp4 = 60.0 * (1.0 + 100.0 / 100.0) / (1.0 + 6.0 * 100.0 / 100.0)
    kceil4 = 25.0 / 0.20
    ec50_ceil4 = (150.0 / 2.5) / (1.0 + 2.0 * 1.5)

    # L5
    e5 = 10.0 + 90.0 * (40.0**2) / (20.0**2 + 40.0**2)
    span5 = 81.0 ** (1.0 / 4.0)
    slope5 = 2.5 * 80.0 / 4.0

    # L6
    ratio6 = (1.0 + 10.0 ** (7.4 - 4.4)) / (1.0 + 10.0 ** (5.4 - 4.4))
    fun6 = 1.0 / (1.0 + 10.0 ** (8.4 - 7.4))
    fun6_c1 = 1.0 / (1.0 + 10.0 ** (5.4 - 5.4))
    fun6_c2 = 1.0 / (1.0 + 10.0 ** (7.4 - 5.4))
    peff_ratio6 = (fun6_c1 + 0.010 * (1.0 - fun6_c1)) / (fun6_c2 + 0.010 * (1.0 - fun6_c2))

    # L7
    th7 = math.log(2.0) * 40.0 / 5.0
    css7 = 24.0 / 4.0
    ke7 = 4.0 / 20.0
    c_wash7 = (24.0 / 4.0) * (1.0 - math.exp(-ke7 * 5.0)) * math.exp(-ke7 * (8.0 - 5.0))

    # L8
    racc8 = 1.0 / (1.0 - math.exp(-(math.log(2.0) / 6.0) * 12.0))
    tmax8 = math.log(1.20 / 0.20) / (1.20 - 0.20)
    pt_ratio8 = math.exp((math.log(2.0) / 4.0) * 6.0)

    # L9
    s9 = 0.25 + 0.45 + 0.30
    p9 = 0.25 * 0.30
    alpha9 = 0.5 * (s9 + math.sqrt(s9**2 - 4.0 * p9))
    vss9 = 12.0 * (1.0 + 0.45 / 0.30)
    k21_9 = (12.0 * 0.20 + 4.0 * 1.00) / (12.0 + 4.0)

    # L10
    css10 = 10.0 * 45.0 / (60.0 - 45.0)
    tmm10 = (8.0 * math.log(16.0 / 4.0) + (16.0 - 4.0)) / 4.0
    elast10 = 80.0 / (80.0 - 64.0)

    # L11
    aucr11 = 1.0 / (0.80 / (1.0 + 6.0 / 2.0) + 0.20)
    kobs11 = 0.060 * 2.0 / (4.0 + 2.0)
    ess11 = 0.0050 / (0.0050 + kobs11)
    kobs11_d = 0.040 * 4.0 / (4.0 + 4.0)
    aucr11_tdi = 1.0 / (0.80 / (1.0 + kobs11_d / 0.0040) + 0.20)

    # L12
    rss12 = 40.0 * (1.0 - 0.80 * 30.0 / (10.0 + 30.0))
    fa12 = 0.030 / (0.030 + 0.12 * 1.0)
    h2_12 = 1.0 + 3.0 * 20.0 / (20.0 + 20.0)
    t12_eff12 = math.log(2.0) / (0.25 * h2_12)

    # L13
    ph02, ph04 = traces["PH02"], traces["PH04"]
    ph02_occ = gaddum_occupancy(
        float(ph02["agonist_nm"]),
        float(ph02["kd_nm"]),
        float(ph02["antagonist_nm"]),
        float(ph02["kb_nm"]),
    )
    ph04_auc = float(ph04["input_mass_mg"]) / (float(ph04["k10_per_h"]) * float(ph04["v1_l"]))

    # L14
    tpeak14 = math.log(1.00 / 0.25) / (1.00 - 0.25)
    cuss14 = 0.20 * (60.0 / 6.0)
    theta_t14 = cuss14 / (0.50 + cuss14)

    # Project guide
    r1m = eval_pkpd_candidate(reh["R_PH1"])

    # L15
    cuss15 = 0.25 * (120.0 / 8.0)
    hill15 = (3.75**2) / (1.25**2 + 3.75**2)

    # L16
    tmax16 = math.log(1.20 / 0.30) / (1.20 - 0.30)
    easym16 = 125.0 * 1.50 / (1.0 + 1.50)

    return {
        f"{CID}-1:occupancy-kd": (b1, "nM"),
        f"{CID}-1:ligand-depletion-rl": (rl1, "nM"),
        f"{CID}-1:kinetic-relaxation-kobs": (kobs1, "h^-1"),
        f"{CID}-2:schild-kb": (kb2, "nM"),
        f"{CID}-2:cheng-prusoff-ki": (ki2, "nM"),
        f"{CID}-2:schild-log-dr-shift": (dr2, ""),
        f"{CID}-3:operational-ec50": (ec50_3, "nM"),
        f"{CID}-3:partial-agonist-max": (easym_3, ""),
        f"{CID}-3:operational-hill-ec50": (ec50_hill3, "nM"),
        f"{CID}-4:allosteric-kapp": (kapp4, "nM"),
        f"{CID}-4:allosteric-ceiling-ratio": (kceil4, "nM"),
        f"{CID}-4:allosteric-functional-ec50-ceiling": (ec50_ceil4, "nM"),
        f"{CID}-5:hill-effect": (e5, ""),
        f"{CID}-5:hill-span-ratio": (span5, ""),
        f"{CID}-5:hill-inflection-slope": (slope5, ""),
        f"{CID}-6:acid-partition-ratio": (ratio6, ""),
        f"{CID}-6:base-unionized-fraction": (fun6, ""),
        f"{CID}-6:effective-permeability-ratio": (peff_ratio6, ""),
        f"{CID}-7:one-comp-halflife": (th7, "h"),
        f"{CID}-7:zero-order-css": (css7, "mg/L"),
        f"{CID}-7:finite-infusion-washout": (c_wash7, "mg/L"),
        f"{CID}-8:accumulation-ratio": (racc8, ""),
        f"{CID}-8:bateman-tmax": (tmax8, "h"),
        f"{CID}-8:peak-trough-fluctuation-ratio": (pt_ratio8, ""),
        f"{CID}-9:two-comp-eigenvalues": (alpha9, "h^-1"),
        f"{CID}-9:two-comp-vss": (vss9, "L"),
        f"{CID}-9:biexp-microconstant-k21": (k21_9, "h^-1"),
        f"{CID}-10:mm-steady-state": (css10, "mg/L"),
        f"{CID}-10:mm-decay-time": (tmm10, "h"),
        f"{CID}-10:mm-steady-state-elasticity": (elast10, ""),
        f"{CID}-11:reversible-aucr": (aucr11, ""),
        f"{CID}-11:tdi-enzyme-fraction": (ess11, ""),
        f"{CID}-11:tdi-combined-aucr": (aucr11_tdi, ""),
        f"{CID}-12:idr-steady-state": (rss12, ""),
        f"{CID}-12:desensitization-fraction": (fa12, ""),
        f"{CID}-12:idr-model4-relaxation-halflife": (t12_eff12, "h"),
        f"{CID}-13:ph02-occupancy": (ph02_occ, ""),
        f"{CID}-13:ph04-auc": (ph04_auc, ""),
        f"{CID}-14:effect-peak-time": (tpeak14, "h"),
        f"{CID}-14:coupled-target-occ": (theta_t14, ""),
        f"{CID}-project-guide:rehearsal-r1-cuss": (r1m["cuss"], "nM"),
        f"{CID}-project-guide:rehearsal-r1-thalf": (r1m["t_half"], "h"),
        f"{CID}-15:synth-cuss": (cuss15, "nM"),
        f"{CID}-15:synth-hill-occ": (hill15, ""),
        f"{CID}-16:flipflop-tmax": (tmax16, "h"),
        f"{CID}-16:op-degeneracy-ratio": (easym16, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/receptor-compartment-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pkpd-rehearsal.csv")}
    ph06 = traces["PH06"]
    r2m = eval_pkpd_candidate(reh["R_PH2"])

    s9v = 0.40 + 0.60 + 0.20
    p9v = 0.40 * 0.20
    alpha9v = 0.5 * (s9v + math.sqrt(s9v**2 - 4.0 * p9v))

    return {
        (f"{CID}-1:occupancy-kd", "occ-02"): (80.0 * 24.0 / (8.0 + 24.0), "nM"),
        (f"{CID}-2:schild-kb", "kb-02"): (80.0 / (50.0 / 10.0 - 1.0), "nM"),
        (f"{CID}-3:operational-ec50", "op-02"): (250.0 / (1.0 + 4.0), "nM"),
        (f"{CID}-4:allosteric-kapp", "allo-02"): (
            80.0 * (1.0 + 150.0 / 50.0) / (1.0 + 4.0 * 150.0 / 50.0),
            "nM",
        ),
        (f"{CID}-5:hill-effect", "hill-02"): (5.0 + 85.0 * (30.0**2) / (10.0**2 + 30.0**2), ""),
        (f"{CID}-6:acid-partition-ratio", "ph-02"): (
            (1.0 + 10.0 ** (7.0 - 5.0)) / (1.0 + 10.0 ** (6.0 - 5.0)),
            "",
        ),
        (f"{CID}-7:one-comp-halflife", "pk1-02"): (math.log(2.0) * 30.0 / 6.0, "h"),
        (f"{CID}-8:accumulation-ratio", "acc-02"): (
            1.0 / (1.0 - math.exp(-(math.log(2.0) / 8.0) * 8.0)),
            "",
        ),
        (f"{CID}-9:two-comp-eigenvalues", "pk2-02"): (alpha9v, "h^-1"),
        (f"{CID}-10:mm-steady-state", "mm-02"): (12.0 * 60.0 / (80.0 - 60.0), "mg/L"),
        (f"{CID}-11:reversible-aucr", "ddi-02"): (1.0 / (0.90 / (1.0 + 8.0 / 1.0) + 0.10), ""),
        (f"{CID}-12:idr-steady-state", "idr-02"): (
            60.0 * (1.0 - 0.90 * 40.0 / (20.0 + 40.0)),
            "",
        ),
        (f"{CID}-13:ph02-occupancy", "ph06-occ"): (
            gaddum_occupancy(
                float(ph06["agonist_nm"]),
                float(ph06["kd_nm"]),
                float(ph06["antagonist_nm"]),
                float(ph06["kb_nm"]),
            ),
            "",
        ),
        (f"{CID}-14:effect-peak-time", "ke0-02"): (math.log(0.80 / 0.20) / (0.80 - 0.20), "h"),
        (f"{CID}-project-guide:rehearsal-r1-cuss", "r2-cuss"): (r2m["cuss"], "nM"),
        (f"{CID}-15:synth-cuss", "syn-02"): (0.20 * (90.0 / 6.0), "nM"),
        (f"{CID}-16:flipflop-tmax", "id-02"): (math.log(1.50 / 0.50) / (1.50 - 0.50), "h"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/receptor-compartment-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pkpd-rehearsal.csv")}

    tmax8 = math.log(1.20 / 0.20) / (1.20 - 0.20)
    s9 = 0.25 + 0.45 + 0.30
    p9 = 0.25 * 0.30
    beta9 = 0.5 * (s9 - math.sqrt(s9**2 - 4.0 * p9))

    ph01, ph03, ph04 = traces["PH01"], traces["PH03"], traces["PH04"]
    r1m = eval_pkpd_candidate(reh["R_PH1"])
    r2m = eval_pkpd_candidate(reh["R_PH2"])

    return {
        f"{CID}-1:scatchard-depletion-di": {
            "theta": 3.0 / 4.0,
            "b_spec": 86.0 - 0.30 * 20.0,
            "depletion_regime": "0",
        },
        f"{CID}-2:schild-regression-di": {
            "pa2": -math.log10(2.50e-8),
            "dr_shifted": 1.0 + 100.0 / 25.0,
            "schild_slope": "0",
        },
        f"{CID}-3:furchgott-reserve-di": {
            "ka_nm": (5.0 - 1.0) / 0.020,
            "frac_rem": 1.0 / 5.0,
            "reserve_meaning": "0",
        },
        f"{CID}-4:ternary-complex-di": {
            "kapp_high": 100.0 * (1.0 + 4.0) / (1.0 + 5.0 * 4.0),
            "tau_eff": 2.0 * (1.0 + 5.0 * 2.0 * 4.0) / (1.0 + 5.0 * 4.0),
            "ceiling_feature": "0",
        },
        f"{CID}-5:bliss-loewe-di": {
            "bliss_pred": 0.40 + 0.50 - 0.40 * 0.50,
            "loewe_ci": 15.0 / 30.0 + 12.0 / 40.0,
            "synergy_class": "0",
        },
        f"{CID}-6:ion-trapping-di": {
            "base_ratio": (1.0 + 10.0 ** (8.0 - 5.4)) / (1.0 + 10.0 ** (8.0 - 7.4)),
            "logd_eff": 2.50 + math.log10(1.0 / (1.0 + 10.0 ** (7.4 - 5.4))),
            "trapping_direction": "0",
        },
        f"{CID}-7:one-comp-auc-di": {
            "auc_inf": 150.0 / 6.0,
            "c_at_10h": (150.0 / 30.0) * math.exp(-(6.0 / 30.0) * 10.0),
            "auc_invariance": "0",
        },
        f"{CID}-8:superposition-absorption-di": {
            "css_avg": (0.80 * 100.0) / (5.0 * 8.0),
            "c_peak": (0.80 * 100.0 / 25.0) * math.exp(-0.20 * tmax8),
            "flip_flop_note": "0",
        },
        f"{CID}-9:biexponential-di": {
            "beta_rate": beta9,
            "auc_total": 8.0 / 1.0 + 4.0 / 0.10,
            "vbeta_vs_vss": "0",
        },
        f"{CID}-10:nonlinear-fu-di": {
            "cl_at_c": 60.0 / (10.0 + 20.0),
            "cu_ss": 0.050 * 40.0,
            "fu_invariance": "0",
        },
        f"{CID}-11:ddi-ratios-di": {
            "kobs": 0.060 * 2.0 / (4.0 + 2.0),
            "aucr_tdi": 1.0 / (0.75 / 5.0 + 0.25),
            "fm_ceiling": "0",
        },
        f"{CID}-12:turnover-hysteresis-di": {
            "r0_base": 12.0 / 0.30,
            "rss_m4": 40.0 / (1.0 + 3.0 * 40.0 / 60.0),
            "hysteresis_loop": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ph01_vss": float(ph01["v1_l"]) * (1.0 + float(ph01["k12_per_h"]) / float(ph01["k21_per_h"])),
            "ph03_auc": float(ph03["input_mass_mg"]) / (float(ph03["k10_per_h"]) * float(ph03["v1_l"])),
            "ph04_occ_pred": gaddum_occupancy(
                float(ph04["agonist_nm"]),
                float(ph04["kd_nm"]),
                float(ph04["antagonist_nm"]),
                float(ph04["kb_nm"]),
            ),
            "ph04_diag": "0",
        },
        f"{CID}-14:coupled-tradeoffs-di": {
            "cuss": 0.10 * (45.0 / 5.0),
            "theta_off": 0.90 / (29.1 + 0.90),
            "decoupled_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_tt": r1m["theta_target"],
            "r2_tt": r2m["theta_target"],
            "r1_aucr": r1m["aucr"],
            "r2_aucr": r2m["aucr"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-di": {
            "vss_l": 10.0 * (1.0 + 0.60 / 0.40),
            "aucr": 1.0 / (0.60 / 5.0 + 0.40),
            "rss": 50.0 * (1.0 - 0.80 * 6.0 / (2.0 + 6.0)),
            "limiting_check": "0",
        },
        f"{CID}-16:identifiability-di": {
            "ec50_m1": 40.0 / 4.0,
            "ec50_m2": 25.0 / 2.5,
            "vf_ratio": 1.20 / 0.30,
            "probe_choice": "0",
        },
    }


def test_pharmacology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.1", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["physiology", "biochemistry"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statistics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") >= 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") >= 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assess in MANIFEST["assessments"]:
        assert sum(BANK[qid]["points"] for qid in assess["question_ids"]) == assess["points"]
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "pharmacology-ref-mit-ocw-hst-151-spring-2005",
        "pharmacology-ref-mit-ocw-hst-151-syllabus",
        "pharmacology-ref-mit-ocw-hst-151-notes",
        "pharmacology-ref-mit-ocw-hst-151-readings",
        "pharmacology-ref-mit-ocw-20-320-syllabus",
        "pharmacology-ref-mit-ocw-hst-542j-syllabus",
        "pharmacology-ref-iuphar-gtopdb",
        "pharmacology-ref-openstax-bio2e-9-1",
        "pharmacology-ref-openstax-chem2e-14-6",
        "pharmacology-ref-libretexts-biochem",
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
    for term in ("unreviewed", "formative-only", "human dosing", "clinical trial", "regulatory"):
        assert term in scope_text

    # Guardrail: no human dosing, prescribing, clinical trial execution, or regulatory approval
    # protocols anywhere in modules, CSVs, question banks, or case prompts.
    forbidden_operational = re.compile(
        r"\b(?:human dosing|mg/kg|patient dosing|therapeutic regimen|dosage regimen|loading dose|"
        r"maintenance dose|prescribe|prescribing|clinical trial|phase [123] trial|ind application|"
        r"nda submission|fda approval|ema approval|clinical bioequivalence|therapeutic drug monitoring)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for ch in text:
            assert ord(ch) >= 32 or ch in "\n\r\t", f"Control char in {path}"
        if path.name not in {"course.json", "syllabus.md", "scope-crosswalk.md"}:
            assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_pharmacology_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_pharmacology_variant_items_recompute_and_grade(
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
def test_pharmacology_data_interpretation_items_recompute_and_grade(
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


def test_pharmacology_choice_items_grade():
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


def test_pharmacology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/receptor-compartment-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"ligand-sweep", "chamber-sweep"}

    for row in traces:
        occ_pred = gaddum_occupancy(
            float(row["agonist_nm"]),
            float(row["kd_nm"]),
            float(row["antagonist_nm"]),
            float(row["kb_nm"]),
        )
        vss_pred = float(row["v1_l"]) * (1.0 + float(row["k12_per_h"]) / float(row["k21_per_h"]))
        auc_pred = float(row["input_mass_mg"]) / (float(row["k10_per_h"]) * float(row["v1_l"]))
        assert float(row["measured_vss_l"]) == pytest.approx(vss_pred, abs=0.01)
        if row["evidence_status"] == "occupancy-mismatch":
            assert abs(float(row["measured_occupancy"]) - occ_pred) > 0.20
        else:
            assert float(row["measured_occupancy"]) == pytest.approx(occ_pred, abs=1e-4)
        if row["evidence_status"] == "auc-channel-unrecorded":
            assert row["measured_auc_mg_h_l"] == ""
        else:
            assert float(row["measured_auc_mg_h_l"]) == pytest.approx(auc_pred, abs=0.01)

    for row in load_csv("assignments/pkpd-rehearsal.csv"):
        m = eval_pkpd_candidate(row)
        passes = (
            m["theta_target"] >= 0.750
            and m["theta_off"] <= 0.100
            and m["aucr"] <= 2.00
            and 4.00 <= m["t_half"] <= 24.0
            and m["cuss"] <= 20.0
        )
        assert passes is (row["candidate_id"] == "R_PH1")

    project_passing = []
    for row in load_csv("assessment-specs/pkpd-candidates.csv"):
        m = eval_pkpd_candidate(row)
        passes = (
            m["theta_target"] >= 0.750
            and m["theta_off"] <= 0.100
            and m["aucr"] <= 2.00
            and 4.00 <= m["t_half"] <= 24.0
            and m["cuss"] <= 20.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_PH1", "P_PH4"]

    guide = (COURSE / "assignments/pkpd-identifiability-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_PH1", "P_PH2", "P_PH3", "P_PH4"):
        assert cid in guide
    assert "2.500" in guide


def test_pharmacology_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-gaddum-competitive-occupancy",
            "(C / Kd) / (1 + C / Kd + I / Ki)",
            "C / (Kd + C)",
        ),
        (
            f"{CID}-7:symbolic-steady-state-concentration",
            "R_in * (1 / CL)",
            "R_in * CL",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-1:graph-langmuir-bound-isotherm",
        f"{CID}-10:graph-mm-steady-state-hockey-stick",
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


def test_pharmacology_structured_items_grade_full_partial_and_wrong():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:receptor-compartment-trace-audit-structured",
            f"{CID}-16:flipflop-operational-identifiability-audit-structured",
        ),
    )
