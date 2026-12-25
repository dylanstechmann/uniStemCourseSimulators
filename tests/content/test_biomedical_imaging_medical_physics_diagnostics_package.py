"""Biomedical Imaging Physics, Tomographic Reconstruction & Quantitative Diagnostics 0.2.0
package validation, provenance, CSV recalculations, symbolic/graph/variant grading,
and non-clinical/non-diagnostic phantom scope tests.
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
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import assert_symbolic_and_graph_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/biomedical-imaging-medical-physics-diagnostics"
CID = "biomedical-imaging-medical-physics-diagnostics"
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
    "bimp-mit-hst582j",
    "bimp-mit-22-51",
    "bimp-mit-20-309",
    "bimp-nibib-mri",
    "bimp-nibib-ct",
    "bimp-nibib-ultrasound",
    "bimp-nist-xray",
}

H_PLANCK = 6.62607015e-34
C0 = 2.99792458e8
KB = 1.380649e-23
HC_Q_NM = 1239.841984
GAMMA_BAR_KHZ_T = 42577.478518
MU_WATER_70 = 0.1950
BETA_CASE = (0.1950 * 16.0 - 2.880) / (16.0**2)


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eval_capstone_row(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    mu_ins = float(row["ct_mu_insert_cm_inv"])
    mu_w = float(row["ct_mu_water_cm_inv"])
    diam = float(row["ct_diameter_cm"])
    phi0 = float(row["ct_fluence_mm2"])
    area = float(row["ct_lesion_area_mm2"])
    contrast = float(row["ct_contrast_C"])
    hu_ins = 1000.0 * (mu_ins - mu_w) / mu_w
    trans_ct = math.exp(-mu_w * diam)
    snr_rose = contrast * math.sqrt(phi0 * trans_ct * area)

    t1 = float(row["mri_T1_ms"])
    tr = float(row["mri_TR_ms"])
    alpha = math.radians(float(row["mri_flip_deg"]))
    e1 = math.exp(-tr / t1)
    s_spgr = float(row["mri_S0"]) * (1.0 - e1) * math.sin(alpha) / (1.0 - e1 * math.cos(alpha))
    snr_mri = s_spgr / float(row["mri_sigma_noise"])
    fov_mm = 1000.0 / float(row["mri_dk_m_inv"])

    f0 = float(row["us_f0_MHz"])
    c_us = float(row["us_c_m_s"])
    n_cyc = float(row["us_N_cyc"])
    alpha0 = float(row["us_alpha0_dB_cm_MHz"])
    depth_cm = float(row["us_depth_cm"])
    us_ax_mm = n_cyc * c_us / (2.0 * f0 * 1e6) * 1e3
    us_loss_db = alpha0 * f0 * (2.0 * depth_cm)

    lam0 = float(row["oct_lambda0_nm"])
    dlam = float(row["oct_dlambda_nm"])
    n_ref = float(row["oct_n_ref"])
    px_dlam = float(row["oct_pixel_dlambda_nm"])
    oct_dz_um = (2.0 * math.log(2.0) / math.pi) * (lam0**2) / (n_ref * dlam) * 1e-3
    oct_zmax_mm = (lam0**2) / (4.0 * n_ref * px_dlam) * 1e-6
    roc_auc_pct = 50.0 * (1.0 + math.erf(float(row["iq_dprime"]) / 2.0))

    c_scan = float(row["cap_BOM_CU"]) / float(row["annual_scans"]) + float(row["var_CU_per_scan"])

    failed: set[str] = set()
    if snr_rose < 6.0 or abs(hu_ins - 120.0) > 15.0:
        failed.add("ct")
    if snr_mri < 20.0 or fov_mm < float(row["mri_phantom_diam_mm"]):
        failed.add("mri")
    if us_ax_mm > 0.500 or us_loss_db > float(row["us_dr_limit_dB"]):
        failed.add("ultrasound")
    if oct_dz_um > 6.00 or oct_zmax_mm < 2.00 or roc_auc_pct < 90.0:
        failed.add("oct_iq")
    if c_scan > float(row["core_benchmark_CU"]) or float(row["cap_BOM_CU"]) > 20000.0:
        failed.add("economics")

    return {
        "hu_ins": hu_ins,
        "trans_ct": trans_ct,
        "snr_rose": snr_rose,
        "s_spgr": s_spgr,
        "snr_mri": snr_mri,
        "fov_mm": fov_mm,
        "us_ax_mm": us_ax_mm,
        "us_loss_db": us_loss_db,
        "oct_dz_um": oct_dz_um,
        "oct_zmax_mm": oct_zmax_mm,
        "roc_auc_pct": roc_auc_pct,
        "c_scan": c_scan,
    }, failed


def calc(family: str, p: list[float]) -> float:
    if family == "exact":
        return float(p[0])
    if family == "beer_lambert_pct":
        mu, length = p
        return 100.0 * math.exp(-mu * length)
    if family == "hvl":
        return math.log(2.0) / p[0]
    if family == "hu":
        mu_t, mu_w = p
        return 1000.0 * (mu_t - mu_w) / mu_w
    if family == "duane_hunt_nm":
        return HC_Q_NM / p[0]
    if family == "two_bin_mu_eff":
        mu1, mu2, length = p
        return -math.log(0.5 * math.exp(-mu1 * length) + 0.5 * math.exp(-mu2 * length)) / length
    if family == "radon_disk":
        r_cm, mu, s_cm = p
        return 2.0 * mu * math.sqrt(r_cm**2 - s_cm**2)
    if family == "sinogram_s":
        x0, y0, theta_deg = p
        th = math.radians(theta_deg)
        return x0 * math.cos(th) + y0 * math.sin(th)
    if family == "nyquist_freq":
        return 1.0 / (2.0 * p[0])
    if family == "views_180":
        diam, fmax = p
        return (math.pi / 2.0) * diam * fmax
    if family == "hann_gain":
        f_ratio = p[0]
        return f_ratio * 0.5 * (1.0 + math.cos(math.pi * f_ratio))
    if family == "cupping_hu":
        mu_c, mu_e = p
        return 1000.0 * abs(mu_c - mu_e) / mu_e
    if family == "scatter_p":
        tp, spr = p
        return -math.log(tp * (1.0 + spr))
    if family == "partial_vol_hu":
        f1, hu1, f2, hu2 = p
        return f1 * hu1 + f2 * hu2
    if family == "art_x2":
        a1, a2, b, x1, x2, lam = p
        res = b - (a1 * x1 + a2 * x2)
        return x2 + lam * (res / (a1**2 + a2**2)) * a2
    if family == "poly_corr":
        pm, c2 = p
        return pm + c2 * (pm**2)
    if family == "larmor_khz":
        return GAMMA_BAR_KHZ_T * p[0]
    if family == "boltzmann_ppm":
        b0, temp = p
        return (H_PLANCK * GAMMA_BAR_KHZ_T * 1e3 * b0) / (2.0 * KB * temp) * 1e6
    if family == "tau_90_ms":
        b1_ut = p[0]
        return 1.0 / (4.0 * GAMMA_BAR_KHZ_T * 1e3 * (b1_ut * 1e-6)) * 1e3
    if family == "flip_rad":
        b1_ut, tau_ms = p
        return 2.0 * math.pi * GAMMA_BAR_KHZ_T * 1e3 * (b1_ut * 1e-6) * (tau_ms * 1e-3)
    if family == "off_res_hz":
        return GAMMA_BAR_KHZ_T * 1e3 * (p[0] * 1e-6)
    if family == "spin_echo":
        s0, t1, t2, tr, te = p
        return s0 * (1.0 - math.exp(-tr / t1)) * math.exp(-te / t2)
    if family == "ir_null":
        return p[0] * math.log(2.0)
    if family == "t2_star":
        t2, t2p = p
        return 1.0 / (1.0 / t2 + 1.0 / t2p)
    if family == "ernst_rad":
        tr, t1 = p
        return math.acos(math.exp(-tr / t1))
    if family == "spgr_sig":
        s0, tr, t1, flip_deg = p
        e1 = math.exp(-tr / t1)
        a = math.radians(flip_deg)
        return s0 * (1.0 - e1) * math.sin(a) / (1.0 - e1 * math.cos(a))
    if family == "spgr_ernst_sig":
        s0, tr, t1 = p
        e1 = math.exp(-tr / t1)
        return s0 * math.sqrt((1.0 - e1) / (1.0 + e1))
    if family == "slice_mm":
        df_khz, gz_mt_m = p
        return df_khz / (GAMMA_BAR_KHZ_T * (gz_mt_m * 1e-3)) * 1e3
    if family == "dk_inv_m":
        return 1.0 / p[0]
    if family == "dx_ro_mm":
        gx_mt_m, tro_ms = p
        wk = GAMMA_BAR_KHZ_T * 1e3 * (gx_mt_m * 1e-3) * (tro_ms * 1e-3)
        return 1000.0 / wk
    if family == "chem_shift_px":
        ppm, b0, bw_px = p
        return (ppm * 1e-6 * GAMMA_BAR_KHZ_T * 1e3 * b0) / bw_px
    if family == "sense_snr":
        snr1, r_acc, g_fac = p
        return snr1 / (g_fac * math.sqrt(r_acc))
    if family == "infer_g":
        snr1, snr_r, r_acc = p
        return snr1 / (snr_r * math.sqrt(r_acc))
    if family == "us_z_mrayl":
        rho, c_s = p
        return rho * c_s / 1e6
    if family == "us_refl_pct":
        z1, z2 = p
        return 100.0 * ((z2 - z1) / (z2 + z1)) ** 2
    if family == "us_trans_pct":
        z1, z2 = p
        return 100.0 * (4.0 * z1 * z2) / ((z1 + z2) ** 2)
    if family == "us_match_z":
        return math.sqrt(p[0] * p[1])
    if family == "us_loss_db":
        alpha0, f_mhz, depth_cm = p
        return alpha0 * f_mhz * (2.0 * depth_cm)
    if family == "us_ax_mm":
        n_cyc, c_s, f_mhz = p
        return n_cyc * c_s / (2.0 * f_mhz * 1e6) * 1e3
    if family == "us_lat_mm":
        c_s, f_mhz, f_depth, d_ap = p
        return (c_s / (f_mhz * 1e6)) * (f_depth / d_ap) * 1e3
    if family == "prf_khz":
        c_s, d_m = p
        return c_s / (2.0 * d_m) / 1e3
    if family == "doppler_khz":
        f_mhz, v_m_s, theta_deg, c_s = p
        return (2.0 * (f_mhz * 1e6) * v_m_s * math.cos(math.radians(theta_deg)) / c_s) / 1e3
    if family == "steering_us":
        pitch_mm, theta_deg, c_s = p
        return ((pitch_mm * 1e-3) * math.sin(math.radians(theta_deg)) / c_s) * 1e6
    if family == "pet_rand_cps":
        tau_ns, s1, s2 = p
        return 2.0 * (tau_ns * 1e-9) * s1 * s2
    if family == "pet_tof_mm":
        dt_ps = p[0]
        return C0 * (dt_ps * 1e-12) / 2.0 * 1e3
    if family == "pet_necr":
        t_r, s_r, r_r = p
        return (t_r**2) / (t_r + s_r + r_r)
    if family == "oct_dz_um":
        lam_nm, dlam_nm, n_ref = p
        return (2.0 * math.log(2.0) / math.pi) * (lam_nm**2) / (n_ref * dlam_nm) * 1e-3
    if family == "oct_zmax_mm":
        lam_nm, px_dlam_nm, n_ref = p
        return (lam_nm**2) / (4.0 * n_ref * px_dlam_nm) * 1e-6
    if family == "oct_rolloff_pct":
        z_frac = p[0]
        arg = math.pi * z_frac / 2.0
        return 100.0 * (math.sin(arg) / arg) ** 2
    if family == "fdoct_gain_db":
        return 10.0 * math.log10(p[0] / 2.0)
    if family == "mtf50_mm_inv":
        return math.sqrt(math.log(2.0) / 2.0) / (math.pi * p[0])
    if family == "rose_snr":
        contrast, fluence, area = p
        return contrast * math.sqrt(fluence * area)
    if family == "roc_auc_pct":
        return 50.0 * (1.0 + math.erf(p[0] / 2.0))
    if family == "halbach_mt":
        eta, br, ri, ro = p
        return eta * br * math.log(ro / ri) * 1000.0
    if family == "microct_penumbra_um":
        df_um, sod, sdd = p
        mag = sdd / sod
        return df_um * (mag - 1.0) / mag
    if family == "case_m2":
        chord = p[0]
        return 0.1950 * chord - BETA_CASE * (chord**2)
    if family == "case_snr":
        chord, sig = p
        return abs(0.1800 * chord - calc("case_m2", [chord])) / sig
    raise AssertionError(f"Unknown calc family: {family}")


REH_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
CAND_MAP = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
M_R1, _ = eval_capstone_row(REH_MAP["R_IMG_1"])
M_R2, _ = eval_capstone_row(REH_MAP["R_IMG_2"])
M_P2, _ = eval_capstone_row(CAND_MAP["P_IMG_2"])

NUM_CASES = [
    (f"{CID}-1:beer-lambert-transmission", "beer_lambert_pct", [0.1950, 10.0]),
    (f"{CID}-1:hvl-thickness", "hvl", [0.2250]),
    (f"{CID}-1:hounsfield-unit-ptfe", "hu", [0.3705, 0.1950]),
    (f"{CID}-1:duane-hunt-cutoff", "duane_hunt_nm", [80000.0]),
    (f"{CID}-2:radon-disk-center-projection", "radon_disk", [4.00, 0.220, 2.40]),
    (f"{CID}-2:sinogram-offset-locus", "sinogram_s", [3.00, 4.00, 60.0]),
    (f"{CID}-2:detector-nyquist-frequency", "nyquist_freq", [0.500]),
    (f"{CID}-2:angular-view-sampling", "views_180", [200.0, 0.800]),
    (f"{CID}-3:cupping-hu-drop", "cupping_hu", [0.1872, 0.1950]),
    (f"{CID}-3:scatter-line-integral-bias", "scatter_p", [0.100, 0.250]),
    (f"{CID}-3:partial-volume-hu", "partial_vol_hu", [0.35, 900.0, 0.65, 0.0]),
    (f"{CID}-3:art-kaczmarz-update", "art_x2", [1.0, 2.0, 1.00, 0.10, 0.10, 0.80]),
    (f"{CID}-4:larmor-frequency-halbach", "larmor_khz", [0.0500]),
    (f"{CID}-4:boltzmann-spin-excess", "boltzmann_ppm", [1.50, 300.0]),
    (f"{CID}-4:rf-90-pulse-duration", "tau_90_ms", [10.0]),
    (f"{CID}-4:rotating-frame-flip-angle", "flip_rad", [5.00, 0.400]),
    (f"{CID}-5:spin-echo-signal", "spin_echo", [100.0, 800.0, 80.0, 800.0, 40.0]),
    (f"{CID}-5:inversion-recovery-null", "ir_null", [600.0]),
    (f"{CID}-5:t2star-inhomogeneity", "t2_star", [100.0, 25.0]),
    (f"{CID}-5:spgr-ernst-angle", "ernst_rad", [50.0, 250.0]),
    (f"{CID}-6:slice-thickness-gradient", "slice_mm", [2.00, 10.0]),
    (f"{CID}-6:kspace-step-fov", "dk_inv_m", [0.200]),
    (f"{CID}-6:readout-spatial-resolution", "dx_ro_mm", [12.0, 4.00]),
    (f"{CID}-6:scan-time-2d-cartesian", "exact", [0.500 * 192.0 * 2.0]),
    (f"{CID}-7:snr-voxel-resolution-tradeoff", "exact", [60.0 * 0.5 / math.sqrt(2.0)]),
    (f"{CID}-7:averages-to-recover-snr", "exact", [64.0]),
    (f"{CID}-7:parallel-imaging-snr", "sense_snr", [48.0, 3.0, 1.25]),
    (f"{CID}-7:lowfield-coil-noise-scaling", "exact", [2.0**1.75]),
    (f"{CID}-8:acoustic-impedance-agar", "us_z_mrayl", [1040.0, 1540.0]),
    (f"{CID}-8:normal-intensity-reflection", "us_refl_pct", [1.60, 3.20]),
    (f"{CID}-8:quarter-wave-matching-layer", "us_match_z", [30.0, 1.50]),
    (f"{CID}-8:two-way-attenuation-db", "us_loss_db", [0.50, 5.00, 6.00]),
    (f"{CID}-9:axial-resolution-pulse", "us_ax_mm", [3.0, 1540.0, 5.00]),
    (f"{CID}-9:lateral-resolution-fnumber", "us_lat_mm", [1540.0, 5.00, 45.0, 15.0]),
    (f"{CID}-9:prf-max-range", "prf_khz", [1540.0, 0.154]),
    (f"{CID}-9:doppler-frequency-shift", "doppler_khz", [4.00, 0.500, 60.0, 1540.0]),
    (f"{CID}-10:pet-total-chord-attenuation", "beer_lambert_pct", [0.0960, 20.0]),
    (f"{CID}-10:pet-random-coincidence-rate", "pet_rand_cps", [4.00, 2.0e5, 2.5e5]),
    (f"{CID}-10:pet-tof-localization", "pet_tof_mm", [300.0]),
    (f"{CID}-10:pet-necr-phantom", "pet_necr", [60.0, 20.0, 20.0]),
    (f"{CID}-11:oct-axial-resolution", "oct_dz_um", [840.0, 50.0, 1.40]),
    (f"{CID}-11:sdoct-max-imaging-depth", "oct_zmax_mm", [840.0, 0.0500, 1.40]),
    (f"{CID}-11:oct-optical-vs-physical-depth", "exact", [1.48 * 250.0]),
    (f"{CID}-11:sdoct-sinc-rolloff", "oct_rolloff_pct", [0.50]),
    (f"{CID}-12:gaussian-psf-mtf50", "mtf50_mm_inv", [0.250]),
    (f"{CID}-12:rose-criterion-snr", "rose_snr", [0.050, 10000.0, 4.00]),
    (f"{CID}-12:dqe-spatial-frequency", "exact", [100.0 * 2600.0 / 4000.0]),
    (f"{CID}-12:roc-auc-from-dprime", "roc_auc_pct", [2.00]),
    (f"{CID}-13:lab-ct-c4-hu-pred", "hu", [0.2574, 0.1950]),
    (f"{CID}-13:lab-mri-r4-spgr-pred", "spgr_sig", [100.0, 50.0, 250.0, 45.0]),
    (f"{CID}-14:halbach-dipole-field", "halbach_mt", [0.80, 1.25, 0.100, 0.130]),
    (f"{CID}-14:microct-geometric-magnification", "microct_penumbra_um", [40.0, 120.0, 480.0]),
    (f"{CID}-15:capstone-rimg1-rose-snr", "exact", [M_R1["snr_rose"]]),
    (f"{CID}-15:capstone-rimg2-us-loss", "exact", [M_R2["us_loss_db"]]),
    (f"{CID}-16:synthesis-ct-thick-phantom-snr", "rose_snr", [0.050, 120000.0 * math.exp(-0.1950 * 20.0), 4.00]),
    (f"{CID}-16:synthesis-mri-parallel-snr", "sense_snr", [M_R1["snr_mri"], 2.0, 1.15]),
    (f"{CID}-17:case-m2-thick-chord", "case_m2", [24.0]),
    (f"{CID}-17:case-m2-near-crossover", "case_m2", [14.0]),
]

VARIANT_CASES = [
    (f"{CID}-1:beer-lambert-transmission", "q-02", "beer_lambert_pct", [0.1950, 15.0]),
    (f"{CID}-2:radon-disk-center-projection", "q-02", "radon_disk", [5.00, 0.200, 3.00]),
    (f"{CID}-3:cupping-hu-drop", "q-02", "cupping_hu", [0.1833, 0.1950]),
    (f"{CID}-4:larmor-frequency-halbach", "q-02", "larmor_khz", [0.500]),
    (f"{CID}-5:spin-echo-signal", "q-02", "spin_echo", [100.0, 800.0, 80.0, 1600.0, 80.0]),
    (f"{CID}-6:slice-thickness-gradient", "q-02", "slice_mm", [2.00, 20.0]),
    (f"{CID}-7:snr-voxel-resolution-tradeoff", "q-02", "exact", [60.0 * 0.5 * math.sqrt(4.0)]),
    (f"{CID}-8:acoustic-impedance-agar", "q-02", "us_z_mrayl", [1180.0, 2700.0]),
    (f"{CID}-9:axial-resolution-pulse", "q-02", "us_ax_mm", [2.0, 1540.0, 10.0]),
    (f"{CID}-10:pet-total-chord-attenuation", "q-02", "beer_lambert_pct", [0.0960, 15.0]),
    (f"{CID}-11:oct-axial-resolution", "q-02", "oct_dz_um", [1310.0, 100.0, 1.38]),
    (f"{CID}-12:gaussian-psf-mtf50", "q-02", "mtf50_mm_inv", [0.400]),
    (f"{CID}-13:lab-ct-c4-hu-pred", "q-02", "hu", [0.2925, 0.1950]),
    (f"{CID}-14:halbach-dipole-field", "q-02", "halbach_mt", [0.75, 1.20, 0.120, 0.144]),
    (f"{CID}-15:capstone-rimg1-rose-snr", "q-02", "exact", [M_P2["snr_rose"]]),
    (f"{CID}-16:synthesis-ct-thick-phantom-snr", "q-02", "rose_snr", [0.050, 120000.0 * math.exp(-0.1950 * 12.0), 4.00]),
    (f"{CID}-17:case-m2-thick-chord", "q-02", "case_m2", [22.0]),
]

DI_CASES = [
    (f"{CID}-1:polyenergetic-two-bin-audit", "effective_mu_cm_inv", "two_bin_mu_eff", [0.268, 0.184, 10.0]),
    (f"{CID}-2:fbp-window-noise-audit", "hann_gain_05fc", "hann_gain", [0.50]),
    (f"{CID}-3:beam-hardening-poly-audit", "corrected_integral", "poly_corr", [2.00, 0.0450]),
    (f"{CID}-4:bloch-off-resonance-audit", "off_res_freq_hz", "off_res_hz", [2.00]),
    (f"{CID}-5:spgr-steady-state-audit", "spgr_ernst_signal", "spgr_ernst_sig", [100.0, 50.0, 250.0]),
    (f"{CID}-6:nyquist-readout-bw-audit", "chem_shift_pixels", "chem_shift_px", [3.50, 1.50, 220.0]),
    (f"{CID}-7:parallel-gfactor-audit", "inferred_g_factor", "infer_g", [80.0, 25.0, 4.0]),
    (f"{CID}-8:air-gap-reflection-audit", "air_transmitted_pct", "us_trans_pct", [1.60, 0.00040]),
    (f"{CID}-9:phased-array-steering-audit", "inter_element_delay_us", "steering_us", [0.250, 30.0, 1540.0]),
    (f"{CID}-10:pet-noncollinearity-audit", "noncollinearity_fwhm_mm", "exact", [0.0022 * 800.0]),
    (f"{CID}-11:oct-fdoct-snr-gain-audit", "fdoct_gain_db", "fdoct_gain_db", [1024.0]),
    (f"{CID}-12:cascaded-mtf-audit", "system_mtf_pct", "exact", [100.0 * 0.80 * 0.70 * 0.90]),
    (f"{CID}-13:lab-us-u4-u6-audit", "u4_loss_db", "us_loss_db", [0.50, 6.50, 5.00]),
    (f"{CID}-14:open-hardware-breakeven-audit", "breakeven_scans", "exact", [12000.0 / (75.0 - 15.0)]),
    (f"{CID}-15:capstone-pimg2-roc-audit", "pimg2_roc_auc_pct", "exact", [M_P2["roc_auc_pct"]]),
    (f"{CID}-16:synthesis-us-freq-tradeoff-audit", "us_ax_res_hi_f_mm", "us_ax_mm", [3.0, 1540.0, 6.25]),
    (f"{CID}-17:case-probe-discrimination-snr", "snr_thick_chord", "case_snr", [24.0, 0.015]),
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


def test_package_structure_sources_objectives_and_non_clinical_scope():
    assert MANIFEST["id"] == CID
    assert (
        MANIFEST["title"]
        == "Biomedical Imaging Physics, Tomographic Reconstruction & Quantitative Diagnostics"
    )
    assert MANIFEST["domain"] == "Biomedical engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "physics-em",
        "signals-and-systems",
        "differential-equations",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "optics-photonics-microscopy",
        "radiation-detection-measurement",
        "biophysics",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 51
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14

    all_files = sorted(p for p in COURSE.rglob("*") if p.is_file())
    assert len(all_files) == 30

    syllabus_text = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.2.0." in syllabus_text
    for prereq_id in (
        "physics-em",
        "signals-and-systems",
        "differential-equations",
        "optics-photonics-microscopy",
        "radiation-detection-measurement",
        "biophysics",
    ):
        assert f"`{prereq_id}`" in syllabus_text, prereq_id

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
        if (
            lesson["reading"].startswith("assignments/")
            and "capstone project guide:" in lesson["title"].lower()
        ):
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
    assert guides[0]["reading"] == "assignments/capstone-imaging-phantom-audit-guide.md"
    week13 = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert guides[0]["id"] in week13["lesson_ids"]

    # Registered learner_resources cover all 5 synthetic CSVs
    assert set(MANIFEST["learner_resources"]) == {
        "labs/ct-hounsfield-phantom-synthetic.csv",
        "labs/mri-spgr-t1-phantom-synthetic.csv",
        "labs/ultrasound-impedance-attenuation-synthetic.csv",
        "assignments/capstone-rehearsal.csv",
        "assignments/capstone-candidates.csv",
    }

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

    # Units, distractors, and tight complement-scaled < 100.0 % guards on numeric AND DI fields
    near_100_checked = 0
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        elif q["type"] == "numeric":
            spec = q["solution_spec"]
            parse_unit(spec["unit"])
            if spec["unit"] == "%" and spec["answer"] > 90.0:
                near_100_checked += 1
                assert spec["answer"] + spec["tolerance"] < 100.0, q["id"]
                resolved_base = resolve_variant(q, "base") if "randomization" in q else q
                assert not grade(resolved_base, AttemptRequest(response="100 %")).correct, q["id"]
            for v in q.get("randomization", {}).get("variants", []):
                vspec = v["solution_spec"]
                parse_unit(vspec["unit"])
                if vspec["unit"] == "%" and vspec["answer"] > 90.0:
                    near_100_checked += 1
                    assert vspec["answer"] + vspec["tolerance"] < 100.0, (q["id"], v["id"])
                    resolved_v = resolve_variant(q, v["id"])
                    assert not grade(resolved_v, AttemptRequest(response="100 %")).correct, (
                        q["id"],
                        v["id"],
                    )
        elif q["type"] == "data_interpretation":
            for f in q["solution_spec"]["field_specs"]:
                if f["type"] == "numeric":
                    parse_unit(f["unit"])
                    if f["unit"] == "%" and f["answer"] > 90.0:
                        near_100_checked += 1
                        assert f["answer"] + f["tolerance"] < 100.0, (q["id"], f["id"])
                        resp_100 = {
                            other["id"]: ("100 %" if other["id"] == f["id"] else str(other["answer"]))
                            for other in q["solution_spec"]["field_specs"]
                        }
                        assert not grade(q, AttemptRequest(response=resp_100)).correct, (
                            q["id"],
                            f["id"],
                        )
    assert near_100_checked >= 2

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

    # Source provenance: ONLY the 7 vetted link-only bimp-* IDs and all 7 used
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
    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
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

    # Non-clinical/non-diagnostic disclaimers & hobby/AI-assisted framing
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus_text
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-imaging-phantom-audit-guide.md").read_text(
            encoding="utf-8"
        )
        + "\n"
        + (
            COURSE / "modules/16-case-analysis-reconstruction-identifiability-drift-and-scope.md"
        ).read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "non-clinical",
        "non-diagnostic",
        "synthetic-original",
        "phantom",
        "fda 510(k)",
        "human imaging",
        "patient",
        "radiological",
        "hobby",
        "ai assistance",
    ):
        assert term in scope_text, term

    # Zero raw E-notation, zero long float artifacts, zero CRLF, zero ](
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
    assert not grade(
        item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))
    ).correct, qid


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
        symbolic_cases=[
            (
                f"{CID}-1:symbolic-hounsfield-unit",
                "1000 * mu_t / mu_w - 1000",
                "1000 * (mu_t + mu_w) / mu_w",
            ),
            (
                f"{CID}-8:symbolic-ultrasound-reflection",
                "(Z1 - Z2)^2 / (Z1 + Z2)^2",
                "(Z2 - Z1) / (Z2 + Z1)",
            ),
        ],
        graph_qids=[
            f"{CID}-5:graph-t2-spin-echo-decay",
            f"{CID}-12:graph-rose-snr-diameter",
        ],
    )


def test_virtual_lab_csvs_recalculate_and_preserve_missing_and_breakdown_rows():
    # 1. CT Hounsfield phantom CSV
    ct = {r["run_id"]: r for r in load_csv("labs/ct-hounsfield-phantom-synthetic.csv")}
    assert len(ct) == 6
    assert all(r["data_status"] == "synthetic-original" for r in ct.values())
    assert ct["C4"]["transmission_ratio"] == "" and ct["C4"]["measured_HU"] == ""
    for rid in ("C1", "C2", "C3", "C5"):
        row = ct[rid]
        mu = float(row["mu_true_cm_inv"])
        length = float(row["thickness_cm"])
        assert float(row["transmission_ratio"]) == pytest.approx(math.exp(-mu * length), abs=1e-4)
        assert float(row["measured_HU"]) == pytest.approx(calc("hu", [mu, MU_WATER_70]), abs=0.2)
    c6_ideal_hu = calc("hu", [float(ct["C6"]["mu_true_cm_inv"]), MU_WATER_70])
    assert float(ct["C6"]["measured_HU"]) == pytest.approx(1780.0, abs=0.1)
    assert float(ct["C6"]["measured_HU"]) < c6_ideal_hu - 400.0

    # 2. MRI SPGR T1 phantom CSV
    mri = {r["run_id"]: r for r in load_csv("labs/mri-spgr-t1-phantom-synthetic.csv")}
    assert len(mri) == 6
    assert all(r["data_status"] == "synthetic-original" for r in mri.values())
    assert (
        mri["R4"]["signal_au"] == ""
        and mri["R4"]["y_S_over_sin"] == ""
        and mri["R4"]["x_S_over_tan"] == ""
    )
    for rid in ("R1", "R2", "R3", "R5"):
        row = mri[rid]
        deg = float(row["flip_deg"])
        sig_model = calc("spgr_sig", [100.0, 50.0, 250.0, deg])
        sa = math.sin(math.radians(deg))
        ta = math.tan(math.radians(deg))
        assert float(row["signal_au"]) == pytest.approx(sig_model, abs=1e-3), rid
        assert float(row["y_S_over_sin"]) == pytest.approx(sig_model / sa, abs=1e-3), rid
        assert float(row["x_S_over_tan"]) == pytest.approx(sig_model / ta, abs=1e-3), rid
    r6_ideal = calc("spgr_sig", [100.0, 50.0, 250.0, float(mri["R6"]["flip_deg"])])
    assert float(mri["R6"]["signal_au"]) == pytest.approx(26.50, abs=1e-3)
    assert float(mri["R6"]["signal_au"]) > r6_ideal + 5.0

    # 3. Ultrasound impedance & two-way attenuation CSV
    us = {r["run_id"]: r for r in load_csv("labs/ultrasound-impedance-attenuation-synthetic.csv")}
    assert len(us) == 6
    assert all(r["data_status"] == "synthetic-original" for r in us.values())
    assert us["U4"]["two_way_loss_dB"] == ""
    for rid in ("U1", "U2", "U3", "U5"):
        row = us[rid]
        loss_model = calc("us_loss_db", [0.50, float(row["freq_MHz"]), float(row["depth_cm"])])
        assert float(row["two_way_loss_dB"]) == pytest.approx(loss_model, abs=0.05), rid
    u6_lin = calc("us_loss_db", [0.50, float(us["U6"]["freq_MHz"]), float(us["U6"]["depth_cm"])])
    assert float(us["U6"]["two_way_loss_dB"]) == pytest.approx(54.0, abs=0.1)
    assert float(us["U6"]["two_way_loss_dB"]) < u6_lin - 15.0


def test_capstone_rehearsal_and_candidates_match_worked_example():
    assert set(REH_MAP) == {"R_IMG_1", "R_IMG_2"}
    assert all(r["data_status"] == "synthetic-original" for r in REH_MAP.values())
    m1, f1 = eval_capstone_row(REH_MAP["R_IMG_1"])
    assert f1 == set()
    assert m1["hu_ins"] == pytest.approx(120.0, abs=0.1)
    assert m1["snr_rose"] == pytest.approx(7.28, abs=0.02)
    assert m1["snr_mri"] == pytest.approx(31.57, abs=0.02)
    assert m1["fov_mm"] == pytest.approx(200.0, abs=0.1)
    assert m1["us_ax_mm"] == pytest.approx(0.4620, abs=1e-4)
    assert m1["us_loss_db"] == pytest.approx(30.0, abs=0.1)
    assert m1["oct_dz_um"] == pytest.approx(4.45, abs=0.02)
    assert m1["oct_zmax_mm"] == pytest.approx(2.52, abs=0.02)
    assert m1["roc_auc_pct"] == pytest.approx(93.12, abs=0.02)
    assert m1["c_scan"] == pytest.approx(55.00, abs=0.02)

    m2, f2 = eval_capstone_row(REH_MAP["R_IMG_2"])
    assert f2 == {"mri", "ultrasound", "economics"}
    assert m2["fov_mm"] == pytest.approx(125.0, abs=0.1)
    assert m2["us_loss_db"] == pytest.approx(60.0, abs=0.1)
    assert m2["c_scan"] == pytest.approx(100.00, abs=0.02)

    assert set(CAND_MAP) == {"P_IMG_1", "P_IMG_2", "P_IMG_3", "P_IMG_4"}
    assert all(r["data_status"] == "synthetic-original" for r in CAND_MAP.values())
    expected_fails = {
        "P_IMG_1": {"ct", "economics"},
        "P_IMG_2": set(),
        "P_IMG_3": {"ultrasound", "oct_iq"},
        "P_IMG_4": {"mri", "oct_iq", "economics"},
    }
    for cid, exp in expected_fails.items():
        metrics, failed = eval_capstone_row(CAND_MAP[cid])
        assert failed == exp, (cid, failed, metrics)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "120.0",
        "7.28",
        "31.57",
        "200.0",
        "0.4620",
        "30.0",
        "4.45",
        "2.52",
        "93.12",
        "55.00",
        "125.0",
        "60.0",
        "100.00",
        "7.86",
        "35.08",
        "94.01",
        "52.57",
        "95.00",
    ):
        assert token in worked, token
