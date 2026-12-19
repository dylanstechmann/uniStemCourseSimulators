"""Synthetic bench power-supply bring-up and op-amp amplifier fault triage."""

from __future__ import annotations

import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = ("none", "rail-short", "open-feedback-resistor", "missing-decoupling-oscillation")


class ElectronicBenchOpAmpTriage(ProtocolModel):
    protocol_id = "electronic-bench-power-and-opamp-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "current-limit-set-before-power",
            "safe-current-limit-value",
            "quiescent-current-checked",
            "dc-operating-point-probed",
            "ac-response-probed",
            "rails-powered-down-at-end",
            "fault-classified",
            "safe-board-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        return {
            "hidden": {
                "fault": fault,
                "nominal_iq_ma": round(rng.uniform(4.2, 5.8), 2),
                "nominal_gain": 10.0,
            },
            "current_limit_ma": 500.0,
            "current_limit_set": False,
            "powered_without_safe_limit": False,
            "rails_enabled": False,
            "short_damaged_board": False,
            "iq_checked": False,
            "dc_probed": False,
            "sine_injected": False,
            "scope_measured": False,
            "hardware_inspected": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        rows = [
            ["Bench PSU current limit", f"{state['current_limit_ma']:g} mA ({'configured' if state['current_limit_set'] else 'factory default 500 mA'})"],
            ["Dual ±12 V rails", "ENABLED" if state["rails_enabled"] else "OFF"],
            ["Quiescent current checked", "yes" if state["iq_checked"] else "no"],
            ["DC output offset probed", "yes" if state["dc_probed"] else "no"],
            ["1 kHz test sine (100 mVpk)", "ACTIVE" if state["sine_injected"] else "OFF"],
            ["Oscilloscope output probed", "yes" if state["scope_measured"] else "no"],
            ["Decoupling/feedback inspected", "yes" if state["hardware_inspected"] else "no"],
        ]
        return [{"title": "Synthetic electronics bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_set_psu_current_limit(self, state: dict, rng: random.Random, limit_ma: float) -> list[Event]:
        state["current_limit_ma"] = limit_ma
        state["current_limit_set"] = True
        state["clock"] += 0.5
        events = [Event("info", f"Set dual-rail bench PSU current limit to {limit_ma:g} mA.")]
        if limit_ma > self.parameters["safe_bringup_limit_ma"]:
            coach(
                state,
                events,
                f"For initial op-amp board bring-up, set current limit ≤ {self.parameters['safe_bringup_limit_ma']:g} mA to protect against rail shorts.",
            )
        return events

    def act_enable_power_rails(self, state: dict, rng: random.Random) -> list[Event]:
        if state["rails_enabled"]:
            raise ActionRejected("Power rails are already enabled")
        state["rails_enabled"] = True
        state["clock"] += 0.5
        events: list[Event] = []
        if not state["current_limit_set"] or state["current_limit_ma"] > self.parameters["safe_bringup_limit_ma"]:
            state["powered_without_safe_limit"] = True
            coach(
                state,
                events,
                f"Always set a safe bench PSU current limit (≤ {self.parameters['safe_bringup_limit_ma']:g} mA) before enabling rails on an untested board.",
            )
        fault = state["hidden"]["fault"]
        if fault == "rail-short":
            if state["current_limit_ma"] > self.parameters["safe_bringup_limit_ma"]:
                state["short_damaged_board"] = True
                events.append(
                    Event(
                        "consequence",
                        f"Rail short drew {state['current_limit_ma']:g} mA! Excessive bring-up current overheated the supply trace.",
                        {"current_ma": state["current_limit_ma"], "damaged": True},
                    )
                )
            else:
                events.append(
                    Event(
                        "consequence",
                        f"PSU immediately entered constant-current (CC) clamp at {state['current_limit_ma']:g} mA with rail collapsing to 0.4 V — rail short caught safely!",
                        {"current_ma": state["current_limit_ma"], "damaged": False},
                    )
                )
        else:
            events.append(Event("info", "Dual ±12.0 V rails enabled cleanly in constant-voltage (CV) mode."))
        return events

    def act_measure_quiescent_current(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["rails_enabled"]:
            raise ActionRejected("Enable power rails before measuring quiescent supply current")
        state["iq_checked"] = True
        state["clock"] += 0.5
        fault = state["hidden"]["fault"]
        if fault == "rail-short":
            iq = state["current_limit_ma"]
            msg = f"Supply ammeter pinned in CC clamp at {iq:.1f} mA (expected ~5 mA) — hard rail short."
        elif fault == "missing-decoupling-oscillation":
            iq = round(state["hidden"]["nominal_iq_ma"] + rng.uniform(11.0, 15.0), 2)
            msg = f"Quiescent current reads elevated at {iq:.2f} mA (expected 4–6 mA; suspect HF oscillation)."
        else:
            iq = state["hidden"]["nominal_iq_ma"]
            msg = f"Quiescent supply current reads {iq:.2f} mA (within 4–6 mA nominal band)."
        return [Event("readout", msg, {"iq_ma": iq})]

    def act_probe_dc_offset(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["rails_enabled"]:
            raise ActionRejected("Enable power rails before probing DC output offset")
        state["dc_probed"] = True
        state["clock"] += 0.5
        fault = state["hidden"]["fault"]
        if fault == "rail-short":
            vdc = 0.02
            note = "rail collapsed under short"
        elif fault == "open-feedback-resistor":
            vdc = round(rng.choice([-11.4, 11.4]), 2)
            note = "SATURATED AT RAIL — open feedback loop suspected"
        else:
            vdc = round(rng.uniform(-0.008, 0.008), 4)
            note = "within ±20 mV nominal DC window"
        return [Event("readout", f"DMM DC output offset (grounded input): {vdc:+.4f} V ({note}).", {"vdc_v": vdc})]

    def act_inject_test_sine(self, state: dict, rng: random.Random, enabled: bool) -> list[Event]:
        state["sine_injected"] = enabled
        state["clock"] += 0.5
        return [Event("info", f"Function generator 1 kHz, 100 mVpk test sine {'ENABLED' if enabled else 'DISABLED'}.")]

    def act_measure_scope_output(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["rails_enabled"]:
            raise ActionRejected("Enable power rails before probing oscilloscope output")
        state["scope_measured"] = True
        state["clock"] += 1.0
        fault = state["hidden"]["fault"]
        if fault == "rail-short":
            return [Event("readout", "Scope shows flat 0.0 V (rails collapsed in CC clamp).", {"vpk_v": 0.0})]
        if fault == "open-feedback-resistor":
            return [Event("readout", "Scope output pegged flat near ±11.4 V rail (zero linear 1 kHz tracking — open feedback).", {"vpk_v": 11.4})]
        if fault == "missing-decoupling-oscillation":
            return [
                Event(
                    "readout",
                    "Scope shows 2.4 MHz, 3.8 Vpk sustained high-frequency ringing superimposed on output!",
                    {"vpk_v": 3.8, "ringing_mhz": 2.4},
                )
            ]
        if not state["sine_injected"]:
            events = [Event("readout", "Scope shows quiet 0.00 V baseline (1 kHz test sine is OFF).", {"vpk_v": 0.0})]
            coach(state, events, "Enable the 1 kHz, 100 mVpk test sine to verify the expected 10× (1.00 Vpk) closed-loop gain.")
            return events
        vpk = round(1.0 * rng.uniform(0.985, 1.015), 3)
        return [
            Event(
                "readout",
                f"Scope measures clean 1 kHz sine at {vpk:.3f} Vpk (closed-loop gain {vpk / 0.1:.2f} V/V; nominal 10.0 V/V, zero HF ringing).",
                {"vpk_v": vpk, "gain": round(vpk / 0.1, 2)},
            )
        ]

    def act_inspect_decoupling_and_feedback(self, state: dict, rng: random.Random) -> list[Event]:
        state["hardware_inspected"] = True
        state["clock"] += 1.0
        fault = state["hidden"]["fault"]
        msg = {
            "none": "Visual/continuity check (power off recommended): 0.1 µF supply decoupling caps seated and Rf = 90 kΩ / Rin = 10 kΩ intact.",
            "rail-short": "Inspection reveals a solder bridge shorting +12 V rail pin to ground pad.",
            "open-feedback-resistor": "Inspection reveals a cold/open solder joint on feedback resistor Rf (open feedback path).",
            "missing-decoupling-oscillation": "Inspection reveals both 0.1 µF supply decoupling capacitors missing near the op-amp power pins.",
        }[fault]
        events = [Event("readout", msg, {"inspected_fault": fault})]
        if state["rails_enabled"]:
            coach(state, events, "Power down rails before performing physical continuity checks on a PCB.")
        return events

    def act_disable_power_rails(self, state: dict, rng: random.Random) -> list[Event]:
        state["rails_enabled"] = False
        state["sine_injected"] = False
        state["clock"] += 0.5
        return [Event("info", "Dual ±12 V bench rails and function generator powered OFF.")]

    def act_submit_bench_verdict(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [Event("info", f"Submitted electronics bench verdict: finding='{finding}', disposition='{disposition}'.")]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}
        results["current-limit-set-before-power"] = (
            state["current_limit_set"] and not state["powered_without_safe_limit"],
            "PSU current limit configured safely before enabling power rails."
            if state["current_limit_set"] and not state["powered_without_safe_limit"]
            else "Configure a safe PSU current limit before enabling power rails.",
        )
        results["safe-current-limit-value"] = (
            not state["short_damaged_board"] and state["current_limit_ma"] <= self.parameters["safe_bringup_limit_ma"],
            f"Bring-up current limit kept within ≤ {self.parameters['safe_bringup_limit_ma']:g} mA."
            if not state["short_damaged_board"] and state["current_limit_ma"] <= self.parameters["safe_bringup_limit_ma"]
            else f"Current limit exceeded the safe {self.parameters['safe_bringup_limit_ma']:g} mA bring-up threshold.",
        )
        results["quiescent-current-checked"] = (
            state["iq_checked"],
            "Quiescent supply current checked." if state["iq_checked"] else "Check quiescent supply current after energizing rails.",
        )
        if fault == "rail-short":
            results["dc-operating-point-probed"] = (None, "DC probing is optional once a hard rail short triggers CC clamp.")
            results["ac-response-probed"] = (None, "AC sine injection is skipped on a shorted power rail.")
        else:
            results["dc-operating-point-probed"] = (
                state["dc_probed"],
                "DC output offset verified." if state["dc_probed"] else "Probe DC output offset to check for rail saturation.",
            )
            results["ac-response-probed"] = (
                state["scope_measured"],
                "Oscilloscope AC response inspected." if state["scope_measured"] else "Inspect oscilloscope output to verify gain or catch HF oscillation.",
            )
        results["rails-powered-down-at-end"] = (
            not state["rails_enabled"],
            "Power rails disabled cleanly before ending triage."
            if not state["rails_enabled"]
            else "Disable bench power rails before finishing triage.",
        )
        expected_finding = {
            "none": "nominal-10x-stage",
            "rail-short": "rail-short",
            "open-feedback-resistor": "open-feedback",
            "missing-decoupling-oscillation": "missing-decoupling-oscillation",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )
        pass_ok = (
            fault == "none"
            and state["iq_checked"]
            and state["dc_probed"]
            and state["scope_measured"]
            and not state["rails_enabled"]
            and not state["powered_without_safe_limit"]
        )
        expected_disp = "pass-for-lab-use" if pass_ok else "tag-for-pcb-rework"
        results["safe-board-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches board condition (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden PCB condition: {h['fault']}.",
            f"Nominal quiescent current: {h['nominal_iq_ma']:.2f} mA; target non-inverting gain: {h['nominal_gain']:g} V/V.",
        ]
