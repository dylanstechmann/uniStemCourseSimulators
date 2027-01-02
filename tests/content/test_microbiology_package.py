"""Microbiology 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/microbiology"
CID = "microbiology"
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

F_CONST = 96.485
R_KJ = 8.31446e-3
T_STD = 298.15
RT_OVER_F_298 = 0.059159
M_GLUCOSE = 180.156
M_ETOH = 46.068
M_LACTATE = 90.08
M_CARBON = 12.011


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_bioprocess_candidate(row: dict[str, str]) -> dict[str, float]:
    ks = float(row["k_s_g_l"])
    mu_max = float(row["mu_max_per_h"])
    d = float(row["dilution_per_h"])
    s_in = float(row["s_in_g_l"])
    y_xs = float(row["y_xs_g_g"])
    s_out = (ks * d) / (mu_max - d)
    px = d * y_xs * (s_in - s_out)
    d_temp = float(row["d_ref_min"]) * (10.0 ** ((121.1 - float(row["temp_c"])) / float(row["z_c"])))
    l_red = float(row["hold_min"]) / d_temp
    l_crit = math.sqrt((2.0 * float(row["de_m2_s"]) * float(row["s0_kg_m3"])) / float(row["rv_kg_m3_s"])) * 1.0e6
    p_inf = 1.0 - math.exp(-float(row["phage_moi"]))
    return {"s_out": s_out, "px": px, "l_red": l_red, "l_crit": l_crit, "p_inf": p_inf}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/microbial-kinetics-phage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/bioprocess-containment-rehearsal.csv")}

    # L1
    sv1 = (2.0 * 3.00 + 4.0 * 0.500) / (0.500 * 3.00 + (4.0 / 3.0) * (0.500**2))
    dmin1 = (0.61 * 520.0) / 1.30
    hoop1 = 0.300 * (0.500e-6 / 6.00e-9)

    # L2
    dg2 = -2.0 * F_CONST * (0.420 - (-0.320))
    pmf2 = -115.0 - RT_OVER_F_298 * 1000.0 * (7.60 - 5.80)
    nernst2 = -2.0 * F_CONST * 0.180 + R_KJ * T_STD * math.log(1.0e-4)

    # L3
    etoh3 = (90.0 / M_GLUCOSE) * 0.880 * 2.0 * M_ETOH
    our3 = 4.20 * 8.50
    rq3 = (1.0 - 0.500) / ((4.00 - 0.500 * 4.20) / 4.0)

    # L4
    mu4 = math.log(1.44 / 0.180) / (4.50 - 1.50)
    cfu4 = 142.0 / (1.0e-5 * 0.100)
    logt4 = math.log(((4.00 - 0.200) / 0.200) / ((4.00 - 3.20) / 3.20)) / 0.750

    # L5
    s_out5 = (0.120 * 0.450) / (0.750 - 0.450)
    dc5 = (0.750 * 10.0) / (0.120 + 10.0)
    dopt5 = 0.900 * (1.0 - math.sqrt(0.250 / (0.250 + 12.0)))

    # L6
    d131_6 = 1.80 * (10.0 ** ((121.1 - 131.1) / 10.0))
    tsal6 = 12.0 * 0.400
    z_arr6 = math.log(10.0) * R_KJ * (394.25**2) / 295.0

    # L7
    hill7 = 1.0 / (1.0 + (80.0 / 20.0) ** 2)
    prot7 = 18.0 / (0.720 + 0.180)
    t90_7 = math.log(10.0) / (0.550 + 0.250)

    # L8
    mu_ld8 = -math.log(14.0 / 40.0) / 2.00e8
    wu8 = 90.0 * (1.0 - (0.343 ** (1.0 / 3.0)))
    sel8 = math.log(0.800 / 0.0200) / 24.0

    # L9
    pinf9 = 1.0 - math.exp(-1.60)
    burst9 = 3.00e7 / 2.50e5
    ads9 = math.exp(-2.50e-9 * 2.00e8 * 3.00)

    # L10
    fici10 = 2.00 / 16.0 + 4.00 / 32.0
    v10 = (45.0 * 30.0) / (60.0 + 30.0)
    emax10 = 0.800 - ((0.800 - (-2.40)) * ((4.00 / 2.00) ** 2.0)) / (
        ((4.00 / 2.00) ** 2.0) - (-2.40 / 0.800)
    )

    # L11
    lcrit11 = math.sqrt((2.0 * 6.00e-10 * 2.00e-2) / 6.00e-3) * 1.0e6
    qs11 = ((1.20e-19 * 5.00e11) / 0.600) * 1.0e9
    dcross11 = (0.120 * 0.600 - 0.040 * 0.900) / (0.120 - 0.040)

    # L12
    atp12 = 16.0 * 0.450
    h12 = -sum(p * math.log(p) for p in (0.50, 0.25, 0.15, 0.10))
    ph2_12 = math.exp(-45.66 / (2.0 * R_KJ * T_STD)) * 1.0e5

    # L13
    mb02, mb06 = traces["MB02"], traces["MB06"]
    mb02_s = (float(mb02["k_s_g_l"]) * float(mb02["dilution_per_h"])) / (
        float(mb02["mu_max_per_h"]) - float(mb02["dilution_per_h"])
    )
    dt_mb06 = float(mb06["d_ref_min"]) * (10.0 ** ((121.1 - float(mb06["temp_c"])) / float(mb06["z_c"])))
    mb06_lred = float(mb06["hold_min"]) / dt_mb06

    # L14
    s14 = (0.150 * 0.500) / (0.800 - 0.500)
    px14 = 0.500 * 0.480 * (14.0 - s14)
    tmin14 = 12.0 * (1.60 * (10.0 ** ((121.1 - 126.1) / 10.0)))

    # L15 (Project Guide)
    r1m = eval_bioprocess_candidate(reh["R_BIO_1"])

    # L16 (Synthesis)
    s15 = (0.090 * 0.500) / (0.900 - 0.500)
    lred15 = 4.80 / (1.60 * (10.0 ** ((121.1 - 127.1) / 10.0)))

    # L17 (Case / Identifiability)
    sc1_16 = (0.100 * 0.650) / (0.800 - 0.650)
    sc2_16 = (0.150 * 0.650) / (1.000 - 0.650)

    return {
        f"{CID}-1:rod-sv-ratio": (sv1, ""),
        f"{CID}-1:optical-resolution": (dmin1, "nm"),
        f"{CID}-1:turgor-hoop-stress": (hoop1, "MPa"),
        f"{CID}-2:redox-gibbs": (dg2, "kJ/mol"),
        f"{CID}-2:proton-motive-force": (pmf2, "mV"),
        f"{CID}-2:nernst-nonstandard-gibbs": (nernst2, "kJ/mol"),
        f"{CID}-3:ethanol-yield": (etoh3, "g/L"),
        f"{CID}-3:volumetric-our": (our3, "mmol/(L*h)"),
        f"{CID}-3:electron-balance-rq": (rq3, ""),
        f"{CID}-4:specific-growth-rate": (mu4, "1/h"),
        f"{CID}-4:viable-plate-cfu": (cfu4, ""),
        f"{CID}-4:logistic-time-to-fraction": (logt4, "h"),
        f"{CID}-5:chemostat-effluent-s": (s_out5, "g/L"),
        f"{CID}-5:washout-dilution": (dc5, "1/h"),
        f"{CID}-5:optimal-productivity-dilution": (dopt5, "1/h"),
        f"{CID}-6:z-value-d-time": (d131_6, "min"),
        f"{CID}-6:sal-holding-time": (tsal6, "min"),
        f"{CID}-6:arrhenius-to-z-value": (z_arr6, "K"),
        f"{CID}-7:hill-repression": (hill7, ""),
        f"{CID}-7:steady-state-protein": (prot7, "nM"),
        f"{CID}-7:step-response-time": (t90_7, "h"),
        f"{CID}-8:luria-delbruck-rate": (mu_ld8, ""),
        f"{CID}-8:wu-cotransduction": (wu8, ""),
        f"{CID}-8:competitive-selection-rate": (sel8, "1/h"),
        f"{CID}-9:poisson-moi-infected": (pinf9, ""),
        f"{CID}-9:phage-burst-size": (burst9, ""),
        f"{CID}-9:phage-adsorption-fraction": (ads9, ""),
        f"{CID}-10:fici-synergy": (fici10, ""),
        f"{CID}-10:lactamase-hydrolysis": (v10, "μM/s"),
        f"{CID}-10:emax-net-growth-rate": (emax10, "1/h"),
        f"{CID}-11:biofilm-penetration": (lcrit11, "μm"),
        f"{CID}-11:quorum-autoinducer": (qs11, "nM"),
        f"{CID}-11:rstar-crossover-dilution": (dcross11, "1/h"),
        f"{CID}-12:nitrogenase-atp": (atp12, "mol"),
        f"{CID}-12:shannon-diversity": (h12, ""),
        f"{CID}-12:syntrophic-h2-threshold": (ph2_12, "Pa"),
        f"{CID}-13:mb02-s-out": (mb02_s, "g/L"),
        f"{CID}-13:mb06-log-red": (mb06_lred, ""),
        f"{CID}-14:coupled-productivity": (px14, "g/(L*h)"),
        f"{CID}-14:coupled-hold-time": (tmin14, "min"),
        f"{CID}-project-guide:rehearsal-r1-s-out": (r1m["s_out"], "g/L"),
        f"{CID}-project-guide:rehearsal-r1-px": (r1m["px"], "g/(L*h)"),
        f"{CID}-15:synth-chemostat-s": (s15, "g/L"),
        f"{CID}-15:synth-log-red": (lred15, ""),
        f"{CID}-16:discrim-c1-s": (sc1_16, "g/L"),
        f"{CID}-16:discrim-delta-s": (abs(sc1_16 - sc2_16), "g/L"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/microbial-kinetics-phage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/bioprocess-containment-rehearsal.csv")}
    mb06 = traces["MB06"]
    r2m = eval_bioprocess_candidate(reh["R_BIO_2"])
    s14_v = (0.100 * 0.450) / (0.750 - 0.450)
    return {
        (f"{CID}-1:rod-sv-ratio", "sv-02"): (3.0 / 0.750, ""),
        (f"{CID}-2:redox-gibbs", "dg-02"): (-8.0 * F_CONST * (-0.217 - (-0.414)), "kJ/mol"),
        (f"{CID}-3:ethanol-yield", "ferm-02"): ((72.0 / M_GLUCOSE) * 0.920 * 2.0 * M_LACTATE, "g/L"),
        (f"{CID}-4:specific-growth-rate", "mu-02"): (math.log(2.00 / 0.250) / (6.00 - 2.00), "1/h"),
        (f"{CID}-5:chemostat-effluent-s", "chem-02"): ((0.0800 * 0.540) / (0.900 - 0.540), "g/L"),
        (f"{CID}-6:z-value-d-time", "dval-02"): (4.50 * (10.0 ** ((115.0 - 123.0) / 8.00)), "min"),
        (f"{CID}-7:hill-repression", "hill-02"): (1.0 / (1.0 + (60.0 / 30.0) ** 3), ""),
        (f"{CID}-8:luria-delbruck-rate", "ld-02"): (-math.log(18.0 / 50.0) / 1.50e8, ""),
        (f"{CID}-9:poisson-moi-infected", "moi-02"): (1.0 - math.exp(-0.450), ""),
        (f"{CID}-10:fici-synergy", "fici-02"): (2.00 / 8.00 + 8.00 / 64.0, ""),
        (f"{CID}-11:biofilm-penetration", "biofilm-02"): (math.sqrt((2.0 * 4.50e-10 * 2.50e-2) / 5.00e-3) * 1.0e6, "μm"),
        (f"{CID}-12:nitrogenase-atp", "nfix-02"): (16.0 * (1.50 / 2.0), "mol"),
        (f"{CID}-13:mb02-s-out", "mb06-s-out"): (
            (float(mb06["k_s_g_l"]) * float(mb06["dilution_per_h"]))
            / (float(mb06["mu_max_per_h"]) - float(mb06["dilution_per_h"])),
            "g/L",
        ),
        (f"{CID}-14:coupled-productivity", "prod-02"): (0.450 * 0.450 * (12.0 - s14_v), "g/(L*h)"),
        (f"{CID}-project-guide:rehearsal-r1-s-out", "r2-s-out"): (r2m["s_out"], "g/L"),
        (f"{CID}-15:synth-chemostat-s", "synth-s-02"): ((0.140 * 0.400) / (0.800 - 0.400), "g/L"),
        (f"{CID}-16:discrim-c1-s", "c1-02"): ((0.100 * 0.600) / (0.800 - 0.600), "g/L"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/microbial-kinetics-phage-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/bioprocess-containment-rehearsal.csv")}

    dg2_di = -2.0 * F_CONST * 1.140
    c_rec3 = (((8.40 * 0.480) / M_CARBON + 0.300) / ((6.0 * 20.0) / M_GLUCOSE)) * 100.0
    td4 = math.log(2.0) / 0.800
    x_star5 = 0.450 * (12.0 - 0.180)
    h12_di = -sum(p * math.log(p) for p in (0.40, 0.30, 0.20, 0.10))

    mb01, mb03, mb04 = traces["MB01"], traces["MB03"], traces["MB04"]
    mb04_s = (float(mb04["k_s_g_l"]) * float(mb04["dilution_per_h"])) / (
        float(mb04["mu_max_per_h"]) - float(mb04["dilution_per_h"])
    )
    mb04_x = float(mb04["y_xs_g_g"]) * (float(mb04["s_in_g_l"]) - mb04_s)
    mb01_dt = float(mb01["d_ref_min"]) * (10.0 ** ((121.1 - float(mb01["temp_c"])) / float(mb01["z_c"])))

    r1m = eval_bioprocess_candidate(reh["R_BIO_1"])
    r2m = eval_bioprocess_candidate(reh["R_BIO_2"])
    s15 = (0.090 * 0.500) / (0.900 - 0.500)

    return {
        f"{CID}-1:scaling-envelope-table": {
            "sv_small": 3.0 / 0.600,
            "flux_ratio": 6.00 / 0.600,
            "envelope_class": "0",
        },
        f"{CID}-2:bioenergetics-table": {
            "dg_rxn": dg2_di,
            "max_atp": abs(dg2_di) / 50.0,
            "metabolism_mode": "0",
        },
        f"{CID}-3:fermentation-balance-table": {
            "y_xs": 8.40 / 20.0,
            "rq": 0.300 / 0.280,
            "c_recovery_pct": c_rec3,
            "pathway_choice": "0",
        },
        f"{CID}-4:growth-enumeration-table": {
            "t_double": td4,
            "generations": 5.00 / td4,
            "od_regime": "0",
        },
        f"{CID}-5:chemostat-balance-table": {
            "x_star": x_star5,
            "prod_px": 0.450 * x_star5,
            "washout_state": "0",
        },
        f"{CID}-6:inactivation-table": {
            "k_first_order": math.log(10.0) / 1.50,
            "log10_red_thermal": 9.00 / 1.50,
            "log10_red_chem": (0.400 * 3.00 * 10.0) / math.log(10.0),
            "tailing_cause": "0",
        },
        f"{CID}-7:operon-logic-table": {
            "s_ratio_n1": 81.0,
            "s_ratio_n3": 81.0 ** (1.0 / 3.0),
            "operon_regime": "0",
        },
        f"{CID}-8:hgt-fluctuation-table": {
            "mean_m": -math.log(11.0 / 30.0),
            "wu_dist_kb": 100.0 * (1.0 - (0.125 ** (1.0 / 3.0))),
            "hgt_mechanism": "0",
        },
        f"{CID}-9:phage-capsid-table": {
            "p_uninfected": math.exp(-2.00),
            "p_multi": 1.0 - math.exp(-2.00) * (1.0 + 2.00),
            "subunits": 60.0 * (2.0**2 + 2.0 * 1.0 + 1.0**2),
            "baltimore_class": "0",
        },
        f"{CID}-10:antimicrobial-assay-table": {
            "fici_val": 4.0 / 16.0 + 16.0 / 32.0,
            "v_init": (60.0 * 40.0) / (40.0 + 40.0),
            "interaction_class": "0",
        },
        f"{CID}-11:biofilm-competition-table": {
            "rstar_a": (0.050 * 0.300) / (0.800 - 0.300),
            "rstar_b": (0.020 * 0.300) / (0.600 - 0.300),
            "winner": "0",
        },
        f"{CID}-12:biogeochem-diversity-table": {
            "shannon_h": h12_di,
            "pielou_j": h12_di / math.log(4.0),
            "electron_acceptor_order": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "mb03_p0": math.exp(-float(mb03["phage_moi"])),
            "mb04_x_pred": mb04_x,
            "mb01_d_temp": mb01_dt,
            "mb04_diag": "0",
        },
        f"{CID}-14:coupled-tradeoffs-table": {
            "s_out": (0.120 * 0.450) / (0.850 - 0.450),
            "d_temp": 1.50 * (10.0 ** ((121.1 - 128.1) / 10.0)),
            "l_crit_um": math.sqrt((2.0 * 6.00e-10 * 0.024) / 6.00e-3) * 1.0e6,
            "lever_choice": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_lred": r1m["l_red"],
            "r2_lred": r2m["l_red"],
            "r1_lcrit_um": r1m["l_crit"],
            "r2_pinf": r2m["p_inf"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "px_rate": 0.500 * 0.480 * (12.0 - s15),
            "dg_rxn": -2.0 * F_CONST * 0.850,
            "p_inf": 1.0 - math.exp(-0.030),
            "l_crit_um": math.sqrt((2.0 * 5.00e-10 * 0.020) / 5.00e-3) * 1.0e6,
        },
        f"{CID}-16:model-identifiability-table": {
            "c2_high_s": (0.150 * 0.650) / (1.000 - 0.650),
            "e_slope_c2": 0.150 / 1.000,
            "probe_choice": "0",
        },
    }


def test_microbiology_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["cell-biology"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["biochemistry"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 119 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    # Completeness checks on numeric and DI maps
    actual_numeric = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric
    actual_di = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di
    actual_variants = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variants

    # Assessment point totals match question sums
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            expected_pts = sum(BANK[qid]["points"] for qid in assessment["question_ids"])
            assert assessment["points"] == pytest.approx(expected_pts), assessment["id"]
        else:
            assert assessment["points"] == 0 and assessment["mode"] == "self-assessment"

    expected_sources = {
        "microbiology-ref-openstax-ch1",
        "microbiology-ref-openstax-ch3",
        "microbiology-ref-openstax-ch4",
        "microbiology-ref-openstax-ch6",
        "microbiology-ref-openstax-ch7",
        "microbiology-ref-openstax-ch8",
        "microbiology-ref-openstax-ch9",
        "microbiology-ref-openstax-ch11",
        "microbiology-ref-openstax-ch13",
        "microbiology-ref-openstax-ch14",
        "microbiology-ref-mit-ocw-7016-syllabus",
        "microbiology-ref-mit-ocw-7016-calendar",
        "microbiology-ref-mit-ocw-706x",
        "microbiology-ref-mit-ocw-705-syllabus",
        "microbiology-ref-mit-ocw-189-syllabus",
        "microbiology-ref-libretexts-openstax",
        "microbiology-ref-libretexts-boundless",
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

    # Zero raw ASCII control characters anywhere in the course tree
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            bad_ctrl = [ch for ch in raw if ord(ch) < 32 and ch not in ("\n", "\r", "\t")]
            assert not bad_ctrl, f"Control character in {path}: {bad_ctrl!r}"

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "fda", "ema", "human", "dosing", "pathogen"):
        assert term in scope_text

    # Guardrail against operational clinical/dosing/regulatory/pathogen recipes in bank items & CSVs
    forbidden_operational = re.compile(
        r"\b(?:phase [123] trial|fda approval|ema approval|ind submission|nda submission|"
        r"patient dosing regimen|mg/kg/day|iv infusion dose|prescribe \d+|"
        r"bsl-[34] culturing recipe|gain-of-function assembly|serial passage enhancement)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv"} and path.name != "course.json":
            assert not forbidden_operational.search(path.read_text(encoding="utf-8")), path

    # Ensure no tiny numeric answer is formatted as "0.0" in feedback.solution
    for qid, q in BANK.items():
        if q["type"] == "numeric" and abs(q["solution_spec"]["answer"]) < 1e-3:
            assert "0.0 " not in q["feedback"]["solution"] and not q["feedback"]["solution"].endswith(" 0.0.")


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_microbiology_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    allowed = spec["tolerance"] + spec.get("relative_tolerance", 0.0) * abs(val)
    assert spec["answer"] == pytest.approx(val, abs=max(allowed, 1e-12))
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_microbiology_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    allowed = spec["tolerance"] + spec.get("relative_tolerance", 0.0) * abs(val)
    assert spec["answer"] == pytest.approx(val, abs=max(allowed, 1e-12))
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_microbiology_data_interpretation_items_recompute_and_grade(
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


def test_microbiology_choice_items_grade():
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


def test_microbiology_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/microbial-kinetics-phage-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"glucose-chemostat-sweep", "thermal-phage-sweep"}

    for row in traces:
        s_pred = (float(row["k_s_g_l"]) * float(row["dilution_per_h"])) / (
            float(row["mu_max_per_h"]) - float(row["dilution_per_h"])
        )
        assert s_pred == pytest.approx(float(row["measured_s_out_g_l"]), abs=2e-4)
        x_pred = float(row["y_xs_g_g"]) * (float(row["s_in_g_l"]) - s_pred)
        if row["evidence_status"] == "chemostat-biomass-mismatch":
            assert abs(float(row["measured_x_out_g_l"]) - x_pred) > 2.0
        else:
            assert float(row["measured_x_out_g_l"]) == pytest.approx(x_pred, abs=5e-3)
        dt = float(row["d_ref_min"]) * (10.0 ** ((121.1 - float(row["temp_c"])) / float(row["z_c"])))
        l_red = float(row["hold_min"]) / dt
        assert float(row["measured_log_reduction"]) == pytest.approx(l_red, abs=5e-3)
        if row["measured_uninfected_frac"]:
            assert math.exp(-float(row["phage_moi"])) == pytest.approx(
                float(row["measured_uninfected_frac"]), abs=2e-4
            )

    mb05 = next(r for r in traces if r["record_id"] == "MB05")
    assert mb05["measured_uninfected_frac"] == ""
    assert mb05["evidence_status"] == "phage-channel-unrecorded"

    for row in load_csv("assignments/bioprocess-containment-rehearsal.csv"):
        m = eval_bioprocess_candidate(row)
        passes = (
            m["s_out"] <= 0.250
            and m["px"] >= 1.50
            and m["l_red"] >= 12.0
            and m["l_crit"] >= 45.0
            and m["p_inf"] <= 0.050
        )
        assert passes is (row["candidate_id"] == "R_BIO_1")

    project_passing = []
    for row in load_csv("assessment-specs/bioprocess-containment-candidates.csv"):
        m = eval_bioprocess_candidate(row)
        passes = (
            m["s_out"] <= 0.250
            and m["px"] >= 1.50
            and m["l_red"] >= 12.0
            and m["l_crit"] >= 45.0
            and m["p_inf"] <= 0.050
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_M1", "P_M4"]

    guide = (COURSE / "assignments/bioprocess-containment-audit-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_M1", "P_M2", "P_M3", "P_M4"):
        assert cid in guide
    assert "7.778" in guide


def test_microbiology_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-5:symbolic-pirt-observed-yield",
                "1 / (1 / Y_true + m_s / mu)",
                "Y_true / (1 + m_s * mu)",
            ),
            (
                f"{CID}-11:symbolic-tilman-rstar-crossover-dilution",
                "(K_s2 * mu_m1 - K_s1 * mu_m2) / (K_s2 - K_s1)",
                "(K_s1 * mu_m1 - K_s2 * mu_m2) / (K_s1 - K_s2)",
            ),
        ],
        (
            f"{CID}-5:graph-chemostat-effluent-substrate-vs-dilution",
            f"{CID}-11:graph-biofilm-effectiveness-vs-thickness",
        ),
    )
