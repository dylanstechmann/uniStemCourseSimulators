"""Developmental Biology 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/developmental-biology"
CID = "developmental-biology"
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


def eval_patterning_candidate(row: dict[str, str]) -> dict[str, float]:
    lam = math.sqrt(float(row["diffusivity_um2_s"]) / float(row["decay_rate_per_s"]))
    x_th = lam * math.log(float(row["source_conc_nm"]) / float(row["threshold_conc_nm"]))
    sig_x = lam * float(row["conc_cv"])
    som = float(row["wavefront_speed_um_min"]) * float(row["clock_period_min"])
    r_d = float(row["inhibitor_diff_um2_s"]) / float(row["activator_diff_um2_s"])
    k_c = float(row["clones_k"])
    m_div = float(row["barcode_diversity_m"])
    p_coll = 1.0 - math.exp(-(k_c * (k_c - 1.0)) / (2.0 * m_div))
    return {"lam": lam, "x_th": x_th, "sig_x": sig_x, "som": som, "r_d": r_d, "p_coll": p_coll}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/morphogenesis-lineage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/patterning-audit-rehearsal.csv")}

    # L1
    v_wave1 = 2.0 * math.sqrt(36.0 * 0.250)
    nc_star1 = math.log2((0.080 * 6.40e7) / 625.0)
    t_cross1 = math.log(640.0 / 10.0) / (0.0050 + 0.0150)

    # L2
    lam2 = math.sqrt(20.0 / 0.0050)
    x_th2 = lam2 * math.log(160.0 / 20.0)
    sig_x2 = lam2 * 0.090
    lam2_flux = math.sqrt(16.0 / 0.00250)
    c0_2_flux = 24.0 / math.sqrt(16.0 * 0.00250)
    x_flux2 = lam2_flux * math.log(c0_2_flux / 15.0)

    # L3
    q_peak3 = math.sqrt((64.0 * 0.500 + 4.00 * (-0.700)) / (2.0 * 4.00 * 64.0))
    lam_t3 = (2.0 * math.pi) / q_peak3
    disp3 = 64.0 * 0.500 + 4.00 * (-0.700)
    det3_dc = 0.400 * (-0.900) - (-1.000) * 1.000
    dc3 = (
        (0.400 * (-0.900) - 2.0 * (-1.000) * 1.000)
        + 2.0 * math.sqrt((-(-1.000) * 1.000) * det3_dc)
    ) / (0.400**2)

    # L4
    x_half4 = 80.0 * math.log(120.0 / 15.0)
    w_tr4 = (4.0 * 80.0) / 5.0
    rho_c4 = 3.0 / (2.0 ** (1.0 + 1.0 / 3.0))

    # L5
    wf5 = 600.0 / (750.0 / 250.0)
    rc5 = (30.0 * (3.00 + 9.00)) / (2.0 * (9.00 - 3.00))
    p0_5 = (-(-31.20) / (2.0 * 0.500)) / math.sqrt(64.0)

    # L6
    s6 = 30.0 + 26.0 + 3.00
    b_free6 = 30.0 - 0.5 * (s6 - math.sqrt(s6**2 - 4.0 * 30.0 * 26.0))
    c_req6 = (30.0 - 5.0) + (3.00 * (30.0 - 5.0)) / 5.0
    lam_shuttle6 = math.sqrt(18.0 / (0.0010 + 0.0040))

    # L7
    gain7 = (3.0 / (4.0 * 0.500)) ** 2
    hex7 = ((2.50 / (4.0 * 0.500)) ** 2) / 2.0
    delta7 = (12.0 - 9.00) / 1.00
    d_cis7 = (
        (2.00 * delta7 - 1.00) + math.sqrt((2.00 * delta7 - 1.00) ** 2 + 4.0 * 2.00 * 12.0)
    ) / (2.0 * 2.00)

    # L8
    s8 = 2.60 * 110.0
    t_clk8 = 2.0 * (38.0 + 17.0)
    s_dopp8 = (3.00 * 90.0) / (1.0 + 3.00 / 12.0)

    # L9
    x_iv9 = 150.0 * math.log((100.0 * 10.0) / 250.0)
    ndig9 = 960.0 / 160.0
    i_adv9 = 100.0 * (120.0 / 20.0) * (1.0 - math.exp(-(20.0 * 6.00) / 120.0))

    # L10
    r1_10 = 120.0 * (2.0 ** (-1.0 / 3.0))
    r2_10 = (120.0**3 - 100.0**3) ** (1.0 / 3.0)
    lam_ms10 = 2.0 * math.pi * math.sqrt((3.0 * 10.0 * 2.50) / 0.0300)

    # L11
    r_eff11 = 0.300 * (0.750 - 0.250) / (1.000 - 0.250)
    t_90_11 = (1.0 / 0.300) * math.log((0.90 * (50.0 - 2.50)) / (0.10 * 2.50))
    r_eff11_inf = 0.360 * (0.750 - 0.250) / (1.000 - 0.250)
    t_inf11 = math.log((64.0 - 4.00) / 4.00) / r_eff11_inf

    # L12
    p_corr12 = 0.200 * 0.150 + 0.300 * math.sqrt(0.200 * 0.800 * 0.150 * 0.850)
    b_allo12 = math.log(27.0 / 3.0) / math.log(45.0 / 15.0)
    z_off12 = 1.0 + 1.0 + 1.0 + 4.00 * 1.0 * 1.0
    z_on12 = 0.040 * (1.0 + 10.0 * 1.0 + 10.0 * 1.0 + 10.0 * 10.0 * 4.00 * 1.0 * 1.0)
    p_and12 = z_on12 / (z_off12 + z_on12)

    # L13
    db02, db04 = traces["DB02"], traces["DB04"]
    x_db02 = math.sqrt(float(db02["diffusivity_um2_s"]) / float(db02["decay_rate_per_s"])) * math.log(
        float(db02["source_conc_nm"]) / float(db02["threshold_conc_nm"])
    )
    s_db04 = float(db04["wavefront_speed_um_min"]) * float(db04["clock_period_min"])

    # L14
    p_coll14 = 1.0 - math.exp(-(80.0 * 79.0) / (2.0 * 100000.0))
    poly_frac14 = 1.0 - (0.250 * math.exp(-0.250)) / (1.0 - math.exp(-0.250))

    # L15 (project guide)
    r1m = eval_patterning_candidate(reh["R_DEV_1"])

    # L16 (lesson 15)
    xth16 = math.sqrt(18.0 / 0.0050) * math.log(120.0 / 15.0)
    t_mzt16 = 12.0 * 24.0

    # L17 (lesson 16)
    x_17 = math.sqrt(36.0 / 0.0090) * math.log(80.0 / 10.0)
    tau_frap_b = (24.0**2) / (4.0 * 9.0)

    return {
        f"{CID}-1:ca-wave-speed": (v_wave1, ""),
        f"{CID}-1:mzt-cycle-number": (nc_star1, ""),
        f"{CID}-1:mzt-transcript-crossover": (t_cross1, "min"),
        f"{CID}-2:sdd-boundary-um": (x_th2, "μm"),
        f"{CID}-2:boundary-precision-um": (sig_x2, "μm"),
        f"{CID}-2:flux-driven-sdd-boundary": (x_flux2, "μm"),
        f"{CID}-3:turing-wavelength-um": (lam_t3, "μm"),
        f"{CID}-3:dispersion-lhs": (disp3, ""),
        f"{CID}-3:critical-diffusivity-ratio": (dc3, ""),
        f"{CID}-4:hill-boundary-um": (x_half4, "μm"),
        f"{CID}-4:transition-width-um": (w_tr4, "μm"),
        f"{CID}-4:gap-toggle-bifurcation": (rho_c4, ""),
        f"{CID}-5:convergent-extension-width": (wf5, "μm"),
        f"{CID}-5:apical-wedge-radius": (rc5, "μm"),
        f"{CID}-5:vertex-target-shape-index": (p0_5, ""),
        f"{CID}-6:free-bmp-nm": (b_free6, "nM"),
        f"{CID}-6:chordin-neural-threshold": (c_req6, "nM"),
        f"{CID}-6:chordin-shuttling-length": (lam_shuttle6, "μm"),
        f"{CID}-7:notch-loop-gain": (gain7, ""),
        f"{CID}-7:hex-lattice-threshold": (hex7, ""),
        f"{CID}-7:cis-inhibition-titration-free": (d_cis7, "nM"),
        f"{CID}-8:somite-length-um": (s8, "μm"),
        f"{CID}-8:hes-delay-period": (t_clk8, "min"),
        f"{CID}-8:doppler-somite-length": (s_dopp8, "μm"),
        f"{CID}-9:shh-dosage-reach": (x_iv9, "μm"),
        f"{CID}-9:digit-ray-count": (ndig9, ""),
        f"{CID}-9:advected-shh-exposure-integral": (i_adv9, ""),
        f"{CID}-10:murray-symmetric-radius": (r1_10, "μm"),
        f"{CID}-10:murray-asymmetric-radius": (r2_10, "μm"),
        f"{CID}-10:mullins-sekerka-splitting-wavelength": (lam_ms10, "μm"),
        f"{CID}-11:blastema-effective-rate": (r_eff11, ""),
        f"{CID}-11:blastema-90pct-days": (t_90_11, ""),
        f"{CID}-11:blastema-peak-growth-inflection": (t_inf11, ""),
        f"{CID}-12:shadow-enhancer-corr": (p_corr12, ""),
        f"{CID}-12:allometric-exponent": (b_allo12, ""),
        f"{CID}-12:boltzmann-and-gate-occupancy": (p_and12, ""),
        f"{CID}-13:db02-boundary-um": (x_db02, "μm"),
        f"{CID}-13:db04-somite-pred-um": (s_db04, "μm"),
        f"{CID}-14:barcode-collision-prob": (p_coll14, ""),
        f"{CID}-14:poisson-polyclonal-frac": (poly_frac14, ""),
        f"{CID}-project-guide:rehearsal-r1-xtheta": (r1m["x_th"], "μm"),
        f"{CID}-project-guide:rehearsal-r1-sigmax": (r1m["sig_x"], "μm"),
        f"{CID}-15:synth-xtheta-um": (xth16, "μm"),
        f"{CID}-15:synth-mzt-clock-min": (t_mzt16, "min"),
        f"{CID}-16:discrim-sdd-xtheta": (x_17, "μm"),
        f"{CID}-16:discrim-frap-ratio": (tau_frap_b, "s"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/morphogenesis-lineage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/patterning-audit-rehearsal.csv")}

    q_peak3_v = math.sqrt((75.0 * 0.500 + 3.00 * (-0.700)) / (2.0 * 3.00 * 75.0))
    s6_v = 30.0 + 34.0 + 3.00
    b_free6_v = 30.0 - 0.5 * (s6_v - math.sqrt(s6_v**2 - 4.0 * 30.0 * 34.0))
    db03 = traces["DB03"]
    x_db03 = math.sqrt(float(db03["diffusivity_um2_s"]) / float(db03["decay_rate_per_s"])) * math.log(
        float(db03["source_conc_nm"]) / float(db03["threshold_conc_nm"])
    )
    r2m = eval_patterning_candidate(reh["R_DEV_2"])

    return {
        (f"{CID}-1:ca-wave-speed", "ca-wave-02"): (2.0 * math.sqrt(16.0 * 0.490), ""),
        (f"{CID}-2:sdd-boundary-um", "sdd-02"): (math.sqrt(27.0 / 0.0030) * math.log(8.0), "μm"),
        (f"{CID}-3:turing-wavelength-um", "turing-02"): ((2.0 * math.pi) / q_peak3_v, "μm"),
        (f"{CID}-4:hill-boundary-um", "bcd-02"): (90.0 * math.log(8.0), "μm"),
        (f"{CID}-5:convergent-extension-width", "ce-02"): (540.0 / (900.0 / 300.0), "μm"),
        (f"{CID}-6:free-bmp-nm", "bmp-02"): (b_free6_v, "nM"),
        (f"{CID}-7:notch-loop-gain", "notch-02"): ((4.0 / (4.0 * 0.500)) ** 2, ""),
        (f"{CID}-8:somite-length-um", "som-02"): (2.20 * 110.0, "μm"),
        (f"{CID}-9:shh-dosage-reach", "limb-02"): (120.0 * math.log(4.0), "μm"),
        (f"{CID}-10:murray-symmetric-radius", "murray-02"): (150.0 * (2.0 ** (-1.0 / 3.0)), "μm"),
        (f"{CID}-11:blastema-effective-rate", "regen-02"): (0.300 * (0.625 - 0.250) / 0.750, ""),
        (f"{CID}-12:shadow-enhancer-corr", "crm-02"): (0.250 * 0.160, ""),
        (f"{CID}-13:db02-boundary-um", "db03-x"): (x_db03, "μm"),
        (f"{CID}-14:barcode-collision-prob", "coll-02"): (1.0 - math.exp(-(60.0 * 59.0) / 200000.0), ""),
        (f"{CID}-project-guide:rehearsal-r1-xtheta", "r2-xth"): (r2m["x_th"], "μm"),
        (f"{CID}-15:synth-xtheta-um", "synth-02"): (math.sqrt(20.0 / 0.0050) * math.log(8.0), "μm"),
        (f"{CID}-16:discrim-sdd-xtheta", "id-02"): (math.sqrt(49.0 / 0.01225) * math.log(8.0), "μm"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/morphogenesis-lineage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/patterning-audit-rehearsal.csv")}

    lam2 = math.sqrt(20.0 / 0.0050)
    db04, db05, db06 = traces["DB04"], traces["DB05"], traces["DB06"]
    x_db05 = math.sqrt(float(db05["diffusivity_um2_s"]) / float(db05["decay_rate_per_s"])) * math.log(
        float(db05["source_conc_nm"]) / float(db05["threshold_conc_nm"])
    )
    s_db06 = float(db06["wavefront_speed_um_min"]) * float(db06["clock_period_min"])
    p_db04 = 1.0 - math.exp(-(float(db04["clones_k"]) * (float(db04["clones_k"]) - 1.0)) / (2.0 * float(db04["barcode_diversity_m"])))
    r1m = eval_patterning_candidate(reh["R_DEV_1"])
    r2m = eval_patterning_candidate(reh["R_DEV_2"])

    return {
        f"{CID}-1:fertilization-mzt-table": {
            "e_na_mv": 25.69 * math.log(450.0 / 30.0),
            "transit_s": (math.pi * 600.0) / (2.0 * 6.00),
            "haploid_shift": "0",
        },
        f"{CID}-2:sdd-powerlaw-table": {
            "lambda_um": lam2,
            "shift_2x_um": lam2 * math.log(2.0),
            "x0_um": math.sqrt((6.0 * 24.0) / (0.010 * 90.0)),
            "buffering": "0",
        },
        f"{CID}-3:schnakenberg-table": {
            "u_star": 1.20,
            "v_star": 1.00 / 1.44,
            "f_u": (1.00 - 0.20) / 1.20,
            "self_act": "0",
        },
        f"{CID}-4:gap-enhancer-table": {
            "slope_per_um": 5.0 / (4.0 * 80.0),
            "nuclei_span": ((4.0 * 80.0) / 5.0) / 8.0,
            "rho_toggle": 15.0 / 3.0,
            "bistable_regime": "0",
        },
        f"{CID}-5:gastrulation-emt-table": {
            "strain_ap": math.log(2.0),
            "ecad_epi": 120.0 / (1.0 + (12.0 / 24.0) ** 4),
            "ecad_mes": 120.0 / (1.0 + (48.0 / 24.0) ** 4),
            "dah_sorting": "0",
        },
        f"{CID}-6:organizer-sequestration-table": {
            "bfree_tight": 4.0,
            "bfree_weak": 30.0 / (1.0 + 26.0 / 60.0),
            "shuttling_role": "0",
        },
        f"{CID}-7:notch-lattice-table": {
            "f_prime": 1.50,
            "two_cell_margin": 1.25,
            "hex_eigen_ratio": 1.125,
            "cis_effect": "0",
        },
        f"{CID}-8:somite-hox-table": {
            "somite_count": 1320.0 / 110.0,
            "short_tclk": 2.0 * (28.0 + 17.0),
            "hox_lag_h": 84.0 / 7.0,
            "intron_effect": "0",
        },
        f"{CID}-9:limb-zpa-aer-table": {
            "x_iv_5h": 150.0 * math.log(2.0),
            "shift_um": 150.0 * math.log(2.0),
            "expanded_digits": 1200.0 / 160.0,
            "aer_zpa_loop": "0",
        },
        f"{CID}-10:branching-murray-table": {
            "area_step": 2.0 ** (1.0 / 3.0),
            "r_gen3": 120.0 / 2.0,
            "total_tips": 8.0,
            "shear_invariance": "0",
        },
        f"{CID}-11:regeneration-scaling-table": {
            "t_50_full": (1.0 / 0.300) * math.log((0.50 * (50.0 - 2.50)) / (0.50 * 2.50)),
            "t_90_partial": (1.0 / 0.200) * math.log((0.90 * (50.0 - 2.50)) / (0.10 * 2.50)),
            "planarian_lambda": 350.0 * (400.0 / 2000.0),
            "intercalation_rule": "0",
        },
        f"{CID}-12:crm-evo-devo-table": {
            "w_enhancer": 0.75,
            "w_coding": 0.75**6,
            "p_fail_indep": 0.200 * 0.150,
            "evo_devo_bias": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "db05_xpred": x_db05,
            "db06_spred": s_db06,
            "db04_pcoll_pct": p_db04 * 100.0,
            "db04_diag": "0",
        },
        f"{CID}-14:coupled-clonal-table": {
            "m_min": (100.0 * 99.0) / (2.0 * (-math.log(0.98))),
            "new_sigx_um": 75.0 * 0.080,
            "lever_fix": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_som": r1m["som"],
            "r2_som": r2m["som"],
            "r1_rd": r1m["r_d"],
            "r2_pcoll_pct": r2m["p_coll"] * 100.0,
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "tau_diff_s": (240.0**2) / 18.0,
            "r1_um": 90.0 * (2.0 ** (-1.0 / 3.0)),
            "t_clk_min": 210.0 / 2.10,
            "quasi_steady": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "tau_a_s": (24.0**2) / (4.0 * 36.0),
            "frap_ratio": 36.0 / 9.0,
            "vwf_fast": 216.0 / 72.0,
            "turing_probe": "0",
        },
    }


def test_developmental_biology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["cell-biology", "molecular-biology"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["genetics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    expected_num = expected_numeric_map()
    actual_num = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert set(expected_num) == actual_num

    expected_var = expected_variant_map()
    actual_var = {
        (qid, v["id"])
        for qid, item in BANK.items()
        for v in item.get("randomization", {}).get("variants", [])
    }
    assert set(expected_var) == actual_var

    expected_di = expected_di_map()
    actual_di = {qid for qid, item in BANK.items() if item["type"] == "data_interpretation"}
    assert set(expected_di) == actual_di

    expected_sources = {
        f"{CID}-ref-mit-7-22-landing",
        f"{CID}-ref-mit-7-22-syllabus",
        f"{CID}-ref-mit-7-22-readings",
        f"{CID}-ref-mit-7-22-assignments",
        f"{CID}-ref-mit-7-28x-landing",
        f"{CID}-ref-mit-7-016-syllabus",
        f"{CID}-ref-gilbert-toc",
        f"{CID}-ref-openstax-43-6",
        f"{CID}-ref-openstax-43-7",
        f"{CID}-ref-openstax-16-4",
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
    for term in ("unreviewed", "formative-only", "fda/ema", "dosing", "clinical trials"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"ivf protocol|embryo microinjection recipe|therapeutic human dose)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_developmental_biology_numeric_items_recompute_and_grade(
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
def test_developmental_biology_variant_items_recompute_and_grade(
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
def test_developmental_biology_data_interpretation_items_recompute_and_grade(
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


def test_developmental_biology_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == len(set(item["options"])) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert len(item["options"]) == len(set(item["options"])), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_developmental_biology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/morphogenesis-lineage-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"morphogen-sweep", "somite-sweep"}

    for row in traces:
        lam = math.sqrt(float(row["diffusivity_um2_s"]) / float(row["decay_rate_per_s"]))
        x_pred = lam * math.log(float(row["source_conc_nm"]) / float(row["threshold_conc_nm"]))
        if row["evidence_status"] == "threshold-channel-unrecorded":
            assert row["measured_boundary_um"] == ""
        else:
            assert float(row["measured_boundary_um"]) == pytest.approx(x_pred, abs=0.05)

        s_pred = float(row["wavefront_speed_um_min"]) * float(row["clock_period_min"])
        if row["evidence_status"] == "wavefront-somite-mismatch":
            assert abs(float(row["measured_somite_um"]) - s_pred) > 50.0
        else:
            assert float(row["measured_somite_um"]) == pytest.approx(s_pred, abs=0.5)

    for row in load_csv("assignments/patterning-audit-rehearsal.csv"):
        m = eval_patterning_candidate(row)
        passes = (
            m["x_th"] >= 120.0
            and m["sig_x"] <= 8.0
            and m["som"] <= 240.0
            and m["r_d"] >= 12.0
            and m["p_coll"] <= 0.025
        )
        assert passes is (row["candidate_id"] == "R_DEV_1")

    project_passing = []
    for row in load_csv("assessment-specs/patterning-audit-candidates.csv"):
        m = eval_patterning_candidate(row)
        passes = (
            m["x_th"] >= 120.0
            and m["sig_x"] <= 8.0
            and m["som"] <= 240.0
            and m["r_d"] >= 12.0
            and m["p_coll"] <= 0.025
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_D1", "P_D4"]

    guide = (COURSE / "assignments/patterning-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4"):
        assert cid in guide
    assert "0.04883" in guide


def test_developmental_biology_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-5:symbolic-apical-wedge-radius",
                "(h * w_a + h * w_b) / (2 * w_b - 2 * w_a)",
                "h * (w_b - w_a) / (2 * (w_a + w_b))",
            ),
            (
                f"{CID}-8:symbolic-doppler-somite-length",
                "(v_wf * v_phi * T_osc) / (v_phi + v_wf)",
                "v_wf * T_osc * (1 + v_wf / v_phi)",
            ),
        ],
        (
            f"{CID}-4:graph-hill-transition-width-vs-cooperativity",
            f"{CID}-11:graph-blastema-rate-vs-innervation-index",
        ),
    )


def test_developmental_biology_structured_items_grade_full_partial_and_wrong():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:morphogen-somite-barcode-audit-structured",
            f"{CID}-16:patterning-identifiability-audit-structured",
        ),
    )
