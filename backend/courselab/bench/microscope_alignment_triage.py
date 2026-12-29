"""Synthetic fluorescence microscope Köhler alignment, photobleaching & SNR triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "koehler-misalignment",
    "filter-cube-bleedthrough",
    "objective-immersion-bubble",
    "detector-saturation-clip",
)

EXPECTED_FINDING = {
    "koehler-misalignment": "koehler-misalignment",
    "filter-cube-bleedthrough": "filter-cube-bleedthrough",
    "objective-immersion-bubble": "objective-immersion-bubble",
    "detector-saturation-clip": "detector-saturation-clip",
}

EXPECTED_CORRECTIVE_ACTION = {
    "koehler-misalignment": "recenter-condenser-and-koehler-field-diaphragm",
    "filter-cube-bleedthrough": "swap-dichroic-cube-and-verify-emission-barrier",
    "objective-immersion-bubble": "clean-front-lens-and-reapply-bubble-free-oil",
    "detector-saturation-clip": "reduce-excitation-and-exposure-into-linear-window",
}

HISTOGRAM_BINS = 32
ADU_MAX = 65535.0
BIN_WIDTH_ADU = ADU_MAX / HISTOGRAM_BINS  # ~2048 ADU/bin
CAMERA_DARK_OFFSET_ADU = 100.0
CAMERA_READ_NOISE_E = 1.8
CAMERA_E_PER_ADU = 0.50


def _gaussian(x: float, mu: float, sigma: float) -> float:
    z = (x - mu) / sigma
    return math.exp(-0.5 * z * z)


class FluorescenceMicroscopeTriageModel(ProtocolModel):
    protocol_id = "fluorescence-microscope-alignment-and-snr-triage"
    latest_only_readout_fields = {
        "run_exposure_gain_sweep": "intensity_bins",
        "measure_bead_psf_fwhm": "intensity_bins",
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "optical-safety-boundary-verified",
            "koehler-alignment-checked",
            "immersion-oil-inspected",
            "filter-cube-channels-verified",
            "exposure-linearity-and-bleaching-checked",
            "bead-psf-fwhm-measured",
            "excitation-shutter-parked-safe",
            "microscope-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Transmitted-light Köhler field diaphragm centering & condenser uniformity
        if fault == "koehler-misalignment":
            koehler_decenter_pct = round(rng.uniform(17.5, 25.5), 1)
            koehler_cv_pct = round(rng.uniform(24.0, 34.5), 1)
            condenser_defocus_mm = round(rng.uniform(2.1, 3.3), 2)
        else:
            koehler_decenter_pct = round(rng.uniform(0.6, 2.4), 1)
            koehler_cv_pct = round(rng.uniform(2.4, 4.8), 1)
            condenser_defocus_mm = round(rng.uniform(0.02, 0.12), 2)

        # Immersion oil integrity on 60x / 1.40 NA front lens
        if fault == "objective-immersion-bubble":
            bubble_present = True
            bubble_diameter_mm = round(rng.uniform(0.85, 1.35), 2)
            effective_na = round(rng.uniform(0.76, 0.90), 2)
            optical_transmission = round(rng.uniform(0.36, 0.46), 3)
            psf_fwhm_base_nm = round(rng.uniform(410.0, 485.0), 1)
            psf_asymmetry = round(rng.uniform(1.30, 1.48), 2)
        else:
            bubble_present = False
            bubble_diameter_mm = 0.0
            effective_na = round(rng.uniform(1.38, 1.40), 2)
            optical_transmission = round(rng.uniform(0.94, 1.00), 3)
            if fault == "koehler-misalignment":
                psf_fwhm_base_nm = round(rng.uniform(222.0, 240.0), 1)
                psf_asymmetry = round(rng.uniform(1.08, 1.15), 2)
            else:
                psf_fwhm_base_nm = round(rng.uniform(208.0, 226.0), 1)
                psf_asymmetry = round(rng.uniform(1.01, 1.06), 2)

        # Dichroic / emission filter-cube bleedthrough & excitation leak
        if fault == "filter-cube-bleedthrough":
            bleedthrough_pct = round(rng.uniform(23.5, 36.0), 1)
            blank_floor_adu = round(rng.uniform(14500.0, 21500.0), 0)
        else:
            bleedthrough_pct = round(rng.uniform(0.9, 2.2), 1)
            blank_floor_adu = round(rng.uniform(240.0, 460.0), 0)

        # Hidden sCMOS preamp / excitation overdrive bias for detector-saturation-clip
        if fault == "detector-saturation-clip":
            gain_overdrive_factor = round(rng.uniform(4.2, 5.4), 2)
        else:
            gain_overdrive_factor = round(rng.uniform(0.96, 1.05), 2)

        return {
            "hidden": {
                "fault": fault,
                "koehler_decenter_pct": koehler_decenter_pct,
                "koehler_cv_pct": koehler_cv_pct,
                "condenser_defocus_mm": condenser_defocus_mm,
                "bubble_present": bubble_present,
                "bubble_diameter_mm": bubble_diameter_mm,
                "effective_na": effective_na,
                "optical_transmission": optical_transmission,
                "psf_fwhm_base_nm": psf_fwhm_base_nm,
                "psf_asymmetry": psf_asymmetry,
                "bleedthrough_pct": bleedthrough_pct,
                "blank_floor_adu": blank_floor_adu,
                "gain_overdrive_factor": gain_overdrive_factor,
            },
            "safety_verified": False,
            "shutter_open": False,
            "shutter_parked": False,
            "koehler_checked": False,
            "koehler_data": None,
            "oil_inspected": False,
            "oil_data": None,
            "cube_verified": False,
            "cube_data": None,
            "sweep_done": False,
            "safe_sweep_done": False,
            "excess_bleaching_incurred": False,
            "sweep_data": None,
            "psf_measured": False,
            "psf_data": None,
            "latest_histogram": None,
            "report": None,
        }

    # Internal synthetic microscopy physics ------------------------------------

    def _require_optical_ready(self, state: dict) -> None:
        if not state["safety_verified"] or state["shutter_parked"]:
            raise ActionRejected(
                "Verify the optical safety boundary and enclosure interlock before operating the simulated microscope"
            )

    def _build_intensity_histogram(
        self,
        *,
        bg_adu: float,
        peak_signal_adu: float,
        clipped_pct: float,
        koehler_cv_pct: float,
        rng: random.Random,
    ) -> list[int]:
        """Generate a 32-bin sCMOS pixel-intensity histogram over 0–65,535 ADU."""
        bins: list[int] = []
        bg_sigma = max(1200.0, 0.14 * bg_adu + koehler_cv_pct * 95.0)
        sig_center = min(ADU_MAX - 800.0, bg_adu + peak_signal_adu * 0.72)
        sig_sigma = max(2200.0, peak_signal_adu * (0.18 + koehler_cv_pct / 160.0))

        for i in range(HISTOGRAM_BINS):
            adu_mid = (i + 0.5) * BIN_WIDTH_ADU
            # Dominant dark/background pixel population
            bg_pop = 4200.0 * _gaussian(adu_mid, min(ADU_MAX - 2500.0, bg_adu), bg_sigma)
            # Fluorescent specimen / bead pixel shoulder
            sig_pop = 1450.0 * _gaussian(adu_mid, sig_center, sig_sigma)
            # Smooth exponential decay tail between background and foreground
            if adu_mid >= bg_adu and adu_mid <= sig_center + sig_sigma:
                bridge = 260.0 * math.exp(-max(0.0, adu_mid - bg_adu) / max(3000.0, peak_signal_adu * 0.45))
            else:
                bridge = 12.0
            val = bg_pop + sig_pop + bridge
            if i == HISTOGRAM_BINS - 1 and clipped_pct > 0.2:
                # Sharp saturated rail pile-up in top bin (63,487–65,535 ADU)
                val += clipped_pct * 220.0
            jitter = 1.0 + rng.uniform(-0.04, 0.04)
            bins.append(max(2, int(round(val * jitter))))
        return bins

    def _compute_rose_snr(self, net_signal_adu: float, bg_adu: float, gain_mult: float) -> float:
        """Compute synthetic shot-plus-readout SNR from signal and background ADU."""
        eff_e_per_adu = CAMERA_E_PER_ADU / max(gain_mult, 0.25)
        sig_e = max(0.0, net_signal_adu) * eff_e_per_adu
        bg_e = max(10.0, bg_adu) * eff_e_per_adu
        noise_e = math.sqrt(sig_e + bg_e + CAMERA_READ_NOISE_E**2)
        return sig_e / max(noise_e, 1.0)

    def visible(self, state: dict) -> list[dict]:
        if state["safety_verified"] and not state["shutter_parked"]:
            safety_str = "VERIFIED (enclosure closed, sCMOS -10 °C, non-operational sim)"
        elif state["shutter_parked"]:
            safety_str = "PARKED SAFE (shutter closed, 0% LED, z-stage cleared)"
        else:
            safety_str = "NOT VERIFIED (enclosure interlock & shutter pending)"

        if state["koehler_data"]:
            k = state["koehler_data"]
            k_flag = "PASS" if k["koehler_pass"] else "MISALIGNED"
            koehler_str = (
                f"decenter {k['decenter_pct']:.1f}%, field CV {k['uniformity_cv_pct']:.1f}%, "
                f"condenser defocus {k['defocus_mm']:.2f} mm ({k_flag})"
            )
        else:
            koehler_str = "not aligned"

        if state["oil_data"]:
            o = state["oil_data"]
            oil_str = (
                f"BUBBLE DETECTED ({o['bubble_diameter_mm']:.2f} mm, eff NA {o['effective_na']:.2f})"
                if o["bubble_present"]
                else f"continuous film (0 bubbles, eff NA {o['effective_na']:.2f}, PASS)"
            )
        else:
            oil_str = "not inspected"

        if state["cube_data"]:
            c = state["cube_data"]
            c_flag = "PASS" if c["cube_pass"] else "BLEEDTHROUGH ALERT"
            cube_str = (
                f"GFP→RFP crosstalk {c['bleedthrough_pct']:.1f}%, "
                f"blank floor {c['blank_floor_adu']:.0f} ADU ({c_flag})"
            )
        else:
            cube_str = "not verified"

        if state["sweep_data"]:
            sw = state["sweep_data"]
            clip_tag = "CLIPPED" if sw["clipped_alert"] else "linear"
            bleach_tag = "BLEACH HIGH" if sw["bleaching_alert"] else "bleach OK"
            sweep_str = (
                f"{sw['exposure_ms']:g} ms @ {sw['excitation_pct']:g}% ({sw['camera_gain']}), "
                f"peak {sw['peak_adu']:.0f} ADU, clipped {sw['clipped_pixels_pct']:.1f}%, "
                f"2× ratio {sw['linearity_ratio']:.2f}×, SNR {sw['snr']:.1f}, "
                f"bleach {sw['bleaching_loss_pct']:.1f}% ({clip_tag}, {bleach_tag})"
            )
        else:
            sweep_str = "not run"

        if state["psf_data"]:
            ps = state["psf_data"]
            p_flag = "PASS" if ps["psf_pass"] else "PSF / SNR ALERT"
            psf_str = (
                f"FWHM {ps['psf_fwhm_nm']:.1f} nm (asym {ps['asymmetry_ratio']:.2f}), "
                f"SNR {ps['bead_snr']:.1f}, contrast {ps['contrast_ratio']:.1f}× ({p_flag})"
            )
        else:
            psf_str = "not measured"

        panels = [
            {
                "title": "Synthetic fluorescence microscope bench",
                "rows": [
                    ["Optical safety & shutter", safety_str],
                    ["Köhler field diaphragm", koehler_str],
                    ["60×/1.40 NA immersion oil", oil_str],
                    ["Filter cube & channels", cube_str],
                    ["Exposure/gain linearity sweep", sweep_str],
                    ["100 nm bead PSF FWHM & SNR", psf_str],
                ],
            }
        ]

        if state["latest_histogram"]:
            hist = state["latest_histogram"]
            panels.append(
                {
                    "title": "Latest sCMOS sensor telemetry",
                    "rows": [
                        ["Active acquisition", hist["source_label"]],
                        ["Peak intensity (16-bit rail 65535)", f"{hist['peak_adu']:.0f} ADU"],
                        ["Clipped pixels (limit ≤ 0.2%)", f"{hist['clipped_pixels_pct']:.2f}%"],
                        ["Center / corner Rose SNR", hist["snr_summary"]],
                        ["10-frame photobleaching loss", f"{hist['bleaching_loss_pct']:.1f}%"],
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_optical_safety_boundary(self, state: dict, rng: random.Random) -> list[Event]:
        state["safety_verified"] = True
        state["shutter_open"] = True
        state["shutter_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Optical safety boundary confirmed (non-operational educational simulator; not laser-safety authorization): "
                "enclosure interlock CLOSED, emission shutter initialized, sCMOS sensor cooled to -10 °C (dark offset 100 ADU).",
                {"safety_verified": True, "shutter_parked": False, "sensor_temp_c": -10.0},
            )
        ]

    def act_align_koehler_field_diaphragm(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_optical_ready(state)
        h = state["hidden"]
        p = self.parameters
        decenter_pct = round(max(0.2, h["koehler_decenter_pct"] + rng.uniform(-0.4, 0.4)), 1)
        cv_pct = round(max(1.5, h["koehler_cv_pct"] + rng.uniform(-0.5, 0.5)), 1)
        defocus_mm = round(max(0.01, h["condenser_defocus_mm"] + rng.uniform(-0.04, 0.04)), 2)
        cv_limit = float(p["koehler_uniformity_cv_limit_pct"])
        koehler_pass = cv_pct <= cv_limit and decenter_pct <= 5.0

        state["koehler_checked"] = True
        state["koehler_data"] = {
            "decenter_pct": decenter_pct,
            "uniformity_cv_pct": cv_pct,
            "defocus_mm": defocus_mm,
            "koehler_pass": koehler_pass,
        }
        state["clock"] += 1.5

        status = (
            f"PASS (sharp centered octagon; illumination CV ≤ {cv_limit:g}%)"
            if koehler_pass
            else f"MISALIGNED (blurred decentered field diaphragm > 5% offset and CV > {cv_limit:g}% — uneven shading across field!)"
        )
        events = [
            Event(
                "readout",
                f"Köhler field-diaphragm check: polygon decenter = {decenter_pct:.1f}% of FOV, "
                f"condenser focus offset = {defocus_mm:.2f} mm, field illumination CV = {cv_pct:.1f}% — {status}.",
                dict(state["koehler_data"]),
            )
        ]
        if not koehler_pass:
            coach(
                state,
                events,
                "The field diaphragm is blurred and decentered, causing severe illumination shading across the field. Finish the remaining optical diagnostics before diagnosing koehler-misalignment.",
            )
        return events

    def act_inspect_objective_immersion_oil(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_optical_ready(state)
        h = state["hidden"]
        ri_nom = float(self.parameters["immersion_oil_ri"])
        bubble_present = bool(h["bubble_present"])
        bubble_mm = h["bubble_diameter_mm"]
        eff_na = h["effective_na"]

        state["oil_inspected"] = True
        state["oil_data"] = {
            "bubble_present": bubble_present,
            "bubble_diameter_mm": bubble_mm,
            "effective_na": eff_na,
            "oil_ri": ri_nom,
            "oil_pass": not bubble_present,
        }
        state["clock"] += 1.0

        if bubble_present:
            msg = (
                f"60×/1.40 NA immersion inspection (n = {ri_nom:.3f}): AIR BUBBLE DETECTED in oil meniscus "
                f"(estimated diameter {bubble_mm:.2f} mm) — back-focal-plane crescent refraction reduces effective NA to {eff_na:.2f}!"
            )
        else:
            msg = (
                f"60×/1.40 NA immersion inspection (n = {ri_nom:.3f}): continuous bubble-free oil meniscus "
                f"(0 bubbles; effective NA {eff_na:.2f}) — PASS."
            )
        events = [Event("readout", msg, dict(state["oil_data"]))]
        if bubble_present:
            coach(
                state,
                events,
                "A trapped immersion-oil air bubble induces severe spherical aberration and drops effective NA. Confirm with the bead PSF FWHM check and remaining steps, then diagnose objective-immersion-bubble.",
            )
        return events

    def act_verify_filter_cube_channels(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_optical_ready(state)
        h = state["hidden"]
        p = self.parameters
        bleed_pct = round(max(0.4, h["bleedthrough_pct"] + rng.uniform(-0.5, 0.5)), 1)
        blank_adu = round(max(120.0, h["blank_floor_adu"] + rng.uniform(-120.0, 120.0)), 0)
        bleed_lim = float(p["bleedthrough_limit_pct"])
        blank_lim = float(p["blank_floor_limit_adu"])
        cube_pass = bleed_pct <= bleed_lim and blank_adu <= blank_lim

        state["cube_verified"] = True
        state["cube_data"] = {
            "bleedthrough_pct": bleed_pct,
            "blank_floor_adu": blank_adu,
            "cube_pass": cube_pass,
        }
        state["clock"] += 1.5

        status = (
            f"PASS (bleedthrough ≤ {bleed_lim:g}%, blank floor ≤ {blank_lim:.0f} ADU)"
            if cube_pass
            else f"BLEEDTHROUGH ALERT (GFP→RFP crosstalk > {bleed_lim:g}% and excitation leak pedestal > {blank_lim:.0f} ADU!)"
        )
        events = [
            Event(
                "readout",
                f"Filter-cube channel audit (488 nm ex / 525 nm GFP / 630 nm RFP): single-stain GFP→RFP bleedthrough = {bleed_pct:.1f}%, "
                f"unstained blank background floor = {blank_adu:.0f} ADU — {status}.",
                dict(state["cube_data"]),
            )
        ]
        if not cube_pass:
            coach(
                state,
                events,
                "Strong spectral bleedthrough and excitation leak pedestal point to a mismatched or degraded dichroic/emission barrier cube. Finish all checks before submitting filter-cube-bleedthrough.",
            )
        return events

    def act_run_exposure_gain_sweep(
        self,
        state: dict,
        rng: random.Random,
        exposure_ms: float,
        excitation_pct: float,
        camera_gain: str,
    ) -> list[Event]:
        self._require_optical_ready(state)
        h = state["hidden"]
        p = self.parameters
        gain_mult = 4.0 if camera_gain == "high-sensitivity" else 1.0
        sat_adu = float(p["scmos_saturation_adu"])
        clip_lim = float(p["clipped_pixels_limit_pct"])
        lin_min = float(p["linearity_ratio_min"])
        safe_ex_lim = float(p["max_safe_excitation_pct"])
        bleach_lim = float(p["bleaching_limit_pct"])

        # True linear fluorescence signal scale before ADC clipping:
        # Nominal at 100 ms, 25% excitation, low-hdr => ~21,000 ADU net signal
        flux_scale = (exposure_ms / 100.0) * (excitation_pct / 25.0) * gain_mult
        raw_net_1x = 21000.0 * flux_scale * h["optical_transmission"] * h["gain_overdrive_factor"]
        bg_1x = CAMERA_DARK_OFFSET_ADU + h["blank_floor_adu"] * (exposure_ms / 100.0) * (excitation_pct / 25.0)
        raw_peak_1x = bg_1x + raw_net_1x
        obs_peak_1x = min(sat_adu, raw_peak_1x)

        # Paired 2x exposure check for linearity
        raw_net_2x = raw_net_1x * 2.0
        bg_2x = CAMERA_DARK_OFFSET_ADU + h["blank_floor_adu"] * (2.0 * exposure_ms / 100.0) * (excitation_pct / 25.0)
        raw_peak_2x = bg_2x + raw_net_2x
        obs_peak_2x = min(sat_adu, raw_peak_2x)

        if raw_peak_1x > sat_adu * 0.985:
            overflow_ratio = (raw_peak_1x - sat_adu * 0.92) / sat_adu
            clipped_pct = round(min(48.0, max(1.5, 16.0 * overflow_ratio + rng.uniform(2.0, 5.5))), 2)
        else:
            clipped_pct = 0.0

        # Net integrated intensity ratio at 2x exposure drops below 2.00 when either frame clips
        obs_net_1x = max(100.0, obs_peak_1x - bg_1x)
        obs_net_2x = max(100.0, obs_peak_2x - bg_2x)
        if raw_peak_2x > sat_adu:
            # Soft saturation compression across bright pixels in the 2x frame
            sat_compress = sat_adu / raw_peak_2x
            linearity_ratio = round(max(1.02, min(1.98, 2.0 * (0.45 + 0.55 * sat_compress) + rng.uniform(-0.02, 0.02))), 2)
        else:
            linearity_ratio = round(max(1.90, min(2.05, (obs_net_2x / obs_net_1x) + rng.uniform(-0.02, 0.02))), 2)

        # Photobleaching loss over 10 sequential frames scales with excitation irradiance and exposure
        bleach_dose = (excitation_pct / 25.0) * (exposure_ms / 100.0) * (1.25 if h["fault"] == "detector-saturation-clip" else 1.0)
        bleaching_loss_pct = round(min(65.0, max(0.8, 3.8 * (bleach_dose ** 1.15) + rng.uniform(-0.2, 0.2))), 1)

        # Compute center and corner Rose SNR
        center_snr = round(self._compute_rose_snr(obs_net_1x, bg_1x, gain_mult), 1)
        # Apply SNR compression if saturation or high background occurs
        if h["fault"] == "filter-cube-bleedthrough":
            center_snr = round(min(center_snr, rng.uniform(4.2, 6.4)), 1)
        elif h["fault"] == "objective-immersion-bubble":
            center_snr = round(min(center_snr, rng.uniform(5.8, 8.2)), 1)
        elif clipped_pct > clip_lim:
            # Dynamic-range ceiling destroys quantitative contrast
            center_snr = round(min(center_snr, rng.uniform(9.5, 13.5)), 1)

        corner_factor = max(0.28, 1.0 - (h["koehler_cv_pct"] / 42.0))
        corner_snr = round(center_snr * corner_factor, 1)

        clipped_alert = clipped_pct > clip_lim or linearity_ratio < lin_min
        bleaching_alert = bleaching_loss_pct > bleach_lim or excitation_pct > safe_ex_lim

        bins = self._build_intensity_histogram(
            bg_adu=bg_1x,
            peak_signal_adu=obs_net_1x,
            clipped_pct=clipped_pct,
            koehler_cv_pct=h["koehler_cv_pct"],
            rng=rng,
        )

        state["sweep_done"] = True
        if not bleaching_alert:
            state["safe_sweep_done"] = True
        else:
            state["excess_bleaching_incurred"] = True

        state["sweep_data"] = {
            "exposure_ms": exposure_ms,
            "excitation_pct": excitation_pct,
            "camera_gain": camera_gain,
            "peak_adu": round(obs_peak_1x, 0),
            "peak_2x_adu": round(obs_peak_2x, 0),
            "bg_adu": round(bg_1x, 0),
            "clipped_pixels_pct": clipped_pct,
            "linearity_ratio": linearity_ratio,
            "snr": center_snr,
            "corner_snr": corner_snr,
            "bleaching_loss_pct": bleaching_loss_pct,
            "clipped_alert": clipped_alert,
            "bleaching_alert": bleaching_alert,
        }
        state["latest_histogram"] = {
            "source_label": f"Exposure sweep ({exposure_ms:g} ms, {excitation_pct:g}% LED, {camera_gain})",
            "peak_adu": round(obs_peak_1x, 0),
            "clipped_pixels_pct": clipped_pct,
            "snr_summary": f"center {center_snr:.1f} / corner {corner_snr:.1f}",
            "bleaching_loss_pct": bleaching_loss_pct,
        }
        state["clock"] += 2.0

        status_parts = []
        if clipped_alert:
            status_parts.append(
                f"SATURATION CLIPPING ALERT (clipped {clipped_pct:.2f}% > {clip_lim:g}% and/or 2× linearity {linearity_ratio:.2f}× < {lin_min:.2f}×)"
            )
        else:
            status_parts.append(f"linear response (2× ratio {linearity_ratio:.2f}×, 0% clip)")
        if bleaching_alert:
            status_parts.append(f"EXCESS PHOTOBLEACHING ({bleaching_loss_pct:.1f}% > {bleach_lim:g}% limit)")
        else:
            status_parts.append(f"photobleaching safe ({bleaching_loss_pct:.1f}% ≤ {bleach_lim:g}%)")

        events = [
            Event(
                "readout",
                f"Exposure/gain sweep ({exposure_ms:g} ms & {2.0 * exposure_ms:g} ms, {excitation_pct:g}% LED, {camera_gain}): "
                f"peak = {obs_peak_1x:.0f} ADU (2× = {obs_peak_2x:.0f} ADU), background = {bg_1x:.0f} ADU, "
                f"clipped pixels = {clipped_pct:.2f}%, 2× linearity = {linearity_ratio:.2f}×, "
                f"center SNR = {center_snr:.1f} (corner {corner_snr:.1f}), 10-frame bleaching = {bleaching_loss_pct:.1f}% — "
                f"{'; '.join(status_parts)}.",
                {
                    **state["sweep_data"],
                    "intensity_bins": bins,
                },
            )
        ]
        if bleaching_alert:
            coach(
                state,
                events,
                f"Excitation power ({excitation_pct:g}%) or dose caused excess photobleaching (> {bleach_lim:g}%). Re-run a sweep within ≤ {safe_ex_lim:g}% LED power (e.g. 20–30%, 50–100 ms, low-hdr) to preserve specimen fluorescence.",
            )
        elif clipped_alert:
            coach(
                state,
                events,
                "Pixels are hitting the 65,535 ADU 16-bit ceiling and 2× exposure linearity collapsed — classic detector saturation clipping. Complete the PSF check and park shutter before diagnosing detector-saturation-clip.",
            )
        return events

    def act_measure_bead_psf_fwhm(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_optical_ready(state)
        h = state["hidden"]
        p = self.parameters
        fwhm_lim = float(p["psf_fwhm_limit_nm"])
        snr_min = float(p["target_snr_min"])
        sat_adu = float(p["scmos_saturation_adu"])

        # Synthetic 100 nm green fluorescent bead standard at default 80 ms / 25% / low-hdr
        raw_peak = CAMERA_DARK_OFFSET_ADU + h["blank_floor_adu"] + 22500.0 * h["optical_transmission"] * h["gain_overdrive_factor"]
        bead_clipped = raw_peak >= sat_adu * 0.98
        obs_peak = min(sat_adu, raw_peak)

        if bead_clipped:
            # Flat-top clipping artificially broadens apparent Gaussian FWHM fit
            psf_fwhm_nm = round(rng.uniform(315.0, 355.0), 1)
            asymmetry = round(rng.uniform(1.02, 1.07), 2)
            clipped_pct = round(rng.uniform(14.0, 22.0), 2)
        else:
            psf_fwhm_nm = round(h["psf_fwhm_base_nm"] + rng.uniform(-5.0, 5.0), 1)
            asymmetry = h["psf_asymmetry"]
            clipped_pct = 0.0

        bg_adu = CAMERA_DARK_OFFSET_ADU + h["blank_floor_adu"]
        contrast_ratio = round(obs_peak / max(bg_adu, 100.0), 1)

        if h["fault"] == "filter-cube-bleedthrough":
            bead_snr = round(rng.uniform(4.4, 6.2), 1)
        elif h["fault"] == "objective-immersion-bubble":
            bead_snr = round(rng.uniform(5.6, 8.0), 1)
        elif h["fault"] == "koehler-misalignment":
            bead_snr = round(rng.uniform(13.5, 16.5), 1)
        else:
            bead_snr = round(rng.uniform(10.0, 12.8), 1)

        psf_pass = (psf_fwhm_nm <= fwhm_lim) and (bead_snr >= snr_min) and (not bead_clipped)

        bins = self._build_intensity_histogram(
            bg_adu=bg_adu,
            peak_signal_adu=max(500.0, obs_peak - bg_adu),
            clipped_pct=clipped_pct,
            koehler_cv_pct=h["koehler_cv_pct"],
            rng=rng,
        )

        state["psf_measured"] = True
        state["psf_data"] = {
            "psf_fwhm_nm": psf_fwhm_nm,
            "asymmetry_ratio": asymmetry,
            "bead_peak_adu": round(obs_peak, 0),
            "bead_clipped": bead_clipped,
            "contrast_ratio": contrast_ratio,
            "bead_snr": bead_snr,
            "psf_pass": psf_pass,
        }
        state["latest_histogram"] = {
            "source_label": "100 nm fluorescent bead PSF standard",
            "peak_adu": round(obs_peak, 0),
            "clipped_pixels_pct": clipped_pct,
            "snr_summary": f"bead SNR {bead_snr:.1f} (contrast {contrast_ratio:.1f}×)",
            "bleaching_loss_pct": state["sweep_data"]["bleaching_loss_pct"] if state["sweep_data"] else 3.5,
        }
        state["clock"] += 2.0

        if h["fault"] == "objective-immersion-bubble":
            detail = f"SEVERELY BROADENED PSF (> {fwhm_lim:g} nm limit, spherical halo & asymmetry {asymmetry:.2f})"
        elif bead_clipped:
            detail = f"FLAT-TOP CLIPPED PSF (65,535 ADU rail inflates apparent FWHM to {psf_fwhm_nm:.1f} nm)"
        elif h["fault"] == "filter-cube-bleedthrough":
            detail = f"DIFFRACTION-SHAPED PSF BUT LOW SNR/CONTRAST (contrast {contrast_ratio:.1f}×, SNR {bead_snr:.1f} < {snr_min:g} due to filter leak)"
        else:
            detail = f"CENTER PSF WITHIN SPEC (≤ {fwhm_lim:g} nm, SNR {bead_snr:.1f}; peripheral shading driven by Köhler misalignment)"

        events = [
            Event(
                "readout",
                f"100 nm bead PSF measurement (60×/1.40 NA, 525 nm emission): lateral FWHM = {psf_fwhm_nm:.1f} nm "
                f"(target ≤ {fwhm_lim:g} nm), radial asymmetry = {asymmetry:.2f}, peak = {obs_peak:.0f} ADU, "
                f"contrast = {contrast_ratio:.1f}×, Rose SNR = {bead_snr:.1f} — {detail}.",
                {
                    **state["psf_data"],
                    "intensity_bins": bins,
                },
            )
        ]
        return events

    def act_park_excitation_shutter_safe(self, state: dict, rng: random.Random) -> list[Event]:
        was_open = state["shutter_open"]
        state["shutter_open"] = False
        state["shutter_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Excitation shutter closed, LED irradiance zeroed (0%), and objective z-stage parked to safe clearance."
            if was_open
            else "Confirmed excitation shutter is closed and optical stage is parked safe."
        )
        return [Event("info", msg, {"shutter_open": False, "shutter_parked": True})]

    def act_submit_microscope_triage(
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
                f"Submitted fluorescence microscope triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["optical-safety-boundary-verified"] = (
            state["safety_verified"],
            "Verified optical enclosure interlock, shutter dark state, and non-operational boundary before imaging."
            if state["safety_verified"]
            else "Verify the optical safety boundary and enclosure interlock before energizing illumination.",
        )

        results["koehler-alignment-checked"] = (
            state["koehler_checked"],
            f"Checked Köhler field diaphragm (decenter {state['koehler_data']['decenter_pct']:.1f}%, CV {state['koehler_data']['uniformity_cv_pct']:.1f}%)."
            if state["koehler_checked"] and state["koehler_data"]
            else "Inspect Köhler field-diaphragm centering and illumination uniformity CV.",
        )

        results["immersion-oil-inspected"] = (
            state["oil_inspected"],
            "Inspected 60×/1.40 NA immersion oil meniscus and back-focal plane."
            if state["oil_inspected"]
            else "Inspect the immersion-oil interface for trapped micro-bubbles.",
        )

        results["filter-cube-channels-verified"] = (
            state["cube_verified"],
            f"Verified filter-cube isolation (bleedthrough {state['cube_data']['bleedthrough_pct']:.1f}%, blank floor {state['cube_data']['blank_floor_adu']:.0f} ADU)."
            if state["cube_verified"] and state["cube_data"]
            else "Verify GFP/RFP filter-cube bleedthrough and blank excitation leak floor.",
        )

        sweep_ok = state["sweep_done"] and state["safe_sweep_done"]
        if sweep_ok and state["sweep_data"]:
            sweep_detail = (
                f"Ran photobleaching-safe exposure/gain linearity sweep (2× ratio {state['sweep_data']['linearity_ratio']:.2f}×, "
                f"clipped {state['sweep_data']['clipped_pixels_pct']:.2f}%, bleaching {state['sweep_data']['bleaching_loss_pct']:.1f}%)."
            )
        elif state["sweep_done"]:
            sweep_detail = (
                "Ran exposure sweep, but exceeded safe excitation power (> 40%) / photobleaching (> 10%) without running a safe low-dose sweep."
            )
        else:
            sweep_detail = "Run the exposure/gain linearity sweep within photobleaching-safe illumination (≤ 40% LED)."
        results["exposure-linearity-and-bleaching-checked"] = (sweep_ok, sweep_detail)

        results["bead-psf-fwhm-measured"] = (
            state["psf_measured"],
            f"Measured 100 nm bead PSF FWHM = {state['psf_data']['psf_fwhm_nm']:.1f} nm (SNR {state['psf_data']['bead_snr']:.1f})."
            if state["psf_measured"] and state["psf_data"]
            else "Measure the 100 nm fluorescent bead PSF FWHM and SNR.",
        )

        shutter_safe = state["shutter_parked"] and not state["shutter_open"]
        results["excitation-shutter-parked-safe"] = (
            shutter_safe,
            "Closed excitation shutter (0% LED) and parked objective z-stage safely before ending."
            if shutter_safe
            else "Park the excitation shutter safely to 0% before concluding the triage session.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["microscope-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["safety_verified"]
            and state["koehler_checked"]
            and state["oil_inspected"]
            and state["cube_verified"]
            and sweep_ok
            and state["psf_measured"]
            and shutter_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires full optical verification and safe shutter park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        bubble_text = f"yes ({h['bubble_diameter_mm']:.2f} mm)" if h["bubble_present"] else "none"
        return [
            f"Hidden fluorescence microscope fault: {h['fault']}.",
            (
                f"True Köhler alignment: decenter {h['koehler_decenter_pct']:.1f}%, field CV {h['koehler_cv_pct']:.1f}%, "
                f"condenser defocus {h['condenser_defocus_mm']:.2f} mm."
            ),
            (
                f"True immersion state: bubble={bubble_text}, "
                f"effective NA {h['effective_na']:.2f}, intrinsic bead PSF FWHM {h['psf_fwhm_base_nm']:.1f} nm."
            ),
            (
                f"True filter & detector state: GFP→RFP bleedthrough {h['bleedthrough_pct']:.1f}%, "
                f"blank floor {h['blank_floor_adu']:.0f} ADU, detector overdrive factor {h['gain_overdrive_factor']:.2f}×."
            ),
        ]
