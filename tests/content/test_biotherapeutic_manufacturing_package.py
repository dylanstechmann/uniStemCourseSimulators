"""Biotherapeutic Manufacturing 0.2.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/biotherapeutic-manufacturing"
CID = "biotherapeutic-manufacturing"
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

G_ACCEL = 9.80665


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_train_candidate(row: dict[str, str]) -> dict[str, float]:
    q_sig = float(row["feed_flow_l_h"]) / float(row["sigma_area_m2"])
    ncyc = (
        float(row["bioreactor_vol_l"])
        * float(row["titer_g_l"])
        * float(row["harvest_yield"])
    ) / (float(row["dbc_10_g_l"]) * float(row["col_vol_l"]))
    csalt = float(row["initial_salt_mm"]) * math.exp(
        -float(row["diavolumes_nd"]) * (1.0 - float(row["salt_sieving_sigma"]))
    )
    hcp = float(row["load_hcp_ppm"]) / (float(row["cf_capture"]) * float(row["cf_polish"]))
    mu = float(row["cqa_mean_pct"])
    sigma = float(row["cqa_sigma_pct"])
    cpk = min(
        (float(row["cqa_usl_pct"]) - mu) / (3.0 * sigma),
        (mu - float(row["cqa_lsl_pct"])) / (3.0 * sigma),
    )
    return {"q_sig": q_sig, "ncyc": ncyc, "csalt": csalt, "hcp": hcp, "cpk": cpk}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/downstream-train-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/purification-train-rehearsal.csv")}

    # L1
    t1 = [0.0, 48.0, 96.0, 144.0, 192.0]
    xv1 = [1.0, 5.0, 14.0, 22.0, 20.0]
    ivcd1 = sum(0.5 * (xv1[i] + xv1[i + 1]) * (t1[i + 1] - t1[i]) for i in range(4))
    p1 = 1.0e-3 * 1.25 * ivcd1
    td1 = math.log(2.0) / (math.log(2.50 / 0.40) / 36.0)
    mu_net1 = 0.0450 - 0.0050
    dxv1_lp = 0.50 * math.exp(mu_net1 * 96.0) - 0.50
    p1_lp = 1.0e-3 * (40.0 * dxv1_lp + 1.20 * (dxv1_lp / mu_net1))

    # L2
    db2 = 0.022 - (1.0 - 0.96) * 0.060
    fb2 = 500.0 * db2
    mp2 = 1450.0 * 4.20 - 1000.0 * 0.80
    f_exp2 = ((0.035 * 1000.0 * 2.00) / (0.35 * 250.0)) * math.exp(0.035 * 40.0)

    # L3
    kla3 = (0.320 * 25.0) / (0.210 - 0.070)
    nu3 = 1.20e-3 / 1010.0
    eps3 = 85.0 / 1010.0
    eta3 = ((nu3**3 / eps3) ** 0.25) * 1.0e6
    kla_scale3 = 42.0 * (4.00 ** (0.45 - 0.60))

    # L4
    omega4 = 2.0 * math.pi * (5400.0 / 60.0)
    sigma4 = (
        2.0 * math.pi * 80.0 * omega4**2 * (0.200**3 - 0.080**3)
    ) / (3.0 * G_ACCEL * math.tan(math.radians(40.0)))
    q2_4 = 180.0 * (sigma4 / 1200.0)
    d50_scale4 = 0.850 * (5000.0 / 4000.0) * math.sqrt((1200.0 / 900.0) * (1.65 / 1.10))

    # L5
    a5 = 1.20 * (2400.0 / 180.0 + 2400.0 / (140.0 * 2.50))
    slope5 = (40.0 / 0.800 - 10.0 / 0.350) / (40.0 - 10.0)
    vmax5 = 1.0 / slope5
    j_decay5 = 600.0 / (1.0 + (600.0 * 1.50) / 450.0) ** 2

    # L6
    nd6 = -math.log(0.250 / 150.0) / (1.0 - 0.040)
    vd6 = nd6 * 80.0
    j6 = 28.0 * math.log(240.0 / 60.0)
    j_lev6 = (
        (36.0 / math.log(260.0 / 65.0))
        * (((1.60 / 0.40) / (0.40 / 0.20)) ** (1.0 / 3.0))
        * math.log(260.0 / 130.0)
    )

    # L7
    q7 = (85.0 * 0.450 * 2.50) / (1.0 + 0.450 * 2.50)
    uopt7 = math.sqrt(1.80 / 0.0020)
    q7_shock = (96.0 * 0.500 * 4.00) / (1.0 + 0.500 * 4.00)
    u_shock7 = 180.0 / (0.38 + q7_shock / 4.00)

    # L8
    dbc8 = 2.80 * (56.0 - 0.38 * 2.50) / 2.50
    dp2_8 = 0.090 * (30.0 / 15.0) ** 2
    v10_8 = (60.0 * 5.00) / 3.00 - (45.0 * math.log(9.0)) / (2.20 * 3.00)

    # L9
    margin9 = (4.80 + 5.00 + 5.40) - (8.40 + 6.00)
    t9_min = (4.50 * math.log(10.0)) / 0.230
    lrv_cap9 = -math.log10((1.0 - 1.0e-4) * ((10.0 ** (-4.50)) ** 2) + 1.0e-4 * (0.50**2))

    # L10
    y_tot10 = 0.94 * 0.88 * 0.92 * 0.95
    m_harv10 = 4.50 / y_tot10
    hcp_out10 = 2400.0 / (0.90 / 0.015)
    t_max10 = 0.0250 / (6.00e-6 * 80.0 * (1.0 - 0.0250))

    # L11
    ncyc11 = 8400.0 / (42.0 * 40.0)
    vbuf11 = ncyc11 * 22.0 * 40.0 + 7.0 * 60.0
    vwfi11 = 4800.0 * (1.0 - 1.0 / 12.0)
    v_chase11 = 9.00 * math.log(9.00 / (120.0 * (1.0 - 0.990)))

    # L12
    cpk12 = min((100.0 - 98.2) / (3.0 * 0.45), (98.2 - 95.0) / (3.0 * 0.45))
    y_corner12 = 92.0 - 1.8 * 1.0 - 2.4 * 1.0 - 1.5 * 1.0 - 0.8 * 1.0 - 0.6 * 1.0
    sigma_y12 = math.sqrt(
        (-1.50 * 0.20) ** 2
        + (-1.20 * 0.25) ** 2
        + 2.0 * 0.50 * (-1.50 * 0.20) * (-1.20 * 0.25)
        + 0.20**2
    )
    cpk_obs12 = min(
        (100.00 - 97.60) / (3.0 * sigma_y12),
        (97.60 - 95.00) / (3.0 * sigma_y12),
    )

    # L13
    bm02, bm06 = traces["BM02"], traces["BM06"]
    bm02_ycent = math.exp(-0.040 * float(bm02["feed_flow_l_h"]) / float(bm02["sigma_area_m2"]))
    bm06_salt = float(bm06["initial_salt_mm"]) * math.exp(
        -float(bm06["diavolumes_nd"]) * (1.0 - float(bm06["salt_sieving_sigma"]))
    )

    # L14
    ncyc14 = (2000.0 * 4.50 * 0.94) / (45.0 * 40.0)
    j14 = 25.0 * math.log(220.0 / 70.0)
    atff14 = 1600.0 / (j14 * 3.0)

    # L15 (project guide rehearsal)
    r1m = eval_train_candidate(reh["R_TRAIN_1"])
    r2m = eval_train_candidate(reh["R_TRAIN_2"])

    # L16
    titer16 = 1.0e-3 * 1.20 * 4200.0
    y_tot16 = 0.94 * 0.96 * 0.91 * 0.93 * 0.97
    m_pur16 = (2000.0 * titer16) * y_tot16 / 1000.0
    ncyc16 = (2000.0 * titer16 * 0.94 * 0.96) / (45.0 * 40.0)
    vbuf16 = ncyc16 * 25.0 * 40.0 + 7.0 * 100.0

    # L17
    q1_high17 = (75.0 * 0.500 * 8.00) / (1.0 + 0.500 * 8.00)
    q2_high17 = (125.0 * 0.250 * 8.00) / (1.0 + 0.250 * 8.00)

    return {
        f"{CID}-1:batch-titer-gl": (p1, "g/L"),
        f"{CID}-1:doubling-time-h": (td1, "h"),
        f"{CID}-1:luedeking-piret-titer": (p1_lp, "g/L"),
        f"{CID}-2:perfusion-bleed-lh": (fb2, "L/h"),
        f"{CID}-2:fedbatch-mass-g": (mp2, "g"),
        f"{CID}-2:fedbatch-exp-feed": (f_exp2, "L/h"),
        f"{CID}-3:required-kla": (kla3, "1/h"),
        f"{CID}-3:kolmogorov-eta": (eta3, "μm"),
        f"{CID}-3:scaleup-tip-speed-kla": (kla_scale3, "1/h"),
        f"{CID}-4:disc-sigma-m2": (sigma4, "m^2"),
        f"{CID}-4:scaled-feed-lh": (q2_4, "L/h"),
        f"{CID}-4:centrifuge-d50-speed-scaling": (d50_scale4, "μm"),
        f"{CID}-5:depth-area-m2": (a5, "m^2"),
        f"{CID}-5:vmax-bench-l": (vmax5, "L"),
        f"{CID}-5:standard-blocking-flux-decay": (j_decay5, "L/m^2/h"),
        f"{CID}-6:df-buffer-l": (vd6, "L"),
        f"{CID}-6:film-flux-lmh": (j6, "L/m^2/h"),
        f"{CID}-6:tff-leveque-flux-scaling": (j_lev6, "L/m^2/h"),
        f"{CID}-7:langmuir-q-gl": (q7, "g/L"),
        f"{CID}-7:van-deemter-uopt": (uopt7, "cm/h"),
        f"{CID}-7:langmuir-shock-velocity": (u_shock7, "cm/h"),
        f"{CID}-8:dbc10-gl": (dbc8, "g/L"),
        f"{CID}-8:scaled-dp-mpa": (dp2_8, "MPa"),
        f"{CID}-8:thomas-breakthrough-volume": (v10_8, "L"),
        f"{CID}-9:lrv-margin": (margin9, ""),
        f"{CID}-9:inactivation-time-min": (t9_min, "min"),
        f"{CID}-9:subpopulation-lrv-cap": (lrv_cap9, ""),
        f"{CID}-10:harvest-mass-kg": (m_harv10, "kg"),
        f"{CID}-10:hcp-out-ppm": (hcp_out10, ""),
        f"{CID}-10:second-order-aggregation-hold": (t_max10, "h"),
        f"{CID}-11:batch-buffer-l": (vbuf11, "L"),
        f"{CID}-11:inline-wfi-l": (vwfi11, "L"),
        f"{CID}-11:holdup-chase-volume": (v_chase11, "L"),
        f"{CID}-12:cpk-index": (cpk12, ""),
        f"{CID}-12:rsm-corner-y": (y_corner12, ""),
        f"{CID}-12:correlated-cpp-cpk": (cpk_obs12, ""),
        f"{CID}-13:bm02-ycent": (bm02_ycent, ""),
        f"{CID}-13:bm06-residual-salt": (bm06_salt, ""),
        f"{CID}-14:coupled-cycles": (ncyc14, ""),
        f"{CID}-14:coupled-tff-area": (atff14, "m^2"),
        f"{CID}-project-guide:rehearsal-r1-ncyc": (r1m["ncyc"], ""),
        f"{CID}-project-guide:rehearsal-r1-cpk": (r1m["cpk"], ""),
        f"{CID}-project-guide:rehearsal-r2-qsig": (r2m["q_sig"], ""),
        f"{CID}-15:synth-purified-kg": (m_pur16, "kg"),
        f"{CID}-15:synth-buffer-l": (vbuf16, "L"),
        f"{CID}-16:discrim-q1-high": (q1_high17, "g/L"),
        f"{CID}-16:discrim-delta-q": (abs(q2_high17 - q1_high17), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/downstream-train-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/purification-train-rehearsal.csv")}

    t1 = [0.0, 48.0, 96.0, 144.0, 192.0]
    xv1v = [0.8, 4.2, 12.6, 19.4, 17.0]
    ivcd1v = sum(0.5 * (xv1v[i] + xv1v[i + 1]) * (t1[i + 1] - t1[i]) for i in range(4))
    omega4v = 2.0 * math.pi * (4800.0 / 60.0)
    sigma4v = (
        2.0 * math.pi * 90.0 * omega4v**2 * (0.220**3 - 0.090**3)
    ) / (3.0 * G_ACCEL * math.tan(math.radians(42.0)))
    bm06 = traces["BM06"]
    r2m = eval_train_candidate(reh["R_TRAIN_2"])

    return {
        (f"{CID}-1:batch-titer-gl", "titer-02"): (1.0e-3 * 1.30 * ivcd1v, "g/L"),
        (f"{CID}-2:perfusion-bleed-lh", "bleed-02"): (
            400.0 * (0.024 - (1.0 - 0.95) * 0.075),
            "L/h",
        ),
        (f"{CID}-3:required-kla", "kla-02"): ((0.280 * 30.0) / (0.205 - 0.065), "1/h"),
        (f"{CID}-4:disc-sigma-m2", "sigma-02"): (sigma4v, "m^2"),
        (f"{CID}-5:depth-area-m2", "area-02"): (
            1.25 * (3000.0 / 200.0 + 3000.0 / (125.0 * 3.0)),
            "m^2",
        ),
        (f"{CID}-6:df-buffer-l", "vd-02"): (
            (-math.log(0.500 / 200.0) / (1.0 - 0.050)) * 120.0,
            "L",
        ),
        (f"{CID}-7:langmuir-q-gl", "lang-02"): (
            (92.0 * 0.350 * 3.00) / (1.0 + 0.350 * 3.00),
            "g/L",
        ),
        (f"{CID}-8:dbc10-gl", "dbc-02"): (
            3.20 * (74.0 - 0.40 * 4.00) / 4.00,
            "g/L",
        ),
        (f"{CID}-9:lrv-margin", "lrv-02"): (
            (4.50 + 4.90 + 5.20) - (8.10 + 5.50),
            "",
        ),
        (f"{CID}-10:harvest-mass-kg", "harv-02"): (
            5.00 / (0.92 * 0.85 * 0.90 * 0.96),
            "kg",
        ),
        (f"{CID}-11:batch-buffer-l", "vbuf-02"): (
            (9600.0 / (40.0 * 40.0)) * 20.0 * 40.0 + 8.0 * 75.0,
            "L",
        ),
        (f"{CID}-12:cpk-index", "cpk-02"): (
            min((100.0 - 97.6) / (3.0 * 0.50), (97.6 - 95.0) / (3.0 * 0.50)),
            "",
        ),
        (f"{CID}-13:bm02-ycent", "bm06-ycent"): (
            math.exp(-0.040 * float(bm06["feed_flow_l_h"]) / float(bm06["sigma_area_m2"])),
            "",
        ),
        (f"{CID}-14:coupled-cycles", "cyc-02"): (
            (2000.0 * 6.00 * 0.92) / (46.0 * 40.0),
            "",
        ),
        (f"{CID}-project-guide:rehearsal-r1-ncyc", "r2-ncyc"): (r2m["ncyc"], ""),
        (f"{CID}-15:synth-purified-kg", "synth-02"): (
            (1800.0 * 1.0e-3 * 1.15 * 3800.0) * (0.95 * 0.95 * 0.90 * 0.92 * 0.98) / 1000.0,
            "kg",
        ),
        (f"{CID}-16:discrim-q1-high", "m1-02"): (
            (80.0 * 0.400 * 10.0) / (1.0 + 0.400 * 10.0),
            "g/L",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/downstream-train-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/purification-train-rehearsal.csv")}

    t1 = [0.0, 48.0, 96.0, 144.0, 192.0]
    xv1 = [1.0, 5.0, 14.0, 22.0, 20.0]
    ivcd1 = sum(0.5 * (xv1[i] + xv1[i + 1]) * (t1[i + 1] - t1[i]) for i in range(4))
    db2 = 0.022 - (1.0 - 0.96) * 0.060
    omega4 = 2.0 * math.pi * (5400.0 / 60.0)
    sigma4 = (
        2.0 * math.pi * 80.0 * omega4**2 * (0.200**3 - 0.080**3)
    ) / (3.0 * G_ACCEL * math.tan(math.radians(40.0)))
    vg50_4 = (1800.0 / (1000.0 * 3600.0)) / (2.0 * sigma4)
    d50_4 = math.sqrt((18.0 * 1.20e-3 * vg50_4) / (60.0 * G_ACCEL)) * 1.0e6
    slope5 = (40.0 / 0.800 - 10.0 / 0.350) / (40.0 - 10.0)
    vmax5 = 1.0 / slope5
    q0_5 = 1.0 / ((10.0 / 0.350) - slope5 * 10.0)
    nd6 = -math.log(0.250 / 150.0) / (1.0 - 0.040)
    hmin7 = 0.030 + 2.0 * math.sqrt(1.80 * 0.0020)
    y_tot10 = 0.94 * 0.88 * 0.92 * 0.95
    vbuf11 = (8400.0 / (42.0 * 40.0)) * 22.0 * 40.0 + 7.0 * 60.0
    bm03, bm04 = traces["BM03"], traces["BM04"]
    r1m = eval_train_candidate(reh["R_TRAIN_1"])
    r2m = eval_train_candidate(reh["R_TRAIN_2"])
    j14 = 25.0 * math.log(220.0 / 70.0)
    km17 = (28.0 - 14.0) / math.log(100.0 / 50.0)

    return {
        f"{CID}-1:ivcd-metabolic-table": {
            "ivcd": ivcd1,
            "qs": 1000.0 * 22.0 / ivcd1,
            "stationary": "0",
        },
        f"{CID}-2:perfusion-metrics-table": {
            "cspr": ((0.060 + db2) / 45.0) * 1000.0,
            "sty": 0.060 * 1.85,
            "washout": "0",
        },
        f"{CID}-3:scaleup-transfer-table": {
            "kla_scaled": 45.0 * (1.80**0.40) * (1.44**0.50),
            "vtip": math.pi * 2.0 * 0.45,
            "our_val": 0.320 * 25.0,
            "conflict": "0",
        },
        f"{CID}-4:centrifuge-cutoff-table": {
            "q_sigma": 1800.0 / sigma4,
            "d50_um": d50_4,
            "lysis": "0",
        },
        f"{CID}-5:filtration-diagnostics-table": {
            "j0_lmh": (q0_5 * 60.0) / 0.0025,
            "vmax_lm2": vmax5 / 0.0025,
            "alpha_1e11": ((2.0 * 1.00e5 * 1.80e4) / (1.20e-3 * 4.00)) / 1.0e11,
            "mech": "0",
        },
        f"{CID}-6:tff-ufdf-table": {
            "tmp_mpa": 0.5 * (0.220 + 0.080) - 0.015,
            "c_opt": 240.0 / math.e,
            "y_df_pct": 100.0 * math.exp(-nd6 * (1.0 - 0.996)),
            "regime": "0",
        },
        f"{CID}-7:chrom-plate-table": {
            "hmin_mm": hmin7 * 10.0,
            "plates_n": 20.0 / hmin7,
            "q1_comp": (85.0 * 0.450 * 2.50) / (1.0 + 0.450 * 2.50 + 0.800 * 1.20),
            "front": "0",
        },
        f"{CID}-8:breakthrough-lub-table": {
            "tau_min": (20.0 / 240.0) * 60.0,
            "lub_cm": 20.0 * (1.0 - 42.0 / 52.5),
            "scale_rule": "0",
        },
        f"{CID}-9:clearance-balance-table": {
            "lrv_step": math.log10((400.0 * 2.50e7) / (50.0 * 1.00e3)),
            "res_log10": 8.40 - (4.80 + 5.00 + 5.40),
            "ortho": "0",
        },
        f"{CID}-10:cqa-accounting-table": {
            "y_overall_pct": y_tot10 * 100.0,
            "cf_step": 0.90 / 0.015,
            "mono_pct": 100.0 * 94.0 / (94.0 + 1.20),
            "pareto": "0",
        },
        f"{CID}-11:resource-sizing-table": {
            "n_cyc": 8400.0 / (42.0 * 40.0),
            "n_bags": float(math.ceil(vbuf11 / 800.0)),
            "inline": "0",
        },
        f"{CID}-12:qbd-cpk-table": {
            "cp": (100.0 - 95.0) / (6.0 * 0.45),
            "sigma_y": math.sqrt((4.0 * 0.15) ** 2 + (-3.0 * 0.20) ** 2),
            "par_ds": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "bm03_ycent": math.exp(-0.040 * float(bm03["feed_flow_l_h"]) / float(bm03["sigma_area_m2"])),
            "bm03_ncyc": float(bm03["load_mass_g"]) / (float(bm03["dbc_10_g_l"]) * float(bm03["col_vol_l"])),
            "bm04_ycap": float(bm04["eluted_mass_g"]) / float(bm04["load_mass_g"]),
            "bm04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "vbuf_chrom": ((2000.0 * 4.50 * 0.94) / (45.0 * 40.0)) * 24.0 * 40.0,
            "flux_j": j14,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_csalt": r1m["csalt"],
            "r2_csalt": r2m["csalt"],
            "r1_hcp": r1m["hcp"],
            "r2_hcp": r2m["hcp"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "titer_gl": 1.0e-3 * 1.20 * 4200.0,
            "csalt_mm": 150.0 * math.exp(-7.0 * (1.0 - 0.04)),
            "hcp_ppm": 20000.0 / (50.0 * 45.0),
            "asymp": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "km_lmh": km17,
            "cw_gl": 50.0 * math.exp(28.0 / km17),
            "do_probe": "0",
        },
    }


def test_biotherapeutic_manufacturing_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "biochemistry",
        "cell-biology",
        "bioreactors",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statistics"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == actual_variant_keys
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        f"{CID}-ref-mit-10-442-home",
        f"{CID}-ref-mit-10-442-syllabus",
        f"{CID}-ref-mit-10-442-calendar",
        f"{CID}-ref-mit-10-442-readings",
        f"{CID}-ref-mit-20-320-home",
        f"{CID}-ref-mit-20-320-syllabus",
        f"{CID}-ref-mit-10-37-syllabus",
        f"{CID}-ref-mit-10-302-syllabus",
        f"{CID}-ref-libretexts-chrom",
        f"{CID}-ref-libretexts-bioeng",
        f"{CID}-ref-nist-handbook-cpk",
        f"{CID}-ref-nist-handbook-spc",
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
            assert CID in src["mapped_courses"]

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
    for term in ("unreviewed", "formative-only", "clinical", "fda", "ema", "lot release", "dosing"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:patient dosing|phase [123] trial|fda approval|ema approval|"
        r"ind submission|nda submission|wet-lab inoculation recipe)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_biotherapeutic_manufacturing_numeric_items_recompute_and_grade(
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
def test_biotherapeutic_manufacturing_variant_items_recompute_and_grade(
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
def test_biotherapeutic_manufacturing_data_interpretation_items_recompute_and_grade(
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


def test_biotherapeutic_manufacturing_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_biotherapeutic_manufacturing_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/downstream-train-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"resin-load-sweep", "flux-diafiltration-sweep"}

    for row in traces:
        y_cent_pred = math.exp(-0.040 * float(row["feed_flow_l_h"]) / float(row["sigma_area_m2"]))
        assert y_cent_pred == pytest.approx(float(row["harv_recovery_frac"]), abs=1e-4)
        y_cap_calc = float(row["eluted_mass_g"]) / float(row["load_mass_g"])
        if row["evidence_status"] == "capture-yield-mismatch":
            assert abs(float(row["reported_cap_yield"]) - y_cap_calc) > 0.05
        else:
            assert float(row["reported_cap_yield"]) == pytest.approx(y_cap_calc, abs=1e-4)
        s_pred = float(row["initial_salt_mm"]) * math.exp(
            -float(row["diavolumes_nd"]) * (1.0 - float(row["salt_sieving_sigma"]))
        )
        assert s_pred == pytest.approx(float(row["residual_salt_mm"]), abs=1e-4)

    bm05 = next(r for r in traces if r["record_id"] == "BM05")
    assert bm05["post_tff_hcp_ppm"] == ""
    assert bm05["evidence_status"] == "hcp-channel-unrecorded"

    for row in load_csv("assignments/purification-train-rehearsal.csv"):
        m = eval_train_candidate(row)
        passes = (
            m["q_sig"] <= 3.00
            and m["ncyc"] <= 6.00
            and m["csalt"] <= 0.50
            and m["hcp"] <= 10.0
            and m["cpk"] >= 1.33
        )
        assert passes is (row["candidate_id"] == "R_TRAIN_1")

    project_passing = []
    for row in load_csv("assessment-specs/purification-train-candidates.csv"):
        m = eval_train_candidate(row)
        passes = (
            m["q_sig"] <= 3.00
            and m["ncyc"] <= 6.00
            and m["csalt"] <= 0.50
            and m["hcp"] <= 10.0
            and m["cpk"] >= 1.33
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_B1", "P_B4"]

    guide = (COURSE / "assignments/purification-train-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_B1", "P_B2", "P_B3", "P_B4"):
        assert cid in guide
    assert "15.0" in guide


def test_biotherapeutic_manufacturing_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-10:symbolic-three-step-cumulative-yield",
            "Y3 * (Y1 * Y2)",
            "Y1 + Y2 + Y3",
        ),
        (
            f"{CID}-6:symbolic-uf-darcy-flux",
            "(P_tmp / mu) * R_m**(-1)",
            "mu * R_m / P_tmp",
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
        f"{CID}-10:graph-cumulative-yield-vs-step",
        f"{CID}-6:graph-uf-flux-vs-tmp-ceiling",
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


def test_biotherapeutic_manufacturing_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:downstream-trace-audit-structured",
            f"{CID}-16:identifiability-boundary-structured",
        ),
    )
