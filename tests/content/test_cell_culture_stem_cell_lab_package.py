"""Cell-Culture and Stem-Cell Laboratory Concepts 0.3.0 validation, provenance & independent recalculations."""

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
COURSE = ROOT / "content/courses/cell-culture-stem-cell-lab"
CID = "cell-culture-stem-cell-lab"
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

PKA_PRIME = 6.10
KH_CO2 = 30.0
DO2_CM2_S = 2.00e-5
MYCO_SE = 0.960
MYCO_SP = 0.990
G_ACCEL = 9.81
AIR_RHO = 1.20
AIR_MU = 1.81e-5


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_qc_candidate(row: dict[str, str]) -> dict[str, float]:
    td_h = float(row["elapsed_h"]) / math.log2(float(row["nf_cells_cm2"]) / float(row["n0_cells_cm2"]))
    ph = PKA_PRIME + math.log10(float(row["bicarbonate_mM"]) / (KH_CO2 * float(row["pco2_atm"])))
    r_max_um = 1.0e4 * math.sqrt((6.0 * DO2_CM2_S * float(row["c0_o2_mM"])) / float(row["q_o2_mM_s"]))
    rho_o2 = float(row["aggregate_radius_um"]) / r_max_um
    pi = float(row["myco_prior_pi"])
    p_res = ((1.0 - MYCO_SE) * pi) / ((1.0 - MYCO_SE) * pi + MYCO_SP * (1.0 - pi))
    alpha_c = float(row["alpha_cryo_c_min"])
    beta_c = float(row["beta_cryo_min_c"])
    b_cool = float(row["cooling_rate_c_min"])
    r_thaw = math.exp(-alpha_c / b_cool - beta_c * b_cool)
    tanabe = (2.0 * float(row["str_shared_alleles"])) / (
        float(row["str_query_alleles"]) + float(row["str_ref_alleles"])
    )
    return {
        "td_h": td_h,
        "ph": ph,
        "r_max_um": r_max_um,
        "rho_o2": rho_o2,
        "p_res": p_res,
        "r_thaw": r_thaw,
        "tanabe": tanabe,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/culture-qc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/hpsc-qc-rehearsal.csv")}

    # L1
    re1 = (AIR_RHO * 0.35 * 0.080) / AIR_MU
    t99_1 = (0.45 / 0.090) * math.log(100.0)
    lrv1 = -math.log10(2.0e-4 + (1.0 - 2.0e-4) * ((1.0 - 0.9997) ** 2))

    # L2
    cv2 = (216.0 / 4.0) * 2.0 * 1.0e4 / 1.0e6
    nreq2 = 1.0 / (0.050 ** 2)
    quad_cv2 = math.sqrt(1.0 / 250.0 + 0.025 ** 2 + 0.020 ** 2) * 100.0

    # L3
    td3 = (78.0 - 12.0) / math.log2(1.6e6 / 2.0e5)
    vseed3 = (2.50e4 * 9.60 * 6.0) / 1.20e6
    td_plate3 = (80.0 - 8.0) / math.log2(2.40e6 / (0.75 * 2.00e5))

    # L4
    ph4 = PKA_PRIME + math.log10(26.0 / (KH_CO2 * 0.0469))
    bic4 = KH_CO2 * 0.0500 * (10.0 ** (7.40 - PKA_PRIME))
    ph_alt_lac4 = PKA_PRIME + math.log10((26.0 - 8.0) / (KH_CO2 * 0.050 * (0.850 - 0.0620)))

    # L5
    rmax5 = 1.0e4 * math.sqrt(6.0 * DO2_CM2_S * (0.200 - 0.020) / 6.00e-2)
    tau5 = (6.0 * 8.0e-4 * 2.50e-7) / (0.010 * (4.00e-4) ** 2)
    rcrit5 = math.sqrt(195.0 ** 2 - rmax5 ** 2)

    # L6
    fc6 = 2.0 ** (-((21.4 - 18.2) - (26.4 - 18.2)))
    eff6 = (10.0 ** (-1.0 / (-3.45)) - 1.0) * 100.0
    pfaffl6 = ((10.0 ** (-1.0 / (-3.65))) ** 6.0) / ((10.0 ** (-1.0 / (-3.40))) ** 1.0)

    # L7
    ppv7 = (MYCO_SE * 0.020) / (MYCO_SE * 0.020 + (1.0 - MYCO_SP) * (1.0 - 0.020))
    tanabe7 = (2.0 * 22.0) / (25.0 + 27.0)
    lr_pos7 = MYCO_SE / (1.0 - MYCO_SP)
    odds2_7 = (lr_pos7 ** 2) * (0.010 / (1.0 - 0.010))
    ppv2_7 = odds2_7 / (1.0 + odds2_7)

    # L8
    bvh8 = 0.25 + (1.0 - 0.25) * (300.0 / 1200.0)
    bopt8 = math.sqrt(0.18 / 0.080)
    beta8 = 0.15 / (1.50 ** 2)
    cryo_off8 = math.exp(-0.15 / 4.50 - beta8 * 4.50) * 100.0

    # L9
    pdl9 = 14.5 + math.log2(4.0) + math.log2(8.0)
    rr9 = (9.0 / 10.0) / (1.0 / 10.0)
    or9_w = (12.0 * 14.0) / (4.0 * 2.0)
    se_ln_or9 = math.sqrt(1.0 / 12.0 + 1.0 / 4.0 + 1.0 / 2.0 + 1.0 / 14.0)
    or_lcl9 = math.exp(math.log(or9_w) - 1.96 * se_ln_or9)

    # L10
    circ10 = (4.0 * math.pi * 1.25) / (4.50 ** 2)
    fres10 = ((28.0 - 22.0) / 320.0) * 100.0
    mreq10 = float(math.ceil(math.log(0.05) / math.log(1.0 - 0.15)))

    # L11
    tautip11 = (4.0 * 8.00e-4 * 1.50e-6) / (math.pi * (4.00e-4) ** 3)
    ncells11 = 0.64 * ((120.0 / 15.0) ** 3)
    katt11 = -math.log(1.0 - 0.45 / 0.90) / 2.0
    t90_11 = math.log(10.0) / katt11

    # L12
    zp12 = 1.0 - (3.0 * (3.0 + 2.0)) / abs(85.0 - 15.0)
    ucl12 = 22.0 + 3.0 * (1.60 / math.sqrt(4.0))
    cv_rep12 = math.sqrt(6.0 ** 2 + (12.0 ** 2) / 4.0)

    # L13 (Lab)
    cc02 = traces["CC02"]
    cc03 = traces["CC03"]
    cc02_td = float(cc02["elapsed_h"]) / math.log2(float(cc02["nf_cells_cm2"]) / float(cc02["n0_cells_cm2"]))
    cc03_rmax = 1.0e4 * math.sqrt(6.0 * DO2_CM2_S * float(cc03["c0_o2_mM"]) / float(cc03["q_o2_mM_s"]))

    # L14
    rho14 = 165.0 / (1.0e4 * math.sqrt(6.0 * DO2_CM2_S * 0.200 / 6.00e-2))
    pres14 = ((1.0 - MYCO_SE) * 0.060) / ((1.0 - MYCO_SE) * 0.060 + MYCO_SP * (1.0 - 0.060))

    # L15 (Project Guide)
    r1m = eval_qc_candidate(reh["R_QC_1"])

    # L16 (Synthesis)
    rmax16 = 1.0e4 * math.sqrt(6.0 * DO2_CM2_S * 0.210 / 5.25e-2)
    ph16 = PKA_PRIME + math.log10(26.0 / (KH_CO2 * 0.0520))

    # L17 (Identifiability)
    fold_g1_36 = 2.0 ** ((36.0 - 12.0) / 20.0)
    delta_pdl_36 = abs(36.0 / 24.0 - (36.0 - 12.0) / 20.0)

    return {
        f"{CID}-1:reynolds-downflow": (re1, ""),
        f"{CID}-1:aerosol-purge-t99": (t99_1, "s"),
        f"{CID}-1:bypass-leak-log-reduction": (lrv1, ""),
        f"{CID}-2:viable-conc-millions": (cv2, ""),
        f"{CID}-2:poisson-required-counts": (nreq2, ""),
        f"{CID}-2:quadrature-total-cv-pct": (quad_cv2, "%"),
        f"{CID}-3:lag-doubling-time": (td3, "h"),
        f"{CID}-3:seeding-volume-ml": (vseed3, "mL"),
        f"{CID}-3:plating-corrected-doubling-time": (td_plate3, "h"),
        f"{CID}-4:bicarbonate-ph": (ph4, "pH"),
        f"{CID}-4:required-bicarbonate-mm": (bic4, "mM"),
        f"{CID}-4:altitude-lactate-ph": (ph_alt_lac4, "pH"),
        f"{CID}-5:normoxic-radius-um": (rmax5, "μm"),
        f"{CID}-5:parallel-plate-shear": (tau5, "Pa"),
        f"{CID}-5:hypoxic-core-radius-um": (rcrit5, "μm"),
        f"{CID}-6:qpcr-fold-change": (fc6, ""),
        f"{CID}-6:qpcr-efficiency-pct": (eff6, "%"),
        f"{CID}-6:pfaffl-from-slopes": (pfaffl6, ""),
        f"{CID}-7:mycoplasma-bayes-ppv": (ppv7, ""),
        f"{CID}-7:str-tanabe-score": (tanabe7, ""),
        f"{CID}-7:serial-mycoplasma-ppv": (ppv2_7, ""),
        f"{CID}-8:boyle-vant-hoff-ratio": (bvh8, ""),
        f"{CID}-8:optimal-cooling-rate": (bopt8, ""),
        f"{CID}-8:off-optimum-cryo-survival-pct": (cryo_off8, "%"),
        f"{CID}-9:cumulative-pdl-ledger": (pdl9, ""),
        f"{CID}-9:lot-relative-risk": (rr9, ""),
        f"{CID}-9:woolf-or-lower-ci": (or_lcl9, ""),
        f"{CID}-10:colony-circularity": (circ10, ""),
        f"{CID}-10:residual-diff-pct": (fres10, "%"),
        f"{CID}-10:required-fov-count": (mreq10, ""),
        f"{CID}-11:pipette-tip-shear": (tautip11, "Pa"),
        f"{CID}-11:cells-per-clump": (ncells11, ""),
        f"{CID}-11:attachment-t90-hours": (t90_11, "h"),
        f"{CID}-12:z-prime-factor": (zp12, ""),
        f"{CID}-12:shewhart-ucl": (ucl12, "h"),
        f"{CID}-12:replicated-total-cv-pct": (cv_rep12, "%"),
        f"{CID}-13:cc02-td": (cc02_td, "h"),
        f"{CID}-13:cc03-rmax-um": (cc03_rmax, "μm"),
        f"{CID}-14:coupled-rho-o2": (rho14, ""),
        f"{CID}-14:coupled-residual-myco": (pres14, ""),
        f"{CID}-project-guide:rehearsal-r1-td": (r1m["td_h"], "h"),
        f"{CID}-project-guide:rehearsal-r1-rho-o2": (r1m["rho_o2"], ""),
        f"{CID}-15:synth-rmax-um": (rmax16, "μm"),
        f"{CID}-15:synth-ph": (ph16, "pH"),
        f"{CID}-16:discrim-g1-fold": (fold_g1_36, ""),
        f"{CID}-16:discrim-delta-pdl": (delta_pdl_36, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/culture-qc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/hpsc-qc-rehearsal.csv")}
    cc06 = traces["CC06"]
    cc06_td = float(cc06["elapsed_h"]) / math.log2(float(cc06["nf_cells_cm2"]) / float(cc06["n0_cells_cm2"]))
    r2m = eval_qc_candidate(reh["R_QC_2"])

    return {
        (f"{CID}-1:reynolds-downflow", "q1-v2"): ((AIR_RHO * 0.42 * 0.075) / AIR_MU, ""),
        (f"{CID}-2:viable-conc-millions", "q1-v2"): ((285.0 / 5.0) * 2.5 * 1.0e4 / 1.0e6, ""),
        (f"{CID}-3:lag-doubling-time", "q1-v2"): ((90.0 - 10.0) / math.log2(2.4e6 / 1.5e5), "h"),
        (f"{CID}-4:bicarbonate-ph", "q1-v2"): (PKA_PRIME + math.log10(22.0 / (KH_CO2 * 0.0550)), "pH"),
        (f"{CID}-5:normoxic-radius-um", "q1-v2"): (
            1.0e4 * math.sqrt(6.0 * DO2_CM2_S * (0.180 - 0.020) / 8.00e-2),
            "μm",
        ),
        (f"{CID}-6:qpcr-fold-change", "q1-v2"): (2.0 ** (-(2.5 - 6.5)), ""),
        (f"{CID}-7:mycoplasma-bayes-ppv", "q1-v2"): (
            (MYCO_SE * 0.150) / (MYCO_SE * 0.150 + (1.0 - MYCO_SP) * (1.0 - 0.150)),
            "",
        ),
        (f"{CID}-8:boyle-vant-hoff-ratio", "q1-v2"): (0.20 + (1.0 - 0.20) * (300.0 / 900.0), ""),
        (f"{CID}-9:cumulative-pdl-ledger", "q1-v2"): (11.2 + math.log2(8.0) + math.log2(2.0), ""),
        (f"{CID}-10:colony-circularity", "q1-v2"): ((4.0 * math.pi * 2.00) / (5.40 ** 2), ""),
        (f"{CID}-11:pipette-tip-shear", "q1-v2"): (
            (4.0 * 8.00e-4 * 1.20e-6) / (math.pi * (5.00e-4) ** 3),
            "Pa",
        ),
        (f"{CID}-12:z-prime-factor", "q1-v2"): (1.0 - (3.0 * (4.0 + 4.0)) / abs(90.0 - 10.0), ""),
        (f"{CID}-13:cc02-td", "q1-v2"): (cc06_td, "h"),
        (f"{CID}-14:coupled-rho-o2", "q1-v2"): (
            210.0 / (1.0e4 * math.sqrt(6.0 * DO2_CM2_S * 0.180 / 6.00e-2)),
            "",
        ),
        (f"{CID}-project-guide:rehearsal-r1-td", "r2-td"): (r2m["td_h"], "h"),
        (f"{CID}-15:synth-rmax-um", "q1-v2"): (
            1.0e4 * math.sqrt(6.0 * DO2_CM2_S * 0.190 / 5.70e-2),
            "μm",
        ),
        (f"{CID}-16:discrim-g1-fold", "q1-v2"): (2.0 ** ((36.0 - 18.0) / 18.0), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/culture-qc-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/hpsc-qc-rehearsal.csv")}

    cc02, cc03, cc04 = traces["CC02"], traces["CC03"], traces["CC04"]
    cc02_ph = PKA_PRIME + math.log10(float(cc02["bicarbonate_mM"]) / (KH_CO2 * float(cc02["pco2_atm"])))
    cc04_td_pred = float(cc04["elapsed_h"]) / math.log2(float(cc04["nf_cells_cm2"]) / float(cc04["n0_cells_cm2"]))
    pi03 = float(cc03["myco_prior_pi"])
    cc03_ppv = (MYCO_SE * pi03) / (MYCO_SE * pi03 + (1.0 - MYCO_SP) * (1.0 - pi03))

    r1m = eval_qc_candidate(reh["R_QC_1"])
    r2m = eval_qc_candidate(reh["R_QC_2"])

    return {
        f"{CID}-1:airflow-hepa-table": {
            "p_tot": (1.0 - 0.9997) ** 2,
            "vs_mms": ((5.0e-6) ** 2 * (1050.0 - AIR_RHO) * G_ACCEL / (18.0 * AIR_MU)) * 1.0e3,
            "vin_ms": 0.180 / 0.360,
            "leak_regime": "0",
        },
        f"{CID}-2:viability-uncertainty-table": {
            "viab_pct": (180.0 / 225.0) * 100.0,
            "se_pp": math.sqrt(0.80 * 0.20 / 225.0) * 100.0,
            "poisson_cv_pct": (1.0 / math.sqrt(180.0)) * 100.0,
            "bias_source": "0",
        },
        f"{CID}-3:growth-pdl-table": {
            "delta_pdl": math.log2(2.40e6 / 3.00e5),
            "split_ratio": 12.0 / 1.50,
            "mu_per_h": math.log(2.0) / 22.0,
            "pdl_rule": "0",
        },
        f"{CID}-4:buffer-osmolality-table": {
            "co2_aq_mm": KH_CO2 * 0.0500,
            "dph_door": math.log10(0.0500 / 0.0100),
            "dmso_mosm": ((0.10 * 1.10 * 1000.0) / 78.13) * 1000.0,
            "altitude_effect": "0",
        },
        f"{CID}-5:attachment-diffusion-table": {
            "theta": 25.0 / (15.0 + 25.0),
            "phi_sq": (6.00e-2 * (0.0210 ** 2)) / (DO2_CM2_S * 0.200),
            "r_ratio": 210.0 / (1.0e4 * math.sqrt(6.0 * DO2_CM2_S * 0.200 / 6.00e-2)),
            "core_state": "0",
        },
        f"{CID}-6:qpcr-flow-table": {
            "pfaffl_fc": (1.90 ** 5.0) / (2.00 ** 1.0),
            "i1_true": (1250.0 - 0.25 * 2125.0) / (1.0 - 0.25 * 0.10),
            "doublet_pct": (1.0 - math.exp(-2.0 * 4000.0 * 5.0e-6)) * 100.0,
            "fmo_purpose": "0",
        },
        f"{CID}-7:karyo-bayes-table": {
            "pdet_20_pct": (1.0 - (1.0 - 0.12) ** 20) * 100.0,
            "n_req_95": float(math.ceil(math.log(0.05) / math.log(0.90))),
            "pres_pct": (((1.0 - MYCO_SE) * 0.050) / ((1.0 - MYCO_SE) * 0.050 + MYCO_SP * 0.950)) * 100.0,
            "str_limit": "0",
        },
        f"{CID}-8:cryo-limits-table": {
            "smax_pct": math.exp(-2.0 * math.sqrt(0.18 * 0.080)) * 100.0,
            "pi_max": 300.0 * (1.0 - 0.25) / (0.40 - 0.25),
            "dmso_post_pct": 10.0 / (10.0 ** 2),
            "fast_cool_mechanism": "0",
        },
        f"{CID}-9:ledger-attribution-table": {
            "or_val": (9.0 * 9.0) / (1.0 * 1.0),
            "ar_exp_pct": 90.0,
            "n0_next_m": 3.20 / 8.0,
            "alcoa_rule": "0",
        },
        f"{CID}-10:morphology-table": {
            "deq_mm": 2.0 * math.sqrt(1.25 / math.pi),
            "frim_pct": (1.0 - (1.0 - 90.0 / 600.0) ** 2) * 100.0,
            "pmiss_pct": ((1.0 - 0.30) ** 5) * 100.0,
            "morph_limit": "0",
        },
        f"{CID}-11:clump-allocation-table": {
            "n_wells": (12.0 * 130.0) / 260.0,
            "fatt_4h_pct": 0.90 * (1.0 - math.exp(-0.25 * 4.0)) * 100.0,
            "shear_mult": 8.0,
            "clump_caveat": "0",
        },
        f"{CID}-12:qc-stats-table": {
            "lcl_h": 22.0 - 3.0 * (1.60 / math.sqrt(4.0)),
            "cv_tot_pct": math.sqrt(6.0 ** 2 + 8.0 ** 2),
            "false_alarm_pct": 0.27,
            "drift_rule": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "cc02_ph": cc02_ph,
            "cc04_td_pred": cc04_td_pred,
            "cc03_ppv": cc03_ppv,
            "cc04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "ph_val": PKA_PRIME + math.log10(25.0 / (KH_CO2 * 0.0469)),
            "rthaw_14": math.exp(-0.14 / 1.40 - 0.060 * 1.40),
            "rthaw_fast": math.exp(-0.14 / 3.00 - 0.060 * 3.00),
            "lever_choice": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ph": r1m["ph"],
            "r2_ph": r2m["ph"],
            "r1_rthaw": r1m["r_thaw"],
            "r2_pres_1e3": r2m["p_res"] * 1.0e3,
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "delta_pdl": math.log2(2.56e6 / 1.60e5),
            "tanabe": (2.0 * 25.0) / (26.0 + 26.0),
            "r_thaw": math.exp(-0.12 / 1.20 - 0.060 * 1.20),
            "limit_check": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "c1_s3": math.exp(-0.144 / 3.0 - 0.050 * 3.0),
            "c2_s3": math.exp(-0.072 / 3.0 - 0.100 * 3.0),
            "bulk_probe": "0",
        },
    }


def test_cell_culture_stem_cell_lab_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["cell-biology", "stem-cell-biology"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "bioreactors",
        "lab-measurement",
        "lab-biosafety",
    ]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    main_case = next(c for c in CASES if c["id"] == f"{CID}:case")
    assert len(main_case["rubric"]) == 7 and all(r["points"] == 0 for r in main_case["rubric"])

    # Completeness of numeric, variant, and DI maps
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

    # Assessment point totals match question point sums
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"])
        else:
            assert assessment["points"] == 0

    expected_sources = {
        f"{CID}-ref-mit-20-109-syllabus",
        f"{CID}-ref-mit-20-109-labs",
        f"{CID}-ref-mit-20-320-syllabus",
        f"{CID}-ref-mit-20-430j-syllabus",
        f"{CID}-ref-isscr-standards",
        f"{CID}-ref-isscr-standards-pmc",
        f"{CID}-ref-nih-stem-basics",
        f"{CID}-ref-nist-cell-auth",
        f"{CID}-ref-atcc-stem-guide",
        f"{CID}-ref-openstax-chem-buffers",
        f"{CID}-ref-ncbi-cell-tools",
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
        (
            "case-studio.schema.json",
            {
                "schema_version": "1.0",
                "course_id": CID,
                "cases": CASES,
            },
        ),
    ]:
        schema_path = ROOT / "content/schemas" / schema_name
        if schema_path.exists():
            jsonschema.Draft202012Validator(
                json.loads(schema_path.read_text(encoding="utf-8")),
                registry=reg,
            ).validate(doc)

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "clinical", "fda", "ema", "cber", "gmp", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|patient dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"cber approval|commercial lot release|gmp release|embryo derivation protocol)\b",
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
def test_cell_culture_stem_cell_lab_numeric_items_recompute_and_grade(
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
def test_cell_culture_stem_cell_lab_variant_items_recompute_and_grade(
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
def test_cell_culture_stem_cell_lab_di_items_recompute_and_grade(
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


def test_cell_culture_stem_cell_lab_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(set(item["options"])) == len(item["options"]) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert len(set(item["options"])) == len(item["options"]) == 4, qid
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_cell_culture_stem_cell_lab_csv_traces_rehearsal_and_candidates():
    traces = load_csv("labs/culture-qc-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"lot-alpha-series", "lot-beta-series"}

    for row in traces:
        td_pred = float(row["elapsed_h"]) / math.log2(
            float(row["nf_cells_cm2"]) / float(row["n0_cells_cm2"])
        )
        if row["evidence_status"] == "pdl-doubling-mismatch":
            assert abs(float(row["recorded_td_h"]) - td_pred) > 10.0
        else:
            assert float(row["recorded_td_h"]) == pytest.approx(td_pred, abs=0.01)

    cc05 = next(r for r in traces if r["record_id"] == "CC05")
    assert cc05["myco_pcr_result"] == "" and cc05["myco_ppv_recorded"] == ""
    assert cc05["evidence_status"] == "qc-channel-unrecorded"

    for row in load_csv("assignments/hpsc-qc-rehearsal.csv"):
        m = eval_qc_candidate(row)
        passes = (
            16.0 <= m["td_h"] <= 28.0
            and 7.20 <= m["ph"] <= 7.45
            and m["rho_o2"] <= 1.00
            and m["p_res"] <= 5.00e-3
            and m["r_thaw"] >= 0.70
        )
        assert passes is (row["candidate_id"] == "R_QC_1")

    project_passing = []
    for row in load_csv("assessment-specs/hpsc-qc-candidates.csv"):
        m = eval_qc_candidate(row)
        passes = (
            16.0 <= m["td_h"] <= 28.0
            and 7.20 <= m["ph"] <= 7.45
            and m["rho_o2"] <= 1.00
            and m["p_res"] <= 5.00e-3
            and m["r_thaw"] >= 0.70
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_C1", "P_C4"]

    guide = (COURSE / "assignments/hpsc-qc-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_C1", "P_C2", "P_C3", "P_C4", "R_QC_1", "R_QC_2", "X_QC"):
        assert cid in guide
    assert "1.338" in guide


def test_cell_culture_stem_cell_lab_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-3:symbolic-split-seeding-density",
                "(V_seed / A_flask) * C_stock",
                "C_stock * A_flask / V_seed",
            ),
            (
                f"{CID}-9:symbolic-cumulative-passage-fold-expansion",
                "r_2 * r_1",
                "r_1 + r_2",
            ),
        ],
        (
            f"{CID}-2:graph-hemocytometer-count-vs-dilution",
            f"{CID}-5:graph-parallel-plate-shear-vs-flow",
        ),
    )


def test_cell_culture_stem_cell_lab_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:culture-qc-trace-audit-structured",
            f"{CID}-16:assay-identifiability-audit-structured",
        ),
    )
