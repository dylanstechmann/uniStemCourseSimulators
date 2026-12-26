"""Nuclear Thermal-Hydraulics, Shielding & Fuel Materials 0.5.0 package validation, provenance, CSV & independent recalculations."""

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
CID = "nuclear-thermal-hydraulics-materials"
COURSE = ROOT / "content/courses" / CID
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

SEC_PER_YR = 3.1536e7
G_ACCEL = 9.81
R_GAS = 8.314462618
MEV_TO_J = 1.60218e-13


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_thm_candidate(row: dict[str, str]) -> dict[str, float]:
    x = float(row["exit_quality_x"])
    rho_f = float(row["rho_f_kg_m3"])
    rho_g = float(row["rho_g_kg_m3"])
    slip = float(row["slip_ratio"])
    alpha_exit = 1.0 / (1.0 + ((1.0 - x) / x) * (rho_g / rho_f) * slip)

    mdnbr = float(row["q_chf_mw_m2"]) / float(row["q_peak_mw_m2"])

    q_dec_w = float(row["q_decay_mw"]) * 1.0e6
    r_loop = float(row["r_loop_m4"])
    rho0 = float(row["rho_0_kg_m3"])
    beta = float(row["beta_th_per_k"])
    cp = float(row["cp_j_kg_k"])
    dz = float(row["dz_th_m"])
    dt_nc = (
        (q_dec_w**2) * r_loop / (2.0 * (rho0**2) * beta * G_ACCEL * (cp**2) * dz)
    ) ** (1.0 / 3.0)

    t_neutron = math.exp(
        -(
            float(row["sigma_r1_per_cm"]) * float(row["t1_cm"])
            + float(row["sigma_r2_per_cm"]) * float(row["t2_cm"])
        )
    )

    a_k = float(row["k_a_m_k_w"])
    b_k = float(row["k_b_m_w"])
    t_s = float(row["t_surf_k"])
    q_prime = float(row["q_prime_peak_w_m"])
    por = float(row["porosity_p"])
    f_p = (1.0 - por) / (1.0 + 1.5 * por)
    t_cl = (
        (a_k + b_k * t_s) * math.exp((b_k * q_prime) / (4.0 * math.pi * f_p)) - a_k
    ) / b_k

    dpa = (
        float(row["sigma_d_cm2"])
        * float(row["phi_fast_cm2_s"])
        * SEC_PER_YR
        * float(row["exposure_years"])
    )
    swelling_pct = max(
        0.0, float(row["swelling_slope_pct_dpa"]) * (dpa - float(row["dpa_0"]))
    )

    return {
        "alpha_exit": alpha_exit,
        "mdnbr": mdnbr,
        "dt_nc": dt_nc,
        "t_neutron": t_neutron,
        "t_cl": t_cl,
        "swelling_pct": swelling_pct,
    }


