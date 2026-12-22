"""Synthetic isoperibol calorimetry, ideal-gas closure, and gas-kinetics transport triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "calorimeter-jacket-heat-leak",
    "incomplete-ignition-fuse-offset",
    "pressure-transducer-zero-drift",
)

R_GAS_J_MOL_K = 8.314462618  # Equivalent to kPa·L / (mol·K)
KB_J_PER_K = 1.380649e-23
N2_MOLAR_MASS_KG_MOL = 0.0280134
N2_COLLISION_DIAMETER_M = 3.64e-10

PREPERIOD_END_MIN = 5.0
MAIN_PERIOD_END_MIN = 13.0
POSTPERIOD_END_MIN = 20.0
PULSE_TAU_MIN = 0.85


def _ols_slope_and_mean(xs: list[float], ys: list[float]) -> tuple[float, float]:
    """Return (slope, mean_y) from ordinary least squares."""
    n = len(xs)
    if n < 2:
        return 0.0, ys[0] if ys else 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx <= 1e-18:
        return 0.0, my
    return sxy / sxx, my


def _pulse_kernel(tau_min: float, duration_min: float, tau_c: float = PULSE_TAU_MIN) -> float:
    """Normalized synthetic thermal pulse release rate (min⁻¹) on [0, duration_min]."""
    if tau_min < 0.0 or tau_min > duration_min:
        return 0.0
    u_max = duration_min / tau_c
    norm = 1.0 - (1.0 + u_max) * math.exp(-u_max)
    raw = (tau_min / (tau_c * tau_c)) * math.exp(-tau_min / tau_c)
    return raw / max(norm, 1e-12)


def simulate_isoperibol_segment(
    t_start_min: float,
    t_end_min: float,
    temp_start_c: float,
    jacket_temp_c: float,
    k_leak_per_min: float,
    u_stir_k_per_min: float,
    q_pulse_kj: float = 0.0,
    c_cal_kj_per_k: float = 10.15,
    pulse_start_min: float = PREPERIOD_END_MIN,
    pulse_end_min: float = MAIN_PERIOD_END_MIN,
    dt_min: float = 0.05,
    sample_step_min: float = 0.5,
) -> list[tuple[float, float]]:
    """Integrate dT/dt = Q_dot(t)/C_cal - k_leak*(T - T_j) + u_stir via RK4."""
    steps = int(round((t_end_min - t_start_min) / dt_min))
    sample_stride = max(1, int(round(sample_step_min / dt_min)))
    pulse_dur = max(pulse_end_min - pulse_start_min, 1e-6)

    def deriv(time_min: float, temp_c: float) -> float:
        q_rate = 0.0
        if q_pulse_kj > 0.0 and pulse_start_min <= time_min <= pulse_end_min:
            q_rate = q_pulse_kj * _pulse_kernel(time_min - pulse_start_min, pulse_dur)
        return (q_rate / max(c_cal_kj_per_k, 1e-6)) - k_leak_per_min * (temp_c - jacket_temp_c) + u_stir_k_per_min

    temp = temp_start_c
    points: list[tuple[float, float]] = [(round(t_start_min, 3), temp)]
    for step in range(1, steps + 1):
        t0 = t_start_min + (step - 1) * dt_min
        k1 = deriv(t0, temp)
        k2 = deriv(t0 + 0.5 * dt_min, temp + 0.5 * dt_min * k1)
        k3 = deriv(t0 + 0.5 * dt_min, temp + 0.5 * dt_min * k2)
        k4 = deriv(t0 + dt_min, temp + dt_min * k3)
        temp = temp + (dt_min / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        if step % sample_stride == 0 or step == steps:
            points.append((round(t_start_min + step * dt_min, 3), temp))
    return points


def regnault_pfaundler_correction(
    trace: list[tuple[float, float]],
    t_i: float = PREPERIOD_END_MIN,
    t_f: float = MAIN_PERIOD_END_MIN,
) -> dict[str, float]:
    """Compute cooling constant k_leak and Regnault–Pfaundler correction δT_RP from T(t)."""
    pre = [(t, temp) for t, temp in trace if t <= t_i + 1e-6]
    main = [(t, temp) for t, temp in trace if t_i - 1e-6 <= t <= t_f + 1e-6]
    post = [(t, temp) for t, temp in trace if t >= t_f - 1e-6]

    r1, t1_mean = _ols_slope_and_mean([t for t, _ in pre], [y for _, y in pre])
    r2, t2_mean = _ols_slope_and_mean([t for t, _ in post], [y for _, y in post])
    denom = max(t2_mean - t1_mean, 1e-6)
    k_leak = max(0.0, (r1 - r2) / denom)

    t_initial = pre[-1][1]
    t_final = post[0][1]
    delta_t_obs = t_final - t_initial

    integral_excess = 0.0
    for (ta, ya), (tb, yb) in zip(main, main[1:]):
        integral_excess += 0.5 * ((ya - t1_mean) + (yb - t1_mean)) * (tb - ta)

    delta_t_rp = k_leak * integral_excess - r1 * (t_f - t_i)
    delta_t_corr = delta_t_obs + delta_t_rp
    return {
        "r1_k_per_min": r1,
        "r2_k_per_min": r2,
        "t1_mean_c": t1_mean,
        "t2_mean_c": t2_mean,
        "k_leak_per_min": k_leak,
        "t_initial_c": t_initial,
        "t_final_c": t_final,
        "delta_t_obs_k": delta_t_obs,
        "delta_t_rp_k": delta_t_rp,
        "delta_t_corr_k": delta_t_corr,
    }


def ideal_gas_moles(pressure_abs_kpa: float, volume_l: float, temp_k: float) -> float:
    """Ideal-gas molar recovery n = P·V / (R·T) using kPa·L = J."""
    return (pressure_abs_kpa * volume_l) / (R_GAS_J_MOL_K * max(temp_k, 1.0))


def n2_rms_speed_m_s(temp_k: float) -> float:
    """Maxwell–Boltzmann root-mean-square speed v_rms = sqrt(3·R·T / M) for inert N2."""
    return math.sqrt(3.0 * R_GAS_J_MOL_K * max(temp_k, 1.0) / N2_MOLAR_MASS_KG_MOL)


def n2_mean_free_path_nm(pressure_abs_kpa: float, temp_k: float) -> float:
    """Hard-sphere kinetic-theory mean free path λ = k_B·T / (sqrt(2)·π·d²·P) in nm."""
    pressure_pa = max(pressure_abs_kpa * 1000.0, 1.0)
    lam_m = (KB_J_PER_K * max(temp_k, 1.0)) / (
        math.sqrt(2.0) * math.pi * (N2_COLLISION_DIAMETER_M ** 2) * pressure_pa
    )
    return lam_m * 1e9


class CalorimetryGasTriageModel(ProtocolModel):
    protocol_id = "bomb-calorimetry-and-gas-kinetics-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "seal-and-ambient-zero-checked",
            "jacket-and-preperiod-equilibrated",
            "calorimetry-pulse-recorded",
            "regnault-pfaundler-drift-evaluated",
            "ideal-gas-closure-checked",
            "vessel-vented-to-standby",
            "fuse-and-residual-mass-inspected",
            "fault-classified",
            "safe-closure-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        p = self.parameters
        fault = rng.choice(FAULTS)

        c_cal_nom = float(p["nominal_c_cal_kj_per_k"])
        true_c_cal = round(c_cal_nom + rng.uniform(-0.008, 0.008), 4)
        sample_mass_g = round(rng.uniform(0.990, 1.010), 4)
        t_bucket_init_c = round(rng.uniform(24.06, 24.16), 3)
        u_stir_k_per_min = round(rng.uniform(0.00036, 0.00044), 5)
        ambient_pressure_kpa = round(float(p["ambient_pressure_kpa"]) + rng.uniform(-0.18, 0.18), 2)
        seal_leak_rate_kpa_min = round(rng.uniform(0.005, 0.022), 3)
        charged_gas_moles = round(float(p["nominal_gas_moles_mol"]) + rng.uniform(-0.0004, 0.0004), 5)

        if fault == "calorimeter-jacket-heat-leak":
            k_leak_per_min = round(rng.uniform(0.0110, 0.0138), 5)
        else:
            k_leak_per_min = round(rng.uniform(0.00050, 0.00068), 5)

        if fault == "incomplete-ignition-fuse-offset":
            remaining_wire_cm = round(rng.uniform(6.4, 7.6), 2)
            residual_sample_mass_g = round(rng.uniform(0.036, 0.052), 4)
        else:
            remaining_wire_cm = round(rng.uniform(1.85, 2.15), 2)
            residual_sample_mass_g = round(rng.uniform(0.0001, 0.0004), 4)

        if fault == "pressure-transducer-zero-drift":
            pressure_zero_offset_kpa = round(rng.uniform(14.2, 14.8), 2)
        else:
            pressure_zero_offset_kpa = round(rng.uniform(-0.22, 0.22), 2)

        return {
            "hidden": {
                "fault": fault,
                "true_c_cal_kj_per_k": true_c_cal,
                "sample_mass_g": sample_mass_g,
                "t_bucket_init_c": t_bucket_init_c,
                "u_stir_k_per_min": u_stir_k_per_min,
                "k_leak_per_min": k_leak_per_min,
                "remaining_wire_length_cm": remaining_wire_cm,
                "residual_sample_mass_g": residual_sample_mass_g,
                "ambient_pressure_kpa": ambient_pressure_kpa,
                "seal_leak_rate_kpa_min": seal_leak_rate_kpa_min,
                "charged_gas_moles": charged_gas_moles,
                "pressure_zero_offset_kpa": pressure_zero_offset_kpa,
            },
            "seal_and_zero_checked": False,
            "observed_ambient_kpa": None,
            "observed_zero_offset_kpa": None,
            "observed_seal_zero_summary": None,
            "jacket_temp_c": None,
            "preperiod_equilibrated": False,
            "jacket_temp_on_target": False,
            "preperiod_trace": None,
            "preperiod_slope_k_per_min": None,
            "observed_jacket_summary": None,
            "pulse_triggered": False,
            "vessel_pressurized": False,
            "standby_engaged": False,
            "thermogram": None,
            "last_sample_mass_g": None,
            "last_delta_t_obs_k": None,
            "last_delta_t_corr_k": None,
            "last_t_post_end_c": None,
            "observed_pulse_summary": None,
            "rp_drift_checked": False,
            "observed_rp_summary": None,
            "gas_closure_checked": False,
            "observed_gas_summary": None,
            "fuse_residual_checked": False,
            "observed_fuse_summary": None,
            "report": None,
        }

    # Visible bench panel (zero hidden leakage) --------------------------------

    def visible(self, state: dict) -> list[dict]:
        if state["vessel_pressurized"]:
            vessel_status = "PRESSURIZED (vent to ambient standby before opening or submitting)"
        elif state["standby_engaged"]:
            vessel_status = "ambient vented (safe standby)"
        else:
            vessel_status = "ambient vented (pre-run idle)"

        if state["fuse_residual_checked"]:
            fuse_display = state["observed_fuse_summary"]
        elif state["pulse_triggered"] and not state["vessel_pressurized"]:
            fuse_display = "not inspected (vessel vented — ready)"
        else:
            fuse_display = "not inspected"

        rows = [
            [
                "Vessel seal & ambient zero",
                state["observed_seal_zero_summary"] if state["seal_and_zero_checked"] else "not checked",
            ],
            [
                "Isoperibol jacket & pre-period",
                state["observed_jacket_summary"] if state["preperiod_equilibrated"] else "ambient (not equilibrated)",
            ],
            [
                "Calorimetry thermal pulse",
                state["observed_pulse_summary"] if state["pulse_triggered"] else "not triggered",
            ],
            [
                "Regnault–Pfaundler drift",
                state["observed_rp_summary"] if state["rp_drift_checked"] else "not evaluated",
            ],
            [
                "Ideal-gas PV=nRT closure",
                state["observed_gas_summary"] if state["gas_closure_checked"] else "not measured",
            ],
            [
                "Fuse wire & residual mass",
                fuse_display,
            ],
            [
                "Vessel pressure & standby",
                vessel_status,
            ],
        ]
        return [{"title": "Synthetic isoperibol calorimeter & gas-law bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_inspect_vessel_and_ambient_zero(self, state: dict, rng: random.Random) -> list[Event]:
        if state["vessel_pressurized"]:
            raise ActionRejected(
                "Vessel is currently pressurized; vent and depressurize to ambient standby before checking ambient transducer zero"
            )
        p = self.parameters
        h = state["hidden"]
        max_zero = float(p["max_zero_offset_kpa"])
        p_atm = h["ambient_pressure_kpa"]
        leak_rate = h["seal_leak_rate_kpa_min"]
        zero_kpa = round(h["pressure_zero_offset_kpa"] + rng.uniform(-0.08, 0.08), 2)
        zero_ok = abs(zero_kpa) <= max_zero

        state["seal_and_zero_checked"] = True
        state["observed_ambient_kpa"] = p_atm
        state["observed_zero_offset_kpa"] = zero_kpa
        state["observed_seal_zero_summary"] = (
            f"seal intact; vented P_zero = {zero_kpa:+.2f} kPa "
            + (f"(within ±{max_zero:g} kPa)" if zero_ok else f"(ZERO OFFSET > ±{max_zero:g} kPa)")
        )
        state["clock"] += 1.5

        status_note = (
            f"within ±{max_zero:g} kPa zero band"
            if zero_ok
            else f"ELEVATED AMBIENT ZERO OFFSET (exceeds ±{max_zero:g} kPa — will bias sealed PV=nRT molar gas recovery)"
        )
        events = [
            Event(
                "readout",
                (
                    f"Inspected synthetic vessel O-ring seal (dry-bench leak test {leak_rate:.3f} kPa/min, intact) "
                    f"and recorded vented ambient gauge transducer zero at P_atm = {p_atm:.2f} kPa: "
                    f"P_zero = {zero_kpa:+.2f} kPa ({status_note})."
                ),
                {
                    "seal_intact": True,
                    "seal_leak_rate_kpa_per_min": leak_rate,
                    "ambient_pressure_kpa": p_atm,
                    "vented_gauge_zero_kpa": zero_kpa,
                    "zero_within_spec": zero_ok,
                    "vessel_vented": True,
                },
            )
        ]
        if not zero_ok:
            coach(
                state,
                events,
                (
                    f"Ambient-vented pressure gauge reads {zero_kpa:+.2f} kPa instead of 0.0 ± {max_zero:g} kPa. "
                    "Continue with the thermal pulse and sealed PV=nRT check to quantify how this offset biases molar gas recovery."
                ),
            )
        return events

    def act_equilibrate_jacket_and_preperiod(
        self,
        state: dict,
        rng: random.Random,
        jacket_temp_c: float,
    ) -> list[Event]:
        if state["pulse_triggered"]:
            raise ActionRejected(
                "Synthetic calorimetry pulse has already been recorded; cannot re-equilibrate the pre-period baseline"
            )
        p = self.parameters
        h = state["hidden"]
        target = float(p["target_jacket_temp_c"])
        tol = float(p["jacket_temp_tolerance_c"])
        actual_jacket = round(jacket_temp_c, 2)
        on_target = abs(actual_jacket - target) <= tol

        pre_trace = simulate_isoperibol_segment(
            t_start_min=0.0,
            t_end_min=PREPERIOD_END_MIN,
            temp_start_c=h["t_bucket_init_c"],
            jacket_temp_c=actual_jacket,
            k_leak_per_min=h["k_leak_per_min"],
            u_stir_k_per_min=h["u_stir_k_per_min"],
        )
        r1, t1_mean = _ols_slope_and_mean([t for t, _ in pre_trace], [y for _, y in pre_trace])
        t_start = round(pre_trace[0][1], 4)
        t_end = round(pre_trace[-1][1], 4)
        r1_round = round(r1, 5)
        drift_elevated = abs(r1) > 0.0025

        state["jacket_temp_c"] = actual_jacket
        state["preperiod_equilibrated"] = True
        state["jacket_temp_on_target"] = on_target
        state["preperiod_trace"] = pre_trace
        state["preperiod_slope_k_per_min"] = r1_round
        state["observed_jacket_summary"] = (
            f"{actual_jacket:.2f} °C ("
            + ("equilibrated" if on_target else f"off-target; target {target:.1f} ± {tol:.1f} °C")
            + f"; r1 = {r1_round:+.5f} K/min)"
        )
        state["clock"] += 5.0

        status_text = (
            f"within {target:.1f} ± {tol:.1f} °C isoperibol reference band"
            if on_target
            else f"OFF-TARGET (expected {target:.1f} ± {tol:.1f} °C)"
        )
        drift_note = (
            "elevated pre-period thermal drift observed"
            if drift_elevated
            else "steady low-drift pre-period baseline"
        )
        events = [
            Event(
                "readout",
                (
                    f"Equilibrated synthetic isoperibol jacket to T_j = {actual_jacket:.2f} °C ({status_text}) "
                    f"and logged 5.0 min pre-period bucket baseline: T(0) = {t_start:.4f} °C → T(5) = {t_end:.4f} °C, "
                    f"mean T1 = {t1_mean:.4f} °C, drift slope r1 = {r1_round:+.5f} K/min ({drift_note})."
                ),
                {
                    "jacket_temp_c": actual_jacket,
                    "on_target": on_target,
                    "preperiod_duration_min": PREPERIOD_END_MIN,
                    "preperiod_t_start_c": t_start,
                    "preperiod_t_end_c": t_end,
                    "preperiod_mean_c": round(t1_mean, 4),
                    "preperiod_slope_k_per_min": r1_round,
                    "preperiod_drift_elevated": drift_elevated,
                },
            )
        ]
        if abs(actual_jacket - target) > 2.0:
            events.append(
                Event(
                    "consequence",
                    (
                        f"Large jacket setpoint offset ({actual_jacket:.2f} °C vs {target:.1f} °C target) "
                        "imposes severe jacket-to-bucket thermal disequilibrium across the calorimetry run."
                    ),
                    {"jacket_temp_c": actual_jacket, "target_jacket_temp_c": target},
                )
            )
        if not on_target:
            coach(
                state,
                events,
                f"Re-equilibrate the isoperibol jacket to {target:.1f} ± {tol:.1f} °C before triggering the synthetic thermal pulse.",
            )
        return events

    def act_trigger_synthetic_calorimetry_pulse(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["seal_and_zero_checked"]:
            raise ActionRejected(
                "Inspect vessel seal and record ambient pressure transducer zero before triggering the synthetic calorimetry pulse"
            )
        if not state["preperiod_equilibrated"] or not state["preperiod_trace"]:
            raise ActionRejected(
                "Equilibrate the isoperibol jacket and log the pre-period temperature baseline before triggering the synthetic calorimetry pulse"
            )
        if state["pulse_triggered"]:
            raise ActionRejected(
                "Synthetic calorimetry pulse has already been executed in this run"
            )

        p = self.parameters
        h = state["hidden"]
        c_cal_nom = float(p["nominal_c_cal_kj_per_k"])
        ref_delta_u = float(p["benzoic_acid_delta_u_kj_per_g"])
        wire_init = float(p["nominal_wire_length_cm"])
        wire_kj_cm = float(p["wire_energy_kj_per_cm"])
        assumed_blank = float(p["nominal_assumed_blank_kj"])
        closure_tol = float(p["closure_tolerance_pct"])

        m_loaded = h["sample_mass_g"]
        m_reacted = max(0.0, m_loaded - h["residual_sample_mass_g"])
        wire_consumed = max(0.0, wire_init - h["remaining_wire_length_cm"])
        q_fuse_actual = wire_consumed * wire_kj_cm
        q_total_true = m_reacted * ref_delta_u + q_fuse_actual

        pre_trace: list[tuple[float, float]] = list(state["preperiod_trace"])
        t5 = pre_trace[-1][1]
        rest_trace = simulate_isoperibol_segment(
            t_start_min=PREPERIOD_END_MIN,
            t_end_min=POSTPERIOD_END_MIN,
            temp_start_c=t5,
            jacket_temp_c=float(state["jacket_temp_c"]),
            k_leak_per_min=h["k_leak_per_min"],
            u_stir_k_per_min=h["u_stir_k_per_min"],
            q_pulse_kj=q_total_true,
            c_cal_kj_per_k=h["true_c_cal_kj_per_k"],
        )
        # Add subtle sub-millikelvin thermometer readout jitter to non-endpoint interior samples
        full_raw = pre_trace + rest_trace[1:]
        thermogram = [
            (t_val, round(temp_val + rng.uniform(-0.00012, 0.00012), 5))
            for t_val, temp_val in full_raw
        ]

        rp = regnault_pfaundler_correction(thermogram)
        t_initial = round(rp["t_initial_c"], 4)
        t_final = round(rp["t_final_c"], 4)
        t_peak = round(max(temp for _, temp in thermogram), 4)
        delta_t_obs = round(rp["delta_t_obs_k"], 4)
        r1 = round(rp["r1_k_per_min"], 5)
        r2 = round(rp["r2_k_per_min"], 5)

        q_raw_kj = c_cal_nom * delta_t_obs - assumed_blank
        delta_u_raw = round(q_raw_kj / m_loaded, 3)
        raw_err_pct = round(((delta_u_raw - ref_delta_u) / ref_delta_u) * 100.0, 2)
        within_tol = abs(raw_err_pct) <= closure_tol

        state["pulse_triggered"] = True
        state["vessel_pressurized"] = True
        state["standby_engaged"] = False
        state["thermogram"] = thermogram
        state["last_sample_mass_g"] = m_loaded
        state["last_delta_t_obs_k"] = delta_t_obs
        state["last_t_post_end_c"] = round(thermogram[-1][1], 4)
        state["observed_pulse_summary"] = (
            f"ΔT_obs {delta_t_obs:.4f} K, raw |Δu| {delta_u_raw:.3f} kJ/g ({raw_err_pct:+.2f}%)"
        )
        state["clock"] += 15.0

        flags: list[str] = []
        if not state["jacket_temp_on_target"]:
            flags.append(f"jacket off-target ({state['jacket_temp_c']:.2f} °C)")
        if not within_tol:
            flags.append(f"raw thermal closure OUTSIDE ±{closure_tol:g}% ({raw_err_pct:+.2f}%)")
        if r2 < -0.006:
            flags.append(f"steep post-period cooling slope ({r2:+.5f} K/min)")
        note = "; ".join(flags) if flags else f"raw thermal closure within ±{closure_tol:g}% of {ref_delta_u:.3f} kJ/g"

        events = [
            Event(
                "readout",
                (
                    f"Synthetic benzoic-acid reference pulse complete (inert teaching vessel pressurized; "
                    f"m_loaded = {m_loaded:.4f} g, nominal C_cal = {c_cal_nom:.2f} kJ/K, assumed blank = {assumed_blank:.3f} kJ): "
                    f"T_i(5 min) = {t_initial:.4f} °C → T_f(13 min) = {t_final:.4f} °C (peak {t_peak:.4f} °C), "
                    f"raw ΔT_obs = {delta_t_obs:.4f} K, post-period slope r2 = {r2:+.5f} K/min, "
                    f"raw apparent |Δu| = {delta_u_raw:.3f} kJ/g ({raw_err_pct:+.2f}% vs {ref_delta_u:.3f} kJ/g) — {note}."
                ),
                {
                    "sample_mass_g": m_loaded,
                    "c_cal_nominal_kj_per_k": c_cal_nom,
                    "assumed_fuse_blank_kj": assumed_blank,
                    "t_initial_c": t_initial,
                    "t_final_c": t_final,
                    "t_peak_c": t_peak,
                    "delta_t_obs_k": delta_t_obs,
                    "preperiod_slope_k_per_min": r1,
                    "postperiod_slope_k_per_min": r2,
                    "apparent_delta_u_raw_kj_per_g": delta_u_raw,
                    "reference_delta_u_kj_per_g": ref_delta_u,
                    "raw_thermal_error_pct": raw_err_pct,
                    "within_closure_tolerance": within_tol,
                    "vessel_pressurized": True,
                },
            )
        ]
        if not within_tol:
            coach(
                state,
                events,
                (
                    "Raw thermal closure deviates beyond ±0.4%. Run the Regnault–Pfaundler drift correction and "
                    "the sealed PV=nRT closure check, then vent to ambient standby before inspecting fuse length and residual mass."
                ),
            )
        return events

    def act_evaluate_regnault_pfaundler_drift(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["pulse_triggered"] or not state["thermogram"]:
            raise ActionRejected(
                "Trigger the synthetic calorimetry pulse before evaluating Regnault–Pfaundler temperature drift"
            )
        p = self.parameters
        c_cal_nom = float(p["nominal_c_cal_kj_per_k"])
        ref_delta_u = float(p["benzoic_acid_delta_u_kj_per_g"])
        assumed_blank = float(p["nominal_assumed_blank_kj"])
        closure_tol = float(p["closure_tolerance_pct"])
        k_max = float(p["max_nominal_k_leak_per_min"])

        rp = regnault_pfaundler_correction(state["thermogram"])
        r1 = round(rp["r1_k_per_min"], 5)
        r2 = round(rp["r2_k_per_min"], 5)
        k_leak = round(rp["k_leak_per_min"], 5)
        dt_obs = round(rp["delta_t_obs_k"], 4)
        dt_rp = round(rp["delta_t_rp_k"], 4)
        dt_corr = round(rp["delta_t_corr_k"], 4)

        m_loaded = float(state["last_sample_mass_g"])
        delta_u_rp = round((c_cal_nom * dt_corr - assumed_blank) / m_loaded, 3)
        rp_err_pct = round(((delta_u_rp - ref_delta_u) / ref_delta_u) * 100.0, 2)
        elevated_leak = k_leak > k_max
        restored = elevated_leak and abs(rp_err_pct) <= closure_tol

        state["rp_drift_checked"] = True
        state["last_delta_t_corr_k"] = dt_corr
        state["observed_rp_summary"] = (
            f"k_leak {k_leak:.5f} min⁻¹, δT_RP {dt_rp:+.4f} K, |Δu|_RP {delta_u_rp:.3f} kJ/g ({rp_err_pct:+.2f}%)"
            + (" [HIGH LEAK]" if elevated_leak else "")
        )
        state["clock"] += 2.0

        if restored:
            verdict = (
                f"ELEVATED JACKET COOLING CONSTANT (k_leak = {k_leak:.5f} > {k_max:.4f} min⁻¹) — "
                f"Regnault–Pfaundler correction ({dt_rp:+.4f} K) reconciled |Δu| back within ±{closure_tol:g}%!"
            )
        elif elevated_leak:
            verdict = (
                f"ELEVATED JACKET COOLING CONSTANT (k_leak = {k_leak:.5f} > {k_max:.4f} min⁻¹); "
                f"residual |Δu| error after RP = {rp_err_pct:+.2f}%"
            )
        elif abs(rp_err_pct) <= closure_tol:
            verdict = (
                f"nominal jacket insulation (k_leak = {k_leak:.5f} ≤ {k_max:.4f} min⁻¹) and "
                f"RP-corrected |Δu| within ±{closure_tol:g}% closure"
            )
        else:
            verdict = (
                f"nominal jacket insulation (k_leak = {k_leak:.5f} ≤ {k_max:.4f} min⁻¹), yet RP-corrected |Δu| "
                f"remains shifted ({rp_err_pct:+.2f}%) — jacket heat loss does NOT explain the shortfall; check fuse wire & residual mass after venting"
            )

        events = [
            Event(
                "readout",
                (
                    f"Regnault–Pfaundler drift evaluation: r1 = {r1:+.5f} K/min, r2 = {r2:+.5f} K/min, "
                    f"cooling constant k_leak = {k_leak:.5f} min⁻¹, δT_RP = {dt_rp:+.4f} K, "
                    f"ΔT_corr = {dt_corr:.4f} K (vs ΔT_obs = {dt_obs:.4f} K), "
                    f"|Δu|_RP = {delta_u_rp:.3f} kJ/g ({rp_err_pct:+.2f}% vs ref) — {verdict}."
                ),
                {
                    "r1_k_per_min": r1,
                    "r2_k_per_min": r2,
                    "k_leak_per_min": k_leak,
                    "delta_t_obs_k": dt_obs,
                    "delta_t_rp_k": dt_rp,
                    "delta_t_corr_k": dt_corr,
                    "delta_u_rp_kj_per_g": delta_u_rp,
                    "rp_thermal_error_pct": rp_err_pct,
                    "elevated_heat_leak": elevated_leak,
                    "closure_restored_by_rp": restored,
                },
            )
        ]
        if restored:
            coach(
                state,
                events,
                "Elevated k_leak with full |Δu| reconciliation via δT_RP identifies a jacket heat-leak condition. Complete gas-law closure, vent to standby, and confirm fuse/residue before submitting.",
            )
        return events

    def act_check_vessel_gas_closure(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["pulse_triggered"]:
            raise ActionRejected(
                "Trigger the synthetic calorimetry pulse before measuring sealed vessel ideal-gas closure"
            )
        if not state["vessel_pressurized"]:
            raise ActionRejected(
                "Vessel is already vented to ambient; measure sealed vessel gas pressure before venting to standby"
            )

        p = self.parameters
        h = state["hidden"]
        vol_l = float(p["vessel_volume_l"])
        closure_tol = float(p["closure_tolerance_pct"])
        max_zero = float(p["max_zero_offset_kpa"])

        t_gas_k = round(float(state["last_t_post_end_c"]) + 273.15, 2)
        n_charged = h["charged_gas_moles"]
        p_atm = h["ambient_pressure_kpa"]
        p_abs_true = (n_charged * R_GAS_J_MOL_K * t_gas_k) / vol_l
        p_gauge_true = p_abs_true - p_atm
        p_gauge_obs = round(p_gauge_true + h["pressure_zero_offset_kpa"] + rng.uniform(-0.12, 0.12), 2)
        p_abs_obs = round(p_atm + p_gauge_obs, 2)

        n_obs = ideal_gas_moles(p_abs_obs, vol_l, t_gas_k)
        err_pct = round(((n_obs - n_charged) / n_charged) * 100.0, 2)

        zero_obs = float(state["observed_zero_offset_kpa"])
        p_abs_corr = round(p_abs_obs - zero_obs, 2)
        n_corr = ideal_gas_moles(p_abs_corr, vol_l, t_gas_k)
        corr_err_pct = round(((n_corr - n_charged) / n_charged) * 100.0, 2)

        v_rms = round(n2_rms_speed_m_s(t_gas_k), 1)
        mfp_obs = round(n2_mean_free_path_nm(p_abs_obs, t_gas_k), 2)
        mfp_corr = round(n2_mean_free_path_nm(p_abs_corr, t_gas_k), 2)

        gas_ok = abs(err_pct) <= closure_tol
        zero_explains = (
            (not gas_ok)
            and abs(corr_err_pct) <= closure_tol
            and abs(zero_obs) > max_zero
        )

        state["gas_closure_checked"] = True
        state["observed_gas_summary"] = (
            f"P_g {p_gauge_obs:.1f} kPa, n_obs err {err_pct:+.2f}% (corr {corr_err_pct:+.2f}%), v_rms {v_rms:.1f} m/s"
            + (" [P-OFFSET BIAS]" if not gas_ok else "")
        )
        state["clock"] += 2.0

        if zero_explains:
            verdict = (
                f"GAS MOLAR RECOVERY BIASED ({err_pct:+.2f}% vs ±{closure_tol:g}% limit) — "
                f"subtracting the {zero_obs:+.2f} kPa vented gauge offset reconciles n = PV/(RT) to {corr_err_pct:+.2f}% "
                f"and restores inert N2 mean free path λ from {mfp_obs:.2f} nm to {mfp_corr:.2f} nm"
            )
        elif gas_ok:
            verdict = f"ideal-gas mass balance closed within ±{closure_tol:g}% ({err_pct:+.2f}%)"
        else:
            verdict = f"molar recovery outside ±{closure_tol:g}% ({err_pct:+.2f}%)"

        events = [
            Event(
                "readout",
                (
                    f"Sealed vessel PV=nRT & kinetic transport check (V = {vol_l:.3f} L, T = {t_gas_k:.2f} K, "
                    f"inert N2 fill n_ref = {n_charged:.5f} mol): "
                    f"P_gauge = {p_gauge_obs:.2f} kPa (P_abs = {p_abs_obs:.2f} kPa), "
                    f"uncorrected n_obs = {n_obs:.5f} mol ({err_pct:+.2f}%), "
                    f"zero-corrected n_corr = {n_corr:.5f} mol ({corr_err_pct:+.2f}% using P_zero = {zero_obs:+.2f} kPa); "
                    f"N2 v_rms = {v_rms:.1f} m/s, λ_obs = {mfp_obs:.2f} nm (λ_corr = {mfp_corr:.2f} nm) — {verdict}."
                ),
                {
                    "vessel_volume_l": vol_l,
                    "gas_temp_k": t_gas_k,
                    "pressure_gauge_obs_kpa": p_gauge_obs,
                    "pressure_abs_obs_kpa": p_abs_obs,
                    "vented_zero_offset_kpa": zero_obs,
                    "charged_moles_mol": n_charged,
                    "calculated_moles_mol": round(n_obs, 5),
                    "molar_recovery_error_pct": err_pct,
                    "zero_corrected_moles_mol": round(n_corr, 5),
                    "zero_corrected_error_pct": corr_err_pct,
                    "n2_v_rms_m_s": v_rms,
                    "n2_mean_free_path_obs_nm": mfp_obs,
                    "n2_mean_free_path_corr_nm": mfp_corr,
                    "gas_closure_within_spec": gas_ok,
                    "zero_offset_explains_bias": zero_explains,
                },
            )
        ]
        if zero_explains:
            coach(
                state,
                events,
                "The vented gauge zero offset fully explains the molar recovery error while thermal calorimetry stays closed. Vent to ambient standby and finish post-vent checks before submitting.",
            )
        return events

    def act_vent_vessel_to_standby(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["pulse_triggered"]:
            raise ActionRejected("No pressurized calorimetry run is active to vent")
        if not state["vessel_pressurized"]:
            raise ActionRejected("Vessel is already vented to ambient and in safe standby")

        h = state["hidden"]
        vented_gauge_kpa = round(h["pressure_zero_offset_kpa"] + rng.uniform(-0.08, 0.08), 2)
        state["vessel_pressurized"] = False
        state["standby_engaged"] = True
        state["clock"] += 2.0

        events = [
            Event(
                "info",
                (
                    f"Depressurized synthetic test vessel cleanly to ambient atmospheric pressure "
                    f"(transducer reads {vented_gauge_kpa:+.2f} kPa gauge at ambient), "
                    "stopped stirrer drive, and returned isoperibol controller to safe standby. "
                    "Vessel cap is now safe to open for fuse-wire and residual-mass inspection."
                ),
                {
                    "vessel_pressurized": False,
                    "standby_engaged": True,
                    "vented_gauge_pressure_kpa": vented_gauge_kpa,
                    "jacket_controller": "standby",
                },
            )
        ]
        if not state["gas_closure_checked"]:
            coach(
                state,
                events,
                "Note: the vessel was vented before running the sealed ideal-gas PV=nRT pressure closure check.",
            )
        return events

    def act_inspect_fuse_and_residual_mass(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["pulse_triggered"]:
            raise ActionRejected(
                "Trigger the synthetic calorimetry pulse before inspecting post-run fuse length and residual mass"
            )
        if state["vessel_pressurized"]:
            raise ActionRejected(
                "Vessel is still pressurized! Vent and depressurize to ambient standby before opening the vessel to inspect fuse wire and residual mass"
            )

        p = self.parameters
        h = state["hidden"]
        c_cal_nom = float(p["nominal_c_cal_kj_per_k"])
        ref_delta_u = float(p["benzoic_acid_delta_u_kj_per_g"])
        wire_init = float(p["nominal_wire_length_cm"])
        wire_kj_cm = float(p["wire_energy_kj_per_cm"])
        assumed_blank = float(p["nominal_assumed_blank_kj"])
        max_res_mg = float(p["max_nominal_residue_mg"])
        closure_tol = float(p["closure_tolerance_pct"])

        rem_wire_cm = round(max(0.0, min(wire_init, h["remaining_wire_length_cm"] + rng.uniform(-0.05, 0.05))), 2)
        consumed_wire_cm = round(wire_init - rem_wire_cm, 2)
        actual_blank_kj = round(consumed_wire_cm * wire_kj_cm, 4)
        blank_offset_kj = round(actual_blank_kj - assumed_blank, 4)

        res_mg = round(max(0.0, h["residual_sample_mass_g"] * 1000.0 + rng.uniform(-0.04, 0.04)), 2)
        m_loaded = float(state["last_sample_mass_g"])
        m_reacted = round(max(0.05, m_loaded - res_mg / 1000.0), 5)

        dt_used = (
            float(state["last_delta_t_corr_k"])
            if state["last_delta_t_corr_k"] is not None
            else float(state["last_delta_t_obs_k"])
        )
        dt_source = "ΔT_corr (RP)" if state["last_delta_t_corr_k"] is not None else "ΔT_obs (raw)"
        delta_u_rec = round((c_cal_nom * dt_used - actual_blank_kj) / m_reacted, 3)
        rec_err_pct = round(((delta_u_rec - ref_delta_u) / ref_delta_u) * 100.0, 2)

        incomplete_detected = (res_mg > max_res_mg) or (abs(blank_offset_kj) > 0.04)
        state["fuse_residual_checked"] = True
        state["observed_fuse_summary"] = (
            f"stub {rem_wire_cm:.2f} cm, residue {res_mg:.2f} mg, |Δu|_rec {delta_u_rec:.3f} kJ/g ({rec_err_pct:+.2f}%)"
            + (" [RESIDUE/WIRE OFFSET]" if incomplete_detected else "")
        )
        state["clock"] += 2.5

        if incomplete_detected:
            verdict = (
                f"EXCESS UNBURNED WIRE ({rem_wire_cm:.2f} cm stub; blank offset {blank_offset_kj:+.3f} kJ) & "
                f"CRUCIBLE RESIDUE ({res_mg:.2f} mg > {max_res_mg:g} mg) — accounting for actual blank and reacted mass "
                f"reconciles |Δu| to {delta_u_rec:.3f} kJ/g ({rec_err_pct:+.2f}%)"
            )
        elif abs(rec_err_pct) <= closure_tol:
            verdict = (
                f"nominal fuse burn ({consumed_wire_cm:.2f} cm consumed) and negligible residue ({res_mg:.2f} mg ≤ {max_res_mg:g} mg); "
                f"reconciled |Δu| closes within ±{closure_tol:g}%"
            )
        else:
            verdict = (
                f"nominal fuse burn ({consumed_wire_cm:.2f} cm) and negligible residue ({res_mg:.2f} mg); "
                f"|Δu| using {dt_source} remains shifted ({rec_err_pct:+.2f}%) — check Regnault–Pfaundler heat-leak correction"
            )

        events = [
            Event(
                "readout",
                (
                    f"Opened vented vessel for post-run fuse & residual-mass audit: "
                    f"unburned wire stub = {rem_wire_cm:.2f} cm of {wire_init:.1f} cm "
                    f"(consumed {consumed_wire_cm:.2f} cm → actual blank {actual_blank_kj:.4f} kJ vs assumed {assumed_blank:.3f} kJ, "
                    f"offset {blank_offset_kj:+.4f} kJ); crucible residue = {res_mg:.2f} mg (reacted mass {m_reacted:.5f} g); "
                    f"reconciled |Δu| using {dt_source} = {delta_u_rec:.3f} kJ/g ({rec_err_pct:+.2f}% vs ref) — {verdict}."
                ),
                {
                    "initial_wire_length_cm": wire_init,
                    "remaining_wire_length_cm": rem_wire_cm,
                    "consumed_wire_length_cm": consumed_wire_cm,
                    "assumed_fuse_blank_kj": assumed_blank,
                    "actual_fuse_blank_kj": actual_blank_kj,
                    "blank_offset_kj": blank_offset_kj,
                    "residual_mass_mg": res_mg,
                    "reacted_mass_g": m_reacted,
                    "delta_t_basis": dt_source,
                    "reconciled_delta_u_kj_per_g": delta_u_rec,
                    "reconciled_thermal_error_pct": rec_err_pct,
                    "incomplete_ignition_detected": incomplete_detected,
                },
            )
        ]
        if incomplete_detected:
            coach(
                state,
                events,
                "Elevated unburned fuse stub and crucible residue reconciling apparent |Δu| confirm an ignition/fuse-blank offset.",
            )
        return events

    def act_submit_calorimetry_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if not state["pulse_triggered"]:
            raise ActionRejected(
                "Run the synthetic calorimetry pulse and at least one diagnostic probe before submitting final diagnosis"
            )
        if state["vessel_pressurized"] or not state["standby_engaged"]:
            raise ActionRejected(
                "Vent and depressurize the vessel to ambient standby before submitting final diagnosis and disposition"
            )
        if not (state["rp_drift_checked"] or state["gas_closure_checked"] or state["fuse_residual_checked"]):
            raise ActionRejected(
                "Run at least one diagnostic probe (Regnault–Pfaundler drift, ideal-gas PV=nRT closure, or fuse-length/residual mass inspection) before submitting diagnosis"
            )

        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted synthetic calorimetry & gas-closure triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]

    # Evaluation & debrief -----------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        p = self.parameters
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        results["seal-and-ambient-zero-checked"] = (
            state["seal_and_zero_checked"],
            "Vessel seal integrity and vented ambient gauge transducer zero verified prior to pulse."
            if state["seal_and_zero_checked"]
            else "Inspect the vessel seal and record ambient pressure transducer zero before triggering the calorimetry pulse.",
        )

        jacket_ok = state["preperiod_equilibrated"] and state["jacket_temp_on_target"]
        results["jacket-and-preperiod-equilibrated"] = (
            jacket_ok,
            (
                f"Isoperibol jacket equilibrated to {state['jacket_temp_c']:.2f} °C "
                f"(within {float(p['target_jacket_temp_c']):.1f} ± {float(p['jacket_temp_tolerance_c']):.1f} °C) "
                "and 5.0 min pre-period drift baseline logged."
            )
            if jacket_ok
            else (
                f"Equilibrate the isoperibol jacket within {float(p['target_jacket_temp_c']):.1f} ± "
                f"{float(p['jacket_temp_tolerance_c']):.1f} °C before triggering the thermal pulse."
            ),
        )

        results["calorimetry-pulse-recorded"] = (
            state["pulse_triggered"],
            "Synthetic benzoic-acid reference thermal pulse and pre/main/post temperature trace recorded."
            if state["pulse_triggered"]
            else "Trigger the synthetic calorimetry thermal pulse to acquire the temperature-rise trace.",
        )

        results["regnault-pfaundler-drift-evaluated"] = (
            state["rp_drift_checked"],
            "Pre/post cooling slopes, cooling constant k_leak, and Regnault–Pfaundler correction δT_RP evaluated."
            if state["rp_drift_checked"]
            else "Evaluate Regnault–Pfaundler drift correction to quantify k_leak and separate jacket heat loss from ignition errors.",
        )

        results["ideal-gas-closure-checked"] = (
            state["gas_closure_checked"],
            "Sealed vessel pressure, ideal-gas molar recovery n = PV/(RT), and inert N2 kinetic transport verified."
            if state["gas_closure_checked"]
            else "Check sealed ideal-gas PV=nRT closure before venting to catch transducer zero-drift bias in molar recovery.",
        )

        standby_ok = state["standby_engaged"] and not state["vessel_pressurized"]
        results["vessel-vented-to-standby"] = (
            standby_ok,
            "Synthetic test vessel vented to ambient and returned to safe standby before opening and concluding."
            if standby_ok
            else "Vent and depressurize the vessel to ambient standby before opening or concluding the session.",
        )

        results["fuse-and-residual-mass-inspected"] = (
            state["fuse_residual_checked"],
            "Opened vented vessel to measure residual unburned wire length and crucible residue mass, reconciling |Δu|."
            if state["fuse_residual_checked"]
            else "Inspect residual fuse-wire length and crucible mass after venting to rule out incomplete ignition or blank offsets.",
        )

        expected_finding = {
            "none": "nominal-thermal-and-gas-closure",
            "calorimeter-jacket-heat-leak": "calorimeter-jacket-heat-leak",
            "incomplete-ignition-fuse-offset": "incomplete-ignition-fuse-offset",
            "pressure-transducer-zero-drift": "pressure-transducer-zero-drift",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        certify_ok = (
            fault == "none"
            and state["seal_and_zero_checked"]
            and jacket_ok
            and state["pulse_triggered"]
            and state["rp_drift_checked"]
            and state["gas_closure_checked"]
            and standby_ok
            and state["fuse_residual_checked"]
        )
        expected_disp = "certify-nominal-closure" if certify_ok else "quarantine-and-recalibrate"
        results["safe-closure-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified closure state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        p = self.parameters
        wire_consumed = float(p["nominal_wire_length_cm"]) - h["remaining_wire_length_cm"]
        q_fuse = wire_consumed * float(p["wire_energy_kj_per_cm"])
        return [
            f"Hidden synthetic calorimetry & gas-closure condition: {h['fault']}.",
            (
                f"True calorimeter constant C_cal = {h['true_c_cal_kj_per_k']:.4f} kJ/K, "
                f"benzoic-acid reference mass = {h['sample_mass_g']:.4f} g, "
                f"jacket cooling constant k_leak = {h['k_leak_per_min']:.5f} min⁻¹."
            ),
            (
                f"Residual unburned wire stub = {h['remaining_wire_length_cm']:.2f} cm "
                f"(actual fuse blank {q_fuse:.4f} kJ), unconsumed residue = {h['residual_sample_mass_g'] * 1000.0:.2f} mg; "
                f"charged inert N2 = {h['charged_gas_moles']:.5f} mol, "
                f"pressure transducer zero offset = {h['pressure_zero_offset_kpa']:+.2f} kPa."
            ),
            (
                "Boundary note: inert synthetic isoperibol calorimetry and ideal-gas closure teaching model only — "
                "never operational high-pressure oxygen charging, combustion-bomb assembly, or pressure-vessel hardware SOP guidance."
            ),
        ]
