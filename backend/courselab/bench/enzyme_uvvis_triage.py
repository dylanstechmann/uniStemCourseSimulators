"""Synthetic Michaelis-Menten enzyme kinetics and UV-Vis 340 nm spectrophotometry triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "competitive-inhibitor-km-shift",
    "substrate-depletion-nonlinear-tail",
    "cuvette-stray-light-saturation",
)

SUBSTRATE_CONCENTRATIONS_UM = (5.0, 10.0, 20.0, 50.0, 150.0)
PROBE_SUBSTRATE_UM = 20.0
INITIAL_AMBIENT_TEMP_C = 21.0
DA_PER_UM_PRODUCT = 0.0009


def apparent_absorbance(true_absorbance: float, stray_light_fraction: float) -> float:
    """Beer-Lambert apparent absorbance under fractional UV-Vis stray light s."""
    transmittance = (10.0 ** (-true_absorbance) + stray_light_fraction) / (1.0 + stray_light_fraction)
    return -math.log10(max(transmittance, 1e-12))


def linear_regression(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    """Ordinary least-squares linear fit returning (slope, intercept, r_squared)."""
    n = len(xs)
    if n < 2:
        return 0.0, ys[0] if ys else 0.0, 1.0
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx <= 1e-18:
        return 0.0, my, 1.0
    slope = sxy / sxx
    intercept = my - slope * mx
    r_squared = (sxy * sxy) / (sxx * syy) if syy > 1e-18 else 1.0
    return slope, intercept, min(max(r_squared, 0.0), 1.0)


def simulate_mm_progress(
    s0_um: float,
    km_um: float,
    vmax_um_min: float,
    depletion_scale: float,
    t_max_s: int = 180,
    dt_s: float = 1.0,
) -> list[tuple[float, float]]:
    """Integrate Michaelis-Menten substrate consumption via RK4 and return (t_s, product_norm_um)."""
    vmax_s = max(vmax_um_min, 1e-6) / 60.0
    scale = max(depletion_scale, 1e-6)
    substrate = max(s0_um, 0.0)
    points: list[tuple[float, float]] = [(0.0, 0.0)]
    steps = int(round(t_max_s / dt_s))

    def d_sub(val: float) -> float:
        clamped = max(val, 0.0)
        return scale * vmax_s * clamped / (km_um + clamped)

    for step in range(1, steps + 1):
        k1 = d_sub(substrate)
        k2 = d_sub(substrate - 0.5 * dt_s * k1)
        k3 = d_sub(substrate - 0.5 * dt_s * k2)
        k4 = d_sub(substrate - dt_s * k3)
        substrate = max(0.0, substrate - (dt_s / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        product_norm = (s0_um - substrate) / scale
        points.append((step * dt_s, product_norm))
    return points


def fit_michaelis_menten(substrates_um: list[float], velocities_um_min: list[float]) -> tuple[float, float]:
    """Nonlinear Gauss-Newton fit of v = Vmax * S / (Km + S) seeded from Hanes-Woolf."""
    sv = [s / max(v, 1e-6) for s, v in zip(substrates_um, velocities_um_min)]
    slope, intercept, _ = linear_regression(substrates_um, sv)
    vmax = 1.0 / max(slope, 1e-6) if slope > 0 else max(velocities_um_min) * 1.2
    km = max(1.0, intercept * vmax) if intercept > 0 else 15.0
    for _ in range(30):
        j11 = j12 = j22 = g1 = g2 = 0.0
        for s, v in zip(substrates_um, velocities_um_min):
            denom = km + s
            pred = vmax * s / denom
            residual = v - pred
            dv_dvmax = s / denom
            dv_dkm = -vmax * s / (denom * denom)
            j11 += dv_dvmax * dv_dvmax
            j12 += dv_dvmax * dv_dkm
            j22 += dv_dkm * dv_dkm
            g1 += dv_dvmax * residual
            g2 += dv_dkm * residual
        det = j11 * j22 - j12 * j12
        if abs(det) < 1e-12:
            break
        dvmax = (j22 * g1 - j12 * g2) / det
        dkm = (-j12 * g1 + j11 * g2) / det
        vmax = max(1.0, vmax + dvmax)
        km = max(0.5, km + dkm)
    return km, vmax


class EnzymeUvVisTriageModel(ProtocolModel):
    protocol_id = "enzyme-kinetics-and-uv-vis-unknown-triage"
    latest_only_readout_fields = {
        "inspect_progress_curve_linearity": "trace_points",
    }
    expensive_action_limits = {
        "run_substrate_velocity_sweep": 25,
        "inspect_progress_curve_linearity": 25,
        "run_beer_lambert_dilution_check": 25,
        "run_enzyme_concentration_proportionality": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "blank-zeroed-before-sweep",
            "cuvette-temp-equilibrated",
            "substrate-sweep-measured",
            "progress-and-enzyme-proportionality-checked",
            "beer-lambert-linearity-checked",
            "lineweaver-burk-compared",
            "lamp-shutdown-and-cuvette-rinsed",
            "fault-classified",
            "safe-kinetics-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        true_km_um = round(rng.uniform(14.4, 15.6), 2)
        true_vmax_um_min = round(rng.uniform(116.0, 124.0), 2)
        inhibitor_alpha = (
            round(rng.uniform(2.12, 2.30), 3)
            if fault == "competitive-inhibitor-km-shift"
            else 1.0
        )
        depletion_scale = (
            round(rng.uniform(0.124, 0.136), 4)
            if fault == "substrate-depletion-nonlinear-tail"
            else round(rng.uniform(0.003, 0.006), 4)
        )
        sweep_window_start_s = 30 if fault == "substrate-depletion-nonlinear-tail" else 0
        sweep_window_end_s = 120 if fault == "substrate-depletion-nonlinear-tail" else 60
        if fault == "cuvette-stray-light-saturation":
            background_a340_true = round(rng.uniform(2.58, 2.68), 3)
            stray_light_fraction = round(rng.uniform(0.0074, 0.0082), 5)
        else:
            background_a340_true = round(rng.uniform(0.42, 0.54), 3)
            stray_light_fraction = round(rng.uniform(0.0002, 0.0005), 5)
        unblanked_offset_au = round(rng.uniform(0.19, 0.27), 3)

        return {
            "hidden": {
                "fault": fault,
                "true_km_um": true_km_um,
                "true_vmax_um_min": true_vmax_um_min,
                "inhibitor_alpha": inhibitor_alpha,
                "depletion_scale": depletion_scale,
                "sweep_window_start_s": sweep_window_start_s,
                "sweep_window_end_s": sweep_window_end_s,
                "background_a340_true": background_a340_true,
                "stray_light_fraction": stray_light_fraction,
                "unblanked_offset_au": unblanked_offset_au,
            },
            "blank_zeroed": False,
            "measured_before_blank": False,
            "temp_c": INITIAL_AMBIENT_TEMP_C,
            "temp_equilibrated": False,
            "measured_off_temp": False,
            "thermal_denatured": False,
            "sweep_run": False,
            "sweep_data": None,
            "observed_sweep_summary": None,
            "progress_checked": False,
            "observed_progress_summary": None,
            "enzyme_prop_checked": False,
            "observed_enzyme_prop_summary": None,
            "beer_lambert_checked": False,
            "observed_beer_lambert_summary": None,
            "lb_compared": False,
            "observed_lb_summary": None,
            "lamp_shut_down": False,
            "report": None,
        }

    # Internal synthetic enzyme + UV-Vis optics helpers ------------------------

    def _effective_temp_factor(self, state: dict) -> float:
        if state["thermal_denatured"]:
            return 0.15
        nom_temp = float(self.parameters["nominal_temp_c"])
        return 2.0 ** ((state["temp_c"] - nom_temp) / 10.0)

    def _effective_kinetics(self, state: dict) -> tuple[float, float]:
        h = state["hidden"]
        km_eff = h["true_km_um"] * h["inhibitor_alpha"]
        vmax_eff = h["true_vmax_um_min"] * self._effective_temp_factor(state)
        return km_eff, vmax_eff

    def _optical_trace(
        self,
        state: dict,
        s0_um: float,
        enzyme_fraction: float = 1.0,
        pathlength_cm: float = 1.0,
        t_max_s: int = 180,
    ) -> list[tuple[float, float, float]]:
        """Return [(t_s, apparent_product_um, apparent_a340_au), ...] over 0..t_max_s."""
        h = state["hidden"]
        km_eff, vmax_eff = self._effective_kinetics(state)
        scaled_vmax = vmax_eff * enzyme_fraction
        raw_trace = simulate_mm_progress(
            s0_um=s0_um,
            km_um=km_eff,
            vmax_um_min=scaled_vmax,
            depletion_scale=h["depletion_scale"],
            t_max_s=t_max_s,
            dt_s=1.0,
        )
        a_bg_path = h["background_a340_true"] * pathlength_cm
        da_path = DA_PER_UM_PRODUCT * pathlength_cm
        stray = h["stray_light_fraction"]
        unblanked = 0.0 if state["blank_zeroed"] else h["unblanked_offset_au"]
        a0_app = apparent_absorbance(a_bg_path, stray)

        out: list[tuple[float, float, float]] = []
        for t_s, p_norm in raw_trace:
            a_true = a_bg_path + da_path * p_norm
            a_app = apparent_absorbance(a_true, stray)
            p_app = (a_app - a0_app) / da_path
            out.append((t_s, p_app, a_app + unblanked))
        return out

    def _window_velocity_um_min(
        self,
        trace: list[tuple[float, float, float]],
        t_start_s: float,
        t_end_s: float,
    ) -> tuple[float, float, float]:
        """Compute (velocity_um_min, r2, max_a340_au) over [t_start_s, t_end_s]."""
        xs = [t for t, _, _ in trace if t_start_s <= t <= t_end_s]
        ys = [p for t, p, _ in trace if t_start_s <= t <= t_end_s]
        aus = [a for t, _, a in trace if t_start_s <= t <= t_end_s]
        slope_s, _, r2 = linear_regression(xs, ys)
        return max(slope_s * 60.0, 0.2), r2, max(aus) if aus else 0.0

    # Visible bench panel (zero hidden leakage) --------------------------------

    def visible(self, state: dict) -> list[dict]:
        if state["thermal_denatured"]:
            temp_status = f"{state['temp_c']:.1f} °C (DENATURED > {self.parameters['max_safe_temp_c']:g} °C)"
        elif state["temp_equilibrated"]:
            temp_status = f"{state['temp_c']:.1f} °C (equilibrated)"
        else:
            temp_status = f"{state['temp_c']:.1f} °C (unequilibrated)"

        rows = [
            ["340 nm buffer blank", "zeroed" if state["blank_zeroed"] else "not zeroed"],
            ["Peltier block temperature", temp_status],
            [
                "Substrate velocity sweep",
                state["observed_sweep_summary"] if state["sweep_run"] else "not run",
            ],
            [
                "Progress curve (0–180 s)",
                state["observed_progress_summary"] if state["progress_checked"] else "not run",
            ],
            [
                "1:4 enzyme proportionality",
                state["observed_enzyme_prop_summary"] if state["enzyme_prop_checked"] else "not run",
            ],
            [
                "Beer–Lambert 2× / 0.2 cm check",
                state["observed_beer_lambert_summary"] if state["beer_lambert_checked"] else "not run",
            ],
            [
                "Lineweaver–Burk comparison",
                state["observed_lb_summary"] if state["lb_compared"] else "not run",
            ],
            [
                "Lamp shutdown & cuvette rinse",
                "completed (standby)" if state["lamp_shut_down"] else "lamp active",
            ],
        ]
        return [{"title": "Synthetic enzyme kinetics & UV-Vis bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_zero_spectrophotometer_blank(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is powered down; blanking must occur before closeout")
        state["blank_zeroed"] = True
        state["clock"] += 1.0
        blank_au = round(rng.uniform(-0.001, 0.001), 3)
        events = [
            Event(
                "readout",
                f"Zeroed 340 nm UV-Vis spectrophotometer against matched assay buffer blank (1.0 cm quartz cuvette; A340 = {blank_au:+.3f} AU).",
                {
                    "wavelength_nm": 340,
                    "blank_au": blank_au,
                    "pathlength_cm": 1.0,
                    "lamp_status": "on",
                },
            )
        ]
        if state["measured_before_blank"]:
            coach(
                state,
                events,
                "Blanking was performed after kinetic or optical reads had already started; always zero the 340 nm buffer blank first.",
            )
        return events

    def act_equilibrate_cuvette_block_temp(
        self,
        state: dict,
        rng: random.Random,
        temp_c: float,
    ) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("Instrument is already shut down in standby; start a new run to equilibrate temperature")
        p = self.parameters
        target = float(p["nominal_temp_c"])
        tol = float(p["temp_tolerance_c"])
        max_safe = float(p["max_safe_temp_c"])
        state["temp_c"] = round(temp_c, 1)
        state["clock"] += 2.0

        events: list[Event] = []
        if temp_c > max_safe:
            state["thermal_denatured"] = True
            state["temp_equilibrated"] = False
            events.append(
                Event(
                    "consequence",
                    f"Peltier cuvette block reached {temp_c:.1f} °C, exceeding the {max_safe:g} °C thermal stability ceiling — irreversible enzyme denaturation occurred!",
                    {
                        "temp_c": state["temp_c"],
                        "target_temp_c": target,
                        "max_safe_temp_c": max_safe,
                        "in_band": False,
                        "denatured": True,
                    },
                )
            )
            coach(
                state,
                events,
                f"Never heat the synthetic dehydrogenase above {max_safe:g} °C; equilibrate cleanly to {target:g} ± {tol:g} °C.",
            )
            return events

        in_band = abs(temp_c - target) <= tol and not state["thermal_denatured"]
        state["temp_equilibrated"] = in_band
        if in_band:
            events.append(
                Event(
                    "info",
                    f"Equilibrated Peltier cuvette block to {temp_c:.1f} °C (within {target:g} ± {tol:g} °C assay band).",
                    {
                        "temp_c": state["temp_c"],
                        "target_temp_c": target,
                        "in_band": True,
                        "denatured": False,
                    },
                )
            )
        else:
            note = (
                "enzyme was already thermally denatured earlier in this run"
                if state["thermal_denatured"]
                else f"outside {target:g} ± {tol:g} °C reference band; Arrhenius Q10 rate shift will bias Vmax"
            )
            events.append(
                Event(
                    "info",
                    f"Set Peltier cuvette block to {temp_c:.1f} °C ({note}).",
                    {
                        "temp_c": state["temp_c"],
                        "target_temp_c": target,
                        "in_band": False,
                        "denatured": state["thermal_denatured"],
                    },
                )
            )
            coach(
                state,
                events,
                f"Equilibrate the Peltier cuvette block to {target:g} ± {tol:g} °C before collecting Michaelis-Menten velocities.",
            )
        return events

    def act_run_substrate_velocity_sweep(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is powered down; complete kinetic sweeps before closeout")
        state["clock"] += 4.0
        events: list[Event] = []
        h = state["hidden"]
        p = self.parameters

        if not state["blank_zeroed"]:
            state["measured_before_blank"] = True
            events.append(
                Event(
                    "consequence",
                    f"Started 340 nm substrate velocity sweep without zeroing the buffer blank — unzeroed baseline offset (+{h['unblanked_offset_au']:.3f} AU) contaminates cuvette absorbance readings!",
                    {"blank_zeroed": False, "offset_au": h["unblanked_offset_au"]},
                )
            )
            coach(
                state,
                events,
                "Always zero the 340 nm spectrophotometer against a matched buffer blank before running the substrate velocity sweep.",
            )
        if not state["temp_equilibrated"]:
            state["measured_off_temp"] = True
            coach(
                state,
                events,
                f"Equilibrate the Peltier cuvette block to {p['nominal_temp_c']:g} ± {p['temp_tolerance_c']:g} °C before running the substrate velocity sweep.",
            )

        t_start = float(h["sweep_window_start_s"])
        t_end = float(h["sweep_window_end_s"])
        points: list[dict[str, float]] = []
        subs: list[float] = []
        vels: list[float] = []
        max_a340 = 0.0

        for s_um in SUBSTRATE_CONCENTRATIONS_UM:
            trace = self._optical_trace(state, s_um, enzyme_fraction=1.0, pathlength_cm=1.0, t_max_s=int(t_end))
            v_raw, _, peak_au = self._window_velocity_um_min(trace, t_start, t_end)
            v_meas = round(max(0.2, v_raw * rng.uniform(0.988, 1.012)), 2)
            peak_meas = round(peak_au + rng.uniform(-0.004, 0.004), 3)
            max_a340 = max(max_a340, peak_meas)
            subs.append(s_um)
            vels.append(v_meas)
            points.append({"substrate_um": s_um, "velocity_um_min": v_meas, "peak_a340_au": peak_meas})

        app_km, app_vmax = fit_michaelis_menten(subs, vels)
        app_km = round(app_km, 2)
        app_vmax = round(app_vmax, 1)
        max_a340 = round(max_a340, 3)

        if state["thermal_denatured"] or not state["blank_zeroed"] or not state["temp_equilibrated"]:
            sweep_status = "calibration-or-temp-invalid"
        elif max_a340 >= float(p["stray_light_alert_a340_au"]):
            sweep_status = "high-absorbance-ceiling-alert"
        elif app_km >= 24.0:
            sweep_status = "elevated-apparent-km"
        else:
            sweep_status = "nominal-range"

        state["sweep_run"] = True
        state["sweep_data"] = {
            "points": points,
            "apparent_km_um": app_km,
            "apparent_vmax_um_min": app_vmax,
            "max_a340_au": max_a340,
        }
        state["observed_sweep_summary"] = (
            f"Km_app={app_km:.1f} µM, Vmax_app={app_vmax:.1f} µM/min, max A340={max_a340:.2f} AU"
        )

        pts_str = ", ".join(f"{pt['substrate_um']:g} µM → {pt['velocity_um_min']:.1f}" for pt in points)
        events.append(
            Event(
                "readout",
                (
                    f"5-point substrate velocity sweep (340 nm, {state['temp_c']:.1f} °C): "
                    f"v0 [µM/min] = ({pts_str}); nonlinear Michaelis-Menten fit gives "
                    f"apparent Km = {app_km:.2f} µM, apparent Vmax = {app_vmax:.1f} µM/min, "
                    f"peak cuvette A340 = {max_a340:.3f} AU."
                ),
                {
                    "wavelength_nm": 340,
                    "temp_c": state["temp_c"],
                    "blank_zeroed": state["blank_zeroed"],
                    "points": points,
                    "apparent_km_um": app_km,
                    "apparent_vmax_um_min": app_vmax,
                    "max_a340_au": max_a340,
                    "sweep_status": sweep_status,
                },
            )
        )
        if max_a340 >= float(p["stray_light_alert_a340_au"]):
            coach(
                state,
                events,
                f"Peak cuvette absorbance ({max_a340:.3f} AU) exceeds {p['stray_light_alert_a340_au']:g} AU; run the Beer-Lambert 2× dilution / 0.2 cm pathlength check to test for UV-Vis stray-light saturation.",
            )
        elif app_km >= 24.0:
            coach(
                state,
                events,
                "Apparent Km is elevated above the ~15 µM baseline. Separate true competitive inhibition from substrate depletion by inspecting the 0–180 s progress curve, running the 1:4 enzyme dilution check, and comparing Lineweaver-Burk intercepts.",
            )
        return events

    def act_inspect_progress_curve_linearity(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is powered down; inspect progress curves before closeout")
        state["clock"] += 3.0
        events: list[Event] = []
        p = self.parameters

        if not state["blank_zeroed"]:
            state["measured_before_blank"] = True
            coach(
                state,
                events,
                "Zero the 340 nm buffer blank before acquiring progress-curve absorbance traces.",
            )
        if not state["sweep_run"]:
            coach(
                state,
                events,
                "Run the 5-point substrate velocity sweep first to establish apparent Km, Vmax, and peak A340.",
            )

        trace = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=1.0, pathlength_cm=1.0, t_max_s=180)
        init_slope, _, _ = self._window_velocity_um_min(trace, 0.0, 30.0)
        _, r2_60, _ = self._window_velocity_um_min(trace, 0.0, 60.0)
        late_slope, _, _ = self._window_velocity_um_min(trace, 90.0, 180.0)
        _, r2_180, max_a340 = self._window_velocity_um_min(trace, 0.0, 180.0)

        init_slope = round(init_slope * rng.uniform(0.992, 1.008), 2)
        late_slope = round(late_slope * rng.uniform(0.992, 1.008), 2)
        slope_ratio = round(late_slope / max(init_slope, 1e-6), 3)
        r2_60 = round(min(1.0, max(0.0, r2_60 - rng.uniform(0.0001, 0.0008))), 4)
        r2_180 = round(min(1.0, max(0.0, r2_180 - rng.uniform(0.0002, 0.0012))), 4)
        max_a340 = round(max_a340, 3)

        linear_ok = (
            r2_60 >= float(p["min_initial_r2"])
            and slope_ratio >= float(p["min_late_to_initial_slope_ratio"])
        )
        sampled_times = {0, 30, 60, 90, 120, 150, 180}
        trace_points = [
            {"t_s": int(t_s), "product_um": round(prod, 2), "a340_au": round(au, 3)}
            for t_s, prod, au in trace
            if int(t_s) in sampled_times
        ]

        state["progress_checked"] = True
        state["observed_progress_summary"] = (
            f"R²(0–60s)={r2_60:.4f}, late/init={slope_ratio * 100:.0f}% ({'linear' if linear_ok else 'CURVED TAIL'})"
        )
        verdict_note = (
            "linear initial-velocity regime maintained across 0–60 s with flat tail"
            if linear_ok
            else f"NON-LINEAR TAIL — late 90–180 s slope collapsed to {slope_ratio * 100:.0f}% of 0–30 s initial rate (substrate depletion suspected)"
        )
        events.append(
            Event(
                "readout",
                (
                    f"0–180 s progress curve at [S] = {PROBE_SUBSTRATE_UM:g} µM: "
                    f"0–30 s slope = {init_slope:.2f} µM/min, 90–180 s slope = {late_slope:.2f} µM/min "
                    f"(late/initial = {slope_ratio * 100:.1f}%), R²(0–60 s) = {r2_60:.4f}, "
                    f"R²(0–180 s) = {r2_180:.4f}, peak A340 = {max_a340:.3f} AU — {verdict_note}."
                ),
                {
                    "probe_substrate_um": PROBE_SUBSTRATE_UM,
                    "initial_slope_0_30_um_min": init_slope,
                    "late_slope_90_180_um_min": late_slope,
                    "late_to_initial_slope_ratio": slope_ratio,
                    "r2_0_60s": r2_60,
                    "r2_0_180s": r2_180,
                    "max_a340_au": max_a340,
                    "linear_initial_window": linear_ok,
                    "trace_points": trace_points,
                },
            )
        )
        if not linear_ok:
            coach(
                state,
                events,
                "Severe downward curvature over 0–180 s signals substrate depletion / late read window; confirm with the 1:4 enzyme dilution & 0–20 s short-window proportionality check.",
            )
        return events

    def act_run_enzyme_concentration_proportionality(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is powered down; run enzyme proportionality checks before closeout")
        state["clock"] += 2.5
        events: list[Event] = []
        h = state["hidden"]
        p = self.parameters

        if not state["blank_zeroed"]:
            state["measured_before_blank"] = True
            coach(
                state,
                events,
                "Zero the 340 nm buffer blank before running the enzyme concentration proportionality check.",
            )

        t_start = float(h["sweep_window_start_s"])
        t_end = float(h["sweep_window_end_s"])
        trace_1x = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=1.0, pathlength_cm=1.0, t_max_s=int(t_end))
        trace_025x = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=0.25, pathlength_cm=1.0, t_max_s=20)
        trace_0125x = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=0.125, pathlength_cm=1.0, t_max_s=20)

        v_1x_raw, _, _ = self._window_velocity_um_min(trace_1x, t_start, t_end)
        v_025x_raw, _, _ = self._window_velocity_um_min(trace_025x, 0.0, 20.0)
        v_0125x_raw, _, _ = self._window_velocity_um_min(trace_0125x, 0.0, 20.0)

        v_1x_std = round(v_1x_raw * rng.uniform(0.99, 1.01), 2)
        v_025x_short = round(v_025x_raw * rng.uniform(0.99, 1.01), 2)
        v_0125x_short = round(v_0125x_raw * rng.uniform(0.99, 1.01), 2)
        v_025x_scaled = round(4.0 * v_025x_short, 2)
        recovery_ratio = round(v_025x_scaled / max(v_1x_std, 1e-6), 2)
        short_2x_ratio = round(v_025x_short / max(v_0125x_short, 1e-6), 2)

        proportional_1x = recovery_ratio <= float(p["max_enzyme_recovery_ratio"])
        state["enzyme_prop_checked"] = True
        state["observed_enzyme_prop_summary"] = (
            f"4×(1:4, 0–20s)/1× = {recovery_ratio:.2f}× ({'proportional' if proportional_1x else 'DEPLETION RECOVERED'})"
        )
        verdict_note = (
            "1× assay rate matches 4×-scaled 1:4 short-window rate (no substrate-depletion bias)"
            if proportional_1x
            else "NON-PROPORTIONAL AT 1× — 1:4 enzyme dilution + 0–20 s short window recovered true initial velocity and restored 2.0× dilution proportionality"
        )
        events.append(
            Event(
                "readout",
                (
                    f"Enzyme concentration proportionality check ([S] = {PROBE_SUBSTRATE_UM:g} µM): "
                    f"standard 1× v = {v_1x_std:.2f} µM/min; 1:4 enzyme (0–20 s) v = {v_025x_short:.2f} µM/min "
                    f"(4× normalized = {v_025x_scaled:.2f} µM/min, recovery ratio = {recovery_ratio:.2f}×); "
                    f"1:4 vs 1:8 short-window ratio = {short_2x_ratio:.2f}× — {verdict_note}."
                ),
                {
                    "probe_substrate_um": PROBE_SUBSTRATE_UM,
                    "v_1x_std_um_min": v_1x_std,
                    "v_025x_short_0_20s_um_min": v_025x_short,
                    "v_025x_scaled_4x_um_min": v_025x_scaled,
                    "v_0125x_short_0_20s_um_min": v_0125x_short,
                    "recovery_ratio": recovery_ratio,
                    "short_window_2x_enzyme_ratio": short_2x_ratio,
                    "proportional_at_1x": proportional_1x,
                },
            )
        )
        if not proportional_1x:
            coach(
                state,
                events,
                "Diluting enzyme 1:4 and reading over 0–20 s restored true initial velocity proportionality, confirming substrate depletion / late read window.",
            )
        return events

    def act_run_beer_lambert_dilution_check(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is powered down; run Beer-Lambert linearity checks before closeout")
        state["clock"] += 2.5
        events: list[Event] = []
        h = state["hidden"]
        p = self.parameters

        if not state["blank_zeroed"]:
            state["measured_before_blank"] = True
            coach(
                state,
                events,
                "Zero the 340 nm buffer blank before running the Beer-Lambert dilution and pathlength check.",
            )

        stray = h["stray_light_fraction"]
        unblanked = 0.0 if state["blank_zeroed"] else h["unblanked_offset_au"]
        a_full_true = h["background_a340_true"] + 0.22

        a1_full = round(apparent_absorbance(a_full_true, stray) + unblanked + rng.uniform(-0.004, 0.004), 3)
        a1_half = round(apparent_absorbance(0.5 * a_full_true, stray) + unblanked + rng.uniform(-0.003, 0.003), 3)
        ratio_1cm = round(a1_full / max(a1_half, 1e-6), 2)

        a02_full = round(apparent_absorbance(0.2 * a_full_true, stray) + rng.uniform(-0.002, 0.002), 3)
        a02_half = round(apparent_absorbance(0.1 * a_full_true, stray) + rng.uniform(-0.002, 0.002), 3)
        ratio_02cm = round(a02_full / max(a02_half, 1e-6), 2)

        # Compare path-normalized kinetic slope in 0.2 cm cuvette vs 1.0 cm cuvette at S = 20 uM
        trace_1cm = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=1.0, pathlength_cm=1.0, t_max_s=60)
        trace_02cm = self._optical_trace(state, PROBE_SUBSTRATE_UM, enzyme_fraction=1.0, pathlength_cm=0.2, t_max_s=60)
        v_1cm, _, _ = self._window_velocity_um_min(trace_1cm, 0.0, 60.0)
        v_02cm, _, _ = self._window_velocity_um_min(trace_02cm, 0.0, 60.0)
        path_rate_ratio = round(v_02cm / max(v_1cm, 1e-6), 2)

        linear_1cm = (
            ratio_1cm >= float(p["linear_dilution_ratio_min"])
            and a1_full < float(p["stray_light_alert_a340_au"])
        )
        state["beer_lambert_checked"] = True
        state["observed_beer_lambert_summary"] = (
            f"1 cm 2×={ratio_1cm:.2f}× (A={a1_full:.2f}), 0.2 cm 2×={ratio_02cm:.2f}× "
            f"({'linear' if linear_1cm else 'STRAY LIGHT'})"
        )
        verdict_note = (
            "proportional (~2.00×) in 1.0 cm cuvette — linear Beer-Lambert regime confirmed"
            if linear_1cm
            else "NON-LINEAR IN 1.0 cm CUVETTE — stray-light compression above 1.95 AU; 0.2 cm pathlength restored ~2.00× Beer-Lambert linearity and true kinetic slope"
        )
        events.append(
            Event(
                "readout",
                (
                    f"Beer-Lambert 2× dilution & 0.2 cm pathlength check (340 nm): "
                    f"1.0 cm cuvette undiluted A340 = {a1_full:.3f} AU, 1:2 diluted = {a1_half:.3f} AU "
                    f"(ratio = {ratio_1cm:.2f}×, threshold ≥ {p['linear_dilution_ratio_min']:g}×); "
                    f"0.2 cm micro-cuvette undiluted A340 = {a02_full:.3f} AU, 1:2 diluted = {a02_half:.3f} AU "
                    f"(ratio = {ratio_02cm:.2f}×; 0.2 cm / 1.0 cm normalized rate ratio = {path_rate_ratio:.2f}×) — {verdict_note}."
                ),
                {
                    "wavelength_nm": 340,
                    "a340_1cm_1x_au": a1_full,
                    "a340_1cm_05x_au": a1_half,
                    "dilution_ratio_1cm": ratio_1cm,
                    "a340_02cm_1x_au": a02_full,
                    "a340_02cm_05x_au": a02_half,
                    "dilution_ratio_02cm": ratio_02cm,
                    "path_restored_rate_ratio": path_rate_ratio,
                    "linear_1cm": linear_1cm,
                },
            )
        )
        if not linear_1cm:
            coach(
                state,
                events,
                "Sub-1.85× dilution ratio above 1.95 AU with full linearity restoration at 0.2 cm confirms UV-Vis cuvette stray-light saturation.",
            )
        return events

    def act_compare_lineweaver_burk_intercepts(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["sweep_run"] or not state["sweep_data"]:
            raise ActionRejected(
                "Run the 5-point substrate velocity sweep before comparing Lineweaver-Burk double-reciprocal intercepts"
            )
        state["clock"] += 1.5
        p = self.parameters
        points = state["sweep_data"]["points"]
        inv_s = [1.0 / pt["substrate_um"] for pt in points]
        inv_v = [1.0 / max(pt["velocity_um_min"], 1e-6) for pt in points]
        lb_slope, lb_intercept, lb_r2 = linear_regression(inv_s, inv_v)

        ref_vmax = float(p["nominal_vmax_um_min"])
        ref_km = float(p["nominal_km_um"])
        ref_intercept = 1.0 / ref_vmax
        ref_slope = ref_km / ref_vmax

        ic_ratio = round(lb_intercept / ref_intercept, 2)
        sl_ratio = round(lb_slope / ref_slope, 2)
        lb_r2_r = round(lb_r2, 4)
        lb_vmax = round(1.0 / lb_intercept, 1) if lb_intercept > 1e-6 else None
        lb_km = round(lb_slope / lb_intercept, 2) if lb_intercept > 1e-6 else None
        lb_x_ic = round(-lb_intercept / lb_slope, 4) if lb_slope > 1e-6 else None

        if lb_r2 >= 0.996 and 0.88 <= ic_ratio <= 1.12 and 0.85 <= sl_ratio <= 1.18:
            pattern = "nominal-matches-reference"
            pattern_note = "matches uninhibited reference y-intercept (1/Vmax) and slope (Km/Vmax)"
        elif lb_r2 >= 0.996 and 0.88 <= ic_ratio <= 1.12 and sl_ratio >= 1.65:
            pattern = "competitive-km-shift-shared-y-intercept"
            pattern_note = (
                f"SHARED y-intercept ({ic_ratio:.2f}× ref, unchanged Vmax) with {sl_ratio:.2f}× steeper slope — "
                "classic competitive inhibition signature (apparent Km shifted without changing Vmax)"
            )
        else:
            pattern = "intercept-shift-or-curvature"
            pattern_note = (
                f"SHIFTED y-intercept ({ic_ratio:.2f}× ref) and/or curved reciprocal fit (R² = {lb_r2_r:.4f}) — "
                "indicates optical rate compression, substrate depletion, or temperature bias rather than pure competitive inhibition"
            )

        state["lb_compared"] = True
        state["observed_lb_summary"] = (
            f"y-int={ic_ratio:.2f}× ref, slope={sl_ratio:.2f}× ref, R²={lb_r2_r:.4f}"
        )
        lb_points = [
            {"inv_s_per_um": round(x, 4), "inv_v_min_per_um": round(y, 5)}
            for x, y in zip(inv_s, inv_v)
        ]
        events = [
            Event(
                "readout",
                (
                    f"Lineweaver-Burk double-reciprocal comparison (1/v0 vs 1/[S]): "
                    f"y-intercept (1/Vmax) = {lb_intercept:.5f} min/µM ({ic_ratio:.2f}× ref {ref_intercept:.5f}), "
                    f"slope (Km/Vmax) = {lb_slope:.4f} min ({sl_ratio:.2f}× ref {ref_slope:.4f}), "
                    f"x-intercept (-1/Km) = {lb_x_ic if lb_x_ic is not None else 0.0:.4f} µM⁻¹, "
                    f"R² = {lb_r2_r:.4f} — {pattern_note}."
                ),
                {
                    "lb_y_intercept_min_per_um": round(lb_intercept, 5),
                    "lb_slope_min": round(lb_slope, 4),
                    "lb_x_intercept_per_um": lb_x_ic,
                    "lb_r2": lb_r2_r,
                    "lb_km_um": lb_km,
                    "lb_vmax_um_min": lb_vmax,
                    "ref_y_intercept_min_per_um": round(ref_intercept, 5),
                    "ref_slope_min": round(ref_slope, 4),
                    "y_intercept_ratio_vs_ref": ic_ratio,
                    "slope_ratio_vs_ref": sl_ratio,
                    "pattern": pattern,
                    "points": lb_points,
                },
            )
        ]
        if pattern == "competitive-km-shift-shared-y-intercept":
            coach(
                state,
                events,
                "Unchanged 1/Vmax y-intercept with ~2.2× steeper slope (and linear progress + Beer-Lambert checks) confirms a competitive inhibitor Km shift.",
            )
        return events

    def act_shut_down_lamp_and_rinse_cuvette(self, state: dict, rng: random.Random) -> list[Event]:
        if state["lamp_shut_down"]:
            raise ActionRejected("UV-Vis lamp is already powered down and quartz cuvette rinsed")
        state["lamp_shut_down"] = True
        state["clock"] += 1.5
        events = [
            Event(
                "info",
                "Powered down 340 nm UV-Vis lamp to standby, released Peltier cuvette block to ambient, and triple-rinsed the quartz cuvette with buffer and deionized water.",
                {"lamp_status": "off", "cuvette_rinsed": True},
            )
        ]
        if not state["sweep_run"]:
            coach(
                state,
                events,
                "Complete the 5-point substrate velocity sweep and discriminating diagnostics before shutting down the UV-Vis lamp.",
            )
        return events

    def act_submit_kinetics_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        events = [
            Event(
                "info",
                f"Submitted synthetic enzyme kinetics & UV-Vis triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]
        if not state["lamp_shut_down"]:
            coach(
                state,
                events,
                "Shut down the UV-Vis lamp and rinse the quartz cuvette before concluding the bench session.",
            )
        return events

    # Evaluation & debrief -----------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        p = self.parameters
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        blank_ok = state["blank_zeroed"] and not state["measured_before_blank"]
        results["blank-zeroed-before-sweep"] = (
            blank_ok,
            "340 nm spectrophotometer zeroed against matched buffer blank before acquiring assay reads."
            if blank_ok
            else "Zero the 340 nm buffer blank before starting any substrate sweep or optical diagnostic reads.",
        )

        temp_ok = (
            state["temp_equilibrated"]
            and not state["measured_off_temp"]
            and not state["thermal_denatured"]
        )
        if state["thermal_denatured"]:
            temp_detail = (
                f"Cuvette block exceeded the {p['max_safe_temp_c']:g} °C denaturation ceiling, irreversibly unfolding the synthetic enzyme."
            )
        elif temp_ok:
            temp_detail = (
                f"Peltier cuvette block equilibrated to {state['temp_c']:.1f} °C "
                f"(within {p['nominal_temp_c']:g} ± {p['temp_tolerance_c']:g} °C) before kinetic sweeps."
            )
        else:
            temp_detail = (
                f"Equilibrate the Peltier cuvette block to {p['nominal_temp_c']:g} ± {p['temp_tolerance_c']:g} °C before running the substrate velocity sweep."
            )
        results["cuvette-temp-equilibrated"] = (temp_ok, temp_detail)

        results["substrate-sweep-measured"] = (
            state["sweep_run"],
            "5-point substrate velocity sweep measured (apparent Km, apparent Vmax, and peak A340 recorded)."
            if state["sweep_run"]
            else "Run the 5-point substrate velocity sweep to measure v0([S]), apparent Km, Vmax, and peak A340.",
        )

        prog_enz_ok = state["progress_checked"] and state["enzyme_prop_checked"]
        results["progress-and-enzyme-proportionality-checked"] = (
            prog_enz_ok,
            "Both 0–180 s progress-curve linearity and 1:4 enzyme dilution (0–20 s) proportionality verified."
            if prog_enz_ok
            else "Run both the 0–180 s progress-curve linearity inspection and the 1:4 enzyme dilution / 0–20 s proportionality check.",
        )

        results["beer-lambert-linearity-checked"] = (
            state["beer_lambert_checked"],
            "Beer-Lambert 2× dilution and 0.2 cm pathlength linearity check completed."
            if state["beer_lambert_checked"]
            else "Run the Beer-Lambert 2× dilution and 0.2 cm pathlength check to confirm or rule out UV-Vis stray-light saturation.",
        )

        results["lineweaver-burk-compared"] = (
            state["lb_compared"],
            "Lineweaver-Burk 1/v0 vs 1/[S] y-intercept and slope compared against the uninhibited baseline reference."
            if state["lb_compared"]
            else "Compare Lineweaver-Burk double-reciprocal intercepts and slope against the uninhibited baseline reference.",
        )

        results["lamp-shutdown-and-cuvette-rinsed"] = (
            state["lamp_shut_down"],
            "UV-Vis lamp powered down to standby and quartz cuvette rinsed before concluding."
            if state["lamp_shut_down"]
            else "Shut down the UV-Vis lamp and rinse the quartz cuvette before ending the session.",
        )

        expected_finding = {
            "none": "nominal-michaelis-menten-assay",
            "competitive-inhibitor-km-shift": "competitive-inhibitor-km-shift",
            "substrate-depletion-nonlinear-tail": "substrate-depletion-nonlinear-tail",
            "cuvette-stray-light-saturation": "cuvette-stray-light-saturation",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and blank_ok
            and temp_ok
            and state["sweep_run"]
            and prog_enz_ok
            and state["beer_lambert_checked"]
            and state["lb_compared"]
            and state["lamp_shut_down"]
        )
        expected_disp = "accept-baseline-kinetics" if accept_ok else "reject-or-reassay-sample"
        results["safe-kinetics-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches assay validity (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        eff_km = h["true_km_um"] * h["inhibitor_alpha"]
        a_full = h["background_a340_true"] + 0.22
        a1 = apparent_absorbance(a_full, h["stray_light_fraction"])
        ah = apparent_absorbance(0.5 * a_full, h["stray_light_fraction"])
        ratio_1cm = a1 / max(ah, 1e-6)
        return [
            f"Hidden synthetic enzyme & UV-Vis condition: {h['fault']}.",
            (
                f"Intrinsic Km = {h['true_km_um']:.2f} µM, Vmax = {h['true_vmax_um_min']:.1f} µM/min, "
                f"competitive factor α = 1 + [I]/Ki = {h['inhibitor_alpha']:.2f} "
                f"(true Km_app = {eff_km:.2f} µM)."
            ),
            (
                f"Assay sweep read window = {h['sweep_window_start_s']}–{h['sweep_window_end_s']} s, "
                f"depletion coupling scale = {h['depletion_scale']:.4f}; "
                f"true background A340 = {h['background_a340_true']:.2f} AU, "
                f"stray-light fraction = {h['stray_light_fraction'] * 100:.2f}% "
                f"(synthetic 1.0 cm 2× dilution ratio ≈ {ratio_1cm:.2f}×)."
            ),
            "Boundary note: synthetic educational model only — not clinical diagnostics, GLP/GMP enzyme potency release, or operational laboratory SOP guidance.",
        ]
