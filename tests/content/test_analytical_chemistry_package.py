"""Analytical Chemistry 0.2.0 package validation, link-only provenance, CSV & independent recalculations."""

from __future__ import annotations

import csv
import json
import math
import os
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/analytical-chemistry"
CID = "analytical-chemistry"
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

EXPECTED_SOURCES = {
    "anachem-mit-ocw-5-310-fall-2019-syllabus",
    "anachem-mit-ocw-5-310-fall-2019-calendar",
    "anachem-mit-ocw-5-35-fall-2012-syllabus",
    "anachem-openstax-chem2e-ch14-equilibria",
    "anachem-openstax-chem2e-ch17-electrochem",
    "anachem-nist-tn1297-uncertainty",
    "anachem-nist-handbook-mpc",
    "anachem-libretexts-harvey-2-1",
}


def load_registry() -> dict[str, dict]:
    override = os.environ.get("ANALYTICAL_CHEMISTRY_SOURCE_REGISTRY")
    path = Path(override) if override else ROOT / "content/sources/registry.json"
    return {s["id"]: s for s in json.loads(path.read_text(encoding="utf-8"))["sources"]}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_candidate_metrics(row: dict[str, str]) -> tuple[float, float, float, float, float]:
    lod = 3.0 * float(row["blank_sd_signal"]) / float(row["calib_slope_sig_per_um"])
    mr = float(row["sa_slope_sig_per_um"]) / float(row["calib_slope_sig_per_um"])
    h = (
        float(row["van_a_um"])
        + float(row["van_b_um2_per_s"]) / (float(row["velocity_mm_per_s"]) * 1000.0)
        + float(row["van_c_ms"]) * float(row["velocity_mm_per_s"])
    )
    n_plates = (float(row["column_length_mm"]) * 1000.0) / h
    rs = (
        (math.sqrt(n_plates) / 4.0)
        * ((float(row["alpha"]) - 1.0) / float(row["alpha"]))
        * (float(row["k2"]) / (1.0 + float(row["k2"])))
    )
    u_rel = math.sqrt(
        float(row["u_cal_pct"]) ** 2
        + float(row["u_vol_pct"]) ** 2
        + float(row["u_rep_pct"]) ** 2
    )
    return lod, mr, n_plates, rs, u_rel


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    qc = {r["record_id"]: r for r in load_csv("labs/calibration-chromatography-qc.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/method-validation-rehearsal.csv")}

    ac02 = qc["AC02"]
    ac06 = qc["AC06"]
    ac02_lod = 3.0 * float(ac02["blank_sd_signal"]) / float(ac02["calib_slope_sig_per_um"])
    ac06_csa = (
        float(ac06["unspiked_signal"])
        / (float(ac06["spiked_signal"]) - float(ac06["unspiked_signal"]))
    ) * float(ac06["spike_conc_um"])

    ra_lod, _, _, _, ra_u = eval_candidate_metrics(reh["R_ALPHA"])

    det_uv = 10000.0 * 8000.0 - 2000.0 * 1000.0
    _ = det_uv

    kb_ev = 8.61733e-5
    dp_6 = 5.0 / (2.0 * math.pi * 2.40 * math.sqrt(0.5 - (1.44 / 2.40) ** 2))
    pe_10 = (3.00e-3 * 4.00e-5) / 6.00e-10
    d_eff_10 = 6.00e-10 * (1.0 + (pe_10 ** 2) / 48.0)

    ip_11 = 2.686e5 * (1.0 ** 1.5) * 0.0400 * math.sqrt(9.00e-6) * 1.50e-6 * math.sqrt(0.160)

    ws_u2_1 = 0.040**2 + 0.030**2 + 0.020**2
    ws_nu_1 = (ws_u2_1**2) / ((0.040**4) / 4.0 + (0.030**4) / 9.0)
    ols_sx0_2 = (0.400 / 4.00) * math.sqrt(
        1.0 / 4.0 + 1.0 / 5.0 + ((36.0 - 24.0) ** 2) / ((4.00**2) * 40.0)
    )
    edta_pm_3 = -math.log10(math.sqrt(4.00e-3 / (0.0520 * 0.200 * (10.0**14.80))))
    t_ringbom_4 = 10.0 ** (-1.500)
    ringbom_rsd_4 = 100.0 * 0.0030 / (-t_ringbom_4 * math.log(t_ringbom_4))
    boltz_sens_5 = ((1239.84 / 280.0) / (kb_ev * 6500.0)) * 1.50
    ernst_deg_6 = math.degrees(math.acos(math.exp(-2.50 / 3.60)))
    orbitrap_r200_7 = (450.00 / 0.0150) * math.sqrt(450.00 / 200.0)
    purnell_lreq_8 = (
        16.0 * (1.50**2) * ((1.08 / 0.08) ** 2) * ((4.00 / 3.00) ** 2) * 6.00 / 1000.0
    )
    giddings_s_9 = 20.0 * math.exp(-2.0 * 20.0 / 80.0)
    joule_dt_10 = (0.800 * (40000.0**2) * (5.00e-5**2)) / (4.0 * 0.600)
    ise_drift_11 = 100.0 * (10.0 ** (2.0 * 2.00 / 59.16) - 1.0)
    horwitz_12 = 2.0 ** (1.0 - 0.5 * math.log10(1.00e-5))

    return {
        "analytical-chemistry-1:lod-calc": (3.0 * 0.0060 / 3.00, "μM"),
        "analytical-chemistry-1:combined-rel-unc": (math.sqrt(1.50**2 + 2.00**2 + 1.00**2), ""),
        "analytical-chemistry-1:welch-satterthwaite-dof": (ws_nu_1, ""),
        "analytical-chemistry-2:std-add-conc": ((30.0 / (50.0 - 30.0)) * 5.00, "μM"),
        "analytical-chemistry-2:internal-std-conc": (
            (4500.0 / 3000.0) * 20.0 / ((3000.0 / 4000.0) / (10.0 / 20.0)),
            "μM",
        ),
        "analytical-chemistry-2:ols-inverse-sx0": (ols_sx0_2, "μM"),
        "analytical-chemistry-3:edta-log-kf-prime": (
            math.log10(0.0120 * 0.400 * (10.0**16.50)),
            "",
        ),
        "analytical-chemistry-3:redox-eq-potential": (
            (2.0 * 0.200 + 1.0 * 0.800) / 3.0,
            "V",
        ),
        "analytical-chemistry-3:edta-eq-pm": (edta_pm_3, ""),
        "analytical-chemistry-4:stray-light-app": (
            -math.log10((10.0 ** (-2.00) + 0.015) / 1.015),
            "",
        ),
        "analytical-chemistry-4:stern-volmer-kq": (((2.50 - 1.0) / 0.0200) / 5.00, ""),
        "analytical-chemistry-4:ringbom-rel-conc-error": (ringbom_rsd_4, ""),
        "analytical-chemistry-5:boltzmann-ratio": (
            2.0 * math.exp(-(1239.84 / 300.0) / (kb_ev * 6200.0)) * 1e4,
            "",
        ),
        "analytical-chemistry-5:ms-resolving-power": (74.9264 / (74.9312 - 74.9216), ""),
        "analytical-chemistry-5:boltzmann-temp-sensitivity": (boltz_sens_5, ""),
        "analytical-chemistry-6:atr-penetration": (dp_6, "μm"),
        "analytical-chemistry-6:qnmr-conc": (8.00 * (450.0 / 200.0) * (2.0 / 3.0), "mM"),
        "analytical-chemistry-6:ernst-angle-qnmr": (ernst_deg_6, ""),
        "analytical-chemistry-7:ppm-mass-error": (
            ((400.18440 - 400.18240) / 400.18240) * 1e6,
            "",
        ),
        "analytical-chemistry-7:esi-matrix-factor": (7.80e5 / 1.20e6, ""),
        "analytical-chemistry-7:orbitrap-resolving-power-scaling": (orbitrap_r200_7, ""),
        "analytical-chemistry-8:u-opt-calc": (math.sqrt(3200.0 / 2.00e-3) / 1000.0, ""),
        "analytical-chemistry-8:plates-from-peak": (5.545 * (12.00 / 0.240) ** 2, ""),
        "analytical-chemistry-8:purnell-required-length": (purnell_lreq_8, ""),
        "analytical-chemistry-9:gradient-k-star": (18.0 / (1.50 * 0.60 * 4.00), ""),
        "analytical-chemistry-9:peak-apex-cmax": (
            (0.300 * math.sqrt(14400.0)) / (math.sqrt(2.0 * math.pi) * 0.750 * 4.00),
            "μM",
        ),
        "analytical-chemistry-9:giddings-singlet-peaks": (giddings_s_9, ""),
        "analytical-chemistry-10:ce-migration-time": (
            (0.450 * 0.550) / (8.00e-8 * 15000.0),
            "s",
        ),
        "analytical-chemistry-10:taylor-deff": (d_eff_10 * 1e7, ""),
        "analytical-chemistry-10:joule-heating-delta-t": (joule_dt_10, ""),
        "analytical-chemistry-11:randles-sevcik-ip": (ip_11 * 1e6, "μA"),
        "analytical-chemistry-11:nicolsky-bias": (100.0 * (5.00e-3 * 1.00e-2 / 2.00e-4), ""),
        "analytical-chemistry-11:ise-voltage-drift-error": (ise_drift_11, ""),
        "analytical-chemistry-12:gy-mass-scaling": (540.0 / (3.00**3), "g"),
        "analytical-chemistry-12:spike-recovery": (100.0 * (17.50 - 8.40) / 10.00, ""),
        "analytical-chemistry-12:horwitz-rsd-trace": (horwitz_12, ""),
        "analytical-chemistry-13:ac02-lod": (ac02_lod, "μM"),
        "analytical-chemistry-13:ac06-csa": (ac06_csa, "μM"),
        "analytical-chemistry-project-guide:rehearsal-lod": (ra_lod, "μM"),
        "analytical-chemistry-project-guide:rehearsal-urel": (ra_u, ""),
        "analytical-chemistry-14:stage-budget-conc": ((36.0 / (4.50 * 0.800)) * 4.00, "μM"),
        "analytical-chemistry-14:dominant-variance-share": (
            100.0 * (5.00**2) / (5.00**2 + 3.00**2 + 2.00**2 + 1.00**2),
            "",
        ),
        "analytical-chemistry-15:case-suppression-conc": (25.0 / ((40.0 - 25.0) / 5.00), "μM"),
        "analytical-chemistry-15:case-additive-bias": ((24.0 - 6.00) / 4.00, "μM"),
    }


