"""Electrical Power, Microgrids & Facility Energy Systems 0.4.0 validation, provenance, CSV & recalculations."""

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
COURSE = ROOT / "content/courses/power-systems-lab-energy"
CID = "power-systems-lab-energy"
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
    "pwrgrid-mit-ocw-6-061-spring-2011-syllabus",
    "pwrgrid-mit-ocw-6-061-spring-2011-calendar",
    "pwrgrid-mit-ocw-6-061-spring-2011-readings",
    "pwrgrid-mit-ocw-6-334-spring-2007-syllabus",
    "pwrgrid-mit-ocw-6-334-spring-2007-calendar",
    "pwrgrid-mit-ocw-2-60j-spring-2020-syllabus",
    "pwrgrid-mit-ocw-6-002-spring-2007-syllabus",
    "pwrgrid-openstax-uphy2-ac-power",
    "pwrgrid-openstax-uphy2-em-induction",
    "pwrgrid-pveducation-iv-curve",
    "pwrgrid-nist-tn1297-uncertainty",
}


def load_registry() -> dict[str, dict]:
    override = os.environ.get("POWER_SYSTEMS_LAB_ENERGY_SOURCE_REGISTRY")
    path = Path(override) if override else ROOT / "content/sources/registry.json"
    return {s["id"]: s for s in json.loads(path.read_text(encoding="utf-8"))["sources"]}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def feeder_vdrop_pct(
    v_ll_kv: float, p_kw: float, q_kvar: float, r_ohm: float, x_ohm: float
) -> float:
    return ((p_kw / 1000.0) * r_ohm + (q_kvar / 1000.0) * x_ohm) / (v_ll_kv**2) * 100.0


def feeder_loss_kw(
    v_ll_kv: float, p_kw: float, q_kvar: float, r_ohm: float
) -> float:
    return (((p_kw / 1000.0) ** 2 + (q_kvar / 1000.0) ** 2) / (v_ll_kv**2)) * r_ohm * 1000.0


