"""Systems Pharmacology, PK/PD Modeling & ADME/Tox 0.2.0
package validation, provenance, CSV recalculations, ID length bounds,
symbolic/graph/variant/structured/file-upload grading, and strictly computational/synthetic
non-clinical, non-regulatory scope tests.
"""

from __future__ import annotations

import base64
import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
CID = "systems-pharmacology-pkpd-drug-metabolism"
COURSE = ROOT / "content/courses" / CID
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
    "sppk-mit-20-320",
    "sppk-mit-20-430j",
    "sppk-nist-bbd",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_dossier_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    qh = float(row["Q_H_L_h"])
    fu = float(row["f_u"])
    clint = float(row["CL_int_L_h"])
    vd = float(row["V_d_L"])
    fm = float(row["f_m_cyp"])
    iki = float(row["I_u_over_K_i"])
    cmax_u = float(row["Cmax_u_nM"])
    ec50 = float(row["EC50_target_nM"])
    ic50_off = float(row["IC50_offtarget_nM"])

    clh = qh * fu * clint / (qh + fu * clint)
    fh_pct = 100.0 * qh / (qh + fu * clint)
    thalf = math.log(2.0) * vd / clh
    aucr = 1.0 / (fm / (1.0 + iki) + (1.0 - fm))
    occ_pct = 100.0 * cmax_u / (ec50 + cmax_u)
    margin = ic50_off / cmax_u

    failed: set[str] = set()
    if fh_pct < 40.0:
        failed.add("hepatic_fh")
    if aucr > 2.0:
        failed.add("ddi_aucr")
    if occ_pct < 75.0:
        failed.add("target_occupancy")
    if margin < 30.0:
        failed.add("offtarget_margin")

    return {
        "clh": clh,
        "fh_pct": fh_pct,
        "thalf": thalf,
        "aucr": aucr,
        "occ_pct": occ_pct,
        "margin": margin,
    }, failed


