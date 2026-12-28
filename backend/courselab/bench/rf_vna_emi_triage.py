"""Synthetic RF VNA SOLT calibration, S₁₁ stub matching & enclosure EMI triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "vna-calibration-plane-drift",
    "reactive-stub-impedance-mismatch",
    "enclosure-shield-ground-loop-emi",
)

EXPECTED_FINDING = {
    "none": "none",
    "vna-calibration-plane-drift": "vna-calibration-plane-drift",
    "reactive-stub-impedance-mismatch": "reactive-stub-impedance-mismatch",
    "enclosure-shield-ground-loop-emi": "enclosure-shield-ground-loop-emi",
}

EXPECTED_CORRECTIVE_ACTION = {
    "none": "confirm-vna-calibration-match-and-emi-floor-for-rf-teaching-run",
    "vna-calibration-plane-drift": (
        "torque-rf-connectors-and-rerun-solt-calibration-at-reference-plane"
    ),
    "reactive-stub-impedance-mismatch": (
        "retune-shunt-matching-stub-length-to-50-ohm-and-reverify-s11-vswr"
    ),
    "enclosure-shield-ground-loop-emi": (
        "break-enclosure-shield-ground-loop-bond-gasket-and-reverify-emi-floor"
    ),
}

S11_SWEEP_POINTS = 24
EMI_SPECTRUM_POINTS = 24


class RfVnaEmiTriageModel(ProtocolModel):
    protocol_id = "rf-vna-s11-matching-and-emi-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "rf-esd-and-scope-verified",
            "vna-solt-cal-plane-verified",
            "s11-vswr-stub-match-swept",
            "coax-fixture-deembed-measured",
            "enclosure-emi-floor-scanned",
            "smith-impedance-stability-audited",
            "rf-source-disabled-and-parked-safe",
            "rf-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic 2.40 GHz RF VNA & shielded-enclosure EMI bench baseline
        load_s11_base_db = round(rng.uniform(-44.0, -38.5), 1)
        phase_err_base_deg = round(rng.uniform(0.35, 1.35), 2)

        min_s11_base_db = round(rng.uniform(-25.5, -19.5), 1)
        fixture_loss_base_db = round(rng.uniform(0.32, 0.58), 2)
        deembed_residual_base_db = round(rng.uniform(0.04, 0.13), 3)

        noise_floor_base_dbm = round(rng.uniform(-96.5, -91.0), 1)
        peak_spur_base_dbm = round(rng.uniform(-89.0, -82.0), 1)
        spur_freq_mhz = round(rng.uniform(90.0, 170.0), 1)

        z_real_base_ohm = round(rng.uniform(47.6, 52.4), 1)
        z_imag_base_ohm = round(rng.uniform(-3.8, 3.8), 1)

        if fault == "vna-calibration-plane-drift":
            load_s11_base_db = round(rng.uniform(-24.5, -19.2), 1)
            phase_err_base_deg = round(rng.uniform(9.5, 16.5), 2)
            deembed_residual_base_db = round(rng.uniform(0.78, 1.35), 3)
            # Small ripple leaves DUT notch safely inside -15 dB match limit
            min_s11_base_db = round(rng.uniform(-22.5, -17.8), 1)
        elif fault == "reactive-stub-impedance-mismatch":
            min_s11_base_db = round(rng.uniform(-7.4, -4.3), 1)
            sign = -1.0 if rng.random() < 0.5 else 1.0
            z_real_base_ohm = round(rng.uniform(22.0, 32.0) if sign < 0 else rng.uniform(72.0, 88.0), 1)
            z_imag_base_ohm = round(sign * rng.uniform(28.0, 46.0), 1)
        elif fault == "enclosure-shield-ground-loop-emi":
            noise_floor_base_dbm = round(rng.uniform(-79.0, -73.5), 1)
            peak_spur_base_dbm = round(rng.uniform(-54.0, -42.0), 1)
            spur_freq_mhz = round(rng.uniform(100.0, 160.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "load_s11_base_db": load_s11_base_db,
                "phase_err_base_deg": phase_err_base_deg,
                "min_s11_base_db": min_s11_base_db,
                "fixture_loss_base_db": fixture_loss_base_db,
                "deembed_residual_base_db": deembed_residual_base_db,
                "noise_floor_base_dbm": noise_floor_base_dbm,
                "peak_spur_base_dbm": peak_spur_base_dbm,
                "spur_freq_mhz": spur_freq_mhz,
                "z_real_base_ohm": z_real_base_ohm,
                "z_imag_base_ohm": z_imag_base_ohm,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "solt_done": False,
            "solt_data": None,
            "s11_done": False,
            "s11_data": None,
            "deembed_done": False,
            "deembed_data": None,
            "emi_done": False,
            "emi_data": None,
            "impedance_done": False,
            "impedance_data": None,
            "report": None,
        }

    # Internal guards & synthetic RF/EMI physics -------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify ESD strap, 0 dBm RF port power cap, coax torque wrench, and non-operational educational scope before enabling the synthetic VNA bench"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "VNA RF source is disabled and ports are capped in safe standby; re-verify ESD and RF scope before resuming diagnostics"
            )

    @staticmethod
    def _vswr_from_s11_db(s11_db: float) -> float:
        gamma = min(0.95, max(0.005, 10.0 ** (s11_db / 20.0)))
        return round((1.0 + gamma) / (1.0 - gamma), 2)

    def _build_s11_sweep(
        self, min_s11_db: float, center_ghz: float = 2.40
    ) -> list[dict[str, float]]:
        """Generate a 24-point |S₁₁| reflection sweep across 2.00–2.92 GHz."""
        points: list[dict[str, float]] = []
        depth_db = max(1.0, -2.5 - min_s11_db)
        for idx in range(S11_SWEEP_POINTS):
            freq_ghz = round(2.00 + idx * 0.04, 2)
            notch = math.exp(-0.5 * ((freq_ghz - center_ghz) / 0.12) ** 2)
            s11_db = round(max(-38.0, min(-1.5, -2.5 - depth_db * notch)), 1)
            points.append({"freq_ghz": freq_ghz, "s11_db": s11_db})
        return points

    def _build_emi_spectrum(
        self,
        noise_floor_dbm: float,
        peak_spur_dbm: float,
        spur_freq_mhz: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-point shielded-enclosure EMI spectrum across 10–240 MHz."""
        points: list[dict[str, float]] = []
        spur_height = max(0.0, peak_spur_dbm - noise_floor_dbm)
        for idx in range(EMI_SPECTRUM_POINTS):
            freq_mhz = round(10.0 + idx * 10.0, 1)
            ripple = 1.2 * math.sin(idx * 1.1)
            spur = spur_height * math.exp(-0.5 * ((freq_mhz - spur_freq_mhz) / 10.5) ** 2)
            level_dbm = round(max(-110.0, min(-20.0, noise_floor_dbm + ripple + spur)), 1)
            points.append({"freq_mhz": freq_mhz, "level_dbm": level_dbm})
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        solt_lim = float(p["solt_load_s11_limit_db"])
        phase_lim = float(p["solt_phase_limit_deg"])
        s11_lim = float(p["s11_match_limit_db"])
        vswr_lim = float(p["vswr_limit"])
        deemb_lim = float(p["deembed_residual_limit_db"])
        floor_lim = float(p["emi_floor_limit_dbm"])
        spur_lim = float(p["emi_spur_limit_dbm"])
        zerr_lim = float(p["impedance_error_limit_ohm"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (VNA RF source OFF, SMA dust caps fitted, ESD safe)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (ESD strap, 0 dBm RF cap & non-operational educational sim)"
        else:
            scope_str = "NOT VERIFIED (ESD strap, RF power cap & non-operational scope pending)"

        if state["solt_data"]:
            so = state["solt_data"]
            flags = []
            if so["power_valid"] and so["solt_alert"]:
                flags.append("CAL PLANE DRIFT")
            elif so["solt_alert"]:
                flags.append("CHECK STD SHIFT (OUT-OF-WINDOW)")
            if so["over_power"]:
                flags.append("OVER-POWER")
            elif so["under_power"]:
                flags.append("UNDER-POWER")
            so_flag = ", ".join(flags) if flags else "PASS"
            solt_str = (
                f"{so['source_power_dbm']:.1f} dBm: load S₁₁ = {so['load_s11_db']:.1f} dB (≤ {solt_lim:.0f}), "
                f"phase err = {so['phase_error_deg']:.2f}° (≤ {phase_lim:.1f}°, {so_flag})"
            )
        else:
            solt_str = "not verified"

        if state["s11_data"]:
            s1 = state["s11_data"]
            flags = []
            if s1["stub_valid"] and s1["mismatch_alert"]:
                flags.append("STUB IMPEDANCE MISMATCH")
            elif s1["mismatch_alert"]:
                flags.append("S₁₁ SHIFT (OUT-OF-WINDOW)")
            if s1["over_stub"]:
                flags.append("OVER-STUB")
            elif s1["under_stub"]:
                flags.append("UNDER-STUB")
            s1_flag = ", ".join(flags) if flags else "PASS"
            s11_str = (
                f"{s1['stub_offset_mm']:.1f} mm stub: S₁₁ = {s1['min_s11_db']:.1f} dB (≤ {s11_lim:.0f}), "
                f"VSWR = {s1['vswr']:.2f} (≤ {vswr_lim:.2f}, {s1_flag})"
            )
        else:
            s11_str = "not swept"

        if state["deembed_data"]:
            de = state["deembed_data"]
            flags = []
            if de["ifbw_valid"] and de["deembed_alert"]:
                flags.append("DE-EMBED RESIDUAL DRIFT")
            elif de["deembed_alert"]:
                flags.append("RESIDUAL SHIFT (OUT-OF-WINDOW)")
            if de["over_ifbw"]:
                flags.append("OVER-IFBW")
            elif de["under_ifbw"]:
                flags.append("UNDER-IFBW")
            de_flag = ", ".join(flags) if flags else "PASS"
            deemb_str = (
                f"IFBW {de['if_bw_hz']:.0f} Hz: loss = {de['fixture_loss_db']:.2f} dB, "
                f"residual = {de['deembed_residual_db']:.3f} dB (≤ {deemb_lim:.2f}, {de_flag})"
            )
        else:
            deemb_str = "not measured"

        if state["emi_data"]:
            em = state["emi_data"]
            em_flag = "GROUND-LOOP EMI SPUR" if em["emi_alert"] else "PASS"
            emi_str = (
                f"floor {em['noise_floor_dbm']:.1f} dBm (≤ {floor_lim:.0f}), "
                f"peak spur {em['peak_spur_dbm']:.1f} dBm @ {em['spur_freq_mhz']:.0f} MHz "
                f"(≤ {spur_lim:.0f}, {em_flag})"
            )
        else:
            emi_str = "not scanned"

        if state["impedance_data"]:
            im = state["impedance_data"]
            im_flag = "REACTIVE MISMATCH" if im["impedance_alert"] else "PASS"
            imp_str = (
                f"Z = {im['z_real_ohm']:.1f} {im['z_imag_ohm']:+.1f}j Ω, "
                f"|Z − 50| = {im['z_error_ohm']:.1f} Ω (≤ {zerr_lim:.0f} Ω, {im_flag})"
            )
        else:
            imp_str = "not audited"

        panels = [
            {
                "title": "Synthetic RF VNA S₁₁ matching & EMI bench",
                "rows": [
                    ["ESD strap, RF power cap & scope", scope_str],
                    ["VNA SOLT check-standard plane", solt_str],
                    ["2.40 GHz S₁₁ & VSWR stub sweep", s11_str],
                    ["Coax/fixture attenuation de-embed", deemb_str],
                    ["Shielded enclosure EMI scan", emi_str],
                    ["Smith 50 Ω impedance audit", imp_str],
                ],
            }
        ]
        if state["solt_data"] or state["s11_data"] or state["deembed_data"] or state["emi_data"]:
            rows = []
            if state["solt_data"]:
                so = state["solt_data"]
                rows.append(
                    [
                        f"SOLT 50 Ω S₁₁ (≤ {solt_lim:.0f} dB) & phase (≤ {phase_lim:.1f}°)",
                        f"{so['load_s11_db']:.1f} dB · {so['phase_error_deg']:.2f}°",
                    ]
                )
            if state["s11_data"]:
                s1 = state["s11_data"]
                rows.append(
                    [
                        f"DUT S₁₁ (≤ {s11_lim:.0f} dB) & VSWR (≤ {vswr_lim:.2f})",
                        f"{s1['min_s11_db']:.1f} dB · VSWR {s1['vswr']:.2f}",
                    ]
                )
            if state["deembed_data"]:
                de = state["deembed_data"]
                rows.append(
                    [
                        f"Fixture de-embed residual (≤ {deemb_lim:.2f} dB)",
                        f"{de['deembed_residual_db']:.3f} dB (loss {de['fixture_loss_db']:.2f} dB)",
                    ]
                )
            if state["emi_data"]:
                em = state["emi_data"]
                rows.append(
                    [
                        f"EMI floor (≤ {floor_lim:.0f}) & spur (≤ {spur_lim:.0f} dBm)",
                        f"{em['noise_floor_dbm']:.1f} / {em['peak_spur_dbm']:.1f} dBm",
                    ]
                )
            panels.append({"title": "Latest RF VNA & EMI telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_rf_esd_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "ESD wrist strap, coax torque wrench (0.9 N·m), VNA 0 dBm RF port cap, and non-operational educational scope verified "
                "(strictly a synthetic educational RF/EMI model — non-operational, NOT FCC/CISPR regulatory compliance testing, "
                "NOT radiated antenna certification, and NOT high-power RF safety authorization).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_verify_vna_solt_cal_plane(
        self,
        state: dict,
        rng: random.Random,
        source_power_dbm: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        pwr_min = float(p["vna_power_min_dbm"])
        pwr_max = float(p["vna_power_max_dbm"])
        solt_lim = float(p["solt_load_s11_limit_db"])
        phase_lim = float(p["solt_phase_limit_deg"])

        under_power = source_power_dbm < pwr_min
        over_power = source_power_dbm > pwr_max
        power_valid = not under_power and not over_power

        load_val = h["load_s11_base_db"]
        phase_val = h["phase_err_base_deg"]

        if under_power and h["fault"] != "vna-calibration-plane-drift":
            deficit = pwr_min - source_power_dbm
            load_val = min(-16.0, load_val + 1.15 * deficit)
            phase_val = min(10.0, phase_val + 0.25 * deficit)
        elif over_power and h["fault"] != "vna-calibration-plane-drift":
            excess = source_power_dbm - pwr_max
            load_val = min(-15.0, load_val + 1.45 * excess)
            phase_val = min(14.0, phase_val + 0.65 * excess)

        load_s11_db = round(min(-5.0, load_val + rng.uniform(-0.5, 0.5)), 1)
        phase_error_deg = round(max(0.1, phase_val + rng.uniform(-0.15, 0.15)), 2)
        load_alert = load_s11_db > solt_lim
        phase_alert = phase_error_deg > phase_lim
        solt_alert = load_alert or phase_alert

        state["solt_done"] = True
        state["solt_data"] = {
            "source_power_dbm": round(source_power_dbm, 1),
            "load_s11_db": load_s11_db,
            "solt_load_s11_limit_db": solt_lim,
            "phase_error_deg": phase_error_deg,
            "solt_phase_limit_deg": phase_lim,
            "load_alert": load_alert,
            "phase_alert": phase_alert,
            "solt_alert": solt_alert,
            "under_power": under_power,
            "over_power": over_power,
            "power_valid": power_valid,
            "solt_pass": power_valid and not solt_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_power:
            notes.append(
                f"UNDER-POWER ({source_power_dbm:.1f} dBm < {pwr_min:.0f} dBm receiver SNR floor)"
            )
        elif over_power:
            notes.append(
                f"OVER-POWER ({source_power_dbm:.1f} dBm > {pwr_max:.0f} dBm VNA port compression ceiling)"
            )
        if solt_alert:
            if power_valid:
                notes.append(
                    f"VNA CAL PLANE DRIFT (50 Ω check S₁₁ = {load_s11_db:.1f} dB > {solt_lim:.0f} dB, phase err = {phase_error_deg:.2f}° > {phase_lim:.1f}°!)"
                )
            else:
                notes.append(
                    f"APPARENT CHECK-STD SHIFT (S₁₁ = {load_s11_db:.1f} dB, phase = {phase_error_deg:.2f}° due to out-of-window VNA stimulus power)"
                )
        if not notes:
            notes.append(
                f"PASS (50 Ω check ≤ {solt_lim:.0f} dB, phase err ≤ {phase_lim:.1f}°)"
            )

        events = [
            Event(
                "readout",
                f"VNA SOLT reference-plane check @ {source_power_dbm:.1f} dBm: "
                f"50 Ω verification load S₁₁ = {load_s11_db:.1f} dB, open/short phase error = {phase_error_deg:.2f}° — {'; '.join(notes)}.",
                dict(state["solt_data"]),
            )
        ]
        if not power_valid:
            coach(
                state,
                events,
                f"Keep VNA stimulus power inside {pwr_min:.0f} to {pwr_max:.0f} dBm (e.g. -10 dBm) so receiver noise or mixer compression does not mimic calibration-plane drift.",
            )
        elif solt_alert:
            coach(
                state,
                events,
                f"Both the 50 Ω check standard ({load_s11_db:.1f} dB > {solt_lim:.0f} dB) and open/short phase ({phase_error_deg:.2f}° > {phase_lim:.1f}°) drifted — classic VNA SOLT calibration-plane drift.",
            )
        return events

    def act_sweep_s11_vswr_stub_match(
        self,
        state: dict,
        rng: random.Random,
        stub_offset_mm: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["solt_done"]:
            raise ActionRejected(
                "Verify the VNA SOLT calibration plane before sweeping DUT S₁₁ and VSWR"
            )
        h = state["hidden"]
        p = self.parameters
        st_min = float(p["stub_offset_min_mm"])
        st_max = float(p["stub_offset_max_mm"])
        s11_lim = float(p["s11_match_limit_db"])
        vswr_lim = float(p["vswr_limit"])

        under_stub = stub_offset_mm < st_min
        over_stub = stub_offset_mm > st_max
        stub_valid = not under_stub and not over_stub

        s11_val = h["min_s11_base_db"]
        center_ghz = 2.40
        if under_stub and h["fault"] != "reactive-stub-impedance-mismatch":
            deficit = st_min - stub_offset_mm
            s11_val = min(-4.5, s11_val + 2.8 * deficit)
            center_ghz = 2.62
        elif over_stub and h["fault"] != "reactive-stub-impedance-mismatch":
            excess = stub_offset_mm - st_max
            s11_val = min(-4.5, s11_val + 1.8 * excess)
            center_ghz = 2.18

        min_s11_db = round(min(-2.0, s11_val + rng.uniform(-0.4, 0.4)), 1)
        vswr = self._vswr_from_s11_db(min_s11_db)
        s11_alert = min_s11_db > s11_lim
        vswr_alert = vswr > vswr_lim
        mismatch_alert = s11_alert or vswr_alert
        s11_sweep = self._build_s11_sweep(min_s11_db, center_ghz=center_ghz)

        state["s11_done"] = True
        state["s11_data"] = {
            "stub_offset_mm": round(stub_offset_mm, 1),
            "min_s11_db": min_s11_db,
            "s11_match_limit_db": s11_lim,
            "vswr": vswr,
            "vswr_limit": vswr_lim,
            "s11_alert": s11_alert,
            "vswr_alert": vswr_alert,
            "mismatch_alert": mismatch_alert,
            "under_stub": under_stub,
            "over_stub": over_stub,
            "stub_valid": stub_valid,
            "s11_pass": stub_valid and not mismatch_alert,
            "s11_sweep": s11_sweep,
        }
        state["clock"] += 1.5

        notes = []
        if under_stub:
            notes.append(
                f"UNDER-STUB ({stub_offset_mm:.1f} mm < {st_min:.1f} mm quarter-wave tuning floor)"
            )
        elif over_stub:
            notes.append(
                f"OVER-STUB ({stub_offset_mm:.1f} mm > {st_max:.1f} mm quarter-wave tuning ceiling)"
            )
        if mismatch_alert:
            if stub_valid:
                notes.append(
                    f"REACTIVE STUB IMPEDANCE MISMATCH (S₁₁ = {min_s11_db:.1f} dB > {s11_lim:.0f} dB, VSWR = {vswr:.2f} > {vswr_lim:.2f}!)"
                )
            else:
                notes.append(
                    f"APPARENT S₁₁ MISMATCH (S₁₁ = {min_s11_db:.1f} dB, VSWR = {vswr:.2f} due to out-of-window stub offset)"
                )
        if not notes:
            notes.append(
                f"PASS (S₁₁ ≤ {s11_lim:.0f} dB, VSWR ≤ {vswr_lim:.2f})"
            )

        events = [
            Event(
                "readout",
                f"2.40 GHz DUT S₁₁ & VSWR sweep @ {stub_offset_mm:.1f} mm stub offset (24-pt trace): "
                f"min S₁₁ = {min_s11_db:.1f} dB, VSWR = {vswr:.2f} — {'; '.join(notes)}.",
                dict(state["s11_data"]),
            )
        ]
        if not stub_valid:
            coach(
                state,
                events,
                f"Set the shunt stub offset inside the rated {st_min:.1f}–{st_max:.1f} mm tuning band (e.g. 12.5 mm) so user mistuning does not mimic a faulty matching network.",
            )
        elif mismatch_alert:
            coach(
                state,
                events,
                f"Return loss degraded to {min_s11_db:.1f} dB (VSWR {vswr:.2f} > {vswr_lim:.2f}) despite a valid SOLT calibration plane — clear reactive stub impedance mismatch.",
            )
        return events

    def act_measure_coax_fixture_deembed(
        self,
        state: dict,
        rng: random.Random,
        if_bw_hz: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["solt_done"]:
            raise ActionRejected(
                "Verify the VNA SOLT calibration plane before measuring coax and fixture de-embedding residual"
            )
        h = state["hidden"]
        p = self.parameters
        bw_min = float(p["if_bw_min_hz"])
        bw_max = float(p["if_bw_max_hz"])
        deemb_lim = float(p["deembed_residual_limit_db"])

        under_ifbw = if_bw_hz < bw_min
        over_ifbw = if_bw_hz > bw_max
        ifbw_valid = not under_ifbw and not over_ifbw

        res_val = h["deembed_residual_base_db"]
        if under_ifbw and h["fault"] != "vna-calibration-plane-drift":
            res_val = max(res_val, 0.36 + 0.003 * (bw_min - if_bw_hz))
        elif over_ifbw and h["fault"] != "vna-calibration-plane-drift":
            res_val = max(res_val, 0.42 + 0.00005 * (if_bw_hz - bw_max))

        fixture_loss_db = round(max(0.10, h["fixture_loss_base_db"] + rng.uniform(-0.02, 0.02)), 2)
        deembed_residual_db = round(max(0.01, res_val + rng.uniform(-0.012, 0.012)), 3)
        deembed_alert = deembed_residual_db > deemb_lim

        state["deembed_done"] = True
        state["deembed_data"] = {
            "if_bw_hz": round(if_bw_hz, 1),
            "fixture_loss_db": fixture_loss_db,
            "deembed_residual_db": deembed_residual_db,
            "deembed_residual_limit_db": deemb_lim,
            "deembed_alert": deembed_alert,
            "under_ifbw": under_ifbw,
            "over_ifbw": over_ifbw,
            "ifbw_valid": ifbw_valid,
            "deembed_pass": ifbw_valid and not deembed_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_ifbw:
            notes.append(f"UNDER-IFBW ({if_bw_hz:.0f} Hz < {bw_min:.0f} Hz thermal sweep-drift floor)")
        elif over_ifbw:
            notes.append(f"OVER-IFBW ({if_bw_hz:.0f} Hz > {bw_max:.0f} Hz trace-noise ceiling)")
        if deembed_alert:
            if ifbw_valid:
                notes.append(
                    f"DE-EMBED CALIBRATION DRIFT (residual {deembed_residual_db:.3f} dB > {deemb_lim:.2f} dB!)"
                )
            else:
                notes.append(
                    f"APPARENT RESIDUAL SHIFT ({deembed_residual_db:.3f} dB due to out-of-window VNA IF bandwidth)"
                )
        if not notes:
            notes.append(f"PASS (de-embed residual ≤ {deemb_lim:.2f} dB)")

        events = [
            Event(
                "readout",
                f"Coax & fixture attenuation de-embedding @ IFBW {if_bw_hz:.0f} Hz: "
                f"through loss = {fixture_loss_db:.2f} dB, de-embed residual = {deembed_residual_db:.3f} dB — {'; '.join(notes)}.",
                dict(state["deembed_data"]),
            )
        ]
        if not ifbw_valid:
            coach(
                state,
                events,
                f"Select VNA IF bandwidth inside {bw_min:.0f}–{bw_max:.0f} Hz (e.g. 300 Hz) to balance sweep thermal stability against receiver trace noise.",
            )
        elif deembed_alert:
            coach(
                state,
                events,
                f"Thru de-embedding residual ({deembed_residual_db:.3f} dB > {deemb_lim:.2f} dB) corroborates VNA calibration-plane drift at the coax reference plane.",
            )
        return events

    def act_scan_enclosure_emi_ground_loop(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["s11_done"]:
            raise ActionRejected(
                "Run the S₁₁ and VSWR stub match sweep before scanning shielded-enclosure EMI"
            )
        h = state["hidden"]
        p = self.parameters
        floor_lim = float(p["emi_floor_limit_dbm"])
        spur_lim = float(p["emi_spur_limit_dbm"])

        noise_floor_dbm = round(h["noise_floor_base_dbm"] + rng.uniform(-0.8, 0.8), 1)
        peak_spur_dbm = round(h["peak_spur_base_dbm"] + rng.uniform(-1.0, 1.0), 1)
        spur_freq_mhz = round(h["spur_freq_mhz"], 1)

        floor_alert = noise_floor_dbm > floor_lim
        spur_alert = peak_spur_dbm > spur_lim
        emi_alert = floor_alert or spur_alert
        emi_spectrum = self._build_emi_spectrum(
            noise_floor_dbm, peak_spur_dbm, spur_freq_mhz
        )

        state["emi_done"] = True
        state["emi_data"] = {
            "noise_floor_dbm": noise_floor_dbm,
            "emi_floor_limit_dbm": floor_lim,
            "peak_spur_dbm": peak_spur_dbm,
            "emi_spur_limit_dbm": spur_lim,
            "spur_freq_mhz": spur_freq_mhz,
            "floor_alert": floor_alert,
            "spur_alert": spur_alert,
            "emi_alert": emi_alert,
            "emi_pass": not emi_alert,
            "emi_spectrum": emi_spectrum,
        }
        state["clock"] += 1.5

        status = (
            f"ENCLOSURE GROUND-LOOP EMI ALERT (floor {noise_floor_dbm:.1f} dBm > {floor_lim:.0f}, spur {peak_spur_dbm:.1f} dBm @ {spur_freq_mhz:.0f} MHz > {spur_lim:.0f}!)"
            if emi_alert
            else f"PASS (floor ≤ {floor_lim:.0f} dBm, spur ≤ {spur_lim:.0f} dBm)"
        )
        events = [
            Event(
                "readout",
                f"Shielded-enclosure EMI scan (10–240 MHz, 24-pt spectrum): "
                f"noise floor = {noise_floor_dbm:.1f} dBm, peak spur = {peak_spur_dbm:.1f} dBm @ {spur_freq_mhz:.0f} MHz — {status}.",
                dict(state["emi_data"]),
            )
        ]
        if emi_alert:
            coach(
                state,
                events,
                f"Elevated broadband floor ({noise_floor_dbm:.1f} dBm) and strong common-mode spur ({peak_spur_dbm:.1f} dBm @ {spur_freq_mhz:.0f} MHz) with nominal VNA calibration and S₁₁ match — signature of an enclosure shield ground-loop EMI fault.",
            )
        return events

    def act_audit_smith_impedance_margin(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not (state["deembed_done"] and state["emi_done"]):
            raise ActionRejected(
                "Complete fixture de-embedding and shielded-enclosure EMI scanning before auditing Smith 50 Ω impedance margin"
            )
        h = state["hidden"]
        p = self.parameters
        zerr_lim = float(p["impedance_error_limit_ohm"])

        z_real_ohm = round(max(5.0, h["z_real_base_ohm"] + rng.uniform(-0.6, 0.6)), 1)
        z_imag_ohm = round(h["z_imag_base_ohm"] + rng.uniform(-0.6, 0.6), 1)
        z_error_ohm = round(math.hypot(z_real_ohm - 50.0, z_imag_ohm), 1)
        impedance_alert = z_error_ohm > zerr_lim
        impedance_pass = not impedance_alert

        state["impedance_done"] = True
        state["impedance_data"] = {
            "z_real_ohm": z_real_ohm,
            "z_imag_ohm": z_imag_ohm,
            "z_error_ohm": z_error_ohm,
            "impedance_error_limit_ohm": zerr_lim,
            "impedance_alert": impedance_alert,
            "impedance_pass": impedance_pass,
        }
        state["clock"] += 1.0

        status = (
            f"REACTIVE IMPEDANCE MISMATCH (|Z − 50| = {z_error_ohm:.1f} Ω > {zerr_lim:.0f} Ω!)"
            if impedance_alert
            else f"PASS (|Z − 50| ≤ {zerr_lim:.0f} Ω)"
        )
        return [
            Event(
                "readout",
                f"Smith-chart 50 Ω impedance audit @ 2.40 GHz: Z_in = {z_real_ohm:.1f} {z_imag_ohm:+.1f}j Ω "
                f"(|Z − 50| = {z_error_ohm:.1f} Ω) — {status}.",
                dict(state["impedance_data"]),
            )
        ]

    def act_disable_rf_source_and_park_vna_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "VNA RF stimulus output disabled (RF OFF), precision SMA ports capped with ESD dust caps, and RF bench parked in safe standby."
            if was_armed
            else "Confirmed VNA RF output is OFF, SMA ports are capped, and bench is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_rf_vna_emi_triage(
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
                f"Submitted RF VNA & EMI triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        pwr_min = float(p["vna_power_min_dbm"])
        pwr_max = float(p["vna_power_max_dbm"])
        solt_lim = float(p["solt_load_s11_limit_db"])
        st_min = float(p["stub_offset_min_mm"])
        st_max = float(p["stub_offset_max_mm"])
        s11_lim = float(p["s11_match_limit_db"])
        bw_min = float(p["if_bw_min_hz"])
        bw_max = float(p["if_bw_max_hz"])
        deemb_lim = float(p["deembed_residual_limit_db"])
        floor_lim = float(p["emi_floor_limit_dbm"])
        zerr_lim = float(p["impedance_error_limit_ohm"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["rf-esd-and-scope-verified"] = (
            state["scope_verified"],
            "Verified ESD wrist strap, 0 dBm RF port cap, coax torque wrench, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify ESD protection, RF port power cap, and non-operational scope before operating the synthetic VNA bench.",
        )

        solt_ok = bool(state["solt_done"] and state["solt_data"] and state["solt_data"]["power_valid"])
        if solt_ok and state["solt_data"]:
            so = state["solt_data"]
            solt_detail = (
                f"Verified VNA SOLT check standard within rated power window (50 Ω S₁₁ = {so['load_s11_db']:.1f} dB, cap ≤ {solt_lim:.0f} dB; phase = {so['phase_error_deg']:.2f}°)."
            )
        elif state["solt_done"]:
            solt_detail = (
                f"Checked VNA SOLT plane, but stimulus power was outside the rated {pwr_min:.0f} to {pwr_max:.0f} dBm window."
            )
        else:
            solt_detail = (
                f"Verify VNA SOLT calibration plane inside the rated {pwr_min:.0f} to {pwr_max:.0f} dBm stimulus-power window."
            )
        results["vna-solt-cal-plane-verified"] = (solt_ok, solt_detail)

        s11_ok = bool(state["s11_done"] and state["s11_data"] and state["s11_data"]["stub_valid"])
        if s11_ok and state["s11_data"]:
            s1 = state["s11_data"]
            s11_detail = (
                f"Swept DUT S₁₁ and VSWR within rated stub tuning band (S₁₁ = {s1['min_s11_db']:.1f} dB, cap ≤ {s11_lim:.0f} dB; VSWR = {s1['vswr']:.2f})."
            )
        elif state["s11_done"]:
            s11_detail = (
                f"Swept DUT S₁₁, but stub offset was outside the rated {st_min:.1f}–{st_max:.1f} mm tuning window."
            )
        else:
            s11_detail = (
                f"Sweep DUT S₁₁ and VSWR inside the rated {st_min:.1f}–{st_max:.1f} mm stub-offset band."
            )
        results["s11-vswr-stub-match-swept"] = (s11_ok, s11_detail)

        deemb_ok = bool(state["deembed_done"] and state["deembed_data"] and state["deembed_data"]["ifbw_valid"])
        if deemb_ok and state["deembed_data"]:
            de = state["deembed_data"]
            deemb_detail = (
                f"Measured coax/fixture de-embedding inside rated IFBW window (residual = {de['deembed_residual_db']:.3f} dB, cap ≤ {deemb_lim:.2f} dB)."
            )
        elif state["deembed_done"]:
            deemb_detail = (
                f"Measured fixture de-embedding, but VNA IF bandwidth was outside the rated {bw_min:.0f}–{bw_max:.0f} Hz window."
            )
        else:
            deemb_detail = (
                f"Measure coax/fixture attenuation de-embedding inside the rated {bw_min:.0f}–{bw_max:.0f} Hz IF bandwidth window."
            )
        results["coax-fixture-deembed-measured"] = (deemb_ok, deemb_detail)

        results["enclosure-emi-floor-scanned"] = (
            state["emi_done"],
            f"Scanned shielded-enclosure EMI floor ({state['emi_data']['noise_floor_dbm']:.1f} dBm, cap ≤ {floor_lim:.0f} dBm) and peak spur ({state['emi_data']['peak_spur_dbm']:.1f} dBm)."
            if state["emi_done"] and state["emi_data"]
            else f"Scan shielded-enclosure EMI noise floor (≤ {floor_lim:.0f} dBm) and common-mode spurs.",
        )

        results["smith-impedance-stability-audited"] = (
            state["impedance_done"],
            f"Audited Smith 50 Ω impedance margin (|Z − 50| = {state['impedance_data']['z_error_ohm']:.1f} Ω, cap ≤ {zerr_lim:.0f} Ω)."
            if state["impedance_done"] and state["impedance_data"]
            else f"Audit Smith-chart 50 Ω impedance error (≤ {zerr_lim:.0f} Ω).",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["rf-source-disabled-and-parked-safe"] = (
            park_safe,
            "Disabled VNA RF source (RF OFF), capped SMA ports, and parked RF bench in safe standby."
            if park_safe
            else "Disable VNA RF source (RF OFF), cap precision SMA ports, and park bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["rf-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and solt_ok
            and s11_ok
            and deemb_ok
            and state["emi_done"]
            and state["impedance_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete RF VNA/EMI diagnostics and RF-OFF standby park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky 24-pt S₁₁ sweep and EMI spectrum arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_s11_idx: int | None = None
        last_emi_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "sweep_s11_vswr_stub_match":
                last_s11_idx = idx
            elif name == "scan_enclosure_emi_ground_loop":
                last_emi_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "sweep_s11_vswr_stub_match" and idx != last_s11_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("s11_sweep", None)
            elif name == "scan_enclosure_emi_ground_loop" and idx != last_emi_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("emi_spectrum", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden RF VNA & EMI bench state: {h['fault']}.",
            (
                f"True VNA calibration & S₁₁ state: SOLT 50 Ω = {h['load_s11_base_db']:.1f} dB, "
                f"phase err = {h['phase_err_base_deg']:.2f}°, DUT S₁₁ = {h['min_s11_base_db']:.1f} dB, "
                f"de-embed residual = {h['deembed_residual_base_db']:.3f} dB."
            ),
            (
                f"True EMI & impedance state: floor = {h['noise_floor_base_dbm']:.1f} dBm, "
                f"peak spur = {h['peak_spur_base_dbm']:.1f} dBm @ {h['spur_freq_mhz']:.0f} MHz, "
                f"Z_in = {h['z_real_base_ohm']:.1f} {h['z_imag_base_ohm']:+.1f}j Ω."
            ),
        ]
