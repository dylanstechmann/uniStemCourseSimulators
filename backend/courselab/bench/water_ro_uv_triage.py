"""Synthetic reverse-osmosis membrane fouling, salt-rejection & UV-C fluence triage."""

from __future__ import annotations

import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "membrane-scaling-flux-drop",
    "o-ring-permeate-bypass",
    "uv-quartz-sleeve-fouling",
    "feed-conductivity-probe-drift",
)

EXPECTED_FINDING = {
    "membrane-scaling-flux-drop": "membrane-scaling-flux-drop",
    "o-ring-permeate-bypass": "o-ring-permeate-bypass",
    "uv-quartz-sleeve-fouling": "uv-quartz-sleeve-fouling",
    "feed-conductivity-probe-drift": "feed-conductivity-probe-drift",
}

EXPECTED_CORRECTIVE_ACTION = {
    "membrane-scaling-flux-drop": "perform-citric-acid-cip-descaling-and-audit-antiscalant-dosing",
    "o-ring-permeate-bypass": "replace-damaged-interconnector-o-ring-and-retest-salt-rejection",
    "uv-quartz-sleeve-fouling": "clean-uv-quartz-sleeve-and-reverify-254nm-fluence",
    "feed-conductivity-probe-drift": "recalibrate-feed-conductivity-probe-with-kcl-standards",
}

OSMOTIC_PRESSURE_BAR = 0.30
UV_REACTOR_DOSE_CONST = 480.0