def eval_candidate_metrics(row: dict[str, str]) -> tuple[float, float, float, float, float]:
    dv_pct = feeder_vdrop_pct(
        float(row["v_ll_kv"]),
        float(row["p_load_kw"]),
        float(row["q_load_kvar"]),
        float(row["r_feeder_ohm"]),
        float(row["x_feeder_ohm"]),
    )
    eta_inv = (float(row["p_ac_inv_kw"]) / float(row["p_dc_kw"])) * 100.0
    t_aut = (
        float(row["batt_nom_kwh"])
        * float(row["dod_max"])
        * float(row["eta_dis"])
        * (eta_inv / 100.0)
    ) / float(row["p_crit_kw"])
    i_sc = float(row["s_base_mva"]) / (
        math.sqrt(3.0) * float(row["v_ll_kv"]) * float(row["x_th_pu"])
    )
    rho_brk = i_sc / float(row["i_brk_ka"])
    euf = (float(row["w_e_kw"]) + float(row["q_h_kw"])) / float(row["q_fuel_kw"])
    return dv_pct, eta_inv, t_aut, rho_brk, euf


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/microgrid-dispatch-traces.csv")}
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/microgrid-budget-rehearsal.csv")
    }
    mg02, mg06 = traces["MG02"], traces["MG06"]
    ra = rehearsal["R_ALPHA"]

    d0_5 = math.asin(0.800 / 1.600)
    dmax_5 = math.pi - d0_5
    dcr_5 = math.acos((0.800 * (dmax_5 - d0_5)) / 1.600 + math.cos(dmax_5))

    w60 = 2.0 * math.pi * 60.0
    qc_1d = 300_000.0 * (math.tan(math.acos(0.750)) - math.tan(math.acos(0.960)))
    cdelta_1d = (qc_1d / (3.0 * w60 * (480.0**2))) * 1.0e6
    eta_max_2d = ((1500.0 * 0.850) / (1500.0 * 0.850 + 2.0 * math.sqrt(2.70 * 18.75))) * 100.0
    vr_3d = 230.0 / math.cos(w60 * math.sqrt(0.980e-3 * 11.8e-9) * 350.0)
    tanphi_4d = math.tan(math.acos(0.850))
    pmax_4d = ((1.02**2) / (2.0 * 0.200)) * (math.sqrt(1.0 + tanphi_4d**2) - tanphi_4d) * 100.0
    d0_5d = math.asin(0.750 / 1.500)
    dmax_5d = math.pi - math.asin(0.750 / 1.250)
    dcr_5d = math.acos((0.750 * (dmax_5d - d0_5d) + 1.250 * math.cos(dmax_5d)) / 1.250)
    tcr_5d = math.sqrt((4.0 * 4.50 * (dcr_5d - d0_5d)) / (w60 * 0.750))
    m_real_6d = (1.0 / (1.0 - 0.750)) / (1.0 + 0.800 / (((1.0 - 0.750) ** 2) * 40.0))
    p1_7d = 175.0 * (0.0065 / (0.0035 + 0.0065))
    i_batt_8d = (500.0 - math.sqrt(500.0**2 - 4.0 * 0.200 * 96_000.0)) / (2.0 * 0.200)
    e_pv_9d = (60.0 * 10.0) / (0.920 * 0.940 * 0.950)
    ibase_10d = 50.0 / (math.sqrt(3.0) * 13.8)
    islg_10d = (3.00 / abs(complex(3.0 * 0.050, 0.180 + 0.180 + 0.090))) * ibase_10d
    hr_11d = math.sqrt(24.5 / 0.900)
    qh_min_13d = 0.850 * (1200.0 - 360.0 / 0.450)

    t1_10 = 0.15 * (0.14 / (8.0**0.02 - 1.0))
    t2_10 = 0.30 * (0.14 / (6.0**0.02 - 1.0))

    return {
        f"{CID}-1:three-phase-active-power": (
            math.sqrt(3.0) * 480.0 * 125.0 * 0.800 / 1000.0,
            "kW",
        ),
        f"{CID}-1:pf-correction-kvar": (
            240.0 * (math.tan(math.acos(0.750)) - math.tan(math.acos(0.950))),
            "",
        ),
        f"{CID}-1:shunt-cap-delta-uf": (cdelta_1d, ""),
        f"{CID}-2:pu-base-conversion": (
            0.080 * (50.0 / 15.0) * ((13.8 / 13.2) ** 2),
            "",
        ),
        f"{CID}-2:xfmr-max-eff-load": (
            math.sqrt(3.20 / 12.80) * 1000.0 * 0.900,
            "kW",
        ),
        f"{CID}-2:xfmr-peak-eff-exact": (eta_max_2d, "%"),
        f"{CID}-3:feeder-voltage-drop-pct": (
            (3.20 * 1.80 + 1.50 * 2.40) / (12.47**2) * 100.0,
            "%",
        ),
        f"{CID}-3:surge-impedance-loading": (
            (138.0**2) / math.sqrt(1.05e-3 / 11.2e-9),
            "",
        ),
        f"{CID}-3:ferranti-hyperbolic-rise": (vr_3d, ""),
        f"{CID}-4:dc-power-flow": ((0.120 / 0.200) * 100.0, ""),
        f"{CID}-4:nr-angle-step": (-0.800 / (1.0 / 0.250), "rad"),
        f"{CID}-4:pv-nose-collapse-limit": (pmax_4d, ""),
        f"{CID}-5:swing-acceleration": ((120.0 * math.pi / (2.0 * 4.00)) * 0.800, ""),
        f"{CID}-5:eac-critical-clearing": (dcr_5, "rad"),
        f"{CID}-5:critical-clearing-time": (tcr_5d, "s"),
        f"{CID}-6:buck-inductor-ripple": (
            ((48.0 - 12.0) * 0.250) / (100e3 * 45.0e-6),
            "A",
        ),
        f"{CID}-6:boost-ccm-boundary": (
            (0.50 * (0.50**2) * 16.0) / (2.0 * 50e3) * 1e6,
            "",
        ),
        f"{CID}-6:nonideal-boost-gain": (m_real_6d, ""),
        f"{CID}-7:spwm-dc-bus-min": (
            (2.0 * math.sqrt(2.0) / math.sqrt(3.0)) * (480.0 / 0.900),
            "V",
        ),
        f"{CID}-7:droop-frequency-shift": (60.00 - 0.0050 * 80.0, "Hz"),
        f"{CID}-7:parallel-droop-sharing": (p1_7d, "kW"),
        f"{CID}-8:pv-fill-factor": ((34.4 * 9.80) / (42.0 * 10.5), ""),
        f"{CID}-8:battery-thevenin-eff": (
            ((512.0 - 120.0 * 0.160) / 512.0) * 100.0,
            "%",
        ),
        f"{CID}-8:battery-const-power-current": (i_batt_8d, "A"),
        f"{CID}-9:microgrid-autonomy-hours": (
            (1600.0 * 0.800 * 0.950 * 0.940) / 42.0,
            "h",
        ),
        f"{CID}-9:nminus1-shed-kw": (150.0 - 120.0, "kW"),
        f"{CID}-9:roundtrip-pv-recharge": (e_pv_9d, ""),
        f"{CID}-10:three-phase-fault-mva": (50.0 / 0.125, ""),
        f"{CID}-10:relay-cti-margin": (t2_10 - t1_10, "s"),
        f"{CID}-10:slg-fault-with-zf": (islg_10d, ""),
        f"{CID}-11:thd-true-pf": (
            0.960 / math.sqrt(1.0 + (math.hypot(24.0, 18.0) / 100.0) ** 2),
            "",
        ),
        f"{CID}-11:fault-loop-touch-v": ((277.0 / 0.554) * 0.080, "V"),
        f"{CID}-11:cap-parallel-resonance-order": (hr_11d, ""),
        f"{CID}-12:mg02-vdrop": (
            feeder_vdrop_pct(
                float(mg02["v_ll_kv"]),
                float(mg02["p_load_kw"]),
                float(mg02["q_load_kvar"]),
                float(mg02["r_feeder_ohm"]),
                float(mg02["x_feeder_ohm"]),
            ),
            "%",
        ),
        f"{CID}-12:mg06-autonomy": (
            (
                float(mg06["batt_nom_kwh"])
                * float(mg06["dod_max"])
                * float(mg06["eta_dis"])
                * (float(mg06["p_ac_inv_kw"]) / float(mg06["p_dc_kw"]))
            )
            / float(mg06["p_crit_kw"]),
            "h",
        ),
        f"{CID}-13:chp-euf-pct": (((420.0 + 540.0) / 1200.0) * 100.0, "%"),
        f"{CID}-13:chp-exergy-rate": (420.0 + 540.0 * (1.0 - 298.0 / 400.0), "kW"),
        f"{CID}-13:chp-fesr-breakeven-heat": (qh_min_13d, "kW"),
        f"{CID}-project-guide:rehearsal-vdrop": (
            feeder_vdrop_pct(
                float(ra["v_ll_kv"]),
                float(ra["p_load_kw"]),
                float(ra["q_load_kvar"]),
                float(ra["r_feeder_ohm"]),
                float(ra["x_feeder_ohm"]),
            ),
            "%",
        ),
        f"{CID}-project-guide:rehearsal-autonomy": (
            eval_candidate_metrics(ra)[2],
            "h",
        ),
        f"{CID}-14:voltage-upgrade-loss-ratio": ((4.16 / 12.47) ** 2, ""),
        f"{CID}-14:annual-loss-mwh": (45.0 * 0.400 * 8760.0 / 1000.0, ""),
        f"{CID}-15:identifiability-dpf-vs-thd": (
            math.sqrt((0.980 / 0.850) ** 2 - 1.0),
            "",
        ),
        f"{CID}-15:feeder-rx-degeneracy": (0.600 / 0.400, ""),
        f"{CID}-16:neutral-shift-voltage": (
            abs(
                60.0
                + 40.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 20.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            )
            * 0.75,
            "",
        ),
        f"{CID}-16:sequence-impedance-split": (
            abs(complex(0.30 + 2 * 0.05, 0.80 + 2 * 0.30)),
            "",
        ),
        f"{CID}-16:zero-sequence-current": (
            abs(
                60.0
                + 40.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 20.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            )
            / 3.0,
            "",
        ),
        f"{CID}-16:neutral-impedance-ceiling": (
            20.0
            / abs(
                60.0
                + 40.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 20.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            ),
            "",
        ),
        f"{CID}-16:neutral-shift-phase-voltage": (
            math.hypot(277.13 - 22.50, 12.99),
            "",
        ),
        f"{CID}-17:lcl-resonance-frequency": (
            math.sqrt((2.0e-3 + 1.0e-3) / (2.0e-3 * 1.0e-3 * 12.0e-6)) / (2.0 * math.pi),
            "",
        ),
        f"{CID}-17:lcl-damping-resistor": (
            1.0
            / (
                3.0
                * math.sqrt((2.0e-3 + 1.0e-3) / (2.0e-3 * 1.0e-3 * 12.0e-6))
                * 12.0e-6
            ),
            "",
        ),
        f"{CID}-17:lcl-damping-loss": (3.0 * 40.0**2 * 2.485 / 1000.0, ""),
        f"{CID}-17:frt-current-ceiling": (
            1.20 * 250000.0 / (math.sqrt(3.0) * 480.0),
            "",
        ),
        f"{CID}-17:frt-reactive-headroom": (math.sqrt(360.8**2 - 120.0**2), ""),
    }


