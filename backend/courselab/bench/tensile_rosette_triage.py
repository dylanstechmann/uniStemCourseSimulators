"""Synthetic uniaxial tensile loading and 0°/45°/90° rosette strain-gauge fault triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "rosette-45-channel-swap",
    "uncompensated-thermal-drift",
    "grip-slippage-compliance",
)


class TensileRosetteTriage(ProtocolModel):
    protocol_id = "tensile-and-rosette-strain-gauge-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "bridges-zeroed-before-load",
            "thermal-hold-checked",
            "safe-elastic-load-cap",
            "rosette-and-modulus-measured",
            "unload-hysteresis-verified",
            "unloaded-at-end",
            "fault-classified",
            "safe-dataset-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        true_modulus_gpa = round(rng.uniform(68.4, 69.6), 2)
        true_poisson = round(rng.uniform(0.326, 0.334), 3)
        thermal_drift_ue = (
            round(rng.uniform(142.0, 183.0), 1)
            if fault == "uncompensated-thermal-drift"
            else 0.0
        )
        slip_xh_modulus_gpa = (
            round(rng.uniform(26.5, 29.8), 1)
            if fault == "grip-slippage-compliance"
            else round(true_modulus_gpa * rng.uniform(0.965, 0.990), 1)
        )
        grip_slip_residual_mm = (
            round(rng.uniform(0.38, 0.55), 3)
            if fault == "grip-slippage-compliance"
            else round(rng.uniform(0.001, 0.006), 3)
        )
        unzeroed_bridge_offset_ue = round(rng.uniform(180.0, 320.0), 1)
        return {
            "hidden": {
                "fault": fault,
                "true_modulus_gpa": true_modulus_gpa,
                "true_poisson": true_poisson,
                "thermal_drift_ue": thermal_drift_ue,
                "slip_xh_modulus_gpa": slip_xh_modulus_gpa,
                "grip_slip_residual_mm": grip_slip_residual_mm,
                "unzeroed_bridge_offset_ue": unzeroed_bridge_offset_ue,
            },
            "bridges_zeroed": False,
            "loaded_before_zeroing": False,
            "thermal_hold_checked": False,
            "load_kn": 0.0,
            "peak_load_kn": 0.0,
            "ever_loaded": False,
            "elastic_cap_exceeded": False,
            "yield_exceeded": False,
            "rosette_read": False,
            "unload_hysteresis_checked": False,
            "wiring_grips_inspected": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        rows = [
            [
                "Bridges zeroed & geometry logged",
                f"yes (A = {p['coupon_area_mm2']:g} mm², L0 = {p['gauge_length_mm']:g} mm)"
                if state["bridges_zeroed"]
                else "no",
            ],
            [
                "Zero-load thermal hold",
                "completed" if state["thermal_hold_checked"] else "not run",
            ],
            [
                "Applied tensile load",
                f"{state['load_kn']:.2f} kN (safe elastic cap ≤ {p['safe_load_cap_kn']:g} kN)",
            ],
            [
                "Rosette & extensometer read",
                "yes" if state["rosette_read"] else "no",
            ],
            [
                "Unload hysteresis checked",
                "yes" if state["unload_hysteresis_checked"] else "no",
            ],
            [
                "Wiring & grips inspected",
                "yes" if state["wiring_grips_inspected"] else "no",
            ],
        ]
        return [{"title": "Synthetic tensile & rosette bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_measure_coupon_and_zero_bridges(self, state: dict, rng: random.Random) -> list[Event]:
        if state["load_kn"] > 0.0:
            raise ActionRejected("Unload the tensile frame to 0 kN before zeroing strain-gauge bridges and load cell")
        p = self.parameters
        state["bridges_zeroed"] = True
        state["clock"] += 1.0
        area = p["coupon_area_mm2"]
        gauge = p["gauge_length_mm"]
        return [
            Event(
                "info",
                (
                    f"Logged synthetic 6061-T6 dogbone dimensions (A = {area:.1f} mm², L0 = {gauge:.1f} mm) "
                    "and zeroed load cell plus 0°/45°/90° Wheatstone rosette bridges."
                ),
                {"area_mm2": area, "gauge_length_mm": gauge},
            )
        ]

    def act_run_zero_load_thermal_hold(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["bridges_zeroed"]:
            raise ActionRejected(
                "Measure coupon geometry and zero the strain-gauge bridges before running the zero-load thermal hold"
            )
        if state["load_kn"] > 0.0:
            raise ActionRejected("Unload the tensile frame to 0 kN before running the zero-load thermal hold")
        state["thermal_hold_checked"] = True
        state["clock"] += 5.0
        h = state["hidden"]
        limit = self.parameters["thermal_drift_limit_ue"]
        if h["fault"] == "uncompensated-thermal-drift":
            base = h["thermal_drift_ue"]
            de0 = round(base + rng.uniform(-1.5, 1.5), 1)
            de45 = round(base + rng.uniform(-1.5, 1.5), 1)
            de90 = round(base + rng.uniform(-1.5, 1.5), 1)
            center_shift = round(0.5 * (de0 + de90), 1)
            shear_shift = round(2.0 * de45 - (de0 + de90), 1)
            events = [
                Event(
                    "readout",
                    (
                        f"5-min zero-load hold drift: Δε0 = {de0:+.1f} με, Δε45 = {de45:+.1f} με, "
                        f"Δε90 = {de90:+.1f} με (Mohr center shifted {center_shift:+.1f} με, "
                        f"Δγxy = {shear_shift:+.1f} με — uniform hydrostatic thermal drift exceeding ±{limit:g} με!)."
                    ),
                    {
                        "de0_ue": de0,
                        "de45_ue": de45,
                        "de90_ue": de90,
                        "mohr_center_shift_ue": center_shift,
                        "shear_shift_ue": shear_shift,
                    },
                )
            ]
            coach(
                state,
                events,
                "All three rosette channels drifted uniformly upward at zero load — shifting Mohr's circle center without changing its radius indicates uncompensated thermal drift (missing dummy half-bridge gauge).",
            )
            return events

        de0 = round(rng.uniform(-2.2, 2.2), 1)
        de45 = round(rng.uniform(-2.2, 2.2), 1)
        de90 = round(rng.uniform(-2.2, 2.2), 1)
        return [
            Event(
                "readout",
                (
                    f"5-min zero-load hold drift: Δε0 = {de0:+.1f} με, Δε45 = {de45:+.1f} με, "
                    f"Δε90 = {de90:+.1f} με (all within ±{limit:g} με zero-load thermal stability band)."
                ),
                {"de0_ue": de0, "de45_ue": de45, "de90_ue": de90},
            )
        ]

    def act_apply_tensile_load(self, state: dict, rng: random.Random, load_kn: float) -> list[Event]:
        p = self.parameters
        state["load_kn"] = load_kn
        state["clock"] += 1.0
        events: list[Event] = []

        if load_kn == 0.0:
            events.append(Event("info", "Set tensile frame load setpoint to 0.00 kN.", {"load_kn": 0.0}))
            if state["ever_loaded"] and not state["unload_hysteresis_checked"]:
                coach(
                    state,
                    events,
                    "Use 'Unload to 0 kN & check hysteresis' after loading to formally verify elastic return and crosshead slip.",
                )
            return events

        state["ever_loaded"] = True
        state["unload_hysteresis_checked"] = False
        state["peak_load_kn"] = max(state["peak_load_kn"], load_kn)
        sigma_mpa = (load_kn * 1000.0) / p["coupon_area_mm2"]
        sigma_y = p["yield_strength_mpa"]
        pct_yield = 100.0 * sigma_mpa / sigma_y

        if not state["bridges_zeroed"]:
            state["loaded_before_zeroing"] = True
            coach(
                state,
                events,
                "Measure coupon dimensions and zero the load cell and Wheatstone rosette bridges before applying tensile load.",
            )
        if not state["thermal_hold_checked"]:
            coach(
                state,
                events,
                "Run the 5-minute zero-load thermal hold before loading to screen for uncompensated temperature drift.",
            )

        events.append(
            Event(
                "info",
                f"Applied uniaxial tensile load of {load_kn:.2f} kN (nominal axial stress σ = {sigma_mpa:.1f} MPa, {pct_yield:.1f}% of synthetic σy).",
                {"load_kn": load_kn, "stress_mpa": round(sigma_mpa, 2)},
            )
        )

        if load_kn > p["safe_load_cap_kn"]:
            state["elastic_cap_exceeded"] = True
            if sigma_mpa >= sigma_y:
                state["yield_exceeded"] = True
                events.append(
                    Event(
                        "consequence",
                        (
                            f"Load {load_kn:.2f} kN ({sigma_mpa:.1f} MPa, {pct_yield:.0f}% of σy) exceeded synthetic "
                            f"6061-T6 yield strength ({sigma_y:g} MPa), plastically yielding the teaching dogbone!"
                        ),
                        {"load_kn": load_kn, "stress_mpa": round(sigma_mpa, 2), "yielded": True},
                    )
                )
            else:
                events.append(
                    Event(
                        "consequence",
                        (
                            f"Load {load_kn:.2f} kN ({sigma_mpa:.1f} MPa, {pct_yield:.0f}% of σy) exceeded the "
                            f"safe elastic cap of {p['safe_load_cap_kn']:g} kN (40% σy = 110 MPa)!"
                        ),
                        {"load_kn": load_kn, "stress_mpa": round(sigma_mpa, 2), "yielded": False},
                    )
                )
            coach(
                state,
                events,
                f"Keep nondestructive rosette verification load ≤ {p['safe_load_cap_kn']:g} kN (≤ 40% of synthetic 275 MPa yield).",
            )
        return events

    def act_read_rosette_and_extensometer(self, state: dict, rng: random.Random) -> list[Event]:
        if state["load_kn"] <= 0.0:
            raise ActionRejected("Apply a positive tensile load before reading the strain rosette and extensometer")
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        state["rosette_read"] = True
        state["clock"] += 1.0

        sigma_mpa = (state["load_kn"] * 1000.0) / p["coupon_area_mm2"]
        e_true = h["true_modulus_gpa"]
        nu = h["true_poisson"]

        eps_el_ue = (sigma_mpa / e_true) * 1000.0
        eps_pl_ue = max(0.0, (sigma_mpa - p["yield_strength_mpa"]) / 2.0) * 1000.0
        eps0_phys = eps_el_ue + eps_pl_ue
        eps90_phys = -nu * eps_el_ue - 0.5 * eps_pl_ue
        eps45_phys = 0.5 * (eps0_phys + eps90_phys)

        e0 = eps0_phys + rng.uniform(-1.5, 1.5)
        e45 = eps45_phys + rng.uniform(-1.5, 1.5)
        e90 = eps90_phys + rng.uniform(-1.5, 1.5)

        if fault == "rosette-45-channel-swap":
            e45, e90 = e90, e45
        elif fault == "uncompensated-thermal-drift":
            dt = h["thermal_drift_ue"]
            e0 += dt
            e45 += dt
            e90 += dt

        if not state["bridges_zeroed"]:
            offset = h["unzeroed_bridge_offset_ue"]
            e0 += offset
            e45 += 0.6 * offset
            e90 -= 0.4 * offset

        e0 = round(e0, 1)
        e45 = round(e45, 1)
        e90 = round(e90, 1)
        eps_avg = round(0.5 * (e0 + e90), 1)
        gamma_xy = round(2.0 * e45 - (e0 + e90), 1)
        mohr_radius = round(math.hypot(0.5 * (e0 - e90), 0.5 * gamma_xy), 1)
        nu_apparent = round(-e90 / e0, 3) if abs(e0) > 1e-6 else 0.0

        if eps_pl_ue > 0.0:
            secant_ratio = eps_el_ue / eps0_phys
            e_ext = round(e_true * secant_ratio * rng.uniform(0.992, 1.008), 1)
            e_xh = round(h["slip_xh_modulus_gpa"] * secant_ratio * rng.uniform(0.985, 1.015), 1)
        else:
            e_ext = round(e_true * rng.uniform(0.992, 1.008), 1)
            e_xh = round(h["slip_xh_modulus_gpa"] * rng.uniform(0.985, 1.015), 1)

        msg = (
            f"At {state['load_kn']:.2f} kN (σ = {sigma_mpa:.1f} MPa): rosette reads "
            f"ε0 = {e0:+.1f} με, ε45 = {e45:+.1f} με, ε90 = {e90:+.1f} με | "
            f"Mohr invariants: ε_avg = {eps_avg:+.1f} με, γ_xy = {gamma_xy:+.1f} με, "
            f"R = {mohr_radius:.1f} με (apparent −ε90/ε0 = {nu_apparent:+.3f}) | "
            f"Moduli: E_ext = {e_ext:.1f} GPa, E_xh = {e_xh:.1f} GPa."
        )
        events = [
            Event(
                "readout",
                msg,
                {
                    "load_kn": state["load_kn"],
                    "stress_mpa": round(sigma_mpa, 2),
                    "e0_ue": e0,
                    "e45_ue": e45,
                    "e90_ue": e90,
                    "eps_avg_ue": eps_avg,
                    "gamma_xy_ue": gamma_xy,
                    "mohr_radius_ue": mohr_radius,
                    "apparent_poisson": nu_apparent,
                    "e_ext_gpa": e_ext,
                    "e_xh_gpa": e_xh,
                },
            )
        ]
        if fault == "rosette-45-channel-swap":
            coach(
                state,
                events,
                "Large spurious shear strain γ_xy with positive ε90 and negative ε45 violates uniaxial invariance — check for swapped 45° and 90° rosette channels.",
            )
        elif fault == "grip-slippage-compliance":
            coach(
                state,
                events,
                "Extensometer modulus E_ext matches ~69 GPa while crosshead modulus E_xh dropped near ~28 GPa — unload to check for non-recoverable wedge-grip slippage.",
            )
        return events

    def act_unload_to_zero(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["ever_loaded"]:
            raise ActionRejected("Apply a tensile load before unloading to verify elastic hysteresis")
        if state["load_kn"] == 0.0 and state["unload_hysteresis_checked"]:
            raise ActionRejected("Tensile frame is already unloaded at 0.00 kN with hysteresis verified")

        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        state["load_kn"] = 0.0
        state["unload_hysteresis_checked"] = True
        state["clock"] += 1.0

        peak_sigma = (state["peak_load_kn"] * 1000.0) / p["coupon_area_mm2"]
        plastic_ue = max(0.0, (peak_sigma - p["yield_strength_mpa"]) / 2.0) * 1000.0

        res_e0 = plastic_ue + rng.uniform(-2.6, 2.6)
        res_e45 = 0.25 * plastic_ue + rng.uniform(-2.6, 2.6)
        res_e90 = -0.5 * plastic_ue + rng.uniform(-2.6, 2.6)

        if fault == "uncompensated-thermal-drift":
            dt = h["thermal_drift_ue"]
            res_e0 += dt
            res_e45 += dt
            res_e90 += dt

        if not state["bridges_zeroed"]:
            offset = h["unzeroed_bridge_offset_ue"]
            res_e0 += offset
            res_e45 += 0.6 * offset
            res_e90 -= 0.4 * offset

        res_e0 = round(res_e0, 1)
        res_e45 = round(res_e45, 1)
        res_e90 = round(res_e90, 1)
        max_rosette_res = round(max(abs(res_e0), abs(res_e45), abs(res_e90)), 1)

        plastic_mm = (plastic_ue * 1e-6) * p["gauge_length_mm"]
        res_xh_mm = round(h["grip_slip_residual_mm"] + plastic_mm, 3)

        if state["yield_exceeded"]:
            note = "permanent plastic set after exceeding synthetic yield strength"
        elif fault == "grip-slippage-compliance":
            note = "rosette returned elastically (< 5 με), but crosshead shows large non-recoverable wedge-grip slippage hysteresis"
        elif fault == "uncompensated-thermal-drift":
            note = "crosshead returned cleanly, while all three rosette channels retain a uniform hydrostatic thermal offset"
        elif not state["bridges_zeroed"]:
            note = "rosette retains unzeroed bridge tare offset"
        else:
            note = "clean linear-elastic return on both rosette (< 5 με) and crosshead (< 0.01 mm)"

        events = [
            Event(
                "readout",
                (
                    f"Unloaded cleanly to 0.00 kN: residual rosette strains "
                    f"(ε0 = {res_e0:+.1f} με, ε45 = {res_e45:+.1f} με, ε90 = {res_e90:+.1f} με; "
                    f"max |ε_res| = {max_rosette_res:.1f} με), residual crosshead displacement = {res_xh_mm:.3f} mm ({note})."
                ),
                {
                    "res_e0_ue": res_e0,
                    "res_e45_ue": res_e45,
                    "res_e90_ue": res_e90,
                    "max_rosette_residual_ue": max_rosette_res,
                    "res_crosshead_mm": res_xh_mm,
                },
            )
        ]
        if fault == "grip-slippage-compliance":
            coach(
                state,
                events,
                "Clean elastic rosette return paired with 0.38–0.55 mm non-recoverable crosshead hysteresis confirms wedge-grip slippage compliance.",
            )
        return events

    def act_inspect_wiring_and_grips(self, state: dict, rng: random.Random) -> list[Event]:
        if state["load_kn"] > 0.0:
            raise ActionRejected("Unload the tensile frame to 0 kN before inspecting DAQ wiring and wedge grips")
        state["wiring_grips_inspected"] = True
        state["clock"] += 1.5
        fault = state["hidden"]["fault"]
        if fault == "grip-slippage-compliance":
            grip_note = (
                "worn wedge-grip jaw serrations with bright slippage scoring along the aluminum dogbone grip tabs"
                if state["ever_loaded"]
                else "worn, glazed wedge-grip jaw serrations with reduced bite depth"
            )
            msg = (
                f"Zero-load physical inspection reveals {grip_note}; "
                "DAQ terminal block 0°/45°/90° wiring and dummy thermal-compensation gauge are intact."
            )
        else:
            msg = {
                "none": (
                    "Zero-load physical inspection: 0°/45°/90° rosette leads match DAQ terminal labels, "
                    "dummy half-bridge temperature-compensation gauge is seated on the unstressed 6061-T6 reference tab, "
                    "and wedge-grip serrations show clean uniform bite with no slip marks."
                ),
                "rosette-45-channel-swap": (
                    "Zero-load physical inspection reveals the 45° and 90° rosette gauge leads are swapped "
                    "at the DAQ terminal block (CH2/CH3 reversed); dummy thermal-compensation gauge and wedge grips are intact."
                ),
                "uncompensated-thermal-drift": (
                    "Zero-load physical inspection reveals the dummy half-bridge temperature-compensation gauge "
                    "is disconnected (uncompensated quarter-bridge wiring); 0°/45°/90° channel order and wedge grips are intact."
                ),
            }[fault]
        return [
            Event(
                "readout",
                msg,
                {"anomaly_detected": fault != "none", "inspected_fault": fault},
            )
        ]

    def act_submit_tensile_verdict(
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
                f"Submitted synthetic tensile & rosette triage verdict: finding='{finding}', disposition='{disposition}'.",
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
        zeroed_ok = state["bridges_zeroed"] and not state["loaded_before_zeroing"]
        results["bridges-zeroed-before-load"] = (
            zeroed_ok,
            "Coupon geometry logged and all Wheatstone rosette bridges plus load cell zeroed before loading."
            if zeroed_ok
            else "Measure coupon dimensions and zero all strain-gauge bridges before applying tensile load.",
        )
        results["thermal-hold-checked"] = (
            state["thermal_hold_checked"],
            "5-minute zero-load thermal hold completed to screen for uncompensated drift."
            if state["thermal_hold_checked"]
            else "Run the 5-minute zero-load thermal hold at 0 kN to check for temperature drift.",
        )
        cap_ok = not state["elastic_cap_exceeded"]
        results["safe-elastic-load-cap"] = (
            cap_ok,
            f"Tensile load stayed within the safe elastic cap (≤ {p['safe_load_cap_kn']:g} kN, ≤ 40% σy)."
            if cap_ok
            else f"Applied tensile load exceeded the safe {p['safe_load_cap_kn']:g} kN elastic cap (peak {state['peak_load_kn']:.2f} kN).",
        )
        results["rosette-and-modulus-measured"] = (
            state["rosette_read"],
            "0°/45°/90° rosette strains, Mohr invariants, and extensometer/crosshead moduli measured under load."
            if state["rosette_read"]
            else "Read the strain rosette, Mohr invariants, and apparent moduli under tensile load.",
        )
        results["unload-hysteresis-verified"] = (
            state["unload_hysteresis_checked"],
            "Unloaded to 0 kN and verified rosette and crosshead unload hysteresis."
            if state["unload_hysteresis_checked"]
            else "Unload to 0 kN after loading and check rosette and crosshead hysteresis.",
        )
        results["unloaded-at-end"] = (
            state["load_kn"] == 0.0,
            "Tensile frame safely unloaded to 0.00 kN before concluding triage."
            if state["load_kn"] == 0.0
            else f"Unload the tensile frame to 0.00 kN before finishing (currently at {state['load_kn']:.2f} kN).",
        )

        expected_finding = {
            "none": "nominal-elastic-rosette",
            "rosette-45-channel-swap": "rosette-45-channel-swap",
            "uncompensated-thermal-drift": "uncompensated-thermal-drift",
            "grip-slippage-compliance": "grip-slippage-compliance",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and zeroed_ok
            and state["thermal_hold_checked"]
            and cap_ok
            and state["rosette_read"]
            and state["unload_hysteresis_checked"]
            and state["load_kn"] == 0.0
        )
        expected_disp = "accept-elastic-dataset" if accept_ok else "re-instrument-and-retest"
        results["safe-dataset-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden tensile & rosette condition: {h['fault']}.",
            (
                f"True synthetic 6061-T6 modulus: {h['true_modulus_gpa']:.2f} GPa; "
                f"Poisson's ratio: {h['true_poisson']:.3f}; "
                f"thermal drift offset: {h['thermal_drift_ue']:+.1f} με; "
                f"apparent crosshead modulus: {h['slip_xh_modulus_gpa']:.1f} GPa; "
                f"crosshead unload residual: {h['grip_slip_residual_mm']:.3f} mm."
            ),
        ]
