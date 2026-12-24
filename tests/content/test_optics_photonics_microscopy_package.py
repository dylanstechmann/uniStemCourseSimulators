"""Optics, Photonics & Scientific Microscopy 0.2.0 package validation, provenance, CSV checks, and independent recalculations."""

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

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/optics-photonics-microscopy"
CID = "optics-photonics-microscopy"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]
}

HC_EV_NM = 1239.841984
K_B_T_300 = 4.1419464e-21


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "snell":
        n1, n2, th1 = p
        return math.asin((n1 / n2) * math.sin(th1))
    if family == "tir":
        n1, n2 = p
        return math.asin(n2 / n1)
    if family == "doublet_efl":
        f1, f2, d = p
        return 1.0 / (1.0 / f1 + 1.0 / f2 - d / (f1 * f2))
    if family == "doublet_bfl":
        f1, f2, d = p
        return (1.0 - d / f1) / (1.0 / f1 + 1.0 / f2 - d / (f1 * f2))
    if family == "slab_shift":
        t, n = p
        return t * (1.0 - 1.0 / n)
    if family == "thin_lens_si":
        f, so = p
        return (so * f) / (so - f)
    if family == "long_mag":
        f, so = p
        si = (so * f) / (so - f)
        return (si / so) ** 2
    if family == "thick_lens_f":
        n, r1, r2, d = p
        return 1.0 / ((n - 1.0) * (1.0 / r1 - 1.0 / r2 + (n - 1.0) * d / (n * r1 * r2)))
    if family == "thick_lens_h2":
        n, r1, r2, d = p
        f = calc("thick_lens_f", p)
        return -f * (n - 1.0) * d / (n * r1)
    if family == "achromat_f1":
        ftot, v1, v2 = p
        phi1 = (1.0 / ftot) * v1 / (v1 - v2)
        return 1.0 / phi1
    if family == "visibility":
        i1, i2 = p
        return 2.0 * math.sqrt(i1 * i2) / (i1 + i2)
    if family == "michelson_dl_um":
        m, lam_nm = p
        return (m * lam_nm / 2.0) / 1000.0
    if family == "coherence_um":
        lam, dlam = p
        return (lam ** 2 / dlam) / 1000.0
    if family == "fp_finesse":
        r = p[0]
        return math.pi * math.sqrt(r) / (1.0 - r)
    if family == "fp_fsr_nm":
        lam_nm, n, d_mm = p
        return (lam_nm ** 2) / (2.0 * n * d_mm * 1e6)
    if family == "fresnel_num":
        a_um, lam_nm, z_m = p
        return (a_um * 1e-6) ** 2 / (lam_nm * 1e-9 * z_m)
    if family == "slit_width_mm":
        a_mm, lam_nm, z_m = p
        return (2.0 * lam_nm * 1e-9 * z_m / (a_mm * 1e-3)) * 1000.0
    if family == "airy_um":
        d_mm, f_mm, lam_nm = p
        return (1.22 * lam_nm * 1e-9 * (f_mm * 1e-3) / (d_mm * 1e-3)) * 1e6
    if family == "zone_f1_mm":
        r1_mm, lam_nm = p
        return ((r1_mm * 1e-3) ** 2 / (lam_nm * 1e-9)) * 1000.0
    if family == "slit_zero_rad":
        lam_nm, a_um = p
        return (lam_nm * 1e-9) / (a_um * 1e-6)
    if family == "rayleigh_nm":
        lam_nm, na = p
        return 0.61 * lam_nm / na
    if family == "axial_nm":
        n, lam_nm, na = p
        return 2.0 * n * lam_nm / (na ** 2)
    if family == "nyq_mag":
        na, pcam_nm, lam_nm = p
        return 4.0 * na * pcam_nm / lam_nm
    if family == "abbe_fc_per_mm":
        na, lam_nm = p
        return 2.0 * na / (lam_nm * 1e-6)
    if family == "pixel_obj_nm":
        pcam_nm, mag = p
        return pcam_nm / mag
    if family == "rayleigh_range_mm":
        w0_mm, lam_nm = p
        return (math.pi * (w0_mm * 1e-3) ** 2 / (lam_nm * 1e-9)) * 1000.0
    if family == "focused_waist_um":
        w1_mm, f_mm, lam_nm = p
        return (lam_nm * 1e-9 * (f_mm * 1e-3) / (math.pi * w1_mm * 1e-3)) * 1e6
    if family == "peak_irrad_wcm2":
        p_w, w0_um = p
        return 2.0 * p_w / (math.pi * (w0_um * 1e-4) ** 2)
    if family == "gauss_wz_um":
        w0_um, z_over_zr = p
        return w0_um * math.sqrt(1.0 + z_over_zr ** 2)
    if family == "gauss_div_m2":
        m2, lam_nm, w0_um = p
        return m2 * (lam_nm * 1e-9) / (math.pi * w0_um * 1e-6)
    if family == "malus_three":
        i0, deg = p
        r = math.radians(deg)
        return i0 * (math.cos(r) ** 2) * (math.cos(math.pi / 2.0 - r) ** 2)
    if family == "brewster":
        n1, n2 = p
        return math.atan(n2 / n1)
    if family == "normal_refl_pct":
        n1, n2 = p
        return 100.0 * ((n2 - n1) / (n2 + n1)) ** 2
    if family == "qwp_um":
        lam_nm, dn = p
        return (lam_nm / (4.0 * dn)) / 1000.0
    if family == "const":
        return float(p[0])
    if family == "stokes_ev":
        lex, lem = p
        return HC_EV_NM * (1.0 / lex - 1.0 / lem)
    if family == "qy_pct":
        kr, knr = p
        return 100.0 * kr / (kr + knr)
    if family == "od_leak":
        n0, od1, od2 = p
        return n0 * (10.0 ** (-(od1 + od2)))
    if family == "unmix_x1":
        y1, y2, b12, b21 = p
        return (y1 - b21 * y2) / (1.0 - b12 * b21)
    if family == "unmix_x2":
        y1, y2, b12, b21 = p
        return (y2 - b12 * y1) / (1.0 - b12 * b21)
    if family == "unmix_over_pct":
        y1, y2, b12, b21 = p
        x2 = calc("unmix_x2", p)
        return 100.0 * (y2 - x2) / x2
    if family == "bright_ratio":
        ea, pa, eb, pb = p
        return (eb * pb) / (ea * pa)
    if family == "circ_mtf":
        nu = p[0]
        return (2.0 / math.pi) * (math.acos(nu) - nu * math.sqrt(1.0 - nu * nu))
    if family == "pix_mtf":
        w, f = p
        x = math.pi * w * f
        return abs(math.sin(x) / x)
    if family == "cascade_contrast":
        cin, m1, m2 = p
        return cin * m1 * m2
    if family == "kohler_res_nm":
        lam, na_o, na_c = p
        return lam / (na_o + na_c)
    if family == "sys_mtf":
        nu, w, f = p
        return calc("circ_mtf", [nu]) * calc("pix_mtf", [w, f])
    if family == "responsivity":
        eta, lam_nm = p
        return eta * lam_nm / HC_EV_NM
    if family == "scmos_snr":
        s, b, d, t, rn = p
        return s / math.sqrt(s + b + d * t + rn ** 2)
    if family == "emccd_snr":
        s, b, fn2, rn, g = p
        return s / math.sqrt(fn2 * (s + b) + (rn / g) ** 2)
    if family == "dr_ratio":
        fw, rn = p
        return fw / rn
    if family == "grating_angle":
        m, lam_nm, g_mm = p
        return math.asin(m * (lam_nm * 1e-9) * (g_mm * 1e3))
    if family == "plate_factor":
        g_mm, lam_nm, m, f_mm = p
        d_nm = 1e6 / g_mm
        th = calc("grating_angle", [m, lam_nm, g_mm])
        return d_nm * math.cos(th) / (m * f_mm)
    if family == "grating_dlam_nm":
        lam_nm, m, w_mm, g_mm = p
        return lam_nm / (m * w_mm * g_mm)
    if family == "slit_bp_nm":
        p_nm_mm, ws_um = p
        return p_nm_mm * (ws_um * 1e-3)
    if family == "confocal_pin_um":
        mpin, lam_nm, na = p
        return (mpin * 1.22 * lam_nm / na) / 1000.0
    if family == "confocal_z_nm":
        n, lam_nm, na = p
        return 1.4 * n * lam_nm / (na ** 2)
    if family == "spim_fov_um":
        n, w0_um, lam_um = p
        return 2.0 * math.pi * n * (w0_um ** 2) / lam_um
    if family == "twophoton_gain":
        frep, taup = p
        return 1.0 / (frep * taup)
    if family == "trap_kappa":
        eta, a_um, fc = p
        return 12.0 * (math.pi ** 2) * eta * (a_um * 1e-6) * fc
    if family == "trap_xrms_nm":
        kappa = p[0]
        return math.sqrt(K_B_T_300 / kappa) * 1e9
    if family == "drag_defl_nm":
        eta, a_um, v_um_s, kappa = p
        return (6.0 * math.pi * eta * (a_um * 1e-6) * (v_um_s * 1e-6) / kappa) * 1e9
    if family == "compact_pix_nm":
        m_rated, f_ref, f_tube, pcam_nm = p
        return pcam_nm / (m_rated * f_tube / f_ref)
    if family == "flexure_step_nm":
        p_mm, n_rev, r_lev = p
        return (p_mm / (n_rev * r_lev)) * 1e6
    if family == "flatfield_adu":
        raw, dark, flat, mean_net = p
        return ((raw - dark) / (flat - dark)) * mean_net
    if family == "lin_cal":
        p1, l1, p2, l2, px = p
        b = (l2 - l1) / (p2 - p1)
        return l1 + b * (px - p1)
    if family == "coll_pct":
        n, na = p
        return 100.0 * 0.5 * (1.0 - math.sqrt(1.0 - (na / n) ** 2))
    if family == "cap_snr":
        phot, tf, qe, bg, rn = p
        s = phot * tf * qe
        return s / math.sqrt(s + bg + rn ** 2)
    if family == "cap_rn":
        lam_nm, na, pcam_um, m = p
        return (pcam_um * 1000.0 / m) / (lam_nm / (4.0 * na))
    if family == "aberr_blur_nm":
        meas, lam, na = p
        return math.sqrt(meas ** 2 - (0.514 * lam / na) ** 2)
    if family == "m2_fwhm_nm":
        lam, na, w_aberr = p
        return math.sqrt((0.514 * lam / na) ** 2 + w_aberr ** 2)
    if family == "disc_z":
        lam1, meas1, na2, lam2, sig = p
        m1 = meas1 * (lam2 / lam1)
        w_ab = calc("aberr_blur_nm", [meas1, lam1, na2])
        m2 = calc("m2_fwhm_nm", [lam2, na2, w_ab])
        return abs(m1 - m2) / sig
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:snell-refraction-angle", "snell", [1.00, 1.50, 0.5236]),
    (f"{CID}-1:critical-angle-tir", "tir", [1.52, 1.33]),
    (f"{CID}-1:doublet-effective-focal-length", "doublet_efl", [100.0, 200.0, 40.0]),
    (f"{CID}-1:glass-slab-focus-shift", "slab_shift", [15.0, 1.50]),
    (f"{CID}-2:thin-lens-image-distance", "thin_lens_si", [50.0, 150.0]),
    (f"{CID}-2:longitudinal-magnification", "long_mag", [25.0, 30.0]),
    (f"{CID}-2:thick-lens-focal-length", "thick_lens_f", [1.50, 50.0, -50.0, 15.0]),
    (f"{CID}-2:achromat-crown-focal-length", "achromat_f1", [100.0, 64.0, 36.0]),
    (f"{CID}-3:fringe-visibility-unbalanced", "visibility", [9.0, 1.0]),
    (f"{CID}-3:michelson-mirror-displacement", "michelson_dl_um", [320.0, 632.8]),
    (f"{CID}-3:coherence-length-led", "coherence_um", [550.0, 25.0]),
    (f"{CID}-3:fabry-perot-finesse", "fp_finesse", [0.92]),
    (f"{CID}-4:fresnel-number-pinhole", "fresnel_num", [150.0, 500.0, 0.050]),
    (f"{CID}-4:single-slit-central-width", "slit_width_mm", [0.100, 600.0, 1.50]),
    (f"{CID}-4:airy-disk-radius-screen", "airy_um", [4.00, 100.0, 532.0]),
    (f"{CID}-4:zone-plate-focal-length", "zone_f1_mm", [0.400, 500.0]),
    (f"{CID}-5:rayleigh-resolution-oil", "rayleigh_nm", [520.0, 1.40]),
    (f"{CID}-5:axial-depth-of-field", "axial_nm", [1.33, 520.0, 1.20]),
    (f"{CID}-5:nyquist-minimum-magnification", "nyq_mag", [1.20, 6500.0, 520.0]),
    (f"{CID}-5:abbe-cutoff-frequency", "abbe_fc_per_mm", [0.65, 500.0]),
    (f"{CID}-6:rayleigh-range-waist", "rayleigh_range_mm", [0.500, 532.0]),
    (f"{CID}-6:focused-gaussian-waist", "focused_waist_um", [2.00, 50.0, 532.0]),
    (f"{CID}-6:peak-irradiance-waist", "peak_irrad_wcm2", [0.010, 5.00]),
    (f"{CID}-6:gaussian-spot-at-z", "gauss_wz_um", [10.0, 3.0]),
    (f"{CID}-7:malus-three-polarizer", "malus_three", [100.0, 30.0]),
    (f"{CID}-7:brewster-angle-glass", "brewster", [1.00, 1.62]),
    (f"{CID}-7:normal-fresnel-reflectance", "normal_refl_pct", [1.00, 1.52]),
    (f"{CID}-7:quarter-wave-thickness", "qwp_um", [532.0, 0.0091]),
    (f"{CID}-8:stokes-energy-shift", "stokes_ev", [488.0, 520.0]),
    (f"{CID}-8:fluorescence-quantum-yield", "qy_pct", [1.80, 0.60]),
    (f"{CID}-8:filter-od-transmittance", "od_leak", [5.0e7, 2.0, 4.5]),
    (f"{CID}-9:circular-mtf-midfreq", "circ_mtf", [0.50]),
    (f"{CID}-9:pixel-aperture-mtf", "pix_mtf", [0.125, 2.00]),
    (f"{CID}-9:cascaded-output-contrast", "cascade_contrast", [0.80, 0.45, 0.90]),
    (f"{CID}-9:brightfield-kohler-resolution", "kohler_res_nm", [550.0, 0.75, 0.50]),
    (f"{CID}-10:photodiode-responsivity", "responsivity", [0.80, 620.0]),
    (f"{CID}-10:scmos-pixel-snr", "scmos_snr", [400.0, 60.0, 1.0, 0.50, 2.0]),
    (f"{CID}-10:emccd-excess-noise-snr", "emccd_snr", [180.0, 10.0, 2.0, 40.0, 100.0]),
    (f"{CID}-10:dynamic-range-ratio", "dr_ratio", [30000.0, 1.60]),
    (f"{CID}-11:grating-diffraction-angle", "grating_angle", [1.0, 500.0, 1200.0]),
    (f"{CID}-11:reciprocal-linear-dispersion", "plate_factor", [1200.0, 500.0, 1.0, 300.0]),
    (f"{CID}-11:grating-resolving-power", "grating_dlam_nm", [540.0, 1.0, 30.0, 1200.0]),
    (f"{CID}-11:slit-bandpass-nm", "slit_bp_nm", [2.50, 60.0]),
    (f"{CID}-12:confocal-pinhole-diameter", "confocal_pin_um", [60.0, 520.0, 1.40]),
    (f"{CID}-12:confocal-axial-fwhm", "confocal_z_nm", [1.33, 520.0, 1.20]),
    (f"{CID}-12:light-sheet-fov", "spim_fov_um", [1.33, 2.50, 0.488]),
    (f"{CID}-12:two-photon-pulsed-gain", "twophoton_gain", [80.0e6, 125.0e-15]),
    (f"{CID}-13:stiffness-corner-frequency", "trap_kappa", [1.00e-3, 0.500, 800.0]),
    (f"{CID}-13:equipartition-rms-displacement", "trap_xrms_nm", [5.00e-5]),
    (f"{CID}-14:compact-tube-pixel-size", "compact_pix_nm", [40.0, 160.0, 50.0, 1550.0]),
    (f"{CID}-14:flexure-step-size", "flexure_step_nm", [0.500, 2048.0, 2.00]),
    (f"{CID}-15:lab-grating-unknown-wavelength", "lin_cal", [300.0, 435.8, 1100.0, 632.8, 740.0]),
    (f"{CID}-15:lab-f1-unmixed-ch2", "unmix_x2", [1200.0, 520.0, 0.12, 0.04]),
    (f"{CID}-16:objective-collection-fraction", "coll_pct", [1.515, 1.40]),
    (f"{CID}-16:capstone-ropt1-snr", "cap_snr", [1200.0, 0.80, 0.85, 40.0, 2.0]),
    (f"{CID}-17:case-m2-aberration-blur", "aberr_blur_nm", [480.0, 520.0, 0.65]),
    (f"{CID}-17:case-m2-second-wavelength", "m2_fwhm_nm", [640.0, 0.65, math.sqrt(480.0 ** 2 - (0.514 * 520.0 / 0.65) ** 2)]),
]

