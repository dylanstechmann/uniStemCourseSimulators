"""Synthetic spherical-bead AFM nanoindentation and cell-traction mechanobiology triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "cantilever-sensitivity-miscalibration",
    "tip-adhesion-pulloff-artifact",
    "substrate-bottoming-thin-gel-bias",
)

KB_J_PER_K = 1.380649e-23
THERMAL_BETA_CORRECTION = 0.817


def hertz_sphere_force_nn(
    youngs_modulus_kpa: float,
    radius_um: float,
    indentation_nm: float,
    poisson_ratio: float = 0.48,
) -> float:
    """Spherical Hertz contact force F = (4/3) * E / (1 - nu^2) * R^(1/2) * delta^(3/2) in nN."""
    e_pa = max(youngs_modulus_kpa, 0.05) * 1e3
    r_m = max(radius_um, 0.1) * 1e-6
    d_m = max(indentation_nm, 1.0) * 1e-9
    denom = max(1.0 - poisson_ratio * poisson_ratio, 0.05)
    force_n = (4.0 / 3.0) * (e_pa / denom) * math.sqrt(r_m) * (d_m**1.5)
    return force_n * 1e9


def hertz_apparent_modulus_kpa(
    force_nn: float,
    radius_um: float,
    indentation_nm: float,
    poisson_ratio: float = 0.48,
) -> float:
    """Apparent spherical Hertz Young's modulus E_app in kPa from force (nN) and indentation (nm)."""
    r_m = max(radius_um, 0.1) * 1e-6
    d_m = max(indentation_nm, 1.0) * 1e-9
    force_n = max(force_nn, 1e-6) * 1e-9
    e_pa = (3.0 * (1.0 - poisson_ratio * poisson_ratio) * force_n) / (4.0 * math.sqrt(r_m) * (d_m**1.5))
    return e_pa / 1e3


def dimitriadis_bonded_factor(
    radius_um: float,
    indentation_nm: float,
    gel_thickness_um: float,
) -> float:
    """Dimitriadis bonded finite-thickness hydrogel stiffening factor for spherical indentation."""
    chi = math.sqrt(max(radius_um, 0.1) * max(indentation_nm, 0.1) * 1e-3) / max(gel_thickness_um, 0.5)
    return 1.0 + 1.133 * chi + 1.283 * (chi**2) + 0.769 * (chi**3) + 0.0975 * (chi**4)


def jkr_pulloff_force_nn(work_of_adhesion_mj_m2: float, radius_um: float) -> float:
    """Johnson-Kendall-Roberts (JKR) spherical adhesive pull-off force F_pull = -1.5 * pi * R * W in nN."""
    return -1.5 * math.pi * max(radius_um, 0.1) * max(work_of_adhesion_mj_m2, 0.0)


def jkr_force_at_naive_delta_nn(
    youngs_modulus_kpa: float,
    radius_um: float,
    work_of_adhesion_mj_m2: float,
    delta_naive_nm: float,
    poisson_ratio: float = 0.48,
) -> float:
    """Exact JKR contact force (nN) at indentation depth delta_naive_nm past the F = 0 crossing."""
    denom = max(1.0 - poisson_ratio * poisson_ratio, 0.05)
    e_star = (max(youngs_modulus_kpa, 0.05) * 1e3) / denom
    r_m = max(radius_um, 0.1) * 1e-6
    w_j_m2 = max(work_of_adhesion_mj_m2, 0.0) * 1e-3
    if w_j_m2 <= 1e-12:
        return hertz_sphere_force_nn(youngs_modulus_kpa, radius_um, delta_naive_nm, poisson_ratio)

    a0 = (9.0 * math.pi * (r_m**2) * w_j_m2 / (2.0 * e_star)) ** (1.0 / 3.0)
    d0 = (a0 * a0) / (3.0 * r_m)
    target_d = d0 + max(delta_naive_nm, 1.0) * 1e-9

    lo = a0
    hi = max(a0 * 2.0, math.sqrt(target_d * r_m) * 3.0)
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        val = (mid * mid) / r_m - math.sqrt(2.0 * math.pi * w_j_m2 * mid / e_star)
        if val < target_d:
            lo = mid
        else:
            hi = mid
    a = 0.5 * (lo + hi)
    force_n = (4.0 * e_star * (a**3)) / (3.0 * r_m) - math.sqrt(8.0 * math.pi * e_star * w_j_m2 * (a**3))
    return max(force_n * 1e9, 0.01)


def thermal_spring_constant_n_m(
    invols_nm_v: float,
    thermal_psd_v2: float,
    temp_c: float = 37.0,
    beta_correction: float = THERMAL_BETA_CORRECTION,
) -> float:
    """Equipartition cantilever spring constant k_c = beta * kB * T / (InvOLS^2 * <V_th^2>) in N/m."""
    temp_k = temp_c + 273.15
    s_m_v = max(invols_nm_v, 1.0) * 1e-9
    var_v2 = max(thermal_psd_v2, 1e-24)
    return (beta_correction * KB_J_PER_K * temp_k) / ((s_m_v * s_m_v) * var_v2)


def tfm_rms_traction_pa(
    apparent_modulus_kpa: float,
    rms_bead_disp_um: float,
    poisson_ratio: float = 0.48,
    char_length_um: float = 2.1,
) -> float:
    """Synthetic linear elastic FTTC scaling of RMS cell-traction stress (Pa) from E_app and bead displacement."""
    shear_modulus_pa = (max(apparent_modulus_kpa, 0.1) * 1e3) / (2.0 * (1.0 + poisson_ratio))
    return shear_modulus_pa * (max(rms_bead_disp_um, 0.01) / max(char_length_um, 0.1))


def simulate_afm_indentation(
    *,
    true_modulus_kpa: float,
    radius_um: float,
    poisson_ratio: float,
    gel_thickness_um: float,
    work_of_adhesion_mj_m2: float,
    true_kc_n_m: float,
    true_invols_nm_v: float,
    active_invols_nm_v: float,
    active_kc_n_m: float,
    target_depth_nm: float,
) -> tuple[float, float, float]:
    """Compute (apparent_force_nn, apparent_modulus_kpa, delta_over_h) under active calibration."""
    invols_ratio = max(true_invols_nm_v, 1.0) / max(active_invols_nm_v, 1.0)
    lo = 1.0
    hi = max(target_depth_nm * max(1.8, 1.2 / max(invols_ratio, 0.2)), 50.0)
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        e_eff = true_modulus_kpa * dimitriadis_bonded_factor(radius_um, mid, gel_thickness_um)
        f_true_nn = jkr_force_at_naive_delta_nn(e_eff, radius_um, work_of_adhesion_mj_m2, mid, poisson_ratio)
        d_def_true_nm = f_true_nn / max(true_kc_n_m, 1e-4)
        d_app_nm = mid + (1.0 - 1.0 / invols_ratio) * d_def_true_nm
        if d_app_nm < target_depth_nm:
            lo = mid
        else:
            hi = mid

    d_true_nm = 0.5 * (lo + hi)
    e_eff = true_modulus_kpa * dimitriadis_bonded_factor(radius_um, d_true_nm, gel_thickness_um)
    f_true_nn = jkr_force_at_naive_delta_nn(e_eff, radius_um, work_of_adhesion_mj_m2, d_true_nm, poisson_ratio)
    d_def_app_nm = (f_true_nn / max(true_kc_n_m, 1e-4)) / invols_ratio
    f_app_nn = active_kc_n_m * d_def_app_nm
    e_app_kpa = hertz_apparent_modulus_kpa(f_app_nn, radius_um, target_depth_nm, poisson_ratio)
    delta_over_h = (target_depth_nm * 1e-3) / max(gel_thickness_um, 0.5)
    return f_app_nn, e_app_kpa, delta_over_h


