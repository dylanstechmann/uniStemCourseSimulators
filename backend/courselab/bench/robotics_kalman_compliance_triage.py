"""Synthetic desktop 2-DOF robot Kalman IMU, encoder latency & compliance triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "nominal",
    "imu-gyro-bias-drift",
    "encoder-latency-lag",
    "stiffness-contact-chatter",
)

EXPECTED_FINDING = {
    "nominal": "nominal",
    "imu-gyro-bias-drift": "imu-gyro-bias-drift",
    "encoder-latency-lag": "encoder-latency-lag",
    "stiffness-contact-chatter": "stiffness-contact-chatter",
}

EXPECTED_CORRECTIVE_ACTION = {
    "nominal": "confirm-estimator-and-compliance-loop-ready-for-lab-exercises",
    "imu-gyro-bias-drift": "recalibrate-imu-gyro-bias-and-enable-online-bias-state-augmentation",
    "encoder-latency-lag": "fix-encoder-dma-buffering-delay-and-reverify-step-phase-margin",
    "stiffness-contact-chatter": "lower-cartesian-contact-stiffness-and-add-impedance-damping",
}

TRACE_POINTS = 24


class RoboticsKalmanComplianceTriageModel(ProtocolModel):
    protocol_id = "robotics-kalman-imu-and-compliance-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "estop-and-torque-limits-verified",
            "static-imu-gyro-bias-checked",
            "kalman-innovation-nis-audited",
            "encoder-step-latency-swept",
            "compliant-contact-force-probed",
            "joint-tracking-rms-audited",
            "arm-parked-and-torque-disabled",
            "robotics-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic desktop 2-DOF lab-arm estimator & impedance loop baseline
        gyro_bias_deg_s = round(rng.uniform(-0.10, 0.10), 3)
        gyro_drift_deg_min = round(rng.uniform(0.05, 0.16), 2)

        mean_nis_base = round(rng.uniform(0.82, 1.22), 2)
        mean_innov_deg_base = round(rng.uniform(-0.10, 0.10), 3)
        innov_autocorr_base = round(rng.uniform(0.03, 0.14), 2)

        encoder_latency_base_ms = round(rng.uniform(2.4, 5.2), 1)
        phase_lag_base_deg = round(rng.uniform(4.2, 9.2), 1)
        overshoot_base_pct = round(rng.uniform(3.8, 8.8), 1)

        force_ripple_base_n = round(rng.uniform(0.20, 0.52), 2)
        contact_zeta_base = round(rng.uniform(0.64, 0.82), 2)
        chatter_hz_base = round(rng.uniform(1.5, 4.0), 1)

        tracking_rms_base_deg = round(rng.uniform(0.18, 0.42), 2)
        torque_margin_base_pct = round(rng.uniform(48.0, 64.0), 1)

        if fault == "imu-gyro-bias-drift":
            sign = -1.0 if rng.random() < 0.5 else 1.0
            gyro_bias_deg_s = round(sign * rng.uniform(1.40, 2.40), 3)
            gyro_drift_deg_min = round(rng.uniform(1.85, 3.30), 2)
            mean_nis_base = round(rng.uniform(4.9, 8.4), 2)
            mean_innov_deg_base = round(sign * rng.uniform(1.50, 2.55), 3)
            innov_autocorr_base = round(rng.uniform(0.68, 0.85), 2)
            tracking_rms_base_deg = round(rng.uniform(1.35, 2.15), 2)
        elif fault == "encoder-latency-lag":
            encoder_latency_base_ms = round(rng.uniform(36.0, 56.0), 1)
            phase_lag_base_deg = round(rng.uniform(42.0, 64.0), 1)
            overshoot_base_pct = round(rng.uniform(26.0, 39.0), 1)
            tracking_rms_base_deg = round(rng.uniform(1.45, 2.30), 2)
        elif fault == "stiffness-contact-chatter":
            force_ripple_base_n = round(rng.uniform(3.9, 6.2), 2)
            contact_zeta_base = round(rng.uniform(0.06, 0.15), 2)
            chatter_hz_base = round(rng.uniform(19.0, 28.5), 1)
            tracking_rms_base_deg = round(rng.uniform(1.25, 2.05), 2)

        return {
            "hidden": {
                "fault": fault,
                "gyro_bias_deg_s": gyro_bias_deg_s,
                "gyro_drift_deg_min": gyro_drift_deg_min,
                "mean_nis_base": mean_nis_base,
                "mean_innov_deg_base": mean_innov_deg_base,
                "innov_autocorr_base": innov_autocorr_base,
                "encoder_latency_base_ms": encoder_latency_base_ms,
                "phase_lag_base_deg": phase_lag_base_deg,
                "overshoot_base_pct": overshoot_base_pct,
                "force_ripple_base_n": force_ripple_base_n,
                "contact_zeta_base": contact_zeta_base,
                "chatter_hz_base": chatter_hz_base,
                "tracking_rms_base_deg": tracking_rms_base_deg,
                "torque_margin_base_pct": torque_margin_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "imu_checked": False,
            "imu_data": None,
            "nis_done": False,
            "nis_data": None,
            "latency_done": False,
            "latency_data": None,
            "contact_done": False,
            "contact_data": None,
            "tracking_done": False,
            "tracking_data": None,
            "report": None,
        }

    # Internal guards & synthetic estimator/compliance physics -----------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify E-stop chain, torque clamp, workspace boundary, and non-operational educational scope before enabling the synthetic 2-DOF robot bench"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Desktop 2-DOF arm is parked at home with motor torque disabled; re-verify E-stop and torque limits before resuming diagnostics"
            )

    def _build_innovation_trace(
        self, mean_innov_deg: float, mean_nis: float
    ) -> list[dict[str, float]]:
        """Generate a 24-sample Kalman innovation and NIS sequence."""
        points: list[dict[str, float]] = []
        drift_slope = mean_innov_deg / 12.0 if abs(mean_innov_deg) > 0.35 else 0.0
        for idx in range(TRACE_POINTS):
            osc = 0.14 * math.sin(idx * 1.35)
            innov = round(
                (drift_slope * (idx + 1) + osc) if drift_slope else (mean_innov_deg + osc),
                3,
            )
            nis = round(max(0.05, mean_nis * (0.65 + 0.35 * (idx / (TRACE_POINTS - 1)) + 0.18 * math.cos(idx * 1.1))), 2)
            points.append({"step": idx + 1, "innovation_deg": innov, "nis": nis})
        return points

    def _build_step_response(
        self, step_deg: float, latency_ms: float, overshoot_pct: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point joint step response (0–230 ms)."""
        points: list[dict[str, float]] = []
        zeta = 0.34 if overshoot_pct > 18.0 else 0.72
        omega_n = 0.042  # rad/ms
        omega_d = omega_n * math.sqrt(max(0.05, 1.0 - zeta * zeta))
        for idx in range(TRACE_POINTS):
            t_ms = round(idx * 10.0, 1)
            cmd = step_deg if t_ms >= 20.0 else 0.0
            dt = t_ms - (20.0 + latency_ms)
            if dt <= 0.0:
                enc = 0.0
            else:
                env = math.exp(-zeta * omega_n * dt)
                resp = 1.0 - env * (
                    math.cos(omega_d * dt)
                    + (zeta / math.sqrt(max(0.05, 1.0 - zeta * zeta))) * math.sin(omega_d * dt)
                )
                enc = step_deg * max(0.0, resp)
            points.append(
                {"t_ms": t_ms, "cmd_deg": round(cmd, 2), "enc_deg": round(enc, 2)}
            )
        return points

    def _build_force_trace(
        self, ripple_n: float, zeta: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point compliant contact normal-force trace (0–230 ms, target 5.0 N)."""
        points: list[dict[str, float]] = []
        target_n = 5.0
        for idx in range(TRACE_POINTS):
            t_ms = round(idx * 10.0, 1)
            if idx < 2:
                force_n = target_n * (idx / 2.0)
            else:
                dt_s = (t_ms - 20.0) / 1000.0
                decay = math.exp(-zeta * 12.0 * dt_s) if zeta >= 0.35 else math.exp(-0.4 * dt_s)
                force_n = target_n + 0.5 * ripple_n * decay * math.sin((idx - 2) * 1.45)
            points.append({"t_ms": t_ms, "force_n": round(max(0.0, force_n), 2)})
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        bias_lim = float(p["gyro_bias_limit_deg_s"])
        nis_lim = float(p["nis_limit"])
        lat_lim = float(p["encoder_latency_limit_ms"])
        lag_lim = float(p["phase_lag_limit_deg"])
        rip_lim = float(p["force_ripple_limit_n"])
        zeta_min = float(p["contact_damping_min"])
        rms_lim = float(p["tracking_rms_limit_deg"])
        torque_cap = float(p["torque_clamp_nm"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (E-stop engaged, arm at home cradle, torque = 0.0 N·m)"
        elif state["scope_verified"]:
            scope_str = f"VERIFIED (E-stop armed, {torque_cap:.1f} N·m clamp, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (E-stop, torque clamp & non-operational scope pending)"

        if state["imu_data"]:
            im = state["imu_data"]
            im_flag = "IMU GYRO BIAS DRIFT" if im["gyro_bias_alert"] else "PASS"
            imu_str = (
                f"bias = {im['gyro_bias_deg_s']:+.3f} °/s (±{bias_lim:.2f}), "
                f"drift = {im['gyro_drift_deg_min']:.2f} °/min ({im_flag})"
            )
        else:
            imu_str = "not checked"

        if state["nis_data"]:
            n = state["nis_data"]
            flags = []
            if n["rate_valid"] and (n["nis_alert"] or n["bias_innov_alert"]):
                flags.append("INNOVATION BIAS / HIGH NIS")
            elif n["nis_alert"] or n["bias_innov_alert"]:
                flags.append("NIS SHIFT (OUT-OF-WINDOW)")
            if n["over_rate"]:
                flags.append("OVER-RATE")
            elif n["under_rate"]:
                flags.append("UNDER-RATE")
            n_flag = ", ".join(flags) if flags else "PASS"
            nis_str = (
                f"{n['sample_hz']:.0f} Hz: NIS = {n['mean_nis']:.2f} (≤ {nis_lim:.2f}), "
                f"mean innov = {n['mean_innov_deg']:+.2f}° ({n_flag})"
            )
        else:
            nis_str = "not audited"

        if state["latency_data"]:
            lat = state["latency_data"]
            flags = []
            if lat["step_valid"] and (lat["latency_alert"] or lat["phase_lag_alert"]):
                flags.append("ENCODER LATENCY LAG")
            elif lat["latency_alert"] or lat["phase_lag_alert"]:
                flags.append("LAG ARTIFACT (OUT-OF-WINDOW)")
            if lat["over_step"]:
                flags.append("OVER-STEP")
            elif lat["under_step"]:
                flags.append("UNDER-STEP")
            l_flag = ", ".join(flags) if flags else "PASS"
            lat_str = (
                f"{lat['step_deg']:.0f}° step: delay = {lat['encoder_latency_ms']:.1f} ms (≤ {lat_lim:.0f}), "
                f"phase lag = {lat['phase_lag_deg']:.1f}° (≤ {lag_lim:.0f}°, {l_flag})"
            )
        else:
            lat_str = "not swept"

        if state["contact_data"]:
            c = state["contact_data"]
            flags = []
            if c["stiffness_valid"] and (c["chatter_alert"] or c["damping_alert"]):
                flags.append("CONTACT CHATTER")
            elif c["chatter_alert"] or c["damping_alert"]:
                flags.append("CHATTER (OUT-OF-WINDOW)")
            if c["over_stiffness"]:
                flags.append("OVER-STIFFNESS")
            elif c["under_stiffness"]:
                flags.append("UNDER-STIFFNESS")
            c_flag = ", ".join(flags) if flags else "PASS"
            con_str = (
                f"K = {c['stiffness_n_m']:.0f} N/m: ripple = {c['force_ripple_n']:.2f} N (≤ {rip_lim:.1f}), "
                f"ζ = {c['contact_damping_zeta']:.2f} (≥ {zeta_min:.2f}, {c_flag})"
            )
        else:
            con_str = "not probed"

        if state["tracking_data"]:
            tr = state["tracking_data"]
            tr_flag = "HIGH TRACKING RMS" if tr["tracking_alert"] else "PASS"
            trk_str = (
                f"RMS = {tr['tracking_rms_deg']:.2f}° (≤ {rms_lim:.2f}°), "
                f"torque margin = {tr['torque_margin_pct']:.1f}% ({tr_flag})"
            )
        else:
            trk_str = "not audited"

        panels = [
            {
                "title": "Synthetic 2-DOF robot Kalman estimator & compliance bench",
                "rows": [
                    ["E-stop & torque clamp scope", scope_str],
                    ["Static IMU gyro bias check", imu_str],
                    ["Kalman innovation NIS whiteness", nis_str],
                    ["Encoder step-latency & phase lag", lat_str],
                    ["Compliant contact force chatter", con_str],
                    ["Closed-loop tracking RMS margin", trk_str],
                ],
            }
        ]
        if state["imu_data"] or state["nis_data"] or state["latency_data"] or state["contact_data"]:
            rows = []
            if state["imu_data"]:
                im = state["imu_data"]
                rows.append(
                    [
                        f"Static gyro bias (limit ±{bias_lim:.2f} °/s)",
                        f"{im['gyro_bias_deg_s']:+.3f} °/s · drift {im['gyro_drift_deg_min']:.2f} °/min",
                    ]
                )
            if state["nis_data"]:
                n = state["nis_data"]
                rows.append(
                    [
                        f"Kalman NIS (cap ≤ {nis_lim:.2f}) & mean innov",
                        f"NIS {n['mean_nis']:.2f} · innov {n['mean_innov_deg']:+.2f}°",
                    ]
                )
            if state["latency_data"]:
                lat = state["latency_data"]
                rows.append(
                    [
                        f"Encoder delay (≤ {lat_lim:.0f} ms) & phase lag",
                        f"{lat['encoder_latency_ms']:.1f} ms · lag {lat['phase_lag_deg']:.1f}°",
                    ]
                )
            if state["contact_data"]:
                c = state["contact_data"]
                rows.append(
                    [
                        f"Contact force ripple (≤ {rip_lim:.1f} N) & ζ",
                        f"{c['force_ripple_n']:.2f} N · ζ {c['contact_damping_zeta']:.2f}",
                    ]
                )
            panels.append({"title": "Latest robotics estimator & compliance telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_estop_and_torque_limits(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        torque_cap = float(self.parameters["torque_clamp_nm"])
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"Hardware E-stop interlock, soft joint limits, {torque_cap:.1f} N·m actuator torque clamp, and non-operational educational scope verified "
                "(strictly a synthetic desktop 2-DOF educational robotics model — non-operational, NOT ISO 10218 / ISO/TS 15066 industrial robot safety certification "
                "and NOT physical firmware deployment).",
                {
                    "scope_verified": True,
                    "torque_clamp_nm": torque_cap,
                    "bench_parked": False,
                },
            )
        ]

    def act_run_static_imu_gyro_bias_check(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        bias_lim = float(p["gyro_bias_limit_deg_s"])
        drift_lim = float(p["gyro_drift_limit_deg_min"])

        gyro_bias_deg_s = round(h["gyro_bias_deg_s"] + rng.uniform(-0.015, 0.015), 3)
        gyro_drift_deg_min = round(max(0.01, h["gyro_drift_deg_min"] + rng.uniform(-0.02, 0.02)), 2)
        gyro_bias_alert = (abs(gyro_bias_deg_s) > bias_lim) or (gyro_drift_deg_min > drift_lim)
        imu_pass = not gyro_bias_alert

        state["imu_checked"] = True
        state["imu_data"] = {
            "gyro_bias_deg_s": gyro_bias_deg_s,
            "gyro_bias_limit_deg_s": bias_lim,
            "gyro_drift_deg_min": gyro_drift_deg_min,
            "gyro_drift_limit_deg_min": drift_lim,
            "gyro_bias_alert": gyro_bias_alert,
            "imu_pass": imu_pass,
        }
        state["clock"] += 1.0

        status = (
            f"IMU GYRO BIAS DRIFT ALERT (static rate {gyro_bias_deg_s:+.3f} °/s outside ±{bias_lim:.2f} °/s, drift {gyro_drift_deg_min:.2f} °/min!)"
            if gyro_bias_alert
            else f"PASS (static rate within ±{bias_lim:.2f} °/s, drift ≤ {drift_lim:.2f} °/min)"
        )
        events = [
            Event(
                "readout",
                f"Static zero-velocity IMU gyro bias check: rate = {gyro_bias_deg_s:+.3f} °/s, "
                f"drift = {gyro_drift_deg_min:.2f} °/min — {status}.",
                dict(state["imu_data"]),
            )
        ]
        if gyro_bias_alert:
            coach(
                state,
                events,
                f"Non-zero static gyro rate ({gyro_bias_deg_s:+.3f} °/s outside ±{bias_lim:.2f} °/s) indicates uncompensated IMU gyro bias drift — confirm growing Kalman innovation bias next.",
            )
        return events

    def act_run_kalman_innovation_nis_audit(
        self,
        state: dict,
        rng: random.Random,
        sample_hz: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        hz_min = float(p["sample_min_hz"])
        hz_max = float(p["sample_max_hz"])
        nis_lim = float(p["nis_limit"])
        innov_lim = float(p["mean_innov_limit_deg"])

        under_rate = sample_hz < hz_min
        over_rate = sample_hz > hz_max
        rate_valid = not under_rate and not over_rate

        nis_val = h["mean_nis_base"]
        innov_val = h["mean_innov_deg_base"]
        ac_val = h["innov_autocorr_base"]
        if under_rate and h["fault"] != "imu-gyro-bias-drift":
            # Coarse discretization inflates innovation covariance mismatch
            nis_val += 0.045 * (hz_min - sample_hz)
        elif over_rate and h["fault"] != "imu-gyro-bias-drift":
            # Over-polling bus contention introduces jitter
            nis_val += 0.004 * (sample_hz - hz_max)

        mean_nis = round(max(0.2, nis_val + rng.uniform(-0.08, 0.08)), 2)
        mean_innov_deg = round(innov_val + rng.uniform(-0.03, 0.03), 3)
        innov_autocorr = round(min(0.98, max(0.0, ac_val + rng.uniform(-0.02, 0.02))), 2)

        nis_alert = mean_nis > nis_lim
        bias_innov_alert = abs(mean_innov_deg) > innov_lim
        innovation_trace = self._build_innovation_trace(mean_innov_deg, mean_nis)

        state["nis_done"] = True
        state["nis_data"] = {
            "sample_hz": round(sample_hz, 1),
            "mean_nis": mean_nis,
            "nis_limit": nis_lim,
            "mean_innov_deg": mean_innov_deg,
            "mean_innov_limit_deg": innov_lim,
            "innov_autocorr": innov_autocorr,
            "nis_alert": nis_alert,
            "bias_innov_alert": bias_innov_alert,
            "under_rate": under_rate,
            "over_rate": over_rate,
            "rate_valid": rate_valid,
            "nis_pass": rate_valid and not nis_alert and not bias_innov_alert,
            "innovation_trace": innovation_trace,
        }
        state["clock"] += 1.5

        notes = []
        if under_rate:
            notes.append(f"UNDER-RATE ({sample_hz:.0f} Hz < {hz_min:.0f} Hz discretization floor)")
        elif over_rate:
            notes.append(f"OVER-RATE ({sample_hz:.0f} Hz > {hz_max:.0f} Hz real-time bus ceiling)")
        if nis_alert or bias_innov_alert:
            if rate_valid:
                notes.append(
                    f"GROWING INNOVATION BIAS / HIGH NIS (NIS = {mean_nis:.2f} > {nis_lim:.2f}, mean innov = {mean_innov_deg:+.2f}°!)"
                )
            else:
                notes.append(
                    f"ELEVATED NIS ({mean_nis:.2f} > {nis_lim:.2f} due to out-of-window estimator sample rate)"
                )
        if not notes:
            notes.append(
                f"PASS (white innovations: NIS ≤ {nis_lim:.2f}, |mean innov| ≤ {innov_lim:.2f}°)"
            )

        events = [
            Event(
                "readout",
                f"Kalman innovation NIS whiteness audit @ {sample_hz:.0f} Hz (24 samples): "
                f"mean NIS = {mean_nis:.2f}, mean innovation = {mean_innov_deg:+.2f}°, lag-1 autocorr = {innov_autocorr:.2f} — {'; '.join(notes)}.",
                dict(state["nis_data"]),
            )
        ]
        if not rate_valid:
            coach(
                state,
                events,
                f"Run the Kalman innovation audit inside the rated {hz_min:.0f}–{hz_max:.0f} Hz loop window (e.g. 200 Hz) to avoid discretization mismatch or bus overrun jitter.",
            )
        elif nis_alert or bias_innov_alert:
            coach(
                state,
                events,
                f"Mean NIS ({mean_nis:.2f}) and innovation bias ({mean_innov_deg:+.2f}°) breached whiteness bounds alongside non-zero static gyro bias — classic uncompensated IMU gyro bias drift.",
            )
        return events

    def act_sweep_encoder_step_latency(
        self,
        state: dict,
        rng: random.Random,
        step_deg: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["nis_done"]:
            raise ActionRejected(
                "Run the Kalman innovation NIS whiteness audit before commanding the encoder step-latency sweep"
            )
        h = state["hidden"]
        p = self.parameters
        s_min = float(p["step_min_deg"])
        s_max = float(p["step_max_deg"])
        lat_lim = float(p["encoder_latency_limit_ms"])
        lag_lim = float(p["phase_lag_limit_deg"])

        under_step = step_deg < s_min
        over_step = step_deg > s_max
        step_valid = not under_step and not over_step

        lat_val = h["encoder_latency_base_ms"]
        lag_val = h["phase_lag_base_deg"]
        os_val = h["overshoot_base_pct"]
        if over_step and h["fault"] != "encoder-latency-lag":
            # Large step hits torque slew saturation, adding apparent delay and overshoot
            lat_val += 0.65 * (step_deg - s_max)
            lag_val += 0.85 * (step_deg - s_max)
            os_val += 0.55 * (step_deg - s_max)

        encoder_latency_ms = round(max(0.5, lat_val + rng.uniform(-0.4, 0.4)), 1)
        phase_lag_deg = round(max(1.0, lag_val + rng.uniform(-0.8, 0.8)), 1)
        overshoot_pct = round(max(0.5, os_val + rng.uniform(-0.8, 0.8)), 1)
        latency_alert = encoder_latency_ms > lat_lim
        phase_lag_alert = phase_lag_deg > lag_lim
        step_response = self._build_step_response(step_deg, encoder_latency_ms, overshoot_pct)

        state["latency_done"] = True
        state["latency_data"] = {
            "step_deg": round(step_deg, 1),
            "encoder_latency_ms": encoder_latency_ms,
            "encoder_latency_limit_ms": lat_lim,
            "phase_lag_deg": phase_lag_deg,
            "phase_lag_limit_deg": lag_lim,
            "overshoot_pct": overshoot_pct,
            "latency_alert": latency_alert,
            "phase_lag_alert": phase_lag_alert,
            "under_step": under_step,
            "over_step": over_step,
            "step_valid": step_valid,
            "latency_pass": step_valid and not latency_alert and not phase_lag_alert,
            "step_response": step_response,
        }
        state["clock"] += 1.5

        notes = []
        if under_step:
            notes.append(f"UNDER-STEP ({step_deg:.0f}° < {s_min:.0f}° quantization floor)")
        elif over_step:
            notes.append(f"OVER-STEP ({step_deg:.0f}° > {s_max:.0f}° linear torque-slew ceiling)")
        if latency_alert or phase_lag_alert:
            if step_valid:
                notes.append(
                    f"ENCODER LATENCY LAG (delay {encoder_latency_ms:.1f} ms > {lat_lim:.0f} ms, phase lag {phase_lag_deg:.1f}° > {lag_lim:.0f}°!)"
                )
            else:
                notes.append(
                    f"APPARENT SLEW LAG (delay {encoder_latency_ms:.1f} ms, lag {phase_lag_deg:.1f}° due to out-of-window step amplitude)"
                )
        if not notes:
            notes.append(
                f"PASS (delay ≤ {lat_lim:.0f} ms, phase lag ≤ {lag_lim:.0f}°)"
            )

        events = [
            Event(
                "readout",
                f"Encoder step-latency sweep @ {step_deg:.0f}° command (24-pt response): "
                f"delay = {encoder_latency_ms:.1f} ms, phase lag = {phase_lag_deg:.1f}°, overshoot = {overshoot_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["latency_data"]),
            )
        ]
        if not step_valid:
            coach(
                state,
                events,
                f"Command a small-signal step inside the rated {s_min:.0f}–{s_max:.0f}° window (e.g. 20°) to measure pure encoder transport latency without quantization noise or torque slew saturation.",
            )
        elif latency_alert or phase_lag_alert:
            coach(
                state,
                events,
                f"Encoder feedback delay ({encoder_latency_ms:.1f} ms > {lat_lim:.0f} ms) and crossover phase lag ({phase_lag_deg:.1f}°) confirm encoder-latency lag while static gyro bias stays nominal.",
            )
        return events

    def act_probe_compliant_contact_force(
        self,
        state: dict,
        rng: random.Random,
        stiffness_n_m: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["latency_done"]:
            raise ActionRejected(
                "Complete the encoder step-latency sweep before probing compliant contact force stability"
            )
        h = state["hidden"]
        p = self.parameters
        k_min = float(p["stiffness_min_n_m"])
        k_max = float(p["stiffness_max_n_m"])
        rip_lim = float(p["force_ripple_limit_n"])
        zeta_min = float(p["contact_damping_min"])

        under_stiffness = stiffness_n_m < k_min
        over_stiffness = stiffness_n_m > k_max
        stiffness_valid = not under_stiffness and not over_stiffness

        rip_val = h["force_ripple_base_n"]
        zeta_val = h["contact_zeta_base"]
        hz_val = h["chatter_hz_base"]

        if over_stiffness and h["fault"] != "stiffness-contact-chatter":
            # Excessive commanded stiffness drives contact bounce even on a healthy impedance loop
            excess = (stiffness_n_m - k_max) / 100.0
            rip_val = min(6.5, rip_val + 0.72 * excess)
            zeta_val = max(0.10, zeta_val - 0.12 * excess)
            hz_val = min(30.0, hz_val + 3.5 * excess)

        force_ripple_n = round(max(0.05, rip_val + rng.uniform(-0.08, 0.08)), 2)
        contact_damping_zeta = round(max(0.03, min(1.0, zeta_val + rng.uniform(-0.02, 0.02))), 2)
        chatter_hz = round(max(0.5, hz_val + rng.uniform(-0.5, 0.5)), 1)
        chatter_alert = force_ripple_n > rip_lim
        damping_alert = contact_damping_zeta < zeta_min
        force_trace = self._build_force_trace(force_ripple_n, contact_damping_zeta)

        state["contact_done"] = True
        state["contact_data"] = {
            "stiffness_n_m": round(stiffness_n_m, 1),
            "force_ripple_n": force_ripple_n,
            "force_ripple_limit_n": rip_lim,
            "contact_damping_zeta": contact_damping_zeta,
            "contact_damping_min": zeta_min,
            "chatter_hz": chatter_hz,
            "chatter_alert": chatter_alert,
            "damping_alert": damping_alert,
            "under_stiffness": under_stiffness,
            "over_stiffness": over_stiffness,
            "stiffness_valid": stiffness_valid,
            "contact_pass": stiffness_valid and not chatter_alert and not damping_alert,
            "force_trace": force_trace,
        }
        state["clock"] += 1.5

        notes = []
        if under_stiffness:
            notes.append(f"UNDER-STIFFNESS ({stiffness_n_m:.0f} N/m < {k_min:.0f} N/m contact-preload floor)")
        elif over_stiffness:
            notes.append(f"OVER-STIFFNESS ({stiffness_n_m:.0f} N/m > {k_max:.0f} N/m impedance stability ceiling)")
        if chatter_alert or damping_alert:
            if stiffness_valid:
                notes.append(
                    f"STIFFNESS CONTACT CHATTER (ripple {force_ripple_n:.2f} N > {rip_lim:.1f} N @ {chatter_hz:.1f} Hz, ζ = {contact_damping_zeta:.2f} < {zeta_min:.2f}!)"
                )
            else:
                notes.append(
                    f"CONTACT OSCILLATION (ripple {force_ripple_n:.2f} N, ζ = {contact_damping_zeta:.2f} due to out-of-window commanded stiffness)"
                )
        if not notes:
            notes.append(
                f"PASS (damped contact: ripple ≤ {rip_lim:.1f} N, ζ ≥ {zeta_min:.2f})"
            )

        events = [
            Event(
                "readout",
                f"Compliant contact-force probe @ K = {stiffness_n_m:.0f} N/m (24-pt trace): "
                f"force ripple = {force_ripple_n:.2f} N, ζ = {contact_damping_zeta:.2f}, freq = {chatter_hz:.1f} Hz — {'; '.join(notes)}.",
                dict(state["contact_data"]),
            )
        ]
        if not stiffness_valid:
            coach(
                state,
                events,
                f"Probe compliant contact inside the safe {k_min:.0f}–{k_max:.0f} N/m virtual stiffness window (e.g. 300 N/m) to evaluate intrinsic loop stability without commanding excessive contact stiffness.",
            )
        elif chatter_alert or damping_alert:
            coach(
                state,
                events,
                f"Sustained contact force chatter ({force_ripple_n:.2f} N @ {chatter_hz:.1f} Hz, ζ = {contact_damping_zeta:.2f}) occurred inside the nominal stiffness window while estimator innovations remained white — signature of stiffness-contact chatter.",
            )
        return events

    def act_audit_joint_tracking_rms_margin(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["contact_done"]:
            raise ActionRejected(
                "Run the compliant contact-force probe before auditing closed-loop joint tracking RMS and torque margin"
            )
        h = state["hidden"]
        p = self.parameters
        rms_lim = float(p["tracking_rms_limit_deg"])
        margin_min = float(p["torque_margin_min_pct"])

        tracking_rms_deg = round(max(0.05, h["tracking_rms_base_deg"] + rng.uniform(-0.04, 0.04)), 2)
        torque_margin_pct = round(min(90.0, max(5.0, h["torque_margin_base_pct"] + rng.uniform(-2.0, 2.0))), 1)
        tracking_alert = tracking_rms_deg > rms_lim
        margin_alert = torque_margin_pct < margin_min
        tracking_pass = not tracking_alert and not margin_alert

        state["tracking_done"] = True
        state["tracking_data"] = {
            "tracking_rms_deg": tracking_rms_deg,
            "tracking_rms_limit_deg": rms_lim,
            "torque_margin_pct": torque_margin_pct,
            "torque_margin_min_pct": margin_min,
            "tracking_alert": tracking_alert,
            "margin_alert": margin_alert,
            "tracking_pass": tracking_pass,
        }
        state["clock"] += 1.0

        status = (
            f"ELEVATED TRACKING RMS ({tracking_rms_deg:.2f}° > {rms_lim:.2f}° target)"
            if tracking_alert
            else f"PASS (RMS ≤ {rms_lim:.2f}°, torque headroom ≥ {margin_min:.0f}%)"
        )
        return [
            Event(
                "readout",
                f"Closed-loop joint tracking RMS & torque headroom audit: RMS error = {tracking_rms_deg:.2f}°, "
                f"torque headroom = {torque_margin_pct:.1f}% — {status}.",
                dict(state["tracking_data"]),
            )
        ]

    def act_engage_estop_and_park_arm_home(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Desktop 2-DOF arm smoothly homed to cradle, actuator torques disabled (0.0 N·m), and E-stop engaged in safe standby."
            if was_armed
            else "Confirmed desktop 2-DOF arm is parked at home cradle with 0.0 N·m torque and E-stop engaged."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_robotics_triage(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        corrective_action: str,
    ) -> list[Event]:
        state["report"] = {
            "finding": finding,
            "corrective_action": corrective_action,
        }
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted robotics Kalman/IMU & compliance triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        bias_lim = float(p["gyro_bias_limit_deg_s"])
        hz_min = float(p["sample_min_hz"])
        hz_max = float(p["sample_max_hz"])
        nis_lim = float(p["nis_limit"])
        s_min = float(p["step_min_deg"])
        s_max = float(p["step_max_deg"])
        lat_lim = float(p["encoder_latency_limit_ms"])
        lag_lim = float(p["phase_lag_limit_deg"])
        k_min = float(p["stiffness_min_n_m"])
        k_max = float(p["stiffness_max_n_m"])
        rip_lim = float(p["force_ripple_limit_n"])
        zeta_min = float(p["contact_damping_min"])
        rms_lim = float(p["tracking_rms_limit_deg"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["estop-and-torque-limits-verified"] = (
            state["scope_verified"],
            "Verified E-stop chain, joint torque clamp, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify E-stop, torque limits, and non-operational educational scope before enabling the synthetic 2-DOF arm.",
        )

        results["static-imu-gyro-bias-checked"] = (
            state["imu_checked"],
            f"Checked static IMU gyro bias ({state['imu_data']['gyro_bias_deg_s']:+.3f} °/s, limit ±{bias_lim:.2f} °/s; drift {state['imu_data']['gyro_drift_deg_min']:.2f} °/min)."
            if state["imu_checked"] and state["imu_data"]
            else f"Check static zero-velocity IMU gyro bias (limit ±{bias_lim:.2f} °/s).",
        )

        nis_ok = bool(state["nis_done"] and state["nis_data"] and state["nis_data"]["rate_valid"])
        if nis_ok and state["nis_data"]:
            n = state["nis_data"]
            nis_detail = (
                f"Audited Kalman innovation NIS inside rated loop-rate window (NIS = {n['mean_nis']:.2f}, limit ≤ {nis_lim:.2f}; mean innov = {n['mean_innov_deg']:+.2f}°)."
            )
        elif state["nis_done"]:
            nis_detail = (
                f"Audited Kalman NIS, but sample rate was outside the rated {hz_min:.0f}–{hz_max:.0f} Hz window."
            )
        else:
            nis_detail = (
                f"Run Kalman innovation NIS whiteness audit inside the rated {hz_min:.0f}–{hz_max:.0f} Hz loop-rate window."
            )
        results["kalman-innovation-nis-audited"] = (nis_ok, nis_detail)

        lat_ok = bool(state["latency_done"] and state["latency_data"] and state["latency_data"]["step_valid"])
        if lat_ok and state["latency_data"]:
            lat = state["latency_data"]
            lat_detail = (
                f"Swept encoder step latency within linear amplitude window (delay = {lat['encoder_latency_ms']:.1f} ms, limit ≤ {lat_lim:.0f} ms; phase lag = {lat['phase_lag_deg']:.1f}°, limit ≤ {lag_lim:.0f}°)."
            )
        elif state["latency_done"]:
            lat_detail = (
                f"Swept encoder step latency, but step amplitude was outside the rated {s_min:.0f}–{s_max:.0f}° window."
            )
        else:
            lat_detail = (
                f"Sweep encoder step latency inside the rated {s_min:.0f}–{s_max:.0f}° step-amplitude window."
            )
        results["encoder-step-latency-swept"] = (lat_ok, lat_detail)

        con_ok = bool(state["contact_done"] and state["contact_data"] and state["contact_data"]["stiffness_valid"])
        if con_ok and state["contact_data"]:
            c = state["contact_data"]
            con_detail = (
                f"Probed compliant contact force within rated stiffness window (ripple = {c['force_ripple_n']:.2f} N, limit ≤ {rip_lim:.1f} N; ζ = {c['contact_damping_zeta']:.2f}, floor ≥ {zeta_min:.2f})."
            )
        elif state["contact_done"]:
            con_detail = (
                f"Probed compliant contact force, but commanded stiffness was outside the safe {k_min:.0f}–{k_max:.0f} N/m window."
            )
        else:
            con_detail = (
                f"Probe compliant contact force stability inside the safe {k_min:.0f}–{k_max:.0f} N/m stiffness window."
            )
        results["compliant-contact-force-probed"] = (con_ok, con_detail)

        results["joint-tracking-rms-audited"] = (
            state["tracking_done"],
            f"Audited closed-loop joint tracking RMS ({state['tracking_data']['tracking_rms_deg']:.2f}°, limit ≤ {rms_lim:.2f}°) and torque margin ({state['tracking_data']['torque_margin_pct']:.1f}%)."
            if state["tracking_done"] and state["tracking_data"]
            else f"Audit closed-loop joint tracking RMS (limit ≤ {rms_lim:.2f}°) and actuator torque headroom.",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["arm-parked-and-torque-disabled"] = (
            park_safe,
            "Homed desktop 2-DOF arm to cradle, disabled motor torques (0.0 N·m), and engaged E-stop safe standby."
            if park_safe
            else "Park the desktop 2-DOF arm at home cradle with torque disabled (0.0 N·m) before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["robotics-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["imu_checked"]
            and nis_ok
            and lat_ok
            and con_ok
            and state["tracking_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete estimator/compliance diagnostics and safe E-stop park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky innovation, step-response, and force arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_nis_idx: int | None = None
        last_lat_idx: int | None = None
        last_con_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_kalman_innovation_nis_audit":
                last_nis_idx = idx
            elif name == "sweep_encoder_step_latency":
                last_lat_idx = idx
            elif name == "probe_compliant_contact_force":
                last_con_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_kalman_innovation_nis_audit" and idx != last_nis_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("innovation_trace", None)
            elif name == "sweep_encoder_step_latency" and idx != last_lat_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("step_response", None)
            elif name == "probe_compliant_contact_force" and idx != last_con_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("force_trace", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden robotics estimator & compliance state: {h['fault']}.",
            (
                f"True IMU & Kalman state: static gyro bias = {h['gyro_bias_deg_s']:+.3f} °/s, "
                f"NIS = {h['mean_nis_base']:.2f}, mean innovation = {h['mean_innov_deg_base']:+.2f}°."
            ),
            (
                f"True encoder & contact state: encoder latency = {h['encoder_latency_base_ms']:.1f} ms, "
                f"phase lag = {h['phase_lag_base_deg']:.1f}°, contact ripple = {h['force_ripple_base_n']:.2f} N, "
                f"ζ = {h['contact_zeta_base']:.2f}."
            ),
        ]