DOSSIER_ROWS = {r["compound_id"]: r for r in load_csv("labs/adme-tox-dossier-synthetic.csv")}
DOSSIER_X14, _ = eval_dossier_row(DOSSIER_ROWS["Compound_X14"])
DOSSIER_L08, _ = eval_dossier_row(DOSSIER_ROWS["Probe_L08"])
DOSSIER_K22, _ = eval_dossier_row(DOSSIER_ROWS["Analogue_K22"])
DOSSIER_D40, _ = eval_dossier_row(DOSSIER_ROWS["Candidate_D40"])


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "bolus_thalf":
        cl, vd = p
        return math.log(2.0) * vd / cl
    if family == "bolus_ct":
        dose, vd, ke, t = p
        return (dose / vd) * math.exp(-ke * t)
    if family == "infusion_ct":
        r0, cl, ke, t = p
        return (r0 / cl) * (1.0 - math.exp(-ke * t))
    if family == "bateman_tmax":
        ka, ke = p
        return math.log(ka / ke) / (ka - ke)
    if family == "bateman_cmax":
        dose, f_bio, vd, ka, ke = p
        tmax = math.log(ka / ke) / (ka - ke)
        return (f_bio * dose / vd) * math.exp(-ke * tmax)
    if family == "log_trap":
        c1, c2, dt = p
        return (c1 - c2) * dt / math.log(c1 / c2)
    if family == "mm_css":
        vmax, km, r0 = p
        return km * r0 / (vmax - r0)
    if family == "ws_clh":
        qh, fu, clint = p
        return qh * fu * clint / (qh + fu * clint)
    if family == "pt_eh_pct":
        qh, fu, clint = p
        return 100.0 * (1.0 - math.exp(-fu * clint / qh))
    if family == "weak_acid_un_pct":
        ph, pka = p
        return 100.0 / (1.0 + 10.0 ** (ph - pka))
    if family == "weak_base_un_pct":
        ph, pka = p
        return 100.0 / (1.0 + 10.0 ** (pka - ph))
    if family == "gillette_vd":
        vp, vt, fu, fut = p
        return vp + vt * (fu / fut)
    if family == "rc_cap_pct":
        ps, qt = p
        return 100.0 * (1.0 - math.exp(-ps / qt))
    if family == "rev_aucr":
        fm, iki = p
        return 1.0 / (fm / (1.0 + iki) + (1.0 - fm))
    if family == "mbi_kobs":
        kinact, ki, conc = p
        return kinact * conc / (ki + conc)
    if family == "mbi_aucr":
        fm, kdeg, kobs = p
        return 1.0 / (fm * (kdeg / (kdeg + kobs)) + (1.0 - fm))
    if family == "hill_e":
        e0, emax, ec50, gamma, conc = p
        return e0 + emax * (conc**gamma) / (ec50**gamma + conc**gamma)
    if family == "allom":
        a, w, b = p
        return a * (w**b)
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    ("sppk-1:iv-bolus-halflife", "bolus_thalf", [6.0, 48.0]),
    ("sppk-1:iv-bolus-c0-conc", "bolus_ct", [240.0, 48.0, 0.125, 8.0]),
    ("sppk-1:iv-bolus-auc-inf", "exact", [240.0 / 6.0]),
    ("sppk-1:iv-bolus-fraction-eliminated", "exact", [100.0 * (1.0 - 0.5**3)]),
    ("sppk-2:infusion-steady-state", "exact", [36.0 / 9.0]),
    ("sppk-2:infusion-approach-fraction", "infusion_ct", [40.0, 8.0, 0.200, 5.0]),
    ("sppk-2:loading-bolus-mass", "exact", [4.0 * 45.0]),
    ("sppk-2:accumulation-ratio-rac", "exact", [2.0]),
    ("sppk-3:bateman-tmax", "bateman_tmax", [1.00, 0.200]),
    ("sppk-3:bateman-cmax", "bateman_cmax", [200.0, 0.750, 30.0, 1.00, 0.200]),
    ("sppk-3:oral-bioavailability-f", "exact", [100.0 * (60.0 / 200.0) / (50.0 / 100.0)]),
    ("sppk-3:oral-product-bioavailability", "exact", [100.0 * 0.85 * 0.80 * 0.70]),
    ("sppk-4:two-comp-vss", "exact", [20.0 + 9.0 / 0.25]),
    ("sppk-4:biexp-auc", "exact", [25.0]),
    ("sppk-4:two-comp-eigenvalue-beta", "exact", [0.100]),
    ("sppk-4:two-comp-vbeta", "exact", [8.0 / 0.100]),
    ("sppk-5:nca-linear-trapezoid", "exact", [0.5 * 30.0 * 4.0 + 0.5 * 15.0 * 4.0]),
    ("sppk-5:nca-log-linear-trapezoid", "log_trap", [20.0, 10.0, 4.0]),
    ("sppk-5:nca-tail-extrapolation", "exact", [84.0 + 4.0 / 0.250]),
    ("sppk-5:nca-mrt-vss", "exact", [(250.0 / 50.0) * (300.0 / 50.0)]),
    ("sppk-6:mm-apparent-clearance", "exact", [120.0 / (6.0 + 18.0)]),
    ("sppk-6:mm-steady-state-conc", "mm_css", [120.0, 6.0, 90.0]),
    ("sppk-6:mm-supra-proportional-jump", "mm_css", [120.0, 6.0, 96.0]),
    ("sppk-6:mm-bolus-auc", "exact", [(300.0 / 100.0) * (8.0 + 6.0)]),
    ("sppk-7:well-stirred-clh", "ws_clh", [90.0, 0.10, 300.0]),
    ("sppk-7:parallel-tube-eh", "pt_eh_pct", [90.0, 0.10, 900.0]),
    ("sppk-7:hepatic-first-pass-fh", "exact", [100.0 * 90.0 / 450.0]),
    ("sppk-7:oral-auc-high-eh-sensitivity", "exact", [100.0 / 200.0]),
    ("sppk-8:renal-filtration-reabsorption", "exact", [(0.25 * 120.0 + 70.0) * 0.60]),
    ("sppk-8:renal-excretion-ratio", "exact", [150.0 / 60.0]),
    ("sppk-8:weak-acid-unionized-ph", "weak_acid_un_pct", [7.0, 5.0]),
    ("sppk-8:fraction-excreted-unchanged", "exact", [100.0 * 45.0 / 150.0]),
    ("sppk-9:gillette-vd-binding", "gillette_vd", [3.0, 39.0, 0.10, 0.05]),
    ("sppk-9:scatchard-fu-linear", "exact", [100.0 / (1.0 + 570.0 / 30.0)]),
    ("sppk-9:tissue-kp-unbound", "exact", [0.08 / 0.02]),
    ("sppk-9:kpuu-efflux-asymmetry", "exact", [1.20 * 0.025 / 0.10]),
    ("sppk-10:pbpk-organ-time-constant", "exact", [28.0 * 3.0 / 42.0]),
    ("sppk-10:pbpk-vss-sum", "exact", [5.0 + 12.0 + 40.0 + 60.0]),
    ("sppk-10:pbpk-mixed-venous", "exact", [(400.0 + 1400.0) / 300.0]),
    ("sppk-10:pbpk-ps-q-ratio", "rc_cap_pct", [4.0, 40.0]),
    ("sppk-11:reversible-ddi-aucr", "rev_aucr", [0.80, 4.0]),
    ("sppk-11:fm-ceiling-complete-block", "exact", [1.0 / 0.25]),
    ("sppk-11:mbi-kobs-rate", "mbi_kobs", [0.060, 4.0, 2.0]),
    ("sppk-11:mbi-steady-state-aucr", "mbi_aucr", [0.80, 0.0005, 0.0020]),
    ("sppk-12:hill-emax-effect", "hill_e", [10.0, 80.0, 20.0, 2.0, 40.0]),
    ("sppk-12:hill-span-ec90-ec10", "exact", [81.0 ** (1.0 / 2.0)]),
    ("sppk-12:schild-dose-ratio", "exact", [10.0 * (1.0 + 100.0 / 25.0)]),
    ("sppk-12:schild-kb-from-pa2", "exact", [10.0]),
    ("sppk-13:effect-comp-ke0-halflife", "exact", [math.log(2.0) / 0.3465736]),
    ("sppk-13:idr-baseline-r0", "exact", [18.0 / 0.15]),
    ("sppk-13:idr-model1-ss-nadir", "exact", [120.0 * (1.0 - 0.80 * 30.0 / 40.0)]),
    ("sppk-13:idr-model3-stimulation", "exact", [50.0 * (1.0 + 3.0 * 0.5)]),
    ("sppk-14:allometric-clearance-scale", "allom", [0.40, 16.0, 0.75]),
    ("sppk-14:allometric-halflife-exponent", "allom", [2.0, 81.0, 0.25]),
    ("sppk-14:normalized-sensitivity-elasticity", "exact", [1.0 - 0.25]),
    ("sppk-14:fisher-det-collinearity", "exact", [10.0 * 5.0 - 6.0 * 6.0]),
    ("sppk-15:ivive-unbound-clint-mic", "exact", [0.025 / (0.50 * 0.50)]),
    ("sppk-15:ivive-whole-liver-scaling", "exact", [0.10 * 40.0 * 1250.0 * 60.0 / 1000.0]),
    ("sppk-15:unbound-safety-margin", "exact", [DOSSIER_X14["margin"]]),
    ("sppk-16:dossier-x14-ddi-aucr", "exact", [DOSSIER_X14["aucr"]]),
    ("sppk-16:dossier-x14-halflife", "exact", [DOSSIER_X14["thalf"]]),
    ("sppk-16:dossier-k22-clh", "exact", [DOSSIER_K22["clh"]]),
]

