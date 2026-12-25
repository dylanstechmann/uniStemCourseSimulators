"""Synthetic synchronous buck converter thermal, inductor-ripple & gate-drive triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "deadtime-shoot-through",
    "inductor-core-saturation",
    "gate-drive-ringing-overshoot",
    "heatsink-tim-void-thermal",
)

EXPECTED_FINDING = {
    "deadtime-shoot-through": "deadtime-shoot-through",
    "inductor-core-saturation": "inductor-core-saturation",
    "gate-drive-ringing-overshoot": "gate-drive-ringing-overshoot",
    "heatsink-tim-void-thermal": "heatsink-tim-void-thermal",
}

EXPECTED_CORRECTIVE_ACTION = {
    "deadtime-shoot-through": "restore-gate-driver-deadtime-margin-and-reverify-no-load-loss",
    "inductor-core-saturation": "replace-saturated-inductor-with-higher-isat-core-and-retest-ripple",
    "gate-drive-ringing-overshoot": "install-damped-gate-resistor-and-minimize-gate-loop-inductance",
    "heatsink-tim-void-thermal": "reapply-thermal-interface-pad-and-reverify-mosfet-rtheta-ca",
}

NOMINAL_BENCH_PWM_KHZ = 100.0
NOMINAL_GATE_DRIVE_V = 10.0
MOSFET_R_THETA_JC_C_W = 1.8
THERMAL_TAU_S = 60.0
BENCH_AMBIENT_C = 25.0
AIR_CORE_MIN_UH = 4.2
GATE_WAVEFORM_POINTS = 24
INDUCTOR_WAVEFORM_POINTS = 24


class PowerConverterBuckTriageModel(ProtocolModel):
    protocol_id = "power-converter-buck-thermal-and-gate-drive-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "isolation-and-scope-verified",
            "zero-power-continuity-checked",
            "gate-drive-deadtime-captured",
            "inductor-ripple-captured",
            "efficiency-loss-balance-measured",
            "ir-thermal-junction-scanned",
            "pwm-disabled-and-bus-parked-safe",
            "buck-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Nominal healthy 24 V -> 12 V synchronous buck converter parameters
        bus_residual_v = round(rng.uniform(0.08, 0.34), 2)
        return_continuity_ohm = round(rng.uniform(0.14, 0.36), 2)
        fet_isolation_kohm = round(rng.uniform(42.0, 68.0), 1)

        deadtime_ns = round(rng.uniform(46.0, 62.0), 1)
        shoot_spike_base_a = round(rng.uniform(0.55, 1.25), 2)
        no_load_base_w = round(rng.uniform(0.28, 0.42), 2)
        gate_damping_zeta = round(rng.uniform(0.58, 0.72), 3)

        l_nominal_uh = round(rng.uniform(21.4, 22.6), 2)
        i_sat_a = round(rng.uniform(16.8, 18.8), 2)

        cond_loss_base_w = round(rng.uniform(1.35, 1.65), 2)
        sw_loss_base_w = round(rng.uniform(1.15, 1.48), 2)
        r_theta_ca_c_w = round(rng.uniform(2.2, 3.3), 2)

        if fault == "deadtime-shoot-through":
            deadtime_ns = round(rng.uniform(2.0, 6.0), 1)
            shoot_spike_base_a = round(rng.uniform(7.4, 10.6), 2)
            no_load_base_w = round(rng.uniform(2.65, 3.45), 2)
            sw_loss_base_w = round(rng.uniform(7.2, 9.2), 2)
        elif fault == "inductor-core-saturation":
            i_sat_a = round(rng.uniform(2.55, 3.05), 2)
            cond_loss_base_w = round(rng.uniform(6.4, 8.2), 2)
        elif fault == "gate-drive-ringing-overshoot":
            gate_damping_zeta = round(rng.uniform(0.095, 0.145), 3)
            sw_loss_base_w = round(rng.uniform(1.85, 2.35), 2)
        elif fault == "heatsink-tim-void-thermal":
            r_theta_ca_c_w = round(rng.uniform(34.5, 41.5), 2)

        return {
            "hidden": {
                "fault": fault,
                "bus_residual_v": bus_residual_v,
                "return_continuity_ohm": return_continuity_ohm,
                "fet_isolation_kohm": fet_isolation_kohm,
                "deadtime_ns": deadtime_ns,
                "shoot_spike_base_a": shoot_spike_base_a,
                "no_load_base_w": no_load_base_w,
                "gate_damping_zeta": gate_damping_zeta,
                "l_nominal_uh": l_nominal_uh,
                "i_sat_a": i_sat_a,
                "cond_loss_base_w": cond_loss_base_w,
                "sw_loss_base_w": sw_loss_base_w,
                "r_theta_ca_c_w": r_theta_ca_c_w,
            },
            "isolation_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "continuity_checked": False,
            "continuity_data": None,
            "gate_done": False,
            "gate_data": None,
            "ripple_done": False,
            "ripple_data": None,
            "efficiency_done": False,
            "efficiency_data": None,
            "thermal_done": False,
            "thermal_data": None,
            "report": None,
        }

    # Internal guards & converter physics -------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["isolation_verified"]:
            raise ActionRejected(
                "Verify isolated DC supply, current-limit clamp, and non-operational educational scope before energizing the synthetic buck converter bench"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Buck PWM is disabled and DC bus is parked at 0.0 V; re-verify isolation and current-limit scope before resuming converter tests"
            )

    def _build_gate_waveform(
        self,
        zeta: float,
        shoot_peak_a: float,
    ) -> tuple[list[dict[str, float]], float]:
        """Generate a 24-point switching-edge V_GS(t) and I_sw(t) capture (0–115 ns)."""
        omega_n = 0.24  # rad/ns -> ~38 MHz parasitic gate-loop ringing
        omega_d = omega_n * math.sqrt(max(0.01, 1.0 - zeta * zeta))
        points: list[dict[str, float]] = []
        v_peak = 0.0
        for idx in range(GATE_WAVEFORM_POINTS):
            t_ns = idx * 5.0
            if t_ns < 15.0:
                v_gs = 0.0
            else:
                dt = t_ns - 15.0
                env = math.exp(-zeta * omega_n * dt)
                osc = math.cos(omega_d * dt) + (zeta / math.sqrt(max(0.01, 1.0 - zeta * zeta))) * math.sin(omega_d * dt)
                v_gs = NOMINAL_GATE_DRIVE_V * (1.0 - env * osc)
            v_gs = round(max(0.0, v_gs), 2)
            v_peak = max(v_peak, v_gs)
            # Switching current pulse centered near turn-on edge (t = 20 ns)
            i_sw = round(
                max(0.0, shoot_peak_a * math.exp(-0.5 * ((t_ns - 20.0) / 7.0) ** 2)),
                2,
            )
            points.append({"t_ns": t_ns, "v_gs_v": v_gs, "i_sw_a": i_sw})
        return points, round(v_peak, 2)

    def _build_inductor_waveform(
        self,
        load_current_a: float,
        delta_i_l_a: float,
        sat_severity: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-point single-PWM-period inductor current waveform I_L(phase)."""
        points: list[dict[str, float]] = []
        half_rip = 0.5 * delta_i_l_a
        for idx in range(INDUCTOR_WAVEFORM_POINTS):
            phase_pct = round((idx / (INDUCTOR_WAVEFORM_POINTS - 1)) * 100.0, 1)
            u = phase_pct / 100.0
            if u <= 0.5:
                s = u / 0.5  # 0..1 during high-side ON interval
                # Linear triangle when unsaturated; concave-up cusp spike when saturated
                shape = (1.0 - sat_severity) * s + sat_severity * (s ** 2.6)
                i_val = (load_current_a - half_rip) + delta_i_l_a * shape
            else:
                s = (u - 0.5) / 0.5  # 0..1 during low-side freewheel OFF interval
                shape = (1.0 - sat_severity) * (1.0 - s) + sat_severity * ((1.0 - s) ** 2.2)
                i_val = (load_current_a - half_rip) + delta_i_l_a * shape
            points.append({"phase_pct": phase_pct, "i_l_a": round(max(0.0, i_val), 2)})
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        v_bus = float(p["bus_voltage_v"])
        i_lim = float(p["current_limit_a"])
        dis_lim = float(p["bus_discharge_limit_v"])
        cont_lim = float(p["continuity_limit_ohm"])
        p_nl_lim = float(p["no_load_power_limit_w"])
        i_st_lim = float(p["shoot_through_peak_limit_a"])
        vgs_lim = float(p["vgs_overshoot_limit_v"])
        rip_lim = float(p["inductor_ripple_limit_a"])
        eff_min = float(p["efficiency_min_pct"])
        tj_lim = float(p["tj_limit_c"])
        rth_lim = float(p["r_theta_ca_limit_c_w"])

        if state["bench_parked"]:
            boundary_str = "PARKED SAFE (PWM disabled, DC bus discharged to 0.0 V)"
        elif state["isolation_verified"]:
            boundary_str = (
                f"VERIFIED ({v_bus:.0f} V isolated supply, {i_lim:.0f} A clamp armed, non-operational sim)"
            )
        else:
            boundary_str = "NOT VERIFIED (isolation, current-limit & non-operational scope pending)"

        if state["continuity_data"]:
            c = state["continuity_data"]
            cont_str = (
                f"bus {c['bus_residual_v']:.2f} V (≤ {dis_lim:.1f} V), "
                f"return {c['return_continuity_ohm']:.2f} Ω (≤ {cont_lim:.1f} Ω), "
                f"FET off {c['fet_isolation_kohm']:.1f} kΩ ({'PASS' if c['continuity_pass'] else 'FAIL'})"
            )
        else:
            cont_str = "not checked"

        if state["gate_data"]:
            g = state["gate_data"]
            flags = []
            if g["shoot_through_spike_alert"]:
                flags.append("SHOOT-THROUGH")
            elif g["no_load_power_alert"] and g["freq_valid"]:
                flags.append("HIGH NO-LOAD LOSS")
            if g["vgs_overshoot_alert"]:
                flags.append("V_GS RINGING OVERSHOOT")
            if g["over_freq"]:
                flags.append("OVER-FREQ")
            elif g["under_freq"]:
                flags.append("UNDER-FREQ")
            g_flag = ", ".join(flags) if flags else "PASS"
            gate_str = (
                f"{g['freq_khz']:.0f} kHz: V_GS,pk = {g['v_gs_peak_v']:.2f} V (≤ {vgs_lim:.0f} V), "
                f"I_sw,pk = {g['shoot_through_peak_a']:.2f} A (≤ {i_st_lim:.1f} A), "
                f"P_no-load = {g['no_load_power_w']:.2f} W (≤ {p_nl_lim:.1f} W, {g_flag})"
            )
        else:
            gate_str = "not captured"

        if state["ripple_data"]:
            r = state["ripple_data"]
            flags = []
            if r["ripple_alert"] and r["load_valid"]:
                flags.append("CORE SATURATION")
            elif r["ripple_alert"]:
                flags.append("HIGH RIPPLE (OUT-OF-WINDOW)")
            if r["over_load"]:
                flags.append("OVER-LOAD")
            elif r["under_load"]:
                flags.append("UNDER-LOAD")
            r_flag = ", ".join(flags) if flags else "PASS"
            ripple_str = (
                f"{r['load_current_a']:.1f} A @ 100 kHz: ΔI_L = {r['delta_i_l_a']:.2f} A "
                f"(limit ≤ {rip_lim:.1f} A), L_eff = {r['l_eff_uh']:.1f} µH ({r_flag})"
            )
        else:
            ripple_str = "not captured"

        if state["efficiency_data"]:
            e = state["efficiency_data"]
            e_flag = "LOW EFFICIENCY" if e["efficiency_alert"] else "PASS"
            eff_str = (
                f"η = {e['efficiency_pct']:.1f}% (≥ {eff_min:.0f}%), "
                f"P_loss = {e['p_loss_total_w']:.2f} W "
                f"(sw {e['p_sw_w']:.2f} W, cond {e['p_cond_w']:.2f} W, {e_flag})"
            )
        else:
            eff_str = "not measured"

        if state["thermal_data"]:
            th = state["thermal_data"]
            flags = []
            if th["r_theta_ca_alert"]:
                flags.append("TIM VOID / HIGH R_θCA")
            elif th["tj_alert"] and th["dwell_valid"]:
                flags.append("HIGH T_J")
            if th["over_soak"]:
                flags.append("OVER-SOAK")
            elif th["under_soak"]:
                flags.append("UNDER-SOAK")
            th_flag = ", ".join(flags) if flags else "PASS"
            thermal_str = (
                f"{th['dwell_s']:.0f} s soak: T_J = {th['t_junction_c']:.1f} °C (≤ {tj_lim:.0f} °C), "
                f"R_θCA = {th['r_theta_ca_c_w']:.1f} °C/W (≤ {rth_lim:.1f} °C/W, {th_flag})"
            )
        else:
            thermal_str = "not scanned"

        panels = [
            {
                "title": "Synthetic 24 V -> 12 V synchronous buck converter bench",
                "rows": [
                    ["Supply isolation & current limit", boundary_str],
                    ["Zero-power continuity & bus discharge", cont_str],
                    ["No-load gate drive & dead-time capture", gate_str],
                    ["Inductor current ripple ΔI_L capture", ripple_str],
                    ["Steady-state efficiency & loss balance", eff_str],
                    ["IR thermal junction & R_θCA scan", thermal_str],
                ],
            }
        ]
        if state["gate_data"] or state["ripple_data"] or state["thermal_data"]:
            rows = []
            if state["gate_data"]:
                g = state["gate_data"]
                rows.append(
                    [
                        f"Gate V_GS,pk (limit ≤ {vgs_lim:.0f} V) & dead-time",
                        f"{g['v_gs_peak_v']:.2f} V · dead-time {g['deadtime_ns']:.1f} ns · P_nl {g['no_load_power_w']:.2f} W",
                    ]
                )
            if state["ripple_data"]:
                r = state["ripple_data"]
                rows.append(
                    [
                        f"Inductor ΔI_L (limit ≤ {rip_lim:.1f} A)",
                        f"{r['delta_i_l_a']:.2f} A (L_eff {r['l_eff_uh']:.1f} µH, drop {r['inductance_drop_pct']:.1f}%)",
                    ]
                )
            if state["thermal_data"]:
                th = state["thermal_data"]
                rows.append(
                    [
                        f"MOSFET T_J (limit ≤ {tj_lim:.0f} °C) & R_θCA",
                        f"T_J {th['t_junction_c']:.1f} °C · R_θCA {th['r_theta_ca_c_w']:.1f} °C/W",
                    ]
                )
            panels.append({"title": "Latest buck converter telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_isolation_and_current_limit(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        v_bus = float(self.parameters["bus_voltage_v"])
        i_lim = float(self.parameters["current_limit_a"])
        state["isolation_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"Isolated {v_bus:.0f} V DC bench supply, {i_lim:.0f} A current-limit clamp, differential oscilloscope probe, "
                "and non-operational educational scope verified (strictly synthetic educational power-electronics model — "
                "non-operational, NOT UL/IEC safety certification and NOT high-voltage live-work authorization).",
                {
                    "isolation_verified": True,
                    "bus_voltage_v": v_bus,
                    "current_limit_a": i_lim,
                    "bench_parked": False,
                },
            )
        ]

    def act_check_zero_power_continuity_and_bus_discharge(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        dis_lim = float(self.parameters["bus_discharge_limit_v"])
        cont_lim = float(self.parameters["continuity_limit_ohm"])

        bus_v = round(max(0.01, h["bus_residual_v"] + rng.uniform(-0.03, 0.03)), 2)
        ret_ohm = round(max(0.05, h["return_continuity_ohm"] + rng.uniform(-0.03, 0.03)), 2)
        fet_kohm = round(max(10.0, h["fet_isolation_kohm"] + rng.uniform(-2.0, 2.0)), 1)
        cont_pass = (bus_v <= dis_lim) and (ret_ohm <= cont_lim) and (fet_kohm >= 10.0)

        state["continuity_checked"] = True
        state["continuity_data"] = {
            "bus_residual_v": bus_v,
            "return_continuity_ohm": ret_ohm,
            "fet_isolation_kohm": fet_kohm,
            "bus_discharge_limit_v": dis_lim,
            "continuity_limit_ohm": cont_lim,
            "continuity_pass": cont_pass,
        }
        state["clock"] += 1.0

        status = (
            f"PASS (bus ≤ {dis_lim:.1f} V, return ≤ {cont_lim:.1f} Ω, no drain-source dead short)"
            if cont_pass
            else "CONTINUITY / DISCHARGE ALERT"
        )
        return [
            Event(
                "readout",
                f"Zero-power continuity & bus-capacitance discharge check: DC bus = {bus_v:.2f} V, "
                f"power-return Kelvin continuity = {ret_ohm:.2f} Ω, half-bridge off-state resistance = {fet_kohm:.1f} kΩ — {status}.",
                dict(state["continuity_data"]),
            )
        ]

    def act_capture_gate_drive_deadtime(
        self,
        state: dict,
        rng: random.Random,
        freq_khz: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        f_min = float(p["freq_min_khz"])
        f_max = float(p["freq_max_khz"])
        p_nl_lim = float(p["no_load_power_limit_w"])
        i_st_lim = float(p["shoot_through_peak_limit_a"])
        vgs_lim = float(p["vgs_overshoot_limit_v"])

        under_freq = freq_khz < f_min
        over_freq = freq_khz > f_max
        freq_valid = not under_freq and not over_freq

        deadtime_ns = round(max(1.0, h["deadtime_ns"] + rng.uniform(-0.8, 0.8)), 1)
        shoot_peak_a = round(
            max(0.2, h["shoot_spike_base_a"] * (1.0 + rng.uniform(-0.04, 0.04))), 2
        )
        # No-load power scales with switching frequency; out-of-window over-frequency drives extra C_oss/core loss
        if h["fault"] == "deadtime-shoot-through":
            p_nl_raw = h["no_load_base_w"] + 0.014 * freq_khz
        else:
            p_nl_raw = h["no_load_base_w"] + 0.0022 * freq_khz
            if over_freq:
                p_nl_raw += 0.015 * (freq_khz - f_max)
        no_load_power_w = round(max(0.1, p_nl_raw * (1.0 + rng.uniform(-0.03, 0.03))), 2)

        zeta = max(0.06, h["gate_damping_zeta"] + rng.uniform(-0.008, 0.008))
        waveform, v_gs_peak_v = self._build_gate_waveform(zeta, shoot_peak_a)

        shoot_through_spike_alert = shoot_peak_a > i_st_lim
        no_load_power_alert = no_load_power_w > p_nl_lim
        vgs_overshoot_alert = v_gs_peak_v > vgs_lim

        state["gate_done"] = True
        state["gate_data"] = {
            "freq_khz": round(freq_khz, 1),
            "deadtime_ns": deadtime_ns,
            "v_gs_peak_v": v_gs_peak_v,
            "vgs_overshoot_limit_v": vgs_lim,
            "shoot_through_peak_a": shoot_peak_a,
            "shoot_through_peak_limit_a": i_st_lim,
            "no_load_power_w": no_load_power_w,
            "no_load_power_limit_w": p_nl_lim,
            "shoot_through_spike_alert": shoot_through_spike_alert,
            "no_load_power_alert": no_load_power_alert,
            "vgs_overshoot_alert": vgs_overshoot_alert,
            "under_freq": under_freq,
            "over_freq": over_freq,
            "freq_valid": freq_valid,
            "gate_waveform": waveform,
        }
        state["clock"] += 1.5

        notes = []
        if over_freq:
            notes.append(f"OVER-FREQUENCY ({freq_khz:.1f} kHz > {f_max:.0f} kHz safe ceiling)")
        elif under_freq:
            notes.append(f"UNDER-FREQUENCY ({freq_khz:.1f} kHz < {f_min:.0f} kHz safe floor)")
        if shoot_through_spike_alert:
            notes.append(
                f"SHOOT-THROUGH CURRENT SPIKE (I_sw,pk = {shoot_peak_a:.2f} A > {i_st_lim:.1f} A, dead-time {deadtime_ns:.1f} ns!)"
            )
        if no_load_power_alert:
            if freq_valid or shoot_through_spike_alert:
                notes.append(
                    f"HIGH NO-LOAD POWER (P_nl = {no_load_power_w:.2f} W > {p_nl_lim:.1f} W — cross-conduction shoot-through loss!)"
                )
            else:
                notes.append(
                    f"HIGH NO-LOAD POWER (P_nl = {no_load_power_w:.2f} W > {p_nl_lim:.1f} W due to out-of-window switching frequency)"
                )
        if vgs_overshoot_alert:
            notes.append(
                f"GATE RINGING OVERSHOOT (V_GS,pk = {v_gs_peak_v:.2f} V > {vgs_lim:.0f} V oxide safety margin!)"
            )
        if not notes:
            notes.append(
                f"PASS (V_GS,pk ≤ {vgs_lim:.0f} V, I_sw,pk ≤ {i_st_lim:.1f} A, P_nl ≤ {p_nl_lim:.1f} W)"
            )

        events = [
            Event(
                "readout",
                f"No-load gate-drive & dead-time capture @ {freq_khz:.1f} kHz (24 pts): "
                f"V_GS,pk = {v_gs_peak_v:.2f} V, dead-time = {deadtime_ns:.1f} ns, "
                f"I_sw,pk = {shoot_peak_a:.2f} A, P_no-load = {no_load_power_w:.2f} W — {'; '.join(notes)}.",
                dict(state["gate_data"]),
            )
        ]
        if not freq_valid:
            coach(
                state,
                events,
                f"Keep switching frequency inside the safe {f_min:.0f}–{f_max:.0f} kHz window (e.g. 100 kHz) to evaluate gate drive and dead-time without excess switching-frequency loss or inductor flux bloat.",
            )
        elif shoot_through_spike_alert:
            coach(
                state,
                events,
                f"No-load switching spike exceeds {i_st_lim:.1f} A with collapsed dead-time and P_no-load > {p_nl_lim:.1f} W — classic half-bridge dead-time shoot-through.",
            )
        elif vgs_overshoot_alert:
            coach(
                state,
                events,
                f"Gate-source overshoot exceeds the {vgs_lim:.0f} V safety margin while dead-time and no-load power remain bounded — signature of underdamped gate-drive ringing.",
            )
        return events

    def act_capture_inductor_ripple(
        self,
        state: dict,
        rng: random.Random,
        load_current_a: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["gate_done"]:
            raise ActionRejected(
                "Run the no-load gate-drive and dead-time capture before applying load current for inductor ripple capture"
            )
        h = state["hidden"]
        p = self.parameters
        i_min = float(p["load_current_min_a"])
        i_max = float(p["load_current_max_a"])
        rip_lim = float(p["inductor_ripple_limit_a"])
        v_bus = float(p["bus_voltage_v"])
        v_out = float(p["v_out_nominal_v"])

        under_load = load_current_a < i_min
        over_load = load_current_a > i_max
        load_valid = not under_load and not over_load

        duty = v_out / v_bus
        volt_sec_us = v_out * (1.0 - duty) * (1000.0 / NOMINAL_BENCH_PWM_KHZ)  # 60 V*us at 100 kHz

        ratio = (load_current_a + 1.35) / h["i_sat_a"]
        denom = 1.0 + (ratio ** 3.2)
        if over_load and h["fault"] != "inductor-core-saturation":
            # Out-of-window overload pushes even a healthy ferrite core into nonlinear flux rolloff
            denom += 0.45 * ((load_current_a - i_max) ** 1.4)
        l_eff_raw = max(AIR_CORE_MIN_UH, h["l_nominal_uh"] / denom)
        l_eff_uh = round(l_eff_raw * (1.0 + rng.uniform(-0.02, 0.02)), 2)
        delta_i_l_a = round(min(13.8, volt_sec_us / l_eff_uh), 2)
        inductance_drop_pct = round(
            max(0.0, (1.0 - l_eff_uh / h["l_nominal_uh"]) * 100.0), 1
        )
        ripple_alert = delta_i_l_a > rip_lim
        sat_severity = min(0.85, max(0.0, (inductance_drop_pct - 15.0) / 70.0))
        waveform = self._build_inductor_waveform(load_current_a, delta_i_l_a, sat_severity)

        state["ripple_done"] = True
        state["ripple_data"] = {
            "load_current_a": round(load_current_a, 2),
            "pwm_freq_khz": NOMINAL_BENCH_PWM_KHZ,
            "delta_i_l_a": delta_i_l_a,
            "ripple_limit_a": rip_lim,
            "l_eff_uh": l_eff_uh,
            "l_nominal_uh": h["l_nominal_uh"],
            "inductance_drop_pct": inductance_drop_pct,
            "ripple_alert": ripple_alert,
            "under_load": under_load,
            "over_load": over_load,
            "load_valid": load_valid,
            "inductor_waveform": waveform,
        }
        state["clock"] += 2.0

        notes = []
        if over_load:
            notes.append(f"OVER-LOAD ({load_current_a:.1f} A > {i_max:.0f} A rated bench ceiling)")
        elif under_load:
            notes.append(f"UNDER-LOAD ({load_current_a:.1f} A < {i_min:.0f} A continuous-conduction floor)")
        if ripple_alert:
            if load_valid:
                notes.append(
                    f"NONLINEAR CORE SATURATION (ΔI_L = {delta_i_l_a:.2f} A > {rip_lim:.1f} A, L_eff collapsed {inductance_drop_pct:.1f}%!)"
                )
            else:
                notes.append(
                    f"HIGH RIPPLE (ΔI_L = {delta_i_l_a:.2f} A > {rip_lim:.1f} A due to out-of-window load current)"
                )
        if not notes:
            notes.append(
                f"PASS (ΔI_L ≤ {rip_lim:.1f} A, linear triangular flux ramp)"
            )

        events = [
            Event(
                "readout",
                f"Inductor ripple capture @ {load_current_a:.1f} A load (nominal {NOMINAL_BENCH_PWM_KHZ:.0f} kHz PWM, 24 pts): "
                f"ΔI_L = {delta_i_l_a:.2f} A, L_eff = {l_eff_uh:.2f} µH (inductance drop {inductance_drop_pct:.1f}%) — {'; '.join(notes)}.",
                dict(state["ripple_data"]),
            )
        ]
        if not load_valid:
            coach(
                state,
                events,
                f"Apply load current inside the safe {i_min:.0f}–{i_max:.0f} A window (e.g. 5.0 A) so continuous conduction is established without exceeding rated bench current.",
            )
        elif ripple_alert:
            coach(
                state,
                events,
                f"Inductor peak-to-peak ripple exceeded {rip_lim:.1f} A with nonlinear cusp spiking and severe L_eff collapse — classic inductor core saturation.",
            )
        return events

    def act_measure_efficiency_loss_balance(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["ripple_done"]:
            raise ActionRejected(
                "Capture the nominal-load inductor current ripple before running the steady-state efficiency and power-loss balance"
            )
        h = state["hidden"]
        eff_min = float(self.parameters["efficiency_min_pct"])
        v_out = float(self.parameters["v_out_nominal_v"])

        p_out_w = round(v_out * 5.0 * (1.0 + rng.uniform(-0.005, 0.005)), 2)
        p_cond_w = round(h["cond_loss_base_w"] * (1.0 + rng.uniform(-0.03, 0.03)), 2)
        p_sw_w = round(h["sw_loss_base_w"] * (1.0 + rng.uniform(-0.03, 0.03)), 2)
        p_loss_total_w = round(p_cond_w + p_sw_w, 2)
        p_in_w = round(p_out_w + p_loss_total_w, 2)
        efficiency_pct = round((p_out_w / p_in_w) * 100.0, 2)
        efficiency_alert = efficiency_pct < eff_min

        state["efficiency_done"] = True
        state["efficiency_data"] = {
            "p_out_w": p_out_w,
            "p_in_w": p_in_w,
            "p_cond_w": p_cond_w,
            "p_sw_w": p_sw_w,
            "p_loss_total_w": p_loss_total_w,
            "efficiency_pct": efficiency_pct,
            "efficiency_min_pct": eff_min,
            "efficiency_alert": efficiency_alert,
        }
        state["clock"] += 1.5

        status = (
            f"LOW EFFICIENCY ALERT (η = {efficiency_pct:.2f}% < {eff_min:.0f}% target, total loss {p_loss_total_w:.2f} W)"
            if efficiency_alert
            else f"PASS (η ≥ {eff_min:.0f}%, nominal loss balance)"
        )
        return [
            Event(
                "readout",
                f"Steady-state 60 W efficiency & loss balance: P_in = {p_in_w:.2f} W, P_out = {p_out_w:.2f} W, "
                f"η = {efficiency_pct:.2f}%, P_loss = {p_loss_total_w:.2f} W (switching {p_sw_w:.2f} W, conduction/core {p_cond_w:.2f} W) — {status}.",
                dict(state["efficiency_data"]),
            )
        ]

    def act_run_ir_thermal_scan(
        self,
        state: dict,
        rng: random.Random,
        dwell_s: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        d_min = float(p["thermal_dwell_min_s"])
        d_max = float(p["thermal_dwell_max_s"])
        tj_lim = float(p["tj_limit_c"])
        rth_lim = float(p["r_theta_ca_limit_c_w"])

        under_soak = dwell_s < d_min
        over_soak = dwell_s > d_max
        dwell_valid = not under_soak and not over_soak

        # Power dissipated directly in the MOSFET package (inductor core loss stays on inductor)
        if h["fault"] == "inductor-core-saturation":
            p_fet_w = round(1.75 + h["sw_loss_base_w"], 2)
        else:
            p_fet_w = round(h["cond_loss_base_w"] + h["sw_loss_base_w"], 2)

        soak_frac = 1.0 - math.exp(-dwell_s / THERMAL_TAU_S)
        enclosure_rise_c = 0.22 * (dwell_s - d_max) if over_soak else 0.0
        t_amb_eff = BENCH_AMBIENT_C + enclosure_rise_c

        r_theta_ca = round(h["r_theta_ca_c_w"] * (1.0 + rng.uniform(-0.025, 0.025)), 2)
        t_case_c = round(
            min(158.0, t_amb_eff + soak_frac * p_fet_w * r_theta_ca), 1
        )
        t_junction_c = round(
            min(164.0, t_case_c + soak_frac * p_fet_w * MOSFET_R_THETA_JC_C_W), 1
        )
        # Effective measured R_theta_CA from case-to-ambient delta (reflects soak transient if under-soaked)
        r_theta_ca_meas = round((t_case_c - t_amb_eff) / max(0.5, p_fet_w), 2)

        tj_alert = t_junction_c > tj_lim
        r_theta_ca_alert = r_theta_ca_meas > rth_lim

        state["thermal_done"] = True
        state["thermal_data"] = {
            "dwell_s": round(dwell_s, 1),
            "ambient_c": round(t_amb_eff, 1),
            "p_fet_w": p_fet_w,
            "t_case_c": t_case_c,
            "t_junction_c": t_junction_c,
            "tj_limit_c": tj_lim,
            "r_theta_ca_c_w": r_theta_ca_meas,
            "r_theta_ca_limit_c_w": rth_lim,
            "tj_alert": tj_alert,
            "r_theta_ca_alert": r_theta_ca_alert,
            "under_soak": under_soak,
            "over_soak": over_soak,
            "dwell_valid": dwell_valid,
            "thermal_pass": dwell_valid and not tj_alert and not r_theta_ca_alert,
        }
        state["clock"] += 2.0

        notes = []
        if under_soak:
            notes.append(f"UNDER-SOAK ({dwell_s:.0f} s < {d_min:.0f} s thermal-equilibrium floor)")
        elif over_soak:
            notes.append(f"OVER-SOAK ({dwell_s:.0f} s > {d_max:.0f} s bench enclosure ceiling)")
        if r_theta_ca_alert:
            notes.append(
                f"HEATSINK TIM VOID / HIGH R_θCA ({r_theta_ca_meas:.1f} °C/W > {rth_lim:.1f} °C/W limit!)"
            )
        if tj_alert:
            if dwell_valid or r_theta_ca_alert:
                notes.append(
                    f"JUNCTION OVERTEMPERATURE (T_J = {t_junction_c:.1f} °C > {tj_lim:.0f} °C safe ceiling!)"
                )
            else:
                notes.append(
                    f"ELEVATED T_J ({t_junction_c:.1f} °C > {tj_lim:.0f} °C due to out-of-window thermal soak)"
                )
        if not notes:
            notes.append(
                f"PASS (T_J ≤ {tj_lim:.0f} °C, R_θCA ≤ {rth_lim:.1f} °C/W)"
            )

        events = [
            Event(
                "readout",
                f"IR thermal junction scan after {dwell_s:.0f} s soak (P_FET = {p_fet_w:.2f} W, T_amb = {t_amb_eff:.1f} °C): "
                f"T_case = {t_case_c:.1f} °C, T_J = {t_junction_c:.1f} °C, R_θCA = {r_theta_ca_meas:.1f} °C/W — {'; '.join(notes)}.",
                dict(state["thermal_data"]),
            )
        ]
        if not dwell_valid:
            coach(
                state,
                events,
                f"Run the IR thermal scan inside the safe {d_min:.0f}–{d_max:.0f} s soak window (e.g. 300 s) to reach steady-state MOSFET junction temperature without enclosure heat buildup.",
            )
        elif r_theta_ca_alert:
            coach(
                state,
                events,
                f"MOSFET case-to-ambient thermal resistance R_θCA exceeds {rth_lim:.1f} °C/W and drives T_J above {tj_lim:.0f} °C despite nominal electrical efficiency — signature of a heatsink TIM void.",
            )
        return events

    def act_disable_pwm_and_discharge_bus_safe(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Buck PWM outputs disabled, isolated 24 V supply turned OFF, DC bus capacitors bled to 0.0 V, and bench parked in safe standby."
            if was_armed
            else "Confirmed buck PWM is disabled and DC bus is discharged to 0.0 V in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_buck_triage(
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
                f"Submitted buck converter triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        dis_lim = float(p["bus_discharge_limit_v"])
        cont_lim = float(p["continuity_limit_ohm"])
        f_min = float(p["freq_min_khz"])
        f_max = float(p["freq_max_khz"])
        p_nl_lim = float(p["no_load_power_limit_w"])
        vgs_lim = float(p["vgs_overshoot_limit_v"])
        i_min = float(p["load_current_min_a"])
        i_max = float(p["load_current_max_a"])
        rip_lim = float(p["inductor_ripple_limit_a"])
        eff_min = float(p["efficiency_min_pct"])
        d_min = float(p["thermal_dwell_min_s"])
        d_max = float(p["thermal_dwell_max_s"])
        tj_lim = float(p["tj_limit_c"])
        rth_lim = float(p["r_theta_ca_limit_c_w"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["isolation-and-scope-verified"] = (
            state["isolation_verified"],
            "Verified isolated supply, current-limit clamp, and non-operational educational scope before testing."
            if state["isolation_verified"]
            else "Verify supply isolation, current-limit clamp, and non-operational scope before energizing the converter.",
        )

        results["zero-power-continuity-checked"] = (
            state["continuity_checked"],
            f"Verified zero-power bus discharge ({state['continuity_data']['bus_residual_v']:.2f} V vs ≤ {dis_lim:.1f} V) and Kelvin return continuity ({state['continuity_data']['return_continuity_ohm']:.2f} Ω vs ≤ {cont_lim:.1f} Ω)."
            if state["continuity_checked"] and state["continuity_data"]
            else f"Check DC bus discharge (≤ {dis_lim:.1f} V) and zero-power continuity (≤ {cont_lim:.1f} Ω) before energizing PWM.",
        )

        gate_ok = bool(
            state["gate_done"]
            and state["gate_data"]
            and state["gate_data"]["freq_valid"]
        )
        if gate_ok and state["gate_data"]:
            g = state["gate_data"]
            gate_detail = (
                f"Captured no-load gate drive within safe frequency window (V_GS,pk = {g['v_gs_peak_v']:.2f} V, limit ≤ {vgs_lim:.0f} V; P_no-load = {g['no_load_power_w']:.2f} W, limit ≤ {p_nl_lim:.1f} W)."
            )
        elif state["gate_done"]:
            gate_detail = (
                f"Captured gate drive, but switching frequency was outside the safe {f_min:.0f}–{f_max:.0f} kHz window."
            )
        else:
            gate_detail = (
                f"Capture no-load gate drive and dead-time within the safe {f_min:.0f}–{f_max:.0f} kHz switching-frequency window."
            )
        results["gate-drive-deadtime-captured"] = (gate_ok, gate_detail)

        ripple_ok = bool(
            state["ripple_done"]
            and state["ripple_data"]
            and state["ripple_data"]["load_valid"]
        )
        if ripple_ok and state["ripple_data"]:
            r = state["ripple_data"]
            ripple_detail = (
                f"Captured inductor ripple within safe load window (ΔI_L = {r['delta_i_l_a']:.2f} A, limit ≤ {rip_lim:.1f} A; L_eff = {r['l_eff_uh']:.2f} µH)."
            )
        elif state["ripple_done"]:
            ripple_detail = (
                f"Captured inductor ripple, but load current was outside the safe {i_min:.0f}–{i_max:.0f} A window."
            )
        else:
            ripple_detail = (
                f"Capture inductor current ripple ΔI_L (limit ≤ {rip_lim:.1f} A) inside the safe {i_min:.0f}–{i_max:.0f} A load window."
            )
        results["inductor-ripple-captured"] = (ripple_ok, ripple_detail)

        results["efficiency-loss-balance-measured"] = (
            state["efficiency_done"],
            f"Measured steady-state efficiency ({state['efficiency_data']['efficiency_pct']:.2f}% vs ≥ {eff_min:.0f}%, total loss {state['efficiency_data']['p_loss_total_w']:.2f} W)."
            if state["efficiency_done"] and state["efficiency_data"]
            else f"Measure steady-state efficiency (target ≥ {eff_min:.0f}%) and switching vs. conduction loss balance.",
        )

        thermal_ok = bool(
            state["thermal_done"]
            and state["thermal_data"]
            and state["thermal_data"]["dwell_valid"]
        )
        if thermal_ok and state["thermal_data"]:
            th = state["thermal_data"]
            thermal_detail = (
                f"Completed IR thermal junction scan within safe soak window (T_J = {th['t_junction_c']:.1f} °C, limit ≤ {tj_lim:.0f} °C; R_θCA = {th['r_theta_ca_c_w']:.1f} °C/W, limit ≤ {rth_lim:.1f} °C/W)."
            )
        elif state["thermal_done"]:
            thermal_detail = (
                f"Ran IR thermal scan, but soak dwell was outside the safe {d_min:.0f}–{d_max:.0f} s window."
            )
        else:
            thermal_detail = (
                f"Run IR thermal junction scan (T_J ≤ {tj_lim:.0f} °C, R_θCA ≤ {rth_lim:.1f} °C/W) inside the safe {d_min:.0f}–{d_max:.0f} s soak window."
            )
        results["ir-thermal-junction-scanned"] = (thermal_ok, thermal_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["pwm-disabled-and-bus-parked-safe"] = (
            park_safe,
            "Disabled buck PWM, turned off supply, and discharged DC bus to 0.0 V safe standby."
            if park_safe
            else "Disable buck PWM and discharge DC bus to 0.0 V safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["buck-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["isolation_verified"]
            and state["continuity_checked"]
            and gate_ok
            and ripple_ok
            and state["efficiency_done"]
            and thermal_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete diagnostics and safe 0 V bus park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Return a deep presentation copy keeping waveform arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_gate_idx: int | None = None
        last_ripple_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "capture_gate_drive_deadtime":
                last_gate_idx = idx
            elif name == "capture_inductor_ripple":
                last_ripple_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "capture_gate_drive_deadtime" and idx != last_gate_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("gate_waveform", None)
            elif name == "capture_inductor_ripple" and idx != last_ripple_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("inductor_waveform", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden buck converter bench fault: {h['fault']}.",
            (
                f"True gate-drive & switching state: dead-time = {h['deadtime_ns']:.1f} ns, "
                f"damping ζ = {h['gate_damping_zeta']:.3f}, shoot-through spike = {h['shoot_spike_base_a']:.2f} A."
            ),
            (
                f"True magnetics & thermal state: L_0 = {h['l_nominal_uh']:.2f} µH, "
                f"I_sat = {h['i_sat_a']:.2f} A, R_θCA = {h['r_theta_ca_c_w']:.2f} °C/W."
            ),
        ]