VARIANT_CASES = [
    (f"{CID}-1:snell-refraction-angle", "q-02", "snell", [1.33, 1.52, 0.600]),
    (f"{CID}-2:thin-lens-image-distance", "q-02", "thin_lens_si", [40.0, 100.0]),
    (f"{CID}-3:fringe-visibility-unbalanced", "q-02", "visibility", [16.0, 4.0]),
    (f"{CID}-4:fresnel-number-pinhole", "q-02", "fresnel_num", [100.0, 500.0, 0.50]),
    (f"{CID}-5:rayleigh-resolution-oil", "q-02", "rayleigh_nm", [600.0, 0.75]),
    (f"{CID}-6:rayleigh-range-waist", "q-02", "rayleigh_range_mm", [0.250, 632.8]),
    (f"{CID}-6:focused-gaussian-waist", "q-02", "focused_waist_um", [1.50, 75.0, 632.8]),
    (f"{CID}-7:malus-three-polarizer", "q-02", "malus_three", [120.0, 45.0]),
    (f"{CID}-8:stokes-energy-shift", "q-02", "stokes_ev", [561.0, 610.0]),
    (f"{CID}-9:circular-mtf-midfreq", "q-02", "circ_mtf", [0.25]),
    (f"{CID}-10:photodiode-responsivity", "q-02", "responsivity", [0.75, 500.0]),
    (f"{CID}-11:grating-diffraction-angle", "q-02", "grating_angle", [1.0, 600.0, 600.0]),
    (f"{CID}-12:confocal-pinhole-diameter", "q-02", "confocal_pin_um", [40.0, 560.0, 0.95]),
    (f"{CID}-13:stiffness-corner-frequency", "q-02", "trap_kappa", [1.00e-3, 0.750, 500.0]),
    (f"{CID}-14:compact-tube-pixel-size", "q-02", "compact_pix_nm", [20.0, 200.0, 50.0, 1120.0]),
    (f"{CID}-15:lab-grating-unknown-wavelength", "q-02", "lin_cal", [300.0, 435.8, 1100.0, 632.8, 620.0]),
    (f"{CID}-16:objective-collection-fraction", "q-02", "coll_pct", [1.00, 0.65]),
    (f"{CID}-17:case-m2-aberration-blur", "q-02", "aberr_blur_nm", [300.0, 520.0, 1.10]),
]

