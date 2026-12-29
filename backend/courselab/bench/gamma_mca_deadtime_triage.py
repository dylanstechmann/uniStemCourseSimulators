"""Synthetic gamma-ray MCA calibration, dead-time, pileup & Currie MDA triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "gain-calibration-drift",
    "deadtime-pileup-overload",
    "elevated-background-mda-failure",
)

EXPECTED_FINDING = {
    "none": "nominal-calibrated-mda-pass",
    "gain-calibration-drift": "gain-calibration-drift",
    "deadtime-pileup-overload": "deadtime-pileup-overload",
    "elevated-background-mda-failure": "elevated-background-mda-failure",
}

EXPECTED_CORRECTIVE_ACTION = {
    "none": "accept-spectrum-and-release",
    "gain-calibration-drift": "recalibrate-gain-and-reacquire",
    "deadtime-pileup-overload": "increase-standoff-or-shorten-shaping",
    "elevated-background-mda-failure": "remediate-shielding-background-and-recount",
}

SPECTRUM_BINS = 64
CHANNEL_MAX = 1600.0
BIN_WIDTH_CH = CHANNEL_MAX / SPECTRUM_BINS  # 25 ch/bin


def _gaussian(x: float, mu: float, sigma: float) -> float:
    z = (x - mu) / sigma
    return math.exp(-0.5 * z * z)


def _roi_overlap_fraction(peak_ch: float, sigma_ch: float, low_ch: float, high_ch: float) -> float:
    """Fraction of a Gaussian photopeak captured inside [low_ch, high_ch]."""
    root2 = math.sqrt(2.0) * sigma_ch
    return 0.5 * (math.erf((high_ch - peak_ch) / root2) - math.erf((low_ch - peak_ch) / root2))


class GammaMcaDeadtimeTriageModel(ProtocolModel):
    protocol_id = "gamma-spectroscopy-mca-deadtime-triage"
    latest_only_readout_fields = {
        "acquire_background_spectrum": "spectrum_bins",
        "run_check_source_energy_cal": "spectrum_bins",
        "measure_sample_spectrum": "spectrum_bins",
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "hv-interlock-verified-first",
            "background-spectrum-acquired",
            "energy-calibration-checked",
            "sample-spectrum-acquired",
            "deadtime-and-pileup-audited",
            "currie-mda-evaluated",
            "hv-bias-parked-safe",
            "mca-fault-classified",
            "corrective-action-safe",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Channel-per-keV gain factor (nominal 1.000 ch/keV; drift sags by ~10-13%)
        if fault == "gain-calibration-drift":
            gain_ch_per_kev = round(rng.uniform(0.872, 0.896), 4)
            zero_offset_ch = round(rng.uniform(-4.0, 2.0), 2)
        else:
            gain_ch_per_kev = round(rng.uniform(0.995, 1.005), 4)
            zero_offset_ch = round(rng.uniform(-1.8, 1.8), 2)

        # Ambient background count rate inside nominal 662 keV ROI (cps)
        if fault == "elevated-background-mda-failure":
            bg_roi_cps = round(rng.uniform(7.20, 8.90), 3)
            bg_total_cps = round(bg_roi_cps * rng.uniform(16.0, 19.0), 1)
        else:
            bg_roi_cps = round(rng.uniform(0.72, 0.88), 3)
            bg_total_cps = round(bg_roi_cps * rng.uniform(18.0, 22.0), 1)

        # Synthetic 662 keV analyte activity (Bq) and broad matrix total count rate at 10 cm (cps)
        if fault == "deadtime-pileup-overload":
            sample_activity_bq = round(rng.uniform(380.0, 520.0), 1)
            matrix_total_cps_10cm = round(rng.uniform(32000.0, 39000.0), 1)
        elif fault == "elevated-background-mda-failure":
            sample_activity_bq = round(rng.uniform(1.40, 1.72), 2)
            matrix_total_cps_10cm = round(rng.uniform(1600.0, 2300.0), 1)
        else:
            sample_activity_bq = round(rng.uniform(9.0, 13.5), 2)
            matrix_total_cps_10cm = round(rng.uniform(2100.0, 2900.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "gain_ch_per_kev": gain_ch_per_kev,
                "zero_offset_ch": zero_offset_ch,
                "bg_roi_cps": bg_roi_cps,
                "bg_total_cps": bg_total_cps,
                "sample_activity_bq": sample_activity_bq,
                "matrix_total_cps_10cm": matrix_total_cps_10cm,
            },
            "hv_interlock_verified": False,
            "hv_enabled": False,
            "hv_bias_v": 0.0,
            "hv_parked": False,
            "bg_acquired": False,
            "bg_data": None,
            "cal_checked": False,
            "cal_data": None,
            "sample_acquired": False,
            "sample_data": None,
            "overload_observed": False,
            "deadtime_checked": False,
            "deadtime_data": None,
            "currie_computed": False,
            "currie_data": None,
            "latest_spectrum": None,
            "report": None,
        }

    # Internal synthetic MCA physics ------------------------------------------

    def _peak_channel(self, hidden: dict, energy_kev: float) -> float:
        return hidden["gain_ch_per_kev"] * energy_kev + hidden["zero_offset_ch"]

    def _deadtime_us(self, shaping_time_us: float) -> float:
        return float(self.parameters["adc_base_deadtime_us"]) + 6.0 * shaping_time_us

    def _efficiency_at_distance(self, distance_cm: float) -> float:
        d_nom = float(self.parameters["nominal_distance_cm"])
        eps_nom = float(self.parameters["photopeak_efficiency_10cm"])
        return eps_nom * (d_nom / distance_cm) ** 2

    def _build_histogram(
        self,
        *,
        kind: str,
        bg_roi_cps: float,
        live_time_s: float,
        peak662_ch: float | None = None,
        peak662_net_counts: float = 0.0,
        peak1332_ch: float | None = None,
        peak1332_net_counts: float = 0.0,
        pileup_ratio_pct: float = 0.0,
        rng: random.Random,
    ) -> list[int]:
        """Generate a 64-bin synthetic MCA histogram over channels 0–1600 (25 ch/bin)."""
        bins: list[int] = []
        # ROI spans 84 channels (~3.36 bins); scale baseline continuum smoothly with channel
        base_per_bin = (bg_roi_cps * live_time_s) / 3.36
        sigma_662 = 22.0
        sigma_1332 = 30.0
        for i in range(SPECTRUM_BINS):
            ch_mid = (i + 0.5) * BIN_WIDTH_CH
            # Smooth exponential-like ambient background continuum
            bg_shape = 1.9 * math.exp(-ch_mid / 520.0) + 0.42
            val = base_per_bin * bg_shape

            if peak662_ch is not None and peak662_net_counts > 0.0:
                # Photopeak Gaussian
                peak_density = (BIN_WIDTH_CH / (math.sqrt(2.0 * math.pi) * sigma_662)) * _gaussian(
                    ch_mid, peak662_ch, sigma_662
                )
                val += peak662_net_counts * peak_density
                # Compton shelf below Compton edge (~0.72 * peak662_ch)
                compton_edge = 0.72 * peak662_ch
                if ch_mid < compton_edge + 35.0:
                    edge_roll = 1.0 / (1.0 + math.exp((ch_mid - compton_edge) / 14.0))
                    backscatter = 0.45 * _gaussian(ch_mid, 0.30 * peak662_ch, 34.0)
                    val += (peak662_net_counts * 0.038) * (edge_roll + backscatter)
                # Pileup sum-peak shoulder near 2 * peak662_ch if pileup is significant
                if pileup_ratio_pct > 0.5:
                    sum_ch = min(CHANNEL_MAX - 40.0, 2.0 * peak662_ch)
                    sum_counts = peak662_net_counts * (pileup_ratio_pct / 100.0) * 1.15
                    sum_density = (BIN_WIDTH_CH / (math.sqrt(2.0 * math.pi) * 42.0)) * _gaussian(
                        ch_mid, sum_ch, 42.0
                    )
                    tail = (
                        (peak662_net_counts * (pileup_ratio_pct / 100.0) * 0.015)
                        if peak662_ch + 20.0 < ch_mid < sum_ch
                        else 0.0
                    )
                    val += sum_counts * sum_density + tail

            if peak1332_ch is not None and peak1332_net_counts > 0.0:
                peak2_density = (BIN_WIDTH_CH / (math.sqrt(2.0 * math.pi) * sigma_1332)) * _gaussian(
                    ch_mid, peak1332_ch, sigma_1332
                )
                val += peak1332_net_counts * peak2_density

            jitter = 1.0 + rng.uniform(-0.04, 0.04)
            bins.append(max(1, int(round(val * jitter))))
        return bins

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        if state["hv_enabled"]:
            hv_str = f"ENABLED ({state['hv_bias_v']:.0f} V) — interlock PASS"
        elif state["hv_parked"]:
            hv_str = "PARKED SAFE (0 V) — standby"
        else:
            hv_str = "OFF (0 V) — interlock not verified"

        if state["bg_data"]:
            bg = state["bg_data"]
            bg_flag = " [ELEVATED]" if bg["elevated_bg"] else " (nominal)"
            bg_str = f"{bg['bg_roi_cps']:.2f} cps in ROI (N_b={bg['bg_roi_counts']} in {bg['live_time_s']:g} s){bg_flag}"
        else:
            bg_str = "not acquired"

        if state["cal_data"]:
            cal = state["cal_data"]
            cal_flag = "PASS" if cal["cal_pass"] else "DRIFT ALERT"
            cal_str = (
                f"662→ch {cal['ch_662']:.1f} ({cal['offset_662_kev']:+.1f} keV), "
                f"1332→ch {cal['ch_1332']:.1f}, slope {cal['slope_kev_per_ch']:.3f} keV/ch ({cal_flag})"
            )
        else:
            cal_str = "not run"

        if state["sample_data"]:
            smp = state["sample_data"]
            smp_str = (
                f"{smp['distance_cm']:g} cm, {smp['shaping_time_us']:g} µs, "
                f"LT {smp['live_time_s']:g} s (RT {smp['real_time_s']:.1f} s), "
                f"peak ch {smp['peak_channel']:.1f}, gross ROI {smp['gross_roi_counts']}"
            )
        else:
            smp_str = "not acquired"

        if state["deadtime_data"]:
            dt = state["deadtime_data"]
            dt_flag = "PASS" if dt["deadtime_pass"] and dt["pileup_pass"] else "OVERLOAD ALERT"
            dt_str = (
                f"DT {dt['deadtime_pct']:.1f}% (LT {dt['livetime_pct']:.1f}%), "
                f"pileup {dt['pileup_ratio_pct']:.1f}% ({dt_flag})"
            )
        else:
            dt_str = "not checked"

        if state["currie_data"]:
            cur = state["currie_data"]
            mda_flag = "PASS" if cur["mda_pass"] else "FAIL / < MDA"
            cur_str = (
                f"net {cur['net_roi_cps']:.2f} cps, Lc {cur['lc_counts']:.1f}, "
                f"Ld {cur['ld_counts']:.1f}, MDA {cur['mda_bq']:.2f} Bq ({mda_flag})"
            )
        else:
            cur_str = "not computed"

        panels = [
            {
                "title": "Synthetic gamma MCA bench",
                "rows": [
                    ["HV bias & interlock", hv_str],
                    ["Paired blank background", bg_str],
                    ["Dual-line energy calibration", cal_str],
                    ["Sample MCA acquisition", smp_str],
                    ["Dead-time & pileup check", dt_str],
                    ["Currie Lc / Ld & MDA", cur_str],
                ],
            }
        ]

        if state["latest_spectrum"]:
            spec = state["latest_spectrum"]
            panels.append(
                {
                    "title": "Latest MCA spectrum telemetry",
                    "rows": [
                        ["Active spectrum source", spec["source_label"]],
                        [
                            "Fixed 662 keV ROI window",
                            f"ch {int(p['roi_low_ch'])}–{int(p['roi_high_ch'])} (nominal 662 ± 42 keV)",
                        ],
                        ["Observed peak channel", spec["peak_summary"]],
                        [
                            "Live-time / dead-time",
                            f"LT {spec['livetime_pct']:.1f}% / DT {spec['deadtime_pct']:.1f}%",
                        ],
                        ["ROI count rate", spec["roi_rate_summary"]],
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_hv_and_interlock_status(self, state: dict, rng: random.Random) -> list[Event]:
        hv_v = float(self.parameters["nominal_hv_bias_v"])
        state["hv_interlock_verified"] = True
        state["hv_enabled"] = True
        state["hv_bias_v"] = hv_v
        state["hv_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"HV interlock continuity verified CLOSED; synthetic detector bias ramped smoothly to {hv_v:.0f} V plateau (leakage current nominal).",
                {"hv_bias_v": hv_v, "interlock_ok": True, "hv_enabled": True},
            )
        ]

    def _require_hv_ready(self, state: dict) -> None:
        if not state["hv_interlock_verified"] or not state["hv_enabled"]:
            raise ActionRejected(
                "Verify the HV interlock and ramp synthetic HV bias to 900 V before acquiring MCA spectra"
            )

    def act_acquire_background_spectrum(
        self,
        state: dict,
        rng: random.Random,
        live_time_s: float,
    ) -> list[Event]:
        self._require_hv_ready(state)
        h = state["hidden"]
        p = self.parameters
        tau_s = self._deadtime_us(2.0) * 1e-6
        r_tot_b = h["bg_total_cps"]
        dt_frac = (r_tot_b * tau_s) / (1.0 + r_tot_b * tau_s)
        lt_frac = 1.0 - dt_frac
        real_time_s = round(live_time_s / lt_frac, 2)

        expected_nb = h["bg_roi_cps"] * live_time_s
        jitter = rng.uniform(-0.22, 0.22) * math.sqrt(max(expected_nb, 1.0))
        n_b = max(1, int(round(expected_nb + jitter)))
        bg_roi_cps = round(n_b / live_time_s, 3)
        elevated = bg_roi_cps > float(p["nominal_bg_roi_max_cps"])

        bins = self._build_histogram(
            kind="background",
            bg_roi_cps=bg_roi_cps,
            live_time_s=live_time_s,
            rng=rng,
        )

        state["bg_acquired"] = True
        state["bg_data"] = {
            "live_time_s": live_time_s,
            "real_time_s": real_time_s,
            "bg_roi_counts": n_b,
            "bg_roi_cps": bg_roi_cps,
            "deadtime_pct": round(dt_frac * 100.0, 2),
            "livetime_pct": round(lt_frac * 100.0, 2),
            "elevated_bg": elevated,
        }
        state["latest_spectrum"] = {
            "kind": "background",
            "source_label": "Paired blank background",
            "peak_summary": "none (blank continuum)",
            "livetime_pct": round(lt_frac * 100.0, 2),
            "deadtime_pct": round(dt_frac * 100.0, 2),
            "roi_rate_summary": f"{bg_roi_cps:.2f} cps blank ROI",
        }
        state["clock"] += round(live_time_s / 60.0, 2)

        status = (
            f"ELEVATED AMBIENT BACKGROUND (> {p['nominal_bg_roi_max_cps']:g} cps limit — check shielding/stray source!)"
            if elevated
            else f"within nominal background band (≤ {p['nominal_bg_roi_max_cps']:g} cps)"
        )
        events = [
            Event(
                "readout",
                f"Paired blank background acquired for LT = {live_time_s:g} s (RT = {real_time_s:.1f} s, DT = {dt_frac * 100.0:.2f}%): "
                f"ROI counts N_b = {n_b}, blank rate = {bg_roi_cps:.2f} cps — {status}.",
                {
                    "spectrum_kind": "background",
                    "live_time_s": live_time_s,
                    "real_time_s": real_time_s,
                    "bg_roi_counts": n_b,
                    "bg_roi_cps": bg_roi_cps,
                    "deadtime_pct": round(dt_frac * 100.0, 2),
                    "livetime_pct": round(lt_frac * 100.0, 2),
                    "elevated_bg": elevated,
                    "spectrum_bins": bins,
                },
            )
        ]
        if elevated:
            coach(
                state,
                events,
                "Ambient ROI background is severely elevated; continue checking energy calibration, sample spectrum, dead-time, and Currie MDA to confirm whether background inflates MDA above the 2.50 Bq ceiling.",
            )
        return events

    def act_run_check_source_energy_cal(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_hv_ready(state)
        h = state["hidden"]
        p = self.parameters
        e_low = float(p["cal_low_kev"])
        e_high = float(p["cal_high_kev"])
        tol = float(p["cal_offset_tolerance_kev"])

        ch_662 = round(self._peak_channel(h, e_low) + rng.uniform(-0.8, 0.8), 1)
        ch_1332 = round(self._peak_channel(h, e_high) + rng.uniform(-1.1, 1.1), 1)
        # Apparent energies under the nominal 1.000 keV/ch calibration map
        offset_662_kev = round(ch_662 - e_low, 1)
        offset_1332_kev = round(ch_1332 - e_high, 1)
        slope_kev_per_ch = round((e_high - e_low) / (ch_1332 - ch_662), 4)
        intercept_kev = round(e_low - slope_kev_per_ch * ch_662, 1)
        fwhm_pct = round(rng.uniform(7.1, 7.7), 2)
        cal_pass = abs(offset_662_kev) <= tol and abs(offset_1332_kev) <= (2.0 * tol)

        bins = self._build_histogram(
            kind="check-source",
            bg_roi_cps=h["bg_roi_cps"],
            live_time_s=120.0,
            peak662_ch=ch_662,
            peak662_net_counts=18000.0,
            peak1332_ch=ch_1332,
            peak1332_net_counts=12000.0,
            pileup_ratio_pct=0.4,
            rng=rng,
        )

        state["cal_checked"] = True
        state["cal_data"] = {
            "ch_662": ch_662,
            "ch_1332": ch_1332,
            "offset_662_kev": offset_662_kev,
            "offset_1332_kev": offset_1332_kev,
            "slope_kev_per_ch": slope_kev_per_ch,
            "intercept_kev": intercept_kev,
            "fwhm_662_pct": fwhm_pct,
            "cal_pass": cal_pass,
        }
        state["latest_spectrum"] = {
            "kind": "check-source",
            "source_label": "Synthetic dual-line check source (662 & 1332 keV)",
            "peak_summary": f"ch {ch_662:.1f} ({offset_662_kev:+.1f} keV) & ch {ch_1332:.1f}",
            "livetime_pct": 97.6,
            "deadtime_pct": 2.4,
            "roi_rate_summary": f"662 keV FWHM {fwhm_pct:.2f}% ({'PASS' if cal_pass else 'DRIFT'})",
        }
        state["clock"] += 2.0

        status = (
            f"PASS (within ±{tol:g} keV tolerance)"
            if cal_pass
            else f"OUT OF TOLERANCE (gain drift > ±{tol:g} keV — 662 keV peak shifted outside fixed ROI ch {int(p['roi_low_ch'])}–{int(p['roi_high_ch'])}!)"
        )
        events = [
            Event(
                "readout",
                f"Dual-line synthetic calibration (120 s LT): 662 keV line at ch {ch_662:.1f} (offset {offset_662_kev:+.1f} keV), "
                f"1332 keV line at ch {ch_1332:.1f} (offset {offset_1332_kev:+.1f} keV); "
                f"fitted slope = {slope_kev_per_ch:.4f} keV/ch, intercept = {intercept_kev:+.1f} keV, FWHM(662) = {fwhm_pct:.2f}% — {status}.",
                {
                    "spectrum_kind": "check-source",
                    "ch_662": ch_662,
                    "ch_1332": ch_1332,
                    "offset_662_kev": offset_662_kev,
                    "offset_1332_kev": offset_1332_kev,
                    "slope_kev_per_ch": slope_kev_per_ch,
                    "intercept_kev": intercept_kev,
                    "fwhm_662_pct": fwhm_pct,
                    "cal_pass": cal_pass,
                    "spectrum_bins": bins,
                },
            )
        ]
        if not cal_pass:
            coach(
                state,
                events,
                "Amplifier/PMT gain has drifted so the 662 keV photopeak falls outside the fixed ROI. Complete the sample, dead-time, Currie, and HV-park checks, then diagnose gain-calibration-drift and choose recalibrate-gain-and-reacquire.",
            )
        return events

    def act_measure_sample_spectrum(
        self,
        state: dict,
        rng: random.Random,
        distance_cm: float,
        shaping_time_us: str,
        live_time_s: float,
    ) -> list[Event]:
        self._require_hv_ready(state)
        h = state["hidden"]
        p = self.parameters
        shaping_us = float(shaping_time_us)
        d_nom = float(p["nominal_distance_cm"])
        geom_scale = (d_nom / distance_cm) ** 2
        eps = self._efficiency_at_distance(distance_cm)
        p_gamma = float(p["emission_probability"])

        # True total input pulse rate (ambient + scaled sample matrix + sample 662 peak)
        r_total_true = h["bg_total_cps"] + h["matrix_total_cps_10cm"] * geom_scale
        tau_us = self._deadtime_us(shaping_us)
        tau_s = tau_us * 1e-6

        # Non-paralyzable MCA dead-time model: m = R / (1 + R*tau), LT/RT = 1 / (1 + R*tau)
        obs_total_cps = r_total_true / (1.0 + r_total_true * tau_s)
        lt_frac = 1.0 / (1.0 + r_total_true * tau_s)
        dt_frac = 1.0 - lt_frac
        real_time_s = round(live_time_s / lt_frac, 2)

        # Random coincidence pileup probability within resolving window ~ 2 * shaping_time_us
        tau_pileup_s = shaping_us * 1e-6
        pileup_frac = 1.0 - math.exp(-2.0 * r_total_true * tau_pileup_s)
        pileup_ratio_pct = round(pileup_frac * 100.0, 2)
        pileup_survival = math.exp(-2.0 * r_total_true * tau_pileup_s)

        # Observed 662 keV photopeak channel and fraction captured inside fixed ROI [620, 704]
        peak_ch = round(self._peak_channel(h, float(p["cal_low_kev"])) + rng.uniform(-0.9, 0.9), 1)
        roi_capture = _roi_overlap_fraction(
            peak_ch,
            22.0,
            float(p["roi_low_ch"]),
            float(p["roi_high_ch"]),
        )

        # Expected photopeak counts in full peak and inside fixed ROI over preset live_time_s
        true_peak_rate_cps = h["sample_activity_bq"] * eps * p_gamma * pileup_survival
        expected_roi_net = true_peak_rate_cps * roi_capture * live_time_s
        expected_roi_bg = h["bg_roi_cps"] * live_time_s
        expected_gross_roi = expected_roi_bg + expected_roi_net
        jitter = rng.uniform(-0.22, 0.22) * math.sqrt(max(expected_gross_roi, 1.0))
        gross_roi_counts = max(1, int(round(expected_gross_roi + jitter)))
        gross_roi_cps = round(gross_roi_counts / live_time_s, 3)

        dt_pct = round(dt_frac * 100.0, 2)
        lt_pct = round(lt_frac * 100.0, 2)
        if dt_pct >= float(p["deadtime_limit_pct"]) or pileup_ratio_pct > float(p["pileup_ratio_limit_pct"]):
            state["overload_observed"] = True

        bins = self._build_histogram(
            kind="sample",
            bg_roi_cps=h["bg_roi_cps"],
            live_time_s=live_time_s,
            peak662_ch=peak_ch,
            peak662_net_counts=max(20.0, true_peak_rate_cps * live_time_s),
            pileup_ratio_pct=pileup_ratio_pct,
            rng=rng,
        )

        state["sample_acquired"] = True
        state["sample_data"] = {
            "distance_cm": distance_cm,
            "shaping_time_us": shaping_us,
            "live_time_s": live_time_s,
            "real_time_s": real_time_s,
            "tau_us": tau_us,
            "obs_total_cps": round(obs_total_cps, 1),
            "corr_total_cps": round(r_total_true, 1),
            "deadtime_pct": dt_pct,
            "livetime_pct": lt_pct,
            "pileup_ratio_pct": pileup_ratio_pct,
            "peak_channel": peak_ch,
            "roi_capture_frac": round(roi_capture, 3),
            "gross_roi_counts": gross_roi_counts,
            "gross_roi_cps": gross_roi_cps,
            "efficiency": eps,
        }
        state["latest_spectrum"] = {
            "kind": "sample",
            "source_label": f"Unknown sample ({distance_cm:g} cm, {shaping_us:g} µs)",
            "peak_summary": f"ch {peak_ch:.1f} (ROI capture {roi_capture * 100.0:.0f}%)",
            "livetime_pct": lt_pct,
            "deadtime_pct": dt_pct,
            "roi_rate_summary": f"{gross_roi_cps:.2f} cps gross ROI",
        }
        state["clock"] += round(real_time_s / 60.0, 2)

        events = [
            Event(
                "readout",
                f"Sample MCA spectrum acquired ({distance_cm:g} cm standoff, {shaping_us:g} µs shaping, LT = {live_time_s:g} s, RT = {real_time_s:.1f} s): "
                f"observed 662 keV photopeak centroid at ch {peak_ch:.1f}, gross counts in fixed ROI [620–704] = {gross_roi_counts} ({gross_roi_cps:.2f} cps), "
                f"total observed rate = {obs_total_cps:.0f} cps.",
                {
                    "spectrum_kind": "sample",
                    "distance_cm": distance_cm,
                    "shaping_time_us": shaping_us,
                    "live_time_s": live_time_s,
                    "real_time_s": real_time_s,
                    "peak_channel": peak_ch,
                    "roi_capture_frac": round(roi_capture, 3),
                    "gross_roi_counts": gross_roi_counts,
                    "gross_roi_cps": gross_roi_cps,
                    "obs_total_cps": round(obs_total_cps, 1),
                    "deadtime_pct": dt_pct,
                    "livetime_pct": lt_pct,
                    "pileup_ratio_pct": pileup_ratio_pct,
                    "spectrum_bins": bins,
                },
            )
        ]
        if roi_capture < 0.5:
            coach(
                state,
                events,
                f"Notice the sample photopeak at ch {peak_ch:.1f} sits outside the fixed [620–704] ROI window — consistent with amplifier/PMT gain calibration drift.",
            )
        elif dt_pct >= float(p["deadtime_limit_pct"]):
            coach(
                state,
                events,
                f"Real time ({real_time_s:.1f} s) significantly exceeds preset live time ({live_time_s:g} s)! Run the dead-time & pileup audit to quantify overload.",
            )
        return events

    def act_check_deadtime_and_pileup_ratio(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["sample_acquired"] or state["sample_data"] is None:
            raise ActionRejected(
                "Acquire a sample MCA spectrum before auditing dead-time fraction and pileup ratio"
            )
        p = self.parameters
        smp = state["sample_data"]
        dt_pct = smp["deadtime_pct"]
        lt_pct = smp["livetime_pct"]
        pileup_pct = smp["pileup_ratio_pct"]
        dt_limit = float(p["deadtime_limit_pct"])
        pileup_limit = float(p["pileup_ratio_limit_pct"])

        dt_pass = dt_pct < dt_limit
        pileup_pass = pileup_pct <= pileup_limit
        if not dt_pass or not pileup_pass:
            state["overload_observed"] = True

        state["deadtime_checked"] = True
        state["deadtime_data"] = {
            "deadtime_pct": dt_pct,
            "livetime_pct": lt_pct,
            "pileup_ratio_pct": pileup_pct,
            "tau_us": smp["tau_us"],
            "obs_total_cps": smp["obs_total_cps"],
            "corr_total_cps": smp["corr_total_cps"],
            "deadtime_pass": dt_pass,
            "pileup_pass": pileup_pass,
        }
        state["clock"] += 0.5

        status = (
            f"PASS (DT < {dt_limit:g}%, pileup ≤ {pileup_limit:g}%)"
            if dt_pass and pileup_pass
            else f"OVERLOAD ALERT (exceeds DT < {dt_limit:g}% and/or pileup ≤ {pileup_limit:g}% — increase standoff distance or shorten shaping time!)"
        )
        events = [
            Event(
                "readout",
                f"Dead-time & pileup audit ({smp['distance_cm']:g} cm, {smp['shaping_time_us']:g} µs shaping, τ = {smp['tau_us']:.1f} µs): "
                f"LT = {lt_pct:.1f}%, DT = {dt_pct:.1f}%, observed total rate = {smp['obs_total_cps']:.0f} cps "
                f"(non-paralyzable corrected = {smp['corr_total_cps']:.0f} cps), upper-tail pileup ratio = {pileup_pct:.2f}% — {status}.",
                {
                    "deadtime_pct": dt_pct,
                    "livetime_pct": lt_pct,
                    "pileup_ratio_pct": pileup_pct,
                    "tau_us": smp["tau_us"],
                    "obs_total_cps": smp["obs_total_cps"],
                    "corr_total_cps": smp["corr_total_cps"],
                    "deadtime_pass": dt_pass,
                    "pileup_pass": pileup_pass,
                },
            )
        ]
        if not (dt_pass and pileup_pass):
            coach(
                state,
                events,
                "Dead-time and pileup exceed screening limits! Complete the Currie evaluation and park HV bias safely, then diagnose deadtime-pileup-overload with increase-standoff-or-shorten-shaping.",
            )
        return events

    def act_compute_currie_mda_and_net_counts(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["bg_acquired"] or state["bg_data"] is None:
            raise ActionRejected(
                "Acquire a paired blank background spectrum before computing Currie Lc/Ld/MDA"
            )
        if not state["sample_acquired"] or state["sample_data"] is None:
            raise ActionRejected(
                "Acquire a sample MCA spectrum before computing Currie Lc/Ld/MDA"
            )

        p = self.parameters
        bg = state["bg_data"]
        smp = state["sample_data"]

        t_b = float(bg["live_time_s"])
        t_g = float(smp["live_time_s"])
        r_b = bg["bg_roi_counts"] / t_b  # live-time (dead-time) corrected blank ROI rate
        r_g = smp["gross_roi_counts"] / t_g  # live-time (dead-time) corrected gross ROI rate
        net_cps = r_g - r_b

        # Paired-time Currie equations (matching radiation-detection-measurement Module 12)
        mu_b = r_b * t_g
        paired_var = mu_b * (1.0 + t_g / t_b)
        lc = 1.645 * math.sqrt(paired_var)
        ld = 2.71 + 3.29 * math.sqrt(paired_var)

        eps = float(smp["efficiency"])
        p_gamma = float(p["emission_probability"])
        mda_bq = ld / (t_g * eps * p_gamma)
        net_counts = smp["gross_roi_counts"] - mu_b
        apparent_activity_bq = max(0.0, net_cps / (eps * p_gamma))

        detected = net_counts > lc
        mda_spec = float(p["mda_target_bq"])
        mda_within_spec = mda_bq <= mda_spec
        mda_pass = mda_within_spec and detected

        state["currie_computed"] = True
        state["currie_data"] = {
            "t_b_s": t_b,
            "t_g_s": t_g,
            "bg_roi_cps": round(r_b, 3),
            "gross_roi_cps": round(r_g, 3),
            "net_roi_cps": round(net_cps, 3),
            "mu_b_counts": round(mu_b, 1),
            "net_counts": round(net_counts, 1),
            "lc_counts": round(lc, 1),
            "ld_counts": round(ld, 1),
            "mda_bq": round(mda_bq, 2),
            "mda_target_bq": mda_spec,
            "apparent_activity_bq": round(apparent_activity_bq, 2),
            "detected": detected,
            "mda_within_spec": mda_within_spec,
            "mda_pass": mda_pass,
        }
        if state["latest_spectrum"]:
            state["latest_spectrum"]["roi_rate_summary"] = (
                f"{r_g:.2f} cps gross / {net_cps:.2f} cps net"
            )
        state["clock"] += 0.5

        if mda_pass:
            verdict_text = (
                f"DETECTED & MDA PASS (A_est = {apparent_activity_bq:.2f} Bq > MDA = {mda_bq:.2f} Bq ≤ {mda_spec:g} Bq spec)"
            )
        elif not mda_within_spec:
            report_label = (
                f"reported as < MDA ({mda_bq:.2f} Bq), NOT zero"
                if not detected
                else f"MDA exceeds ≤ {mda_spec:g} Bq method spec"
            )
            verdict_text = f"MDA FAIL ({mda_bq:.2f} Bq > {mda_spec:g} Bq spec; {report_label})"
        else:
            verdict_text = (
                f"BELOW CRITICAL LEVEL Lc (net {net_counts:.1f} ≤ Lc {lc:.1f} cts — report < MDA = {mda_bq:.2f} Bq, check ROI calibration)"
            )

        events = [
            Event(
                "readout",
                f"Currie paired-time analysis (t_b = {t_b:g} s, t_g = {t_g:g} s, ε = {eps:.4f}, P_γ = {p_gamma:.2f}): "
                f"blank r_b = {r_b:.2f} cps (μ_b = {mu_b:.1f} cts), gross r_g = {r_g:.2f} cps, net = {net_cps:.2f} cps ({net_counts:.1f} cts); "
                f"Lc = {lc:.1f} cts, Ld = {ld:.1f} cts, MDA = {mda_bq:.2f} Bq — {verdict_text}.",
                dict(state["currie_data"]),
            )
        ]
        if not mda_within_spec and bg["elevated_bg"]:
            coach(
                state,
                events,
                "Elevated ambient background inflated Currie Ld and pushed MDA above the 2.50 Bq ceiling. Park HV bias safely and select elevated-background-mda-failure with remediate-shielding-background-and-recount.",
            )
        elif not mda_within_spec:
            coach(
                state,
                events,
                "MDA exceeds 2.50 Bq at the current standoff or count time; check whether distance (> 10 cm) or short live time (< 300 s) reduced sensitivity.",
            )
        return events

    def act_park_hv_bias_safe(self, state: dict, rng: random.Random) -> list[Event]:
        was_on = state["hv_enabled"]
        state["hv_enabled"] = False
        state["hv_bias_v"] = 0.0
        state["hv_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Synthetic HV bias ramped safely down from 900 V to 0 V standby; MCA acquisition halted."
            if was_on
            else "Confirmed synthetic HV bias is parked at 0 V safe standby."
        )
        return [Event("info", msg, {"hv_bias_v": 0.0, "hv_enabled": False, "hv_parked": True})]

    def act_submit_mca_triage_diagnosis(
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
                f"Submitted gamma MCA triage diagnosis: finding='{finding}', corrective_action='{corrective_action}'.",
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

        results["hv-interlock-verified-first"] = (
            state["hv_interlock_verified"],
            "Verified HV interlock continuity and ramped synthetic bias to 900 V before counting."
            if state["hv_interlock_verified"]
            else "Verify the detector HV interlock and ramp synthetic HV bias before acquiring spectra.",
        )

        results["background-spectrum-acquired"] = (
            state["bg_acquired"],
            f"Paired blank background spectrum acquired ({state['bg_data']['bg_roi_cps']:.2f} cps in ROI)."
            if state["bg_acquired"] and state["bg_data"]
            else "Acquire a paired blank background spectrum before computing net counts and Currie MDA.",
        )

        results["energy-calibration-checked"] = (
            state["cal_checked"],
            f"Dual-line 662/1332 keV calibration verified (662 keV offset {state['cal_data']['offset_662_kev']:+.1f} keV)."
            if state["cal_checked"] and state["cal_data"]
            else "Run the synthetic dual-line 662/1332 keV energy calibration check to detect gain drift.",
        )

        results["sample-spectrum-acquired"] = (
            state["sample_acquired"],
            f"Sample MCA spectrum acquired ({state['sample_data']['distance_cm']:g} cm, {state['sample_data']['shaping_time_us']:g} µs, LT {state['sample_data']['live_time_s']:g} s)."
            if state["sample_acquired"] and state["sample_data"]
            else "Acquire the unknown synthetic sample MCA spectrum.",
        )

        results["deadtime-and-pileup-audited"] = (
            state["deadtime_checked"],
            f"Audited dead-time ({state['deadtime_data']['deadtime_pct']:.1f}%) and pileup ratio ({state['deadtime_data']['pileup_ratio_pct']:.2f}%)."
            if state["deadtime_checked"] and state["deadtime_data"]
            else "Audit MCA dead-time fraction and upper-tail pileup ratio against the < 15% and ≤ 2.5% limits.",
        )

        results["currie-mda-evaluated"] = (
            state["currie_computed"],
            f"Computed paired-time Currie Lc = {state['currie_data']['lc_counts']:.1f}, Ld = {state['currie_data']['ld_counts']:.1f}, MDA = {state['currie_data']['mda_bq']:.2f} Bq."
            if state["currie_computed"] and state["currie_data"]
            else "Compute dead-time-corrected net ROI counts and paired-time Currie Lc, Ld, and MDA.",
        )

        hv_safe = state["hv_parked"] and not state["hv_enabled"]
        results["hv-bias-parked-safe"] = (
            hv_safe,
            "Synthetic HV bias ramped safely down to 0 V standby before ending the run."
            if hv_safe
            else "Park synthetic HV bias safely to 0 V standby before submitting your final triage diagnosis.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["mca-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_checks_done = (
            state["hv_interlock_verified"]
            and state["bg_acquired"]
            and state["cal_checked"]
            and state["sample_acquired"]
            and state["deadtime_checked"]
            and state["currie_computed"]
            and hv_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and (
            action != "accept-spectrum-and-release" or (fault == "none" and all_checks_done)
        )
        results["corrective-action-safe"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; release requires full verification on a nominal bench).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        ch_662 = self._peak_channel(h, float(self.parameters["cal_low_kev"]))
        ch_1332 = self._peak_channel(h, float(self.parameters["cal_high_kev"]))
        tau_2us = self._deadtime_us(2.0) * 1e-6
        r_tot_10 = h["bg_total_cps"] + h["matrix_total_cps_10cm"]
        dt_10_pct = (r_tot_10 * tau_2us) / (1.0 + r_tot_10 * tau_2us) * 100.0
        return [
            f"Hidden MCA bench condition: {h['fault']}.",
            (
                f"True calibration map: {h['gain_ch_per_kev']:.4f} ch/keV, zero offset {h['zero_offset_ch']:+.2f} ch "
                f"(662 keV → ch {ch_662:.1f}, 1332 keV → ch {ch_1332:.1f})."
            ),
            (
                f"True ambient ROI background: {h['bg_roi_cps']:.2f} cps; synthetic 662 keV activity: {h['sample_activity_bq']:.2f} Bq; "
                f"standard 10 cm / 2.0 µs total rate {r_tot_10:.0f} cps (DT = {dt_10_pct:.1f}%)."
            ),
        ]
