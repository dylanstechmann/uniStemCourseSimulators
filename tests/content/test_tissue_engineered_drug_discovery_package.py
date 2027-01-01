"""Tissue-Engineered Systems for Drug Discovery 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/tissue-engineered-drug-discovery"
CID = "tissue-engineered-drug-discovery"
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


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_lab_row(row: dict[str, str]) -> dict[str, float | None]:
    q_si = float(row["flow_ul_min"]) * 1.0e-9 / 60.0
    w_m = float(row["width_um"]) * 1.0e-6
    h_m = float(row["height_um"]) * 1.0e-6
    tau_w = (6.0 * float(row["viscosity_pa_s"]) * q_si) / (w_m * (h_m**2))
    teer = (
        (float(row["r_total_ohm"]) - float(row["r_blank_ohm"])) * float(row["area_cm2"])
        if row["r_total_ohm"] != ""
        else None
    )
    f_free = 1.0 / (1.0 + float(row["k_pdms"]) * float(row["v_pdms_over_v_med"]))
    c_free_uM = float(row["c_nom_uM"]) * f_free
    p_app = float(row["flux_pmol_cm2_s"]) / (c_free_uM * 1000.0)
    z_prime = 1.0 - (
        3.0 * (float(row["sigma_pos"]) + float(row["sigma_neg"]))
    ) / abs(float(row["mu_pos"]) - float(row["mu_neg"]))
    return {
        "tau_w": tau_w,
        "teer": teer,
        "f_free": f_free,
        "c_free_uM": c_free_uM,
        "p_app": p_app,
        "z_prime": z_prime,
    }


def eval_mps_candidate(row: dict[str, str]) -> dict[str, float]:
    q_si = float(row["flow_ul_min"]) * 1.0e-9 / 60.0
    w_m = float(row["width_um"]) * 1.0e-6
    h_m = float(row["height_um"]) * 1.0e-6
    tau_w = (6.0 * float(row["viscosity_pa_s"]) * q_si) / (w_m * (h_m**2))
    da = (float(row["r_max_mol_m3_s"]) * ((float(row["gel_thickness_um"]) * 1.0e-6) ** 2)) / (
        float(row["d_eff_m2_s"]) * float(row["c0_o2_mol_m3"])
    )
    f_free = 1.0 / (1.0 + float(row["k_pdms"]) * float(row["v_pdms_over_v_med"]))
    teer = (float(row["r_total_ohm"]) - float(row["r_blank_ohm"])) * float(row["area_cm2"])
    z_prime = 1.0 - (
        3.0 * (float(row["sigma_pos"]) + float(row["sigma_neg"]))
    ) / abs(float(row["mu_pos"]) - float(row["mu_neg"]))
    return {"tau_w": tau_w, "da": da, "f_free": f_free, "teer": teer, "z_prime": z_prime}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mps-assay-traces.csv")}
    reh = {
        r["candidate_id"]: r for r in load_csv("assignments/mps-qualification-rehearsal.csv")
    }

    # L1
    rmc_1 = 150.0 / 0.300
    c_free_1 = 0.5 * ((25.0 - 5.0 - 15.0) + math.sqrt((25.0 - 5.0 - 15.0) ** 2 + 4.0 * 5.0 * 25.0))
    r_crit_1 = math.sqrt(6.0 * 1.60e-9 * 0.210 / 0.0320) * 1.0e6

    # L2
    q_h2 = (1600.0 / 4.0e4) * 1.0e3 / (1600.0 / 1280.0)
    q_allo2 = 1280.0 * 1.0e3 * ((4.0e4) ** (-0.75))
    b_dist_2 = (1.0e6) ** (1.0 / 12.0)

    # L3
    da_3 = (0.0080 * (150.0e-6) ** 2) / (1.50e-9 * 0.200)
    phi_3 = 200.0e-6 * math.sqrt(0.090 / 4.00e-10)
    eta_3 = math.tanh(phi_3) / phi_3
    phi_s_3 = 240.0e-6 * math.sqrt(0.0900 / 4.00e-10)
    eta_sph_3 = (3.0 / phi_s_3) * (1.0 / math.tanh(phi_s_3) - 1.0 / phi_s_3)

    # L4
    q4_si = 18.0 * 1.0e-9 / 60.0
    tau_4 = (6.0 * 0.00080 * q4_si) / (500.0e-6 * (100.0e-6) ** 2)
    pe_4 = q4_si / (500.0e-6 * 5.00e-10)
    l_mix_4_mm = ((30.0 * 1.0e-9 / 60.0) / (400.0e-6 * 6.00e-11)) * 0.120

    # L5
    teer_5 = (1450.0 - 150.0) * 0.330
    teer_eff_5 = 1.0 / (0.99 / 1200.0 + 0.01 / 2.50)
    lam_c_5 = math.sqrt(0.0160 * 0.0250 * 180.0 / 2.0)
    u_5 = 1.20 / (2.0 * lam_c_5)
    teer_infl_5 = u_5 / math.tanh(u_5)

    # L6
    p_ab_6 = 7.92e-5 / (0.330 * 12.0)
    p_ba_6 = 2.772e-4 / (0.330 * 12.0)
    er_6 = p_ba_6 / p_ab_6
    c_eq_6 = (0.300 * 15.0) / (0.300 + 0.600)
    p_exact_6_1e5 = (
        -((0.300 * 0.600) / ((0.300 + 0.600) * 0.330 * 3600.0))
        * math.log(1.0 - 2.50 / c_eq_6)
        * 1.0e5
    )

    # L7
    f_free_7 = 1.0 / (1.0 + 3.00 * 5.00)
    delta_7_um = math.sqrt(2.0 * 2.00e-7 * 7200.0) * 1.0e4
    d_crank_7 = 2.0 * math.sqrt(1.50e-7 * 3600.0 / math.pi)
    ec50_app_7 = 0.250 * (1.0 + 4.00 * ((0.500 * d_crank_7) / 4.00e-3) + 1.50)

    # L8
    kappa_8 = (0.300 * 120.0) / 24.0
    cl_ws_8 = 24.0 * kappa_8 / (1.0 + kappa_8)
    e_pt_8 = 1.0 - math.exp(-kappa_8)
    clint_ratio_8 = (0.880 / (1.0 - 0.880)) / (-math.log(1.0 - 0.880))

    # L9
    ec50_true_9 = 0.200 * 6.00
    resp_9 = 12.0 + (92.0 - 12.0) * (2.40**1.5) / (1.20**1.5 + 2.40**1.5)
    m_90_10_9 = (25.0 / 0.500) * (9.0 ** (-(1.0 / 2.00 + 1.0 / 1.00)))

    # L10
    zp_10 = 1.0 - 3.0 * (60.0 + 30.0) / abs(1500.0 - 300.0)
    ssmd_10 = (1500.0 - 300.0) / math.sqrt(60.0**2 + 30.0**2)
    sig_obs_p_10 = math.sqrt(80.0**2 + 0.50 * 0.50 * (300.0**2))
    zp_edge_10 = 1.0 - 3.0 * (sig_obs_p_10 + 40.0) / abs(2000.0 - 400.0)

    # L11
    k_p11 = 15.0 / 3000.0
    k_m11 = 45.0 / 3000.0
    t_peak11 = math.log(k_m11 / k_p11) / (k_m11 - k_p11)
    c_mpeak11 = (
        12.0
        * (0.750 * k_p11 / (k_m11 - k_p11))
        * (math.exp(-k_p11 * t_peak11) - math.exp(-k_m11 * t_peak11))
    )
    tr_11 = -(30.0 / 1000.0 + (30.0 + 30.0) / 100.0)
    det_11 = (30.0 * 30.0) / (1000.0 * 100.0)
    lam_slow_mag_11 = -0.5 * (tr_11 + math.sqrt(tr_11**2 - 4.0 * det_11))

    # L12
    cl_int_u_12 = (21.0 / 0.700) * 120.0 * 1500.0 / 1000.0
    cl_h_12 = 1500.0 * (0.060 * cl_int_u_12) / (1500.0 + 0.060 * cl_int_u_12)
    sig_y2_12 = 0.20**2 + 0.15**2 + 0.25**2 + 0.30**2
    sig_clh_12 = math.sqrt((1.0 - 0.250) ** 2 * sig_y2_12 + (0.250**2) * (0.16**2))
    fe95_12 = math.exp(1.96 * sig_clh_12)

    # L13
    m02 = eval_lab_row(traces["MPS02"])
    m04 = eval_lab_row(traces["MPS04"])

    # L14
    tau_14 = (6.0 * 0.00080 * (16.0e-9 / 60.0)) / (500.0e-6 * (100.0e-6) ** 2)
    da_14 = (0.0070 * (170.0e-6) ** 2) / (1.70e-9 * 0.200)

    # L15
    r1m = eval_mps_candidate(reh["R_MPS_1"])

    # L16
    da_16 = (0.0060 * (160.0e-6) ** 2) / (1.80e-9 * 0.200)
    kappa_16 = (0.500 * 60.0) / 20.0
    e_ws_16 = kappa_16 / (1.0 + kappa_16)

    # L17
    cl_int_wsm_17 = (0.600 / (1.0 - 0.600)) * 20.0
    e_wsm_halfq = 3.0 / (1.0 + 3.0)
    e_ptm_halfq = 1.0 - math.exp(-2.0 * (-math.log(1.0 - 0.600)))

    return {
        f"{CID}-1:media-cell-ratio": (rmc_1, ""),
        f"{CID}-1:ligand-depletion-cfree": (c_free_1, "nM"),
        f"{CID}-1:spheroid-rcrit-um": (r_crit_1, "um"),
        f"{CID}-2:isometric-flow-ul-min": (q_h2, ""),
        f"{CID}-2:allometric-flow-ul-min": (q_allo2, ""),
        f"{CID}-2:barrier-area-distortion": (b_dist_2, ""),
        f"{CID}-3:slab-damkohler": (da_3, ""),
        f"{CID}-3:slab-effectiveness": (eta_3, ""),
        f"{CID}-3:sphere-effectiveness-factor": (eta_sph_3, ""),
        f"{CID}-4:wall-shear-pa": (tau_4, "Pa"),
        f"{CID}-4:peclet-transverse": (pe_4, ""),
        f"{CID}-4:peclet-mixing-length-mm": (l_mix_4_mm, "mm"),
        f"{CID}-5:net-teer-ohm-cm2": (teer_5, ""),
        f"{CID}-5:pinhole-teer-collapse": (teer_eff_5, ""),
        f"{CID}-5:cable-teer-inflation": (teer_infl_5, ""),
        f"{CID}-6:papp-ab": (p_ab_6 * 1.0e5, ""),
        f"{CID}-6:efflux-ratio": (er_6, ""),
        f"{CID}-6:nonsink-exact-papp": (p_exact_6_1e5, ""),
        f"{CID}-7:pdms-free-fraction": (f_free_7, ""),
        f"{CID}-7:sorp-penetration-um": (delta_7_um, "um"),
        f"{CID}-7:crank-sorp-ec50-shift": (ec50_app_7, "uM"),
        f"{CID}-8:wsm-clearance": (cl_ws_8, ""),
        f"{CID}-8:ptm-extraction": (e_pt_8, ""),
        f"{CID}-8:high-extraction-clint-ratio": (clint_ratio_8, ""),
        f"{CID}-9:unbound-ec50": (ec50_true_9, "uM"),
        f"{CID}-9:hill-response": (resp_9, ""),
        f"{CID}-9:selectivity-margin-90-10": (m_90_10_9, ""),
        f"{CID}-10:z-prime-value": (zp_10, ""),
        f"{CID}-10:ssmd-value": (ssmd_10, ""),
        f"{CID}-10:edge-drift-zprime": (zp_edge_10, ""),
        f"{CID}-11:metabolite-peak-time": (t_peak11, "min"),
        f"{CID}-11:metabolite-peak-conc": (c_mpeak11, ""),
        f"{CID}-11:reservoir-slow-eigenvalue": (lam_slow_mag_11, "min^-1"),
        f"{CID}-12:ivive-scaled-clint": (cl_int_u_12, ""),
        f"{CID}-12:ivive-wsm-organ-cl": (cl_h_12, ""),
        f"{CID}-12:ivive-log-variance-fe95": (fe95_12, ""),
        f"{CID}-13:mps02-tau-w": (float(m02["tau_w"]), ""),
        f"{CID}-13:mps04-true-papp": (float(m04["p_app"]) * 1.0e5, ""),
        f"{CID}-14:coupled-tau": (tau_14, ""),
        f"{CID}-14:coupled-da": (da_14, ""),
        f"{CID}-project-guide:rehearsal-r1-tau": (r1m["tau_w"], ""),
        f"{CID}-project-guide:rehearsal-r1-da": (r1m["da"], ""),
        f"{CID}-15:synth-damkohler": (da_16, ""),
        f"{CID}-15:synth-wsm-eh": (e_ws_16, ""),
        f"{CID}-16:discrim-wsm-clint": (cl_int_wsm_17, ""),
        f"{CID}-16:discrim-delta-eh": (abs(e_ptm_halfq - e_wsm_halfq), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mps-assay-traces.csv")}
    reh = {
        r["candidate_id"]: r for r in load_csv("assignments/mps-qualification-rehearsal.csv")
    }
    m06 = eval_lab_row(traces["MPS06"])
    r2m = eval_mps_candidate(reh["R_MPS_2"])
    k_p11v = 12.0 / 2400.0
    k_m11v = 36.0 / 2400.0
    return {
        (f"{CID}-1:media-cell-ratio", "rmc-02"): (240.0 / 0.400, ""),
        (f"{CID}-2:isometric-flow-ul-min", "flow-02"): (
            (1200.0 / 3.0e4) * 1.0e3 / (1200.0 / 900.0),
            "",
        ),
        (f"{CID}-3:slab-damkohler", "da-02"): ((0.0075 * (200.0e-6) ** 2) / (1.50e-9 * 0.200), ""),
        (f"{CID}-4:wall-shear-pa", "tau-02"): (
            (6.0 * 0.00080 * (12.0e-9 / 60.0)) / (600.0e-6 * (100.0e-6) ** 2),
            "Pa",
        ),
        (f"{CID}-5:net-teer-ohm-cm2", "teer-02"): ((1150.0 - 150.0) * 0.330, ""),
        (f"{CID}-6:papp-ab", "papp-02"): ((6.60e-5 / (0.330 * 10.0)) * 1.0e5, ""),
        (f"{CID}-7:pdms-free-fraction", "ffree-02"): (1.0 / (1.0 + 2.50 * 4.00), ""),
        (f"{CID}-8:wsm-clearance", "clws-02"): (
            30.0 * (0.400 * 150.0) / (30.0 + 0.400 * 150.0),
            "",
        ),
        (f"{CID}-9:unbound-ec50", "ec50-02"): (0.250 * 8.00, "uM"),
        (f"{CID}-10:z-prime-value", "zp-02"): (
            1.0 - 3.0 * (50.0 + 20.0) / abs(1200.0 - 200.0),
            "",
        ),
        (f"{CID}-11:metabolite-peak-time", "tpeak-02"): (
            math.log(k_m11v / k_p11v) / (k_m11v - k_p11v),
            "min",
        ),
        (f"{CID}-12:ivive-scaled-clint", "ivive-02"): (
            (15.0 / 0.750) * 120.0 * 1500.0 / 1000.0,
            "",
        ),
        (f"{CID}-13:mps02-tau-w", "mps06-tau"): (float(m06["tau_w"]), ""),
        (f"{CID}-14:coupled-tau", "tau14-02"): (
            (6.0 * 0.00080 * (12.0e-9 / 60.0)) / (500.0e-6 * (80.0e-6) ** 2),
            "",
        ),
        (f"{CID}-project-guide:rehearsal-r1-tau", "r2-tau"): (r2m["tau_w"], ""),
        (f"{CID}-15:synth-damkohler", "da16-02"): (
            (0.0080 * (150.0e-6) ** 2) / (1.80e-9 * 0.200),
            "",
        ),
        (f"{CID}-16:discrim-wsm-clint", "wsm17-02"): ((0.500 / 0.500) * 20.0, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mps-assay-traces.csv")}
    reh = {
        r["candidate_id"]: r for r in load_csv("assignments/mps-qualification-rehearsal.csv")
    }
    m03 = eval_lab_row(traces["MPS03"])
    m05 = eval_lab_row(traces["MPS05"])
    m06 = eval_lab_row(traces["MPS06"])
    r1m = eval_mps_candidate(reh["R_MPS_1"])
    r2m = eval_mps_candidate(reh["R_MPS_2"])

    c_free_1 = 0.5 * ((25.0 - 5.0 - 15.0) + math.sqrt((25.0 - 5.0 - 15.0) ** 2 + 4.0 * 5.0 * 25.0))
    q_allo2 = 1280.0 * 1.0e3 * ((4.0e4) ** (-0.75))
    q4_si = 18.0 * 1.0e-9 / 60.0
    pe_4 = q4_si / (500.0e-6 * 5.00e-10)
    dh_4 = (2.0 * 500.0 * 100.0) / 600.0
    re_4 = (1000.0 * (q4_si / (500.0e-6 * 100.0e-6)) * (dh_4 * 1.0e-6)) / 0.00080
    dp_4 = (12.0 * 0.00080 * 0.025 * q4_si) / (500.0e-6 * (100.0e-6) ** 3)
    delta_7_cm = math.sqrt(2.0 * 2.00e-7 * 7200.0)
    cl_int_u_12 = (21.0 / 0.700) * 120.0 * 1500.0 / 1000.0
    cl_h_12 = 1500.0 * (0.060 * cl_int_u_12) / (1500.0 + 0.060 * cl_int_u_12)
    tau_14 = (6.0 * 0.00080 * (16.0e-9 / 60.0)) / (500.0e-6 * (100.0e-6) ** 2)
    kappa_ptm_17 = -math.log(1.0 - 0.600)

    return {
        f"{CID}-1:dilution-occupancy-table": {
            "paracrine_nm": ((2.0e5 * 3.0e-21 * 3600.0) / 3.0e-6) * 1.0e9,
            "occ_frac": c_free_1 / (5.0 + c_free_1),
            "regime_choice": "0",
        },
        f"{CID}-2:scaling-ratio-table": {
            "tau_allo_min": 40.0 / q_allo2,
            "q_kidney_ul_min": (320.0 / 4.0e4 * 1.0e3) / (320.0 / 960.0),
            "scaling_contrast": "0",
        },
        f"{CID}-3:transport-limits-table": {
            "d_eff_1e9": (2.00e-9 * (0.80 * 0.90) / 1.60) * 1.0e9,
            "c_basal": 0.200 * (1.0 - 0.600 / 2.0),
            "r_sph_um": math.sqrt(6.0 * 1.50e-9 * 0.200 / 0.0080) * 1.0e6,
            "geom_factor": "0",
        },
        f"{CID}-4:microchannel-hydro-table": {
            "re_num": re_4,
            "dp_pa": dp_4,
            "dta_ratio": 1.0 + (pe_4**2) / 210.0,
            "height_sensitivity": "0",
        },
        f"{CID}-5:randles-impedance-table": {
            "fc_hz": 1.0 / (2.0 * math.pi * 1300.0 * 0.400e-6),
            "re_z_12_5": 50.0
            + 1300.0 / (1.0 + (2.0 * math.pi * 12.5 * 1300.0 * 0.400e-6) ** 2),
            "eis_advantage": "0",
        },
        f"{CID}-6:permeability-series-table": {
            "p_cell_1e5": (1.0 / (1.0 / 2.00e-5 - 1.0 / 8.00e-5)) * 1.0e5,
            "recovery_pct": ((1.84 + 0.28 + 0.08) / 2.40) * 100.0,
            "ubl_impact": "0",
        },
        f"{CID}-7:sorption-mitigation-table": {
            "rv_eff": (0.500 * delta_7_cm) / 0.00250,
            "ffree_serum": 1.0 / (1.0 / 0.500 + 3.00 * 1.00),
            "ffree_coc": 1.0 / (1.0 + 3.00 * 0.080),
            "coc_tradeoff": "0",
        },
        f"{CID}-8:clearance-models-table": {
            "cl_pt": 24.0 * (1.0 - math.exp(-1.50)),
            "f_ws": 1.0 / (1.0 + 1.50),
            "f_pt": math.exp(-1.50),
            "model_gap": "0",
        },
        f"{CID}-9:hill-selectivity-table": {
            "si_val": (0.200 * 180.0) / (0.200 * 6.00),
            "span_ratio": 81.0 ** (1.0 / 1.50),
            "c25_um": 1.20 * (0.25 / 0.75) ** (1.0 / 1.50),
            "si_caveat": "0",
        },
        f"{CID}-10:hts-qc-table": {
            "sb_ratio": 1500.0 / 300.0,
            "cv_pos_pct": 100.0 * 60.0 / 1500.0,
            "zp_noisy": 1.0 - 3.0 * (120.0 + 60.0) / 1200.0,
            "sb_pitfall": "0",
        },
        f"{CID}-11:loop-coupling-table": {
            "thalf_p_min": math.log(2.0) / (15.0 / 3000.0),
            "fq_liver": 4.0 / (1.0 + 4.0),
            "res_buffering": "0",
        },
        f"{CID}-12:ivive-sensitivity-table": {
            "eh_rb1": cl_h_12 / 1500.0,
            "cl_rb08": 1500.0 * ((0.060 / 0.800) * cl_int_u_12) / (1500.0 + (0.060 / 0.800) * cl_int_u_12),
            "ivive_boundary": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "mps03_papp_1e5": float(m03["p_app"]) * 1.0e5,
            "mps05_zp": float(m05["z_prime"]),
            "mps06_teer": float(m06["teer"]),
            "mps04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "ffree_base": 1.0 / (1.0 + 1.50 * 0.40),
            "tau_halved_h": tau_14 * 4.0,
            "lever_choice": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ffree": r1m["f_free"],
            "r1_teer": r1m["teer"],
            "r2_da": r2m["da"],
            "r2_zp": r2m["z_prime"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "ffree": 1.0 / (1.0 + 2.00 * 0.50),
            "e_pt": 1.0 - math.exp(-1.50),
            "zp": 1.0 - 3.0 * (48.0 + 32.0) / (1000.0 - 200.0),
            "limit_check": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "eh_ws_halfq": 3.0 / (1.0 + 3.0),
            "eh_pt_halfq": 1.0 - math.exp(-2.0 * kappa_ptm_17),
            "ec50_coc_um": (8.00 / (1.0 + 4.50 * 2.00)) * (1.0 + 4.50 * 0.10),
            "teer_probe": "0",
        },
    }


def test_tissue_engineered_drug_discovery_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "biomaterials",
        "cell-biology",
        "bioreactors",
        "statistics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["physiology"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 119 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    expected_num = expected_numeric_map()
    actual_num_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_num) == actual_num_ids

    expected_sources = {
        f"{CID}-ref-mit-2-787j",
        f"{CID}-ref-mit-2-787j-syllabus",
        f"{CID}-ref-mit-20-320",
        f"{CID}-ref-mit-20-320-syllabus",
        f"{CID}-ref-mit-20-430j-syllabus",
        f"{CID}-ref-mit-20-441j-syllabus",
        f"{CID}-ref-nih-ncats-tissue-chip",
        f"{CID}-ref-nih-ncats-tissue-chip-projects",
        f"{CID}-ref-ncbi-assay-guidance-manual",
        f"{CID}-ref-nih-nibib-tissue-engineering",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids or os.environ.get("COURSELAB_SOURCE_REGISTRY"):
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
    for term in ("unreviewed", "formative-only", "fda", "ema", "human dosing", "clinical trial", "commercialization"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in ("\n", "\r", "\t") for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_tissue_engineered_drug_discovery_numeric_items_recompute_and_grade(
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
def test_tissue_engineered_drug_discovery_variant_items_recompute_and_grade(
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
def test_tissue_engineered_drug_discovery_data_interpretation_items_recompute_and_grade(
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


def test_tissue_engineered_drug_discovery_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert len(set(item["options"])) == len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_tissue_engineered_drug_discovery_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/mps-assay-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"pdms-batch", "coc-batch"}

    for row in traces:
        m = eval_lab_row(row)
        assert float(row["measured_tau_w_pa"]) == pytest.approx(float(m["tau_w"]), abs=2e-4)
        assert float(row["measured_z_prime"]) == pytest.approx(float(m["z_prime"]), abs=2e-4)
        if row["evidence_status"] == "teer-channel-unrecorded":
            assert row["measured_teer_ohm_cm2"] == ""
            assert row["r_total_ohm"] == ""
        else:
            assert float(row["measured_teer_ohm_cm2"]) == pytest.approx(float(m["teer"]), abs=0.2)
        if row["evidence_status"] == "sorption-normalization-mismatch":
            assert abs(float(row["measured_p_app_cm_s"]) - float(m["p_app"])) > 5e-6
        else:
            assert float(row["measured_p_app_cm_s"]) == pytest.approx(float(m["p_app"]), abs=1e-8)

    for row in load_csv("assignments/mps-qualification-rehearsal.csv"):
        m = eval_mps_candidate(row)
        passes = (
            m["tau_w"] <= 0.500
            and m["da"] <= 1.00
            and m["f_free"] >= 0.600
            and m["teer"] >= 250.0
            and m["z_prime"] >= 0.500
        )
        assert passes is (row["candidate_id"] == "R_MPS_1")

    project_passing = []
    for row in load_csv("assessment-specs/mps-qualification-candidates.csv"):
        m = eval_mps_candidate(row)
        passes = (
            m["tau_w"] <= 0.500
            and m["da"] <= 1.00
            and m["f_free"] >= 0.600
            and m["teer"] >= 250.0
            and m["z_prime"] >= 0.500
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_M1", "P_M4"]

    guide = (COURSE / "assignments/mps-qualification-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_M1", "P_M2", "P_M3", "P_M4", "X_MPS"):
        assert cid in guide
    assert "0.4000" in guide


def test_tissue_engineered_drug_discovery_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-4:symbolic-poiseuille-wall-shear",
                "(6 * mu * Q / w) * h^(-2)",
                "6 * mu * Q / (w * h^3)",
            ),
            (
                f"{CID}-7:symbolic-pdms-sorption-free-fraction",
                "1 / (1 / f_u + K_pdms * r_V)",
                "f_u / (1 + K_pdms * r_V)",
            ),
        ],
        (
            f"{CID}-4:graph-wall-shear-vs-channel-height",
            f"{CID}-7:graph-pdms-free-fraction-vs-partition-coeff",
        ),
    )
