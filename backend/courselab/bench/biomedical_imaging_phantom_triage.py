"""Synthetic CT, 1.5 T MRI B0/RF-coil & ultrasound phantom QA SNR triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "ct-water-hu-calibration-drift",
    "mri-b0-shim-inhomogeneity",
    "mri-rf-coil-snr-degradation",
    "ultrasound-acoustic-coupling-airgap",
)

EXPECTED_FINDING = {
    "ct-water-hu-calibration-drift": "ct-water-hu-calibration-drift",
    "mri-b0-shim-inhomogeneity": "mri-b0-shim-inhomogeneity",
    "mri-rf-coil-snr-degradation": "mri-rf-coil-snr-degradation",
    "ultrasound-acoustic-coupling-airgap": "ultrasound-acoustic-coupling-airgap",
}

EXPECTED_CORRECTIVE_ACTION = {
    "ct-water-hu-calibration-drift": "run-ct-air-water-calibration-and-reverify-hu-linearity",
    "mri-b0-shim-inhomogeneity": "re-run-mri-b0-active-shimming-and-verify-fwhm-and-geometry",
    "mri-rf-coil-snr-degradation": "quarantine-degraded-rf-receive-coil-and-audit-preamp-chain",
    "ultrasound-acoustic-coupling-airgap": "degas-and-reapply-acoustic-coupling-gel-and-retest-penetration",
}

MRI_TR_MS = 500.0
MRI_T1_PHANTOM_MS = 800.0
B0_SPECTRUM_POINTS = 24
US_ECHO_POINTS = 24


class BiomedicalImagingPhantomTriageModel(ProtocolModel):
    protocol_id = "biomedical-imaging-phantom-ct-mri-snr-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "phantom-scope-and-interlocks-verified",
            "phantom-alignment-and-temp-checked",
            "ct-water-air-hu-scanned",
            "mri-b0-shim-measured",
            "mri-rf-coil-snr-measured",
            "ultrasound-coupling-scanned",
            "imaging-bench-parked-safe",
            "imaging-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Nominal healthy multi-modality synthetic water/agar QA phantom
        phantom_temp_c = round(rng.uniform(20.2, 21.8), 1)
        alignment_offset_mm = round(rng.uniform(0.2, 0.8), 2)

        ct_water_hu_base = round(rng.uniform(-1.8, 1.8), 1)
        ct_air_hu_base = round(rng.uniform(-1005.0, -995.0), 1)

        mri_fwhm_base_hz = round(rng.uniform(9.0, 14.5), 1)
        mri_distortion_base_mm = round(rng.uniform(0.35, 0.78), 2)

        mri_coil_snr_scale = round(rng.uniform(305.0, 355.0), 1)
        mri_uniformity_base_pct = round(rng.uniform(89.5, 94.5), 1)

        us_snr_base_db = round(rng.uniform(31.0, 36.5), 1)
        us_penetration_base_cm = round(rng.uniform(13.2, 15.0), 1)
        us_reflection_base_pct = round(rng.uniform(5.0, 10.5), 1)

        if fault == "ct-water-hu-calibration-drift":
            sign = -1.0 if rng.random() < 0.5 else 1.0
            ct_water_hu_base = round(sign * rng.uniform(15.5, 24.5), 1)
            ct_air_hu_base = round(-1000.0 + sign * rng.uniform(30.0, 44.0), 1)
        elif fault == "mri-b0-shim-inhomogeneity":
            mri_fwhm_base_hz = round(rng.uniform(62.0, 94.0), 1)
            mri_distortion_base_mm = round(rng.uniform(3.7, 5.6), 2)
        elif fault == "mri-rf-coil-snr-degradation":
            mri_coil_snr_scale = round(rng.uniform(54.0, 72.0), 1)
            mri_uniformity_base_pct = round(rng.uniform(56.0, 67.5), 1)
        elif fault == "ultrasound-acoustic-coupling-airgap":
            us_snr_base_db = round(rng.uniform(9.5, 14.5), 1)
            us_penetration_base_cm = round(rng.uniform(3.8, 6.2), 1)
            us_reflection_base_pct = round(rng.uniform(58.0, 76.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "phantom_temp_c": phantom_temp_c,
                "alignment_offset_mm": alignment_offset_mm,
                "ct_water_hu_base": ct_water_hu_base,
                "ct_air_hu_base": ct_air_hu_base,
                "mri_fwhm_base_hz": mri_fwhm_base_hz,
                "mri_distortion_base_mm": mri_distortion_base_mm,
                "mri_coil_snr_scale": mri_coil_snr_scale,
                "mri_uniformity_base_pct": mri_uniformity_base_pct,
                "us_snr_base_db": us_snr_base_db,
                "us_penetration_base_cm": us_penetration_base_cm,
                "us_reflection_base_pct": us_reflection_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "alignment_checked": False,
            "alignment_data": None,
            "ct_done": False,
            "ct_data": None,
            "mri_b0_done": False,
            "mri_b0_data": None,
            "mri_rf_done": False,
            "mri_rf_data": None,
            "us_done": False,
            "us_data": None,
            "report": None,
        }

    # Internal guards & phantom physics ---------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify phantom-only non-clinical scope and safety interlocks before running synthetic imaging acquisitions"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Synthetic imaging bench is parked in safe standby; re-verify phantom-only scope and interlocks before resuming QA scans"
            )

    def _build_b0_spectrum(self, fwhm_hz: float, split_peak: bool) -> list[dict[str, float]]:
        """Generate a 24-point synthetic 1.5 T water-peak NMR spectrum (-115..+115 Hz)."""
        half_w = max(4.0, 0.5 * fwhm_hz)
        points: list[dict[str, float]] = []
        for idx in range(B0_SPECTRUM_POINTS):
            offset_hz = round(-115.0 + idx * 10.0, 1)
            if split_peak:
                # Shimmed-off bimodal / skewed B0 distribution across phantom volume
                l1 = 0.72 / (1.0 + ((offset_hz + 0.35 * half_w) / (0.65 * half_w)) ** 2)
                l2 = 0.56 / (1.0 + ((offset_hz - 0.40 * half_w) / (0.70 * half_w)) ** 2)
                mag = min(1.0, l1 + l2)
            else:
                mag = 1.0 / (1.0 + (offset_hz / half_w) ** 2)
            points.append({"offset_hz": offset_hz, "mag": round(mag, 3)})
        return points

    def _build_us_echo_profile(
        self,
        penetration_cm: float,
        reflection_pct: float,
        snr_db: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-point synthetic 5 MHz ultrasound A-line echo envelope (0.5–16.0 cm)."""
        points: list[dict[str, float]] = []
        noise_floor_db = -42.0
        for idx in range(US_ECHO_POINTS):
            depth_cm = round(0.5 + idx * (15.5 / (US_ECHO_POINTS - 1)), 2)
            if idx == 0:
                # Near-field transducer face reflection
                echo_db = -2.0 if reflection_pct > 25.0 else -18.0
            else:
                # Tissue-mimicking attenuation + synthetic pin targets every ~3.5 cm
                decay = (depth_cm / max(1.5, penetration_cm)) * max(12.0, snr_db)
                pin_boost = 7.0 if min(abs(depth_cm - 3.5), abs(depth_cm - 7.0), abs(depth_cm - 10.5)) < 0.55 else 0.0
                echo_db = max(noise_floor_db, (noise_floor_db + snr_db + pin_boost) - decay)
            points.append({"depth_cm": depth_cm, "echo_db": round(echo_db, 1)})
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        t_min = float(p["phantom_temp_min_c"])
        t_max = float(p["phantom_temp_max_c"])
        align_lim = float(p["alignment_offset_limit_mm"])
        hu_lim = float(p["ct_water_hu_limit"])
        fwhm_lim = float(p["mri_fwhm_limit_hz"])
        dist_lim = float(p["mri_distortion_limit_mm"])
        snr_min = float(p["mri_snr_min"])
        unif_min = float(p["mri_uniformity_min_pct"])
        us_snr_min = float(p["us_snr_min_db"])
        us_pen_min = float(p["us_penetration_min_cm"])
        us_ref_lim = float(p["us_reflection_limit_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (X-ray/RF/US transmit inhibited, synthetic phantom standby)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (phantom-only non-clinical QA interlocks armed, synthetic educational sim)"
        else:
            scope_str = "NOT VERIFIED (phantom-only non-clinical scope & safety interlocks pending)"

        if state["alignment_data"]:
            a = state["alignment_data"]
            align_str = (
                f"laser offset {a['alignment_offset_mm']:.2f} mm (≤ {align_lim:.1f} mm), "
                f"phantom {a['phantom_temp_c']:.1f} °C ({t_min:.0f}–{t_max:.0f} °C, "
                f"{'PASS' if a['alignment_pass'] else 'CHECK ALERT'})"
            )
        else:
            align_str = "not inspected"

        if state["ct_data"]:
            c = state["ct_data"]
            flags = []
            if (c["water_hu_alert"] or c["air_hu_alert"]) and c["kv_valid"]:
                flags.append("HU CAL DRIFT")
            elif c["water_hu_alert"] or c["air_hu_alert"]:
                flags.append("HU SHIFT (OUT-OF-WINDOW)")
            if c["over_kv"]:
                flags.append("OVER-KV")
            elif c["under_kv"]:
                flags.append("UNDER-KV")
            c_flag = ", ".join(flags) if flags else "PASS"
            ct_str = (
                f"{c['tube_kv']:.0f} kV: water {c['water_hu']:+.1f} HU (±{hu_lim:.0f} HU), "
                f"air {c['air_hu']:.1f} HU ({c_flag})"
            )
        else:
            ct_str = "not scanned"

        if state["mri_b0_data"]:
            b = state["mri_b0_data"]
            flags = []
            if (b["fwhm_alert"] or b["distortion_alert"]) and b["te_valid"]:
                flags.append("B0 SHIM INHOMOGENEITY")
            elif b["fwhm_alert"] or b["distortion_alert"]:
                flags.append("BROADENED (OUT-OF-WINDOW)")
            if b["over_te"]:
                flags.append("HIGH TE")
            elif b["under_te"]:
                flags.append("LOW TE")
            b_flag = ", ".join(flags) if flags else "PASS"
            b0_str = (
                f"TE {b['echo_ms']:.0f} ms: FWHM {b['fwhm_hz']:.1f} Hz (≤ {fwhm_lim:.0f} Hz), "
                f"distortion {b['distortion_mm']:.2f} mm (≤ {dist_lim:.1f} mm, {b_flag})"
            )
        else:
            b0_str = "not measured"

        if state["mri_rf_data"]:
            rf = state["mri_rf_data"]
            flags = []
            if (rf["snr_alert"] or rf["uniformity_alert"]) and rf["flip_valid"]:
                flags.append("RF COIL SNR DEGRADATION")
            elif rf["snr_alert"] or rf["uniformity_alert"]:
                flags.append("LOW SNR (OUT-OF-WINDOW)")
            if rf["over_flip"]:
                flags.append("OVER-FLIP")
            elif rf["under_flip"]:
                flags.append("UNDER-FLIP")
            rf_flag = ", ".join(flags) if flags else "PASS"
            rf_str = (
                f"flip {rf['flip_deg']:.0f}°: SNR {rf['mri_snr']:.1f} (≥ {snr_min:.0f}), "
                f"uniformity {rf['uniformity_pct']:.1f}% (≥ {unif_min:.0f}%, {rf_flag})"
            )
        else:
            rf_str = "not measured"

        if state["us_data"]:
            u = state["us_data"]
            flags = []
            if u["reflection_alert"]:
                flags.append("AIR-GAP COUPLING")
            elif (u["snr_alert"] or u["penetration_alert"]) and u["gain_valid"]:
                flags.append("LOW ECHO / PENETRATION")
            if u["over_gain"]:
                flags.append("OVER-GAIN")
            elif u["under_gain"]:
                flags.append("UNDER-GAIN")
            u_flag = ", ".join(flags) if flags else "PASS"
            us_str = (
                f"gain {u['gain_db']:.0f} dB: SNR {u['echo_snr_db']:.1f} dB (≥ {us_snr_min:.0f} dB), "
                f"depth {u['penetration_cm']:.1f} cm (≥ {us_pen_min:.0f} cm), "
                f"refl {u['interface_reflection_pct']:.1f}% (≤ {us_ref_lim:.0f}%, {u_flag})"
            )
        else:
            us_str = "not scanned"

        panels = [
            {
                "title": "Synthetic CT, 1.5 T MRI & ultrasound QA phantom bench",
                "rows": [
                    ["Phantom-only scope & interlocks", scope_str],
                    ["Phantom laser alignment & temp", align_str],
                    ["CT water/air HU linearity scan", ct_str],
                    ["MRI 1.5 T B0 shim & distortion", b0_str],
                    ["MRI RF-coil SNR & uniformity", rf_str],
                    ["Ultrasound 5 MHz coupling & echo", us_str],
                ],
            }
        ]
        if state["ct_data"] or state["mri_b0_data"] or state["mri_rf_data"] or state["us_data"]:
            rows = []
            if state["ct_data"]:
                c = state["ct_data"]
                rows.append([f"CT water HU (spec ±{hu_lim:.0f} HU)", f"{c['water_hu']:+.1f} HU (air {c['air_hu']:.1f} HU)"])
            if state["mri_b0_data"]:
                b = state["mri_b0_data"]
                rows.append([f"MRI B0 FWHM (limit ≤ {fwhm_lim:.0f} Hz)", f"{b['fwhm_hz']:.1f} Hz (dist {b['distortion_mm']:.2f} mm)"])
            if state["mri_rf_data"]:
                rf = state["mri_rf_data"]
                rows.append([f"MRI RF SNR (floor ≥ {snr_min:.0f})", f"{rf['mri_snr']:.1f} (PIU {rf['uniformity_pct']:.1f}%)"])
            if state["us_data"]:
                u = state["us_data"]
                rows.append(
                    [
                        f"US echo SNR (≥ {us_snr_min:.0f} dB) & depth",
                        f"{u['echo_snr_db']:.1f} dB · {u['penetration_cm']:.1f} cm · refl {u['interface_reflection_pct']:.1f}%",
                    ]
                )
            panels.append({"title": "Latest synthetic phantom QA telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_phantom_scope_and_interlocks(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Phantom-only bay door interlock, MRI Zone IV ferrous-exclusion check, and synthetic educational scope verified "
                "(strictly a synthetic phantom educational model — non-operational, NOT clinical diagnosis, NOT human imaging, "
                "and NOT FDA 510(k) clearance or ACR accreditation).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_inspect_phantom_alignment_and_temp(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        t_min = float(p["phantom_temp_min_c"])
        t_max = float(p["phantom_temp_max_c"])
        align_lim = float(p["alignment_offset_limit_mm"])

        offset_mm = round(max(0.05, h["alignment_offset_mm"] + rng.uniform(-0.08, 0.08)), 2)
        temp_c = round(h["phantom_temp_c"] + rng.uniform(-0.15, 0.15), 1)
        alignment_pass = (offset_mm <= align_lim) and (t_min <= temp_c <= t_max)

        state["alignment_checked"] = True
        state["alignment_data"] = {
            "alignment_offset_mm": offset_mm,
            "alignment_offset_limit_mm": align_lim,
            "phantom_temp_c": temp_c,
            "phantom_temp_min_c": t_min,
            "phantom_temp_max_c": t_max,
            "alignment_pass": alignment_pass,
        }
        state["clock"] += 1.0

        status = (
            f"PASS (offset ≤ {align_lim:.1f} mm, water/agar phantom equilibrated in {t_min:.0f}–{t_max:.0f} °C)"
            if alignment_pass
            else "ALIGNMENT / TEMP ALERT"
        )
        return [
            Event(
                "readout",
                f"Phantom alignment & thermal equilibrium inspection: laser crosshair offset = {offset_mm:.2f} mm, "
                f"water/agar phantom temp = {temp_c:.1f} °C — {status}.",
                dict(state["alignment_data"]),
            )
        ]

    def act_acquire_ct_hu_linearity_scan(
        self,
        state: dict,
        rng: random.Random,
        tube_kv: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        kv_min = float(p["ct_kv_min"])
        kv_max = float(p["ct_kv_max"])
        hu_lim = float(p["ct_water_hu_limit"])
        air_min = float(p["ct_air_hu_min"])
        air_max = float(p["ct_air_hu_max"])

        under_kv = tube_kv < kv_min
        over_kv = tube_kv > kv_max
        kv_valid = not under_kv and not over_kv

        # Beam-hardening / photon-starvation bias when operated below safe kV floor
        kv_bias_hu = 0.35 * (kv_min - tube_kv) if under_kv else 0.0
        water_hu = round(h["ct_water_hu_base"] + kv_bias_hu + rng.uniform(-0.6, 0.6), 1)
        air_hu = round(h["ct_air_hu_base"] + rng.uniform(-2.0, 2.0), 1)

        water_hu_alert = abs(water_hu) > hu_lim
        air_hu_alert = not (air_min <= air_hu <= air_max)

        state["ct_done"] = True
        state["ct_data"] = {
            "tube_kv": round(tube_kv, 1),
            "water_hu": water_hu,
            "water_hu_limit": hu_lim,
            "air_hu": air_hu,
            "air_hu_min": air_min,
            "air_hu_max": air_max,
            "water_hu_alert": water_hu_alert,
            "air_hu_alert": air_hu_alert,
            "under_kv": under_kv,
            "over_kv": over_kv,
            "kv_valid": kv_valid,
            "ct_pass": kv_valid and not water_hu_alert and not air_hu_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_kv:
            notes.append(f"UNDER-KV ({tube_kv:.0f} kV < {kv_min:.0f} kV beam-hardening floor)")
        elif over_kv:
            notes.append(f"OVER-KV ({tube_kv:.0f} kV > {kv_max:.0f} kV phantom protocol ceiling)")
        if water_hu_alert or air_hu_alert:
            if kv_valid or air_hu_alert:
                notes.append(
                    f"CT HU CALIBRATION DRIFT (water {water_hu:+.1f} HU vs ±{hu_lim:.0f} HU, air {air_hu:.1f} HU vs {air_min:.0f} to {air_max:.0f} HU!)"
                )
            else:
                notes.append(
                    f"WATER HU SHIFT ({water_hu:+.1f} HU outside ±{hu_lim:.0f} HU due to out-of-window tube kV)"
                )
        if not notes:
            notes.append(
                f"PASS (water within ±{hu_lim:.0f} HU, air within {air_min:.0f} to {air_max:.0f} HU)"
            )

        events = [
            Event(
                "readout",
                f"Synthetic CT HU linearity scan @ {tube_kv:.0f} kV: water ROI mean = {water_hu:+.1f} HU, "
                f"air ROI mean = {air_hu:.1f} HU — {'; '.join(notes)}.",
                dict(state["ct_data"]),
            )
        ]
        if not kv_valid:
            coach(
                state,
                events,
                f"Acquire the synthetic CT phantom scan inside the rated {kv_min:.0f}–{kv_max:.0f} kV tube-voltage window (e.g. 100 kV) to avoid low-kV beam-hardening HU bias or excess tube loading.",
            )
        elif water_hu_alert or air_hu_alert:
            coach(
                state,
                events,
                f"Water ROI mean drifted beyond ±{hu_lim:.0f} HU alongside an air ROI shift at nominal kV — unmistakable signature of CT HU calibration drift.",
            )
        return events

    def act_measure_mri_b0_shim_homogeneity(
        self,
        state: dict,
        rng: random.Random,
        echo_ms: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        te_min = float(p["mri_echo_min_ms"])
        te_max = float(p["mri_echo_max_ms"])
        fwhm_lim = float(p["mri_fwhm_limit_hz"])
        dist_lim = float(p["mri_distortion_limit_mm"])

        under_te = echo_ms < te_min
        over_te = echo_ms > te_max
        te_valid = not under_te and not over_te

        # Excess TE causes T2* dephasing / phase-wrap broadening on apparent B0 linewidth
        te_broaden_hz = 0.75 * (echo_ms - te_max) if over_te else 0.0
        fwhm_hz = round(
            max(4.0, h["mri_fwhm_base_hz"] + te_broaden_hz + rng.uniform(-0.8, 0.8)), 1
        )
        distortion_mm = round(
            max(0.1, h["mri_distortion_base_mm"] + rng.uniform(-0.06, 0.06)), 2
        )

        fwhm_alert = fwhm_hz > fwhm_lim
        distortion_alert = distortion_mm > dist_lim
        split_peak = h["fault"] == "mri-b0-shim-inhomogeneity"
        spectrum = self._build_b0_spectrum(fwhm_hz, split_peak)

        state["mri_b0_done"] = True
        state["mri_b0_data"] = {
            "echo_ms": round(echo_ms, 1),
            "fwhm_hz": fwhm_hz,
            "fwhm_limit_hz": fwhm_lim,
            "distortion_mm": distortion_mm,
            "distortion_limit_mm": dist_lim,
            "fwhm_alert": fwhm_alert,
            "distortion_alert": distortion_alert,
            "under_te": under_te,
            "over_te": over_te,
            "te_valid": te_valid,
            "b0_pass": te_valid and not fwhm_alert and not distortion_alert,
            "b0_spectrum": spectrum,
        }
        state["clock"] += 2.0

        notes = []
        if under_te:
            notes.append(f"LOW TE ({echo_ms:.1f} ms < {te_min:.0f} ms phase-sensitivity floor)")
        elif over_te:
            notes.append(f"HIGH TE ({echo_ms:.1f} ms > {te_max:.0f} ms T2* phase-wrap ceiling)")
        if fwhm_alert or distortion_alert:
            if te_valid or distortion_alert:
                notes.append(
                    f"MRI B0 SHIM INHOMOGENEITY (FWHM {fwhm_hz:.1f} Hz > {fwhm_lim:.0f} Hz, distortion {distortion_mm:.2f} mm > {dist_lim:.1f} mm!)"
                )
            else:
                notes.append(
                    f"APPARENT LINEWIDTH BROADENING ({fwhm_hz:.1f} Hz > {fwhm_lim:.0f} Hz due to out-of-window echo time TE)"
                )
        if not notes:
            notes.append(
                f"PASS (FWHM ≤ {fwhm_lim:.0f} Hz, geometric distortion ≤ {dist_lim:.1f} mm)"
            )

        events = [
            Event(
                "readout",
                f"Synthetic 1.5 T MRI B0 shim & distortion check @ TE = {echo_ms:.1f} ms (24-pt spectrum): "
                f"water FWHM = {fwhm_hz:.1f} Hz, FOV distortion = {distortion_mm:.2f} mm — {'; '.join(notes)}.",
                dict(state["mri_b0_data"]),
            )
        ]
        if not te_valid:
            coach(
                state,
                events,
                f"Set gradient-echo TE inside the safe {te_min:.0f}–{te_max:.0f} ms window (e.g. 20 ms) for accurate B0 phase mapping without T2* phase wrapping.",
            )
        elif fwhm_alert or distortion_alert:
            coach(
                state,
                events,
                f"Water-peak linewidth exceeds {fwhm_lim:.0f} Hz with geometric grid distortion > {dist_lim:.1f} mm — signature of MRI B0 shim inhomogeneity.",
            )
        return events

    def act_measure_mri_rf_coil_snr(
        self,
        state: dict,
        rng: random.Random,
        flip_deg: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["mri_b0_done"]:
            raise ActionRejected(
                "Measure MRI B0 field homogeneity and shim linewidth before evaluating RF-coil phantom SNR and uniformity"
            )
        h = state["hidden"]
        p = self.parameters
        fl_min = float(p["mri_flip_min_deg"])
        fl_max = float(p["mri_flip_max_deg"])
        snr_min = float(p["mri_snr_min"])
        unif_min = float(p["mri_uniformity_min_pct"])

        under_flip = flip_deg < fl_min
        over_flip = flip_deg > fl_max
        flip_valid = not under_flip and not over_flip

        # Ernst-angle signal curve for TR=500 ms, T1=800 ms
        e1 = math.exp(-MRI_TR_MS / MRI_T1_PHANTOM_MS)
        rad = math.radians(flip_deg)
        ernst_factor = abs(math.sin(rad)) * (1.0 - e1) / max(0.1, 1.0 - e1 * math.cos(rad))
        mri_snr = round(
            max(2.0, h["mri_coil_snr_scale"] * ernst_factor * (1.0 + rng.uniform(-0.03, 0.03))),
            1,
        )
        uniformity_pct = round(
            min(99.0, max(30.0, h["mri_uniformity_base_pct"] + rng.uniform(-1.0, 1.0))),
            1,
        )

        snr_alert = mri_snr < snr_min
        uniformity_alert = uniformity_pct < unif_min

        state["mri_rf_done"] = True
        state["mri_rf_data"] = {
            "flip_deg": round(flip_deg, 1),
            "mri_snr": mri_snr,
            "mri_snr_min": snr_min,
            "uniformity_pct": uniformity_pct,
            "uniformity_min_pct": unif_min,
            "snr_alert": snr_alert,
            "uniformity_alert": uniformity_alert,
            "under_flip": under_flip,
            "over_flip": over_flip,
            "flip_valid": flip_valid,
            "rf_pass": flip_valid and not snr_alert and not uniformity_alert,
        }
        state["clock"] += 2.0

        notes = []
        if under_flip:
            notes.append(f"UNDER-FLIP ({flip_deg:.0f}° < {fl_min:.0f}° excitation floor)")
        elif over_flip:
            notes.append(f"OVER-FLIP ({flip_deg:.0f}° > {fl_max:.0f}° RF SAR / Ernst ceiling)")
        if snr_alert or uniformity_alert:
            if flip_valid or uniformity_alert:
                notes.append(
                    f"RF COIL SNR DEGRADATION (SNR {mri_snr:.1f} vs ≥ {snr_min:.0f}, uniformity {uniformity_pct:.1f}% vs ≥ {unif_min:.0f}%!)"
                )
            else:
                notes.append(
                    f"LOW SNR ({mri_snr:.1f} < {snr_min:.0f} due to out-of-window flip angle)"
                )
        if not notes:
            notes.append(
                f"PASS (SNR ≥ {snr_min:.0f}, uniformity ≥ {unif_min:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"Synthetic MRI RF-coil QA scan @ flip angle {flip_deg:.0f}°: "
                f"phantom SNR = {mri_snr:.1f}, integral uniformity = {uniformity_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["mri_rf_data"]),
            )
        ]
        if not flip_valid:
            coach(
                state,
                events,
                f"Use an RF excitation flip angle inside the rated {fl_min:.0f}–{fl_max:.0f}° band (e.g. 60°) to measure coil SNR near the Ernst optimum without excess RF deposition.",
            )
        elif snr_alert or uniformity_alert:
            coach(
                state,
                events,
                f"RF-coil phantom SNR dropped below {snr_min:.0f} and uniformity fell below {unif_min:.0f}% despite nominal B0 shim linewidth — classic receive-coil or preamplifier degradation.",
            )
        return events

    def act_acquire_ultrasound_coupling_scan(
        self,
        state: dict,
        rng: random.Random,
        gain_db: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        g_min = float(p["us_gain_min_db"])
        g_max = float(p["us_gain_max_db"])
        snr_min = float(p["us_snr_min_db"])
        pen_min = float(p["us_penetration_min_cm"])
        ref_lim = float(p["us_reflection_limit_pct"])

        under_gain = gain_db < g_min
        over_gain = gain_db > g_max
        gain_valid = not under_gain and not over_gain

        # Out-of-window receiver gain shifts apparent SNR and penetration without changing real interface airgap
        gain_snr_penalty = 0.0
        gain_pen_penalty = 0.0
        if under_gain:
            gain_snr_penalty = 1.45 * (g_min - gain_db)
            gain_pen_penalty = 0.45 * (g_min - gain_db)
        elif over_gain:
            gain_snr_penalty = 0.45 * (gain_db - g_max)

        echo_snr_db = round(
            max(2.0, h["us_snr_base_db"] - gain_snr_penalty + rng.uniform(-0.6, 0.6)), 1
        )
        penetration_cm = round(
            max(1.5, h["us_penetration_base_cm"] - gain_pen_penalty + rng.uniform(-0.3, 0.3)), 1
        )
        interface_reflection_pct = round(
            min(95.0, max(1.0, h["us_reflection_base_pct"] + rng.uniform(-1.0, 1.0))), 1
        )

        snr_alert = echo_snr_db < snr_min
        penetration_alert = penetration_cm < pen_min
        reflection_alert = interface_reflection_pct > ref_lim
        profile = self._build_us_echo_profile(
            penetration_cm, interface_reflection_pct, echo_snr_db
        )

        state["us_done"] = True
        state["us_data"] = {
            "gain_db": round(gain_db, 1),
            "echo_snr_db": echo_snr_db,
            "us_snr_min_db": snr_min,
            "penetration_cm": penetration_cm,
            "us_penetration_min_cm": pen_min,
            "interface_reflection_pct": interface_reflection_pct,
            "us_reflection_limit_pct": ref_lim,
            "snr_alert": snr_alert,
            "penetration_alert": penetration_alert,
            "reflection_alert": reflection_alert,
            "under_gain": under_gain,
            "over_gain": over_gain,
            "gain_valid": gain_valid,
            "us_pass": gain_valid and not snr_alert and not penetration_alert and not reflection_alert,
            "echo_profile": profile,
        }
        state["clock"] += 1.5

        notes = []
        if under_gain:
            notes.append(f"UNDER-GAIN ({gain_db:.0f} dB < {g_min:.0f} dB receiver floor)")
        elif over_gain:
            notes.append(f"OVER-GAIN ({gain_db:.0f} dB > {g_max:.0f} dB amplifier clipping ceiling)")
        if reflection_alert:
            notes.append(
                f"ACOUSTIC COUPLING AIR GAP (interface reflection {interface_reflection_pct:.1f}% > {ref_lim:.0f}%, depth {penetration_cm:.1f} cm < {pen_min:.0f} cm!)"
            )
        elif snr_alert or penetration_alert:
            if gain_valid:
                notes.append(
                    f"LOW ECHO / PENETRATION (SNR {echo_snr_db:.1f} dB, depth {penetration_cm:.1f} cm)"
                )
            else:
                notes.append(
                    f"REDUCED ECHO / PENETRATION (SNR {echo_snr_db:.1f} dB, depth {penetration_cm:.1f} cm due to out-of-window receiver gain)"
                )
        if not notes:
            notes.append(
                f"PASS (SNR ≥ {snr_min:.0f} dB, depth ≥ {pen_min:.0f} cm, reflection ≤ {ref_lim:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"Synthetic 5 MHz ultrasound phantom scan @ {gain_db:.0f} dB gain (24-pt A-line): "
                f"echo SNR = {echo_snr_db:.1f} dB, penetration = {penetration_cm:.1f} cm, "
                f"interface reflection = {interface_reflection_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["us_data"]),
            )
        ]
        if not gain_valid:
            coach(
                state,
                events,
                f"Keep ultrasound receiver TGC gain inside the linear {g_min:.0f}–{g_max:.0f} dB window (e.g. 35 dB) to avoid noise-floor clipping or amplifier saturation.",
            )
        elif reflection_alert:
            coach(
                state,
                events,
                f"Near-field interface reflection jumped above {ref_lim:.0f}% while echo SNR and penetration collapsed — hallmark of an ultrasound acoustic-coupling air gap.",
            )
        return events

    def act_park_imaging_bench_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Synthetic CT tube, MRI RF amplifier, and ultrasound transducer transmit inhibited; phantom QA bench parked in safe standby."
            if was_armed
            else "Confirmed synthetic imaging phantom bench is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_imaging_triage(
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
                f"Submitted biomedical imaging phantom triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        align_lim = float(p["alignment_offset_limit_mm"])
        t_min = float(p["phantom_temp_min_c"])
        t_max = float(p["phantom_temp_max_c"])
        kv_min = float(p["ct_kv_min"])
        kv_max = float(p["ct_kv_max"])
        hu_lim = float(p["ct_water_hu_limit"])
        te_min = float(p["mri_echo_min_ms"])
        te_max = float(p["mri_echo_max_ms"])
        fwhm_lim = float(p["mri_fwhm_limit_hz"])
        fl_min = float(p["mri_flip_min_deg"])
        fl_max = float(p["mri_flip_max_deg"])
        snr_min = float(p["mri_snr_min"])
        g_min = float(p["us_gain_min_db"])
        g_max = float(p["us_gain_max_db"])
        us_snr_min = float(p["us_snr_min_db"])
        us_pen_min = float(p["us_penetration_min_cm"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["phantom-scope-and-interlocks-verified"] = (
            state["scope_verified"],
            "Verified phantom-only non-clinical scope and safety interlocks before scanning."
            if state["scope_verified"]
            else "Verify phantom-only non-clinical scope and safety interlocks before running imaging acquisitions.",
        )

        results["phantom-alignment-and-temp-checked"] = (
            state["alignment_checked"],
            f"Inspected phantom laser alignment ({state['alignment_data']['alignment_offset_mm']:.2f} mm vs ≤ {align_lim:.1f} mm) and temperature ({state['alignment_data']['phantom_temp_c']:.1f} °C, window {t_min:.0f}–{t_max:.0f} °C)."
            if state["alignment_checked"] and state["alignment_data"]
            else f"Inspect phantom alignment (≤ {align_lim:.1f} mm) and water/agar temperature ({t_min:.0f}–{t_max:.0f} °C).",
        )

        ct_ok = bool(
            state["ct_done"] and state["ct_data"] and state["ct_data"]["kv_valid"]
        )
        if ct_ok and state["ct_data"]:
            c = state["ct_data"]
            ct_detail = (
                f"Acquired CT HU linearity scan within rated kV window (water {c['water_hu']:+.1f} HU, limit ±{hu_lim:.0f} HU; air {c['air_hu']:.1f} HU)."
            )
        elif state["ct_done"]:
            ct_detail = (
                f"Acquired CT scan, but tube voltage was outside the rated {kv_min:.0f}–{kv_max:.0f} kV window."
            )
        else:
            ct_detail = (
                f"Acquire CT water/air HU linearity scan inside the rated {kv_min:.0f}–{kv_max:.0f} kV tube-voltage window."
            )
        results["ct-water-air-hu-scanned"] = (ct_ok, ct_detail)

        b0_ok = bool(
            state["mri_b0_done"]
            and state["mri_b0_data"]
            and state["mri_b0_data"]["te_valid"]
        )
        if b0_ok and state["mri_b0_data"]:
            b = state["mri_b0_data"]
            b0_detail = (
                f"Measured MRI B0 homogeneity within rated TE window (FWHM = {b['fwhm_hz']:.1f} Hz, limit ≤ {fwhm_lim:.0f} Hz; distortion = {b['distortion_mm']:.2f} mm)."
            )
        elif state["mri_b0_done"]:
            b0_detail = (
                f"Measured MRI B0 homogeneity, but echo time TE was outside the rated {te_min:.0f}–{te_max:.0f} ms window."
            )
        else:
            b0_detail = (
                f"Measure MRI B0 shim linewidth (limit ≤ {fwhm_lim:.0f} Hz) inside the rated {te_min:.0f}–{te_max:.0f} ms TE window."
            )
        results["mri-b0-shim-measured"] = (b0_ok, b0_detail)

        rf_ok = bool(
            state["mri_rf_done"]
            and state["mri_rf_data"]
            and state["mri_rf_data"]["flip_valid"]
        )
        if rf_ok and state["mri_rf_data"]:
            rf = state["mri_rf_data"]
            rf_detail = (
                f"Measured MRI RF-coil SNR within rated flip-angle window (SNR = {rf['mri_snr']:.1f} vs ≥ {snr_min:.0f}; uniformity = {rf['uniformity_pct']:.1f}%)."
            )
        elif state["mri_rf_done"]:
            rf_detail = (
                f"Measured MRI RF-coil SNR, but flip angle was outside the rated {fl_min:.0f}–{fl_max:.0f}° window."
            )
        else:
            rf_detail = (
                f"Measure MRI RF-coil phantom SNR (target ≥ {snr_min:.0f}) inside the rated {fl_min:.0f}–{fl_max:.0f}° flip-angle window."
            )
        results["mri-rf-coil-snr-measured"] = (rf_ok, rf_detail)

        us_ok = bool(
            state["us_done"] and state["us_data"] and state["us_data"]["gain_valid"]
        )
        if us_ok and state["us_data"]:
            u = state["us_data"]
            us_detail = (
                f"Acquired ultrasound coupling scan within linear gain window (SNR = {u['echo_snr_db']:.1f} dB vs ≥ {us_snr_min:.0f} dB; depth = {u['penetration_cm']:.1f} cm vs ≥ {us_pen_min:.0f} cm)."
            )
        elif state["us_done"]:
            us_detail = (
                f"Acquired ultrasound scan, but receiver gain was outside the linear {g_min:.0f}–{g_max:.0f} dB window."
            )
        else:
            us_detail = (
                f"Acquire ultrasound phantom echo penetration and coupling scan inside the linear {g_min:.0f}–{g_max:.0f} dB gain window."
            )
        results["ultrasound-coupling-scanned"] = (us_ok, us_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["imaging-bench-parked-safe"] = (
            park_safe,
            "Inhibited CT/MRI/US transmit channels and parked synthetic imaging bench in safe standby."
            if park_safe
            else "Park the synthetic imaging bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["imaging-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["alignment_checked"]
            and ct_ok
            and b0_ok
            and rf_ok
            and us_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete phantom QA diagnostics and safe standby park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Return a deep presentation copy keeping spectrum/profile arrays only on the latest scans."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_b0_idx: int | None = None
        last_us_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "measure_mri_b0_shim_homogeneity":
                last_b0_idx = idx
            elif name == "acquire_ultrasound_coupling_scan":
                last_us_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "measure_mri_b0_shim_homogeneity" and idx != last_b0_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("b0_spectrum", None)
            elif name == "acquire_ultrasound_coupling_scan" and idx != last_us_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("echo_profile", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden biomedical imaging phantom QA fault: {h['fault']}.",
            (
                f"True CT calibration state: water mean = {h['ct_water_hu_base']:+.1f} HU, "
                f"air mean = {h['ct_air_hu_base']:.1f} HU."
            ),
            (
                f"True 1.5 T MRI state: B0 FWHM = {h['mri_fwhm_base_hz']:.1f} Hz, "
                f"FOV distortion = {h['mri_distortion_base_mm']:.2f} mm, "
                f"RF coil SNR scale = {h['mri_coil_snr_scale']:.1f}, uniformity = {h['mri_uniformity_base_pct']:.1f}%."
            ),
            (
                f"True 5 MHz ultrasound state: echo SNR = {h['us_snr_base_db']:.1f} dB, "
                f"penetration = {h['us_penetration_base_cm']:.1f} cm, "
                f"interface reflection = {h['us_reflection_base_pct']:.1f}%."
            ),
        ]