VARIANT_CASES = [
    ("sppk-1:iv-bolus-halflife", "v-02", "bolus_thalf", [6.0, 24.0]),
    ("sppk-1:iv-bolus-c0-conc", "v-02", "bolus_ct", [240.0, 48.0, 0.125, 16.0]),
    ("sppk-2:infusion-steady-state", "v-02", "exact", [54.0 / 9.0]),
    ("sppk-3:bateman-tmax", "v-02", "bateman_tmax", [1.20, 0.300]),
    ("sppk-4:two-comp-vss", "v-02", "exact", [20.0 + 9.0 / 0.125]),
    ("sppk-5:nca-linear-trapezoid", "v-02", "exact", [0.5 * 45.0 * 4.0 + 0.5 * 22.5 * 4.0]),
    ("sppk-6:mm-apparent-clearance", "v-02", "exact", [120.0 / (6.0 + 6.0)]),
    ("sppk-7:well-stirred-clh", "v-02", "ws_clh", [90.0, 0.20, 1800.0]),
    ("sppk-8:renal-filtration-reabsorption", "v-02", "exact", [(0.25 * 120.0 + 70.0) * 0.30]),
    ("sppk-9:gillette-vd-binding", "v-02", "gillette_vd", [3.0, 39.0, 0.20, 0.05]),
    ("sppk-10:pbpk-organ-time-constant", "v-02", "exact", [14.0 * 12.0 / 14.0]),
    ("sppk-11:reversible-ddi-aucr", "v-02", "rev_aucr", [0.90, 4.0]),
    ("sppk-12:hill-emax-effect", "v-02", "hill_e", [10.0, 80.0, 20.0, 2.0, 10.0]),
    ("sppk-12:hill-span-ec90-ec10", "v-02", "exact", [81.0 ** (1.0 / 4.0)]),
    ("sppk-13:effect-comp-ke0-halflife", "v-02", "exact", [math.log(2.0) / 0.1732868]),
    ("sppk-14:allometric-clearance-scale", "v-02", "allom", [0.40, 81.0, 0.75]),
    ("sppk-15:ivive-unbound-clint-mic", "v-02", "exact", [0.025 / (0.50 * 0.25)]),
    ("sppk-16:dossier-x14-ddi-aucr", "v-02", "exact", [DOSSIER_L08["aucr"]]),
]