def expected_variant_map() -> dict[str, tuple[float, str]]:
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/microgrid-budget-rehearsal.csv")
    }
    rb = rehearsal["R_BETA"]
    return {
        f"{CID}-1:three-phase-active-power": (
            math.sqrt(3.0) * 415.0 * 160.0 * 0.850 / 1000.0,
            "kW",
        ),
        f"{CID}-2:pu-base-conversion": (0.065 * (100.0 / 20.0), ""),
        f"{CID}-3:feeder-voltage-drop-pct": (
            (4.00 * 1.20 + 1.00 * 2.10) / (13.80**2) * 100.0,
            "%",
        ),
        f"{CID}-4:dc-power-flow": ((0.175 / 0.250) * 100.0, ""),
        f"{CID}-5:swing-acceleration": ((100.0 * math.pi / (2.0 * 5.00)) * 0.750, ""),
        f"{CID}-6:buck-inductor-ripple": (
            ((60.0 - 15.0) * 0.250) / (80e3 * 75.0e-6),
            "A",
        ),
        f"{CID}-7:spwm-dc-bus-min": (
            (2.0 * math.sqrt(2.0) / math.sqrt(3.0)) * (400.0 / 0.950),
            "V",
        ),
        f"{CID}-8:pv-fill-factor": ((37.0 * 10.2) / (45.0 * 11.0), ""),
        f"{CID}-9:microgrid-autonomy-hours": (
            (2000.0 * 0.850 * 0.960 * 0.950) / 50.0,
            "h",
        ),
        f"{CID}-10:three-phase-fault-mva": (25.0 / 0.080, ""),
        f"{CID}-11:thd-true-pf": (
            0.950 / math.sqrt(1.0 + (math.hypot(20.0, 15.0) / 80.0) ** 2),
            "",
        ),
        f"{CID}-13:chp-euf-pct": (((510.0 + 660.0) / 1500.0) * 100.0, "%"),
        f"{CID}-project-guide:rehearsal-vdrop": (
            feeder_vdrop_pct(
                float(rb["v_ll_kv"]),
                float(rb["p_load_kw"]),
                float(rb["q_load_kvar"]),
                float(rb["r_feeder_ohm"]),
                float(rb["x_feeder_ohm"]),
            ),
            "%",
        ),
        f"{CID}-14:voltage-upgrade-loss-ratio": ((4.16 / 13.80) ** 2, ""),
        f"{CID}-15:identifiability-dpf-vs-thd": (
            math.sqrt((0.960 / 0.800) ** 2 - 1.0),
            "",
        ),
        f"{CID}-16:neutral-shift-voltage": (
            abs(
                50.0
                + 35.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 15.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            )
            * 0.60,
            "",
        ),
        f"{CID}-16:sequence-impedance-split": (
            abs(complex(0.24 + 2 * 0.04, 0.72 + 2 * 0.24)),
            "",
        ),
        f"{CID}-16:zero-sequence-current": (
            abs(
                50.0
                + 35.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 15.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            )
            / 3.0,
            "",
        ),
        f"{CID}-16:neutral-impedance-ceiling": (
            18.0
            / abs(
                50.0
                + 35.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 15.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            ),
            "",
        ),
        f"{CID}-16:neutral-shift-phase-voltage": (
            math.hypot(277.13 - 15.00, 10.39),
            "",
        ),
        f"{CID}-17:lcl-resonance-frequency": (
            math.sqrt((1.5e-3 + 0.75e-3) / (1.5e-3 * 0.75e-3 * 10.0e-6))
            / (2.0 * math.pi),
            "",
        ),
        f"{CID}-17:lcl-damping-resistor": (
            1.0
            / (
                3.0
                * math.sqrt((1.5e-3 + 0.75e-3) / (1.5e-3 * 0.75e-3 * 10.0e-6))
                * 10.0e-6
            ),
            "",
        ),
        f"{CID}-17:lcl-damping-loss": (3.0 * 30.0**2 * 2.357 / 1000.0, ""),
        f"{CID}-17:frt-current-ceiling": (
            1.15 * 200000.0 / (math.sqrt(3.0) * 400.0),
            "",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/microgrid-dispatch-traces.csv")}
    rehearsal = {
        r["candidate_id"]: r for r in load_csv("assignments/microgrid-budget-rehearsal.csv")
    }
    mg01, mg03, mg04 = traces["MG01"], traces["MG03"], traces["MG04"]
    ra, rb = rehearsal["R_ALPHA"], rehearsal["R_BETA"]

    a3 = abs(1.0 + 0.5 * complex(8.0, 40.0) * complex(0.0, 0.0005))
    vr2 = (0.015 * 0.850 + 0.065 * math.sin(math.acos(0.850))) * 100.0
    eta2 = (1700.0 / (1700.0 + 4.00 + 20.00)) * 100.0
    dil6 = ((36.0 - 9.0) * 0.25) / (100e3 * 27.0e-6)
    ibase10 = 50000.0 / (math.sqrt(3.0) * 13.8)
    ih11 = math.sqrt(15.0**2 + 20.0**2 + 12.0**2)
    ra_metrics = eval_candidate_metrics(ra)
    rb_metrics = eval_candidate_metrics(rb)

    return {
        f"{CID}-1:delta-wye-table": {
            "i_phase": 32.0,
            "i_line": 32.0 * math.sqrt(3.0),
            "p_total": 3.0 * (32.0**2) * 12.0 / 1000.0,
            "wye_equiv": "0",
        },
        f"{CID}-2:xfmr-reg-eff-table": {
            "vr_pct": vr2,
            "eff_pct": eta2,
            "x_opt": math.sqrt(4.00 / 20.00),
            "reg_sign": "0",
        },
        f"{CID}-3:pi-abcd-table": {
            "a_mag": a3,
            "p_loss_kw": ((80.0**2 + 20.0**2) / (138.0**2)) * 8.0 * 1000.0,
            "sil_mw": (138.0**2) / 350.0,
            "ferranti_choice": "0",
        },
        f"{CID}-4:ybus-thermal-table": {
            "y22_imag": 0.05 - 4.00,
            "p_dc_mw": (0.100 / 0.250) * 100.0,
            "s_mva": math.hypot(40.0, 15.0),
            "dc_limit": "0",
        },
        f"{CID}-5:synchronous-power-table": {
            "n_sync_rpm": 1200.0,
            "p_max_pu": 1.20 / 0.80,
            "delta0_deg": math.degrees(math.asin(0.75 / 1.50)),
            "eac_choice": "0",
        },
        f"{CID}-6:converter-sizing-table": {
            "duty": 0.25,
            "delta_v_mv": (dil6 / (8.0 * 100e3 * 50.0e-6)) * 1000.0,
            "i_in_avg": 0.25 * 3.0,
            "dcm_choice": "0",
        },
        f"{CID}-7:dq0-droop-table": {
            "id_amp": 96000.0 / 480.0,
            "iq_amp": -36000.0 / 480.0,
            "freq_hz": 60.00 - 0.004 * 96.0,
            "gfm_choice": "0",
        },
        f"{CID}-8:pv-batt-table": {
            "p_mpp_w": 0.78 * 40.0 * 10.0,
            "v_oc_hot": 40.0 - 0.14 * 25.0,
            "p_loss_kw": (100.0**2) * 0.10 / 1000.0,
            "crate_choice": "0",
        },
        f"{CID}-9:dispatch-ledger-table": {
            "e_usable_kwh": 1200.0 * 0.80 * 0.95 * 0.95,
            "p_nminus1_kw": 100.0,
            "shed_kw": 25.0,
            "autonomy_choice": "0",
        },
        f"{CID}-10:fault-sequence-table": {
            "i_base_a": ibase10,
            "i_sc_3ph_a": (1.00 / 0.20) * ibase10,
            "i_slg_a": (3.00 / 0.50) * ibase10,
            "cti_choice": "0",
        },
        f"{CID}-11:harmonics-ground-table": {
            "thd_pct": ih11,
            "i_rms_a": math.hypot(100.0, ih11),
            "i_neutral_a": 45.0,
            "harm_choice": "0",
        },
        f"{CID}-12:lab-reconciliation": {
            "mg03_vdrop": feeder_vdrop_pct(
                float(mg03["v_ll_kv"]),
                float(mg03["p_load_kw"]),
                float(mg03["q_load_kvar"]),
                float(mg03["r_feeder_ohm"]),
                float(mg03["x_feeder_ohm"]),
            ),
            "mg04_eta_inv": (float(mg04["p_ac_inv_kw"]) / float(mg04["p_dc_kw"])) * 100.0,
            "mg01_autonomy": (
                float(mg01["batt_nom_kwh"])
                * float(mg01["dod_max"])
                * float(mg01["eta_dis"])
                * (float(mg01["p_ac_inv_kw"]) / float(mg01["p_dc_kw"]))
            )
            / float(mg01["p_crit_kw"]),
            "mg04_diag": "0",
        },
        f"{CID}-13:chp-hvac-table": {
            "euf_pct": 80.0,
            "fesr_pct": (1.0 - 1000.0 / (350.0 / 0.35 + 450.0 / 0.90)) * 100.0,
            "elec_saved_kw": 450.0 * (0.80 / 4.00),
            "second_law": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "ra_rho": ra_metrics[3],
            "rb_eta": rb_metrics[1],
            "rb_aut": rb_metrics[2],
            "rb_euf": rb_metrics[4],
            "decision": "0",
        },
        f"{CID}-14:sizing-tradeoff-table": {
            "i_line_low": (math.hypot(1.80, 0.80) * 1000.0) / (math.sqrt(3.0) * 4.16),
            "p_loss_high_kw": ((1.80**2 + 0.80**2) / (12.47**2)) * 0.60 * 1000.0,
            "batt_kwh_req": (80.0 * 24.0) / (0.80 * 0.95 * 0.95),
            "coupling_choice": "0",
        },
        f"{CID}-15:model-identifiability": {
            "dv1_pct": (1.00 * 0.40 + 0.50 * 0.80) / (12.47**2) * 100.0,
            "dv2_pct": (1.00 * 0.60 + 0.50 * 0.40) / (12.47**2) * 100.0,
            "loss_ratio": 0.60 / 0.40,
            "ident": "0",
        },
        f"{CID}-16:unbalanced-sequence-table": {
            "i_neutral_a": abs(
                60.0
                + 40.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 20.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            ),
            "v_neutral_v": abs(
                60.0
                + 40.0 * complex(-0.5, -math.sqrt(3.0) / 2.0)
                + 20.0 * complex(-0.5, math.sqrt(3.0) / 2.0)
            )
            * 0.75,
            "z0_mag_ohm": abs(complex(0.30 + 2 * 0.05, 0.80 + 2 * 0.30)),
            "neutral_choice": "0",
        },
        f"{CID}-17:inverter-lcl-table": {
            "f_res_hz": math.sqrt((2.0e-3 + 1.0e-3) / (2.0e-3 * 1.0e-3 * 12.0e-6))
            / (2.0 * math.pi),
            "damping_loss_kw": 3.0 * 40.0**2 * 2.485 / 1000.0,
            "i_ceiling_a": 1.20 * 250000.0 / (math.sqrt(3.0) * 480.0),
            "tradeoff_choice": "0",
        },
    }


def test_power_systems_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-2", "physics-em", "thermodynamics"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 18 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 7 and len(MANIFEST["lesson_objectives"]) == 54
    assert len(BANK) == 136 and len(CARDS) == 84 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") >= 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") >= 3
    assert len({q["type"] for q in BANK.values()}) >= 4
    assert {qid for qid, q in BANK.items() if q["type"] == "numeric"} == set(expected_numeric_map())
    lesson_qids = {
        qid
        for m in MANIFEST["modules"]
        for lesson in m["lessons"]
        for qid in lesson["question_ids"]
    }
    lesson_cids = {
        cid
        for m in MANIFEST["modules"]
        for lesson in m["lessons"]
        for cid in lesson["card_ids"]
    }
    assert lesson_qids == set(BANK)
    assert lesson_cids == {c["id"] for c in CARDS}
    for assess in MANIFEST["assessments"]:
        assert sum(BANK[qid]["points"] for qid in assess["question_ids"]) == assess["points"]

    variant_items = [q for q in BANK.values() if q.get("randomization", {}).get("seeded")]
    assert len(variant_items) == 24
    assert all(q["randomization"]["generator_id"] == "authored-variants-v1" for q in variant_items)

    assert SOURCE_MAP["course_id"] == CID
    assert len(SOURCE_MAP["modules"]) == 18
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
    for term in ("licensing", "interconnection", "energized", "tariff", "unreviewed", "formative-only"):
        assert term in scope_text


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_power_systems_numeric_items_recompute_and_grade(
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
def test_power_systems_numeric_variants_recompute_and_grade(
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
def test_power_systems_data_interpretation_items_recompute_and_grade(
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


def test_power_systems_choice_and_structured_items_grade():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            ans = str(item["solution_spec"]["answer"])
            bad = "1" if ans == "0" else "0"
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = [int(i) for i in item["solution_spec"]["answer"]]
            wrong = [i for i in range(len(item["options"])) if i not in ans] or [ans[0]]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            resp = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            first = next(iter(resp))
            bad = "1" if resp[first] == "0" else "0"
            assert grade(item, AttemptRequest(response=resp)).correct, qid
            assert not grade(item, AttemptRequest(response={**resp, first: bad})).correct, qid


def test_power_systems_csv_lab_rehearsal_and_project_candidates():
    traces = load_csv("labs/microgrid-dispatch-traces.csv")
    assert len(traces) == 6
    mg05 = next(r for r in traces if r["record_id"] == "MG05")
    assert mg05["q_load_kvar"] == ""
    assert mg05["evidence_status"] == "reactive-channel-unrecorded"

    mg04 = next(r for r in traces if r["record_id"] == "MG04")
    assert mg04["evidence_status"] == "feeder-loss-mismatch"
    mg04_eta = (float(mg04["p_ac_inv_kw"]) / float(mg04["p_dc_kw"])) * 100.0
    mg04_dv = feeder_vdrop_pct(
        float(mg04["v_ll_kv"]),
        float(mg04["p_load_kw"]),
        float(mg04["q_load_kvar"]),
        float(mg04["r_feeder_ohm"]),
        float(mg04["x_feeder_ohm"]),
    )
    assert mg04_eta == pytest.approx(85.0, abs=1e-6)
    assert mg04_dv > 8.0

    for r in load_csv("assignments/microgrid-budget-rehearsal.csv"):
        dv_pct, eta_inv, t_aut, rho_brk, euf = eval_candidate_metrics(r)
        passes = (
            dv_pct <= 2.50
            and eta_inv >= 94.0
            and t_aut >= 24.0
            and rho_brk <= 0.75
            and euf >= 0.75
        )
        assert passes is (r["candidate_id"] == "R_ALPHA")

    project_passing = []
    pb_failures = []
    for r in load_csv("assessment-specs/microgrid-budget-candidates.csv"):
        dv_pct, eta_inv, t_aut, rho_brk, euf = eval_candidate_metrics(r)
        checks = {
            "dv": dv_pct <= 3.00,
            "eta": eta_inv >= 93.0,
            "aut": t_aut >= 24.0,
            "rho": rho_brk <= 0.80,
            "euf": euf >= 0.72,
        }
        if all(checks.values()):
            project_passing.append(r["candidate_id"])
        if r["candidate_id"] == "P_B":
            pb_failures = [k for k, ok in checks.items() if not ok]
    assert project_passing == ["P_A", "P_D"]
    assert pb_failures == ["aut"]

    guide = (COURSE / "assignments/microgrid-energy-budget-project-guide.md").read_text(
        encoding="utf-8"
    )
    assert "P_A" in guide and "P_D" in guide
    assert "P_B" in guide and "21.62" in guide


def test_power_systems_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-3:symbolic-feeder-voltage-drop-ratio",
            "P * R / V^2 + Q * X / V^2",
            "(P * R + Q * X) / V",
        ),
        (
            f"{CID}-9:symbolic-microgrid-autonomy-duration",
            "(E_usable / P_load) * eta_inv",
            "E_usable / (eta_inv * P_load)",
        ),
        (
            f"{CID}-16:symbolic-zero-sequence-current",
            "I_a / 3 + I_b / 3 + I_c / 3",
            "(I_a + I_b - I_c) / 3",
        ),
        (
            f"{CID}-17:symbolic-lcl-damping-loss",
            "I_rms^2 * R_d * 3",
            "3 * I_rms * R_d",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-7:graph-inverter-fp-droop-curve",
        f"{CID}-8:graph-battery-ohmic-loss-scaling",
        f"{CID}-17:graph-lcl-damping-loss-scaling",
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
