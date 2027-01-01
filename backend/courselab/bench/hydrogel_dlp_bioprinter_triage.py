"""Synthetic hydrogel DLP bioprinter cure-depth, working-curve & nozzle shear triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "photoinitiator-overcure-channel-occlusion",
    "underexposed-delamination-low-ec",
    "high-viscosity-nozzle-shear-lysis",
    "oxygen-inhibition-surface-tack",
)

EXPECTED_FINDING = {
    "photoinitiator-overcure-channel-occlusion": "photoinitiator-overcure-channel-occlusion",
    "underexposed-delamination-low-ec": "underexposed-delamination-low-ec",
    "high-viscosity-nozzle-shear-lysis": "high-viscosity-nozzle-shear-lysis",
    "oxygen-inhibition-surface-tack": "oxygen-inhibition-surface-tack",
}

EXPECTED_CORRECTIVE_ACTION = {
    "photoinitiator-overcure-channel-occlusion": (
        "add-uv-photoabsorber-tartrazine-and-recalibrate-dp-working-curve"
    ),
    "underexposed-delamination-low-ec": (
        "increase-layer-exposure-dose-above-ec-and-reverify-interlayer-adhesion"
    ),
    "high-viscosity-nozzle-shear-lysis": (
        "warm-bioink-or-widen-dispense-nozzle-to-keep-wall-shear-below-lysis-cap"
    ),
    "oxygen-inhibition-surface-tack": (
        "purge-vat-headspace-with-inert-nitrogen-or-apply-post-cure-barrier"
    ),
}

WORKING_CURVE_POINTS = 24
NOZZLE_RADIUS_M = 0.00013  # 25G dispense nozzle inner radius (0.13 mm)
SLICE_THICKNESS_UM = 100.0


def jacobs_cure_depth_um(dp_um: float, ec_mj_cm2: float, dose_mj_cm2: float) -> float:
    """Beer-Lambert Jacobs working curve C_d = D_p * ln(E / E_c) clamped at >= 0."""
    if dose_mj_cm2 <= ec_mj_cm2 or ec_mj_cm2 <= 0.0:
        return 0.0
    return dp_um * math.log(dose_mj_cm2 / ec_mj_cm2)


def poiseuille_wall_shear_pa(viscosity_pa_s: float, flow_ul_s: float) -> float:
    """Laminar cylindrical nozzle wall shear stress tau_w = 4 * eta * Q / (pi * R^3) in Pa."""
    q_m3_s = max(0.0, flow_ul_s) * 1e-9
    return (4.0 * max(0.0, viscosity_pa_s) * q_m3_s) / (math.pi * (NOZZLE_RADIUS_M**3))


class HydrogelDlpBioprinterTriageModel(ProtocolModel):
    protocol_id = "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage"
    latest_only_readout_fields = {
        "run_working_curve_cure_sweep": "working_curve_points",
    }
    expensive_action_limits = {
        "run_working_curve_cure_sweep": 25,
        "inspect_perfusable_channel_patency": 25,
        "measure_nozzle_shear_viability": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "uv-safety-and-scope-verified",
            "dlp-uv-irradiance-measured",
            "working-curve-cure-depth-swept",
            "perfusable-channel-patency-inspected",
            "nozzle-shear-viability-measured",
            "oxygen-inhibition-surface-audited",
            "bioprinter-uv-parked-safe",
            "bioprinter-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic acellular GelMA-surrogate DLP working-curve & shear baseline
        uv_irradiance_base = round(rng.uniform(11.6, 12.4), 2)
        uniformity_base_pct = round(rng.uniform(93.5, 97.8), 1)
        dp_base_um = round(rng.uniform(84.5, 89.0), 1)
        ec_base_mj_cm2 = round(rng.uniform(13.6, 14.9), 2)

        channel_patency_base_pct = round(rng.uniform(91.5, 97.2), 1)
        interlayer_adhesion_base_pct = round(rng.uniform(91.0, 96.8), 1)

        viscosity_base_pa_s = round(rng.uniform(0.0080, 0.0108), 4)
        viability_base_pct = round(rng.uniform(91.0, 96.4), 1)

        headspace_o2_base_pct = round(rng.uniform(0.35, 1.35), 2)
        surface_tack_base = round(rng.uniform(0.04, 0.11), 3)
        surface_cure_base_pct = round(rng.uniform(91.5, 97.2), 1)

        if fault == "photoinitiator-overcure-channel-occlusion":
            dp_base_um = round(rng.uniform(238.0, 276.0), 1)
            channel_patency_base_pct = round(rng.uniform(18.0, 41.0), 1)
        elif fault == "underexposed-delamination-low-ec":
            uv_irradiance_base = round(rng.uniform(4.5, 5.4), 2)
            ec_base_mj_cm2 = round(rng.uniform(18.2, 20.4), 2)
            interlayer_adhesion_base_pct = round(rng.uniform(35.0, 54.0), 1)
        elif fault == "high-viscosity-nozzle-shear-lysis":
            viscosity_base_pa_s = round(rng.uniform(0.056, 0.074), 4)
            viability_base_pct = round(rng.uniform(52.0, 67.5), 1)
        elif fault == "oxygen-inhibition-surface-tack":
            headspace_o2_base_pct = round(rng.uniform(15.8, 20.3), 2)
            surface_tack_base = round(rng.uniform(0.58, 0.83), 3)
            surface_cure_base_pct = round(rng.uniform(46.0, 63.5), 1)

        return {
            "hidden": {
                "fault": fault,
                "uv_irradiance_base": uv_irradiance_base,
                "uniformity_base_pct": uniformity_base_pct,
                "dp_base_um": dp_base_um,
                "ec_base_mj_cm2": ec_base_mj_cm2,
                "channel_patency_base_pct": channel_patency_base_pct,
                "interlayer_adhesion_base_pct": interlayer_adhesion_base_pct,
                "viscosity_base_pa_s": viscosity_base_pa_s,
                "viability_base_pct": viability_base_pct,
                "headspace_o2_base_pct": headspace_o2_base_pct,
                "surface_tack_base": surface_tack_base,
                "surface_cure_base_pct": surface_cure_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "irradiance_checked": False,
            "irradiance_data": None,
            "working_curve_done": False,
            "working_curve_data": None,
            "patency_done": False,
            "patency_data": None,
            "shear_done": False,
            "shear_data": None,
            "oxygen_done": False,
            "oxygen_data": None,
            "report": None,
        }

    # Internal guards & curve builders -----------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify 405 nm UV eye-safety enclosure interlock, gloves, benign synthetic hydrogel surrogate, and non-operational scope before running DLP bioprinter diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "DLP bioprinter UV engine is disabled and stage is parked in safe standby; re-verify UV safety and scope before resuming diagnostics"
            )

    def _build_working_curve(
        self, dp_um: float, ec_mj_cm2: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point Beer-Lambert Jacobs working curve C_d(E) across 10–130 mJ/cm²."""
        points: list[dict[str, float]] = []
        for idx in range(WORKING_CURVE_POINTS):
            frac = idx / (WORKING_CURVE_POINTS - 1)
            dose = round(10.0 + frac * 120.0, 1)
            cd = round(min(480.0, jacobs_cure_depth_um(dp_um, ec_mj_cm2, dose)), 1)
            points.append({"dose_mj_cm2": dose, "cure_depth_um": cd})
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        irr_min = float(p["irradiance_min_mw_cm2"])
        irr_max = float(p["irradiance_max_mw_cm2"])
        cd_min = float(p["cure_depth_min_um"])
        cd_max = float(p["cure_depth_max_um"])
        pat_min = float(p["patency_min_pct"])
        adh_min = float(p["adhesion_min_pct"])
        shear_lim = float(p["wall_shear_limit_pa"])
        viab_min = float(p["viability_min_pct"])
        tack_lim = float(p["surface_tack_limit"])
        cure_min = float(p["surface_cure_min_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (405 nm UV LED OFF, Z-stage raised, enclosure lid latched)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (405 nm UV interlock, gloves, synthetic GelMA surrogate, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (405 nm UV safety interlock & non-operational scope pending)"

        if state["irradiance_data"]:
            ir = state["irradiance_data"]
            ir_flag = "LOW UV IRRADIANCE" if ir["irradiance_alert"] else "PASS"
            irr_str = (
                f"{ir['uv_irradiance_mw_cm2']:.2f} mW/cm² ({irr_min:.1f}–{irr_max:.1f}), "
                f"uniformity = {ir['uniformity_pct']:.1f}% ({ir_flag})"
            )
        else:
            irr_str = "not measured"

        if state["working_curve_data"]:
            wc = state["working_curve_data"]
            flags = []
            if wc["exposure_valid"] and wc["overcure_alert"]:
                flags.append("PHOTOINITIATOR OVERCURE")
            elif wc["exposure_valid"] and wc["undercure_alert"]:
                flags.append("UNDEREXPOSED LOW E/Ec")
            elif wc["overcure_alert"] or wc["undercure_alert"]:
                flags.append("CURE SHIFT (OUT-OF-WINDOW)")
            if wc["over_exposure"]:
                flags.append("OVER-EXPOSURE")
            elif wc["under_exposure"]:
                flags.append("UNDER-EXPOSURE")
            wc_flag = ", ".join(flags) if flags else "PASS"
            wc_str = (
                f"{wc['layer_exposure_s']:.1f} s ({wc['delivered_dose_mj_cm2']:.1f} mJ/cm²): "
                f"Dp = {wc['dp_um']:.1f} µm, Ec = {wc['ec_mj_cm2']:.1f}, "
                f"Cd = {wc['cure_depth_um']:.1f} µm ({cd_min:.0f}–{cd_max:.0f}, {wc_flag})"
            )
        else:
            wc_str = "not swept"

        if state["patency_data"]:
            pt = state["patency_data"]
            pt_flags = []
            if pt["occlusion_alert"]:
                pt_flags.append("CHANNEL OCCLUSION")
            if pt["delamination_alert"]:
                pt_flags.append("LAYER DELAMINATION")
            pt_flag = ", ".join(pt_flags) if pt_flags else "PASS"
            pat_str = (
                f"patency = {pt['channel_patency_pct']:.1f}% (≥ {pat_min:.0f}%), "
                f"occlusion = {pt['channel_occlusion_pct']:.1f}%, "
                f"adhesion = {pt['interlayer_adhesion_pct']:.1f}% (≥ {adh_min:.0f}%, {pt_flag})"
            )
        else:
            pat_str = "not inspected"

        if state["shear_data"]:
            sh = state["shear_data"]
            flags = []
            if sh["flow_valid"] and sh["shear_alert"]:
                flags.append("HIGH-VISCOSITY SHEAR LYSIS")
            elif sh["shear_alert"] or sh["under_flow"]:
                flags.append("SHEAR SHIFT (OUT-OF-WINDOW)")
            if sh["over_flow"]:
                flags.append("OVER-FLOW")
            elif sh["under_flow"]:
                flags.append("UNDER-FLOW")
            sh_flag = ", ".join(flags) if flags else "PASS"
            shear_str = (
                f"{sh['dispense_flow_ul_s']:.1f} µL/s: τw = {sh['wall_shear_pa']:.1f} Pa "
                f"(≤ {shear_lim:.0f} Pa), viability = {sh['viability_pct']:.1f}% (≥ {viab_min:.0f}%, {sh_flag})"
            )
        else:
            shear_str = "not measured"

        if state["oxygen_data"]:
            ox = state["oxygen_data"]
            flags = []
            if ox["purge_valid"] and ox["tack_alert"]:
                flags.append("OXYGEN INHIBITION TACK")
            elif ox["tack_alert"]:
                flags.append("TACK SHIFT (OUT-OF-WINDOW)")
            if ox["over_purge"]:
                flags.append("OVER-PURGE")
            elif ox["under_purge"]:
                flags.append("UNDER-PURGE")
            ox_flag = ", ".join(flags) if flags else "PASS"
            ox_str = (
                f"purge {ox['headspace_purge_l_min']:.1f} L/min: tack = {ox['surface_tack_index']:.3f} "
                f"(≤ {tack_lim:.2f}), top cure = {ox['surface_cure_pct']:.1f}% (≥ {cure_min:.0f}%, {ox_flag})"
            )
        else:
            ox_str = "not audited"

        panels = [
            {
                "title": "Synthetic hydrogel DLP bioprinter & shear bench",
                "rows": [
                    ["405 nm UV interlock & biofab scope", scope_str],
                    ["DLP 405 nm plane UV irradiance", irr_str],
                    ["Beer-Lambert working-curve cure depth", wc_str],
                    ["Perfusable 300 µm channel & adhesion", pat_str],
                    ["Bioink nozzle wall shear & viability", shear_str],
                    ["Headspace O₂ & surface tack audit", ox_str],
                ],
            }
        ]
        if state["irradiance_data"] or state["working_curve_data"] or state["shear_data"] or state["oxygen_data"]:
            rows = []
            if state["irradiance_data"]:
                ir = state["irradiance_data"]
                rows.append(
                    [
                        f"UV irradiance ({irr_min:.1f}–{irr_max:.1f} mW/cm²)",
                        f"{ir['uv_irradiance_mw_cm2']:.2f} mW/cm² · {ir['uniformity_pct']:.1f}% unif",
                    ]
                )
            if state["working_curve_data"]:
                wc = state["working_curve_data"]
                rows.append(
                    [
                        f"Cd ({cd_min:.0f}–{cd_max:.0f} µm) · Dp / Ec",
                        f"{wc['cure_depth_um']:.1f} µm · Dp {wc['dp_um']:.1f} · Ec {wc['ec_mj_cm2']:.1f}",
                    ]
                )
            if state["shear_data"]:
                sh = state["shear_data"]
                rows.append(
                    [
                        f"Wall shear (≤ {shear_lim:.0f} Pa) & viability (≥ {viab_min:.0f}%)",
                        f"{sh['wall_shear_pa']:.1f} Pa · {sh['viability_pct']:.1f}%",
                    ]
                )
            if state["oxygen_data"]:
                ox = state["oxygen_data"]
                rows.append(
                    [
                        f"Surface tack (≤ {tack_lim:.2f}) & O₂",
                        f"{ox['surface_tack_index']:.3f} · {ox['headspace_o2_pct']:.1f}% O₂",
                    ]
                )
            panels.append({"title": "Latest DLP bioprinter telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_uv_eye_safety_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "405 nm UV-blocking hood interlock, nitrile gloves, benign acellular synthetic hydrogel surrogate bioink, and non-operational educational scope verified "
                "(strictly a synthetic educational hydrogel photopolymerization & biofabrication model — non-operational, NOT clinical implantable tissue engineering, "
                "NOT GMP biomanufacturing, and NOT institutional UV/chemical safety certification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_measure_dlp_uv_irradiance(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        irr_min = float(p["irradiance_min_mw_cm2"])
        irr_max = float(p["irradiance_max_mw_cm2"])

        uv_irradiance_mw_cm2 = round(max(1.0, h["uv_irradiance_base"] + rng.uniform(-0.18, 0.18)), 2)
        uniformity_pct = round(max(70.0, min(99.5, h["uniformity_base_pct"] + rng.uniform(-0.6, 0.6))), 1)
        irradiance_alert = (uv_irradiance_mw_cm2 < irr_min) or (uv_irradiance_mw_cm2 > irr_max)
        irradiance_pass = not irradiance_alert

        state["irradiance_checked"] = True
        state["irradiance_data"] = {
            "uv_irradiance_mw_cm2": uv_irradiance_mw_cm2,
            "irradiance_min_mw_cm2": irr_min,
            "irradiance_max_mw_cm2": irr_max,
            "uniformity_pct": uniformity_pct,
            "irradiance_alert": irradiance_alert,
            "irradiance_pass": irradiance_pass,
        }
        state["clock"] += 1.0

        status = (
            f"LOW UV IRRADIANCE ALERT ({uv_irradiance_mw_cm2:.2f} mW/cm² < {irr_min:.1f} mW/cm² — risks underexposure below Ec!)"
            if irradiance_alert
            else f"PASS ({irr_min:.1f}–{irr_max:.1f} mW/cm², uniformity {uniformity_pct:.1f}%)"
        )
        events = [
            Event(
                "readout",
                f"405 nm DLP build-plane radiometer readout: irradiance = {uv_irradiance_mw_cm2:.2f} mW/cm², "
                f"field uniformity = {uniformity_pct:.1f}% — {status}.",
                dict(state["irradiance_data"]),
            )
        ]
        if irradiance_alert:
            coach(
                state,
                events,
                f"Build-plane UV irradiance ({uv_irradiance_mw_cm2:.2f} mW/cm²) dropped well below {irr_min:.1f} mW/cm² — sweep the Beer-Lambert working curve and channel adhesion to confirm underexposed delamination.",
            )
        return events

    def act_run_working_curve_cure_sweep(
        self, state: dict, rng: random.Random, layer_exposure_s: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["irradiance_checked"]:
            raise ActionRejected(
                "Measure 405 nm DLP build-plane UV irradiance before sweeping the Beer-Lambert working curve"
            )
        h = state["hidden"]
        p = self.parameters
        exp_min = float(p["exposure_min_s"])
        exp_max = float(p["exposure_max_s"])
        cd_min = float(p["cure_depth_min_um"])
        cd_max = float(p["cure_depth_max_um"])

        under_exposure = layer_exposure_s < exp_min
        over_exposure = layer_exposure_s > exp_max
        exposure_valid = not under_exposure and not over_exposure

        irr_val = float(state["irradiance_data"]["uv_irradiance_mw_cm2"])
        dp_um = round(max(40.0, h["dp_base_um"] + rng.uniform(-1.2, 1.2)), 1)
        ec_mj_cm2 = round(max(5.0, h["ec_base_mj_cm2"] + rng.uniform(-0.25, 0.25)), 2)

        delivered_dose_mj_cm2 = round(irr_val * layer_exposure_s, 1)
        raw_cd = jacobs_cure_depth_um(dp_um, ec_mj_cm2, delivered_dose_mj_cm2)
        cure_depth_um = round(max(0.0, raw_cd + rng.uniform(-1.5, 1.5)), 1)

        overcure_alert = cure_depth_um > cd_max
        undercure_alert = cure_depth_um < cd_min
        working_curve_points = self._build_working_curve(dp_um, ec_mj_cm2)

        state["working_curve_done"] = True
        state["working_curve_data"] = {
            "layer_exposure_s": round(layer_exposure_s, 1),
            "delivered_dose_mj_cm2": delivered_dose_mj_cm2,
            "dp_um": dp_um,
            "ec_mj_cm2": ec_mj_cm2,
            "cure_depth_um": cure_depth_um,
            "cure_depth_min_um": cd_min,
            "cure_depth_max_um": cd_max,
            "slice_thickness_um": SLICE_THICKNESS_UM,
            "overcure_alert": overcure_alert,
            "undercure_alert": undercure_alert,
            "under_exposure": under_exposure,
            "over_exposure": over_exposure,
            "exposure_valid": exposure_valid,
            "working_curve_pass": (
                exposure_valid and not overcure_alert and not undercure_alert
            ),
            "working_curve_points": working_curve_points,
        }
        state["clock"] += 1.5

        notes = []
        if under_exposure:
            notes.append(
                f"UNDER-EXPOSURE ({layer_exposure_s:.1f} s < {exp_min:.1f} s rated layer dwell)"
            )
        elif over_exposure:
            notes.append(
                f"OVER-EXPOSURE ({layer_exposure_s:.1f} s > {exp_max:.1f} s rated layer dwell)"
            )
        if overcure_alert:
            if exposure_valid:
                notes.append(
                    f"PHOTOINITIATOR OVERCURE (Cd = {cure_depth_um:.1f} µm > {cd_max:.0f} µm, Dp = {dp_um:.1f} µm!)"
                )
            else:
                notes.append(
                    f"APPARENT OVERCURE SHIFT (Cd = {cure_depth_um:.1f} µm due to out-of-window layer exposure)"
                )
        elif undercure_alert:
            if exposure_valid:
                notes.append(
                    f"UNDEREXPOSED LOW E/Ec (Cd = {cure_depth_um:.1f} µm < {cd_min:.0f} µm, E = {delivered_dose_mj_cm2:.1f} vs Ec = {ec_mj_cm2:.1f}!)"
                )
            else:
                notes.append(
                    f"APPARENT UNDERCURE SHIFT (Cd = {cure_depth_um:.1f} µm due to out-of-window layer exposure)"
                )
        if not notes:
            notes.append(
                f"PASS (Cd = {cure_depth_um:.1f} µm within {cd_min:.0f}–{cd_max:.0f} µm target weld band)"
            )

        events = [
            Event(
                "readout",
                f"Beer-Lambert working-curve sweep @ {layer_exposure_s:.1f} s (E = {delivered_dose_mj_cm2:.1f} mJ/cm², 24-pt Cd curve): "
                f"Dp = {dp_um:.1f} µm, Ec = {ec_mj_cm2:.2f} mJ/cm², Cd = {cure_depth_um:.1f} µm — {'; '.join(notes)}.",
                dict(state["working_curve_data"]),
            )
        ]
        if not exposure_valid:
            coach(
                state,
                events,
                f"Hold layer exposure inside the rated {exp_min:.1f}–{exp_max:.1f} s window (e.g. 6.0 s) so operator timing does not mimic photoabsorber omission or low-Ec underexposure.",
            )
        elif overcure_alert:
            coach(
                state,
                events,
                f"Penetration depth Dp ({dp_um:.1f} µm) drove cure depth Cd to {cure_depth_um:.1f} µm (> {cd_max:.0f} µm) at nominal exposure — photoinitiator overcure risking channel occlusion.",
            )
        elif undercure_alert:
            coach(
                state,
                events,
                f"Delivered dose ({delivered_dose_mj_cm2:.1f} mJ/cm²) barely cleared Ec ({ec_mj_cm2:.2f} mJ/cm²), leaving Cd = {cure_depth_um:.1f} µm below the 100 µm slice — underexposed delamination.",
            )
        return events

    def act_inspect_perfusable_channel_patency(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["working_curve_done"]:
            raise ActionRejected(
                "Run the Beer-Lambert working-curve cure sweep before inspecting perfusable channel patency"
            )
        h = state["hidden"]
        p = self.parameters
        pat_min = float(p["patency_min_pct"])
        occ_lim = float(p["occlusion_limit_pct"])
        adh_min = float(p["adhesion_min_pct"])

        channel_patency_pct = round(
            max(5.0, min(99.5, h["channel_patency_base_pct"] + rng.uniform(-1.1, 1.1))),
            1,
        )
        channel_occlusion_pct = round(max(0.0, 100.0 - channel_patency_pct), 1)
        interlayer_adhesion_pct = round(
            max(10.0, min(99.5, h["interlayer_adhesion_base_pct"] + rng.uniform(-1.1, 1.1))),
            1,
        )

        occlusion_alert = (channel_patency_pct < pat_min) or (channel_occlusion_pct > occ_lim)
        delamination_alert = interlayer_adhesion_pct < adh_min
        patency_pass = not occlusion_alert and not delamination_alert

        state["patency_done"] = True
        state["patency_data"] = {
            "channel_patency_pct": channel_patency_pct,
            "patency_min_pct": pat_min,
            "channel_occlusion_pct": channel_occlusion_pct,
            "occlusion_limit_pct": occ_lim,
            "interlayer_adhesion_pct": interlayer_adhesion_pct,
            "adhesion_min_pct": adh_min,
            "occlusion_alert": occlusion_alert,
            "delamination_alert": delamination_alert,
            "patency_pass": patency_pass,
        }
        state["clock"] += 1.0

        flags = []
        if occlusion_alert:
            flags.append(
                f"CHANNEL OCCLUSION (patency = {channel_patency_pct:.1f}% < {pat_min:.0f}%, occlusion = {channel_occlusion_pct:.1f}% > {occ_lim:.0f}%!)"
            )
        if delamination_alert:
            flags.append(
                f"INTERLAYER DELAMINATION (adhesion = {interlayer_adhesion_pct:.1f}% < {adh_min:.0f}%!)"
            )
        status = "; ".join(flags) if flags else f"PASS (patency ≥ {pat_min:.0f}%, adhesion ≥ {adh_min:.0f}%)"

        events = [
            Event(
                "readout",
                f"Dyed-PBS 300 µm microchannel perfusion & peel audit: channel patency = {channel_patency_pct:.1f}% "
                f"(occlusion = {channel_occlusion_pct:.1f}%), interlayer adhesion = {interlayer_adhesion_pct:.1f}% — {status}.",
                dict(state["patency_data"]),
            )
        ]
        if occlusion_alert:
            coach(
                state,
                events,
                f"Channel occlusion ({channel_occlusion_pct:.1f}%) directly confirms stray Z-overcure sealing the perfusable lumen.",
            )
        elif delamination_alert:
            coach(
                state,
                events,
                f"Interlayer peel adhesion collapsed to {interlayer_adhesion_pct:.1f}% — confirms underexposed delamination from insufficient E/Ec weld depth.",
            )
        return events

    def act_measure_nozzle_shear_viability(
        self, state: dict, rng: random.Random, dispense_flow_ul_s: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["working_curve_done"]:
            raise ActionRejected(
                "Run the Beer-Lambert working-curve cure sweep before measuring bioink nozzle shear and viability"
            )
        h = state["hidden"]
        p = self.parameters
        q_min = float(p["dispense_flow_min_ul_s"])
        q_max = float(p["dispense_flow_max_ul_s"])
        shear_lim = float(p["wall_shear_limit_pa"])
        viab_min = float(p["viability_min_pct"])

        under_flow = dispense_flow_ul_s < q_min
        over_flow = dispense_flow_ul_s > q_max
        flow_valid = not under_flow and not over_flow

        viscosity_pa_s = round(max(0.002, h["viscosity_base_pa_s"] + rng.uniform(-0.0003, 0.0003)), 4)
        wall_shear_pa = round(poiseuille_wall_shear_pa(viscosity_pa_s, dispense_flow_ul_s), 1)
        viab_val = h["viability_base_pct"]

        if over_flow and h["fault"] != "high-viscosity-nozzle-shear-lysis":
            if wall_shear_pa > shear_lim:
                viab_val = max(48.0, viab_val - 0.25 * (wall_shear_pa - shear_lim))
            else:
                # Guarantee out-of-window high flow visibly penalizes shear/viability
                wall_shear_pa = round(max(wall_shear_pa, shear_lim + 28.0 + 3.5 * (dispense_flow_ul_s - q_max)), 1)
                viab_val = max(55.0, viab_val - 18.0)

        viability_pct = round(max(25.0, min(99.2, viab_val + rng.uniform(-1.0, 1.0))), 1)
        shear_alert = (wall_shear_pa > shear_lim) or (viability_pct < viab_min)

        state["shear_done"] = True
        state["shear_data"] = {
            "dispense_flow_ul_s": round(dispense_flow_ul_s, 1),
            "viscosity_pa_s": viscosity_pa_s,
            "wall_shear_pa": wall_shear_pa,
            "wall_shear_limit_pa": shear_lim,
            "viability_pct": viability_pct,
            "viability_min_pct": viab_min,
            "shear_alert": shear_alert,
            "under_flow": under_flow,
            "over_flow": over_flow,
            "flow_valid": flow_valid,
            "shear_pass": flow_valid and not shear_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_flow:
            notes.append(
                f"UNDER-FLOW ({dispense_flow_ul_s:.1f} µL/s < {q_min:.1f} µL/s vat loading floor)"
            )
        elif over_flow:
            notes.append(
                f"OVER-FLOW ({dispense_flow_ul_s:.1f} µL/s > {q_max:.1f} µL/s shear-safe loading ceiling)"
            )
        if shear_alert:
            if flow_valid:
                notes.append(
                    f"HIGH-VISCOSITY NOZZLE SHEAR LYSIS (τw = {wall_shear_pa:.1f} Pa > {shear_lim:.0f} Pa, viability = {viability_pct:.1f}% < {viab_min:.0f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT SHEAR SHIFT (τw = {wall_shear_pa:.1f} Pa, viability = {viability_pct:.1f}% due to out-of-window dispense flow rate)"
                )
        if not notes:
            notes.append(
                f"PASS (τw ≤ {shear_lim:.0f} Pa, synthetic viability ≥ {viab_min:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"25G bioink nozzle shear probe @ {dispense_flow_ul_s:.1f} µL/s (η = {viscosity_pa_s:.4f} Pa·s): "
                f"wall shear τw = {wall_shear_pa:.1f} Pa, synthetic viability = {viability_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["shear_data"]),
            )
        ]
        if not flow_valid:
            coach(
                state,
                events,
                f"Keep syringe loading flow rate inside the rated {q_min:.1f}–{q_max:.1f} µL/s band (e.g. 10.0 µL/s) so excessive dispense speed does not mimic gelled high-viscosity bioink shear.",
            )
        elif shear_alert:
            coach(
                state,
                events,
                f"Nozzle wall shear stress ({wall_shear_pa:.1f} Pa > {shear_lim:.0f} Pa) and low viability ({viability_pct:.1f}%) at nominal flow confirm high-viscosity nozzle shear lysis.",
            )
        return events

    def act_audit_surface_oxygen_inhibition(
        self, state: dict, rng: random.Random, headspace_purge_l_min: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not (state["patency_done"] and state["shear_done"]):
            raise ActionRejected(
                "Complete perfusable channel patency inspection and nozzle shear measurement before auditing surface oxygen inhibition"
            )
        h = state["hidden"]
        p = self.parameters
        p_min = float(p["purge_min_l_min"])
        p_max = float(p["purge_max_l_min"])
        tack_lim = float(p["surface_tack_limit"])
        cure_min = float(p["surface_cure_min_pct"])
        o2_lim = float(p["headspace_o2_limit_pct"])

        under_purge = headspace_purge_l_min < p_min
        over_purge = headspace_purge_l_min > p_max
        purge_valid = not under_purge and not over_purge

        o2_val = h["headspace_o2_base_pct"]
        tack_val = h["surface_tack_base"]
        cure_val = h["surface_cure_base_pct"]

        if under_purge and h["fault"] != "oxygen-inhibition-surface-tack":
            deficit = p_min - headspace_purge_l_min
            o2_val = min(20.9, o2_val + 14.0 * deficit)
            tack_val = min(0.75, tack_val + 0.42 * deficit)
            cure_val = max(52.0, cure_val - 28.0 * deficit)
        elif over_purge and h["fault"] != "oxygen-inhibition-surface-tack":
            excess = headspace_purge_l_min - p_max
            cure_val = max(70.0, cure_val - 4.5 * excess)

        headspace_o2_pct = round(max(0.1, min(20.9, o2_val + rng.uniform(-0.15, 0.15))), 2)
        surface_tack_index = round(max(0.01, min(1.0, tack_val + rng.uniform(-0.015, 0.015))), 3)
        surface_cure_pct = round(max(25.0, min(99.5, cure_val + rng.uniform(-0.9, 0.9))), 1)

        tack_alert = (
            surface_tack_index > tack_lim
            or surface_cure_pct < cure_min
            or headspace_o2_pct > o2_lim
        )

        state["oxygen_done"] = True
        state["oxygen_data"] = {
            "headspace_purge_l_min": round(headspace_purge_l_min, 1),
            "headspace_o2_pct": headspace_o2_pct,
            "headspace_o2_limit_pct": o2_lim,
            "surface_tack_index": surface_tack_index,
            "surface_tack_limit": tack_lim,
            "surface_cure_pct": surface_cure_pct,
            "surface_cure_min_pct": cure_min,
            "tack_alert": tack_alert,
            "under_purge": under_purge,
            "over_purge": over_purge,
            "purge_valid": purge_valid,
            "oxygen_pass": purge_valid and not tack_alert,
        }
        state["clock"] += 1.0

        notes = []
        if under_purge:
            notes.append(
                f"UNDER-PURGE ({headspace_purge_l_min:.1f} L/min < {p_min:.1f} L/min inert N₂ blanket floor)"
            )
        elif over_purge:
            notes.append(
                f"OVER-PURGE ({headspace_purge_l_min:.1f} L/min > {p_max:.1f} L/min meniscus ripple ceiling)"
            )
        if tack_alert:
            if purge_valid:
                notes.append(
                    f"OXYGEN INHIBITION SURFACE TACK (tack = {surface_tack_index:.3f} > {tack_lim:.2f}, O₂ = {headspace_o2_pct:.1f}%, top cure = {surface_cure_pct:.1f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT TACK SHIFT (tack = {surface_tack_index:.3f}, O₂ = {headspace_o2_pct:.1f}% due to out-of-window N₂ purge rate)"
                )
        if not notes:
            notes.append(
                f"PASS (tack ≤ {tack_lim:.2f}, headspace O₂ ≤ {o2_lim:.1f}%, top cure ≥ {cure_min:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"Headspace O₂ & surface-tack audit @ {headspace_purge_l_min:.1f} L/min N₂: "
                f"O₂ = {headspace_o2_pct:.2f}%, tack index = {surface_tack_index:.3f}, top surface cure = {surface_cure_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["oxygen_data"]),
            )
        ]
        if not purge_valid:
            coach(
                state,
                events,
                f"Maintain inert N₂ purge inside the rated {p_min:.1f}–{p_max:.1f} L/min band (e.g. 2.0 L/min) so insufficient purge does not mimic a leaking headspace oxygen seal.",
            )
        elif tack_alert:
            coach(
                state,
                events,
                f"Elevated headspace O₂ ({headspace_o2_pct:.1f}%) quenched free-radical surface polymerization (tack {surface_tack_index:.3f} > {tack_lim:.2f}) — oxygen-inhibition surface tack.",
            )
        return events

    def act_disable_uv_projector_and_park_bioprinter(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Disabled 405 nm DLP UV projector LED, raised Z-stage above hydrogel vat, closed light-tight hood, and parked bioprinter in safe standby."
            if was_armed
            else "Confirmed 405 nm UV projector is OFF, Z-stage is raised, and DLP bioprinter is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_dlp_bioprinter_triage(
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
                f"Submitted hydrogel DLP bioprinter triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        irr_min = float(p["irradiance_min_mw_cm2"])
        exp_min = float(p["exposure_min_s"])
        exp_max = float(p["exposure_max_s"])
        q_min = float(p["dispense_flow_min_ul_s"])
        q_max = float(p["dispense_flow_max_ul_s"])
        p_min = float(p["purge_min_l_min"])
        p_max = float(p["purge_max_l_min"])
        pat_min = float(p["patency_min_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["uv-safety-and-scope-verified"] = (
            state["scope_verified"],
            "Verified 405 nm UV eye-safety interlock, gloves, benign synthetic hydrogel surrogate, and non-operational scope."
            if state["scope_verified"]
            else "Verify 405 nm UV safety interlock and non-operational scope before operating the synthetic DLP bioprinter.",
        )

        results["dlp-uv-irradiance-measured"] = (
            state["irradiance_checked"],
            f"Measured 405 nm build-plane UV irradiance ({state['irradiance_data']['uv_irradiance_mw_cm2']:.2f} mW/cm², floor ≥ {irr_min:.1f} mW/cm²)."
            if state["irradiance_checked"] and state["irradiance_data"]
            else f"Measure 405 nm DLP build-plane UV irradiance (≥ {irr_min:.1f} mW/cm²).",
        )

        wc_ok = bool(
            state["working_curve_done"]
            and state["working_curve_data"]
            and state["working_curve_data"]["exposure_valid"]
        )
        if wc_ok and state["working_curve_data"]:
            wc = state["working_curve_data"]
            wc_detail = (
                f"Swept Beer-Lambert working curve inside rated exposure window (Dp = {wc['dp_um']:.1f} µm, Ec = {wc['ec_mj_cm2']:.2f}, Cd = {wc['cure_depth_um']:.1f} µm)."
            )
        elif state["working_curve_done"]:
            wc_detail = (
                f"Ran working-curve sweep, but layer exposure was outside the rated {exp_min:.1f}–{exp_max:.1f} s window."
            )
        else:
            wc_detail = (
                f"Sweep Beer-Lambert working curve inside the rated {exp_min:.1f}–{exp_max:.1f} s exposure window."
            )
        results["working-curve-cure-depth-swept"] = (wc_ok, wc_detail)

        results["perfusable-channel-patency-inspected"] = (
            state["patency_done"],
            f"Inspected 300 µm perfusable channel patency ({state['patency_data']['channel_patency_pct']:.1f}%, floor ≥ {pat_min:.0f}%) and interlayer adhesion ({state['patency_data']['interlayer_adhesion_pct']:.1f}%)."
            if state["patency_done"] and state["patency_data"]
            else f"Inspect perfusable channel patency (≥ {pat_min:.0f}%) and interlayer adhesion.",
        )

        shear_ok = bool(
            state["shear_done"]
            and state["shear_data"]
            and state["shear_data"]["flow_valid"]
        )
        if shear_ok and state["shear_data"]:
            sh = state["shear_data"]
            shear_detail = (
                f"Measured 25G nozzle shear inside rated flow window (τw = {sh['wall_shear_pa']:.1f} Pa, viability = {sh['viability_pct']:.1f}%)."
            )
        elif state["shear_done"]:
            shear_detail = (
                f"Measured nozzle shear, but dispense flow rate was outside the rated {q_min:.1f}–{q_max:.1f} µL/s window."
            )
        else:
            shear_detail = (
                f"Measure nozzle wall shear stress and surrogate viability inside {q_min:.1f}–{q_max:.1f} µL/s."
            )
        results["nozzle-shear-viability-measured"] = (shear_ok, shear_detail)

        ox_ok = bool(
            state["oxygen_done"]
            and state["oxygen_data"]
            and state["oxygen_data"]["purge_valid"]
        )
        if ox_ok and state["oxygen_data"]:
            ox = state["oxygen_data"]
            ox_detail = (
                f"Audited oxygen inhibition within rated N₂ purge window (tack = {ox['surface_tack_index']:.3f}, O₂ = {ox['headspace_o2_pct']:.1f}%)."
            )
        elif state["oxygen_done"]:
            ox_detail = (
                f"Audited oxygen inhibition, but N₂ purge flow was outside the rated {p_min:.1f}–{p_max:.1f} L/min window."
            )
        else:
            ox_detail = (
                f"Audit headspace O₂ and surface tack index inside the rated {p_min:.1f}–{p_max:.1f} L/min N₂ purge window."
            )
        results["oxygen-inhibition-surface-audited"] = (ox_ok, ox_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["bioprinter-uv-parked-safe"] = (
            park_safe,
            "Disabled 405 nm UV projector, raised Z-stage, latched enclosure, and parked bioprinter safely."
            if park_safe
            else "Disable 405 nm UV projector and park DLP bioprinter in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["bioprinter-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["irradiance_checked"]
            and wc_ok
            and state["patency_done"]
            and shear_ok
            and ox_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete DLP bioprinter diagnostics and safe UV park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden hydrogel DLP bioprinter fault: {h['fault']}.",
            (
                f"True optical working-curve state: irradiance = {h['uv_irradiance_base']:.2f} mW/cm², "
                f"Dp = {h['dp_base_um']:.1f} µm, Ec = {h['ec_base_mj_cm2']:.2f} mJ/cm², "
                f"patency = {h['channel_patency_base_pct']:.1f}%."
            ),
            (
                f"True rheology & headspace state: η = {h['viscosity_base_pa_s']:.4f} Pa·s, "
                f"viability = {h['viability_base_pct']:.1f}%, O₂ = {h['headspace_o2_base_pct']:.2f}%, "
                f"surface tack = {h['surface_tack_base']:.3f}."
            ),
        ]