def thm_passes(m: dict[str, float]) -> bool:
    return (
        m["alpha_exit"] <= 0.75
        and m["mdnbr"] >= 1.40
        and m["dt_nc"] <= 65.0
        and m["t_neutron"] <= 1.00e-4
        and m["t_cl"] <= 1950.0
        and m["swelling_pct"] <= 4.0
    )


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/th-materials-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/th-materials-rehearsal.csv")}

    # M1
    dh1 = (4.0 * (12.8e-3**2 - math.pi * (9.60e-3**2) / 4.0) / (math.pi * 9.60e-3)) * 1000.0
    dh1_tri = 9.00 * ((2.0 * math.sqrt(3.0) / math.pi) * ((11.4 / 9.00) ** 2) - 1.0)
    re1 = 3000.0 * 0.0120 / 9.20e-5
    f1 = 0.184 * (re1 ** -0.20)
    dp_tot1 = (
        (f1 * (3.60 / 0.0120) + 5.20) * (3000.0**2 / (2.0 * 740.0))
        + 740.0 * G_ACCEL * 3.60
    ) / 1000.0

    # M2
    a2 = 1.0 / (1.0 + (0.880 / 0.120) * (36.0 / 740.0) * 1.80)
    jg2 = 2400.0 * 0.150 / 36.0
    jf2 = 2400.0 * 0.850 / 740.0
    a2_df = jg2 / (1.13 * (jg2 + jf2) + 0.22)
    jg2_s = 1800.0 * 0.120 / 36.0
    jf2_s = 1800.0 * 0.880 / 740.0
    a2_s = jg2_s / (1.15 * (jg2_s + jf2_s) + 0.25)
    seff2 = (0.120 / 0.880) * (740.0 / 36.0) * ((1.0 - a2_s) / a2_s)

    # M3
    dp_acc3 = ((2200.0**2) * 0.140 * (1.0 / 36.0 - 1.0 / 740.0)) / 1000.0
    dp_acc3_sep = (
        (2400.0**2)
        * ((0.200**2) / (0.720 * 36.0) + (0.800**2) / (0.280 * 740.0) - 1.0 / 740.0)
    ) / 1000.0
    xtt_sq3 = ((0.850 / 0.150) ** 1.8) * (36.0 / 740.0) * ((9.00e-5 / 1.80e-5) ** 0.20)
    phi_f2_3 = 1.0 + 20.0 / math.sqrt(xtt_sq3) + 1.0 / xtt_sq3

    # M4
    h_db4 = 0.023 * (0.480 / 0.0120) * (3.20e5 ** 0.8) * (0.900 ** 0.4)
    tw4 = 618.0 + 22.65 * (1.44 ** 0.5) * math.exp(-15.5 / 8.70)
    dt_onb4 = math.sqrt((8.0 * 5.40e-3 * 618.0 * 2.64e-2 * 1.20e6) / (1.150e6 * 0.480))

    # M5
    xe5 = -0.150 + 0.090 / (0.350 * 1.150)
    dnbr5 = (2.70 * (1.0 - 1.80 * xe5)) / 1.30
    q_allow5 = (2.50 * (1.0 - 1.80 * 0.080) * ((3000.0 / 2800.0) ** 0.35)) / 1.45
    xe5_cos = -0.150 + (36.0e3 * 3.60) / (math.pi * 0.340 * 1.150e6) * (
        1.0 + math.sin(math.pi * 0.60 / 3.60)
    )
    dnbr5_nu = (2.65 * (1.0 - 1.80 * xe5_cos)) / (1.12 * 1.25)

    # M6
    mdot6 = (
        (2.0 * (780.0**2) * 1.40e-3 * G_ACCEL * 12.0e6 * 7.50) / (4500.0 * 2400.0)
    ) ** (1.0 / 3.0)
    thot6 = 545.0 + 12.0e6 / (mdot6 * 4500.0)
    dh6_relax = ((42.0 - 26.0) / (2.0 * 0.100)) * (1.0 - math.exp(-2.0 * 0.100 * 2.40 / 0.320))

    # M7
    fn7 = 5.00e11 * math.exp(-(0.160 * 24.0 + 0.105 * 60.0))
    s_cap7 = 1.50 * 0.0750 * 3.00e9
    phi_cap7_1e9 = ((s_cap7 * 2.20 / 0.340) * (1.0 - math.exp(-0.340 * 14.0))) / 1.0e9
    phi_cap7_exp_1e8 = (
        2.00 * 4.00e8 * (math.exp(-0.150 * 12.0) - math.exp(-0.350 * 12.0)) / (0.350 - 0.150)
    ) / 1.0e8

    # M8
    r0_8 = 9.00e20 * 3.50e-24 * 2.20e14
    leff8 = 1.40e-7 + 1.00e-22 * 2.20e14
    act8_gbq = ((1.40e-7 / leff8) * r0_8 * (1.0 - math.exp(-leff8 * 1.80e7))) / 1.0e9
    p_cool8 = (
        4.00e11 * math.exp(-1.40e-7 * 8.00e6) * 1.40
        + 2.50e11 * math.exp(-4.00e-8 * 8.00e6) * 2.20
    ) * MEV_TO_J * 1000.0
    t_cross8_h = (math.log(0.800 / 0.0250) / (2.00e-5 - 4.00e-7)) / 3600.0

    # M9
    xi9 = (1.0 - 0.280) / ((2.0 * 24000.0 / 40.0) ** 0.560) + 0.280
    k0_9_1e7 = (xi9 * 5.00e-7) * 1.0e7
    eta9 = (4.0 * 1.00e16 * 1.20e-7) / (2.00e-9 * 4.00e-14 * 1.20e14 * 1.00e14)
    cv9_1e11 = ((1.20e14 * 2.00e-9 / (2.0 * 1.00e16)) * (math.sqrt(1.0 + eta9) - 1.0)) * 1.0e11
    f_rec9 = 1.0 - (2.0 / 12.5) * (math.sqrt(1.0 + 12.5) - 1.0)

    # M10
    sw10 = 0.250 * (28.0 - 10.0)
    eps10 = (2.20e-6 * 150.0 * 28.0 + 8.50e-5 * 150.0 * (sw10 / 100.0)) * 100.0
    sw_rate10_bb = (
        100.0
        * ((1.08 - 1.00) * 2.00e14 * 1.60e14)
        / ((1.08 * 2.00e14 + 1.60e14) * (1.00 * 2.00e14 + 1.60e14))
        * 0.650
    )

    # M11
    dox11 = math.sqrt(1.60e7 * math.exp(-1.45e5 / (R_GAS * 1250.0)) * 500.0)
    ecr11 = (110.0 / (1.56 * 570.0)) * 100.0
    dox11_ni = math.sqrt(
        1.60e7 * math.exp(-1.45e5 / (R_GAS * 1200.0)) * 300.0
        + 1.60e7 * math.exp(-1.45e5 / (R_GAS * 1320.0)) * 200.0
    )
    ecr11_double = (2.0 * dox11_ni / (1.56 * 570.0)) * 100.0

    # M12
    fp12 = (1.0 - 0.050) / (1.0 + 1.5 * 0.050)
    tcl12 = (
        (0.0420 + 2.20e-4 * 680.0) * math.exp((2.20e-4 * 32000.0) / (4.0 * math.pi * fp12))
        - 0.0420
    ) / 2.20e-4
    qp12_kw = (
        4.0
        * math.pi
        * (
            (fp12 / 2.20e-4)
            * math.log((0.0420 + 2.20e-4 * 2400.0) / (0.0420 + 2.20e-4 * 700.0))
            + (1.20e-11 / 4.0) * (2400.0**4 - 700.0**4)
        )
    ) / 1000.0
    g_zeta12 = 1.0 - (2.0 * (0.250**2) / (1.0 - 0.250**2)) * math.log(1.0 / 0.250)
    tcl12_ann = (
        (0.0420 + 2.20e-4 * 680.0)
        * math.exp((2.20e-4 * 38000.0 * g_zeta12) / (4.0 * math.pi * fp12))
        - 0.0420
    ) / 2.20e-4

    # M13 (Lab)
    thm02, thm06 = traces["THM02"], traces["THM06"]
    a_thm02 = 1.0 / (
        1.0
        + ((1.0 - float(thm02["quality_x"])) / float(thm02["quality_x"]))
        * (float(thm02["rho_g_kg_m3"]) / float(thm02["rho_f_kg_m3"]))
        * float(thm02["slip_ratio"])
    )
    dpa06 = (
        float(thm06["sigma_d_cm2"])
        * float(thm06["fast_flux_cm2_s"])
        * SEC_PER_YR
        * float(thm06["exposure_years"])
    )
    sw06 = max(0.0, float(thm06["swelling_slope_pct_per_dpa"]) * (dpa06 - float(thm06["dpa_0"])))

    # M14
    tcl14 = (
        (0.0420 + 2.20e-4 * 680.0) * math.exp((2.20e-4 * 32000.0) / (4.0 * math.pi * fp12))
        - 0.0420
    ) / 2.20e-4
    dt_nc14 = (
        (12.0e6**2) * 2600.0 / (2.0 * (780.0**2) * 1.40e-3 * G_ACCEL * (4500.0**2) * 8.00)
    ) ** (1.0 / 3.0)

    # M15 (Project guide)
    r1 = eval_thm_candidate(reh["R_THM_1"])
    r2 = eval_thm_candidate(reh["R_THM_2"])

    # M16 (Synthesis)
    a15 = 1.0 / (1.0 + (0.840 / 0.160) * (36.0 / 740.0) * 1.70)
    tcl15 = (
        (0.0420 + 2.20e-4 * 680.0) * math.exp((2.20e-4 * 30000.0) / (4.0 * math.pi * fp12))
        - 0.0420
    ) / 2.20e-4

    # M17 (Identifiability)
    a_df1_hi = 2.880 / (1.05 * 4.00 + 0.45)
    a_df2_hi = 2.880 / (1.25 * 4.00 + 0.10)

    return {
        f"{CID}-1:subchannel-dh": (dh1, "mm"),
        f"{CID}-1:channel-dp-kpa": (dp_tot1, ""),
        f"{CID}-1:triangular-lattice-dh": (dh1_tri, ""),
        f"{CID}-2:slip-void-fraction": (a2, ""),
        f"{CID}-2:drift-flux-alpha": (a2_df, ""),
        f"{CID}-2:drift-flux-effective-slip": (seff2, ""),
        f"{CID}-3:hem-accel-dp": (dp_acc3, ""),
        f"{CID}-3:chisholm-multiplier": (phi_f2_3, ""),
        f"{CID}-3:separated-accel-dp": (dp_acc3_sep, ""),
        f"{CID}-4:dittus-boelter-h": (h_db4, ""),
        f"{CID}-4:thom-wall-temp": (tw4, "K"),
        f"{CID}-4:onb-tangency-superheat": (dt_onb4, ""),
        f"{CID}-5:local-dnbr": (dnbr5, ""),
        f"{CID}-5:allowable-flux-mdnbr": (q_allow5, ""),
        f"{CID}-5:tong-nonuniform-dnbr": (dnbr5_nu, ""),
        f"{CID}-6:nat-circ-flow": (mdot6, "kg/s"),
        f"{CID}-6:nat-circ-thot": (thot6, "K"),
        f"{CID}-6:subchannel-asymptotic-dh": (dh6_relax, ""),
        f"{CID}-7:two-layer-removal": (fn7, ""),
        f"{CID}-7:capture-gamma-flux": (phi_cap7_1e9, ""),
        f"{CID}-7:exponential-source-capture-gamma": (phi_cap7_exp_1e8, ""),
        f"{CID}-8:activation-eoi": (act8_gbq, ""),
        f"{CID}-8:cooling-decay-power": (p_cool8, ""),
        f"{CID}-8:decay-power-crossover": (t_cross8_h, ""),
        f"{CID}-9:arc-dpa-rate": (k0_9_1e7, ""),
        f"{CID}-9:steady-vacancy-conc": (cv9_1e11, ""),
        f"{CID}-9:sink-vs-recomb-fraction": (f_rec9, ""),
        f"{CID}-10:void-swelling-pct": (sw10, "%"),
        f"{CID}-10:irradiation-creep-pct": (eps10, "%"),
        f"{CID}-10:brailsford-bullough-peak-swelling": (sw_rate10_bb, ""),
        f"{CID}-11:parabolic-oxide-um": (dox11, "μm"),
        f"{CID}-11:single-sided-ecr": (ecr11, "%"),
        f"{CID}-11:nonisothermal-double-sided-ecr": (ecr11_double, ""),
        f"{CID}-12:phonon-centerline-k": (tcl12, "K"),
        f"{CID}-12:full-conductivity-qprime": (qp12_kw, ""),
        f"{CID}-12:annular-pellet-centerline": (tcl12_ann, ""),
        f"{CID}-13:thm02-alpha": (a_thm02, ""),
        f"{CID}-13:thm06-swelling-pct": (sw06, "%"),
        f"{CID}-14:coupled-tcl": (tcl14, "K"),
        f"{CID}-14:coupled-dt-nc": (dt_nc14, "K"),
        f"{CID}-project-guide:rehearsal-r1-mdnbr": (r1["mdnbr"], ""),
        f"{CID}-project-guide:rehearsal-r1-tcl": (r1["t_cl"], "K"),
        f"{CID}-project-guide:rehearsal-r2-dtnc": (r2["dt_nc"], "K"),
        f"{CID}-15:synth-void-alpha": (a15, ""),
        f"{CID}-15:synth-tcl-k": (tcl15, "K"),
        f"{CID}-16:discrim-df1-alpha": (a_df1_hi, ""),
        f"{CID}-16:discrim-alpha-gap": (abs(a_df1_hi - a_df2_hi), ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/th-materials-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/th-materials-rehearsal.csv")}

    dh1_v = (4.0 * (13.4e-3**2 - math.pi * (9.80e-3**2) / 4.0) / (math.pi * 9.80e-3)) * 1000.0
    a2_v = 1.0 / (1.0 + (0.820 / 0.180) * (36.0 / 740.0) * 2.10)
    dp_acc3_v = ((2500.0**2) * 0.180 * (1.0 / 36.0 - 1.0 / 740.0)) / 1000.0
    h_db4_v = 0.023 * (0.490 / 0.0115) * (3.80e5 ** 0.8) * (0.880 ** 0.4)
    xe5_v = -0.120 + 0.095 / (0.360 * 1.150)
    dnbr5_v = (2.70 * (1.0 - 1.80 * xe5_v)) / 1.35
    mdot6_v = (
        (2.0 * (780.0**2) * 1.40e-3 * G_ACCEL * 15.0e6 * 9.00) / (4500.0 * 2600.0)
    ) ** (1.0 / 3.0)
    fn7_v = 6.00e11 * math.exp(-(0.165 * 26.0 + 0.105 * 64.0))
    r0_8v = 7.50e20 * 4.00e-24 * 2.50e14
    leff8_v = 1.20e-7 + 1.20e-22 * 2.50e14
    act8_v_gbq = ((1.20e-7 / leff8_v) * r0_8v * (1.0 - math.exp(-leff8_v * 2.00e7))) / 1.0e9
    xi9_v = (1.0 - 0.300) / ((2.0 * 16000.0 / 40.0) ** 0.550) + 0.300
    k0_9v_1e7 = (xi9_v * 6.00e-7) * 1.0e7
    sw10_v = 0.300 * (25.0 - 8.0)
    dox11_v = math.sqrt(1.60e7 * math.exp(-1.45e5 / (R_GAS * 1300.0)) * 450.0)
    fp12_v = (1.0 - 0.060) / (1.0 + 1.5 * 0.060)
    tcl12_v = (
        (0.0420 + 2.20e-4 * 700.0) * math.exp((2.20e-4 * 36000.0) / (4.0 * math.pi * fp12_v))
        - 0.0420
    ) / 2.20e-4
    thm06 = traces["THM06"]
    a_thm06 = 1.0 / (
        1.0
        + ((1.0 - float(thm06["quality_x"])) / float(thm06["quality_x"]))
        * (float(thm06["rho_g_kg_m3"]) / float(thm06["rho_f_kg_m3"]))
        * float(thm06["slip_ratio"])
    )
    fp14_v = (1.0 - 0.045) / (1.0 + 1.5 * 0.045)
    tcl14_v = (
        (0.0420 + 2.20e-4 * 675.0) * math.exp((2.20e-4 * 34000.0) / (4.0 * math.pi * fp14_v))
        - 0.0420
    ) / 2.20e-4
    r2 = eval_thm_candidate(reh["R_THM_2"])
    a15_v = 1.0 / (1.0 + (0.800 / 0.200) * (36.0 / 740.0) * 1.80)
    a_df1_v = 3.600 / (1.05 * 5.00 + 0.45)

    return {
        (f"{CID}-1:subchannel-dh", "dh-02"): (dh1_v, "mm"),
        (f"{CID}-2:slip-void-fraction", "void-02"): (a2_v, ""),
        (f"{CID}-3:hem-accel-dp", "hem-02"): (dp_acc3_v, ""),
        (f"{CID}-4:dittus-boelter-h", "db-02"): (h_db4_v, ""),
        (f"{CID}-5:local-dnbr", "dnbr-02"): (dnbr5_v, ""),
        (f"{CID}-6:nat-circ-flow", "nc-02"): (mdot6_v, "kg/s"),
        (f"{CID}-7:two-layer-removal", "rem-02"): (fn7_v, ""),
        (f"{CID}-8:activation-eoi", "act-02"): (act8_v_gbq, ""),
        (f"{CID}-9:arc-dpa-rate", "arc-02"): (k0_9v_1e7, ""),
        (f"{CID}-10:void-swelling-pct", "swell-02"): (sw10_v, "%"),
        (f"{CID}-11:parabolic-oxide-um", "ox-02"): (dox11_v, "μm"),
        (f"{CID}-12:phonon-centerline-k", "kint-02"): (tcl12_v, "K"),
        (f"{CID}-13:thm02-alpha", "thm06-alpha"): (a_thm06, ""),
        (f"{CID}-14:coupled-tcl", "coupled-tcl-02"): (tcl14_v, "K"),
        (f"{CID}-project-guide:rehearsal-r1-mdnbr", "r2-mdnbr"): (r2["mdnbr"], ""),
        (f"{CID}-15:synth-void-alpha", "synth-alpha-02"): (a15_v, ""),
        (f"{CID}-16:discrim-df1-alpha", "df1-02"): (a_df1_v, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/th-materials-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/th-materials-rehearsal.csv")}

    re1_t = 2800.0 * 0.0115 / 9.00e-5
    f1_t = 0.184 * (re1_t ** -0.20)
    dp_fric1_t = (f1_t * (3.50 / 0.0115) * (2800.0**2) / (2.0 * 750.0)) / 1000.0

    mdot6 = (
        (2.0 * (780.0**2) * 1.40e-3 * G_ACCEL * 12.0e6 * 7.50) / (4500.0 * 2400.0)
    ) ** (1.0 / 3.0)
    dt6 = 12.0e6 / (mdot6 * 4500.0)

    eta9 = (4.0 * 1.00e16 * 1.20e-7) / (2.00e-9 * 4.00e-14 * 1.20e14 * 1.00e14)
    k2_tot9 = 1.50e14 + 4.0 * math.pi * 5.00e-9 * 2.00e21
    dsig10 = 0.35 * 3.06 * 8.00e4 * 2.50e-10 * math.sqrt(4.50e22 * 4.00e-9)
    c_tss11 = 1.20e5 * math.exp(-3.50e4 / (R_GAS * 580.0))
    tau12 = (2.50e-19 * 3.00e7) / ((1.00e-5) ** 2)

    thm01, thm03, thm04 = traces["THM01"], traces["THM03"], traces["THM04"]
    r1 = eval_thm_candidate(reh["R_THM_1"])
    r2 = eval_thm_candidate(reh["R_THM_2"])

    return {
        f"{CID}-1:hydraulics-table": {
            "re_1e5": re1_t / 1.0e5,
            "dp_fric_kpa": dp_fric1_t,
            "scaling": "0",
        },
        f"{CID}-2:kinematics-table": {
            "jg_ms": 2000.0 * 0.100 / 36.0,
            "alpha_hem": 1.0 / (1.0 + (0.900 / 0.100) * (36.0 / 740.0)),
            "drift_effect": "0",
        },
        f"{CID}-3:dp-components-table": {
            "rho_m": 1.0 / (0.160 / 36.0 + 0.840 / 740.0),
            "dp_grav_kpa": (0.680 * 36.0 + 0.320 * 740.0) * G_ACCEL * 3.60 / 1000.0,
            "acc_sign": "0",
        },
        f"{CID}-4:chen-superposition-table": {
            "htp_kw_m2_k": (2.60 * 20.0 + 0.300 * 50.0),
            "q_flux_kw_m2": (2.60 * 20.0 + 0.300 * 50.0) * 5.00,
            "suppression": "0",
        },
        f"{CID}-5:chf-exit-table": {
            "x_out": -0.160 + 0.120 / (0.340 * 1.150),
            "q_chf_out": 2.60 * (1.0 - 1.80 * (-0.160 + 0.120 / (0.340 * 1.150))),
            "crisis_mode": "0",
        },
        f"{CID}-6:loop-mixing-table": {
            "dp_buoy_pa": 780.0 * 1.40e-3 * G_ACCEL * dt6 * 7.50,
            "dh_sub_kj_kg": ((38.0 - 0.140 * 25.0) * 0.60) / 0.320,
            "nc_scaling": "0",
        },
        f"{CID}-7:multilayer-table": {
            "t_fast_1e4": math.exp(-(0.155 * 20.0 + 0.100 * 50.0)) * 1.0e4,
            "t_gamma_1e5": 3.40 * math.exp(-(0.420 * 20.0 + 0.045 * 50.0)) * 1.0e5,
            "layer_order": "0",
        },
        f"{CID}-8:activation-table": {
            "sat_frac": 1.0 - math.exp(-(1.20e-7 + 8.00e-23 * 2.50e14) * 1.50e7),
            "cool_drop": math.exp(-1.20e-7 * 1.00e7),
            "burnup_effect": "0",
        },
        f"{CID}-9:rate-theory-table": {
            "eta": eta9,
            "k2_tot_1e14": k2_tot9 / 1.0e14,
            "regime": "0",
        },
        f"{CID}-10:hardening-dbtt-table": {
            "dsigma_y_mpa": dsig10,
            "ddbtt_k": 0.55 * dsig10,
            "temp_window": "0",
        },
        f"{CID}-11:hydride-tss-table": {
            "c_tss_wppm": c_tss11,
            "hydride_excess_wppm": max(0.0, 250.0 - c_tss11),
            "orientation": "0",
        },
        f"{CID}-12:booth-fgr-table": {
            "tau": tau12,
            "fgr_pct": (4.0 * math.sqrt(tau12 / math.pi) - 1.5 * tau12) * 100.0,
            "restruct": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "thm03_dnbr": float(thm03["q_chf_mw_m2"]) / float(thm03["q_flux_mw_m2"]),
            "thm04_dnbr_pred": float(thm04["q_chf_mw_m2"]) / float(thm04["q_flux_mw_m2"]),
            "thm01_ox_um": math.sqrt(float(thm01["ox_rate_um2_h"]) * float(thm01["duration_h"])),
            "thm04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "mdnbr": 2.25 / 1.25,
            "t_n_1e5": math.exp(-(0.160 * 24.0 + 0.105 * 62.0)) * 1.0e5,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_alpha": r1["alpha_exit"],
            "r1_dt_nc": r1["dt_nc"],
            "r2_tcl": r2["t_cl"],
            "r1_swelling": r1["swelling_pct"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "dp_acc_kpa": ((2400.0**2) * 0.160 * (1.0 / 36.0 - 1.0 / 740.0)) / 1000.0,
            "tw_k": 618.0 + 22.65 * (1.40**0.5) * math.exp(-15.5 / 8.70),
            "dt_nc_k": ((10.0e6**2) * 2500.0 / (2.0 * (780.0**2) * 1.40e-3 * G_ACCEL * (4500.0**2) * 8.00)) ** (1.0 / 3.0),
            "ecr_pct": (85.0 / (1.56 * 570.0)) * 100.0,
        },
        f"{CID}-16:model-identifiability-table": {
            "alpha_match": (0.720 * 1.75) / (1.05 * 1.75 + 0.45),
            "alpha2_high": 2.880 / (1.25 * 4.00 + 0.10),
            "probe": "0",
        },
    }


def test_nthm_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "nuclear-engineering",
        "fluid-mechanics",
        "heat-mass-transfer",
        "materials-science",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(MANIFEST["assessments"]) == 19
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(q["type"] == "symbolic" for q in BANK.values()) >= 2
    assert sum(q["type"] == "graph" for q in BANK.values()) >= 2
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-5:dnbr-chf-thermal-margin-audit-structured",
        f"{CID}-10:cladding-hoop-stress-dpa-swelling-budget-structured",
    }
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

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

    expected_sources = {
        f"{CID}-ref-mit-22-312",
        f"{CID}-ref-mit-22-312-syllabus",
        f"{CID}-ref-mit-22-313j",
        f"{CID}-ref-mit-22-313j-syllabus",
        f"{CID}-ref-mit-22-313j-readings",
        f"{CID}-ref-mit-22-14",
        f"{CID}-ref-mit-22-14-syllabus",
        f"{CID}-ref-mit-22-14-notes",
        f"{CID}-ref-mit-22-14-readings",
        f"{CID}-ref-doe-1012-v2",
        f"{CID}-ref-doe-1012-v3",
        f"{CID}-ref-doe-1017-v1",
        f"{CID}-ref-doe-1017-v2",
        f"{CID}-ref-nist-xcom",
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
    for term in ("unreviewed", "formative-only", "nrc", "enrichment", "radiotherapy"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"centrifuge cascade design|weapons[- ]grade|scram recipe|control-rod pull sequence)\b",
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
def test_nthm_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + (0.0 if unit == "" and abs(val) < 1e-3 else 1.0), unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_nthm_variant_items_recompute_and_grade(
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
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + (0.0 if unit == "" and abs(val) < 1e-3 else 1.0), unit)
    assert not grade(resolved, AttemptRequest(response=wrong)).correct, key


@pytest.mark.parametrize("qid,expected_fields", sorted(expected_di_map().items()))
def test_nthm_data_interpretation_items_recompute_and_grade(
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


def test_nthm_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            opts = item["options"]
            assert len(opts) == len(set(opts))
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(opts)
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            opts = item["options"]
            assert len(opts) == len(set(opts))
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(opts)
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(opts)) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_nthm_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/th-materials-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"coolant-sweep", "flux-materials-sweep"}

    for row in traces:
        x = float(row["quality_x"])
        alpha_pred = 1.0 / (
            1.0
            + ((1.0 - x) / x)
            * (float(row["rho_g_kg_m3"]) / float(row["rho_f_kg_m3"]))
            * float(row["slip_ratio"])
        )
        assert alpha_pred == pytest.approx(float(row["recorded_alpha"]), abs=2e-4)

        dnbr_pred = float(row["q_chf_mw_m2"]) / float(row["q_flux_mw_m2"])
        if row["evidence_status"] == "dnbr-channel-mismatch":
            assert abs(float(row["recorded_dnbr"]) - dnbr_pred) > 0.5
        else:
            assert float(row["recorded_dnbr"]) == pytest.approx(dnbr_pred, abs=1e-3)

        dpa = (
            float(row["sigma_d_cm2"])
            * float(row["fast_flux_cm2_s"])
            * SEC_PER_YR
            * float(row["exposure_years"])
        )
        sw_pred = max(0.0, float(row["swelling_slope_pct_per_dpa"]) * (dpa - float(row["dpa_0"])))
        assert float(row["recorded_swelling_pct"]) == pytest.approx(sw_pred, abs=1e-3)

    thm05 = next(r for r in traces if r["record_id"] == "THM05")
    assert thm05["recorded_ox_um"] == ""
    assert thm05["evidence_status"] == "oxide-channel-unrecorded"

    for row in load_csv("assignments/th-materials-rehearsal.csv"):
        m = eval_thm_candidate(row)
        assert thm_passes(m) is (row["candidate_id"] == "R_THM_1")

    project_passing = []
    for row in load_csv("assessment-specs/th-materials-candidates.csv"):
        m = eval_thm_candidate(row)
        if thm_passes(m):
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_THM1", "P_THM4"]

    guide = (COURSE / "assignments/th-materials-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_THM1", "P_THM2", "P_THM3", "P_THM4", "X_THM"):
        assert cid in guide
    assert "1.250" in guide


def test_review_regressions_for_void_slip_wall_temperature_and_versions():
    coupled = (
        COURSE / "modules/14-coupled-thermal-hydraulics-shielding-materials.md"
    ).read_text(encoding="utf-8")
    assert "separated-flow, constant-slip mass-flux split" in coupled
    assert "S=\\frac{u_g}{u_f}" in coupled
    assert "not a homogeneous-mixture assumption" in coupled
    assert "A unit mass of mixture occupies a vapor volume" not in coupled

    synthesis = (
        COURSE / "modules/15-cumulative-quantitative-synthesis.md"
    ).read_text(encoding="utf-8")
    for expected in (
        "24.35\\text{ kPa}",
        "\\alpha=0.7966",
        "\\alpha=0.6619",
        "about 8.4 K",
        "about 0.88 K",
        "about 7.5 K",
        "about 19.5%",
        "about 4.9%",
    ):
        assert expected in synthesis
    assert "24.36" not in synthesis
    assert "1363.6" not in synthesis
    assert "different rounding path" not in synthesis
    assert "S=2.0$ it gives $\\alpha=0.6619$" in synthesis

    # Independent checks of the corrected zero-slip direction and pressure split.
    def alpha(slip: float) -> float:
        return 1.0 / (1.0 + (0.84 / 0.16) * (36.0 / 740.0) * slip)

    assert alpha(1.0) == pytest.approx(0.7966, abs=1e-4)
    assert alpha(2.0) == pytest.approx(0.6619, abs=1e-4)
    assert alpha(1.70) == pytest.approx(0.69726, abs=1e-5)
    q = 1.40
    p = 15.5
    dt_nom = 22.65 * q**0.5 * math.exp(-p / 8.70)
    p_low = 0.9 * p
    dt_low = 22.65 * q**0.5 * math.exp(-p_low / 8.70)
    assert dt_low / dt_nom - 1.0 == pytest.approx(0.195, abs=0.002)
    assert 22.65 * (1.1 * q) ** 0.5 * math.exp(-p / 8.70) / dt_nom - 1.0 == pytest.approx(
        0.049, abs=0.001
    )
    for path in (COURSE / "modules").glob("*.md"):
        assert "partial version 0.3.0" in path.read_text(encoding="utf-8"), path.name


def test_nthm_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-drift-flux-void",
            "1 / (C_0 * (j / j_g) + V_gj / j_g)",
            "j_g / (C_0 * j - V_gj)",
        ),
        (
            f"{CID}-6:symbolic-coolant-temp-rise",
            "(Q / m_dot) / c_p",
            "Q * c_p / m_dot",
        ),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-5:graph-chf-quality-scaling",
        f"{CID}-10:graph-void-swelling-incubation",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 100) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 100) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-5:dnbr-chf-thermal-margin-audit-structured",
        f"{CID}-10:cladding-hoop-stress-dpa-swelling-budget-structured",
    ],
)
def test_nthm_structured_items_grade(qid: str):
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

    res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
    assert not res_malformed.correct and res_malformed.score == 0, qid
    assert res_malformed.feedback.diagnosis == "malformed_response", qid
