"""RF, Microwave Engineering, Waveguides, RF Coils & EMC Instrumentation 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/structured/variant grading,
KaTeX/plain-text/worked-example formatting checks, and non-regulatory RF/medical/EMC scope tests.
"""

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
from courselab.symbolic import SymbolicExpressionError, equivalent
from courselab.units import parse_unit
from courselab.variants import resolve_variant
try:
    from tests.content._symbolic_graph_helpers import (
        assert_structured_rubric_items,
        assert_symbolic_and_graph_items,
    )
except ModuleNotFoundError:
    from _symbolic_graph_helpers import (
        assert_structured_rubric_items,
        assert_symbolic_and_graph_items,
    )

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/rf-microwave-electromagnetics-antennas"
CID = "rf-microwave-electromagnetics-antennas"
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

ALLOWED_RFME_SOURCES = {
    "rfme-mit-6-013",
    "rfme-mit-6-013-syl",
    "rfme-mit-6-630",
    "rfme-mit-6-630-syl",
    "rfme-mit-6-776",
    "rfme-mit-6-661",
    "rfme-nist-rf",
}

C0 = 2.99792458e8
MU0 = 4.0 * math.pi * 1e-7
EPS0 = 8.8541878128e-12
ETA0 = math.sqrt(MU0 / EPS0)
KB = 1.380649e-23
T0 = 290.0
SIGMA_CU = 5.80e7
GAMMA_H1_KHZ_T = 42577.478518
P11_PRIME = 1.84118378


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_kwargs(**overrides: float) -> tuple[dict[str, float], set[str]]:
    base = dict(
        z0=50.0,
        r_load=65.0,
        x_load=15.0,
        alpha=0.060,
        line_len=1.50,
        f0_khz=3_000_000.0,
        q0=4000.0,
        beta_c=1.00,
        wg_a_mm=72.14,
        pt_w=0.050,
        gt=12.0,
        gr=12.0,
        range_m=10000.0,
        ta_k=150.0,
        b_rx_khz=1000.0,
        f1=1.35,
        g1=20.0,
        f2=6.00,
        iip3_lna_uw=10000.0,
        iip3_mix_uw=80000.0,
        shield_t_mm=1.50,
        shield_sigma_ms=35.0,
        slot_mm=1.50,
        e_ext_vm=10.0,
        loop_cm2=0.50,
        c_cap_cu=18000.0,
        r_disc=0.060,
        life_yr=8.0,
        c_maint_cu=1200.0,
        c_var_cu=8.0,
        runs_yr=150.0,
    )
    base.update(overrides)
    z0 = base["z0"]
    gamma_l = math.hypot(base["r_load"] - z0, base["x_load"]) / math.hypot(
        base["r_load"] + z0, base["x_load"]
    )
    vswr_l = (1.0 + gamma_l) / (1.0 - gamma_l)
    eta_mis = 1.0 - gamma_l**2
    l_line = math.exp(2.0 * base["alpha"] * base["line_len"])
    l_pre = l_line / eta_mis
    ql = base["q0"] / (1.0 + base["beta_c"])
    b3db_khz = base["f0_khz"] / ql

    f0_hz = base["f0_khz"] * 1e3
    lam_m = C0 / f0_hz
    fc10_khz = (C0 / (2.0 * base["wg_a_mm"] * 1e-3)) * 1e-3
    r_mode = base["f0_khz"] / fc10_khz

    ae_cm2 = (base["gr"] * lam_m**2 / (4.0 * math.pi)) * 1e4
    pr_ant_w = (
        base["pt_w"]
        * base["gt"]
        * base["gr"]
        * (lam_m / (4.0 * math.pi * base["range_m"])) ** 2
    )
    f_cas = l_pre * (base["f1"] + (base["f2"] - 1.0) / base["g1"])
    t_sys_k = base["ta_k"] + T0 * (f_cas - 1.0)
    n_sys_w = KB * t_sys_k * (base["b_rx_khz"] * 1e3)
    snr_out = pr_ant_w / n_sys_w

    inv_iip3_lna_cas = (1.0 / base["iip3_lna_uw"]) + (base["g1"] / base["iip3_mix_uw"])
    iip3_ant_uw = l_pre / inv_iip3_lna_cas
    sfdr_v = ((iip3_ant_uw * 1e-6) / n_sys_w) ** (1.0 / 3.0)

    sigma_s = base["shield_sigma_ms"] * 1e6
    delta_s_m = 1.0 / math.sqrt(math.pi * f0_hz * MU0 * sigma_s)
    s_abs = math.exp(min((base["shield_t_mm"] * 1e-3) / delta_s_m, 700.0))
    slot_m = base["slot_mm"] * 1e-3
    s_slot = (lam_m / (2.0 * slot_m)) if slot_m < 0.5 * lam_m else 1.0
    s_eff = min(s_abs, s_slot)
    e_int_vm = base["e_ext_vm"] / s_eff
    v_loop_mv = ((2.0 * math.pi / lam_m) * e_int_vm * (base["loop_cm2"] * 1e-4)) * 1e3

    r, n = base["r_disc"], base["life_yr"]
    crf = r * ((1.0 + r) ** n) / (((1.0 + r) ** n) - 1.0)
    c_ann = base["c_cap_cu"] * crf
    lcer = (c_ann + base["c_maint_cu"]) / base["runs_yr"] + base["c_var_cu"]

    fails: set[str] = set()
    if vswr_l > 1.80 or l_pre > 1.60 or b3db_khz < 1000.0 or not (1.25 <= r_mode <= 1.90):
        fails.add("match_resonator")
    if f_cas > 2.50 or t_sys_k > 600.0 or snr_out < 400.0:
        fails.add("friis_noise_snr")
    if iip3_ant_uw < 2500.0 or sfdr_v < 6000.0:
        fails.add("linearity_sfdr")
    if s_eff < 20.0 or v_loop_mv > 2.00:
        fails.add("emi_shielding")
    if base["c_cap_cu"] > 25000.0 or lcer > 45.0:
        fails.add("bench_econ")

    return {
        "gamma_l": gamma_l,
        "vswr_l": vswr_l,
        "l_pre": l_pre,
        "ql": ql,
        "b3db_khz": b3db_khz,
        "r_mode": r_mode,
        "ae_cm2": ae_cm2,
        "f_cas": f_cas,
        "t_sys_k": t_sys_k,
        "snr_out": snr_out,
        "iip3_ant_uw": iip3_ant_uw,
        "sfdr_v": sfdr_v,
        "s_eff": s_eff,
        "v_loop_mv": v_loop_mv,
        "c_ann": c_ann,
        "lcer": lcer,
    }, fails


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    return eval_capstone_kwargs(
        z0=float(row["z0_ohm"]),
        r_load=float(row["r_load_ohm"]),
        x_load=float(row["x_load_ohm"]),
        alpha=float(row["alpha_np_m"]),
        line_len=float(row["line_len_m"]),
        f0_khz=float(row["f0_khz"]),
        q0=float(row["q0_cavity"]),
        beta_c=float(row["beta_couple"]),
        wg_a_mm=float(row["wg_a_mm"]),
        pt_w=float(row["pt_w"]),
        gt=float(row["gt_ratio"]),
        gr=float(row["gr_ratio"]),
        range_m=float(row["range_m"]),
        ta_k=float(row["ta_k"]),
        b_rx_khz=float(row["b_rx_khz"]),
        f1=float(row["lna_f1_ratio"]),
        g1=float(row["lna_g1_ratio"]),
        f2=float(row["if_f2_ratio"]),
        iip3_lna_uw=float(row["iip3_lna_uw"]),
        iip3_mix_uw=float(row["iip3_mix_uw"]),
        shield_t_mm=float(row["shield_thick_mm"]),
        shield_sigma_ms=float(row["shield_sigma_ms_m"]),
        slot_mm=float(row["slot_len_mm"]),
        e_ext_vm=float(row["e_ext_v_m"]),
        loop_cm2=float(row["loop_area_cm2"]),
        c_cap_cu=float(row["c_cap_cu"]),
        r_disc=float(row["discount_r"]),
        life_yr=float(row["life_yr"]),
        c_maint_cu=float(row["c_maint_cu_yr"]),
        c_var_cu=float(row["c_var_cu_run"]),
        runs_yr=float(row["runs_per_yr"]),
    )


