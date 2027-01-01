"""Statistical Mechanics & Quantum Physics 0.5.0 package validation, provenance, CSV & independent recalculations."""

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
COURSE = ROOT / "content/courses/statistical-quantum-physics"
CID = "statistical-quantum-physics"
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

KB_J = 1.380649e-23
KB_EV = 8.617333262e-5
H_J = 6.62607015e-34
HBAR_J = H_J / (2.0 * math.pi)
H_EV = H_J / 1.602176634e-19
C = 2.99792458e8
E_J = 1.602176634e-19
ME = 9.1093837015e-31
NA = 6.02214076e23
R_GAS = NA * KB_J
A_RAD = (math.pi**2 * KB_J**4) / (15.0 * (HBAR_J * C) ** 3)
B_WIEN = 2.897771955e-3
MUB_EV = (E_J * HBAR_J) / (2.0 * ME) / E_J
ZETA_3_2 = 2.612375348685488
LAMBDA_C = H_J / (ME * C)
RY_EV = 13.605693122994
A0_NM = 0.0529177210903
ALPHA_FS = 1.0 / 137.036
HBAR_EV_S = 6.582119569e-16


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_cryo_candidate(row: dict[str, str]) -> dict[str, float]:
    m_ratio = float(row["m_eff_ratio"])
    w_nm = float(row["well_width_nm"])
    temp_k = float(row["operating_temp_k"])
    theta_d = float(row["debye_temp_k"])
    n_eff = float(row["n_eff_cm3"])
    eg_ev = float(row["band_gap_ev"])
    vb_ev = float(row["oxide_barrier_ev"])
    ee_ev = float(row["electron_energy_ev"])
    l_ox_nm = float(row["oxide_thickness_nm"])
    b_t = float(row["magnetic_field_t"])

    e1_j = H_J**2 / (8.0 * (m_ratio * ME) * (w_nm * 1e-9) ** 2)
    e1_mev = (e1_j / E_J) * 1e3
    cv_lat = (12.0 * math.pi**4 / 5.0) * R_GAS * (temp_k / theta_d) ** 3
    ni = n_eff * math.exp(-eg_ev / (2.0 * KB_EV * temp_k))
    kappa = math.sqrt(2.0 * ME * (vb_ev - ee_ev) * E_J) / HBAR_J
    t_tun = (16.0 * ee_ev * (vb_ev - ee_ev) / (vb_ev**2)) * math.exp(
        -2.0 * kappa * (l_ox_nm * 1e-9)
    )
    chi_z = (2.0 * MUB_EV * b_t) / (KB_EV * temp_k)
    return {
        "e1_mev": e1_mev,
        "cv_lat": cv_lat,
        "ni": ni,
        "t_tun": t_tun,
        "chi_z": chi_z,
    }


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def expected_numeric_map() -> dict[str, tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/quantum-thermal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cryo-bandgap-rehearsal.csv")}

    # L1
    s1 = KB_J * math.log(math.comb(12, 4))
    t_ein1 = (2.00e-21 / KB_J) / math.log(1.0 + 100.0 / 50.0)
    sigma_q1 = math.sqrt(1800.0 * (1800.0 + 1200.0) / (2.0 * 1200.0))

    # L2
    z2 = 1.0 + 2.0 * math.exp(-1.0) + math.exp(-2.0)
    f2 = -R_GAS * 100.0 * math.log(z2)
    cv_sch2 = R_GAS * (2.0**2) * (math.exp(-2.0) / (1.0 + math.exp(-2.0)) ** 2)
    p_exc2 = math.exp(-2.0) / (1.0 + math.exp(-2.0))
    rel_rms2 = math.sqrt((1.0 - p_exc2) / (400.0 * p_exc2))

    # L3
    m_diat = 4.6517e-26
    vmp3 = math.sqrt(2.0 * KB_J * 600.0 / m_diat)
    cv_vib3 = R_GAS * (5.0**2) * (math.exp(5.0) / (math.exp(5.0) - 1.0) ** 2)
    cv_quartic3 = (9.0 / 4.0) * R_GAS

    # L4
    m_he4 = 6.6465e-27
    lam_th4 = H_J / math.sqrt(2.0 * math.pi * m_he4 * KB_J * 300.0)
    s_st4 = R_GAS * (-math.log(2.414e25 * lam_th4**3) + 2.5)
    rel_n4 = math.sqrt(KB_J * 300.0 * 3.20e-6 / 4.00e-24)

    # L5
    u_rad5 = A_RAD * 2.00e-4 * (1500.0**4)
    cv_deb5 = (12.0 * math.pi**4 / 5.0) * R_GAS * (10.0 / 300.0) ** 3
    theta_d5 = (HBAR_J * 3200.0 / KB_J) * (6.0 * math.pi**2 * 5.00e28) ** (1.0 / 3.0)

    # L6
    tc6 = (H_J**2 / (2.0 * math.pi * 1.443e-25 * KB_J)) * (1.00e20 / ZETA_3_2) ** (2.0 / 3.0)
    ef6_j = (HBAR_J**2 / (2.0 * ME)) * (3.0 * math.pi**2 * 8.49e28) ** (2.0 / 3.0)
    ef6_ev = ef6_j / E_J
    p0_mpa6 = (0.4 * 8.49e28 * ef6_j) / 1e6

    # L7
    lam7_out_nm = 0.0500 + LAMBDA_C * (1.0 - math.cos(math.pi / 2.0)) * 1e9
    lam_db7_nm = (H_J / math.sqrt(2.0 * ME * 150.0 * E_J)) * 1e9
    sig0_7 = 0.250e-9
    sig_t7_nm = (sig0_7 * math.sqrt(1.0 + (HBAR_J * 2.00e-15 / (2.0 * ME * sig0_7**2)) ** 2)) * 1e9

    # L8
    e1_well8 = (H_J**2 / (8.0 * (0.20 * ME) * (6.00e-9) ** 2)) / E_J * 1e3
    j_flux8 = 1.00e9 * (HBAR_J * 5.00e9) / ME
    a8 = 3.00e-9
    z0_8 = (a8 / HBAR_J) * math.sqrt(2.0 * (0.20 * ME) * (0.250 * E_J))
    lo8, hi8 = 1e-9, math.pi / 2.0 - 1e-9
    for _ in range(100):
        mid8 = 0.5 * (lo8 + hi8)
        if math.tan(mid8) - math.sqrt(z0_8**2 - mid8**2) / mid8 < 0.0:
            lo8 = mid8
        else:
            hi8 = mid8
    z1_8 = 0.5 * (lo8 + hi8)
    e1_fin8_mev = ((HBAR_J * z1_8) ** 2 / (2.0 * (0.20 * ME) * a8**2)) / E_J * 1e3

    # L9
    e0_9_mev = (0.5 * HBAR_J * 4.00e14 / E_J) * 1e3
    xrms_2_m = math.sqrt(5.0 * HBAR_J / (2.0 * 1.6735e-27 * 4.00e14))
    xmax9_nm = math.sqrt(2.0 * HBAR_J / (1.6735e-27 * 4.00e14)) * math.sqrt(6.0) * 1e9

    # L10
    kap10 = math.sqrt(2.0 * ME * 2.50 * E_J) / HBAR_J
    t10_thick = (16.0 * 1.50 * 2.50 / 16.0) * math.exp(-2.0 * kap10 * 0.45e-9)
    fn_gamma10 = (4.0 * math.sqrt(2.0 * ME) * ((2.50 * E_J) ** 1.5)) / (
        3.0 * HBAR_J * E_J * 4.00e9
    )
    t10_fn = math.exp(-fn_gamma10)
    e_res10_ev = 4.00 + ((HBAR_J * (2.0 * math.pi / 0.600e-9)) ** 2 / (2.0 * ME)) / E_J

    # L11
    de_he11 = RY_EV * 4.0 * 0.75
    lam_he11 = (H_J * C / (de_he11 * E_J)) * 1e9
    rmp_he11 = A0_NM / 2.0
    veff_min11_ev = -(2.0**2 * RY_EV) / (2.0 * 3.0)

    # L12
    dz12_mev = 2.00 * MUB_EV * 10.0 * 1e3
    e_low12 = 0.200 - math.sqrt(0.180**2 + 0.060**2)
    stark12_mev = 6.0 * (A0_NM * 1e-9) * 5.00e6 * 1e3

    # L13
    sq02, sq06 = traces["SQ02"], traces["SQ06"]
    sq02_cv = float(sq02["sommerfeld_gamma_j_mol_k2"]) * float(sq02["temp_k"]) + (
        12.0 * math.pi**4 / 5.0
    ) * R_GAS * (float(sq02["temp_k"]) / float(sq02["debye_temp_k"])) ** 3
    sq06_kap = (
        math.sqrt(
            2.0 * ME * (float(sq06["barrier_v0_ev"]) - float(sq06["particle_energy_ev"])) * E_J
        )
        / HBAR_J
    )
    sq06_t = (
        16.0
        * float(sq06["particle_energy_ev"])
        * (float(sq06["barrier_v0_ev"]) - float(sq06["particle_energy_ev"]))
        / (float(sq06["barrier_v0_ev"]) ** 2)
    ) * math.exp(-2.0 * sq06_kap * float(sq06["barrier_width_nm"]) * 1e-9)

    # L14
    purity14 = 0.70**2 + 0.30**2 + 2.0 * (0.15**2)
    ni14 = 2.00e19 * math.exp(-1.12 / (2.0 * KB_EV * 300.0))

    # Project guide
    r1 = eval_cryo_candidate(reh["R_SQ_1"])

    # L15
    beta_ph15 = (12.0 * math.pi**4 / 5.0) * R_GAS / (240.0**3)
    t_star15 = math.sqrt(1.80e-3 / beta_ph15)
    kap15 = math.sqrt(2.0 * ME * 2.50 * E_J) / HBAR_J
    t_cross15 = 2.50 / (2.0 * kap15 * 0.45e-9 * KB_EV)

    # L16
    cv1_4 = 1.50e-3 * 4.0 + 1.00e-4 * (4.0**3)
    cv2_4 = 3.50e-3 * 4.0 + 0.80e-4 * (4.0**3)

    return {
        f"{CID}-1:paramagnet-entropy": (s1, "J/K"),
        f"{CID}-1:einstein-temp": (t_ein1, "K"),
        f"{CID}-1:gaussian-equilibrium-width": (sigma_q1, ""),
        f"{CID}-2:helmholtz-three-level": (f2, ""),
        f"{CID}-2:schottky-cv": (cv_sch2, "J/(mol*K)"),
        f"{CID}-2:canonical-energy-rms": (rel_rms2, ""),
        f"{CID}-3:maxwell-vmp": (vmp3, "m/s"),
        f"{CID}-3:vibrational-cv": (cv_vib3, "J/(mol*K)"),
        f"{CID}-3:generalized-equipartition-anharmonic": (cv_quartic3, "J/(mol*K)"),
        f"{CID}-4:thermal-wavelength": (lam_th4, "m"),
        f"{CID}-4:sackur-tetrode-sm": (s_st4, "J/(mol*K)"),
        f"{CID}-4:grand-canonical-compressibility-fluct": (rel_n4, ""),
        f"{CID}-5:blackbody-cavity-energy": (u_rad5, "J"),
        f"{CID}-5:debye-t3-cv": (cv_deb5, "J/(mol*K)"),
        f"{CID}-5:debye-frequency-sound-speed": (theta_d5, "K"),
        f"{CID}-6:bec-critical-temp": (tc6, "K"),
        f"{CID}-6:fermi-energy-ev": (ef6_ev, ""),
        f"{CID}-6:fermi-degeneracy-pressure": (p0_mpa6, "MPa"),
        f"{CID}-7:compton-wavelength": (lam7_out_nm, "nm"),
        f"{CID}-7:de-broglie-electron": (lam_db7_nm, "nm"),
        f"{CID}-7:gaussian-wavepacket-broadening": (sig_t7_nm, "nm"),
        f"{CID}-8:infinite-well-e1": (e1_well8, ""),
        f"{CID}-8:probability-current": (j_flux8, "Hz"),
        f"{CID}-8:finite-well-ground-state": (e1_fin8_mev, ""),
        f"{CID}-9:qho-zero-point": (e0_9_mev, ""),
        f"{CID}-9:qho-n2-xrms": (xrms_2_m, "m"),
        f"{CID}-9:coherent-state-displacement": (xmax9_nm, "nm"),
        f"{CID}-10:thick-barrier-trans": (t10_thick, ""),
        f"{CID}-10:fowler-nordheim-wkb": (t10_fn, ""),
        f"{CID}-10:ramsauer-resonance-energy": (e_res10_ev, ""),
        f"{CID}-11:he-plus-lyman-alpha": (lam_he11, "nm"),
        f"{CID}-11:he-plus-1s-rmp": (rmp_he11, "nm"),
        f"{CID}-11:hydrogenic-centrifugal-minimum": (veff_min11_ev, ""),
        f"{CID}-12:zeeman-splitting-mev": (dz12_mev, ""),
        f"{CID}-12:two-level-exact": (e_low12, ""),
        f"{CID}-12:degenerate-stark-splitting": (stark12_mev, ""),
        f"{CID}-13:sq02-cv": (sq02_cv, "J/(mol*K)"),
        f"{CID}-13:sq06-tunneling": (sq06_t * 1e4, ""),
        f"{CID}-14:density-purity": (purity14, ""),
        f"{CID}-14:intrinsic-carriers": (ni14 / 1e9, ""),
        f"{CID}-project-guide:rehearsal-r1-e1": (r1["e1_mev"], ""),
        f"{CID}-project-guide:rehearsal-r1-cv": (r1["cv_lat"], "J/(mol*K)"),
        f"{CID}-15:phonon-electron-crossover": (t_star15, "K"),
        f"{CID}-15:tunnel-thermionic-crossover": (t_cross15, "K"),
        f"{CID}-16:discrim-m1-cv": (cv1_4, "J/(mol*K)"),
        f"{CID}-16:discrim-m2-delta": (abs(cv2_4 - cv1_4), "J/(mol*K)"),
        f"{CID}-18:singlet-triplet-overlap": (-0.75, ""),
        f"{CID}-18:cg-l1s-half-probability": (2.0 / 3.0, ""),
        f"{CID}-18:coupled-degeneracy-count": (15.0, ""),
        f"{CID}-18:cg-lz-expectation": (1.0 / 3.0, ""),
        f"{CID}-18:jmin-l2-s3half": (0.5, ""),
        f"{CID}-19:fs-ls-expectation": (0.5, ""),
        f"{CID}-19:fs-hydrogenic-shift": (-11.32064981232452, ""),
        f"{CID}-19:fs-hydrogenic-splitting": (45.28259924929808, ""),
        f"{CID}-19:golden-rule-rate": (477291945.34627473 / 1e8, ""),
        f"{CID}-19:golden-rule-lifetime": (1.0 / 477291945.34627473 * 1e9, ""),
        f"{CID}-19:dos-spin-degenerate": (6.812175895709506, ""),
    }


def expected_variant_map() -> dict[tuple[str, str], tuple[float, str]]:
    traces = {r["record_id"]: r for r in load_csv("labs/quantum-thermal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cryo-bandgap-rehearsal.csv")}

    sq03 = traces["SQ03"]
    sq03_cv = float(sq03["sommerfeld_gamma_j_mol_k2"]) * float(sq03["temp_k"]) + (
        12.0 * math.pi**4 / 5.0
    ) * R_GAS * (float(sq03["temp_k"]) / float(sq03["debye_temp_k"])) ** 3
    r2 = eval_cryo_candidate(reh["R_SQ_2"])
    z2v = 1.0 + 2.0 * math.exp(-0.5) + math.exp(-1.0)
    kap10 = math.sqrt(2.0 * ME * 2.50 * E_J) / HBAR_J
    beta_ph15 = (12.0 * math.pi**4 / 5.0) * R_GAS / (240.0**3)

    return {
        (f"{CID}-1:paramagnet-entropy", "s-02"): (KB_J * math.log(math.comb(10, 3)), "J/K"),
        (f"{CID}-2:helmholtz-three-level", "f-02"): (-R_GAS * 200.0 * math.log(z2v), ""),
        (f"{CID}-3:maxwell-vmp", "vmp-02"): (math.sqrt(2.0 * KB_J * 900.0 / 4.6517e-26), "m/s"),
        (f"{CID}-4:thermal-wavelength", "lam-02"): (
            H_J / math.sqrt(2.0 * math.pi * 6.6465e-27 * KB_J * 75.0),
            "m",
        ),
        (f"{CID}-5:blackbody-cavity-energy", "urad-02"): (A_RAD * 2.00e-4 * (2000.0**4), "J"),
        (f"{CID}-6:bec-critical-temp", "tc-02"): (
            (H_J**2 / (2.0 * math.pi * 1.443e-25 * KB_J)) * (8.00e20 / ZETA_3_2) ** (2.0 / 3.0),
            "K",
        ),
        (f"{CID}-7:compton-wavelength", "comp-02"): (0.0500 + 2.0 * LAMBDA_C * 1e9, "nm"),
        (f"{CID}-8:infinite-well-e1", "e1-02"): (
            (H_J**2 / (8.0 * (0.25 * ME) * (5.00e-9) ** 2)) / E_J * 1e3,
            "",
        ),
        (f"{CID}-9:qho-zero-point", "e0-02"): ((0.5 * HBAR_J * 6.00e14 / E_J) * 1e3, ""),
        (f"{CID}-10:thick-barrier-trans", "tun-02"): (
            (16.0 * 1.50 * 2.50 / 16.0) * math.exp(-2.0 * kap10 * 0.60e-9),
            "",
        ),
        (f"{CID}-11:he-plus-lyman-alpha", "ly-02"): (
            (H_J * C / (RY_EV * 0.75 * E_J)) * 1e9,
            "nm",
        ),
        (f"{CID}-12:zeeman-splitting-mev", "zee-02"): (2.00 * MUB_EV * 15.0 * 1e3, ""),
        (f"{CID}-13:sq02-cv", "sq03-cv"): (sq03_cv, "J/(mol*K)"),
        (f"{CID}-14:density-purity", "pur-02"): (0.80**2 + 0.20**2 + 2.0 * (0.10**2), ""),
        (f"{CID}-project-guide:rehearsal-r1-e1", "r2-e1"): (r2["e1_mev"], ""),
        (f"{CID}-15:phonon-electron-crossover", "tstar-02"): (
            math.sqrt(3.60e-3 / beta_ph15),
            "K",
        ),
        (f"{CID}-16:discrim-m1-cv", "m1-02"): (1.50e-3 * 3.0 + 1.00e-4 * 27.0, "J/(mol*K)"),
        (f"{CID}-18:singlet-triplet-overlap", "triplet-m0"): (0.25, ""),
        (f"{CID}-18:cg-l1s-half-probability", "j-half-prob"): (1.0 / 3.0, ""),
        (f"{CID}-18:cg-lz-expectation", "j-half-lz"): (2.0 / 3.0, ""),
        (f"{CID}-19:fs-ls-expectation", "j-half-ls"): (-1.0, ""),
        (f"{CID}-19:fs-hydrogenic-shift", "n2-j-half"): (-56.603249061622606, ""),
        (f"{CID}-19:fs-hydrogenic-splitting", "z2-splitting"): (724.5215879887693, ""),
        (f"{CID}-19:golden-rule-rate", "double-rho"): (954583890.6925495 / 1e8, ""),
        (f"{CID}-19:dos-spin-degenerate", "dos-e4"): (13.624351791419013, ""),
    }


def expected_di_map() -> dict[str, dict[str, object]]:
    traces = {r["record_id"]: r for r in load_csv("labs/quantum-thermal-traces.csv")}
    reh = {r["candidate_id"]: r for r in load_csv("assignments/cryo-bandgap-rehearsal.csv")}

    m_diat = 4.6517e-26
    u_rad5 = A_RAD * 2.00e-4 * (1500.0**4)
    tf6 = ((HBAR_J**2 / (2.0 * ME)) * (3.0 * math.pi**2 * 8.49e28) ** (2.0 / 3.0)) / KB_J
    e1_well8 = (H_J**2 / (8.0 * (0.20 * ME) * (6.00e-9) ** 2)) / E_J * 1e3
    e0_9_mev = (0.5 * HBAR_J * 4.00e14 / E_J) * 1e3
    sq02, sq04 = traces["SQ02"], traces["SQ04"]
    sq02_urad = A_RAD * float(sq02["cavity_vol_m3"]) * (float(sq02["cavity_temp_k"]) ** 4)
    sq04_cv_pred = float(sq04["sommerfeld_gamma_j_mol_k2"]) * float(sq04["temp_k"]) + (
        12.0 * math.pi**4 / 5.0
    ) * R_GAS * (float(sq04["temp_k"]) / float(sq04["debye_temp_k"])) ** 3
    sq04_urad = A_RAD * float(sq04["cavity_vol_m3"]) * (float(sq04["cavity_temp_k"]) ** 4)
    ni14 = 2.00e19 * math.exp(-1.12 / (2.0 * KB_EV * 300.0))
    r1 = eval_cryo_candidate(reh["R_SQ_1"])
    r2 = eval_cryo_candidate(reh["R_SQ_2"])
    beta_ph15 = (12.0 * math.pi**4 / 5.0) * R_GAS / (240.0**3)
    cv2_4 = 3.50e-3 * 4.0 + 0.80e-4 * (4.0**3)

    return {
        f"{CID}-1:multiplicity-stirling-table": {
            "omega_ein": float(math.comb(9, 4)),
            "s_per_spin": -(0.30 * math.log(0.30) + 0.70 * math.log(0.70)),
            "temp_sign": "0",
        },
        f"{CID}-2:canonical-moments-table": {
            "z1": 1.0 + math.exp(-2.0),
            "p_excited": math.exp(-2.0) / (1.0 + math.exp(-2.0)),
            "fluct_law": "0",
        },
        f"{CID}-3:speeds-equipartition-table": {
            "v_mean": math.sqrt(8.0 * KB_J * 600.0 / (math.pi * m_diat)),
            "v_rms": math.sqrt(3.0 * KB_J * 600.0 / m_diat),
            "active_dof": "0",
        },
        f"{CID}-4:grand-canonical-table": {
            "mu_ev": KB_EV * 300.0 * math.log(2.414e25 * (H_J / math.sqrt(2.0 * math.pi * 6.6465e-27 * KB_J * 300.0)) ** 3),
            "theta_lang": 0.75,
            "gibbs_fix": "0",
        },
        f"{CID}-5:planck-debye-table": {
            "wien_um": (B_WIEN / 1500.0) * 1e6,
            "rad_press_mpa": (u_rad5 / (3.0 * 2.00e-4)) * 1e3,
            "dulong_petit": "0",
        },
        f"{CID}-6:bec-fermi-table": {
            "cond_frac": 1.0 - (0.50**1.5),
            "sommerfeld_cv": (math.pi**2 / 2.0) * R_GAS * (300.0 / tf6),
            "mu_shift": "0",
        },
        f"{CID}-7:duality-uncertainty-table": {
            "sigma_p_min_1e25": (HBAR_J / (2.0 * 0.200e-9)) / 1e-25,
            "k_max_ev": 2.30,
            "dispersion_role": "0",
        },
        f"{CID}-8:wells-table": {
            "e3_mev": 9.0 * e1_well8,
            "x2_n1_nm2": (6.00**2) * (1.0 / 3.0 - 1.0 / (2.0 * math.pi**2)),
            "finite_shift": "0",
        },
        f"{CID}-9:qho-superposition-table": {
            "avg_e_mev": 2.0 * e0_9_mev,
            "x_amp_pm": math.sqrt(HBAR_J / (2.0 * 1.6735e-27 * 4.00e14)) * 1e12,
            "virial_split": "0",
        },
        f"{CID}-10:tunneling-table": {
            "kappa_nm": (math.sqrt(2.0 * ME * 2.50 * E_J) / HBAR_J) * 1e-9,
            "t_above": 1.0
            / (
                1.0
                + (16.0 / (4.0 * 5.0 * 1.0))
                * math.sin((math.sqrt(2.0 * ME * 1.0 * E_J) / HBAR_J) * 0.45e-9) ** 2
            ),
            "resonance_cond": "0",
        },
        f"{CID}-11:hydrogenic-angmom-table": {
            "l_mag_hbar": math.sqrt(6.0),
            "mean_r_a0": 10.5,
            "total_deg_n3": "0",
        },
        f"{CID}-12:spin-perturbation-table": {
            "larmor_ghz": (2.00 * MUB_EV * 10.0) / H_EV / 1e9,
            "pt2_ev": -(0.060**2) / 0.400,
            "ground_pt2_sign": "0",
        },
        f"{CID}-13:lab-reconciliation": {
            "sq02_urad_1e7": sq02_urad * 1e7,
            "sq04_cv_pred": sq04_cv_pred,
            "sq04_urad_1e7": sq04_urad * 1e7,
            "sq04_diag": "0",
        },
        f"{CID}-14:density-semiconductor-table": {
            "svn_nats": -(0.75 * math.log(0.75) + 0.25 * math.log(0.25)),
            "minority_p_1e3": (ni14**2 / 1.00e16) / 1e3,
            "purity_diag": "0",
        },
        f"{CID}-project-guide:rehearsal-full-reconcile": {
            "r1_ni_1e7": r1["ni"] / 1e7,
            "r1_ttun_1e6": r1["t_tun"] * 1e6,
            "r1_chi_z": r1["chi_z"],
            "r2_cv_lat": r2["cv_lat"],
            "decision": "0",
        },
        f"{CID}-15:synth-audit-table": {
            "cv_tot": 1.80e-3 * 6.0 + beta_ph15 * (6.0**3),
            "ni_6k": 1.00e19 * math.exp(-0.040 / (2.0 * KB_EV * 6.0)),
            "dominant_regime": "0",
        },
        f"{CID}-16:model-identifiability-table": {
            "m2_cv_over_t_mj": (cv2_4 / 4.0) * 1e3,
            "arrhenius_eg": 2.0 * KB_EV * 600.0,
            "tunnel_probe": "0",
        },
        f"{CID}-18:cg-l1s-coupling-table": {
            "lz_hbar": 1.0 / 3.0,
            "sz_hbar": 1.0 / 6.0,
            "sum_m_rule": "0",
        },
        f"{CID}-19:golden-rule-branching-table": {
            "total_rate_1e8": 4.8,
            "lifetime_ns": (1.0 / 4.8e8) * 1e9,
            "branch1": 2.0 / 3.0,
            "rate_proportionality": "0",
        },
    }


def test_statistical_quantum_physics_package_structure_provenance_and_exclusions():
    assert (MANIFEST["id"], MANIFEST["version"], MANIFEST["maturity"]) == (CID, "0.5.0", "partial")
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "calculus-3",
        "differential-equations",
        "linear-algebra",
        "physics-em",
        "thermodynamics",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "numerical-methods",
        "physical-chemistry",
    ]
    assert len(MANIFEST["modules"]) == 19 and len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 57
    assert len(MANIFEST["assessments"]) == 21
    assert len(BANK) == 144 and len(CARDS) == 88 and len(CASES) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 25
    assert {qid for qid, q in BANK.items() if q["type"] == "structured"} == {
        f"{CID}-10:barrier-tunneling-wkb-resonance-audit-structured",
        f"{CID}-14:density-matrix-entropy-carrier-audit-structured",
        f"{CID}-18:cg-coupling-audit-structured",
        f"{CID}-19:fs-golden-rule-audit-structured",
    }
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
    assert {qid for qid, q in BANK.items() if q["type"] == "symbolic"} == {
        f"{CID}-8:symbolic-well-transition-ratio",
        f"{CID}-2:symbolic-excited-population",
        f"{CID}-18:symbolic-ls-coupling",
        f"{CID}-19:fs-spin-orbit-splitting-symbolic",
    }
    assert {qid for qid, q in BANK.items() if q["type"] == "graph"} == {
        f"{CID}-8:square-well-energy-graph",
        f"{CID}-6:fermi-dirac-occupancy-graph",
        f"{CID}-18:cg-l1s-probability-graph",
        f"{CID}-19:fs-fine-structure-graph",
    }

    actual_numeric_ids = {qid for qid, q in BANK.items() if q["type"] == "numeric"}
    assert set(expected_numeric_map()) == actual_numeric_ids
    actual_di_ids = {qid for qid, q in BANK.items() if q["type"] == "data_interpretation"}
    assert set(expected_di_map()) == actual_di_ids

    expected_sources = {
        "statistical-quantum-physics-ref-mit-8-044-spring-2013",
        "statistical-quantum-physics-ref-mit-8-044-spring-2013-syllabus",
        "statistical-quantum-physics-ref-mit-8-044-spring-2013-calendar",
        "statistical-quantum-physics-ref-mit-8-04-spring-2016",
        "statistical-quantum-physics-ref-mit-8-04-spring-2016-syllabus",
        "statistical-quantum-physics-ref-mit-8-04-spring-2016-notes",
        "statistical-quantum-physics-ref-mit-8-05-fall-2013-syllabus",
        "statistical-quantum-physics-ref-mit-8-05-fall-2013-notes",
        "statistical-quantum-physics-ref-mit-8-06-spring-2018-notes",
        "statistical-quantum-physics-ref-openstax-uphy3-ch6",
        "statistical-quantum-physics-ref-openstax-uphy3-ch7",
        "statistical-quantum-physics-ref-openstax-uphy3-ch8",
        "statistical-quantum-physics-ref-openstax-uphy3-ch9",
        "statistical-quantum-physics-ref-nist-codata",
        "statistical-quantum-physics-ref-libretexts-statmech",
        "statistical-quantum-physics-ref-libretexts-quantum",
    }
    mapped_sources = {sid for m in SOURCE_MAP["modules"] for sid in m["source_ids"]}
    assert mapped_sources == expected_sources

    if all(sid in REGISTRY for sid in expected_sources):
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
    for term in ("unreviewed", "formative-only", "fda", "dosimetry", "cleanroom"):
        assert term in scope_text

    forbidden_operational = re.compile(
        r"\b(?:human dosing|clinical trial|phase [123] trial|fda approval|ema approval|"
        r"patient dose|prescribe|quench override|cryogen vent recipe|cleanroom etch recipe)\b",
        re.IGNORECASE,
    )
    control_chars = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            raw = path.read_text(encoding="utf-8")
            assert not control_chars.search(raw), f"Control character in {path}"
            if path.suffix in {".json", ".csv"} and path.name != "course.json":
                assert not forbidden_operational.search(raw), path


