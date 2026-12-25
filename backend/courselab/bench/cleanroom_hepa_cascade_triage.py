"""Synthetic cleanroom positive-pressure cascade, HEPA integrity & particle-count triage."""

from __future__ import annotations

import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "hepa-gasket-bypass",
    "exhaust-damper-reversal",
    "prefilter-loading-drop",
    "door-interlock-leak",
)

EXPECTED_FINDING = {
    "hepa-gasket-bypass": "hepa-gasket-bypass",
    "exhaust-damper-reversal": "exhaust-damper-reversal",
    "prefilter-loading-drop": "prefilter-loading-drop",
    "door-interlock-leak": "door-interlock-leak",
}

EXPECTED_CORRECTIVE_ACTION = {
    "hepa-gasket-bypass": "reseat-hepa-knife-edge-gasket-and-retest-integrity",
    "exhaust-damper-reversal": "rebalance-exhaust-damper-actuator-and-restore-positive-cascade",
    "prefilter-loading-drop": "replace-loaded-prefilter-bank-and-verify-supply-ach",
    "door-interlock-leak": "repair-airlock-door-sweep-and-restore-interlock-logic",
}


class CleanroomHepaCascadeTriageModel(ProtocolModel):
    protocol_id = "cleanroom-hepa-pressure-cascade-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "manometer-zero-and-scope-verified",
            "cascade-pressure-scanned",
            "filter-pressure-drops-read",
            "hepa-integrity-and-velocity-scanned",
            "particle-counter-sweep-completed",
            "door-seal-and-interlock-checked",
            "ahu-safe-standby-verified",
            "cleanroom-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Default nominal healthy parameters for ISO-7 Suite -> Airlock -> Corridor (0 Pa ref)
        dp_suite_to_airlock_pa = round(rng.uniform(15.0, 18.8), 1)
        dp_airlock_to_corridor_pa = round(rng.uniform(13.2, 16.8), 1)
        prefilter_dp_pa = round(rng.uniform(92.0, 134.0), 1)
        hepa_dp_pa = round(rng.uniform(168.0, 218.0), 1)
        hepa_face_vel_m_s = round(rng.uniform(0.42, 0.49), 2)
        hepa_leak_pct = round(rng.uniform(0.001, 0.004), 3)
        particles_05_per_m3 = int(round(rng.uniform(34000.0, 68000.0), -2))
        door_interlock_ok = True
        door_gap_mm = round(rng.uniform(0.1, 0.35), 2)
        door_leak_l_s = round(rng.uniform(2.5, 6.2), 1)

        if fault == "hepa-gasket-bypass":
            hepa_dp_pa = round(rng.uniform(122.0, 152.0), 1)
            hepa_leak_pct = round(rng.uniform(0.088, 0.165), 3)
            particles_05_per_m3 = int(round(rng.uniform(520000.0, 780000.0), -2))
        elif fault == "exhaust-damper-reversal":
            dp_suite_to_airlock_pa = round(rng.uniform(-6.8, -2.6), 1)
            dp_airlock_to_corridor_pa = round(rng.uniform(4.2, 7.8), 1)
            particles_05_per_m3 = int(round(rng.uniform(460000.0, 670000.0), -2))
        elif fault == "prefilter-loading-drop":
            prefilter_dp_pa = round(rng.uniform(345.0, 428.0), 1)
            hepa_face_vel_m_s = round(rng.uniform(0.21, 0.28), 2)
            dp_suite_to_airlock_pa = round(rng.uniform(4.6, 7.6), 1)
            dp_airlock_to_corridor_pa = round(rng.uniform(3.8, 6.4), 1)
            particles_05_per_m3 = int(round(rng.uniform(385000.0, 495000.0), -2))
        elif fault == "door-interlock-leak":
            door_interlock_ok = False
            door_gap_mm = round(rng.uniform(4.4, 6.8), 2)
            door_leak_l_s = round(rng.uniform(35.0, 52.0), 1)
            dp_suite_to_airlock_pa = round(rng.uniform(2.2, 5.2), 1)
            dp_airlock_to_corridor_pa = round(rng.uniform(1.6, 4.4), 1)
            particles_05_per_m3 = int(round(rng.uniform(415000.0, 575000.0), -2))

        return {
            "hidden": {
                "fault": fault,
                "dp_suite_to_airlock_pa": dp_suite_to_airlock_pa,
                "dp_airlock_to_corridor_pa": dp_airlock_to_corridor_pa,
                "prefilter_dp_pa": prefilter_dp_pa,
                "hepa_dp_pa": hepa_dp_pa,
                "hepa_face_vel_m_s": hepa_face_vel_m_s,
                "hepa_leak_pct": hepa_leak_pct,
                "particles_05_per_m3": particles_05_per_m3,
                "door_interlock_ok": door_interlock_ok,
                "door_gap_mm": door_gap_mm,
                "door_leak_l_s": door_leak_l_s,
            },
            "manometer_zeroed": False,
            "ahu_standby_verified": False,
            "cascade_scanned": False,
            "cascade_data": None,
            "filters_read": False,
            "filter_data": None,
            "hepa_scanned": False,
            "hepa_data": None,
            "particles_swept": False,
            "particle_data": None,
            "door_checked": False,
            "door_data": None,
            "report": None,
        }

    # Internal guard ----------------------------------------------------------

    def _require_manometer_ready(self, state: dict) -> None:
        if not state["manometer_zeroed"]:
            raise ActionRejected(
                "Zero the differential manometer and verify the non-certification scope boundary before probing cleanroom zones"
            )
        if state["ahu_standby_verified"]:
            raise ActionRejected(
                "AHU is in maintenance safe standby; re-zero the differential manometer before resuming cleanroom zone probes"
            )

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        pre_lim = float(p["prefilter_dp_limit_pa"])
        hepa_lim = float(p["hepa_dp_limit_pa"])
        iso7_lim = int(p["iso7_05um_limit_per_m3"])

        if state["ahu_standby_verified"]:
            scope_str = "AHU SAFE STANDBY (hold tag applied, damper/blower locked for maintenance)"
        elif state["manometer_zeroed"]:
            scope_str = "ZEROED (0.0 Pa ambient ref, non-certification educational sim)"
        else:
            scope_str = "NOT ZEROED (manometer zero-check & non-certification scope pending)"

        if state["cascade_data"]:
            c = state["cascade_data"]
            c_flag = (
                "REVERSAL ALERT"
                if c["reversal_alert"]
                else "LOW CASCADE"
                if not c["cascade_pass"]
                else "PASS"
            )
            cascade_str = (
                f"Suite→Airlock {c['dp_suite_to_airlock_pa']:+.1f} Pa, "
                f"Airlock→Corridor {c['dp_airlock_to_corridor_pa']:+.1f} Pa "
                f"(Suite vs Corr {c['suite_vs_corridor_pa']:+.1f} Pa, {c_flag})"
            )
        else:
            cascade_str = "not scanned"

        if state["filter_data"]:
            f = state["filter_data"]
            f_flag = (
                "PREFILTER LOADED"
                if f["prefilter_alert"]
                else "HEPA LOADED"
                if f["hepa_dp_alert"]
                else "PASS"
            )
            filter_str = (
                f"Prefilter {f['prefilter_dp_pa']:.1f} Pa (limit ≤ {pre_lim:.0f} Pa), "
                f"HEPA {f['hepa_dp_pa']:.1f} Pa (limit ≤ {hepa_lim:.0f} Pa) ({f_flag})"
            )
        else:
            filter_str = "not read"

        if state["hepa_data"]:
            h_d = state["hepa_data"]
            flags = []
            if h_d["leak_alert"]:
                flags.append("GASKET LEAK")
            if h_d["velocity_alert"]:
                flags.append("LOW FACE VEL")
            if not h_d["speed_valid"]:
                flags.append("SCAN TOO FAST")
            h_flag = ", ".join(flags) if flags else "PASS"
            hepa_str = (
                f"face vel {h_d['face_velocity_m_s']:.2f} m/s, "
                f"perimeter leak {h_d['perimeter_leak_pct']:.3f}% (scan {h_d['scan_speed_cm_s']:.1f} cm/s, {h_flag})"
            )
        else:
            hepa_str = "not scanned"

        if state["particle_data"]:
            pt = state["particle_data"]
            pt_flag = "ISO-7 PASS" if pt["iso7_pass"] else "ISO-7 EXCEEDANCE"
            vol_note = "" if pt["volume_valid"] else ", UNDER-SAMPLED"
            particle_str = (
                f"{pt['particles_05_per_m3']:,} /m³ @ 0.5 µm "
                f"(limit ≤ {iso7_lim:,} /m³, vol {pt['sample_volume_l']:.1f} L, {pt_flag}{vol_note})"
            )
        else:
            particle_str = "not swept"

        if state["door_data"]:
            d = state["door_data"]
            door_str = (
                f"interlock PASS, seal gap {d['door_gap_mm']:.2f} mm, leak {d['door_leak_l_s']:.1f} L/s (PASS)"
                if d["door_pass"]
                else f"INTERLOCK FAULT, seal gap {d['door_gap_mm']:.2f} mm, leak {d['door_leak_l_s']:.1f} L/s (FAIL)"
            )
        else:
            door_str = "not inspected"

        return [
            {
                "title": "Synthetic ISO-7 cleanroom & HEPA bench",
                "rows": [
                    ["Manometer zero & AHU boundary", scope_str],
                    ["3-zone pressure cascade", cascade_str],
                    ["Prefilter & HEPA static ΔP", filter_str],
                    ["HEPA face vel & perimeter leak", hepa_str],
                    ["0.5 µm optical particle sweep", particle_str],
                    ["Airlock door seal & interlock", door_str],
                ],
            }
        ]

    # Actions ------------------------------------------------------------------

    def act_zero_manometer_and_verify_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["manometer_zeroed"] = True
        state["ahu_standby_verified"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Differential manometer zeroed to 0.0 Pa corridor reference (strictly synthetic educational HVAC/cleanroom "
                "model — non-operational, NOT ISO 14644 cleanroom certification, NEBB/CETA commissioning, or GMP release).",
                {"manometer_zeroed": True, "corridor_ref_pa": 0.0},
            )
        ]

    def act_scan_zone_pressure_cascade(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_manometer_ready(state)
        h = state["hidden"]
        min_step_pa = float(self.parameters["cascade_step_min_pa"])

        dp_sa = round(h["dp_suite_to_airlock_pa"] + rng.uniform(-0.3, 0.3), 1)
        dp_ac = round(h["dp_airlock_to_corridor_pa"] + rng.uniform(-0.3, 0.3), 1)
        suite_vs_corr = round(dp_sa + dp_ac, 1)
        reversal_alert = dp_sa < 0.0 or dp_ac < 0.0
        cascade_pass = (dp_sa >= min_step_pa) and (dp_ac >= min_step_pa)

        state["cascade_scanned"] = True
        state["cascade_data"] = {
            "dp_suite_to_airlock_pa": dp_sa,
            "dp_airlock_to_corridor_pa": dp_ac,
            "suite_vs_corridor_pa": suite_vs_corr,
            "corridor_ref_pa": 0.0,
            "reversal_alert": reversal_alert,
            "cascade_pass": cascade_pass,
        }
        state["clock"] += 1.5

        if reversal_alert:
            status = (
                "PRESSURE REVERSAL ALERT (negative ISO-7 Suite → Airlock differential pulls unfiltered air inward!)"
            )
        elif not cascade_pass:
            status = (
                f"LOW POSITIVE CASCADE (< {min_step_pa:.0f} Pa step target — check prefilter starvation vs airlock door leakage)"
            )
        else:
            status = f"PASS (both cascade steps ≥ +{min_step_pa:.0f} Pa outward)"

        events = [
            Event(
                "readout",
                f"3-zone cascade scan: ISO-7 Suite→Airlock = {dp_sa:+.1f} Pa, "
                f"Airlock→Corridor = {dp_ac:+.1f} Pa (Suite vs Corridor = {suite_vs_corr:+.1f} Pa) — {status}.",
                dict(state["cascade_data"]),
            )
        ]
        if reversal_alert:
            coach(
                state,
                events,
                "ISO-7 Suite pressure is NEGATIVE relative to the airlock — classic exhaust-damper reversal pulling contaminated air backward. Complete filter, HEPA, particle, door, and standby checks before diagnosing exhaust-damper-reversal.",
            )
        return events

    def act_read_filter_static_pressure_drops(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_manometer_ready(state)
        h = state["hidden"]
        p = self.parameters
        pre_lim = float(p["prefilter_dp_limit_pa"])
        hepa_lim = float(p["hepa_dp_limit_pa"])

        pre_dp = round(max(20.0, h["prefilter_dp_pa"] + rng.uniform(-3.0, 3.0)), 1)
        hepa_dp = round(max(40.0, h["hepa_dp_pa"] + rng.uniform(-4.0, 4.0)), 1)
        prefilter_alert = pre_dp > pre_lim
        hepa_dp_alert = hepa_dp > hepa_lim

        state["filters_read"] = True
        state["filter_data"] = {
            "prefilter_dp_pa": pre_dp,
            "hepa_dp_pa": hepa_dp,
            "prefilter_alert": prefilter_alert,
            "hepa_dp_alert": hepa_dp_alert,
            "filters_pass": not prefilter_alert and not hepa_dp_alert,
        }
        state["clock"] += 1.0

        if prefilter_alert:
            status = (
                f"PREFILTER LOADING ALERT ({pre_dp:.1f} Pa > {pre_lim:.0f} Pa changeout cap — supply airflow starved!)"
            )
        elif hepa_dp_alert:
            status = f"HEPA LOADING ALERT ({hepa_dp:.1f} Pa > {hepa_lim:.0f} Pa limit)"
        else:
            status = f"PASS (prefilter ≤ {pre_lim:.0f} Pa, HEPA ≤ {hepa_lim:.0f} Pa)"

        events = [
            Event(
                "readout",
                f"Filter bank static pressure drops: MERV-13 prefilter ΔP = {pre_dp:.1f} Pa, "
                f"terminal H14 HEPA ΔP = {hepa_dp:.1f} Pa — {status}.",
                dict(state["filter_data"]),
            )
        ]
        if prefilter_alert:
            coach(
                state,
                events,
                f"Severe prefilter static pressure drop (> {pre_lim:.0f} Pa) chokes supply airflow, collapsing HEPA face velocity and positive cascade pressure. Finish all checks before diagnosing prefilter-loading-drop.",
            )
        return events

    def act_scan_hepa_face_and_perimeter_leak(
        self,
        state: dict,
        rng: random.Random,
        scan_speed_cm_s: float,
    ) -> list[Event]:
        self._require_manometer_ready(state)
        h = state["hidden"]
        p = self.parameters
        max_speed = float(p["hepa_scan_speed_max_cm_s"])
        vel_min = float(p["hepa_face_velocity_min_m_s"])
        vel_max = float(p["hepa_face_velocity_max_m_s"])
        leak_lim = float(p["hepa_leak_limit_pct"])

        speed_valid = scan_speed_cm_s <= max_speed
        face_vel = round(max(0.05, h["hepa_face_vel_m_s"] + rng.uniform(-0.01, 0.01)), 2)
        # Scanning too quickly (> 5 cm/s) partially smears localized gasket penetration
        smear = 1.0 if speed_valid else max(0.35, max_speed / scan_speed_cm_s)
        leak_pct = round(
            max(0.001, h["hepa_leak_pct"] * smear + rng.uniform(-0.0005, 0.0005)), 3
        )
        velocity_alert = not (vel_min <= face_vel <= vel_max)
        leak_alert = leak_pct > leak_lim

        state["hepa_scanned"] = True
        state["hepa_data"] = {
            "scan_speed_cm_s": round(scan_speed_cm_s, 1),
            "speed_valid": speed_valid,
            "face_velocity_m_s": face_vel,
            "perimeter_leak_pct": leak_pct,
            "velocity_alert": velocity_alert,
            "leak_alert": leak_alert,
            "hepa_pass": speed_valid and not velocity_alert and not leak_alert,
        }
        state["clock"] += 2.0

        notes = []
        if not speed_valid:
            notes.append(f"SCAN SPEED TOO FAST ({scan_speed_cm_s:.1f} cm/s > {max_speed:.0f} cm/s limit)")
        if leak_alert:
            notes.append(
                f"PERIMETER GASKET BYPASS LEAK ({leak_pct:.3f}% > {leak_lim:.2f}% limit at east knife-edge seal!)"
            )
        if velocity_alert:
            notes.append(
                f"LOW HEPA FACE VELOCITY ({face_vel:.2f} m/s outside {vel_min:.2f}–{vel_max:.2f} m/s band)"
            )
        if not notes:
            notes.append(
                f"PASS (face vel {vel_min:.2f}–{vel_max:.2f} m/s, perimeter leak ≤ {leak_lim:.2f}%)"
            )

        events = [
            Event(
                "readout",
                f"Terminal HEPA scan (probe speed {scan_speed_cm_s:.1f} cm/s): mean face velocity = {face_vel:.2f} m/s, "
                f"peak downstream perimeter penetration = {leak_pct:.3f}% — {'; '.join(notes)}.",
                dict(state["hepa_data"]),
            )
        ]
        if not speed_valid:
            coach(
                state,
                events,
                f"Probe scan speed ({scan_speed_cm_s:.1f} cm/s) exceeds the ≤ {max_speed:.0f} cm/s integrity-scan limit and can miss narrow gasket leaks. Re-run at 2–5 cm/s.",
            )
        elif leak_alert:
            coach(
                state,
                events,
                f"Downstream perimeter penetration exceeds {leak_lim:.2f}% even though cascade pressure and prefilter ΔP are normal — classic HEPA knife-edge gasket bypass.",
            )
        return events

    def act_sweep_optical_particle_counter(
        self,
        state: dict,
        rng: random.Random,
        sample_volume_l: float,
    ) -> list[Event]:
        self._require_manometer_ready(state)
        h = state["hidden"]
        p = self.parameters
        iso7_lim = int(p["iso7_05um_limit_per_m3"])
        min_vol_l = float(p["min_particle_sample_volume_l"])

        volume_valid = sample_volume_l >= min_vol_l
        # Smaller sample volume introduces wider synthetic sampling scatter
        jitter_band = 0.03 if volume_valid else 0.14
        measured_count = int(
            round(h["particles_05_per_m3"] * (1.0 + rng.uniform(-jitter_band, jitter_band)), -2)
        )
        iso7_pass = measured_count <= iso7_lim

        state["particles_swept"] = True
        state["particle_data"] = {
            "sample_volume_l": round(sample_volume_l, 1),
            "volume_valid": volume_valid,
            "particles_05_per_m3": measured_count,
            "iso7_limit_per_m3": iso7_lim,
            "iso7_pass": iso7_pass,
        }
        state["clock"] += 2.0

        status_parts = [
            f"ISO-7 PASS (≤ {iso7_lim:,} /m³)"
            if iso7_pass
            else f"ISO-7 EXCEEDANCE (> {iso7_lim:,} /m³ ceiling!)"
        ]
        if not volume_valid:
            status_parts.append(f"UNDER-SAMPLED (< {min_vol_l:.0f} L minimum volume)")

        events = [
            Event(
                "readout",
                f"0.5 µm optical particle-counter sweep ({sample_volume_l:.1f} L sample): "
                f"suite concentration = {measured_count:,} particles/m³ (ISO-7 ceiling {iso7_lim:,} /m³) — "
                f"{'; '.join(status_parts)}.",
                dict(state["particle_data"]),
            )
        ]
        if not volume_valid:
            coach(
                state,
                events,
                f"Sample volume ({sample_volume_l:.1f} L) is below the ≥ {min_vol_l:.0f} L statistical minimum (standard 28.3 L = 1 ft³). Re-run with ≥ {min_vol_l:.0f} L.",
            )
        return events

    def act_inspect_door_seal_and_interlock(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_manometer_ready(state)
        h = state["hidden"]
        gap_lim = float(self.parameters["door_gap_limit_mm"])

        gap_mm = round(max(0.05, h["door_gap_mm"] + rng.uniform(-0.08, 0.08)), 2)
        leak_l_s = round(max(1.0, h["door_leak_l_s"] + rng.uniform(-1.0, 1.0)), 1)
        interlock_ok = bool(h["door_interlock_ok"])
        door_pass = interlock_ok and gap_mm <= gap_lim

        state["door_checked"] = True
        state["door_data"] = {
            "door_interlock_ok": interlock_ok,
            "door_gap_mm": gap_mm,
            "door_leak_l_s": leak_l_s,
            "door_pass": door_pass,
        }
        state["clock"] += 1.0

        status = (
            f"PASS (dual-door magnetic interlock active, sweep gap ≤ {gap_lim:.1f} mm)"
            if door_pass
            else f"DOOR INTERLOCK / SEAL FAIL (both airlock doors allowed simultaneous unlatch, torn sweep gap {gap_mm:.2f} mm, bypass leak {leak_l_s:.1f} L/s!)"
        )
        events = [
            Event(
                "readout",
                f"Airlock door-seal & interlock inspection: interlock={'ACTIVE' if interlock_ok else 'FAULTED'}, "
                f"bottom sweep gap = {gap_mm:.2f} mm, bypass flow = {leak_l_s:.1f} L/s — {status}.",
                dict(state["door_data"]),
            )
        ]
        if not door_pass:
            coach(
                state,
                events,
                "A faulted airlock door interlock and torn perimeter sweep dump pressurized air directly to the corridor, collapsing cascade pressure even with healthy filters and HEPA seals.",
            )
        return events

    def act_verify_damper_blower_safe_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["ahu_standby_verified"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                "AHU supply/exhaust damper setpoints verified in safe standby and maintenance hold tag applied before closing triage.",
                {"ahu_standby_verified": True},
            )
        ]

    def act_submit_cleanroom_triage(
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
                f"Submitted cleanroom triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        min_step_pa = float(p["cascade_step_min_pa"])
        pre_lim = float(p["prefilter_dp_limit_pa"])
        hepa_lim = float(p["hepa_dp_limit_pa"])
        vel_min = float(p["hepa_face_velocity_min_m_s"])
        vel_max = float(p["hepa_face_velocity_max_m_s"])
        leak_lim = float(p["hepa_leak_limit_pct"])
        max_speed = float(p["hepa_scan_speed_max_cm_s"])
        iso7_lim = int(p["iso7_05um_limit_per_m3"])
        min_vol_l = float(p["min_particle_sample_volume_l"])
        gap_lim = float(p["door_gap_limit_mm"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["manometer-zero-and-scope-verified"] = (
            state["manometer_zeroed"],
            "Zeroed differential manometer and confirmed non-certification educational scope boundary."
            if state["manometer_zeroed"]
            else "Zero the differential manometer and verify non-certification scope before probing zones.",
        )

        results["cascade-pressure-scanned"] = (
            state["cascade_scanned"],
            f"Scanned 3-zone cascade (Suite→Airlock {state['cascade_data']['dp_suite_to_airlock_pa']:+.1f} Pa, Airlock→Corridor {state['cascade_data']['dp_airlock_to_corridor_pa']:+.1f} Pa)."
            if state["cascade_scanned"] and state["cascade_data"]
            else f"Scan differential pressures across ISO-7 Suite, Airlock, and Corridor (target ≥ +{min_step_pa:.0f} Pa).",
        )

        results["filter-pressure-drops-read"] = (
            state["filters_read"],
            f"Read filter drops (prefilter {state['filter_data']['prefilter_dp_pa']:.1f} Pa, HEPA {state['filter_data']['hepa_dp_pa']:.1f} Pa)."
            if state["filters_read"] and state["filter_data"]
            else f"Read prefilter (≤ {pre_lim:.0f} Pa) and terminal HEPA (≤ {hepa_lim:.0f} Pa) static pressure drops.",
        )

        hepa_ok = bool(
            state["hepa_scanned"]
            and state["hepa_data"]
            and state["hepa_data"]["speed_valid"]
        )
        if hepa_ok and state["hepa_data"]:
            hepa_detail = (
                f"Completed valid HEPA scan (vel {state['hepa_data']['face_velocity_m_s']:.2f} m/s, "
                f"leak {state['hepa_data']['perimeter_leak_pct']:.3f}%)."
            )
        elif state["hepa_scanned"]:
            hepa_detail = f"Ran HEPA scan, but exceeded the ≤ {max_speed:.0f} cm/s probe scan speed limit."
        else:
            hepa_detail = (
                f"Measure HEPA face velocity ({vel_min:.2f}–{vel_max:.2f} m/s) and downstream perimeter leak "
                f"(≤ {leak_lim:.2f}%) at ≤ {max_speed:.0f} cm/s."
            )
        results["hepa-integrity-and-velocity-scanned"] = (hepa_ok, hepa_detail)

        particle_ok = bool(
            state["particles_swept"]
            and state["particle_data"]
            and state["particle_data"]["volume_valid"]
        )
        if particle_ok and state["particle_data"]:
            pt_detail = (
                f"Completed ≥ {min_vol_l:.0f} L optical particle sweep ({state['particle_data']['particles_05_per_m3']:,} /m³ @ 0.5 µm)."
            )
        elif state["particles_swept"]:
            pt_detail = f"Ran particle sweep, but sample volume was below the {min_vol_l:.0f} L statistical minimum."
        else:
            pt_detail = f"Run a ≥ {min_vol_l:.0f} L 0.5 µm optical particle-counter sweep (ceiling {iso7_lim:,} /m³)."
        results["particle-counter-sweep-completed"] = (particle_ok, pt_detail)

        results["door-seal-and-interlock-checked"] = (
            state["door_checked"],
            "Inspected airlock door perimeter seals and interlock permissive logic."
            if state["door_checked"]
            else f"Inspect airlock door seals (≤ {gap_lim:.1f} mm) and interlock logic.",
        )

        standby_ok = state["ahu_standby_verified"]
        results["ahu-safe-standby-verified"] = (
            standby_ok,
            "Verified AHU damper/blower safe standby and applied maintenance hold tag."
            if standby_ok
            else "Verify AHU damper/blower safe standby before concluding triage.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["cleanroom-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["manometer_zeroed"]
            and state["cascade_scanned"]
            and state["filters_read"]
            and hepa_ok
            and particle_ok
            and state["door_checked"]
            and standby_ok
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires full diagnostics and AHU safe standby).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden cleanroom cascade/HEPA fault: {h['fault']}.",
            (
                f"True pressure cascade: Suite→Airlock {h['dp_suite_to_airlock_pa']:+.1f} Pa, "
                f"Airlock→Corridor {h['dp_airlock_to_corridor_pa']:+.1f} Pa."
            ),
            (
                f"True filter & HEPA state: prefilter ΔP {h['prefilter_dp_pa']:.1f} Pa, "
                f"HEPA ΔP {h['hepa_dp_pa']:.1f} Pa, face vel {h['hepa_face_vel_m_s']:.2f} m/s, "
                f"perimeter leak {h['hepa_leak_pct']:.3f}%."
            ),
            (
                f"True particle & door state: 0.5 µm count {h['particles_05_per_m3']:,} /m³, "
                f"door interlock={'OK' if h['door_interlock_ok'] else 'FAULTED'} (gap {h['door_gap_mm']:.2f} mm)."
            ),
        ]
