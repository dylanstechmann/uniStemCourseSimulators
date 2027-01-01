"""Structural Design & Site Civil Systems 0.2.0 package validation, provenance, CSV & independent recalculations."""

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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/structural-design-site-systems"
CID = "structural-design-site-systems"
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

G_ACC = 9.81
E_STEEL_MPA = 200000.0
GAMMA_W_KN_M3 = 9.81


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_facility_candidate(row: dict[str, str]) -> dict[str, float]:
    as_mm2 = float(row["rc_as_mm2"])
    fy_rc = float(row["rc_fy_mpa"])
    fc_rc = float(row["rc_fc_mpa"])
    b_mm = float(row["rc_b_mm"])
    d_mm = float(row["rc_d_mm"])
    mu_knm = float(row["rc_mu_knm"])
    a_mm = (as_mm2 * fy_rc) / (0.85 * fc_rc * b_mm)
    phi_mn = 0.90 * as_mm2 * fy_rc * (d_mm - 0.5 * a_mm) * 1.0e-6
    rc_dcr = mu_knm / phi_mn

    fy_st = float(row["st_fy_mpa"])
    ag_mm2 = float(row["st_ag_mm2"])
    kl_r = float(row["st_kl_r"])
    pu_kn = float(row["st_pu_kn"])
    fe_mpa = (math.pi**2) * E_STEEL_MPA / (kl_r**2)
    lim_klr = 4.71 * math.sqrt(E_STEEL_MPA / fy_st)
    fcr_mpa = (0.658 ** (fy_st / fe_mpa)) * fy_st if kl_r <= lim_klr else 0.877 * fe_mpa
    phi_pn = 0.90 * fcr_mpa * ag_mm2 * 1.0e-3
    st_dcr = pu_kn / phi_pn

    width_b = float(row["ft_b_m"])
    depth_df = float(row["ft_df_m"])
    c_p = float(row["soil_c_kpa"])
    nc = float(row["soil_nc"])
    nq = float(row["soil_nq"])
    ngamma = float(row["soil_ngamma"])
    gamma_s = float(row["soil_gamma_kn_m3"])
    p_serv = float(row["ft_pserv_kn"])
    qu_kpa = 1.3 * c_p * nc + (gamma_s * depth_df) * nq + 0.4 * gamma_s * width_b * ngamma
    bearing_fs = qu_kpa / (p_serv / (width_b**2))

    h0_m = float(row["clay_h0_m"])
    e0 = float(row["clay_e0"])
    cc = float(row["clay_cc"])
    sv0 = float(row["clay_sv0_kpa"])
    dsv = float(row["clay_dsv_kpa"])
    settlement_mm = (h0_m * 1000.0 / (1.0 + e0)) * cc * math.log10((sv0 + dsv) / sv0)

    q_post = (
        float(row["site_c_post"]) * float(row["rain_i_mm_h"]) * float(row["site_area_ha"])
    ) / 360.0
    q_out = q_post * (1.0 - float(row["det_eta"]))
    outflow_ratio = q_out / float(row["q_allow_m3_s"])

    return {
        "rc_dcr": rc_dcr,
        "st_dcr": st_dcr,
        "bearing_fs": bearing_fs,
        "settlement_mm": settlement_mm,
        "outflow_ratio": outflow_ratio,
        "q_out": q_out,
    }


