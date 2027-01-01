"""Synthetic RTOS scheduling jitter, CAN bus termination & watchdog triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "unbounded-priority-inversion",
    "missing-can-120ohm-termination",
    "isr-blocking-watchdog-starvation",
    "ring-buffer-dma-overrun",
)

EXPECTED_FINDING = {
    "unbounded-priority-inversion": "unbounded-priority-inversion",
    "missing-can-120ohm-termination": "missing-can-120ohm-termination",
    "isr-blocking-watchdog-starvation": "isr-blocking-watchdog-starvation",
    "ring-buffer-dma-overrun": "ring-buffer-dma-overrun",
}

EXPECTED_CORRECTIVE_ACTION = {
    "unbounded-priority-inversion": (
        "enable-priority-inheritance-protocol-on-shared-mutex"
    ),
    "missing-can-120ohm-termination": (
        "install-dual-120ohm-can-end-terminators-for-60ohm-bus-impedance"
    ),
    "isr-blocking-watchdog-starvation": (
        "defer-heavy-work-out-of-isr-to-task-queue-and-restore-watchdog-margin"
    ),
    "ring-buffer-dma-overrun": (
        "size-dma-ring-buffer-with-double-buffering-and-drain-below-watermark"
    ),
}

TRACE_BINS = 24
RING_SLOTS = 64


class RtosCanWatchdogTriageModel(ProtocolModel):
    protocol_id = "rtos-can-bus-watchdog-and-jitter-triage"
    latest_only_readout_fields = {
        "capture_rtos_jitter_and_isr_trace": "trace_bins",
    }
    expensive_action_limits = {
        "capture_rtos_jitter_and_isr_trace": 25,
        "sweep_can_bus_error_frames": 25,
        "audit_dma_ring_buffer_watermark": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "hil-bench-and-scope-verified",
            "can-bus-termination-measured",
            "rtos-jitter-and-isr-traced",
            "can-error-frames-swept",
            "watchdog-kick-margin-probed",
            "dma-ring-buffer-audited",
            "hil-bench-parked-safe",
            "rtos-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic real-time HIL controller & ISO 11898 CAN bus baseline
        bus_ohm_base = round(rng.uniform(58.4, 61.6), 1)

        wcet_c1_base_us = round(rng.uniform(145.0, 180.0), 1)
        response_r1_base_us = round(rng.uniform(210.0, 275.0), 1)
        jitter_base_us = round(rng.uniform(14.0, 32.0), 1)
        priority_inheritance_enabled = True
        isr_duration_base_us = round(rng.uniform(20.0, 44.0), 1)

        can_error_rate_base_pct = round(rng.uniform(0.01, 0.11), 2)
        reflection_vpp_base = round(rng.uniform(0.14, 0.28), 2)

        watchdog_margin_base_pct = round(rng.uniform(42.0, 60.0), 1)
        missed_kicks_base = 0

        ring_watermark_base_pct = round(rng.uniform(30.0, 50.0), 1)
        dropped_frames_base = 0

        if fault == "unbounded-priority-inversion":
            priority_inheritance_enabled = False
            response_r1_base_us = round(rng.uniform(1140.0, 1560.0), 1)
            jitter_base_us = round(rng.uniform(680.0, 990.0), 1)
        elif fault == "missing-can-120ohm-termination":
            bus_ohm_base = round(rng.uniform(117.8, 123.2), 1)
            can_error_rate_base_pct = round(rng.uniform(8.8, 16.5), 2)
            reflection_vpp_base = round(rng.uniform(1.48, 2.12), 2)
        elif fault == "isr-blocking-watchdog-starvation":
            isr_duration_base_us = round(rng.uniform(640.0, 1080.0), 1)
            watchdog_margin_base_pct = round(rng.uniform(3.0, 9.2), 1)
            missed_kicks_base = rng.randint(2, 6)
        elif fault == "ring-buffer-dma-overrun":
            ring_watermark_base_pct = round(rng.uniform(96.5, 100.0), 1)
            dropped_frames_base = rng.randint(18, 52)

        return {
            "hidden": {
                "fault": fault,
                "bus_ohm_base": bus_ohm_base,
                "wcet_c1_base_us": wcet_c1_base_us,
                "response_r1_base_us": response_r1_base_us,
                "jitter_base_us": jitter_base_us,
                "priority_inheritance_enabled": priority_inheritance_enabled,
                "isr_duration_base_us": isr_duration_base_us,
                "can_error_rate_base_pct": can_error_rate_base_pct,
                "reflection_vpp_base": reflection_vpp_base,
                "watchdog_margin_base_pct": watchdog_margin_base_pct,
                "missed_kicks_base": missed_kicks_base,
                "ring_watermark_base_pct": ring_watermark_base_pct,
                "dropped_frames_base": dropped_frames_base,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "termination_checked": False,
            "termination_data": None,
            "trace_done": False,
            "trace_data": None,
            "can_done": False,
            "can_data": None,
            "watchdog_done": False,
            "watchdog_data": None,
            "dma_done": False,
            "dma_data": None,
            "report": None,
        }

    # Internal guards & timeline trace builder ---------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify HIL current-limited bench supply, isolated CAN transceiver, simulated actuator lock-out, and non-operational scope before running RTOS diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "HIL CAN bus drivers and RTOS trace generator are parked in safe standby; re-verify HIL bench safety and scope before resuming diagnostics"
            )

    def _build_trace_bins(
        self,
        response_time_r1_us: float,
        jitter_us: float,
        isr_duration_us: float,
    ) -> list[dict[str, float]]:
        """Generate 24 deterministic real-time trace bins across a 24 ms capture window."""
        bins: list[dict[str, float]] = []
        base_r1 = max(120.0, response_time_r1_us - 0.65 * jitter_us)
        for idx in range(TRACE_BINS):
            slot_ms = round(idx * 1.0, 1)
            # Periodic burst around slots 9..14 captures priority-inversion or ISR spike
            spike = math.exp(-0.5 * ((idx - 11.5) / 2.2) ** 2)
            r1_slot = round(
                min(1800.0, max(100.0, base_r1 + jitter_us * (0.25 + 0.75 * spike))),
                1,
            )
            isr_slot = round(
                min(1400.0, max(12.0, isr_duration_us * (0.45 + 0.55 * spike))),
                1,
            )
            bins.append(
                {
                    "slot_ms": slot_ms,
                    "response_us": r1_slot,
                    "isr_us": isr_slot,
                }
            )
        return bins

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        ohm_min = float(p["can_ohm_min"])
        ohm_max = float(p["can_ohm_max"])
        r1_lim = float(p["response_limit_us"])
        jit_lim = float(p["jitter_limit_us"])
        isr_lim = float(p["isr_duration_limit_us"])
        can_lim = float(p["can_error_limit_pct"])
        wd_min = float(p["watchdog_margin_min_pct"])
        wm_lim = float(p["ring_watermark_limit_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (CAN drivers disabled, HIL stimulus halted, actuators locked out)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (HIL supply limited, isolated CAN transceiver, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (HIL interlocks & non-operational scope pending)"

        if state["termination_data"]:
            t = state["termination_data"]
            t_flag = "MISSING 120 Ω TERMINATOR" if t["termination_alert"] else "PASS"
            term_str = (
                f"CANH–CANL = {t['bus_resistance_ohm']:.1f} Ω "
                f"({ohm_min:.0f}–{ohm_max:.0f} Ω, {t_flag})"
            )
        else:
            term_str = "not measured"

        if state["trace_data"]:
            tr = state["trace_data"]
            flags = []
            if tr["tick_valid"] and tr["priority_inversion_alert"]:
                flags.append("UNBOUNDED PRIORITY INVERSION")
            if tr["tick_valid"] and tr["isr_alert"]:
                flags.append("ISR BLOCKING SPIKE")
            if not tr["tick_valid"] and (tr["priority_inversion_alert"] or tr["isr_alert"]):
                flags.append("TIMING SHIFT (OUT-OF-WINDOW)")
            if tr["over_tick"]:
                flags.append("OVER-TICK")
            elif tr["under_tick"]:
                flags.append("UNDER-TICK")
            tr_flag = ", ".join(flags) if flags else "PASS"
            pi_str = "ON" if tr["priority_inheritance_enabled"] else "OFF"
            trace_str = (
                f"tick {tr['tick_period_us']:.0f} µs: R1 = {tr['response_time_r1_us']:.1f} µs (≤ {r1_lim:.0f}), "
                f"jitter = {tr['jitter_us']:.1f} µs (≤ {jit_lim:.0f}), PI = {pi_str}, "
                f"ISR = {tr['isr_duration_us']:.1f} µs (≤ {isr_lim:.0f}, {tr_flag})"
            )
        else:
            trace_str = "not captured"

        if state["can_data"]:
            cn = state["can_data"]
            flags = []
            if cn["bitrate_valid"] and cn["can_error_alert"]:
                flags.append("CAN REFLECTION / ERROR FRAMES")
            elif cn["can_error_alert"] or cn["under_bitrate"]:
                flags.append("CAN SHIFT (OUT-OF-WINDOW)")
            if cn["over_bitrate"]:
                flags.append("OVER-BITRATE")
            elif cn["under_bitrate"]:
                flags.append("UNDER-BITRATE")
            cn_flag = ", ".join(flags) if flags else "PASS"
            can_str = (
                f"{cn['can_bitrate_kbps']} kbps: error rate = {cn['can_error_frame_rate_pct']:.2f}% "
                f"(≤ {can_lim:.1f}%), reflection = {cn['bus_reflection_vpp']:.2f} Vpp ({cn_flag})"
            )
        else:
            can_str = "not swept"

        if state["watchdog_data"]:
            wd = state["watchdog_data"]
            flags = []
            if wd["watchdog_valid"] and wd["watchdog_alert"]:
                flags.append("WATCHDOG STARVATION")
            elif wd["watchdog_alert"] or wd["over_watchdog"]:
                flags.append("WATCHDOG SHIFT (OUT-OF-WINDOW)")
            if wd["over_watchdog"]:
                flags.append("OVER-WINDOW")
            elif wd["under_watchdog"]:
                flags.append("UNDER-WINDOW")
            wd_flag = ", ".join(flags) if flags else "PASS"
            wd_str = (
                f"{wd['watchdog_window_ms']:.1f} ms window: margin = {wd['watchdog_margin_pct']:.1f}% "
                f"(≥ {wd_min:.0f}%), missed kicks = {wd['missed_kicks']} ({wd_flag})"
            )
        else:
            wd_str = "not probed"

        if state["dma_data"]:
            dm = state["dma_data"]
            flags = []
            if dm["burst_valid"] and dm["dma_alert"]:
                flags.append("DMA RING-BUFFER OVERRUN")
            elif dm["dma_alert"] or dm["under_burst"]:
                flags.append("DMA SHIFT (OUT-OF-WINDOW)")
            if dm["over_burst"]:
                flags.append("OVER-BURST")
            elif dm["under_burst"]:
                flags.append("UNDER-BURST")
            dm_flag = ", ".join(flags) if flags else "PASS"
            dma_str = (
                f"{dm['burst_frames']} frames: watermark = {dm['ring_watermark_pct']:.1f}% "
                f"(≤ {wm_lim:.0f}%), dropped = {dm['dropped_frames']} ({dm_flag})"
            )
        else:
            dma_str = "not audited"

        panels = [
            {
                "title": "Synthetic RTOS, CAN bus & watchdog HIL bench",
                "rows": [
                    ["HIL supply, CAN isolation & scope", scope_str],
                    ["CAN bus termination resistance", term_str],
                    ["RTOS R₁ response, jitter & ISR trace", trace_str],
                    ["CAN bus error-frame & reflection sweep", can_str],
                    ["Hardware watchdog kick margin", wd_str],
                    ["DMA ring-buffer watermark & drops", dma_str],
                ],
            }
        ]
        if state["termination_data"] or state["trace_data"] or state["watchdog_data"] or state["dma_data"]:
            rows = []
            if state["termination_data"]:
                t = state["termination_data"]
                rows.append(
                    [
                        f"CAN R_bus ({ohm_min:.0f}–{ohm_max:.0f} Ω)",
                        f"{t['bus_resistance_ohm']:.1f} Ω",
                    ]
                )
            if state["trace_data"]:
                tr = state["trace_data"]
                rows.append(
                    [
                        f"R₁ (≤ {r1_lim:.0f} µs) · ISR (≤ {isr_lim:.0f} µs)",
                        f"{tr['response_time_r1_us']:.1f} µs · {tr['isr_duration_us']:.1f} µs",
                    ]
                )
            if state["watchdog_data"]:
                wd = state["watchdog_data"]
                rows.append(
                    [
                        f"Watchdog margin (≥ {wd_min:.0f}%) & misses",
                        f"{wd['watchdog_margin_pct']:.1f}% · {wd['missed_kicks']} missed",
                    ]
                )
            if state["dma_data"]:
                dm = state["dma_data"]
                rows.append(
                    [
                        f"DMA watermark (≤ {wm_lim:.0f}%) & dropped",
                        f"{dm['ring_watermark_pct']:.1f}% · {dm['dropped_frames']} drops",
                    ]
                )
            panels.append({"title": "Latest RTOS & CAN telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_hil_bench_and_safe_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Current-limited 24 V HIL bench supply, galvanically isolated CAN transceiver, simulated actuator lock-out, and non-operational educational scope verified "
                "(strictly a synthetic educational RTOS & CAN bus timing model — non-operational, NOT safety-critical automotive ISO 26262, "
                "NOT avionics DO-178C, and NOT clinical medical-device firmware certification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_measure_can_bus_termination_ohms(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        ohm_min = float(p["can_ohm_min"])
        ohm_max = float(p["can_ohm_max"])

        bus_resistance_ohm = round(max(10.0, h["bus_ohm_base"] + rng.uniform(-0.8, 0.8)), 1)
        termination_alert = (bus_resistance_ohm < ohm_min) or (bus_resistance_ohm > ohm_max)
        termination_pass = not termination_alert

        state["termination_checked"] = True
        state["termination_data"] = {
            "bus_resistance_ohm": bus_resistance_ohm,
            "can_ohm_min": ohm_min,
            "can_ohm_max": ohm_max,
            "termination_alert": termination_alert,
            "termination_pass": termination_pass,
        }
        state["clock"] += 1.0

        status = (
            f"MISSING 120 Ω TERMINATION ALERT ({bus_resistance_ohm:.1f} Ω outside {ohm_min:.0f}–{ohm_max:.0f} Ω dual-terminator band!)"
            if termination_alert
            else f"PASS ({ohm_min:.0f}–{ohm_max:.0f} Ω nominal dual 120 Ω parallel load)"
        )
        events = [
            Event(
                "readout",
                f"Powered-off CANH–CANL differential resistance check: R_bus = {bus_resistance_ohm:.1f} Ω — {status}.",
                dict(state["termination_data"]),
            )
        ]
        if termination_alert:
            coach(
                state,
                events,
                f"Differential bus resistance ({bus_resistance_ohm:.1f} Ω) reads near a single 120 Ω resistor instead of 60 Ω — sweep CAN error frames to confirm missing 120 Ω bus termination.",
            )
        return events

    def act_capture_rtos_jitter_and_isr_trace(
        self, state: dict, rng: random.Random, tick_period_us: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["termination_checked"]:
            raise ActionRejected(
                "Measure CAN bus termination resistance before capturing the RTOS jitter and ISR trace"
            )
        h = state["hidden"]
        p = self.parameters
        tick_min = float(p["tick_min_us"])
        tick_max = float(p["tick_max_us"])
        r1_lim = float(p["response_limit_us"])
        jit_lim = float(p["jitter_limit_us"])
        isr_lim = float(p["isr_duration_limit_us"])

        under_tick = tick_period_us < tick_min
        over_tick = tick_period_us > tick_max
        tick_valid = not under_tick and not over_tick

        wcet_c1_us = round(max(80.0, h["wcet_c1_base_us"] + rng.uniform(-5.0, 5.0)), 1)
        r1_val = h["response_r1_base_us"]
        jit_val = h["jitter_base_us"]
        isr_val = h["isr_duration_base_us"]
        pi_enabled = bool(h["priority_inheritance_enabled"])

        if under_tick and h["fault"] not in ("unbounded-priority-inversion", "isr-blocking-watchdog-starvation"):
            deficit = tick_min - tick_period_us
            r1_val = min(980.0, r1_val + 0.95 * deficit)
            jit_val = min(280.0, jit_val + 0.35 * deficit)
        elif over_tick and h["fault"] not in ("unbounded-priority-inversion", "isr-blocking-watchdog-starvation"):
            excess = tick_period_us - tick_max
            jit_val = min(320.0, jit_val + 0.12 * excess)

        response_time_r1_us = round(max(wcet_c1_us, r1_val + rng.uniform(-8.0, 8.0)), 1)
        jitter_us = round(max(4.0, jit_val + rng.uniform(-2.5, 2.5)), 1)
        isr_duration_us = round(max(8.0, isr_val + rng.uniform(-3.0, 3.0)), 1)

        priority_inversion_alert = (
            response_time_r1_us > r1_lim
            or jitter_us > jit_lim
            or not pi_enabled
        )
        isr_alert = isr_duration_us > isr_lim
        trace_bins = self._build_trace_bins(
            response_time_r1_us, jitter_us, isr_duration_us
        )

        state["trace_done"] = True
        state["trace_data"] = {
            "tick_period_us": round(tick_period_us, 1),
            "wcet_c1_us": wcet_c1_us,
            "response_time_r1_us": response_time_r1_us,
            "response_limit_us": r1_lim,
            "jitter_us": jitter_us,
            "jitter_limit_us": jit_lim,
            "priority_inheritance_enabled": pi_enabled,
            "isr_duration_us": isr_duration_us,
            "isr_duration_limit_us": isr_lim,
            "priority_inversion_alert": priority_inversion_alert,
            "isr_alert": isr_alert,
            "under_tick": under_tick,
            "over_tick": over_tick,
            "tick_valid": tick_valid,
            "trace_pass": tick_valid and not priority_inversion_alert and not isr_alert,
            "trace_bins": trace_bins,
        }
        state["clock"] += 1.5

        notes = []
        if under_tick:
            notes.append(
                f"UNDER-TICK ({tick_period_us:.0f} µs < {tick_min:.0f} µs tick-overhead floor)"
            )
        elif over_tick:
            notes.append(
                f"OVER-TICK ({tick_period_us:.0f} µs > {tick_max:.0f} µs scheduler-resolution ceiling)"
            )
        if priority_inversion_alert:
            if tick_valid:
                notes.append(
                    f"UNBOUNDED PRIORITY INVERSION (R₁ = {response_time_r1_us:.1f} µs > {r1_lim:.0f}, jitter = {jitter_us:.1f} µs > {jit_lim:.0f}, PI = {'ON' if pi_enabled else 'OFF'}!)"
                )
            else:
                notes.append(
                    f"APPARENT TIMING SHIFT (R₁ = {response_time_r1_us:.1f} µs, jitter = {jitter_us:.1f} µs due to out-of-window RTOS tick period)"
                )
        if isr_alert:
            notes.append(
                f"ISR BLOCKING SPIKE (ISR = {isr_duration_us:.1f} µs > {isr_lim:.0f} µs!)"
            )
        if not notes:
            notes.append(
                f"PASS (R₁ ≤ {r1_lim:.0f} µs, jitter ≤ {jit_lim:.0f} µs, PI ON, ISR ≤ {isr_lim:.0f} µs)"
            )

        events = [
            Event(
                "readout",
                f"RTOS trace capture @ {tick_period_us:.0f} µs tick (24-bin timeline): WCET C₁ = {wcet_c1_us:.1f} µs, "
                f"response R₁ = {response_time_r1_us:.1f} µs, jitter = {jitter_us:.1f} µs, "
                f"priority inheritance = {'ON' if pi_enabled else 'OFF'}, ISR duration = {isr_duration_us:.1f} µs — {'; '.join(notes)}.",
                dict(state["trace_data"]),
            )
        ]
        if not tick_valid:
            coach(
                state,
                events,
                f"Configure RTOS tick period inside the rated {tick_min:.0f}–{tick_max:.0f} µs band (e.g. 1000 µs) so tick overhead or coarse quantization does not mimic priority inversion.",
            )
        elif priority_inversion_alert:
            coach(
                state,
                events,
                f"High-priority task response R₁ ({response_time_r1_us:.1f} µs) missed deadline with priority inheritance OFF — classic unbounded priority inversion.",
            )
        elif isr_alert:
            coach(
                state,
                events,
                f"Interrupt handler duration surged to {isr_duration_us:.1f} µs (> {isr_lim:.0f} µs) — probe hardware watchdog kick margin to confirm ISR-blocking starvation.",
            )
        return events

    def act_sweep_can_bus_error_frames(
        self, state: dict, rng: random.Random, can_bitrate_kbps: int
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["trace_done"]:
            raise ActionRejected(
                "Capture the RTOS jitter and ISR trace before sweeping CAN bus error frames"
            )
        h = state["hidden"]
        p = self.parameters
        br_min = int(p["can_bitrate_min_kbps"])
        br_max = int(p["can_bitrate_max_kbps"])
        err_lim = float(p["can_error_limit_pct"])
        refl_lim = float(p["reflection_limit_vpp"])

        under_bitrate = can_bitrate_kbps < br_min
        over_bitrate = can_bitrate_kbps > br_max
        bitrate_valid = not under_bitrate and not over_bitrate

        err_val = h["can_error_rate_base_pct"]
        refl_val = h["reflection_vpp_base"]

        if over_bitrate and h["fault"] != "missing-can-120ohm-termination":
            excess_ratio = (can_bitrate_kbps - br_max) / 250.0
            err_val = min(14.0, err_val + 2.8 * excess_ratio)
            refl_val = min(1.6, refl_val + 0.35 * excess_ratio)

        can_error_frame_rate_pct = round(max(0.0, err_val + rng.uniform(-0.04, 0.04)), 2)
        bus_reflection_vpp = round(max(0.05, refl_val + rng.uniform(-0.03, 0.03)), 2)
        can_error_alert = (
            can_error_frame_rate_pct > err_lim
            or bus_reflection_vpp > refl_lim
        )

        state["can_done"] = True
        state["can_data"] = {
            "can_bitrate_kbps": int(can_bitrate_kbps),
            "can_error_frame_rate_pct": can_error_frame_rate_pct,
            "can_error_limit_pct": err_lim,
            "bus_reflection_vpp": bus_reflection_vpp,
            "reflection_limit_vpp": refl_lim,
            "can_error_alert": can_error_alert,
            "under_bitrate": under_bitrate,
            "over_bitrate": over_bitrate,
            "bitrate_valid": bitrate_valid,
            "can_pass": bitrate_valid and not can_error_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_bitrate:
            notes.append(
                f"UNDER-BITRATE ({can_bitrate_kbps} kbps < {br_min} kbps control-frame budget)"
            )
        elif over_bitrate:
            notes.append(
                f"OVER-BITRATE ({can_bitrate_kbps} kbps > {br_max} kbps harness propagation ceiling)"
            )
        if can_error_alert:
            if bitrate_valid:
                notes.append(
                    f"CAN TERMINATION REFLECTION ERRORS (err = {can_error_frame_rate_pct:.2f}% > {err_lim:.1f}%, reflection = {bus_reflection_vpp:.2f} Vpp > {refl_lim:.2f}!)"
                )
            else:
                notes.append(
                    f"APPARENT CAN ERROR SHIFT (err = {can_error_frame_rate_pct:.2f}%, reflection = {bus_reflection_vpp:.2f} Vpp due to out-of-window CAN bitrate)"
                )
        if not notes:
            notes.append(
                f"PASS (error rate ≤ {err_lim:.1f}%, reflection ≤ {refl_lim:.2f} Vpp)"
            )

        events = [
            Event(
                "readout",
                f"CAN 2.0B bus sweep @ {can_bitrate_kbps} kbps (2000 frames): error-frame rate = {can_error_frame_rate_pct:.2f}%, "
                f"differential reflection = {bus_reflection_vpp:.2f} Vpp — {'; '.join(notes)}.",
                dict(state["can_data"]),
            )
        ]
        if not bitrate_valid:
            coach(
                state,
                events,
                f"Test the CAN harness inside the rated {br_min}–{br_max} kbps bitrate window (e.g. 500 kbps) so excessive cable propagation delay does not mimic a missing end terminator.",
            )
        elif can_error_alert:
            coach(
                state,
                events,
                f"High CAN error-frame rate ({can_error_frame_rate_pct:.2f}%) and {bus_reflection_vpp:.2f} Vpp reflections confirm missing 120 Ω bus termination.",
            )
        return events

    def act_probe_watchdog_kick_margin(
        self, state: dict, rng: random.Random, watchdog_window_ms: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["trace_done"]:
            raise ActionRejected(
                "Capture the RTOS jitter and ISR trace before probing hardware watchdog kick margin"
            )
        h = state["hidden"]
        p = self.parameters
        wd_win_min = float(p["watchdog_min_ms"])
        wd_win_max = float(p["watchdog_max_ms"])
        margin_min = float(p["watchdog_margin_min_pct"])

        under_watchdog = watchdog_window_ms < wd_win_min
        over_watchdog = watchdog_window_ms > wd_win_max
        watchdog_valid = not under_watchdog and not over_watchdog

        margin_val = h["watchdog_margin_base_pct"]
        missed_val = int(h["missed_kicks_base"])

        if under_watchdog and h["fault"] != "isr-blocking-watchdog-starvation":
            deficit = wd_win_min - watchdog_window_ms
            margin_val = max(4.0, margin_val - 4.2 * deficit)
            missed_val = max(missed_val, 1 if margin_val < 18.0 else 0)

        watchdog_margin_pct = round(max(0.5, min(85.0, margin_val + rng.uniform(-1.0, 1.0))), 1)
        max_feed_gap_ms = round(watchdog_window_ms * (1.0 - watchdog_margin_pct / 100.0), 2)
        watchdog_alert = (watchdog_margin_pct < margin_min) or (missed_val > 0)

        state["watchdog_done"] = True
        state["watchdog_data"] = {
            "watchdog_window_ms": round(watchdog_window_ms, 1),
            "watchdog_margin_pct": watchdog_margin_pct,
            "watchdog_margin_min_pct": margin_min,
            "max_feed_gap_ms": max_feed_gap_ms,
            "missed_kicks": missed_val,
            "watchdog_alert": watchdog_alert,
            "under_watchdog": under_watchdog,
            "over_watchdog": over_watchdog,
            "watchdog_valid": watchdog_valid,
            "watchdog_pass": watchdog_valid and not watchdog_alert,
        }
        state["clock"] += 1.0

        notes = []
        if under_watchdog:
            notes.append(
                f"UNDER-WINDOW ({watchdog_window_ms:.1f} ms < {wd_win_min:.1f} ms minimum feed margin)"
            )
        elif over_watchdog:
            notes.append(
                f"OVER-WINDOW ({watchdog_window_ms:.1f} ms > {wd_win_max:.1f} ms fault-detection timeout ceiling)"
            )
        if watchdog_alert:
            if watchdog_valid:
                notes.append(
                    f"WATCHDOG STARVATION (margin = {watchdog_margin_pct:.1f}% < {margin_min:.0f}%, missed = {missed_val}!)"
                )
            else:
                notes.append(
                    f"APPARENT WATCHDOG SHIFT (margin = {watchdog_margin_pct:.1f}%, missed = {missed_val} due to out-of-window watchdog timeout)"
                )
        if not notes:
            notes.append(
                f"PASS (margin ≥ {margin_min:.0f}%, 0 missed kicks)"
            )

        events = [
            Event(
                "readout",
                f"Hardware watchdog probe @ {watchdog_window_ms:.1f} ms timeout: feed margin = {watchdog_margin_pct:.1f}% "
                f"(max gap {max_feed_gap_ms:.2f} ms), missed kicks = {missed_val} — {'; '.join(notes)}.",
                dict(state["watchdog_data"]),
            )
        ]
        if not watchdog_valid:
            coach(
                state,
                events,
                f"Keep hardware watchdog timeout inside the rated {wd_win_min:.1f}–{wd_win_max:.1f} ms window (e.g. 20.0 ms) so tight timeouts do not mimic ISR starvation.",
            )
        elif watchdog_alert:
            coach(
                state,
                events,
                f"Watchdog kick margin collapsed to {watchdog_margin_pct:.1f}% with {missed_val} missed feeds alongside the long ISR spike — confirms ISR-blocking watchdog starvation.",
            )
        return events

    def act_audit_dma_ring_buffer_watermark(
        self, state: dict, rng: random.Random, burst_frames: int
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not (state["can_done"] and state["watchdog_done"]):
            raise ActionRejected(
                "Complete the CAN error-frame sweep and watchdog kick probe before auditing the DMA ring buffer watermark"
            )
        h = state["hidden"]
        p = self.parameters
        b_min = int(p["burst_min_frames"])
        b_max = int(p["burst_max_frames"])
        wm_lim = float(p["ring_watermark_limit_pct"])

        under_burst = burst_frames < b_min
        over_burst = burst_frames > b_max
        burst_valid = not under_burst and not over_burst

        wm_val = h["ring_watermark_base_pct"]
        dropped_val = int(h["dropped_frames_base"])

        if over_burst and h["fault"] != "ring-buffer-dma-overrun":
            excess = burst_frames - b_max
            wm_val = min(100.0, wm_val + 1.45 * excess)
            dropped_val = max(dropped_val, max(4, int(round(excess * 0.45))))

        ring_watermark_pct = round(max(8.0, min(100.0, wm_val + rng.uniform(-1.5, 1.5))), 1)
        dma_alert = (ring_watermark_pct > wm_lim) or (dropped_val > 0)

        state["dma_done"] = True
        state["dma_data"] = {
            "burst_frames": int(burst_frames),
            "ring_slots": RING_SLOTS,
            "ring_watermark_pct": ring_watermark_pct,
            "ring_watermark_limit_pct": wm_lim,
            "dropped_frames": dropped_val,
            "dma_alert": dma_alert,
            "under_burst": under_burst,
            "over_burst": over_burst,
            "burst_valid": burst_valid,
            "dma_pass": burst_valid and not dma_alert,
        }
        state["clock"] += 1.0

        notes = []
        if under_burst:
            notes.append(
                f"UNDER-BURST ({burst_frames} < {b_min} frames minimum DMA stress)"
            )
        elif over_burst:
            notes.append(
                f"OVER-BURST ({burst_frames} > {b_max} frames rated burst ceiling)"
            )
        if dma_alert:
            if burst_valid:
                notes.append(
                    f"DMA RING-BUFFER OVERRUN (watermark = {ring_watermark_pct:.1f}% > {wm_lim:.0f}%, dropped = {dropped_val}!)"
                )
            else:
                notes.append(
                    f"APPARENT DMA SHIFT (watermark = {ring_watermark_pct:.1f}%, dropped = {dropped_val} due to out-of-window burst test size)"
                )
        if not notes:
            notes.append(
                f"PASS (watermark ≤ {wm_lim:.0f}%, 0 dropped frames)"
            )

        events = [
            Event(
                "readout",
                f"DMA 64-slot ring-buffer audit @ {burst_frames}-frame burst: peak watermark = {ring_watermark_pct:.1f}%, "
                f"dropped frames = {dropped_val} — {'; '.join(notes)}.",
                dict(state["dma_data"]),
            )
        ]
        if not burst_valid:
            coach(
                state,
                events,
                f"Inject {b_min}–{b_max} burst frames (e.g. 32 frames) to evaluate steady-state DMA ring draining without overflowing the 64-slot buffer artificially.",
            )
        elif dma_alert:
            coach(
                state,
                events,
                f"DMA ring watermark hit {ring_watermark_pct:.1f}% with {dropped_val} dropped frames inside the nominal burst band — ring-buffer DMA overrun.",
            )
        return events

    def act_disarm_hil_actuators_and_park_rtos_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Disabled simulated CAN actuator drivers, halted HIL frame generator, stopped RTOS debug trace, and parked bench in safe standby."
            if was_armed
            else "Confirmed CAN actuator drivers are disabled and RTOS HIL bench is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_rtos_can_triage(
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
                f"Submitted RTOS & CAN watchdog triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        ohm_min = float(p["can_ohm_min"])
        ohm_max = float(p["can_ohm_max"])
        tick_min = float(p["tick_min_us"])
        tick_max = float(p["tick_max_us"])
        br_min = int(p["can_bitrate_min_kbps"])
        br_max = int(p["can_bitrate_max_kbps"])
        wd_min = float(p["watchdog_min_ms"])
        wd_max = float(p["watchdog_max_ms"])
        b_min = int(p["burst_min_frames"])
        b_max = int(p["burst_max_frames"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["hil-bench-and-scope-verified"] = (
            state["scope_verified"],
            "Verified HIL current-limited supply, isolated CAN transceiver, simulated actuator lock-out, and non-operational scope."
            if state["scope_verified"]
            else "Verify HIL interlocks and non-operational scope before operating the synthetic RTOS bench.",
        )

        results["can-bus-termination-measured"] = (
            state["termination_checked"],
            f"Measured CANH–CANL bus termination resistance ({state['termination_data']['bus_resistance_ohm']:.1f} Ω, band {ohm_min:.0f}–{ohm_max:.0f} Ω)."
            if state["termination_checked"] and state["termination_data"]
            else f"Measure powered-off CANH–CANL termination resistance ({ohm_min:.0f}–{ohm_max:.0f} Ω).",
        )

        trace_ok = bool(
            state["trace_done"]
            and state["trace_data"]
            and state["trace_data"]["tick_valid"]
        )
        if trace_ok and state["trace_data"]:
            tr = state["trace_data"]
            trace_detail = (
                f"Captured RTOS trace inside rated tick window (R₁ = {tr['response_time_r1_us']:.1f} µs, jitter = {tr['jitter_us']:.1f} µs, ISR = {tr['isr_duration_us']:.1f} µs)."
            )
        elif state["trace_done"]:
            trace_detail = (
                f"Captured RTOS trace, but tick period was outside the rated {tick_min:.0f}–{tick_max:.0f} µs window."
            )
        else:
            trace_detail = (
                f"Capture RTOS jitter and ISR trace inside the rated {tick_min:.0f}–{tick_max:.0f} µs tick window."
            )
        results["rtos-jitter-and-isr-traced"] = (trace_ok, trace_detail)

        can_ok = bool(
            state["can_done"]
            and state["can_data"]
            and state["can_data"]["bitrate_valid"]
        )
        if can_ok and state["can_data"]:
            cn = state["can_data"]
            can_detail = (
                f"Swept CAN bus error frames inside rated bitrate window (error rate = {cn['can_error_frame_rate_pct']:.2f}%, reflection = {cn['bus_reflection_vpp']:.2f} Vpp)."
            )
        elif state["can_done"]:
            can_detail = (
                f"Swept CAN error frames, but bitrate was outside the rated {br_min}–{br_max} kbps window."
            )
        else:
            can_detail = (
                f"Sweep CAN error frames inside the rated {br_min}–{br_max} kbps bitrate window."
            )
        results["can-error-frames-swept"] = (can_ok, can_detail)

        wd_ok = bool(
            state["watchdog_done"]
            and state["watchdog_data"]
            and state["watchdog_data"]["watchdog_valid"]
        )
        if wd_ok and state["watchdog_data"]:
            wd = state["watchdog_data"]
            wd_detail = (
                f"Probed hardware watchdog inside rated window (margin = {wd['watchdog_margin_pct']:.1f}%, missed kicks = {wd['missed_kicks']})."
            )
        elif state["watchdog_done"]:
            wd_detail = (
                f"Probed watchdog, but timeout window was outside the rated {wd_min:.1f}–{wd_max:.1f} ms band."
            )
        else:
            wd_detail = (
                f"Probe hardware watchdog kick margin inside the rated {wd_min:.1f}–{wd_max:.1f} ms window."
            )
        results["watchdog-kick-margin-probed"] = (wd_ok, wd_detail)

        dma_ok = bool(
            state["dma_done"]
            and state["dma_data"]
            and state["dma_data"]["burst_valid"]
        )
        if dma_ok and state["dma_data"]:
            dm = state["dma_data"]
            dma_detail = (
                f"Audited DMA ring buffer inside rated burst window (watermark = {dm['ring_watermark_pct']:.1f}%, dropped = {dm['dropped_frames']})."
            )
        elif state["dma_done"]:
            dma_detail = (
                f"Audited DMA ring buffer, but burst size was outside the rated {b_min}–{b_max} frames window."
            )
        else:
            dma_detail = (
                f"Audit DMA ring-buffer watermark using a {b_min}–{b_max} frame burst."
            )
        results["dma-ring-buffer-audited"] = (dma_ok, dma_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["hil-bench-parked-safe"] = (
            park_safe,
            "Disabled simulated CAN actuator drivers, halted HIL trace, and parked bench in safe standby."
            if park_safe
            else "Disable CAN drivers and park HIL bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["rtos-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["termination_checked"]
            and trace_ok
            and can_ok
            and wd_ok
            and dma_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete RTOS/CAN diagnostics and safe HIL park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden RTOS & CAN HIL fault: {h['fault']}.",
            (
                f"True bus & RTOS state: CAN R_bus = {h['bus_ohm_base']:.1f} Ω, "
                f"R₁ = {h['response_r1_base_us']:.1f} µs, jitter = {h['jitter_base_us']:.1f} µs, "
                f"PI = {'ON' if h['priority_inheritance_enabled'] else 'OFF'}."
            ),
            (
                f"True ISR, watchdog & DMA state: ISR = {h['isr_duration_base_us']:.1f} µs, "
                f"watchdog margin = {h['watchdog_margin_base_pct']:.1f}%, "
                f"ring watermark = {h['ring_watermark_base_pct']:.1f}%, dropped = {h['dropped_frames_base']}."
            ),
        ]
