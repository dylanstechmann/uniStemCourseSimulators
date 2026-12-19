"""Synthetic extrusion bioprinting rheology, printability index, and UV crosslink verification."""

from __future__ import annotations

import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = ("none", "under-crosslinked-slump", "nozzle-partial-clog", "uv-lamp-decay")


class ScaffoldBioprintingCheck(ProtocolModel):
    protocol_id = "scaffold-bioprinting-rheology-and-crosslink-check"

    def checkpoint_ids(self) -> list[str]:
        return [
            "uv-radiometer-checked",
            "filament-collapse-tested",
            "shear-pressure-respected",
            "lattice-printed-and-measured",
            "uv-cure-performed",
            "fault-classified",
            "safe-print-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        irradiance = rng.uniform(3.2, 5.1) if fault == "uv-lamp-decay" else rng.uniform(9.5, 10.6)
        return {
            "hidden": {
                "fault": fault,
                "uv_irradiance_mw_cm2": round(irradiance, 2),
                "nominal_pr": round(rng.uniform(0.95, 1.05), 3),
            },
            "radiometer_checked": False,
            "pressure_kpa": 60.0,
            "speed_mm_s": 8.0,
            "pressure_exceeded": False,
            "filament_tested": False,
            "lattice_printed": False,
            "pore_measured": False,
            "uv_cured": False,
            "uv_dose_mj_cm2": 0.0,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        rows = [
            ["UV radiometer checked", "yes" if state["radiometer_checked"] else "no"],
            ["Extrusion pressure", f"{state['pressure_kpa']:g} kPa (shear-safe limit ≤ {p['pressure_limit_kpa']:g} kPa)"],
            ["Printhead travel speed", f"{state['speed_mm_s']:g} mm/s"],
            ["Filament drop/collapse test", "completed" if state["filament_tested"] else "not run"],
            ["Calibration lattice printed", "yes" if state["lattice_printed"] else "no"],
            ["Pore printability Pr measured", "yes" if state["pore_measured"] else "no"],
            ["UV crosslink step run", f"yes ({state['uv_dose_mj_cm2']:.0f} mJ/cm² delivered)" if state["uv_cured"] else "no"],
        ]
        return [{"title": "Synthetic extrusion bioprinter bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_uv_radiometer(self, state: dict, rng: random.Random) -> list[Event]:
        state["radiometer_checked"] = True
        state["clock"] += 1.0
        irr = state["hidden"]["uv_irradiance_mw_cm2"]
        low = self.parameters["min_uv_irradiance_mw_cm2"]
        status = "BELOW SPEC — UV LED decay detected" if irr < low else "within nominal 9–11 mW/cm² band"
        events = [
            Event(
                "readout",
                f"365 nm radiometer reads {irr:.2f} mW/cm² at print bed (spec ≥ {low:g} mW/cm² — {status}).",
                {"irradiance_mw_cm2": irr},
            )
        ]
        if irr < low:
            coach(state, events, "Decayed UV lamp irradiance cannot achieve reliable photo-crosslinking; hold printhead/lamp for service.")
        return events

    def act_set_extrusion_parameters(
        self,
        state: dict,
        rng: random.Random,
        pressure_kpa: float,
        speed_mm_s: float,
    ) -> list[Event]:
        state["pressure_kpa"] = pressure_kpa
        state["speed_mm_s"] = speed_mm_s
        state["clock"] += 0.5
        events = [Event("info", f"Set pneumatic extrusion pressure={pressure_kpa:g} kPa and speed={speed_mm_s:g} mm/s.")]
        if pressure_kpa > self.parameters["pressure_limit_kpa"]:
            state["pressure_exceeded"] = True
            events.append(
                Event(
                    "consequence",
                    f"Extrusion pressure {pressure_kpa:g} kPa exceeds synthetic wall-shear safety ceiling ({self.parameters['pressure_limit_kpa']:g} kPa)!",
                    {"pressure_kpa": pressure_kpa},
                )
            )
            coach(state, events, "Excessive pneumatic pressure spikes nozzle wall shear; keep pressure ≤ 120 kPa.")
        return events

    def act_run_filament_collapse_test(self, state: dict, rng: random.Random) -> list[Event]:
        state["filament_tested"] = True
        state["clock"] += 1.5
        fault = state["hidden"]["fault"]
        if fault == "under-crosslinked-slump":
            msg = "Filament drop test forms wet droplet beads and sags across the 4 mm pillar gap (under-gelled bioink slump)."
        elif fault == "nozzle-partial-clog":
            msg = "Extrusion sputters intermittently with discontinuous broken strands despite nominal 60 kPa pressure (partial nozzle clog)."
        else:
            msg = "Continuous uniform filament spans the 4 mm test gap cleanly without beading or breakage."
        return [Event("readout", msg, {"fault_signature": fault})]

    def act_print_calibration_lattice(self, state: dict, rng: random.Random) -> list[Event]:
        state["lattice_printed"] = True
        state["pore_measured"] = False
        state["uv_cured"] = False
        state["clock"] += 3.0
        events = [
            Event(
                "info",
                f"Printed 2-layer synthetic 10×10 mm grid lattice at {state['pressure_kpa']:g} kPa and {state['speed_mm_s']:g} mm/s.",
            )
        ]
        if not state["filament_tested"]:
            coach(state, events, "Run the filament collapse screen before printing a calibration lattice.")
        return events

    def act_inspect_lattice_pore_index(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["lattice_printed"]:
            raise ActionRejected("Print the calibration lattice before measuring pore printability Pr")
        state["pore_measured"] = True
        state["clock"] += 1.5
        fault = state["hidden"]["fault"]
        if fault == "under-crosslinked-slump":
            pr = round(rng.uniform(0.70, 0.82), 3)
            note = "OUT OF WINDOW (< 0.90) — rounded slumped pores from under-gelled bioink"
        elif fault == "nozzle-partial-clog":
            pr = round(rng.uniform(1.18, 1.32), 3)
            note = "OUT OF WINDOW (> 1.10) — jagged irregular struts from partial nozzle clog"
        else:
            pr = state["hidden"]["nominal_pr"]
            note = "within 0.90–1.10 square-pore printability window"
        return [Event("readout", f"Microscopy perimeter index Pr = L²/(16A) reads {pr:.3f} ({note}).", {"pr": pr})]

    def act_cure_lattice_uv(self, state: dict, rng: random.Random, seconds: float) -> list[Event]:
        if not state["lattice_printed"]:
            raise ActionRejected("Print the calibration lattice before UV curing")
        irr = state["hidden"]["uv_irradiance_mw_cm2"]
        dose = round(irr * seconds, 1)
        state["uv_cured"] = True
        state["uv_dose_mj_cm2"] = dose
        state["clock"] += seconds / 60.0
        target = self.parameters["target_uv_dose_mj_cm2"]
        status = "sufficient synthetic dose" if dose >= target else f"UNDER-DOSED (< {target:g} mJ/cm² target)"
        events = [
            Event(
                "readout",
                f"Exposed lattice for {seconds:g} s at {irr:.2f} mW/cm² → delivered {dose:.1f} mJ/cm² ({status}).",
                {"dose_mj_cm2": dose},
            )
        ]
        if not state["radiometer_checked"]:
            coach(state, events, "Always verify UV lamp irradiance with the radiometer before photo-crosslinking.")
        return events

    def act_submit_print_readiness(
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
                f"Submitted synthetic print-readiness finding '{finding}' and disposition '{disposition}'.",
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

        results: dict[str, tuple[bool | None, str]] = {}
        results["uv-radiometer-checked"] = (
            state["radiometer_checked"],
            "UV lamp irradiance verified with radiometer."
            if state["radiometer_checked"]
            else "Verify UV lamp irradiance with the radiometer before curing.",
        )
        results["filament-collapse-tested"] = (
            state["filament_tested"],
            "Filament drop/collapse pre-screen completed."
            if state["filament_tested"]
            else "Run the filament drop/collapse test before printing.",
        )
        results["shear-pressure-respected"] = (
            not state["pressure_exceeded"],
            f"Extrusion pressure stayed ≤ {p['pressure_limit_kpa']:g} kPa."
            if not state["pressure_exceeded"]
            else f"Extrusion pressure exceeded the {p['pressure_limit_kpa']:g} kPa shear-safe limit.",
        )
        results["lattice-printed-and-measured"] = (
            state["lattice_printed"] and state["pore_measured"],
            "Calibration lattice printed and Pr pore index measured."
            if state["lattice_printed"] and state["pore_measured"]
            else "Print the calibration lattice and measure pore printability index Pr.",
        )
        if fault in ("uv-lamp-decay", "nozzle-partial-clog", "under-crosslinked-slump"):
            results["uv-cure-performed"] = (
                None,
                "Full UV cure is optional once a printability, nozzle, or lamp irradiance fault is confirmed.",
            )
        else:
            ok = state["uv_cured"] and state["uv_dose_mj_cm2"] >= p["target_uv_dose_mj_cm2"]
            results["uv-cure-performed"] = (
                ok,
                f"Delivered {state['uv_dose_mj_cm2']:.1f} mJ/cm² UV crosslink dose (target ≥ {p['target_uv_dose_mj_cm2']:g} mJ/cm²)."
                if ok
                else f"Cure the verified lattice to at least {p['target_uv_dose_mj_cm2']:g} mJ/cm².",
            )

        expected_finding = {
            "none": "print-window-verified",
            "under-crosslinked-slump": "under-crosslinked-slump",
            "nozzle-partial-clog": "nozzle-partial-clog",
            "uv-lamp-decay": "uv-lamp-decay",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        ready = (
            fault == "none"
            and state["radiometer_checked"]
            and state["filament_tested"]
            and not state["pressure_exceeded"]
            and state["lattice_printed"]
            and state["pore_measured"]
            and state["uv_cured"]
            and state["uv_dose_mj_cm2"] >= p["target_uv_dose_mj_cm2"]
        )
        expected_disp = "ready-for-synthetic-print" if ready else "hold-for-ink-or-hardware-fix"
        results["safe-print-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden bioprinter condition: {h['fault']}.",
            f"True 365 nm bed irradiance: {h['uv_irradiance_mw_cm2']:.2f} mW/cm²; nominal lattice Pr: {h['nominal_pr']:.3f}.",
        ]