def calc(family: str, p: list) -> float:
    if family == "exact":
        return float(p[0])
    if family == "z0_lc":
        return math.sqrt(p[0] / p[1])
    if family == "vp_km":
        return (1.0 / math.sqrt(p[0] * p[1])) * 1e-3
    if family == "delay_us":
        length_m, eps_r = p
        return (length_m / (C0 / math.sqrt(eps_r))) * 1e6
    if family == "vswr_real":
        rl, z0 = p
        g = abs((rl - z0) / (rl + z0))
        return (1.0 + g) / (1.0 - g)
    if family == "qwt_mm":
        f_hz, eps_eff = p
        return (C0 / (4.0 * f_hz * math.sqrt(eps_eff))) * 1e3
    if family == "skin_cu_um":
        return (1.0 / math.sqrt(math.pi * p[0] * MU0 * SIGMA_CU)) * 1e6
    if family == "eps_eff":
        eps_r, w_h = p
        return 0.5 * (eps_r + 1.0) + 0.5 * (eps_r - 1.0) / math.sqrt(1.0 + 12.0 / w_h)
    if family == "lam_g_mm":
        f_hz, eps_eff = p
        return (C0 / f_hz) / math.sqrt(eps_eff) * 1e3
    if family == "alpha_d":
        f_hz, eps_r, w_h, tand = p
        ee = calc("eps_eff", [eps_r, w_h])
        return math.pi * f_hz * eps_r * (ee - 1.0) * tand / (C0 * math.sqrt(ee) * (eps_r - 1.0))
    if family == "alpha_c":
        f_hz, z0, w_m = p
        rs = math.sqrt(math.pi * f_hz * MU0 / SIGMA_CU)
        return rs / (z0 * w_m)
    if family == "vg_km":
        return C0 * math.sqrt(1.0 - p[0] ** 2) * 1e-3
    if family == "wg_lam_g_mm":
        f_hz, a_m = p
        fc = C0 / (2.0 * a_m)
        return (C0 / f_hz) / math.sqrt(1.0 - (fc / f_hz) ** 2) * 1e3
    if family == "z_te":
        return ETA0 / math.sqrt(1.0 - p[0] ** 2)
    if family == "alpha_ev":
        a_m, f_ratio = p
        return (2.0 * math.pi / (2.0 * a_m)) * math.sqrt(1.0 - f_ratio**2)
    if family == "ae_cm2":
        g_r, f_hz = p
        return (g_r * (C0 / f_hz) ** 2 / (4.0 * math.pi)) * 1e4
    if family == "friis_uj_s":
        pt, gt, gr, f_hz, r_m = p
        return pt * gt * gr * ((C0 / f_hz) / (4.0 * math.pi * r_m)) ** 2 * 1e6
    if family == "vn_mv":
        temp_k, r_ohm, bw_hz = p
        return math.sqrt(4.0 * KB * temp_k * r_ohm * bw_hz) * 1e3
    if family == "slot_ratio":
        f_hz, slot_m = p
        return (C0 / f_hz) / (2.0 * slot_m)
    if family == "vloop_mv":
        f_hz, e_int, area_m2 = p
        return (2.0 * math.pi / (C0 / f_hz)) * e_int * area_m2 * 1e3
    if family == "e_cm_mvm":
        f_hz, length_m, i_a, r_m = p
        return (MU0 * 2.0 * math.pi * f_hz * i_a * length_m) / (4.0 * math.pi * r_m) * 1e3
    if family == "gamma_in_cable":
        z0, rl, xl, alpha, length_m = p
        gl = math.hypot(rl - z0, xl) / math.hypot(rl + z0, xl)
        return gl * math.exp(-2.0 * alpha * length_m)
    if family == "crf_ann":
        cap, rate, years = p
        crf = rate * ((1.0 + rate) ** years) / (((1.0 + rate) ** years) - 1.0)
        return cap * crf
    if family == "rss_weighted":
        return math.sqrt(sum((s * u) ** 2 for s, u in p))
    if family == "var_share_pct":
        target_sq = (p[0][0] * p[0][1]) ** 2
        tot_sq = sum((s * u) ** 2 for s, u in p)
        return 100.0 * target_sq / tot_sq
    if family == "cap_metric":
        key, kwargs = p
        m, _ = eval_capstone_kwargs(**kwargs)
        return m[key]
    raise AssertionError(f"Unknown calc family: {family}")