DI_CASES = [
    (f"{CID}-1:abcd-relay-trace", "bfl_mm", "doublet_bfl", [80.0, 120.0, 20.0]),
    (f"{CID}-2:thick-lens-cardinal-trace", "h2_mm", "thick_lens_h2", [1.50, 50.0, -50.0, 15.0]),
    (f"{CID}-3:fabry-perot-fsr-trace", "fsr_nm", "fp_fsr_nm", [500.0, 1.00, 2.50]),
    (f"{CID}-4:double-slit-missing-order", "theta_zero_rad", "slit_zero_rad", [500.0, 25.0]),
    (f"{CID}-5:sampling-audit-trace", "pixel_obj_nm", "pixel_obj_nm", [6500.0, 40.0]),
    (f"{CID}-6:gaussian-m2-trace", "theta_real_rad", "gauss_div_m2", [1.50, 532.0, 100.0]),
    (f"{CID}-7:jones-hwp-trace", "transmitted_fraction", "const", [0.50]),
    (f"{CID}-8:two-channel-unmixing-full", "unmixed_x1", "unmix_x1", [1500.0, 600.0, 0.15, 0.05]),
    (f"{CID}-8:two-channel-unmixing-full", "unmixed_x2", "unmix_x2", [1500.0, 600.0, 0.15, 0.05]),
    (f"{CID}-8:two-channel-unmixing-full", "overestimate_percent", "unmix_over_pct", [1500.0, 600.0, 0.15, 0.05]),
    (f"{CID}-8:brightness-filter-trace", "brightness_ratio", "bright_ratio", [40000.0, 0.80, 90000.0, 0.60]),
    (f"{CID}-9:mtf-system-trace", "system_mtf", "sys_mtf", [0.50, 0.125, 1.60]),
    (f"{CID}-10:ptc-gain-trace", "gain_e_per_adu", "const", [0.50]),
    (f"{CID}-11:order-overlap-trace", "overlap_lambda_nm", "const", [320.0]),
    (f"{CID}-12:sectioning-tradeoff-trace", "fov_um", "spim_fov_um", [1.33, 1.00, 0.488]),
    (f"{CID}-13:stokes-drag-deflection", "deflection_nm", "drag_defl_nm", [1.00e-3, 0.500, 120.0, 4.00e-5]),
    (f"{CID}-14:flatfield-calibration-trace", "corrected_adu", "flatfield_adu", [1300.0, 100.0, 2500.0, 4800.0]),
    (f"{CID}-15:lab-f1-snr-reconciliation", "snr1_raw", "scmos_snr", [1200.0, 80.0, 0.5, 0.100, 2.5]),
    (f"{CID}-16:capstone-ropt2-audit", "nyquist_ratio", "cap_rn", [580.0, 0.75, 6.5, 20.0]),
    (f"{CID}-17:case-discrimination-zscore", "z_disc", "disc_z", [520.0, 480.0, 0.65, 640.0, 10.0]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert assessments
    for assessment in assessments:
        bank = json.loads((COURSE / assessment["path"]).read_text(encoding="utf-8"))["questions"]
        by_id = {q["id"]: q for q in bank}
        assert set(assessment["question_ids"]) <= set(by_id), assessment["id"]
        assert assessment["points"] == sum(by_id[qid]["points"] for qid in assessment["question_ids"]), assessment["id"]


def test_package_structure_provenance_sources_and_disclaimers():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Optics, Photonics & Scientific Microscopy"
    assert MANIFEST["domain"] == "Physics"
    assert MANIFEST["level"] == "Year 3"
    assert MANIFEST["version"] == "0.2.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["prerequisites"]["course_ids"] == ["physics-em", "calculus-3"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["signals-and-systems", "biophysics"]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 17
    assert len(MANIFEST["outcomes"]) == 6
    assert sum(len(m["lessons"]) for m in MANIFEST["modules"]) == 17
    assert len(MANIFEST["lesson_objectives"]) == 51

    all_obj_ids = {o["id"] for o in MANIFEST["lesson_objectives"]}
    practiced = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_obj_ids <= practiced, f"Unpracticed objectives: {all_obj_ids - practiced}"

    lesson_ids = set()
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_obj_ids
        reading = COURSE / lesson["reading"]
        assert reading.is_file()
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 1000, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= set(REGISTRY)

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
        "numeric": 57,
        "symbolic": 2,
        "graph": 2,
        "single_choice": 17,
        "multiple_select": 17,
        "data_interpretation": 18,
        "structured": 5,
    }
    assert len(NUM_CASES) == 57
    variants = [(q["id"], v["id"]) for q in BANK.values() for v in q.get("randomization", {}).get("variants", [])]
    assert len(variants) == 18
    assert len(VARIANT_CASES) == 18
    for q in BANK.values():
        assert q["provenance"]["kind"] == "original"
        assert q["visibility"] == "public-practice-authoring"
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            for v in q.get("randomization", {}).get("variants", []):
                parse_unit(v["solution_spec"]["unit"])
        elif q["type"] == "data_interpretation":
            for fs in q["solution_spec"]["field_specs"]:
                if fs["type"] == "numeric":
                    parse_unit(fs["unit"])

    assert len(MANIFEST["assessments"]) == 19
    assert len(CARDS) == 80
    assert len({c["id"] for c in CARDS}) == 80
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40

    assert len(CASES) == 6
    expected_cases = {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }
    assert {c["id"] for c in CASES} == expected_cases
    assert all(c["mode"] == "self-assessment" for c in CASES)

    vetted_ids = {
        "opm-mit-2-71",
        "opm-mit-2-71-syllabus",
        "opm-mit-8-03sc",
        "opm-mit-20-309",
        "opm-openstax-uphy3",
        "opm-openflexure",
        "opm-waters-microscopy",
    }
    used_sources = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used_sources == vetted_ids
    for source_id in sorted(used_sources):
        src = REGISTRY[source_id]
        assert src["permissions"] == {
            "linking": True, "quotation": False, "adaptation": False, "redistribution": False,
        }
        assert src["imported_assets"] == [] and src["checksum"] is None

    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
    )
    for schema_name, doc in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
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
    for term in ("unreviewed", "formative-only", "no university", "laser", "clinical", "synthetic"):
        assert term in scope_text

    forbidden = re.compile(
        r"\b(?:human dosing|clinical trial|fda approval|approved diagnostic|safe operating procedure)\b",
        re.IGNORECASE,
    )
    for path in sorted(COURSE.rglob("*")):
        if path.is_file() and path.suffix in {".json", ".csv", ".md"}:
            assert not forbidden.search(path.read_text(encoding="utf-8")), path


