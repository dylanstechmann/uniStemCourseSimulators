"""Electrical Circuits II 0.2.0 package validation, provenance, CSV & independent recalculations."""

from __future__ import annotations

import cmath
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
COURSE = ROOT / "content/courses/circuits-2"
CID = "circuits-2"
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


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_network_candidate(row: dict[str, str]) -> dict[str, float]:
    vl = float(row["v_line_rms_v"])
    rp = float(row["r_phase_ohm"])
    xp = float(row["x_phase_ohm"])
    rsrc = float(row["r_src_ohm"])
    n = float(row["turns_ratio_n"])
    rl = float(row["r_load_ohm"])
    skr = float(row["sk_r_ohm"])
    skc = float(row["sk_c_nf"]) * 1.0e-9
    k = float(row["sk_gain_k"])
    h3 = float(row["harm3_in_ratio"])

    p3 = (vl**2 * rp) / (rp**2 + xp**2)
    rref = rl / (n**2)
    eta = rref / (rsrc + rref)
    qsk = 1.0 / (3.0 - k)
    f0 = 1.0 / (2.0 * math.pi * skr * skc)

    def hnorm(freq: float) -> float:
        u = freq / f0
        return 1.0 / math.sqrt((1.0 - u**2) ** 2 + (u / qsk) ** 2)

    g10k = hnorm(10000.0)
    thd3 = h3 * (hnorm(6000.0) / hnorm(2000.0))
    return {"p3": p3, "eta": eta, "qsk": qsk, "f0": f0, "g10k": g10k, "thd3": thd3}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-2-bench-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/filter-power-network-rehearsal.csv")}

    # L1
    vth1 = abs(30.0 * (8.0 - 6.0j) / ((4.0 + 3.0j) + (8.0 - 6.0j)))
    yeq1 = (1.0 / 25.0) + 1.0 / (1j * 1000.0 * 0.020) + 1j * 1000.0 * 50.0e-6
    zeq1 = abs(1.0 / yeq1)
    vr1_rms1 = (20.0 * 6.0 / math.hypot(6.0, 800.0 * 0.010)) / math.sqrt(2.0)
    vr2_rms1 = (15.0 * 6.0 / math.hypot(6.0, 2400.0 * 0.010)) / math.sqrt(2.0)
    vrms1 = math.sqrt(12.0**2 + vr1_rms1**2 + vr2_rms1**2)

    # L2
    w60 = 2.0 * math.pi * 60.0
    c_pfc2 = (
        4000.0 * (math.tan(math.acos(0.800)) - math.tan(math.acos(0.960)))
    ) / (w60 * 240.0**2) * 1.0e6
    pmax2 = (100.0**2) / (4.0 * 8.00)
    zth2_real = abs(6.0 + 8.0j)
    pmax_real2 = (120.0**2) / (2.0 * (6.0 + zth2_real))

    # L3
    il3 = (208.0 / math.sqrt(3.0)) / abs((18.0 + 24.0j) / 3.0)
    p3ph3 = (480.0**2 * 12.0) / (12.0**2 + 9.0**2)
    p3_tw = 5400.0 + (-900.0)
    q3_tw = math.sqrt(3.0) * (5400.0 - (-900.0))
    pf3_tw = p3_tw / math.hypot(p3_tw, q3_tw)

    # L4
    ldiff4 = 4.0 * 0.500 * math.sqrt(40.0 * 90.0)
    m4 = 0.600 * math.sqrt(20.0e-3 * 45.0e-3)
    zin4 = abs((4.0 + 1j * 500.0 * 20.0e-3) + (500.0 * m4) ** 2 / (6.0 + 10.0 + 1j * 500.0 * 45.0e-3))
    lsc4 = 50.0 * (1.0 - (48.0**2) / (50.0 * 80.0))

    # L5
    n5 = math.sqrt(5.0 / 180.0)
    rref5 = 10.0 / (0.500**2)
    i1_5 = 120.0 / (40.0 + rref5)
    pl5 = i1_5**2 * rref5
    sauto5 = 12.0 * (300.0 / (300.0 - 240.0))

    # L6
    w0_6 = 1.0 / math.sqrt(10.0e-3 * 1.0e-6)
    alpha6 = 1.0 / (2.0 * 250.0 * 1.0e-6)
    wd6 = math.sqrt(w0_6**2 - alpha6**2)
    rcrit6 = 2.0 * math.sqrt(40.0e-3 / 10.0e-6)
    delta6 = math.log(16.0 / 1.60) / 4.0
    zeta6 = delta6 / math.sqrt(4.0 * math.pi**2 + delta6**2)

    # L7
    i7 = (2.0 + 8.0 * 0.100) * math.exp(-5.0 * 0.100)
    vo7 = (12.0 * 5.0) / 20.0
    vres7 = math.exp(-3.0 * 0.200) * (20.0 * math.cos(4.0 * 0.200) + 10.0 * math.sin(4.0 * 0.200))

    # L8
    dcg8 = (120.0 * 5.0) / 50.0
    kmax8 = 6.0 * 12.0
    hvec8 = (
        50.0
        * math.hypot(4.0, 4.0)
        / (math.hypot(2.0, 4.0) * 3.0 * math.hypot(3.0, 8.0))
    )

    # L9
    h9 = 20.0 * (1.0 + 1j * 100.0 / 100.0) / ((1.0 + 1j * 100.0 / 10.0) * (1.0 + 1j * 100.0 / 1000.0))
    bdb9 = 20.0 * math.log10(abs(h9))
    mr9 = 1.0 / (2.0 * 0.20 * math.sqrt(1.0 - 0.20**2))
    mr9_db = 20.0 * math.log10(mr9)
    wr9 = 5000.0 * math.sqrt(1.0 - 2.0 * 0.300**2)

    # L10
    bw10 = 10.0 / (2.0 * math.pi * 20.0e-3)
    w0_10 = 1.0 / math.sqrt(25.0e-6 * 100.0e-12)
    qcoil10 = w0_10 * 25.0e-6 / 2.0
    rp10 = 2.0 * (1.0 + qcoil10**2)
    w0_10l = 1.0 / math.sqrt(50.0e-6 * 200.0e-12)
    qcoil10l = w0_10l * 50.0e-6 / 2.50
    rp10l = 2.50 * (1.0 + qcoil10l**2)
    rtot10l = (rp10l * 25.0e3) / (rp10l + 25.0e3)
    bwl10 = 1.0 / (2.0 * math.pi * rtot10l * 200.0e-12)

    # L11
    f0_11 = 1.0 / (2.0 * math.pi * 10.0e3 * 15.915e-9)
    bw_att11 = 1.0 / math.sqrt(1.0 + 4.0**4)
    q2_11 = 1.0 / (2.0 * math.cos(3.0 * math.pi / 8.0))
    skq11 = (3.0 - 1.0 / q2_11) * q2_11

    # L12
    b12 = (40.0 * 50.0 - 30.0**2) / 30.0
    zin12 = (2.0 * 40.0 + 30.0) / (0.050 * 40.0 + 1.25)
    z0_12 = math.sqrt((20.0 + 20.0 * (1.0 + 20.0 / 80.0)) / (1.0 / 80.0))

    # L13
    ck02, ck06 = traces["CK02"], traces["CK06"]
    p3_ck02 = (float(ck02["v_line_rms_v"]) ** 2 * float(ck02["z_phase_r_ohm"])) / (
        float(ck02["z_phase_r_ohm"]) ** 2 + float(ck02["z_phase_x_ohm"]) ** 2
    )
    q_ck06 = (1.0 / float(ck06["series_r_ohm"])) * math.sqrt(
        (float(ck06["series_l_mh"]) * 1.0e-3) / (float(ck06["series_c_uf"]) * 1.0e-6)
    )

    # L14
    i1_14 = 12.0 / math.hypot(4.0, 3.0)
    i3_14 = 4.0 / math.hypot(4.0, 9.0)
    p14 = (10.0**2 / 4.0) + 0.5 * (i1_14**2 * 4.0 + i3_14**2 * 4.0)
    pf_true14 = 0.900 / math.sqrt(1.0 + 0.400**2)

    # Project guide
    r1 = eval_network_candidate(reh["R_NET_1"])

    # L15
    p3_15 = (208.0**2 * 16.0) / (16.0**2 + 12.0**2)
    h15 = 1.0 / math.sqrt((1.0 - 9.0) ** 2 + (3.0 / 1.0) ** 2)

    # L16
    z1_17 = math.hypot(10.0, 12500.0 * 10.0e-3 - 1.0 / (12500.0 * 1.0e-6))
    z2_17 = math.hypot(10.0, 12500.0 * 40.0e-3 - 1.0 / (12500.0 * 0.25e-6))

    return {
        f"{CID}-1:thevenin-mag": (vth1, "V"),
        f"{CID}-1:parallel-zeq": (zeq1, "Ω"),
        f"{CID}-1:multifreq-rms-voltage": (vrms1, "V"),
        f"{CID}-2:shunt-pfc-uf": (c_pfc2, ""),
        f"{CID}-2:max-power-conjugate": (pmax2, "W"),
        f"{CID}-2:real-load-max-power": (pmax_real2, "W"),
        f"{CID}-3:delta-to-y-line-current": (il3, "A"),
        f"{CID}-3:three-phase-active-power": (p3ph3, "W"),
        f"{CID}-3:two-wattmeter-neg-pf": (pf3_tw, ""),
        f"{CID}-4:series-aiding-opposing": (ldiff4, ""),
        f"{CID}-4:linear-tx-zin": (zin4, "Ω"),
        f"{CID}-4:shorted-secondary-leakage": (lsc4, ""),
        f"{CID}-5:matching-turns-ratio": (n5, ""),
        f"{CID}-5:ideal-tx-load-power": (pl5, "W"),
        f"{CID}-5:autotransformer-va-boost": (sauto5, ""),
        f"{CID}-6:parallel-rlc-wd": (wd6, "rad/s"),
        f"{CID}-6:series-rlc-crit-r": (rcrit6, "Ω"),
        f"{CID}-6:log-decrement-zeta": (zeta6, ""),
        f"{CID}-7:laplace-ic-current": (i7, "A"),
        f"{CID}-7:laplace-fvt-limit": (vo7, "V"),
        f"{CID}-7:laplace-residue-time": (vres7, "V"),
        f"{CID}-8:tf-dc-gain": (dcg8, ""),
        f"{CID}-8:routh-gain-limit": (kmax8, ""),
        f"{CID}-8:pole-zero-vector-mag": (hvec8, ""),
        f"{CID}-9:bode-exact-mag-db": (bdb9, ""),
        f"{CID}-9:bode-quad-peak-db": (mr9_db, ""),
        f"{CID}-9:bode-resonant-freq": (wr9, "rad/s"),
        f"{CID}-10:series-res-bw-hz": (bw10, "Hz"),
        f"{CID}-10:coil-rp-conversion": (rp10, "Ω"),
        f"{CID}-10:loaded-tank-bw-hz": (bwl10, "Hz"),
        f"{CID}-11:sallen-key-f0": (f0_11, "Hz"),
        f"{CID}-11:butterworth-order-att": (bw_att11, ""),
        f"{CID}-11:sallen-key-q-sensitivity": (skq11, ""),
        f"{CID}-12:t-network-abcd-b": (b12, "Ω"),
        f"{CID}-12:terminated-zin": (zin12, "Ω"),
        f"{CID}-12:abcd-cascade-image-z0": (z0_12, "Ω"),
        f"{CID}-13:ck02-p3phi": (p3_ck02, "W"),
        f"{CID}-13:ck06-q": (q_ck06, ""),
        f"{CID}-14:harmonic-avg-power": (p14, "W"),
        f"{CID}-14:true-pf-thd": (pf_true14, ""),
        f"{CID}-project-guide:rehearsal-r1-p3phi": (r1["p3"], "W"),
        f"{CID}-project-guide:rehearsal-r1-g10k": (r1["g10k"], ""),
        f"{CID}-15:synth-p3phi": (p3_15, "W"),
        f"{CID}-15:synth-sk-atten": (h15, ""),
        f"{CID}-16:discrim-m1-zmag": (z1_17, "Ω"),
        f"{CID}-16:discrim-delta-z": (abs(z2_17 - z1_17), "Ω"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-2-bench-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/filter-power-network-rehearsal.csv")}

    w60 = 2.0 * math.pi * 60.0
    ck03 = traces["CK03"]
    r2 = eval_network_candidate(reh["R_NET_2"])

    w0_6v = 1.0 / math.sqrt(20.0e-3 * 0.5e-6)
    alpha6v = 1.0 / (2.0 * 500.0 * 0.5e-6)
    h9v = 50.0 * (1.0 + 1j * 200.0 / 200.0) / ((1.0 + 1j * 200.0 / 20.0) * (1.0 + 1j * 200.0 / 2000.0))
    i1_14v = 10.0 / math.hypot(4.0, 3.0)
    i3_14v = 6.0 / math.hypot(4.0, 9.0)

    return {
        (f"{CID}-1:thevenin-mag", "vth-02"): (
            abs(50.0 * (12.0 - 9.0j) / ((6.0 + 8.0j) + (12.0 - 9.0j))),
            "V",
        ),
        (f"{CID}-2:shunt-pfc-uf", "pfc-02"): (
            (2400.0 * (math.tan(math.acos(0.750)) - math.tan(math.acos(0.950))))
            / (w60 * 120.0**2)
            * 1.0e6,
            "",
        ),
        (f"{CID}-3:delta-to-y-line-current", "i3ph-02"): (
            (480.0 / math.sqrt(3.0)) / abs((24.0 + 18.0j) / 3.0),
            "A",
        ),
        (f"{CID}-4:series-aiding-opposing", "maid-02"): (
            4.0 * 0.625 * math.sqrt(25.0 * 64.0),
            "",
        ),
        (f"{CID}-5:matching-turns-ratio", "nmatch-02"): (math.sqrt(8.0 / 200.0), ""),
        (f"{CID}-6:parallel-rlc-wd", "wd-02"): (math.sqrt(w0_6v**2 - alpha6v**2), "rad/s"),
        (f"{CID}-7:laplace-ic-current", "lic-02"): (
            (3.0 + 6.0 * 0.150) * math.exp(-6.0 * 0.150),
            "A",
        ),
        (f"{CID}-8:tf-dc-gain", "dcg-02"): ((80.0 * 6.0) / 40.0, ""),
        (f"{CID}-9:bode-exact-mag-db", "bdb-02"): (20.0 * math.log10(abs(h9v)), ""),
        (f"{CID}-10:series-res-bw-hz", "bw-02"): (15.0 / (2.0 * math.pi * 25.0e-3), "Hz"),
        (f"{CID}-11:sallen-key-f0", "skf0-02"): (1.0 / (2.0 * math.pi * 5.0e3 * 10.0e-9), "Hz"),
        (f"{CID}-12:t-network-abcd-b", "abcdb-02"): ((35.0 * 45.0 - 20.0**2) / 20.0, "Ω"),
        (f"{CID}-13:ck02-p3phi", "ck03-p3phi"): (
            (float(ck03["v_line_rms_v"]) ** 2 * float(ck03["z_phase_r_ohm"]))
            / (float(ck03["z_phase_r_ohm"]) ** 2 + float(ck03["z_phase_x_ohm"]) ** 2),
            "W",
        ),
        (f"{CID}-14:harmonic-avg-power", "fpwr-02"): (
            (8.0**2 / 4.0) + 0.5 * (i1_14v**2 * 4.0 + i3_14v**2 * 4.0),
            "W",
        ),
        (f"{CID}-project-guide:rehearsal-r1-p3phi", "r2-p3phi"): (r2["p3"], "W"),
        (f"{CID}-15:synth-p3phi", "synp-02"): (
            (240.0**2 * 12.0) / (12.0**2 + 16.0**2),
            "W",
        ),
        (f"{CID}-16:discrim-m1-zmag", "m1z-02"): (
            math.hypot(12.0, 12500.0 * 10.0e-3 - 1.0 / (12500.0 * 1.0e-6)),
            "Ω",
        ),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/circuits-2-bench-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/filter-power-network-rehearsal.csv")}

    ztot1 = abs((3.0 + 4.0j) + (6.0 - 8.0j))
    qa2 = 3000.0 * math.tan(math.acos(0.60))
    stot2 = math.hypot(4800.0, qa2)
    ptot3 = 4200.0 + 1400.0
    qtot3 = math.sqrt(3.0) * (4200.0 - 1400.0)
    m4_e = 0.50 * math.sqrt(20.0 * 80.0)
    waid4 = (0.5 * 0.020 * 16.0 + 0.5 * 0.080 * 4.0 + 0.020 * 4.0 * 2.0) * 1.0e3
    wopp4 = (0.5 * 0.020 * 16.0 + 0.5 * 0.080 * 4.0 - 0.020 * 4.0 * 2.0) * 1.0e3
    rref_tot5 = 1.0 / (((200.0 / 400.0) ** 2 / 25.0) + ((100.0 / 400.0) ** 2 / 10.0))
    w0_6t = 1.0 / math.sqrt(20.0e-3 * 2.0e-6)
    alpha6t = 1.0 / (2.0 * 125.0 * 2.0e-6)
    h9t_50 = 40.0 * (1.0 + 1j * 50.0 / 500.0) / ((1j * 50.0) * (1.0 + 1j * 50.0 / 50.0))
    w0_10t = 1.0 / math.sqrt(10.0e-3 * 1.0e-6)
    q10t = (1.0 / 5.0) * math.sqrt(10.0e-3 / 1.0e-6)
    y11_12 = 1.0 / 40.0 + 1.0 / 60.0
    y12_12 = -1.0 / 40.0
    dety12 = y11_12**2 - y12_12**2
    ck04, ck05 = traces["CK04"], traces["CK05"]
    q_ck04_pred = (1.0 / float(ck04["series_r_ohm"])) * math.sqrt(
        (float(ck04["series_l_mh"]) * 1.0e-3) / (float(ck04["series_c_uf"]) * 1.0e-6)
    )
    r_extra_ck04 = (
        math.sqrt((float(ck04["series_l_mh"]) * 1.0e-3) / (float(ck04["series_c_uf"]) * 1.0e-6))
        / float(ck04["measured_q_factor"])
        - float(ck04["series_r_ohm"])
    )
    bode_ck05 = -10.0 * math.log10(1.0 + (float(ck05["probe_freq_hz"]) / float(ck05["cutoff_hz"])) ** 2)
    irms14t = math.sqrt((10.0**2 + 3.0**2 + 1.6**2) / 2.0)
    r1 = eval_network_candidate(reh["R_NET_1"])
    r2 = eval_network_candidate(reh["R_NET_2"])
    rref15 = 2.0 / (0.40**2)
    z2_17 = math.hypot(10.0, 12500.0 * 40.0e-3 - 1.0 / (12500.0 * 0.25e-6))

    return {
        f"{CID}-1:phasor-node-table": {
            "z_tot_mag": ztot1,
            "i_mag": 25.0 / ztot1,
            "branch_nature": "0",
        },
        f"{CID}-2:complex-power-table": {
            "q_tot": qa2,
            "s_tot": stot2,
            "pf_comp": 4800.0 / stot2,
            "cap_effect": "0",
        },
        f"{CID}-3:two-wattmeter-table": {
            "p_tot": ptot3,
            "q_tot": qtot3,
            "pf_val": ptot3 / math.hypot(ptot3, qtot3),
            "w2_negative_cond": "0",
        },
        f"{CID}-4:coupled-energy-table": {
            "m_mh": m4_e,
            "w_aiding_mj": waid4,
            "w_opposing_mj": wopp4,
            "dot_flip_zin": "0",
        },
        f"{CID}-5:multiwinding-tx-table": {
            "v2_rms": 60.0,
            "r_ref_total": rref_tot5,
            "i1_rms": 120.0 / rref_tot5,
            "dc_blocking": "0",
        },
        f"{CID}-6:rlc-step-table": {
            "w0_rads": w0_6t,
            "zeta": alpha6t / w0_6t,
            "dvdt_0": -10.0 / (125.0 * 2.0e-6),
            "duality_regime": "0",
        },
        f"{CID}-7:laplace-models-table": {
            "vc_thev_v": 15.0,
            "vl_thev_mvs": 200.0,
            "ic_norton_mas": 30.0,
            "fvt_invalid": "0",
        },
        f"{CID}-8:tf-pole-zero-table": {
            "sigma_pole": -4.0,
            "wd_pole": math.sqrt(100.0 - 16.0),
            "z_zero": -10.0,
            "stability_class": "0",
        },
        f"{CID}-9:bode-asymptote-table": {
            "mag_w1_db": 20.0 * math.log10(40.0),
            "corner_w50_exact_db": 20.0 * math.log10(abs(h9t_50)),
            "phase_w50_deg": math.degrees(cmath.phase(h9t_50)),
            "rhp_zero_effect": "0",
        },
        f"{CID}-10:resonance-exact-table": {
            "q_series": q10t,
            "vc_mag_v": q10t * 10.0,
            "w1_rads": w0_10t * (math.sqrt(1.0 + 1.0 / (4.0 * q10t**2)) - 1.0 / (2.0 * q10t)),
            "w0_symmetry": "0",
        },
        f"{CID}-11:scaling-sallenkey-table": {
            "l_prime_h": (2000.0 / 5000.0) * 1.41421356,
            "c_prime_nf": (0.70710678 / (2000.0 * 5000.0)) * 1.0e9,
            "sk_k_for_q2": 2.50,
            "rc_pole_limit": "0",
        },
        f"{CID}-12:twoport-conversion-table": {
            "y11_s": y11_12,
            "y12_s": y12_12,
            "z11_ohm": y11_12 / dety12,
            "reciprocity_test": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ck04_q_pred": q_ck04_pred,
            "ck04_r_extra": r_extra_ck04,
            "ck05_bode_pred": bode_ck05,
            "ck04_diag": "0",
        },
        f"{CID}-14:fourier-harmonics-table": {
            "i_rms_a": irms14t,
            "thd_pct": (math.hypot(3.0, 1.6) / 10.0) * 100.0,
            "p_avg_w": irms14t**2 * 5.0,
            "halfwave_sym": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_eta": r1["eta"],
            "r2_qsk": r2["qsk"],
            "r1_thd3": r1["thd3"],
            "r2_g10k": r2["g10k"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "q3phi_var": (208.0**2 * 12.0) / (16.0**2 + 12.0**2),
            "eta_tx": rref15 / (5.0 + rref15),
            "thd_pct": (math.hypot(1.5, 0.8) / 10.0) * 100.0,
            "asymptote_check": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "m2_z_offres": z2_17,
            "q_ratio": 4.0,
            "orthogonal_probe": "0",
        },
    }


def test_circuits_2_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["signals-and-systems"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == numeric_ids
    variant_keys = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_variant_map()) == variant_keys
    di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == di_ids

    expected_sources = {
        "circuits-2-ref-mit-ocw-6-002-spring-2007",
        "circuits-2-ref-mit-ocw-6-002-syllabus",
        "circuits-2-ref-mit-ocw-6-002-notes",
        "circuits-2-ref-mit-ocw-6-003-fall-2011",
        "circuits-2-ref-mit-ocw-6-003-notes",
        "circuits-2-ref-mit-ocw-6-061-syllabus",
        "circuits-2-ref-mit-ocw-6-071j-notes",
        "circuits-2-ref-openstax-uphy2-ch14-mutual",
        "circuits-2-ref-openstax-uphy2-ch15-ac",
        "circuits-2-ref-openstax-uphy2-ch15-resonance",
        "circuits-2-ref-openstax-uphy2-ch15-transformers",
        "circuits-2-ref-libretexts-ac-circuits",
        "circuits-2-ref-libretexts-opamps",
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
    for term in ("unreviewed", "formative-only", "iec 60601", "fda", "nec"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient-contact leakage test|substation switching procedure|relay trip setting)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", raw), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_circuits_2_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_circuits_2_variant_items_recompute_and_grade(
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
def test_circuits_2_data_interpretation_items_recompute_and_grade(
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


def test_circuits_2_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(set(item["options"])) == len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert len(set(item["options"])) == len(item["options"])
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_circuits_2_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/circuits-2-bench-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"y-delta-sweep", "resonance-bode-sweep"}

    for row in traces:
        p3_pred = (float(row["v_line_rms_v"]) ** 2 * float(row["z_phase_r_ohm"])) / (
            float(row["z_phase_r_ohm"]) ** 2 + float(row["z_phase_x_ohm"]) ** 2
        )
        assert p3_pred == pytest.approx(float(row["measured_three_phase_p_w"]), abs=0.02)
        q_pred = (1.0 / float(row["series_r_ohm"])) * math.sqrt(
            (float(row["series_l_mh"]) * 1.0e-3) / (float(row["series_c_uf"]) * 1.0e-6)
        )
        if row["evidence_status"] == "q-factor-mismatch":
            assert abs(float(row["measured_q_factor"]) - q_pred) > 5.0
        else:
            assert float(row["measured_q_factor"]) == pytest.approx(q_pred, abs=0.001)
        if row["measured_bode_gain_db"] != "":
            bode_pred = -10.0 * math.log10(
                1.0 + (float(row["probe_freq_hz"]) / float(row["cutoff_hz"])) ** 2
            )
            assert float(row["measured_bode_gain_db"]) == pytest.approx(bode_pred, abs=0.001)

    ck05 = next(r for r in traces if r["record_id"] == "CK05")
    assert ck05["measured_bode_gain_db"] == ""
    assert ck05["evidence_status"] == "bode-channel-unrecorded"

    for row in load_csv("assignments/filter-power-network-rehearsal.csv"):
        m = eval_network_candidate(row)
        passes = (
            m["p3"] >= 2000.0
            and m["eta"] >= 0.800
            and 0.0 < m["qsk"] <= 2.50
            and m["g10k"] <= 0.0500
            and m["thd3"] <= 0.0300
        )
        assert passes is (row["candidate_id"] == "R_NET_1")

    project_passing = []
    for row in load_csv("assessment-specs/filter-power-network-candidates.csv"):
        m = eval_network_candidate(row)
        passes = (
            m["p3"] >= 2000.0
            and m["eta"] >= 0.800
            and 0.0 < m["qsk"] <= 2.50
            and m["g10k"] <= 0.0500
            and m["thd3"] <= 0.0300
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_C1", "P_C4"]

    guide = (COURSE / "assignments/filter-power-network-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_C1", "P_C2", "P_C3", "P_C4"):
        assert cid in guide
    assert "0.08064" in guide


def test_circuits_2_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-10:symbolic-rlc-resonant-omega-squared",
            "(L * C)**(-1)",
            "2 / (L * C)",
        ),
        (
            f"{CID}-10:symbolic-series-rlc-quality-factor",
            "(L * w0) * R**(-1)",
            "R / (w0 * L)",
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
        f"{CID}-10:graph-series-rlc-impedance-ratio",
        f"{CID}-2:graph-real-power-vs-power-factor",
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


def test_circuits_2_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:three-phase-q-bode-trace-audit-structured",
            f"{CID}-16:network-identifiability-audit-structured",
        ),
    )
