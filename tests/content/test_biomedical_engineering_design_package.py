"""Biomedical Engineering Design 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/biomedical-engineering-design"
CID = "biomedical-engineering-design"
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

V_MAINS = 240.0
F_MAINS = 60.0
KB = 1.380649e-23
T_AMB = 300.0
RHO_T = 1050.0
W_B = 3600.0
SIGMA_U = 600.0
MU_0 = 4.0e-7 * math.pi
R_GAS = 8.314462618


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_instrument_candidate(row: dict[str, str]) -> dict[str, float]:
    ileak = 2.0 * math.pi * F_MAINS * V_MAINS * (float(row["iso_cap_pf"]) * 1.0e-12) * 1.0e6
    bn = 0.5 * math.pi * float(row["bw_hz"])
    sv = (float(row["en_nv_rthz"]) * 1.0e-9) ** 2 + 4.0 * KB * T_AMB * (float(row["rs_kohm"]) * 1.0e3)
    vn = math.sqrt(sv * bn) * 1.0e6
    dt = (RHO_T * float(row["sar_w_kg"])) / W_B
    nf = 1.0 / (
        (float(row["kf"]) * float(row["sigma_a_mpa"])) / float(row["sigma_e_mpa"])
        + float(row["sigma_m_mpa"]) / SIGMA_U
    )
    grr = 100.0 * float(row["sigma_grr"]) / math.hypot(float(row["sigma_part"]), float(row["sigma_grr"]))
    return {"ileak": ileak, "vn": vn, "dt": dt, "nf": nf, "grr": grr}


def eval_cmrr_eff(amp_db: float, dze_kohm: float, zin_mohm: float) -> float:
    inv = 10.0 ** (-amp_db / 20.0) + (dze_kohm * 1.0e3) / (zin_mohm * 1.0e6)
    return -20.0 * math.log10(inv)


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/verification-trace-records.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/biomedical-instrument-rehearsal.csv")}

    # L1
    rss1 = math.hypot(2.50 * 0.060, 1.80 * 0.050)
    z1 = (12.40 - 11.80) / math.hypot(0.150, 0.080)
    abbe1 = 40.0e3 * 25.0e-6
    corr_abbe1 = math.sqrt(1.20**2 + abbe1**2 + 2.0 * 0.50 * 1.20 * abbe1)

    # L2
    e_star2 = 1.0 / ((1.0 - 0.30**2) / 210e9 + (1.0 - 0.30**2) / 210e9)
    fn2 = 240.0 / (3.0 * math.sqrt(2.0))
    smax2 = (1.0 / math.pi) * ((6.0 * fn2 * e_star2**2) / (0.0050**2)) ** (1.0 / 3.0) / 1.0e6
    trq2 = (450.0 * 0.0040) / (2.0 * math.pi * 0.80) + 1.50e-4 * 120.0
    a_hertz2 = (3.0 * 60.0 * 0.0080 / (4.0 * 115.4e9)) ** (1.0 / 3.0)
    kn2 = (2.0 * 115.4e9 * a_hertz2) / 1.0e6

    # L3
    rc3, rt3, c03, d3, q03 = 5.0e-6, 50.0e-6, 0.150, 2.00e-9, 0.080
    c_rt3 = c03 + (q03 / (4.0 * d3)) * (rt3**2 - rc3**2) - (q03 * rt3**2 / (2.0 * d3)) * math.log(rt3 / rc3)
    da3 = (0.100 * (60.0e-6) ** 2) / (2.50e-9 * 0.120)
    c_ax3 = 0.200 - (math.pi * ((45.0e-6) ** 2 - (5.0e-6) ** 2) * 0.060 * 600.0e-6) / 2.00e-12

    # L4
    nt4, cr4 = 750.0 / 300.0, 300.0 / 500.0
    eps4 = (1.0 - math.exp(-nt4 * (1.0 - cr4))) / (1.0 - cr4 * math.exp(-nt4 * (1.0 - cr4)))
    cl4 = 300.0 * eps4
    dp4_kpa = (8.0 * 3.0e-3 * 0.250 * 5.00e-6) / (10000.0 * math.pi * (1.00e-4) ** 4) / 1000.0
    nt4_uf = 500.0 / 250.0
    kdiff4_uf = 250.0 * nt4_uf / (1.0 + nt4_uf)
    ktot4_uf = kdiff4_uf + 20.0 * 0.750 * (1.0 - kdiff4_uf / 250.0)

    # L5
    nf5 = 1.0 / ((1.40 * 100.0) / 300.0 + 180.0 / 900.0)
    seq5 = (1.30 * 110.0) / (1.0 - 180.0 / 900.0)
    nf_basq5 = 0.5 * (seq5 / 1200.0) ** (1.0 / -0.090)
    np5_kcyc = (
        ((0.250e-3) ** (-0.5) - (4.00e-3) ** (-0.5))
        / (1.00e-11 * 0.5 * (1.12 * 150.0 * math.sqrt(math.pi)) ** 3)
        / 1000.0
    )

    # L6
    f0_6 = 12.0 * 10.0 ** ((126.1 - 121.1) / 10.0)
    t_test6 = 1095.0 / (2.0 ** ((60.0 - 20.0) / 10.0))
    aaf_arrh6 = math.exp((65000.0 / R_GAS) * (1.0 / 298.15 - 1.0 / 328.15))

    # L7
    il7 = 2.0 * math.pi * 60.0 * 240.0 * 95.0e-12 * 1.0e6
    cmrr7 = eval_cmrr_eff(100.0, 4.0, 16.0)
    vdiff_drl7 = (1.20 / (1.0 + 79.0)) * (10.0 ** (-100.0 / 20.0) + 6.0e3 / 15.0e6) * 1.0e6

    # L8
    sv8 = (15.0e-9) ** 2 + 4.0 * KB * T_AMB * 30.0e3 + (0.30e-12 * 30.0e3) ** 2
    vn8 = math.sqrt(sv8 * 0.5 * math.pi * 250.0) * 1.0e6
    enob8 = (86.04 - 1.76) / 6.02
    bn8_f = 0.5 * math.pi * 100.0
    vn_tot8 = (
        math.sqrt(
            ((10.0e-9) ** 2 + 4.0 * KB * T_AMB * 10.0e3) * bn8_f
            + ((10.0e-9) ** 2) * 40.0 * math.log(bn8_f / 0.10)
        )
        * 1.0e6
    )

    # L9
    sar9 = (0.90 * 120.0**2) / (2.0 * 1050.0)
    dt9 = (1050.0 * 4.80) / 3600.0
    tau9 = (1050.0 * 3600.0) / 4200.0
    dt_trans9 = ((1050.0 * 6.00) / 4200.0) * (1.0 - math.exp(-600.0 / tau9))

    # L10
    rsys10 = 0.995 * (1.0 - (1.0 - 0.940) ** 2)
    ptop10 = (0.015 * 0.040) + 0.0050 - (0.015 * 0.040 * 0.0050)
    rw10 = math.exp(-((3000.0 / 10000.0) ** 2.0))
    r23_weib10 = 3.0 * (rw10**2) - 2.0 * (rw10**3)

    # L11
    cpk11 = min((5.20 - 5.04) / (3.0 * 0.040), (5.04 - 4.80) / (3.0 * 0.040))
    grr11 = 100.0 * math.hypot(0.060, 0.080) / math.sqrt(1.25**2 + 0.060**2 + 0.080**2)
    cpk_lcb11 = 1.400 - 1.6449 * math.sqrt(1.0 / (9.0 * 30.0) + (1.400**2) / (2.0 * 29.0))

    # L12
    sig12 = math.sqrt(0.020**2 + 0.015**2 + 0.025**2)
    n_samp12 = math.ceil(math.log(1.0 - 0.95) / math.log(0.95))
    oc_alpha12 = 100.0 * (1.0 - (1.0 - 0.010) ** 59)

    # L13
    bm02, bm03 = traces["BM02"], traces["BM03"]
    bm02_cmrr = eval_cmrr_eff(float(bm02["amp_cmrr_db"]), float(bm02["delta_ze_kohm"]), float(bm02["z_in_cm_mohm"]))
    bm03_grr = 100.0 * float(bm03["sigma_grr"]) / math.hypot(float(bm03["sigma_part"]), float(bm03["sigma_grr"]))

    # L14
    il14 = 2.0 * math.pi * F_MAINS * V_MAINS * 78.0e-12 * 1.0e6
    nf14 = 1.0 / ((1.35 * 66.0) / 220.0 + 90.0 / SIGMA_U)

    # L15
    r1m = eval_instrument_candidate(reh["R_BIO_1"])

    # L16
    nt16, cr16 = 600.0 / 250.0, 250.0 / 500.0
    eps16 = (1.0 - math.exp(-nt16 * (1.0 - cr16))) / (1.0 - cr16 * math.exp(-nt16 * (1.0 - cr16)))
    cl16 = 250.0 * eps16
    cmrr16 = eval_cmrr_eff(100.0, 3.0, 15.0)

    # L17
    c1_hi = eval_cmrr_eff(95.0, 10.0, 21.6879)
    c2_hi = eval_cmrr_eff(110.0, 10.0, 18.7200)

    return {
        f"{CID}-1:rss-error-budget": (rss1, "mL/min"),
        f"{CID}-1:design-margin-z": (z1, ""),
        f"{CID}-1:correlated-abbe-budget": (corr_abbe1, "um"),
        f"{CID}-2:hertz-contact-stress": (smax2, "MPa"),
        f"{CID}-2:leadscrew-torque-nm": (trq2, "N*m"),
        f"{CID}-2:hertz-contact-stiffness": (kn2, "N/um"),
        f"{CID}-3:krogh-outer-conc": (c_rt3, "mM"),
        f"{CID}-3:krogh-damkohler": (da3, ""),
        f"{CID}-3:krogh-axial-depletion": (c_ax3, "mM"),
        f"{CID}-4:dialyzer-clearance": (cl4, "mL/min"),
        f"{CID}-4:fiber-pressure-drop": (dp4_kpa, ""),
        f"{CID}-4:uf-coupled-clearance": (ktot4_uf, "mL/min"),
        f"{CID}-5:goodman-safety-factor": (nf5, ""),
        f"{CID}-5:basquin-cycles": (nf_basq5 / 1.0e6, ""),
        f"{CID}-5:paris-crack-life": (np5_kcyc, ""),
        f"{CID}-6:f0-lethality-min": (f0_6, "min"),
        f"{CID}-6:arrhenius-aging-days": (t_test6, ""),
        f"{CID}-6:arrhenius-exact-aaf": (aaf_arrh6, ""),
        f"{CID}-7:isolation-leakage-ua": (il7, "uA"),
        f"{CID}-7:effective-cmrr-db": (cmrr7, ""),
        f"{CID}-7:drl-residual-diff-uv": (vdiff_drl7, ""),
        f"{CID}-8:afe-rms-noise-uv": (vn8, ""),
        f"{CID}-8:adc-enob": (enob8, ""),
        f"{CID}-8:flicker-white-total-noise": (vn_tot8, ""),
        f"{CID}-9:sar-w-kg": (sar9, "W/kg"),
        f"{CID}-9:pennes-dt-ss": (dt9, "K"),
        f"{CID}-9:pennes-transient-temp-rise": (dt_trans9, "K"),
        f"{CID}-10:series-parallel-rel": (rsys10, ""),
        f"{CID}-10:fta-cutset-prob": (ptop10, ""),
        f"{CID}-10:weibull-wearout-reliability": (r23_weib10, ""),
        f"{CID}-11:cpk-index": (cpk11, ""),
        f"{CID}-11:gage-rr-pct": (grr11, ""),
        f"{CID}-11:cpk-lower-confidence-bound": (cpk_lcb11, ""),
        f"{CID}-12:rss-stack-sigma": (sig12, "mm"),
        f"{CID}-12:zero-failure-sample-n": (float(n_samp12), ""),
        f"{CID}-12:oc-curve-producer-risk": (oc_alpha12, "%"),
        f"{CID}-13:bm02-cmrr-eff": (bm02_cmrr, ""),
        f"{CID}-13:bm03-grr-pct": (bm03_grr, ""),
        f"{CID}-14:coupled-ileak-ua": (il14, "uA"),
        f"{CID}-14:coupled-goodman-nf": (nf14, ""),
        f"{CID}-project-guide:rehearsal-r1-ileak": (r1m["ileak"], "uA"),
        f"{CID}-project-guide:rehearsal-r1-nf": (r1m["nf"], ""),
        f"{CID}-15:synth-dialyzer-cl": (cl16, "mL/min"),
        f"{CID}-15:synth-cmrr-eff": (cmrr16, ""),
        f"{CID}-16:discrim-c1-cmrr": (c1_hi, ""),
        f"{CID}-16:discrim-delta-db": (abs(c1_hi - c2_hi), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/verification-trace-records.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/biomedical-instrument-rehearsal.csv")}

    e_star2 = 1.0 / ((1.0 - 0.30**2) / 210e9 + (1.0 - 0.30**2) / 210e9)
    fn2_v = 150.0 / (3.0 * math.sqrt(2.0))
    smax2_v = (1.0 / math.pi) * ((6.0 * fn2_v * e_star2**2) / (0.0080**2)) ** (1.0 / 3.0) / 1.0e6
    rc3v, rt3v, c03v, d3v, q03v = 4.0e-6, 40.0e-6, 0.140, 2.00e-9, 0.090
    c_rt3_v = c03v + (q03v / (4.0 * d3v)) * (rt3v**2 - rc3v**2) - (q03v * rt3v**2 / (2.0 * d3v)) * math.log(rt3v / rc3v)
    nt4v, cr4v = 480.0 / 240.0, 240.0 / 480.0
    eps4v = (1.0 - math.exp(-nt4v * (1.0 - cr4v))) / (1.0 - cr4v * math.exp(-nt4v * (1.0 - cr4v)))
    sv8v = (10.0e-9) ** 2 + 4.0 * KB * T_AMB * 20.0e3 + (0.20e-12 * 20.0e3) ** 2
    vn8v = math.sqrt(sv8v * 0.5 * math.pi * 400.0) * 1.0e6
    bm06 = traces["BM06"]
    bm06_cmrr = eval_cmrr_eff(float(bm06["amp_cmrr_db"]), float(bm06["delta_ze_kohm"]), float(bm06["z_in_cm_mohm"]))
    r2m = eval_instrument_candidate(reh["R_BIO_2"])
    nt16v, cr16v = 540.0 / 300.0, 300.0 / 600.0
    eps16v = (1.0 - math.exp(-nt16v * (1.0 - cr16v))) / (1.0 - cr16v * math.exp(-nt16v * (1.0 - cr16v)))

    return {
        (f"{CID}-1:rss-error-budget", "rss-02"): (math.hypot(3.00 * 0.050, 1.20 * 0.080), "mL/min"),
        (f"{CID}-2:hertz-contact-stress", "hertz-02"): (smax2_v, "MPa"),
        (f"{CID}-3:krogh-outer-conc", "krogh-02"): (c_rt3_v, "mM"),
        (f"{CID}-4:dialyzer-clearance", "dial-02"): (240.0 * eps4v, "mL/min"),
        (f"{CID}-5:goodman-safety-factor", "goodman-02"): (1.0 / ((1.25 * 120.0) / 300.0 + 135.0 / 900.0), ""),
        (f"{CID}-6:f0-lethality-min", "f0-02"): (15.0 * 10.0 ** ((123.1 - 121.1) / 10.0), "min"),
        (f"{CID}-7:isolation-leakage-ua", "leak-02"): (2.0 * math.pi * 50.0 * 240.0 * 120.0e-12 * 1.0e6, "uA"),
        (f"{CID}-8:afe-rms-noise-uv", "noise-02"): (vn8v, ""),
        (f"{CID}-9:sar-w-kg", "sar-02"): ((0.75 * 80.0**2) / (2.0 * 1050.0), "W/kg"),
        (f"{CID}-10:series-parallel-rel", "rel-02"): (0.985 * (1.0 - (1.0 - 0.920) ** 2), ""),
        (f"{CID}-11:cpk-index", "cpk-02"): (min((10.30 - 9.94) / (3.0 * 0.050), (9.94 - 9.70) / (3.0 * 0.050)), ""),
        (f"{CID}-12:rss-stack-sigma", "stack-02"): (math.sqrt(0.030**2 + 0.040**2 + 0.020**2), "mm"),
        (f"{CID}-13:bm02-cmrr-eff", "bm06-cmrr-eff"): (bm06_cmrr, ""),
        (f"{CID}-14:coupled-ileak-ua", "coupled-02"): (2.0 * math.pi * F_MAINS * V_MAINS * 92.0e-12 * 1.0e6, "uA"),
        (f"{CID}-project-guide:rehearsal-r1-ileak", "r2-ileak"): (r2m["ileak"], "uA"),
        (f"{CID}-15:synth-dialyzer-cl", "synth-cl-02"): (300.0 * eps16v, "mL/min"),
        (f"{CID}-16:discrim-c1-cmrr", "discrim-02"): (eval_cmrr_eff(95.0, 5.0, 21.6879), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/verification-trace-records.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/biomedical-instrument-rehearsal.csv")}

    e_star2 = 1.0 / ((1.0 - 0.30**2) / 210e9 + (1.0 - 0.30**2) / 210e9)
    fn2d = 300.0 / (3.0 * math.sqrt(2.0))
    delta2_um = ((9.0 * fn2d**2) / (16.0 * 0.0060 * e_star2**2)) ** (1.0 / 3.0) * 1.0e6
    rc3d, rt3d, d3d, q03d = 4.0e-6, 40.0e-6, 2.00e-9, 0.080
    dc3d = (q03d * rt3d**2 / (4.0 * d3d)) * (2.0 * math.log(rt3d / rc3d) - 1.0 + (rc3d / rt3d) ** 2)
    j3d = q03d * (rt3d**2 - rc3d**2) / (2.0 * rc3d)
    mn_post6 = 1.0 / (1.0 / 80.0 + 1.50e-4 * 50.0)
    v_err7_uv = (10.0 ** (-110.0 / 20.0) + 8.0e3 / 20.0e6) * 1.0e6
    lsb8_uv = (4.096 / (200.0 * (2**16))) * 1.0e6
    lamb9_mm = math.sqrt(0.54 / 3600.0) * 1000.0
    delta9_mm = (1.0 / math.sqrt(math.pi * 200.0e6 * MU_0 * 0.80)) * 1000.0
    omega9 = 1.0e40 * math.exp(-2.80e5 / (R_GAS * 318.15)) * 120.0
    mttf10 = 1.0 / 50.0e-6
    pfail10 = 1.0 - math.exp(-50.0e-6 * 5000.0)
    s_grr11d = math.hypot(0.050, 0.120)
    mu_g12d = 30.00 - 5.40 - 24.10
    bm01, bm04, bm05 = traces["BM01"], traces["BM04"], traces["BM05"]
    bm01_ileak = 2.0 * math.pi * float(bm01["mains_freq_hz"]) * float(bm01["mains_v_rms"]) * float(bm01["iso_cap_pf"]) * 1.0e-6
    bm04_cmrr_pred = eval_cmrr_eff(float(bm04["amp_cmrr_db"]), float(bm04["delta_ze_kohm"]), float(bm04["z_in_cm_mohm"]))
    bm05_dt_pred = float(bm05["tissue_rho_kg_m3"]) * float(bm05["sar_w_kg"]) / float(bm05["perfusion_eff_w_m3_k"])
    vn14d = math.sqrt(((13.0e-9) ** 2 + 4.0 * KB * T_AMB * 22.0e3) * 0.5 * math.pi * 240.0) * 1.0e6
    r1m = eval_instrument_candidate(reh["R_BIO_1"])
    r2m = eval_instrument_candidate(reh["R_BIO_2"])
    dc16d = (0.090 * (45.0e-6) ** 2 / (4.0 * 2.00e-9)) * (2.0 * math.log(45.0 / 4.5) - 1.0 + (4.5 / 45.0) ** 2)

    return {
        f"{CID}-1:v-model-budget-table": {
            "wc_y1": 2.50 * 0.040 + 1.20 * 0.050,
            "rss_y1": math.hypot(2.50 * 0.040, 1.20 * 0.050),
            "matrix_type": "0",
        },
        f"{CID}-2:kinematic-sizing-table": {
            "fn_n": fn2d,
            "delta_um": delta2_um,
            "constraint_state": "0",
        },
        f"{CID}-3:krogh-sensitivity-table": {
            "dc_drop_mm": dc3d,
            "wall_flux_1e5": j3d / 1.0e-5,
            "rt_doubling": "0",
        },
        f"{CID}-4:dialyzer-sizing-table": {
            "nt_units": 600.0 / 300.0,
            "flow_ratio": 300.0 / 600.0,
            "wall_shear_s": (4.0 * 5.00e-6) / (8000.0 * math.pi * (1.00e-4) ** 3),
            "flow_limit": "0",
        },
        f"{CID}-5:miner-damage-table": {
            "d1": 2.0e5 / 1.0e6,
            "d_total": 2.0e5 / 1.0e6 + 6.0e5 / 2.0e6,
            "rem_n2_1e6": (1.0 - 0.50) * 2.0,
            "notch_sens": "0",
        },
        f"{CID}-6:sterilization-compat-table": {
            "tg_margin_c": 145.0 - 121.1,
            "mn_post_kda": mn_post6,
            "mn_frac_loss": (80.0 - mn_post6) / 80.0,
            "accel_bound": "0",
        },
        f"{CID}-7:isolation-cmrr-table": {
            "v_err_uv": v_err7_uv,
            "v_cm_drl_mv": 1000.0 / 100.0,
            "bottleneck": "0",
        },
        f"{CID}-8:afe-adc-table": {
            "lsb_in_uv": lsb8_uv,
            "q_noise_uv": lsb8_uv / math.sqrt(12.0),
            "snr_db": 20.0 * math.log10(50.0 / 0.500),
            "bw_factor": "0",
        },
        f"{CID}-9:bioheat-arrhenius-table": {
            "lambda_b_mm": lamb9_mm,
            "skin_depth_mm": delta9_mm,
            "omega_val": omega9,
            "scope_rule": "0",
        },
        f"{CID}-10:fmea-budget-table": {
            "lam_sys_1e6": 50.0,
            "mttf_kh": mttf10 / 1000.0,
            "p_fail_5kh": pfail10,
            "rpn_flaw": "0",
        },
        f"{CID}-11:tolerance-gage-table": {
            "tol_upper": 100.0 + 2.752 * 0.80,
            "sigma_grr": s_grr11d,
            "ndc_raw": 1.41 * (1.30 / s_grr11d),
            "ti_vs_ci": "0",
        },
        f"{CID}-12:stack-sampling-table": {
            "mu_gap_mm": mu_g12d,
            "g_min_wc_mm": mu_g12d - (0.080 + 0.040 + 0.060),
            "g_min_rss_mm": mu_g12d - math.sqrt(0.080**2 + 0.040**2 + 0.060**2),
            "binom_scale": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "bm01_ileak_ua": bm01_ileak,
            "bm04_cmrr_pred_db": bm04_cmrr_pred,
            "bm05_dt_pred_k": bm05_dt_pred,
            "bm04_diag": "0",
        },
        f"{CID}-14:coupled-tradeoffs-table": {
            "vn_uv": vn14d,
            "dt_k": (RHO_T * 3.60) / W_B,
            "pct_grr": 100.0 * 0.090 / math.hypot(1.30, 0.090),
            "decoupled_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_vn_uv": r1m["vn"],
            "r1_dt_k": r1m["dt"],
            "r2_grr_pct": r2m["grr"],
            "r2_nf": r2m["nf"],
            "rehearsal_decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "krogh_dc_mm": dc16d,
            "goodman_nf": 1.0 / ((1.25 * 60.0) / 210.0 + 75.0 / 600.0),
            "cpk_val": min((10.06 - 10.01) / (3.0 * 0.012), (10.01 - 9.94) / (3.0 * 0.012)),
            "zin_limit": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "m2_cmrr_high_db": eval_cmrr_eff(110.0, 10.0, 18.7200),
            "reprod_repeat_ratio": 0.120 / 0.040,
            "krogh_da": (0.090 * (50.0e-6) ** 2) / (2.00e-9 * 0.150),
            "leak_probe": "0",
        },
    }


def test_biomedical_engineering_design_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "instrumentation-and-sensors",
        "materials-science",
        "transport",
        "statistics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "cellular-biomechanics",
        "engineering-design-experimental-methods",
    ]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    assert set(expected_numeric_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "numeric"
    }
    assert set(expected_di_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "data_interpretation"
    }

    expected_sources = {
        f"{CID}-ref-mit-ocw-2-75-syllabus",
        f"{CID}-ref-mit-ocw-2-75-notes",
        f"{CID}-ref-mit-ocw-2-782j-syllabus",
        f"{CID}-ref-mit-ocw-20-309-syllabus",
        f"{CID}-ref-mit-ocw-6-071j-syllabus",
        f"{CID}-ref-mit-ocw-2-72-syllabus",
        f"{CID}-ref-mit-ocw-10-302-syllabus",
        f"{CID}-ref-nist-gage-variability",
        f"{CID}-ref-nist-tolerance-intervals",
        f"{CID}-ref-nist-reliability-models",
        f"{CID}-ref-libretexts-mechanics",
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
    for term in ("unreviewed", "formative-only", "clinical", "fda", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing protocol|patient dosing schedule|clinical trial protocol|"
        r"phase [123] clinical trial|fda clearance granted|ema approval granted|"
        r"prescribe to patients|commercial device launch)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_bytes()
            assert b"\r" not in raw, path
            text = raw.decode("utf-8")
            assert not control_chars.search(text), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_biomedical_engineering_design_numeric_items_recompute_and_grade(
    qid: str, expected: tuple[float, str]
):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=max(spec["tolerance"], 1e-12))
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_biomedical_engineering_design_variant_items_recompute_and_grade(
    key: tuple[str, str], expected: tuple[float, str]
):
    qid, vid = key
    val, unit = expected
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=max(spec["tolerance"], 1e-12))
    assert grade(resolved, AttemptRequest(response=format_numeric(val, unit))).correct, key
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_biomedical_engineering_design_data_interpretation_items_recompute_and_grade(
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
            assert spec["answer"] == pytest.approx(float(exp), abs=max(spec["tolerance"], 1e-12))
            response[fid] = f"{float(exp):.12g}"
    assert grade(item, AttemptRequest(response=response)).correct, qid
    first_fid = next(iter(response))
    bad = "1" if response[first_fid] == "0" else "9.99e8"
    assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_bioheat_arrhenius_omega_val_rejects_zero_and_accepts_exact():
    item = BANK[f"{CID}-9:bioheat-arrhenius-table"]
    fields = expected_di_map()[f"{CID}-9:bioheat-arrhenius-table"]
    valid_response = {
        fid: str(val) if fid == "scope_rule" else f"{float(val):.12g}"
        for fid, val in fields.items()
    }
    assert grade(item, AttemptRequest(response=valid_response)).correct
    assert not grade(item, AttemptRequest(response={**valid_response, "omega_val": "0.0"})).correct


def test_biomedical_engineering_design_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == len(set(item["options"])) == 4, qid
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == len(set(item["options"])) == 4, qid
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_biomedical_engineering_design_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/verification-trace-records.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"bench-sweep-a", "bench-sweep-b"}

    for row in traces:
        ileak = (
            2.0
            * math.pi
            * float(row["mains_freq_hz"])
            * float(row["mains_v_rms"])
            * (float(row["iso_cap_pf"]) * 1.0e-12)
            * 1.0e6
        )
        assert ileak == pytest.approx(float(row["measured_leak_ua"]), abs=1e-3)
        cmrr_pred = eval_cmrr_eff(
            float(row["amp_cmrr_db"]),
            float(row["delta_ze_kohm"]),
            float(row["z_in_cm_mohm"]),
        )
        if row["evidence_status"] == "cmrr-bridge-mismatch":
            assert abs(float(row["reported_cmrr_eff_db"]) - cmrr_pred) > 30.0
        else:
            assert float(row["reported_cmrr_eff_db"]) == pytest.approx(cmrr_pred, abs=1e-3)
        grr_pred = (
            100.0
            * float(row["sigma_grr"])
            / math.hypot(float(row["sigma_part"]), float(row["sigma_grr"]))
        )
        assert float(row["reported_pct_grr"]) == pytest.approx(grr_pred, abs=1e-3)

    bm05 = next(r for r in traces if r["record_id"] == "BM05")
    assert bm05["measured_temp_rise_k"] == ""
    assert bm05["evidence_status"] == "thermal-channel-unrecorded"

    for row in load_csv("assignments/biomedical-instrument-rehearsal.csv"):
        m = eval_instrument_candidate(row)
        passes = (
            m["ileak"] <= 10.0
            and m["vn"] <= 1.00
            and m["dt"] <= 1.50
            and m["nf"] >= 1.50
            and m["grr"] <= 10.0
        )
        assert passes is (row["candidate_id"] == "R_BIO_1")

    project_passing = []
    for row in load_csv("assessment-specs/biomedical-instrument-candidates.csv"):
        m = eval_instrument_candidate(row)
        passes = (
            m["ileak"] <= 10.0
            and m["vn"] <= 1.00
            and m["dt"] <= 1.50
            and m["nf"] >= 1.50
            and m["grr"] <= 10.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_B1", "P_B4"]

    guide = (COURSE / "assignments/biomedical-instrument-review-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_B1", "P_B2", "P_B3", "P_B4"):
        assert cid in guide
    assert "1.867" in guide


def test_biomedical_engineering_design_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-5:symbolic-goodman-safety-factor",
                "(sigma_e * sigma_u) / (K_f * sigma_a * sigma_u + sigma_m * sigma_e)",
                "1 / (K_f * (sigma_a / sigma_e + sigma_m / sigma_u))",
            ),
            (
                f"{CID}-9:symbolic-pennes-steady-temp-rise",
                "SAR * (rho / rho_b) / (omega_b * c_b)",
                "(omega_b * rho_b * c_b) / (rho * SAR)",
            ),
        ],
        (
            f"{CID}-4:graph-dialyzer-clearance-vs-nt",
            f"{CID}-7:graph-drl-common-mode-attenuation",
        ),
    )


def test_biomedical_engineering_design_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:verification-trace-audit-structured",
            f"{CID}-16:model-identifiability-audit-structured",
        ),
    )
