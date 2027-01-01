"""Instrumentation and Sensors 0.2.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/instrumentation-and-sensors"
CID = "instrumentation-and-sensors"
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

K_B = 1.380649e-23
Q_E = 1.602176634e-19
H_PLANCK = 6.62607015e-34
C_LIGHT = 2.99792458e8
R_GAS = 8.314462618
F_FARADAY = 96485.33212


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_daq_candidate(row: dict[str, str]) -> dict[str, float]:
    vex = float(row["v_ex_v"])
    gf = float(row["gauge_factor"])
    eps = float(row["strain_fs_micro"])
    gain = float(row["ina_gain"])
    vcm = float(row["v_cm_v"])
    cmrr_db = float(row["cmrr_db"])
    rb = float(row["r_bridge_ohm"])
    en_nv = float(row["amp_en_nv_rt_hz"])
    fc = float(row["lpf_fc_hz"])
    fs = float(row["fs_hz"])
    fsig = float(row["f_sig_hz"])
    fsr = float(row["adc_fsr_v"])
    bits = int(row["adc_bits"])
    gth = float(row["g_th_w_per_k"])

    v_out_fs = vex * gf * (eps * 1e-6) * gain
    v_cm_err_mv = (gain * vcm / (10.0 ** (cmrr_db / 20.0))) * 1e3
    v_n_amp2 = (gain**2) * (4.0 * K_B * 300.0 * rb + (en_nv * 1e-9) ** 2) * ((math.pi / 2.0) * fc)
    v_q2 = ((fsr / (2**bits)) ** 2) / 12.0
    v_n_tot_mv = math.sqrt(v_n_amp2 + v_q2) * 1e3
    a_alias = 1.0 / math.sqrt(1.0 + ((fs - fsig) / fc) ** 4)
    dt_sh = ((vex / 2.0) ** 2) / (rb * gth)
    return {
        "v_out_fs": v_out_fs,
        "v_cm_err_mv": v_cm_err_mv,
        "v_n_tot_mv": v_n_tot_mv,
        "a_alias": a_alias,
        "dt_sh": dt_sh,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sensor-channel-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-daq-rehearsal.csv")}

    # L1
    uc1 = (12.0**2 / 24.0) * math.sqrt((2.0 * 0.060 / 12.0) ** 2 + (0.24 / 24.0) ** 2)
    uexp1 = 2.0 * math.sqrt((0.60 / 3.0) ** 2 + (0.34641 / math.sqrt(3.0)) ** 2)
    nueff1 = (0.400**2 + 0.300**2) ** 2 / ((0.400**4) / 8.0 + (0.300**4) / 16.0)

    # L2
    tau2 = (8000.0 * 480.0 * 1.50e-8) / (300.0 * 3.00e-5)
    t95_2 = tau2 * math.log(20.0)
    amp2 = 1.0 / math.sqrt(1.0 + (2.0 * math.pi * 0.050 * 4.00) ** 2)
    ramp_err2 = 0.800 * 5.00 * (1.0 - math.exp(-8.00 / 5.00))

    # L3
    fn3 = (1.0 / (2.0 * math.pi)) * math.sqrt(2.40 / 3.50e-8)
    wd3 = 2.0 * math.pi * 800.0 * math.sqrt(1.0 - 0.25**2)
    tp3 = (math.pi / wd3) * 1000.0
    mr3 = 1.0 / (2.0 * 0.200 * math.sqrt(1.0 - 0.200**2))

    # L4
    d4 = 2.05 * 1800e-6
    v4_mv = 5.00 * (d4 / (4.0 + 2.0 * d4)) * 1000.0
    dt4_sh = ((4.50 / 2.0) ** 2) / (120.0 * 0.025)
    d4_deep = 110.0 * 500e-6
    nl4_pct = (d4_deep / (2.0 + d4_deep)) * 100.0

    # L5
    r_ntc5 = 10000.0 * math.exp(3950.0 * (1.0 / 323.15 - 1.0 / 298.15))
    a_cvd, b_cvd = 3.9083e-3, -5.775e-7
    t_k5 = (-a_cvd + math.sqrt(a_cvd**2 - 4.0 * b_cvd * (1.0 - 1573.25 / 1000.0))) / (2.0 * b_cvd) + 273.15
    dt5_sh = ((0.400e-3) ** 2 * 8000.0) / 2.00e-3
    dr5_pct = (3900.0 / (298.15**2)) * dt5_sh * 100.0

    # L6
    v6_out = (35.0e-12 * 40.0) / 1.00e-9
    fl6 = 1.0 / (2.0 * math.pi * 2.00e8 * 1.00e-9)
    vh6_mv = ((4.00e-3 * 0.150) / (2.50e22 * Q_E * 2.00e-6)) * 1e3

    # L7
    resp7 = (0.82 * Q_E * 850e-9) / (H_PLANCK * C_LIGHT)
    vout7 = resp7 * 15.0e-6 * 200.0e3
    in_rms7_pa = math.sqrt((2.0 * Q_E * (5.00e-6 + 10.0e-9) + (4.0 * K_B * 300.0) / 100.0e3) * 25.0e3) * 1e12
    icross7_na = ((2.0 * K_B * 300.0) / (Q_E * 250.0e3)) * 1e9

    # L8
    e8_mv = ((math.log(10.0) * R_GAS * 310.15) / F_FARADAY) * 1000.0 * (7.00 - 4.50)
    verr8_mv = (80.0e-12 * 150.0e6 + 0.250 * (150.0e6 / 1.15e9)) * 1000.0
    icorr8_ua = (2.0 * F_FARADAY * 2.00e-6 * 1.50 * math.sqrt(6.40e-10 / (math.pi * 0.500))) * 1e6

    # L9
    g9 = 1.0 + 2.0 * 24.5 / 1.00
    vout9 = g9 * 0.020 + (g9 / (10.0 ** (94.0 / 20.0))) * 3.00
    vind9_mv = (2.0 * math.pi * 60.0 * 2.50e-4 * 4.00e-3) * 1000.0
    cmrr9_db = 20.0 * math.log10(25.0 * (1.0 + 1.00) / (4.0 * 5.00e-4))

    # L10
    en10 = math.sqrt((6.0e-9) ** 2 + (1.2e-12 * 15000.0) ** 2 + 4.0 * K_B * 300.0 * 15000.0)
    vn10_uv = en10 * math.sqrt((math.pi / 2.0) * 2000.0) * 1e6
    vn1f10_uv = 20.0e-9 * math.sqrt((1000.0 - 0.10) + 150.0 * math.log(1000.0 / 0.10)) * 1e6
    nf10_db = 10.0 * math.log10(10.0 ** (2.00 / 10.0) + (10.0 ** (12.0 / 10.0) - 1.0) / 10.0)

    # L11
    vdc11_mv = 0.5 * 14.0 * math.cos(math.radians(36.0))
    fs11_khz = (150.0 + 150.0 * ((10.0**6 - 1.0) ** (1.0 / 8.0))) / 1000.0
    snr_gain11 = math.sqrt(4000.0 / (1.0 / (4.0 * 0.500)))

    # L12
    eq12_uv = (5.00 / (2**16) / math.sqrt(12.0)) * 1e6
    tacq12_us = 17.0 * math.log(2.0) * 1200.0 * 40.0e-12 * 1e6
    sqnr12 = 6.02 * 14.0 + 1.76
    snrj12 = -20.0 * math.log10(2.0 * math.pi * 100.0e3 * 120.0e-12)
    sinad12 = -10.0 * math.log10(10.0 ** (-sqnr12 / 10.0) + 10.0 ** (-snrj12 / 10.0))
    enob12_bits = (sinad12 - 1.76) / 6.02

    # L13
    is02, is03 = traces["IS02"], traces["IS03"]
    vbr_is02 = float(is02["v_ex_v"]) * float(is02["gauge_factor"]) * (float(is02["strain_micro"]) * 1e-6) * float(is02["ina_gain"])
    vrtd_is03 = (float(is03["rtd_i_ex_ma"]) * 1e-3) * float(is03["rtd_r0_ohm"]) * (1.0 + float(is03["rtd_alpha_per_k"]) * float(is03["delta_t_k"]))

    # L14
    en14 = math.sqrt(4.0 * K_B * 300.0 * 350.0 + (8.0e-9) ** 2)
    vn14_mv = 250.0 * en14 * math.sqrt((math.pi / 2.0) * 600.0) * 1e3
    vntot14 = math.sqrt((vn14_mv * 1e-3) ** 2 + ((5.00 / (2**14)) / math.sqrt(12.0)) ** 2)
    snr14_db = 20.0 * math.log10((3.50 / (2.0 * math.sqrt(2.0))) / vntot14)

    # L15 (Project Guide rehearsal)
    r1m = eval_daq_candidate(reh["R_DAQ_1"])
    r2m = eval_daq_candidate(reh["R_DAQ_2"])

    # L16 (WLS)
    xs = [0.0, 4.0, 8.0]
    ys = [0.20, 2.18, 4.22]
    ws = [400.0, 100.0, 100.0]
    sw = sum(ws)
    swx = sum(w * x for w, x in zip(ws, xs))
    swy = sum(w * y for w, y in zip(ws, ys))
    swxx = sum(w * x * x for w, x in zip(ws, xs))
    swxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    delta = sw * swxx - swx**2
    m15 = (sw * swxy - swx * swy) / delta
    sem15 = math.sqrt(sw / delta)

    # L17
    vsh16_mv = 6.40 * ((2.0 / 4.0) ** 3)
    vcm_m1 = (100.0 * 3.00 * (1e-5 + 1000.0 / 2.0e7)) * 1e3
    vcm_m2 = (100.0 * 3.00 * (1e-5 + 1000.0 / 2.0e8)) * 1e3
    diff_cm16_uv = abs(vcm_m1 - vcm_m2) * 1e3

    return {
        f"{CID}-1:gum-power-uncertainty": (uc1, "W"),
        f"{CID}-1:expanded-type-ab": (uexp1, "mV"),
        f"{CID}-1:deep-deriv-calc": (nueff1, ""),
        f"{CID}-2:thermal-probe-settling": (t95_2, "s"),
        f"{CID}-2:sinusoidal-attenuation": (amp2, ""),
        f"{CID}-2:deep-deriv-calc": (ramp_err2, ""),
        f"{CID}-3:mems-natural-freq": (fn3, "Hz"),
        f"{CID}-3:step-peak-time": (tp3, "ms"),
        f"{CID}-3:deep-deriv-calc": (mr3, ""),
        f"{CID}-4:quarter-bridge-exact": (v4_mv, "mV"),
        f"{CID}-4:bridge-self-heating": (dt4_sh, "K"),
        f"{CID}-4:deep-deriv-calc": (nl4_pct, ""),
        f"{CID}-5:ntc-beta-resistance": (r_ntc5, "Ω"),
        f"{CID}-5:rtd-cvd-temp": (t_k5, "K"),
        f"{CID}-5:deep-deriv-calc": (dr5_pct, ""),
        f"{CID}-6:charge-amp-output": (v6_out, "V"),
        f"{CID}-6:charge-amp-pole": (fl6, "Hz"),
        f"{CID}-6:deep-deriv-calc": (vh6_mv, ""),
        f"{CID}-7:photodiode-tia-output": (vout7, "V"),
        f"{CID}-7:tia-shot-thermal-noise": (in_rms7_pa, "pA"),
        f"{CID}-7:deep-deriv-calc": (icross7_na, ""),
        f"{CID}-8:nernst-ph-potential": (e8_mv, "mV"),
        f"{CID}-8:ise-electrometer-loading": (verr8_mv, "mV"),
        f"{CID}-8:deep-deriv-calc": (icorr8_ua, ""),
        f"{CID}-9:ina-total-output": (vout9, "V"),
        f"{CID}-9:magnetic-loop-pickup": (vind9_mv, "mV"),
        f"{CID}-9:deep-deriv-calc": (cmrr9_db, ""),
        f"{CID}-10:total-enbw-noise": (vn10_uv, ""),
        f"{CID}-10:flicker-integrated-noise": (vn1f10_uv, ""),
        f"{CID}-10:deep-deriv-calc": (nf10_db, ""),
        f"{CID}-11:lockin-cosine-dc": (vdc11_mv, "mV"),
        f"{CID}-11:butterworth-min-fs": (fs11_khz, "kHz"),
        f"{CID}-11:deep-deriv-calc": (snr_gain11, ""),
        f"{CID}-12:adc-quantization-rms": (eq12_uv, ""),
        f"{CID}-12:mux-settling-time": (tacq12_us, "us"),
        f"{CID}-12:deep-deriv-calc": (enob12_bits, ""),
        f"{CID}-13:is02-bridge-out": (vbr_is02, "V"),
        f"{CID}-13:is03-rtd-voltage": (vrtd_is03, "V"),
        f"{CID}-14:coupled-output-noise-mv": (vn14_mv, "mV"),
        f"{CID}-14:coupled-chain-snr": (snr14_db, ""),
        f"{CID}-project-guide:rehearsal-r1-vout": (r1m["v_out_fs"], "V"),
        f"{CID}-project-guide:rehearsal-r1-vntot": (r1m["v_n_tot_mv"], "mV"),
        f"{CID}-project-guide:rehearsal-r2-alias": (r2m["a_alias"], ""),
        f"{CID}-15:wls-slope": (m15, ""),
        f"{CID}-15:wls-slope-se": (sem15, ""),
        f"{CID}-16:self-heating-cubic-probe": (vsh16_mv, "mV"),
        f"{CID}-16:cmrr-imbalance-separation": (diff_cm16_uv, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sensor-channel-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-daq-rehearsal.csv")}
    is06 = traces["IS06"]
    r2m = eval_daq_candidate(reh["R_DAQ_2"])

    d4v = 2.00 * 1200e-6
    en10v = math.sqrt((5.0e-9) ** 2 + (0.8e-12 * 25000.0) ** 2 + 4.0 * K_B * 300.0 * 25000.0)
    en14v = math.sqrt(4.0 * K_B * 300.0 * 1000.0 + (6.0e-9) ** 2)
    xs = [0.0, 5.0, 10.0]
    ys = [0.10, 3.12, 6.08]
    ws = [400.0, 100.0, 100.0]
    sw = sum(ws)
    swx = sum(w * x for w, x in zip(ws, xs))
    swy = sum(w * y for w, y in zip(ws, ys))
    swxx = sum(w * x * x for w, x in zip(ws, xs))
    swxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    m15v = (sw * swxy - swx * swy) / (sw * swxx - swx**2)

    return {
        (f"{CID}-1:gum-power-uncertainty", "gum-02"): (
            (10.0**2 / 20.0) * math.sqrt((2.0 * 0.050 / 10.0) ** 2 + (0.30 / 20.0) ** 2),
            "W",
        ),
        (f"{CID}-2:thermal-probe-settling", "probe-02"): (
            ((7800.0 * 500.0 * 2.00e-8) / (260.0 * 4.00e-5)) * math.log(20.0),
            "s",
        ),
        (f"{CID}-3:mems-natural-freq", "mems-02"): (
            (1.0 / (2.0 * math.pi)) * math.sqrt(3.20 / 5.00e-8),
            "Hz",
        ),
        (f"{CID}-4:quarter-bridge-exact", "qb-02"): (
            8.00 * (d4v / (4.0 + 2.0 * d4v)) * 1000.0,
            "mV",
        ),
        (f"{CID}-5:ntc-beta-resistance", "ntc-02"): (
            10000.0 * math.exp(3600.0 * (1.0 / 338.15 - 1.0 / 298.15)),
            "Ω",
        ),
        (f"{CID}-6:charge-amp-output", "piezo-02"): (
            (28.0e-12 * 50.0) / 2.00e-9,
            "V",
        ),
        (f"{CID}-7:photodiode-tia-output", "tia-02"): (
            ((0.75 * Q_E * 780e-9) / (H_PLANCK * C_LIGHT)) * 10.0e-6 * 400.0e3,
            "V",
        ),
        (f"{CID}-8:nernst-ph-potential", "nernst-02"): (
            ((math.log(10.0) * R_GAS * 293.15) / F_FARADAY) * 1000.0 * (7.00 - 9.20),
            "mV",
        ),
        (f"{CID}-9:ina-total-output", "ina-02"): (
            100.0 * 0.015 + (100.0 / 1.0e5) * 2.50,
            "V",
        ),
        (f"{CID}-10:total-enbw-noise", "noise-02"): (
            en10v * math.sqrt((math.pi / 2.0) * 1500.0) * 1e6,
            "",
        ),
        (f"{CID}-11:lockin-cosine-dc", "lockin-02"): (
            0.5 * 18.0 * math.cos(math.radians(24.0)),
            "mV",
        ),
        (f"{CID}-12:adc-quantization-rms", "adc-02"): (
            (4.096 / (2**14) / math.sqrt(12.0)) * 1e6,
            "",
        ),
        (f"{CID}-13:is02-bridge-out", "is06-br"): (
            float(is06["v_ex_v"]) * float(is06["gauge_factor"]) * (float(is06["strain_micro"]) * 1e-6) * float(is06["ina_gain"]),
            "V",
        ),
        (f"{CID}-14:coupled-output-noise-mv", "chain-02"): (
            300.0 * en14v * math.sqrt((math.pi / 2.0) * 400.0) * 1e3,
            "mV",
        ),
        (f"{CID}-project-guide:rehearsal-r1-vout", "r2-vout"): (r2m["v_out_fs"], "V"),
        (f"{CID}-15:wls-slope", "wls-02"): (m15v, ""),
        (f"{CID}-16:self-heating-cubic-probe", "sh-02"): (2.00 * ((6.0 / 3.0) ** 3), "mV"),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/sensor-channel-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/sensor-daq-rehearsal.csv")}

    tau_di2 = -4.0 / math.log((333.15 - 318.43) / (333.15 - 293.15))
    d_di4 = 2.10 * 1500e-6
    cfmin_di7 = math.sqrt(45.0e-12 / (2.0 * math.pi * 1.00e6 * 10.0e6)) * 1e12

    is01, is04, is06 = traces["IS01"], traces["IS04"], traces["IS06"]

    def pred_uv(row: dict[str, str]) -> float:
        return (
            float(row["ina_gain"])
            * math.sqrt(4.0 * K_B * float(row["temp_k"]) * float(row["source_r_ohm"]) + (float(row["amp_en_nv_rt_hz"]) * 1e-9) ** 2)
            * math.sqrt((math.pi / 2.0) * float(row["lpf_fc_hz"]))
            * 1e6
        )

    r1m = eval_daq_candidate(reh["R_DAQ_1"])
    r2m = eval_daq_candidate(reh["R_DAQ_2"])

    xs = [0.0, 4.0, 8.0]
    ys = [0.20, 2.18, 4.22]
    ws = [400.0, 100.0, 100.0]
    sw = sum(ws)
    swx = sum(w * x for w, x in zip(ws, xs))
    swy = sum(w * y for w, y in zip(ws, ys))
    swxx = sum(w * x * x for w, x in zip(ws, xs))
    swxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    delta = sw * swxx - swx**2
    m15 = (sw * swxy - swx * swy) / delta
    b15 = (swxx * swy - swx * swxy) / delta
    chi2_15 = sum(w * (y - m15 * x - b15) ** 2 for w, x, y in zip(ws, xs, ys))
    xbar_w = swx / sw
    se_y8 = math.sqrt(1.0 / sw + ((8.0 - xbar_w) ** 2) * sw / delta)

    return {
        f"{CID}-1:calibration-table": {"sens_mv_kpa": 20.0, "nl_pct_fss": 0.50, "type_b_dist": "0"},
        f"{CID}-2:step-ramp-table": {"tau_s": tau_di2, "tr_s": tau_di2 * math.log(9.0), "ramp_lag": "0"},
        f"{CID}-3:resonance-table": {
            "mag_200hz": 1.0 / math.sqrt((1.0 - 0.25) ** 2 + (2.0 * 0.25 * 0.5) ** 2),
            "fr_hz": 400.0 * math.sqrt(1.0 - 2.0 * 0.25**2),
            "flat_zeta": "0",
        },
        f"{CID}-4:bridge-comparison-table": {
            "full_mv": 5.00 * d_di4 * 1000.0,
            "qb_mv": 5.00 * (d_di4 / (4.0 + 2.0 * d_di4)) * 1000.0,
            "full_benefit": "0",
        },
        f"{CID}-5:thermocouple-cjc-table": {
            "delta_t_k": 4.920e-3 / 41.0e-6,
            "t_meas_k": 297.15 + 4.920e-3 / 41.0e-6,
            "cjc_why": "0",
        },
        f"{CID}-6:diff-cap-table": {"cap_ratio": 25.0 / 200.0, "v_out_mv": 2.50 * (25.0 / 200.0) * 1000.0, "cap_lin": "0"},
        f"{CID}-7:tia-compensation-table": {
            "cf_min_pf": cfmin_di7,
            "bw_khz": (1.0 / (2.0 * math.pi * 1.00e6 * (cfmin_di7 * 1e-12))) / 1e3,
            "pv_mode": "0",
        },
        f"{CID}-8:clark-probe-table": {
            "ilim_ua": ((4.0 * F_FARADAY * 1.20e-6 * 2.00e-9 * 0.250) / 25.0e-6) * 1e6,
            "tau_ms": ((25.0e-6) ** 2 / (math.pi**2 * 2.00e-9)) * 1000.0,
            "membrane_role": "0",
        },
        f"{CID}-9:ina-imbalance-table": {
            "gain_g": 1.0 + 2.0 * 24.5,
            "cmrr_eff_lin": 1.0 / (1e-5 + 500.0 / 1.0e8),
            "stage1_sat": "0",
        },
        f"{CID}-10:amp-noise-matching-table": {
            "r_opt_ohm": 5000.0,
            "en_tot_nv": math.sqrt((5.0e-9) ** 2 + (1.0e-12 * 10000.0) ** 2 + 4.0 * K_B * 300.0 * 10000.0) * 1e9,
            "flicker_avg": "0",
        },
        f"{CID}-11:aliasing-audit-table": {
            "f_alias_hz": 250.0,
            "amp_after_mv": 400.0 / math.sqrt(1.0 + (1750.0 / 250.0) ** 4),
            "post_dsp": "0",
        },
        f"{CID}-12:adc-enob-jitter-table": {
            "enob_bits": (86.0 - 1.76) / 6.02,
            "jitter_snr_db": -20.0 * math.log10(2.0 * math.pi * 10.0e3 * 500.0e-12),
            "osr_gain": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "is01_noise_uv": pred_uv(is01),
            "is04_ratio": float(is04["measured_total_noise_uv"]) / pred_uv(is04),
            "is06_lsb_uv": (float(is06["adc_fsr_v"]) / (2 ** int(is06["adc_bits"]))) * 1e6,
            "is04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "vout_fs_v": 5.00 * 2.00 * 1200e-6 * 320.0,
            "vcm_err_mv": (320.0 * 2.50 / (10.0 ** (108.0 / 20.0))) * 1e3,
            "alias_att": 1.0 / math.sqrt(1.0 + ((10000.0 - 400.0) / 800.0) ** 4),
            "decouple_lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_cm_mv": r1m["v_cm_err_mv"],
            "r2_cm_mv": r2m["v_cm_err_mv"],
            "r1_alias": r1m["a_alias"],
            "r2_dt_sh": r2m["dt_sh"],
            "decision": "0",
        },
        f"{CID}-15:wls-diagnostics-table": {
            "b_hat": b15,
            "chi2_val": chi2_15,
            "se_y8": se_y8,
            "chi_diag": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "m1_400hz": 1.0 / math.sqrt(5.0),
            "m2_400hz": 1.0 / math.sqrt(9.0 + 8.0),
            "phase_probe": "0",
        },
    }


def test_instrumentation_and_sensors_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["analog-electronics", "statistics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 119 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        f"{CID}-ref-mit-ocw-20-309-fall-2006",
        f"{CID}-ref-mit-ocw-20-309-fall-2006-syllabus",
        f"{CID}-ref-mit-ocw-20-309-fall-2006-readings",
        f"{CID}-ref-mit-ocw-20-309-fall-2006-labs",
        f"{CID}-ref-mit-ocw-6-071j-spring-2006",
        f"{CID}-ref-mit-ocw-6-071j-spring-2006-syllabus",
        f"{CID}-ref-mit-ocw-6-071j-spring-2006-notes",
        f"{CID}-ref-mit-ocw-6-071j-spring-2006-labs",
        f"{CID}-ref-mit-ocw-6-101-spring-2007-syllabus",
        f"{CID}-ref-nist-tn1297-uncertainty",
        f"{CID}-ref-nist-handbook-mpc",
        f"{CID}-ref-nist-handbook-pmd",
        f"{CID}-ref-libretexts-opamps",
        f"{CID}-ref-libretexts-harvey",
        f"{CID}-ref-adi-adc-ch20",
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
    for term in ("unreviewed", "formative-only", "fda", "clinical diagnosis", "human", "commercial"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing protocol|clinical trial|phase [123] trial|fda 510\(k\) clearance|"
        r"ema marketing authorization|patient dosing calculation)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_instrumentation_and_sensors_numeric_items_recompute_and_grade(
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
def test_instrumentation_and_sensors_variant_items_recompute_and_grade(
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
def test_instrumentation_and_sensors_data_interpretation_items_recompute_and_grade(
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


def test_instrumentation_and_sensors_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert len(item["options"]) == len(set(item["options"]))
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_instrumentation_and_sensors_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/sensor-channel-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"bridge-gain-sweep", "noise-bw-sweep"}

    for row in traces:
        v_br = float(row["v_ex_v"]) * float(row["gauge_factor"]) * (float(row["strain_micro"]) * 1e-6) * float(row["ina_gain"])
        assert v_br == pytest.approx(float(row["measured_bridge_out_v"]), abs=1e-4)
        v_rtd = (float(row["rtd_i_ex_ma"]) * 1e-3) * float(row["rtd_r0_ohm"]) * (1.0 + float(row["rtd_alpha_per_k"]) * float(row["delta_t_k"]))
        assert v_rtd == pytest.approx(float(row["measured_rtd_v"]), abs=1e-5)
        en = math.sqrt(4.0 * K_B * float(row["temp_k"]) * float(row["source_r_ohm"]) + (float(row["amp_en_nv_rt_hz"]) * 1e-9) ** 2)
        v_n_pred = float(row["ina_gain"]) * en * math.sqrt((math.pi / 2.0) * float(row["lpf_fc_hz"])) * 1e6
        if row["evidence_status"] == "noise-channel-unrecorded":
            assert row["measured_total_noise_uv"] == ""
        elif row["evidence_status"] == "noise-floor-mismatch":
            assert float(row["measured_total_noise_uv"]) / v_n_pred > 2.0
        else:
            assert float(row["measured_total_noise_uv"]) == pytest.approx(v_n_pred, abs=0.05)

    for row in load_csv("assignments/sensor-daq-rehearsal.csv"):
        m = eval_daq_candidate(row)
        passes = (
            m["v_out_fs"] <= 4.50
            and m["v_cm_err_mv"] <= 2.50
            and m["v_n_tot_mv"] <= 0.250
            and m["a_alias"] <= 0.0100
            and m["dt_sh"] <= 1.50
        )
        assert passes is (row["candidate_id"] == "R_DAQ_1")

    project_passing = []
    for row in load_csv("assessment-specs/sensor-daq-candidates.csv"):
        m = eval_daq_candidate(row)
        passes = (
            m["v_out_fs"] <= 4.50
            and m["v_cm_err_mv"] <= 2.50
            and m["v_n_tot_mv"] <= 0.250
            and m["a_alias"] <= 0.0100
            and m["dt_sh"] <= 1.50
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_S1", "P_S4"]

    guide = (COURSE / "assignments/sensor-daq-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_S1", "P_S2", "P_S3", "P_S4"):
        assert cid in guide
    assert "0.03588" in guide


def test_instrumentation_and_sensors_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-4:symbolic-quarter-bridge-output",
            "(V_ex / 4) * (dR / R)",
            "V_ex * dR / (2 * R)",
        ),
        (
            f"{CID}-12:symbolic-adc-quantization-step",
            "V_ref * N_codes**(-1)",
            "V_ref / (2 * N_codes)",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-4:graph-wheatstone-output-vs-microstrain",
        f"{CID}-10:graph-averaged-rms-noise-vs-samples",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(item["points"])
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        partial_res = grade(
            item,
            AttemptRequest(response={f"{first['id']}_x": str(first["x"]), f"{first['id']}_y": str(first["y"])}),
        )
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0) for p in pts},
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
