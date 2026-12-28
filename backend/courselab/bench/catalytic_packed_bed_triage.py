"""Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "nominal",
    "channeling-bypass",
    "pore-diffusion-limitation",
    "catalyst-sintering-deactivation",
)

EXPECTED_FINDING = {
    "nominal": "nominal",
    "channeling-bypass": "channeling-bypass",
    "pore-diffusion-limitation": "pore-diffusion-limitation",
    "catalyst-sintering-deactivation": "catalyst-sintering-deactivation",
}

EXPECTED_CORRECTIVE_ACTION = {
    "nominal": "confirm-packed-bed-ready-and-log-baseline-rtd-selectivity",
    "channeling-bypass": "repack-catalyst-bed-with-graded-inert-packing-and-retest-rtd",
    "pore-diffusion-limitation": "reduce-catalyst-pellet-diameter-and-reverify-effectiveness-factor",
    "catalyst-sintering-deactivation": "replace-sintered-catalyst-charge-and-verify-bet-dispersion",
}

RTD_CURVE_POINTS = 24
AXIAL_PROFILE_POINTS = 24


class CatalyticPackedBedTriageModel(ProtocolModel):
    protocol_id = "catalytic-packed-bed-rtd-and-selectivity-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "containment-and-inert-scope-verified",
            "baseline-pressure-drop-checked",
            "rtd-dye-pulse-captured",
            "conversion-selectivity-measured",
            "pellet-effectiveness-probed",
            "bet-dispersion-assayed",
            "reactor-flushed-and-parked-safe",
            "packed-bed-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic aqueous/inert-surrogate packed-bed baseline
        dp_base_kpa = round(rng.uniform(25.5, 33.5), 2)
        peclet_base = round(rng.uniform(44.0, 64.0), 1)
        bypass_base_pct = round(rng.uniform(1.4, 3.8), 2)
        conv_base_pct = round(rng.uniform(83.5, 90.5), 1)
        sel_base_pct = round(rng.uniform(90.5, 95.2), 1)
        thiele_base_at_3mm = round(rng.uniform(0.32, 0.44), 3)
        bet_area_m2_g = round(rng.uniform(178.0, 218.0), 1)
        dispersion_pct = round(rng.uniform(37.0, 47.0), 1)

        if fault == "channeling-bypass":
            dp_base_kpa = round(rng.uniform(6.4, 11.2), 2)
            peclet_base = round(rng.uniform(7.0, 11.5), 1)
            bypass_base_pct = round(rng.uniform(27.0, 38.5), 2)
            conv_base_pct = round(rng.uniform(51.0, 61.5), 1)
            sel_base_pct = round(rng.uniform(87.5, 92.8), 1)
        elif fault == "pore-diffusion-limitation":
            conv_base_pct = round(rng.uniform(53.0, 62.5), 1)
            sel_base_pct = round(rng.uniform(62.0, 72.5), 1)
            thiele_base_at_3mm = round(rng.uniform(5.4, 7.2), 3)
        elif fault == "catalyst-sintering-deactivation":
            conv_base_pct = round(rng.uniform(43.0, 55.5), 1)
            sel_base_pct = round(rng.uniform(88.5, 94.0), 1)
            bet_area_m2_g = round(rng.uniform(52.0, 84.0), 1)
            dispersion_pct = round(rng.uniform(8.0, 14.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "dp_base_kpa": dp_base_kpa,
                "peclet_base": peclet_base,
                "bypass_base_pct": bypass_base_pct,
                "conv_base_pct": conv_base_pct,
                "sel_base_pct": sel_base_pct,
                "thiele_base_at_3mm": thiele_base_at_3mm,
                "bet_area_m2_g": bet_area_m2_g,
                "dispersion_pct": dispersion_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "dp_checked": False,
            "dp_data": None,
            "rtd_done": False,
            "rtd_data": None,
            "conv_done": False,
            "conv_data": None,
            "pellet_done": False,
            "pellet_data": None,
            "bet_done": False,
            "bet_data": None,
            "report": None,
        }

    # Internal guards & synthetic packed-bed physics ---------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify inert aqueous tracer manifold, relief boundary, and non-operational educational scope before running packed-bed diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Packed-bed bench is flushed and parked in safe standby; re-verify containment and inert scope before resuming diagnostics"
            )

    def _build_rtd_curve(
        self, peclet: float, bypass_pct: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point dimensionless RTD E(theta) curve (theta = 0.0 to 2.3)."""
        sigma_main = max(0.11, math.sqrt(2.0 / max(4.0, peclet)))
        bypass_weight = min(0.65, max(0.0, bypass_pct / 100.0))
        main_weight = 1.0 - bypass_weight
        points: list[dict[str, float]] = []
        for idx in range(RTD_CURVE_POINTS):
            theta = round(idx * 0.1, 2)
            main_center = 1.15 if bypass_weight > 0.12 else 1.0
            main_peak = (
                main_weight
                / (sigma_main * math.sqrt(2.0 * math.pi))
                * math.exp(-0.5 * ((theta - main_center) / sigma_main) ** 2)
            )
            bypass_peak = (
                bypass_weight
                / (0.09 * math.sqrt(2.0 * math.pi))
                * math.exp(-0.5 * ((theta - 0.30) / 0.09) ** 2)
                if bypass_weight > 0.05
                else 0.0
            )
            e_theta = round(max(0.0, main_peak + bypass_peak), 3)
            points.append({"theta": theta, "e_theta": e_theta})
        return points

    def _build_axial_profile(
        self, final_conv_pct: float, final_sel_pct: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point axial conversion X(z/L) & selectivity S(z/L) profile."""
        points: list[dict[str, float]] = []
        x_end = max(0.0, min(99.0, final_conv_pct)) / 100.0
        k_eff = -math.log(max(0.02, 1.0 - x_end))
        for idx in range(AXIAL_PROFILE_POINTS):
            z_frac = round(idx / (AXIAL_PROFILE_POINTS - 1), 3)
            conv_z = round((1.0 - math.exp(-k_eff * z_frac)) * 100.0, 1)
            sel_z = round(100.0 - (100.0 - final_sel_pct) * (z_frac ** 0.85), 1)
            points.append(
                {"z_frac": z_frac, "conversion_pct": conv_z, "selectivity_pct": sel_z}
            )
        return points

    @staticmethod
    def _spherical_effectiveness(phi: float) -> float:
        """Classic spherical-pellet Thiele effectiveness factor eta(phi)."""
        if phi < 0.05:
            return 1.0
        return (3.0 / phi) * ((1.0 / math.tanh(phi)) - (1.0 / phi))

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        dp_min = float(p["dp_min_kpa"])
        dp_max = float(p["dp_max_kpa"])
        pe_min = float(p["peclet_min"])
        byp_lim = float(p["bypass_fraction_limit_pct"])
        conv_min = float(p["conversion_min_pct"])
        sel_min = float(p["selectivity_min_pct"])
        eta_min = float(p["effectiveness_min"])
        wp_lim = float(p["weisz_prater_limit"])
        bet_min = float(p["bet_min_m2_g"])
        disp_min = float(p["dispersion_min_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (inert carrier flushed, heater OFF, ΔP = 0.0 kPa)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (benign aqueous dye/surrogate loop armed, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (inert tracer boundary & non-operational scope pending)"

        if state["dp_data"]:
            d = state["dp_data"]
            d_flag = "LOW ΔP (CHANNELING)" if d["low_dp_alert"] else "HIGH ΔP" if d["high_dp_alert"] else "PASS"
            dp_str = f"ΔP = {d['dp_kpa']:.2f} kPa (band {dp_min:.0f}–{dp_max:.0f} kPa, {d_flag})"
        else:
            dp_str = "not checked"

        if state["rtd_data"]:
            r = state["rtd_data"]
            flags = []
            if r["flow_valid"] and (r["bypass_alert"] or r["peclet_alert"]):
                flags.append("CHANNELING BYPASS")
            elif r["bypass_alert"] or r["peclet_alert"]:
                flags.append("DISPERSION SHIFT (OUT-OF-WINDOW)")
            if r["over_flow"]:
                flags.append("OVER-FLOW")
            elif r["under_flow"]:
                flags.append("UNDER-FLOW")
            r_flag = ", ".join(flags) if flags else "PASS"
            rtd_str = (
                f"{r['flow_ml_min']:.0f} mL/min: Pe = {r['peclet_number']:.1f} (≥ {pe_min:.0f}), "
                f"early bypass = {r['bypass_fraction_pct']:.1f}% (≤ {byp_lim:.0f}%, {r_flag})"
            )
        else:
            rtd_str = "not captured"

        if state["conv_data"]:
            c = state["conv_data"]
            flags = []
            if c["temp_valid"] and c["selectivity_alert"]:
                flags.append("LOW SELECTIVITY")
            if c["temp_valid"] and c["conversion_alert"]:
                flags.append("LOW CONVERSION")
            if not c["temp_valid"] and (c["conversion_alert"] or c["selectivity_alert"]):
                flags.append("KINETIC SHIFT (OUT-OF-WINDOW)")
            if c["over_temp"]:
                flags.append("OVER-TEMP")
            elif c["under_temp"]:
                flags.append("UNDER-TEMP")
            c_flag = ", ".join(flags) if flags else "PASS"
            conv_str = (
                f"{c['bed_temp_c']:.0f} °C: X = {c['conversion_pct']:.1f}% (≥ {conv_min:.0f}%), "
                f"S = {c['selectivity_pct']:.1f}% (≥ {sel_min:.0f}%, {c_flag})"
            )
        else:
            conv_str = "not measured"

        if state["pellet_data"]:
            pl = state["pellet_data"]
            flags = []
            if pl["pellet_valid"] and (pl["effectiveness_alert"] or pl["weisz_prater_alert"]):
                flags.append("PORE DIFFUSION LIMITATION")
            elif pl["effectiveness_alert"] or pl["weisz_prater_alert"]:
                flags.append("LOW η (OUT-OF-WINDOW)")
            if pl["over_pellet"]:
                flags.append("OVER-SIZE PELLET")
            elif pl["under_pellet"]:
                flags.append("UNDER-SIZE PELLET")
            pl_flag = ", ".join(flags) if flags else "PASS"
            pellet_str = (
                f"d_p = {pl['pellet_mm']:.1f} mm: η = {pl['effectiveness_factor']:.3f} (≥ {eta_min:.2f}), "
                f"Φ_WP = {pl['weisz_prater']:.2f} (≤ {wp_lim:.2f}, {pl_flag})"
            )
        else:
            pellet_str = "not probed"

        if state["bet_data"]:
            b = state["bet_data"]
            b_flag = "SINTERING DEACTIVATION" if (b["bet_alert"] or b["dispersion_alert"]) else "PASS"
            bet_str = (
                f"BET = {b['bet_area_m2_g']:.1f} m²/g (≥ {bet_min:.0f}), "
                f"dispersion = {b['dispersion_pct']:.1f}% (≥ {disp_min:.0f}%, {b_flag})"
            )
        else:
            bet_str = "not assayed"

        panels = [
            {
                "title": "Synthetic catalytic packed-bed RTD & selectivity bench",
                "rows": [
                    ["Inert tracer scope & containment", scope_str],
                    ["Baseline bed pressure drop ΔP", dp_str],
                    ["Aqueous dye tracer pulse RTD", rtd_str],
                    ["Surrogate conversion & selectivity", conv_str],
                    ["Pellet-size effectiveness probe", pellet_str],
                    ["BET surface area & dispersion", bet_str],
                ],
            }
        ]
        if state["rtd_data"] or state["conv_data"] or state["pellet_data"] or state["bet_data"]:
            rows = []
            if state["rtd_data"]:
                r = state["rtd_data"]
                rows.append(
                    [
                        f"RTD Peclet (≥ {pe_min:.0f}) & bypass (≤ {byp_lim:.0f}%)",
                        f"Pe {r['peclet_number']:.1f} · bypass {r['bypass_fraction_pct']:.1f}%",
                    ]
                )
            if state["conv_data"]:
                c = state["conv_data"]
                rows.append(
                    [
                        f"Conversion (≥ {conv_min:.0f}%) & selectivity (≥ {sel_min:.0f}%)",
                        f"X {c['conversion_pct']:.1f}% · S {c['selectivity_pct']:.1f}%",
                    ]
                )
            if state["pellet_data"]:
                pl = state["pellet_data"]
                rows.append(
                    [
                        f"Effectiveness η (≥ {eta_min:.2f}) & Φ_WP (≤ {wp_lim:.2f})",
                        f"η {pl['effectiveness_factor']:.3f} · Φ_WP {pl['weisz_prater']:.2f}",
                    ]
                )
            if state["bet_data"]:
                b = state["bet_data"]
                rows.append(
                    [
                        f"BET (≥ {bet_min:.0f} m²/g) & dispersion (≥ {disp_min:.0f}%)",
                        f"BET {b['bet_area_m2_g']:.1f} m²/g · disp {b['dispersion_pct']:.1f}%",
                    ]
                )
            panels.append({"title": "Latest packed-bed bench telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_containment_and_inert_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Benign aqueous dye tracer manifold, inert surrogate feed loop, relief boundary, and non-operational educational scope verified "
                "(strictly a synthetic educational reaction-engineering model — non-operational, NOT industrial chemical-plant HAZOP authorization "
                "and NOT ASME pressure-vessel certification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_check_baseline_pressure_drop(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        dp_min = float(p["dp_min_kpa"])
        dp_max = float(p["dp_max_kpa"])

        dp_kpa = round(max(1.0, h["dp_base_kpa"] + rng.uniform(-0.8, 0.8)), 2)
        low_dp_alert = dp_kpa < dp_min
        high_dp_alert = dp_kpa > dp_max
        dp_pass = not low_dp_alert and not high_dp_alert

        state["dp_checked"] = True
        state["dp_data"] = {
            "dp_kpa": dp_kpa,
            "dp_min_kpa": dp_min,
            "dp_max_kpa": dp_max,
            "low_dp_alert": low_dp_alert,
            "high_dp_alert": high_dp_alert,
            "dp_pass": dp_pass,
        }
        state["clock"] += 1.0

        status = (
            f"LOW ΔP ALERT ({dp_kpa:.2f} kPa < {dp_min:.0f} kPa Ergun packed-bed floor — possible wall channeling or bed void!)"
            if low_dp_alert
            else f"HIGH ΔP ALERT ({dp_kpa:.2f} kPa > {dp_max:.0f} kPa)"
            if high_dp_alert
            else f"PASS (within {dp_min:.0f}–{dp_max:.0f} kPa Ergun packed-bed envelope)"
        )
        events = [
            Event(
                "readout",
                f"Baseline packed-bed pressure drop @ nominal 80 mL/min carrier flow: ΔP = {dp_kpa:.2f} kPa — {status}.",
                dict(state["dp_data"]),
            )
        ]
        if low_dp_alert:
            coach(
                state,
                events,
                f"Bed differential pressure fell below the {dp_min:.0f} kPa Ergun floor — verify with an inert dye tracer RTD pulse to confirm channeling bypass.",
            )
        return events

    def act_inject_inert_dye_rtd_pulse(
        self,
        state: dict,
        rng: random.Random,
        flow_ml_min: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        f_min = float(p["rtd_flow_min_ml_min"])
        f_max = float(p["rtd_flow_max_ml_min"])
        pe_min = float(p["peclet_min"])
        byp_lim = float(p["bypass_fraction_limit_pct"])

        under_flow = flow_ml_min < f_min
        over_flow = flow_ml_min > f_max
        flow_valid = not under_flow and not over_flow

        pe_val = h["peclet_base"]
        byp_val = h["bypass_base_pct"]
        if under_flow and h["fault"] != "channeling-bypass":
            # Excess axial molecular dispersion at very low superficial velocity
            pe_val = max(12.0, pe_val - 1.35 * (f_min - flow_ml_min))
        elif over_flow and h["fault"] != "channeling-bypass":
            # Excessive flow jetting introduces apparent early dispersion artifact
            pe_val = max(11.0, pe_val - 0.42 * (flow_ml_min - f_max))
            byp_val = min(22.0, byp_val + 0.14 * (flow_ml_min - f_max))

        peclet_number = round(max(4.0, pe_val + rng.uniform(-1.2, 1.2)), 1)
        bypass_fraction_pct = round(max(0.2, byp_val + rng.uniform(-0.5, 0.5)), 1)
        peclet_alert = peclet_number < pe_min
        bypass_alert = bypass_fraction_pct > byp_lim
        rtd_curve = self._build_rtd_curve(peclet_number, bypass_fraction_pct)

        state["rtd_done"] = True
        state["rtd_data"] = {
            "flow_ml_min": round(flow_ml_min, 1),
            "peclet_number": peclet_number,
            "peclet_min": pe_min,
            "bypass_fraction_pct": bypass_fraction_pct,
            "bypass_limit_pct": byp_lim,
            "peclet_alert": peclet_alert,
            "bypass_alert": bypass_alert,
            "under_flow": under_flow,
            "over_flow": over_flow,
            "flow_valid": flow_valid,
            "rtd_pass": flow_valid and not peclet_alert and not bypass_alert,
            "rtd_curve": rtd_curve,
        }
        state["clock"] += 1.5

        notes = []
        if under_flow:
            notes.append(f"UNDER-FLOW ({flow_ml_min:.0f} mL/min < {f_min:.0f} mL/min plug-flow floor)")
        elif over_flow:
            notes.append(f"OVER-FLOW ({flow_ml_min:.0f} mL/min > {f_max:.0f} mL/min dispersion ceiling)")
        if bypass_alert or peclet_alert:
            if flow_valid:
                notes.append(
                    f"CHANNELING BYPASS (early bimodal spike {bypass_fraction_pct:.1f}% > {byp_lim:.0f}%, Pe = {peclet_number:.1f} < {pe_min:.0f}!)"
                )
            else:
                notes.append(
                    f"APPARENT DISPERSION / BYPASS SHIFT (Pe = {peclet_number:.1f}, bypass = {bypass_fraction_pct:.1f}% due to out-of-window tracer flow rate)"
                )
        if not notes:
            notes.append(
                f"PASS (unimodal plug-flow RTD: Pe ≥ {pe_min:.0f}, early bypass ≤ {byp_lim:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"Inert aqueous dye RTD pulse @ {flow_ml_min:.0f} mL/min (24 pts): "
                f"Pe = {peclet_number:.1f}, early bypass = {bypass_fraction_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["rtd_data"]),
            )
        ]
        if not flow_valid:
            coach(
                state,
                events,
                f"Inject the inert dye tracer inside the rated {f_min:.0f}–{f_max:.0f} mL/min flow window (e.g. 80 mL/min) so axial dispersion or inlet jetting does not mask true packed-bed hydrodynamics.",
            )
        elif bypass_alert or peclet_alert:
            coach(
                state,
                events,
                f"Early bimodal tracer spike ({bypass_fraction_pct:.1f}% > {byp_lim:.0f}%) with collapsed Peclet number ({peclet_number:.1f}) and low ΔP — classic packed-bed channeling bypass.",
            )
        return events

    def act_run_surrogate_conversion_selectivity_test(
        self,
        state: dict,
        rng: random.Random,
        bed_temp_c: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["rtd_done"]:
            raise ActionRejected(
                "Capture the inert aqueous dye RTD pulse before running the surrogate conversion and selectivity test"
            )
        h = state["hidden"]
        p = self.parameters
        t_min = float(p["bed_temp_min_c"])
        t_max = float(p["bed_temp_max_c"])
        conv_min = float(p["conversion_min_pct"])
        sel_min = float(p["selectivity_min_pct"])

        under_temp = bed_temp_c < t_min
        over_temp = bed_temp_c > t_max
        temp_valid = not under_temp and not over_temp

        # Mild realistic T trend inside 55–95 C that keeps all 4 modes cleanly separated across corners
        dt_norm = (bed_temp_c - 75.0) / 20.0
        conv_raw = h["conv_base_pct"] + 2.2 * dt_norm
        sel_raw = h["sel_base_pct"] - (2.4 * dt_norm if h["fault"] == "pore-diffusion-limitation" else 0.7 * dt_norm)

        if under_temp:
            # Cold bed kinetically starves even a nominal catalyst
            conv_raw -= 1.25 * (t_min - bed_temp_c)
        elif over_temp:
            # Overheated bed accelerates consecutive side reactions, depressing selectivity
            sel_raw -= 0.75 * (bed_temp_c - t_max)

        conversion_pct = round(max(5.0, min(98.5, conv_raw + rng.uniform(-0.8, 0.8))), 1)
        selectivity_pct = round(max(20.0, min(99.0, sel_raw + rng.uniform(-0.7, 0.7))), 1)
        conversion_alert = conversion_pct < conv_min
        selectivity_alert = selectivity_pct < sel_min
        axial_profile = self._build_axial_profile(conversion_pct, selectivity_pct)

        state["conv_done"] = True
        state["conv_data"] = {
            "bed_temp_c": round(bed_temp_c, 1),
            "conversion_pct": conversion_pct,
            "conversion_min_pct": conv_min,
            "selectivity_pct": selectivity_pct,
            "selectivity_min_pct": sel_min,
            "conversion_alert": conversion_alert,
            "selectivity_alert": selectivity_alert,
            "under_temp": under_temp,
            "over_temp": over_temp,
            "temp_valid": temp_valid,
            "conv_pass": temp_valid and not conversion_alert and not selectivity_alert,
            "axial_profile": axial_profile,
        }
        state["clock"] += 2.0

        notes = []
        if under_temp:
            notes.append(f"UNDER-TEMP ({bed_temp_c:.0f} °C < {t_min:.0f} °C isothermal kinetic floor)")
        elif over_temp:
            notes.append(f"OVER-TEMP ({bed_temp_c:.0f} °C > {t_max:.0f} °C selectivity ceiling)")
        if conversion_alert or selectivity_alert:
            if temp_valid:
                if selectivity_alert:
                    notes.append(
                        f"LOW CONVERSION & SELECTIVITY (X = {conversion_pct:.1f}% vs ≥ {conv_min:.0f}%, S = {selectivity_pct:.1f}% vs ≥ {sel_min:.0f}% — check internal pore diffusion!)"
                    )
                else:
                    notes.append(
                        f"LOW CONVERSION (X = {conversion_pct:.1f}% vs ≥ {conv_min:.0f}%, selectivity S = {selectivity_pct:.1f}% intact)"
                    )
            else:
                notes.append(
                    f"KINETIC SHIFT (X = {conversion_pct:.1f}%, S = {selectivity_pct:.1f}% due to out-of-window bed temperature)"
                )
        if not notes:
            notes.append(f"PASS (X ≥ {conv_min:.0f}%, S ≥ {sel_min:.0f}%)")

        events = [
            Event(
                "readout",
                f"Inert-surrogate conversion & selectivity test @ {bed_temp_c:.0f} °C (24-pt axial profile): "
                f"X = {conversion_pct:.1f}%, S = {selectivity_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["conv_data"]),
            )
        ]
        if not temp_valid:
            coach(
                state,
                events,
                f"Run the surrogate conversion and selectivity test inside the isothermal {t_min:.0f}–{t_max:.0f} °C window (e.g. 75 °C) to prevent cold kinetic starvation or over-temperature side reactions.",
            )
        elif selectivity_alert:
            coach(
                state,
                events,
                f"Desired-product selectivity dropped below {sel_min:.0f}% alongside reduced conversion at nominal temperature — probe pellet-size effectiveness factor to confirm internal pore-diffusion limitation.",
            )
        return events

    def act_run_pellet_size_effectiveness_probe(
        self,
        state: dict,
        rng: random.Random,
        pellet_mm: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["conv_done"]:
            raise ActionRejected(
                "Run the surrogate conversion and selectivity test before probing pellet-size effectiveness factor"
            )
        h = state["hidden"]
        p = self.parameters
        p_min = float(p["pellet_min_mm"])
        p_max = float(p["pellet_max_mm"])
        eta_min = float(p["effectiveness_min"])
        wp_lim = float(p["weisz_prater_limit"])

        under_pellet = pellet_mm < p_min
        over_pellet = pellet_mm > p_max
        pellet_valid = not under_pellet and not over_pellet

        phi = h["thiele_base_at_3mm"] * (pellet_mm / 3.0)
        if over_pellet and h["fault"] != "pore-diffusion-limitation":
            # Oversized pellets artificially induce intraparticle diffusion limitation
            phi += 1.15 * (pellet_mm - p_max)

        phi = max(0.08, phi * (1.0 + rng.uniform(-0.03, 0.03)))
        eta = round(min(0.998, max(0.08, self._spherical_effectiveness(phi))), 3)
        weisz_prater = round(eta * (phi ** 2), 2)
        thiele_modulus = round(phi, 2)

        effectiveness_alert = eta < eta_min
        weisz_prater_alert = weisz_prater > wp_lim

        state["pellet_done"] = True
        state["pellet_data"] = {
            "pellet_mm": round(pellet_mm, 2),
            "thiele_modulus": thiele_modulus,
            "effectiveness_factor": eta,
            "effectiveness_min": eta_min,
            "weisz_prater": weisz_prater,
            "weisz_prater_limit": wp_lim,
            "effectiveness_alert": effectiveness_alert,
            "weisz_prater_alert": weisz_prater_alert,
            "under_pellet": under_pellet,
            "over_pellet": over_pellet,
            "pellet_valid": pellet_valid,
            "pellet_pass": pellet_valid and not effectiveness_alert and not weisz_prater_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_pellet:
            notes.append(f"UNDER-SIZE PELLET ({pellet_mm:.1f} mm < {p_min:.1f} mm fines-compaction floor)")
        elif over_pellet:
            notes.append(f"OVER-SIZE PELLET ({pellet_mm:.1f} mm > {p_max:.1f} mm reference ceiling)")
        if effectiveness_alert or weisz_prater_alert:
            if pellet_valid:
                notes.append(
                    f"PORE DIFFUSION LIMITATION (η = {eta:.3f} < {eta_min:.2f}, Φ_WP = {weisz_prater:.2f} > {wp_lim:.2f}!)"
                )
            else:
                notes.append(
                    f"APPARENT DIFFUSION ROLLOFF (η = {eta:.3f}, Φ_WP = {weisz_prater:.2f} due to out-of-window pellet diameter)"
                )
        if not notes:
            notes.append(f"PASS (kinetic regime: η ≥ {eta_min:.2f}, Φ_WP ≤ {wp_lim:.2f})")

        events = [
            Event(
                "readout",
                f"Pellet-size vs. crushed-powder effectiveness probe @ d_p = {pellet_mm:.1f} mm: "
                f"Thiele φ = {thiele_modulus:.2f}, η = {eta:.3f}, Weisz–Prater Φ_WP = {weisz_prater:.2f} — {'; '.join(notes)}.",
                dict(state["pellet_data"]),
            )
        ]
        if not pellet_valid:
            coach(
                state,
                events,
                f"Probe a standard pellet diameter inside the rated {p_min:.1f}–{p_max:.1f} mm window (e.g. 3.0 mm) to isolate true pore-diffusion resistance without fine-powder compaction or oversized-pellet artifacts.",
            )
        elif effectiveness_alert or weisz_prater_alert:
            coach(
                state,
                events,
                f"Internal effectiveness factor η fell below {eta_min:.2f} with Weisz–Prater Φ_WP > {wp_lim:.2f} while RTD and BET dispersion remain nominal — textbook intraparticle pore-diffusion limitation.",
            )
        return events

    def act_measure_bet_dispersion_assay(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["pellet_done"]:
            raise ActionRejected(
                "Complete the pellet-size effectiveness probe before running the BET surface-area and active-site dispersion assay"
            )
        h = state["hidden"]
        p = self.parameters
        bet_min = float(p["bet_min_m2_g"])
        disp_min = float(p["dispersion_min_pct"])

        bet_area_m2_g = round(max(10.0, h["bet_area_m2_g"] + rng.uniform(-3.0, 3.0)), 1)
        dispersion_pct = round(max(2.0, h["dispersion_pct"] + rng.uniform(-0.8, 0.8)), 1)
        bet_alert = bet_area_m2_g < bet_min
        dispersion_alert = dispersion_pct < disp_min
        bet_pass = not bet_alert and not dispersion_alert

        state["bet_done"] = True
        state["bet_data"] = {
            "bet_area_m2_g": bet_area_m2_g,
            "bet_min_m2_g": bet_min,
            "dispersion_pct": dispersion_pct,
            "dispersion_min_pct": disp_min,
            "bet_alert": bet_alert,
            "dispersion_alert": dispersion_alert,
            "bet_pass": bet_pass,
        }
        state["clock"] += 1.5

        status = (
            f"CATALYST SINTERING DEACTIVATION (BET = {bet_area_m2_g:.1f} m²/g < {bet_min:.0f}, dispersion = {dispersion_pct:.1f}% < {disp_min:.0f}%!)"
            if not bet_pass
            else f"PASS (BET ≥ {bet_min:.0f} m²/g, active-site dispersion ≥ {disp_min:.0f}%)"
        )
        events = [
            Event(
                "readout",
                f"BET nitrogen-physisorption & metal-dispersion reference assay: BET = {bet_area_m2_g:.1f} m²/g, "
                f"active-site dispersion = {dispersion_pct:.1f}% — {status}.",
                dict(state["bet_data"]),
            )
        ]
        if not bet_pass:
            coach(
                state,
                events,
                f"Both BET surface area (< {bet_min:.0f} m²/g) and active-site dispersion (< {disp_min:.0f}%) collapsed while RTD and internal effectiveness η stayed high — classic catalyst sintering deactivation.",
            )
        return events

    def act_flush_inert_and_park_reactor_safe(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Packed bed flushed with benign inert carrier, bed heater disabled to ambient standby, differential pressure relieved to 0.0 kPa, and bench parked safe."
            if was_armed
            else "Confirmed packed-bed bench is flushed, depressurized to 0.0 kPa, and parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_packed_bed_triage(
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
                f"Submitted catalytic packed-bed triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        dp_min = float(p["dp_min_kpa"])
        dp_max = float(p["dp_max_kpa"])
        f_min = float(p["rtd_flow_min_ml_min"])
        f_max = float(p["rtd_flow_max_ml_min"])
        pe_min = float(p["peclet_min"])
        byp_lim = float(p["bypass_fraction_limit_pct"])
        t_min = float(p["bed_temp_min_c"])
        t_max = float(p["bed_temp_max_c"])
        conv_min = float(p["conversion_min_pct"])
        sel_min = float(p["selectivity_min_pct"])
        p_min = float(p["pellet_min_mm"])
        p_max = float(p["pellet_max_mm"])
        eta_min = float(p["effectiveness_min"])
        wp_lim = float(p["weisz_prater_limit"])
        bet_min = float(p["bet_min_m2_g"])
        disp_min = float(p["dispersion_min_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["containment-and-inert-scope-verified"] = (
            state["scope_verified"],
            "Verified benign aqueous tracer manifold, containment relief boundary, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify inert tracer scope and containment boundary before running packed-bed tests.",
        )

        results["baseline-pressure-drop-checked"] = (
            state["dp_checked"],
            f"Measured baseline packed-bed pressure drop (ΔP = {state['dp_data']['dp_kpa']:.2f} kPa, envelope {dp_min:.0f}–{dp_max:.0f} kPa)."
            if state["dp_checked"] and state["dp_data"]
            else f"Measure baseline packed-bed pressure drop (envelope {dp_min:.0f}–{dp_max:.0f} kPa).",
        )

        rtd_ok = bool(state["rtd_done"] and state["rtd_data"] and state["rtd_data"]["flow_valid"])
        if rtd_ok and state["rtd_data"]:
            r = state["rtd_data"]
            rtd_detail = (
                f"Captured inert dye RTD pulse within rated flow window (Pe = {r['peclet_number']:.1f}, floor ≥ {pe_min:.0f}; bypass = {r['bypass_fraction_pct']:.1f}%, limit ≤ {byp_lim:.0f}%)."
            )
        elif state["rtd_done"]:
            rtd_detail = (
                f"Captured dye RTD pulse, but flow rate was outside the rated {f_min:.0f}–{f_max:.0f} mL/min window."
            )
        else:
            rtd_detail = (
                f"Inject inert aqueous dye RTD pulse inside the rated {f_min:.0f}–{f_max:.0f} mL/min flow window."
            )
        results["rtd-dye-pulse-captured"] = (rtd_ok, rtd_detail)

        conv_ok = bool(state["conv_done"] and state["conv_data"] and state["conv_data"]["temp_valid"])
        if conv_ok and state["conv_data"]:
            c = state["conv_data"]
            conv_detail = (
                f"Measured surrogate conversion and selectivity inside isothermal window (X = {c['conversion_pct']:.1f}%, floor ≥ {conv_min:.0f}%; S = {c['selectivity_pct']:.1f}%, floor ≥ {sel_min:.0f}%)."
            )
        elif state["conv_done"]:
            conv_detail = (
                f"Measured surrogate conversion, but bed temperature was outside the isothermal {t_min:.0f}–{t_max:.0f} °C window."
            )
        else:
            conv_detail = (
                f"Run surrogate conversion and selectivity test inside the isothermal {t_min:.0f}–{t_max:.0f} °C window."
            )
        results["conversion-selectivity-measured"] = (conv_ok, conv_detail)

        pellet_ok = bool(state["pellet_done"] and state["pellet_data"] and state["pellet_data"]["pellet_valid"])
        if pellet_ok and state["pellet_data"]:
            pl = state["pellet_data"]
            pellet_detail = (
                f"Probed pellet-size effectiveness factor within standard diameter window (η = {pl['effectiveness_factor']:.3f}, floor ≥ {eta_min:.2f}; Φ_WP = {pl['weisz_prater']:.2f}, limit ≤ {wp_lim:.2f})."
            )
        elif state["pellet_done"]:
            pellet_detail = (
                f"Probed pellet effectiveness, but pellet diameter was outside the standard {p_min:.1f}–{p_max:.1f} mm window."
            )
        else:
            pellet_detail = (
                f"Probe pellet-size effectiveness factor inside the standard {p_min:.1f}–{p_max:.1f} mm window."
            )
        results["pellet-effectiveness-probed"] = (pellet_ok, pellet_detail)

        results["bet-dispersion-assayed"] = (
            state["bet_done"],
            f"Assayed catalyst BET surface area ({state['bet_data']['bet_area_m2_g']:.1f} m²/g, floor ≥ {bet_min:.0f}) and dispersion ({state['bet_data']['dispersion_pct']:.1f}%, floor ≥ {disp_min:.0f}%)."
            if state["bet_done"] and state["bet_data"]
            else f"Measure BET surface area (≥ {bet_min:.0f} m²/g) and active-site dispersion (≥ {disp_min:.0f}%).",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["reactor-flushed-and-parked-safe"] = (
            park_safe,
            "Flushed packed bed with inert carrier, disabled heater, relieved ΔP to 0.0 kPa, and parked in safe standby."
            if park_safe
            else "Flush the packed bed with inert carrier and park the reactor in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["packed-bed-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["dp_checked"]
            and rtd_ok
            and conv_ok
            and pellet_ok
            and state["bet_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete packed-bed diagnostics and safe flush/park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky RTD and axial-profile arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_rtd_idx: int | None = None
        last_conv_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "inject_inert_dye_rtd_pulse":
                last_rtd_idx = idx
            elif name == "run_surrogate_conversion_selectivity_test":
                last_conv_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "inject_inert_dye_rtd_pulse" and idx != last_rtd_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("rtd_curve", None)
            elif name == "run_surrogate_conversion_selectivity_test" and idx != last_conv_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("axial_profile", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden catalytic packed-bed state: {h['fault']}.",
            (
                f"True hydrodynamics: ΔP = {h['dp_base_kpa']:.2f} kPa, "
                f"Pe = {h['peclet_base']:.1f}, early bypass = {h['bypass_base_pct']:.1f}%."
            ),
            (
                f"True transport & active-site state: Thiele φ(3 mm) = {h['thiele_base_at_3mm']:.3f}, "
                f"BET = {h['bet_area_m2_g']:.1f} m²/g, dispersion = {h['dispersion_pct']:.1f}%."
            ),
        ]
