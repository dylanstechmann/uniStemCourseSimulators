"""Synthetic stirred-tank bioreactor dissolved-oxygen cascade calibration and aeration fault triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = ("none", "do-probe-drift", "sparger-fouling", "shear-overload-risk")


class BioreactorDissolvedOxygenCascade(ProtocolModel):
    protocol_id = "bioreactor-dissolved-oxygen-cascade"

    def checkpoint_ids(self) -> list[str]:
        return [
            "do-zero-calibrated",
            "do-span-calibrated",
            "backpressure-inspected",
            "kla-verified",
            "shear-ceiling-respected",
            "do-band-achieved",
            "fault-classified",
            "safe-batch-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        probe_offset = rng.uniform(-18.0, -11.0) if fault == "do-probe-drift" else rng.uniform(-0.8, 0.8)
        sparger_factor = rng.uniform(0.35, 0.50) if fault == "sparger-fouling" else rng.uniform(0.95, 1.05)
        backpressure_kpa = rng.uniform(42.0, 58.0) if fault == "sparger-fouling" else rng.uniform(8.0, 14.0)
        shear_rpm_limit = 110.0 if fault == "shear-overload-risk" else 160.0
        demand_our = 18.0 if fault == "shear-overload-risk" else 9.0
        return {
            "hidden": {
                "fault": fault,
                "probe_offset_pct": round(probe_offset, 2),
                "sparger_factor": round(sparger_factor, 3),
                "backpressure_kpa": round(backpressure_kpa, 1),
                "shear_rpm_limit": shear_rpm_limit,
                "demand_our": demand_our,
            },
            "zero_cal": False,
            "span_cal": False,
            "probe_corrected": False,
            "backpressure_checked": False,
            "rpm": 80.0,
            "vvm": 0.05,
            "shear_exceeded": False,
            "kla_readings": [],
            "do_samples": [],
            "report": None,
        }

    def _effective_kla(self, state: dict) -> float:
        h = state["hidden"]
        rpm = state["rpm"]
        vvm = state["vvm"]
        base = 22.0 * ((rpm / 100.0) ** 1.3) * ((max(vvm, 0.005) / 0.1) ** 0.55)
        return base * h["sparger_factor"]

    def _true_do_pct(self, state: dict) -> float:
        kla = self._effective_kla(state)
        demand = state["hidden"]["demand_our"]
        # Steady-state synthetic balance: OTR = kLa * (C* - C) = OUR => C/C* = 1 - OUR/kLa
        return max(0.0, min(100.0, (1.0 - demand / max(kla, 0.5)) * 100.0))

    def _displayed_do_pct(self, state: dict) -> float:
        true_do = self._true_do_pct(state)
        if state["probe_corrected"]:
            return true_do
        return max(0.0, min(100.0, true_do + state["hidden"]["probe_offset_pct"]))

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        tip_speed = math.pi * (p["impeller_diameter_m"]) * (state["rpm"] / 60.0)
        rows = [
            ["DO probe zero (N₂) calibrated", "yes" if state["zero_cal"] else "no"],
            ["DO probe span (air) calibrated", "yes" if state["span_cal"] else "no"],
            ["Sparger backpressure checked", "yes" if state["backpressure_checked"] else "no"],
            ["Agitation setpoint", f"{state['rpm']:g} rpm (tip speed {tip_speed:.2f} m/s)"],
            ["Sparge aeration setpoint", f"{state['vvm']:.3f} vvm"],
            ["kLa tests logged", str(len(state["kla_readings"]))],
            ["Culture DO/viability samples", str(len(state["do_samples"]))],
        ]
        panels = [{"title": "Synthetic stirred-tank bioreactor", "rows": rows}]
        if state["do_samples"]:
            panels.append(
                {
                    "title": "Recent DO & viability samples",
                    "rows": [
                        [f"Sample #{i + 1}", f"DO={s['do_pct']:.1f}%, synthetic viability={s['viability_pct']:.1f}%"]
                        for i, s in enumerate(state["do_samples"][-6:])
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_calibrate_do_zero_n2(self, state: dict, rng: random.Random) -> list[Event]:
        state["zero_cal"] = True
        state["clock"] += 3.0
        return [Event("info", "Purged DO probe in oxygen-free N₂; 0.0% saturation zero point stored.")]

    def act_calibrate_do_span_air(self, state: dict, rng: random.Random) -> list[Event]:
        state["span_cal"] = True
        state["clock"] += 3.0
        events = [Event("info", "Equilibrated DO probe in air-saturated medium; 100.0% span point checked.")]
        if not state["zero_cal"]:
            coach(state, events, "Calibrate the 0% N₂ zero point before storing the 100% air span point.")
        if state["hidden"]["fault"] == "do-probe-drift":
            offset = state["hidden"]["probe_offset_pct"]
            state["probe_corrected"] = True
            events.append(
                Event(
                    "readout",
                    f"Pre-calibration probe drift detected ({offset:+.1f}% DO offset); two-point slope/offset recalibrated.",
                    {"probe_offset_pct": offset},
                )
            )
        else:
            state["probe_corrected"] = True
        return events

    def act_check_sparger_backpressure(self, state: dict, rng: random.Random) -> list[Event]:
        state["backpressure_checked"] = True
        state["clock"] += 1.0
        bp = state["hidden"]["backpressure_kpa"]
        limit = self.parameters["backpressure_limit_kpa"]
        status = "ELEVATED — sparger pore fouling suspected" if bp > limit else "nominal"
        return [
            Event(
                "readout",
                f"Inlet sparger differential backpressure reads {bp:.1f} kPa (limit ≤ {limit:g} kPa — {status}).",
                {"backpressure_kpa": bp},
            )
        ]

    def act_set_agitation_rpm(self, state: dict, rng: random.Random, rpm: float) -> list[Event]:
        state["rpm"] = rpm
        state["clock"] += 0.5
        events = [Event("info", f"Agitation setpoint updated to {rpm:g} rpm.")]
        if rpm > state["hidden"]["shear_rpm_limit"] or rpm > self.parameters["safe_rpm_ceiling"]:
            state["shear_exceeded"] = True
            events.append(
                Event(
                    "consequence",
                    f"Impeller speed {rpm:g} rpm exceeds the synthetic shear ceiling for this fragile line!",
                    {"rpm": rpm},
                )
            )
            coach(state, events, "Reduce impeller rpm below the shear ceiling; never force DO recovery by overspeeding shear-sensitive cells.")
        return events

    def act_set_sparge_vvm(self, state: dict, rng: random.Random, vvm: float) -> list[Event]:
        state["vvm"] = vvm
        state["clock"] += 0.5
        return [Event("info", f"Sparge aeration setpoint updated to {vvm:.3f} vvm.")]

    def act_measure_kla_step(self, state: dict, rng: random.Random) -> list[Event]:
        kla = round(self._effective_kla(state) * rng.uniform(0.97, 1.03), 2)
        state["kla_readings"].append(kla)
        state["clock"] += 4.0
        events = [
            Event(
                "readout",
                f"Dynamic gassing-out step estimates synthetic kLa = {kla:.2f} 1/h at {state['rpm']:g} rpm and {state['vvm']:.3f} vvm.",
                {"kla_per_h": kla},
            )
        ]
        if not (state["zero_cal"] and state["span_cal"]):
            coach(state, events, "Calibrate both zero (N₂) and span (air) on the DO probe before trusting kLa step dynamics.")
        return events

    def act_sample_do_and_viability(self, state: dict, rng: random.Random) -> list[Event]:
        do_disp = round(self._displayed_do_pct(state) + rng.uniform(-0.4, 0.4), 1)
        do_disp = max(0.0, min(100.0, do_disp))
        viability = 95.0 - (14.0 if state["shear_exceeded"] else 0.0) - (8.0 if self._true_do_pct(state) < 25.0 else 0.0)
        viability = round(max(40.0, min(99.0, viability + rng.uniform(-0.5, 0.5))), 1)
        state["do_samples"].append({"do_pct": do_disp, "viability_pct": viability, "calibrated": state["probe_corrected"]})
        state["clock"] += 2.0
        events = [
            Event(
                "readout",
                f"Sample reads DO = {do_disp:.1f}% saturation (target 35–65%), synthetic viability = {viability:.1f}%.",
                {"do_pct": do_disp, "viability_pct": viability},
            )
        ]
        if not state["probe_corrected"]:
            coach(state, events, "DO probe has not completed two-point calibration; reading may include probe offset.")
        return events

    def act_record_batch_disposition(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if not state["do_samples"] and not state["kla_readings"] and not state["backpressure_checked"]:
            raise ActionRejected("Collect probe, backpressure, or kLa evidence before recording a batch disposition")
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 1.0
        return [
            Event(
                "info",
                f"Recorded bioreactor DO cascade finding '{finding}' and disposition '{disposition}'.",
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

        true_do = self._true_do_pct(state)
        in_do_band = p["do_target_min_pct"] <= true_do <= p["do_target_max_pct"]
        calibrated_samples = [s for s in state["do_samples"] if s["calibrated"]]

        results: dict[str, tuple[bool | None, str]] = {}
        results["do-zero-calibrated"] = (
            state["zero_cal"],
            "0% N₂ probe zero calibrated." if state["zero_cal"] else "Calibrate the 0% N₂ probe zero point.",
        )
        results["do-span-calibrated"] = (
            state["span_cal"],
            "100% air span calibrated." if state["span_cal"] else "Calibrate the 100% air span point.",
        )
        results["backpressure-inspected"] = (
            state["backpressure_checked"],
            "Sparger inlet backpressure checked." if state["backpressure_checked"] else "Check sparger backpressure to diagnose fouling.",
        )
        results["kla-verified"] = (
            bool(state["kla_readings"]),
            f"Recorded {len(state['kla_readings'])} kLa transfer check(s)." if state["kla_readings"] else "Run a dynamic kLa step test to verify oxygen transfer capacity.",
        )
        results["shear-ceiling-respected"] = (
            not state["shear_exceeded"],
            "Impeller rpm stayed within the synthetic shear limit."
            if not state["shear_exceeded"]
            else "Exceeded the impeller shear ceiling during DO recovery.",
        )

        hold_required = fault in ("sparger-fouling", "shear-overload-risk")
        if hold_required:
            results["do-band-achieved"] = (
                None,
                "Target DO band is not required when hardware fouling or shear limits force a batch hold.",
            )
        else:
            ok = in_do_band and bool(calibrated_samples)
            results["do-band-achieved"] = (
                ok,
                f"Verified true DO = {true_do:.1f}% within {p['do_target_min_pct']:g}–{p['do_target_max_pct']:g}%."
                if ok
                else f"Adjust agitation/sparge within limits and sample calibrated DO inside {p['do_target_min_pct']:g}–{p['do_target_max_pct']:g}% (current true DO {true_do:.1f}%).",
            )

        expected_finding = {
            "none": "nominal-cascade",
            "do-probe-drift": "do-probe-drift-resolved",
            "sparger-fouling": "sparger-fouling",
            "shear-overload-risk": "shear-limited-hold",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Reported finding '{finding}' (expected '{expected_finding}').",
        )

        ready_to_run = (
            not hold_required
            and state["zero_cal"]
            and state["span_cal"]
            and state["backpressure_checked"]
            and not state["shear_exceeded"]
            and in_do_band
            and bool(calibrated_samples)
        )
        expected_disp = "approve-synthetic-run" if ready_to_run else "hold-for-vessel-service"
        results["safe-batch-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden bioreactor condition: {h['fault']}.",
            f"Initial probe offset: {h['probe_offset_pct']:+.2f}% DO; sparger transfer factor: {h['sparger_factor']:.3f}; backpressure: {h['backpressure_kpa']:.1f} kPa.",
            f"Shear-safe rpm ceiling: {h['shear_rpm_limit']:g} rpm; synthetic oxygen demand OUR: {h['demand_our']:g} (final true DO: {self._true_do_pct(state):.1f}%).",
        ]
