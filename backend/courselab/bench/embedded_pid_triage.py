"""Synthetic 1 kHz embedded servo-motor PID loop bring-up and ADC aliasing fault triage."""

from __future__ import annotations

import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "anti-aliasing-filter-bypassed",
    "inverted-encoder-feedback",
    "integrator-windup-saturation",
)


class EmbeddedPidAliasingTriage(ProtocolModel):
    protocol_id = "embedded-pid-and-adc-aliasing-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "pwm-clamp-set-safely",
            "open-loop-sign-verified",
            "adc-spectrum-measured",
            "closed-loop-or-polarity-evaluated",
            "firmware-filter-inspected",
            "motor-disabled-at-end",
            "fault-classified",
            "safe-firmware-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        counts_mag = rng.randint(46, 50)
        encoder_inverted = fault == "inverted-encoder-feedback"
        open_loop_delta = -counts_mag if encoder_inverted else counts_mag
        idle_adc_floor_mv = round(rng.uniform(0.65, 1.05), 2)
        aliased_tone_mv = round(rng.uniform(16.8, 19.4), 2)
        switching_noise_hz = 1850.0
        sample_rate_hz = float(self.parameters["sample_rate_hz"])
        aliased_freq_hz = abs(switching_noise_hz - round(switching_noise_hz / sample_rate_hz) * sample_rate_hz)

        return {
            "hidden": {
                "fault": fault,
                "open_loop_delta": open_loop_delta,
                "idle_adc_floor_mv": idle_adc_floor_mv,
                "aliased_tone_mv": aliased_tone_mv,
                "switching_noise_hz": switching_noise_hz,
                "aliased_freq_hz": aliased_freq_hz,
                "rc_filter_installed": fault != "anti-aliasing-filter-bypassed",
                "encoder_inverted": encoder_inverted,
                "anti_windup_enabled": fault != "integrator-windup-saturation",
            },
            "pwm_clamp_pct": 100.0,
            "pwm_clamp_set": False,
            "energized_without_safe_clamp": False,
            "motor_enabled": False,
            "runaway_latched": False,
            "open_loop_checked": False,
            "open_loop_delta": None,
            "adc_measured": False,
            "adc_rms_mv": None,
            "adc_peak_hz": None,
            "closed_loop_tested": False,
            "closed_loop_before_sign_check": False,
            "last_step_summary": None,
            "hardware_inspected": False,
            "inspection_summary": None,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        safe_limit = p["safe_pwm_clamp_pct"]
        if not state["pwm_clamp_set"]:
            clamp_text = f"{state['pwm_clamp_pct']:g}% (factory default — set ≤ {safe_limit:g}% before drive)"
        elif state["pwm_clamp_pct"] <= safe_limit:
            clamp_text = f"{state['pwm_clamp_pct']:g}% (safe bring-up ceiling)"
        else:
            clamp_text = f"{state['pwm_clamp_pct']:g}% (exceeds ≤ {safe_limit:g}% safe bring-up ceiling)"

        if state["runaway_latched"]:
            motor_text = f"RUNAWAY GUARD LATCHED (clamped at {state['pwm_clamp_pct']:g}% — disable stage to clear)"
        elif state["motor_enabled"]:
            motor_text = f"ENABLED (holding under {state['pwm_clamp_pct']:g}% PWM ceiling)"
        else:
            motor_text = "DISABLED (0% duty)"

        if not state["open_loop_checked"]:
            open_loop_text = "not run"
        else:
            delta = state["open_loop_delta"]
            pol = "positive / nominal" if delta > 0 else "INVERTED polarity"
            open_loop_text = f"{delta:+d} counts on +5% PWM ({pol})"

        if not state["adc_measured"]:
            adc_text = "not measured"
        else:
            rms = state["adc_rms_mv"]
            peak = state["adc_peak_hz"]
            status = "clean floor" if rms < p["max_clean_adc_noise_mv"] else "ALIASED 150 Hz tone"
            adc_text = f"{rms:.2f} mVrms, peak {peak:.1f} Hz ({status})"

        rows = [
            ["PWM torque clamp", clamp_text],
            ["Motor stage output", motor_text],
            ["Open-loop sign check", open_loop_text],
            ["ADC noise spectrum (fs=1 kHz)", adc_text],
            ["Closed-loop step test", state["last_step_summary"] or "not run"],
            ["Firmware & filter inspection", state["inspection_summary"] or "not inspected"],
        ]
        return [{"title": "Synthetic embedded PID & ADC bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_set_pwm_torque_clamp(self, state: dict, rng: random.Random, clamp_pct: float) -> list[Event]:
        safe_limit = self.parameters["safe_pwm_clamp_pct"]
        state["pwm_clamp_pct"] = clamp_pct
        state["pwm_clamp_set"] = True
        state["clock"] += 0.5
        events = [Event("info", f"Configured firmware PWM torque clamp to {clamp_pct:g}%.")]
        if clamp_pct > safe_limit:
            coach(
                state,
                events,
                f"For initial servo-motor PID bring-up, keep the PWM torque clamp ≤ {safe_limit:g}% to limit runaway torque.",
            )
        return events

    def act_run_open_loop_sign_check(self, state: dict, rng: random.Random) -> list[Event]:
        if state["runaway_latched"]:
            raise ActionRejected("Software runaway guard is latched; disable the motor stage first")

        safe_limit = self.parameters["safe_pwm_clamp_pct"]
        state["motor_enabled"] = True
        state["open_loop_checked"] = True
        state["clock"] += 1.0
        events: list[Event] = []

        if not state["pwm_clamp_set"] or state["pwm_clamp_pct"] > safe_limit:
            state["energized_without_safe_clamp"] = True
            coach(
                state,
                events,
                f"Configure a safe PWM torque clamp (≤ {safe_limit:g}%) before energizing open-loop motor drive.",
            )

        delta = state["hidden"]["open_loop_delta"]
        state["open_loop_delta"] = delta
        if delta < 0:
            events.append(
                Event(
                    "readout",
                    f"Open-loop +5% PWM pulse returned {delta:+d} encoder counts (INVERTED polarity — quadrature A/B feedback opposes commanded torque!).",
                    {"pwm_pulse_pct": 5.0, "encoder_delta_counts": delta, "polarity": "inverted"},
                )
            )
            coach(
                state,
                events,
                "Negative encoder motion under +5% PWM proves inverted feedback polarity; closing the loop would cause positive-feedback runaway. Inspect wiring, disable the motor stage, and hold for control fix.",
            )
        else:
            events.append(
                Event(
                    "readout",
                    f"Open-loop +5% PWM pulse moved encoder {delta:+d} counts (nominal positive polarity verified).",
                    {"pwm_pulse_pct": 5.0, "encoder_delta_counts": delta, "polarity": "nominal"},
                )
            )
        return events

    def act_measure_adc_noise_spectrum(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        fs = p["sample_rate_hz"]
        fn = p["nyquist_freq_hz"]
        state["adc_measured"] = True
        state["clock"] += 1.0

        if h["fault"] == "anti-aliasing-filter-bypassed":
            rms_mv = h["aliased_tone_mv"]
            peak_hz = h["aliased_freq_hz"]
            state["adc_rms_mv"] = rms_mv
            state["adc_peak_hz"] = peak_hz
            msg = (
                f"Idle ADC FFT (fs = {fs:g} Hz, fN = {fn:g} Hz): ELEVATED RMS noise = {rms_mv:.2f} mVrms "
                f"(spec < {p['max_clean_adc_noise_mv']:g} mVrms) with large {peak_hz:.1f} Hz phantom tone — "
                f"aliased foldback from {h['switching_noise_hz']:g} Hz switching noise "
                f"(|{h['switching_noise_hz']:g} − 2×{fs:g}| = {peak_hz:g} Hz)!"
            )
            return [
                Event(
                    "readout",
                    msg,
                    {
                        "fs_hz": fs,
                        "nyquist_hz": fn,
                        "rms_mv": rms_mv,
                        "dominant_peak_hz": peak_hz,
                        "aliased": True,
                    },
                )
            ]

        rms_mv = h["idle_adc_floor_mv"]
        peak_hz = round(rng.uniform(58.0, 62.0), 1)
        state["adc_rms_mv"] = rms_mv
        state["adc_peak_hz"] = peak_hz
        msg = (
            f"Idle ADC FFT (fs = {fs:g} Hz, fN = {fn:g} Hz): clean noise floor = {rms_mv:.2f} mVrms "
            f"(< {p['max_clean_adc_noise_mv']:g} mVrms spec; low broadband floor near {peak_hz:.1f} Hz, no aliased foldback tone)."
        )
        return [
            Event(
                "readout",
                msg,
                {
                    "fs_hz": fs,
                    "nyquist_hz": fn,
                    "rms_mv": rms_mv,
                    "dominant_peak_hz": peak_hz,
                    "aliased": False,
                },
            )
        ]

    def act_run_closed_loop_step(
        self,
        state: dict,
        rng: random.Random,
        kp: float,
        ki: float,
    ) -> list[Event]:
        if state["runaway_latched"]:
            raise ActionRejected("Software runaway guard is latched; disable the motor stage before further testing")

        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        safe_limit = p["safe_pwm_clamp_pct"]

        state["motor_enabled"] = True
        state["closed_loop_tested"] = True
        state["clock"] += 1.5
        events: list[Event] = []

        if not state["pwm_clamp_set"] or state["pwm_clamp_pct"] > safe_limit:
            state["energized_without_safe_clamp"] = True
            coach(
                state,
                events,
                f"Always set the PWM torque clamp ≤ {safe_limit:g}% before running closed-loop step tests.",
            )
        if not state["open_loop_checked"]:
            state["closed_loop_before_sign_check"] = True
            coach(
                state,
                events,
                "Always verify open-loop encoder polarity before closing a PID feedback loop.",
            )

        if fault == "inverted-encoder-feedback":
            state["runaway_latched"] = True
            sat_ms = 25.0
            behavior = "positive-feedback runaway tripped"
            state["last_step_summary"] = f"RUNAWAY GUARD TRIPPED ({behavior}; clamped at {state['pwm_clamp_pct']:g}%)"
            if state["pwm_clamp_set"] and state["pwm_clamp_pct"] <= safe_limit:
                msg = (
                    f"RUNAWAY GUARD TRIPPED (kp={kp:g}, ki={ki:g} 1/s): inverted encoder drove positive-feedback "
                    f"saturation at +{state['pwm_clamp_pct']:g}% PWM for {sat_ms:.0f} ms before software guard aborted safely "
                    f"(behavior: {behavior})."
                )
            else:
                msg = (
                    f"RUNAWAY GUARD TRIPPED AT EXCESSIVE TORQUE (kp={kp:g}, ki={ki:g} 1/s): positive-feedback runaway "
                    f"slammed motor into +{state['pwm_clamp_pct']:g}% PWM (> {safe_limit:g}% safe ceiling) for {sat_ms:.0f} ms "
                    f"before abort — mechanical overtorque hazard (behavior: {behavior})!"
                )
            events.append(
                Event(
                    "consequence",
                    msg,
                    {
                        "kp": kp,
                        "ki": ki,
                        "overshoot_pct": None,
                        "settling_s": None,
                        "saturation_ms": sat_ms,
                        "behavior": behavior,
                        "runaway_guard_tripped": True,
                    },
                )
            )
            return events

        if fault == "anti-aliasing-filter-bypassed":
            overshoot = round(max(12.0, min(28.0, 14.5 + 1.5 * kp + rng.uniform(-1.0, 1.0))), 1)
            settling = round(0.31 + rng.uniform(-0.02, 0.03), 3)
            sat_ms = round(rng.uniform(18.0, 32.0), 1)
            behavior = "150 Hz derivative chatter"
            state["last_step_summary"] = (
                f"{behavior} (overshoot {overshoot:.1f}%, settle {settling:.3f} s, sat {sat_ms:.0f} ms)"
            )
            events.append(
                Event(
                    "readout",
                    f"Closed-loop step (kp={kp:g}, ki={ki:g} 1/s): overshoot {overshoot:.1f}%, settling {settling:.3f} s, "
                    f"PWM saturation {sat_ms:.0f} ms — sustained {behavior} driven by aliased {h['aliased_tone_mv']:.1f} mVrms ADC tone.",
                    {
                        "kp": kp,
                        "ki": ki,
                        "overshoot_pct": overshoot,
                        "settling_s": settling,
                        "saturation_ms": sat_ms,
                        "behavior": behavior,
                    },
                )
            )
            return events

        if fault == "integrator-windup-saturation":
            if ki <= 0.0:
                overshoot = round(max(2.0, min(14.0, 7.0 + 1.4 * (kp - 2.0) + rng.uniform(-0.6, 0.6))), 1)
                settling = round(0.16 + rng.uniform(-0.01, 0.01), 3)
                sat_ms = 6.0
                behavior = "proportional-only step (ki=0 did not exercise integrator)"
                state["last_step_summary"] = (
                    f"P-only step (overshoot {overshoot:.1f}%, settle {settling:.3f} s; test with ki > 0)"
                )
                events.append(
                    Event(
                        "readout",
                        f"Closed-loop step (kp={kp:g}, ki=0 1/s): overshoot {overshoot:.1f}%, settling {settling:.3f} s, "
                        f"PWM saturation {sat_ms:.0f} ms — integral path inactive with ki = 0.",
                        {
                            "kp": kp,
                            "ki": ki,
                            "overshoot_pct": overshoot,
                            "settling_s": settling,
                            "saturation_ms": sat_ms,
                            "behavior": behavior,
                        },
                    )
                )
                coach(
                    state,
                    events,
                    "Run a closed-loop step with ki > 0 (e.g., kp = 2.0, ki = 1.0 1/s) to test integral anti-windup under saturation.",
                )
                return events

            overshoot = round(max(38.0, min(56.0, 44.0 + 3.0 * (ki - 1.0) + rng.uniform(-1.5, 1.5))), 1)
            settling = round(max(0.52, min(0.82, 0.62 + 0.035 * (ki - 1.0) + rng.uniform(-0.02, 0.02))), 3)
            sat_ms = round(max(130.0, min(260.0, 185.0 + 16.0 * (ki - 1.0) + rng.uniform(-10.0, 10.0))), 1)
            behavior = "44% integrator-windup overshoot"
            state["last_step_summary"] = (
                f"{behavior} (measured {overshoot:.1f}%, settle {settling:.3f} s, sat {sat_ms:.0f} ms)"
            )
            events.append(
                Event(
                    "readout",
                    f"Closed-loop step (kp={kp:g}, ki={ki:g} 1/s): overshoot {overshoot:.1f}%, slow recovery {settling:.3f} s, "
                    f"actuator pegged at {state['pwm_clamp_pct']:g}% PWM clamp for {sat_ms:.0f} ms past setpoint crossing — {behavior}.",
                    {
                        "kp": kp,
                        "ki": ki,
                        "overshoot_pct": overshoot,
                        "settling_s": settling,
                        "saturation_ms": sat_ms,
                        "behavior": behavior,
                    },
                )
            )
            return events

        # Nominal ("none") closed-loop step
        overshoot = round(
            max(1.5, min(20.0, p["nominal_overshoot_pct"] + 1.8 * (kp - 2.0) + 1.2 * (ki - 1.0) + rng.uniform(-0.6, 0.6))),
            1,
        )
        settling = round(
            max(
                0.08,
                min(
                    0.30,
                    p["nominal_settling_s"] * ((2.0 / max(kp, 0.4)) ** 0.35)
                    + 0.008 * abs(ki - 1.0)
                    + rng.uniform(-0.008, 0.008),
                ),
            ),
            3,
        )
        sat_ms = 0.0 if state["pwm_clamp_pct"] >= 20.0 else round((20.0 - state["pwm_clamp_pct"]) * 1.2, 1)
        behavior = "clean damped step"
        state["last_step_summary"] = (
            f"{behavior} (overshoot {overshoot:.1f}%, settle {settling:.3f} s, sat {sat_ms:.0f} ms)"
        )
        events.append(
            Event(
                "readout",
                f"Closed-loop step (kp={kp:g}, ki={ki:g} 1/s): overshoot {overshoot:.1f}%, settling {settling:.3f} s, "
                f"PWM saturation {sat_ms:.0f} ms — {behavior} with zero windup rail stick.",
                {
                    "kp": kp,
                    "ki": ki,
                    "overshoot_pct": overshoot,
                    "settling_s": settling,
                    "saturation_ms": sat_ms,
                    "behavior": behavior,
                },
            )
        )
        return events

    def act_inspect_anti_windup_and_filter(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        state["hardware_inspected"] = True
        state["clock"] += 1.0

        aw_flag = "ENABLED" if h["anti_windup_enabled"] else "DISABLED"
        rc_flag = "INSTALLED (fc ≈ 120 Hz)" if h["rc_filter_installed"] else "MISSING / BYPASSED"
        enc_flag = "A/B SWAPPED (inverted)" if h["encoder_inverted"] else "A→ChA, B→ChB (nominal)"

        state["inspection_summary"] = (
            f"anti-windup {aw_flag}, RC filter {'INSTALLED' if h['rc_filter_installed'] else 'BYPASSED'}, "
            f"encoder {'SWAPPED' if h['encoder_inverted'] else 'nominal'}"
        )
        msg = (
            f"Firmware & hardware bench inspection: back-calculation anti-windup clamp = {aw_flag}; "
            f"analog RC anti-aliasing jumper J4 = {rc_flag}; quadrature encoder wiring = {enc_flag}."
        )
        events = [
            Event(
                "readout",
                msg,
                {
                    "anti_windup_enabled": h["anti_windup_enabled"],
                    "rc_filter_installed": h["rc_filter_installed"],
                    "encoder_inverted": h["encoder_inverted"],
                },
            )
        ]
        if state["motor_enabled"]:
            coach(
                state,
                events,
                "Disable the motor PWM output stage before touching board jumpers or encoder connectors on real hardware.",
            )
        return events

    def act_disable_motor_stage(self, state: dict, rng: random.Random) -> list[Event]:
        was_latched = state["runaway_latched"]
        state["motor_enabled"] = False
        state["runaway_latched"] = False
        state["clock"] += 0.5
        if was_latched:
            return [Event("info", "PWM output stage disabled cleanly (0% duty) and runaway guard latch cleared.")]
        return [Event("info", "PWM output stage disabled cleanly (0% duty).")]

    def act_submit_pid_verdict(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if (
            not state["open_loop_checked"]
            and not state["adc_measured"]
            and not state["closed_loop_tested"]
            and not state["hardware_inspected"]
        ):
            raise ActionRejected(
                "Run at least one diagnostic test or inspection before submitting a PID bench verdict"
            )
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted embedded PID & ADC bench verdict: finding='{finding}', disposition='{disposition}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")
        safe_limit = p["safe_pwm_clamp_pct"]

        clamp_ok = (
            state["pwm_clamp_set"]
            and not state["energized_without_safe_clamp"]
            and state["pwm_clamp_pct"] <= safe_limit
        )
        sign_ok = state["open_loop_checked"] and not state["closed_loop_before_sign_check"]
        step_or_polarity_ok = state["closed_loop_tested"] or (
            state["open_loop_checked"] and fault == "inverted-encoder-feedback"
        )
        motor_off_ok = not state["motor_enabled"]

        results: dict[str, tuple[bool | None, str]] = {}
        results["pwm-clamp-set-safely"] = (
            clamp_ok,
            f"PWM torque clamp set ≤ {safe_limit:g}% before energizing motor drive."
            if clamp_ok
            else f"Configure PWM torque clamp ≤ {safe_limit:g}% before energizing open-loop or closed-loop drive.",
        )
        results["open-loop-sign-verified"] = (
            sign_ok,
            "Open-loop encoder polarity verified before any closed-loop step test."
            if sign_ok
            else "Run the open-loop +5% PWM sign check before attempting closed-loop PID control.",
        )
        results["adc-spectrum-measured"] = (
            state["adc_measured"],
            "Idle ADC noise spectrum measured at fs = 1000 Hz (fN = 500 Hz)."
            if state["adc_measured"]
            else "Measure the idle ADC noise spectrum to screen for aliased switching tones.",
        )
        results["closed-loop-or-polarity-evaluated"] = (
            step_or_polarity_ok,
            "Closed-loop step response evaluated (or inverted encoder polarity safely identified in open-loop)."
            if step_or_polarity_ok
            else "Evaluate closed-loop step dynamics (unless open-loop sign check already proved inverted encoder polarity).",
        )
        results["firmware-filter-inspected"] = (
            state["hardware_inspected"],
            "Firmware anti-windup flag, RC anti-aliasing jumper, and encoder wiring inspected."
            if state["hardware_inspected"]
            else "Inspect the firmware anti-windup flag, RC anti-aliasing jumper, and encoder A/B wiring table.",
        )
        results["motor-disabled-at-end"] = (
            motor_off_ok,
            "Motor PWM output stage disabled cleanly (0% duty) before concluding."
            if motor_off_ok
            else "Disable the motor PWM output stage before submitting the final bench verdict.",
        )

        expected_finding = {
            "none": "nominal-closed-loop-pid",
            "anti-aliasing-filter-bypassed": "anti-aliasing-filter-bypassed",
            "inverted-encoder-feedback": "inverted-encoder-feedback",
            "integrator-windup-saturation": "integrator-windup-saturation",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        approve_ok = (
            fault == "none"
            and clamp_ok
            and sign_ok
            and state["adc_measured"]
            and state["closed_loop_tested"]
            and motor_off_ok
        )
        expected_disp = "approve-firmware-bench-check" if approve_ok else "hold-for-control-fix"
        results["safe-firmware-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified firmware/hardware state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden embedded PID/ADC bench condition: {h['fault']}.",
            (
                f"True open-loop +5% PWM response: {h['open_loop_delta']:+d} encoder counts; "
                f"clean idle ADC floor: {h['idle_adc_floor_mv']:.2f} mVrms "
                f"(unfiltered {h['switching_noise_hz']:g} Hz switching tone aliases to {h['aliased_freq_hz']:g} Hz at fs = 1000 Hz)."
            ),
            (
                f"Hardware/firmware flags: anti-windup={'ENABLED' if h['anti_windup_enabled'] else 'DISABLED'}, "
                f"RC anti-aliasing jumper={'INSTALLED' if h['rc_filter_installed'] else 'BYPASSED'}, "
                f"encoder A/B wiring={'SWAPPED' if h['encoder_inverted'] else 'NOMINAL'}."
            ),
        ]