DI_CASES = [
    ("sppk-1:clearance-volume-decoupling-audit", "derived_cl_l_h", "exact", [50.0 * 0.20]),
    ("sppk-2:peak-trough-fluctuation-audit", "css_peak_mg_l", "exact", [4.0 / 0.5]),
    ("sppk-3:flip-flop-identifiability-audit", "true_ka_h_inv", "exact", [0.100]),
    ("sppk-4:volume-hierarchy-audit", "v1_central_l", "exact", [180.0 / 9.0]),
    ("sppk-5:nca-aumc-tail-audit", "aumc_tail", "exact", [48.0 / 0.25 + 4.0 / 0.0625]),
    ("sppk-6:mm-saturation-runaway-audit", "asymptotic_accumulation_rate", "exact", [10.0 / 20.0]),
    ("sppk-7:well-stirred-vs-parallel-tube-audit", "pt_survival_pct", "exact", [100.0 * math.exp(-3.0)]),
    ("sppk-8:urine-ph-reabsorption-audit", "weak_base_unionized_pct", "weak_base_un_pct", [5.0, 7.0]),
    ("sppk-9:displacement-unbound-invariance-audit", "new_cu_ss", "exact", [50.0 / 250.0]),
    ("sppk-10:pbpk-permeability-limit-audit", "net_transmembrane_flux", "exact", [2.0 * 3.0]),
    ("sppk-11:cyp-enzyme-recovery-audit", "recovery_time_75pct_h", "exact", [math.log(4.0) / 0.0231049]),
    ("sppk-12:receptor-reserve-ec50-kd-audit", "operational_ec50_nm", "exact", [100.0 / 10.0]),
    ("sppk-13:hysteresis-loop-direction-audit", "biophase_tmax_h", "exact", [1.0 / 0.40]),
    ("sppk-14:oral-structural-nonidentifiability-audit", "apparent_cl_f_l_h", "exact", [200.0 / 25.0]),
    ("sppk-15:fup-fuinc-cancellation-audit", "d40_margin_fold", "exact", [DOSSIER_D40["margin"]]),
    ("sppk-16:dossier-multi-gate-audit", "k22_aucr_fold", "exact", [DOSSIER_K22["aucr"]]),
]

STRUCTURED_QIDS = [
    "sppk-7:hepatic-extraction-structured",
    "sppk-10:pbpk-mass-balance-structured",
    "sppk-11:ddi-mechanism-structured",
    "sppk-15:ivive-margin-triage-structured",
    "sppk-16:dossier-design-audit-structured",
]

