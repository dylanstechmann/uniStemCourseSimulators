"""Power Electronics, Magnetics, Switched-Mode Converters & Motor Drives 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-operational UL/IEC, grid-tie, and high-voltage safety scope tests.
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
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/power-electronics-motor-drives-actuation"
CID = "power-electronics-motor-drives-actuation"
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

VETTED_SOURCE_IDS = {
    "pemd-mit-6-334",
    "pemd-mit-6-334-cal",
    "pemd-mit-6-061",
    "pemd-mit-6-007",
    "pemd-mit-2-004",
    "pemd-openstax-inductance",
    "pemd-nist-electromag",
}

MU0 = 4.0 * math.pi * 1e-7
RHO_CU_100 = 2.26e-8


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    v_in = float(row["V_in_V"])
    v_out = float(row["V_out_V"])
    i_out = float(row["I_out_A"])
    f_sw_hz = float(row["f_sw_kHz"]) * 1e3
    l_h = float(row["L_uH"]) * 1e-6
    n_turns = float(row["N_turns"])
    a_e_m2 = float(row["A_e_mm2"]) * 1e-6

    duty = v_out / v_in
    di_l = v_out * (1.0 - duty) / (l_h * f_sw_hz)
    ripple_pct = 100.0 * di_l / i_out
    i_pk = i_out + 0.5 * di_l
    b_pk_mt = (l_h * i_pk / (n_turns * a_e_m2)) * 1e3

    i_rms_sq = i_out**2 + (di_l**2) / 12.0
    p_cond = i_rms_sq * float(row["R_ds_on_Ohm"])
    p_sw = 0.5 * v_in * i_out * (float(row["t_sw_ns"]) * 1e-9) * f_sw_hz
    p_gate = 2.0 * (float(row["Q_g_nC"]) * 1e-9) * float(row["V_drv_V"]) * f_sw_hz
    p_semi = p_cond + p_sw + p_gate
    p_loss = p_semi + float(row["P_core_W"])
    p_out = v_out * i_out
    eta_pct = 100.0 * p_out / (p_out + p_loss)

    r_th_tot = (
        float(row["R_th_JC_K_W"]) + float(row["R_th_CS_K_W"]) + float(row["R_th_SA_K_W"])
    )
    t_j_k = float(row["T_amb_K"]) + p_semi * r_th_tot

    fc_ratio = float(row["f_c_kHz"]) / float(row["f_sw_kHz"])
    pm_deg = float(row["PM_deg"])
    t_em = 1.5 * float(row["pole_pairs"]) * float(row["psi_f_Wb"]) * float(row["I_q_A"])

    c_bom = (
        float(row["C_semi_CU"])
        + float(row["C_mag_CU"])
        + float(row["C_ctrl_pcb_CU"])
        + float(row["C_mech_th_CU"])
    )
    rho_p = p_out / float(row["V_pcb_cm3"])

    failed: set[str] = set()
    if ripple_pct > 35.0 or b_pk_mt > 300.0:
        failed.add("magnetics")
    if eta_pct < 96.0:
        failed.add("efficiency")
    if t_j_k > 383.15:
        failed.add("thermal")
    if fc_ratio > 0.125 or pm_deg < 45.0 or t_em < 2.40:
        failed.add("control_drive")
    if c_bom > 65.0 or rho_p < 2.50:
        failed.add("economics")

    return {
        "dI_L": di_l,
        "ripple_pct": ripple_pct,
        "B_pk_mT": b_pk_mt,
        "P_semi": p_semi,
        "P_loss": p_loss,
        "eta_pct": eta_pct,
        "T_J_K": t_j_k,
        "fc_ratio": fc_ratio,
        "PM_deg": pm_deg,
        "T_em": t_em,
        "C_bom": c_bom,
        "rho_P": rho_p,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "buck_di":
        v_in, v_out, l_uh, f_khz = p
        d = v_out / v_in
        return v_out * (1.0 - d) / (l_uh * 1e-6 * f_khz * 1e3)
    if family == "boost_d_pct":
        return 100.0 * (1.0 - p[0] / p[1])
    if family == "buck_dv_mv":
        di, f_khz, c_uf = p
        return (di / (8.0 * f_khz * 1e3 * c_uf * 1e-6)) * 1e3
    if family == "flyback_d_pct":
        v_in, v_out, n = p
        return 100.0 * (n * v_out) / (v_in + n * v_out)
    if family == "lc_khz":
        l_h, c_f = p
        return (1.0 / (2.0 * math.pi * math.sqrt(l_h * c_f))) / 1e3
    if family == "llc_rac":
        n, r_load = p
        return (8.0 / (math.pi**2)) * (n**2) * r_load
    if family == "llc_q":
        l_uh, c_nf, r_ac = p
        return math.sqrt((l_uh * 1e-6) / (c_nf * 1e-9)) / r_ac
    if family == "b_pk_mt":
        l_uh, i_pk, n, ae_mm2 = p
        return ((l_uh * 1e-6) * i_pk / (n * ae_mm2 * 1e-6)) * 1e3
    if family == "air_gap_mm":
        n, ae_mm2, l_uh = p
        return (MU0 * (n**2) * (ae_mm2 * 1e-6) / (l_uh * 1e-6)) * 1e3
    if family == "steinmetz_w":
        f_khz, b_mt, ve_cm3 = p
        pv = 100.0 * ((f_khz / 100.0) ** 1.50) * ((b_mt / 100.0) ** 2.50)
        return pv * ve_cm3 * 1e-3
    if family == "ap_cm4":
        l_uh, i_pk, i_rms, ku, j_a_m2, b_max = p
        return (((l_uh * 1e-6) * i_pk * i_rms) / (ku * j_a_m2 * b_max)) * 1e8
    if family == "skin_mm":
        f_khz = p[0]
        return math.sqrt(RHO_CU_100 / (math.pi * MU0 * f_khz * 1e3)) * 1e3
    if family == "dowell_fr":
        m, delta = p
        return 1.0 + ((5.0 * (m**2) - 1.0) / 45.0) * (delta**4)
    if family == "rcd_clamp_w":
        l_lk_uh, i_pk, f_khz, v_refl, v_clamp = p
        return 0.5 * (l_lk_uh * 1e-6) * (i_pk**2) * (f_khz * 1e3) * (v_clamp / (v_clamp - v_refl))
    if family == "hot_pcond":
        r25, alpha_r, dt, i_rms = p
        return (i_rms**2) * r25 * (1.0 + alpha_r * dt)
    if family == "foster_dt":
        p_pk, r_th, tp_ms, tau_ms = p
        return p_pk * r_th * (1.0 - math.exp(-tp_ms / tau_ms))
    if family == "esr_zero_khz":
        r_esr, c_uf = p
        return (1.0 / (2.0 * math.pi * r_esr * c_uf * 1e-6)) / 1e3
    if family == "boost_rhp_khz":
        d, r_load, l_uh = p
        return (((1.0 - d) ** 2) * r_load / (2.0 * math.pi * l_uh * 1e-6)) / 1e3
    if family == "pmsm_torque":
        pole_pairs, psi_f, iq = p
        return 1.5 * pole_pairs * psi_f * iq
    if family == "ipmsm_torque":
        pole_pairs, psi_f, ld_mh, lq_mh, id_a, iq_a = p
        return 1.5 * pole_pairs * (psi_f * iq_a + (ld_mh - lq_mh) * 1e-3 * id_a * iq_a)
    if family == "rdrv1_psemi_fsw":
        f_khz = p[0]
        di = 24.0 * 0.5 / (48.0e-6 * f_khz * 1e3)
        p_cond = (10.0**2 + (di**2) / 12.0) * 0.020
        p_sw = 0.5 * 48.0 * 10.0 * 60.0e-9 * (f_khz * 1e3)
        p_gate = 2.0 * 40.0e-9 * 10.0 * (f_khz * 1e3)
        return p_cond + p_sw + p_gate
    if family == "case_pdyn":
        p_sw0, p_core0, f_khz, i_a = p
        return p_sw0 * (f_khz / 100.0) * (i_a / 10.0) + p_core0 * (100.0 / f_khz)
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_DRV_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_DRV_2"])
M_P1, _ = eval_capstone_row(CAND_MAP["P_DRV_1"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_DRV_2"])

NUM_CASES = [
    (f"{CID}-1:buck-inductor-ripple", "buck_di", [48.0, 12.0, 45.0, 100.0]),
    (f"{CID}-1:boost-ccm-duty-ratio", "boost_d_pct", [12.0, 48.0]),
    (f"{CID}-1:buck-dcm-boundary-current", "exact", [0.5 * calc("buck_di", [48.0, 18.0, 36.0, 125.0])]),
    (f"{CID}-1:buck-capacitor-voltage-ripple", "buck_dv_mv", [2.00, 100.0, 50.0]),
    (f"{CID}-2:flyback-ccm-duty-ratio", "flyback_d_pct", [48.0, 12.0, 4.00]),
    (f"{CID}-2:flyback-mosfet-peak-voltage", "exact", [48.0 + 3.00 * 15.0]),
    (f"{CID}-2:forward-max-duty-reset", "exact", [100.0 / 1.600]),
    (f"{CID}-2:full-bridge-phase-shift-output", "exact", [0.700 * 400.0 / 10.0]),
    (f"{CID}-3:llc-series-resonant-frequency", "lc_khz", [25.0e-6, 100.0e-9]),
    (f"{CID}-3:llc-equivalent-ac-resistance", "llc_rac", [5.00, 2.00]),
    (f"{CID}-3:llc-loaded-quality-factor", "llc_q", [36.0, 100.0, 40.0]),
    (f"{CID}-3:llc-zvs-dead-time-energy", "exact", [1.20e-9 * 400.0 / 0.200e-6]),
    (f"{CID}-4:inductor-peak-flux-density", "b_pk_mt", [60.0, 12.0, 16.0, 150.0]),
    (f"{CID}-4:air-gap-length-inductance", "air_gap_mm", [20.0, 150.0, 60.0]),
    (f"{CID}-4:steinmetz-core-loss", "steinmetz_w", [160.0, 80.0, 12.0]),
    (f"{CID}-4:core-area-product-ap", "ap_cm4", [80.0, 15.0, 12.0, 0.40, 4.00e6, 0.300]),
    (f"{CID}-5:copper-skin-depth", "skin_mm", [100.0]),
    (f"{CID}-5:dowell-proximity-ac-resistance", "exact", [0.0500 * calc("dowell_fr", [6.0, 0.800])]),
    (f"{CID}-5:litz-strand-count-sizing", "exact", [2.00 / (math.pi * (0.100**2) / 4.0)]),
    (f"{CID}-5:rcd-clamp-snubber-dissipation", "rcd_clamp_w", [3.00, 6.00, 100.0, 60.0, 90.0]),
    (f"{CID}-6:mosfet-hot-rdson-conduction", "hot_pcond", [0.0200, 0.0060, 100.0, 10.0]),
    (f"{CID}-6:hard-switch-overlap-loss", "exact", [0.5 * 400.0 * 8.00 * 0.050e-6 * 100.0e3]),
    (f"{CID}-6:gate-drive-charge-power", "exact", [120.0e-9 * 12.0 * 250.0e3]),
    (f"{CID}-6:synchronous-stage-near-unity-efficiency", "exact", [100.0 * 240.0 / 244.80]),
    (f"{CID}-7:miller-plateau-switching-time", "exact", [(40.0e-9 * 10.0 / 8.00) * 1e6]),
    (f"{CID}-7:dvdt-false-turnon-gate-spike", "exact", [2.50 * 50.0e-12 * 20.0e9]),
    (f"{CID}-7:dead-time-body-diode-loss", "exact", [2.0 * 1.20 * 15.0 * 0.250e-6 * 100.0e3]),
    (f"{CID}-7:bootstrap-capacitor-voltage-droop", "exact", [((80.0e-9 + 0.500e-3 * 40.0e-6) / 1.00e-6) * 1e3]),
    (f"{CID}-8:thermal-stack-junction-temp", "exact", [313.15 + 12.0 * 5.00]),
    (f"{CID}-8:max-allowable-heatsink-rth", "exact", [80.0 / 20.0 - 1.00]),
    (f"{CID}-8:pulsed-thermal-impedance-rise", "foster_dt", [100.0, 1.20, 5.00, 10.0]),
    (f"{CID}-8:soa-thermal-current-limit", "exact", [100.0 / 40.0]),
    (f"{CID}-9:buck-lc-resonant-pole", "lc_khz", [40.0e-6, 100.0e-6]),
    (f"{CID}-9:esr-zero-frequency", "esr_zero_khz", [0.0500, 100.0]),
    (f"{CID}-9:boost-rhp-zero-frequency", "boost_rhp_khz", [0.500, 24.0, 60.0]),
    (f"{CID}-9:type-iii-crossover-geom-mean", "exact", [math.sqrt(2.00 * 32.0)]),
    (f"{CID}-10:slope-compensation-minimum", "exact", [0.5 * 24.0 / 30.0]),
    (f"{CID}-10:cmc-perturbation-eigenvalue", "exact", [(1.200 - 0.600) / (0.400 + 0.600)]),
    (f"{CID}-10:negative-incremental-input-impedance", "exact", [(48.0**2) / (240.0 / 0.960)]),
    (f"{CID}-10:middlebrook-damped-filter-peak", "exact", [5.00 * math.sqrt(20.0 / 50.0)]),
    (f"{CID}-11:pmsm-foc-electromagnetic-torque", "pmsm_torque", [7.0, 0.0250, 12.0]),
    (f"{CID}-11:clarke-alpha-beta-current", "exact", [(10.0 - 4.0) / math.sqrt(3.0)]),
    (f"{CID}-11:svpwm-max-phase-voltage", "exact", [48.0 / math.sqrt(3.0)]),
    (f"{CID}-11:pmsm-base-speed-voltage-limit", "exact", [(48.0 / math.sqrt(3.0)) / (7.0 * 0.0250)]),
    (f"{CID}-12:pi-current-loop-kp", "exact", [2.0 * math.pi * 1500.0 * 0.250e-3]),
    (f"{CID}-12:regen-bus-capacitor-rise", "exact", [math.sqrt(48.0**2 + 2.0 * 1.80 / 2000.0e-6)]),
    (f"{CID}-12:brake-chopper-resistor-power", "exact", [(56.0**2) / 4.00]),
    (f"{CID}-12:cm-emi-displacement-current", "exact", [120.0e-12 * 15.0e9]),
    (f"{CID}-13:lab-buck-b4-ripple-pred", "buck_di", [48.0, 12.0, 45.0, 125.0]),
    (f"{CID}-13:lab-core-c4-loss-pred", "steinmetz_w", [100.0, 160.0, 10.0]),
    (f"{CID}-14:open-drive-bom-unit-cost", "exact", [42.0 + 1200.0 / 40.0]),
    (f"{CID}-14:psu-efficiency-loss-savings", "exact", [240.0 * (1.0 / 0.880 - 1.0 / 0.960)]),
    (f"{CID}-15:capstone-rdrv1-efficiency", "exact", [M_R1["eta_pct"]]),
    (f"{CID}-15:capstone-rdrv2-junction-temp", "exact", [M_R2["T_J_K"]]),
    (f"{CID}-16:synthesis-fsw-double-psemi", "rdrv1_psemi_fsw", [200.0]),
    (f"{CID}-16:synthesis-hot-ambient-tj", "exact", [338.15 + 8.00 * ((100.0 + (2.50**2) / 12.0) * 0.024 + 1.440 + 0.080)]),
    (f"{CID}-17:case-m1-double-freq-loss", "case_pdyn", [3.20, 0.80, 200.0, 10.0]),
    (f"{CID}-17:case-emi-loop-overshoot", "exact", [25.0e-9 * 800.0e6]),
]

VARIANT_CASES = [
    (f"{CID}-1:buck-inductor-ripple", "q-02", "buck_di", [36.0, 12.0, 32.0, 100.0]),
    (f"{CID}-2:flyback-ccm-duty-ratio", "q-02", "flyback_d_pct", [48.0, 16.0, 2.00]),
    (f"{CID}-3:llc-series-resonant-frequency", "q-02", "lc_khz", [16.0e-6, 64.0e-9]),
    (f"{CID}-4:inductor-peak-flux-density", "q-02", "b_pk_mt", [48.0, 10.0, 16.0, 120.0]),
    (f"{CID}-5:copper-skin-depth", "q-02", "skin_mm", [400.0]),
    (f"{CID}-6:mosfet-hot-rdson-conduction", "q-02", "hot_pcond", [0.0200, 0.0060, 50.0, 10.0]),
    (f"{CID}-7:miller-plateau-switching-time", "q-02", "exact", [(40.0e-9 * 20.0 / 8.00) * 1e6]),
    (f"{CID}-8:thermal-stack-junction-temp", "q-02", "exact", [313.15 + 15.0 * 5.00]),
    (f"{CID}-9:buck-lc-resonant-pole", "q-02", "lc_khz", [100.0e-6, 160.0e-6]),
    (f"{CID}-10:slope-compensation-minimum", "q-02", "exact", [0.5 * 15.0 / 25.0]),
    (f"{CID}-11:pmsm-foc-electromagnetic-torque", "q-02", "pmsm_torque", [7.0, 0.0250, 16.0]),
    (f"{CID}-12:pi-current-loop-kp", "q-02", "exact", [2.0 * math.pi * 2000.0 * 0.400e-3]),
    (f"{CID}-13:lab-buck-b4-ripple-pred", "q-02", "buck_di", [48.0, 12.0, 45.0, 80.0]),
    (f"{CID}-14:open-drive-bom-unit-cost", "q-02", "exact", [42.0 + 1200.0 / 120.0]),
    (f"{CID}-15:capstone-rdrv1-efficiency", "q-02", "exact", [M_P2["eta_pct"]]),
    (f"{CID}-16:synthesis-fsw-double-psemi", "q-02", "rdrv1_psemi_fsw", [50.0]),
    (f"{CID}-17:case-m1-double-freq-loss", "q-02", "case_pdyn", [3.20, 0.80, 150.0, 10.0]),
]

DI_CASES = [
    (f"{CID}-1:buck-boost-inversion-audit", "v_out_mag", "exact", [24.0 * 0.600 / 0.400]),
    (f"{CID}-2:flyback-dcm-power-audit", "p_dcm_w", "exact", [0.5 * 60.0e-6 * 16.0 * 100.0e3]),
    (f"{CID}-3:llc-fha-gain-inductive-audit", "f_m_khz", "exact", [120.0 / math.sqrt(6.0)]),
    (f"{CID}-4:faraday-transformer-turns-audit", "n_pri_turns", "exact", [400.0 / (4.0 * 100.0e3 * 0.200 * 250.0e-6)]),
    (f"{CID}-5:interleaved-winding-mmf-audit", "p_ac_interleaved", "exact", [36.0 * 0.0500 * calc("dowell_fr", [3.0, 0.800])]),
    (f"{CID}-6:qrr-body-diode-loss-audit", "p_rr_w", "exact", [200.0e-9 * 400.0 * 100.0e3]),
    (f"{CID}-7:shoot-through-dead-time-audit", "t_dead_min_us", "exact", [0.080 + 0.060 - 0.020 + 0.080]),
    (f"{CID}-8:thermal-derating-audit", "p_max_derated_w", "exact", [(423.15 - 373.15) / 0.625]),
    (f"{CID}-9:rhp-zero-bandwidth-audit", "fc_max_khz", "exact", [calc("boost_rhp_khz", [0.600, 25.0, 80.0]) / 5.0]),
    (f"{CID}-10:middlebrook-stability-margin-audit", "middlebrook_ratio", "exact", [((24.0**2) / 144.0) / 0.800]),
    (f"{CID}-11:ipmsm-reluctance-torque-audit", "t_em_ipmsm", "ipmsm_torque", [4.0, 0.0400, 0.200, 0.450, -10.0, 20.0]),
    (f"{CID}-12:emi-lc-filter-attenuation-audit", "f_c_cm_khz", "lc_khz", [2.50e-3, 10.0e-9]),
    (f"{CID}-13:lab-foc-f4-f6-audit", "f4_tj_pred_k", "exact", [300.0 + 8.0 * (1.0 + 0.0250 * 256.0)]),
    (f"{CID}-14:custom-vs-cots-drive-breakeven-audit", "n_breakeven_drives", "exact", [3600.0 / (175.0 - 55.0)]),
    (f"{CID}-15:capstone-pdrv1-bpk-audit", "pdrv1_bpk_mt", "exact", [M_P1["B_pk_mT"]]),
    (f"{CID}-16:synthesis-fsw-core-loss-efficiency-audit", "eta_200khz_pct", "exact", [100.0 * 240.0 / (240.0 + calc("rdrv1_psemi_fsw", [200.0]) + 0.600)]),
    (f"{CID}-17:case-probe-discrimination-snr", "snr_disc_200", "exact", [abs(calc("case_pdyn", [3.20, 0.80, 200.0, 10.0]) - calc("case_pdyn", [0.80, 3.20, 200.0, 10.0])) / 0.120]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert len(assessments) == 17
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(
            by_id[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_package_structure_sources_objectives_and_non_operational_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Power Electronics, Magnetics, Switched-Mode Converters & Motor Drives"
    assert MANIFEST["domain"] == "Electrical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "circuits-2",
        "analog-electronics",
        "feedback-control",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "power-systems-lab-energy",
        "semiconductor-devices-photonics-microfabrication",
        "robotics-mechatronics",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    expected_resources = {
        "labs/buck-ripple-dcm-synthetic.csv",
        "labs/ferrite-steinmetz-core-loss-synthetic.csv",
        "labs/mosfet-thermal-foc-torque-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }
    assert set(MANIFEST["learner_resources"]) == expected_resources

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "circuits-2",
        "analog-electronics",
        "feedback-control",
        "power-systems-lab-energy",
        "semiconductor-devices-photonics-microfabrication",
        "robotics-mechatronics",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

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
        if lesson["reading"].startswith("assignments/") and "capstone project guide:" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1100, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "](" not in text, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["reading"] == "assignments/capstone-power-drive-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    # 118 practice items, exact breakdown, 0 unpracticed objectives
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
    practiced_objectives = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced_objectives, sorted(all_lo_ids - practiced_objectives)

    variants = [
        (q["id"], v["id"])
        for q in BANK.values()
        for v in q.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 17
    assert len({qid for qid, _ in variants}) == 17

    # Units, distractors, and strict < 100.0 % guard on BOTH numeric (base + variant) AND DI fields
    near_100_numeric_checked = 0
    near_100_di_checked = 0
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                near_100_numeric_checked += 1
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    near_100_numeric_checked += 1
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (q["id"], v["id"])
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        near_100_di_checked += 1
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])
                        resp_100 = {
                            other["id"]: ("100 %" if other["id"] == f["id"] else str(other["answer"]))
                            for other in q["solution_spec"]["field_specs"]
                        }
                        assert not grade(q, AttemptRequest(response=resp_100)).correct, (q["id"], f["id"])
    assert near_100_numeric_checked >= 3
    assert near_100_di_checked >= 1

    # 80 cards, 6 Case Studio prompts
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    assert {c["id"] for c in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }

    # Source provenance: ONLY the 7 vetted link-only pemd-* IDs and all 7 used
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == VETTED_SOURCE_IDS
    for sid in sorted(used_sources):
        src = REGISTRY[sid]
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    # JSON schema validation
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

    # Non-operational disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-power-drive-audit-guide.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "modules/16-case-analysis-loss-identifiability-emi-loop-and-safety-audit.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "synthetic-original",
        "ul/iec",
        "grid-tie",
        "high-voltage",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, zero CRLF (LF-only CSVs/files), zero ](
    raw_exp_any_case = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def walk_json(obj, path_label: str) -> None:
        if isinstance(obj, str):
            assert not raw_exp_any_case.search(obj), (path_label, obj)
            assert not long_dec.search(obj), (path_label, obj)
        elif isinstance(obj, list):
            for i, x in enumerate(obj):
                walk_json(x, f"{path_label}[{i}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k not in skip_keys:
                    walk_json(v, f"{path_label}.{k}")

    for path in all_files:
        assert b"\r" not in path.read_bytes(), path
        if path.suffix in {".md", ".csv"}:
            text = path.read_text(encoding="utf-8")
            prose = "".join(p for p in code_span.split(text) if not code_span.fullmatch(p))
            assert not raw_exp_any_case.search(prose), path
            assert not long_dec.search(prose), path
            assert "](" not in text, path
        elif path.suffix == ".json":
            walk_json(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)))


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list[float]):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_resolve_recompute_and_grade(
    qid: str, vid: str, family: str, params: list[float]
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected * 1.25 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(
    qid: str, fid: str, family: str, params: list[float]
):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, fid)
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            response[other["id"]] = f"{expected:.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid
    # Negative out-of-tolerance perturbation check
    wrong = expected + max(abs(expected) * 0.25, spec["tolerance"] * 4.0 + 1.0)
    bad_response = {**response, fid: format_numeric(wrong, spec["unit"])}
    assert not grade(item, AttemptRequest(response=bad_response)).correct, (qid, fid)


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
        elif item["type"] == "structured":
            good = {f["id"]: str(f["answer"]) for f in item["solution_spec"]["field_specs"]}
            bad = {
                f["id"]: str(
                    (f["answer"] + 1)
                    % len(next(rf["options"] for rf in item["response_fields"] if rf["id"] == f["id"]))
                )
                for f in item["solution_spec"]["field_specs"]
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-1:symbolic-buck-ideal-duty-ratio",
                "V_out * V_in**(-1)",
                "V_in / V_out",
            ),
            (
                f"{CID}-6:symbolic-mosfet-total-loss",
                "R_on * I_rms^2 + 0.5 * f_sw * t_sw * I_sw * V_bus",
                "I_rms * R_on + V_bus * I_sw * t_sw * f_sw",
            ),
        ],
        (
            f"{CID}-1:graph-buck-ripple-vs-frequency",
            f"{CID}-8:graph-mosfet-junction-temp-vs-current",
        ),
        symbolic_points=2.0,
        graph_points=3.0,
    )
    # Additional symbolic equivalence and disallowed-function verification
    extra_sym = [
        (
            f"{CID}-1:symbolic-buck-ideal-duty-ratio",
            ["V_out * V_in^(-1)", "(2 * V_out) / (2 * V_in)"],
            ["1 - V_out / V_in", "V_out * V_in"],
            ["exp(V_out / V_in)"],
        ),
        (
            f"{CID}-6:symbolic-mosfet-total-loss",
            ["(2 * I_rms**2 * R_on + V_bus * I_sw * t_sw * f_sw) / 2"],
            ["I_rms**2 * R_on + V_bus * I_sw * t_sw * f_sw"],
            ["log(I_rms) * R_on"],
        ),
    ]
    for qid, good_list, bad_list, disallowed in extra_sym:
        spec = BANK[qid]["solution_spec"]
        for expr in good_list:
            assert equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for expr in bad_list:
            assert not equivalent(expr, spec["expression"], spec["variables"], spec["assumptions"])
        for bad_fn in disallowed:
            with pytest.raises(SymbolicExpressionError):
                equivalent(bad_fn, spec["expression"], spec["variables"], spec["assumptions"])


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. Buck ripple & DCM CSV
    buck = {r["run_id"]: r for r in load_csv("labs/buck-ripple-dcm-synthetic.csv")}
    assert len(buck) == 6
    assert all(r["data_status"] == "synthetic-original" for r in buck.values())
    assert buck["B4"]["V_out_V"] == "" and buck["B4"]["dI_L_A"] == ""
    for rid in ("B1", "B2", "B3", "B5"):
        row = buck[rid]
        di = calc("buck_di", [float(row["V_in_V"]), 12.0, 45.0, float(row["f_sw_kHz"])])
        assert float(row["V_out_V"]) == pytest.approx(12.0, abs=1e-3), rid
        assert float(row["dI_L_A"]) == pytest.approx(di, abs=2e-3), rid
    # DCM row B6 exact formula check
    v_dcm = 48.0 / (1.0 + (2.0 * 45.0e-6 * 100.0e3 * 0.25) / ((0.25**2) * 48.0))
    ipk_dcm = (48.0 - v_dcm) * 0.25 / (45.0e-6 * 100.0e3)
    assert float(buck["B6"]["V_out_V"]) == pytest.approx(v_dcm, abs=0.02)
    assert float(buck["B6"]["dI_L_A"]) == pytest.approx(ipk_dcm, abs=0.005)
    assert float(buck["B6"]["V_out_V"]) > 25.0

    # 2. Ferrite Steinmetz core-loss CSV
    core = {r["run_id"]: r for r in load_csv("labs/ferrite-steinmetz-core-loss-synthetic.csv")}
    assert len(core) == 6
    assert all(r["data_status"] == "synthetic-original" for r in core.values())
    assert core["C4"]["P_v_kW_m3"] == "" and core["C4"]["P_core_W"] == ""
    for rid in ("C1", "C2", "C3", "C5"):
        row = core[rid]
        p_core = calc("steinmetz_w", [100.0, float(row["B_pk_mT"]), float(row["V_e_cm3"])])
        assert float(row["P_core_W"]) == pytest.approx(p_core, abs=5e-3), rid
        assert float(row["P_v_kW_m3"]) == pytest.approx(p_core * 100.0, abs=0.05), rid
    c6_stein = calc("steinmetz_w", [100.0, float(core["C6"]["B_pk_mT"]), 10.0])
    assert float(core["C6"]["P_core_W"]) == pytest.approx(68.500, abs=1e-3)
    assert float(core["C6"]["P_core_W"]) > c6_stein + 30.0

    # 3. MOSFET thermal + PMSM FOC torque CSV
    foc = {r["run_id"]: r for r in load_csv("labs/mosfet-thermal-foc-torque-synthetic.csv")}
    assert len(foc) == 6
    assert all(r["data_status"] == "synthetic-original" for r in foc.values())
    assert foc["F4"]["T_em_Nm"] == "" and foc["F4"]["T_J_K"] == ""
    for rid in ("F1", "F2", "F3", "F5"):
        row = foc[rid]
        iq = float(row["I_q_A"])
        assert float(row["T_em_Nm"]) == pytest.approx(calc("pmsm_torque", [7.0, 0.0250, iq]), abs=2e-3), rid
        assert float(row["T_J_K"]) == pytest.approx(300.0 + 8.0 * (1.0 + 0.0250 * iq**2), abs=0.02), rid
    f6_lin_t = calc("pmsm_torque", [7.0, 0.0250, 30.0])
    f6_lin_tj = 300.0 + 8.0 * (1.0 + 0.0250 * 900.0)
    assert float(foc["F6"]["T_em_Nm"]) == pytest.approx(6.450, abs=1e-3)
    assert float(foc["F6"]["T_em_Nm"]) < f6_lin_t - 1.0
    assert float(foc["F6"]["T_J_K"]) == pytest.approx(542.00, abs=0.05)
    assert float(foc["F6"]["T_J_K"]) > f6_lin_tj + 50.0


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_DRV_1", "R_DRV_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_DRV_1"])
    assert f1 == set()
    assert m1["ripple_pct"] == pytest.approx(25.00, abs=0.02)
    assert m1["B_pk_mT"] == pytest.approx(225.00, abs=0.05)
    assert m1["eta_pct"] == pytest.approx(98.07, abs=0.02)
    assert m1["T_J_K"] == pytest.approx(341.39, abs=0.05)
    assert m1["T_em"] == pytest.approx(3.150, abs=0.005)
    assert m1["C_bom"] == pytest.approx(53.00, abs=0.02)
    assert m1["rho_P"] == pytest.approx(3.20, abs=0.02)

    m2, f2 = eval_capstone_row(REH_MAP["R_DRV_2"])
    assert f2 == {"magnetics", "efficiency", "thermal", "economics"}
    assert m2["B_pk_mT"] == pytest.approx(410.71, abs=0.05)
    assert m2["eta_pct"] == pytest.approx(95.40, abs=0.02)
    assert m2["T_J_K"] == pytest.approx(404.75, abs=0.05)
    assert m2["C_bom"] == pytest.approx(69.50, abs=0.02)

    assert set(CAND_MAP) == {"P_DRV_1", "P_DRV_2", "P_DRV_3", "P_DRV_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_DRV_1": {"magnetics", "thermal"},
        "P_DRV_2": set(),
        "P_DRV_3": {"control_drive", "economics"},
        "P_DRV_4": {"efficiency", "thermal", "economics"},
    }
    for cid_key, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid_key])
        assert failed == exp, (cid_key, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "225.00",
        "98.07",
        "341.39",
        "3.150",
        "53.00",
        "410.71",
        "95.40",
        "404.75",
        "69.50",
        "98.33",
        "335.50",
        "2.00",
        "424.00",
    ):
        assert token in worked, token