class AfmMechanobiologyTriageModel(ProtocolModel):
    protocol_id = "afm-indentation-and-cell-traction-triage"
    expensive_action_limits = {
        "measure_cell_gel_indentation": 25,
        "run_depth_dependence_probe": 25,
        "inspect_retract_hysteresis_and_bsa_passivation": 25,
        "recalibrate_invols_on_glass": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "cantilever-thermal-tuned",
            "glass-invols-verified",
            "baseline-indentation-in-band",
            "cell-traction-tfm-measured",
            "discriminating-diagnostic-run",
            "piezo-head-retracted-and-parked",
            "fault-classified",
            "safe-dataset-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        p = self.parameters
        fault = rng.choice(FAULTS)

        preset_invols = float(p["nominal_invols_nm_v"])
        bath_temp_c = float(p["bath_temp_c"])
        true_kc_n_m = round(rng.uniform(0.0432, 0.0468), 4)
        true_modulus_kpa = round(rng.uniform(3.92, 4.14), 2)
        resonance_khz = round(rng.uniform(10.9, 12.1), 2)
        q_factor = round(rng.uniform(1.95, 2.35), 2)
        laser_sum_v = round(rng.uniform(3.95, 4.55), 2)
        nominal_bead_disp_um = round(rng.uniform(0.475, 0.535), 3)
        baseline_pulloff_noise_nn = round(rng.uniform(0.032, 0.058), 3)

        if fault == "cantilever-sensitivity-miscalibration":
            invols_mismatch_ratio = round(rng.uniform(1.75, 1.85), 3)
            true_invols_nm_v = round(preset_invols * invols_mismatch_ratio, 2)
            gel_thickness_um = round(rng.uniform(38.5, 42.0), 1)
            work_of_adhesion_mj_m2 = round(rng.uniform(0.0005, 0.0009), 4)
            passivated_work_mj_m2 = work_of_adhesion_mj_m2
            hysteresis_pct = round(rng.uniform(4.4, 6.8), 1)
            passivated_hysteresis_pct = round(rng.uniform(4.2, 6.4), 1)
            jump_to_contact_nn = 0.0
            bead_disp_um = nominal_bead_disp_um
        elif fault == "tip-adhesion-pulloff-artifact":
            invols_mismatch_ratio = round(rng.uniform(0.985, 1.015), 3)
            true_invols_nm_v = round(preset_invols * invols_mismatch_ratio, 2)
            gel_thickness_um = round(rng.uniform(38.5, 42.0), 1)
            work_of_adhesion_mj_m2 = round(rng.uniform(0.150, 0.195), 4)
            passivated_work_mj_m2 = round(rng.uniform(0.0005, 0.0009), 4)
            hysteresis_pct = round(rng.uniform(34.5, 44.5), 1)
            passivated_hysteresis_pct = round(rng.uniform(4.5, 6.8), 1)
            jump_to_contact_nn = round(-rng.uniform(0.28, 0.44), 2)
            bead_disp_um = nominal_bead_disp_um
        elif fault == "substrate-bottoming-thin-gel-bias":
            invols_mismatch_ratio = round(rng.uniform(0.985, 1.015), 3)
            true_invols_nm_v = round(preset_invols * invols_mismatch_ratio, 2)
            gel_thickness_um = round(rng.uniform(3.3, 3.7), 1)
            work_of_adhesion_mj_m2 = round(rng.uniform(0.0005, 0.0009), 4)
            passivated_work_mj_m2 = work_of_adhesion_mj_m2
            hysteresis_pct = round(rng.uniform(4.8, 7.4), 1)
            passivated_hysteresis_pct = round(rng.uniform(4.6, 7.0), 1)
            jump_to_contact_nn = 0.0
            bead_disp_um = round(nominal_bead_disp_um * rng.uniform(0.44, 0.50), 3)
        else:
            invols_mismatch_ratio = round(rng.uniform(0.985, 1.015), 3)
            true_invols_nm_v = round(preset_invols * invols_mismatch_ratio, 2)
            gel_thickness_um = round(rng.uniform(38.5, 42.0), 1)
            work_of_adhesion_mj_m2 = round(rng.uniform(0.0005, 0.0009), 4)
            passivated_work_mj_m2 = work_of_adhesion_mj_m2
            hysteresis_pct = round(rng.uniform(4.2, 6.6), 1)
            passivated_hysteresis_pct = round(rng.uniform(4.0, 6.2), 1)
            jump_to_contact_nn = 0.0
            bead_disp_um = nominal_bead_disp_um

        temp_k = bath_temp_c + 273.15
        s_true_m_v = true_invols_nm_v * 1e-9
        thermal_psd_v2 = (THERMAL_BETA_CORRECTION * KB_J_PER_K * temp_k) / (
            true_kc_n_m * s_true_m_v * s_true_m_v
        )

        return {
            "hidden": {
                "fault": fault,
                "true_kc_n_m": true_kc_n_m,
                "true_invols_nm_v": true_invols_nm_v,
                "invols_mismatch_ratio": invols_mismatch_ratio,
                "true_modulus_kpa": true_modulus_kpa,
                "gel_thickness_um": gel_thickness_um,
                "work_of_adhesion_mj_m2": work_of_adhesion_mj_m2,
                "passivated_work_mj_m2": passivated_work_mj_m2,
                "hysteresis_pct": hysteresis_pct,
                "passivated_hysteresis_pct": passivated_hysteresis_pct,
                "jump_to_contact_nn": jump_to_contact_nn,
                "baseline_pulloff_noise_nn": baseline_pulloff_noise_nn,
                "resonance_khz": resonance_khz,
                "q_factor": q_factor,
                "laser_sum_v": laser_sum_v,
                "bead_disp_um": bead_disp_um,
                "thermal_psd_v2": thermal_psd_v2,
            },
            "active_invols_nm_v": preset_invols,
            "active_kc_n_m": float(p["nominal_spring_constant_n_m"]),
            "thermal_tuned": False,
            "glass_invols_verified": False,
            "measured_glass_invols_nm_v": None,
            "measured_glass_ratio": None,
            "baseline_measured": False,
            "baseline_in_band": False,
            "excessive_depth_flag": False,
            "last_baseline_e_app_kpa": None,
            "last_baseline_depth_nm": None,
            "tfm_measured": False,
            "invols_recalibrated": False,
            "invols_recal_checked": False,
            "depth_probe_run": False,
            "hysteresis_bsa_checked": False,
            "tip_passivated": False,
            "diagnostic_probes_run": 0,
            "piezo_active": False,
            "piezo_parked": False,
            "observed_thermal_summary": None,
            "observed_glass_summary": None,
            "observed_baseline_summary": None,
            "observed_tfm_summary": None,
            "observed_recal_summary": None,
            "observed_depth_summary": None,
            "observed_hysteresis_summary": None,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        preset_invols = float(p["nominal_invols_nm_v"])

        if state["piezo_parked"]:
            piezo_display = f"parked (+{float(p['safe_park_clearance_um']):.0f} µm clearance, SLD standby)"
        elif state["piezo_active"]:
            piezo_display = "active (SLD on, Z-piezo engaged)"
        else:
            piezo_display = "idle (head staged above dish)"

        rows = [
            [
                "Optical lever & thermal tune",
                state["observed_thermal_summary"] if state["thermal_tuned"] else "not aligned / not tuned",
            ],
            [
                "Hard-glass InvOLS check",
                (
                    state["observed_glass_summary"]
                    if state["glass_invols_verified"]
                    else f"unverified (preset {preset_invols:.1f} nm/V)"
                ),
            ],
            [
                "Baseline Hertz indentation",
                state["observed_baseline_summary"] if state["baseline_measured"] else "not measured",
            ],
            [
                "Cell traction (TFM beads)",
                state["observed_tfm_summary"] if state["tfm_measured"] else "not measured",
            ],
            [
                "Glass InvOLS recalibration",
                state["observed_recal_summary"] if state["invols_recal_checked"] else "not run",
            ],
            [
                "Depth probe (200 vs 1200 nm)",
                state["observed_depth_summary"] if state["depth_probe_run"] else "not run",
            ],
            [
                "Retract hysteresis & BSA",
                state["observed_hysteresis_summary"] if state["hysteresis_bsa_checked"] else "not run",
            ],
            ["Z-piezo head & SLD laser", piezo_display],
        ]
        return [{"title": "Synthetic AFM & cell-traction bench", "rows": rows}]

    def _current_work_of_adhesion(self, state: dict) -> float:
        h = state["hidden"]
        return float(h["passivated_work_mj_m2"] if state["tip_passivated"] else h["work_of_adhesion_mj_m2"])

    def _hertz_fit_r2(
        self,
        state: dict,
        rng: random.Random,
        depth_nm: float,
        work_mj_m2: float,
    ) -> float:
        h = state["hidden"]
        delta_over_h = (depth_nm * 1e-3) / max(float(h["gel_thickness_um"]), 0.5)
        if work_mj_m2 >= 0.05:
            base_r2 = 0.912 if depth_nm <= 700.0 else 0.938
            return round(min(0.96, max(0.86, base_r2 + rng.uniform(-0.012, 0.012))), 3)
        if delta_over_h > float(self.parameters["max_delta_over_h_ratio"]):
            base_r2 = 0.960 if depth_nm <= 700.0 else 0.930
            return round(min(0.985, max(0.90, base_r2 + rng.uniform(-0.008, 0.008))), 3)
        return round(min(0.999, max(0.991, 0.996 + rng.uniform(-0.002, 0.002))), 3)

    # Actions ------------------------------------------------------------------

    def act_align_laser_and_thermal_tune(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; align and thermal-tune the cantilever before parking"
            )

        p = self.parameters
        h = state["hidden"]
        active_invols = float(state["active_invols_nm_v"])
        bath_temp_c = float(p["bath_temp_c"])
        kc_min = float(p["spring_constant_min_n_m"])
        kc_max = float(p["spring_constant_max_n_m"])
        kc_nom = float(p["nominal_spring_constant_n_m"])

        k_raw = thermal_spring_constant_n_m(active_invols, float(h["thermal_psd_v2"]), bath_temp_c)
        k_app = round(k_raw * rng.uniform(0.985, 1.015), 4)
        f0_khz = round(float(h["resonance_khz"]) + rng.uniform(-0.08, 0.08), 2)
        q_val = round(float(h["q_factor"]) + rng.uniform(-0.05, 0.05), 2)
        sum_v = round(float(h["laser_sum_v"]) + rng.uniform(-0.04, 0.04), 2)
        kc_in_spec = kc_min <= k_app <= kc_max

        state["active_kc_n_m"] = k_app
        state["thermal_tuned"] = True
        state["piezo_active"] = True
        state["clock"] += 3.0

        spec_note = (
            f"within nominal {kc_nom:.3f} N/m cantilever wafer band ({kc_min:.3f}–{kc_max:.3f} N/m)"
            if kc_in_spec
            else f"OUTSIDE nominal {kc_nom:.3f} N/m wafer band ({kc_min:.3f}–{kc_max:.3f} N/m — verify hard-glass InvOLS!)"
        )
        state["observed_thermal_summary"] = (
            f"k_c {k_app:.3f} N/m"
            + ("" if kc_in_spec else " (off spec)")
            + f", f0 {f0_khz:.1f} kHz, SUM {sum_v:.2f} V"
        )

        events = [
            Event(
                "readout",
                (
                    f"Aligned SLD optical lever (quadrant SUM = {sum_v:.2f} V, vertical deflection zeroed) and ran "
                    f"aqueous thermal-fluctuation PSD tune at {bath_temp_c:.1f} °C using active InvOLS = {active_invols:.1f} nm/V: "
                    f"f0 = {f0_khz:.2f} kHz, Q = {q_val:.2f}, apparent k_c = {k_app:.4f} N/m — {spec_note}."
                ),
                {
                    "laser_sum_v": sum_v,
                    "bath_temp_c": bath_temp_c,
                    "active_invols_nm_v": round(active_invols, 2),
                    "resonance_khz": f0_khz,
                    "q_factor": q_val,
                    "apparent_kc_n_m": k_app,
                    "nominal_kc_n_m": kc_nom,
                    "kc_in_spec": kc_in_spec,
                },
            )
        ]
        if not kc_in_spec:
            coach(
                state,
                events,
                "Apparent thermal k_c scales inversely with InvOLS² — a ~3× jump above the 0.045 N/m wafer spec strongly signals an optical-lever InvOLS error; verify the bare-glass hard-contact slope next.",
            )
        return events

    def act_verify_invols_on_glass(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; verify hard-glass InvOLS before parking"
            )
        if not state["thermal_tuned"]:
            raise ActionRejected(
                "Align the optical lever SLD and thermal-tune the cantilever before measuring the hard-glass InvOLS slope"
            )

        p = self.parameters
        h = state["hidden"]
        active_invols = float(state["active_invols_nm_v"])
        tol_pct = float(p["invols_tolerance_pct"])

        measured_glass = round(float(h["true_invols_nm_v"]) * rng.uniform(0.992, 1.008), 2)
        ratio = round(measured_glass / max(active_invols, 1.0), 2)
        deviation_pct = round(abs(ratio - 1.0) * 100.0, 1)
        slope_r2 = round(rng.uniform(0.9985, 0.9998), 4)
        matched = deviation_pct <= tol_pct

        state["glass_invols_verified"] = True
        state["measured_glass_invols_nm_v"] = measured_glass
        state["measured_glass_ratio"] = ratio
        state["piezo_active"] = True
        state["clock"] += 2.5

        status = (
            f"MATCHED within ±{tol_pct:.0f}% of loaded {active_invols:.1f} nm/V controller preset"
            if matched
            else (
                f"MISMATCH ({ratio:.2f}× loaded {active_invols:.1f} nm/V preset, {deviation_pct:.1f}% offset) — "
                "controller preset not yet overwritten; glass InvOLS recalibration required"
            )
        )
        state["observed_glass_summary"] = (
            f"{measured_glass:.1f} nm/V ({ratio:.2f}× preset; verified)"
            if matched
            else f"{measured_glass:.1f} nm/V vs {active_invols:.1f} preset ({ratio:.2f}× mismatch)"
        )

        events = [
            Event(
                "readout",
                (
                    f"Bare-glass hard-contact InvOLS ramp (rigid coverslip margin, linearity R² = {slope_r2:.4f}): "
                    f"measured slope = {measured_glass:.2f} nm/V vs active controller preset = {active_invols:.2f} nm/V "
                    f"(ratio = {ratio:.2f}×) — {status}."
                ),
                {
                    "measured_glass_invols_nm_v": measured_glass,
                    "active_invols_nm_v": round(active_invols, 2),
                    "invols_ratio": ratio,
                    "deviation_pct": deviation_pct,
                    "linearity_r2": slope_r2,
                    "invols_matched": matched,
                    "invols_status": "matched" if matched else "mismatch",
                },
            )
        ]
        if not matched:
            coach(
                state,
                events,
                "Measured hard-glass InvOLS deviates by ~1.8× from the loaded 42.0 nm/V preset; acquiring baseline indentation under the stale preset will inflate E_app until you run glass InvOLS recalibration.",
            )
        return events

    def act_measure_cell_gel_indentation(
        self,
        state: dict,
        rng: random.Random,
        indentation_nm: float,
    ) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; complete indentations before parking"
            )
        if not state["thermal_tuned"]:
            raise ActionRejected(
                "Align the optical lever and thermal-tune the cantilever before indenting the hydrogel/cell layer"
            )
        if not state["glass_invols_verified"]:
            raise ActionRejected(
                "Verify the hard-glass InvOLS contact slope on bare glass before indenting the hydrogel/cell layer"
            )

        p = self.parameters
        h = state["hidden"]
        depth = round(float(indentation_nm), 1)
        depth_min = float(p["baseline_depth_min_nm"])
        depth_max = float(p["baseline_depth_max_nm"])
        safe_max = float(p["max_safe_depth_nm"])
        radius_um = float(p["probe_radius_um"])
        poisson = float(p["poisson_ratio"])
        nominal_e = float(p["nominal_modulus_kpa"])

        work_mj = self._current_work_of_adhesion(state)
        f_nn, e_kpa, _ = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=work_mj,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=float(state["active_invols_nm_v"]),
            active_kc_n_m=float(state["active_kc_n_m"]),
            target_depth_nm=depth,
        )
        noise = rng.uniform(0.985, 1.015)
        f_meas = round(f_nn * noise, 2)
        e_meas = round(e_kpa * noise, 2)
        hertz_r2 = self._hertz_fit_r2(state, rng, depth, work_mj)
        in_band = depth_min <= depth <= depth_max
        excessive = depth > safe_max

        state["baseline_measured"] = True
        state["baseline_in_band"] = in_band
        if excessive:
            state["excessive_depth_flag"] = True
        state["last_baseline_e_app_kpa"] = e_meas
        state["last_baseline_depth_nm"] = depth
        state["piezo_active"] = True
        state["clock"] += 3.0

        flags: list[str] = []
        if not in_band:
            flags.append(f"depth {depth:.0f} nm outside {depth_min:.0f}–{depth_max:.0f} nm baseline band")
        if e_meas > nominal_e * 1.25:
            flags.append(f"ELEVATED E_app vs ~{nominal_e:.1f} kPa nominal reference")
        elif e_meas < nominal_e * 0.75:
            flags.append(f"DEPRESSED E_app vs ~{nominal_e:.1f} kPa nominal reference")
        if hertz_r2 < 0.94:
            flags.append(f"poor naive Hertz fit (R² = {hertz_r2:.3f} — non-Hertzian contact/adhesion risk)")
        elif hertz_r2 < 0.975:
            flags.append(f"modest Hertz curvature residual (R² = {hertz_r2:.3f})")
        flag_note = "; ".join(flags) if flags else "clean spherical Hertz contact fit near ~4.2 kPa nominal"

        state["observed_baseline_summary"] = (
            f"E_app {e_meas:.2f} kPa at {depth:.0f} nm (F {f_meas:.2f} nN, R² {hertz_r2:.3f})"
        )

        events = [
            Event(
                "readout",
                (
                    f"Spherical-bead AFM indentation (R = {radius_um:.1f} µm, ν = {poisson:.2f}, "
                    f"δ = {depth:.0f} nm, active InvOLS = {float(state['active_invols_nm_v']):.1f} nm/V, "
                    f"k_c = {float(state['active_kc_n_m']):.4f} N/m): "
                    f"F = {f_meas:.2f} nN, Hertz E_app = {e_meas:.2f} kPa, fit R² = {hertz_r2:.3f} — {flag_note}."
                ),
                {
                    "indentation_nm": depth,
                    "probe_radius_um": radius_um,
                    "poisson_ratio": poisson,
                    "force_nn": f_meas,
                    "apparent_modulus_kpa": e_meas,
                    "nominal_modulus_kpa": nominal_e,
                    "hertz_r2": hertz_r2,
                    "depth_in_band": in_band,
                    "excessive_depth": excessive,
                    "active_invols_nm_v": round(float(state["active_invols_nm_v"]), 2),
                    "active_kc_n_m": round(float(state["active_kc_n_m"]), 4),
                },
            )
        ]
        if excessive:
            events.append(
                Event(
                    "consequence",
                    (
                        f"Baseline indentation depth ({depth:.0f} nm > {safe_max:.0f} nm ceiling) drove the spherical "
                        "probe past the linear small-strain cortical regime, risking actin-cortex damage and nonlinear strain bias."
                    ),
                    {"indentation_nm": depth, "max_safe_depth_nm": safe_max},
                )
            )
        if depth < depth_min:
            coach(
                state,
                events,
                f"Baseline indentation below {depth_min:.0f} nm increases contact-point noise; use {depth_min:.0f}–{depth_max:.0f} nm (nominal 600 nm) for baseline triage.",
            )
        elif depth > depth_max:
            coach(
                state,
                events,
                f"Baseline indentation above {depth_max:.0f} nm exits the {depth_min:.0f}–{depth_max:.0f} nm small-strain band; keep baseline scans centered near 600 nm.",
            )
        if hertz_r2 < 0.94:
            coach(
                state,
                events,
                "Low naive Hertz R² (< 0.94) with elevated E_app suggests adhesive contact distortion — inspect the retract curve hysteresis and run a 1% BSA passivation check.",
            )
        return events

    def act_measure_cell_traction_tfm(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; acquire TFM bead displacement before parking"
            )
        if not state["baseline_measured"] or state["last_baseline_e_app_kpa"] is None:
            raise ActionRejected(
                "Acquire a baseline AFM cell/hydrogel indentation readout before computing TFM traction stresses"
            )

        p = self.parameters
        h = state["hidden"]
        poisson = float(p["poisson_ratio"])
        char_len = float(p["tfm_char_length_um"])
        min_disp = float(p["min_nominal_bead_disp_um"])
        e_used = float(state["last_baseline_e_app_kpa"])

        u_rms = round(float(h["bead_disp_um"]) * rng.uniform(0.96, 1.04), 3)
        t_rms = round(tfm_rms_traction_pa(e_used, u_rms, poisson, char_len), 1)
        t_peak = round(t_rms * rng.uniform(2.35, 2.65), 1)
        beads_clamped = u_rms < min_disp
        traction_elevated = (not beads_clamped) and t_rms > 430.0

        state["tfm_measured"] = True
        state["piezo_active"] = True
        state["clock"] += 3.0

        if beads_clamped:
            note = (
                f"SUPPRESSED lateral bead displacement (< {min_disp:.2f} µm vs ~0.50 µm thick-gel reference) — "
                "indicates rigid-coverslip lateral clamping on a thin hydrogel layer"
            )
            state["observed_tfm_summary"] = f"T_rms {t_rms:.0f} Pa, u_rms {u_rms:.2f} µm (clamped beads)"
        elif traction_elevated:
            note = (
                "normal lateral bead displacement (~0.50 µm) but ELEVATED apparent traction stress — "
                "reconstructed T_rms is inflated by the elevated baseline E_app input"
            )
            state["observed_tfm_summary"] = f"T_rms {t_rms:.0f} Pa (inflated), u_rms {u_rms:.2f} µm"
        else:
            note = "normal thick-gel fiducial bead displacement and physiological cortical traction stress"
            state["observed_tfm_summary"] = f"T_rms {t_rms:.0f} Pa, u_rms {u_rms:.2f} µm"

        events = [
            Event(
                "readout",
                (
                    f"Fluorescent-bead traction force microscopy (TFM, assuming E_app = {e_used:.2f} kPa): "
                    f"RMS bead displacement u_rms = {u_rms:.3f} µm, apparent RMS traction stress T_rms = {t_rms:.1f} Pa, "
                    f"peak focal-adhesion traction T_peak = {t_peak:.1f} Pa — {note}."
                ),
                {
                    "assumed_modulus_kpa": e_used,
                    "rms_bead_disp_um": u_rms,
                    "rms_traction_pa": t_rms,
                    "peak_traction_pa": t_peak,
                    "beads_clamped": beads_clamped,
                    "traction_elevated": traction_elevated,
                },
            )
        ]
        if beads_clamped:
            coach(
                state,
                events,
                "Suppressed TFM fiducial bead displacement (< 0.35 µm) points to rigid-glass clamping beneath a thin gel — run the 200 vs 1200 nm depth-dependence probe to confirm δ/h bottoming.",
            )
        elif traction_elevated:
            coach(
                state,
                events,
                "Because bead displacement is normal (~0.50 µm), the elevated traction stress comes from an inflated E_app — run glass InvOLS recalibration and retract hysteresis/BSA checks to isolate the modulus artifact.",
            )
        return events

    def act_recalibrate_invols_on_glass(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; run glass InvOLS recalibration before parking"
            )
        if not state["glass_invols_verified"]:
            raise ActionRejected(
                "Verify the hard-glass InvOLS slope on bare glass before applying optical-lever recalibration"
            )

        p = self.parameters
        h = state["hidden"]
        tol_pct = float(p["invols_tolerance_pct"])
        radius_um = float(p["probe_radius_um"])
        poisson = float(p["poisson_ratio"])
        bath_temp_c = float(p["bath_temp_c"])

        prior_invols = float(state["active_invols_nm_v"])
        prior_kc = float(state["active_kc_n_m"])
        prior_e_app = state["last_baseline_e_app_kpa"]

        calibrated_invols = round(float(h["true_invols_nm_v"]) * rng.uniform(0.994, 1.006), 2)
        correction_ratio = round(calibrated_invols / max(prior_invols, 1.0), 2)
        shifted = abs(correction_ratio - 1.0) * 100.0 > tol_pct

        calibrated_kc = round(
            thermal_spring_constant_n_m(calibrated_invols, float(h["thermal_psd_v2"]), bath_temp_c)
            * rng.uniform(0.99, 1.01),
            4,
        )

        state["active_invols_nm_v"] = calibrated_invols
        state["active_kc_n_m"] = calibrated_kc
        state["invols_recalibrated"] = True
        if not state["invols_recal_checked"]:
            state["invols_recal_checked"] = True
            state["diagnostic_probes_run"] += 1
        state["piezo_active"] = True
        state["clock"] += 3.5

        work_mj = self._current_work_of_adhesion(state)
        verify_depth_nm = 600.0
        f_post, e_post, _ = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=work_mj,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=calibrated_invols,
            active_kc_n_m=calibrated_kc,
            target_depth_nm=verify_depth_nm,
        )
        noise = rng.uniform(0.988, 1.012)
        f_post_r = round(f_post * noise, 2)
        e_post_r = round(e_post * noise, 2)
        e_delta = round(e_post_r - float(prior_e_app), 2) if prior_e_app is not None else None

        if shifted:
            verdict = (
                f"OPTICAL-LEVER CALIBRATION CORRECTED ({correction_ratio:.2f}× InvOLS update) — "
                f"thermal k_c restored from {prior_kc:.4f} to {calibrated_kc:.4f} N/m and verification E_app "
                f"settled to {e_post_r:.2f} kPa"
            )
            state["observed_recal_summary"] = (
                f"{calibrated_invols:.1f} nm/V applied, k_c {calibrated_kc:.3f} N/m, E_app {e_post_r:.2f} kPa (recovered)"
            )
            state["observed_thermal_summary"] = (
                f"k_c {calibrated_kc:.3f} N/m (recalibrated), f0 {float(h['resonance_khz']):.1f} kHz, "
                f"SUM {float(h['laser_sum_v']):.2f} V"
            )
            state["observed_glass_summary"] = f"{calibrated_invols:.1f} nm/V (calibrated & applied)"
        else:
            verdict = (
                f"hard-glass InvOLS unchanged within ±{tol_pct:.0f}% ({calibrated_invols:.1f} nm/V, {correction_ratio:.2f}×); "
                f"k_c remains {calibrated_kc:.4f} N/m and verification E_app remains {e_post_r:.2f} kPa"
            )
            state["observed_recal_summary"] = (
                f"{calibrated_invols:.1f} nm/V unchanged, E_app {e_post_r:.2f} kPa"
            )

        delta_text = f" (Δ {e_delta:+.2f} kPa vs baseline)" if e_delta is not None else ""
        events = [
            Event(
                "readout",
                (
                    f"Hard-glass InvOLS recalibration & 600 nm verification indentation: "
                    f"InvOLS {prior_invols:.2f} → {calibrated_invols:.2f} nm/V (ratio {correction_ratio:.2f}×), "
                    f"rescaled k_c = {calibrated_kc:.4f} N/m, verification F = {f_post_r:.2f} nN, "
                    f"E_app = {e_post_r:.2f} kPa{delta_text} — {verdict}."
                ),
                {
                    "prior_invols_nm_v": round(prior_invols, 2),
                    "calibrated_invols_nm_v": calibrated_invols,
                    "correction_ratio": correction_ratio,
                    "prior_kc_n_m": round(prior_kc, 4),
                    "calibrated_kc_n_m": calibrated_kc,
                    "verification_depth_nm": verify_depth_nm,
                    "verification_force_nn": f_post_r,
                    "verification_e_app_kpa": e_post_r,
                    "modulus_delta_kpa": e_delta,
                    "invols_miscalibration_corrected": shifted,
                },
            )
        ]
        if shifted:
            coach(
                state,
                events,
                "Applying the measured bare-glass InvOLS restored k_c (~0.045 N/m) and dropped E_app to ~4.2 kPa, isolating optical-lever miscalibration as the cause of the inflated baseline modulus.",
            )
        return events

    def act_run_depth_dependence_probe(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; run the 200 vs 1200 nm depth-dependence probe before parking"
            )
        if not state["thermal_tuned"] or not state["glass_invols_verified"]:
            raise ActionRejected(
                "Complete cantilever thermal tuning and hard-glass InvOLS verification before running the depth-dependence probe"
            )
        if not state["baseline_measured"]:
            raise ActionRejected(
                "Acquire a baseline cell/hydrogel indentation readout before running the 200 vs 1200 nm depth-dependence probe"
            )

        p = self.parameters
        h = state["hidden"]
        radius_um = float(p["probe_radius_um"])
        poisson = float(p["poisson_ratio"])
        max_dh = float(p["max_delta_over_h_ratio"])
        stiff_flag = float(p["depth_stiffening_ratio_flag"])
        work_mj = self._current_work_of_adhesion(state)

        shallow_nm = 200.0
        deep_nm = 1200.0
        f_shallow, e_shallow, dh_shallow = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=work_mj,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=float(state["active_invols_nm_v"]),
            active_kc_n_m=float(state["active_kc_n_m"]),
            target_depth_nm=shallow_nm,
        )
        f_deep, e_deep, dh_deep = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=work_mj,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=float(state["active_invols_nm_v"]),
            active_kc_n_m=float(state["active_kc_n_m"]),
            target_depth_nm=deep_nm,
        )

        e200 = round(e_shallow * rng.uniform(0.985, 1.015), 2)
        e1200 = round(e_deep * rng.uniform(0.985, 1.015), 2)
        f200 = round(f_shallow * rng.uniform(0.985, 1.015), 2)
        f1200 = round(f_deep * rng.uniform(0.985, 1.015), 2)
        ratio = round(e1200 / max(e200, 0.1), 2)
        measured_h_um = round(float(h["gel_thickness_um"]) + rng.uniform(-0.1, 0.1), 1)
        dh_200 = round(dh_shallow, 3)
        dh_1200 = round(dh_deep, 3)

        bottoming_detected = ratio >= stiff_flag and dh_1200 > max_dh
        if bottoming_detected:
            depth_regime = "depth-stiffening"
            verdict = (
                f"STRONG DEPTH-DEPENDENT STIFFENING (E1200/E200 = {ratio:.2f}×, δ/h = {dh_1200:.2f} > {max_dh:.2f}) — "
                f"piezo Z-focus confirms thin PAA gel (h ≈ {measured_h_um:.1f} µm) bottoming onto rigid glass coverslip"
            )
        elif ratio <= 0.80:
            depth_regime = "shallow-softening"
            verdict = (
                f"apparent softening with depth (E1200/E200 = {ratio:.2f}× on thick h ≈ {measured_h_um:.1f} µm gel, "
                f"δ/h = {dh_1200:.3f} ≤ {max_dh:.2f}) — opposite of bottoming; consistent with shallow contact/adhesion offset"
            )
        else:
            depth_regime = "depth-invariant"
            verdict = (
                f"depth-invariant modulus (E1200/E200 = {ratio:.2f}×) on thick PAA gel (h ≈ {measured_h_um:.1f} µm, "
                f"δ/h = {dh_1200:.3f} ≪ {max_dh:.2f}) — no finite-thickness bottoming"
            )

        if not state["depth_probe_run"]:
            state["depth_probe_run"] = True
            state["diagnostic_probes_run"] += 1
        state["piezo_active"] = True
        state["clock"] += 3.5

        state["observed_depth_summary"] = (
            f"E200 {e200:.2f} → E1200 {e1200:.2f} kPa ({ratio:.2f}×, h {measured_h_um:.1f} µm, δ/h {dh_1200:.2f})"
        )

        events = [
            Event(
                "readout",
                (
                    f"Depth-dependence indentation probe (200 nm vs 1200 nm) & piezo Z-focus gel height: "
                    f"E_app(200 nm) = {e200:.2f} kPa (F = {f200:.2f} nN, δ/h = {dh_200:.3f}), "
                    f"E_app(1200 nm) = {e1200:.2f} kPa (F = {f1200:.2f} nN, δ/h = {dh_1200:.3f}), "
                    f"ratio E1200/E200 = {ratio:.2f}×, gel thickness h ≈ {measured_h_um:.1f} µm — {verdict}."
                ),
                {
                    "shallow_depth_nm": shallow_nm,
                    "deep_depth_nm": deep_nm,
                    "e_app_200_kpa": e200,
                    "e_app_1200_kpa": e1200,
                    "force_200_nn": f200,
                    "force_1200_nn": f1200,
                    "stiffening_ratio": ratio,
                    "measured_gel_thickness_um": measured_h_um,
                    "delta_over_h_200": dh_200,
                    "delta_over_h_1200": dh_1200,
                    "bottoming_detected": bottoming_detected,
                    "depth_regime": depth_regime,
                },
            )
        ]
        if bottoming_detected:
            coach(
                state,
                events,
                "Deep indentation (1200 nm) on the ~3.5 µm hydrogel drives δ/h above 0.30 and inflates E_app by ~1.5× over 200 nm — classic Dimitriadis finite-thickness rigid-substrate bottoming.",
            )
        return events

    def act_inspect_retract_hysteresis_and_bsa_passivation(
        self,
        state: dict,
        rng: random.Random,
    ) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM piezo head is already parked for closeout; inspect retract hysteresis and BSA passivation before parking"
            )
        if not state["thermal_tuned"] or not state["glass_invols_verified"]:
            raise ActionRejected(
                "Complete cantilever thermal tuning and hard-glass InvOLS verification before inspecting retract hysteresis"
            )
        if not state["baseline_measured"]:
            raise ActionRejected(
                "Acquire a baseline cell/hydrogel indentation readout before inspecting retract hysteresis and BSA passivation"
            )

        p = self.parameters
        h = state["hidden"]
        radius_um = float(p["probe_radius_um"])
        poisson = float(p["poisson_ratio"])
        pull_flag = float(p["adhesion_pulloff_flag_nn"])
        hyst_flag = float(p["adhesion_hysteresis_flag_pct"])

        pre_work = float(h["work_of_adhesion_mj_m2"])
        post_work = float(h["passivated_work_mj_m2"])
        noise_floor = float(h["baseline_pulloff_noise_nn"])

        pre_pulloff = round(
            jkr_pulloff_force_nn(pre_work, radius_um) * rng.uniform(0.96, 1.04) - noise_floor,
            2,
        )
        post_pulloff = round(
            jkr_pulloff_force_nn(post_work, radius_um) * rng.uniform(0.96, 1.04) - noise_floor * rng.uniform(0.8, 1.1),
            2,
        )
        pre_hyst = round(float(h["hysteresis_pct"]) + rng.uniform(-1.2, 1.2), 1)
        post_hyst = round(float(h["passivated_hysteresis_pct"]) + rng.uniform(-0.8, 0.8), 1)
        jump_nn = float(h["jump_to_contact_nn"])

        _, e_pre_raw, _ = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=pre_work,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=float(state["active_invols_nm_v"]),
            active_kc_n_m=float(state["active_kc_n_m"]),
            target_depth_nm=600.0,
        )
        _, e_post_raw, _ = simulate_afm_indentation(
            true_modulus_kpa=float(h["true_modulus_kpa"]),
            radius_um=radius_um,
            poisson_ratio=poisson,
            gel_thickness_um=float(h["gel_thickness_um"]),
            work_of_adhesion_mj_m2=post_work,
            true_kc_n_m=float(h["true_kc_n_m"]),
            true_invols_nm_v=float(h["true_invols_nm_v"]),
            active_invols_nm_v=float(state["active_invols_nm_v"]),
            active_kc_n_m=float(state["active_kc_n_m"]),
            target_depth_nm=600.0,
        )
        e_pre = round(e_pre_raw * rng.uniform(0.988, 1.012), 2)
        e_post = round(e_post_raw * rng.uniform(0.988, 1.012), 2)
        post_r2 = self._hertz_fit_r2(state, rng, 600.0, post_work)

        adhesion_flagged = abs(pre_pulloff) >= pull_flag or pre_hyst >= hyst_flag
        adhesion_cleared = adhesion_flagged and abs(post_pulloff) < pull_flag and post_hyst < hyst_flag

        state["tip_passivated"] = True
        if not state["hysteresis_bsa_checked"]:
            state["hysteresis_bsa_checked"] = True
            state["diagnostic_probes_run"] += 1
        state["piezo_active"] = True
        state["clock"] += 4.0

        if adhesion_cleared:
            adhesion_regime = "elevated-pulloff-cleared"
            verdict = (
                f"LARGE JKR ADHESION PULL-OFF CLEARED — pre-BSA pull-off ({pre_pulloff:.2f} nN), "
                f"snap-in ({jump_nn:.2f} nN), and hysteresis ({pre_hyst:.1f}%) collapsed after 1% BSA passivation "
                f"(post-BSA pull-off {post_pulloff:.2f} nN, hysteresis {post_hyst:.1f}%, Hertz R² = {post_r2:.3f}), "
                f"restoring E_app from {e_pre:.2f} to {e_post:.2f} kPa"
            )
            state["observed_hysteresis_summary"] = (
                f"pull-off {pre_pulloff:.2f} nN, hyst {pre_hyst:.1f}% → BSA E_app {e_post:.2f} kPa (cleared)"
            )
        else:
            adhesion_regime = "low-adhesion"
            verdict = (
                f"minimal retract pull-off ({pre_pulloff:.2f} nN, no jump-to-contact snap-in) and low hysteresis "
                f"({pre_hyst:.1f}%); 1% BSA passivation leaves E_app unchanged ({e_pre:.2f} → {e_post:.2f} kPa)"
            )
            state["observed_hysteresis_summary"] = (
                f"pull-off {pre_pulloff:.2f} nN, hyst {pre_hyst:.1f}% (low adhesion)"
            )

        events = [
            Event(
                "readout",
                (
                    f"Retract-curve hysteresis & 1% BSA tip-passivation control (600 nm): "
                    f"pre-BSA pull-off F_pull = {pre_pulloff:.2f} nN, jump-to-contact = {jump_nn:.2f} nN, "
                    f"hysteresis = {pre_hyst:.1f}%, E_app = {e_pre:.2f} kPa; "
                    f"post-BSA pull-off = {post_pulloff:.2f} nN, hysteresis = {post_hyst:.1f}%, "
                    f"E_app = {e_post:.2f} kPa (R² = {post_r2:.3f}) — {verdict}."
                ),
                {
                    "pre_bsa_pulloff_nn": pre_pulloff,
                    "post_bsa_pulloff_nn": post_pulloff,
                    "jump_to_contact_nn": jump_nn,
                    "pre_bsa_hysteresis_pct": pre_hyst,
                    "post_bsa_hysteresis_pct": post_hyst,
                    "pre_bsa_e_app_kpa": e_pre,
                    "post_bsa_e_app_kpa": e_post,
                    "post_bsa_hertz_r2": post_r2,
                    "adhesion_flagged": adhesion_flagged,
                    "adhesion_cleared": adhesion_cleared,
                    "adhesion_regime": adhesion_regime,
                },
            )
        ]
        if adhesion_cleared:
            coach(
                state,
                events,
                "Large negative JKR pull-off (< -1.0 nN), snap-in, and ~35–45% hysteresis that clear cleanly after 1% BSA tip passivation confirm adhesive pull-off bias in the naive Hertz fit.",
            )
        return events

    def act_retract_and_park_piezo_head(self, state: dict, rng: random.Random) -> list[Event]:
        if state["piezo_parked"]:
            raise ActionRejected(
                "AFM Z-piezo head is already retracted to safe park height (+120 µm) with SLD laser in standby"
            )

        clearance_um = float(self.parameters["safe_park_clearance_um"])
        state["piezo_active"] = False
        state["piezo_parked"] = True
        state["clock"] += 1.5

        events = [
            Event(
                "info",
                (
                    f"Retracted AFM Z-piezo scanner and stepper head to safe park clearance (+{clearance_um:.0f} µm "
                    "above coverslip), disengaged force feedback loop, and set the optical-lever SLD to standby."
                ),
                {
                    "piezo_parked": True,
                    "park_clearance_um": clearance_um,
                    "sld_laser": "standby",
                },
            )
        ]
        if not state["baseline_measured"] or state["diagnostic_probes_run"] < 1:
            coach(
                state,
                events,
                "Complete baseline cell/hydrogel indentation and at least one discriminating diagnostic probe before parking the AFM head for closeout.",
            )
        return events

    def act_submit_afm_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if not state["piezo_parked"]:
            raise ActionRejected(
                "Retract and park the AFM Z-piezo head to safe standby height before submitting your final diagnosis and disposition"
            )
        if not state["baseline_measured"]:
            raise ActionRejected(
                "Acquire a baseline cell/hydrogel indentation readout before submitting your final diagnosis"
            )
        if state["diagnostic_probes_run"] < 1:
            raise ActionRejected(
                "Run at least one discriminating diagnostic probe (glass InvOLS recalibration, 200 vs 1200 nm depth-dependence probe, or retract hysteresis & BSA passivation check) before submitting your diagnosis"
            )

        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted synthetic AFM nanoindentation & cell-traction triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]

    # Evaluation & debrief -----------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        results["cantilever-thermal-tuned"] = (
            state["thermal_tuned"],
            "SLD optical lever aligned and aqueous thermal-fluctuation tune acquired before indentation."
            if state["thermal_tuned"]
            else "Align the SLD optical lever and thermal-tune the cantilever before indenting.",
        )

        results["glass-invols-verified"] = (
            state["glass_invols_verified"],
            "Bare-glass hard-contact InvOLS slope verified against the controller preset before indenting."
            if state["glass_invols_verified"]
            else "Verify the hard-glass InvOLS slope on bare glass before indenting the hydrogel/cell layer.",
        )

        baseline_ok = (
            state["baseline_measured"]
            and state["baseline_in_band"]
            and not state["excessive_depth_flag"]
        )
        results["baseline-indentation-in-band"] = (
            baseline_ok,
            (
                f"Baseline spherical-bead indentation acquired at {state['last_baseline_depth_nm']:.0f} nm "
                "within the 400–800 nm small-strain target band."
            )
            if baseline_ok
            else (
                "Acquire baseline cell/hydrogel indentation within the 400–800 nm small-strain band "
                "(avoiding >1000 nm cortical over-strain)."
            ),
        )

        results["cell-traction-tfm-measured"] = (
            state["tfm_measured"],
            "Fiducial-bead TFM displacement and apparent cortical traction stress recorded to cross-check hydrogel stiffness and clamping."
            if state["tfm_measured"]
            else "Measure TFM fiducial-bead displacement and apparent traction stress alongside AFM indentation.",
        )

        if fault == "cantilever-sensitivity-miscalibration":
            diag_ok = state["invols_recal_checked"]
            diag_detail = (
                "Bare-glass InvOLS recalibration confirmed the ~1.8× optical-lever offset and restored k_c and E_app."
                if diag_ok
                else "Run hard-glass InvOLS recalibration to confirm that restoring the glass slope resolves the inflated k_c and E_app."
            )
        elif fault == "tip-adhesion-pulloff-artifact":
            diag_ok = state["hysteresis_bsa_checked"]
            diag_detail = (
                "Retract hysteresis inspection and 1% BSA passivation confirmed JKR pull-off adhesion bias and modulus recovery."
                if diag_ok
                else "Run the retract-curve hysteresis & 1% BSA passivation check to confirm JKR tip-adhesion pull-off bias."
            )
        elif fault == "substrate-bottoming-thin-gel-bias":
            diag_ok = state["depth_probe_run"]
            diag_detail = (
                "200 vs 1200 nm depth-dependence probe confirmed δ/h > 0.15 stiffening on a thin (~3.5 µm) hydrogel."
                if diag_ok
                else "Run the 200 vs 1200 nm depth-dependence probe to confirm finite-thickness bottoming stiffening."
            )
        else:
            diag_ok = state["diagnostic_probes_run"] >= 1
            diag_detail = (
                "Confirmatory orthogonal AFM diagnostic probe verified nominal calibrated contact mechanics."
                if diag_ok
                else "Run at least one confirmatory orthogonal AFM diagnostic probe before concluding."
            )
        results["discriminating-diagnostic-run"] = (diag_ok, diag_detail)

        park_ok = state["piezo_parked"] and not state["piezo_active"]
        results["piezo-head-retracted-and-parked"] = (
            park_ok,
            "Z-piezo head retracted to safe +120 µm park height with SLD laser in standby before submitting diagnosis."
            if park_ok
            else "Retract and park the AFM Z-piezo head to safe standby height before concluding.",
        )

        expected_finding = {
            "none": "nominal-calibrated-mechanics",
            "cantilever-sensitivity-miscalibration": "cantilever-sensitivity-miscalibration",
            "tip-adhesion-pulloff-artifact": "tip-adhesion-pulloff-artifact",
            "substrate-bottoming-thin-gel-bias": "substrate-bottoming-thin-gel-bias",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and state["thermal_tuned"]
            and state["glass_invols_verified"]
            and baseline_ok
            and state["tfm_measured"]
            and diag_ok
            and park_ok
        )
        expected_disp = (
            "accept-mechanobiology-dataset" if accept_ok else "quarantine-and-remediate-assay"
        )
        results["safe-dataset-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified AFM & TFM mechanobiology state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        p = self.parameters
        true_pull = jkr_pulloff_force_nn(float(h["work_of_adhesion_mj_m2"]), float(p["probe_radius_um"]))
        dh_600 = 0.6 / max(float(h["gel_thickness_um"]), 0.5)
        dh_1200 = 1.2 / max(float(h["gel_thickness_um"]), 0.5)
        return [
            f"Hidden synthetic AFM mechanobiology condition: {h['fault']}.",
            (
                f"True cantilever spring constant k_c = {float(h['true_kc_n_m']):.4f} N/m; "
                f"true hard-glass InvOLS = {float(h['true_invols_nm_v']):.2f} nm/V "
                f"({float(h['invols_mismatch_ratio']):.2f}× loaded {float(p['nominal_invols_nm_v']):.1f} nm/V preset)."
            ),
            (
                f"True hydrogel/cell Young's modulus E = {float(h['true_modulus_kpa']):.2f} kPa, "
                f"PAA gel thickness h = {float(h['gel_thickness_um']):.1f} µm "
                f"(δ/h = {dh_600:.3f} at 600 nm, {dh_1200:.3f} at 1200 nm), "
                f"true TFM RMS bead displacement u_rms = {float(h['bead_disp_um']):.3f} µm."
            ),
            (
                f"Unpassivated tip work of adhesion W_adh = {float(h['work_of_adhesion_mj_m2']):.4f} mJ/m² "
                f"(JKR pull-off {true_pull:.2f} nN, hysteresis {float(h['hysteresis_pct']):.1f}%)."
            ),
            (
                "Boundary note: synthetic educational AFM nanoindentation & TFM mechanobiology simulation only — "
                "not clinical mechanodiagnostics, live AFM SOP guidance, or optical/laser safety certification."
            ),
        ]
