"""Synthetic cryopreservation vitrification, critical warming & osmotic-shock triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "cpa-equilibration-osmotic-shock",
    "subcritical-warming-devitrification",
    "dewar-thermal-gradient-ice-nucleation",
)

EXPECTED_FINDING = {
    "none": "none",
    "cpa-equilibration-osmotic-shock": "cpa-equilibration-osmotic-shock",
    "subcritical-warming-devitrification": "subcritical-warming-devitrification",
    "dewar-thermal-gradient-ice-nucleation": "dewar-thermal-gradient-ice-nucleation",
}

EXPECTED_CORRECTIVE_ACTION = {
    "none": "confirm-vitrification-protocol-and-release-educational-batch",
    "cpa-equilibration-osmotic-shock": (
        "split-cpa-loading-and-stepwise-sucrose-dilution-to-bound-osmotic-excursion"
    ),
    "subcritical-warming-devitrification": (
        "increase-warming-bath-convection-and-verify-above-critical-warming-rate"
    ),
    "dewar-thermal-gradient-ice-nucleation": (
        "restore-dewar-ln2-vapor-level-and-reverify-cane-gradient-below-tg"
    ),
}

TG_REFERENCE_C = -130.0
OSMOTIC_POINTS = 24
THERMAL_POINTS = 24


class CryopreservationVitrificationTriageModel(ProtocolModel):
    protocol_id = "cryopreservation-vitrification-and-warming-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "cryo-ppe-and-scope-verified",
            "dewar-vapor-gradient-checked",
            "cpa-equilibration-osmotic-probed",
            "cooling-and-warming-rates-swept",
            "stepwise-dilution-recovery-measured",
            "ice-nucleation-opacity-audited",
            "dewar-secured-and-parked-safe",
            "cryo-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic educational vitrification baseline
        lower_cane_temp_c = round(rng.uniform(-184.0, -178.0), 1)
        upper_cane_temp_c = round(lower_cane_temp_c + rng.uniform(4.2, 8.8), 1)

        min_volume_base = round(rng.uniform(0.67, 0.76), 3)
        cpa_permeation_base_pct = round(rng.uniform(93.2, 97.4), 1)

        cooling_rate_base = round(rng.uniform(2350.0, 3150.0), 0)
        warming_rate_base = round(rng.uniform(3450.0, 4450.0), 0)
        devit_opacity_base = round(rng.uniform(0.02, 0.06), 3)

        max_swell_base = round(rng.uniform(1.08, 1.20), 3)
        integrity_base_pct = round(rng.uniform(91.5, 96.8), 1)

        ice_fraction_base_pct = round(rng.uniform(0.5, 2.2), 2)
        clarity_base_pct = round(rng.uniform(95.2, 98.8), 1)

        if fault == "cpa-equilibration-osmotic-shock":
            min_volume_base = round(rng.uniform(0.35, 0.44), 3)
            cpa_permeation_base_pct = round(rng.uniform(62.0, 74.5), 1)
            max_swell_base = round(rng.uniform(1.54, 1.76), 3)
            integrity_base_pct = round(rng.uniform(52.0, 68.0), 1)
        elif fault == "subcritical-warming-devitrification":
            warming_rate_base = round(rng.uniform(760.0, 1320.0), 0)
            devit_opacity_base = round(rng.uniform(0.48, 0.76), 3)
        elif fault == "dewar-thermal-gradient-ice-nucleation":
            upper_cane_temp_c = round(rng.uniform(-122.0, -108.0), 1)
            ice_fraction_base_pct = round(rng.uniform(26.0, 42.0), 2)
            clarity_base_pct = round(rng.uniform(55.0, 71.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "lower_cane_temp_c": lower_cane_temp_c,
                "upper_cane_temp_c": upper_cane_temp_c,
                "min_volume_base": min_volume_base,
                "cpa_permeation_base_pct": cpa_permeation_base_pct,
                "cooling_rate_base": cooling_rate_base,
                "warming_rate_base": warming_rate_base,
                "devit_opacity_base": devit_opacity_base,
                "max_swell_base": max_swell_base,
                "integrity_base_pct": integrity_base_pct,
                "ice_fraction_base_pct": ice_fraction_base_pct,
                "clarity_base_pct": clarity_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "dewar_checked": False,
            "dewar_data": None,
            "cpa_done": False,
            "cpa_data": None,
            "warming_done": False,
            "warming_data": None,
            "dilution_done": False,
            "dilution_data": None,
            "clarity_done": False,
            "clarity_data": None,
            "report": None,
        }

    # Internal guards & synthetic cryobiology curves ---------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify cryogenic PPE, O₂ room monitor, benign cell-surrogate carrier, and non-operational educational scope before running vitrification diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Cryogenic dewar is sealed and warming bench is parked in safe standby; re-verify cryo PPE and scope before resuming diagnostics"
            )

    def _build_osmotic_volume_curve(
        self, min_volume_frac: float, step_duration_min: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point shrink-swell osmotic volume trajectory V(t)/V₀."""
        total_min = max(4.0, step_duration_min * 2.0)
        dip_depth = max(0.05, 1.0 - min_volume_frac)
        points: list[dict[str, float]] = []
        for idx in range(OSMOTIC_POINTS):
            frac = idx / (OSMOTIC_POINTS - 1)
            t_min = round(frac * total_min, 2)
            # Rapid water efflux followed by slower CPA influx recovery
            efflux = math.exp(-7.5 * frac)
            influx = math.exp(-2.1 * frac)
            dip_shape = max(0.0, (influx - efflux) / 0.56)
            rel_vol = round(max(0.25, min(1.10, 1.0 - dip_depth * min(1.0, dip_shape))), 3)
            points.append({"time_min": t_min, "rel_volume": rel_vol})
        return points

    def _build_thermal_trace(
        self,
        cooling_rate_c_min: float,
        warming_rate_c_min: float,
        devit_opacity_idx: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-point cool-hold-warm thermal & optical-opacity trace."""
        points: list[dict[str, float]] = []
        cool_slope = min(1.0, cooling_rate_c_min / 2400.0)
        warm_slope = min(1.0, warming_rate_c_min / 3200.0)
        for idx in range(THERMAL_POINTS):
            t_s = round(idx * 1.5, 1)
            if idx < 8:
                u = idx / 7.0
                temp_c = 20.0 - 205.0 * (1.0 - math.exp(-3.0 * cool_slope * u)) / (1.0 - math.exp(-3.0 * cool_slope))
                opacity = 0.02
            elif idx < 13:
                temp_c = -185.0
                opacity = 0.02
            else:
                u = (idx - 12) / 11.0
                temp_c = -185.0 + 220.0 * (u ** (1.25 / max(0.35, warm_slope)))
                # Devitrification crystallization band peaks around -105..-65 °C during warming
                band = math.exp(-0.5 * ((temp_c - (-85.0)) / 24.0) ** 2)
                opacity = 0.02 + devit_opacity_idx * band
            points.append(
                {
                    "time_s": t_s,
                    "temp_c": round(max(-196.0, min(42.0, temp_c)), 1),
                    "opacity_idx": round(max(0.0, min(1.0, opacity)), 3),
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        upper_lim = float(p["upper_cane_limit_c"])
        grad_lim = float(p["dewar_gradient_limit_c"])
        vmin_floor = float(p["min_volume_frac_floor"])
        perm_floor = float(p["cpa_permeation_min_pct"])
        cool_min = float(p["cooling_rate_min_c_min"])
        warm_min = float(p["warming_rate_min_c_min"])
        devit_lim = float(p["devit_opacity_limit"])
        swell_lim = float(p["max_swell_frac_limit"])
        int_min = float(p["post_dilution_integrity_min_pct"])
        ice_lim = float(p["ice_fraction_limit_pct"])
        clar_min = float(p["clarity_min_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (dewar lid sealed, bath heater OFF, vapor hood purged)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (cryo PPE & O₂ monitor armed, benign surrogate carrier, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (cryo PPE, O₂ monitor & non-operational scope pending)"

        if state["dewar_data"]:
            d = state["dewar_data"]
            d_flag = "DEWAR GRADIENT / >Tg" if d["dewar_alert"] else "PASS"
            dewar_str = (
                f"upper {d['upper_cane_temp_c']:.1f} °C (≤ {upper_lim:.0f} °C), "
                f"ΔT = {d['thermal_gradient_c']:.1f} °C (≤ {grad_lim:.0f} °C, {d_flag})"
            )
        else:
            dewar_str = "not checked"

        if state["cpa_data"]:
            c = state["cpa_data"]
            flags = []
            if c["duration_valid"] and c["osmotic_alert"]:
                flags.append("CPA OSMOTIC SHOCK")
            elif c["osmotic_alert"]:
                flags.append("OSMOTIC SHIFT (OUT-OF-WINDOW)")
            if c["over_duration"]:
                flags.append("OVER-DURATION")
            elif c["under_duration"]:
                flags.append("UNDER-DURATION")
            c_flag = ", ".join(flags) if flags else "PASS"
            cpa_str = (
                f"{c['step_duration_min']:.1f} min/step: Vmin/V0 = {c['min_volume_frac']:.3f} "
                f"(≥ {vmin_floor:.2f}), perm = {c['cpa_permeation_pct']:.1f}% (≥ {perm_floor:.0f}%, {c_flag})"
            )
        else:
            cpa_str = "not probed"

        if state["warming_data"]:
            w = state["warming_data"]
            flags = []
            if w["bath_valid"] and (w["warming_rate_alert"] or w["devit_alert"]):
                flags.append("SUBCRITICAL WARMING DEVITRIFICATION")
            elif w["warming_rate_alert"] or w["devit_alert"]:
                flags.append("THERMAL SHIFT (OUT-OF-WINDOW)")
            if w["over_bath"]:
                flags.append("OVER-TEMP BATH")
            elif w["under_bath"]:
                flags.append("UNDER-TEMP BATH")
            w_flag = ", ".join(flags) if flags else "PASS"
            warm_str = (
                f"{w['warming_bath_c']:.1f} °C bath: cool {w['cooling_rate_c_min']:.0f} (≥ {cool_min:.0f}), "
                f"warm {w['warming_rate_c_min']:.0f} °C/min (≥ {warm_min:.0f}), "
                f"opacity {w['devit_opacity_idx']:.3f} (≤ {devit_lim:.2f}, {w_flag})"
            )
        else:
            warm_str = "not swept"

        if state["dilution_data"]:
            s = state["dilution_data"]
            flags = []
            if s["steps_valid"] and (s["swell_alert"] or s["integrity_alert"]):
                flags.append("OSMOTIC SWELLING / LOW INTEGRITY")
            elif s["swell_alert"] or s["integrity_alert"]:
                flags.append("DILUTION SHIFT (OUT-OF-WINDOW)")
            if s["over_steps"]:
                flags.append("OVER-STEPS")
            elif s["under_steps"]:
                flags.append("UNDER-STEPS")
            s_flag = ", ".join(flags) if flags else "PASS"
            dil_str = (
                f"{s['dilution_steps']} steps: Vmax/V0 = {s['max_swell_frac']:.3f} (≤ {swell_lim:.2f}), "
                f"integrity = {s['post_dilution_integrity_pct']:.1f}% (≥ {int_min:.0f}%, {s_flag})"
            )
        else:
            dil_str = "not measured"

        if state["clarity_data"]:
            cl = state["clarity_data"]
            cl_flag = "ICE NUCLEATION" if cl["ice_alert"] else "PASS"
            clar_str = (
                f"ice fraction {cl['ice_fraction_pct']:.2f}% (≤ {ice_lim:.0f}%), "
                f"clarity {cl['clarity_pct']:.1f}% (≥ {clar_min:.0f}%, {cl_flag})"
            )
        else:
            clar_str = "not audited"

        panels = [
            {
                "title": "Synthetic cryopreservation vitrification & warming bench",
                "rows": [
                    ["Cryo PPE, O₂ monitor & scope", scope_str],
                    ["Dewar LN₂ vapor-phase gradient", dewar_str],
                    ["CPA equilibration osmotic probe", cpa_str],
                    ["Cooling & warming critical-rate sweep", warm_str],
                    ["Stepwise CPA dilution recovery", dil_str],
                    ["Stored vitreous clarity & ice audit", clar_str],
                ],
            }
        ]
        if state["dewar_data"] or state["cpa_data"] or state["warming_data"] or state["dilution_data"]:
            rows = []
            if state["dewar_data"]:
                d = state["dewar_data"]
                rows.append(
                    [
                        f"Upper cane (≤ {upper_lim:.0f} °C) & ΔT (≤ {grad_lim:.0f} °C)",
                        f"{d['upper_cane_temp_c']:.1f} °C · ΔT {d['thermal_gradient_c']:.1f} °C",
                    ]
                )
            if state["cpa_data"]:
                c = state["cpa_data"]
                rows.append(
                    [
                        f"Vmin/V0 (≥ {vmin_floor:.2f}) & permeation (≥ {perm_floor:.0f}%)",
                        f"{c['min_volume_frac']:.3f} · {c['cpa_permeation_pct']:.1f}%",
                    ]
                )
            if state["warming_data"]:
                w = state["warming_data"]
                rows.append(
                    [
                        f"Warming rate (≥ {warm_min:.0f} °C/min) & opacity (≤ {devit_lim:.2f})",
                        f"{w['warming_rate_c_min']:.0f} °C/min · {w['devit_opacity_idx']:.3f}",
                    ]
                )
            if state["dilution_data"]:
                s = state["dilution_data"]
                rows.append(
                    [
                        f"Vmax/V0 (≤ {swell_lim:.2f}) & integrity (≥ {int_min:.0f}%)",
                        f"{s['max_swell_frac']:.3f} · {s['post_dilution_integrity_pct']:.1f}%",
                    ]
                )
            panels.append({"title": "Latest vitrification telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_cryo_ppe_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Cryogenic face shield, insulated LN₂ gloves, room O₂-deficiency alarm (20.9% O₂), benign synthetic cell-surrogate carrier, and non-operational educational scope verified "
                "(strictly a synthetic educational cryobiology model — non-operational, NOT clinical IVF or reproductive biobanking, "
                "NOT organ-preservation guidance, and NOT liquid-nitrogen cryogen safety certification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_read_dewar_thermal_gradient(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        upper_lim = float(p["upper_cane_limit_c"])
        grad_lim = float(p["dewar_gradient_limit_c"])

        lower_cane_temp_c = round(max(-196.0, h["lower_cane_temp_c"] + rng.uniform(-0.8, 0.8)), 1)
        upper_cane_temp_c = round(min(-40.0, h["upper_cane_temp_c"] + rng.uniform(-0.8, 0.8)), 1)
        thermal_gradient_c = round(max(0.0, upper_cane_temp_c - lower_cane_temp_c), 1)
        tg_margin_c = round(TG_REFERENCE_C - upper_cane_temp_c, 1)

        upper_alert = upper_cane_temp_c > upper_lim
        gradient_alert = thermal_gradient_c > grad_lim
        dewar_alert = upper_alert or gradient_alert
        dewar_pass = not dewar_alert

        state["dewar_checked"] = True
        state["dewar_data"] = {
            "lower_cane_temp_c": lower_cane_temp_c,
            "upper_cane_temp_c": upper_cane_temp_c,
            "upper_cane_limit_c": upper_lim,
            "thermal_gradient_c": thermal_gradient_c,
            "dewar_gradient_limit_c": grad_lim,
            "tg_margin_c": tg_margin_c,
            "upper_alert": upper_alert,
            "gradient_alert": gradient_alert,
            "dewar_alert": dewar_alert,
            "dewar_pass": dewar_pass,
        }
        state["clock"] += 1.0

        status = (
            f"DEWAR THERMAL GRADIENT ALERT (upper cane {upper_cane_temp_c:.1f} °C > {upper_lim:.0f} °C, ΔT {thermal_gradient_c:.1f} °C > {grad_lim:.0f} °C — above Tg!)"
            if dewar_alert
            else f"PASS (upper cane ≤ {upper_lim:.0f} °C, ΔT ≤ {grad_lim:.0f} °C, margin below Tg = {tg_margin_c:.1f} °C)"
        )
        events = [
            Event(
                "readout",
                f"Dewar LN₂ vapor-phase rack readout: lower cane = {lower_cane_temp_c:.1f} °C, "
                f"upper cane = {upper_cane_temp_c:.1f} °C, ΔT = {thermal_gradient_c:.1f} °C — {status}.",
                dict(state["dewar_data"]),
            )
        ]
        if dewar_alert:
            coach(
                state,
                events,
                f"Upper cane temperature ({upper_cane_temp_c:.1f} °C) rose above the vitrification glass-transition safety limit ({upper_lim:.0f} °C) with steep vertical ΔT — audit stored vitreous ice-nucleation clarity to confirm dewar gradient nucleation.",
            )
        return events

    def act_run_cpa_equilibration_osmotic_probe(
        self,
        state: dict,
        rng: random.Random,
        step_duration_min: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        dur_min = float(p["cpa_step_min_min"])
        dur_max = float(p["cpa_step_max_min"])
        vmin_floor = float(p["min_volume_frac_floor"])
        perm_floor = float(p["cpa_permeation_min_pct"])

        under_duration = step_duration_min < dur_min
        over_duration = step_duration_min > dur_max
        duration_valid = not under_duration and not over_duration

        vmin_val = h["min_volume_base"]
        perm_val = h["cpa_permeation_base_pct"]

        if under_duration and h["fault"] != "cpa-equilibration-osmotic-shock":
            perm_val = max(55.0, perm_val - 12.0 * (dur_min - step_duration_min))
            vmin_val = max(0.45, vmin_val - 0.08 * (dur_min - step_duration_min))
        elif over_duration and h["fault"] != "cpa-equilibration-osmotic-shock":
            vmin_val = max(0.46, vmin_val - 0.045 * (step_duration_min - dur_max))

        min_volume_frac = round(max(0.25, min(0.95, vmin_val + rng.uniform(-0.015, 0.015))), 3)
        cpa_permeation_pct = round(max(40.0, min(99.5, perm_val + rng.uniform(-1.0, 1.0))), 1)
        min_vol_alert = min_volume_frac < vmin_floor
        permeation_alert = cpa_permeation_pct < perm_floor
        osmotic_alert = min_vol_alert or permeation_alert
        osmotic_volume_curve = self._build_osmotic_volume_curve(
            min_volume_frac, step_duration_min
        )

        state["cpa_done"] = True
        state["cpa_data"] = {
            "step_duration_min": round(step_duration_min, 1),
            "min_volume_frac": min_volume_frac,
            "min_volume_frac_floor": vmin_floor,
            "cpa_permeation_pct": cpa_permeation_pct,
            "cpa_permeation_min_pct": perm_floor,
            "min_vol_alert": min_vol_alert,
            "permeation_alert": permeation_alert,
            "osmotic_alert": osmotic_alert,
            "under_duration": under_duration,
            "over_duration": over_duration,
            "duration_valid": duration_valid,
            "cpa_pass": duration_valid and not osmotic_alert,
            "osmotic_volume_curve": osmotic_volume_curve,
        }
        state["clock"] += 1.5

        notes = []
        if under_duration:
            notes.append(
                f"UNDER-DURATION ({step_duration_min:.1f} min < {dur_min:.1f} min permeation floor)"
            )
        elif over_duration:
            notes.append(
                f"OVER-DURATION ({step_duration_min:.1f} min > {dur_max:.1f} min CPA toxicity ceiling)"
            )
        if osmotic_alert:
            if duration_valid:
                notes.append(
                    f"CPA OSMOTIC SHOCK (Vmin/V0 = {min_volume_frac:.3f} < {vmin_floor:.2f}, permeation = {cpa_permeation_pct:.1f}% < {perm_floor:.0f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT OSMOTIC SHIFT (Vmin/V0 = {min_volume_frac:.3f}, perm = {cpa_permeation_pct:.1f}% due to out-of-window equilibration duration)"
                )
        if not notes:
            notes.append(
                f"PASS (Vmin/V0 ≥ {vmin_floor:.2f}, CPA permeation ≥ {perm_floor:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"CPA equilibration osmotic probe @ {step_duration_min:.1f} min/step (24-pt V/V₀ trace): "
                f"Vmin/V0 = {min_volume_frac:.3f}, CPA permeation = {cpa_permeation_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["cpa_data"]),
            )
        ]
        if not duration_valid:
            coach(
                state,
                events,
                f"Keep CPA equilibration duration inside the rated {dur_min:.1f}–{dur_max:.1f} min/step window (e.g. 6.0 min) to avoid under-permeation or chemical dwell toxicity.",
            )
        elif osmotic_alert:
            coach(
                state,
                events,
                f"Minimum osmotic cell volume collapsed below {vmin_floor:.2f} with low CPA permeation despite nominal dwell time — severe CPA equilibration osmotic shock.",
            )
        return events

    def act_run_vitrification_cooling_warming_sweep(
        self,
        state: dict,
        rng: random.Random,
        warming_bath_c: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["cpa_done"]:
            raise ActionRejected(
                "Complete the CPA equilibration osmotic probe before running the vitrification cooling and warming sweep"
            )
        h = state["hidden"]
        p = self.parameters
        bath_min = float(p["warming_bath_min_c"])
        bath_max = float(p["warming_bath_max_c"])
        cool_min = float(p["cooling_rate_min_c_min"])
        warm_min = float(p["warming_rate_min_c_min"])
        devit_lim = float(p["devit_opacity_limit"])

        under_bath = warming_bath_c < bath_min
        over_bath = warming_bath_c > bath_max
        bath_valid = not under_bath and not over_bath

        cool_val = h["cooling_rate_base"]
        warm_val = h["warming_rate_base"]
        devit_val = h["devit_opacity_base"]

        if under_bath and h["fault"] != "subcritical-warming-devitrification":
            deficit = bath_min - warming_bath_c
            warm_val = max(650.0, warm_val - 260.0 * deficit)
            devit_val = min(0.85, devit_val + 0.045 * deficit)
        elif over_bath and h["fault"] != "subcritical-warming-devitrification":
            excess = warming_bath_c - bath_max
            devit_val = min(0.45, devit_val + 0.03 * excess)

        cooling_rate_c_min = round(max(400.0, cool_val + rng.uniform(-75.0, 75.0)), 0)
        warming_rate_c_min = round(max(300.0, warm_val + rng.uniform(-85.0, 85.0)), 0)
        devit_opacity_idx = round(max(0.01, min(0.95, devit_val + rng.uniform(-0.012, 0.012))), 3)

        cooling_rate_alert = cooling_rate_c_min < cool_min
        warming_rate_alert = warming_rate_c_min < warm_min
        devit_alert = devit_opacity_idx > devit_lim
        thermal_trace = self._build_thermal_trace(
            cooling_rate_c_min, warming_rate_c_min, devit_opacity_idx
        )

        state["warming_done"] = True
        state["warming_data"] = {
            "warming_bath_c": round(warming_bath_c, 1),
            "cooling_rate_c_min": cooling_rate_c_min,
            "cooling_rate_min_c_min": cool_min,
            "warming_rate_c_min": warming_rate_c_min,
            "warming_rate_min_c_min": warm_min,
            "devit_opacity_idx": devit_opacity_idx,
            "devit_opacity_limit": devit_lim,
            "cooling_rate_alert": cooling_rate_alert,
            "warming_rate_alert": warming_rate_alert,
            "devit_alert": devit_alert,
            "under_bath": under_bath,
            "over_bath": over_bath,
            "bath_valid": bath_valid,
            "warming_pass": (
                bath_valid
                and not cooling_rate_alert
                and not warming_rate_alert
                and not devit_alert
            ),
            "thermal_trace": thermal_trace,
        }
        state["clock"] += 1.5

        notes = []
        if under_bath:
            notes.append(
                f"UNDER-TEMP BATH ({warming_bath_c:.1f} °C < {bath_min:.1f} °C critical warming floor)"
            )
        elif over_bath:
            notes.append(
                f"OVER-TEMP BATH ({warming_bath_c:.1f} °C > {bath_max:.1f} °C hyperthermic ceiling)"
            )
        if warming_rate_alert or devit_alert:
            if bath_valid:
                notes.append(
                    f"SUBCRITICAL WARMING DEVITRIFICATION (warm {warming_rate_c_min:.0f} °C/min < {warm_min:.0f}, opacity {devit_opacity_idx:.3f} > {devit_lim:.2f}!)"
                )
            else:
                notes.append(
                    f"APPARENT WARMING SHIFT (rate {warming_rate_c_min:.0f} °C/min, opacity {devit_opacity_idx:.3f} due to out-of-window warming bath temperature)"
                )
        if not notes:
            notes.append(
                f"PASS (cool ≥ {cool_min:.0f}, warm ≥ {warm_min:.0f} °C/min, opacity ≤ {devit_lim:.2f})"
            )

        events = [
            Event(
                "readout",
                f"Vitrification cooling & warming sweep @ {warming_bath_c:.1f} °C bath (24-pt thermal trace): "
                f"cool = {cooling_rate_c_min:.0f} °C/min, warm = {warming_rate_c_min:.0f} °C/min, "
                f"devitrification opacity = {devit_opacity_idx:.3f} — {'; '.join(notes)}.",
                dict(state["warming_data"]),
            )
        ]
        if not bath_valid:
            coach(
                state,
                events,
                f"Hold the warming bath inside the rated {bath_min:.1f}–{bath_max:.1f} °C window (e.g. 37.0 °C) to evaluate intrinsic carrier warming rate without bath-induced slowdown or heat injury.",
            )
        elif warming_rate_alert or devit_alert:
            coach(
                state,
                events,
                f"Warming rate ({warming_rate_c_min:.0f} °C/min) fell below the critical warming rate ({warm_min:.0f} °C/min) with a strong devitrification opacity spike ({devit_opacity_idx:.3f}) during rewarming.",
            )
        return events

    def act_run_stepwise_cpa_dilution_recovery(
        self,
        state: dict,
        rng: random.Random,
        dilution_steps: int,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["warming_done"]:
            raise ActionRejected(
                "Run the vitrification cooling and warming sweep before measuring stepwise CPA dilution recovery"
            )
        h = state["hidden"]
        p = self.parameters
        steps_min = int(p["dilution_steps_min"])
        steps_max = int(p["dilution_steps_max"])
        swell_lim = float(p["max_swell_frac_limit"])
        int_min = float(p["post_dilution_integrity_min_pct"])

        under_steps = dilution_steps < steps_min
        over_steps = dilution_steps > steps_max
        steps_valid = not under_steps and not over_steps

        swell_val = h["max_swell_base"]
        int_val = h["integrity_base_pct"]

        if under_steps and h["fault"] != "cpa-equilibration-osmotic-shock":
            deficit = steps_min - dilution_steps
            swell_val = min(1.88, swell_val + 0.24 * deficit)
            int_val = max(45.0, int_val - 14.0 * deficit)
        elif over_steps and h["fault"] != "cpa-equilibration-osmotic-shock":
            excess = dilution_steps - steps_max
            int_val = max(62.0, int_val - 11.0 * excess)

        max_swell_frac = round(max(1.0, swell_val + rng.uniform(-0.02, 0.02)), 3)
        post_dilution_integrity_pct = round(max(20.0, min(99.5, int_val + rng.uniform(-1.2, 1.2))), 1)
        swell_alert = max_swell_frac > swell_lim
        integrity_alert = post_dilution_integrity_pct < int_min

        state["dilution_done"] = True
        state["dilution_data"] = {
            "dilution_steps": int(dilution_steps),
            "max_swell_frac": max_swell_frac,
            "max_swell_frac_limit": swell_lim,
            "post_dilution_integrity_pct": post_dilution_integrity_pct,
            "post_dilution_integrity_min_pct": int_min,
            "swell_alert": swell_alert,
            "integrity_alert": integrity_alert,
            "under_steps": under_steps,
            "over_steps": over_steps,
            "steps_valid": steps_valid,
            "dilution_pass": steps_valid and not swell_alert and not integrity_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_steps:
            notes.append(
                f"UNDER-STEPS ({dilution_steps} < {steps_min} sucrose dilution stages)"
            )
        elif over_steps:
            notes.append(
                f"OVER-STEPS ({dilution_steps} > {steps_max} prolonged CPA exposure stages)"
            )
        if swell_alert or integrity_alert:
            if steps_valid:
                notes.append(
                    f"OSMOTIC SWELLING INJURY (Vmax/V0 = {max_swell_frac:.3f} > {swell_lim:.2f}, integrity = {post_dilution_integrity_pct:.1f}% < {int_min:.0f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT DILUTION INJURY (Vmax/V0 = {max_swell_frac:.3f}, integrity = {post_dilution_integrity_pct:.1f}% due to out-of-window dilution step count)"
                )
        if not notes:
            notes.append(
                f"PASS (Vmax/V0 ≤ {swell_lim:.2f}, integrity ≥ {int_min:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"Stepwise sucrose CPA dilution recovery ({dilution_steps} steps): "
                f"peak swelling Vmax/V0 = {max_swell_frac:.3f}, post-dilution membrane integrity = {post_dilution_integrity_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["dilution_data"]),
            )
        ]
        if not steps_valid:
            coach(
                state,
                events,
                f"Use {steps_min}–{steps_max} graded sucrose dilution steps (e.g. 4 steps) so dilution-induced swelling does not mask or mimic upstream CPA osmotic shock.",
            )
        elif swell_alert or integrity_alert:
            coach(
                state,
                events,
                f"Peak osmotic swelling ({max_swell_frac:.3f} > {swell_lim:.2f}) and degraded membrane integrity ({post_dilution_integrity_pct:.1f}%) align with severe CPA equilibration osmotic shock.",
            )
        return events

    def act_audit_storage_vitreous_ice_nucleation(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["dilution_done"]:
            raise ActionRejected(
                "Run stepwise CPA dilution recovery before auditing stored cryo-carrier vitreous ice nucleation"
            )
        h = state["hidden"]
        p = self.parameters
        ice_lim = float(p["ice_fraction_limit_pct"])
        clar_min = float(p["clarity_min_pct"])

        ice_fraction_pct = round(max(0.1, h["ice_fraction_base_pct"] + rng.uniform(-0.3, 0.3)), 2)
        clarity_pct = round(max(20.0, min(99.8, h["clarity_base_pct"] + rng.uniform(-0.8, 0.8))), 1)
        ice_alert = (ice_fraction_pct > ice_lim) or (clarity_pct < clar_min)
        clarity_pass = not ice_alert

        state["clarity_done"] = True
        state["clarity_data"] = {
            "ice_fraction_pct": ice_fraction_pct,
            "ice_fraction_limit_pct": ice_lim,
            "clarity_pct": clarity_pct,
            "clarity_min_pct": clar_min,
            "ice_alert": ice_alert,
            "clarity_pass": clarity_pass,
        }
        state["clock"] += 1.0

        status = (
            f"ICE NUCLEATION DETECTED (ice {ice_fraction_pct:.2f}% > {ice_lim:.0f}%, clarity {clarity_pct:.1f}% < {clar_min:.0f}%!)"
            if ice_alert
            else f"PASS (ice ≤ {ice_lim:.0f}%, vitreous clarity ≥ {clar_min:.0f}%)"
        )
        events = [
            Event(
                "readout",
                f"Post-storage cryo-carrier DSC/optical vitreous audit: crystalline ice fraction = {ice_fraction_pct:.2f}%, "
                f"vitreous optical clarity = {clarity_pct:.1f}% — {status}.",
                dict(state["clarity_data"]),
            )
        ]
        if ice_alert:
            coach(
                state,
                events,
                f"Stored carrier ice fraction ({ice_fraction_pct:.2f}%) exceeded {ice_lim:.0f}% alongside warm upper-cane dewar telemetry — confirms dewar thermal-gradient ice nucleation.",
            )
        return events

    def act_secure_dewar_and_park_cryo_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "LN₂ vapor dewar lid sealed, warming water bath heater disabled, condensation hood purged, and vitrification bench parked in safe standby."
            if was_armed
            else "Confirmed LN₂ dewar lid is sealed, bath heater is OFF, and vitrification bench is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_cryo_vitrification_triage(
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
                f"Submitted cryopreservation vitrification triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        upper_lim = float(p["upper_cane_limit_c"])
        grad_lim = float(p["dewar_gradient_limit_c"])
        dur_min = float(p["cpa_step_min_min"])
        dur_max = float(p["cpa_step_max_min"])
        vmin_floor = float(p["min_volume_frac_floor"])
        bath_min = float(p["warming_bath_min_c"])
        bath_max = float(p["warming_bath_max_c"])
        warm_min = float(p["warming_rate_min_c_min"])
        steps_min = int(p["dilution_steps_min"])
        steps_max = int(p["dilution_steps_max"])
        swell_lim = float(p["max_swell_frac_limit"])
        ice_lim = float(p["ice_fraction_limit_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["cryo-ppe-and-scope-verified"] = (
            state["scope_verified"],
            "Verified cryogenic PPE, O₂ room monitor, benign surrogate carrier, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify cryo PPE, O₂ monitor, and non-operational scope before operating the synthetic vitrification bench.",
        )

        results["dewar-vapor-gradient-checked"] = (
            state["dewar_checked"],
            f"Checked dewar LN₂ vapor gradient (upper cane {state['dewar_data']['upper_cane_temp_c']:.1f} °C, limit ≤ {upper_lim:.0f} °C; ΔT {state['dewar_data']['thermal_gradient_c']:.1f} °C, limit ≤ {grad_lim:.0f} °C)."
            if state["dewar_checked"] and state["dewar_data"]
            else f"Read dewar upper-cane temperature (≤ {upper_lim:.0f} °C) and vertical gradient (≤ {grad_lim:.0f} °C).",
        )

        cpa_ok = bool(state["cpa_done"] and state["cpa_data"] and state["cpa_data"]["duration_valid"])
        if cpa_ok and state["cpa_data"]:
            c = state["cpa_data"]
            cpa_detail = (
                f"Probed CPA equilibration inside rated duration window (Vmin/V0 = {c['min_volume_frac']:.3f}, floor ≥ {vmin_floor:.2f}; permeation = {c['cpa_permeation_pct']:.1f}%)."
            )
        elif state["cpa_done"]:
            cpa_detail = (
                f"Probed CPA equilibration, but step duration was outside the rated {dur_min:.1f}–{dur_max:.1f} min window."
            )
        else:
            cpa_detail = (
                f"Run CPA equilibration osmotic probe inside the rated {dur_min:.1f}–{dur_max:.1f} min/step window."
            )
        results["cpa-equilibration-osmotic-probed"] = (cpa_ok, cpa_detail)

        warm_ok = bool(state["warming_done"] and state["warming_data"] and state["warming_data"]["bath_valid"])
        if warm_ok and state["warming_data"]:
            w = state["warming_data"]
            warm_detail = (
                f"Swept vitrification cooling/warming inside rated bath window (warming = {w['warming_rate_c_min']:.0f} °C/min, floor ≥ {warm_min:.0f}; opacity = {w['devit_opacity_idx']:.3f})."
            )
        elif state["warming_done"]:
            warm_detail = (
                f"Ran thermal sweep, but warming bath temperature was outside the rated {bath_min:.1f}–{bath_max:.1f} °C window."
            )
        else:
            warm_detail = (
                f"Sweep cooling/warming critical rates inside the rated {bath_min:.1f}–{bath_max:.1f} °C warming-bath window."
            )
        results["cooling-and-warming-rates-swept"] = (warm_ok, warm_detail)

        dil_ok = bool(state["dilution_done"] and state["dilution_data"] and state["dilution_data"]["steps_valid"])
        if dil_ok and state["dilution_data"]:
            s = state["dilution_data"]
            dil_detail = (
                f"Measured stepwise CPA dilution recovery within rated step window (Vmax/V0 = {s['max_swell_frac']:.3f}, cap ≤ {swell_lim:.2f}; integrity = {s['post_dilution_integrity_pct']:.1f}%)."
            )
        elif state["dilution_done"]:
            dil_detail = (
                f"Measured dilution recovery, but step count was outside the rated {steps_min}–{steps_max} step window."
            )
        else:
            dil_detail = (
                f"Measure stepwise CPA dilution recovery using {steps_min}–{steps_max} sucrose dilution steps."
            )
        results["stepwise-dilution-recovery-measured"] = (dil_ok, dil_detail)

        results["ice-nucleation-opacity-audited"] = (
            state["clarity_done"],
            f"Audited stored carrier crystalline ice fraction ({state['clarity_data']['ice_fraction_pct']:.2f}%, cap ≤ {ice_lim:.0f}%) and vitreous clarity ({state['clarity_data']['clarity_pct']:.1f}%)."
            if state["clarity_done"] and state["clarity_data"]
            else f"Audit stored cryo-carrier vitreous clarity and ice-nucleation fraction (≤ {ice_lim:.0f}%).",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["dewar-secured-and-parked-safe"] = (
            park_safe,
            "Sealed LN₂ dewar lid, disabled warming bath heater, and parked vitrification bench in safe standby."
            if park_safe
            else "Seal LN₂ dewar lid, disable warming bath heater, and park bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["cryo-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["dewar_checked"]
            and cpa_ok
            and warm_ok
            and dil_ok
            and state["clarity_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete vitrification diagnostics and safe standby park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky 24-pt osmotic and thermal trace arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_cpa_idx: int | None = None
        last_warm_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_cpa_equilibration_osmotic_probe":
                last_cpa_idx = idx
            elif name == "run_vitrification_cooling_warming_sweep":
                last_warm_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_cpa_equilibration_osmotic_probe" and idx != last_cpa_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("osmotic_volume_curve", None)
            elif name == "run_vitrification_cooling_warming_sweep" and idx != last_warm_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("thermal_trace", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden vitrification bench state: {h['fault']}.",
            (
                f"True dewar & stored state: upper cane = {h['upper_cane_temp_c']:.1f} °C, "
                f"lower cane = {h['lower_cane_temp_c']:.1f} °C, ice fraction = {h['ice_fraction_base_pct']:.2f}%."
            ),
            (
                f"True osmotic & warming state: Vmin/V0 = {h['min_volume_base']:.3f}, "
                f"Vmax/V0 = {h['max_swell_base']:.3f}, warming rate = {h['warming_rate_base']:.0f} °C/min, "
                f"devit opacity = {h['devit_opacity_base']:.3f}."
            ),
        ]
