"""Embedded Systems 0.3.0 package validation, provenance, CSV & independent recalculations."""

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
from courselab.symbolic import equivalent

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/embedded-systems"
CID = "embedded-systems"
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

I2C_RC_COEFF = 0.8473
U_LL_3 = 3.0 * (2.0 ** (1.0 / 3.0) - 1.0)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def rta_fixed_point(c_list: list[float], t_list: list[float], b_list: list[float], idx: int) -> float:
    r = c_list[idx] + b_list[idx]
    while True:
        nxt = c_list[idx] + b_list[idx] + sum(math.ceil(r / t_list[j]) * c_list[j] for j in range(idx))
        if nxt == r:
            return r
        r = nxt


def eval_embedded_node(row: dict[str, str]) -> dict[str, float]:
    u_rms = (
        float(row["c1_us"]) / float(row["t1_us"])
        + float(row["c2_us"]) / float(row["t2_us"])
        + float(row["c3_us"]) / float(row["t3_us"])
    )
    l_max = float(row["t_crit_us"]) + float(row["t_stack_us"]) + float(row["t_dma_stall_us"])
    tr_ns = I2C_RC_COEFF * float(row["i2c_rp_ohm"]) * (float(row["i2c_cbus_pf"]) * 1.0e-12) * 1.0e9
    snr_j = -20.0 * math.log10(2.0 * math.pi * float(row["f_in_hz"]) * float(row["adc_jitter_s"]))
    d_act = float(row["t_act_ms"]) / float(row["t_cycle_ms"])
    i_avg = d_act * float(row["i_act_ma"]) + (1.0 - d_act) * float(row["i_sleep_ma"])
    return {"u_rms": u_rms, "l_max": l_max, "tr_ns": tr_ns, "snr_j": snr_j, "i_avg": i_avg}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/embedded-firmware-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/embedded-node-rehearsal.csv")}

    # L1
    off1 = 11.0 * 4.0
    sz1 = 12.0
    rmw1 = (1.0 - math.exp(-2000.0 * 500.0 * (4.0 / 100.0e6) * 10.0)) * 100.0

    # L2
    ftim2 = 12.0e6 * (64.0 / 4.0) / 2.0
    arr2 = ftim2 / 25.0e3
    fmax2 = 64.0e3 / 2048.0
    fcnt2_d = (12.0e6 * 40.0 / (3.0 * 2.0)) / 4.0
    k2_d = round(fcnt2_d / 300.0e3)
    qerr2 = abs(fcnt2_d / k2_d - 300.0e3) / 300.0e3 * 100.0

    # L3
    lmax3 = (480.0 + 6.0 + 160.0 + 12.0) / 80.0
    jrel3 = (6.0 + 160.0) / 80.0
    msp3 = float(max(32 + 88, 32 + 56) + max(104 + 120, 32 + 160) + max(32 + 96, 32 + 144))

    # L4
    udma4 = 100.0 * (500.0e3 / 250.0) * 2.40e-6
    thalf4 = (250.0 / 500.0e3) * 1.0e6
    rho4 = (1.60e6 * 2.0) / 16.0e6
    bmin4 = float(math.ceil((1.60e6 * (30.0e-6 + 100.0e-6 / (1.0 - rho4))) / 16.0) * 16)

    # L5
    baud5 = 24.0e6 / (16.0 * round(24.0e6 / (16.0 * 115200.0)))
    err5 = abs(baud5 - 115200.0) / 115200.0 * 100.0
    drift5 = (0.5 - 1.0 / 16.0) / 10.5 * 100.0
    div5_d = round(20.0e6 / (8.0 * 115200.0))
    err5_d = abs(20.0e6 / (8.0 * div5_d) - 115200.0) / 115200.0
    rem5 = ((0.5 - 1.0 / 8.0) / (11.0 - 0.5) - err5_d) * 100.0

    # L6
    thalf6 = 2.0 * 1.8 + 16.0 + 4.2 + 1.0
    fspi6 = 1.0e3 / (2.0 * thalf6)
    rpmax6 = 300.0e-9 / (I2C_RC_COEFF * 180.0e-12)
    cmax6 = (300.0e-9 * 3.00e-3) / (I2C_RC_COEFF * (5.00 - 0.40)) * 1.0e12

    # L7
    sp7 = (1.0 + 5.0 + 8.0) / 16.0 * 100.0
    df7 = min(2.0 / (20.0 * 16.0), min(8.0, 2.0) / (2.0 * (13.0 * 16.0 - 2.0))) * 100.0
    lbus7 = (2.0e8 / 2.0) * (5.0 * 125.0e-9 - 2.0 * 110.0e-9)

    # L8
    snrj8 = -20.0 * math.log10(2.0 * math.pi * 15.0e3 * 6.0e-9)
    tacq8 = (2800.0 + 400.0) * 15.0e-12 * 13.0 * math.log(2.0) * 1.0e9
    sqnr8_d = 6.0206 * 14.0 + 1.761
    snrj8_d = -20.0 * math.log10(2.0 * math.pi * 40.0e3 * 400.0e-12)
    enob8 = (-10.0 * math.log10(10.0 ** (-sqnr8_d / 10.0) + 10.0 ** (-snrj8_d / 10.0)) - 1.761) / 6.0206

    # L9
    dphi9 = 360.0 * 350.0 * (25.0e-6 + 200.0e-6 / 2.0)
    q411_9 = float(round(-3.375 * 2048))
    elc9 = 1000.0 * (2.0 ** (-13) / 2.0) / (1.0 - 0.960)

    # L10
    r3_10 = rta_fixed_point([0.80, 1.00, 2.40], [2.50, 4.00, 10.00], [0.0, 0.0, 0.0], 2)
    ull4_10 = 4.0 * (2.0**0.25 - 1.0)
    hb10 = (1.0 + 0.500) * (1.0 + 0.120) * (1.0 + 0.100) * (1.0 + 0.060)

    # L11
    r2_11 = rta_fixed_point([1.0, 2.2, 4.5], [5.0, 10.0, 25.0], [0.55, 0.75, 0.0], 1)
    h11 = ((10 - 4) // 6 + 1) * 2.0 + ((10 - 7) // 10 + 1) * 3.0
    u11_d = 1.0 / 5.0 + 3.0 / 10.0 + 5.0 / 20.0
    lstar11 = (
        (5.0 - 4.0) * (1.0 / 5.0) + (10.0 - 7.0) * (3.0 / 10.0) + (20.0 - 16.0) * (5.0 / 20.0)
    ) / (1.0 - u11_d)

    # L12
    topen12 = (900.0 / 30000.0) * 1.0e3
    ecc12 = 6.0 + 1.0
    wratio12 = (46.0 / 34.0) * ((1.0 + 0.30) / (1.0 - 0.30))

    # L13
    es02, es06 = traces["ES02"], traces["ES06"]
    es02_tr = I2C_RC_COEFF * float(es02["i2c_rp_ohm"]) * float(es02["i2c_cbus_pf"]) * 1.0e-3
    es06_snr = -20.0 * math.log10(
        2.0 * math.pi * float(es06["f_in_hz"]) * float(es06["adc_aperture_jitter_s"])
    )

    # L14
    iavg14 = (20.0 * 0.040 + 0.060 + 0.005 * (12.0 - 0.040 - 0.004)) / 12.0
    tbe14 = (180.0e-6 / (0.0045 - 0.000015)) * 1.0e3

    # L15 (project guide)
    rn1 = eval_embedded_node(reh["R_NODE_1"])

    # L16 (module 14 / lesson 15)
    r2_16 = rta_fixed_point([0.25, 0.90], [1.00, 2.50], [0.0, 0.20], 1)
    tloop16 = 0.160 + r2_16 + 1.25

    # L17 (module 15 / lesson 16)
    tr17 = I2C_RC_COEFF * 3000.0 * 100.0e-3
    di17 = (3.30 - 0.40) / 1.0 - (3.30 - 0.40) / 3.0

    return {
        f"{CID}-1:mmio-word-offset": (off1, ""),
        f"{CID}-1:struct-sizeof": (sz1, ""),
        f"{CID}-1:rmw-race-probability": (rmw1, "%"),
        f"{CID}-2:pll-timer-pwm-arr": (arr2, ""),
        f"{CID}-2:pwm-max-freq-11bit": (fmax2, "kHz"),
        f"{CID}-2:pwm-quantization-error-pct": (qerr2, "%"),
        f"{CID}-3:nvic-worst-latency": (lmax3, "μs"),
        f"{CID}-3:nvic-release-jitter": (jrel3, "μs"),
        f"{CID}-3:nested-irq-stack-depth": (msp3, ""),
        f"{CID}-4:dma-offload-cpu": (udma4, "%"),
        f"{CID}-4:ping-pong-deadline": (thalf4, "μs"),
        f"{CID}-4:dma-contention-pingpong-size": (bmin4, ""),
        f"{CID}-5:uart-divider-error": (err5, "%"),
        f"{CID}-5:uart-drift-ceiling": (drift5, "%"),
        f"{CID}-5:uart-oversample8-drift-bound": (rem5, "%"),
        f"{CID}-6:spi-max-sclk": (fspi6, ""),
        f"{CID}-6:i2c-rp-max": (rpmax6, "Ω"),
        f"{CID}-6:i2c-max-capacitance-collapse": (cmax6, ""),
        f"{CID}-7:can-sample-point": (sp7, "%"),
        f"{CID}-7:can-osc-tol": (df7, "%"),
        f"{CID}-7:can-max-bus-length": (lbus7, "m"),
        f"{CID}-8:adc-jitter-snr": (snrj8, ""),
        f"{CID}-8:adc-acq-settling": (tacq8, ""),
        f"{CID}-8:adc-combined-enob": (enob8, ""),
        f"{CID}-9:q-phase-margin": (dphi9, ""),
        f"{CID}-9:q411-encode": (q411_9, ""),
        f"{CID}-9:iir-pole-limit-cycle-bound": (elc9, "mV"),
        f"{CID}-10:rms-rta-task3": (r3_10, "ms"),
        f"{CID}-10:liu-layland-4": (ull4_10, ""),
        f"{CID}-10:rms-hyperbolic-bound-product": (hb10, ""),
        f"{CID}-11:ipcp-rta-task2": (r2_11, "ms"),
        f"{CID}-11:edf-demand-bound": (h11, "ms"),
        f"{CID}-11:edf-demand-horizon": (lstar11, "ms"),
        f"{CID}-12:wwdg-window-bounds": (topen12, "ms"),
        f"{CID}-12:secded-check-bits": (ecc12, ""),
        f"{CID}-12:wwdg-min-window-ratio": (wratio12, ""),
        f"{CID}-13:es02-i2c-tr": (es02_tr, ""),
        f"{CID}-13:es06-jitter-snr": (es06_snr, ""),
        f"{CID}-14:duty-cycle-iavg": (iavg14, "mA"),
        f"{CID}-14:sleep-breakeven": (tbe14, "ms"),
        f"{CID}-project-guide:rehearsal-r1-u": (rn1["u_rms"], ""),
        f"{CID}-project-guide:rehearsal-r1-tr": (rn1["tr_ns"], ""),
        f"{CID}-15:synth-r2-rta": (r2_16, "ms"),
        f"{CID}-15:synth-end-to-end": (tloop16, "ms"),
        f"{CID}-16:ident-i2c-tr": (tr17, ""),
        f"{CID}-16:ident-iol-delta": (di17, "mA"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/embedded-firmware-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/embedded-node-rehearsal.csv")}
    es06 = traces["ES06"]
    rn2 = eval_embedded_node(reh["R_NODE_2"])

    return {
        (f"{CID}-1:mmio-word-offset", "off-02"): (19.0 * 4.0, ""),
        (f"{CID}-2:pll-timer-pwm-arr", "arr-02"): ((8.0e6 * (40.0 / 2.0) / 2.0) / 20.0e3, ""),
        (f"{CID}-3:nvic-worst-latency", "lat-02"): ((384.0 + 4.0 + 112.0 + 12.0) / 64.0, "μs"),
        (f"{CID}-4:dma-offload-cpu", "dma-02"): (100.0 * (400.0e3 / 200.0) * 3.00e-6, "%"),
        (f"{CID}-5:uart-divider-error", "uart-02"): (
            abs(16.0e6 / (16.0 * 9.0) - 115200.0) / 115200.0 * 100.0,
            "%",
        ),
        (f"{CID}-6:spi-max-sclk", "spi-02"): (
            1.0e3 / (2.0 * (2.0 * 1.25 + 12.0 + 3.50 + 1.00)),
            "",
        ),
        (f"{CID}-7:can-sample-point", "can-02"): ((1.0 + 6.0 + 9.0) / 20.0 * 100.0, "%"),
        (f"{CID}-8:adc-jitter-snr", "adc-02"): (
            -20.0 * math.log10(2.0 * math.pi * 20.0e3 * 4.0e-9),
            "",
        ),
        (f"{CID}-9:q-phase-margin", "q-02"): (
            360.0 * 250.0 * (20.0e-6 + 250.0e-6 / 2.0),
            "",
        ),
        (f"{CID}-10:rms-rta-task3", "rta-02"): (
            rta_fixed_point([0.50, 1.20, 2.60], [2.00, 5.00, 10.00], [0.0, 0.0, 0.0], 2),
            "ms",
        ),
        (f"{CID}-11:ipcp-rta-task2", "ipcp-02"): (
            rta_fixed_point([0.80, 1.80, 4.00], [4.00, 8.00, 20.00], [0.45, 0.60, 0.0], 1),
            "ms",
        ),
        (f"{CID}-12:wwdg-window-bounds", "wwdg-02"): ((720.0 / 24000.0) * 1.0e3, "ms"),
        (f"{CID}-13:es02-i2c-tr", "es06-tr"): (
            I2C_RC_COEFF * float(es06["i2c_rp_ohm"]) * float(es06["i2c_cbus_pf"]) * 1.0e-3,
            "",
        ),
        (f"{CID}-14:duty-cycle-iavg", "pwr-02"): (
            (18.0 * 0.025 + 0.050 + 0.004 * 9.970) / 10.0,
            "mA",
        ),
        (f"{CID}-project-guide:rehearsal-r1-u", "r2-u"): (rn2["u_rms"], ""),
        (f"{CID}-15:synth-r2-rta", "synth-r2-02"): (
            rta_fixed_point([0.30, 1.10], [1.00, 2.50], [0.0, 0.15], 1),
            "ms",
        ),
        (f"{CID}-16:ident-i2c-tr", "ident-02"): (I2C_RC_COEFF * 2500.0 * 120.0e-3, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/embedded-firmware-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/embedded-node-rehearsal.csv")}
    es04, es05 = traces["ES04"], traces["ES05"]
    es04_lpred = float(es04["t_isr_stack_us"]) + float(es04["t_isr_exec_us"]) + float(es04["t_crit_max_us"])
    es05_snr = -20.0 * math.log10(2.0 * math.pi * float(es05["f_in_hz"]) * float(es05["adc_aperture_jitter_s"]))
    rn1 = eval_embedded_node(reh["R_NODE_1"])
    rn2 = eval_embedded_node(reh["R_NODE_2"])
    i_avg14 = (20.0 * 0.040 + 0.060 + 0.005 * (12.0 - 0.040 - 0.004)) / 12.0

    return {
        f"{CID}-1:bitfield-bsrr-table": {
            "ctrl_dec": (0x1A34 & ~0xF0) | (12 << 4),
            "bsrr_dec": (1 << 6) | (1 << 18),
            "rmw_choice": "0",
        },
        f"{CID}-2:timer-config-table": {
            "f_cnt_khz": 48000.0 / 6.0,
            "f_pwm_khz": 48000.0 / (6.0 * 1000.0),
            "duty_pct": 100.0 * 325.0 / 1000.0,
            "center_effect": "0",
        },
        f"{CID}-3:tail-chain-table": {
            "total_cycles": 12 + 90 + 6 + 70 + 12,
            "saved_cycles": (12 + 12) - 6,
            "tie_rule": "0",
        },
        f"{CID}-4:spsc-cache-table": {
            "spsc_used": (5 - 54) & 63,
            "spsc_free": 63 - ((5 - 54) & 63),
            "cache_lines": 512 / 32,
            "rx_cache_op": "0",
        },
        f"{CID}-5:uart-framing-table": {
            "goodput_pct": 100.0 * 8.0 / 11.0,
            "byte_rate": 921600.0 / 11.0,
            "frame_us": (11.0 / 921600.0) * 1.0e6,
            "drift_cause": "0",
        },
        f"{CID}-6:i2c-window-table": {
            "rp_min_ohm": (3.30 - 0.40) / 0.0030,
            "tr_ns": I2C_RC_COEFF * 1500.0 * 180.0e-3,
            "iol_ma": (3.30 - 0.40) / 1.5,
            "c_over_limit": "0",
        },
        f"{CID}-7:can-stuffing-table": {
            "tq_ns": 100.0,
            "max_bits": 47 + 8 * 8 + (34 + 64 - 1) // 4,
            "frame_us": float(47 + 8 * 8 + (34 + 64 - 1) // 4),
            "arb_winner": "0",
        },
        f"{CID}-8:adc-enob-table": {
            "lsb_mv": 4096.0 / (2**14),
            "snr_ideal": 6.0206 * 14 + 1.761,
            "enob": (75.5 - 1.761) / 6.0206,
            "dac_droop": "0",
        },
        f"{CID}-9:q-mac-table": {
            "q_max": 4.0 - 2.0 ** (-13),
            "guard_bits": 7,
            "acc_bits": 39,
            "sat_reason": "0",
        },
        f"{CID}-10:rms-audit-table": {
            "u_tot": 0.80 / 2.50 + 1.00 / 4.00 + 2.40 / 10.00,
            "u_ll3": U_LL_3,
            "r2_ms": rta_fixed_point([0.80, 1.00, 2.40], [2.50, 4.00, 10.00], [0.0, 0.0, 0.0], 1),
            "ll_verdict": "0",
        },
        f"{CID}-11:edf-stack-table": {
            "edf_margin": 1.0 - 0.90,
            "psp_bytes": 768 + 200,
            "msp_bytes": 3 * 256,
            "pip_vs_ipcp": "0",
        },
        f"{CID}-12:fault-containment-table": {
            "t_close_min_ms": (3000.0 / 50000.0) * 1.0e3,
            "crc_burst_bits": 16,
            "crc_rand_prob": 2.0 ** (-16),
            "osc_choice": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "es04_lpred": es04_lpred,
            "es04_excess": float(es04["measured_worst_latency_us"]) - es04_lpred,
            "es05_snr_pred": es05_snr,
            "es04_diag": "0",
        },
        f"{CID}-14:battery-dvfs-table": {
            "life_days": (1200.0 / i_avg14) / 24.0,
            "edyn_orig_uj": 90.0,
            "edyn_dvfs_uj": 90.0 * (1.2 / 1.8) ** 2,
            "race_vs_dvfs": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_lmax": rn1["l_max"],
            "r1_snr": rn1["snr_j"],
            "r1_iavg": rn1["i_avg"],
            "r2_iavg": rn2["i_avg"],
            "reh_decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "tr_ns": I2C_RC_COEFF * 1800.0 * 150.0e-3,
            "iol_ma": (3.30 - 0.40) / 1.8,
            "snr_db": -20.0 * math.log10(2.0 * math.pi * 8000.0 * 5.0e-9),
            "life_h": 800.0 / 0.250,
        },
        f"{CID}-16:model-identifiability-table": {
            "iol_a": (3.30 - 0.40) / 3.0,
            "iol_b": (3.30 - 0.40) / 1.0,
            "snr_drop_db": 20.0,
            "pin_probe": "0",
        },
    }


def test_embedded_systems_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.3.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "digital-electronics",
        "programming",
        "circuits-2",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 118 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "embedded-systems-ref-mit-ocw-6-004",
        "embedded-systems-ref-mit-ocw-6-033",
        "embedded-systems-ref-mit-ocw-6-172",
        "embedded-systems-ref-mit-ocw-2-737",
        "embedded-systems-ref-freertos-kernel",
        "embedded-systems-ref-riscv-unpriv",
        "embedded-systems-ref-ti-i2c-pullup",
        "embedded-systems-ref-ti-can-intro",
        "embedded-systems-ref-adi-adc-dac",
        "embedded-systems-ref-libretexts-digital",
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
    for term in ("unreviewed", "formative-only", "iso 26262", "do-178c", "fda"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"live mains wiring|high-voltage switching recipe|patient stimulation protocol)\b",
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
def test_embedded_systems_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_embedded_systems_variant_items_recompute_and_grade(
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
def test_embedded_systems_data_interpretation_items_recompute_and_grade(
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


def test_embedded_systems_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            assert len(item["options"]) == 4
            assert len(set(item["options"])) == 4
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            assert len(item["options"]) == 4
            assert len(set(item["options"])) == 4
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_embedded_systems_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/embedded-firmware-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"hse-crystal-sweep", "rc-oscillator-sweep"}

    for row in traces:
        f_pwm = float(row["f_clk_hz"]) / (float(row["prescaler"]) * float(row["arr_counts"]))
        assert f_pwm == pytest.approx(float(row["measured_pwm_freq_hz"]), abs=0.1)
        l_pred = float(row["t_isr_stack_us"]) + float(row["t_isr_exec_us"]) + float(row["t_crit_max_us"])
        if row["evidence_status"] == "timing-budget-mismatch":
            assert abs(float(row["measured_worst_latency_us"]) - l_pred) > 5.0
        else:
            assert float(row["measured_worst_latency_us"]) == pytest.approx(l_pred, abs=0.02)
        tr_us = I2C_RC_COEFF * float(row["i2c_rp_ohm"]) * float(row["i2c_cbus_pf"]) * 1.0e-6
        assert tr_us == pytest.approx(float(row["measured_i2c_tr_us"]), abs=1.0e-4)

    es05 = next(r for r in traces if r["record_id"] == "ES05")
    assert es05["measured_jitter_snr_db"] == ""
    assert es05["evidence_status"] == "adc-channel-unrecorded"

    for row in load_csv("assignments/embedded-node-rehearsal.csv"):
        m = eval_embedded_node(row)
        passes = (
            m["u_rms"] <= U_LL_3
            and m["l_max"] <= 25.0
            and m["tr_ns"] <= 300.0
            and m["snr_j"] >= 70.0
            and m["i_avg"] <= 1.50
        )
        assert passes is (row["candidate_id"] == "R_NODE_1")

    project_passing = []
    for row in load_csv("assessment-specs/embedded-node-candidates.csv"):
        m = eval_embedded_node(row)
        passes = (
            m["u_rms"] <= U_LL_3
            and m["l_max"] <= 25.0
            and m["tr_ns"] <= 300.0
            and m["snr_j"] >= 70.0
            and m["i_avg"] <= 1.50
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_E1", "P_E4"]

    guide = (COURSE / "assignments/embedded-node-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_E1", "P_E2", "P_E3", "P_E4"):
        assert cid in guide
    assert "355.87" in guide


def test_embedded_systems_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-pwm-average-voltage",
            "(t_on / T_pwm) * V_cc",
            "V_cc * T_pwm / t_on",
        ),
        (
            f"{CID}-5:symbolic-uart-baud-divisor",
            "(f_clk / baud) / 16",
            "16 * f_clk / baud",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic" and item["points"] == 2
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(2.0), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(2.0), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-2:graph-pwm-average-voltage-vs-duty-cycle",
        f"{CID}-4:graph-dma-ring-buffer-occupancy",
    ):
        item = BANK[qid]
        assert item["type"] == "graph" and item["points"] == 3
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
        assert full_res.score == pytest.approx(3.0)
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + 50.0),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + 50.0),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{
                f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
            **{
                f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0)
                for p in pts
            },
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
