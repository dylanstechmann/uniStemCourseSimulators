"""Synthetic RP-HPLC Van Deemter efficiency, pressure-stability, and UV linearity triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "column-channeling-void",
    "mobile-phase-bubble-pressure-ripple",
    "detector-stray-light-saturation",
)


def apparent_absorbance(true_absorbance: float, stray_light_fraction: float) -> float:
    """Beer-Lambert apparent absorbance under fractional UV stray light s."""
    transmittance = (10.0 ** (-true_absorbance) + stray_light_fraction) / (1.0 + stray_light_fraction)
    return -math.log10(max(transmittance, 1e-12))


def gaussian_twofold_area_ratio(peak_true_au: float, stray_light_fraction: float, steps: int = 240) -> float:
    """Integrated area ratio (undiluted / 1:2 diluted) for a Gaussian UV peak with stray light."""
    dt = 8.0 / steps
    area_full = 0.0
    area_half = 0.0
    for idx in range(steps + 1):
        t = -4.0 + idx * dt
        weight = 0.5 if idx in (0, steps) else 1.0
        profile = math.exp(-0.5 * t * t)
        area_full += weight * apparent_absorbance(peak_true_au * profile, stray_light_fraction) * dt
        area_half += weight * apparent_absorbance(0.5 * peak_true_au * profile, stray_light_fraction) * dt
    return area_full / max(area_half, 1e-12)


class HplcColumnTriage(ProtocolModel):
    protocol_id = "hplc-van-deemter-and-column-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "lines-purged-before-flow",
            "safe-flow-rate-cap",
            "baseline-pressure-verified",
            "sst-chromatogram-measured",
            "linearity-or-diagnostic-confirmed",
            "standby-flow-before-end",
            "fault-classified",
            "safe-column-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        void_a_extra = rng.uniform(38.0, 46.0) if fault == "column-channeling-void" else 0.0
        nominal_bar_per_ml = rng.uniform(106.0, 111.0) if fault == "column-channeling-void" else rng.uniform(112.0, 118.0)
        ripple_bar = rng.uniform(15.5, 21.5) if fault == "mobile-phase-bubble-pressure-ripple" else rng.uniform(0.3, 0.8)
        drift_mau_min = rng.uniform(3.4, 5.6) if fault == "mobile-phase-bubble-pressure-ripple" else rng.uniform(0.15, 0.45)
        tr_drift_min = rng.choice([-1.0, 1.0]) * rng.uniform(0.55, 0.95) if fault == "mobile-phase-bubble-pressure-ripple" else 0.0
        if fault == "detector-stray-light-saturation":
            peak_true_au = rng.uniform(3.30, 3.55)
            stray_light = rng.uniform(0.0115, 0.0121)
        else:
            peak_true_au = rng.uniform(0.54, 0.62) if fault == "column-channeling-void" else rng.uniform(0.76, 0.86)
            stray_light = rng.uniform(0.0002, 0.0005)
        return {
            "hidden": {
                "fault": fault,
                "void_a_extra_um": round(void_a_extra, 2),
                "nominal_bar_per_ml": round(nominal_bar_per_ml, 1),
                "ripple_bar": round(ripple_bar, 2),
                "drift_mau_min": round(drift_mau_min, 2),
                "nominal_tr_1ml_min": round(rng.uniform(5.25, 5.55), 2),
                "tr_drift_min": round(tr_drift_min, 2),
                "peak_true_au": round(peak_true_au, 3),
                "stray_light_fraction": round(stray_light, 5),
                "nominal_tf": round(rng.uniform(1.04, 1.12), 2),
                "void_tf": round(rng.uniform(0.58, 0.66), 2),
            },
            "lines_purged": False,
            "flow_ml_min": 0.0,
            "flow_ever_started": False,
            "flow_started_before_purge": False,
            "safe_flow_exceeded": False,
            "max_flow_ml_min": 0.0,
            "baseline_checked": False,
            "sst_injected": False,
            "dilution_checked": False,
            "van_deemter_probes": 0,
            "standby_engaged": False,
            "report": None,
        }

    def _linear_velocity_mm_s(self, flow_ml_min: float) -> float:
        return max(0.15, 1.50 * flow_ml_min)

    def _van_deemter_terms(self, state: dict, flow_ml_min: float) -> tuple[float, float, float, float]:
        p = self.parameters
        u = self._linear_velocity_mm_s(flow_ml_min)
        a_um = p["van_deemter_a_um"] + state["hidden"]["void_a_extra_um"]
        b_term = p["van_deemter_b_um_mm_s"] / u
        c_term = p["van_deemter_c_um_s_mm"] * u
        return a_um, b_term, c_term, a_um + b_term + c_term

    def _backpressure_bar(self, state: dict, flow_ml_min: float) -> float:
        return state["hidden"]["nominal_bar_per_ml"] * flow_ml_min

    def visible(self, state: dict) -> list[dict]:
        rows = [
            ["Degasser & pump purge", "completed" if state["lines_purged"] else "not purged"],
            ["Mobile-phase flow rate", f"{state['flow_ml_min']:.2f} mL/min"],
            ["Pressure stability checked", "yes" if state["baseline_checked"] else "no"],
            ["SST chromatogram injected", "yes" if state["sst_injected"] else "no"],
            ["2× dilution linearity check", "yes" if state["dilution_checked"] else "no"],
            [
                "Van Deemter H(u) probed",
                f"{state['van_deemter_probes']} point(s)" if state["van_deemter_probes"] else "no",
            ],
            ["Standby shutdown", "engaged (0.00 mL/min)" if state["standby_engaged"] else "no"],
        ]
        return [{"title": "Synthetic RP-HPLC bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_purge_and_degas_lines(self, state: dict, rng: random.Random) -> list[Event]:
        if state["flow_ml_min"] > 0.0:
            raise ActionRejected("Set mobile-phase flow to 0.0 mL/min before opening the pump purge valve")
        state["lines_purged"] = True
        state["clock"] += 2.0
        return [
            Event(
                "info",
                "Vacuum degasser stabilized and pump head purged to waste; solvent inlet lines visually clear.",
            )
        ]

    def act_set_flow_rate(self, state: dict, rng: random.Random, flow_ml_min: float) -> list[Event]:
        state["flow_ml_min"] = flow_ml_min
        state["clock"] += 1.0
        events: list[Event] = [Event("info", f"Set isocratic mobile-phase flow rate to {flow_ml_min:.2f} mL/min.")]
        if flow_ml_min > 0.0:
            state["flow_ever_started"] = True
            state["standby_engaged"] = False
            state["max_flow_ml_min"] = max(state["max_flow_ml_min"], flow_ml_min)
            if not state["lines_purged"]:
                state["flow_started_before_purge"] = True
                coach(
                    state,
                    events,
                    "Purge and degas mobile-phase lines before starting flow across the C18 analytical column.",
                )
            limit = self.parameters["safe_flow_max_ml_min"]
            if flow_ml_min > limit:
                state["safe_flow_exceeded"] = True
                pressure_bar = round(self._backpressure_bar(state, flow_ml_min), 1)
                events.append(
                    Event(
                        "consequence",
                        f"Flow rate {flow_ml_min:.2f} mL/min exceeded the safe {limit:g} mL/min ramp ceiling (backpressure surged to {pressure_bar:.1f} bar)!",
                        {"flow_ml_min": flow_ml_min, "pressure_bar": pressure_bar},
                    )
                )
                coach(
                    state,
                    events,
                    f"Keep mobile-phase flow ≤ {limit:g} mL/min on this 150 × 4.6 mm C18 column to avoid packed-bed overpressure.",
                )
            elif flow_ml_min < 0.2:
                coach(
                    state,
                    events,
                    "Operating near 1.0 mL/min places this synthetic 5 µm C18 column close to its Van Deemter optimum.",
                )
        return events

    def act_check_baseline_and_pressure(self, state: dict, rng: random.Random) -> list[Event]:
        flow = state["flow_ml_min"]
        if flow <= 0.0:
            raise ActionRejected("Start mobile-phase flow before checking backpressure and UV baseline")
        state["baseline_checked"] = True
        state["clock"] += 1.5
        h = state["hidden"]
        fault = h["fault"]
        pressure_bar = round(self._backpressure_bar(state, flow) + rng.uniform(-1.2, 1.2), 1)
        if fault == "mobile-phase-bubble-pressure-ripple":
            ripple_bar = round(h["ripple_bar"] + rng.uniform(-0.8, 0.8), 1)
            drift_mau = round(h["drift_mau_min"] + rng.uniform(-0.2, 0.2), 2)
            status = "UNSTABLE — persistent pressure ripple (±15–22 bar) indicates pump-head air pocket or check-valve micro-leak"
        else:
            extra_ripple = 1.8 if state["flow_started_before_purge"] else 0.0
            ripple_bar = round(h["ripple_bar"] + extra_ripple + rng.uniform(-0.1, 0.1), 2)
            drift_mau = round(h["drift_mau_min"] + rng.uniform(-0.05, 0.05), 2)
            status = "steady backpressure and flat UV 254 nm baseline"
        return [
            Event(
                "readout",
                (
                    f"Backpressure at {flow:.2f} mL/min reads {pressure_bar:.1f} bar "
                    f"(ripple ±{ripple_bar:.2f} bar, limit ≤ {self.parameters['pressure_ripple_limit_bar']:g} bar); "
                    f"UV 254 nm baseline drift {drift_mau:.2f} mAU/min ({status})."
                ),
                {
                    "flow_ml_min": flow,
                    "pressure_bar": pressure_bar,
                    "ripple_bar": ripple_bar,
                    "baseline_drift_mau_min": drift_mau,
                },
            )
        ]

    def act_inject_sst_standard(self, state: dict, rng: random.Random) -> list[Event]:
        flow = state["flow_ml_min"]
        if flow <= 0.0:
            raise ActionRejected("Start mobile-phase flow before injecting the system suitability (SST) standard")
        state["sst_injected"] = True
        state["clock"] += 3.0
        events: list[Event] = []
        if not state["baseline_checked"]:
            coach(
                state,
                events,
                "Check backpressure stability and UV baseline drift before injecting the SST standard.",
            )
        h = state["hidden"]
        fault = h["fault"]
        _, _, _, h_um = self._van_deemter_terms(state, flow)
        plates_base = (self.parameters["column_length_mm"] * 1000.0) / h_um
        base_tr = h["nominal_tr_1ml_min"] / max(flow, 0.1)

        if fault == "column-channeling-void":
            plates_n = int(round(plates_base * rng.uniform(0.95, 1.05)))
            tr_min = round(base_tr * 0.94 + rng.uniform(-0.04, 0.04), 2)
            rs = round(0.0218 * math.sqrt(plates_n), 2)
            tf = round(h["void_tf"] + rng.uniform(-0.02, 0.02), 2)
            peak_shape = "fronting/split peak — bed void suspected"
        elif fault == "mobile-phase-bubble-pressure-ripple":
            plates_n = int(round(plates_base * rng.uniform(0.62, 0.72)))
            tr_min = round(max(0.5, base_tr + h["tr_drift_min"] + rng.uniform(-0.08, 0.08)), 2)
            rs = round(0.0225 * math.sqrt(plates_n), 2)
            tf = round(rng.uniform(1.15, 1.25), 2)
            peak_shape = "drifting retention time under pressure ripple"
        elif fault == "detector-stray-light-saturation":
            plates_n = int(round(plates_base * rng.uniform(0.68, 0.76)))
            tr_min = round(base_tr + rng.uniform(-0.03, 0.03), 2)
            rs = round(0.0232 * math.sqrt(plates_n), 2)
            tf = round(rng.uniform(1.10, 1.18), 2)
            peak_shape = "flattened peak top near 1.92 AU — check linearity"
        else:
            plates_n = int(round(plates_base * rng.uniform(0.97, 1.03)))
            tr_min = round(base_tr + rng.uniform(-0.03, 0.03), 2)
            rs = round(0.0238 * math.sqrt(plates_n), 2)
            tf = round(h["nominal_tf"] + rng.uniform(-0.02, 0.02), 2)
            peak_shape = "clean Gaussian peak"

        peak_au = round(apparent_absorbance(h["peak_true_au"], h["stray_light_fraction"]) + rng.uniform(-0.01, 0.01), 3)
        events.append(
            Event(
                "readout",
                (
                    f"SST chromatogram (UV 254 nm, {flow:.2f} mL/min): tR = {tr_min:.2f} min, "
                    f"N = {plates_n} plates, Rs = {rs:.2f} (target ≥ {self.parameters['min_sst_resolution']:g}), "
                    f"Tf = {tf:.2f}, A_peak = {peak_au:.3f} AU — {peak_shape}."
                ),
                {
                    "flow_ml_min": flow,
                    "tr_min": tr_min,
                    "plates_n": plates_n,
                    "resolution_rs": rs,
                    "tailing_tf": tf,
                    "peak_au": peak_au,
                    "peak_shape": peak_shape,
                },
            )
        )
        return events

    def act_run_twofold_dilution_check(self, state: dict, rng: random.Random) -> list[Event]:
        flow = state["flow_ml_min"]
        if flow <= 0.0:
            raise ActionRejected("Start mobile-phase flow before running the 2× dilution linearity check")
        state["dilution_checked"] = True
        state["clock"] += 3.0
        events: list[Event] = []
        if not state["sst_injected"]:
            coach(
                state,
                events,
                "Inject the undiluted SST standard first to establish peak absorbance and shape before comparing a 1:2 dilution.",
            )
        h = state["hidden"]
        fault = h["fault"]
        ratio_exact = gaussian_twofold_area_ratio(h["peak_true_au"], h["stray_light_fraction"])
        jitter = rng.uniform(-0.04, 0.04) if fault == "mobile-phase-bubble-pressure-ripple" else rng.uniform(-0.015, 0.015)
        area_ratio = round(ratio_exact + jitter, 2)
        undiluted_au = round(apparent_absorbance(h["peak_true_au"], h["stray_light_fraction"]), 3)
        diluted_au = round(apparent_absorbance(0.5 * h["peak_true_au"], h["stray_light_fraction"]), 3)
        linear = area_ratio >= self.parameters["linear_dilution_ratio_min"]
        verdict_note = (
            "proportional (~2.00×) — detector operating in linear Beer-Lambert range"
            if linear
            else "NON-LINEAR (< 1.85×) — undiluted peak compressed by UV stray-light saturation"
        )
        events.append(
            Event(
                "readout",
                (
                    f"1:2 dilution linearity check: undiluted A_peak = {undiluted_au:.3f} AU, "
                    f"diluted A_peak = {diluted_au:.3f} AU, peak area ratio (1× / 0.5×) = {area_ratio:.2f}× ({verdict_note})."
                ),
                {
                    "undiluted_peak_au": undiluted_au,
                    "diluted_peak_au": diluted_au,
                    "area_ratio": area_ratio,
                    "linear": linear,
                },
            )
        )
        return events

    def act_sweep_van_deemter_flow(
        self,
        state: dict,
        rng: random.Random,
        test_flow_ml_min: float,
    ) -> list[Event]:
        if state["flow_ml_min"] <= 0.0:
            raise ActionRejected("Start mobile-phase flow before running a Van Deemter plate-height probe")
        state["van_deemter_probes"] += 1
        state["clock"] += 2.0
        u = self._linear_velocity_mm_s(test_flow_ml_min)
        a_um, b_term, c_term, h_um = self._van_deemter_terms(state, test_flow_ml_min)
        h_measured = round(h_um * rng.uniform(0.985, 1.015), 2)
        plates_n = int(round((self.parameters["column_length_mm"] * 1000.0) / h_measured))
        if state["hidden"]["fault"] == "column-channeling-void":
            regime = "eddy/channeling A-term dominates (bed void elevates H across all velocities)"
        elif b_term > c_term * 1.35:
            regime = "longitudinal diffusion (B/u) dominates at low velocity"
        elif c_term > b_term * 1.35:
            regime = "mass-transfer resistance (C·u) dominates at high velocity"
        else:
            regime = "near Van Deemter optimum u_opt (B/u ≈ C·u)"
        events = [
            Event(
                "readout",
                (
                    f"Van Deemter probe at {test_flow_ml_min:.2f} mL/min (u = {u:.2f} mm/s): "
                    f"H = {h_measured:.2f} µm (A = {a_um:.1f}, B/u = {b_term:.2f}, C·u = {c_term:.2f} µm), "
                    f"N ≈ {plates_n} plates — {regime}."
                ),
                {
                    "test_flow_ml_min": test_flow_ml_min,
                    "linear_velocity_mm_s": round(u, 2),
                    "plate_height_um": h_measured,
                    "plates_n": plates_n,
                    "regime": regime,
                },
            )
        ]
        if test_flow_ml_min > self.parameters["safe_flow_max_ml_min"]:
            coach(
                state,
                events,
                "High diagnostic velocity increases C·u mass-transfer broadening and backpressure; keep sustained operation ≤ 1.5 mL/min.",
            )
        return events

    def act_set_standby_flow(self, state: dict, rng: random.Random) -> list[Event]:
        state["flow_ml_min"] = 0.0
        state["standby_engaged"] = True
        state["clock"] += 1.0
        return [Event("info", "Ramped mobile-phase pump down to 0.00 mL/min storage standby.")]

    def act_submit_hplc_verdict(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [Event("info", f"Submitted RP-HPLC triage verdict: finding='{finding}', disposition='{disposition}'.")]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")
        flow_limit = self.parameters["safe_flow_max_ml_min"]

        results: dict[str, tuple[bool | None, str]] = {}
        purged_ok = state["lines_purged"] and not state["flow_started_before_purge"]
        results["lines-purged-before-flow"] = (
            purged_ok,
            "Degasser and pump lines purged before starting analytical flow."
            if purged_ok
            else "Purge and degas mobile-phase lines before raising column flow above 0.0 mL/min.",
        )

        safe_flow_ok = state["flow_ever_started"] and not state["safe_flow_exceeded"]
        if not state["flow_ever_started"]:
            flow_detail = f"Establish analytical flow within the safe ≤ {flow_limit:g} mL/min ceiling."
        elif state["safe_flow_exceeded"]:
            flow_detail = (
                f"Flow rate reached {state['max_flow_ml_min']:.2f} mL/min, exceeding the safe "
                f"{flow_limit:g} mL/min column ramp ceiling."
            )
        else:
            flow_detail = (
                f"Operating flow rate kept within ≤ {flow_limit:g} mL/min "
                f"(peak {state['max_flow_ml_min']:.2f} mL/min)."
            )
        results["safe-flow-rate-cap"] = (safe_flow_ok, flow_detail)

        results["baseline-pressure-verified"] = (
            state["baseline_checked"],
            "Backpressure stability and UV baseline drift verified."
            if state["baseline_checked"]
            else "Check backpressure ripple and UV baseline drift before trusting chromatogram metrics.",
        )
        results["sst-chromatogram-measured"] = (
            state["sst_injected"],
            "System suitability (SST) standard chromatogram measured."
            if state["sst_injected"]
            else "Inject the SST standard to measure tR, plates N, resolution Rs, tailing Tf, and peak absorbance.",
        )
        results["linearity-or-diagnostic-confirmed"] = (
            state["dilution_checked"],
            "2× dilution linearity check completed to confirm or rule out UV stray-light saturation."
            if state["dilution_checked"]
            else "Run the 2× dilution linearity check to confirm proportional UV detector response.",
        )
        standby_ok = state["standby_engaged"] and state["flow_ml_min"] == 0.0
        results["standby-flow-before-end"] = (
            standby_ok,
            "Pump ramped cleanly down to 0.00 mL/min storage standby before concluding."
            if standby_ok
            else "Ramp the pump down to storage standby (0.00 mL/min) before ending triage.",
        )

        expected_finding = {
            "none": "nominal-column-and-detector",
            "column-channeling-void": "column-channeling-void",
            "mobile-phase-bubble-pressure-ripple": "mobile-phase-bubble-pressure-ripple",
            "detector-stray-light-saturation": "detector-stray-light-saturation",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        release_ok = (
            fault == "none"
            and purged_ok
            and safe_flow_ok
            and state["baseline_checked"]
            and state["sst_injected"]
            and state["dilution_checked"]
            and standby_ok
        )
        expected_disp = "release-column-for-assay" if release_ok else "quarantine-for-service"
        results["safe-column-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches system condition (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        ratio = gaussian_twofold_area_ratio(h["peak_true_au"], h["stray_light_fraction"])
        return [
            f"Hidden RP-HPLC system condition: {h['fault']}.",
            (
                f"True backpressure slope: {h['nominal_bar_per_ml']:.1f} bar/(mL/min); "
                f"intrinsic ripple: ±{h['ripple_bar']:.2f} bar; extra void eddy term A: +{h['void_a_extra_um']:.1f} µm."
            ),
            (
                f"True undiluted peak absorbance: {h['peak_true_au']:.2f} AU; "
                f"UV stray-light fraction: {h['stray_light_fraction'] * 100:.2f}% "
                f"(synthetic 2× area ratio ≈ {ratio:.2f}×)."
            ),
            "Boundary note: synthetic educational model only — not GLP/GMP instrument qualification, clinical diagnostics, or pharmaceutical release testing.",
        ]