NUM_CASES = [
    (f"{CID}-1:char-impedance-lossless", "z0_lc", [250e-9, 100e-12]),
    (f"{CID}-1:phase-velocity-km-s", "vp_km", [250e-9, 100e-12]),
    (f"{CID}-1:phase-constant-rad-m", "exact", [2.0 * math.pi * 1.0e9 / 2.0e8]),
    (f"{CID}-1:low-loss-attenuation-np-m", "exact", [0.5 * (12.0 / 50.0 + 8.0e-5 * 50.0)]),
    (f"{CID}-2:load-vswr-resistive", "vswr_real", [150.0, 50.0]),
    (f"{CID}-2:quarter-wave-z0", "exact", [math.sqrt(50.0 * 125.0)]),
    (f"{CID}-2:quarter-wave-length-mm", "qwt_mm", [1.0e9, 4.0]),
    (f"{CID}-2:reflected-power-pct-complex", "exact", [100.0 * 2500.0 / 12500.0]),
    (f"{CID}-3:normalized-conductance-smith", "exact", [0.5]),
    (f"{CID}-3:stub-susceptance-g1-circle", "exact", [2.0 * 0.5 / math.sqrt(0.75)]),
    (f"{CID}-3:short-stub-electrical-length", "exact", [math.pi / 4.0]),
    (f"{CID}-3:smith-full-rotation-mm", "exact", [60.0]),
    (f"{CID}-4:l-network-q-match", "exact", [math.sqrt(250.0 / 50.0 - 1.0)]),
    (f"{CID}-4:l-network-series-reactance", "exact", [100.0]),
    (f"{CID}-4:l-network-3db-bandwidth", "exact", [13560.0 / 2.0]),
    (f"{CID}-4:two-section-virtual-resistance", "exact", [math.sqrt(50.0 * 800.0)]),
    (f"{CID}-5:lossless-s21-unitarity", "exact", [math.sqrt(1.0 - 0.36)]),
    (f"{CID}-5:s21-delivered-power-w", "exact", [20.0 * 0.49]),
    (f"{CID}-5:attenuator-short-input-gamma", "exact", [0.25]),
    (f"{CID}-5:vna-1port-deembed-gamma", "exact", [0.40 / (0.90 + 0.25 * 0.40)]),
    (f"{CID}-6:copper-skin-depth-um", "skin_cu_um", [1.0e9]),
    (f"{CID}-6:microstrip-eps-eff", "eps_eff", [4.40, 2.00]),
    (f"{CID}-6:microstrip-guided-wavelength-mm", "lam_g_mm", [2.4e9, calc("eps_eff", [4.40, 2.00])]),
    (f"{CID}-6:microstrip-dielectric-alpha", "alpha_d", [3.0e9, 4.40, 2.00, 0.020]),
    (f"{CID}-7:waveguide-group-velocity", "vg_km", [0.80]),
    (f"{CID}-7:wr90-guide-wavelength-mm", "wg_lam_g_mm", [10.0e9, 22.86e-3]),
    (f"{CID}-7:waveguide-te-impedance-ohm", "z_te", [0.60]),
    (f"{CID}-7:circular-waveguide-te11-cutoff-mm", "exact", [2.0 * math.pi * 15.0 / P11_PRIME]),
    (f"{CID}-8:cavity-loaded-q", "exact", [2000.0]),
    (f"{CID}-8:cavity-3db-bandwidth-khz", "exact", [1500.0]),
    (f"{CID}-8:mri-proton-larmor-khz", "exact", [GAMMA_H1_KHZ_T * 1.50]),
    (f"{CID}-8:rf-coil-sample-loading-pct", "exact", [100.0 * (1.0 - 75.0 / 300.0)]),
    (f"{CID}-9:antenna-effective-aperture-cm2", "ae_cm2", [12.0, 3.0e9]),
    (f"{CID}-9:dipole-radiation-efficiency-pct", "exact", [100.0 * 73.1 / 90.0]),
    (f"{CID}-9:fraunhofer-far-field-m", "exact", [2.0 * 1.44 / (C0 / 3.0e9)]),
    (f"{CID}-9:friis-received-power-uj-s", "friis_uj_s", [10.0, 10.0, 10.0, 3.0e9, 100.0]),
    (f"{CID}-10:friis-2stage-noise-factor", "exact", [1.40 + 5.0 / 20.0]),
    (f"{CID}-10:equivalent-noise-temp-k", "exact", [290.0 * 0.80]),
    (f"{CID}-10:cascaded-iip3-uj-s", "exact", [1.0 / (1.0 / 10000.0 + 20.0 / 80000.0)]),
    (f"{CID}-10:johnson-nyquist-voltage-mv", "vn_mv", [300.0, 100_000.0, 25.0e6]),
    (f"{CID}-11:superhet-image-freq-khz", "exact", [121400.0]),
    (f"{CID}-11:iq-image-rejection-ratio", "exact", [4.0 / (0.04**2 + 0.03**2)]),
    (f"{CID}-11:reciprocal-mixing-snr", "exact", [1e-4 / (1e-12 * 2e5)]),
    (f"{CID}-11:switching-mixer-efficiency-pct", "exact", [100.0 * (2.0 / math.pi) ** 2]),
    (f"{CID}-12:slot-aperture-shielding-ratio", "slot_ratio", [3.0e9, 2.0e-3]),
    (f"{CID}-12:copper-foil-absorption-ratio", "exact", [math.exp(30.0 / calc("skin_cu_um", [10.0e6]))]),
    (f"{CID}-12:faraday-ground-loop-emf-mv", "vloop_mv", [3.0e9, 0.50, 2.0e-4]),
    (f"{CID}-12:common-mode-cable-field-mvm", "e_cm_mvm", [100.0e6, 0.50, 100e-6, 3.0]),
    (f"{CID}-13:lab-vn6-gamma-in", "gamma_in_cable", [50.0, 150.0, 50.0, 0.10, 1.00]),
    (f"{CID}-13:lab-nf6-cascaded-fcas", "exact", [1.40 * (1.30 + 7.50 / 25.0)]),
    (f"{CID}-14:crf-annualized-rf-bench", "crf_ann", [18000.0, 0.060, 8]),
    (f"{CID}-14:gum-friis-quadrature-pct", "rss_weighted", [(1.0, 2.0), (1.0, 4.0), (1.0, 4.0), (-2.0, 3.0)]),
    (f"{CID}-15:capstone-rrf1-fcas", "cap_metric", ["f_cas", {}]),
    (f"{CID}-15:capstone-rrf1-snr", "cap_metric", ["snr_out", {}]),
    (f"{CID}-16:synthesis-coax-ingress-fcas", "cap_metric", ["f_cas", {"alpha": 0.400}]),
    (f"{CID}-16:synthesis-slot-gasket-vloop-mv", "cap_metric", ["v_loop_mv", {"slot_mm": 10.0}]),
    (f"{CID}-17:case-m2-reflected-power-pct", "exact", [100.0 * 0.45**2]),
    (f"{CID}-17:case-verload-disc-snr", "exact", [0.250 / 0.030]),
]

