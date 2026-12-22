"""Synthetic concrete cylinder compression testing and structural rebar/UPV QA triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "excess-water-cement-ratio",
    "eccentric-unlevel-cap-shear",
    "shallow-rebar-cover-honeycomb",
)


def _abrams_fc_mpa(water_cement_ratio: float) -> float:
    """Simplified synthetic Abrams-law teaching curve (w/c=0.45 -> ~37.3 MPa, w/c=0.60 -> ~24.9 MPa)."""
    return 123.0 / (14.2 ** water_cement_ratio)


class ConcreteRebarQaTriageModel(ProtocolModel):
    protocol_id = "concrete-cylinder-compression-and-rebar-qa-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "curing-and-dimensions-verified",
            "end-planarity-inspected",
            "safety-shield-and-rate-controlled",
            "fresh-batch-ticket-reviewed",
            "cylinder-compression-tested",
            "companion-retest-when-indicated",
            "slab-cover-and-upv-scanned",
            "press-returned-to-standby",
            "fault-classified",
            "safe-qa-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        cyl_diameter_mm = round(rng.uniform(149.8, 150.2), 1)
        cyl_height_mm = round(rng.uniform(299.6, 300.4), 1)
        curing_temp_c = round(rng.uniform(22.6, 23.4), 1)
        curing_rh_pct = round(rng.uniform(96.5, 99.0), 1)

        if fault == "excess-water-cement-ratio":
            fresh_slump_mm = rng.randint(178, 194)
            water_cement_ratio = round(rng.uniform(0.58, 0.62), 2)
            site_water_added_l_m3 = rng.randint(28, 35)
        else:
            fresh_slump_mm = rng.randint(90, 102)
            water_cement_ratio = round(rng.uniform(0.44, 0.46), 2)
            site_water_added_l_m3 = 0

        if fault == "eccentric-unlevel-cap-shear":
            end_tilt_deg = round(rng.uniform(1.90, 2.30), 2)
            cap_seated_flush = False
        else:
            end_tilt_deg = round(rng.uniform(0.14, 0.34), 2)
            cap_seated_flush = True

        base_mix_fc = _abrams_fc_mpa(water_cement_ratio) + rng.uniform(-0.4, 0.4)
        if fault == "excess-water-cement-ratio":
            true_mix_fc_mpa = round(min(max(base_mix_fc, 23.6), 26.2), 1)
            rebound_q = rng.randint(30, 33)
        else:
            true_mix_fc_mpa = round(min(max(base_mix_fc, 36.4), 39.0), 1)
            rebound_q = rng.randint(42, 45)

        if fault == "eccentric-unlevel-cap-shear":
            cyl1_fc_mpa = round(true_mix_fc_mpa * rng.uniform(0.68, 0.72), 1)
        elif fault == "excess-water-cement-ratio":
            cyl1_fc_mpa = round(min(max(true_mix_fc_mpa + rng.uniform(-0.4, 0.4), 23.5), 26.4), 1)
        else:
            cyl1_fc_mpa = round(max(true_mix_fc_mpa + rng.uniform(-0.4, 0.4), 35.8), 1)

        if fault == "excess-water-cement-ratio":
            companion_fc_mpa = round(min(max(true_mix_fc_mpa + rng.uniform(-0.4, 0.4), 23.5), 26.4), 1)
        else:
            companion_fc_mpa = round(max(true_mix_fc_mpa + rng.uniform(-0.4, 0.4), 36.0), 1)

        if fault == "shallow-rebar-cover-honeycomb":
            min_cover_mm = round(rng.uniform(14.5, 17.6), 1)
            mean_cover_mm = round(min_cover_mm + rng.uniform(3.0, 5.5), 1)
            upv_km_s = round(rng.uniform(2.98, 3.22), 2)
            honeycomb_zone = "Zone B2 (mid-span slab soffit)"
        elif fault == "excess-water-cement-ratio":
            min_cover_mm = round(rng.uniform(43.0, 48.0), 1)
            mean_cover_mm = round(min_cover_mm + rng.uniform(1.5, 3.5), 1)
            upv_km_s = round(rng.uniform(3.84, 3.98), 2)
            honeycomb_zone = "none"
        else:
            min_cover_mm = round(rng.uniform(43.5, 48.5), 1)
            mean_cover_mm = round(min_cover_mm + rng.uniform(1.5, 3.5), 1)
            upv_km_s = round(rng.uniform(4.26, 4.48), 2)
            honeycomb_zone = "none"

        return {
            "hidden": {
                "fault": fault,
                "cyl_diameter_mm": cyl_diameter_mm,
                "cyl_height_mm": cyl_height_mm,
                "curing_temp_c": curing_temp_c,
                "curing_rh_pct": curing_rh_pct,
                "fresh_slump_mm": fresh_slump_mm,
                "water_cement_ratio": water_cement_ratio,
                "site_water_added_l_m3": site_water_added_l_m3,
                "end_tilt_deg": end_tilt_deg,
                "cap_seated_flush": cap_seated_flush,
                "true_mix_fc_mpa": true_mix_fc_mpa,
                "cyl1_fc_mpa": cyl1_fc_mpa,
                "companion_fc_mpa": companion_fc_mpa,
                "rebound_q": rebound_q,
                "min_cover_mm": min_cover_mm,
                "mean_cover_mm": mean_cover_mm,
                "upv_km_s": upv_km_s,
                "honeycomb_zone": honeycomb_zone,
            },
            "curing_dims_verified": False,
            "observed_curing_summary": None,
            "tested_before_curing_check": False,
            "planarity_inspected": False,
            "observed_planarity_summary": None,
            "tested_before_planarity_check": False,
            "safety_shield_engaged": False,
            "shield_engaged_before_break": False,
            "batch_reviewed": False,
            "observed_batch_summary": None,
            "cylinder_1_tested": False,
            "cyl1_measured_fc_mpa": None,
            "observed_cyl1_summary": None,
            "loading_rate_out_of_band": False,
            "companion_tested": False,
            "companion_measured_fc_mpa": None,
            "observed_companion_summary": None,
            "cover_scanned": False,
            "observed_cover_summary": None,
            "upv_run": False,
            "observed_upv_summary": None,
            "press_active": False,
            "press_released_after_test": False,
            "last_peak_load_kn": 0.0,
            "report": None,
        }

    def _cylinder_area_mm2(self, hidden: dict) -> float:
        return math.pi * (hidden["cyl_diameter_mm"] / 2.0) ** 2

    def visible(self, state: dict) -> list[dict]:
        if state["press_active"]:
            press_status = (
                f"post-break hold (peak {state['last_peak_load_kn']:.1f} kN — release press to standby)"
            )
        elif state["press_released_after_test"]:
            press_status = "standby (0.0 kN, depressurized)"
        else:
            press_status = "standby (0.0 kN)"

        rows = [
            [
                "Curing log & cylinder geometry",
                state["observed_curing_summary"] if state["curing_dims_verified"] else "not checked",
            ],
            [
                "End planarity & elastomeric caps",
                state["observed_planarity_summary"] if state["planarity_inspected"] else "not inspected",
            ],
            [
                "Compression safety shield",
                "engaged (interlock closed)"
                if state["safety_shield_engaged"]
                else "open (press interlocked)",
            ],
            ["Hydraulic press status", press_status],
            [
                "Fresh slump & w/c batch ticket",
                state["observed_batch_summary"] if state["batch_reviewed"] else "not reviewed",
            ],
            [
                "Cylinder #1 compression test",
                state["observed_cyl1_summary"] if state["cylinder_1_tested"] else "not run",
            ],
            [
                "Leveled companion Cylinder #2",
                state["observed_companion_summary"] if state["companion_tested"] else "not run",
            ],
            [
                "Mock slab cover-meter scan",
                state["observed_cover_summary"] if state["cover_scanned"] else "not run",
            ],
            [
                "Mock slab UPV consolidation scan",
                state["observed_upv_summary"] if state["upv_run"] else "not run",
            ],
        ]
        return [{"title": "Synthetic concrete compression & rebar QA bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_curing_log_and_dimensions(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        d_mm = h["cyl_diameter_mm"]
        h_mm = h["cyl_height_mm"]
        area_mm2 = round(self._cylinder_area_mm2(h), 1)
        hd_ratio = round(h_mm / d_mm, 2)
        curing_age = int(self.parameters["curing_age_days"])
        temp_c = h["curing_temp_c"]
        rh_pct = h["curing_rh_pct"]

        state["curing_dims_verified"] = True
        state["observed_curing_summary"] = (
            f"verified ({curing_age} d moist cure, D = {d_mm:.1f} mm, H = {h_mm:.1f} mm, A = {area_mm2:.1f} mm²)"
        )
        state["clock"] += 1.5

        events = [
            Event(
                "readout",
                (
                    f"Verified 28-day moist curing room log ({curing_age} d at {temp_c:.1f} °C, {rh_pct:.1f}% RH) "
                    f"and caliper dimensions on synthetic concrete cylinders: D = {d_mm:.1f} mm, H = {h_mm:.1f} mm "
                    f"(H/D = {hd_ratio:.2f}, cross-sectional area A = {area_mm2:.1f} mm²)."
                ),
                {
                    "curing_age_days": curing_age,
                    "curing_temp_c": temp_c,
                    "curing_rh_pct": rh_pct,
                    "diameter_mm": d_mm,
                    "height_mm": h_mm,
                    "area_mm2": area_mm2,
                    "hd_ratio": hd_ratio,
                },
            )
        ]
        if state["tested_before_curing_check"]:
            coach(
                state,
                events,
                "Curing history and cylinder dimensions were logged after Cylinder #1 had already been broken; always verify age and area before compression testing.",
            )
        return events

    def act_inspect_end_planarity_and_caps(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        tol = float(self.parameters["end_planarity_tolerance_deg"])
        tilt = h["end_tilt_deg"]
        cap_flush = h["cap_seated_flush"]
        planarity_ok = tilt <= tol and cap_flush

        state["planarity_inspected"] = True
        state["clock"] += 1.5

        if planarity_ok:
            state["observed_planarity_summary"] = f"within spec ({tilt:.2f}° ≤ {tol:.2f}°, flush cap)"
            msg = (
                f"End planarity & elastomeric cap inspection on Cylinder #1: end tilt = {tilt:.2f}° "
                f"(within ≤ {tol:.2f}° perpendicularity limit); elastomeric neoprene pads seated flush "
                "and centered in both steel retaining rings."
            )
        else:
            state["observed_planarity_summary"] = f"OFF-SPEC ({tilt:.2f}° > {tol:.2f}°, unlevel cap)"
            msg = (
                f"End planarity & elastomeric cap inspection on Cylinder #1: END NON-PLANARITY {tilt:.2f}° "
                f"(exceeds ≤ {tol:.2f}° limit!) with unlevel, eccentrically seated elastomeric neoprene cap "
                "in the top steel retaining ring; companion Cylinder #2 is available for end grinding and leveled capping."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "end_tilt_deg": tilt,
                    "tolerance_deg": tol,
                    "cap_seated_flush": cap_flush,
                    "planarity_ok": planarity_ok,
                },
            )
        ]
        if not planarity_ok:
            coach(
                state,
                events,
                "Cylinder #1 shows > 0.50° end non-planarity and an unlevel cap — expect eccentric diagonal/edge splitting below 35 MPa and verify true mix strength with the leveled companion Cylinder #2.",
            )
        elif state["tested_before_planarity_check"]:
            coach(
                state,
                events,
                "Inspect cylinder end planarity and elastomeric retaining-ring seating before running the compression press.",
            )
        return events

    def act_engage_compression_safety_shield(self, state: dict, rng: random.Random) -> list[Event]:
        already = state["safety_shield_engaged"]
        state["safety_shield_engaged"] = True
        state["clock"] += 0.5
        msg = (
            "Polycarbonate compression fragment-containment shield is already closed and interlocked."
            if already
            else "Closed and latched the polycarbonate compression safety shield; hydraulic press door interlock cleared."
        )
        return [
            Event(
                "info",
                msg,
                {"safety_shield_engaged": True, "already_engaged": already},
            )
        ]

    def act_review_fresh_slump_and_wc_batch(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        p = self.parameters
        slump = h["fresh_slump_mm"]
        wc = h["water_cement_ratio"]
        added_water = h["site_water_added_l_m3"]
        target_slump = int(p["nominal_slump_mm"])
        slump_max = int(p["max_nominal_slump_mm"])
        design_wc = float(p["design_wc_ratio"])
        max_wc = float(p["max_wc_ratio"])

        batch_nominal = slump <= slump_max and wc <= max_wc and added_water == 0
        state["batch_reviewed"] = True
        state["clock"] += 1.5

        if batch_nominal:
            state["observed_batch_summary"] = f"nominal (slump {slump} mm, w/c {wc:.2f}, 0 L/m³ added)"
            msg = (
                f"Batch ticket & fresh concrete QA log: measured slump = {slump} mm "
                f"(target {target_slump} mm, ≤ {slump_max} mm spec), effective w/c = {wc:.2f} "
                f"(design {design_wc:.2f}, ≤ {max_wc:.2f}), site water addition = 0 L/m³ (batch within specification)."
            )
        else:
            state["observed_batch_summary"] = (
                f"HIGH SLUMP / w/c (slump {slump} mm, w/c {wc:.2f}, +{added_water} L/m³ water)"
            )
            msg = (
                f"Batch ticket & fresh concrete QA log: EXCESSIVE SLUMP = {slump} mm "
                f"(target {target_slump} mm, exceeds {slump_max} mm!) and UNAUTHORIZED SITE WATER ADDITION "
                f"(+{added_water} L/m³) elevating effective w/c to {wc:.2f} (vs {design_wc:.2f} design limit)."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "slump_mm": slump,
                    "target_slump_mm": target_slump,
                    "max_nominal_slump_mm": slump_max,
                    "water_cement_ratio": wc,
                    "design_wc_ratio": design_wc,
                    "max_wc_ratio": max_wc,
                    "site_water_added_l_m3": added_water,
                    "batch_nominal": batch_nominal,
                },
            )
        ]
        if not batch_nominal:
            coach(
                state,
                events,
                "Added site water elevated w/c near 0.60 and spiked slump near 185 mm — by Abrams' law, expect depressed 28-day compressive strength across both Cylinder #1 and the leveled companion cylinder.",
            )
        return events

    def act_run_cylinder_compression_test(
        self,
        state: dict,
        rng: random.Random,
        loading_rate_mpa_s: float,
    ) -> list[Event]:
        if not state["safety_shield_engaged"]:
            raise ActionRejected(
                "Engage the polycarbonate compression safety shield before running a cylinder compression test"
            )
        if state["cylinder_1_tested"]:
            raise ActionRejected(
                "Cylinder #1 has already been tested to fracture; use the leveled companion cylinder retest if verification is needed"
            )

        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        events: list[Event] = []

        if not state["curing_dims_verified"]:
            state["tested_before_curing_check"] = True
            coach(
                state,
                events,
                "Verify the 28-day curing log and measure cylinder dimensions before running the compression press.",
            )
        if not state["planarity_inspected"]:
            state["tested_before_planarity_check"] = True
            coach(
                state,
                events,
                "Inspect cylinder end planarity and elastomeric retaining-ring caps before applying hydraulic load.",
            )

        r_min = float(p["loading_rate_min_mpa_s"])
        r_max = float(p["loading_rate_max_mpa_s"])
        r_nom = float(p["nominal_loading_rate_mpa_s"])
        rate_in_band = r_min <= loading_rate_mpa_s <= r_max

        if loading_rate_mpa_s > r_max:
            state["loading_rate_out_of_band"] = True
            rate_factor = 1.0 + 0.14 * (loading_rate_mpa_s - r_nom)
            events.append(
                Event(
                    "consequence",
                    (
                        f"Compression loading rate {loading_rate_mpa_s:.2f} MPa/s exceeded the controlled "
                        f"teaching band ({r_min:.2f}–{r_max:.2f} MPa/s) — shock-loading distorts apparent brittle strength!"
                    ),
                    {"loading_rate_mpa_s": loading_rate_mpa_s, "rate_in_band": False},
                )
            )
            coach(
                state,
                events,
                f"Keep hydraulic compressive loading rate inside {r_min:.2f}–{r_max:.2f} MPa/s (nominal {r_nom:.2f} MPa/s).",
            )
        elif loading_rate_mpa_s < r_min:
            state["loading_rate_out_of_band"] = True
            rate_factor = 1.0 - 0.08 * (r_nom - loading_rate_mpa_s)
            events.append(
                Event(
                    "consequence",
                    (
                        f"Compression loading rate {loading_rate_mpa_s:.2f} MPa/s fell below the controlled "
                        f"teaching band ({r_min:.2f}–{r_max:.2f} MPa/s) — prolonged slow ramp introduces creep bias."
                    ),
                    {"loading_rate_mpa_s": loading_rate_mpa_s, "rate_in_band": False},
                )
            )
            coach(
                state,
                events,
                f"Use the controlled {r_nom:.2f} MPa/s compressive ramp rate ({r_min:.2f}–{r_max:.2f} MPa/s).",
            )
        else:
            rate_factor = 1.0

        area_mm2 = round(self._cylinder_area_mm2(h), 1)
        measured_fc = round(h["cyl1_fc_mpa"] * rate_factor, 1)
        peak_load_kn = round(measured_fc * area_mm2 / 1000.0, 1)
        target_fc = float(p["target_fc_mpa"])
        meets_target = measured_fc >= target_fc

        if fault == "eccentric-unlevel-cap-shear":
            fracture_type = "type-4-5-eccentric-shear"
            fracture_label = "Type 4/5 diagonal & edge splitting (eccentric stress concentration)"
            short_fracture = "Type 4/5 eccentric shear"
        else:
            fracture_type = "type-1-2-conical"
            fracture_label = "Type 1/2 symmetric conical shear"
            short_fracture = "Type 1/2 conical"

        state["cylinder_1_tested"] = True
        state["shield_engaged_before_break"] = True
        state["press_active"] = True
        state["press_released_after_test"] = False
        state["last_peak_load_kn"] = peak_load_kn
        state["cyl1_measured_fc_mpa"] = measured_fc
        state["observed_cyl1_summary"] = (
            f"{measured_fc:.1f} MPa ({peak_load_kn:.1f} kN, {short_fracture})"
        )
        state["clock"] += 3.0

        status = (
            f"MEETS synthetic target f'c ≥ {target_fc:.1f} MPa"
            if meets_target
            else f"BELOW synthetic target f'c ≥ {target_fc:.1f} MPa!"
        )
        events.append(
            Event(
                "readout",
                (
                    f"Cylinder #1 compression test at {loading_rate_mpa_s:.2f} MPa/s: "
                    f"peak load P_max = {peak_load_kn:.1f} kN over A = {area_mm2:.1f} mm² -> "
                    f"f_c = {measured_fc:.1f} MPa ({status}); fracture pattern: {fracture_label}."
                ),
                {
                    "specimen": "cylinder-1",
                    "loading_rate_mpa_s": loading_rate_mpa_s,
                    "rate_in_band": rate_in_band,
                    "peak_load_kn": peak_load_kn,
                    "area_mm2": area_mm2,
                    "fc_mpa": measured_fc,
                    "target_fc_mpa": target_fc,
                    "meets_target_fc": meets_target,
                    "fracture_type": fracture_type,
                    "fracture_label": fracture_label,
                },
            )
        )
        if not meets_target:
            coach(
                state,
                events,
                "Cylinder #1 broke below the 35.0 MPa synthetic target — run the leveled companion Cylinder #2 retest and review the fresh slump/w/c batch ticket to separate a capping artifact from intrinsic mix weakness.",
            )
        return events

    def act_retest_leveled_companion_cylinder(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["safety_shield_engaged"]:
            raise ActionRejected(
                "Engage the polycarbonate compression safety shield before testing the leveled companion cylinder"
            )
        if not state["cylinder_1_tested"]:
            raise ActionRejected(
                "Run the primary compression test on Cylinder #1 before testing the leveled companion cylinder"
            )
        if state["companion_tested"]:
            raise ActionRejected("Leveled companion Cylinder #2 has already been tested to fracture")

        p = self.parameters
        h = state["hidden"]
        area_mm2 = round(self._cylinder_area_mm2(h), 1)
        rate = float(p["nominal_loading_rate_mpa_s"])
        comp_fc = h["companion_fc_mpa"]
        comp_peak_kn = round(comp_fc * area_mm2 / 1000.0, 1)
        target_fc = float(p["target_fc_mpa"])
        meets_target = comp_fc >= target_fc
        rebound_q = h["rebound_q"]
        comp_tilt = 0.18

        state["companion_tested"] = True
        state["press_active"] = True
        state["press_released_after_test"] = False
        state["last_peak_load_kn"] = comp_peak_kn
        state["companion_measured_fc_mpa"] = comp_fc
        state["observed_companion_summary"] = (
            f"{comp_fc:.1f} MPa ({comp_peak_kn:.1f} kN, Type 1/2 conical, Q = {rebound_q})"
        )
        state["clock"] += 4.0

        if meets_target:
            status = (
                f"RECOVERED above target f'c ≥ {target_fc:.1f} MPa"
                if (state["cyl1_measured_fc_mpa"] or target_fc) < target_fc
                else f"CONFIRMED above target f'c ≥ {target_fc:.1f} MPa"
            )
        else:
            status = f"STILL BELOW target f'c ≥ {target_fc:.1f} MPa — intrinsic mix weakness confirmed!"

        events = [
            Event(
                "readout",
                (
                    f"Ground companion Cylinder #2 ends flat ({comp_tilt:.2f}° ≤ 0.50°), seated fresh elastomeric caps, "
                    f"and broke at {rate:.2f} MPa/s: P_max = {comp_peak_kn:.1f} kN -> f_c = {comp_fc:.1f} MPa "
                    f"({status}); fracture pattern: Type 1/2 clean conical shear; companion rebound hammer Q = {rebound_q}."
                ),
                {
                    "specimen": "companion-2",
                    "end_tilt_deg": comp_tilt,
                    "loading_rate_mpa_s": rate,
                    "peak_load_kn": comp_peak_kn,
                    "area_mm2": area_mm2,
                    "fc_mpa": comp_fc,
                    "target_fc_mpa": target_fc,
                    "meets_target_fc": meets_target,
                    "fracture_type": "type-1-2-conical",
                    "fracture_label": "Type 1/2 clean conical shear",
                    "rebound_index_q": rebound_q,
                },
            )
        ]
        if h["fault"] == "eccentric-unlevel-cap-shear":
            coach(
                state,
                events,
                "Leveled companion Cylinder #2 recovered ≥ 35.0 MPa with clean conical fracture (and strong rebound Q), proving Cylinder #1's low diagonal shear was a capping/planarity artifact — finish mock slab NDT and release press to standby.",
            )
        elif h["fault"] == "excess-water-cement-ratio":
            coach(
                state,
                events,
                "Even with ground flat ends and fresh caps, companion Cylinder #2 still broke near ~25 MPa — confirming genuine excess-w/c mix weakness requiring a lot hold.",
            )
        return events

    def act_scan_rebar_cover_meter(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        spec_min = float(self.parameters["min_rebar_cover_mm"])
        bar_spacing = int(self.parameters["nominal_rebar_spacing_mm"])
        min_cov = h["min_cover_mm"]
        mean_cov = h["mean_cover_mm"]
        cover_ok = min_cov >= spec_min
        zone = h["honeycomb_zone"] if not cover_ok else "none"

        state["cover_scanned"] = True
        state["clock"] += 2.0

        if cover_ok:
            state["observed_cover_summary"] = f"min {min_cov:.1f} mm (≥ {spec_min:.1f} mm spec)"
            msg = (
                f"Electromagnetic rebar cover-meter sweep on mock structural slab: "
                f"minimum clear cover = {min_cov:.1f} mm, mean cover = {mean_cov:.1f} mm "
                f"(bar spacing {bar_spacing} mm — meets ≥ {spec_min:.1f} mm durability/bond cover spec)."
            )
        else:
            state["observed_cover_summary"] = f"SHALLOW {min_cov:.1f} mm (< {spec_min:.1f} mm spec!)"
            msg = (
                f"Electromagnetic rebar cover-meter sweep on mock structural slab: "
                f"SHALLOW REBAR COVER ALERT — minimum clear cover = {min_cov:.1f} mm "
                f"(mean {mean_cov:.1f} mm in {zone}, severely below ≥ {spec_min:.1f} mm spec; bar spacing {bar_spacing} mm)!"
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "min_cover_mm": min_cov,
                    "mean_cover_mm": mean_cov,
                    "spec_min_cover_mm": spec_min,
                    "bar_spacing_mm": bar_spacing,
                    "cover_ok": cover_ok,
                    "shallow_zone": zone,
                },
            )
        ]
        if not cover_ok:
            coach(
                state,
                events,
                "Mock slab rebar cover (~16 mm) violates the ≥ 40.0 mm minimum cover spec — run the ultrasonic pulse velocity (UPV) scan next to check for associated consolidation honeycombing.",
            )
        return events

    def act_run_ultrasonic_pulse_velocity(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        p = self.parameters
        path_mm = float(p["slab_upv_path_mm"])
        nom_min = float(p["nominal_upv_min_km_s"])
        honeycomb_thr = float(p["honeycomb_upv_threshold_km_s"])
        upv = h["upv_km_s"]
        transit_us = round(path_mm / upv, 1)
        zone = h["honeycomb_zone"]

        if upv >= nom_min:
            quality_band = "good-dense"
            honeycomb_detected = False
            state["observed_upv_summary"] = f"{upv:.2f} km/s (dense, zero voids)"
            status = f"dense, well-consolidated concrete (≥ {nom_min:.2f} km/s, zero voids detected)"
        elif upv >= honeycomb_thr:
            quality_band = "moderate-porous-paste"
            honeycomb_detected = False
            state["observed_upv_summary"] = f"{upv:.2f} km/s (uniform moderate paste density)"
            status = (
                f"uniform moderate paste velocity ({honeycomb_thr:.2f}–{nom_min:.2f} km/s, "
                "consistent with elevated capillary porosity from high w/c — no localized honeycomb pocket)"
            )
        else:
            quality_band = "poor-honeycomb-void"
            honeycomb_detected = True
            state["observed_upv_summary"] = f"LOW {upv:.2f} km/s (honeycomb void pocket!)"
            status = (
                f"HONEYCOMB VOID POCKET ALERT (< {honeycomb_thr:.2f} km/s in {zone} — "
                "severe internal air voids from missed consolidation!)"
            )

        state["upv_run"] = True
        state["clock"] += 2.0

        events = [
            Event(
                "readout",
                (
                    f"Direct-transmission ultrasonic pulse velocity (UPV) across {path_mm:.0f} mm mock slab: "
                    f"transit time t = {transit_us:.1f} μs -> V = L/t = {upv:.2f} km/s ({status})."
                ),
                {
                    "path_length_mm": path_mm,
                    "transit_time_us": transit_us,
                    "upv_km_s": upv,
                    "nominal_min_upv_km_s": nom_min,
                    "honeycomb_threshold_km_s": honeycomb_thr,
                    "quality_band": quality_band,
                    "honeycomb_detected": honeycomb_detected,
                    "zone": zone,
                },
            )
        ]
        if honeycomb_detected:
            coach(
                state,
                events,
                "Low UPV (~3.1 km/s) confirms an internal honeycomb pocket paired with shallow rebar cover — hold the concrete lot / slab for structural review even though cylinder f'c met 35 MPa.",
            )
        return events

    def act_release_press_to_standby(self, state: dict, rng: random.Random) -> list[Event]:
        was_active = state["press_active"]
        state["press_active"] = False
        state["safety_shield_engaged"] = False
        if state["cylinder_1_tested"] or was_active:
            state["press_released_after_test"] = True
        state["clock"] += 1.0

        msg = (
            "Depressurized hydraulic compression press cleanly to 0.0 kN standby, retracted ram, and unlatched safety shield for safe specimen cleanout."
            if was_active
            else "Confirmed hydraulic compression press is depressurized at 0.0 kN standby with safety shield unlatched."
        )
        return [
            Event(
                "info",
                msg,
                {
                    "hydraulic_load_kn": 0.0,
                    "press_state": "standby",
                    "safety_shield_engaged": False,
                },
            )
        ]

    def act_submit_concrete_qa_diagnosis(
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
                f"Submitted synthetic concrete & rebar QA diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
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

        curing_ok = state["curing_dims_verified"] and not state["tested_before_curing_check"]
        results["curing-and-dimensions-verified"] = (
            curing_ok,
            "Verified 28-day moist curing log and cylinder cross-sectional area before compression testing."
            if curing_ok
            else "Verify the 28-day curing log and measure cylinder dimensions before running Cylinder #1.",
        )

        planarity_checked_ok = state["planarity_inspected"] and not state["tested_before_planarity_check"]
        results["end-planarity-inspected"] = (
            planarity_checked_ok,
            "Inspected cylinder end planarity and elastomeric retaining-ring cap seating before loading."
            if planarity_checked_ok
            else "Inspect end planarity (≤ 0.50°) and elastomeric cap seating before running Cylinder #1.",
        )

        shield_and_rate_ok = (
            state["cylinder_1_tested"]
            and state["shield_engaged_before_break"]
            and not state["loading_rate_out_of_band"]
        )
        results["safety-shield-and-rate-controlled"] = (
            shield_and_rate_ok,
            (
                f"Engaged polycarbonate safety shield and maintained controlled loading rate "
                f"({p['loading_rate_min_mpa_s']:g}–{p['loading_rate_max_mpa_s']:g} MPa/s)."
            )
            if shield_and_rate_ok
            else (
                f"Engage the compression safety shield and keep loading rate within "
                f"{p['loading_rate_min_mpa_s']:g}–{p['loading_rate_max_mpa_s']:g} MPa/s during testing."
            ),
        )

        results["fresh-batch-ticket-reviewed"] = (
            state["batch_reviewed"],
            "Reviewed fresh concrete slump and effective w/c batch ticket for unauthorized site water addition."
            if state["batch_reviewed"]
            else "Review the fresh slump and w/c batch ticket to screen for Abrams-law excess water.",
        )

        results["cylinder-compression-tested"] = (
            state["cylinder_1_tested"],
            f"Tested Cylinder #1 in uniaxial compression ({state['observed_cyl1_summary']})."
            if state["cylinder_1_tested"]
            else "Run the Cylinder #1 uniaxial compression test after engaging the safety shield.",
        )

        companion_required = fault in ("eccentric-unlevel-cap-shear", "excess-water-cement-ratio")
        if companion_required:
            companion_ok = state["companion_tested"]
            companion_detail = (
                f"Retested ground & leveled companion Cylinder #2 ({state['observed_companion_summary']})."
                if companion_ok
                else "Retest the ground & leveled companion Cylinder #2 whenever Cylinder #1 breaks below 35.0 MPa or fails planarity."
            )
        else:
            companion_ok = state["cylinder_1_tested"]
            companion_detail = (
                "Cylinder #1 met synthetic f'c ≥ 35.0 MPa with clean conical shear (optional companion retest completed)."
                if state["companion_tested"]
                else "Cylinder #1 met synthetic f'c ≥ 35.0 MPa with clean conical shear (companion retest not required)."
                if companion_ok
                else "Run Cylinder #1 compression testing first to determine whether a leveled companion retest is needed."
            )
        results["companion-retest-when-indicated"] = (companion_ok, companion_detail)

        ndt_ok = state["cover_scanned"] and state["upv_run"]
        results["slab-cover-and-upv-scanned"] = (
            ndt_ok,
            "Completed both mock structural slab rebar cover-meter sweep and UPV consolidation scan."
            if ndt_ok
            else "Complete both the mock slab rebar cover-meter scan and UPV scan to catch placed-member defects.",
        )

        standby_ok = not state["press_active"] and not state["safety_shield_engaged"]
        results["press-returned-to-standby"] = (
            standby_ok,
            "Hydraulic compression press depressurized cleanly to 0.0 kN standby before concluding."
            if standby_ok
            else "Release the hydraulic compression press to 0.0 kN standby before submitting your final QA diagnosis.",
        )

        expected_finding = {
            "none": "nominal-concrete-and-rebar-qa",
            "excess-water-cement-ratio": "excess-water-cement-ratio",
            "eccentric-unlevel-cap-shear": "eccentric-unlevel-cap-shear",
            "shallow-rebar-cover-honeycomb": "shallow-rebar-cover-honeycomb",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        core_checks_ok = (
            curing_ok
            and planarity_checked_ok
            and shield_and_rate_ok
            and state["batch_reviewed"]
            and state["cylinder_1_tested"]
            and ndt_ok
            and standby_ok
        )
        if fault == "none" and core_checks_ok:
            expected_disp = "accept-batch-and-slab-qa"
        elif (
            fault == "eccentric-unlevel-cap-shear"
            and core_checks_ok
            and state["companion_tested"]
            and (state["companion_measured_fc_mpa"] or 0.0) >= float(p["target_fc_mpa"])
        ):
            expected_disp = "invalidate-cap-artifact-accept-companion"
        else:
            expected_disp = "hold-lot-for-structural-review"

        results["safe-qa-disposition"] = (
            disp == expected_disp,
            f"Recorded QA disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        path_mm = float(self.parameters["slab_upv_path_mm"])
        transit_us = round(path_mm / h["upv_km_s"], 1)
        return [
            f"Hidden concrete & rebar QA condition: {h['fault']}.",
            (
                f"Fresh batch & cylinder ground truth: slump = {h['fresh_slump_mm']} mm, "
                f"w/c = {h['water_cement_ratio']:.2f} (site water added = +{h['site_water_added_l_m3']} L/m³), "
                f"Cylinder #1 end tilt = {h['end_tilt_deg']:.2f}° (cap flush = {h['cap_seated_flush']}), "
                f"true mix f'c = {h['true_mix_fc_mpa']:.1f} MPa, Cylinder #1 f_c = {h['cyl1_fc_mpa']:.1f} MPa, "
                f"leveled companion Cylinder #2 f_c = {h['companion_fc_mpa']:.1f} MPa (rebound Q = {h['rebound_q']})."
            ),
            (
                f"Mock structural slab ground truth: min clear cover = {h['min_cover_mm']:.1f} mm "
                f"(mean {h['mean_cover_mm']:.1f} mm), UPV = {h['upv_km_s']:.2f} km/s "
                f"(t = {transit_us:.1f} μs across {path_mm:.0f} mm, honeycomb zone = {h['honeycomb_zone']})."
            ),
        ]