def test_zero_raw_e_notation_or_float_artifacts_in_learner_visible_content():
    raw_e = re.compile(r"(?<![A-Za-z_.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    long_dec = re.compile(r"\d+\.\d{9,}")
    code = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    skip_keys = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

    def check_str(where: str, text: str, out: list) -> None:
        for rx in (raw_e, long_dec):
            for m in rx.finditer(text):
                out.append((where, m.group(0)))

    def walk(obj, where: str, out: list) -> None:
        if isinstance(obj, str):
            check_str(where, obj, out)
        elif isinstance(obj, list):
            for i, it in enumerate(obj):
                walk(it, f"{where}[{i}]", out)
        elif isinstance(obj, dict):
            for k, val in obj.items():
                if k not in skip_keys:
                    walk(val, f"{where}.{k}", out)

    found: list[tuple[str, str]] = []
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(p for p in code.split(path.read_text(encoding="utf-8")) if not code.fullmatch(p))
        check_str(str(path.relative_to(COURSE)), prose, found)
    for path in [
        COURSE / "course.json",
        COURSE / "question-banks/practice.json",
        COURSE / "question-banks/retrieval-cards.json",
        COURSE / "rubrics/case-studio.json",
    ]:
        walk(json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(COURSE)), found)
    assert not found, found[:10]


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    item = {k: v for k, v in BANK[qid].items() if k != "randomization"}
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    parent = BANK[qid]
    variant = next(v for v in parent["randomization"]["variants"] if v["id"] == vid)
    resolved = {k: v for k, v in parent.items() if k != "randomization"}
    resolved.update({k: v for k, v in variant.items() if k != "id"})
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_numeric_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    field_specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
    spec = field_specs[fid]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
    lookup = {(c[0], c[1]): c for c in DI_CASES}
    response = {}
    for other in item["solution_spec"]["field_specs"]:
        if other["type"] == "numeric":
            c = lookup[(qid, other["id"])]
            response[other["id"]] = f"{calc(c[2], c[3]):.12g}"
        else:
            response[other["id"]] = str(other["answer"])
    assert grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            assert not grade(item, AttemptRequest(response=(ans + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=ans)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in ans]
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
        elif item["type"] == "structured":
            good = {fs["id"]: str(fs["answer"]) for fs in item["solution_spec"]["field_specs"]}
            bad = {
                fs["id"]: str((fs["answer"] + 1) % len(rf["options"]))
                for fs, rf in zip(item["solution_spec"]["field_specs"], item["response_fields"], strict=True)
            }
            assert grade(item, AttemptRequest(response=good)).correct, qid
            assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def test_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-2:symbolic-thin-lens-magnification",
            ["f / (f - s_o)", "-1 / (s_o / f - 1)"],
            ["f / (s_o - f)", "s_o / (s_o - f)"],
        ),
        (
            f"{CID}-5:symbolic-abbe-resolution",
            ["0.5 * lam / NA", "lam / (NA + NA)"],
            ["2 * lam / NA", "lam / NA"],
        ),
    ]
    for qid, equivs, wrongs in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        assert grade(item, AttemptRequest(response=item["solution_spec"]["expression"])).correct, qid
        for expr in equivs:
            assert grade(item, AttemptRequest(response=expr)).correct, (qid, expr)
        for expr in wrongs:
            assert not grade(item, AttemptRequest(response=expr)).correct, (qid, expr)

    for qid in (
        f"{CID}-5:graph-rayleigh-resolution-vs-na",
        f"{CID}-10:graph-detector-snr-vs-signal",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == obs[p["id"]]["x"]
            assert p["y"] == pytest.approx(sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"]))
        good = {**{f"{p['id']}_x": str(p["x"]) for p in pts}, **{f"{p['id']}_y": str(p["y"]) for p in pts}}
        bad = {**{f"{p['id']}_x": str(p["x"] + 50) for p in pts}, **{f"{p['id']}_y": str(p["y"] + 50) for p in pts}}
        assert grade(item, AttemptRequest(response=good)).correct, qid
        assert grade(item, AttemptRequest(response=bad)).score == 0, qid


def eval_optical_candidate(row: dict[str, str]) -> dict[str, float | bool | None]:
    lam = float(row["wavelength_nm"])
    na = float(row["na"])
    pitch_um = float(row["pixel_pitch_um"])
    mag = float(row["magnification"])
    phot = float(row["incident_photons_per_pixel"])
    qe = float(row["quantum_efficiency"])
    tf = float(row["filter_transmittance"])
    bg = float(row["background_e"])
    rn = float(row["read_noise_e"])
    bleed = float(row["bleed_fraction"])
    fw = float(row["full_well_e"])

    d_r = 0.61 * lam / na
    p_obj = (pitch_um * 1000.0) / mag
    p_nyq = lam / (4.0 * na)
    r_n = p_obj / p_nyq
    sig = phot * tf * qe
    f_sat = (sig + bg) / fw
    clipped = (sig + bg) >= fw
    snr = None if clipped else sig / math.sqrt(sig + bg + rn ** 2)
    return {
        "d_r": d_r, "p_obj": p_obj, "r_n": r_n, "sig": sig,
        "f_sat": f_sat, "clipped": clipped, "snr": snr, "bleed": bleed,
    }


def failed_optical_screens(m: dict[str, float | bool | None]) -> set[str]:
    failed = set()
    if m["d_r"] > 350.0:
        failed.add("resolution")
    if m["r_n"] > 1.00:
        failed.add("nyquist")
    if m["clipped"]:
        failed.add("clipped-saturation")
    elif m["f_sat"] > 0.80:
        failed.add("headroom")
    if m["snr"] is None or m["snr"] < 10.0:
        failed.add("snr")
    if m["bleed"] > 0.10:
        failed.add("bleed-through")
    return failed


def test_lab_csvs_recompute_and_preserve_missing_and_clipped_rows():
    beads = {r["record_id"]: r for r in load_csv("labs/fluorescence-bead-psf-synthetic.csv")}
    assert len(beads) == 6
    assert all(r["data_status"] == "synthetic-original" for r in beads.values())
    assert beads["B4"]["pixel_size_nm"] == "" and beads["B4"]["measured_fwhm_nm"] == ""
    assert float(beads["B5"]["peak_adu"]) >= float(beads["B5"]["saturation_adu"])
    assert float(beads["B1"]["pixel_size_nm"]) <= float(beads["B1"]["emission_nm"]) / (4.0 * float(beads["B1"]["na"]))
    assert float(beads["B6"]["pixel_size_nm"]) > float(beads["B6"]["emission_nm"]) / (4.0 * float(beads["B6"]["na"]))

    fluor = {r["record_id"]: r for r in load_csv("labs/detector-snr-bleedthrough-synthetic.csv")}
    assert len(fluor) == 6
    assert all(r["data_status"] == "synthetic-original" for r in fluor.values())
    assert fluor["F4"]["background_e"] == "" and fluor["F4"]["read_noise_e"] == ""
    # F3 pure bleed-through: x2 == 0
    f3 = fluor["F3"]
    x2_f3 = (float(f3["signal_ch2_e"]) - float(f3["bleed_1to2"]) * float(f3["signal_ch1_e"])) / (
        1.0 - float(f3["bleed_1to2"]) * float(f3["bleed_2to1"])
    )
    assert x2_f3 == pytest.approx(0.0, abs=1e-9)
    # F6 below SNR 3 screen
    f6 = fluor["F6"]
    snr_f6 = float(f6["signal_ch1_e"]) / math.sqrt(
        float(f6["signal_ch1_e"])
        + float(f6["background_e"])
        + float(f6["dark_rate_e_per_s"]) * (float(f6["exposure_ms"]) / 1000.0)
        + float(f6["read_noise_e"]) ** 2
    )
    assert snr_f6 == pytest.approx(2.2796, abs=1e-3)
    assert snr_f6 < 3.0

    grating = load_csv("labs/grating-calibration-synthetic.csv")
    assert len(grating) == 101
    assert [int(r["pixel_index"]) for r in grating] == list(range(200, 1201, 10))
    missing = {int(r["pixel_index"]) for r in grating if r["intensity_adu"] == ""}
    assert missing == {550, 560}
    by_px = {int(r["pixel_index"]): r for r in grating}
    assert by_px[300]["known_wavelength_nm"] == "435.8" and float(by_px[300]["intensity_adu"]) > 1500
    assert by_px[1100]["known_wavelength_nm"] == "632.8" and float(by_px[1100]["intensity_adu"]) > 1900
    assert float(by_px[740]["intensity_adu"]) > 2200
    slope = (632.8 - 435.8) / (1100.0 - 300.0)
    assert 435.8 + slope * (740.0 - 300.0) == pytest.approx(544.15, abs=1e-6)


def test_capstone_rehearsal_candidates_and_worked_example():
    rehearsal = {r["candidate_id"]: r for r in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_OPT_1", "R_OPT_2"}
    r1 = eval_optical_candidate(rehearsal["R_OPT_1"])
    assert r1["d_r"] == pytest.approx(264.3333, abs=1e-3)
    assert r1["r_n"] == pytest.approx(0.92308, abs=1e-4)
    assert r1["snr"] == pytest.approx(27.8254, abs=1e-3)
    assert failed_optical_screens(r1) == set()

    r2 = eval_optical_candidate(rehearsal["R_OPT_2"])
    assert r2["d_r"] == pytest.approx(471.7333, abs=1e-3)
    assert r2["r_n"] == pytest.approx(1.68103, abs=1e-4)
    assert r2["snr"] == pytest.approx(28.9533, abs=1e-3)
    assert failed_optical_screens(r2) == {"resolution", "nyquist", "bleed-through"}

    candidates = {r["candidate_id"]: r for r in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_OPT_1", "P_OPT_2", "P_OPT_3", "P_OPT_4"}
    expected = {
        "P_OPT_1": (244.00, 0.6500, 33.4297, set()),
        "P_OPT_2": (288.3636, 0.9167, 5.6801, {"snr", "bleed-through"}),
        "P_OPT_4": (444.9412, 1.4258, 36.8013, {"resolution", "nyquist"}),
    }
    for cid, (d_r, r_n, snr, fails) in expected.items():
        m = eval_optical_candidate(candidates[cid])
        assert m["d_r"] == pytest.approx(d_r, abs=1e-3)
        assert m["r_n"] == pytest.approx(r_n, abs=1e-3)
        assert m["snr"] == pytest.approx(snr, abs=1e-3)
        assert failed_optical_screens(m) == fails, cid

    m3 = eval_optical_candidate(candidates["P_OPT_3"])
    assert m3["clipped"] is True and m3["snr"] is None
    assert m3["f_sat"] == pytest.approx(1.3767, abs=1e-3)
    assert failed_optical_screens(m3) == {"clipped-saturation", "snr"}

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in ("264.33", "0.9231", "27.8254", "471.73", "1.6810", "28.9533", "33.4297", "1.3767"):
        assert token in worked
