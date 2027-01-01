"""Mechanical Design 0.2.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/mechanical-design"
CID = "mechanical-design"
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

CP_STEEL = 191.0
CLUTCH_CP_STEEL = 460.0
G_ACC = 9.81


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_lab_row(row: dict[str, str]) -> dict[str, float]:
    sut = float(row["s_ut_mpa"])
    se = float(row["s_e_corr_mpa"])
    sa = float(row["k_f"]) * float(row["sigma_a_nom_mpa"])
    sm = float(row["k_f"]) * float(row["sigma_m_nom_mpa"])
    nf_goodman = 1.0 / (sa / se + sm / sut)
    sigma_rev = sa / (1.0 - sm / sut)
    n_pred = 1.0e6 * (sigma_rev / se) ** (1.0 / float(row["basquin_b"]))
    kb = float(row["bolt_stiffness_kn_mm"])
    km = float(row["member_stiffness_kn_mm"])
    c_joint = kb / (kb + km)
    fi = float(row["preload_kn"])
    p_ext = float(row["external_load_kn"])
    fb_pred = fi + c_joint * p_ext
    n_sep = fi / ((1.0 - c_joint) * p_ext)
    l10_hr = (1.0e6 / (60.0 * float(row["speed_rpm"]))) * (
        float(row["bearing_c10_kn"]) / float(row["bearing_eq_load_kn"])
    ) ** float(row["bearing_exp_a"])
    return {
        "nf_goodman": nf_goodman,
        "sigma_rev": sigma_rev,
        "n_pred": n_pred,
        "c_joint": c_joint,
        "fb_pred": fb_pred,
        "n_sep": n_sep,
        "l10_hr": l10_hr,
    }


def eval_drivetrain_candidate(row: dict[str, str]) -> dict[str, float]:
    p_kw = float(row["power_kw"])
    rpm = float(row["pinion_rpm"])
    dp_mm = float(row["pinion_pitch_d_mm"])
    b_mm = float(row["face_width_mm"])
    k_load = float(row["agma_k_load"])
    i_geom = float(row["agma_i"])
    ds_mm = float(row["shaft_d_mm"])
    ma_nm = float(row["moment_a_nm"])
    kf = float(row["k_f"])
    se_mpa = float(row["s_e_mpa"])
    sut_mpa = float(row["s_ut_mpa"])
    c10_kn = float(row["bearing_c10_kn"])
    fi_kn = float(row["bolt_preload_kn"])
    c_joint = float(row["stiffness_c"])
    e_clutch_j = float(row["clutch_energy_j"])
    m_drum_kg = float(row["drum_mass_kg"])

    torque_nm = (30000.0 * p_kw) / (math.pi * rpm)
    wt_n = (2000.0 * torque_nm) / dp_mm
    sigma_c = CP_STEEL * math.sqrt((wt_n * k_load) / (b_mm * dp_mm * i_geom))
    inv_nf = (16.0 / (math.pi * ds_mm**3)) * (
        (2.0 * kf * ma_nm * 1000.0) / se_mpa + (math.sqrt(3.0) * torque_nm * 1000.0) / sut_mpa
    )
    nf_shaft = 1.0 / inv_nf
    p_bearing_kn = 1.25 * wt_n / 1000.0
    l10_hr = (1.0e6 / (60.0 * rpm)) * (c10_kn / p_bearing_kn) ** 3
    p_flange_kn = 0.60 * wt_n / 1000.0
    n_sep = fi_kn / ((1.0 - c_joint) * p_flange_kn)
    dt_clutch = e_clutch_j / (m_drum_kg * CLUTCH_CP_STEEL)
    return {
        "torque_nm": torque_nm,
        "wt_n": wt_n,
        "sigma_c": sigma_c,
        "nf_shaft": nf_shaft,
        "l10_hr": l10_hr,
        "n_sep": n_sep,
        "dt_clutch": dt_clutch,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechanical-reliability-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/drivetrain-rehearsal.csv")}

    # L1
    sig1_1 = 0.5 * (140.0 - 20.0) + math.hypot(0.5 * (140.0 + 20.0), 60.0)
    peak_1_2 = 1.65 * (32.0 * 320.0 * 1000.0) / (math.pi * 32.0**3)
    j2_1_3 = (1.0 / 6.0) * (
        (210.0 - 90.0) ** 2 + (90.0 - (-30.0)) ** 2 + ((-30.0) - 210.0) ** 2
    )
    tau_oct_1_3 = math.sqrt((2.0 / 3.0) * j2_1_3)

    # L2
    nvm_2 = 420.0 / math.sqrt(180.0**2 - 180.0 * (-60.0) + (-60.0) ** 2 + 3.0 * 90.0**2)
    ncm_2 = 1.0 / (90.0 / 240.0 - (-180.0) / 720.0)
    nmm_2_3 = 1.0 / (((770.0 - 220.0) / (770.0 * 220.0)) * 80.0 - (-280.0) / 770.0)

    # L3
    ac_3 = ((48.0 / (1.12 * 260.0)) ** 2 / math.pi) * 1000.0
    nf_3 = (0.0015 ** (-0.5) - 0.0120 ** (-0.5)) / (
        0.5 * 2.0e-11 * (1.12 * 160.0 * math.sqrt(math.pi)) ** 3
    )
    gic_3_3 = ((1.0 - 0.30**2) * (60.0e6) ** 2 / 210.0e9) / 1000.0

    # L4
    se_4 = (4.51 * 780.0**-0.265) * ((32.0 / 7.62) ** -0.107) * 0.897 * (0.5 * 780.0)
    fs_4 = 0.84 * 780.0
    a_b4 = (fs_4**2) / 215.0
    b_b4 = -math.log10(fs_4 / 215.0) / 3.0
    n_b4 = ((1.0 + 0.82 * 1.40) * 145.0 / a_b4) ** (1.0 / b_b4)
    kf_4_3 = 1.0 + (2.40 - 1.0) / (1.0 + 0.145 / math.sqrt(1.60))

    # L5
    nf_5 = 1.0 / ((1.50 * 110.0) / 240.0 + (1.50 * 85.0) / 750.0)
    n2_5 = (1.0 - 2.0e4 / 5.0e4) * 2.0e5
    sm_star_5_3 = 780.0 * (540.0 - 240.0) / (780.0 - 240.0)

    # L6
    d_6 = (
        (16.0 * 1.80 / math.pi)
        * ((2.0 * 1.65 * 380.0e3) / 240.0 + (math.sqrt(3.0) * 1.35 * 520.0e3) / 720.0)
    ) ** (1.0 / 3.0)
    y1_6, y2_6 = 0.18e-3, 0.25e-3
    wn_6 = math.sqrt(G_ACC * (12.0 * y1_6 + 18.0 * y2_6) / (12.0 * y1_6**2 + 18.0 * y2_6**2))
    wd_6_3 = (600.0**-2 + 320.0**-2 + 280.0**-2) ** -0.5

    # L7
    tr_7 = (
        12000.0 * 15.0 * ((6.0 + math.pi * 0.14 * 30.0) / (math.pi * 30.0 - 0.14 * 6.0))
        + 12000.0 * 0.10 * 21.0
    ) / 1000.0
    c_7 = 450.0 / (450.0 + 1350.0)
    n0_7 = 48.0 / ((1.0 - c_7) * 24.0)
    tr_per_f_7_3 = (
        14.0 * ((6.0 + math.pi * 0.12 * 28.0) / (math.pi * 28.0 - 0.12 * 6.0)) + 0.08 * 20.0
    )
    eff_7_3 = 6.0 / (2.0 * math.pi * tr_per_f_7_3)

    # L8
    sum_r2_8 = 4.0 * (80.0**2 + 60.0**2)
    m8 = 28.0 * 220.0
    fcrit_8 = math.hypot(m8 * 60.0 / sum_r2_8, 7.0 + m8 * 80.0 / sum_r2_8)
    iu_8 = 2.0 * (120.0**3) / 12.0
    f_weld8 = math.hypot(45000.0 / 240.0, (5.40e6 * 60.0) / iu_8)
    hmin_8 = (f_weld8 / 140.0) / 0.707
    ju_8_3 = 100.0 * (3.0 * 80.0**2 + 100.0**2) / 6.0
    m_8_3 = 30000.0 * 180.0
    fweld_8_3 = math.hypot(m_8_3 * 50.0 / ju_8_3, 30000.0 / 200.0 + m_8_3 * 40.0 / ju_8_3)

    # L9
    c_9 = 32.0 / 4.0
    kb_9 = (4.0 * c_9 + 2.0) / (4.0 * c_9 - 3.0)
    tau_9 = kb_9 * (8.0 * 480.0 * 32.0) / (math.pi * 4.0**3)
    k_9 = (4.0**4 * 79300.0) / (8.0 * 32.0**3 * 10.0)
    fn_9_3 = (0.004 / (2.0 * math.pi * 0.032**2 * 10.0)) * math.sqrt(79.3e9 / (2.0 * 7850.0))

    # L10
    c10_10 = 4.20 * ((60.0 * 1450.0 * 12000.0) / 1.0e6) ** (1.0 / 3.0)
    tf_10 = (2.0 * math.pi**2 * 0.025 * 30.0 * 0.025**3 * 0.050) / 4.0e-5
    a1_10_3 = 0.02 + (4.459 - 0.02) * (math.log(1.0 / 0.98)) ** (1.0 / 1.483)
    l2_10_3 = a1_10_3 * (1.0e6 / (60.0 * 960.0)) * (68.0 / 11.5) ** (10.0 / 3.0)

    # L11
    t_11 = (30000.0 * 18.0) / (math.pi * 1200.0)
    wt_11 = (2000.0 * t_11) / 72.0
    sigb_11 = wt_11 * 1.25 * 1.18 * (1.0 / (36.0 * 3.0)) * (1.15 / 0.34)
    sigc_11 = CP_STEEL * math.sqrt(wt_11 * 1.25 * 1.18 * (1.15 / (72.0 * 36.0 * 0.108)))
    i_11_3 = (0.5 * math.cos(math.radians(20.0)) * math.sin(math.radians(20.0))) * (3.0 / 4.0)
    sigc_11_3 = CP_STEEL * math.sqrt(6000.0 / (80.0 * 35.0 * i_11_3))

    # L12
    twear_12 = 0.5 * 2 * 0.32 * 4500.0 * (0.095 + 0.055)
    trss_12 = math.sqrt(0.12**2 + 0.06**2 + 0.08**2 + 0.06**2)
    ec_12_3 = (0.5 * (1.80 * 1.20 / (1.80 + 1.20)) * 150.0**2) / 1000.0

    # L13
    md02_m = eval_lab_row(traces["MD02"])
    md03_m = eval_lab_row(traces["MD03"])

    # L14
    t_14 = (30000.0 * 25.0) / (math.pi * 1250.0)
    wt_14 = (2000.0 * t_14) / 90.0
    sigc_14 = CP_STEEL * math.sqrt((wt_14 * 1.60) / (36.0 * 90.0 * 0.110))
    wt_14_dp = (2000.0 * t_14) / 108.0
    l10_14_dp = (1.0e6 / (60.0 * 1250.0)) * (50.0 / (1.25 * wt_14_dp / 1000.0)) ** 3

    # L15 (project-guide)
    r1_m = eval_drivetrain_candidate(reh["R_DRIVE_1"])

    # L16 (lesson 15)
    t_16 = (30000.0 * 20.0) / (math.pi * 1000.0)
    wt_16 = (2000.0 * t_16) / 80.0
    ma_16 = wt_16 * 0.240 / 4.0
    nf_16 = 1.0 / (
        (16.0 / (math.pi * 40.0**3))
        * ((2.0 * 1.50 * ma_16 * 1000.0) / 250.0 + (math.sqrt(3.0) * t_16 * 1000.0) / 720.0)
    )
    feq_16 = (0.30 * 5.0**3 + 0.70 * 3.0**3) ** (1.0 / 3.0)
    l10_16 = (1.0e6 / (60.0 * 1200.0)) * (36.0 / feq_16) ** 3

    # L17 (lesson 16)
    nf_m1_17 = 320.0 / (1.60 * 150.0)
    bolt_diff_17 = abs((46.4 + 0.40 * 48.0) - (50.0 + 0.25 * 48.0))

    return {
        f"{CID}-1:principal-stress-1": (sig1_1, "MPa"),
        f"{CID}-1:notch-bending-peak": (peak_1_2, "MPa"),
        f"{CID}-1:octahedral-shear-stress": (tau_oct_1_3, "MPa"),
        f"{CID}-2:von-mises-sf": (nvm_2, ""),
        f"{CID}-2:coulomb-mohr-sf": (ncm_2, ""),
        f"{CID}-2:modified-mohr-sf": (nmm_2_3, ""),
        f"{CID}-3:critical-crack-mm": (ac_3, "mm"),
        f"{CID}-3:paris-cycles": (nf_3, ""),
        f"{CID}-3:griffith-energy-release-rate": (gic_3_3, "kJ/m^2"),
        f"{CID}-4:marin-endurance": (se_4, "MPa"),
        f"{CID}-4:basquin-notched-life": (n_b4, ""),
        f"{CID}-4:neuber-fatigue-notch-factor": (kf_4_3, ""),
        f"{CID}-5:goodman-sf": (nf_5, ""),
        f"{CID}-5:miner-remaining-cycles": (n2_5, ""),
        f"{CID}-5:goodman-langer-crossover-mean": (sm_star_5_3, "MPa"),
        f"{CID}-6:de-goodman-diameter": (d_6, "mm"),
        f"{CID}-6:rayleigh-critical-speed": (wn_6, "rad/s"),
        f"{CID}-6:dunkerley-critical-speed": (wd_6_3, "rad/s"),
        f"{CID}-7:power-screw-raising-torque": (tr_7, "N*m"),
        f"{CID}-7:bolt-separation-sf": (n0_7, ""),
        f"{CID}-7:power-screw-efficiency": (eff_7_3, ""),
        f"{CID}-8:eccentric-bolt-force": (fcrit_8, "kN"),
        f"{CID}-8:fillet-weld-leg": (hmin_8, "mm"),
        f"{CID}-8:weld-group-polar-moment": (fweld_8_3, "N/mm"),
        f"{CID}-9:spring-shear-stress": (tau_9, "MPa"),
        f"{CID}-9:spring-rate": (k_9, "N/mm"),
        f"{CID}-9:spring-surge-frequency": (fn_9_3, "Hz"),
        f"{CID}-10:ball-bearing-c10": (c10_10, "kN"),
        f"{CID}-10:petroff-torque": (tf_10, "N*m"),
        f"{CID}-10:weibull-bearing-life-reliability": (l2_10_3, "h"),
        f"{CID}-11:agma-bending-stress": (sigb_11, "MPa"),
        f"{CID}-11:agma-contact-stress": (sigc_11, "MPa"),
        f"{CID}-11:hertzian-gear-geometry-i": (sigc_11_3, "MPa"),
        f"{CID}-12:clutch-uniform-wear": (twear_12, "N*m"),
        f"{CID}-12:rss-tolerance-band": (trss_12, "mm"),
        f"{CID}-12:clutch-lockup-energy": (ec_12_3, "kJ"),
        f"{CID}-13:md02-goodman": (md02_m["nf_goodman"], ""),
        f"{CID}-13:md03-separation": (md03_m["n_sep"], ""),
        f"{CID}-14:coupled-sigma-c": (sigc_14, "MPa"),
        f"{CID}-14:coupled-pitch-bearing": (l10_14_dp, "h"),
        f"{CID}-project-guide:rehearsal-r1-sigma-c": (r1_m["sigma_c"], "MPa"),
        f"{CID}-project-guide:rehearsal-r1-nf": (r1_m["nf_shaft"], ""),
        f"{CID}-15:chained-shaft-nf": (nf_16, ""),
        f"{CID}-15:miner-bearing-duty": (l10_16, "h"),
        f"{CID}-16:discrim-m1-rev": (nf_m1_17, ""),
        f"{CID}-16:discrim-bolt-diff": (bolt_diff_17, "kN"),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechanical-reliability-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/drivetrain-rehearsal.csv")}

    v_sig1 = 0.5 * (110.0 - 30.0) + math.hypot(0.5 * (110.0 + 30.0), 50.0)
    v_nvm = 400.0 / math.sqrt(150.0**2 - 150.0 * 40.0 + 40.0**2 + 3.0 * 75.0**2)
    v_ac = ((55.0 / (1.12 * 220.0)) ** 2 / math.pi) * 1000.0
    v_se = (4.51 * 900.0**-0.265) * ((40.0 / 7.62) ** -0.107) * 0.814 * (0.5 * 900.0)
    v_nf = 1.0 / ((1.60 * 95.0) / 250.0 + (1.60 * 70.0) / 800.0)
    v_d = (
        (16.0 * 2.0 / math.pi)
        * ((2.0 * 1.60 * 300.0e3) / 250.0 + (math.sqrt(3.0) * 1.30 * 450.0e3) / 750.0)
    ) ** (1.0 / 3.0)
    v_tr = (
        15000.0 * 16.0 * ((8.0 + math.pi * 0.15 * 32.0) / (math.pi * 32.0 - 0.15 * 8.0))
        + 15000.0 * 0.12 * 22.5
    ) / 1000.0
    vm8 = 32.0 * 200.0
    sum_r2_8 = 4.0 * (80.0**2 + 60.0**2)
    v_fcrit = math.hypot(vm8 * 60.0 / sum_r2_8, 8.0 + vm8 * 80.0 / sum_r2_8)
    v_kb = (4.0 * 7.0 + 2.0) / (4.0 * 7.0 - 3.0)
    v_tau = v_kb * (8.0 * 650.0 * 35.0) / (math.pi * 5.0**3)
    v_c10 = 5.00 * ((60.0 * 1200.0 * 10000.0) / 1.0e6) ** (1.0 / 3.0)
    vt11 = (30000.0 * 22.0) / (math.pi * 1400.0)
    v_wt11 = (2000.0 * vt11) / 75.0
    v_sigb11 = v_wt11 * 1.25 * 1.20 * (1.0 / (38.0 * 3.0)) * (1.15 / 0.35)
    v_twear = 0.5 * 2 * 0.30 * 5200.0 * (0.100 + 0.060)
    md06_m = eval_lab_row(traces["MD06"])
    vt14 = (30000.0 * 30.0) / (math.pi * 1250.0)
    v_wt14 = (2000.0 * vt14) / 90.0
    v_sigc14 = CP_STEEL * math.sqrt((v_wt14 * 1.60) / (36.0 * 90.0 * 0.110))
    r2_m = eval_drivetrain_candidate(reh["R_DRIVE_2"])
    vt16 = (30000.0 * 24.0) / (math.pi * 1200.0)
    v_wt16 = (2000.0 * vt16) / 80.0
    v_ma16 = v_wt16 * 0.240 / 4.0
    v_nf16 = 1.0 / (
        (16.0 / (math.pi * 40.0**3))
        * ((2.0 * 1.50 * v_ma16 * 1000.0) / 250.0 + (math.sqrt(3.0) * vt16 * 1000.0) / 720.0)
    )
    v_nf_m2 = 200.0 / (1.20 * 150.0)

    return {
        (f"{CID}-1:principal-stress-1", "ps1-02"): (v_sig1, "MPa"),
        (f"{CID}-2:von-mises-sf", "vm-02"): (v_nvm, ""),
        (f"{CID}-3:critical-crack-mm", "lefm-02"): (v_ac, "mm"),
        (f"{CID}-4:marin-endurance", "marin-02"): (v_se, "MPa"),
        (f"{CID}-5:goodman-sf", "goodman-02"): (v_nf, ""),
        (f"{CID}-6:de-goodman-diameter", "shaft-02"): (v_d, "mm"),
        (f"{CID}-7:power-screw-raising-torque", "screw-02"): (v_tr, "N*m"),
        (f"{CID}-8:eccentric-bolt-force", "bolt-grp-02"): (v_fcrit, "kN"),
        (f"{CID}-9:spring-shear-stress", "spring-02"): (v_tau, "MPa"),
        (f"{CID}-10:ball-bearing-c10", "brg-02"): (v_c10, "kN"),
        (f"{CID}-11:agma-bending-stress", "gear-02"): (v_sigb11, "MPa"),
        (f"{CID}-12:clutch-uniform-wear", "clutch-02"): (v_twear, "N*m"),
        (f"{CID}-13:md02-goodman", "md06-nf"): (md06_m["nf_goodman"], ""),
        (f"{CID}-14:coupled-sigma-c", "coupled-02"): (v_sigc14, "MPa"),
        (f"{CID}-project-guide:rehearsal-r1-sigma-c", "r2-sigmac"): (r2_m["sigma_c"], "MPa"),
        (f"{CID}-15:chained-shaft-nf", "synth-02"): (v_nf16, ""),
        (f"{CID}-16:discrim-m1-rev", "m2-rev"): (v_nf_m2, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/mechanical-reliability-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/drivetrain-rehearsal.csv")}

    # L1
    i1 = (math.pi / 64.0) * (50.0**4 - 30.0**4)
    a1 = (math.pi / 4.0) * (50.0**2 - 30.0**2)
    sx1 = (40000.0 / a1) + (1200.0e3 * 25.0) / i1
    txy1 = (1600.0e3 * 25.0) / (2.0 * i1)
    sig1_1 = 0.5 * sx1 + math.hypot(0.5 * sx1, txy1)

    # L2
    r2 = math.hypot(60.0, 80.0)
    n_tr2 = 360.0 / (2.0 * r2)
    n_vm2 = 360.0 / math.sqrt(120.0**2 + 3.0 * 80.0**2)

    # L3
    ki3 = 1.05 * 210.0 * math.sqrt(math.pi * 0.007)
    ac3 = ((60.0 / (1.05 * 210.0)) ** 2 / math.pi) * 1000.0
    sfrac3 = 60.0 / (1.05 * math.sqrt(math.pi * 0.007))

    # L4
    ka4 = 1.58 * (840.0**-0.085)
    kb4 = (28.0 / 7.62) ** -0.107
    se4 = ka4 * kb4 * 0.59 * 0.897 * 420.0

    # L5
    ag5, bg5 = (120.0 / 780.0) ** 2, 140.0 / 260.0
    ng5 = (-bg5 + math.sqrt(bg5**2 + 4.0 * ag5)) / (2.0 * ag5)

    # L6
    sa6 = (32.0 * 1.50 * 420.0e3) / (math.pi * 44.0**3)
    tm6 = (16.0 * 600.0e3) / (math.pi * 44.0**3)
    nf6 = 1.0 / (sa6 / 260.0 + math.sqrt(3.0) * tm6 / 780.0)
    ncrit6 = 207.75 * 60.0 / (2.0 * math.pi)

    # L7
    tl7 = (
        12000.0 * 15.0 * ((math.pi * 0.14 * 30.0 - 6.0) / (math.pi * 30.0 + 0.14 * 6.0))
        + 12000.0 * 0.10 * 21.0
    ) / 1000.0

    # L8
    sum_r2_8 = 4.0 * (80.0**2 + 60.0**2)
    fx8 = (28.0 * 220.0) * 60.0 / sum_r2_8
    fweld8 = math.hypot(45000.0 / 240.0, (5.40e6 * 60.0) / (2.0 * 120.0**3 / 12.0))

    # L9
    kb9 = (4.0 * 8.0 + 2.0) / (4.0 * 8.0 - 3.0)

    # L10
    peq10 = 0.56 * 4.50 + 1.45 * 1.80
    l5_10 = 0.62 * (1.0e6 / (60.0 * 1200.0)) * (38.0 / peq10) ** 3
    somm10 = ((25.0 / 0.04) ** 2) * (0.025 * 30.0 / 1.80e6)

    # L11
    wt11 = (2000.0 * ((30000.0 * 18.0) / (math.pi * 1200.0))) / 72.0
    sigb11 = wt11 * 1.25 * 1.18 * (1.0 / (36.0 * 3.0)) * (1.15 / 0.34)
    vpitch11 = (math.pi * 72.0 * 1200.0) / 60000.0

    # L12
    tpress12 = (2.0 / 3.0) * 2 * 0.32 * 4500.0 * ((0.095**3 - 0.055**3) / (0.095**2 - 0.055**2))

    # L13
    md01_m = eval_lab_row(traces["MD01"])
    md04_m = eval_lab_row(traces["MD04"])
    md06_m = eval_lab_row(traces["MD06"])

    # L14
    t14 = (30000.0 * 25.0) / (math.pi * 1250.0)
    wt14 = (2000.0 * t14) / 90.0
    nsep14 = 7.0 / (0.75 * (0.60 * wt14 / 1000.0))
    dt14 = 42000.0 / (2.60 * CLUTCH_CP_STEEL)

    # L15
    r1_m = eval_drivetrain_candidate(reh["R_DRIVE_1"])
    r2_m = eval_drivetrain_candidate(reh["R_DRIVE_2"])

    # L16
    wt16 = (2000.0 * ((30000.0 * 20.0) / (math.pi * 1000.0))) / 80.0
    nf_paris16 = (0.0010 ** (-0.5) - 0.0100 ** (-0.5)) / (
        0.5 * 2.0e-11 * (1.12 * 140.0 * math.sqrt(math.pi)) ** 3
    )
    nsep16 = 12.0 / (0.75 * (wt16 / 1000.0))

    # L17
    nf_m1_hi = 1.0 / ((1.60 * 50.0) / 320.0 + (1.60 * 225.0) / 600.0)
    nf_m2_hi = 1.0 / ((1.20 * 50.0) / 200.0 + (1.20 * 225.0) / 600.0)

    return {
        f"{CID}-1:stress-transformation-table": {"sigma_x": sx1, "tau_xy": txy1, "sigma_1": sig1_1, "shear_regime": "0"},
        f"{CID}-2:failure-theories-table": {"n_tr": n_tr2, "n_vm": n_vm2, "ratio": n_vm2 / n_tr2, "envelope": "0"},
        f"{CID}-3:lefm-paris-table": {"k_i": ki3, "a_c_mm": ac3, "sig_frac": sfrac3, "regime": "1"},
        f"{CID}-4:marin-fatigue-table": {"k_a": ka4, "k_b": kb4, "s_e": se4, "surface_choice": "0"},
        f"{CID}-5:goodman-miner-table": {"n_gerber": ng5, "n_langer": 540.0 / 260.0, "miner_d": 0.60, "governing": "0"},
        f"{CID}-6:shaft-sizing-table": {"sigma_a": sa6, "nf_de": nf6, "ncrit_rpm": ncrit6, "stiffness_check": "0"},
        f"{CID}-7:bolted-screw-table": {"t_lower": tl7, "f_bolt": 54.0, "n_proof": (84.3 - 48.0) / 6.0, "self_lock": "0"},
        f"{CID}-8:eccentric-weld-table": {"fy_dir": 7.0, "fx_sec": fx8, "weld_f": fweld8, "crit_side": "0"},
        f"{CID}-9:spring-design-table": {"c_index": 8.0, "k_b": kb9, "l0_crit": 2.63 * 32.0 / 0.5, "stability": "0"},
        f"{CID}-10:bearing-hydro-table": {"p_eq": peq10, "l5_hr": l5_10, "sommerfeld": somm10, "regime": "0"},
        f"{CID}-11:agma-gear-table": {"w_t": wt11, "v_pitch": vpitch11, "sf_bend": 290.0 / sigb11, "failure_scaling": "0"},
        f"{CID}-12:clutch-tolerance-table": {"t_press": tpress12, "delta_t": 36000.0 / (2.5 * CLUTCH_CP_STEEL), "wc_min": 0.28, "rss_limit": "0"},
        f"{CID}-13:lab-reconciliation": {"md01_npred": md01_m["n_pred"], "md04_npred": md04_m["n_pred"], "md06_l10": md06_m["l10_hr"], "md04_diag": "0"},
        f"{CID}-14:coupled-drivetrain-table": {"torque_nm": t14, "n_sep": nsep14, "dt_clutch": dt14, "bottleneck_lever": "0"},
        f"{CID}-project-guide:rehearsal-full-reconcile": {"r1_l10": r1_m["l10_hr"], "r2_nsep": r2_m["n_sep"], "r1_dt": r1_m["dt_clutch"], "r2_l10": r2_m["l10_hr"], "decision": "0"},
        f"{CID}-15:synth-audit-table": {"w_t": wt16, "n_paris": nf_paris16, "n_sep": nsep16, "asymptote": "0"},
        f"{CID}-16:model-identifiability-table": {"nf_m1_hi": nf_m1_hi, "nf_m2_hi": nf_m2_hi, "j2_slope": 0.40, "smooth_probe": "0"},
    }


def test_mechanical_design_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.4.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["statics", "mechanics-of-materials"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "materials-science",
        "materials-engineering-fabrication",
    ]
    assert "materials-engineering-fabrication" not in MANIFEST["prerequisites"]["course_ids"]
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 119 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17

    expected_sources = {
        "mechanical-design-ref-mit-2-72-syllabus",
        "mechanical-design-ref-mit-2-72-notes",
        "mechanical-design-ref-mit-2-008-syllabus",
        "mechanical-design-ref-mit-2-008-calendar",
        "mechanical-design-ref-mit-2-75-syllabus",
        "mechanical-design-ref-mit-2-75-notes",
        "mechanical-design-ref-mit-2-002-syllabus",
        "mechanical-design-ref-mit-2-002-notes",
        "mechanical-design-ref-mit-3-032-syllabus",
        "mechanical-design-ref-mit-3-37-syllabus",
        "mechanical-design-ref-libretexts-mechanics-map",
        "mechanical-design-ref-nist-reliability",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    catalog_ids = {node["id"] for node in CURRICULUM["catalog_only"]}
    if CID not in catalog_ids and expected_sources <= set(REGISTRY):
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
    for term in ("unreviewed", "formative-only", "professional engineer", "asme", "fda"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"cnc g-code recipe|weld procedure qualification record|pe stamp authorization)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not [c for c in raw if ord(c) < 32 and c not in "\n\r\t"], path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


def test_numeric_variant_and_di_completeness():
    assert set(expected_numeric_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "numeric"
    }
    assert set(expected_variant_map()) == {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_di_map()) == {
        qid for qid, q in BANK.items() if q["type"] == "data_interpretation"
    }


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_mechanical_design_numeric_items_recompute_and_grade(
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
def test_mechanical_design_variant_items_recompute_and_grade(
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
def test_mechanical_design_data_interpretation_items_recompute_and_grade(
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


def test_mechanical_design_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(set(item["options"])) == len(item["options"]) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"]), qid
            assert len(set(item["options"])) == len(item["options"]) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_mechanical_design_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/mechanical-reliability-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"load-sweep", "preload-sweep"}

    for row in traces:
        m = eval_lab_row(row)
        assert m["fb_pred"] == pytest.approx(float(row["measured_bolt_force_kn"]), abs=0.01)
        if row["evidence_status"] == "fatigue-life-mismatch":
            assert abs(float(row["measured_cycles_n"]) - m["n_pred"]) > 5000.0
        else:
            assert float(row["measured_cycles_n"]) == pytest.approx(m["n_pred"], abs=2.0)

    md05 = next(r for r in traces if r["record_id"] == "MD05")
    assert md05["measured_l10_hr"] == ""
    assert md05["evidence_status"] == "bearing-channel-unrecorded"

    for row in load_csv("assignments/drivetrain-rehearsal.csv"):
        m = eval_drivetrain_candidate(row)
        passes = (
            m["sigma_c"] <= 1150.0
            and m["nf_shaft"] >= 1.80
            and m["l10_hr"] >= 15000.0
            and m["n_sep"] >= 2.20
            and m["dt_clutch"] <= 45.0
        )
        assert passes is (row["candidate_id"] == "R_DRIVE_1")

    project_passing = []
    for row in load_csv("assessment-specs/drivetrain-candidates.csv"):
        m = eval_drivetrain_candidate(row)
        passes = (
            m["sigma_c"] <= 1150.0
            and m["nf_shaft"] >= 1.80
            and m["l10_hr"] >= 15000.0
            and m["n_sep"] >= 2.20
            and m["dt_clutch"] <= 45.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_D1", "P_D4"]

    guide = (COURSE / "assignments/drivetrain-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_D1", "P_D2", "P_D3", "P_D4", "X_DRIVE", "R_DRIVE_1", "R_DRIVE_2"):
        assert cid in guide
    assert "4148.7" in guide


def test_mechanical_design_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-static-safety-factor",
            "Sy * sig_max**(-1)",
            "sig_max / Sy",
        ),
        (
            f"{CID}-11:symbolic-spur-gear-output-torque",
            "(N2 / N1) * T_in",
            "T_in * N1 / N2",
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
        f"{CID}-7:graph-bolted-joint-load-fraction",
        f"{CID}-11:graph-gear-output-torque-ratio",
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
