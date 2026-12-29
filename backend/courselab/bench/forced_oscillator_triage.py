"""Synthetic forced damped oscillator, resonance, and sensor-DAQ calibration triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "eddy-current-damper-drag",
    "accelerometer-axis-tilt-bias",
    "nonlinear-large-angle-detuning",
)

GRAVITY_M_S2 = 9.80665
_TWO_PI_OVER_3 = 2.0 * math.pi / 3.0


def damped_frequency_hz(f0_hz: float, zeta: float) -> float:
    """Damped natural frequency f_d = f_0 * sqrt(1 - zeta^2)."""
    return f0_hz * math.sqrt(max(1.0 - zeta * zeta, 1e-6))


def quality_factor(zeta: float) -> float:
    """Resonance quality factor Q = 1 / (2 * zeta)."""
    return 1.0 / (2.0 * max(zeta, 1e-6))


def ringdown_time_constant_s(f0_hz: float, zeta: float) -> float:
    """Exponential amplitude decay time constant tau = 1 / (2 * pi * zeta * f_0)."""
    return 1.0 / (2.0 * math.pi * max(zeta, 1e-6) * max(f0_hz, 1e-6))


def logarithmic_decrement(zeta: float) -> float:
    """Logarithmic decrement per cycle delta = 2 * pi * zeta / sqrt(1 - zeta^2)."""
    return (2.0 * math.pi * zeta) / math.sqrt(max(1.0 - zeta * zeta, 1e-6))


def softened_natural_frequency_hz(f0_hz: float, peak_angle_deg: float) -> float:
    """Finite-amplitude pendulum effective frequency under restoring torque sin(theta) ≈ theta - theta^3/6."""
    theta = math.radians(abs(peak_angle_deg))
    period_factor = 1.0 + (theta * theta) / 16.0 + (11.0 * (theta**4)) / 3072.0
    return f0_hz / period_factor


def linear_frf_gain_and_phase_deg(freq_hz: float, f0_hz: float, zeta: float) -> tuple[float, float]:
    """Linear SDOF magnification factor M(r, zeta) and phase lag phi(r, zeta) in degrees."""
    r = freq_hz / max(f0_hz, 1e-6)
    denom = math.hypot(1.0 - r * r, 2.0 * zeta * r)
    gain = 1.0 / max(denom, 1e-9)
    phase_deg = -math.degrees(math.atan2(2.0 * zeta * r, 1.0 - r * r))
    return gain, phase_deg


def solve_softening_sweep(
    freqs_hz: list[float],
    f0_hz: float,
    zeta: float,
    static_drive_deg: float,
) -> list[tuple[float, float, float]]:
    """Upward-sweep harmonic balance for softening pendulum sin(theta) ≈ theta - theta^3/6.

    Solves u * [(1 - r^2 - u/8)^2 + (2*zeta*r)^2] = u_st for u = theta_rad^2,
    using the exact closed-form Cardano/Viète depressed-cubic solution with a
    Newton-Raphson polish step while tracking the stable upward-sweep branch.
    Returns list of (freq_hz, amplitude_deg, phase_lag_deg).
    """
    u_st = math.radians(max(static_drive_deg, 1e-4)) ** 2
    inv_f0 = 1.0 / max(f0_hz, 1e-6)
    two_zeta = 2.0 * zeta
    rad_to_deg = 180.0 / math.pi
    results: list[tuple[float, float, float]] = []
    prev_u = 0.0
    sqrt = math.sqrt
    cbrt = math.cbrt
    cos = math.cos
    acos = math.acos
    atan2 = math.atan2
    copysign = math.copysign

    for f_hz in freqs_hz:
        r = f_hz * inv_f0
        a = 1.0 - r * r
        two_zeta_r = two_zeta * r
        b = two_zeta_r * two_zeta_r

        # Monic cubic: u^3 - 16*a*u^2 + 64*(a^2 + b)*u - 64*u_st = 0.
        # Shift u = y + (16/3)*a -> depressed cubic y^3 + p*y + q = 0.
        shift = (16.0 / 3.0) * a
        p_over_3 = (64.0 / 9.0) * (3.0 * b - a * a)
        half_q = (512.0 / 27.0) * a * (a * a + 9.0 * b) - 32.0 * u_st
        delta = half_q * half_q + p_over_3 * p_over_3 * p_over_3

        if delta > 0.0:
            s = sqrt(delta)
            big = cbrt(-half_q - copysign(s, half_q))
            y = big - (p_over_3 / big) if big != 0.0 else 0.0
            chosen = y + shift
        else:
            neg_p3 = -p_over_3
            if neg_p3 <= 0.0:
                chosen = shift
            else:
                r_mag = sqrt(neg_p3)
                cos_3phi = -half_q / (neg_p3 * r_mag)
                if cos_3phi > 1.0:
                    cos_3phi = 1.0
                elif cos_3phi < -1.0:
                    cos_3phi = -1.0
                phi = acos(cos_3phi) / 3.0
                two_r = 2.0 * r_mag
                # Extreme real roots are the two stable branches; the middle root is unstable.
                u_low = shift + two_r * cos(phi + _TWO_PI_OVER_3)
                u_high = shift + two_r * cos(phi)
                if prev_u > 0.0:
                    chosen = u_low if abs(u_low - prev_u) <= abs(u_high - prev_u) else u_high
                else:
                    chosen = u_low

        # One Newton polish step restores full float64 precision near fold bifurcations.
        t = a - 0.125 * chosen
        fu = chosen * (t * t + b) - u_st
        dfu = t * t + b - 0.25 * chosen * t
        if dfu > 1e-18:
            chosen -= fu / dfu

        if chosen <= 0.0:
            chosen = 1e-12
        prev_u = chosen
        amp_deg = sqrt(chosen) * rad_to_deg
        phase_deg = -atan2(two_zeta_r, a - 0.125 * chosen) * rad_to_deg
        results.append((f_hz, amp_deg, phase_deg))

    return results


def _analyze_sweep(
    pts: list[tuple[float, float, float]],
    ref_f0_hz: float,
    scale_cos: float,
) -> dict:
    """Extract peak frequency, amplitudes, phase at f0, -3 dB bandwidth, Q_bw, and symmetry."""
    peak_f, peak_enc, peak_phase = max(pts, key=lambda item: item[1])
    peak_acc = peak_enc * scale_cos

    start_f = pts[0][0]
    end_f = pts[-1][0]
    f0_in_band = start_f <= ref_f0_hz <= end_f
    if f0_in_band:
        at_f0 = min(pts, key=lambda item: abs(item[0] - ref_f0_hz))
        phase_at_f0 = at_f0[2]
    else:
        phase_at_f0 = None

    half_power = peak_enc / math.sqrt(2.0)
    above = [item[0] for item in pts if item[1] >= half_power]
    bracketed = len(above) >= 2 and above[0] > start_f and above[-1] < end_f
    if bracketed:
        bw_hz = above[-1] - above[0]
        q_bw = peak_f / max(bw_hz, 1e-4)
        left_w = max(peak_f - above[0], 0.0)
        right_w = max(above[-1] - peak_f, 0.0)
        sym_ratio = min(left_w, right_w) / max(left_w, right_w, 1e-4)
    else:
        bw_hz = None
        q_bw = None
        sym_ratio = None

    return {
        "peak_freq_hz": peak_f,
        "peak_enc_deg": peak_enc,
        "peak_acc_deg": peak_acc,
        "peak_phase_deg": peak_phase,
        "phase_at_f0_deg": phase_at_f0,
        "half_power_bracketed": bracketed,
        "half_power_bw_hz": bw_hz,
        "q_from_bandwidth": q_bw,
        "peak_symmetry_ratio": sym_ratio,
    }


class ForcedOscillatorTriageModel(ProtocolModel):
    protocol_id = "pendulum-gyro-and-forced-oscillator-triage"
    latest_only_readout_fields = {
        "run_frequency_sweep": "curve_samples",
    }
    expensive_action_limits = {
        "run_frequency_sweep": 25,
        "run_amplitude_linearity_check": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "static-zero-offset-checked",
            "transport-lock-pin-removed",
            "ringdown-decrement-measured",
            "frequency-sweep-measured",
            "amplitude-linearity-verified",
            "damper-and-sensor-inspected",
            "drive-disarmed-at-standby",
            "fault-classified",
            "safe-dataset-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        true_f0_hz = round(rng.uniform(2.498, 2.502), 3)
        nominal_zeta = round(rng.uniform(0.0388, 0.0412), 4)

        if fault == "eddy-current-damper-drag":
            actual_zeta = round(rng.uniform(0.135, 0.146), 4)
            damper_gap_mm = round(rng.uniform(2.2, 2.8), 1)
        else:
            actual_zeta = nominal_zeta
            damper_gap_mm = round(rng.uniform(11.8, 12.2), 1)

        if fault == "accelerometer-axis-tilt-bias":
            sensor_tilt_deg = round(rng.uniform(17.5, 18.5), 1)
        else:
            sensor_tilt_deg = round(rng.uniform(-0.16, 0.16), 2)

        if fault == "nonlinear-large-angle-detuning":
            configured_static_drive_deg = round(rng.uniform(3.70, 3.82), 3)
            drive_gain_multiplier = 8
        else:
            configured_static_drive_deg = round(rng.uniform(0.44, 0.48), 3)
            drive_gain_multiplier = 1

        return {
            "hidden": {
                "fault": fault,
                "true_f0_hz": true_f0_hz,
                "nominal_zeta": nominal_zeta,
                "actual_zeta": actual_zeta,
                "damper_gap_mm": damper_gap_mm,
                "sensor_tilt_deg": sensor_tilt_deg,
                "configured_static_drive_deg": configured_static_drive_deg,
                "drive_gain_multiplier": drive_gain_multiplier,
            },
            "lock_pin_removed": False,
            "zero_offset_checked": False,
            "observed_zero_summary": None,
            "drive_energized": False,
            "drive_standby": False,
            "drive_ever_energized": False,
            "last_peak_enc_deg": None,
            "ringdown_measured": False,
            "observed_ringdown_summary": None,
            "sweep_measured": False,
            "sweep_bracketed_resonance": False,
            "observed_sweep_summary": None,
            "linearity_checked": False,
            "small_angle_probe_ok": False,
            "observed_linearity_summary": None,
            "hardware_inspected": False,
            "observed_inspection_summary": None,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        lock_display = (
            "removed (rotor free)"
            if state["lock_pin_removed"]
            else "engaged (rotor locked at 0°)"
        )

        if state["drive_energized"]:
            if state["last_peak_enc_deg"] is not None:
                drive_display = f"ENERGIZED (last peak θ_enc {state['last_peak_enc_deg']:.1f}°)"
            else:
                drive_display = "ENERGIZED"
        elif state["drive_standby"]:
            drive_display = "standby (disarmed & verified)"
        else:
            drive_display = "standby (disarmed)"

        rows = [
            ["Transport lock pin", lock_display],
            [
                "Static sensor zero-offset",
                state["observed_zero_summary"] if state["zero_offset_checked"] else "not checked",
            ],
            ["Harmonic drive motor", drive_display],
            [
                "Free ring-down (log decrement)",
                state["observed_ringdown_summary"] if state["ringdown_measured"] else "not run",
            ],
            [
                "Frequency sweep (amplitude & phase)",
                state["observed_sweep_summary"] if state["sweep_measured"] else "not run",
            ],
            [
                "Amplitude-linearity check",
                state["observed_linearity_summary"] if state["linearity_checked"] else "not run",
            ],
            [
                "Damper & sensor alignment inspection",
                state["observed_inspection_summary"] if state["hardware_inspected"] else "not inspected",
            ],
        ]
        return [{"title": "Synthetic forced oscillator & DAQ bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_run_static_zero_offset_check(self, state: dict, rng: random.Random) -> list[Event]:
        if state["drive_energized"]:
            raise ActionRejected(
                "Disarm the harmonic drive motor to standby before running a static zero-offset check"
            )
        p = self.parameters
        h = state["hidden"]
        tol_deg = float(p["max_static_tilt_offset_deg"])

        tilt_meas = round(h["sensor_tilt_deg"] + rng.uniform(-0.08, 0.08), 2)
        tilt_rad = math.radians(tilt_meas)
        accel_dc_g = round(math.sin(tilt_rad), 3)
        accel_dc_m_s2 = round(GRAVITY_M_S2 * math.sin(tilt_rad), 2)
        cos_scale = round(math.cos(tilt_rad), 3)
        offset_ok = abs(tilt_meas) <= tol_deg

        state["zero_offset_checked"] = True
        state["clock"] += 1.0
        if offset_ok:
            state["observed_zero_summary"] = (
                f"a_DC {accel_dc_m_s2:+.2f} m/s² (tilt {tilt_meas:+.1f}° — within ±{tol_deg:g}°)"
            )
            status_note = f"within ±{tol_deg:g}° plumb tolerance (cos α = {cos_scale:.3f})"
        else:
            state["observed_zero_summary"] = (
                f"a_DC {accel_dc_m_s2:+.2f} m/s² (tilt {tilt_meas:+.1f}° — EXCEEDS ±{tol_deg:g}° gravity offset)"
            )
            status_note = (
                f"OUT OF SPEC (exceeds ±{tol_deg:g}° plumb tolerance — static gravity projection "
                f"g·sin({tilt_meas:+.1f}°) predicts cos({tilt_meas:+.1f}°) = {cos_scale:.3f}× AC scale drop)"
            )

        lock_note = "locked at 0° datum" if not state["lock_pin_removed"] else "resting at 0° equilibrium"
        events = [
            Event(
                "readout",
                (
                    f"Static sensor zero-offset check ({lock_note}): MEMS accelerometer DC = "
                    f"{accel_dc_m_s2:+.2f} m/s² ({accel_dc_g:+.3f} g), inferred static axis tilt = "
                    f"{tilt_meas:+.1f}°, optical encoder = 0.00° — {status_note}."
                ),
                {
                    "lock_pin_engaged": not state["lock_pin_removed"],
                    "accel_dc_m_s2": accel_dc_m_s2,
                    "accel_dc_g": accel_dc_g,
                    "inferred_tilt_deg": tilt_meas,
                    "expected_scale_cos_alpha": cos_scale,
                    "encoder_zero_deg": 0.0,
                    "offset_within_spec": offset_ok,
                },
            )
        ]
        if not offset_ok:
            coach(
                state,
                events,
                "Non-zero static DC acceleration (~+3.0 m/s² / +18° tilt) flags accelerometer axis misalignment. Continue with ring-down, sweep, and physical alignment inspection to confirm mechanical f0 and Q remain nominal while AC amplitude scales by cos(18°) ≈ 0.951.",
            )
        return events

    def act_remove_transport_lock_pin(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lock_pin_removed"]:
            raise ActionRejected("Mechanical transport lock pin is already removed")
        state["lock_pin_removed"] = True
        state["clock"] += 0.5
        zero_prior = state["zero_offset_checked"]
        events = [
            Event(
                "info",
                "Removed mechanical transport lock pin — torsional pendulum rotor is now free to oscillate.",
                {
                    "lock_pin_removed": True,
                    "zero_offset_checked_prior": zero_prior,
                },
            )
        ]
        if not zero_prior:
            coach(
                state,
                events,
                "Run the static sensor zero-offset check before energizing the harmonic drive motor (best performed while locked at 0°).",
            )
        return events

    def act_run_free_ringdown_test(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["lock_pin_removed"]:
            raise ActionRejected(
                "Remove the mechanical transport lock pin before releasing the pendulum for a free ring-down test"
            )
        if state["drive_energized"]:
            raise ActionRejected(
                "Disarm the harmonic drive motor to standby before running an unforced free ring-down test"
            )
        p = self.parameters
        h = state["hidden"]
        events: list[Event] = []
        if not state["zero_offset_checked"]:
            coach(
                state,
                events,
                "Run the static sensor zero-offset check before dynamic testing to screen for accelerometer gravity-projection bias.",
            )

        release_deg = float(p["ringdown_initial_angle_deg"])
        cycles = int(p["ringdown_cycles_counted"])
        f0 = h["true_f0_hz"]
        zeta_true = h["actual_zeta"]
        scale_cos = math.cos(math.radians(h["sensor_tilt_deg"]))

        fd_meas = round(damped_frequency_hz(f0, zeta_true) + rng.uniform(-0.004, 0.004), 3)
        delta_meas = round(logarithmic_decrement(zeta_true) * rng.uniform(0.985, 1.015), 3)
        zeta_meas = round(delta_meas / math.hypot(2.0 * math.pi, delta_meas), 4)
        f0_est = round(fd_meas / math.sqrt(max(1.0 - zeta_meas * zeta_meas, 1e-6)), 3)
        q_meas = round(quality_factor(zeta_meas), 1)
        tau_meas = round(ringdown_time_constant_s(f0_est, zeta_meas), 2)

        amp0_enc = round(release_deg + rng.uniform(-0.06, 0.06), 2)
        amp0_acc = round(amp0_enc * scale_cos, 2)
        envelope_points = []
        period_d = 1.0 / max(fd_meas, 1e-6)
        for k in range(cycles + 1):
            a_enc = round(amp0_enc * math.exp(-k * delta_meas), 3)
            a_acc = round(a_enc * scale_cos, 3)
            envelope_points.append(
                {
                    "cycle": k,
                    "t_s": round(k * period_d, 3),
                    "amp_enc_deg": a_enc,
                    "amp_acc_deg": a_acc,
                }
            )
        amp_n_enc = envelope_points[-1]["amp_enc_deg"]
        acc_ratio = round(scale_cos + rng.uniform(-0.003, 0.003), 3)
        excess_drag = zeta_meas >= float(p["eddy_drag_damping_min"])

        state["ringdown_measured"] = True
        state["clock"] += 1.5
        state["observed_ringdown_summary"] = (
            f"fd {fd_meas:.2f} Hz, δ {delta_meas:.3f}, ζ {zeta_meas:.3f}, Q {q_meas:.1f}, τ {tau_meas:.2f} s"
        )

        flags: list[str] = []
        if excess_drag:
            flags.append(
                f"HEAVY VISCOUS/EDDY DAMPING (ζ = {zeta_meas:.3f} ≥ {float(p['eddy_drag_damping_min']):g}, "
                f"Q dropped to {q_meas:.1f}, τ shortened to {tau_meas:.2f} s)"
            )
        if acc_ratio < 0.975:
            flags.append(
                f"accelerometer/encoder AC scale = {acc_ratio:.3f} (cos-tilt drop; δ and Q remain scale-invariant)"
            )
        verdict = "; ".join(flags) if flags else "nominal light underdamped decay (f0 ≈ 2.50 Hz, ζ ≈ 0.040, Q ≈ 12.5)"

        events.append(
            Event(
                "readout",
                (
                    f"Free small-angle ring-down (release θ0 = {amp0_enc:.2f}°, {cycles} cycles): "
                    f"f_d = {fd_meas:.3f} Hz (est. f0 = {f0_est:.3f} Hz), A0 → A{cycles} = "
                    f"{amp0_enc:.2f}° → {amp_n_enc:.2f}°, log decrement δ = {delta_meas:.3f}, "
                    f"ζ = {zeta_meas:.4f}, Q = {q_meas:.1f}, τ = {tau_meas:.2f} s, "
                    f"accel/encoder ratio = {acc_ratio:.3f} — {verdict}."
                ),
                {
                    "release_angle_deg": amp0_enc,
                    "cycles_counted": cycles,
                    "damped_freq_hz": fd_meas,
                    "natural_freq_est_hz": f0_est,
                    "log_decrement": delta_meas,
                    "damping_ratio_zeta": zeta_meas,
                    "quality_factor_q": q_meas,
                    "decay_tau_s": tau_meas,
                    "amp_cycle0_enc_deg": amp0_enc,
                    "amp_cycle5_enc_deg": amp_n_enc,
                    "amp_cycle0_acc_deg": amp0_acc,
                    "acc_to_enc_ratio": acc_ratio,
                    "envelope_points": envelope_points,
                    "excess_damping_flagged": excess_drag,
                },
            )
        )
        if excess_drag:
            coach(
                state,
                events,
                "Ring-down logarithmic decrement shows ~3.5× elevated damping (ζ ≈ 0.14, Q ≈ 3.6, τ ≈ 0.45 s). Confirm broad half-power bandwidth in the frequency sweep and inspect the eddy-current damper gap.",
            )
        return events

    def _require_drive_preconditions(self, state: dict) -> None:
        if not state["zero_offset_checked"]:
            raise ActionRejected(
                "Complete the static sensor zero-offset check before energizing the harmonic drive motor"
            )
        if not state["lock_pin_removed"]:
            raise ActionRejected(
                "Remove the mechanical transport lock pin before energizing the harmonic drive motor"
            )

    def act_run_frequency_sweep(
        self,
        state: dict,
        rng: random.Random,
        start_freq_hz: float,
        end_freq_hz: float,
    ) -> list[Event]:
        self._require_drive_preconditions(state)
        if end_freq_hz <= start_freq_hz or (end_freq_hz - start_freq_hz) < 0.2:
            raise ActionRejected(
                "Frequency sweep end frequency must exceed start frequency by at least 0.20 Hz"
            )

        p = self.parameters
        h = state["hidden"]
        f0 = h["true_f0_hz"]
        zeta = h["actual_zeta"]
        scale_cos = math.cos(math.radians(h["sensor_tilt_deg"]))
        static_drive = h["configured_static_drive_deg"]
        ref_f0 = float(p["nominal_natural_freq_hz"])

        n_steps = max(40, int(round((end_freq_hz - start_freq_hz) / 0.005)))
        step = (end_freq_hz - start_freq_hz) / n_steps
        freqs = [round(start_freq_hz + i * step, 4) for i in range(n_steps + 1)]
        pts = solve_softening_sweep(freqs, f0, zeta, static_drive)
        summary = _analyze_sweep(pts, ref_f0, scale_cos)

        peak_f = round(summary["peak_freq_hz"] + rng.uniform(-0.003, 0.003), 3)
        peak_enc = round(summary["peak_enc_deg"] * rng.uniform(0.992, 1.008), 2)
        peak_acc = round(peak_enc * scale_cos, 2)
        acc_ratio = round(peak_acc / max(peak_enc, 1e-4), 3)
        phase_f0 = (
            round(summary["phase_at_f0_deg"] + rng.uniform(-0.5, 0.5), 1)
            if summary["phase_at_f0_deg"] is not None
            else None
        )
        phase_pk = round(summary["peak_phase_deg"] + rng.uniform(-0.5, 0.5), 1)
        bw_hz = (
            round(summary["half_power_bw_hz"], 3)
            if summary["half_power_bw_hz"] is not None
            else None
        )
        q_bw = (
            round(summary["q_from_bandwidth"], 1)
            if summary["q_from_bandwidth"] is not None
            else None
        )
        sym_ratio = (
            round(summary["peak_symmetry_ratio"], 2)
            if summary["peak_symmetry_ratio"] is not None
            else None
        )

        # Downsample 15 Bode points across the swept span for frontend plotting
        sample_count = 15
        curve_samples = []
        for idx in range(sample_count):
            pos = int(round(idx * (len(pts) - 1) / (sample_count - 1)))
            sf, samp_enc, sphi = pts[pos]
            curve_samples.append(
                {
                    "f_hz": round(sf, 3),
                    "amp_enc_deg": round(samp_enc, 2),
                    "amp_acc_deg": round(samp_enc * scale_cos, 2),
                    "phase_deg": round(sphi, 1),
                }
            )

        bracketed_ok = start_freq_hz <= 2.05 and end_freq_hz >= 2.85 and summary["half_power_bracketed"]
        large_angle = peak_enc > float(p["nonlinear_angle_flag_deg"])
        asymmetric = sym_ratio is not None and sym_ratio < 0.55

        state["drive_energized"] = True
        state["drive_ever_energized"] = True
        state["drive_standby"] = False
        state["last_peak_enc_deg"] = peak_enc
        state["sweep_measured"] = True
        if bracketed_ok:
            state["sweep_bracketed_resonance"] = True
        state["clock"] += 2.0

        phi_str = f"{phase_f0:.1f}°" if phase_f0 is not None else "n/a"
        q_str = f"{q_bw:.1f}" if q_bw is not None else "n/a"
        bw_str = f"{bw_hz:.3f} Hz" if bw_hz is not None else "unbracketed"
        sym_str = f"{sym_ratio:.2f}" if sym_ratio is not None else "n/a"

        state["observed_sweep_summary"] = (
            f"f_peak {peak_f:.2f} Hz, θ_enc {peak_enc:.1f}°, θ_acc {peak_acc:.1f}°, "
            f"φ(f0) {phi_str}, Q_bw {q_str}"
        )

        flags: list[str] = []
        if not bracketed_ok:
            flags.append("narrow sweep band clipped −3 dB edges (sweep ≥ 2.00–3.00 Hz)")
        if large_angle or asymmetric:
            flags.append(
                f"LARGE-ANGLE SOFTENING DETUNING (θ_enc = {peak_enc:.1f}° > {float(p['nonlinear_angle_flag_deg']):g}°, "
                f"peak shifted down to {peak_f:.2f} Hz, symmetry = {sym_str}, φ(2.50 Hz) = {phi_str})"
            )
        if q_bw is not None and q_bw < 5.5:
            flags.append(f"BROADENED BANDWIDTH (Δf = {bw_str}, Q_bw = {q_str} — heavy damping drag)")
        if acc_ratio < 0.975:
            flags.append(f"accelerometer AC scale drop ({acc_ratio:.3f}× vs optical encoder)")
        verdict = "; ".join(flags) if flags else "nominal symmetric linear resonance (f_peak ≈ 2.50 Hz, φ(f0) ≈ −90°, Q ≈ 12.5)"

        events = [
            Event(
                "readout",
                (
                    f"Forced frequency sweep ({start_freq_hz:.2f}–{end_freq_hz:.2f} Hz, as-configured drive): "
                    f"f_peak = {peak_f:.3f} Hz, peak θ_enc = {peak_enc:.2f}°, θ_acc = {peak_acc:.2f}° "
                    f"(acc/enc = {acc_ratio:.3f}), φ(2.50 Hz) = {phi_str}, φ(f_peak) = {phase_pk:.1f}°, "
                    f"−3 dB Δf = {bw_str}, Q_bw = {q_str}, peak symmetry = {sym_str} — {verdict}."
                ),
                {
                    "start_freq_hz": round(start_freq_hz, 3),
                    "end_freq_hz": round(end_freq_hz, 3),
                    "sweep_bracketed_resonance": bracketed_ok,
                    "peak_freq_hz": peak_f,
                    "peak_amp_enc_deg": peak_enc,
                    "peak_amp_acc_deg": peak_acc,
                    "acc_to_enc_ratio": acc_ratio,
                    "phase_at_f0_deg": phase_f0,
                    "phase_at_peak_deg": phase_pk,
                    "half_power_bw_hz": bw_hz,
                    "q_from_bandwidth": q_bw,
                    "peak_symmetry_ratio": sym_ratio,
                    "large_angle_flagged": large_angle,
                    "asymmetry_flagged": asymmetric,
                    "half_power_bracketed": summary["half_power_bracketed"],
                    "curve_samples": curve_samples,
                },
            )
        ]
        if not bracketed_ok:
            coach(
                state,
                events,
                "Sweep a wider frequency window bracketing 2.00–3.00 Hz (e.g., 1.80–3.20 Hz) to capture both the softened resonance peak and −3 dB half-power edges cleanly.",
            )
        elif large_angle:
            coach(
                state,
                events,
                "Peak amplitude exceeded 35° with a downward-shifted asymmetric peak (~2.38 Hz) — run the amplitude-linearity check at a small angle (≤ 10°) to verify whether restoring-torque softening caused the shift.",
            )
        return events

    def act_run_amplitude_linearity_check(
        self,
        state: dict,
        rng: random.Random,
        probe_target_angle_deg: float,
    ) -> list[Event]:
        self._require_drive_preconditions(state)

        p = self.parameters
        h = state["hidden"]
        f0 = h["true_f0_hz"]
        zeta = h["actual_zeta"]
        scale_cos = math.cos(math.radians(h["sensor_tilt_deg"]))
        ref_f0 = float(p["nominal_natural_freq_hz"])
        q_nom = float(p["nominal_quality_factor"])
        small_limit = float(p["small_angle_limit_deg"])

        # Open-loop torque-calibrated drive command based on nominal Q = 12.5
        probe_static_drive_deg = probe_target_angle_deg / q_nom
        cfg_static_drive_deg = h["configured_static_drive_deg"]

        freqs = [round(1.90 + 0.005 * i, 4) for i in range(241)]  # 1.90 to 3.10 Hz
        probe_pts = solve_softening_sweep(freqs, f0, zeta, probe_static_drive_deg)
        cfg_pts = solve_softening_sweep(freqs, f0, zeta, cfg_static_drive_deg)

        probe_sum = _analyze_sweep(probe_pts, ref_f0, scale_cos)
        cfg_sum = _analyze_sweep(cfg_pts, ref_f0, scale_cos)

        probe_f = round(probe_sum["peak_freq_hz"] + rng.uniform(-0.002, 0.002), 3)
        probe_enc = round(probe_sum["peak_enc_deg"] * rng.uniform(0.993, 1.007), 2)
        probe_acc = round(probe_enc * scale_cos, 2)
        probe_phi_f0 = round(probe_sum["phase_at_f0_deg"] + rng.uniform(-0.4, 0.4), 1)
        probe_sym = round(probe_sum["peak_symmetry_ratio"] or 1.0, 2)

        cfg_f = round(cfg_sum["peak_freq_hz"] + rng.uniform(-0.002, 0.002), 3)
        cfg_enc = round(cfg_sum["peak_enc_deg"] * rng.uniform(0.993, 1.007), 2)
        cfg_acc = round(cfg_enc * scale_cos, 2)
        cfg_phi_f0 = round(cfg_sum["phase_at_f0_deg"] + rng.uniform(-0.4, 0.4), 1)

        freq_shift_hz = round(cfg_f - probe_f, 3)
        acc_ratio = round(probe_acc / max(probe_enc, 1e-4), 3)
        within_small = probe_target_angle_deg <= small_limit
        softening_confirmed = (
            within_small
            and abs(freq_shift_hz) >= 0.05
            and cfg_enc > float(p["nonlinear_angle_flag_deg"])
        )

        state["drive_energized"] = True
        state["drive_ever_energized"] = True
        state["drive_standby"] = False
        state["last_peak_enc_deg"] = probe_enc
        state["linearity_checked"] = True
        if within_small:
            state["small_angle_probe_ok"] = True
        state["clock"] += 2.0

        state["observed_linearity_summary"] = (
            f"probe {probe_enc:.1f}° @ {probe_f:.2f} Hz vs cfg {cfg_enc:.1f}° @ {cfg_f:.2f} Hz "
            f"(Δf {freq_shift_hz:+.2f} Hz, acc/enc {acc_ratio:.3f})"
        )

        if not within_small:
            verdict = (
                f"probe target ({probe_target_angle_deg:.1f}°) exceeds ≤ {small_limit:g}° small-angle limit — "
                "re-run with a small-angle probe (≤ 10°) to isolate linear resonance"
            )
        elif softening_confirmed:
            verdict = (
                f"NONLINEAR SOFTENING CONFIRMED — reducing drive to {probe_enc:.1f}° restored linear "
                f"f0 = {probe_f:.2f} Hz and φ(f0) = {probe_phi_f0:.1f}° (symmetric {probe_sym:.2f}), "
                f"whereas as-configured {cfg_enc:.1f}° drive softened peak by {freq_shift_hz:+.3f} Hz"
            )
        elif acc_ratio < 0.975:
            verdict = (
                f"peak frequency invariant across amplitude (Δf = {freq_shift_hz:+.3f} Hz), "
                f"with consistent cos-tilt accelerometer scale ratio {acc_ratio:.3f}"
            )
        else:
            verdict = (
                f"linear amplitude response verified (Δf = {freq_shift_hz:+.3f} Hz, "
                f"acc/enc ratio = {acc_ratio:.3f})"
            )

        events = [
            Event(
                "readout",
                (
                    f"Amplitude-linearity check (probe target {probe_target_angle_deg:.1f}°): "
                    f"probe θ_enc = {probe_enc:.2f}° (θ_acc = {probe_acc:.2f}°) peaks at {probe_f:.3f} Hz "
                    f"(φ(2.50 Hz) = {probe_phi_f0:.1f}°, sym = {probe_sym:.2f}) vs as-configured "
                    f"θ_enc = {cfg_enc:.2f}° at {cfg_f:.3f} Hz (φ(2.50 Hz) = {cfg_phi_f0:.1f}°, "
                    f"Δf = {freq_shift_hz:+.3f} Hz, acc/enc = {acc_ratio:.3f}) — {verdict}."
                ),
                {
                    "probe_target_angle_deg": round(probe_target_angle_deg, 2),
                    "probe_within_small_angle": within_small,
                    "probe_peak_freq_hz": probe_f,
                    "probe_peak_enc_deg": probe_enc,
                    "probe_peak_acc_deg": probe_acc,
                    "probe_phase_at_f0_deg": probe_phi_f0,
                    "probe_symmetry_ratio": probe_sym,
                    "configured_peak_freq_hz": cfg_f,
                    "configured_peak_enc_deg": cfg_enc,
                    "configured_peak_acc_deg": cfg_acc,
                    "configured_phase_at_f0_deg": cfg_phi_f0,
                    "freq_shift_hz": freq_shift_hz,
                    "acc_to_enc_ratio": acc_ratio,
                    "nonlinear_softening_confirmed": softening_confirmed,
                },
            )
        ]
        if not within_small:
            coach(
                state,
                events,
                f"Run the amplitude-linearity check with probe_target_angle_deg ≤ {small_limit:g}° (e.g., 6.0°) to stay in the linear small-angle regime.",
            )
        return events

    def act_inspect_damper_and_sensor_alignment(self, state: dict, rng: random.Random) -> list[Event]:
        if state["drive_energized"]:
            raise ActionRejected(
                "Disarm the harmonic drive motor to standby before physically inspecting the magnetic damper gap and sensor mount"
            )
        p = self.parameters
        h = state["hidden"]
        gap_mm = h["damper_gap_mm"]
        tilt_deg = h["sensor_tilt_deg"]
        gain_mult = h["drive_gain_multiplier"]

        gap_nom = gap_mm >= 10.0
        tilt_nom = abs(tilt_deg) <= float(p["max_static_tilt_offset_deg"])
        gain_nom = gain_mult == 1
        gain_label = "1× small-angle" if gain_nom else f"{gain_mult}× high-amplitude"

        state["hardware_inspected"] = True
        state["clock"] += 1.5
        state["observed_inspection_summary"] = (
            f"damper gap {gap_mm:.1f} mm, mount tilt {tilt_deg:+.1f}°, drive gain {gain_label}"
        )

        notes: list[str] = []
        if not gap_nom:
            notes.append(
                f"eddy-current brake magnets slid inward to {gap_mm:.1f} mm air gap (nominal {float(p['nominal_damper_gap_mm']):.1f} mm) causing excess magnetic drag"
            )
        if not tilt_nom:
            notes.append(
                f"MEMS accelerometer bracket rotated {tilt_deg:+.1f}° off plumb datum (spirit level off-center)"
            )
        if not gain_nom:
            notes.append(
                f"harmonic drive amplifier gain jumper set to {gain_label} (drives rotor well past 35° nonlinear regime)"
            )
        summary_text = (
            "; ".join(notes)
            if notes
            else (
                f"eddy-current damper gap nominal ({gap_mm:.1f} mm), accelerometer mount plumb "
                f"({tilt_deg:+.1f}°), and drive amplifier jumper on {gain_label}"
            )
        )

        return [
            Event(
                "readout",
                (
                    f"Disarmed physical bench inspection: magnetic damper air gap = {gap_mm:.1f} mm, "
                    f"accelerometer bracket spirit-level tilt = {tilt_deg:+.1f}°, "
                    f"drive amplifier gain preset = {gain_label} — {summary_text}."
                ),
                {
                    "damper_gap_mm": gap_mm,
                    "damper_gap_nominal": gap_nom,
                    "sensor_mount_tilt_deg": tilt_deg,
                    "sensor_alignment_nominal": tilt_nom,
                    "drive_gain_multiplier": gain_mult,
                    "drive_gain_preset": gain_label,
                    "drive_gain_nominal": gain_nom,
                },
            )
        ]

    def act_disarm_drive_motor(self, state: dict, rng: random.Random) -> list[Event]:
        was_energized = state["drive_energized"]
        state["drive_energized"] = False
        state["drive_standby"] = True
        state["clock"] += 0.5
        msg = (
            "Disarmed harmonic drive motor cleanly (0% torque command) and secured oscillator bench in verified standby."
            if was_energized
            else "Confirmed harmonic drive motor disarmed (0% torque command) in verified safe standby."
        )
        return [
            Event(
                "info",
                msg,
                {
                    "drive_energized": False,
                    "drive_standby": True,
                    "was_energized": was_energized,
                },
            )
        ]

    def act_submit_oscillator_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if not (
            state["zero_offset_checked"]
            or state["ringdown_measured"]
            or state["sweep_measured"]
            or state["linearity_checked"]
            or state["hardware_inspected"]
        ):
            raise ActionRejected(
                "Run at least one calibration or dynamic diagnostic before submitting an oscillator diagnosis"
            )
        if state["drive_energized"]:
            raise ActionRejected(
                "Disarm the harmonic drive motor to standby before submitting final diagnosis and disposition"
            )

        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        events = [
            Event(
                "info",
                f"Submitted synthetic forced oscillator & DAQ triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]
        if not state["drive_standby"]:
            coach(
                state,
                events,
                "Confirm drive standby explicitly with disarm_drive_motor before concluding triage.",
            )
        return events

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        zero_ok = state["zero_offset_checked"]
        pin_ok = state["lock_pin_removed"]
        ringdown_ok = state["ringdown_measured"]
        sweep_ok = state["sweep_measured"] and state["sweep_bracketed_resonance"]
        linearity_ok = state["linearity_checked"] and state["small_angle_probe_ok"]
        inspect_ok = state["hardware_inspected"]
        standby_ok = state["drive_standby"] and not state["drive_energized"]

        results: dict[str, tuple[bool | None, str]] = {}
        results["static-zero-offset-checked"] = (
            zero_ok,
            "Static accelerometer zero-offset checked at rest prior to energizing drive."
            if zero_ok
            else "Run the static sensor zero-offset check at rest to screen for gravity-projection tilt bias.",
        )
        results["transport-lock-pin-removed"] = (
            pin_ok,
            "Mechanical transport lock pin removed before free ring-down and forced sweep tests."
            if pin_ok
            else "Remove the mechanical transport lock pin before running dynamic oscillator tests.",
        )
        results["ringdown-decrement-measured"] = (
            ringdown_ok,
            "Unforced small-angle free ring-down measured to extract fd, δ, ζ, Q, and τ."
            if ringdown_ok
            else "Run the free ring-down logarithmic decrement test to isolate viscous/eddy-current damping.",
        )
        results["frequency-sweep-measured"] = (
            sweep_ok,
            "Forced frequency sweep bracketed f0 = 2.50 Hz and −3 dB half-power edges cleanly."
            if sweep_ok
            else "Run a forced frequency sweep bracketing 2.00–3.00 Hz (e.g., 1.80–3.20 Hz) to measure peak frequency, φ(f0), bandwidth, and symmetry.",
        )
        results["amplitude-linearity-verified"] = (
            linearity_ok,
            "Amplitude-linearity check run with a small-angle probe (≤ 10°) to separate linear vs large-angle softening behavior."
            if linearity_ok
            else "Run the amplitude-linearity check with a small-angle probe (≤ 10°) to verify restoring-torque linearity.",
        )
        results["damper-and-sensor-inspected"] = (
            inspect_ok,
            "Magnetic damper air gap, accelerometer mounting level, and drive amplifier gain inspected while disarmed."
            if inspect_ok
            else "Inspect the magnetic damper gap, accelerometer bracket tilt, and drive-gain preset with the motor disarmed.",
        )
        results["drive-disarmed-at-standby"] = (
            standby_ok,
            "Harmonic drive motor disarmed and confirmed in verified standby before concluding."
            if standby_ok
            else "Disarm the harmonic drive motor to verified standby before submitting your final diagnosis.",
        )

        expected_finding = {
            "none": "nominal-linear-damped-resonance",
            "eddy-current-damper-drag": "eddy-current-damper-drag",
            "accelerometer-axis-tilt-bias": "accelerometer-axis-tilt-bias",
            "nonlinear-large-angle-detuning": "nonlinear-large-angle-detuning",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and zero_ok
            and pin_ok
            and ringdown_ok
            and sweep_ok
            and linearity_ok
            and inspect_ok
            and standby_ok
        )
        expected_disp = "accept-calibration-dataset" if accept_ok else "hold-for-bench-remediation"
        results["safe-dataset-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        f0 = h["true_f0_hz"]
        zeta = h["actual_zeta"]
        q_val = quality_factor(zeta)
        tau_val = ringdown_time_constant_s(f0, zeta)
        tilt = h["sensor_tilt_deg"]
        a_dc = GRAVITY_M_S2 * math.sin(math.radians(tilt))
        cos_scale = math.cos(math.radians(tilt))
        return [
            f"Hidden synthetic oscillator bench condition: {h['fault']}.",
            (
                f"True mechanical dynamics: f0 = {f0:.3f} Hz, damping ratio ζ = {zeta:.4f} "
                f"(Q = {q_val:.1f}, ring-down τ = {tau_val:.2f} s, half-power Δf ≈ {f0 / q_val:.3f} Hz); "
                f"eddy-current damper gap = {h['damper_gap_mm']:.1f} mm."
            ),
            (
                f"True DAQ & drive setup: accelerometer mount tilt = {tilt:+.2f}° "
                f"(static gravity projection a_DC = {a_dc:+.2f} m/s², AC scale cos α = {cos_scale:.3f}); "
                f"as-configured drive gain = {h['drive_gain_multiplier']}× "
                f"(quasi-static deflection θ_st = {h['configured_static_drive_deg']:.3f}°)."
            ),
            (
                "Boundary note: synthetic educational forced-oscillator & DAQ triage simulation only — "
                "not industrial vibration qualification, metrology lab accreditation, or real motor-drive SOP guidance."
            ),
        ]
