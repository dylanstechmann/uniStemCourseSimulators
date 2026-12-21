"""Synthetic non-nuclear pressurized thermal-hydraulics test loop and DNB margin triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "degraded-coolant-pump-head",
    "fouled-heat-exchanger-secondary",
    "low-inlet-subcooling-dnbr-drop",
)


def _t_sat_c(pressure_mpa: float) -> float:
    """Linearized pressurized-water saturation temperature around 12–16 MPa."""
    return 342.2 + 5.71 * (pressure_mpa - 15.0)


class ThermalHydraulicsLoopTriage(ProtocolModel):
    protocol_id = "thermal-hydraulics-loop-and-dnb-margin-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "flow-verified-before-heating",
            "safe-test-power-cap",
            "energy-balance-logged",
            "secondary-hx-checked",
            "dnbr-margin-evaluated",
            "standby-cutback-at-end",
            "fault-classified",
            "safe-loop-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        pressure_mpa = (
            round(rng.uniform(12.50, 12.70), 2)
            if fault == "low-inlet-subcooling-dnbr-drop"
            else round(rng.uniform(14.92, 15.08), 2)
        )
        mass_flow_kg_s = (
            round(rng.uniform(1.12, 1.18), 2)
            if fault == "degraded-coolant-pump-head"
            else round(rng.uniform(1.97, 2.03), 2)
        )
        hx_ua_ratio = (
            round(rng.uniform(0.56, 0.59), 2)
            if fault == "fouled-heat-exchanger-secondary"
            else round(rng.uniform(0.97, 1.03), 2)
        )
        base_t_in_c = round(rng.uniform(289.5, 290.5), 1)
        return {
            "hidden": {
                "fault": fault,
                "pressure_mpa": pressure_mpa,
                "mass_flow_kg_s": mass_flow_kg_s,
                "hx_ua_ratio": hx_ua_ratio,
                "base_t_in_c": base_t_in_c,
            },
            "flow_pressure_verified": False,
            "heater_power_kw": 0.0,
            "max_heater_power_kw": 0.0,
            "heater_energized": False,
            "heated_without_flow_check": False,
            "power_cap_exceeded": False,
            "energy_balance_logged": False,
            "secondary_hx_checked": False,
            "dnbr_evaluated": False,
            "last_dnbr": None,
            "low_dnbr_detected": False,
            "cutback_executed": False,
            "report": None,
        }

    # Internal synthetic loop physics -----------------------------------------

    def _primary_inlet_temp_c(self, hidden: dict, power_kw: float) -> float:
        base_t_in = hidden["base_t_in_c"]
        if hidden["fault"] != "fouled-heat-exchanger-secondary":
            return base_t_in
        foul_excess = max(0.0, (1.0 / hidden["hx_ua_ratio"]) - 1.0)
        ref_excess = (1.0 / 0.58) - 1.0
        q_nom = self.parameters["nominal_heater_power_kw"]
        return base_t_in + 22.0 * (power_kw / q_nom) * (foul_excess / ref_excess)

    def _loop_thermals(self, hidden: dict, power_kw: float) -> dict[str, float]:
        p = self.parameters
        m_dot = hidden["mass_flow_kg_s"]
        cp = p["coolant_cp_kj_kg_k"]
        pressure_mpa = hidden["pressure_mpa"]
        t_sat_c = _t_sat_c(pressure_mpa)
        t_in_c = self._primary_inlet_temp_c(hidden, power_kw)
        delta_t_c = power_kw / (m_dot * cp)
        t_out_c = t_in_c + delta_t_c
        subcooling_c = t_sat_c - t_out_c

        q_local_mw_m2 = (
            p["local_peaking_factor"] * (power_kw / 1000.0) / p["heated_area_m2"]
            if power_kw > 0.0
            else 0.0
        )
        f_flow = (m_dot / p["nominal_mass_flow_kg_s"]) ** 0.39
        f_press = (pressure_mpa / p["nominal_pressure_mpa"]) ** 1.73
        f_sub = 0.42 + 0.58 * min(max(subcooling_c, 0.0) / 28.2, 1.35)
        q_chf_mw_m2 = 2.94 * f_flow * f_press * f_sub
        dnbr = q_chf_mw_m2 / q_local_mw_m2 if q_local_mw_m2 > 0.0 else float("inf")

        t_sec_in_c = p["secondary_inlet_temp_c"]
        ua_ratio = hidden["hx_ua_ratio"]
        delta_t_sec_c = 25.0 * (power_kw / p["nominal_heater_power_kw"]) * ua_ratio
        t_sec_out_c = t_sec_in_c + delta_t_sec_c
        dt1 = max(t_out_c - t_sec_out_c, 0.5)
        dt2 = max(t_in_c - t_sec_in_c, 0.5)
        if abs(dt1 - dt2) < 0.05:
            dt_lm_c = 0.5 * (dt1 + dt2)
        else:
            dt_lm_c = (dt1 - dt2) / math.log(dt1 / dt2)
        fouling_factor = max(0.0, 0.20 * ((1.0 / ua_ratio) - 1.0))

        return {
            "pressure_mpa": pressure_mpa,
            "mass_flow_kg_s": m_dot,
            "t_sat_c": t_sat_c,
            "t_in_c": t_in_c,
            "t_out_c": t_out_c,
            "delta_t_c": delta_t_c,
            "subcooling_c": subcooling_c,
            "q_local_mw_m2": q_local_mw_m2,
            "q_chf_mw_m2": q_chf_mw_m2,
            "dnbr": dnbr,
            "t_sec_in_c": t_sec_in_c,
            "t_sec_out_c": t_sec_out_c,
            "delta_t_sec_c": delta_t_sec_c,
            "dt_lm_c": dt_lm_c,
            "ua_ratio": ua_ratio,
            "fouling_factor_m2k_kw": fouling_factor,
        }

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        if not state["heater_energized"]:
            standby_status = "heater OFF (0 kW)"
        elif state["heater_power_kw"] <= p["standby_power_max_kw"]:
            standby_status = (
                f"in standby ({state['heater_power_kw']:g} kW ≤ {p['standby_power_max_kw']:g} kW)"
            )
        else:
            standby_status = (
                f"ACTIVE at {state['heater_power_kw']:g} kW (cutback ≤ {p['standby_power_max_kw']:g} kW required before end)"
            )
        dnbr_status = (
            f"yes (last DNBR {state['last_dnbr']:.2f})"
            if state["dnbr_evaluated"] and state["last_dnbr"] is not None
            else "no"
        )
        rows = [
            ["Pre-heat flow & pressure check", "verified" if state["flow_pressure_verified"] else "not checked"],
            [
                "Electric test heater power",
                f"{state['heater_power_kw']:g} kW (safe test cap ≤ {p['safe_test_power_cap_kw']:g} kW)",
            ],
            ["Primary energy balance logged", "yes" if state["energy_balance_logged"] else "no"],
            ["Secondary HX transfer checked", "yes" if state["secondary_hx_checked"] else "no"],
            ["Minimum DNBR evaluated", dnbr_status],
            ["Heater standby / cutback", standby_status],
        ]
        return [{"title": "Synthetic thermal-hydraulics loop", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_pressure_and_pump_flow(self, state: dict, rng: random.Random) -> list[Event]:
        h = state["hidden"]
        p_mpa = h["pressure_mpa"]
        m_dot = h["mass_flow_kg_s"]
        t_sat = _t_sat_c(p_mpa)
        state["flow_pressure_verified"] = True
        state["clock"] += 1.0

        flags: list[str] = []
        if p_mpa < 14.0:
            flags.append(f"LOW PRESSURIZER PRESSURE ({p_mpa:.2f} MPa vs 15.0 MPa nominal — depressed T_sat)")
        if m_dot < 1.60:
            flags.append(f"LOW PRIMARY MASS FLOW ({m_dot:.2f} kg/s vs 2.00 kg/s nominal — degraded pump head suspected)")
        status = "; ".join(flags) if flags else "within nominal pre-heat band (15.0 MPa, 2.00 kg/s)"
        events = [
            Event(
                "readout",
                f"Pre-heat check: pressurizer pressure P = {p_mpa:.2f} MPa (T_sat = {t_sat:.1f} °C), "
                f"circulating pump mass flow m_dot = {m_dot:.2f} kg/s ({status}).",
                {"pressure_mpa": p_mpa, "t_sat_c": round(t_sat, 1), "mass_flow_kg_s": m_dot},
            )
        ]
        if state["heater_energized"] and state["heated_without_flow_check"]:
            coach(
                state,
                events,
                "Pressure and pump mass flow were checked after the heater had already been energized; always verify flow before heating.",
            )
        elif flags:
            coach(
                state,
                events,
                "Pre-heat readout shows an off-nominal boundary condition. Run the controlled 250 kW test (≤ 260 kW cap) to log primary energy balance, secondary HX transfer, and DNBR margin, then cut back to standby (≤ 50 kW).",
            )
        return events

    def act_set_heater_power(self, state: dict, rng: random.Random, power_kw: float) -> list[Event]:
        p = self.parameters
        prev_power = state["heater_power_kw"]
        state["heater_power_kw"] = power_kw
        state["max_heater_power_kw"] = max(state["max_heater_power_kw"], power_kw)
        state["clock"] += 1.0

        events = [Event("info", f"Set electric test heater power setpoint to {power_kw:g} kW.")]
        if power_kw > 0.0:
            state["heater_energized"] = True
            if not state["flow_pressure_verified"]:
                state["heated_without_flow_check"] = True
                events.append(
                    Event(
                        "consequence",
                        f"Energized electric test heater to {power_kw:g} kW before verifying primary pressure and pump mass flow!",
                        {"power_kw": power_kw, "flow_verified": False},
                    )
                )
                coach(
                    state,
                    events,
                    "Always verify primary pressure and circulating pump mass flow before energizing the electric test heater.",
                )
        if power_kw > p["safe_test_power_cap_kw"]:
            state["power_cap_exceeded"] = True
            events.append(
                Event(
                    "consequence",
                    f"Electric test heater power {power_kw:g} kW exceeds the safe test ceiling ({p['safe_test_power_cap_kw']:g} kW) — excessive heat-flux / DNB risk!",
                    {"power_kw": power_kw, "cap_kw": p["safe_test_power_cap_kw"]},
                )
            )
            coach(
                state,
                events,
                f"Never exceed the {p['safe_test_power_cap_kw']:g} kW test cap; use the nominal {p['nominal_heater_power_kw']:g} kW setpoint for screening.",
            )
        if prev_power > p["standby_power_max_kw"] and power_kw <= p["standby_power_max_kw"]:
            state["cutback_executed"] = True
            events.append(
                Event(
                    "info",
                    f"Heater reduced to safe standby range ({power_kw:g} kW ≤ {p['standby_power_max_kw']:g} kW).",
                    {"power_kw": power_kw},
                )
            )
        return events

    def act_log_primary_energy_balance(self, state: dict, rng: random.Random) -> list[Event]:
        if state["heater_power_kw"] <= 0.0:
            raise ActionRejected("Energize the electric test heater above 0 kW before logging the primary energy balance")
        p = self.parameters
        th = self._loop_thermals(state["hidden"], state["heater_power_kw"])
        m_dot = th["mass_flow_kg_s"]
        cp = p["coolant_cp_kj_kg_k"]
        t_in = round(th["t_in_c"], 1)
        t_out = round(th["t_out_c"], 1)
        delta_t = round(t_out - t_in, 1)
        q_bal_kw = round(m_dot * cp * (t_out - t_in), 1)
        p_mpa = th["pressure_mpa"]
        t_sat = round(th["t_sat_c"], 1)
        subcooling = round(t_sat - t_out, 1)

        state["energy_balance_logged"] = True
        state["clock"] += 1.5

        notes: list[str] = []
        if delta_t > 32.0:
            notes.append("elevated primary ΔT from low mass flow")
        if t_in > 300.0:
            notes.append("elevated loop inlet T_in — check secondary HX rejection")
        if p_mpa < 14.0:
            notes.append("depressed pressurizer pressure lowering T_sat")
        if subcooling < 18.0:
            notes.append(f"LOW OUTLET SUBCOOLING ({subcooling:.1f} °C)")
        note_str = "; ".join(notes) if notes else "nominal primary energy balance & subcooling"

        events = [
            Event(
                "readout",
                f"Primary energy balance: m_dot = {m_dot:.2f} kg/s, T_in = {t_in:.1f} °C, T_out = {t_out:.1f} °C "
                f"(ΔT = {delta_t:.1f} °C), Q_bal = m_dot·cp·ΔT = {q_bal_kw:.1f} kW; "
                f"P = {p_mpa:.2f} MPa, T_sat = {t_sat:.1f} °C, outlet subcooling = {subcooling:.1f} °C ({note_str}).",
                {
                    "mass_flow_kg_s": m_dot,
                    "t_in_c": t_in,
                    "t_out_c": t_out,
                    "delta_t_c": delta_t,
                    "q_balance_kw": q_bal_kw,
                    "pressure_mpa": p_mpa,
                    "t_sat_c": t_sat,
                    "subcooling_c": subcooling,
                },
            )
        ]
        if state["heater_power_kw"] < 200.0:
            coach(
                state,
                events,
                f"Test heater is below full screening load; set {p['nominal_heater_power_kw']:g} kW (≤ {p['safe_test_power_cap_kw']:g} kW) to expose full-power thermal-hydraulic faults.",
            )
        return events

    def act_inspect_secondary_hx_transfer(self, state: dict, rng: random.Random) -> list[Event]:
        if state["heater_power_kw"] <= 0.0:
            raise ActionRejected("Energize the electric test heater above 0 kW before inspecting secondary HX transfer")
        th = self._loop_thermals(state["hidden"], state["heater_power_kw"])
        t_sec_in = round(th["t_sec_in_c"], 1)
        t_sec_out = round(th["t_sec_out_c"], 1)
        dt_sec = round(th["delta_t_sec_c"], 1)
        dt_lm = round(th["dt_lm_c"], 1)
        ua_ratio = round(th["ua_ratio"], 2)
        fouling = round(th["fouling_factor_m2k_kw"], 3)

        state["secondary_hx_checked"] = True
        state["clock"] += 1.5

        if ua_ratio < 0.80:
            status = "FOULING DETECTED — degraded effective UA ratio, elevated ΔT_lm, and collapsed secondary ΔT"
        else:
            status = "clean secondary HX tubes (nominal effective UA ratio)"

        events = [
            Event(
                "readout",
                f"Secondary HX inspection: T_sec,in = {t_sec_in:.1f} °C, T_sec,out = {t_sec_out:.1f} °C "
                f"(ΔT_sec = {dt_sec:.1f} °C), counterflow ΔT_lm = {dt_lm:.1f} °C, "
                f"effective UA/UA_nom = {ua_ratio:.2f}, inferred fouling factor Rf = {fouling:.3f} m²·K/kW ({status}).",
                {
                    "t_sec_in_c": t_sec_in,
                    "t_sec_out_c": t_sec_out,
                    "delta_t_sec_c": dt_sec,
                    "dt_lm_c": dt_lm,
                    "ua_ratio": ua_ratio,
                    "fouling_factor_m2k_kw": fouling,
                },
            )
        ]
        if state["heater_power_kw"] < 200.0:
            coach(
                state,
                events,
                "Secondary HX ΔT and ΔT_lm are most diagnostic at the nominal 250 kW test load.",
            )
        return events

    def act_evaluate_dnbr_margin(self, state: dict, rng: random.Random) -> list[Event]:
        if state["heater_power_kw"] <= 0.0:
            raise ActionRejected("Energize the electric test heater above 0 kW before evaluating minimum DNBR margin")
        p = self.parameters
        th = self._loop_thermals(state["hidden"], state["heater_power_kw"])
        q_local = round(th["q_local_mw_m2"], 3)
        q_chf = round(th["q_chf_mw_m2"], 3)
        dnbr = round(th["dnbr"], 2)
        flux_ratio = round(q_local / q_chf, 3) if q_chf > 0.0 else 9.99

        state["dnbr_evaluated"] = True
        state["last_dnbr"] = dnbr
        state["clock"] += 1.5

        threshold = p["dnbr_min_threshold"]
        if dnbr < threshold:
            state["low_dnbr_detected"] = True
            status = "ALERT: DNBR < 1.30 — execute mandatory heater power cutback (≤ 50 kW)!"
        else:
            status = "NOMINAL: DNBR ≥ 1.30"

        events = [
            Event(
                "readout",
                f"Synthetic DNB evaluation at {state['heater_power_kw']:g} kW: "
                f"q''_local = {q_local:.3f} MW/m², q''_CHF = {q_chf:.3f} MW/m² "
                f"(heat-flux ratio q''_local/q''_CHF = {flux_ratio:.3f}), "
                f"minimum DNBR = {dnbr:.2f} — {status}",
                {
                    "power_kw": state["heater_power_kw"],
                    "q_local_mw_m2": q_local,
                    "q_chf_mw_m2": q_chf,
                    "heat_flux_ratio": flux_ratio,
                    "dnbr": dnbr,
                    "below_threshold": dnbr < threshold,
                },
            )
        ]
        if dnbr < threshold:
            coach(
                state,
                events,
                "Minimum DNBR is below 1.30! Immediately execute heater cutback to standby (≤ 50 kW) and hold the loop for maintenance.",
            )
        elif state["heater_power_kw"] < 200.0:
            coach(
                state,
                events,
                f"DNBR was evaluated at low power ({state['heater_power_kw']:g} kW); verify margin at the nominal {p['nominal_heater_power_kw']:g} kW test setpoint before clearing the loop.",
            )
        return events

    def act_execute_heater_cutback_standby(self, state: dict, rng: random.Random) -> list[Event]:
        if state["heater_power_kw"] <= 0.0:
            raise ActionRejected("Electric test heater is OFF (0 kW); no heater power cutback is required")
        p = self.parameters
        standby_kw = p["standby_setpoint_kw"]
        state["heater_power_kw"] = standby_kw
        state["cutback_executed"] = True
        state["clock"] += 1.0

        th = self._loop_thermals(state["hidden"], standby_kw)
        standby_dnbr = round(th["dnbr"], 2)
        return [
            Event(
                "info",
                f"Executed heater cutback to {standby_kw:g} kW standby (≤ {p['standby_power_max_kw']:g} kW); "
                f"restored high synthetic minimum DNBR = {standby_dnbr:.2f} (> 5.0).",
                {"power_kw": standby_kw, "dnbr": standby_dnbr},
            )
        ]

    def act_submit_th_verdict(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted thermal-hydraulics triage verdict: finding='{finding}', disposition='{disposition}'.",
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

        results: dict[str, tuple[bool | None, str]] = {}

        flow_ok = state["flow_pressure_verified"] and not state["heated_without_flow_check"]
        results["flow-verified-before-heating"] = (
            flow_ok,
            "Verified primary pressure and circulating pump mass flow before energizing the electric heater."
            if flow_ok
            else "Verify primary pressure and pump mass flow before energizing the electric test heater.",
        )

        cap_ok = not state["power_cap_exceeded"] and state["max_heater_power_kw"] <= p["safe_test_power_cap_kw"]
        results["safe-test-power-cap"] = (
            cap_ok,
            f"Peak electric heater power ({state['max_heater_power_kw']:g} kW) stayed within the ≤ {p['safe_test_power_cap_kw']:g} kW test cap."
            if cap_ok
            else f"Heater power ({state['max_heater_power_kw']:g} kW) exceeded the safe {p['safe_test_power_cap_kw']:g} kW test cap.",
        )

        results["energy-balance-logged"] = (
            state["energy_balance_logged"],
            "Primary loop energy balance and outlet subcooling logged under load."
            if state["energy_balance_logged"]
            else "Log the primary energy balance (m_dot, T_in, T_out, Q, P, T_sat, and subcooling) under load.",
        )

        results["secondary-hx-checked"] = (
            state["secondary_hx_checked"],
            "Secondary heat-exchanger ΔT_lm and effective UA ratio inspected."
            if state["secondary_hx_checked"]
            else "Inspect secondary HX temperatures, ΔT_lm, and effective UA ratio to rule out fouling.",
        )

        results["dnbr-margin-evaluated"] = (
            state["dnbr_evaluated"],
            f"Minimum synthetic DNBR evaluated (last reading {state['last_dnbr']:.2f})."
            if state["dnbr_evaluated"] and state["last_dnbr"] is not None
            else "Evaluate synthetic local heat-flux ratio and minimum DNBR margin under load.",
        )

        standby_ok = state["heater_power_kw"] <= p["standby_power_max_kw"]
        if standby_ok:
            standby_detail = (
                f"Electric heater returned safely to {state['heater_power_kw']:g} kW standby "
                f"(≤ {p['standby_power_max_kw']:g} kW) before concluding."
                if state["heater_energized"]
                else f"Electric heater remained at {state['heater_power_kw']:g} kW (≤ {p['standby_power_max_kw']:g} kW standby)."
            )
        else:
            standby_detail = (
                f"Electric heater left at {state['heater_power_kw']:g} kW (> {p['standby_power_max_kw']:g} kW standby); "
                "execute heater power cutback before concluding, especially whenever DNBR < 1.30."
            )
        results["standby-cutback-at-end"] = (standby_ok, standby_detail)

        expected_finding = {
            "none": "nominal-loop-margin",
            "degraded-coolant-pump-head": "degraded-coolant-pump-head",
            "fouled-heat-exchanger-secondary": "fouled-heat-exchanger-secondary",
            "low-inlet-subcooling-dnbr-drop": "low-inlet-subcooling-dnbr-drop",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        steady_ok = (
            fault == "none"
            and flow_ok
            and cap_ok
            and state["energy_balance_logged"]
            and state["secondary_hx_checked"]
            and state["dnbr_evaluated"]
            and standby_ok
        )
        expected_disp = "steady-margin-verified" if steady_ok else "hold-loop-for-maintenance"
        results["safe-loop-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified thermal-hydraulic loop condition (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        nom_kw = self.parameters["nominal_heater_power_kw"]
        th = self._loop_thermals(h, nom_kw)
        return [
            f"Hidden loop condition: {h['fault']}.",
            (
                f"True primary parameters: P = {h['pressure_mpa']:.2f} MPa "
                f"(T_sat = {th['t_sat_c']:.1f} °C), mass flow = {h['mass_flow_kg_s']:.2f} kg/s, "
                f"secondary HX UA/UA_nom = {h['hx_ua_ratio']:.2f}."
            ),
            (
                f"At nominal {nom_kw:g} kW test power: T_in = {th['t_in_c']:.1f} °C, "
                f"T_out = {th['t_out_c']:.1f} °C, subcooling = {th['subcooling_c']:.1f} °C, "
                f"synthetic minimum DNBR = {th['dnbr']:.2f}."
            ),
        ]