VARIANT_CASES = [
    (f"{CID}-1:char-impedance-lossless", "q-02", "z0_lc", [450e-9, 80e-12]),
    (f"{CID}-2:load-vswr-resistive", "q-02", "vswr_real", [100.0, 50.0]),
    (f"{CID}-3:normalized-conductance-smith", "q-02", "exact", [0.25]),
    (f"{CID}-4:l-network-q-match", "q-02", "exact", [3.0]),
    (f"{CID}-5:lossless-s21-unitarity", "q-02", "exact", [math.sqrt(1.0 - 0.28**2)]),
    (f"{CID}-6:copper-skin-depth-um", "q-02", "skin_cu_um", [100.0e6]),
    (f"{CID}-7:waveguide-group-velocity", "q-02", "vg_km", [0.60]),
    (f"{CID}-8:cavity-loaded-q", "q-02", "exact", [1000.0]),
    (f"{CID}-9:antenna-effective-aperture-cm2", "q-02", "ae_cm2", [20.0, 3.0e9]),
    (f"{CID}-10:friis-2stage-noise-factor", "q-02", "exact", [1.40 + 5.0 / 10.0]),
    (f"{CID}-11:superhet-image-freq-khz", "q-02", "exact", [142800.0]),
    (f"{CID}-12:slot-aperture-shielding-ratio", "q-02", "slot_ratio", [3.0e9, 5.0e-3]),
    (f"{CID}-13:lab-vn6-gamma-in", "q-02", "gamma_in_cable", [50.0, 100.0, 50.0, 0.12, 1.00]),
    (f"{CID}-14:crf-annualized-rf-bench", "q-02", "crf_ann", [24000.0, 0.050, 10]),
    (
        f"{CID}-15:capstone-rrf1-fcas",
        "q-02",
        "cap_metric",
        [
            "f_cas",
            {
                "r_load": 56.0, "x_load": 8.0, "alpha": 0.045, "line_len": 1.20,
                "f1": 1.25, "g1": 22.0, "f2": 5.50,
            },
        ],
    ),
    (f"{CID}-16:synthesis-coax-ingress-fcas", "q-02", "cap_metric", ["f_cas", {"alpha": 0.250}]),
    (f"{CID}-17:case-m2-reflected-power-pct", "q-02", "exact", [100.0 * 0.35**2]),
]

