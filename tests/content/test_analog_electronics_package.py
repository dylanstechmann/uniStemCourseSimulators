"""Analog Electronics 0.4.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/analog-electronics"
CID = "analog-electronics"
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

VT_300 = 0.02585
VT_25 = 0.0250
NI_SI = 1.0e10
KB = 1.380649e-23
T_300 = 300.0
Q_E = 1.602176634e-19
EPS_SI = 1.036e-12


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_trace(row: dict[str, str]) -> dict[str, float]:
    gm_ms = 1.0e-3 * float(row["k_prime_ua_v2"]) * float(row["v_ov_v"])
    rd = float(row["r_d_kohm"])
    rsig = float(row["r_sig_kohm"])
    cgs = float(row["c_gs_pf"])
    cgd = float(row["c_gd_pf"])
    cl = float(row["c_load_pf"])
    av = gm_ms * rd
    tau_ns = rsig * (cgs + cgd * (1.0 + av)) + rd * (cgd + cl)
    f3db_khz = 1.0 / (2.0 * math.pi * tau_ns * 1.0e-9) / 1.0e3
    vn_out_mv = (
        av
        * (float(row["v_n_in_nv_rt_hz"]) * 1.0e-9)
        * math.sqrt((math.pi / 2.0) * f3db_khz * 1.0e3)
        * 1.0e3
    )
    return {"gm_ms": gm_ms, "av": av, "f3db_khz": f3db_khz, "vn_out_mv": vn_out_mv}


def eval_afe(row: dict[str, str]) -> dict[str, float]:
    g_cl = 1.0 + float(row["r_f_kohm"]) / float(row["r_1_kohm"])
    gbw_hz = (float(row["gm1_ms"]) * 1.0e-3) / (2.0 * math.pi * float(row["c_c_pf"]) * 1.0e-12)
    f_cl_khz = (gbw_hz / g_cl) / 1.0e3
    sr_v_us = float(row["i_tail_ua"]) / float(row["c_c_pf"])
    f_fp_khz = ((sr_v_us * 1.0e6) / (2.0 * math.pi * float(row["v_out_peak_v"]))) / 1.0e3
    fp2_khz = ((float(row["gm2_ms"]) * 1.0e-3) / (2.0 * math.pi * float(row["c_load_pf"]) * 1.0e-12)) / 1.0e3
    pm_deg = 90.0 - math.degrees(math.atan(f_cl_khz / fp2_khz))
    vn_in_uv = (
        (float(row["en_in_nv_rt_hz"]) * 1.0e-9)
        * math.sqrt((math.pi / 2.0) * f_cl_khz * 1.0e3)
        * 1.0e6
    )
    pq_mw = float(row["v_dd_v"]) * float(row["i_q_total_ma"])
    return {
        "g_cl": g_cl,
        "f_cl_khz": f_cl_khz,
        "sr_v_us": sr_v_us,
        "f_fp_khz": f_fp_khz,
        "pm_deg": pm_deg,
        "vn_in_uv": vn_in_uv,
        "pq_mw": pq_mw,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def solve_vov(vg: float, vth: float, kn_ma: float, rs_k: float) -> float:
    a = 0.5 * kn_ma * rs_k
    return (-1.0 + math.sqrt(1.0 + 4.0 * a * (vg - vth))) / (2.0 * a)


def calc_cmrr_db(gm_ms: float, rd_k: float, rss_k: float) -> float:
    adm_se = 0.5 * gm_ms * rd_k
    acm = rd_k / (1.0 / gm_ms + 2.0 * rss_k)
    return 20.0 * math.log10(adm_se / acm)


def calc_octc_mhz(
    gm_ms: float, rsig_k: float, rd_k: float, cgs_p: float, cgd_p: float, cl_p: float
) -> float:
    tau_ns = rsig_k * (cgs_p + cgd_p * (1.0 + gm_ms * rd_k)) + rd_k * (cgd_p + cl_p)
    return 1.0 / (2.0 * math.pi * tau_ns * 1.0e-9) / 1.0e6


def synth_av1(iss_ma: float, kn_ma: float, ln_v: float, lp_v: float) -> float:
    id_ma = 0.5 * iss_ma
    gm1 = math.sqrt(2.0 * kn_ma * id_ma)
    ron = 1.0 / (ln_v * id_ma)
    rop = 1.0 / (lp_v * id_ma)
    return gm1 * (ron * rop) / (ron + rop)


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/amplifier-trace-sweep.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-afe-rehearsal.csv")}

    # L1
    vbi_1 = VT_300 * math.log((2.0e17 * 5.0e15) / (NI_SI**2))
    rd_1 = (1.25 * VT_300) / 1.50e-3
    vbi_1d = VT_300 * math.log((1.0e17 * 1.0e16) / (NI_SI**2))
    w_1d = math.sqrt((2.0 * EPS_SI / Q_E) * (1.0 / 1.0e17 + 1.0 / 1.0e16) * (vbi_1d + 4.00))
    cj_1d = (EPS_SI * 2.50e-4 / w_1d) * 1.0e12

    # L2
    vr_2 = 0.045 / (120.0 * 1200.0e-6)
    rout_2 = (120.0 * 9.0) / (120.0 + 9.0)
    vp_out_2d = 16.4 - 2.0 * 0.70
    vr_2d = 0.040 / (120.0 * 1000.0e-6)
    id_peak_2d = (0.040 * (1.0 + 2.0 * math.pi * math.sqrt(vp_out_2d / (2.0 * vr_2d)))) * 1.0e3

    # L3
    vbb_3 = 15.0 * (10.0 / 50.0)
    rb_3 = (40.0 * 10.0) / 50.0
    ic_3 = (100.0 / 101.0) * (vbb_3 - 0.700) / (1.20 + rb_3 / 101.0)
    vce_3 = 12.0 - 1.80 * 3.00 - (1.80 * 91.0 / 90.0) * 1.00
    vbb_3d = 12.0 * (15.0 / 45.0)
    rb_3d = (30.0 * 15.0) / 45.0
    s_beta_3d = ((vbb_3d - 0.700) * (rb_3d + 1.50) / ((rb_3d + 81.0 * 1.50) ** 2)) * 1.0e3

    # L4
    gm_4 = 1.25e-3 / VT_25
    rpi_4 = 100.0 / gm_4
    av_4 = (100.0 * 2.50e3) / (rpi_4 + 101.0 * 150.0)
    rpi_4b = 100.0 / (1.00e-3 / VT_25)
    rout_4 = (1500.0 + rpi_4b) / 101.0
    gm_4d = 1.00e-3 / VT_25
    rpi_4d = 100.0 / gm_4d
    ro_4d = 80.0 / 1.00e-3
    re_eff_4d = (500.0 * (rpi_4d + 2000.0)) / (500.0 + rpi_4d + 2000.0)
    roc_4d = (re_eff_4d + ro_4d * (1.0 + 100.0 * 500.0 / (500.0 + rpi_4d + 2000.0))) / 1.0e3

    # L5
    vov_5 = solve_vov(3.60, 0.700, 2.50, 1.20)
    id_tri_5 = 3.00 * ((2.20 - 0.70) * 0.400 - 0.5 * (0.400**2))
    id_sub_5d = 1.20e-6 * math.exp((0.450 - 0.600) / (1.40 * VT_300)) * 1.0e9

    # L6
    rcas_6 = 40.0 + 30.0 + 2.50 * 40.0 * 30.0
    av_cd_6 = (4.00 * 2.00) / (1.0 + (4.00 + 0.80) * 2.00)
    chi_6d = 0.50 / (2.0 * math.sqrt(0.64 + 0.80))
    av0_cas_6d = 2.40e-3 * 45.0e3 * (1.0 + (2.00e-3 * (1.0 + chi_6d)) * 50.0e3)

    # L7
    iout_7 = 2.00 / (1.0 + 2.0 / 50.0)
    ron_7 = 1.0 / (0.040 * 0.500)
    rop_7 = 1.0 / (0.060 * 0.500)
    av0_7 = 3.50 * (ron_7 * rop_7) / (ron_7 + rop_7)
    r2_7d = (VT_300 / 50.0e-6) * math.log(1.00e-3 / 50.0e-6)
    gm2_7d = 50.0e-6 / VT_300
    rpi2_7d = 100.0 / gm2_7d
    ro2_7d = 80.0 / 50.0e-6
    re_eff_7d = (r2_7d * rpi2_7d) / (r2_7d + rpi2_7d)
    rout_widlar_7d = (re_eff_7d + ro2_7d * (1.0 + gm2_7d * re_eff_7d)) / 1.0e6

    # L8
    cmrr_8 = calc_cmrr_db(2.50, 4.00, 80.0)
    dic_8 = 1.20 * math.tanh(20.0e-3 / (2.0 * VT_300))
    cmrr_diff_8d = 20.0 * math.log10((1.0 + 2.0 * 3.00e-3 * 100.0e3) / 0.020)

    # L9
    f3_9 = calc_octc_mhz(5.00, 1.50, 4.00, 2.50, 0.50, 3.00)
    ft_9 = (40.0e-3) / (2.0 * math.pi * 14.0e-12) / 1.0e6
    b1_9d = (
        2.00e3 * (2.00e-12 + 0.500e-12)
        + 5.00e3 * (3.00e-12 + 0.500e-12)
        + 6.00e-3 * 2.00e3 * 5.00e3 * 0.500e-12
    )
    b2_9d = 2.00e3 * 5.00e3 * (2.00e-12 * 3.00e-12 + 2.00e-12 * 0.500e-12 + 3.00e-12 * 0.500e-12)
    fp2_9d = (b1_9d / (2.0 * math.pi * b2_9d)) / 1.0e6

    # L10
    eta_10 = 100.0 * (math.pi / 4.0) * (12.0 / 15.0)
    pdmax_10 = (15.0**2) / ((math.pi**2) * 8.00)
    tj_10 = 25.0 + pdmax_10 * 15.0
    eta_ab_10d = 100.0 * ((10.0**2) / (2.0 * 8.00)) / (2.0 * 15.0 * (10.0 / (math.pi * 8.00) + 0.050))

    # L11
    pm_11 = 90.0 - math.degrees(math.atan(1.20 / 2.40))
    zport_11 = 2000.0 * (1.0 + 0.0) / (1.0 + 99.0)
    fu_11d = (1.00 * 0.500e-3) / (2.0 * math.pi * 10.0e-12)
    fp2_11d = 3.00e-3 / (2.0 * math.pi * 40.0e-12)
    fz_11d = 3.00e-3 / (2.0 * math.pi * 10.0e-12)
    pm_rhp_11d = 90.0 - math.degrees(math.atan(fu_11d / fp2_11d)) - math.degrees(math.atan(fu_11d / fz_11d))

    # L12
    ffp_12 = (5.00e6 / (2.0 * math.pi * 4.00)) / 1.0e3
    en_tot_12 = math.sqrt((6.00e-9) ** 2 + 4.0 * KB * T_300 * 1.80e3)
    vn_out_12 = 10.0 * en_tot_12 * math.sqrt((math.pi / 2.0) * 500.0e3) * 1.0e6
    s_white_12d = (8.00e-9) ** 2 + (0.800e-12 * 5.00e3) ** 2 + 4.0 * KB * T_300 * 5.00e3
    var_tot_12d = s_white_12d * (math.pi / 2.0) * 2.00e3 + ((8.00e-9) ** 2) * 1.00e3 * math.log(
        2.00e3 / 0.100
    )
    vn_in_12d = math.sqrt(var_tot_12d) * 1.0e6

    # L13
    m_ae02 = eval_trace(traces["AE02"])
    m_ae03 = eval_trace(traces["AE03"])

    # L14
    fcl_14 = (0.400e-3 / (2.0 * math.pi * 25.0e-12 * 8.00)) / 1.0e3
    fp2_14a = (1.50e-3 / (2.0 * math.pi * 100.0e-12)) / 1.0e3
    pm_14 = 90.0 - math.degrees(math.atan(fcl_14 / fp2_14a))
    vn_14 = 8.50e-9 * math.sqrt((math.pi / 2.0) * 250.0e3) * 1.0e6

    # L15
    r1_m = eval_afe(reh["R_AFE_1"])

    # L16
    av1_16 = synth_av1(0.800, 4.00, 0.040, 0.060)
    fcl_16 = (2.00e-3 / (2.0 * math.pi * 20.0e-12 * 10.0)) / 1.0e3
    vn_out_16 = 10.0 * 8.00e-9 * math.sqrt((math.pi / 2.0) * fcl_16 * 1.0e3) * 1.0e6

    # L17
    av_c1_45 = 3.00 * (45.0 * 30.0) / (45.0 + 30.0)
    av_c2_45 = 2.50 * (45.0 * 60.0) / (45.0 + 60.0)
    sep_45 = abs(av_c2_45 - av_c1_45)

    return {
        f"{CID}-1:junction-vbi": (vbi_1, "V"),
        f"{CID}-1:diode-rd": (rd_1, "Ω"),
        f"{CID}-1:deep-deriv-calc": (cj_1d, ""),
        f"{CID}-2:bridge-ripple": (vr_2, "V"),
        f"{CID}-2:zener-rout": (rout_2, "Ω"),
        f"{CID}-2:deep-deriv-calc": (id_peak_2d, "mA"),
        f"{CID}-3:bjt-divider-ic": (ic_3, "mA"),
        f"{CID}-3:bjt-vce": (vce_3, "V"),
        f"{CID}-3:deep-deriv-calc": (s_beta_3d, ""),
        f"{CID}-4:ce-degen-gain": (av_4, ""),
        f"{CID}-4:cc-rout": (rout_4, "Ω"),
        f"{CID}-4:deep-deriv-calc": (roc_4d, ""),
        f"{CID}-5:nmos-degen-vov": (vov_5, "V"),
        f"{CID}-5:mos-triode-id": (id_tri_5, "mA"),
        f"{CID}-5:deep-deriv-calc": (id_sub_5d, ""),
        f"{CID}-6:cascode-rout": (rcas_6, ""),
        f"{CID}-6:source-follower-av": (av_cd_6, ""),
        f"{CID}-6:deep-deriv-calc": (av0_cas_6d, ""),
        f"{CID}-7:bjt-mirror-error": (iout_7, "mA"),
        f"{CID}-7:active-load-av": (av0_7, ""),
        f"{CID}-7:deep-deriv-calc": (rout_widlar_7d, ""),
        f"{CID}-8:diff-cmrr-db": (cmrr_8, ""),
        f"{CID}-8:bjt-tanh-steering": (dic_8, "mA"),
        f"{CID}-8:deep-deriv-calc": (cmrr_diff_8d, ""),
        f"{CID}-9:octc-f3db": (f3_9, ""),
        f"{CID}-9:bjt-ft": (ft_9, ""),
        f"{CID}-9:deep-deriv-calc": (fp2_9d, ""),
        f"{CID}-10:class-b-eff": (eta_10, "%"),
        f"{CID}-10:class-b-tj": (tj_10, ""),
        f"{CID}-10:deep-deriv-calc": (eta_ab_10d, "%"),
        f"{CID}-11:two-pole-pm": (pm_11, ""),
        f"{CID}-11:blackman-zport": (zport_11, "Ω"),
        f"{CID}-11:deep-deriv-calc": (pm_rhp_11d, ""),
        f"{CID}-12:full-power-bw": (ffp_12, "kHz"),
        f"{CID}-12:opamp-noise-rms": (vn_out_12, ""),
        f"{CID}-12:deep-deriv-calc": (vn_in_12d, ""),
        f"{CID}-13:ae02-f3db": (m_ae02["f3db_khz"], "kHz"),
        f"{CID}-13:ae03-vn-out": (m_ae03["vn_out_mv"], ""),
        f"{CID}-14:coupled-pm": (pm_14, ""),
        f"{CID}-14:coupled-vn-in": (vn_14, ""),
        f"{CID}-project-guide:rehearsal-r1-fcl": (r1_m["f_cl_khz"], "kHz"),
        f"{CID}-project-guide:rehearsal-r1-pm": (r1_m["pm_deg"], ""),
        f"{CID}-15:synth-diff-av1": (av1_16, ""),
        f"{CID}-15:synth-vn-out": (vn_out_16, ""),
        f"{CID}-16:discrim-c1-av": (av_c1_45, ""),
        f"{CID}-16:discrim-delta-av": (sep_45, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/amplifier-trace-sweep.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-afe-rehearsal.csv")}

    vbi_1v = VT_300 * math.log((5.0e17 * 2.0e16) / (NI_SI**2))
    vr_2v = 0.060 / (120.0 * 1000.0e-6)
    vbb_3 = 15.0 * (10.0 / 50.0)
    rb_3 = (40.0 * 10.0) / 50.0
    ic_3v = (250.0 / 251.0) * (vbb_3 - 0.700) / (1.20 + rb_3 / 251.0)
    rpi_4v = 100.0 / (2.50e-3 / VT_25)
    av_4v = (100.0 * 2.50e3) / (rpi_4v + 101.0 * 150.0)
    vov_5v = solve_vov(3.60, 0.700, 4.00, 1.20)
    rcas_6v = 40.0 + 50.0 + 2.50 * 40.0 * 50.0
    iout_7v = 2.00 / (1.0 + 2.0 / 25.0)
    cmrr_8v = calc_cmrr_db(2.50, 4.00, 200.0)
    f3_9v = calc_octc_mhz(5.00, 1.50, 4.00, 2.50, 1.20, 3.00)
    eta_10v = 100.0 * (math.pi / 4.0) * (9.00 / 15.0)
    pm_11v = 90.0 - math.degrees(math.atan(0.800 / 2.40))
    ffp_12v = (5.00e6 / (2.0 * math.pi * 2.00)) / 1.0e3
    m_ae06 = eval_trace(traces["AE06"])
    fcl_14 = (0.400e-3 / (2.0 * math.pi * 25.0e-12 * 8.00)) / 1.0e3
    fp2_14b = (1.50e-3 / (2.0 * math.pi * 200.0e-12)) / 1.0e3
    pm_14v = 90.0 - math.degrees(math.atan(fcl_14 / fp2_14b))
    r2_m = eval_afe(reh["R_AFE_2"])
    av1_16v = synth_av1(1.200, 4.00, 0.040, 0.060)
    av_c1_60 = 3.00 * (60.0 * 30.0) / (60.0 + 30.0)

    return {
        (f"{CID}-1:junction-vbi", "vbi-02"): (vbi_1v, "V"),
        (f"{CID}-2:bridge-ripple", "ripple-02"): (vr_2v, "V"),
        (f"{CID}-3:bjt-divider-ic", "ic-02"): (ic_3v, "mA"),
        (f"{CID}-4:ce-degen-gain", "av-02"): (av_4v, ""),
        (f"{CID}-5:nmos-degen-vov", "vov-02"): (vov_5v, "V"),
        (f"{CID}-6:cascode-rout", "cas-02"): (rcas_6v, ""),
        (f"{CID}-7:bjt-mirror-error", "mir-02"): (iout_7v, "mA"),
        (f"{CID}-8:diff-cmrr-db", "cmrr-02"): (cmrr_8v, ""),
        (f"{CID}-9:octc-f3db", "octc-02"): (f3_9v, ""),
        (f"{CID}-10:class-b-eff", "eff-02"): (eta_10v, "%"),
        (f"{CID}-11:two-pole-pm", "pm-02"): (pm_11v, ""),
        (f"{CID}-12:full-power-bw", "fpbw-02"): (ffp_12v, "kHz"),
        (f"{CID}-13:ae02-f3db", "ae06-f3db"): (m_ae06["f3db_khz"], "kHz"),
        (f"{CID}-14:coupled-pm", "pm-coupled-02"): (pm_14v, ""),
        (f"{CID}-project-guide:rehearsal-r1-fcl", "r2-fcl"): (r2_m["f_cl_khz"], "kHz"),
        (f"{CID}-15:synth-diff-av1", "av1-02"): (av1_16v, ""),
        (f"{CID}-16:discrim-c1-av", "c1-60k"): (av_c1_60, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/amplifier-trace-sweep.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-afe-rehearsal.csv")}

    ie_3t = (2.70 - 0.700) / (1.00 + 5.00 / 101.0)
    ic_3t = (100.0 / 101.0) * ie_3t
    vce_3t = 10.0 - ic_3t * 4.50 - ie_3t * 1.00

    m_ae04 = eval_trace(traces["AE04"])
    m_ae06 = eval_trace(traces["AE06"])
    m_ae01 = eval_trace(traces["AE01"])

    fcl_14 = (0.400e-3 / (2.0 * math.pi * 25.0e-12 * 8.00)) / 1.0e3
    ffp_14 = ((50.0 / 25.0) * 1.0e6 / (2.0 * math.pi * 1.25)) / 1.0e3

    r1_m = eval_afe(reh["R_AFE_1"])
    r2_m = eval_afe(reh["R_AFE_2"])

    fcl_16 = (2.00e-3 / (2.0 * math.pi * 20.0e-12 * 10.0)) / 1.0e3
    fp2_16 = (3.00e-3 / (2.0 * math.pi * 60.0e-12)) / 1.0e3
    pm_16 = 90.0 - math.degrees(math.atan(fcl_16 / fp2_16))

    return {
        f"{CID}-1:junction-table": {
            "cj5": 20.0 / math.sqrt(1.0 + 5.0 / 0.780),
            "vdq": 1.10 * VT_300 * math.log(2.50e-3 / 4.0e-14),
            "temp_coeff": "0",
        },
        f"{CID}-2:zener-table": {
            "line_reg": 9.0 / (120.0 + 9.0),
            "iz_min": ((10.8 - 5.10) / 120.0 - 0.025) * 1.0e3,
            "surge_rule": "0",
        },
        f"{CID}-3:bjt-regime-table": {
            "ic_try": ic_3t,
            "vce_try": vce_3t,
            "regime": "0",
        },
        f"{CID}-4:hybrid-pi-table": {
            "gm_ms": (2.00e-3 / VT_25) * 1.0e3,
            "ro_kohm": (95.0 + 5.00) / 2.00,
            "cb_input": "0",
        },
        f"{CID}-5:mos-qpoint-table": {
            "id_sat": 0.5 * 2.00 * (1.00**2) * (1.0 + 0.050 * 4.00),
            "vth_body": 0.70 + 0.45 * (math.sqrt(0.60 + 1.50) - math.sqrt(0.60)),
            "diode_conn": "0",
        },
        f"{CID}-6:mos-intrinsic-table": {
            "gm_ms": (2.0 * 0.600) / 0.240,
            "a0": 2.0 / (0.040 * 0.240),
            "headroom": "0",
        },
        f"{CID}-7:mirror-table": {
            "mos_iout": 0.500 * 3.0 * (1.0 + 0.050 * 2.80) / (1.0 + 0.050 * 1.20),
            "widlar_r2": (VT_300 / 20.0e-6) * math.log(1.00e-3 / 20.0e-6) / 1.0e3,
            "beta_helper": "0",
        },
        f"{CID}-8:diff-table": {
            "adm_diff": 2.00 * (6.00 * 30.0) / (6.00 + 30.0),
            "vos_mv": 1.50 + 0.5 * 300.0 * 0.020,
            "tail_sym": "0",
        },
        f"{CID}-9:miller-table": {
            "cm_pf": 0.50 * (1.0 + 5.00 * 4.00),
            "fz_ghz": (5.00e-3) / (2.0 * math.pi * 0.50e-12) / 1.0e9,
            "cascode_bw": "0",
        },
        f"{CID}-10:output-table": {
            "av_tot": -40.0 * (40.0 / 50.0) * 1.00 * (80.0 / 100.0),
            "pd_max": (15.0**2) / ((math.pi**2) * 8.00),
            "class_ab": "0",
        },
        f"{CID}-11:feedback-table": {
            "acl": 2000.0 / (1.0 + 2000.0 * 0.050),
            "cc_pf": (0.050 * 1.20e-3) / (2.0 * math.pi * 1.20e6) * 1.0e12,
            "fb_topo": "0",
        },
        f"{CID}-12:opamp-nonideal-table": {
            "fcl_khz": 8.00e3 / 16.0,
            "vo_err_mv": 16.0 * (0.50 + 20.0e-9 * 5.00e3 * 1.0e3),
            "bias_comp": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ae04_f3db_pred": m_ae04["f3db_khz"],
            "ae06_gm": m_ae06["gm_ms"],
            "ae01_vn_out": m_ae01["vn_out_mv"],
            "ae04_diag": "0",
        },
        f"{CID}-14:coupled-afe-table": {
            "fcl_khz": fcl_14,
            "ffp_khz": ffp_14,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ffp": r1_m["f_fp_khz"],
            "r1_vn": r1_m["vn_in_uv"],
            "r2_pm": r2_m["pm_deg"],
            "r2_pq": r2_m["pq_mw"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "fcl_khz": fcl_16,
            "pm_deg": pm_16,
            "sr_vus": 80.0 / 20.0,
            "pq_mw": 3.30 * 2.20,
        },
        f"{CID}-16:model-identifiability-table": {
            "c2_high": 2.50 * (45.0 * 60.0) / (45.0 + 60.0),
            "inv_slope_c1": 1.0 / 3.00,
            "cap_probe": "0",
        },
    }


def test_analog_electronics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["calculus-2"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") >= 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") >= 2
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-12:opamp-gbw-slew-noise-budget-structured",
        f"{CID}-15:diffpair-cmrr-miller-pm-audit-structured",
    }
    for assess in MANIFEST["assessments"]:
        assert sum(BANK[qid]["points"] for qid in assess["question_ids"]) == assess["points"]
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    assert {qid for qid, q in BANK.items() if q["type"] == "numeric"} == set(expected_numeric_map())
    assert {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    } == set(expected_variant_map())
    assert {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"} == set(
        expected_di_map()
    )

    expected_sources = {
        "analog-electronics-ref-mit-ocw-6-012-spring-2009",
        "analog-electronics-ref-mit-ocw-6-012-spring-2009-syllabus",
        "analog-electronics-ref-mit-ocw-6-012-spring-2009-notes",
        "analog-electronics-ref-mit-ocw-6-301-fall-2010",
        "analog-electronics-ref-mit-ocw-6-301-fall-2010-syllabus",
        "analog-electronics-ref-mit-ocw-6-302-spring-2007",
        "analog-electronics-ref-mit-ocw-6-302-spring-2007-syllabus",
        "analog-electronics-ref-mit-ocw-6-071j-spring-2006-notes",
        "analog-electronics-ref-libretexts-semiconductor-devices",
        "analog-electronics-ref-libretexts-opamps",
        "analog-electronics-ref-openstax-uphy3-ch9",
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
    for term in ("unreviewed", "formative-only", "fda", "tape-out", "mains"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient-contact therapy|tape-out fabrication recipe|mains wiring instruction)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_analog_electronics_numeric_items_recompute_and_grade(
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
def test_analog_electronics_variant_items_recompute_and_grade(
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
def test_analog_electronics_data_interpretation_items_recompute_and_grade(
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
            response[fid] = format_numeric(float(exp), spec["unit"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    first_fid = next(iter(response))
    bad = "1" if response[first_fid] == "0" else "9.99e8"
    assert not grade(item, AttemptRequest(response={**response, first_fid: bad})).correct


def test_analog_electronics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_analog_electronics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/amplifier-trace-sweep.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"bias-sweep", "cap-sweep"}

    for row in traces:
        m = eval_trace(row)
        assert m["gm_ms"] == pytest.approx(float(row["measured_gm_ms"]), abs=1.0e-3)
        if row["evidence_status"] == "miller-bandwidth-mismatch":
            assert abs(float(row["measured_f3db_khz"]) - m["f3db_khz"]) > 500.0
        else:
            assert float(row["measured_f3db_khz"]) == pytest.approx(m["f3db_khz"], abs=0.05)
        if row["evidence_status"] != "noise-channel-unrecorded":
            assert float(row["measured_vn_out_rms_mv"]) == pytest.approx(m["vn_out_mv"], abs=1.0e-3)

    ae05 = next(r for r in traces if r["record_id"] == "AE05")
    assert ae05["measured_vn_out_rms_mv"] == ""
    assert ae05["evidence_status"] == "noise-channel-unrecorded"

    for row in load_csv("assignments/sensor-afe-rehearsal.csv"):
        m = eval_afe(row)
        passes = (
            m["f_cl_khz"] >= 100.0
            and m["f_fp_khz"] >= 100.0
            and m["pm_deg"] >= 60.0
            and m["vn_in_uv"] <= 10.0
            and m["pq_mw"] <= 12.0
        )
        assert passes is (row["candidate_id"] == "R_AFE_1")

    project_passing = []
    for row in load_csv("assessment-specs/sensor-afe-candidates.csv"):
        m = eval_afe(row)
        passes = (
            m["f_cl_khz"] >= 100.0
            and m["f_fp_khz"] >= 100.0
            and m["pm_deg"] >= 60.0
            and m["vn_in_uv"] <= 10.0
            and m["pq_mw"] <= 12.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_AE1", "P_AE4"]

    guide = (COURSE / "assignments/sensor-afe-design-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_AE1", "P_AE2", "P_AE3", "P_AE4"):
        assert cid in guide
    assert "54.66" in guide


def test_analog_electronics_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (f"{CID}-6:symbolic-cs-degenerated-gain", "Rd / (1/gm + Rs)", "gm * Rd / (1 + Rs)"),
        (f"{CID}-11:symbolic-feedback-closed-loop-gain", "1 / (1/A + beta)", "A / (1 + beta)"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-1:graph-diode-small-signal-conductance",
        f"{CID}-12:graph-opamp-gbw-bandwidth",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        good = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        bad = {
            **{f"{p['id']}_x": str(p["x"] + 100) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + 100) for p in pts},
        }
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-12:opamp-gbw-slew-noise-budget-structured",
        f"{CID}-15:diffpair-cmrr-miller-pm-audit-structured",
    ],
)
def test_analog_electronics_structured_items_grade(qid: str):
    item = BANK[qid]
    assert item["type"] == "structured"
    fields = item["response_fields"]
    specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    full = {f["id"]: str(specs[f["id"]]["answer"]) for f in fields}
    wrong = {
        f["id"]: str((specs[f["id"]]["answer"] + 1) % len(f["options"])) for f in fields
    }
    half_idx = len(fields) // 2
    partial = {
        f["id"]: (full[f["id"]] if idx < half_idx else wrong[f["id"]])
        for idx, f in enumerate(fields)
    }
    expected_partial = sum(float(f["points"]) for f in fields[:half_idx])

    res_full = grade(item, AttemptRequest(response=full))
    assert res_full.correct and res_full.score == pytest.approx(item["points"]), qid
    assert res_full.feedback.diagnosis == "structured_rubric_complete", qid
    assert len(res_full.feedback.components) == len(fields), qid

    res_partial = grade(item, AttemptRequest(response=partial))
    assert not res_partial.correct, qid
    assert res_partial.score == pytest.approx(expected_partial), qid
    assert res_partial.feedback.diagnosis == "structured_rubric_partial", qid
    assert [c.score for c in res_partial.feedback.components] == [
        float(f["points"]) if idx < half_idx else 0.0 for idx, f in enumerate(fields)
    ], qid

    res_wrong = grade(item, AttemptRequest(response=wrong))
    assert not res_wrong.correct and res_wrong.score == 0, qid
    assert res_wrong.feedback.diagnosis == "structured_rubric_incorrect", qid