FILE_UPLOAD_QIDS = [
    "sppk-5:csv-nca-replicates-upload",
    "sppk-11:csv-cyp-inhibition-upload",
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_and_outcomes_match_question_bank():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 16
    lo_outcomes = {o["id"]: set(o["course_outcome_ids"]) for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    all_claimed_outcomes = set()
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]
        assessed = {
            oid
            for qid in assessment["question_ids"]
            for lo_id in by_id[qid]["objective_ids"]
            for oid in lo_outcomes[lo_id]
        }
        claimed = set(assessment["objective_ids"]) & outcomes
        assert claimed == assessed, assessment["id"]
        all_claimed_outcomes |= claimed
    assert all_claimed_outcomes == outcomes


def test_package_structure_ids_sources_objectives_and_non_clinical_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Systems Pharmacology, PK/PD Modeling & ADME/Tox"
    assert MANIFEST["domain"] == "Biomedical science"
    assert MANIFEST["level"] == "Year 4 / Graduate"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "pharmacology",
        "biochemistry",
        "differential-equations",
        "medicinal-chemistry",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 16
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 16
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 48
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    # Strict ID length <= 85 (< 100 PostgreSQL VARCHAR(100)) across every identifier
    all_ids = (
        [MANIFEST["id"]]
        + [m["id"] for m in MANIFEST["modules"]]
        + [lesson["id"] for m in MANIFEST["modules"] for lesson in m["lessons"]]
        + [o["id"] for o in MANIFEST["outcomes"]]
        + [o["id"] for o in MANIFEST["lesson_objectives"]]
        + [a["id"] for a in MANIFEST["assessments"]]
        + list(BANK.keys())
        + [c["id"] for c in CARDS]
        + [c["id"] for c in CASES]
    )
    assert all(len(ident) <= 85 for ident in all_ids), [x for x in all_ids if len(x) > 85]

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "pharmacology",
        "biochemistry",
        "differential-equations",
        "medicinal-chemistry",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id
    for w in range(1, 15):
        assert f"| {w} |" in syllabus_text, w

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS
        for sid in module["source_ids"]:
            assert module["id"] in REGISTRY[sid]["mapped_modules"], (module["id"], sid)
        for lesson in module["lessons"]:
            lesson_ids.add(lesson["id"])
            assert len(lesson["objectives"]) == 3
            assert set(lesson["objectives"]) <= all_lo_ids
            reading = COURSE / lesson["reading"]
            assert reading.is_file(), lesson["reading"]
            text = reading.read_text(encoding="utf-8")
            assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
            assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
            assert re.search(r"^## Regimes and model breakdown", text, re.MULTILINE), lesson["reading"]
            assert text.count("$$") >= 8 and text.count("$$") % 2 == 0, lesson["reading"]
            assert "](" not in text, lesson["reading"]

    assert len(lesson_ids) == 16
    assert set(MANIFEST["learner_resources"]) == {
        "labs/nca-plasma-replicates-synthetic.csv",
        "labs/cyp-inhibition-replicates-synthetic.csv",
        "labs/adme-tox-dossier-synthetic.csv",
    }

    # ContentRepository runtime load check across all 16 lessons, 3 resources, and 6 cases
    repo = ContentRepository(ROOT / "content")
    course_summary = repo.course(CID)
    assert course_summary.lesson_count == 16
    for lid in sorted(lesson_ids):
        loaded_lesson = repo.lesson(CID, lid)
        assert loaded_lesson.markdown
    for res_path in MANIFEST["learner_resources"]:
        assert repo.learner_resource(CID, res_path)
    assert len(repo.case_studies(CID)) == 6

    # Question bank inventory & type counts
    assert len(BANK) == 121
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "file_upload": sum(q["type"] == "file_upload" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 62,
        "symbolic": 2,
        "graph": 2,
        "file_upload": 2,
        "single_choice": 16,
        "multiple_select": 16,
        "data_interpretation": 16,
        "structured": 5,
    }
    assert len(NUM_CASES) == 62
    assert len(VARIANT_CASES) == 18
    assert len(DI_CASES) == 16

    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 18
    assert len({qid for qid, _ in variants}) == 18

    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert var in q["prompt"], (q["id"], var)
        elif q["type"] == "structured":
            assert len(q["response_fields"]) == 4, q["id"]
        elif q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
        elif q["type"] == "file_upload":
            for chk in q["solution_spec"]["validation_spec"]["checks"]:
                parse_unit(chk["unit"])

    # 80 retrieval cards (5 per lesson, plain-text fronts with zero $ or \)
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert card["objective_ids"] and set(card["objective_ids"]) <= all_lo_ids, card["id"]
        assert "$" not in card["front"] and "\\" not in card["front"], card["id"]
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    assert len(CASES) == 6
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(crit["points"] == 0 for c in CASES for crit in c["rubric"])

    # Source provenance: ONLY the 3 pre-registered link-only sppk-* IDs and all 3 used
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
    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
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

    # Strict non-clinical, non-regulatory, synthetic-original, hobby/AI-assisted framing
    crosswalk_path = COURSE / "scope-crosswalk.md"
    assert crosswalk_path.is_file()
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + crosswalk_path.read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/systems-pharmacology-design-audit-project-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "non-regulatory",
        "synthetic-original",
        "computational",
        "compound x-14",
        "zero human clinical dosing",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero 9+ decimal digits, zero CRLF, zero ](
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

    for path in sorted(p for p in COURSE.rglob("*") if p.is_file()):
        assert b"\r" not in path.read_bytes(), path
        text = path.read_text(encoding="utf-8")
        assert not long_dec.search(text), path
        if path.suffix in {".md", ".csv"}:
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(text), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-4)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))
    ).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-4)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-4)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong_hi = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_lo = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_hi, spec["unit"])})
    ).correct, (qid, fid, "hi")
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_lo, spec["unit"])})
    ).correct, (qid, fid, "lo")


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

    assert_structured_rubric_items(BANK, STRUCTURED_QIDS)


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        symbolic_cases=[
            (
                "sppk-7:symbolic-well-stirred-clh",
                "1 / (1 / Q_H + 1 / (f_u * CL_int))",
                "Q_H * f_u * CL_int / (Q_H - f_u * CL_int)",
            ),
            (
                "sppk-12:symbolic-competitive-emax",
                "E_max / (1 + (EC_50 / C) * (1 + B / K_B))",
                "E_max * C / (C + EC_50 * (1 - B / K_B))",
            ),
        ],
        graph_qids=[
            "sppk-1:graph-bolus-washout",
            "sppk-12:graph-hill-response-curve",
        ],
    )