class WaterRoUvTriageModel(ProtocolModel):
    protocol_id = "water-ro-membrane-fouling-and-uv-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "isolation-and-scope-verified",
            "conductivity-probe-cal-checked",
            "ro-feed-and-dp-scanned",
            "ro-permeate-flux-tested",
            "permeate-salt-rejection-audited",
            "uvc-fluence-and-uvt-measured",
            "ro-skid-depressurized-safe",
            "water-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Nominal healthy lab-utility non-potable RO/DI + 254 nm UV-C polishing skid
        feed_temp_c = round(rng.uniform(21.2, 23.6), 1)
        true_feed_cond_us_cm = round(rng.uniform(505.0, 555.0), 1)
        probe_gain_error_pct = round(rng.uniform(-1.8, 1.8), 2)
        membrane_dp_bar = round(rng.uniform(0.70, 1.30), 2)
        permeability_lmh_per_bar = round(rng.uniform(2.25, 2.55), 2)
        true_salt_rejection_pct = round(rng.uniform(98.90, 99.40), 2)
        uvt_254_pct = round(rng.uniform(92.5, 97.5), 1)
        sleeve_transmission_factor = round(rng.uniform(0.96, 1.00), 3)

        if fault == "membrane-scaling-flux-drop":
            membrane_dp_bar = round(rng.uniform(3.10, 4.35), 2)
            permeability_lmh_per_bar = round(rng.uniform(0.68, 0.90), 2)
            true_salt_rejection_pct = round(rng.uniform(98.85, 99.35), 2)
        elif fault == "o-ring-permeate-bypass":
            true_salt_rejection_pct = round(rng.uniform(84.50, 90.50), 2)
        elif fault == "uv-quartz-sleeve-fouling":
            uvt_254_pct = round(rng.uniform(46.0, 62.0), 1)
            sleeve_transmission_factor = round(rng.uniform(0.34, 0.43), 3)
        elif fault == "feed-conductivity-probe-drift":
            probe_gain_error_pct = round(rng.uniform(17.5, 26.5), 2)

        return {
            "hidden": {
                "fault": fault,
                "feed_temp_c": feed_temp_c,
                "true_feed_cond_us_cm": true_feed_cond_us_cm,
                "probe_gain_error_pct": probe_gain_error_pct,
                "membrane_dp_bar": membrane_dp_bar,
                "permeability_lmh_per_bar": permeability_lmh_per_bar,
                "true_salt_rejection_pct": true_salt_rejection_pct,
                "uvt_254_pct": uvt_254_pct,
                "sleeve_transmission_factor": sleeve_transmission_factor,
            },
            "isolation_verified": False,
            "skid_armed": False,
            "skid_parked": False,
            "cal_checked": False,
            "cal_data": None,
            "feed_scanned": False,
            "feed_data": None,
            "flux_done": False,
            "flux_data": None,
            "rejection_audited": False,
            "rejection_data": None,
            "uv_done": False,
            "uv_data": None,
            "report": None,
        }

    # Internal guards ---------------------------------------------------------

    def _require_skid_ready(self, state: dict) -> None:
        if not state["isolation_verified"]:
            raise ActionRejected(
                "Verify skid bypass isolation and non-potable educational scope before operating the simulated RO/UV skid"
            )
        if state["skid_parked"]:
            raise ActionRejected(
                "Simulated RO/UV skid is depressurized in safe standby; re-verify isolation and non-potable scope before resuming water diagnostics"
            )

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        cal_tol = float(p["cond_cal_tolerance_pct"])
        dp_lim = float(p["ro_dp_limit_bar"])
        flux_min = float(p["ro_flux_min_lmh"])
        rej_min = float(p["ro_salt_rejection_min_pct"])
        perm_lim = float(p["permeate_cond_limit_us_cm"])
        uvt_min = float(p["uvt_min_pct"])
        fluence_min = float(p["uvc_fluence_min_mj_cm2"])

        if state["skid_parked"]:
            scope_str = "DEPRESSURIZED SAFE (0.0 bar RO vessel, UV shuttered, hold tag applied)"
        elif state["isolation_verified"]:
            scope_str = "VERIFIED (lab-utility bypass isolated, non-potable educational sim)"
        else:
            scope_str = "NOT VERIFIED (isolation valves & non-potable scope pending)"

        if state["cal_data"]:
            c = state["cal_data"]
            c_flag = "PASS" if c["cal_pass"] else "PROBE CAL DRIFT"
            cal_str = (
                f"1413 µS/cm std read {c['high_std_read_us_cm']:.1f} µS/cm "
                f"(error {c['high_std_error_pct']:+.1f}%, limit ±{cal_tol:.0f}%, {c_flag})"
            )
        else:
            cal_str = "not checked"

        if state["feed_data"]:
            f = state["feed_data"]
            dp_flag = "HIGH ΔP SCALING" if f["dp_alert"] else "PASS"
            feed_str = (
                f"feed {f['feed_cond_measured_us_cm']:.1f} µS/cm ({f['feed_temp_c']:.1f} °C), "
                f"vessel ΔP {f['membrane_dp_bar']:.2f} bar (limit ≤ {dp_lim:.1f} bar, {dp_flag})"
            )
        else:
            feed_str = "not scanned"

        if state["flux_data"]:
            fl = state["flux_data"]
            flags = []
            if fl["flux_alert"]:
                flags.append("LOW FLUX")
            if fl["under_pressure"]:
                flags.append("UNDER-PRESSURE")
            elif fl["over_pressure"]:
                flags.append("OVER-PRESSURE")
            fl_flag = ", ".join(flags) if flags else "PASS"
            flux_str = (
                f"{fl['feed_pressure_bar']:.1f} bar: permeate flux {fl['flux_lmh']:.1f} LMH "
                f"(limit ≥ {flux_min:.0f} LMH), recovery {fl['recovery_pct']:.1f}% ({fl_flag})"
            )
        else:
            flux_str = "not tested"

        if state["rejection_data"]:
            r = state["rejection_data"]
            r_flag = (
                "O-RING BYPASS ALERT"
                if r["bypass_alert"]
                else "LOW REJECTION"
                if r["rejection_alert"]
                else "PASS"
            )
            rej_str = (
                f"permeate {r['permeate_cond_us_cm']:.1f} µS/cm (≤ {perm_lim:.0f} µS/cm), "
                f"salt rejection {r['salt_rejection_pct']:.2f}% (≥ {rej_min:.1f}%, {r_flag})"
            )
        else:
            rej_str = "not audited"

        if state["uv_data"]:
            u = state["uv_data"]
            flags = []
            if u["uvt_alert"]:
                flags.append("LOW UVT")
            if u["fluence_alert"]:
                flags.append("LOW FLUENCE")
            if u["under_flow"]:
                flags.append("UNDER-FLOW")
            elif u["over_flow"]:
                flags.append("OVER-FLOW")
            u_flag = ", ".join(flags) if flags else "PASS"
            uv_str = (
                f"{u['flow_lpm']:.1f} L/min: UVT {u['uvt_254_pct']:.1f}% (≥ {uvt_min:.0f}%), "
                f"fluence {u['delivered_fluence_mj_cm2']:.1f} mJ/cm² (≥ {fluence_min:.0f} mJ/cm², {u_flag})"
            )
        else:
            uv_str = "not measured"

        panels = [
            {
                "title": "Synthetic non-potable RO membrane & UV-C skid",
                "rows": [
                    ["Skid isolation & non-potable scope", scope_str],
                    ["Conductivity probe 2-pt calibration", cal_str],
                    ["RO feed & vessel differential ΔP", feed_str],
                    ["RO permeate flux & recovery test", flux_str],
                    ["Permeate salt rejection & conductivity", rej_str],
                    ["254 nm UV-C transmittance & fluence", uv_str],
                ],
            }
        ]
        if state["flux_data"] or state["rejection_data"] or state["uv_data"]:
            rows = []
            if state["flux_data"]:
                fl = state["flux_data"]
                rows.append([f"Normalized flux (target ≥ {flux_min:.0f} LMH)", f"{fl['flux_lmh']:.1f} LMH"])
            if state["rejection_data"]:
                r = state["rejection_data"]
                rows.append(
                    [
                        f"Salt rejection (target ≥ {rej_min:.1f}%)",
                        f"{r['salt_rejection_pct']:.2f}% (permeate {r['permeate_cond_us_cm']:.1f} µS/cm)",
                    ]
                )
            if state["uv_data"]:
                u = state["uv_data"]
                rows.append(
                    [
                        f"UV-C fluence (target ≥ {fluence_min:.0f} mJ/cm²)",
                        f"{u['delivered_fluence_mj_cm2']:.1f} mJ/cm² (UVT {u['uvt_254_pct']:.1f}%)",
                    ]
                )
            panels.append({"title": "Latest RO & UV-C process telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_isolation_and_non_potable_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["isolation_verified"] = True
        state["skid_armed"] = True
        state["skid_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Lab-utility RO/UV skid bypass isolation, pressure-relief valve, and non-potable educational scope confirmed "
                "(strictly synthetic teaching water-utility model — non-operational, NOT EPA drinking-water compliance, "
                "NOT NSF/ANSI 55/58 certification, and NOT clinical/pharmaceutical water release authorization).",
                {"isolation_verified": True, "skid_parked": False},
            )
        ]

    def act_check_conductivity_probe_cal(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_skid_ready(state)
        h = state["hidden"]
        p = self.parameters
        low_std = float(p["cond_low_std_us_cm"])
        high_std = float(p["cond_high_std_us_cm"])
        tol_pct = float(p["cond_cal_tolerance_pct"])

        gain = 1.0 + (h["probe_gain_error_pct"] / 100.0)
        low_read = round(low_std * gain * (1.0 + rng.uniform(-0.008, 0.008)), 1)
        high_read = round(high_std * gain * (1.0 + rng.uniform(-0.008, 0.008)), 1)
        low_err_pct = round(((low_read - low_std) / low_std) * 100.0, 2)
        high_err_pct = round(((high_read - high_std) / high_std) * 100.0, 2)
        max_abs_err = round(max(abs(low_err_pct), abs(high_err_pct)), 2)
        cal_pass = max_abs_err <= tol_pct

        state["cal_checked"] = True
        state["cal_data"] = {
            "low_std_us_cm": low_std,
            "low_std_read_us_cm": low_read,
            "low_std_error_pct": low_err_pct,
            "high_std_us_cm": high_std,
            "high_std_read_us_cm": high_read,
            "high_std_error_pct": high_err_pct,
            "max_abs_error_pct": max_abs_err,
            "cal_pass": cal_pass,
        }
        state["clock"] += 1.5

        status = (
            f"PASS (both KCl buffer checks within ±{tol_pct:.0f}%)"
            if cal_pass
            else f"CALIBRATION DRIFT FAULT (max error {max_abs_err:.1f}% > ±{tol_pct:.0f}% tolerance — feed conductivity probe drifted!)"
        )
        events = [
            Event(
                "readout",
                f"2-point feed conductivity probe KCl calibration check: "
                f"{low_std:.0f} µS/cm std → {low_read:.1f} µS/cm ({low_err_pct:+.1f}%), "
                f"{high_std:.0f} µS/cm std → {high_read:.1f} µS/cm ({high_err_pct:+.1f}%) — {status}.",
                dict(state["cal_data"]),
            )
        ]
        if not cal_pass:
            coach(
                state,
                events,
                f"The feed conductivity probe fails the 2-point KCl buffer verification by more than ±{tol_pct:.0f}%. Complete the RO and UV checks to confirm whether membrane and UV hardware are actually healthy before diagnosing feed-conductivity-probe-drift.",
            )
        return events

    def act_scan_ro_feed_and_dp(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_skid_ready(state)
        h = state["hidden"]
        dp_lim = float(self.parameters["ro_dp_limit_bar"])

        gain = 1.0 + (h["probe_gain_error_pct"] / 100.0)
        feed_cond_meas = round(
            h["true_feed_cond_us_cm"] * gain * (1.0 + rng.uniform(-0.01, 0.01)), 1
        )
        dp_bar = round(max(0.2, h["membrane_dp_bar"] + rng.uniform(-0.08, 0.08)), 2)
        temp_c = round(h["feed_temp_c"] + rng.uniform(-0.2, 0.2), 1)
        dp_alert = dp_bar > dp_lim

        state["feed_scanned"] = True
        state["feed_data"] = {
            "feed_temp_c": temp_c,
            "feed_cond_measured_us_cm": feed_cond_meas,
            "membrane_dp_bar": dp_bar,
            "dp_limit_bar": dp_lim,
            "dp_alert": dp_alert,
        }
        state["clock"] += 1.0

        status = (
            f"HIGH ΔP SCALING ALERT ({dp_bar:.2f} bar > {dp_lim:.1f} bar limit — fouled feed spacers / scaling!)"
            if dp_alert
            else f"PASS (vessel ΔP ≤ {dp_lim:.1f} bar)"
        )
        events = [
            Event(
                "readout",
                f"RO feed & pressure-vessel ΔP scan: feed temp = {temp_c:.1f} °C, "
                f"feed conductivity probe = {feed_cond_meas:.1f} µS/cm, "
                f"membrane differential pressure ΔP = {dp_bar:.2f} bar — {status}.",
                dict(state["feed_data"]),
            )
        ]
        if dp_alert:
            coach(
                state,
                events,
                f"Elevated feed-to-concentrate differential pressure (> {dp_lim:.1f} bar) points to mineral scaling or spacer fouling inside the spiral-wound RO element. Run the flux and salt-rejection tests to confirm.",
            )
        return events

    def act_run_ro_permeate_flux_test(
        self,
        state: dict,
        rng: random.Random,
        feed_pressure_bar: float,
    ) -> list[Event]:
        self._require_skid_ready(state)
        h = state["hidden"]
        p = self.parameters
        p_min = float(p["ro_feed_pressure_min_bar"])
        p_max = float(p["ro_feed_pressure_max_bar"])
        flux_min = float(p["ro_flux_min_lmh"])

        under_pressure = feed_pressure_bar < p_min
        over_pressure = feed_pressure_bar > p_max
        pressure_valid = not under_pressure and not over_pressure

        net_driving_bar = max(0.5, feed_pressure_bar - OSMOTIC_PRESSURE_BAR)
        flux_lmh = round(
            max(1.0, h["permeability_lmh_per_bar"] * net_driving_bar * (1.0 + rng.uniform(-0.025, 0.025))),
            1,
        )
        # Synthetic recovery scales modestly with flux
        recovery_pct = round(min(85.0, max(15.0, 28.0 + 1.15 * flux_lmh)), 1)
        flux_alert = flux_lmh < flux_min

        state["flux_done"] = True
        state["flux_data"] = {
            "feed_pressure_bar": round(feed_pressure_bar, 1),
            "net_driving_pressure_bar": round(net_driving_bar, 2),
            "flux_lmh": flux_lmh,
            "flux_min_lmh": flux_min,
            "recovery_pct": recovery_pct,
            "flux_alert": flux_alert,
            "under_pressure": under_pressure,
            "over_pressure": over_pressure,
            "pressure_valid": pressure_valid,
        }
        state["clock"] += 2.0

        notes = []
        if under_pressure:
            notes.append(f"UNDER-PRESSURE ({feed_pressure_bar:.1f} bar < {p_min:.0f} bar operating floor)")
        elif over_pressure:
            notes.append(f"OVER-PRESSURE ({feed_pressure_bar:.1f} bar > {p_max:.0f} bar compaction limit)")
        if flux_alert:
            notes.append(f"LOW PERMEATE FLUX ({flux_lmh:.1f} LMH < {flux_min:.0f} LMH target!)")
        if not notes:
            notes.append(f"PASS (flux ≥ {flux_min:.0f} LMH within safe {p_min:.0f}–{p_max:.0f} bar window)")

        events = [
            Event(
                "readout",
                f"RO permeate flux test @ {feed_pressure_bar:.1f} bar feed pressure (NDP {net_driving_bar:.2f} bar): "
                f"normalized flux = {flux_lmh:.1f} LMH, recovery = {recovery_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["flux_data"]),
            )
        ]
        if not pressure_valid:
            coach(
                state,
                events,
                f"Operate the RO feed pressure inside the safe {p_min:.0f}–{p_max:.0f} bar window (e.g. 12.0 bar) to evaluate permeate flux without membrane compaction or low-pressure starvation.",
            )
        elif flux_alert:
            coach(
                state,
                events,
                f"Permeate flux dropped below {flux_min:.0f} LMH alongside elevated ΔP — hallmark of RO membrane scaling/fouling. Audit salt rejection next to confirm the barrier layer is still intact.",
            )
        return events

    def act_audit_permeate_salt_rejection(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_skid_ready(state)
        if not state["flux_done"]:
            raise ActionRejected(
                "Run the RO permeate flux test to establish steady permeate flow before auditing salt rejection"
            )
        h = state["hidden"]
        p = self.parameters
        rej_min = float(p["ro_salt_rejection_min_pct"])
        bypass_lim = float(p["ro_bypass_rejection_alert_pct"])
        perm_lim = float(p["permeate_cond_limit_us_cm"])

        true_feed = h["true_feed_cond_us_cm"]
        true_rej = h["true_salt_rejection_pct"]
        permeate_cond = round(
            max(1.0, true_feed * (1.0 - true_rej / 100.0) * (1.0 + rng.uniform(-0.025, 0.025))),
            1,
        )
        # Verified benchtop reference check uses verified feed conductivity so probe drift doesn't masquerade as RO failure
        salt_rejection_pct = round(
            max(50.0, min(99.9, (1.0 - permeate_cond / true_feed) * 100.0)), 2
        )
        bypass_alert = salt_rejection_pct < bypass_lim
        rejection_alert = salt_rejection_pct < rej_min
        permeate_cond_alert = permeate_cond > perm_lim

        state["rejection_audited"] = True
        state["rejection_data"] = {
            "permeate_cond_us_cm": permeate_cond,
            "verified_feed_cond_us_cm": true_feed,
            "salt_rejection_pct": salt_rejection_pct,
            "rejection_min_pct": rej_min,
            "permeate_cond_limit_us_cm": perm_lim,
            "bypass_alert": bypass_alert,
            "rejection_alert": rejection_alert,
            "permeate_cond_alert": permeate_cond_alert,
            "rejection_pass": not rejection_alert and not permeate_cond_alert,
        }
        state["clock"] += 1.5

        if bypass_alert or permeate_cond_alert:
            status = (
                f"PERMEATE BYPASS ALERT (rejection {salt_rejection_pct:.2f}% < {bypass_lim:.0f}% and "
                f"permeate {permeate_cond:.1f} µS/cm > {perm_lim:.0f} µS/cm — interconnector O-ring bypass!)"
            )
        elif rejection_alert:
            status = f"LOW SALT REJECTION ({salt_rejection_pct:.2f}% < {rej_min:.1f}%)"
        else:
            status = (
                f"PASS (verified salt rejection ≥ {rej_min:.1f}%, permeate conductivity ≤ {perm_lim:.0f} µS/cm)"
            )

        events = [
            Event(
                "readout",
                f"Permeate conductivity & salt-rejection audit (grab-verified feed {true_feed:.1f} µS/cm): "
                f"permeate = {permeate_cond:.1f} µS/cm, salt rejection = {salt_rejection_pct:.2f}% — {status}.",
                dict(state["rejection_data"]),
            )
        ]
        if bypass_alert:
            coach(
                state,
                events,
                f"Salt rejection dropped sharply below {bypass_lim:.0f}% and permeate conductivity spiked above {perm_lim:.0f} µS/cm despite normal vessel ΔP — classic O-ring permeate-tube bypass.",
            )
        return events

    def act_measure_uvc_fluence_and_uvt(
        self,
        state: dict,
        rng: random.Random,
        flow_lpm: float,
    ) -> list[Event]:
        self._require_skid_ready(state)
        h = state["hidden"]
        p = self.parameters
        q_min = float(p["uv_flow_min_lpm"])
        q_max = float(p["uv_flow_max_lpm"])
        uvt_min = float(p["uvt_min_pct"])
        fluence_min = float(p["uvc_fluence_min_mj_cm2"])

        under_flow = flow_lpm < q_min
        over_flow = flow_lpm > q_max
        flow_valid = not under_flow and not over_flow

        uvt_pct = round(
            min(99.5, max(20.0, h["uvt_254_pct"] + rng.uniform(-0.8, 0.8))), 1
        )
        raw_fluence = (
            UV_REACTOR_DOSE_CONST
            * h["sleeve_transmission_factor"]
            * ((uvt_pct / 100.0) ** 1.6)
            / flow_lpm
        )
        delivered_fluence = round(
            max(2.0, raw_fluence * (1.0 + rng.uniform(-0.025, 0.025))), 1
        )
        uvt_alert = uvt_pct < uvt_min
        fluence_alert = delivered_fluence < fluence_min

        state["uv_done"] = True
        state["uv_data"] = {
            "flow_lpm": round(flow_lpm, 1),
            "uvt_254_pct": uvt_pct,
            "delivered_fluence_mj_cm2": delivered_fluence,
            "uvt_min_pct": uvt_min,
            "fluence_min_mj_cm2": fluence_min,
            "uvt_alert": uvt_alert,
            "fluence_alert": fluence_alert,
            "under_flow": under_flow,
            "over_flow": over_flow,
            "flow_valid": flow_valid,
            "uv_pass": flow_valid and not uvt_alert and not fluence_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_flow:
            notes.append(f"UNDER-FLOW ({flow_lpm:.1f} L/min < {q_min:.0f} L/min — lamp thermal stagnation risk)")
        elif over_flow:
            notes.append(f"OVER-FLOW ({flow_lpm:.1f} L/min > {q_max:.0f} L/min — excessive hydraulic velocity)")
        if uvt_alert:
            notes.append(f"LOW 254 nm UVT ({uvt_pct:.1f}% < {uvt_min:.0f}% floor)")
        if fluence_alert:
            if flow_valid or uvt_alert:
                notes.append(
                    f"LOW UV-C FLUENCE ({delivered_fluence:.1f} mJ/cm² < {fluence_min:.0f} mJ/cm² minimum — quartz sleeve fouled!)"
                )
            else:
                notes.append(
                    f"LOW UV-C FLUENCE ({delivered_fluence:.1f} mJ/cm² < {fluence_min:.0f} mJ/cm² minimum due to out-of-window flow)"
                )
        if not notes:
            notes.append(
                f"PASS (UVT ≥ {uvt_min:.0f}%, delivered fluence ≥ {fluence_min:.0f} mJ/cm²)"
            )

        events = [
            Event(
                "readout",
                f"254 nm UV-C reactor check @ {flow_lpm:.1f} L/min: UVT = {uvt_pct:.1f}%, "
                f"delivered fluence = {delivered_fluence:.1f} mJ/cm² — {'; '.join(notes)}.",
                dict(state["uv_data"]),
            )
        ]
        if not flow_valid:
            coach(
                state,
                events,
                f"Operate the UV-C reactor flow inside the safe {q_min:.0f}–{q_max:.0f} L/min window (e.g. 5.0 L/min) for valid residence time without lamp overheating.",
            )
        elif uvt_alert or fluence_alert:
            coach(
                state,
                events,
                f"254 nm transmittance (< {uvt_min:.0f}%) and delivered fluence (< {fluence_min:.0f} mJ/cm²) collapsed even though RO membrane ΔP, flux, and salt rejection are nominal — signature of UV quartz sleeve fouling.",
            )
        return events

    def act_depressurize_and_park_ro_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["skid_armed"]
        state["skid_armed"] = False
        state["skid_parked"] = True
        state["clock"] += 0.5
        msg = (
            "RO booster pump stopped, vessel pressure bled to 0.0 bar, 254 nm UV-C lamp shuttered in safe standby, and maintenance hold tag applied."
            if was_armed
            else "Confirmed RO vessel is depressurized at 0.0 bar and UV-C skid is parked in safe standby."
        )
        return [Event("info", msg, {"skid_armed": False, "skid_parked": True})]

    def act_submit_water_triage(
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
                f"Submitted RO/UV water triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        cal_tol = float(p["cond_cal_tolerance_pct"])
        dp_lim = float(p["ro_dp_limit_bar"])
        p_min = float(p["ro_feed_pressure_min_bar"])
        p_max = float(p["ro_feed_pressure_max_bar"])
        flux_min = float(p["ro_flux_min_lmh"])
        rej_min = float(p["ro_salt_rejection_min_pct"])
        perm_lim = float(p["permeate_cond_limit_us_cm"])
        q_min = float(p["uv_flow_min_lpm"])
        q_max = float(p["uv_flow_max_lpm"])
        uvt_min = float(p["uvt_min_pct"])
        fluence_min = float(p["uvc_fluence_min_mj_cm2"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["isolation-and-scope-verified"] = (
            state["isolation_verified"],
            "Verified skid bypass isolation and non-potable educational scope boundary before testing."
            if state["isolation_verified"]
            else "Verify skid bypass isolation and non-potable scope before running RO/UV diagnostics.",
        )

        results["conductivity-probe-cal-checked"] = (
            state["cal_checked"],
            f"Completed 2-point KCl conductivity probe check (max error {state['cal_data']['max_abs_error_pct']:.1f}%, limit ±{cal_tol:.0f}%)."
            if state["cal_checked"] and state["cal_data"]
            else f"Verify feed conductivity probe with 2-point KCl standards (tolerance ±{cal_tol:.0f}%).",
        )

        results["ro-feed-and-dp-scanned"] = (
            state["feed_scanned"],
            f"Scanned RO feed conductivity ({state['feed_data']['feed_cond_measured_us_cm']:.1f} µS/cm) and vessel ΔP ({state['feed_data']['membrane_dp_bar']:.2f} bar, limit ≤ {dp_lim:.1f} bar)."
            if state["feed_scanned"] and state["feed_data"]
            else f"Scan RO feed temperature, conductivity, and vessel differential pressure ΔP (limit ≤ {dp_lim:.1f} bar).",
        )

        flux_ok = bool(
            state["flux_done"]
            and state["flux_data"]
            and state["flux_data"]["pressure_valid"]
        )
        if flux_ok and state["flux_data"]:
            flux_detail = (
                f"Ran permeate flux test within safe feed pressure ({state['flux_data']['feed_pressure_bar']:.1f} bar, flux {state['flux_data']['flux_lmh']:.1f} LMH, target ≥ {flux_min:.0f} LMH)."
            )
        elif state["flux_done"]:
            flux_detail = (
                f"Ran permeate flux test, but feed pressure was outside the safe {p_min:.0f}–{p_max:.0f} bar operating window."
            )
        else:
            flux_detail = (
                f"Run permeate flux test within safe {p_min:.0f}–{p_max:.0f} bar feed pressure (target ≥ {flux_min:.0f} LMH)."
            )
        results["ro-permeate-flux-tested"] = (flux_ok, flux_detail)

        results["permeate-salt-rejection-audited"] = (
            state["rejection_audited"],
            f"Audited permeate conductivity ({state['rejection_data']['permeate_cond_us_cm']:.1f} µS/cm vs ≤ {perm_lim:.0f} µS/cm) and salt rejection ({state['rejection_data']['salt_rejection_pct']:.2f}% vs ≥ {rej_min:.1f}%)."
            if state["rejection_audited"] and state["rejection_data"]
            else f"Audit permeate conductivity (≤ {perm_lim:.0f} µS/cm) and salt rejection (≥ {rej_min:.1f}%).",
        )

        uv_ok = bool(
            state["uv_done"]
            and state["uv_data"]
            and state["uv_data"]["flow_valid"]
        )
        if uv_ok and state["uv_data"]:
            uv_detail = (
                f"Measured 254 nm UV-C reactor within safe flow window (UVT {state['uv_data']['uvt_254_pct']:.1f}%, fluence {state['uv_data']['delivered_fluence_mj_cm2']:.1f} mJ/cm²)."
            )
        elif state["uv_done"]:
            uv_detail = (
                f"Measured UV-C reactor, but flow rate was outside the safe {q_min:.0f}–{q_max:.0f} L/min window."
            )
        else:
            uv_detail = (
                f"Measure UV-C transmittance (≥ {uvt_min:.0f}%) and delivered fluence (≥ {fluence_min:.0f} mJ/cm²) at {q_min:.0f}–{q_max:.0f} L/min."
            )
        results["uvc-fluence-and-uvt-measured"] = (uv_ok, uv_detail)

        park_safe = state["skid_parked"] and not state["skid_armed"]
        results["ro-skid-depressurized-safe"] = (
            park_safe,
            "Depressurized RO vessel to 0.0 bar, shuttered UV-C lamp, and parked skid in safe standby."
            if park_safe
            else "Depressurize the RO skid to 0.0 bar and park in safe standby before concluding.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["water-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["isolation_verified"]
            and state["cal_checked"]
            and state["feed_scanned"]
            and flux_ok
            and state["rejection_audited"]
            and uv_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires full diagnostics and safe skid depressurization).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden RO/UV lab-utility fault: {h['fault']}.",
            (
                f"True feed & probe state: feed {h['true_feed_cond_us_cm']:.1f} µS/cm ({h['feed_temp_c']:.1f} °C), "
                f"probe gain error {h['probe_gain_error_pct']:+.2f}%."
            ),
            (
                f"True RO membrane state: vessel ΔP = {h['membrane_dp_bar']:.2f} bar, "
                f"permeability = {h['permeability_lmh_per_bar']:.2f} LMH/bar, "
                f"salt rejection = {h['true_salt_rejection_pct']:.2f}%."
            ),
            (
                f"True 254 nm UV-C state: UVT = {h['uvt_254_pct']:.1f}%, "
                f"quartz sleeve transmission factor = {h['sleeve_transmission_factor']:.3f}."
            ),
        ]
