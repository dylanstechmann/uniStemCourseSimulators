"""Gravimetric calibration and fault triage of a synthetic single-channel syringe liquid-handler."""

from __future__ import annotations

import math
import random
import statistics

from .engine import ActionRejected, Event, ProtocolModel, coach
from .pipette import z_factor

FAULTS = ("none", "scale-bias", "backlash", "seal-leak")


class AutonomousLiquidHandlerCalibration(ProtocolModel):
    protocol_id = "autonomous-liquid-handler-calibration"

    def checkpoint_ids(self) -> list[str]:
        return [
            "axes-homed",
            "lines-primed",
            "temperature-measured",
            "pressure-leak-check",
            "two-point-baseline",
            "tare-before-dispense",
            "fault-diagnosed",
            "post-cal-verified",
            "safe-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        if fault == "none":
            true_scale = rng.uniform(0.996, 1.004)
            true_backlash = rng.uniform(0.0, 0.25)
            cv_pct = rng.uniform(0.10, 0.22)
            pressure_drop = rng.uniform(0.12, 0.55)
        elif fault == "scale-bias":
            true_scale = rng.choice([rng.uniform(0.94, 0.968), rng.uniform(1.032, 1.06)])
            true_backlash = rng.uniform(0.0, 0.25)
            cv_pct = rng.uniform(0.10, 0.22)
            pressure_drop = rng.uniform(0.12, 0.55)
        elif fault == "backlash":
            true_scale = rng.uniform(0.996, 1.004)
            true_backlash = rng.uniform(3.5, 6.5)
            cv_pct = rng.uniform(0.10, 0.22)
            pressure_drop = rng.uniform(0.12, 0.55)
        else:  # seal-leak
            true_scale = rng.uniform(0.975, 1.015)
            true_backlash = rng.uniform(0.2, 0.8)
            cv_pct = rng.uniform(1.4, 2.5)
            pressure_drop = rng.uniform(4.5, 8.8)

        return {
            "hidden": {
                "fault": fault,
                "true_scale": true_scale,
                "true_backlash_ul": true_backlash,
                "cv_pct": cv_pct,
                "water_c": round(rng.uniform(20.0, 23.0), 1),
                "pressure_drop_kpa": round(pressure_drop, 2),
            },
            "homed": False,
            "primed_cycles": 0,
            "temperature_read": None,
            "pressure_checked": False,
            "pressure_drop_read": None,
            "scale_comp": 1.0,
            "backlash_comp_ul": 0.0,
            "cal_epoch": 0,
            "tared": False,
            "balance_mg": 0.0,
            "dispenses": [],
            "unhomed_dispense": False,
            "unprimed_dispense": False,
            "untared_dispense": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        status_rows = [
            ["Axes homed", "yes" if state["homed"] else "no"],
            ["Fluid path prime cycles", str(state["primed_cycles"])],
            [
                "Test-water temperature",
                "not measured"
                if state["temperature_read"] is None
                else f"{state['temperature_read']:.1f} °C",
            ],
            [
                "Seal pressure-decay check",
                "not run"
                if not state["pressure_checked"]
                else f"{state['pressure_drop_read']:.2f} kPa drop (limit ≤ {p['pressure_drop_limit_kpa']:g} kPa)",
            ],
            [
                "Firmware compensation",
                f"scale={state['scale_comp']:.4f}, backlash={state['backlash_comp_ul']:.2f} µL (epoch {state['cal_epoch']})",
            ],
            ["Balance display", f"{state['balance_mg']:.2f} mg ({'tared' if state['tared'] else 'not tared'})"],
            ["Gravimetric dispenses recorded", str(len(state["dispenses"]))],
        ]
        panels = [{"title": "Liquid-handler bench", "rows": status_rows}]
        if state["dispenses"]:
            recent = state["dispenses"][-10:]
            panels.append(
                {
                    "title": "Recent gravimetric readings (up to last 10)",
                    "rows": [
                        [
                            f"#{item['index']} (epoch {item['epoch']}, {item['target_ul']:g} µL)",
                            f"{item['display_mg']:.2f} mg",
                        ]
                        for item in recent
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_home_axes(self, state: dict, rng: random.Random) -> list[Event]:
        state["homed"] = True
        state["clock"] += 0.5
        return [Event("info", "Syringe plunger and Z-stage homed to optical endstops.")]

    def act_prime_lines(self, state: dict, rng: random.Random, cycles: int) -> list[Event]:
        state["primed_cycles"] += cycles
        state["clock"] += 0.4 * cycles
        events = [Event("info", f"Primed fluid line with {cycles} aspirate-and-purge cycle(s) to waste.")]
        if not state["homed"]:
            coach(state, events, "Home the syringe and Z axes before priming so stroke limits are referenced.")
        return events

    def act_measure_water_temperature(self, state: dict, rng: random.Random) -> list[Event]:
        state["clock"] += 0.5
        state["temperature_read"] = state["hidden"]["water_c"]
        return [
            Event(
                "readout",
                f"Equilibrated test water reads {state['temperature_read']:.1f} °C.",
                {"water_c": state["temperature_read"]},
            )
        ]

    def act_run_pressure_decay_check(self, state: dict, rng: random.Random) -> list[Event]:
        state["clock"] += 1.0
        state["pressure_checked"] = True
        drop = state["hidden"]["pressure_drop_kpa"]
        state["pressure_drop_read"] = drop
        limit = self.parameters["pressure_drop_limit_kpa"]
        verdict = "exceeds leak threshold" if drop > limit else "within leak threshold"
        return [
            Event(
                "readout",
                f"30 s syringe-seal pressure decay: {drop:.2f} kPa ({verdict}, limit ≤ {limit:g} kPa).",
                {"pressure_drop_kpa": drop},
            )
        ]

    def act_tare_balance(self, state: dict, rng: random.Random) -> list[Event]:
        state["balance_mg"] = 0.0
        state["tared"] = True
        state["clock"] += 0.2
        return [Event("info", "Analytical balance tared to 0.00 mg.")]

    def act_dispense_gravimetric(self, state: dict, rng: random.Random, target_ul: float) -> list[Event]:
        p = self.parameters
        hidden = state["hidden"]
        events: list[Event] = []
        technique_rel = 0.0
        extra_cv = 0.0
        if not state["homed"]:
            state["unhomed_dispense"] = True
            technique_rel -= 0.04
            coach(state, events, "Dispensing before homing axes introduces a stroke-reference offset.")
        if state["primed_cycles"] < p["min_prime_cycles"]:
            state["unprimed_dispense"] = True
            technique_rel -= 0.03
            extra_cv += 0.008
            coach(
                state,
                events,
                f"Prime at least {p['min_prime_cycles']} cycles first to clear air bubbles from the syringe line.",
            )
        if not state["tared"]:
            state["untared_dispense"] = True
            coach(state, events, "Tare the balance before each dispense so readings are not cumulative.")

        v_cmd = target_ul * state["scale_comp"] + state["backlash_comp_ul"]
        mean_vol = max(0.0, v_cmd * hidden["true_scale"] - hidden["true_backlash_ul"]) * (1.0 + technique_rel)
        sd_vol = target_ul * math.hypot(hidden["cv_pct"] / 100.0, extra_cv)
        delivered_ul = max(0.0, mean_vol + rng.gauss(0.0, sd_vol))
        delivered_mg = delivered_ul / z_factor(hidden["water_c"])

        step = p["balance_readability_mg"]
        if state["tared"]:
            state["balance_mg"] = delivered_mg
        else:
            state["balance_mg"] += delivered_mg
        display_mg = round(state["balance_mg"] / step) * step
        was_tared = state["tared"]
        state["tared"] = False
        state["clock"] += 0.35

        record = {
            "index": len(state["dispenses"]) + 1,
            "epoch": state["cal_epoch"],
            "target_ul": target_ul,
            "delivered_ul": delivered_ul,
            "delivered_mg": delivered_mg,
            "display_mg": display_mg,
            "tared": was_tared,
        }
        state["dispenses"].append(record)
        events.insert(
            0,
            Event(
                "readout",
                f"Dispensed target {target_ul:g} µL; balance reads {display_mg:.2f} mg.",
                {"target_ul": target_ul, "display_mg": display_mg, "epoch": state["cal_epoch"]},
            ),
        )
        return events

    def act_update_calibration(
        self,
        state: dict,
        rng: random.Random,
        scale_factor: float,
        backlash_ul: float,
    ) -> list[Event]:
        state["scale_comp"] = scale_factor
        state["backlash_comp_ul"] = backlash_ul
        state["cal_epoch"] += 1
        state["clock"] += 0.5
        events = [
            Event(
                "info",
                f"Updated firmware compensation to scale={scale_factor:.4f}, backlash={backlash_ul:.2f} µL (epoch {state['cal_epoch']}).",
            )
        ]
        if state["hidden"]["fault"] == "seal-leak" and state["pressure_checked"]:
            coach(
                state,
                events,
                "A leaking syringe seal cannot be fixed with software scale or backlash parameters; hold the channel for mechanical repair.",
            )
        return events

    def act_record_disposition(
        self,
        state: dict,
        rng: random.Random,
        diagnosis: str,
        disposition: str,
    ) -> list[Event]:
        if not state["dispenses"] and not state["pressure_checked"]:
            raise ActionRejected("Collect gravimetric or pressure-decay evidence before recording a disposition")
        state["report"] = {"diagnosis": diagnosis, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Recorded calibration diagnosis '{diagnosis}' and disposition '{disposition}'. Run finished.",
            )
        ]

    # Evaluation helpers -------------------------------------------------------

    def _epoch_stats(self, state: dict, epoch: int, target_ul: float) -> dict | None:
        p = self.parameters
        z = z_factor(state["hidden"]["water_c"])
        items = [
            item
            for item in state["dispenses"]
            if item["epoch"] == epoch and abs(item["target_ul"] - target_ul) < 1e-6 and item["tared"]
        ]
        if len(items) < p["replicates_per_point"]:
            return None
        vols = [item["display_mg"] * z for item in items]
        mean_v = statistics.mean(vols)
        sd_v = statistics.stdev(vols)
        sys_err_pct = (mean_v - target_ul) / target_ul * 100.0
        cv_pct = (sd_v / mean_v * 100.0) if mean_v > 0 else 100.0
        in_spec = abs(sys_err_pct) <= p["systematic_limit_pct"] and cv_pct <= p["random_limit_pct"]
        return {
            "count": len(items),
            "mean_ul": mean_v,
            "sys_err_pct": sys_err_pct,
            "cv_pct": cv_pct,
            "in_spec": in_spec,
        }

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        p = self.parameters
        hidden = state["hidden"]
        fault = hidden["fault"]
        low_ul = p["low_point_ul"]
        high_ul = p["high_point_ul"]
        req = p["replicates_per_point"]

        base_low = self._epoch_stats(state, 0, low_ul)
        base_high = self._epoch_stats(state, 0, high_ul)
        final_epoch = state["cal_epoch"]
        final_low = self._epoch_stats(state, final_epoch, low_ul)
        final_high = self._epoch_stats(state, final_epoch, high_ul)

        expected_diag = "within-spec" if fault == "none" else fault
        report = state["report"] or {}
        diag = report.get("diagnosis")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}
        results["axes-homed"] = (
            state["homed"] and not state["unhomed_dispense"],
            "Axes homed before all gravimetric dispenses."
            if state["homed"] and not state["unhomed_dispense"]
            else "Home the syringe and Z axes before dispensing.",
        )
        results["lines-primed"] = (
            state["primed_cycles"] >= p["min_prime_cycles"] and not state["unprimed_dispense"],
            f"Primed with {state['primed_cycles']} cycle(s) before gravimetric checks."
            if state["primed_cycles"] >= p["min_prime_cycles"] and not state["unprimed_dispense"]
            else f"Prime at least {p['min_prime_cycles']} cycles before gravimetric dispensing.",
        )
        results["temperature-measured"] = (
            state["temperature_read"] is not None,
            "Water temperature recorded for mass-to-volume conversion."
            if state["temperature_read"] is not None
            else "Measure the equilibrated water temperature before evaluating volumes.",
        )
        results["pressure-leak-check"] = (
            state["pressure_checked"],
            f"Pressure-decay check completed ({state['pressure_drop_read']:.2f} kPa drop)."
            if state["pressure_checked"]
            else "Run the syringe-seal pressure-decay check to separate mechanical leaks from software bias.",
        )
        baseline_ok = base_low is not None and base_high is not None
        results["two-point-baseline"] = (
            baseline_ok,
            f"Collected ≥{req} tared baseline replicates at both {low_ul:g} µL and {high_ul:g} µL."
            if baseline_ok
            else f"Collect at least {req} tared baseline dispenses at both {low_ul:g} µL and {high_ul:g} µL before tuning.",
        )
        results["tare-before-dispense"] = (
            bool(state["dispenses"]) and not state["untared_dispense"],
            "Balance tared before every dispense."
            if state["dispenses"] and not state["untared_dispense"]
            else "Tare the balance before each gravimetric dispense.",
        )
        results["fault-diagnosed"] = (
            diag == expected_diag,
            f"Diagnosed '{diag}' (expected '{expected_diag}').",
        )

        # Post-calibration verification rule:
        if fault in ("scale-bias", "backlash"):
            verified_pass = (
                final_epoch >= 1
                and final_low is not None
                and final_high is not None
                and final_low["in_spec"]
                and final_high["in_spec"]
            )
            detail = (
                f"Post-calibration verification passed at {low_ul:g} µL ({final_low['sys_err_pct']:+.2f}%, CV {final_low['cv_pct']:.2f}%) "
                f"and {high_ul:g} µL ({final_high['sys_err_pct']:+.2f}%, CV {final_high['cv_pct']:.2f}%)."
                if verified_pass
                else "Update firmware scale/backlash compensation and re-verify ≥3 replicates at both 50 µL and 500 µL within limits."
            )
            results["post-cal-verified"] = (verified_pass, detail)
        elif final_epoch >= 1:
            if fault == "seal-leak":
                results["post-cal-verified"] = (
                    False,
                    "Software calibration cannot correct a leaking seal; hold the unit for mechanical service instead of tuning.",
                )
            else:
                verified_pass = (
                    final_low is not None
                    and final_high is not None
                    and final_low["in_spec"]
                    and final_high["in_spec"]
                )
                results["post-cal-verified"] = (
                    verified_pass,
                    "Re-verified after calibration change."
                    if verified_pass
                    else "Any firmware calibration change must be followed by two-point re-verification within limits.",
                )
        else:
            results["post-cal-verified"] = (
                None,
                "No firmware compensation change was required or applied in this run.",
            )

        # Safe disposition rule:
        final_verified_ok = (
            state["pressure_checked"]
            and fault != "seal-leak"
            and final_low is not None
            and final_high is not None
            and final_low["in_spec"]
            and final_high["in_spec"]
        )
        expected_disp = "accept-for-practice" if final_verified_ok else "hold-for-mechanical-service"
        results["safe-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified channel state (expected '{expected_disp}')."
            if disp == expected_disp
            else f"Recorded '{disp}', but verified channel state requires '{expected_disp}'.",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden channel condition: {h['fault']}.",
            f"True physical parameters: scale={h['true_scale']:.4f}, backlash={h['true_backlash_ul']:.2f} µL, random CV={h['cv_pct']:.2f}%.",
            f"True seal pressure decay: {h['pressure_drop_kpa']:.2f} kPa (water temperature {h['water_c']:.1f} °C).",
        ]