def _encode_csv(lines: list[str]) -> dict[str, str]:
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    return {"content_base64": base64.b64encode(payload).decode("ascii")}


def test_file_upload_items_recompute_from_lab_csvs_and_grade():
    # 1. NCA plasma replicates CSV -> sppk-5:csv-nca-replicates-upload
    nca_raw = load_csv("labs/nca-plasma-replicates-synthetic.csv")
    assert len(nca_raw) == 12
    assert all(r["data_status"] == "synthetic-original" for r in nca_raw)
    nca_grouped: dict[tuple[str, str], list[float]] = {}
    for row in nca_raw:
        nca_grouped.setdefault((row["compound"], row["time_h"]), []).append(float(row["conc_mg_L"]))
    assert nca_grouped[("compound_x14", "1.0")] == [17.7, 18.0, 18.3]
    assert nca_grouped[("compound_x14", "8.0")] == [5.8, 6.0, 6.2]
    assert nca_grouped[("probe_l08", "1.0")] == [11.6, 12.0, 12.4]
    assert nca_grouped[("probe_l08", "8.0")] == [2.9, 3.0, 3.1]

    q_nca = BANK["sppk-5:csv-nca-replicates-upload"]
    full_nca = _encode_csv(
        [
            "compound,replicates,mean_c_1h,mean_c_8h",
            f"compound_x14,{len(nca_grouped[('compound_x14', '1.0')])},"
            f"{math.fsum(nca_grouped[('compound_x14', '1.0')]) / 3.0:.2f},"
            f"{math.fsum(nca_grouped[('compound_x14', '8.0')]) / 3.0:.2f}",
            f"probe_l08,{len(nca_grouped[('probe_l08', '1.0')])},"
            f"{math.fsum(nca_grouped[('probe_l08', '1.0')]) / 3.0:.2f},"
            f"{math.fsum(nca_grouped[('probe_l08', '8.0')]) / 3.0:.2f}",
        ]
    )
    res_full = grade(q_nca, AttemptRequest(response=full_nca))
    assert res_full.correct is True
    assert res_full.score == pytest.approx(6.0)
    assert res_full.feedback.diagnosis == "csv_results_complete"

    partial_nca = _encode_csv(
        [
            "compound,replicates,mean_c_1h,mean_c_8h",
            "compound_x14,3,18.00,6.00",
            "probe_l08,3,99.00,99.00",
        ]
    )
    res_partial = grade(q_nca, AttemptRequest(response=partial_nca))
    assert res_partial.correct is False
    assert res_partial.score == pytest.approx(4.0)
    assert res_partial.feedback.diagnosis == "csv_results_partial"

    wrong_nca = _encode_csv(
        [
            "compound,replicates,mean_c_1h,mean_c_8h",
            "compound_x14,99,99.00,99.00",
            "probe_l08,99,99.00,99.00",
        ]
    )
    res_wrong = grade(q_nca, AttemptRequest(response=wrong_nca))
    assert res_wrong.correct is False and res_wrong.score == 0

    # 2. CYP inhibition replicates CSV -> sppk-11:csv-cyp-inhibition-upload
    cyp_raw = load_csv("labs/cyp-inhibition-replicates-synthetic.csv")
    assert len(cyp_raw) == 16
    assert all(r["data_status"] == "synthetic-original" for r in cyp_raw)
    cyp_grouped: dict[tuple[str, str], list[float]] = {}
    for row in cyp_raw:
        cyp_grouped.setdefault((row["condition"], row["substrate_uM"]), []).append(
            float(row["velocity_uM_min"])
        )

    q_cyp = BANK["sppk-11:csv-cyp-inhibition-upload"]
    full_cyp = _encode_csv(
        [
            "condition,replicates,mean_v_5um,mean_v_25um",
            f"vehicle,{len(cyp_grouped[('vehicle', '5.0')])},"
            f"{math.fsum(cyp_grouped[('vehicle', '5.0')]) / 4.0:.4f},"
            f"{math.fsum(cyp_grouped[('vehicle', '25.0')]) / 4.0:.4f}",
            f"inhibitor_m19,{len(cyp_grouped[('inhibitor_m19', '5.0')])},"
            f"{math.fsum(cyp_grouped[('inhibitor_m19', '5.0')]) / 4.0:.4f},"
            f"{math.fsum(cyp_grouped[('inhibitor_m19', '25.0')]) / 4.0:.4f}",
        ]
    )
    res_cyp_full = grade(q_cyp, AttemptRequest(response=full_cyp))
    assert res_cyp_full.correct is True
    assert res_cyp_full.score == pytest.approx(6.0)
    assert res_cyp_full.feedback.diagnosis == "csv_results_complete"

    res_cyp_bad = grade(q_cyp, AttemptRequest(response={"content_base64": "not-valid-base64!!!"}))
    assert res_cyp_bad.correct is False and res_cyp_bad.score == 0
    assert res_cyp_bad.feedback.diagnosis == "malformed_upload"


