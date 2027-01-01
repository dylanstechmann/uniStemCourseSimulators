"""Physical Chemistry 0.5.0 package validation, provenance, CSV & independent recalculations."""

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
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/physical-chemistry"
CID = "physical-chemistry"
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

R_GAS = 8.31446261815324
H_PLANCK = 6.62607015e-34
HBAR = H_PLANCK / (2.0 * math.pi)
K_BOLTZ = 1.380649e-23
C_LIGHT = 2.99792458e8
C_CM_S = 2.99792458e10
N_AVOGADRO = 6.02214076e23
M_ELECTRON = 9.1093837015e-31
E_CHARGE = 1.602176634e-19
FARADAY = N_AVOGADRO * E_CHARGE
U_KG = 1.66053906660e-27
R_H_EV = 13.605693


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_reaction_candidate(row: dict[str, str]) -> dict[str, float]:
    t_k = float(row["temperature_k"])
    p_pa = float(row["pressure_bar"]) * 1.0e5
    b_m3 = float(row["virial_b_cm3_mol"]) * 1.0e-6
    phi = math.exp((b_m3 * p_pa) / (R_GAS * t_k))
    dg_rxn = float(row["dr_h_kj_mol"]) - t_k * (float(row["dr_s_j_mol_k"]) / 1000.0)
    nu_e = float(row["nu_e_cm1"])
    nu_xe = float(row["nu_e_x_e_cm1"])
    ezpe = (H_PLANCK * C_CM_S * (0.5 * nu_e - 0.25 * nu_xe) * N_AVOGADRO) / 1000.0
    theta_v = (H_PLANCK * C_CM_S * nu_e) / K_BOLTZ
    qvib = 1.0 / (1.0 - math.exp(-theta_v / t_k))
    k_tst = (K_BOLTZ * t_k / H_PLANCK) * math.exp(
        float(row["ds_ddag_j_mol_k"]) / R_GAS
        - (float(row["dh_ddag_kj_mol"]) * 1000.0) / (R_GAS * t_k)
    )
    return {
        "phi": phi,
        "phi_dev": abs(phi - 1.0),
        "dg_rxn": dg_rxn,
        "ezpe": ezpe,
        "qvib": qvib,
        "k_tst": k_tst,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/pchem-thermo-spectro-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pchem-reaction-rehearsal.csv")}

    # L1
    b1 = 5.20e-5 - 0.450 / (R_GAS * 350.0)
    z1 = 1.0 + (b1 * 2.00e6) / (R_GAS * 350.0)
    phi1 = math.exp((-1.20e-4 * 2.50e6) / (R_GAS * 340.0))
    tb1_inv = 0.450 / (R_GAS * 5.20e-5)
    u1_inv = math.sqrt(600.0 / (2.0 * tb1_inv))
    p_inv1 = (0.450 / (5.20e-5**2)) * (4.0 * u1_inv - 3.0 * (u1_inv**2) - 1.0) / 1.0e6

    # L2
    du2 = 0.400 * (1.0 / 2.50e-3 - 1.0 / 1.00e-2)
    dh2 = -62.5 + (-24.0 * 350.0) / 1000.0
    t2_ad2 = 420.0 * (4.00 / 12.0) ** (R_GAS / 20.8)
    w_ad2 = 1.50 * 20.8 * (t2_ad2 - 420.0) / 1000.0

    # L3
    ds_mix3 = -R_GAS * (0.400 * math.log(0.400) + 0.600 * math.log(0.600))
    s_cal3 = (1.80 / 3.0) + 38.0 * math.log(220.0 / 10.0) + 9900.0 / 220.0
    s_deb3 = (4.0 * (math.pi**4) / 5.0) * R_GAS * ((18.0 / 240.0) ** 3)

    # L4
    dg4 = 450.0 * (8.00 / 300.0 + 24.0 * (1.0 / 450.0 - 1.0 / 300.0))
    mu_jt4 = (0.0250 * (4.20e-3 * 320.0 - 1.0)) / 38.0 * 1.0e5
    dg_cp4 = (
        (500.0 / 300.0) * 12.00
        + 42.00 * (1.0 - 500.0 / 300.0)
        + (-0.0450) * ((500.0 - 300.0) - 500.0 * math.log(500.0 / 300.0))
    )

    # L5
    p_cc5 = 25.0 * math.exp(-(40000.0 / R_GAS) * (1.0 / 350.0 - 1.0 / 320.0))
    gam1_5 = math.exp((2800.0 / (R_GAS * 300.0)) * (0.600**2))
    dtf5 = (R_GAS * (278.7**2) * 0.07811 / 9950.0) * 0.350

    # L6
    k_vh6 = 12.0 * math.exp(-(42000.0 / R_GAS) * (1.0 / 450.0 - 1.0 / 350.0))
    gam_dh6 = 10.0 ** (-0.509 * 4.0 * math.sqrt(0.0200))
    i_n6 = 0.5 * (0.0050 * 4.0 + 0.0100 * 1.0)
    gam_n6 = 10.0 ** (-0.509 * 2.0 * math.sqrt(i_n6))
    qa_n6 = 0.0050 * (0.0100**2) * (gam_n6**3)
    e_cell6 = 0.620 - (R_GAS * 298.15 / (2.0 * FARADAY)) * math.log(qa_n6)

    # L7
    de_pib7 = ((5**2 - 4**2) * H_PLANCK**2) / (8.0 * M_ELECTRON * (1.10e-9) ** 2)
    lam7_nm = (H_PLANCK * C_LIGHT / de_pib7) * 1.0e9
    e1_ev7 = ((H_PLANCK**2) / (8.0 * M_ELECTRON * (0.600e-9) ** 2)) / E_CHARGE
    unc7 = math.sqrt((2.0**2) * (math.pi**2) / 3.0 - 2.0)

    # L8
    k_ho8 = (2.0 * math.pi * C_LIGHT * 1650.0 * 100.0) ** 2 * (7.50 * U_KG)
    kappa8 = math.sqrt(2.0 * M_ELECTRON * (2.50 * E_CHARGE)) / HBAR
    t_tun8 = 16.0 * (1.50 / 4.00) * (1.0 - 1.50 / 4.00) * math.exp(-2.0 * kappa8 * 0.450e-9)
    kap_ex8 = math.sqrt(2.0 * M_ELECTRON * (1.50 * E_CHARGE)) / HBAR
    t_ex8 = 1.0 / (
        1.0 + ((3.50**2) / (4.0 * 2.00 * 1.50)) * (math.sinh(kap_ex8 * 0.200e-9) ** 2)
    )

    # L9
    de_he9 = (2.0**2) * R_H_EV * (1.0 - 1.0 / 4.0)
    e_var9 = -((3.0 - 5.0 / 16.0) ** 2)
    e2_9 = ((0.150**2) / (0.500 - 2.000) + (0.120**2) / (0.500 - 4.500)) * 1000.0

    # L10
    e_anti10 = (-11.0 - (-3.20)) / (1.0 - 0.250)
    ed_but10 = (2.0 * math.sqrt(5.0) - 4.0) * 80.0
    ed_ring10 = (4.0 + 8.0 * math.cos(2.0 * math.pi / 7.0) - 6.0) * 75.0

    # L11
    nu_xe11 = (2.0 * 2400.0 - 4760.0) / 2.0
    nu_e11 = 2400.0 + 2.0 * nu_xe11
    d0_cm11 = (nu_e11**2) / (4.0 * nu_xe11) - (0.5 * nu_e11 - 0.25 * nu_xe11)
    d0_kj11 = d0_cm11 * H_PLANCK * C_CM_S * N_AVOGADRO / 1000.0
    i11 = H_PLANCK / (8.0 * math.pi**2 * C_LIGHT * 200.0)
    re11_nm = math.sqrt(i11 / (8.00 * U_KG)) * 1.0e9
    omega11 = 2.0 * math.pi * C_CM_S * 1500.0
    s_hr11 = (7.00 * U_KG) * omega11 * ((0.0140e-9) ** 2) / (2.0 * HBAR)
    fc11 = 0.5 * (s_hr11**2) * math.exp(-s_hr11)

    # L12
    theta_v12 = (H_PLANCK * C_CM_S * 900.0) / K_BOLTZ
    x12 = theta_v12 / 600.0
    qvib12 = 1.0 / (1.0 - math.exp(-x12))
    cv_vib12 = R_GAS * (x12**2) * math.exp(x12) / ((math.exp(x12) - 1.0) ** 2)
    m_st12 = 0.04000 / N_AVOGADRO
    lam_st12 = H_PLANCK / math.sqrt(2.0 * math.pi * m_st12 * K_BOLTZ * 298.15)
    s_st12 = R_GAS * (math.log((K_BOLTZ * 298.15) / (1.0e5 * (lam_st12**3))) + 2.5)

    # L13
    pc02, pc03 = traces["PC02"], traces["PC03"]
    pc02_p2 = float(pc02["p1_kpa"]) * math.exp(
        -(float(pc02["dh_vap_kj_mol"]) * 1000.0 / R_GAS)
        * (1.0 / float(pc02["t2_k"]) - 1.0 / float(pc02["t1_k"]))
    )
    pc03_k = (K_BOLTZ * float(pc03["t2_k"]) / H_PLANCK) * math.exp(
        float(pc03["ds_ddag_j_mol_k"]) / R_GAS
        - (float(pc03["dh_ddag_kj_mol"]) * 1000.0) / (R_GAS * float(pc03["t2_k"]))
    )

    # L14
    lam14_nm = (K_BOLTZ * 350.0 / (math.sqrt(2.0) * math.pi * (4.00e-10**2) * 1.20e5)) * 1.0e9
    k_eyr14 = (K_BOLTZ * 450.0 / H_PLANCK) * math.exp(-32.0 / R_GAS - 85000.0 / (R_GAS * 450.0))

    # Project guide
    r1m = eval_reaction_candidate(reh["R_CHEM_1"])

    # L15 (module 16)
    kp15 = 3.20 * math.exp(15000.0 / (R_GAS * 550.0))
    k15 = (K_BOLTZ * 550.0 / H_PLANCK) * math.exp(-30.0 / R_GAS - 95000.0 / (R_GAS * 550.0))

    # L16 (module 17)
    k1_400 = (K_BOLTZ * 400.0 / H_PLANCK) * math.exp(-40.0 / R_GAS - 76000.0 / (R_GAS * 400.0))
    k1_500 = (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-40.0 / R_GAS - 76000.0 / (R_GAS * 500.0))
    k2_500 = (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-20.0 / R_GAS - 84000.0 / (R_GAS * 500.0))

    # L17 (module 18)
    rho17 = 3.0 * (1.80**2) / (45.0 * (2.40**2) + 4.0 * (1.80**2))
    ratio18 = math.sqrt(45.0 * 0.300 / (3.0 - 4.0 * 0.300))
    rho18 = 60.0 / 240.0

    return {
        f"{CID}-1:virial-z-factor": (z1, ""),
        f"{CID}-1:fugacity-coeff": (phi1, ""),
        f"{CID}-1:vdw-jt-inversion-pressure": (p_inv1, "MPa"),
        f"{CID}-2:vdw-isothermal-du": (du2, "J/mol"),
        f"{CID}-2:kirchhoff-dh": (dh2, "kJ/mol"),
        f"{CID}-2:adiabatic-rev-work": (w_ad2, "kJ"),
        f"{CID}-3:entropy-mixing": (ds_mix3, "J/(mol*K)"),
        f"{CID}-3:calorimetric-entropy": (s_cal3, "J/(mol*K)"),
        f"{CID}-3:debye-low-t-entropy": (s_deb3, "J/(mol*K)"),
        f"{CID}-4:gibbs-helmholtz-dg": (dg4, "kJ/mol"),
        f"{CID}-4:joule-thomson-bar": (mu_jt4, ""),
        f"{CID}-4:gibbs-helmholtz-cp-shift": (dg_cp4, "kJ/mol"),
        f"{CID}-5:clausius-clapeyron": (p_cc5, ""),
        f"{CID}-5:margules-gamma": (gam1_5, ""),
        f"{CID}-5:colligative-cryoscopic-dtf": (dtf5, "K"),
        f"{CID}-6:vant-hoff-k": (k_vh6, ""),
        f"{CID}-6:debye-huckel-gamma": (gam_dh6, ""),
        f"{CID}-6:nernst-activity-potential": (e_cell6, "V"),
        f"{CID}-7:pib-wavelength": (lam7_nm, "nm"),
        f"{CID}-7:pib-ground-ev": (e1_ev7, ""),
        f"{CID}-7:pib-uncertainty-product": (unc7, ""),
        f"{CID}-8:ho-force-constant": (k_ho8, "N/m"),
        f"{CID}-8:barrier-tunneling": (t_tun8, ""),
        f"{CID}-8:exact-barrier-tunneling": (t_ex8, ""),
        f"{CID}-9:hydrogenic-transition": (de_he9, ""),
        f"{CID}-9:variational-ion": (e_var9, ""),
        f"{CID}-9:pt2-stark-shift": (e2_9, ""),
        f"{CID}-10:lcao-antibonding": (e_anti10, ""),
        f"{CID}-10:huckel-butadiene": (ed_but10, "kJ/mol"),
        f"{CID}-10:huckel-cyclic-ring-deloc": (ed_ring10, "kJ/mol"),
        f"{CID}-11:morse-d0-kj": (d0_kj11, "kJ/mol"),
        f"{CID}-11:rotational-bond-length": (re11_nm, "nm"),
        f"{CID}-11:franck-condon-poisson": (fc11, ""),
        f"{CID}-12:qvib-calc": (qvib12, ""),
        f"{CID}-12:cv-vib": (cv_vib12, "J/(mol*K)"),
        f"{CID}-12:sackur-tetrode-entropy": (s_st12, "J/(mol*K)"),
        f"{CID}-13:pc02-vapor-pressure": (pc02_p2, ""),
        f"{CID}-13:pc03-eyring-k": (pc03_k, "s^-1"),
        f"{CID}-14:mean-free-path": (lam14_nm, "nm"),
        f"{CID}-14:eyring-rate": (k_eyr14, "s^-1"),
        f"{CID}-project-guide:rehearsal-r1-phi": (r1m["phi"], ""),
        f"{CID}-project-guide:rehearsal-r1-ktst": (r1m["k_tst"], "s^-1"),
        f"{CID}-15:synth-kp": (kp15, ""),
        f"{CID}-15:synth-eyring": (k15, "s^-1"),
        f"{CID}-16:eyring-degen-400": (k1_400, "s^-1"),
        f"{CID}-16:eyring-split-500": (k2_500 / k1_500, ""),
        f"{CID}-17:mode-count-nonlinear": (9.0, ""),
        f"{CID}-17:mode-count-linear": (7.0, ""),
        f"{CID}-17:c2v-reduction-a1": (3.0, ""),
        f"{CID}-17:character-table-orthogonality": (4.0, ""),
        f"{CID}-18:depolarization-from-invariants": (rho17, ""),
        f"{CID}-18:anisotropy-ratio-from-rho": (ratio18, ""),
        f"{CID}-18:depolarization-from-intensities": (rho18, ""),
        f"{CID}-18:depolarization-limit-non-total": (0.75, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/pchem-thermo-spectro-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pchem-reaction-rehearsal.csv")}

    b1v = 4.60e-5 - 0.380 / (R_GAS * 310.0)
    z1v = 1.0 + (b1v * 1.50e6) / (R_GAS * 310.0)
    phi1v = math.exp((-9.50e-5 * 3.00e6) / (R_GAS * 360.0))
    du2v = 0.500 * (1.0 / 2.00e-3 - 1.0 / 8.00e-3)
    dh2v = -48.0 + (-16.0 * 450.0) / 1000.0
    ds_mix3v = -R_GAS * (0.250 * math.log(0.250) + 0.750 * math.log(0.750))
    s_cal3v = (2.10 / 3.0) + 40.0 * math.log(240.0 / 12.0) + 10800.0 / 240.0
    dg4v = 400.0 * (6.00 / 298.15 + 20.0 * (1.0 / 400.0 - 1.0 / 298.15))
    mu_jt4v = (0.0200 * (4.50e-3 * 300.0 - 1.0)) / 35.0 * 1.0e5
    p_cc5v = 30.0 * math.exp(-(35000.0 / R_GAS) * (1.0 / 340.0 - 1.0 / 310.0))
    gam1_5v = math.exp((3400.0 / (R_GAS * 310.0)) * (0.500**2))
    k_vh6v = 8.0 * math.exp(-(36000.0 / R_GAS) * (1.0 / 420.0 - 1.0 / 320.0))
    gam_dh6v = 10.0 ** (-0.509 * 3.0 * math.sqrt(0.0180))
    de_pib7v = ((4**2 - 3**2) * H_PLANCK**2) / (8.0 * M_ELECTRON * (0.950e-9) ** 2)
    lam7v_nm = (H_PLANCK * C_LIGHT / de_pib7v) * 1.0e9
    e1_ev7v = ((H_PLANCK**2) / (8.0 * M_ELECTRON * (0.500e-9) ** 2)) / E_CHARGE
    k_ho8v = (2.0 * math.pi * C_LIGHT * 1400.0 * 100.0) ** 2 * (12.0 * U_KG)
    kappa8v = math.sqrt(2.0 * M_ELECTRON * (3.20 * E_CHARGE)) / HBAR
    t_tun8v = 16.0 * (1.80 / 5.00) * (1.0 - 1.80 / 5.00) * math.exp(-2.0 * kappa8v * 0.350e-9)
    de_he9v = (3.0**2) * R_H_EV * (1.0 / 4.0 - 1.0 / 9.0)
    e_var9v = -((4.0 - 5.0 / 16.0) ** 2)
    e_bond10v = (-10.0 + (-2.80)) / (1.0 + 0.200)
    ed_but10v = (2.0 * math.sqrt(5.0) - 4.0) * 70.0
    nu_xe11v = (2.0 * 1950.0 - 3868.0) / 2.0
    nu_e11v = 1950.0 + 2.0 * nu_xe11v
    d0_kj11v = ((nu_e11v**2) / (4.0 * nu_xe11v) - (0.5 * nu_e11v - 0.25 * nu_xe11v)) * H_PLANCK * C_CM_S * N_AVOGADRO / 1000.0
    i11v = H_PLANCK / (8.0 * math.pi**2 * C_LIGHT * 160.0)
    re11v_nm = math.sqrt(i11v / (10.00 * U_KG)) * 1.0e9
    theta_v12v = (H_PLANCK * C_CM_S * 1200.0) / K_BOLTZ
    x12v = theta_v12v / 700.0
    qvib12v = 1.0 / (1.0 - math.exp(-x12v))
    cv_vib12v = R_GAS * (x12v**2) * math.exp(x12v) / ((math.exp(x12v) - 1.0) ** 2)

    pc06, pc04 = traces["PC06"], traces["PC04"]
    pc06_p2 = float(pc06["p1_kpa"]) * math.exp(
        -(float(pc06["dh_vap_kj_mol"]) * 1000.0 / R_GAS)
        * (1.0 / float(pc06["t2_k"]) - 1.0 / float(pc06["t1_k"]))
    )
    pc04_kpred = (K_BOLTZ * float(pc04["t2_k"]) / H_PLANCK) * math.exp(
        float(pc04["ds_ddag_j_mol_k"]) / R_GAS
        - (float(pc04["dh_ddag_kj_mol"]) * 1000.0) / (R_GAS * float(pc04["t2_k"]))
    )
    lam14v_nm = (K_BOLTZ * 300.0 / (math.sqrt(2.0) * math.pi * (3.50e-10**2) * 8.00e4)) * 1.0e9
    k_eyr14v = (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-28.0 / R_GAS - 92000.0 / (R_GAS * 500.0))
    r2m = eval_reaction_candidate(reh["R_CHEM_2"])
    kp15v = 2.80 * math.exp(10000.0 / (R_GAS * 480.0))
    k15v = (K_BOLTZ * 480.0 / H_PLANCK) * math.exp(-25.0 / R_GAS - 88000.0 / (R_GAS * 480.0))
    k1_500 = (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-40.0 / R_GAS - 76000.0 / (R_GAS * 500.0))
    k2b_500 = (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-30.0 / R_GAS - 78000.0 / (R_GAS * 500.0))
    rho17v = 3.0 * (1.50**2) / (45.0 * (1.80**2) + 4.0 * (1.50**2))
    ratio18v = math.sqrt(45.0 * 0.500 / (3.0 - 4.0 * 0.500))
    rho18v = 90.0 / 210.0

    return {
        (f"{CID}-1:virial-z-factor", "z-02"): (z1v, ""),
        (f"{CID}-1:fugacity-coeff", "phi-02"): (phi1v, ""),
        (f"{CID}-2:vdw-isothermal-du", "du-02"): (du2v, "J/mol"),
        (f"{CID}-2:kirchhoff-dh", "dh-02"): (dh2v, "kJ/mol"),
        (f"{CID}-3:entropy-mixing", "mix-02"): (ds_mix3v, "J/(mol*K)"),
        (f"{CID}-3:calorimetric-entropy", "cal-02"): (s_cal3v, "J/(mol*K)"),
        (f"{CID}-4:gibbs-helmholtz-dg", "gh-02"): (dg4v, "kJ/mol"),
        (f"{CID}-4:joule-thomson-bar", "jt-02"): (mu_jt4v, ""),
        (f"{CID}-5:clausius-clapeyron", "cc-02"): (p_cc5v, ""),
        (f"{CID}-5:margules-gamma", "gam-02"): (gam1_5v, ""),
        (f"{CID}-6:vant-hoff-k", "vh-02"): (k_vh6v, ""),
        (f"{CID}-6:debye-huckel-gamma", "dh-02"): (gam_dh6v, ""),
        (f"{CID}-7:pib-wavelength", "pib-02"): (lam7v_nm, "nm"),
        (f"{CID}-7:pib-ground-ev", "e1-02"): (e1_ev7v, ""),
        (f"{CID}-8:ho-force-constant", "ho-02"): (k_ho8v, "N/m"),
        (f"{CID}-8:barrier-tunneling", "tun-02"): (t_tun8v, ""),
        (f"{CID}-9:hydrogenic-transition", "hyd-02"): (de_he9v, ""),
        (f"{CID}-9:variational-ion", "var-02"): (e_var9v, ""),
        (f"{CID}-10:lcao-antibonding", "lcao-02"): (e_bond10v, ""),
        (f"{CID}-10:huckel-butadiene", "huck-02"): (ed_but10v, "kJ/mol"),
        (f"{CID}-11:morse-d0-kj", "morse-02"): (d0_kj11v, "kJ/mol"),
        (f"{CID}-11:rotational-bond-length", "rot-02"): (re11v_nm, "nm"),
        (f"{CID}-12:qvib-calc", "qvib-02"): (qvib12v, ""),
        (f"{CID}-12:cv-vib", "cvvib-02"): (cv_vib12v, "J/(mol*K)"),
        (f"{CID}-13:pc02-vapor-pressure", "pc06-p2"): (pc06_p2, ""),
        (f"{CID}-13:pc03-eyring-k", "pc04-kpred"): (pc04_kpred, "s^-1"),
        (f"{CID}-14:mean-free-path", "mfp-02"): (lam14v_nm, "nm"),
        (f"{CID}-14:eyring-rate", "eyr-02"): (k_eyr14v, "s^-1"),
        (f"{CID}-project-guide:rehearsal-r1-phi", "r2-phi"): (r2m["phi"], ""),
        (f"{CID}-project-guide:rehearsal-r1-ktst", "r2-ktst"): (r2m["k_tst"], "s^-1"),
        (f"{CID}-15:synth-kp", "kp-02"): (kp15v, ""),
        (f"{CID}-15:synth-eyring", "k-02"): (k15v, "s^-1"),
        (f"{CID}-16:eyring-degen-400", "eyr400-02"): (k1_500, "s^-1"),
        (f"{CID}-16:eyring-split-500", "split-02"): (k2b_500, "s^-1"),
        (f"{CID}-17:mode-count-nonlinear", "modes-nonlinear-02"): (15.0, ""),
        (f"{CID}-17:mode-count-linear", "modes-linear-02"): (10.0, ""),
        (f"{CID}-17:c2v-reduction-a1", "c2v-a1-02"): (2.0, ""),
        (f"{CID}-17:character-table-orthogonality", "orth-02"): (0.0, ""),
        (f"{CID}-18:depolarization-from-invariants", "depol-inv-02"): (rho17v, ""),
        (f"{CID}-18:anisotropy-ratio-from-rho", "aniso-02"): (ratio18v, ""),
        (f"{CID}-18:depolarization-from-intensities", "depol-int-02"): (rho18v, ""),
        (f"{CID}-18:depolarization-limit-non-total", "depol-limit-02"): (0.75, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/pchem-thermo-spectro-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/pchem-reaction-rehearsal.csv")}

    phi1 = math.exp((-1.20e-4 * 2.50e6) / (R_GAS * 340.0))
    gam1_5 = math.exp((2800.0 / (R_GAS * 300.0)) * (0.600**2))
    gam2_5 = math.exp((2800.0 / (R_GAS * 300.0)) * (0.400**2))
    ds_cell6 = 2.0 * FARADAY * (-3.50e-4)
    dg_cell6 = -2.0 * FARADAY * 0.920 / 1000.0
    dh_cell6 = dg_cell6 + 298.15 * (ds_cell6 / 1000.0)
    zpe8_kj = 0.5 * H_PLANCK * (C_LIGHT * 1650.0 * 100.0) * N_AVOGADRO / 1000.0
    i_rot8 = (6.857 * U_KG) * (1.30e-10**2)
    b_rot8 = (H_PLANCK / (8.0 * math.pi**2 * C_LIGHT * i_rot8)) / 100.0
    theta_r12 = (H_PLANCK * C_CM_S * 1.50) / K_BOLTZ
    theta_v12 = (H_PLANCK * C_CM_S * 900.0) / K_BOLTZ

    pc03, pc04, pc06 = traces["PC03"], traces["PC04"], traces["PC06"]
    pc04_kpred = (K_BOLTZ * float(pc04["t2_k"]) / H_PLANCK) * math.exp(
        float(pc04["ds_ddag_j_mol_k"]) / R_GAS
        - (float(pc04["dh_ddag_kj_mol"]) * 1000.0) / (R_GAS * float(pc04["t2_k"]))
    )

    r1m = eval_reaction_candidate(reh["R_CHEM_1"])
    r2m = eval_reaction_candidate(reh["R_CHEM_2"])
    kp15 = 3.20 * math.exp(15000.0 / (R_GAS * 550.0))
    theta_v15 = (H_PLANCK * C_CM_S * 950.0) / K_BOLTZ

    return {
        f"{CID}-1:eos-table": {
            "boyle_k": 0.450 / (R_GAS * 5.20e-5),
            "fugacity_bar": phi1 * 25.0,
            "vdw_zc": "0",
        },
        f"{CID}-2:thermo-identity-table": {
            "cp_minus_cv": (300.0 * 1.80e-5 * (3.20e-4**2)) / 6.50e-10,
            "pi_ideal": 0.0,
            "exact_check": "0",
        },
        f"{CID}-3:entropy-audit-table": {
            "ds_gas": 20.8 * math.log(450.0 / 300.0) + R_GAS * math.log(3.0),
            "s_res": R_GAS * math.log(4.0),
            "third_law_chk": "0",
        },
        f"{CID}-4:maxwell-table": {
            "ds_dp": -4.00e-4 * 1.80e-5 * 1.0e6,
            "dh_dp": 1.80e-5 * (1.0 - 4.00e-4 * 300.0) * 1.0e6,
            "maxwell_eq": "0",
        },
        f"{CID}-5:solution-phase-table": {
            "gamma2": gam2_5,
            "ptot_kpa": 0.400 * gam1_5 * 60.0 + 0.600 * gam2_5 * 40.0,
            "clapeyron_mpa_k": 6000.0 / (280.0 * (-2.00e-6)) / 1.0e6,
        },
        f"{CID}-6:cell-thermo-table": {
            "dg_kj": dg_cell6,
            "ds_j_k": ds_cell6,
            "dh_kj": dh_cell6,
        },
        f"{CID}-7:pib-3d-table": {
            "prob_mid": 0.5 + 1.0 / math.pi,
            "cubic_deg": 6.0,
            "commutator_chk": "0",
        },
        f"{CID}-8:rotor-ho-table": {
            "zpe_kj": zpe8_kj,
            "b_cm1": b_rot8,
            "l2_deg": 9.0,
        },
        f"{CID}-9:orbitals-perturbation-table": {
            "radial_nodes_4p": 2.0,
            "deg_n3": 9.0,
            "pt1_half_box": 0.125,
        },
        f"{CID}-10:mo-secular-table": {
            "e_bond": (-11.0 + (-3.20)) / (1.0 + 0.250),
            "e_het_low": -7.50 - math.sqrt(1.00**2 + 2.10**2),
            "benz_beta": 2.0,
        },
        f"{CID}-11:spectro-table": {
            "nu_e": 2440.0,
            "nu_xe": 20.0,
            "pr_gap": 8.0,
        },
        f"{CID}-12:partition-table": {
            "theta_rot": theta_r12,
            "q_rot": 600.0 / (2.0 * theta_r12),
            "p_v0": 1.0 - math.exp(-theta_v12 / 600.0),
        },
        f"{CID}-13:lab-reconciliation": {
            "pc03_nu01": float(pc03["nu_e_cm1"]) - 2.0 * float(pc03["nu_e_x_e_cm1"]),
            "pc06_nu01": float(pc06["nu_e_cm1"]) - 2.0 * float(pc06["nu_e_x_e_cm1"]),
            "pc04_ratio": float(pc04["measured_k_eyring_s1"]) / pc04_kpred,
            "pc04_diag": "0",
        },
        f"{CID}-14:kinetics-table": {
            "v_rms": math.sqrt(3.0 * R_GAS * 350.0 / 0.0320),
            "k_uni": (8.00e-4 * 2.40e-2 * 0.0500) / (8.00e-4 + 2.40e-2 * 0.0500),
            "eyring_slope": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_dg": r1m["dg_rxn"],
            "r1_ezpe": r1m["ezpe"],
            "r1_qvib": r1m["qvib"],
            "r2_ezpe": r2m["ezpe"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "dg_rxn": -R_GAS * 550.0 * math.log(kp15) / 1000.0,
            "qvib": 1.0 / (1.0 - math.exp(-theta_v15 / 550.0)),
            "phi": math.exp((-1.50e-4 * 1.50e6) / (R_GAS * 550.0)),
            "limit_chk": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "k2_500": (K_BOLTZ * 500.0 / H_PLANCK) * math.exp(-20.0 / R_GAS - 84000.0 / (R_GAS * 500.0)),
            "overtone_diff": 30.0,
            "virial_probe": "0",
        },
        f"{CID}-17:c2v-species-table": {
            "h2o_mode_count": 3.0,
            "co2_mode_count": 4.0,
            "co2_symmetric_stretch_type": "0",
        },
        f"{CID}-18:ir-raman-activity-table": {
            "co2_ir_active_mode_count": 3.0,
            "h2o_ir_active_mode_count": 3.0,
            "co2_symmetric_stretch_activity": "0",
        },
    }


def test_physical_chemistry_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == ["general-chemistry-2", "calculus-2"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["physics-em"]
    assert len(MANIFEST["modules"]) == 19 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 7 and len(MANIFEST["lesson_objectives"]) == 57
    assert len(MANIFEST["assessments"]) == 21
    assert len(BANK) == 144 and len(CARDS) == 88 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 3
    assert sum(q["points"] for q in BANK.values()) == 222
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 42

    expected_num = expected_numeric_map()
    actual_num = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_num) == actual_num

    expected_vars = expected_variant_map()
    actual_vars = {
        (qid, v["id"])
        for qid, q in BANK.items()
        for v in q.get("randomization", {}).get("variants", [])
    }
    assert set(expected_vars) == actual_vars

    expected_di = expected_di_map()
    actual_di = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di) == actual_di

    expected_sources = {
        "physical-chemistry-ref-mit-5-60-syllabus",
        "physical-chemistry-ref-mit-5-60-notes",
        "physical-chemistry-ref-mit-5-61-syllabus",
        "physical-chemistry-ref-mit-5-61-notes",
        "physical-chemistry-ref-mit-5-62-syllabus",
        "physical-chemistry-ref-mit-5-62-notes",
        "physical-chemistry-ref-nist-webbook",
        "physical-chemistry-ref-libretexts-pchem",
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

    milestones = [c for c in CASES if ":project-m" in c["id"]]
    assert len(milestones) == 5
    assert all(c["mode"] == "self-assessment" for c in CASES)
    assert all(crit["points"] == 0 for c in CASES for crit in c["rubric"])

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "fda", "ema", "human"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:patient dosing|clinical trial protocol|phase [123] trial|ind submission|nda submission|"
        r"prescribe dose|mg/kg/day|wet-lab synthesis recipe)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            assert not control_chars.search(text), path
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(text), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_physical_chemistry_numeric_items_recompute_and_grade(qid: str, expected: tuple[float, str]):
    val, unit = expected
    item = BANK[qid]
    base_item = {k: v for k, v in item.items() if k != "randomization"}
    spec = base_item["solution_spec"]
    assert spec["answer"] == pytest.approx(val, abs=spec["tolerance"])
    assert grade(base_item, AttemptRequest(response=format_numeric(val, unit))).correct, qid
    wrong = format_numeric(val * 1.40 + spec["tolerance"] * 4.0 + 1.0, unit)
    assert not grade(base_item, AttemptRequest(response=wrong)).correct, qid


@pytest.mark.parametrize("key,expected", sorted(expected_variant_map().items()))
def test_physical_chemistry_variant_items_recompute_and_grade(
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
def test_physical_chemistry_data_interpretation_items_recompute_and_grade(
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


def test_physical_chemistry_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert len(item["options"]) == 4 and len(set(item["options"])) == 4, qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert len(set(item["options"])) == len(item["options"]), qid
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_physical_chemistry_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/pchem-thermo-spectro-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"thermo-sweep", "spectro-sweep"}

    for row in traces:
        p2_pred = float(row["p1_kpa"]) * math.exp(
            -(float(row["dh_vap_kj_mol"]) * 1000.0 / R_GAS)
            * (1.0 / float(row["t2_k"]) - 1.0 / float(row["t1_k"]))
        )
        assert p2_pred == pytest.approx(float(row["measured_p2_kpa"]), abs=0.01)
        k_pred = (K_BOLTZ * float(row["t2_k"]) / H_PLANCK) * math.exp(
            float(row["ds_ddag_j_mol_k"]) / R_GAS
            - (float(row["dh_ddag_kj_mol"]) * 1000.0) / (R_GAS * float(row["t2_k"]))
        )
        if row["evidence_status"] == "eyring-rate-mismatch":
            assert float(row["measured_k_eyring_s1"]) == pytest.approx(0.25 * k_pred, rel=1e-4)
        else:
            assert float(row["measured_k_eyring_s1"]) == pytest.approx(k_pred, rel=1e-4)

    pc05 = next(r for r in traces if r["record_id"] == "PC05")
    assert pc05["measured_nu_01_cm1"] == ""
    assert pc05["evidence_status"] == "spectro-channel-unrecorded"

    for row in load_csv("assignments/pchem-reaction-rehearsal.csv"):
        m = eval_reaction_candidate(row)
        passes = (
            m["phi_dev"] <= 0.120
            and m["dg_rxn"] <= -5.0
            and m["ezpe"] <= 25.0
            and m["qvib"] >= 1.050
            and m["k_tst"] >= 1.00
        )
        assert passes is (row["candidate_id"] == "R_CHEM_1")

    project_passing = []
    for row in load_csv("assessment-specs/pchem-reaction-candidates.csv"):
        m = eval_reaction_candidate(row)
        passes = (
            m["phi_dev"] <= 0.120
            and m["dg_rxn"] <= -5.0
            and m["ezpe"] <= 25.0
            and m["qvib"] >= 1.050
            and m["k_tst"] >= 1.00
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_C1", "P_C4"]

    guide = (COURSE / "assignments/pchem-reaction-channel-project-guide.md").read_text(
        encoding="utf-8"
    )
    for cid in ("P_C1", "P_C2", "P_C3", "P_C4"):
        assert cid in guide
    assert "X_CHEM" in guide


def test_physical_chemistry_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-13:thermo-spectro-eyring-reconciliation-audit-structured",
            f"{CID}-16:identifiability-discrimination-audit-structured",
            f"{CID}-18:normal-mode-selection-depolarization-audit-structured",
        ),
    )


def test_physical_chemistry_symmetry_and_depolarization_arithmetic():
    """Independent character-table, mode-count, and depolarization checks."""
    c2v = {
        "A1": (1, 1, 1, 1),
        "A2": (1, 1, -1, -1),
        "B1": (1, -1, 1, -1),
        "B2": (1, -1, -1, 1),
    }
    group_order = 4
    for name, chars in c2v.items():
        assert sum(c * c for c in chars) == group_order, name
    for name_i, chars_i in c2v.items():
        for name_j, chars_j in c2v.items():
            inner = sum(a * b for a, b in zip(chars_i, chars_j))
            assert inner == (group_order if name_i == name_j else 0), (name_i, name_j)

    gamma_3n = (9, -1, 3, 1)
    full = {
        name: sum(g * c for g, c in zip(gamma_3n, chars)) // group_order
        for name, chars in c2v.items()
    }
    assert full == {"A1": 3, "A2": 1, "B1": 3, "B2": 2}
    assert 3 * 3 == 9 == sum(full.values())
    external = {"A1": 1, "A2": 1, "B1": 2, "B2": 2}
    vibrational = {name: full[name] - external[name] for name in c2v}
    assert vibrational == {"A1": 2, "A2": 0, "B1": 1, "B2": 0}
    assert sum(vibrational.values()) == 3 * 3 - 6 == 3

    assert 3 * 3 - 5 == 4
    assert 1 + 1 + 2 == 4
    assert 3 * 4 - 5 == 7 and 3 * 5 - 6 == 9

    for a_val, gamma_val, expected_rho in (
        (2.40, 1.80, 1.0 / 28.0),
        (0.0, 2.10, 0.75),
        (1.20, 2.40, 17.28 / 87.84),
    ):
        rho = 3.0 * gamma_val**2 / (45.0 * a_val**2 + 4.0 * gamma_val**2)
        assert rho == pytest.approx(expected_rho, abs=1e-12)
    assert math.sqrt(45.0 * 0.300 / (3.0 - 4.0 * 0.300)) == pytest.approx(math.sqrt(7.5))
    assert 50.0 / 250.0 == pytest.approx(0.200)
    assert math.sqrt(45.0 * 0.200 / (3.0 - 4.0 * 0.200)) == pytest.approx(math.sqrt(9.0 / 2.2))

    assert BANK[f"{CID}-17:c2v-reduction-a1"]["solution_spec"]["answer"] == pytest.approx(
        full["A1"]
    )
    depol_item = BANK[f"{CID}-18:depolarization-from-invariants"]
    assert depol_item["solution_spec"]["answer"] == pytest.approx(
        3.0 * 1.80**2 / (45.0 * 2.40**2 + 4.0 * 1.80**2)
    )


def test_physical_chemistry_new_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        (
            (
                f"{CID}-17:symbolic-mode-count-nonlinear",
                "0 + 3 * N - 6",
                "3 * N - 5",
            ),
            (
                f"{CID}-18:symbolic-depolarization-ratio",
                "3 * gamma**2 / (45 * a**2 + 4 * gamma**2)",
                "3 * gamma**2 / (45 * a**2 + 7 * gamma**2)",
            ),
        ),
        (
            f"{CID}-17:graph-c2v-species-counts",
            f"{CID}-18:graph-depolarization-intensity",
        ),
        symbolic_points=1.0,
        graph_points=3.0,
    )