DI_CASES = [
    (f"{CID}-1:ptfe-coax-delay-audit", "delay_us", "delay_us", [40.0, 2.25]),
    (f"{CID}-2:quarter-wave-inverter-audit", "zin_ohm", "exact", [100.0]),
    (f"{CID}-3:open-stub-length-audit", "stub_len_mm", "exact", [15.0]),
    (f"{CID}-4:l-match-coil-efficiency-audit", "eta_match_pct", "exact", [100.0 / 1.2]),
    (f"{CID}-5:lossy-twoport-dissipation-audit", "diss_pct", "exact", [27.0]),
    (f"{CID}-6:conductor-vs-dielectric-loss-audit", "alpha_c_inv_m", "alpha_c", [4.0e9, 50.0, 3.0e-3]),
    (f"{CID}-7:evanescent-waveguide-attenuation-audit", "alpha_ev_inv_m", "alpha_ev", [22.86e-3, 0.60]),
    (f"{CID}-8:cavity-overcoupled-gamma-audit", "gamma0_ratio", "exact", [1.0 / 3.0]),
    (f"{CID}-9:far-field-e-field-friis-audit", "erms_mv_m", "exact", [math.sqrt(ETA0 * 1e-6) * 1e3]),
    (f"{CID}-10:pre-lna-loss-noise-audit", "f_cas_with_loss", "exact", [1.50 * 1.65]),
    (f"{CID}-11:low-side-lo-architecture-audit", "flo_khz", "exact", [388000.0]),
    (f"{CID}-12:split-plane-loop-penalty-audit", "emf_mult_ratio", "exact", [8.0]),
    (f"{CID}-13:lab-sm5-srf-deficit-audit", "sm5_deficit_pct", "exact", [100.0 * (100.0 / 1.2 - 48.0) / (100.0 / 1.2)]),
    (f"{CID}-14:gum-friis-range-share-audit", "range_var_share_pct", "var_share_pct", [(-2.0, 3.0), (1.0, 2.0), (1.0, 4.0), (1.0, 4.0)]),
    (
        f"{CID}-15:capstone-prf1-iip3-audit",
        "prf1_iip3_uw",
        "cap_metric",
        [
            "iip3_ant_uw",
            {"r_load": 55.0, "x_load": 10.0, "alpha": 0.050, "g1": 120.0, "f1": 1.20, "iip3_lna_uw": 10000.0, "iip3_mix_uw": 60000.0},
        ],
    ),
    (f"{CID}-16:synthesis-max-preloss-audit", "lpre_max_ratio", "exact", [2.50 / 1.60]),
    (f"{CID}-17:case-coupler-disc-snr-audit", "coupler_snr", "exact", [(20.25 - 4.00) / 2.50]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(
            BANK[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_provenance_sources_units_katex_and_non_regulatory_scope():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "RF, Microwave Engineering, Waveguides, RF Coils & EMC Instrumentation"
    )
    assert MANIFEST["domain"] == "Electrical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["accessibility"]["math_format"] == "latex-with-text-alternative"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "physics-em",
        "circuits-2",
        "analog-electronics",
        "signals-and-systems",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "differential-equations",
        "instrumentation-and-sensors",
        "optics-photonics-microscopy",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert sum(1 for p in COURSE.rglob("*") if p.is_file()) == 30

    # Backticked prerequisite course IDs in syllabus.md
    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.1." in syllabus_text
    for prereq_id in (
        MANIFEST["prerequisites"]["course_ids"] + MANIFEST["prerequisites"]["recommended_course_ids"]
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    # Verify capstone guide is Lesson 15 in Week 13
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert f"{CID}-15" in week13["lesson_ids"]

    all_lo_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
    assert all(
        o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
        for o in MANIFEST["lesson_objectives"]
    )

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        assert "*" not in lesson["worked_example"], lesson["id"]
        assert len(re.findall(r"\w+", lesson["worked_example"])) >= 35, lesson["id"]
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(text.split()) >= 1100, lesson["reading"]
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert all(line == "$$" for line in text.splitlines() if "$$" in line), lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= ALLOWED_RFME_SOURCES

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-15"
    assert guides[0]["reading"] == "assignments/capstone-rf-front-end-audit-guide.md"

    # Exact 118 questions and type breakdown
    assert len(BANK) == 118
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 58,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 17,
        "structured": 5,
    }
    assert len(NUM_CASES) == 58
    assert len(VARIANT_CASES) == 17
    assert len(DI_CASES) == 17

    # Zero unpracticed objectives
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Units strictly supported by units.py _ATOMS, complement-scaled % tolerances, symbolic vars in prompt
    for qid, q in BANK.items():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), qid
        elif q["type"] == "symbolic":
            for var in q["solution_spec"]["variables"]:
                assert re.search(rf"\b{re.escape(var)}\b", q["prompt"]), (qid, var)
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                assert spec["answer"] + spec["tolerance"] < 100.0, qid
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (qid, v["id"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])
                    if fs["unit"] == "%" and fs["answer"] < 100.0:
                        assert fs["answer"] + fs["tolerance"] < 100.0, (qid, fs["id"])

    # 80 retrieval cards with plain-text fronts, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
        assert "$" not in card["front"], card["id"]
        assert "*" not in card["front"], card["id"]
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(crit["points"] == 0 for c in CASES for crit in c["rubric"])

    # Source provenance: ONLY vetted link-only rfme-* IDs and all 7 used
    assert len(SOURCE_MAP["modules"]) == 17
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == ALLOWED_RFME_SOURCES
    for sid in sorted(used_sources):
        assert sid in REGISTRY
        src = REGISTRY[sid]
        assert CID in src["mapped_courses"]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None
    for module in MANIFEST["modules"][:16]:
        for sid in module["source_ids"]:
            assert module["id"] in REGISTRY[sid]["mapped_modules"], (module["id"], sid)

    # All 5 CSVs registered in learner_resources
    assert set(MANIFEST["learner_resources"]) == {
        "labs/vna-s11-deembedding-synthetic.csv",
        "labs/smith-matching-vswr-synthetic.csv",
        "labs/cascaded-lna-noise-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

    # Validate JSON schemas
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

    # Explicit non-regulatory RF, medical-MRI SAR, and EMC scope disclaimers
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-rf-front-end-audit-guide.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic-original",
        "fcc",
        "itu",
        "sar",
        "iec 60601-2-33",
        "cispr",
        "mil-std-461",
        "pe",
        "credit",
        "credentialing",
        "hobby",
    ):
        assert term in scope_text, term

    # LF-only endings, zero raw E-notation, zero long floats across entire package
    raw_exp = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label):
        if isinstance(obj, str):
            assert not raw_exp.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk_json(item, f"{path_label}[{idx}]")
        elif isinstance(obj, dict):
            for key, val in obj.items():
                if key not in skip_keys:
                    walk_json(val, f"{path_label}.{key}")

    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            part
            for part in code_span.split(path.read_text(encoding="utf-8"))
            if not code_span.fullmatch(part)
        )
        assert not raw_exp.search(prose), path
        assert not long_dec.search(prose), path
    for path in sorted(COURSE.rglob("*.json")):
        walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw_item = BANK[qid]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_variant_recompute_and_grade(
    qid: str, vid: str, family: str, params: list
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade_with_negative_perturbation(
    qid: str, fid: str, family: str, params: list
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = format_numeric(expected, other["unit"])
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong_high = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    wrong_low = expected - max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_high, spec["unit"])})
    ).correct, (qid, fid)
    assert not grade(
        item, AttemptRequest(response={**response, fid: format_numeric(wrong_low, spec["unit"])})
    ).correct, (qid, fid)


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(
                item, AttemptRequest(response=(ans + 1) % len(item["options"]))
            ).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    assert_structured_rubric_items(
        BANK,
        [
            f"{CID}-13:lab-reconciliation-structured",
            f"{CID}-14:bom-economics-structured",
            f"{CID}-15:capstone-audit-structured",
            f"{CID}-16:synthesis-pareto-structured",
            f"{CID}-17:case-identifiability-structured",
        ],
    )


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-2:symbolic-transmitted-power-fraction",
                "1 - ((Z_L - Z_0) / (Z_L + Z_0))**2",
                "2 * Z_L * Z_0 / (Z_L + Z_0)**2",
            ),
            (
                f"{CID}-10:symbolic-friis-3stage-noise-factor",
                "(F_1 * G_1 * G_2 + (F_2 - 1) * G_2 + F_3 - 1) / (G_1 * G_2)",
                "F_1 + F_2 / G_1 + F_3 / (G_1 * G_2)",
            ),
        ],
        (
            f"{CID}-6:graph-copper-skin-depth-vs-freq",
            f"{CID}-9:graph-friis-power-density-vs-range",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    tp = BANK[f"{CID}-2:symbolic-transmitted-power-fraction"]["solution_spec"]
    with pytest.raises(SymbolicExpressionError):
        equivalent("exp(Z_L / Z_0)", tp["expression"], tp["variables"], tp["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. VNA S11 de-embedding CSV
    vn = {r["run_id"]: r for r in load_csv("labs/vna-s11-deembedding-synthetic.csv")}
    assert len(vn) == 6
    assert all(r["data_status"] == "synthetic-original" for r in vn.values())
    assert vn["VN4"]["measured_gamma_in"] == ""
    for rid in ("VN1", "VN2", "VN3", "VN6"):
        row = vn[rid]
        g_in = calc(
            "gamma_in_cable",
            [
                float(row["z0_ohm"]),
                float(row["r_load_ohm"]),
                float(row["x_load_ohm"]),
                float(row["alpha_np_m"]),
                float(row["cable_len_m"]),
            ],
        )
        assert float(row["measured_gamma_in"]) == pytest.approx(g_in, abs=0.0005), rid
    vn5_pred = calc("gamma_in_cable", [50.0, 75.0, 0.0, 0.10, 1.00])
    assert float(vn["VN5"]["measured_gamma_in"]) > vn5_pred * 2.50

    # 2. Smith-chart / L-network efficiency CSV
    sm = {r["run_id"]: r for r in load_csv("labs/smith-matching-vswr-synthetic.csv")}
    assert len(sm) == 6
    assert all(r["data_status"] == "synthetic-original" for r in sm.values())
    assert sm["SM4"]["measured_eta_pct"] == ""
    for rid in ("SM1", "SM2", "SM3", "SM6"):
        row = sm[rid]
        qm = math.sqrt(float(row["r_load_ohm"]) / float(row["z0_ohm"]) - 1.0)
        eta_pred = 100.0 / (1.0 + qm / float(row["inductor_qu"]))
        assert float(row["q_match"]) == pytest.approx(qm, abs=0.002), rid
        assert float(row["measured_eta_pct"]) == pytest.approx(eta_pred, abs=0.02), rid
    assert float(sm["SM5"]["measured_eta_pct"]) < (100.0 / 1.2) * 0.65

    # 3. Cascaded LNA noise calibration CSV
    nf = {r["run_id"]: r for r in load_csv("labs/cascaded-lna-noise-synthetic.csv")}
    assert len(nf) == 6
    assert all(r["data_status"] == "synthetic-original" for r in nf.values())
    assert nf["NF4"]["measured_f_cas_ratio"] == ""
    for rid in ("NF1", "NF2", "NF3", "NF6"):
        row = nf[rid]
        fcas_pred = float(row["front_loss_ratio"]) * (
            float(row["lna_f1_ratio"]) + (float(row["if_f2_ratio"]) - 1.0) / float(row["lna_g1_ratio"])
        )
        assert float(row["measured_f_cas_ratio"]) == pytest.approx(fcas_pred, abs=0.001), rid
    nf5_pred = 1.25 * (1.40 + 5.0 / 20.0)
    assert float(nf["NF5"]["measured_f_cas_ratio"]) > nf5_pred * 2.10


def test_capstone_rehearsal_and_candidates_recalculate_and_match_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_RF_1", "R_RF_2"}
    assert all(r["data_status"] == "synthetic-original" for r in rehearsal.values())

    m1, f1 = eval_capstone_row(rehearsal["R_RF_1"])
    assert m1["vswr_l"] == pytest.approx(1.448, abs=0.002)
    assert m1["l_pre"] == pytest.approx(1.239, abs=0.002)
    assert m1["b3db_khz"] == pytest.approx(1500.0, abs=0.5)
    assert m1["r_mode"] == pytest.approx(1.444, abs=0.002)
    assert m1["f_cas"] == pytest.approx(1.982, abs=0.002)
    assert m1["t_sys_k"] == pytest.approx(434.7, abs=0.2)
    assert m1["snr_out"] == pytest.approx(758.6, abs=0.5)
    assert m1["iip3_ant_uw"] == pytest.approx(3539.0, abs=1.0)
    assert m1["sfdr_v"] == pytest.approx(8385.4, abs=1.0)
    assert m1["s_eff"] == pytest.approx(33.31, abs=0.05)
    assert m1["v_loop_mv"] == pytest.approx(0.944, abs=0.003)
    assert m1["lcer"] == pytest.approx(35.32, abs=0.05)
    assert f1 == set()

    m2, f2 = eval_capstone_row(rehearsal["R_RF_2"])
    assert m2["vswr_l"] == pytest.approx(2.797, abs=0.002)
    assert m2["l_pre"] == pytest.approx(2.256, abs=0.002)
    assert m2["f_cas"] == pytest.approx(5.301, abs=0.003)
    assert m2["snr_out"] == pytest.approx(236.0, abs=0.3)
    assert m2["v_loop_mv"] == pytest.approx(20.134, abs=0.01)
    assert f2 == {"match_resonator", "friis_noise_snr", "emi_shielding"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_RF_1", "P_RF_2", "P_RF_3", "P_RF_4"}
    assert all(r["data_status"] == "synthetic-original" for r in candidates.values())
    expected_fails = {
        "P_RF_1": {"linearity_sfdr"},
        "P_RF_2": set(),
        "P_RF_3": {"match_resonator", "friis_noise_snr"},
        "P_RF_4": {"emi_shielding", "bench_econ"},
    }
    for cid, exp in expected_fails.items():
        metrics, fails = eval_capstone_row(candidates[cid])
        assert fails == exp, (cid, fails, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "1.448", "1.239", "1500.0", "1.444", "1.982", "434.7", "758.6", "3539.0", "8385.4",
        "33.31", "0.944", "35.32", "2.797", "2.256", "5.301", "236.0", "20.134",
        "559.5", "5231.2", "1.208", "1.635", "1151.5", "3429.1", "9058.7", "33.71",
        "2.001", "840.0", "4.939", "255.2", "22.651", "58.35",
    ):
        assert token in worked, token