def test_dossier_csv_multi_gate_screening_and_unique_all_pass():
    assert len(DOSSIER_ROWS) == 4
    assert all(r["data_status"] == "synthetic-original" for r in DOSSIER_ROWS.values())

    m_x14, fail_x14 = eval_dossier_row(DOSSIER_ROWS["Compound_X14"])
    m_l08, fail_l08 = eval_dossier_row(DOSSIER_ROWS["Probe_L08"])
    m_k22, fail_k22 = eval_dossier_row(DOSSIER_ROWS["Analogue_K22"])
    m_d40, fail_d40 = eval_dossier_row(DOSSIER_ROWS["Candidate_D40"])

    assert fail_x14 == set()
    assert m_x14["clh"] == pytest.approx(22.5, abs=1e-6)
    assert m_x14["fh_pct"] == pytest.approx(75.0, abs=1e-6)
    assert m_x14["aucr"] == pytest.approx(1.0 / 0.76, abs=1e-6)
    assert m_x14["occ_pct"] == pytest.approx(80.0, abs=1e-6)
    assert m_x14["margin"] == pytest.approx(40.0, abs=1e-6)

    assert fail_l08 == {"hepatic_fh", "ddi_aucr"}
    assert fail_k22 == {"ddi_aucr"}
    assert fail_d40 == {"offtarget_margin"}
