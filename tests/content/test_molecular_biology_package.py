"""Molecular Biology 0.4.0 package validation, link-only provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/molecular-biology"
CID = "molecular-biology"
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

R_KCAL = 1.987e-3
RT_310_KCAL = 0.616
N_NS = 4_600_000.0

EXPECTED_SOURCES = {
    "molbio-mit-ocw-7-28x-landing",
    "molbio-mit-ocw-7-06x-landing",
    "molbio-mit-ocw-7-01sc-molecular-biology",
    "molbio-mit-ocw-7-01sc-recombinant-dna",
    "molbio-mit-ocw-7-03-syllabus",
    "molbio-mit-ocw-7-05-syllabus",
    "molbio-openstax-bio2e-ch14-dna",
    "molbio-openstax-bio2e-ch15-genes",
    "molbio-openstax-bio2e-ch16-regulation",
    "molbio-openstax-bio2e-ch17-biotech",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def tm_k(dh_kcal: float, ds_kcal_k: float, ct_um: float) -> float:
    return dh_kcal / (ds_kcal_k + R_KCAL * math.log((ct_um * 1e-6) / 4.0))


def fc_rep(r_tf: float, dg_kbt: float) -> float:
    return 1.0 / (1.0 + (r_tf / N_NS) * math.exp(dg_kbt))


def half_life_min(gamma: float) -> float:
    return math.log(2.0) / gamma


def fano_telegraph(kon: float, koff: float, ktx: float, gamma: float) -> float:
    return 1.0 + (koff * ktx) / ((kon + koff) * (kon + koff + gamma))


def specificity_ratio(ddg_kcal: float, rt_kcal: float = RT_310_KCAL) -> float:
    return math.exp(ddg_kcal / rt_kcal)


def crispri_kd(kd0: float, ddg_kcal: float, rt_kcal: float = RT_310_KCAL) -> float:
    return kd0 * math.exp(ddg_kcal / rt_kcal)


def crispri_ftx(kd0: float, ddg_kcal: float, conc: float, rt_kcal: float = RT_310_KCAL) -> float:
    return 1.0 / (1.0 + conc / crispri_kd(kd0, ddg_kcal, rt_kcal))


def pfaffl_fc(eff_t: float, dcq_t: float, eff_r: float, dcq_r: float) -> float:
    return ((1.0 + eff_t) ** (-dcq_t)) / ((1.0 + eff_r) ** (-dcq_r))


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/transcription-perturbation-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/gene-circuit-rehearsal.csv")}

    mb02 = traces["MB02"]
    mb06 = traces["MB06"]
    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]

    mm_root = (-(0.200 * 10.0 + 8.00 - 6.00) + math.sqrt((0.200 * 10.0 + 8.00 - 6.00) ** 2 + 4.0 * 0.200 * 60.0)) / (2.0 * 0.200)
    cerna_a = 0.200 / 2.00
    cerna_b = cerna_a * 0.200 + (5.00 + 15.0) - 12.0
    cerna_c = -12.0 * 0.200
    cerna_x = (-cerna_b + math.sqrt(cerna_b**2 - 4.0 * cerna_a * cerna_c)) / (2.0 * cerna_a)
    loop_opt = (2.0 / 3.0) * 450.0

    return {
        "molecular-biology-1:duplex-tm": (tm_k(-152.0, -0.420, 4.0), "K"),
        "molecular-biology-1:superhelical-density": ((470.0 - 5250.0 / 10.5) / (5250.0 / 10.5), ""),
        "molecular-biology-1:salt-corrected-tm": (
            -164.0 / (-0.440 + 0.368e-3 * (21 - 1) * math.log(0.050) + R_KCAL * math.log((2.0e-6) / 4.0)),
            "K",
        ),
        "molecular-biology-2:boltzmann-nuc-occ": (1.0 / (1.0 + (1.0 / 0.050) * math.exp(-4.00)), ""),
        "molecular-biology-2:apparent-kd-chromatin": (1.50 * (1.0 + math.exp(5.00)), "nM"),
        "molecular-biology-2:collaborative-tf-occupancy": (
            (0.0100 * (50.0 / 10.0) * (1.0 + 190.0 / 10.0))
            / (1.0 + 0.0100 * (1.0 + 50.0 / 10.0) * (1.0 + 190.0 / 10.0)),
            "",
        ),
        "molecular-biology-3:min-s-phase": (1.80e8 / (2.0 * 2500.0 * 1800.0), "min"),
        "molecular-biology-3:telomere-divisions": ((10500.0 - 3300.0) / 60.0, ""),
        "molecular-biology-3:lagging-polymerase-min-speed": (
            1200.0 / (1.0 - (0.0750 * 1200.0) / 240.0),
            "",
        ),
        "molecular-biology-4:steady-lesion-load": ((3.00e-12 * 1.50e9) / 5.00e-3, ""),
        "molecular-biology-4:dsb-hr-fraction": (0.90 / (0.60 + 0.90), ""),
        "molecular-biology-4:mm-lesion-saturation-load": ((120.0 * 36.0) / (48.0 - 36.0), ""),
        "molecular-biology-5:boltzmann-repression-fc": (fc_rep(230.0, 14.0), ""),
        "molecular-biology-5:pause-elongation-speed": (2400.0 / (2400.0 / 80.0 + 5.0 * 0.40 * 15.0), ""),
        "molecular-biology-5:mcclure-tau-isomerization": (
            (1.0 / 0.0800) + 1.0 / (0.0400 * 0.0800 * 50.0),
            "s",
        ),
        "molecular-biology-6:hill-dynamic-span": (81.0 ** (1.0 / 4.0), ""),
        "molecular-biology-6:condensate-c-in": ((30.0 * 20.0) / (1.0 + 0.025 * (30.0 - 1.0)), "nM"),
        "molecular-biology-6:jacobson-stockmayer-loop-ratio": (
            ((1500.0 / loop_opt) ** 1.5) * math.exp(-450.0 / loop_opt + 450.0 / 1500.0),
            "",
        ),
        "molecular-biology-7:splice-info-bits": (0.75 * math.log2(3.0), ""),
        "molecular-biology-7:mrna-decay-time": (120.0 * math.exp(-0.080 * 15.0), ""),
        "molecular-biology-7:cotranscriptional-window-inclusion": (
            (1.0 - math.exp(-0.0120 * 3600.0 / 20.0)) - (1.0 - math.exp(-0.0120 * 3600.0 / 60.0)),
            "",
        ),
        "molecular-biology-8:risc-linear-repression": (0.150 / (0.150 + 3.00 * 0.150), ""),
        "molecular-biology-8:mm-risc-steady-state": (mm_root, "nM"),
        "molecular-biology-8:cerna-titration-steady-state": (5.00 / (0.200 + cerna_x), "nM"),
        "molecular-biology-9:polysome-count": (0.500 * (330.0 * 0.050 + 30.0 * 0.250), ""),
        "molecular-biology-9:tasep-jmax": (25.0 / ((math.sqrt(16.0) + 1.0) ** 2), ""),
        "molecular-biology-9:hopfield-proofreading-selectivity": (
            ((250.0 + 20.0) / (5.0 + 20.0)) * ((100.0 + 18.0) / (2.0 + 18.0)),
            "",
        ),
        "molecular-biology-10:c1ffl-delay": ((1.0 / 0.080) * math.log(120.0 / (120.0 - 60.0)), "min"),
        "molecular-biology-10:toggle-jacobian-slope": ((2.0 * 4.0) / (1.0 + 4.0), ""),
        "molecular-biology-10:nar-speedup-halftime": (
            (1.0 / 0.0400) * math.log(125.0 / (125.0 - 12.5)),
            "min",
        ),
        "molecular-biology-11:telegraph-fano": (fano_telegraph(0.050, 1.95, 8.00, 0.500), ""),
        "molecular-biology-11:extrinsic-fraction": (0.5 * 0.140, ""),
        "molecular-biology-11:negbin-burst-zero-prob": ((1.0 + 4.00) ** (-1.50), ""),
        "molecular-biology-12:crispr-offtarget-kd": (crispri_kd(0.400, 3.08), "nM"),
        "molecular-biology-12:cas9-cleavage-prob": (0.300 / (0.300 + 5.70), ""),
        "molecular-biology-12:crispr-selectivity-collapse": (
            (crispri_kd(0.500, 2.464) + 10.0) / (0.500 + 10.0),
            "",
        ),
        "molecular-biology-13:qpcr-eff-from-slope": (10.0 ** (1.0 / 3.80) - 1.0, ""),
        "molecular-biology-13:chip-enrichment": ((240.0 / 1.20e7) / (80.0 / 1.60e7), ""),
        "molecular-biology-14:mb02-crispri-ftx": (
            crispri_ftx(
                float(mb02["kd0_nm"]),
                float(mb02["ddg_mismatch_kcal_mol"]),
                float(mb02["dcas9_conc_nm"]),
                float(mb02["rt_kcal_mol"]),
            ),
            "",
        ),
        "molecular-biology-14:mb06-pfaffl-fc": (
            pfaffl_fc(
                float(mb06["qpcr_eff_target"]),
                float(mb06["dcq_target"]),
                float(mb06["qpcr_eff_ref"]),
                float(mb06["dcq_ref"]),
            ),
            "",
        ),
        "molecular-biology-project-guide:rehearsal-tm": (
            tm_k(float(ra["dh_kcal_mol"]), float(ra["ds_kcal_mol_k"]), float(ra["ct_um"])),
            "K",
        ),
        "molecular-biology-project-guide:rehearsal-fc": (
            fc_rep(float(rb["repressor_copy_n"]), float(rb["binding_energy_kbt"])),
            "",
        ),
        "molecular-biology-15:coupled-protein-cv": ((1.0 / 2500.0) + (4.00 / 5.00) * 0.100, ""),
        "molecular-biology-15:turnover-atp-flux": (60.0 * 0.100 * 1200.0 * 2.0, ""),
        "molecular-biology-16:audit-decay-gamma": (4.50 / 18.0, ""),
        "molecular-biology-16:audit-tpm-inflation": ((80.0 / 160000.0) / (80.0 / 40000.0), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    mm_alt = (-(0.250 * 8.00 + 6.00 - 5.00) + math.sqrt((0.250 * 8.00 + 6.00 - 5.00) ** 2 + 4.0 * 0.250 * 40.0)) / (2.0 * 0.250)
    return {
        ("molecular-biology-1:duplex-tm", "alt-1"): (tm_k(-180.0, -0.490, 2.0), "K"),
        ("molecular-biology-1:superhelical-density", "alt-1"): ((285.0 - 3150.0 / 10.5) / (3150.0 / 10.5), ""),
        ("molecular-biology-2:boltzmann-nuc-occ", "alt-1"): (1.0 / (1.0 + (1.0 / 0.100) * math.exp(-3.00)), ""),
        ("molecular-biology-2:apparent-kd-chromatin", "alt-1"): (3.00 * (1.0 + math.exp(3.50)), "nM"),
        ("molecular-biology-3:min-s-phase", "alt-1"): (2.40e8 / (2.0 * 3000.0 * 1600.0), "min"),
        ("molecular-biology-3:telomere-divisions", "alt-1"): ((8400.0 - 2800.0) / 80.0, ""),
        ("molecular-biology-4:steady-lesion-load", "alt-1"): ((1.50e-12 * 2.00e9) / 2.50e-3, ""),
        ("molecular-biology-4:dsb-hr-fraction", "alt-1"): (0.45 / (0.80 + 0.45), ""),
        ("molecular-biology-5:boltzmann-repression-fc", "alt-1"): (fc_rep(460.0, 13.0), ""),
        ("molecular-biology-5:pause-elongation-speed", "alt-1"): (1500.0 / (1500.0 / 50.0 + 4.0 * 0.50 * 10.0), ""),
        ("molecular-biology-6:hill-dynamic-span", "alt-1"): (81.0 ** (1.0 / 2.0), ""),
        ("molecular-biology-6:condensate-c-in", "alt-1"): ((40.0 * 12.0) / (1.0 + 0.015 * (40.0 - 1.0)), "nM"),
        ("molecular-biology-7:splice-info-bits", "alt-1"): (0.50 * math.log2(2.0), ""),
        ("molecular-biology-7:mrna-decay-time", "alt-1"): (90.0 * math.exp(-0.120 * 10.0), ""),
        ("molecular-biology-8:risc-linear-repression", "alt-1"): (0.050 / (0.050 + 2.00 * 0.100), ""),
        ("molecular-biology-8:mm-risc-steady-state", "alt-1"): (mm_alt, "nM"),
        ("molecular-biology-9:polysome-count", "alt-1"): (0.400 * (260.0 * 0.050 + 20.0 * 0.350), ""),
        ("molecular-biology-9:tasep-jmax", "alt-1"): (20.0 / ((math.sqrt(9.0) + 1.0) ** 2), ""),
        ("molecular-biology-10:c1ffl-delay", "alt-1"): ((1.0 / 0.120) * math.log(150.0 / (150.0 - 90.0)), "min"),
        ("molecular-biology-10:toggle-jacobian-slope", "alt-1"): ((2.0 * 1.0) / (1.0 + 1.0), ""),
        ("molecular-biology-11:telegraph-fano", "alt-1"): (fano_telegraph(0.040, 0.960, 6.00, 0.250), ""),
        ("molecular-biology-11:extrinsic-fraction", "alt-1"): (0.5 * 0.100, ""),
        ("molecular-biology-12:crispr-offtarget-kd", "alt-1"): (crispri_kd(0.600, 2.464), "nM"),
        ("molecular-biology-12:cas9-cleavage-prob", "alt-1"): (1.80 / (1.80 + 0.200), ""),
        ("molecular-biology-13:qpcr-eff-from-slope", "alt-1"): (10.0 ** (1.0 / 3.50) - 1.0, ""),
        ("molecular-biology-13:chip-enrichment", "alt-1"): ((150.0 / 1.00e7) / (100.0 / 2.00e7), ""),
        ("molecular-biology-15:coupled-protein-cv", "alt-1"): ((1.0 / 2500.0) + (1.50 / 25.0) * 0.100, ""),
        ("molecular-biology-15:turnover-atp-flux", "alt-1"): (60.0 * 0.010 * 1200.0 * 2.0, ""),
        ("molecular-biology-16:audit-decay-gamma", "alt-1"): (6.00 / 25.0, ""),
        ("molecular-biology-16:audit-tpm-inflation", "alt-1"): ((100.0 / 250000.0) / (100.0 / 50000.0), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/transcription-perturbation-traces.csv")}
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/gene-circuit-rehearsal.csv")}
    mb03, mb04 = traces["MB03"], traces["MB04"]
    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]

    x_act = (230.0 / N_NS) * math.exp(12.5)
    f_act = math.exp(2.50)

    return {
        "molecular-biology-1:hybrid-topo-table": {
            "dg_310": -160.0 - 310.0 * (-0.440),
            "d_wr": 4.0,
            "salt_effect": "0",
        },
        "molecular-biology-2:chromatin-access-table": {
            "k_acc": math.exp(-4.00),
            "theta_chrom": 80.0 / (80.0 + 4.00 * (1.0 + math.exp(4.00))),
            "collab_effect": "0",
        },
        "molecular-biology-3:replisome-fidelity-table": {
            "run_len": 800.0 / 0.040,
            "err_pow10": (2.5e-5 * 2.0e-2 * 1.0e-3) * 1e10,
            "clamp_role": "0",
        },
        "molecular-biology-4:proofreading-dsb-table": {
            "f_eq_pct": 100.0 * math.exp(-3.08 / 0.616),
            "tau_dsb": 1.0 / (0.50 + 0.50),
            "proof_req": "0",
        },
        "molecular-biology-5:activation-boltzmann-table": {
            "act_weight": x_act,
            "fc_act": (1.0 + x_act * f_act) / (1.0 + x_act),
            "sat_cap": "0",
        },
        "molecular-biology-6:enhancer-loop-duty-table": {
            "contact_ratio": (100.0 / 20.0) ** (-0.80),
            "duty_cycle": 0.040 / (0.040 + 0.160),
            "tad_role": "0",
        },
        "molecular-biology-7:splicing-nmd-table": {
            "nascent_psi": 0.40 / 0.80,
            "steady_psi": (0.40 / 0.050) / ((0.40 / 0.050) + (0.40 / 0.200)),
            "nmd_pitfall": "0",
        },
        "molecular-biology-8:cerna-threshold-table": {
            "sponge_copies": 900.0 / 6.0,
            "rep_fold": (0.100 + 0.900) / 0.100,
            "cerna_regime": "0",
        },
        "molecular-biology-9:ribosome-proofreading-table": {
            "f_eq": math.exp(-3.08 / 0.616),
            "f_proof_1e5": (math.exp(-3.08 / 0.616) ** 2) * 1e5,
            "gtp_step": "0",
        },
        "molecular-biology-10:grn-switch-table": {
            "lambda_plus": -1.0 + 1.60,
            "on_off_ratio": 9.90 / 0.101,
            "n1_case": "0",
        },
        "molecular-biology-11:telegraph-burst-table": {
            "mu_m": (0.030 / (0.030 + 1.47)) * (6.00 / 0.100),
            "fano_exact": fano_telegraph(0.030, 1.47, 6.00, 0.100),
            "freq_vs_size": "0",
        },
        "molecular-biology-12:crispri-saturation-table": {
            "ftx_on": 1.0 / (1.0 + 50.0 / 0.500),
            "ftx_off": 1.0 / (1.0 + 50.0 / 25.0),
            "sat_diag": "0",
        },
        "molecular-biology-13:tpm-deseq-table": {
            "tpm_a_s1": 1e6 * (200.0 / 1000.0),
            "tpm_a_s2": 1e6 * (200.0 / 5000.0),
            "norm_choice": "0",
        },
        "molecular-biology-14:lab-reconciliation": {
            "mb03_kd": crispri_kd(
                float(mb03["kd0_nm"]), float(mb03["ddg_mismatch_kcal_mol"]), float(mb03["rt_kcal_mol"])
            ),
            "mb03_rna": float(mb03["rnaseq_tpm_pert"]) / float(mb03["rnaseq_tpm_ctrl"]),
            "mb04_pfaffl": pfaffl_fc(
                float(mb04["qpcr_eff_target"]),
                float(mb04["dcq_target"]),
                float(mb04["qpcr_eff_ref"]),
                float(mb04["dcq_ref"]),
            ),
            "mb04_diag": "0",
        },
        "molecular-biology-project-guide:rehearsal-full-reconcile": {
            "alpha_thalf": half_life_min(float(ra["gamma_m_per_min"])),
            "alpha_fano": fano_telegraph(
                float(ra["k_on_per_min"]),
                float(ra["k_off_per_min"]),
                float(ra["k_tx_per_min"]),
                float(ra["gamma_m_per_min"]),
            ),
            "alpha_soff": specificity_ratio(float(ra["ddg_mm_kcal_mol"]), float(ra["rt_kcal_mol"])),
            "beta_fano": fano_telegraph(
                float(rb["k_on_per_min"]),
                float(rb["k_off_per_min"]),
                float(rb["k_tx_per_min"]),
                float(rb["gamma_m_per_min"]),
            ),
            "decision": "0",
        },
        "molecular-biology-15:multiscale-timescale-table": {
            "tf_ratio": 600.0 / 5.0,
            "dcas9_tau_min": (1.0 / 0.00050) / 60.0,
            "qss_validity": "0",
        },
        "molecular-biology-16:causal-audit-table": {
            "t1_gamma_ctrl": 12.0 / 120.0,
            "t1_gamma_pert": 3.0 / 30.0,
            "t2_diag": "0",
        },
    }


def test_molecular_biology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (
        "molecular-biology",
        "0.4.0",
        "partial",
    )
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["cell-biology", "biochemistry"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert len({q["type"] for q in BANK.values()}) >= 4
    variant_questions = [q for q in BANK.values() if "randomization" in q]
    assert len(variant_questions) == 30
    assert {c["id"] for c in CARDS} and {o["id"] for o in MANIFEST["lesson_objectives"]} <= {
        oid for c in CARDS for oid in c["objective_ids"]
    }

    assert {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]} == EXPECTED_SOURCES
    assert all(m["original_content"] is True and m["license"] == "CC-BY-4.0" for m in SOURCE_MAP["modules"])
    if EXPECTED_SOURCES <= set(REGISTRY):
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
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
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
    for term in ("clinical", "fda/ema", "dosing", "unreviewed", "formative-only"):
        assert term in scope_text

    # R4 exclusion check: ensure no operational dosing/clinical approval instruction leaks across all readings
    forbidden_operational = re.compile(
        r"\b(?:mg/kg|phase\s+iii\s+trial|inject\s+\d+\s*ml|pipette\s+\d+\s*u[lm]|pcr\s+anneal\s+at\s+\d+)\b",
        re.IGNORECASE,
    )
    for md_path in [*sorted((COURSE / "modules").glob("*.md")), *sorted((COURSE / "labs").glob("*.md")), *sorted((COURSE / "assignments").glob("*.md"))]:
        assert not forbidden_operational.search(md_path.read_text(encoding="utf-8")), md_path.name


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_molecular_biology_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    base = BANK[qid]
    item = {k: v for k, v in base.items() if k != "randomization"}
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_molecular_biology_authored_variants_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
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
def test_molecular_biology_data_interpretation_items_recompute_and_grade(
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


def test_molecular_biology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/transcription-perturbation-traces.csv")
    assert len(traces) == 6
    mb05 = next(r for r in traces if r["record_id"] == "MB05")
    assert mb05["rnaseq_tpm_pert"] == ""
    assert mb05["evidence_status"] == "rnaseq-channel-unrecorded"
    mb01, mb02 = traces[0], traces[1]
    assert mb01["replicate_group"] == mb02["replicate_group"] == "G1-batch-A"

    for r in load_csv("assignments/gene-circuit-rehearsal.csv"):
        passes = (
            tm_k(float(r["dh_kcal_mol"]), float(r["ds_kcal_mol_k"]), float(r["ct_um"])) >= 330.0
            and fc_rep(float(r["repressor_copy_n"]), float(r["binding_energy_kbt"])) <= 0.050
            and half_life_min(float(r["gamma_m_per_min"])) <= 10.0
            and fano_telegraph(
                float(r["k_on_per_min"]),
                float(r["k_off_per_min"]),
                float(r["k_tx_per_min"]),
                float(r["gamma_m_per_min"]),
            )
            <= 5.00
            and specificity_ratio(float(r["ddg_mm_kcal_mol"]), float(r["rt_kcal_mol"])) >= 60.0
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    for r in load_csv("assessment-specs/gene-circuit-candidates.csv"):
        passes = (
            tm_k(float(r["dh_kcal_mol"]), float(r["ds_kcal_mol_k"]), float(r["ct_um"])) >= 330.0
            and fc_rep(float(r["repressor_copy_n"]), float(r["binding_energy_kbt"])) <= 0.050
            and half_life_min(float(r["gamma_m_per_min"])) <= 10.0
            and fano_telegraph(
                float(r["k_on_per_min"]),
                float(r["k_off_per_min"]),
                float(r["k_tx_per_min"]),
                float(r["gamma_m_per_min"]),
            )
            <= 6.00
            and specificity_ratio(float(r["ddg_mm_kcal_mol"]), float(r["rt_kcal_mol"])) >= 50.0
        )
        if passes:
            project_passing.append(r["candidate_id"])
    assert project_passing == ["G_A", "G_D"]

    guide = (COURSE / "assignments/gene-circuit-audit-project-guide.md").read_text(encoding="utf-8")
    assert "G_A" in guide and "G_D" in guide
    assert "G_B" in guide and "319.95" in guide


def test_molecular_biology_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-5:symbolic-pause-elongation-speed",
                "L / (L / v_0 + n_p * p_pause * tau_p)",
                "v_0 + n_p * p_pause * tau_p",
            ),
            (
                f"{CID}-11:symbolic-telegraph-fano-factor",
                "((k_on + k_off) * (k_on + k_off + gamma_m) + k_off * k_tx) / ((k_on + k_off) * (k_on + k_off + gamma_m))",
                "1 + k_on * k_tx / ((k_on + k_off) * (k_on + k_off + gamma_m))",
            ),
        ],
        (
            f"{CID}-5:graph-elongation-speed-vs-pauses",
            f"{CID}-11:graph-telegraph-fano-vs-kon",
        ),
    )


def test_molecular_biology_structured_items_grade_full_partial_and_wrong():
    expected_ids = (
        f"{CID}-14:perturbation-trace-audit-structured",
        f"{CID}-16:causal-vs-associative-audit-structured",
    )
    for qid in expected_ids:
        item = BANK[qid]
        assert item["type"] == "structured"
        specs = item["solution_spec"]["field_specs"]
        fields = {f["id"]: f for f in item["response_fields"]}
        good = {s["id"]: str(s["answer"]) for s in specs}
        bad = {
            s["id"]: str((s["answer"] + 1) % len(fields[s["id"]]["options"]))
            for s in specs
        }
        partial_one = {**bad, specs[0]["id"]: good[specs[0]["id"]]}
        partial_two = {**good, specs[-1]["id"]: bad[specs[-1]["id"]]}

        res_full = grade(item, AttemptRequest(response=good))
        assert res_full.correct and res_full.score == pytest.approx(float(item["points"])), qid
        assert res_full.feedback.diagnosis == "structured_rubric_complete", qid

        res_p1 = grade(item, AttemptRequest(response=partial_one))
        assert not res_p1.correct and res_p1.score == pytest.approx(1.0), qid
        assert res_p1.feedback.diagnosis == "structured_rubric_partial", qid

        res_p2 = grade(item, AttemptRequest(response=partial_two))
        assert not res_p2.correct and res_p2.score == pytest.approx(2.0), qid
        assert res_p2.feedback.diagnosis == "structured_rubric_partial", qid

        res_bad = grade(item, AttemptRequest(response=bad))
        assert not res_bad.correct and res_bad.score == pytest.approx(0.0), qid
        assert res_bad.feedback.diagnosis == "structured_rubric_incorrect", qid

        res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
        assert not res_malformed.correct and res_malformed.score == pytest.approx(0.0), qid
        assert res_malformed.feedback.diagnosis == "malformed_response", qid
