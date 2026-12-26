"""Nuclear Engineering 0.5.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/nuclear-engineering"
CID = "nuclear-engineering"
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

U_TO_MEV = 931.494
NA_AVOGADRO = 6.02214e23
E_R_J = 3.204e-11
T_0_K = 293.6
NU_0_J0 = 2.4048255577
GAMMA_TOT_XE = 0.0665
SIGMA_AX_CM2 = 2.60e-18
LAMBDA_X_S = 2.11e-5
NU_XE = 2.43
SEC_PER_YR = 3.1536e7


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_core_candidate(row: dict[str, str]) -> dict[str, float]:
    keff = float(row["k_inf"]) / (1.0 + float(row["migration_area_cm2"]) * float(row["buckling_cm2"]))
    sx_phi = SIGMA_AX_CM2 * float(row["phi_th_cm2_s"])
    xe_pcm = 1.0e5 * (GAMMA_TOT_XE * sx_phi) / (NU_XE * (LAMBDA_X_S + sx_phi))
    tmax = float(row["t_cool_k"]) + float(row["q_prime_max_w_m"]) * float(row["r_pin_m_k_w"])
    tg = float(row["buildup_factor"]) * math.exp(
        -float(row["shield_mu_per_cm"]) * float(row["shield_thickness_cm"])
    )
    dpa = float(row["sigma_d_cm2"]) * float(row["phi_fast_cm2_s"]) * SEC_PER_YR
    return {"keff": keff, "xe_pcm": xe_pcm, "tmax": tmax, "tg": tg, "dpa": dpa}


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/kinetics-shielding-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/core-shielding-rehearsal.csv")}

    # L1
    q1 = 0.00215 * U_TO_MEV
    tmax1 = math.log(0.400 / 0.100) / (0.400 - 0.100)
    zstar1 = 140.0 / (2.0 + (0.714 / (2.0 * 23.2)) * (140.0 ** (2.0 / 3.0)))

    # L2
    n_a2 = (0.75 * 6.00 * NA_AVOGADRO) / 180.0
    n_b2 = (0.25 * 6.00 * NA_AVOGADRO) / 16.0
    sig_t2 = n_a2 * 18.0e-24 + n_b2 * 3.84e-24
    mfp2 = 1.0 / sig_t2
    pow2 = (E_R_J * 0.0750 * 4.00e13 * 5.00e6) / 1.0e6
    doppler2 = math.sqrt(4.0 * 36.0 * 8.61733e-5 * 900.0 / 238.0)

    # L3
    alpha_c = (11.0 / 13.0) ** 2
    xi_c = 1.0 + (alpha_c * math.log(alpha_c)) / (1.0 - alpha_c)
    xi_mix3 = (1.000 * 0.120 + xi_c * 0.080) / 0.200
    ncoll3 = math.log(2.0e6 / 0.0253) / xi_mix3
    sdp3 = xi_mix3 * 0.200
    pesc3 = math.exp(-(0.00400 / (0.250 * (0.320 + 0.00400))) * 4.00)

    # L4
    sig_tr4 = 0.00150 + (1.0 - 2.0 / 27.0) * 0.450
    d4 = 1.0 / (3.0 * sig_tr4)
    diff_len4 = math.sqrt(d4 / 0.00150)
    dmilne4 = 0.7104 / sig_tr4
    f_leak4 = 1.0 / math.cosh(30.0 / 20.0)

    # L5
    kinf5 = 1.720 * 0.780 * 0.860 * 1.035
    bg2_5 = (NU_0_J0 / 50.0) ** 2 + (math.pi / 100.0) ** 2
    keff5 = kinf5 / (1.0 + 70.0 * bg2_5)
    bm2_5 = (kinf5 - 1.0) / 70.0
    r_sph5 = math.pi / math.sqrt(bm2_5) - 2.0
    h_opt5 = math.sqrt(3.0) * math.pi / math.sqrt(2.50e-3)

    # L6
    albedo6 = (1.0 - 2.0 * 0.850 / 40.0) / (1.0 + 2.0 * 0.850 / 40.0)
    delta6 = math.pi / (2.0 * 0.0350) - math.atan(0.850 / (1.25 * 0.0350 * 40.0)) / 0.0350
    phi_ratio6 = (0.350 * 2.00e-3 + 0.0840) / 0.0240

    # L7
    rho7 = (1.00195 - 1.0) / 1.00195
    pj7 = 0.00650 / (0.00650 - rho7)
    b7_q = 0.00650 - rho7 + 0.0750 * 4.0e-5
    w0_7 = (-b7_q + math.sqrt(b7_q**2 + 4.0 * 4.0e-5 * 0.0750 * rho7)) / (2.0 * 4.0e-5)
    t_inhour7 = 1.0 / w0_7
    lbar7 = 0.00650 / (0.00200 / 0.0125 + 0.00450 / 0.300)

    # L8
    sx_phi8 = SIGMA_AX_CM2 * 4.00e13
    xe_conc8 = (GAMMA_TOT_XE * 0.0850 * 4.00e13) / (LAMBDA_X_S + sx_phi8)
    xe_pcm8 = 1.0e5 * (SIGMA_AX_CM2 * xe_conc8) / (NU_XE * 0.0850)
    dtemp8 = -2.20 * 350.0 + (-16.0) * 25.0
    li8 = 2.93e-5
    x_to_i8 = ((li8 - LAMBDA_X_S) * GAMMA_TOT_XE) / (0.0640 * (LAMBDA_X_S + SIGMA_AX_CM2 * 5.00e13))
    t_xe_peak8 = math.log((li8 / LAMBDA_X_S) / (1.0 + x_to_i8)) / (li8 - LAMBDA_X_S) / 3600.0

    # L9
    t0_9 = 200.0 * 86400.0
    pd9 = 1200.0 * 0.0622 * (500.0 ** (-0.2) - (500.0 + t0_9) ** (-0.2))
    bu9 = (1200.0 * 200.0) / 40.0 / 1000.0
    depl9 = math.exp(-(1.170 * 580.0e-24) * 3.00e13 * (365.0 * 86400.0))

    # L10
    mu10 = 7.50 * (0.60 * 0.0560 + 0.40 * 0.0440)
    hvl10 = math.log(2.0) / mu10
    mux10 = mu10 * 14.0
    b_tay10 = 7.50 * math.exp(0.055 * mux10) + (1.0 - 7.50) * math.exp(-0.075 * mux10)
    t_broad10 = b_tay10 * math.exp(-mux10)
    compton_edge10 = 1.250 - 1.250 / (1.0 + 2.0 * (1.250 / 0.5110))

    # L11
    arg11 = (math.pi * 3.20) / (2.0 * 3.60)
    fz11 = arg11 / math.sin(arg11)
    qmax11 = fz11 * (64000.0 / 3.20)
    dt_core11 = 64000.0 / (0.350 * 4400.0)
    tmax11 = (
        565.0
        + dt_core11 / 2.0
        + qmax11 / (2.0 * math.pi * 0.00480 * 30000.0)
        + (qmax11 / (2.0 * math.pi * 16.0)) * math.log(4.80 / 4.20)
        + qmax11 / (2.0 * math.pi * 0.00410 * 5500.0)
        + qmax11 / (4.0 * math.pi * 2.60)
    )
    zmax11 = (4.00 / math.pi) * math.atan(
        (2.0 * math.pi * 0.00480 * 28000.0 * 4.00) / (math.pi * 0.360 * 4400.0)
    )

    # L12
    dpa12 = 8.50e-22 * 3.20e14 * SEC_PER_YR
    nu_nrt12 = (0.8 * 32000.0) / (2.0 * 35.0)
    pka_nrt12 = (0.8 * 0.750 * (2.0 * 56.0 / (57.0**2)) * 2.00e6) / (2.0 * 40.0)

    # L13
    ne02, ne06 = traces["NE02"], traces["NE06"]
    ne02_keff = float(ne02["k_inf"]) / (1.0 + float(ne02["migration_area_cm2"]) * float(ne02["buckling_cm2"]))
    ne06_tg = (
        float(ne06["incident_gamma_flux_cm2_s"])
        * float(ne06["buildup_factor"])
        * math.exp(-float(ne06["shield_mu_per_cm"]) * float(ne06["shield_thickness_cm"]))
    )

    # L14
    tmax14 = 575.0 + (1.45 * (3.60e8 / (2.40e4 * 3.00))) * 0.0380
    dpa14 = 8.20e-22 * 2.20e14 * SEC_PER_YR

    # L15
    r1m = eval_core_candidate(reh["R_CORE_1"])

    # L16
    keff16 = 1.260 / (1.0 + 62.0 * 0.00330)
    pd16 = 250.0 * 0.0622 * (800.0 ** (-0.2) - (800.0 + 240.0 * 86400.0) ** (-0.2))

    # L17
    k_c1_17 = 1.180 / (1.0 + 60.0 * 0.00550)
    k_c2_17 = 1.240 / (1.0 + 80.0 * 0.00550)

    return {
        f"{CID}-1:reaction-q-value": (q1, ""),
        f"{CID}-1:bateman-peak-time": (tmax1, "h"),
        f"{CID}-1:semf-beta-stability-z": (zstar1, ""),
        f"{CID}-2:mixture-mfp": (mfp2, "cm"),
        f"{CID}-2:fission-power-mw": (pow2, ""),
        f"{CID}-2:doppler-width-ev": (doppler2, ""),
        f"{CID}-3:avg-collisions": (ncoll3, ""),
        f"{CID}-3:sdp-value": (sdp3, "1/cm"),
        f"{CID}-3:epithermal-resonance-escape": (pesc3, ""),
        f"{CID}-4:diffusion-length": (diff_len4, "cm"),
        f"{CID}-4:milne-extrapolation": (dmilne4, "cm"),
        f"{CID}-4:slab-leakage-fraction": (f_leak4, ""),
        f"{CID}-5:bare-cylinder-keff": (keff5, ""),
        f"{CID}-5:critical-sphere-radius": (r_sph5, "cm"),
        f"{CID}-5:optimal-cylinder-height": (h_opt5, "cm"),
        f"{CID}-6:reflector-albedo": (albedo6, ""),
        f"{CID}-6:reflector-savings": (delta6, "cm"),
        f"{CID}-6:two-group-flux-ratio": (phi_ratio6, ""),
        f"{CID}-7:prompt-jump-ratio": (pj7, ""),
        f"{CID}-7:inhour-period-s": (t_inhour7, "s"),
        f"{CID}-7:multigroup-effective-lambda": (lbar7, ""),
        f"{CID}-8:xenon-worth-pcm": (xe_pcm8, ""),
        f"{CID}-8:temp-feedback-pcm": (dtemp8, ""),
        f"{CID}-8:xenon-peak-time-h": (t_xe_peak8, "h"),
        f"{CID}-9:way-wigner-power": (pd9, ""),
        f"{CID}-9:burnup-gwd": (bu9, ""),
        f"{CID}-9:fissile-depletion-fraction": (depl9, ""),
        f"{CID}-10:alloy-hvl": (hvl10, "cm"),
        f"{CID}-10:broad-beam-trans": (t_broad10, ""),
        f"{CID}-10:compton-edge-energy": (compton_edge10, ""),
        f"{CID}-11:axial-peaking": (fz11, ""),
        f"{CID}-11:pin-centerline-k": (tmax11, "K"),
        f"{CID}-11:clad-hotspot-elevation": (zmax11, "m"),
        f"{CID}-12:annual-dpa": (dpa12, ""),
        f"{CID}-12:nrt-displacements": (nu_nrt12, ""),
        f"{CID}-12:pka-mean-nrt-damage": (pka_nrt12, ""),
        f"{CID}-13:ne02-keff": (ne02_keff, ""),
        f"{CID}-13:ne06-trans-flux": (ne06_tg / 1.0e6, ""),
        f"{CID}-14:coupled-tmax": (tmax14, "K"),
        f"{CID}-14:coupled-dpa": (dpa14, ""),
        f"{CID}-project-guide:rehearsal-r1-keff": (r1m["keff"], ""),
        f"{CID}-project-guide:rehearsal-r1-tmax": (r1m["tmax"], "K"),
        f"{CID}-15:synth-keff": (keff16, ""),
        f"{CID}-15:synth-decay-mw": (pd16, ""),
        f"{CID}-16:discrim-c1-keff": (k_c1_17, ""),
        f"{CID}-16:discrim-delta-pcm": (abs(k_c1_17 - k_c2_17) * 1.0e5, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/kinetics-shielding-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/core-shielding-rehearsal.csv")}

    sig_a2v = (0.80 * 4.50 * NA_AVOGADRO / 150.0) * 15.0e-24 + (0.20 * 4.50 * NA_AVOGADRO / 16.0) * 0.020e-24
    sig_s2v = (0.80 * 4.50 * NA_AVOGADRO / 150.0) * 9.0e-24 + (0.20 * 4.50 * NA_AVOGADRO / 16.0) * 4.0e-24
    alpha_be = (8.0 / 10.0) ** 2
    xi_be = 1.0 + (alpha_be * math.log(alpha_be)) / (1.0 - alpha_be)
    d4v = 1.0 / (3.0 * (0.00250 + (1.0 - 2.0 / 36.0) * 0.380))
    kinf5v = 1.680 * 0.820 * 0.850 * 1.040
    bg2_5v = (NU_0_J0 / 56.5) ** 2 + (math.pi / 110.0) ** 2
    rho7v = (1.00260 - 1.0) / 1.00260
    sx8v = SIGMA_AX_CM2 * 1.50e13
    mu10v = 9.00 * (0.70 * 0.0600 + 0.30 * 0.0450)
    arg11v = (math.pi * 3.00) / (2.0 * 3.50)
    ne06 = traces["NE06"]
    r2m = eval_core_candidate(reh["R_CORE_2"])

    return {
        (f"{CID}-1:reaction-q-value", "q-02"): (0.00180 * U_TO_MEV, ""),
        (f"{CID}-2:mixture-mfp", "mfp-02"): (1.0 / (sig_a2v + sig_s2v), "cm"),
        (f"{CID}-3:avg-collisions", "ncoll-02"): (math.log(2.0e6 / 0.0253) / xi_be, ""),
        (f"{CID}-4:diffusion-length", "l-02"): (math.sqrt(d4v / 0.00250), "cm"),
        (f"{CID}-5:bare-cylinder-keff", "keff-02"): (kinf5v / (1.0 + 68.0 * bg2_5v), ""),
        (f"{CID}-6:reflector-albedo", "albedo-02"): ((1.0 - 2.0 * 1.10 / 55.0) / (1.0 + 2.0 * 1.10 / 55.0), ""),
        (f"{CID}-7:prompt-jump-ratio", "pj-02"): (0.00650 / (0.00650 - rho7v), ""),
        (f"{CID}-8:xenon-worth-pcm", "xe-02"): (1.0e5 * (GAMMA_TOT_XE * sx8v) / (NU_XE * (LAMBDA_X_S + sx8v)), ""),
        (f"{CID}-9:way-wigner-power", "ww-02"): (
            900.0 * 0.0622 * (250.0 ** (-0.2) - (250.0 + 300.0 * 86400.0) ** (-0.2)),
            "",
        ),
        (f"{CID}-10:alloy-hvl", "hvl-02"): (math.log(2.0) / mu10v, "cm"),
        (f"{CID}-11:axial-peaking", "fz-02"): (arg11v / math.sin(arg11v), ""),
        (f"{CID}-12:annual-dpa", "dpa-02"): (9.50e-22 * 2.40e14 * SEC_PER_YR, ""),
        (f"{CID}-13:ne02-keff", "ne06-keff"): (
            float(ne06["k_inf"]) / (1.0 + float(ne06["migration_area_cm2"]) * float(ne06["buckling_cm2"])),
            "",
        ),
        (f"{CID}-14:coupled-tmax", "tmax-02"): (
            580.0 + (1.35 * (4.00e8 / (2.50e4 * 3.20))) * 0.0400,
            "K",
        ),
        (f"{CID}-project-guide:rehearsal-r1-keff", "r2-keff"): (r2m["keff"], ""),
        (f"{CID}-15:synth-keff", "synth-keff-02"): (1.220 / (1.0 + 58.0 * 0.00310), ""),
        (f"{CID}-16:discrim-c1-keff", "c1-02"): (1.160 / (1.0 + 50.0 * 0.00500), ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/kinetics-shielding-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/core-shielding-rehearsal.csv")}

    tmax1 = math.log(0.400 / 0.100) / (0.400 - 0.100)
    a2_peak1 = 2000.0 * math.exp(-0.100 * tmax1)
    alpha_c = (11.0 / 13.0) ** 2
    xi_c = 1.0 + (alpha_c * math.log(alpha_c)) / (1.0 - alpha_c)
    xi_mix3 = (1.000 * 0.120 + xi_c * 0.080) / 0.200
    mr3 = (xi_mix3 * 0.200) / 5.00e-5
    sig_tr4 = 0.00150 + (1.0 - 2.0 / 27.0) * 0.450
    d4 = 1.0 / (3.0 * sig_tr4)
    l4 = math.sqrt(d4 / 0.00150)
    kinf5 = 1.720 * 0.780 * 0.860 * 1.035
    bg2_5 = (NU_0_J0 / 50.0) ** 2 + (math.pi / 100.0) ** 2
    l1sq6, l2sq6 = 1.35 / 0.0280, 0.320 / 0.0850
    pfnl6 = 1.0 / (1.0 + l1sq6 * 0.00220)
    ptnl6 = 1.0 / (1.0 + l2sq6 * 0.00220)
    keff2g6 = (0.00560 / 0.0280) * pfnl6 + (0.0238 / 0.0280) * (0.1275 / 0.0850) * pfnl6 * ptnl6
    rho7 = (1.00195 - 1.0) / 1.00195
    t0_9 = 200.0 * 86400.0
    ed9_gj = (
        1200.0
        * (0.0622 / 0.8)
        * ((3600.0**0.8 - 600.0**0.8) - ((3600.0 + t0_9) ** 0.8 - (600.0 + t0_9) ** 0.8))
    ) / 1000.0
    mu10 = 7.50 * (0.60 * 0.0560 + 0.40 * 0.0440)
    mux10 = mu10 * 14.0
    b_tay10 = 7.50 * math.exp(0.055 * mux10) + (1.0 - 7.50) * math.exp(-0.075 * mux10)
    arg11 = (math.pi * 3.20) / (2.0 * 3.60)
    qmax11 = (arg11 / math.sin(arg11)) * (64000.0 / 3.20)
    phi_yr12 = 3.20e14 * SEC_PER_YR
    dpa12 = 8.50e-22 * phi_yr12
    he_appm12 = 1.0e6 * 6.80e-28 * phi_yr12

    ne02, ne03, ne04 = traces["NE02"], traces["NE03"], traces["NE04"]
    ne03_pj = float(ne03["beta_eff"]) / (float(ne03["beta_eff"]) - float(ne03["step_reactivity_pcm"]) * 1.0e-5)
    ne04_rho = float(ne04["step_reactivity_pcm"]) * 1.0e-5
    ne04_tpred = (float(ne04["beta_eff"]) - ne04_rho) / (float(ne04["lambda_bar_per_s"]) * ne04_rho)
    ne02_tg = float(ne02["incident_gamma_flux_cm2_s"]) * float(ne02["buildup_factor"]) * math.exp(
        -float(ne02["shield_mu_per_cm"]) * float(ne02["shield_thickness_cm"])
    )

    r1m = eval_core_candidate(reh["R_CORE_1"])
    r2m = eval_core_candidate(reh["R_CORE_2"])
    keff16 = 1.260 / (1.0 + 62.0 * 0.00330)

    return {
        f"{CID}-1:threshold-bateman-table": {
            "kth": 2.0027 * (1.0 + 2.0141 / 11.0093),
            "a2_peak": a2_peak1,
            "eq_type": "0",
        },
        f"{CID}-2:eta-maxwell-table": {
            "eta": 2.42 * 480.0 / 576.0,
            "sig_maxw": 0.250 * (math.sqrt(math.pi) / 2.0) * math.sqrt(T_0_K / 587.2),
            "rate_inv": "0",
        },
        f"{CID}-3:moderation-metrics-table": {
            "alpha_c": alpha_c,
            "mu_bar": 2.0 / 36.0,
            "mr": mr3,
            "spectrum": "0",
        },
        f"{CID}-4:diffusion-table": {
            "d_cm": d4,
            "phi0_1e9": ((2.0e8 * l4) / (2.0 * d4)) / 1.0e9,
            "rms_cm": math.sqrt(6.0) * l4,
            "validity": "0",
        },
        f"{CID}-5:buckling-table": {
            "kinf": kinf5,
            "bm2_1e3": ((kinf5 - 1.0) / 70.0) * 1.0e3,
            "pnl": 1.0 / (1.0 + 70.0 * bg2_5),
            "sub_crit": "0",
        },
        f"{CID}-6:two-group-table": {
            "pfnl": pfnl6,
            "ptnl": ptnl6,
            "keff": keff2g6,
            "flux_peak": "0",
        },
        f"{CID}-7:kinetics-units-table": {
            "rho_pcm": rho7 * 1.0e5,
            "rho_dollars": rho7 / 0.00650,
            "regime": "0",
        },
        f"{CID}-8:poisoning-table": {
            "i_inf_1e15": ((0.0640 * 0.0850 * 4.00e13) / 2.93e-5) / 1.0e15,
            "sm_pcm": 1.0e5 * (0.0110 / 2.43),
            "shutdown_behavior": "0",
        },
        f"{CID}-9:decay-energy-table": {
            "ed_gj": ed9_gj,
            "fima_pct": 0.600,
            "pulse_limit": "0",
        },
        f"{CID}-10:shielding-table": {
            "tvl": math.log(10.0) / mu10,
            "mfp": mux10,
            "buildup": b_tay10,
            "regime": "0",
        },
        f"{CID}-11:pin-drops-table": {
            "dt_core": 64000.0 / (0.350 * 4400.0),
            "dt_gap": qmax11 / (2.0 * math.pi * 0.00410 * 5500.0),
            "dt_fuel": qmax11 / (4.0 * math.pi * 2.60),
            "hotspot": "0",
        },
        f"{CID}-12:dpa-helium-table": {
            "tmax_kev": (4.0 * 52.0 / (53.0**2)) * 2.00e3,
            "he_appm": he_appm12,
            "he_dpa": he_appm12 / dpa12,
            "spectrum_diff": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "ne03_pj": ne03_pj,
            "ne04_tpred": ne04_tpred,
            "ne02_tg_1e5": ne02_tg / 1.0e5,
            "ne04_diag": "0",
        },
        f"{CID}-14:coupled-constraints-table": {
            "xe_pcm": 1.0e5 * (GAMMA_TOT_XE * SIGMA_AX_CM2 * 2.50e13) / (NU_XE * (LAMBDA_X_S + SIGMA_AX_CM2 * 2.50e13)),
            "tg_1e4": 5.80 * math.exp(-0.440 * 21.0) * 1.0e4,
            "lever": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_xe": r1m["xe_pcm"],
            "r2_xe": r2m["xe_pcm"],
            "r1_tg_1e4": r1m["tg"] * 1.0e4,
            "r2_dpa": r2m["dpa"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "rho_dol": ((keff16 - 1.0) / keff16) / 0.00650,
            "bu_gwd": (250.0 * 240.0) / 25.0 / 1000.0,
            "dt_fuel": 26000.0 / (4.0 * math.pi * 2.80),
            "tg_1e3": (1.0 + 0.75 * (0.440 * 19.0)) * math.exp(-0.440 * 19.0) * 1.0e3,
        },
        f"{CID}-16:model-identifiability-table": {
            "kc2_high": 1.240 / (1.0 + 80.0 * 0.00550),
            "inv_slope_c2": 80.0 / 1.240,
            "pin_probe": "0",
        },
    }


def test_nuclear_engineering_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "calculus-3",
        "differential-equations",
        "physics-em",
        "thermodynamics",
        "materials-science",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 51
    assert len(BANK) == 120 and len(CARDS) == 80 and len(CASES) == 6
    assert sum(q["type"] == "symbolic" for q in BANK.values()) >= 2
    assert sum(q["type"] == "graph" for q in BANK.values()) >= 2
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-5:six-factor-keff-reactivity-audit-structured",
        f"{CID}-15:kinetics-decay-heat-cooling-audit-structured",
    }
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 17
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]

    expected_sources = {
        "nuceng-mit-ocw-22-01-fall-2016",
        "nuceng-mit-ocw-22-01-fall-2016-syllabus",
        "nuceng-mit-ocw-22-01-fall-2016-readings",
        "nuceng-mit-ocw-22-05-fall-2009-syllabus",
        "nuceng-mit-ocw-22-05-fall-2009-notes",
        "nuceng-mit-ocw-22-06-fall-2010-syllabus",
        "nuceng-mit-ocw-22-06-fall-2010-lectures",
        "nuceng-mit-ocw-22-02-spring-2012-syllabus",
        "nuceng-nist-xcom-database",
        "nuceng-bnl-nndc-nudat3",
        "nuceng-openstax-uphy3-ch10",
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
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv", ".md"} and path.name != "course.json":
            text = path.read_text(encoding="utf-8")
            assert not forbidden_operational.search(text), path
            if path.suffix == ".md":
                assert text.count("$$") % 2 == 0, f"Unbalanced $$ in {path}"


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_nuclear_engineering_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_nuclear_engineering_variant_items_recompute_and_grade(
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
def test_nuclear_engineering_data_interpretation_items_recompute_and_grade(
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


def test_nuclear_engineering_choice_items_grade():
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


def test_nuclear_engineering_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/kinetics-shielding-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"alpha-sweep", "beta-sweep"}

    for row in traces:
        rho = float(row["step_reactivity_pcm"]) * 1.0e-5
        beta = float(row["beta_eff"])
        pj_pred = beta / (beta - rho)
        assert pj_pred == pytest.approx(float(row["measured_prompt_jump_ratio"]), abs=2e-4)
        t_pred = (beta - rho) / (float(row["lambda_bar_per_s"]) * rho)
        if row["evidence_status"] == "inhour-period-mismatch":
            assert abs(float(row["measured_period_s"]) - t_pred) > 50.0
        else:
            assert float(row["measured_period_s"]) == pytest.approx(t_pred, abs=0.01)

    ne05 = next(r for r in traces if r["record_id"] == "NE05")
    assert ne05["transmitted_gamma_flux_cm2_s"] == ""
    assert ne05["evidence_status"] == "shielding-channel-unrecorded"

    for row in load_csv("assignments/core-shielding-rehearsal.csv"):
        m = eval_core_candidate(row)
        passes = (
            m["keff"] >= 1.000
            and m["xe_pcm"] <= 2400.0
            and m["tmax"] <= 1800.0
            and m["tg"] <= 1.00e-3
            and m["dpa"] <= 12.0
        )
        assert passes is (row["candidate_id"] == "R_CORE_1")

    project_passing = []
    for row in load_csv("assessment-specs/core-shielding-candidates.csv"):
        m = eval_core_candidate(row)
        passes = (
            m["keff"] >= 1.000
            and m["xe_pcm"] <= 2400.0
            and m["tmax"] <= 1800.0
            and m["tg"] <= 1.00e-3
            and m["dpa"] <= 12.0
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_N1", "P_N4"]

    guide = (COURSE / "assignments/core-shielding-audit-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_N1", "P_N2", "P_N3", "P_N4"):
        assert cid in guide
    assert "4.480" in guide


def test_review_regressions_for_burnup_shielding_and_identifiability():
    synthesis = (COURSE / "modules/14-cumulative-quantitative-synthesis.md").read_text(
        encoding="utf-8"
    )
    assert "1000 times the value in GWd/tHM" in synthesis
    assert "understates the broad-beam transmission by a factor of 7.48" in synthesis
    assert "non-conservative" in synthesis
    assert "conservative by a factor of 7.48" not in synthesis

    identifiability = (
        COURSE / "modules/15-model-identifiability-case-analysis.md"
    ).read_text(encoding="utf-8")
    k_c1 = 1.180 / (1.0 + 60.0 * 5.00e-3)
    k_c2 = 1.240 / (1.0 + 80.0 * 5.00e-3)
    delta_rho_pcm = (1.0 / k_c2 - 1.0 / k_c1) * 1e5
    assert delta_rho_pcm == pytest.approx(2733.7, abs=0.1)
    assert "2733.7" in identifiability and "2,733.7" in identifiability
    assert "1.67" in identifiability
    assert "2.7\\sigma" in identifiability
    assert "2200" not in identifiability and "2,200" not in identifiability
    assert "still does not separately identify" in identifiability
    assert "not $\\rho$ and $\\beta_{\\text{eff}}$ separately" in identifiability
    for path in (COURSE / "modules").glob("*.md"):
        assert "partial version 0.3.0" in path.read_text(encoding="utf-8"), path.name


def test_nuclear_engineering_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (f"{CID}-2:symbolic-macroscopic-mfp", "1 / N / sigma_t", "N * sigma_t"),
        (f"{CID}-7:symbolic-prompt-jump-ratio", "1 / (1 - rho / beta)", "beta / (beta + rho)"),
    ]
    for qid, equiv, wrong in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        assert grade(item, AttemptRequest(response=equiv)).correct, qid
        assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    for qid in (
        f"{CID}-5:graph-buckling-keff-curve",
        f"{CID}-8:graph-xenon-saturation-worth",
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
        f"{CID}-5:six-factor-keff-reactivity-audit-structured",
        f"{CID}-15:kinetics-decay-heat-cooling-audit-structured",
    ],
)
def test_nuclear_engineering_structured_items_grade(qid: str):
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