def eval_sg_bearing_qu(row: dict[str, str]) -> float:
    return (
        1.3 * float(row["soil_cohesion_kpa"]) * float(row["nc_factor"])
        + float(row["soil_unit_weight_kn_m3"]) * float(row["embedment_df_m"]) * float(row["nq_factor"])
        + 0.4
        * float(row["soil_unit_weight_kn_m3"])
        * float(row["footing_width_m"])
        * float(row["ngamma_factor"])
    )


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-geotech-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/facility-structural-site-rehearsal.csv")}

    # L1
    mu1 = max(1.4 * 120.0, 1.2 * 120.0 + 1.6 * 165.0 + 0.5 * 40.0, 1.2 * 120.0 + 95.0 + 0.5 * 165.0)
    f3_1 = (2400.0 * 12.0 / (3000.0 * 4.0 + 3000.0 * 8.0 + 2400.0 * 12.0)) * (0.085 * 8400.0)
    beta1 = (540.0 - 315.0) / math.hypot(52.0, 41.0)

    # L2
    rb2 = (3.0 / 8.0) * 18.0 * 6.0 + (5.0 / 16.0) * 60.0
    mba2 = 72.0 + (4.0 / 7.0) * 36.0
    rb2_settle = (3.0 / 8.0) * 22.0 * 6.0 - 3.0 * 22500.0 * 0.015 / (6.0**3)

    # L3
    a3 = (2000.0 * 420.0) / (0.85 * 30.0 * 350.0)
    phi_mn3 = 0.90 * 2000.0 * 420.0 * (520.0 - 0.5 * a3) * 1.0e-6
    vc3 = 0.17 * math.sqrt(30.0) * 350.0 * 520.0 * 1.0e-3
    s3 = (142.0 * 420.0 * 520.0) / ((280.0 / 0.75 - vc3) * 1000.0)
    a3_tr = (3200.0 * 420.0) / (0.85 * 28.0 * 300.0)
    c3_tr = a3_tr / 0.85
    eps_t3 = 0.003 * (460.0 - c3_tr) / c3_tr
    eps_ty3 = 420.0 / E_STEEL_MPA
    phi3_tr = 0.65 + 0.25 * (eps_t3 - eps_ty3) / (0.005 - eps_ty3)
    phi_mn3_tr = phi3_tr * 3200.0 * 420.0 * (460.0 - 0.5 * a3_tr) * 1.0e-6

    # L4
    fe4 = (math.pi**2) * E_STEEL_MPA / (72.0**2)
    fcr4 = (0.658 ** (345.0 / fe4)) * 345.0
    phi_pn4 = 0.90 * fcr4 * 9200.0 * 1.0e-3
    lw4 = (540.0 * 1000.0) / (0.75 * 0.60 * 480.0 * 0.707 * 8.0)
    ip4 = 4.0 * (60.0**2 + 80.0**2)
    rmax4 = math.hypot(120.0 / 4.0 + (120.0 * 250.0) * 60.0 / ip4, (120.0 * 250.0) * 80.0 / ip4)

    # L5
    lb5 = math.sqrt(6.0**2 + 4.0**2)
    delta5 = (360.0 * 1000.0 * lb5 * 1000.0) / (E_STEEL_MPA * 3200.0 * ((6.0 / lb5) ** 2))
    tchord5 = (18.0 * (36.0**2) / 8.0) / 15.0
    kmf5 = 4.0 * 12.0 * E_STEEL_MPA * 1.80e8 / (4200.0**3) / 1000.0
    d1_5 = 280.0 / kmf5
    d2_5 = d1_5 / (1.0 - (9600.0 * d1_5) / (280.0 * 4200.0))

    # L6
    gam_p6 = 19.2 - GAMMA_W_KN_M3
    qu6 = 1.3 * 15.0 * 25.13 + (17.5 * 1.20) * 12.72 + 0.4 * gam_p6 * 2.60 * 9.70
    qall6 = (qu6 / 3.0) * (2.60**2)
    dh6 = (4000.0 / 1.90) * (0.045 * math.log10(130.0 / 100.0) + 0.30 * math.log10(170.0 / 130.0))
    dsig6_b = 160.0 * (1.0 - (1.0 + (3.0 / 4.0) ** 2) ** (-1.5))
    dh6_bouss = (3000.0 / 1.85) * 0.28 * math.log10((90.0 + dsig6_b) / 90.0)

    # L7
    ka7 = math.tan(math.radians(45.0 - 16.0)) ** 2
    sh0_7 = ka7 * 15.0
    sh3_7 = ka7 * (15.0 + 18.0 * 3.0)
    sh5_7 = ka7 * (15.0 + 18.0 * 3.0 + (20.0 - GAMMA_W_KN_M3) * 2.0)
    pa7 = 0.5 * (sh0_7 + sh3_7) * 3.0 + 0.5 * (sh3_7 + sh5_7) * 2.0 + 0.5 * GAMMA_W_KN_M3 * 4.0
    b7, p7 = math.radians(24.0), math.radians(28.0)
    fs_slope7 = (
        6.0 + (19.6 - GAMMA_W_KN_M3) * 2.80 * (math.cos(b7) ** 2) * math.tan(p7)
    ) / (19.6 * 2.80 * math.sin(b7) * math.cos(b7))
    tanp7 = math.tan(math.radians(28.0))
    slices7 = [(4.0, 220.0, math.radians(15.0), 12.0), (4.0, 340.0, math.radians(35.0), 18.0)]
    denom7 = sum(w_i * math.sin(a_i) for _, w_i, a_i, _ in slices7)
    fs7_bishop = 1.10
    for _ in range(50):
        fs7_bishop = sum(
            (10.0 * b_i + (w_i - u_i * b_i) * tanp7)
            / (math.cos(a_i) + math.sin(a_i) * tanp7 / fs7_bishop)
            for b_i, w_i, a_i, u_i in slices7
        ) / denom7

    # L8
    qp8 = ((0.85 * 1.40 + 0.35 * 2.20 + 0.65 * 0.90) / 4.50) * 90.0 * 4.50 / 360.0
    s_scs8 = 25400.0 / 80.0 - 254.0
    ia8 = 0.2 * s_scs8
    vr8 = (((110.0 - ia8) ** 2) / (110.0 - ia8 + s_scs8) / 1000.0) * 45000.0
    ie8 = 72.0 / (1000.0 * 3600.0)
    tc8_min = ((60.0**0.6) * (0.040**0.6) / ((ie8**0.4) * (0.015**0.3))) / 60.0

    # L9
    rhs9 = 0.40 + 0.85 + (2.0 * 420.0 / 600.0 - 0.30)
    a_ch9 = (1.80 + 2.0 * 0.90) * 0.90
    p_ch9 = 1.80 + 2.0 * 0.90 * math.sqrt(5.0)
    q_ch9 = (1.0 / 0.025) * a_ch9 * ((a_ch9 / p_ch9) ** (2.0 / 3.0)) * math.sqrt(0.0040)
    a9_gvf = 2.50 * 1.40
    rh9_gvf = a9_gvf / (2.50 + 2.0 * 1.40)
    fr2_9 = ((4.20 / a9_gvf) ** 2) / (G_ACC * 1.40)
    sf9_gvf = (0.018**2) * (4.20**2) / ((a9_gvf**2) * (rh9_gvf ** (4.0 / 3.0)))
    dy9_mm = ((0.0040 - sf9_gvf) / (1.0 - fr2_9)) * 50.0 * 1000.0

    # L10
    q_seep10 = 4.5e-5 * 5.20 * (4.0 / 10.0) * 40.0 * 1000.0
    fs_pipe10 = ((2.68 - 1.0) / 1.68) / (5.20 / (10.0 * 1.80))
    hmax10 = math.sqrt(0.60**2 + 3.00e-6 * (24.0**2) / (4.0 * 1.20e-4))

    # L11
    r3_11 = (65.0 / 110.0) ** 3
    ie11 = r3_11 * 4500.0 + (1.0 - r3_11) * 1800.0
    dtot11 = 9.50 * (1.0 + 2.0 / (1.0 + 50.0 * 0.008)) + 3.50
    fn11 = (math.pi / (2.0 * (9.00**2))) * math.sqrt(7.20e7 / 1200.0)

    # L12
    fs_up12 = (6100.0 + 12.0 * 280.0) / (GAMMA_W_KN_M3 * 3.20 * 216.0)
    r1_12 = 620.0 * 6.00 / 5.40
    fd12 = 0.5 * 1.80 * 1000.0 * (1.40 * 3.50) * (3.20**2) / 1000.0

    # L13
    sg02, sg06 = traces["SG02"], traces["SG06"]
    sg02_fs = eval_sg_bearing_qu(sg02) / float(sg02["applied_stress_kpa"])
    sg06_dh = (
        (float(sg06["clay_thickness_m"]) * 1000.0 / (1.0 + float(sg06["e0"])))
        * float(sg06["cc"])
        * math.log10((float(sg06["sigma_v0_kpa"]) + float(sg06["delta_sigma_kpa"])) / float(sg06["sigma_v0_kpa"]))
    )

    # L14
    dsv14 = 2400.0 / ((3.00 + 3.00) ** 2)
    dh14 = (3200.0 / 1.85) * 0.25 * math.log10((110.0 + dsv14) / 110.0)
    vdet14 = ((68.0 - 36.0) / 1000.0) * 24000.0

    # L15 (project guide)
    r1m = eval_facility_candidate(reh["R_FAC_1"])

    # L16
    mu16 = (1.2 * 16.0 + 1.6 * 12.0) * (7.00**2) / 8.0
    a16 = (1500.0 * 420.0) / (0.85 * 30.0 * 300.0)
    rc_dcr16 = mu16 / (0.90 * 1500.0 * 420.0 * (500.0 - 0.5 * a16) * 1.0e-6)
    fssl16 = (170.0 * 0.50) / (0.5 * 0.307 * 19.0 * 16.0)

    # L17
    c2_17 = round((834.28 - (18.0 * 23.18 + 0.4 * 18.0 * 2.0 * 22.02)) / (1.3 * 35.49), 2)
    qu_g1_b5 = 1.3 * 20.0 * 20.72 + 18.0 * 10.66 + 0.4 * 18.0 * 5.00 * 7.20
    qu_g2_b5 = 1.3 * c2_17 * 35.49 + 18.0 * 23.18 + 0.4 * 18.0 * 5.00 * 22.02

    return {
        f"{CID}-1:lrfd-governing-demand": (mu1, "kN*m"),
        f"{CID}-1:elf-top-story-force": (f3_1, "kN"),
        f"{CID}-1:fosm-reliability-index": (beta1, ""),
        f"{CID}-2:virtual-work-propped-reaction": (rb2, "kN"),
        f"{CID}-2:moment-distribution-interior": (mba2, "kN*m"),
        f"{CID}-2:flexibility-propped-settlement": (rb2_settle, "kN"),
        f"{CID}-3:rc-whitney-phi-mn": (phi_mn3, "kN*m"),
        f"{CID}-3:rc-stirrup-spacing": (s3, "mm"),
        f"{CID}-3:transition-zone-phi-mn": (phi_mn3_tr, "kN*m"),
        f"{CID}-4:steel-column-phi-pn": (phi_pn4, "kN"),
        f"{CID}-4:fillet-weld-length": (lw4, "mm"),
        f"{CID}-4:eccentric-bolt-group-max-force": (rmax4, "kN"),
        f"{CID}-5:braced-frame-drift": (delta5, "mm"),
        f"{CID}-5:diaphragm-chord-force": (tchord5, "kN"),
        f"{CID}-5:pdelta-amplified-drift": (d2_5, "mm"),
        f"{CID}-6:footing-allowable-bearing": (qall6, "kN"),
        f"{CID}-6:consolidation-settlement-mm": (dh6, "mm"),
        f"{CID}-6:boussinesq-clay-settlement": (dh6_bouss, "mm"),
        f"{CID}-7:rankine-total-thrust": (pa7, "kN/m"),
        f"{CID}-7:infinite-slope-fs": (fs_slope7, ""),
        f"{CID}-7:bishop-two-slice-fs": (fs7_bishop, ""),
        f"{CID}-8:rational-peak-discharge": (qp8, "m^3/s"),
        f"{CID}-8:scs-runoff-volume": (vr8, "m^3"),
        f"{CID}-8:kinematic-sheet-flow-tc": (tc8_min, "min"),
        f"{CID}-9:modified-puls-rhs": (rhs9, "m^3/s"),
        f"{CID}-9:manning-trapezoidal-flow": (q_ch9, "m^3/s"),
        f"{CID}-9:gvf-backwater-depth-rise": (dy9_mm, "mm"),
        f"{CID}-10:flownet-seepage-rate": (q_seep10, "L/s"),
        f"{CID}-10:piping-safety-factor": (fs_pipe10, ""),
        f"{CID}-10:dupuit-underdrain-midspan-head": (hmax10, "m"),
        f"{CID}-11:branson-effective-inertia": (ie11, ""),
        f"{CID}-11:long-term-deflection-mm": (dtot11, "mm"),
        f"{CID}-11:floor-natural-frequency-hz": (fn11, "Hz"),
        f"{CID}-12:hydrostatic-uplift-fs": (fs_up12, ""),
        f"{CID}-12:strap-footing-reaction": (r1_12, "kN"),
        f"{CID}-12:hydrodynamic-flood-drag-force": (fd12, "kN"),
        f"{CID}-13:sg02-bearing-fs": (sg02_fs, ""),
        f"{CID}-13:sg06-settlement-mm": (sg06_dh, "mm"),
        f"{CID}-14:coupled-footing-settlement": (dh14, "mm"),
        f"{CID}-14:coupled-detention-volume": (vdet14, "m^3"),
        f"{CID}-project-guide:rehearsal-r1-rc-dcr": (r1m["rc_dcr"], ""),
        f"{CID}-project-guide:rehearsal-r1-settlement": (r1m["settlement_mm"], "mm"),
        f"{CID}-15:synth-rc-dcr": (rc_dcr16, ""),
        f"{CID}-15:synth-wall-sliding-fs": (fssl16, ""),
        f"{CID}-16:discrim-b1-qu": (qu_g1_b5, ""),
        f"{CID}-16:discrim-delta-qu": (abs(qu_g2_b5 - qu_g1_b5), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-geotech-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/facility-structural-site-rehearsal.csv")}

    a3v = (2400.0 * 420.0) / (0.85 * 35.0 * 400.0)
    fe4v = (math.pi**2) * E_STEEL_MPA / (135.0**2)
    lb5v = math.sqrt(8.0**2 + 4.0**2)
    qu6v = 1.3 * 15.0 * 25.13 + (17.5 * 1.50) * 12.72 + 0.4 * (19.2 - GAMMA_W_KN_M3) * 3.00 * 9.70
    ka7v = math.tan(math.radians(30.0)) ** 2
    r3_11v = (70.0 / 105.0) ** 3
    sg06 = traces["SG06"]
    r2m = eval_facility_candidate(reh["R_FAC_2"])
    a16 = (1500.0 * 420.0) / (0.85 * 30.0 * 300.0)
    phimn16 = 0.90 * 1500.0 * 420.0 * (500.0 - 0.5 * a16) * 1.0e-6

    return {
        (f"{CID}-1:lrfd-governing-demand", "lrfd-02"): (
            max(1.4 * 140.0, 1.2 * 140.0 + 1.6 * 180.0 + 0.5 * 30.0, 1.2 * 140.0 + 110.0 + 0.5 * 180.0),
            "kN*m",
        ),
        (f"{CID}-2:virtual-work-propped-reaction", "indet-02"): (
            (3.0 / 8.0) * 24.0 * 8.0 + (5.0 / 16.0) * 80.0,
            "kN",
        ),
        (f"{CID}-3:rc-whitney-phi-mn", "rc-02"): (
            0.90 * 2400.0 * 420.0 * (560.0 - 0.5 * a3v) * 1.0e-6,
            "kN*m",
        ),
        (f"{CID}-4:steel-column-phi-pn", "steel-02"): (
            0.90 * (0.877 * fe4v) * 9200.0 * 1.0e-3,
            "kN",
        ),
        (f"{CID}-5:braced-frame-drift", "lat-02"): (
            (420.0 * 1000.0 * lb5v * 1000.0) / (E_STEEL_MPA * 3600.0 * ((8.0 / lb5v) ** 2)),
            "mm",
        ),
        (f"{CID}-6:footing-allowable-bearing", "geo-02"): ((qu6v / 3.0) * (3.00**2), "kN"),
        (f"{CID}-7:rankine-total-thrust", "ret-02"): (
            ka7v * 12.0 * 4.50 + 0.5 * ka7v * 18.5 * (4.50**2),
            "kN/m",
        ),
        (f"{CID}-8:rational-peak-discharge", "hydro-02"): (
            (0.90 * 1.80 + 0.30 * 2.00 + 0.60 * 1.20) * 105.0 / 360.0,
            "m^3/s",
        ),
        (f"{CID}-9:modified-puls-rhs", "det-02"): (
            0.50 + 1.10 + (2.0 * 540.0 / 600.0 - 0.40),
            "m^3/s",
        ),
        (f"{CID}-10:flownet-seepage-rate", "seep-02"): (
            6.0e-5 * 4.80 * (5.0 / 12.0) * 35.0 * 1000.0,
            "L/s",
        ),
        (f"{CID}-11:branson-effective-inertia", "serv-02"): (
            r3_11v * 5200.0 + (1.0 - r3_11v) * 2100.0,
            "",
        ),
        (f"{CID}-12:hydrostatic-uplift-fs", "uplift-02"): (
            (6100.0 + 16.0 * 280.0) / (GAMMA_W_KN_M3 * 3.80 * 216.0),
            "",
        ),
        (f"{CID}-13:sg02-bearing-fs", "lab-02"): (
            eval_sg_bearing_qu(sg06) / float(sg06["applied_stress_kpa"]),
            "",
        ),
        (f"{CID}-14:coupled-footing-settlement", "coup-02"): (
            (3200.0 / 1.85) * 0.25 * math.log10((110.0 + 2400.0 / 49.0) / 110.0),
            "mm",
        ),
        (f"{CID}-project-guide:rehearsal-r1-rc-dcr", "reh-02"): (r2m["rc_dcr"], ""),
        (f"{CID}-15:synth-rc-dcr", "synth-02"): (
            ((1.2 * 18.0 + 1.6 * 14.0) * (7.00**2) / 8.0) / phimn16,
            "",
        ),
        (f"{CID}-16:discrim-b1-qu", "discrim-02"): (
            1.3 * 20.0 * 20.72 + 18.0 * 10.66 + 0.4 * 18.0 * 4.00 * 7.20,
            "",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/structural-geotech-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/facility-structural-site-rehearsal.csv")}

    mot1 = (((3000.0 * 4.0) * 4.0 + (3000.0 * 8.0) * 8.0 + (2400.0 * 12.0) * 12.0) / 64800.0) * (0.085 * 8400.0)
    a3 = (2000.0 * 420.0) / (0.85 * 30.0 * 350.0)
    c3 = a3 / 0.85
    lb5 = math.sqrt(6.0**2 + 4.0**2)
    delta5 = (360.0 * 1000.0 * lb5 * 1000.0) / (E_STEEL_MPA * 3200.0 * ((6.0 / lb5) ** 2))
    ka7 = math.tan(math.radians(30.0)) ** 2
    pa7_di = 0.5 * ka7 * 18.5 * (4.80**2)
    s_scs8 = 25400.0 / 80.0 - 254.0
    a_ch9 = (1.80 + 2.0 * 0.90) * 0.90
    p_ch9 = 1.80 + 2.0 * 0.90 * math.sqrt(5.0)
    q_ch9 = (1.0 / 0.025) * a_ch9 * ((a_ch9 / p_ch9) ** (2.0 / 3.0)) * math.sqrt(0.0040)
    rd12 = 1.0 - 0.00765 * 6.00
    uw12 = GAMMA_W_KN_M3 * 3.20 * 216.0

    sg01, sg03, sg04 = traces["SG01"], traces["SG03"], traces["SG04"]
    sg01_pa = 0.5 * float(sg01["ka_coeff"]) * float(sg01["backfill_gamma_kn_m3"]) * (float(sg01["wall_height_m"]) ** 2)
    sg03_qp = float(sg03["runoff_coeff"]) * float(sg03["rain_intensity_mm_h"]) * float(sg03["drainage_area_ha"]) / 360.0
    sg04_uz = math.sqrt(4.0 * float(sg04["time_factor_tv"]) / math.pi)

    a14 = (2200.0 * 420.0) / (0.85 * 30.0 * 350.0)
    fe14 = (math.pi**2) * E_STEEL_MPA / (65.0**2)
    fcr14 = (0.658 ** (345.0 / fe14)) * 345.0
    r1m = eval_facility_candidate(reh["R_FAC_1"])
    r2m = eval_facility_candidate(reh["R_FAC_2"])

    qu16 = 1.3 * 15.0 * 25.13 + 18.0 * 1.20 * 12.72 + 0.4 * 18.0 * 3.00 * 9.70
    s16 = 25400.0 / 75.0 - 254.0
    ia16 = 0.2 * s16
    c2_17 = round((834.28 - (18.0 * 23.18 + 0.4 * 18.0 * 2.0 * 22.02)) / (1.3 * 35.49), 2)

    return {
        f"{CID}-1:load-combo-elf-table": {
            "l_red": 4.0 * max(0.50, 0.25 + 4.57 / math.sqrt(2.0 * 64.0)),
            "t_net": 0.6 * 180.0 - 0.6 * 110.0,
            "m_ot": mot1,
            "uplift_rule": "0",
        },
        f"{CID}-2:influence-frame-table": {
            "ra_truck": 100.0 * 0.8 + 80.0 * 0.5,
            "portal_m": (120.0 / 2.0) * (4.5 / 2.0),
            "fem_val": 24.0 * 36.0 / 12.0,
            "mb_rule": "0",
        },
        f"{CID}-3:rc-ductility-shear-table": {
            "a_mm": a3,
            "eps_t": 0.003 * (520.0 - c3) / c3,
            "vc_kn": 0.17 * math.sqrt(30.0) * 350.0 * 520.0 * 1.0e-3,
            "ductility_class": "0",
        },
        f"{CID}-4:steel-tension-bolt-table": {
            "phi_ty": 0.90 * 345.0 * 5400.0 * 1.0e-3,
            "phi_tr": 0.75 * 450.0 * 0.85 * 4300.0 * 1.0e-3,
            "phi_bolt": 0.75 * 2.0 * 372.0 * 314.0 * 1.0e-3,
            "tens_gov": "0",
        },
        f"{CID}-5:lateral-hierarchy-table": {
            "nb_kn": 360.0 / (6.0 / lb5),
            "scwb_ratio": (2.0 * 520.0) / (2.0 * 390.0),
            "drift_rad": delta5 / 4000.0,
            "scwb_check": "0",
        },
        f"{CID}-6:bearing-time-table": {
            "qbar_kpa": 17.5 * 1.20,
            "qmax_kpa": (1500.0 / (2.60**2)) * (1.0 + 6.0 * (195.0 / 1500.0) / 2.60),
            "t50_days": (0.197 * 4.0 / 2.50) * 365.0,
            "drain_rule": "0",
        },
        f"{CID}-7:wall-stability-table": {
            "ka_val": ka7,
            "fs_ot": (240.0 * 1.85) / (pa7_di * (4.80 / 3.0)),
            "fs_sl": (240.0 * 0.50) / pa7_di,
            "wall_diag": "0",
        },
        f"{CID}-8:grading-hydrology-table": {
            "vbank": 18000.0 / 0.90,
            "scs_s": s_scs8,
            "scs_ia": 0.2 * s_scs8,
            "hydro_check": "0",
        },
        f"{CID}-9:outlet-channel-table": {
            "q_orf": 0.62 * 0.12 * math.sqrt(2.0 * G_ACC * 1.40),
            "q_weir": 1.70 * 2.50 * (0.35**1.5),
            "froude": (q_ch9 / a_ch9) / math.sqrt(G_ACC * (a_ch9 / 5.40)),
            "flow_regime": "0",
        },
        f"{CID}-10:filter-trench-table": {
            "d15_max": 5.0 * 0.42,
            "d15_min": 5.0 * 0.060,
            "strut_kn": 0.5 * (0.65 * 0.333 * 18.8 * 4.50) * 4.50 * 3.00,
            "filter_diag": "0",
        },
        f"{CID}-11:monitoring-settlement-table": {
            "s_inf": 4.0 + 1.0 / 0.032,
            "uz_pct": (1.0 - 21.0 / 60.0) * 100.0,
            "inc_mm": 1500.0 * (0.0012 + 0.0028 + 0.0036 + 0.0024),
            "mon_rule": "0",
        },
        f"{CID}-12:seismic-csr-uplift-table": {
            "rd_val": rd12,
            "csr_val": 0.65 * 0.24 * (114.0 / 74.8) * rd12,
            "tbal_m": (1.25 * uw12 - 6100.0) / (23.5 * 216.0),
            "ssi_rule": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "sg01_pa": sg01_pa,
            "sg03_qp": sg03_qp,
            "sg04_uz": sg04_uz,
            "sg04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "rc_dcr": 360.0 / (0.90 * 2200.0 * 420.0 * (530.0 - 0.5 * a14) * 1.0e-6),
            "st_dcr": 1600.0 / (0.90 * fcr14 * 8000.0 * 1.0e-3),
            "bear_fs": 1080.0 / (2400.0 / 9.0),
            "lever_diag": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_st_dcr": r1m["st_dcr"],
            "r2_bear_fs": r2m["bearing_fs"],
            "r1_rout": r1m["outflow_ratio"],
            "r2_settle": r2m["settlement_mm"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "klr_lim": 4.71 * math.sqrt(E_STEEL_MPA / 345.0),
            "fsb_val": qu16 / (2200.0 / 9.0),
            "qd_mm": ((100.0 - ia16) ** 2) / (100.0 - ia16 + s16),
            "asym_rule": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "qu_g2_b5": 1.3 * c2_17 * 35.49 + 18.0 * 23.18 + 0.4 * 18.0 * 5.00 * 22.02,
            "slope_g1": 0.4 * 18.0 * 7.20,
            "slope_g2": 0.4 * 18.0 * 22.02,
            "probe_choice": "0",
        },
    }


def test_structural_design_site_systems_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "statics",
        "mechanics-of-materials",
        "construction-engineering",
        "fluid-mechanics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "materials-science",
        "agriculture-construction-habitats",
    ]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 119 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert sum(1 for q in BANK.values() if q["type"] == "numeric") == 46
    assert sum(1 for q in BANK.values() if q["type"] == "data_interpretation") == 17
    assert sum(1 for q in BANK.values() if q["type"] == "single_choice") == 34
    assert sum(1 for q in BANK.values() if q["type"] == "multiple_select") == 17
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    assert not list((COURSE / "assessment-specs").glob("*-candidate.json"))

    expected_sources = {
        f"{CID}-ref-mit-1-050",
        f"{CID}-ref-mit-1-050-notes",
        f"{CID}-ref-mit-1-051",
        f"{CID}-ref-mit-1-051-notes",
        f"{CID}-ref-mit-1-054",
        f"{CID}-ref-mit-1-054-notes",
        f"{CID}-ref-mit-1-361",
        f"{CID}-ref-mit-1-361-notes",
        f"{CID}-ref-mit-1-364",
        f"{CID}-ref-mit-1-72-notes",
        f"{CID}-ref-libretexts-structural",
        f"{CID}-ref-usgs-runoff",
        f"{CID}-ref-nist-structures",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources
    if expected_sources <= set(REGISTRY):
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
    for term in ("unreviewed", "formative-only", "pe ", "permit", "osha", "fema"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"pe stamp granted|permit approved|osha certified)\b",
        re.IGNORECASE,
    )
    ctrl_re = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not ctrl_re.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


def test_structural_design_site_systems_numeric_completeness():
    expected = expected_numeric_map()
    actual = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected) == actual


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_structural_design_site_systems_numeric_items_recompute_and_grade(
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
def test_structural_design_site_systems_variant_items_recompute_and_grade(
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
def test_structural_design_site_systems_data_interpretation_items_recompute_and_grade(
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


def test_structural_design_site_systems_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == len(set(item["options"])) == 4
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == len(set(item["options"]))
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_structural_design_site_systems_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/structural-geotech-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["campaign_series"] for r in traces} == {"north-wing", "south-wing"}

    for row in traces:
        uz_pred = math.sqrt(4.0 * float(row["time_factor_tv"]) / math.pi)
        if row["evidence_status"] == "pore-pressure-lag-mismatch":
            assert abs(float(row["measured_pore_dissipation_ratio"]) - uz_pred) > 0.20
        else:
            assert float(row["measured_pore_dissipation_ratio"]) == pytest.approx(uz_pred, abs=0.002)

    sg05 = next(r for r in traces if r["record_id"] == "SG05")
    assert sg05["measured_inclinometer_mm"] == ""
    assert sg05["evidence_status"] == "inclinometer-channel-unrecorded"

    for row in load_csv("assignments/facility-structural-site-rehearsal.csv"):
        m = eval_facility_candidate(row)
        passes = (
            m["rc_dcr"] <= 1.000
            and m["st_dcr"] <= 1.000
            and m["bearing_fs"] >= 3.00
            and m["settlement_mm"] <= 25.0
            and m["outflow_ratio"] <= 1.000
        )
        assert passes is (row["candidate_id"] == "R_FAC_1")

    project_passing = []
    for row in load_csv("assessment-specs/facility-structural-site-candidates.csv"):
        m = eval_facility_candidate(row)
        passes = (
            m["rc_dcr"] <= 1.000
            and m["st_dcr"] <= 1.000
            and m["bearing_fs"] >= 3.00
            and m["settlement_mm"] <= 25.0
            and m["outflow_ratio"] <= 1.000
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_S1", "P_S4"]

    guide = (COURSE / "assignments/facility-structural-site-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_S1", "P_S2", "P_S3", "P_S4"):
        assert cid in guide
    assert "1.418" in guide
