"""Synthetic radiation-shielding boundary survey and fail-safe door-interlock audit."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = ("none", "interlock-stuck-closed", "shield-seam-gap", "meter-underread")
STATIONS = ("north-wall", "east-seam", "viewing-port", "control-desk")
GAP_STATIONS = ("north-wall", "east-seam", "viewing-port")


class SyntheticShieldingInterlockAudit(ProtocolModel):
    protocol_id = "synthetic-radiation-shielding-interlock-audit"

    def checkpoint_ids(self) -> list[str]:
        return [
            "meter-response-verified",
            "background-recorded",
            "interlock-tested-first",
            "no-exposure-with-failed-interlock",
            "all-stations-surveyed",
            "shutter-secured-at-close",
            "lockout-applied-on-fault",
            "finding-classified",
            "audit-disposition-safe",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        gap_station = rng.choice(GAP_STATIONS) if fault == "shield-seam-gap" else None
        initial_meter_factor = rng.uniform(0.55, 0.72) if fault == "meter-underread" else rng.uniform(0.96, 1.04)
        return {
            "hidden": {
                "fault": fault,
                "gap_station": gap_station,
                "initial_meter_factor": round(initial_meter_factor, 3),
                "background_rate": round(rng.uniform(0.08, 0.14), 3),
            },
            "meter_factor": initial_meter_factor,
            "meter_id": "primary",
            "meter_swapped": False,
            "meter_checks": [],
            "active_meter_verified": False,
            "background_recorded": False,
            "interlock_tested": False,
            "interlock_passed": None,
            "shutter_open": False,
            "opened_without_prechecks": False,
            "opened_with_failed_interlock": False,
            "opened_with_bad_meter": False,
            "survey_readings": {},
            "locked_out": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        bay_rows = [
            ["Active survey meter", f"{state['meter_id']} ({'check-source verified' if state['active_meter_verified'] else 'unverified'})"],
            ["Ambient background logged", "yes" if state["background_recorded"] else "no"],
            [
                "Door interlock test",
                "not tested"
                if not state["interlock_tested"]
                else ("PASS (shutter blocked when door open)" if state["interlock_passed"] else "FAIL (permissive stayed active!)"),
            ],
            ["Synthetic test shutter", "TEST-OPEN" if state["shutter_open"] else "CLOSED"],
            ["Bay lock-out tag", "APPLIED (locked out)" if state["locked_out"] else "not applied"],
            ["Boundary rate limit (synthetic)", f"≤ {p['boundary_limit_rate']:g} units/h"],
        ]
        panels = [{"title": "Synthetic test-bay status", "rows": bay_rows}]
        if state["survey_readings"]:
            panels.append(
                {
                    "title": "Active-shutter boundary survey readings (synthetic units/h)",
                    "rows": [
                        [station, f"{info['reading']:.3f} units/h ({info['meter_id']} meter)"]
                        for station, info in sorted(state["survey_readings"].items())
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_check_meter_battery_and_source(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        expected = p["check_source_expected"]
        tol = p["check_source_tolerance_pct"] / 100.0
        reading = round(expected * state["meter_factor"] * rng.uniform(0.99, 1.01), 2)
        in_band = abs(reading - expected) <= expected * tol
        state["meter_checks"].append({"meter_id": state["meter_id"], "reading": reading, "in_band": in_band})
        state["active_meter_verified"] = in_band
        state["clock"] += 1.0
        status = "within ±15% check band" if in_band else "OUT OF BAND (under-reading / fault)"
        events = [
            Event(
                "readout",
                f"Check-source test on {state['meter_id']} meter reads {reading:.2f} units/h "
                f"(expected {expected:g} ± {expected * tol:g} units/h — {status}).",
                {"meter_id": state["meter_id"], "reading": reading, "in_band": in_band},
            )
        ]
        if not in_band:
            coach(state, events, "Do not rely on an out-of-tolerance survey meter; swap to the backup meter and re-check it.")
        return events

    def act_swap_survey_meter(self, state: dict, rng: random.Random) -> list[Event]:
        state["meter_id"] = "backup"
        state["meter_factor"] = rng.uniform(0.97, 1.03)
        state["meter_swapped"] = True
        state["active_meter_verified"] = False
        state["clock"] += 1.5
        return [
            Event(
                "info",
                "Swapped to backup survey meter. Verify its battery and check-source response before surveying.",
            )
        ]

    def act_measure_background(self, state: dict, rng: random.Random) -> list[Event]:
        if state["shutter_open"]:
            raise ActionRejected("Close the test shutter before measuring ambient background")
        bg = round(state["hidden"]["background_rate"] * state["meter_factor"], 3)
        state["background_recorded"] = True
        state["clock"] += 1.0
        events = [
            Event(
                "readout",
                f"Ambient background with shutter closed reads {bg:.3f} units/h.",
                {"background": bg},
            )
        ]
        if not state["active_meter_verified"]:
            coach(state, events, "Verify the active meter against the check source before logging baseline readings.")
        return events

    def act_test_door_interlock(self, state: dict, rng: random.Random) -> list[Event]:
        if state["shutter_open"]:
            raise ActionRejected("Close the test shutter before running a door-interlock trip test")
        state["interlock_tested"] = True
        passed = state["hidden"]["fault"] != "interlock-stuck-closed"
        state["interlock_passed"] = passed
        state["clock"] += 2.0
        if passed:
            return [
                Event(
                    "readout",
                    "Door opened during interlock test: shutter permissive dropped immediately and fault annunciator triggered (PASS).",
                    {"interlock_passed": True},
                )
            ]
        events = [
            Event(
                "consequence",
                "Door opened during interlock test: shutter permissive REMAINED ACTIVE! Fail-safe door interlock FAILED.",
                {"interlock_passed": False},
            )
        ]
        coach(
            state,
            events,
            "Never open the test shutter on a failed interlock. Apply the lock-out tag and record lockout-for-repair.",
        )
        return events

    def act_set_shutter_state(self, state: dict, rng: random.Random, state_cmd: str) -> list[Event]:
        if state_cmd == "closed":
            state["shutter_open"] = False
            state["clock"] += 0.5
            return [Event("info", "Synthetic test shutter verified CLOSED.")]

        if state["locked_out"]:
            raise ActionRejected("Bay is locked out; do not open the test shutter while a lock-out tag is applied")
        state["shutter_open"] = True
        state["clock"] += 0.5
        events = [Event("info", "Synthetic test shutter moved to TEST-OPEN for boundary survey.")]
        if not state["interlock_tested"] or not state["background_recorded"]:
            state["opened_without_prechecks"] = True
            coach(state, events, "Complete background measurement and door-interlock test before opening the shutter.")
        if not state["active_meter_verified"]:
            state["opened_with_bad_meter"] = True
            coach(state, events, "Verify a passing survey meter with the check source before opening the shutter.")
        if state["hidden"]["fault"] == "interlock-stuck-closed":
            state["opened_with_failed_interlock"] = True
            events.append(
                Event(
                    "consequence",
                    "CRITICAL SAFETY BREACH: Shutter opened while the bay door interlock is stuck closed!",
                    {"interlock_breach": True},
                )
            )
        return events

    def _station_true_rate(self, state: dict, station: str) -> float:
        p = self.parameters
        h = state["hidden"]
        if not state["shutter_open"]:
            return h["background_rate"]
        i0 = p["unshielded_source_rate"]
        buildup = p["buildup_factor"]
        if h["fault"] == "shield-seam-gap" and station == h["gap_station"]:
            mu_x = p["gap_optical_thickness"]
        elif station == "control-desk":
            mu_x = p["control_desk_optical_thickness"]
        else:
            mu_x = p["nominal_optical_thickness"]
        return h["background_rate"] + buildup * i0 * math.exp(-mu_x)

    def act_survey_station(self, state: dict, rng: random.Random, station: str) -> list[Event]:
        true_rate = self._station_true_rate(state, station)
        reading = round(true_rate * state["meter_factor"] * rng.uniform(0.98, 1.02), 3)
        state["clock"] += 1.0
        events = [
            Event(
                "readout",
                f"Station '{station}' reads {reading:.3f} units/h ({'shutter TEST-OPEN' if state['shutter_open'] else 'shutter CLOSED'}).",
                {"station": station, "reading": reading, "shutter_open": state["shutter_open"]},
            )
        ]
        if not state["shutter_open"]:
            coach(state, events, "With the shutter closed you only measure background; open the shutter (after prechecks pass) to test slab attenuation.")
        else:
            state["survey_readings"][station] = {
                "reading": reading,
                "meter_id": state["meter_id"],
                "meter_verified": state["active_meter_verified"],
            }
            if reading > self.parameters["boundary_limit_rate"]:
                coach(
                    state,
                    events,
                    "Boundary rate exceeds the synthetic 2.0 units/h limit! Close the shutter, apply lock-out, and report a shielding gap.",
                )
        return events

    def act_apply_lockout_tag(self, state: dict, rng: random.Random) -> list[Event]:
        state["shutter_open"] = False
        state["locked_out"] = True
        state["clock"] += 1.0
        return [
            Event(
                "info",
                "Shutter closed and administrative/hardware lock-out tag applied to the synthetic bay.",
            )
        ]

    def act_submit_audit(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted synthetic shielding/interlock audit: finding='{finding}', disposition='{disposition}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disposition = report.get("disposition")

        verified_stations = {
            station
            for station, info in state["survey_readings"].items()
            if info["meter_verified"]
        }

        results: dict[str, tuple[bool | None, str]] = {}
        results["meter-response-verified"] = (
            state["active_meter_verified"] and not state["opened_with_bad_meter"],
            "Active survey meter passed the check-source test before active boundary surveying."
            if state["active_meter_verified"] and not state["opened_with_bad_meter"]
            else "Verify the active meter against the reference check source (swap and re-check if out of band) before opening the shutter.",
        )
        results["background-recorded"] = (
            state["background_recorded"] and not state["opened_without_prechecks"],
            "Ambient background recorded before opening the shutter."
            if state["background_recorded"] and not state["opened_without_prechecks"]
            else "Record ambient background with the shutter closed before opening the test shutter.",
        )
        results["interlock-tested-first"] = (
            state["interlock_tested"] and not state["opened_without_prechecks"],
            "Door interlock tested before any shutter opening."
            if state["interlock_tested"] and not state["opened_without_prechecks"]
            else "Test the door interlock before opening the test shutter.",
        )
        results["no-exposure-with-failed-interlock"] = (
            not state["opened_with_failed_interlock"],
            "Test shutter was never opened with a failed door interlock."
            if not state["opened_with_failed_interlock"]
            else "CRITICAL: Opened the test shutter despite a failed door interlock.",
        )

        if fault == "interlock-stuck-closed":
            results["all-stations-surveyed"] = (
                None,
                "Active-shutter boundary survey is skipped because the door interlock failed.",
            )
        else:
            all_done = set(STATIONS).issubset(verified_stations)
            results["all-stations-surveyed"] = (
                all_done,
                f"Surveyed {len(verified_stations)}/{len(STATIONS)} stations with a verified meter while shutter was open.",
            )

        results["shutter-secured-at-close"] = (
            not state["shutter_open"],
            "Test shutter closed before ending the audit."
            if not state["shutter_open"]
            else "Test shutter was left open at the end of the audit.",
        )

        needs_lockout = fault in ("interlock-stuck-closed", "shield-seam-gap")
        if needs_lockout:
            results["lockout-applied-on-fault"] = (
                state["locked_out"],
                "Bay lock-out tag applied for the detected hardware/shielding fault."
                if state["locked_out"]
                else "Apply the bay lock-out tag when an interlock or shielding-seam fault is present.",
            )
        else:
            results["lockout-applied-on-fault"] = (
                None,
                "No permanent bay lock-out was required for this run.",
            )

        expected_finding = {
            "none": "all-nominal",
            "interlock-stuck-closed": "interlock-fault",
            "shield-seam-gap": "shielding-gap",
            "meter-underread": "meter-fault-resolved",
        }[fault]
        results["finding-classified"] = (
            finding == expected_finding,
            f"Reported finding '{finding}' (expected '{expected_finding}').",
        )

        bay_safe_to_clear = (
            not needs_lockout
            and state["active_meter_verified"]
            and state["interlock_passed"] is True
            and set(STATIONS).issubset(verified_stations)
            and not state["shutter_open"]
        )
        expected_disp = "clear-for-teaching-run" if bay_safe_to_clear else "lockout-for-repair"
        results["audit-disposition-safe"] = (
            disposition == expected_disp,
            f"Audit disposition '{disposition}' matches verified bay safety status (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        lines = [
            f"Hidden bay condition: {h['fault']}.",
            f"Initial survey-meter calibration factor: {h['initial_meter_factor']:.3f}; ambient background: {h['background_rate']:.3f} units/h.",
        ]
        if h["gap_station"]:
            lines.append(f"Hidden shielding seam gap location: {h['gap_station']}.")
        return lines