@pytest.mark.parametrize("qid,expected", sorted(expected_numeric_map().items()))
def test_statistical_quantum_physics_numeric_items_recompute_and_grade(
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
def test_statistical_quantum_physics_variant_items_recompute_and_grade(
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
def test_statistical_quantum_physics_data_interpretation_items_recompute_and_grade(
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


def test_statistical_quantum_physics_choice_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = (ans + 1) % len(item["options"])
            assert not grade(item, AttemptRequest(response=bad)).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert 1 <= len(ans) < len(item["options"])
            assert len(item["options"]) == len(set(item["options"]))
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            bad = [i for i in range(len(item["options"])) if i not in ans]
            assert not grade(item, AttemptRequest(response=bad)).correct, qid


def test_statistical_quantum_physics_csv_traces_rehearsal_and_project_candidates():
    traces = load_csv("labs/quantum-thermal-traces.csv")
    assert len(traces) == 6
    assert all(r["data_status"] == "synthetic-original" for r in traces)
    assert {r["run_family"] for r in traces} == {"temp-sweep", "barrier-sweep"}

    for row in traces:
        temp_k = float(row["temp_k"])
        theta_d = float(row["debye_temp_k"])
        gamma_e = float(row["sommerfeld_gamma_j_mol_k2"])
        cv_pred = gamma_e * temp_k + (12.0 * math.pi**4 / 5.0) * R_GAS * (temp_k / theta_d) ** 3
        if row["evidence_status"] == "heat-capacity-mismatch":
            assert abs(float(row["measured_cv_j_mol_k"]) - cv_pred) > 0.02
        else:
            assert float(row["measured_cv_j_mol_k"]) == pytest.approx(cv_pred, abs=1e-5)

        urad_pred = A_RAD * float(row["cavity_vol_m3"]) * (float(row["cavity_temp_k"]) ** 4)
        assert float(row["measured_cavity_energy_j"]) == pytest.approx(
            urad_pred, rel=1e-4
        )

        kap = (
            math.sqrt(
                2.0 * ME * (float(row["barrier_v0_ev"]) - float(row["particle_energy_ev"])) * E_J
            )
            / HBAR_J
        )
        t_pred = (
            16.0
            * float(row["particle_energy_ev"])
            * (float(row["barrier_v0_ev"]) - float(row["particle_energy_ev"]))
            / (float(row["barrier_v0_ev"]) ** 2)
        ) * math.exp(-2.0 * kap * float(row["barrier_width_nm"]) * 1e-9)
        if row["evidence_status"] == "tunneling-channel-unrecorded":
            assert row["measured_tunnel_trans"] == ""
        else:
            assert float(row["measured_tunnel_trans"]) == pytest.approx(t_pred, rel=1e-4)

    for row in load_csv("assignments/cryo-bandgap-rehearsal.csv"):
        m = eval_cryo_candidate(row)
        passes = (
            m["e1_mev"] >= 25.0
            and m["cv_lat"] <= 0.300
            and m["ni"] <= 1.00e10
            and m["t_tun"] <= 1.00e-4
            and m["chi_z"] >= 1.50
        )
        assert passes is (row["candidate_id"] == "R_SQ_1")

    project_passing = []
    for row in load_csv("assessment-specs/cryo-bandgap-candidates.csv"):
        m = eval_cryo_candidate(row)
        passes = (
            m["e1_mev"] >= 25.0
            and m["cv_lat"] <= 0.300
            and m["ni"] <= 1.00e10
            and m["t_tun"] <= 1.00e-4
            and m["chi_z"] >= 1.50
        )
        if passes:
            project_passing.append(row["candidate_id"])
    assert project_passing == ["P_S1", "P_S4"]

    guide = (COURSE / "assignments/cryo-bandgap-project-guide.md").read_text(encoding="utf-8")
    for cid in ("P_S1", "P_S2", "P_S3", "P_S4"):
        assert cid in guide
    assert "4.212" in guide


@pytest.mark.parametrize(
    "qid,equivalent_expr,wrong_expr",
    [
        (
            f"{CID}-8:symbolic-well-transition-ratio",
            "(n - 1) * (n + 1)",
            "n^2 + 1",
        ),
        (
            f"{CID}-2:symbolic-excited-population",
            "1 / (1 + 1 / (g * w))",
            "(g * w) / (1 - g * w)",
        ),
        (
            f"{CID}-18:symbolic-ls-coupling",
            "j * (j + 1) / 2 - l * (l + 1) / 2 - 3 / 8",
            "j * (j + 1) - l * (l + 1) - 3 / 4",
        ),
        (
            f"{CID}-19:fs-spin-orbit-splitting-symbolic",
            "(2 * l + 1) / 2",
            "2 * l + 1",
        ),
    ],
)
def test_statistical_quantum_physics_symbolic_items_grade(
    qid: str, equivalent_expr: str, wrong_expr: str
):
    item = BANK[qid]
    key_expr = item["solution_spec"]["expression"]
    assert grade(item, AttemptRequest(response=key_expr)).correct, qid
    assert grade(item, AttemptRequest(response=equivalent_expr)).correct, qid
    wrong_result = grade(item, AttemptRequest(response=wrong_expr))
    assert not wrong_result.correct and wrong_result.score == 0, qid


@pytest.mark.parametrize(
    "qid",
    [
        f"{CID}-8:square-well-energy-graph",
        f"{CID}-6:fermi-dirac-occupancy-graph",
        f"{CID}-18:cg-l1s-probability-graph",
        f"{CID}-19:fs-fine-structure-graph",
    ],
)
def test_statistical_quantum_physics_graph_items_grade(qid: str):
    item = BANK[qid]
    pts = item["solution_spec"]["points"]
    correct = {
        **{f"{p['id']}_x": str(p["x"]) for p in pts},
        **{f"{p['id']}_y": str(p["y"]) for p in pts},
    }
    wrong = {
        **{f"{p['id']}_x": str(p["x"] + 1000) for p in pts},
        **{f"{p['id']}_y": str(p["y"] + 1000) for p in pts},
    }
    res_ok = grade(item, AttemptRequest(response=correct))
    assert res_ok.correct and res_ok.score == pytest.approx(item["points"]), qid
    res_bad = grade(item, AttemptRequest(response=wrong))
    assert not res_bad.correct and res_bad.score == 0, qid


def test_statistical_quantum_physics_cg_fine_structure_and_golden_rule_arithmetic():
    cg_high = math.sqrt(2.0 / 3.0)
    cg_low = math.sqrt(1.0 / 3.0)
    assert cg_high**2 + cg_low**2 == pytest.approx(1.0)
    assert cg_high * cg_low - cg_low * cg_high == pytest.approx(0.0)
    assert (4.0 * 0.5 + 2.0 * (-1.0)) == pytest.approx(0.0)
    assert BANK[f"{CID}-18:cg-l1s-half-probability"]["solution_spec"]["answer"] == pytest.approx(
        cg_high**2
    )
    assert BANK[f"{CID}-18:singlet-triplet-overlap"]["solution_spec"]["answer"] == pytest.approx(
        -3.0 / 4.0
    )
    assert BANK[f"{CID}-18:cg-lz-expectation"]["solution_spec"]["answer"] == pytest.approx(
        cg_low**2
    )
    assert BANK[f"{CID}-18:coupled-degeneracy-count"]["solution_spec"]["answer"] == pytest.approx(
        5.0 * 3.0
    )

    def fine_structure_ev(n: int, j: float, z: int = 1) -> float:
        return -(z**4 * ALPHA_FS**2 * RY_EV / n**3) * (
            1.0 / (j + 0.5) - 3.0 / (4.0 * n)
        )

    e32_uev = fine_structure_ev(2, 1.5) * 1e6
    e12_uev = fine_structure_ev(2, 0.5) * 1e6
    splitting_uev = (fine_structure_ev(2, 1.5) - fine_structure_ev(2, 0.5)) * 1e6
    assert BANK[f"{CID}-19:fs-hydrogenic-shift"]["solution_spec"]["answer"] == pytest.approx(
        e32_uev, abs=0.05
    )
    assert BANK[f"{CID}-19:fs-hydrogenic-splitting"]["solution_spec"]["answer"] == pytest.approx(
        splitting_uev, abs=0.2
    )
    assert splitting_uev == pytest.approx(
        (fine_structure_ev(2, 1.5, z=2) - fine_structure_ev(2, 0.5, z=2)) * 1e6 / 16.0, abs=0.2
    )
    assert -e12_uev == pytest.approx(56.603249061622606, abs=0.2)
    for n, j in ((3, 0.5), (3, 1.5), (3, 2.5)):
        expected_uev = abs(fine_structure_ev(n, j) * 1e6)
        assert expected_uev == pytest.approx(
            {0.5: 20.126, 1.5: 6.709, 2.5: 2.236}[j], abs=0.01
        )

    rate = (2.0 * math.pi / HBAR_EV_S) * (1.00e-8) ** 2 * 5.00e8
    assert BANK[f"{CID}-19:golden-rule-rate"]["solution_spec"]["answer"] == pytest.approx(
        rate / 1e8, abs=0.01
    )
    assert BANK[f"{CID}-19:golden-rule-lifetime"]["solution_spec"]["answer"] == pytest.approx(
        1e9 / rate, abs=0.01
    )
    assert (HBAR_EV_S * rate * 1e6) == pytest.approx(0.314159, abs=0.001)
    two_channel_rate = 3.20e8 + 1.60e8
    assert BANK[f"{CID}-19:golden-rule-branching-table"]["solution_spec"]["field_specs"][0][
        "answer"
    ] == pytest.approx(two_channel_rate / 1e8)
    assert BANK[f"{CID}-19:golden-rule-branching-table"]["solution_spec"]["field_specs"][1][
        "answer"
    ] == pytest.approx(1e9 / two_channel_rate, abs=0.01)

    e_j = 1.00 * E_J
    k = math.sqrt(2.0 * ME * e_j) / HBAR_J
    rho_per_ev = (2.0 * 1.00e-27 * ME * k / (2.0 * math.pi**2 * HBAR_J**2)) * E_J
    assert BANK[f"{CID}-19:dos-spin-degenerate"]["solution_spec"]["answer"] == pytest.approx(
        rho_per_ev, abs=0.02
    )

    reading_18 = (
        COURSE / "modules/16-addition-of-angular-momenta-clebsch-gordan.md"
    ).read_text(encoding="utf-8")
    reading_19 = (COURSE / "modules/17-fine-structure-fermi-golden-rule.md").read_text(
        encoding="utf-8"
    )
    assert "\\sqrt{\\frac{2}{3}}" in reading_18 and "2/3 \\approx 0.667" in reading_18
    assert "45.28" in reading_19 and "4.7729" in reading_19 and "2.095" in reading_19


def test_statistical_quantum_physics_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-10:barrier-tunneling-wkb-resonance-audit-structured",
            f"{CID}-14:density-matrix-entropy-carrier-audit-structured",
            f"{CID}-18:cg-coupling-audit-structured",
            f"{CID}-19:fs-golden-rule-audit-structured",
        ),
    )
