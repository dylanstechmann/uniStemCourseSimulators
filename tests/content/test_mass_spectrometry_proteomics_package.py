"""Mass Spectrometry, Proteomics, Metabolomics & Open Bioanalytical Instrumentation
0.2.0 package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
strict KaTeX/worked_example hygiene, and non-clinical/non-forensic/non-regulated scope tests.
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
COURSE = ROOT / "content/courses/mass-spectrometry-proteomics-bioanalytical-instrumentation"
CID = "mass-spectrometry-proteomics-bioanalytical-instrumentation"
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
    "mspb-mit-5-310",
    "mspb-mit-5-310-syl",
    "mspb-mit-5-36",
    "mspb-mit-7-91j",
    "mspb-nist-msdc",
    "mspb-nist-webbook",
    "mspb-ncbi-proteins",
}

AMU = 1.66053906660e-27
E_CHG = 1.602176634e-19
EPS0 = 8.8541878128e-12
M_HPLUS = 1.007276


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "mz_charge":
        m_neutral, z = p
        return (m_neutral + z * M_HPLUS) / z
    if family == "ppm_err":
        m_obs, m_theo = p
        return 1e6 * (m_obs - m_theo) / m_theo
    if family == "abs_ppm_err":
        m_obs, m_theo = p
        return 1e6 * abs(m_obs - m_theo) / m_theo
    if family == "c13_m1_pct":
        n_c, p13 = p
        return 100.0 * n_c * p13 / (1.0 - p13)
    if family == "rayleigh_z":
        gamma, r_nm = p
        r_m = r_nm * 1e-9
        return (8.0 * math.pi * math.sqrt(EPS0 * gamma * (r_m**3))) / E_CHG
    if family == "taylor_von":
        gamma, rc_um, d_mm = p
        rc = rc_um * 1e-6
        d = d_mm * 1e-3
        return math.sqrt(gamma * rc / (2.0 * EPS0)) * math.log(4.0 * d / rc)
    if family == "quad_v":
        q_val, mz, r0_mm, f_mhz = p
        r0 = r0_mm * 1e-3
        omega = 2.0 * math.pi * (f_mhz * 1e6)
        return q_val * (mz * AMU) * (r0**2) * (omega**2) / (4.0 * E_CHG)
    if family == "quad_nrf":
        mz, e_ev, l_m, f_mhz = p
        vz = math.sqrt(2.0 * e_ev * E_CHG / (mz * AMU))
        return (f_mhz * 1e6) * l_m / vz
    if family == "tof_us":
        mz, v_volts, l_m = p
        return l_m * math.sqrt((mz * AMU) / (2.0 * E_CHG * v_volts)) * 1e6
    if family == "orbi_r":
        r_ref, mz_ref, mz_eval = p
        return r_ref * math.sqrt(mz_ref / mz_eval)
    if family == "fticr_fc_khz":
        mz, b_tesla = p
        return (E_CHG * b_tesla) / (2.0 * math.pi * mz * AMU) / 1000.0
    if family == "vandeemter_uopt":
        b_val, c_val = p
        return math.sqrt(b_val / c_val)
    if family == "vandeemter_hmin":
        a_val, b_val, c_val = p
        return a_val + 2.0 * math.sqrt(b_val * c_val)
    if family == "ecm_ev":
        e_lab, m_g, m_p = p
        return e_lab * m_g / (m_p + m_g)
    if family == "cyto_a1":
        y1, y2, s12, s21 = p
        return (y1 - s12 * y2) / (1.0 - s12 * s21)
    if family == "cyto_a2":
        y1, y2, s12, s21 = p
        return (y2 - s21 * y1) / (1.0 - s12 * s21)
    if family == "vif":
        cos_t = p[0]
        return 1.0 / (1.0 - cos_t * cos_t)
    if family == "quadrature_2":
        x, y = p
        return math.sqrt(x * x + y * y)
    if family == "quadrature_3":
        x, y, z = p
        return math.sqrt(x * x + y * y + z * z)
    if family == "em_gain":
        delta, stages = p
        return float(delta**stages)
    if family == "shot_cv_pct":
        return 100.0 / math.sqrt(p[0])
    if family == "deadtime_true_khz":
        r_obs_khz, tau_ns = p
        return r_obs_khz / (1.0 - (r_obs_khz * 1e3) * (tau_ns * 1e-9))
    if family == "deadtime_iso_pct":
        r_m_true, r_m1_true, tau_ns = p
        tau_s = tau_ns * 1e-9
        r_m_obs = r_m_true / (1.0 + (r_m_true * 1e3) * tau_s)
        r_m1_obs = r_m1_true / (1.0 + (r_m1_true * 1e3) * tau_s)
        return 100.0 * r_m1_obs / r_m_obs
    if family == "tof_cal_us":
        t0, k_slope, mz = p
        return t0 + k_slope * math.sqrt(mz)
    if family == "series_speed":
        sp_val, c_val = p
        return (sp_val * c_val) / (sp_val + c_val)
    if family == "synth_cv_tot":
        cv_prep, cv_lc, n_ions = p
        cv_shot = 100.0 / math.sqrt(n_ions)
        return math.sqrt(cv_prep * cv_prep + cv_lc * cv_lc + cv_shot * cv_shot)
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:mz-multiply-charged", "mz_charge", [1600.8000, 2.0]),
    (f"{CID}-1:ppm-mass-accuracy", "ppm_err", [500.2515, 500.2500]),
    (f"{CID}-1:c13-m1-ratio-pct", "c13_m1_pct", [50.0, 0.0107]),
    (f"{CID}-1:isobar-resolving-power", "exact", [28.0005 / 0.0112]),
    (f"{CID}-2:esi-rayleigh-charge-limit", "rayleigh_z", [0.050, 100.0]),
    (f"{CID}-2:esi-taylor-onset-voltage", "taylor_von", [0.050, 50.0, 10.0]),
    (f"{CID}-2:esi-matrix-suppression-pct", "exact", [100.0 * (1.0 - 260000.0 / 400000.0)]),
    (f"{CID}-2:maldi-matrix-analyte-ratio", "exact", [10e-3 / 2e-6]),
    (f"{CID}-3:quad-rf-amplitude-apex", "quad_v", [0.706, 500.0, 5.0, 1.0]),
    (f"{CID}-3:quad-dc-scan-voltage", "exact", [1000.0 * 0.237 / (2.0 * 0.706)]),
    (f"{CID}-3:quad-rf-only-lmco", "exact", [500.0 * 0.706 / 0.908]),
    (f"{CID}-3:quad-rf-transit-cycles", "quad_nrf", [400.0, 5.0, 0.150, 1.0]),
    (f"{CID}-4:tof-flight-time-us", "tof_us", [1000.0, 20000.0, 1.50]),
    (f"{CID}-4:tof-resolving-power", "exact", [32.00 / (2.0 * 0.00080)]),
    (f"{CID}-4:tof-reflectron-depth-m", "exact", [20000.0 / 40000.0]),
    (f"{CID}-4:tof-thermal-drift-ppm", "exact", [2.0 * 16.0 * 1.50]),
    (f"{CID}-5:orbitrap-resolving-power-scaling", "orbi_r", [120000.0, 200.0, 800.0]),
    (f"{CID}-5:fticr-cyclotron-freq-khz", "fticr_fc_khz", [400.0, 7.00]),
    (f"{CID}-5:fticr-resolving-power-scaling", "exact", [250000.0 * 400.0 / 1000.0]),
    (f"{CID}-5:trap-space-charge-ppm-shift", "exact", [1e6 * 1.50 / 250000.0]),
    (f"{CID}-6:lc-vandeemter-uopt", "vandeemter_uopt", [4.50, 0.50]),
    (f"{CID}-6:lc-vandeemter-hmin", "vandeemter_hmin", [2.00, 4.50, 0.50]),
    (f"{CID}-6:lc-gradient-peak-capacity", "exact", [1.0 + 3600.0 / 18.0]),
    (f"{CID}-6:lc-duty-cycle-points", "exact", [16.0 / (0.250 + 15.0 * 0.050)]),
    (f"{CID}-7:frag-ecm-energy-ev", "ecm_ev", [30.0, 28.0, 772.0]),
    (f"{CID}-7:frag-y2-ion-mz", "exact", [99.0684 + 128.0950 + 18.0106 + 1.0073]),
    (f"{CID}-7:frag-cosine-similarity", "exact", [(3 * 4 + 4 * 3) / 25.0]),
    (f"{CID}-7:frag-phospho-neutral-loss-mz", "exact", [97.9769 / 2.0]),
    (f"{CID}-8:prot-tda-psm-fdr-pct", "exact", [100.0 * 36.0 / 4000.0]),
    (f"{CID}-8:prot-fdr-inflation-pct", "exact", [100.0 * 32.0 / 800.0]),
    (f"{CID}-8:prot-dia-window-count", "exact", [(1000.0 - 400.0) / 15.0]),
    (f"{CID}-8:prot-dia-cycle-time-s", "exact", [0.200 + 40.0 * 0.030]),
    (f"{CID}-9:quant-sil-is-conc-nm", "exact", [20.0 * 350000.0 / 250000.0]),
    (f"{CID}-9:quant-loq-nm", "exact", [10.0 * 0.0060 / 0.0500]),
    (f"{CID}-9:quant-srm-dwell-ms", "exact", [600.0 / 20.0 - 5.0]),
    (f"{CID}-9:quant-weighted-ratio", "exact", [(100.0 / 1.0) ** 2]),
    (f"{CID}-10:metab-adduct-neutral-mass", "exact", [203.0526 - 22.9892]),
    (f"{CID}-10:metab-ifs-resolving-power", "exact", [327.0 / 0.0109]),
    (f"{CID}-10:metab-retention-index", "exact", [100.0 * (10.0 + (11.40 - 10.00) / 2.50)]),
    (f"{CID}-10:metab-chlorine-m2-pct", "exact", [100.0 * 24.22 / 75.78]),
    (f"{CID}-11:cyto-2x2-comp-a1", "cyto_a1", [1040.0, 1440.0, 0.20, 0.30]),
    (f"{CID}-11:cyto-spectral-vif", "vif", [0.800]),
    (f"{CID}-11:cyto-unmix-ols-scale", "exact", [0.80 * 420.0 + 0.60 * 290.0]),
    (f"{CID}-11:cyto-spillover-spread-sd", "quadrature_2", [15.0, 0.25 * 80.0]),
    (f"{CID}-12:det-em-gain", "em_gain", [3.0, 12]),
    (f"{CID}-12:det-shot-noise-cv-pct", "shot_cv_pct", [2500.0]),
    (f"{CID}-12:det-deadtime-true-rate-khz", "deadtime_true_khz", [20000.0, 10.0]),
    (f"{CID}-12:det-dynamic-range-decades", "exact", [math.log10(2e7 / 200.0)]),
    (f"{CID}-13:lab-tof05-flight-time-us", "tof_cal_us", [0.5000, 0.8000, 900.0]),
    (f"{CID}-13:lab-idm05-conc-nm", "exact", [20.00 * 400000.0 / 200000.0]),
    (f"{CID}-14:hw-effective-pumping-speed", "series_speed", [60.0, 30.0]),
    (f"{CID}-14:hw-tube-conductance-fold", "exact", [(2.0**3) / 0.5]),
    (f"{CID}-15:capstone-rms1-ppm-error", "abs_ppm_err", [500.2510, 500.2500]),
    (f"{CID}-15:capstone-pms3-res-800", "orbi_r", [45000.0, 200.0, 800.0]),
    (f"{CID}-16:synth-total-assay-cv-pct", "synth_cv_tot", [3.00, 2.00, 625.0]),
    (f"{CID}-16:synth-max-dia-windows", "exact", [(1.600 - 0.320) / 0.064]),
    (f"{CID}-17:case-sil-is-snr", "exact", [200000.0 / 20000.0]),
    (f"{CID}-17:case-isobaric-inflation-fold", "exact", [(10.0 + 15.0) / 10.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:mz-multiply-charged", "q-02", "mz_charge", [1600.8000, 4.0]),
    (f"{CID}-2:esi-rayleigh-charge-limit", "q-02", "rayleigh_z", [0.050, 400.0]),
    (f"{CID}-3:quad-rf-amplitude-apex", "q-02", "quad_v", [0.706, 800.0, 5.0, 1.0]),
    (f"{CID}-4:tof-flight-time-us", "q-02", "tof_us", [4000.0, 20000.0, 1.50]),
    (f"{CID}-5:orbitrap-resolving-power-scaling", "q-02", "orbi_r", [120000.0, 200.0, 1800.0]),
    (f"{CID}-6:lc-vandeemter-uopt", "q-02", "vandeemter_uopt", [8.00, 0.50]),
    (f"{CID}-7:frag-ecm-energy-ev", "q-02", "ecm_ev", [30.0, 40.0, 760.0]),
    (f"{CID}-8:prot-tda-psm-fdr-pct", "q-02", "exact", [100.0 * 40.0 / 5000.0]),
    (f"{CID}-9:quant-sil-is-conc-nm", "q-02", "exact", [20.0 * 450000.0 / 250000.0]),
    (f"{CID}-10:metab-adduct-neutral-mass", "q-02", "exact", [365.1054 - 22.9892]),
    (f"{CID}-11:cyto-2x2-comp-a1", "q-02", "cyto_a1", [800.0, 1180.0, 0.20, 0.30]),
    (f"{CID}-12:det-em-gain", "q-02", "em_gain", [4.0, 10]),
    (f"{CID}-13:lab-tof05-flight-time-us", "q-02", "tof_cal_us", [0.5000, 0.8000, 1600.0]),
    (f"{CID}-14:hw-effective-pumping-speed", "q-02", "series_speed", [60.0, 120.0]),
    (f"{CID}-15:capstone-rms1-ppm-error", "q-02", "abs_ppm_err", [500.2545, 500.2500]),
    (f"{CID}-16:synth-total-assay-cv-pct", "q-02", "synth_cv_tot", [3.00, 2.00, 2500.0]),
    (f"{CID}-17:case-sil-is-snr", "q-02", "exact", [200000.0 / 25000.0]),
]

DI_CASES = [
    (
        f"{CID}-1:mass-defect-kendrick-trace",
        "iupac_mass_defect_da",
        "exact",
        [20 * 12.0 + 34 * 1.007825 + 2 * 15.994915 - 306.0],
    ),
    (f"{CID}-2:esi-droplet-fission-trace", "droplet_volume_reduction_fold", "exact", [(1.50 / 0.15) ** 3]),
    (f"{CID}-3:quad-resolution-transmission-trace", "quad_resolving_power", "exact", [500.0 / 0.25]),
    (f"{CID}-4:tof-reflectron-focusing-trace", "field_free_length_m", "exact", [4.0 * 0.500]),
    (f"{CID}-5:trap-transient-resolution-trace", "max_scan_rate_hz", "exact", [1.0 / 0.512]),
    (f"{CID}-6:lc-pif-isolation-trace", "pif_pct", "exact", [100.0 * 720000.0 / 900000.0]),
    (f"{CID}-7:frag-complementary-sum-trace", "complementary_y2_mz", "exact", [374.2399 + 1.0073 - 129.0659]),
    (f"{CID}-8:prot-qvalue-monotonicity-trace", "qvalue_s2_pct", "exact", [min(1.20, 0.95)]),
    (f"{CID}-9:quant-transition-ratio-trace", "ratio_deviation_pct", "exact", [100.0 * abs(0.540 - 0.400) / 0.400]),
    (f"{CID}-10:metab-feature-collapse-trace", "unique_compound_count", "exact", [4800.0 * (1.0 - 0.750)]),
    (f"{CID}-11:cyto-autofluorescence-residual-trace", "residual_norm", "quadrature_3", [12.0, -16.0, 50.0]),
    (f"{CID}-12:det-deadtime-isotope-bias-trace", "obs_m1_ratio_pct", "deadtime_iso_pct", [25000.0, 5000.0, 10.0]),
    (f"{CID}-13:lab-cyt04-unmixing-reconciliation", "cyt04_comp_a2", "cyto_a2", [1040.0, 1440.0, 0.20, 0.30]),
    (f"{CID}-14:hw-bom-effective-cost-trace", "effective_cost_usd", "exact", [12.00 / 0.80]),
    (f"{CID}-15:capstone-rehearsal-trace", "rms1_loq_nm", "exact", [10.0 * 0.0060 / 0.0500]),
    (f"{CID}-16:synth-variance-share-trace", "shot_var_share_pct", "exact", [100.0 * 16.0 / 29.0]),
    (f"{CID}-17:case-carryover-artifact-trace", "carryover_artifact_nm", "exact", [0.0050 * 1000.0]),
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


def test_package_structure_sources_objectives_katex_and_nonclinical_disclaimers():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Mass Spectrometry, Proteomics, Metabolomics & Open Bioanalytical Instrumentation"
    )
    assert MANIFEST["domain"] == "Analytical Chemistry & Bioengineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "analytical-chemistry",
        "biochemistry",
        "organic-chemistry-2",
        "physics-em",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "statistics",
        "instrumentation-and-sensors",
        "computational-biology-bioinformatics",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert f"{CID}-15" in MANIFEST["duration"]["weeks"][12]["lesson_ids"]

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    for prereq_id in (
        "analytical-chemistry",
        "biochemistry",
        "organic-chemistry-2",
        "physics-em",
        "statistics",
        "instrumentation-and-sensors",
        "computational-biology-bioinformatics",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(set(o["course_outcome_ids"]) <= outcome_ids for o in MANIFEST["lesson_objectives"])

    display_block = re.compile(r"(?m)^\$\$\n[\s\S]+?\n\$\$$")
    inline_math = re.compile(r"(?<!\$)\$(?!\$)[^$\n]+\$(?!\$)")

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
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        blocks = display_block.findall(text)
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert text.count("$$") == 2 * len(blocks), f"Non-multiline $$ in {lesson['reading']}"
        assert inline_math.search(text), lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-mass-spec-audit-guide.md"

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

    # All units valid in courselab.units, symbolic vars literally in prompt,
    # multiple_select has >= 1 false distractor, and % tolerances never accept >= 100%
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert re.search(rf"\b{re.escape(var)}\b", q["prompt"]), (q["id"], var)
        elif q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] < 100.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] < 100.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] < 100.0:
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])

    # 80 cards (plain-text fronts), 6 Case Studio prompts, 5 learner_resources CSVs
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert "$" not in card["front"], card["id"]
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40, card["id"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(cr["points"] == 0 for c in CASES for cr in c["rubric"])
    assert len(MANIFEST["learner_resources"]) == 5
    for rel in MANIFEST["learner_resources"]:
        assert (COURSE / rel).is_file(), rel

    # Exactly 30 files in package
    assert len([p for p in COURSE.rglob("*") if p.is_file()]) == 30

    # Source provenance: ONLY vetted link-only mspb-* IDs and all 7 used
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

    # Explicit non-clinical, non-diagnostic, non-forensic, non-regulated, synthetic-only disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/14-open-hardware-ion-optics-vacuum-bom-economics.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (COURSE / "modules/16-case-analysis-matrix-suppression-isobaric-interference-scope.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-diagnostic",
        "non-forensic",
        "synthetic-original",
        "clia",
        "ich m10",
        "high-voltage",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, and zero CRLF (LF-only!) across package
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

    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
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
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = format_numeric(expected, other["unit"])
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    # Negative out-of-tolerance perturbation checks (both upward and downward!)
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
        elif item["type"] == "structured":
            good = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            bad = {f["id"]: str((f["answer"] + 1) % 4) for f in item["solution_spec"]["field_specs"]}
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_mass_spec_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-4:symbolic-tof-mz",
                "2 * V * (t / L)**2",
                "V * t**2 / (2 * L**2)",
            ),
            (
                f"{CID}-6:symbolic-van-deemter",
                "(A * u + B + C * u**2) / u",
                "A + B * u + C / u",
            ),
        ],
        (
            f"{CID}-4:graph-tof-sqrt-mz-calibration",
            f"{CID}-9:graph-isotope-dilution-calibration",
        ),
    )

    # Extra algebraic equivalence & disallowed-function tests
    tof_item = BANK[f"{CID}-4:symbolic-tof-mz"]
    tspec = tof_item["solution_spec"]
    assert equivalent("V * t**2 * 2 * L**(-2)", tspec["expression"], tspec["variables"], tspec["assumptions"])
    with pytest.raises(SymbolicExpressionError):
        equivalent("sqrt(V * t / L)", tspec["expression"], tspec["variables"], tspec["assumptions"])

    vd_item = BANK[f"{CID}-6:symbolic-van-deemter"]
    vspec = vd_item["solution_spec"]
    assert equivalent("C * u + A + B * u**(-1)", vspec["expression"], vspec["variables"], vspec["assumptions"])
    with pytest.raises(SymbolicExpressionError):
        equivalent("log(u) + A", vspec["expression"], vspec["variables"], vspec["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_edge_cases():
    # 1. TOF mass-axis calibration CSV
    tof = {r["calibrant_id"]: r for r in load_csv("labs/tof-mass-calibration-synthetic.csv")}
    assert len(tof) == 10
    assert all(r["data_status"] == "synthetic-original" for r in tof.values())
    assert tof["TOF_09"]["qc_status"] == "missing-replicates"
    assert tof["TOF_09"]["rep_2_t_us"] == "" and tof["TOF_09"]["rep_3_t_us"] == ""
    assert tof["TOF_10"]["qc_status"] == "detector-saturation-shift"
    assert tof["TOF_10"]["model_t_us"] == "" and tof["TOF_10"]["cal_mz"] == "" and tof["TOF_10"]["mass_error_ppm"] == ""
    t10_mean = (
        float(tof["TOF_10"]["rep_1_t_us"])
        + float(tof["TOF_10"]["rep_2_t_us"])
        + float(tof["TOF_10"]["rep_3_t_us"])
    ) / 3.0
    t10_app_mz = ((t10_mean - 0.5000) / 0.8000) ** 2
    t10_ppm = 1e6 * (t10_app_mz - 900.0) / 900.0
    assert t10_ppm == pytest.approx(400.04, abs=0.2)

    for cid in [f"TOF_0{i}" for i in range(1, 9)]:
        row = tof[cid]
        assert row["qc_status"] == "ok"
        mz = float(row["theo_mz"])
        exp_t = 0.5000 + 0.8000 * math.sqrt(mz)
        mean_t = (float(row["rep_1_t_us"]) + float(row["rep_2_t_us"]) + float(row["rep_3_t_us"])) / 3.0
        assert float(row["model_t_us"]) == pytest.approx(exp_t, abs=1e-4), cid
        assert mean_t == pytest.approx(exp_t, abs=1e-4), cid
        assert float(row["cal_mz"]) == pytest.approx(mz, abs=1e-3), cid
        assert float(row["mass_error_ppm"]) == pytest.approx(0.0, abs=1e-2), cid

    # 2. Isotope-dilution LC-MS/MS CSV
    idm = {r["sample_id"]: r for r in load_csv("labs/isotope-dilution-lcms-synthetic.csv")}
    assert len(idm) == 8
    assert all(r["data_status"] == "synthetic-original" for r in idm.values())
    for sid in [f"IDM_0{i}" for i in range(1, 7)]:
        row = idm[sid]
        assert row["qc_status"] == "ok"
        ratio = float(row["area_light"]) / float(row["area_heavy"])
        calc_c = float(row["is_conc_nm"]) * ratio
        assert float(row["area_ratio"]) == pytest.approx(ratio, abs=1e-4), sid
        assert float(row["calc_conc_nm"]) == pytest.approx(calc_c, abs=1e-2), sid
        assert float(row["calc_conc_nm"]) == pytest.approx(float(row["true_conc_nm"]), abs=1e-2), sid
        assert abs(float(row["qual_quant_ratio"]) - 0.400) / 0.400 <= 0.02, sid
    assert float(idm["IDM_05"]["area_heavy"]) == pytest.approx(200000.0)
    assert float(idm["IDM_05"]["calc_conc_nm"]) == pytest.approx(40.00)
    assert idm["IDM_07"]["qc_status"] == "isobaric-transition-interference"
    assert idm["IDM_07"]["calc_conc_nm"] == "" and float(idm["IDM_07"]["qual_quant_ratio"]) == pytest.approx(0.620)
    assert idm["IDM_08"]["qc_status"] == "missing-is-peak"
    assert idm["IDM_08"]["area_heavy"] == "" and idm["IDM_08"]["area_ratio"] == "" and idm["IDM_08"]["calc_conc_nm"] == ""

    # 3. Spectral-unmixing panel CSV
    cyt = {r["event_id"]: r for r in load_csv("labs/spectral-unmixing-panel-synthetic.csv")}
    assert len(cyt) == 8
    assert all(r["data_status"] == "synthetic-original" for r in cyt.values())
    for eid in [f"CYT_0{i}" for i in range(1, 7)]:
        row = cyt[eid]
        assert row["qc_status"] == "ok"
        y1, y2 = float(row["raw_ch1"]), float(row["raw_ch2"])
        exp_a1 = (y1 - 0.20 * y2) / 0.94
        exp_a2 = (y2 - 0.30 * y1) / 0.94
        assert float(row["comp_a1"]) == pytest.approx(exp_a1, abs=1e-2), eid
        assert float(row["comp_a2"]) == pytest.approx(exp_a2, abs=1e-2), eid
        assert float(row["comp_a1"]) == pytest.approx(float(row["true_a1"]), abs=1e-2), eid
        assert float(row["comp_a2"]) == pytest.approx(float(row["true_a2"]), abs=1e-2), eid
        assert float(row["unmix_residual"]) <= 0.020, eid
    assert cyt["CYT_07"]["qc_status"] == "unmodeled-autofluorescence"
    assert cyt["CYT_07"]["comp_a1"] == "" and cyt["CYT_07"]["comp_a2"] == "" and float(cyt["CYT_07"]["unmix_residual"]) > 0.15
    assert cyt["CYT_08"]["qc_status"] == "detector-pmt-saturated"
    assert cyt["CYT_08"]["raw_ch1"] == "" and cyt["CYT_08"]["comp_a1"] == "" and cyt["CYT_08"]["comp_a2"] == ""


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float | None], set[str]]:
    failed: set[str] = set()

    # Link 1: Mass accuracy & Orbitrap resolving power
    ppm_err: float | None = None
    r_eval: float | None = None
    if row["obs_mz"] == "" or row["res_200"] == "":
        failed.add("missing-mass-qc")
    else:
        obs_mz = float(row["obs_mz"])
        theo_mz = float(row["theo_mz"])
        ppm_err = 1e6 * abs(obs_mz - theo_mz) / theo_mz
        r_eval = float(row["res_200"]) * math.sqrt(200.0 / float(row["eval_mz"]))
        if ppm_err > 5.0:
            failed.add("mass-accuracy-drift")
        if r_eval < 30000.0:
            failed.add("insufficient-resolving-power")

    # Link 2: Chromatographic peak capacity & scan duty cycle
    n_c = 1.0 + (60.0 * float(row["gradient_min"])) / float(row["peak_width_s"])
    n_pts = float(row["peak_width_s"]) / float(row["cycle_time_s"])
    if n_c < 150.0:
        failed.add("low-peak-capacity")
    if n_pts < 10.0:
        failed.add("undersampled-peak")

    # Link 3: Proteomics target-decoy PSM & protein FDR
    fdr_psm: float | None = None
    if row["n_decoy_psm"] == "" or row["protein_fdr_pct"] == "":
        failed.add("missing-fdr-audit")
    else:
        fdr_psm = 100.0 * float(row["n_decoy_psm"]) / float(row["n_target_psm"])
        prot_fdr = float(row["protein_fdr_pct"])
        if fdr_psm > 1.00 or prot_fdr > 1.00:
            failed.add("excessive-fdr")

    # Link 4: Isotope-dilution LOD & LOQ
    lod: float | None = None
    loq: float | None = None
    if row["sigma_blank"] == "":
        failed.add("missing-loq-audit")
    else:
        sig = float(row["sigma_blank"])
        slope = float(row["cal_slope_per_nm"])
        lod = 3.3 * sig / slope
        loq = 10.0 * sig / slope
        if loq > 2.00:
            failed.add("weak-loq-sensitivity")

    # Link 5: Qualifier-to-quantifier transition-ratio specificity
    q_obs = float(row["qual_ratio_obs"])
    q_ref = float(row["qual_ratio_ref"])
    delta_ratio = 100.0 * abs(q_obs - q_ref) / q_ref
    if delta_ratio > 30.0:
        failed.add("severe-isobaric-interference")
    elif delta_ratio > 15.0:
        failed.add("moderate-ratio-drift")

    return {
        "ppm_err": ppm_err,
        "r_eval": r_eval,
        "n_c": n_c,
        "n_pts": n_pts,
        "fdr_psm": fdr_psm,
        "lod": lod,
        "loq": loq,
        "delta_ratio": delta_ratio,
    }, failed


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_MS_1", "R_MS_2"}
    m1, f1 = eval_capstone_row(rehearsal["R_MS_1"])
    assert m1["ppm_err"] == pytest.approx(1.9990, abs=1e-3)
    assert m1["r_eval"] == pytest.approx(60000.0, abs=1e-2)
    assert m1["n_c"] == pytest.approx(201.0, abs=1e-2)
    assert m1["n_pts"] == pytest.approx(15.00, abs=1e-2)
    assert m1["fdr_psm"] == pytest.approx(0.80, abs=1e-3)
    assert m1["lod"] == pytest.approx(0.396, abs=1e-3)
    assert m1["loq"] == pytest.approx(1.200, abs=1e-3)
    assert m1["delta_ratio"] == pytest.approx(5.00, abs=1e-2)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_MS_2"])
    assert m2["ppm_err"] == pytest.approx(8.9955, abs=1e-3)
    assert m2["n_pts"] == pytest.approx(6.00, abs=1e-2)
    assert m2["fdr_psm"] == pytest.approx(2.00, abs=1e-3)
    assert m2["loq"] == pytest.approx(1.400, abs=1e-3)
    assert m2["delta_ratio"] == pytest.approx(4.00, abs=1e-2)
    assert f2 == {"mass-accuracy-drift", "undersampled-peak", "excessive-fdr"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_MS_1", "P_MS_2", "P_MS_3", "P_MS_4"}
    expected_fails = {
        "P_MS_1": set(),
        "P_MS_2": {"undersampled-peak", "excessive-fdr"},
        "P_MS_3": {"insufficient-resolving-power", "weak-loq-sensitivity"},
        "P_MS_4": {
            "low-peak-capacity",
            "missing-fdr-audit",
            "missing-loq-audit",
            "severe-isobaric-interference",
        },
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(candidates[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "1.9990",
        "8.9955",
        "1.200",
        "1.400",
        "22500",
        "3.500",
        "101.0",
        "45.00",
        "severe-isobaric-interference",
        "missing-fdr-audit",
        "missing-loq-audit",
    ):
        assert token in worked
