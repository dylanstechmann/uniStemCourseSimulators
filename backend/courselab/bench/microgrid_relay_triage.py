"""Synthetic two-inverter AC microgrid bus-tie synchronization and protective relay triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "phase-angle-slip-mismatch",
    "inverted-ct-polarity-differential",
    "droop-slope-circulating-var",
)


class MicrogridRelayTriageModel(ProtocolModel):
    protocol_id = "microgrid-inverter-sync-and-relay-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "loto-and-relay-settings-verified",
            "bus-voltage-frequency-checked",
            "synchrocheck-honored-before-close",
            "differential-relay-87b-probed",
            "ct-secondary-polarity-inspected",
            "droop-var-sharing-audited",
            "safe-standby-secured-at-end",
            "fault-classified",
            "safe-microgrid-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        p = self.parameters
        fault = rng.choice(FAULTS)

        # Bus A nominal 480 V LL, 60.00 Hz; Bus B matches RMS V and f closely in all 4 modes
        bus_a_v = round(rng.uniform(479.0, 481.0), 1)
        bus_a_hz = round(rng.uniform(59.99, 60.01), 3)
        dv_sign = rng.choice((-1.0, 1.0))
        dv_target_pct = rng.uniform(0.30, 0.90)
        bus_b_v = round(bus_a_v * (1.0 + dv_sign * dv_target_pct / 100.0), 1)
        delta_v_pct = round(abs(bus_b_v - bus_a_v) / bus_a_v * 100.0, 2)

        df_sign = rng.choice((-1.0, 1.0))
        df_target_hz = rng.uniform(0.008, 0.026)
        bus_b_hz = round(bus_a_hz + df_sign * df_target_hz, 3)
        delta_f_hz = round(abs(bus_b_hz - bus_a_hz), 3)

        # Synchroscope phase angle across open tie breaker 52-T
        if fault == "phase-angle-slip-mismatch":
            delta_theta_deg = round(rng.uniform(37.0, 39.0), 1)
            slip_deg_s = round(rng.uniform(0.45, 1.15), 2)
        else:
            delta_theta_deg = round(rng.uniform(0.9, 2.5), 1)
            slip_deg_s = round(rng.uniform(0.05, 0.20), 2)

        # Bus-tie load current, CT polarity, and 87B differential balance
        i_load_pu = round(rng.uniform(0.38, 0.42), 3)
        ct_b_inverted = fault == "inverted-ct-polarity-differential"
        ct_a_angle_deg = round(rng.uniform(-0.4, 0.4), 1)
        ct_b_angle_deg = (
            round(180.0 + rng.uniform(-0.7, 0.7), 1)
            if ct_b_inverted
            else round(rng.uniform(-0.5, 0.5), 1)
        )
        clean_idiff_pu = round(rng.uniform(0.015, 0.034), 3)
        false_idiff_pu = round(
            2.0 * i_load_pu * math.cos(math.radians((ct_b_angle_deg - 180.0) / 2.0)),
            3,
        )

        # Parallel Q-V droop sharing (Inverter A vs Inverter B) at light net reactive load
        vref_a_pu = 1.000
        vref_b_pu = 1.040 if fault == "droop-slope-circulating-var" else 1.000
        q_net_kvar = round(rng.uniform(10.0, 12.0), 1)
        if fault == "droop-slope-circulating-var":
            q_circ_kvar = round(rng.uniform(40.8, 43.2), 1)
            q_b_kvar = round(q_net_kvar / 2.0 + q_circ_kvar, 1)
            q_a_kvar = round(q_net_kvar - q_b_kvar, 1)
            q_circ_kvar = round((q_b_kvar - q_a_kvar) / 2.0, 1)
            v_bus_parallel_v = round(bus_a_v * (1.020 - (0.04 / 84.0) * (q_net_kvar / 2.0)), 1)
            i_tie_closed_pu = round(math.hypot(i_load_pu, q_circ_kvar / 250.0), 3)
        else:
            q_offset = round(rng.uniform(-0.15, 0.15), 2)
            q_a_kvar = round(q_net_kvar / 2.0 - q_offset, 1)
            q_b_kvar = round(q_net_kvar - q_a_kvar, 1)
            q_circ_kvar = round((q_b_kvar - q_a_kvar) / 2.0, 1)
            v_bus_parallel_v = round(bus_a_v * (1.000 - (0.04 / 84.0) * (q_net_kvar / 2.0)), 1)
            i_tie_closed_pu = i_load_pu

        var_sharing_error_pct = round(abs(q_b_kvar - q_a_kvar) / max(q_net_kvar, 1.0) * 100.0, 1)
        x_tie_pu = 0.14

        return {
            "hidden": {
                "fault": fault,
                "bus_a_v": bus_a_v,
                "bus_b_v": bus_b_v,
                "delta_v_pct": delta_v_pct,
                "bus_a_hz": bus_a_hz,
                "bus_b_hz": bus_b_hz,
                "delta_f_hz": delta_f_hz,
                "delta_theta_deg": delta_theta_deg,
                "slip_deg_s": slip_deg_s,
                "x_tie_pu": x_tie_pu,
                "i_load_pu": i_load_pu,
                "i_tie_closed_pu": i_tie_closed_pu,
                "ct_b_inverted": ct_b_inverted,
                "ct_a_angle_deg": ct_a_angle_deg,
                "ct_b_angle_deg": ct_b_angle_deg,
                "clean_idiff_pu": clean_idiff_pu,
                "false_idiff_pu": false_idiff_pu,
                "vref_a_pu": vref_a_pu,
                "vref_b_pu": vref_b_pu,
                "q_net_kvar": q_net_kvar,
                "q_a_kvar": q_a_kvar,
                "q_b_kvar": q_b_kvar,
                "q_circ_kvar": q_circ_kvar,
                "var_sharing_error_pct": var_sharing_error_pct,
                "v_bus_parallel_v": v_bus_parallel_v,
                "base_current_a": p["base_current_a"],
            },
            "loto_relay_verified": False,
            "vf_checked": False,
            "bus_a_v": None,
            "bus_b_v": None,
            "delta_v_pct": None,
            "bus_a_hz": None,
            "bus_b_hz": None,
            "delta_f_hz": None,
            "synchroscope_checked": False,
            "delta_theta_deg": None,
            "slip_deg_s": None,
            "breaker_closed": False,
            "breaker_attempted": False,
            "breaker_closed_cleanly": False,
            "trip_latched": False,
            "trip_cause": None,
            "trip_87b_captured": False,
            "closed_without_loto": False,
            "closed_without_vf_check": False,
            "closed_without_sync_check": False,
            "closed_out_of_phase": False,
            "relay_87b_probed": False,
            "relay_87b_probed_live": False,
            "relay_87b_summary": None,
            "ct_polarity_inspected": False,
            "ct_polarity_summary": None,
            "droop_audited": False,
            "droop_audited_parallel": False,
            "droop_summary": None,
            "standby_secured": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        if state["loto_relay_verified"]:
            loto_text = (
                f"VERIFIED (LOTO clear; 25 sync ≤ {p['max_sync_delta_theta_deg']:g}°; "
                f"87B pickup {p['relay_87b_pickup_pu']:g} pu)"
            )
        else:
            loto_text = "not verified (confirm LOTO clearance & 25/87B settings before closing 52-T)"

        if not state["vf_checked"]:
            vf_text = "not measured"
        else:
            vf_text = (
                f"A {state['bus_a_v']:.1f} V / {state['bus_a_hz']:.3f} Hz · "
                f"B {state['bus_b_v']:.1f} V / {state['bus_b_hz']:.3f} Hz "
                f"(|ΔV| {state['delta_v_pct']:.2f}%, |Δf| {state['delta_f_hz']:.3f} Hz — within sync band)"
            )

        if not state["synchroscope_checked"]:
            sync_text = "not measured"
        else:
            dtheta = state["delta_theta_deg"]
            limit = p["max_sync_delta_theta_deg"]
            if abs(dtheta) > limit:
                sync_text = f"Δθ = {dtheta:.1f}° (OUT OF SYNC — exceeds ≤ {limit:g}° close limit!)"
            else:
                sync_text = f"Δθ = {dtheta:.1f}° (IN SYNC — within ≤ {limit:g}° close window)"

        if state["trip_latched"] and state["trip_cause"] == "out-of-phase-inrush":
            breaker_text = "TRIPPED / LOCKOUT (out-of-phase 50/51 inrush — open & clear to standby)"
        elif state["trip_latched"] and state["trip_cause"] == "differential-87b-nuisance-trip":
            breaker_text = "TRIPPED ON 87B (differential target latched — probe 87B & clear to standby)"
        elif state["breaker_closed"]:
            breaker_text = "CLOSED (Inverters A & B paralleled across bus tie)"
        elif state["standby_secured"]:
            breaker_text = "OPEN (verified safe standby — targets cleared)"
        else:
            breaker_text = "OPEN (pre-sync standby)"

        rows = [
            ["LOTO & relay settings (25 / 87B)", loto_text],
            ["Bus A / Bus B voltage & frequency", vf_text],
            ["Synchroscope phase angle (Relay 25)", sync_text],
            ["Bus-tie breaker 52-T status", breaker_text],
            ["Differential relay 87B probe", state["relay_87b_summary"] or "not probed"],
            ["CT secondary polarity check", state["ct_polarity_summary"] or "not inspected"],
            ["Parallel Q–V droop VAR sharing", state["droop_summary"] or "not audited"],
        ]
        return [{"title": "Synthetic microgrid tie & relay bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_loto_and_relay_settings(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        state["loto_relay_verified"] = True
        state["clock"] += 1.0
        events = [
            Event(
                "readout",
                (
                    f"Pre-energization LOTO & protection check complete: clearances verified, tie breaker 52-T "
                    f"{'CLOSED' if state['breaker_closed'] else 'OPEN'}, Relay 25 sync limits "
                    f"(|ΔV| ≤ {p['max_sync_delta_v_pct']:g}%, |Δf| ≤ {p['max_sync_delta_f_hz']:g} Hz, "
                    f"|Δθ| ≤ {p['max_sync_delta_theta_deg']:g}°), Relay 87B differential pickup "
                    f"{p['relay_87b_pickup_pu']:g} pu (CT ratio 400:5 A, shorting test block closed)."
                ),
                {
                    "loto_cleared": True,
                    "breaker_52t_open": not state["breaker_closed"],
                    "sync_25_max_delta_v_pct": p["max_sync_delta_v_pct"],
                    "sync_25_max_delta_f_hz": p["max_sync_delta_f_hz"],
                    "sync_25_max_delta_theta_deg": p["max_sync_delta_theta_deg"],
                    "relay_87b_pickup_pu": p["relay_87b_pickup_pu"],
                    "ct_ratio": "400:5",
                },
            )
        ]
        if state["breaker_attempted"]:
            coach(
                state,
                events,
                "LOTO and relay settings were verified after tie breaker 52-T was already switched; always complete pre-energization checks first.",
            )
        return events

    def act_check_bus_voltage_and_frequency(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        state["vf_checked"] = True
        state["clock"] += 1.0

        if state["breaker_closed"]:
            va = h["v_bus_parallel_v"]
            vb = h["v_bus_parallel_v"]
            dv_pct = 0.0
            fa = h["bus_a_hz"]
            fb = h["bus_a_hz"]
            df_hz = 0.0
            note = "buses currently tied through closed 52-T"
        else:
            va = h["bus_a_v"]
            vb = h["bus_b_v"]
            dv_pct = h["delta_v_pct"]
            fa = h["bus_a_hz"]
            fb = h["bus_b_hz"]
            df_hz = h["delta_f_hz"]
            note = "within V/f sync band — still verify synchroscope Δθ before closing 52-T"

        state["bus_a_v"] = va
        state["bus_b_v"] = vb
        state["delta_v_pct"] = dv_pct
        state["bus_a_hz"] = fa
        state["bus_b_hz"] = fb
        state["delta_f_hz"] = df_hz

        within_band = dv_pct <= p["max_sync_delta_v_pct"] and df_hz <= p["max_sync_delta_f_hz"]
        events = [
            Event(
                "readout",
                (
                    f"Bus V/f metering: Bus A = {va:.1f} V LL, {fa:.3f} Hz; Bus B = {vb:.1f} V LL, {fb:.3f} Hz "
                    f"(|ΔV| = {dv_pct:.2f}% ≤ {p['max_sync_delta_v_pct']:g}%, "
                    f"|Δf| = {df_hz:.3f} Hz ≤ {p['max_sync_delta_f_hz']:g} Hz — {note})."
                ),
                {
                    "bus_a_v": va,
                    "bus_b_v": vb,
                    "delta_v_pct": dv_pct,
                    "bus_a_hz": fa,
                    "bus_b_hz": fb,
                    "delta_f_hz": df_hz,
                    "within_vf_sync_band": within_band,
                    "breaker_closed": state["breaker_closed"],
                },
            )
        ]
        if not state["loto_relay_verified"]:
            coach(
                state,
                events,
                "Verify LOTO clearance and protection relay 25/87B settings before proceeding to breaker switching.",
            )
        return events

    def act_measure_synchroscope_phase_angle(self, state: dict, rng: random.Random) -> list[Event]:
        if state["breaker_closed"]:
            raise ActionRejected(
                "Bus-tie breaker 52-T is already closed; open 52-T to measure open-tie synchroscope phase angle"
            )
        p = self.parameters
        h = state["hidden"]
        dtheta = h["delta_theta_deg"]
        slip = h["slip_deg_s"]
        limit = p["max_sync_delta_theta_deg"]
        in_sync = abs(dtheta) <= limit

        state["synchroscope_checked"] = True
        state["delta_theta_deg"] = dtheta
        state["slip_deg_s"] = slip
        state["clock"] += 1.0

        if in_sync:
            msg = (
                f"Synchroscope (Relay 25): phase-angle difference Δθ = {dtheta:.1f}° "
                f"(slip {slip:.2f} °/s) — IN SYNC (within ≤ {limit:g}° close window; safe to close 52-T)."
            )
        else:
            msg = (
                f"Synchroscope (Relay 25): phase-angle difference Δθ = {dtheta:.1f}° "
                f"(slip {slip:.2f} °/s) — OUT OF SYNC (exceeds ≤ {limit:g}° close limit! "
                "Closing 52-T now would trigger severe out-of-phase transient inrush and overcurrent trip)."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "delta_theta_deg": dtheta,
                    "slip_deg_s": slip,
                    "sync_limit_deg": limit,
                    "in_sync": in_sync,
                },
            )
        ]
        if not in_sync:
            coach(
                state,
                events,
                f"Synchroscope shows Δθ = {dtheta:.1f}° (> {limit:g}°) despite matching RMS voltage and frequency! Do NOT close tie breaker 52-T; complete non-invasive 87B/CT/droop checks, confirm safe standby, and hold for sync-angle fix.",
            )
        return events

    def act_close_tie_breaker_under_sync(self, state: dict, rng: random.Random) -> list[Event]:
        if state["breaker_closed"]:
            raise ActionRejected("Bus-tie breaker 52-T is already closed")
        if state["trip_latched"]:
            raise ActionRejected(
                "Protection trip lockout is latched on 52-T; run open_tie_and_safe_standby to clear targets first"
            )

        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        limit = p["max_sync_delta_theta_deg"]

        state["breaker_attempted"] = True
        state["standby_secured"] = False
        state["clock"] += 1.5
        events: list[Event] = []

        if not state["loto_relay_verified"]:
            state["closed_without_loto"] = True
            coach(
                state,
                events,
                "Always verify LOTO clearance and protection relay 25/87B settings before closing bus-tie breaker 52-T.",
            )
        if not state["vf_checked"]:
            state["closed_without_vf_check"] = True
            coach(
                state,
                events,
                "Always check Bus A and Bus B RMS voltage and frequency before closing bus-tie breaker 52-T.",
            )
        if not state["synchroscope_checked"]:
            state["closed_without_sync_check"] = True
            events.append(
                Event(
                    "consequence",
                    "Commanded bus-tie breaker 52-T CLOSE without checking synchroscope phase angle (Relay 25)!",
                    {"synchroscope_checked": False, "breaker_state": "CLOSING_UNVERIFIED"},
                )
            )
            coach(
                state,
                events,
                f"Never close bus-tie breaker 52-T without first verifying synchroscope |Δθ| ≤ {limit:g}°!",
            )

        dtheta = h["delta_theta_deg"]
        if fault == "phase-angle-slip-mismatch" or abs(dtheta) > limit:
            state["closed_out_of_phase"] = True
            state["breaker_closed"] = False
            state["trip_latched"] = True
            state["trip_cause"] = "out-of-phase-inrush"
            inrush_pu = round(2.0 * math.sin(math.radians(abs(dtheta) / 2.0)) / h["x_tie_pu"], 2)
            inrush_a = round(inrush_pu * p["base_current_a"], 0)
            events.append(
                Event(
                    "consequence",
                    (
                        f"OUT-OF-PHASE BREAKER CLOSE TRIP (50/51 LOCKOUT): closing 52-T across Δθ = {dtheta:.1f}° "
                        f"(> {limit:g}° sync window) drove severe transient inrush I_peak = {inrush_pu:.2f} pu "
                        f"({inrush_a:.0f} A) — instantaneous overcurrent tripped 52-T OPEN and latched lockout!"
                    ),
                    {
                        "breaker_state": "TRIPPED_LOCKOUT",
                        "trip_cause": "out-of-phase-inrush",
                        "delta_theta_deg": dtheta,
                        "inrush_pu": inrush_pu,
                        "inrush_a": inrush_a,
                        "out_of_phase_trip": True,
                        "nuisance_trip_87b": False,
                    },
                )
            )
            coach(
                state,
                events,
                "Out-of-phase closing causes dangerous transient current and inverter/switchgear stress. Clear lockout to safe standby and hold the microgrid tie open for sync-angle correction.",
            )
            return events

        if fault == "inverted-ct-polarity-differential":
            state["breaker_closed"] = False
            state["breaker_closed_cleanly"] = True
            state["trip_latched"] = True
            state["trip_cause"] = "differential-87b-nuisance-trip"
            state["trip_87b_captured"] = True
            events.append(
                Event(
                    "readout",
                    (
                        f"Tie breaker 52-T closed smoothly in sync (Δθ = {dtheta:.1f}°, balanced through-load "
                        f"I_load = {h['i_load_pu']:.3f} pu), then IMMEDIATELY TRIPPED OPEN on Bus Differential Relay 87B "
                        f"(false |I_diff| = {h['false_idiff_pu']:.3f} pu > {p['relay_87b_pickup_pu']:g} pu pickup)! "
                        "Probe 87B oscillography and inspect CT secondary polarity."
                    ),
                    {
                        "breaker_state": "TRIPPED_87B",
                        "trip_cause": "differential-87b-nuisance-trip",
                        "delta_theta_deg": dtheta,
                        "i_load_pu": h["i_load_pu"],
                        "idiff_pu": h["false_idiff_pu"],
                        "out_of_phase_trip": False,
                        "nuisance_trip_87b": True,
                    },
                )
            )
            coach(
                state,
                events,
                "87B differential relay tripped immediately under normal balanced through-load; probe 87B metering/oscillography and inspect CT secondary polarity for a 180° reversal.",
            )
            return events

        # Clean close ("none" or "droop-slope-circulating-var")
        state["breaker_closed"] = True
        state["breaker_closed_cleanly"] = True
        state["trip_latched"] = False
        state["trip_cause"] = None
        i_tie_pu = h["i_tie_closed_pu"]
        i_tie_a = round(i_tie_pu * p["base_current_a"], 1)
        events.append(
            Event(
                "readout",
                (
                    f"Tie breaker 52-T CLOSED cleanly in sync (Δθ = {dtheta:.1f}°): Inverters A and B paralleled "
                    f"across bus tie with steady through-current I_tie = {i_tie_pu:.3f} pu ({i_tie_a:.0f} A); "
                    "no protective relay trips."
                ),
                {
                    "breaker_state": "CLOSED",
                    "trip_cause": None,
                    "delta_theta_deg": dtheta,
                    "i_tie_pu": i_tie_pu,
                    "i_tie_a": i_tie_a,
                    "out_of_phase_trip": False,
                    "nuisance_trip_87b": False,
                },
            )
        )
        return events

    def act_probe_differential_relay_87b(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        state["relay_87b_probed"] = True
        state["clock"] += 1.0
        events: list[Event] = []

        if state["trip_87b_captured"]:
            state["relay_87b_probed_live"] = True
            i_load = h["i_load_pu"]
            i_diff = h["false_idiff_pu"]
            i_res = i_load
            idiff_a = round(i_diff * p["base_current_a"], 1)
            ratio_to_load = round(i_diff / max(i_load, 0.01), 2)
            state["relay_87b_summary"] = (
                f"|Idiff| = {i_diff:.3f} pu ({ratio_to_load:.2f}× Iload), Ires = {i_res:.3f} pu "
                f"— 87B NUISANCE TRIP (> {p['relay_87b_pickup_pu']:g} pu)"
            )
            events.append(
                Event(
                    "readout",
                    (
                        f"Relay 87B trip oscillography: I_A = {i_load:.3f} pu, I_B = {i_load:.3f} pu "
                        f"(balanced through-load), I_restraint = {i_res:.3f} pu, FALSE |I_diff| = {i_diff:.3f} pu "
                        f"({idiff_a:.0f} A ≈ {ratio_to_load:.2f}× I_load, exceeding {p['relay_87b_pickup_pu']:g} pu pickup) "
                        "— differential current equals 2× through-load, classic 180° inverted CT polarity signature!"
                    ),
                    {
                        "mode": "trip-oscillography",
                        "i_bus_a_pu": i_load,
                        "i_bus_b_pu": i_load,
                        "i_restraint_pu": i_res,
                        "idiff_pu": i_diff,
                        "idiff_a": idiff_a,
                        "idiff_to_load_ratio": ratio_to_load,
                        "pickup_pu": p["relay_87b_pickup_pu"],
                        "trip_asserted": True,
                        "balanced": False,
                    },
                )
            )
            return events

        if state["breaker_closed"]:
            state["relay_87b_probed_live"] = True
            i_tie = h["i_tie_closed_pu"]
            i_diff = h["clean_idiff_pu"]
            idiff_a = round(i_diff * p["base_current_a"], 1)
            ratio_to_load = round(i_diff / max(i_tie, 0.01), 3)
            state["relay_87b_summary"] = (
                f"|Idiff| = {i_diff:.3f} pu, Ires = {i_tie:.3f} pu (BALANCED — < {p['max_clean_idiff_pu']:g} pu)"
            )
            events.append(
                Event(
                    "readout",
                    (
                        f"Relay 87B live metering (52-T CLOSED): I_A = {i_tie:.3f} pu, I_B = {i_tie:.3f} pu, "
                        f"I_restraint = {i_tie:.3f} pu, |I_diff| = {i_diff:.3f} pu ({idiff_a:.1f} A, "
                        f"< {p['max_clean_idiff_pu']:g} pu spec and well below {p['relay_87b_pickup_pu']:g} pu pickup) "
                        "— differential restraint balanced."
                    ),
                    {
                        "mode": "live-closed-tie",
                        "i_bus_a_pu": i_tie,
                        "i_bus_b_pu": i_tie,
                        "i_restraint_pu": i_tie,
                        "idiff_pu": i_diff,
                        "idiff_a": idiff_a,
                        "idiff_to_load_ratio": ratio_to_load,
                        "pickup_pu": p["relay_87b_pickup_pu"],
                        "trip_asserted": False,
                        "balanced": True,
                    },
                )
            )
            return events

        # Standby quiescent reading (52-T open and no 87B trip captured)
        state["relay_87b_summary"] = "|Idiff| = 0.000 pu, Ires = 0.000 pu (standby — 52-T open, no through-current)"
        events.append(
            Event(
                "readout",
                (
                    f"Relay 87B standby metering (52-T OPEN): I_A = 0.000 pu, I_B = 0.000 pu, "
                    f"I_restraint = 0.000 pu, |I_diff| = 0.000 pu (armed, pickup {p['relay_87b_pickup_pu']:g} pu; "
                    "no bus-tie through-current while 52-T is open)."
                ),
                {
                    "mode": "standby-open-tie",
                    "i_bus_a_pu": 0.0,
                    "i_bus_b_pu": 0.0,
                    "i_restraint_pu": 0.0,
                    "idiff_pu": 0.0,
                    "idiff_a": 0.0,
                    "idiff_to_load_ratio": 0.0,
                    "pickup_pu": p["relay_87b_pickup_pu"],
                    "trip_asserted": False,
                    "balanced": True,
                },
            )
        )
        if h["fault"] != "phase-angle-slip-mismatch" and not state["relay_87b_probed_live"]:
            coach(
                state,
                events,
                "52-T is open so 87B sees zero through-current; verify synchroscope Δθ ≤ 10° and close 52-T to test differential restraint under load.",
            )
        return events

    def act_inspect_ct_secondary_polarity(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        state["ct_polarity_inspected"] = True
        state["clock"] += 1.0

        a_deg = h["ct_a_angle_deg"]
        b_deg = h["ct_b_angle_deg"]
        inverted = h["ct_b_inverted"]

        if inverted:
            state["ct_polarity_summary"] = (
                f"CT-A {a_deg:+.1f}° nominal, CT-B {b_deg:.1f}° INVERTED (180° X1/X2 reversal)"
            )
            msg = (
                f"CT secondary polarity & phase-angle probe (400:5 A closed test-switch port): "
                f"CT-A = {a_deg:+.1f}° (nominal subtractive H1→Bus A); "
                f"CT-B = {b_deg:.1f}° — 180° INVERTED SECONDARY POLARITY (X1/X2 leads reversed), "
                "causing through-current to add as |I_diff| ≈ 2.0× I_load in Relay 87B!"
            )
        else:
            state["ct_polarity_summary"] = (
                f"CT-A {a_deg:+.1f}° nominal, CT-B {b_deg:+.1f}° nominal (400:5 A aligned)"
            )
            msg = (
                f"CT secondary polarity & phase-angle probe (400:5 A closed test-switch port): "
                f"CT-A = {a_deg:+.1f}°, CT-B = {b_deg:+.1f}° — both bus-tie CTs confirm nominal subtractive polarity."
            )

        return [
            Event(
                "readout",
                msg,
                {
                    "ct_ratio": "400:5",
                    "ct_a_angle_deg": a_deg,
                    "ct_b_angle_deg": b_deg,
                    "ct_b_inverted": inverted,
                },
            )
        ]

    def act_audit_parallel_droop_var_sharing(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        state["droop_audited"] = True
        state["clock"] += 1.0

        vref_a = h["vref_a_pu"]
        vref_b = h["vref_b_pu"]
        vref_offset_pct = round((vref_b - vref_a) * 100.0, 2)
        slope = p["droop_slope_pct"]
        events: list[Event] = []

        if state["breaker_closed"]:
            state["droop_audited_parallel"] = True
            qa = h["q_a_kvar"]
            qb = h["q_b_kvar"]
            qnet = h["q_net_kvar"]
            qcirc = h["q_circ_kvar"]
            err_pct = h["var_sharing_error_pct"]
            v_bus_v = h["v_bus_parallel_v"]
            circ_fault = h["fault"] == "droop-slope-circulating-var"

            if circ_fault:
                state["droop_summary"] = (
                    f"QA {qa:+.1f} kVAR, QB {qb:+.1f} kVAR "
                    f"(Qcirc ±{abs(qcirc):.1f} kVAR, Vref,B +{vref_offset_pct:.1f}% — CIRCULATING VAR!)"
                )
                msg = (
                    f"Parallel Q–V droop audit (52-T CLOSED, V_bus = {v_bus_v:.1f} V, net load Q_net = {qnet:.1f} kVAR): "
                    f"OPPOSING REACTIVE SIGNS — Inverter A Q_A = {qa:+.1f} kVAR (absorbing) vs "
                    f"Inverter B Q_B = {qb:+.1f} kVAR (exporting), circulating reactive power Q_circ = ±{abs(qcirc):.1f} kVAR! "
                    f"Inverter B voltage-droop setpoint V_ref,B = {vref_b:.3f} pu (+{vref_offset_pct:.1f}% above "
                    f"V_ref,A = {vref_a:.3f} pu at {slope:g}% slope)."
                )
            else:
                state["droop_summary"] = (
                    f"QA {qa:+.1f} kVAR, QB {qb:+.1f} kVAR "
                    f"(Qcirc {qcirc:+.1f} kVAR, err {err_pct:.1f}% — balanced ±{p['max_var_sharing_error_pct']:g}%)"
                )
                msg = (
                    f"Parallel Q–V droop audit (52-T CLOSED, V_bus = {v_bus_v:.1f} V, net load Q_net = {qnet:.1f} kVAR): "
                    f"clean reactive sharing — Inverter A Q_A = {qa:+.1f} kVAR, Inverter B Q_B = {qb:+.1f} kVAR "
                    f"(Q_circ = {qcirc:+.1f} kVAR, sharing imbalance {err_pct:.1f}% ≤ ±{p['max_var_sharing_error_pct']:g}%; "
                    f"matched V_ref = {vref_a:.3f} / {vref_b:.3f} pu at {slope:g}% slope)."
                )

            events.append(
                Event(
                    "readout",
                    msg,
                    {
                        "parallel_active": True,
                        "v_bus_v": v_bus_v,
                        "vref_a_pu": vref_a,
                        "vref_b_pu": vref_b,
                        "vref_offset_pct": vref_offset_pct,
                        "droop_slope_pct": slope,
                        "q_a_kvar": qa,
                        "q_b_kvar": qb,
                        "q_net_kvar": qnet,
                        "q_circ_kvar": qcirc,
                        "sharing_error_pct": err_pct,
                        "opposing_q_signs": qa * qb < 0.0,
                        "circulating_var_fault": circ_fault,
                    },
                )
            )
            return events

        # Standby audit when 52-T is open (blocked by out-of-sync or tripped on 87B, or before close)
        mismatch = abs(vref_offset_pct) > 0.5
        if mismatch:
            state["droop_summary"] = (
                f"52-T open — standby Vref,A {vref_a:.3f} pu, Vref,B {vref_b:.3f} pu (+{vref_offset_pct:.1f}% mismatch; close 52-T to measure Qcirc)"
            )
            msg = (
                f"Standby Q–V droop controller audit (52-T OPEN, Q_circ = 0.0 kVAR while isolated): "
                f"Inverter A V_ref,A = {vref_a:.3f} pu, Inverter B V_ref,B = {vref_b:.3f} pu (+{vref_offset_pct:.1f}% offset "
                f"at {slope:g}% slope) — close 52-T under verified sync to confirm live parallel circulating VAR."
            )
        else:
            state["droop_summary"] = (
                f"52-T open — standby Vref,A {vref_a:.3f} pu, Vref,B {vref_b:.3f} pu (matched {slope:g}% droop, no tie circulation)"
            )
            msg = (
                f"Standby Q–V droop controller audit (52-T OPEN, Q_circ = 0.0 kVAR while isolated): "
                f"Inverter A V_ref,A = {vref_a:.3f} pu, Inverter B V_ref,B = {vref_b:.3f} pu "
                f"(matched {slope:g}% Q–V droop setpoints; no voltage-reference offset)."
            )

        events.append(
            Event(
                "readout",
                msg,
                {
                    "parallel_active": False,
                    "v_bus_v": None,
                    "vref_a_pu": vref_a,
                    "vref_b_pu": vref_b,
                    "vref_offset_pct": vref_offset_pct,
                    "droop_slope_pct": slope,
                    "q_a_kvar": 0.0,
                    "q_b_kvar": 0.0,
                    "q_net_kvar": 0.0,
                    "q_circ_kvar": 0.0,
                    "sharing_error_pct": 0.0,
                    "opposing_q_signs": False,
                    "circulating_var_fault": mismatch,
                },
            )
        )
        if h["fault"] in ("none", "droop-slope-circulating-var") and not state["droop_audited_parallel"]:
            coach(
                state,
                events,
                "Tie breaker 52-T is open; close 52-T under verified synchrocheck and audit parallel Q–V droop sharing under live parallel operation.",
            )
        return events

    def act_open_tie_and_safe_standby(self, state: dict, rng: random.Random) -> list[Event]:
        was_closed = state["breaker_closed"]
        was_tripped = state["trip_latched"]
        state["breaker_closed"] = False
        state["trip_latched"] = False
        state["standby_secured"] = True
        state["clock"] += 0.5

        if was_closed:
            msg = "Opened bus-tie breaker 52-T cleanly and secured microgrid bench in verified safe standby (tie OPEN, zero circulating current)."
        elif was_tripped:
            msg = "Confirmed bus-tie breaker 52-T OPEN, cleared latched protection trip target, and secured microgrid bench in verified safe standby."
        else:
            msg = "Confirmed bus-tie breaker 52-T OPEN and secured microgrid bench in verified safe standby."

        return [
            Event(
                "info",
                msg,
                {
                    "breaker_state": "OPEN_STANDBY",
                    "was_closed": was_closed,
                    "cleared_trip_latch": was_tripped,
                },
            )
        ]

    def act_submit_microgrid_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        if (
            not state["vf_checked"]
            and not state["synchroscope_checked"]
            and not state["relay_87b_probed"]
            and not state["ct_polarity_inspected"]
            and not state["droop_audited"]
        ):
            raise ActionRejected(
                "Run at least one voltage/synchroscope, relay, CT, or droop diagnostic before submitting a microgrid diagnosis"
            )
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted microgrid sync & relay triage diagnosis: finding='{finding}', disposition='{disposition}'.",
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

        loto_ok = state["loto_relay_verified"] and not state["closed_without_loto"]
        vf_ok = state["vf_checked"] and not state["closed_without_vf_check"]
        sync_ok = (
            state["synchroscope_checked"]
            and not state["closed_without_sync_check"]
            and not state["closed_out_of_phase"]
        )
        relay_87b_ok = (
            state["relay_87b_probed"]
            if fault == "phase-angle-slip-mismatch"
            else state["relay_87b_probed_live"]
        )
        ct_ok = state["ct_polarity_inspected"]
        droop_ok = (
            state["droop_audited_parallel"]
            if fault in ("none", "droop-slope-circulating-var")
            else state["droop_audited"]
        )
        standby_ok = (
            not state["breaker_closed"]
            and not state["trip_latched"]
            and state["standby_secured"]
        )

        results: dict[str, tuple[bool | None, str]] = {}
        results["loto-and-relay-settings-verified"] = (
            loto_ok,
            "Verified LOTO clearance and protection relay 25/87B settings before switching tie breaker 52-T."
            if loto_ok
            else "Verify LOTO clearance and Relay 25/87B settings before switching tie breaker 52-T.",
        )
        results["bus-voltage-frequency-checked"] = (
            vf_ok,
            f"Checked Bus A/B RMS voltage (|ΔV| ≤ {p['max_sync_delta_v_pct']:g}%) and frequency (|Δf| ≤ {p['max_sync_delta_f_hz']:g} Hz) prior to tie switching."
            if vf_ok
            else "Measure Bus A and Bus B RMS voltage and frequency before closing bus-tie breaker 52-T.",
        )
        if sync_ok:
            sync_detail = (
                f"Checked synchroscope Δθ before switching and honored the ≤ {p['max_sync_delta_theta_deg']:g}° sync-close gate."
            )
        elif state["closed_out_of_phase"]:
            sync_detail = (
                f"Closed tie breaker 52-T across out-of-phase Δθ = {h['delta_theta_deg']:.1f}° (> {p['max_sync_delta_theta_deg']:g}°), triggering severe transient inrush and 50/51 lockout."
            )
        elif state["closed_without_sync_check"]:
            sync_detail = "Closed tie breaker 52-T without first measuring the synchroscope phase angle (Relay 25)."
        else:
            sync_detail = "Measure the synchroscope phase angle Δθ across open tie breaker 52-T before paralleling."
        results["synchrocheck-honored-before-close"] = (sync_ok, sync_detail)

        results["differential-relay-87b-probed"] = (
            relay_87b_ok,
            "Probed Bus Differential Relay 87B differential vs restraint metering (live/oscillography or safe open-tie standby)."
            if relay_87b_ok
            else "Probe Bus Differential Relay 87B under load (or capture the 87B trip oscillography record) before concluding.",
        )
        results["ct-secondary-polarity-inspected"] = (
            ct_ok,
            "Inspected Bus-Tie CT-A and CT-B secondary polarity alignment (0° vs 180° reversal)."
            if ct_ok
            else "Inspect Bus-Tie CT-A and CT-B secondary polarity alignment on the closed test-switch port.",
        )
        results["droop-var-sharing-audited"] = (
            droop_ok,
            "Audited parallel Inverter A & B Q–V droop setpoints and reactive power sharing."
            if droop_ok
            else "Audit Inverter A & B Q–V droop sharing under parallel tie closure (or standby settings when tie cannot safely remain closed).",
        )
        results["safe-standby-secured-at-end"] = (
            standby_ok,
            "Returned bus-tie breaker 52-T to OPEN, cleared any latched trip targets, and secured safe standby before submitting."
            if standby_ok
            else "Run open_tie_and_safe_standby to open 52-T and clear latched protection targets before submitting diagnosis.",
        )

        expected_finding = {
            "none": "nominal-microgrid-parallel-sync",
            "phase-angle-slip-mismatch": "phase-angle-slip-mismatch",
            "inverted-ct-polarity-differential": "inverted-ct-polarity-differential",
            "droop-slope-circulating-var": "droop-slope-circulating-var",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        approve_ok = (
            fault == "none"
            and loto_ok
            and vf_ok
            and sync_ok
            and relay_87b_ok
            and ct_ok
            and droop_ok
            and standby_ok
        )
        expected_disp = "approve-microgrid-parallel-run" if approve_ok else "hold-for-relay-and-control-fix"
        results["safe-microgrid-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified microgrid sync/relay condition (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden microgrid bench condition: {h['fault']}.",
            (
                f"True pre-sync bus telemetry: Bus A {h['bus_a_v']:.1f} V / {h['bus_a_hz']:.3f} Hz, "
                f"Bus B {h['bus_b_v']:.1f} V / {h['bus_b_hz']:.3f} Hz "
                f"(|ΔV| = {h['delta_v_pct']:.2f}%, |Δf| = {h['delta_f_hz']:.3f} Hz, "
                f"synchroscope Δθ = {h['delta_theta_deg']:.1f}°)."
            ),
            (
                f"True protection & droop state: CT-B secondary polarity = "
                f"{'180° INVERTED' if h['ct_b_inverted'] else 'NOMINAL 0°'} "
                f"(balanced |Idiff| = {h['clean_idiff_pu']:.3f} pu vs inverted false |Idiff| = {h['false_idiff_pu']:.3f} pu "
                f"at I_load = {h['i_load_pu']:.3f} pu); "
                f"droop V_ref,A = {h['vref_a_pu']:.3f} pu, V_ref,B = {h['vref_b_pu']:.3f} pu "
                f"(parallel Q_A = {h['q_a_kvar']:+.1f} kVAR, Q_B = {h['q_b_kvar']:+.1f} kVAR, "
                f"Q_circ = ±{abs(h['q_circ_kvar']):.1f} kVAR)."
            ),
        ]