def expected_variant_map() -> dict[str, tuple[float, str]]:
    qc = {r["record_id"]: r for r in load_csv("labs/calibration-chromatography-qc.csv")}
    ac06 = qc["AC06"]
    kb_ev = 8.61733e-5
    dp_6 = 5.0 / (2.0 * math.pi * 2.40 * math.sqrt(0.5 - (1.44 / 2.40) ** 2))
    ip_11 = 2.686e5 * 0.0400 * math.sqrt(9.00e-6) * 1.50e-6 * math.sqrt(0.160)
    return {
        "analytical-chemistry-1:lod-calc": (3.0 * 0.0120 / 4.00, "μM"),
        "analytical-chemistry-1:combined-rel-unc": (math.sqrt(2.40**2 + 1.80**2 + 0.80**2), ""),
        "analytical-chemistry-2:std-add-conc": ((27.0 / (45.0 - 27.0)) * 6.00, "μM"),
        "analytical-chemistry-3:edta-log-kf-prime": (
            math.log10(0.00500 * 0.500 * (10.0**15.20)),
            "",
        ),
        "analytical-chemistry-4:stray-light-app": (
            -math.log10((10.0 ** (-1.800) + 0.0200) / 1.0200),
            "",
        ),
        "analytical-chemistry-5:boltzmann-ratio": (
            3.0 * math.exp(-(1239.84 / 310.0) / (kb_ev * 7000.0)) * 1e3,
            "",
        ),
        "analytical-chemistry-6:atr-penetration": (2.0 * dp_6, "μm"),
        "analytical-chemistry-7:ppm-mass-error": (
            ((500.21750 - 500.22000) / 500.22000) * 1e6,
            "",
        ),
        "analytical-chemistry-8:u-opt-calc": (math.sqrt(2500.0 / 2.50e-3) / 1000.0, ""),
        "analytical-chemistry-9:gradient-k-star": (12.0 / (1.20 * 0.50 * 5.00), ""),
        "analytical-chemistry-10:ce-migration-time": (
            (0.500 * 0.600) / (1.25e-7 * 20000.0),
            "s",
        ),
        "analytical-chemistry-11:randles-sevcik-ip": (ip_11 * 2.0 * 1e6, "μA"),
        "analytical-chemistry-12:gy-mass-scaling": (320.0 * (0.500 / 2.00) ** 3, "g"),
        "analytical-chemistry-13:ac02-lod": (
            3.0 * float(ac06["blank_sd_signal"]) / float(ac06["calib_slope_sig_per_um"]),
            "μM",
        ),
        "analytical-chemistry-14:stage-budget-conc": ((28.8 / (4.00 * 0.900)) * 5.00, "μM"),
        "analytical-chemistry-15:case-suppression-conc": (30.0 / ((42.0 - 30.0) / 4.00), "μM"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    qc = {r["record_id"]: r for r in load_csv("labs/calibration-chromatography-qc.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/method-validation-rehearsal.csv")}

    ac04 = qc["AC04"]
    ac04_msa = (float(ac04["spiked_signal"]) - float(ac04["unspiked_signal"])) / float(
        ac04["spike_conc_um"]
    )
    ac04_csa = float(ac04["unspiked_signal"]) / ac04_msa
    ac04_mr = ac04_msa / float(ac04["calib_slope_sig_per_um"])

    ac05 = qc["AC05"]
    ac05_h = (
        float(ac05["van_a_um"])
        + float(ac05["van_b_um2_per_s"]) / (float(ac05["velocity_mm_per_s"]) * 1000.0)
        + float(ac05["van_c_ms"]) * float(ac05["velocity_mm_per_s"])
    )
    ac05_n = (float(ac05["column_length_mm"]) * 1000.0) / ac05_h
    ac05_rs = (
        (math.sqrt(ac05_n) / 4.0)
        * ((float(ac05["alpha"]) - 1.0) / float(ac05["alpha"]))
        * (float(ac05["k2"]) / (1.0 + float(ac05["k2"])))
    )

    _, _, _, ra_rs, _ = eval_candidate_metrics(reh["R_ALPHA"])
    rb_lod, rb_mr, _, rb_rs, _ = eval_candidate_metrics(reh["R_BETA"])

    det_uv = 10000.0 * 8000.0 - 2000.0 * 1000.0
    cx_uv = ((8000.0 * 0.500 - 2000.0 * 0.420) / det_uv) * 1e6
    cy_uv = ((10000.0 * 0.420 - 1000.0 * 0.500) / det_uv) * 1e6

    mu_eo_10 = (0.450 * 0.550) / (165.0 * 15000.0)
    mu_app_10 = mu_eo_10 - 2.00e-8
    tm_10 = (0.450 * 0.550) / (mu_app_10 * 15000.0)
    n_ce_10 = (mu_app_10 * 15000.0 / (2.0 * 5.00e-10)) * (0.450 / 0.550)

    i_cott_11 = (1.0 * 96485.3 * 0.0400 * math.sqrt(9.00e-6) * 1.50e-6) / math.sqrt(math.pi * 1.00)

    return {
        "analytical-chemistry-1:blank-subtraction-table": {
            "s_net": 0.850 - 0.050,
            "u_net": math.sqrt(0.0040**2 + 0.0030**2),
            "loq": 10.0 * 0.0030 / 2.00,
            "bias_vs_prec": "0",
        },
        "analytical-chemistry-2:matrix-suppression-di": {
            "m_sa": (56.0 - 28.0) / 5.00,
            "c_sa": 28.0 / ((56.0 - 28.0) / 5.00),
            "c_naive": 28.0 / 8.00,
            "limit": "0",
        },
        "analytical-chemistry-3:gran-plot-di": {
            "g1": 4.00 * (10.0**-4.20) * 1e4,
            "ka_scaled": ((4.00 * (10.0**-4.20) - 8.00 * (10.0**-4.65)) / 4.00) * 1e5,
            "ve": 4.00
            + (4.00 * (10.0**-4.20)) / ((4.00 * (10.0**-4.20) - 8.00 * (10.0**-4.65)) / 4.00),
            "gran_advantage": "0",
        },
        "analytical-chemistry-4:two-comp-uvvis": {
            "cx_um": cx_uv,
            "cy_um": cy_uv,
            "ife_factor": 10.0 ** ((0.200 + 0.100) / 2.0),
            "cls_warn": "0",
        },
        "analytical-chemistry-5:saha-isobar-di": {
            "alpha_ion": 9.0 / 10.0,
            "alpha_eie": 9.0 / 12.0,
            "i_corr": 54600.0 - 0.150 * 30000.0,
            "aas_vs_icp": "0",
        },
        "analytical-chemistry-6:ftir-qnmr-di": {
            "ftir_res": 1.0 / 0.250,
            "f_rec_a": 1.0 - math.exp(-8.00 / 3.20),
            "t_r_5t1": 5.0 * 3.20,
            "atr_distortion": "0",
        },
        "analytical-chemistry-7:ms-isotope-di": {
            "p_m2": 2.0 * 0.5069 * 0.4931,
            "m4_to_m": (0.4931 / 0.5069) ** 2,
            "res_req": 250.0 / 0.0250,
            "esi_fix": "0",
        },
        "analytical-chemistry-8:purnell-di": {
            "h_um": 8.00,
            "n_plates": 150000.0 / 8.00,
            "rs": (math.sqrt(150000.0 / 8.00) / 4.0) * (0.10 / 1.10) * (3.00 / 4.00),
            "best_lever": "0",
        },
        "analytical-chemistry-9:lss-ic-di": {
            "k_iso": 10.0 ** (3.80 - 5.00 * 0.56),
            "nc": 1.0 + 20.0 / 0.250,
            "ic_ratio": 4.0,
            "overlap_rule": "0",
        },
        "analytical-chemistry-10:ce-eof-di": {
            "mu_eo_scaled": mu_eo_10 * 1e8,
            "tm_x": tm_10,
            "n_ideal": n_ce_10 / 1000.0,
            "joule_diag": "0",
        },
        "analytical-chemistry-11:cottrell-cv-di": {
            "i_cott": i_cott_11 * 1e6,
            "de_p": 59.16,
            "i_cott_4s": (i_cott_11 / 2.0) * 1e6,
            "ads_diag": "0",
        },
        "analytical-chemistry-12:sampling-variance-di": {
            "se_1x8": math.sqrt(8.0**2 / 1.0 + 2.0**2 / 8.0),
            "se_4x2": math.sqrt(8.0**2 / 4.0 + 2.0**2 / 8.0),
            "ucl_3s": 50.00 + 3.0 * 1.20,
            "tost_logic": "0",
        },
        "analytical-chemistry-13:lab-reconcile-di": {
            "ac04_csa": ac04_csa,
            "ac04_mr": ac04_mr,
            "ac05_h": ac05_h,
            "ac05_rs": ac05_rs,
            "ac04_diag": "0",
        },
        "analytical-chemistry-project-guide:rehearsal-full-reconcile": {
            "alpha_rs": ra_rs,
            "beta_lod": rb_lod,
            "beta_mr": rb_mr,
            "beta_rs": rb_rs,
            "decision": "0",
        },
        "analytical-chemistry-14:coupled-budget-di": {
            "u_base": math.sqrt(5.0**2 + 3.0**2 + 2.0**2 + 1.0**2),
            "u_ns4": math.sqrt(5.0**2 / 4.0 + 3.0**2 + 2.0**2 + 1.0**2),
            "u_zero_sig": math.sqrt(5.0**2 + 3.0**2 + 1.0**2),
            "bottleneck": "0",
        },
        "analytical-chemistry-15:identifiability-di": {
            "c_lab_a": 20.0 / 2.50,
            "c_lab_b": (20.0 - 5.0) / 5.00,
            "ratio_ab": 8.0 / 3.0,
            "degen_rule": "0",
        },
    }


def test_analytical_chemistry_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["general-chemistry-2"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statistics"]
    assert len(MANIFEST["modules"]) == 16 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 48
    assert len(BANK) == 112 and len(CARDS) == 76 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert len({q["type"] for q in BANK.values()}) >= 4
    variant_items = [q for q in BANK.values() if q.get("randomization", {}).get("seeded")]
    assert len(variant_items) == 16
    assert all(q["randomization"]["generator_id"] == "authored-variants-v1" for q in variant_items)
    assert all(c["points"] == 0 for case in CASES for c in case["rubric"])

    # Verify source-map covers every module with expected link-only IDs.
    assert SOURCE_MAP["course_id"] == CID
    assert len(SOURCE_MAP["modules"]) == 16
    used_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert used_sources == EXPECTED_SOURCES
    assert all(m["original_content"] is True for m in SOURCE_MAP["modules"])

    registry = load_registry()
    if EXPECTED_SOURCES <= set(registry):
        for sid in EXPECTED_SOURCES:
            src = registry[sid]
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
    for term in ("clinical", "fda/ema", "dosing", "gmp", "unreviewed", "formative-only"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_analytical_chemistry_numeric_items_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    item = resolve_variant(BANK[qid], "base") if "randomization" in BANK[qid] else BANK[qid]
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0, unit)
    assert not grade(item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected", sorted(expected_variant_map().items()))
def test_analytical_chemistry_numeric_variants_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    resolved = resolve_variant(BANK[qid], "v1")
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.35 + spec["tolerance"] * 4.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_analytical_chemistry_data_interpretation_items_recompute_and_grade(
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


def test_analytical_chemistry_choice_and_structured_items_grade():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            ans = str(item["solution_spec"]["answer"])
            bad = "1" if ans == "0" else "0"
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = [int(i) for i in item["solution_spec"]["answer"]]
            assert 1 <= len(ans) < len(item["options"]), qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            resp = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            first = next(iter(resp))
            bad = "1" if resp[first] == "0" else "0"
            assert grade(item, AttemptRequest(response=resp)).correct, qid
            assert not grade(item, AttemptRequest(response={**resp, first: bad})).correct, qid


def test_analytical_chemistry_csv_lab_rehearsal_and_project_candidates():
    qc = load_csv("labs/calibration-chromatography-qc.csv")
    assert len(qc) == 6
    ac05 = next(r for r in qc if r["record_id"] == "AC05")
    assert ac05["spiked_signal"] == ""
    assert ac05["evidence_status"] == "spike-channel-unrecorded"
    ac04 = next(r for r in qc if r["record_id"] == "AC04")
    assert ac04["evidence_status"] == "matrix-suppression-drift"
    ac04_msa = (float(ac04["spiked_signal"]) - float(ac04["unspiked_signal"])) / float(
        ac04["spike_conc_um"]
    )
    assert ac04_msa / float(ac04["calib_slope_sig_per_um"]) == pytest.approx(0.60, abs=1e-6)

    for r in load_csv("assignments/method-validation-rehearsal.csv"):
        lod, mr, n_plates, rs, u_rel = eval_candidate_metrics(r)
        passes = (
            lod <= 0.50
            and 0.85 <= mr <= 1.15
            and n_plates >= 12000.0
            and rs >= 1.50
            and u_rel <= 3.50
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    pb_failures = []
    for r in load_csv("assessment-specs/method-validation-candidates.csv"):
        lod, mr, n_plates, rs, u_rel = eval_candidate_metrics(r)
        checks = {
            "lod": lod <= 0.50,
            "mr": 0.85 <= mr <= 1.15,
            "n": n_plates >= 12000.0,
            "rs": rs >= 1.50,
            "u_rel": u_rel <= 3.50,
        }
        if all(checks.values()):
            project_passing.append(r["candidate_id"])
        if r["candidate_id"] == "P_B":
            pb_failures = [k for k, ok in checks.items() if not ok]
    assert project_passing == ["P_A", "P_D"]
    assert pb_failures == ["lod"]

    guide = (COURSE / "assignments/method-validation-project-guide.md").read_text(encoding="utf-8")
    assert "P_A" in guide and "P_D" in guide
    assert "P_B" in guide and "0.600" in guide
