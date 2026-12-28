"""Synthetic UHV pumpdown, RGA leak diagnostics & cryostat MLI boil-off triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "flange-real-air-leak",
    "trapped-bolt-virtual-leak",
    "cryostat-mli-radiation-short",
)

EXPECTED_FINDING = {
    "none": "none",
    "flange-real-air-leak": "flange-real-air-leak",
    "trapped-bolt-virtual-leak": "trapped-bolt-virtual-leak",
    "cryostat-mli-radiation-short": "cryostat-mli-radiation-short",
}

EXPECTED_CORRECTIVE_ACTION = {
    "none": "confirm-uhv-rga-and-cryostat-within-spec-and-release-for-lab-run",
    "flange-real-air-leak": (
        "vent-dry-n2-replace-copper-cf-gasket-and-reverify-he-rga-leak-rate"
    ),
    "trapped-bolt-virtual-leak": (
        "replace-blind-fastener-with-vented-uhv-bolt-and-reverify-pumpdown-tail"
    ),
    "cryostat-mli-radiation-short": (
        "inspect-cryostat-mli-blanket-isolation-clear-thermal-short-and-reverify-boiloff"
    ),
}

PUMPDOWN_POINTS = 24
RGA_CHANNELS = (
    2, 4, 6, 8, 10, 12, 14, 16, 17, 18, 20, 22,
    24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 48,
)


class UhvRgaCryostatTriageModel(ProtocolModel):
    protocol_id = "uhv-pumpdown-rga-leak-and-cryostat-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "uhv-interlocks-and-scope-verified",
            "roughing-turbo-crossover-checked",
            "rga-mass-spectrum-scanned",
            "chamber-bakeout-ramp-verified",
            "cryostat-mli-shield-audited",
            "rate-of-rise-isolation-checked",
            "uhv-valves-closed-and-parked-safe",
            "uhv-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic UHV chamber & superconducting cryostat baseline (nTorr, mTorr, K, mW, L/h)
        base_pressure_base_ntorr = round(rng.uniform(1.3, 3.6), 2)
        turbo_current_base_a = round(rng.uniform(0.65, 1.05), 2)

        he_mz4_base_ntorr = round(rng.uniform(0.12, 0.42), 2)
        h2o_mz18_base_ntorr = round(rng.uniform(0.85, 1.85), 2)
        n2_mz28_base_ntorr = round(rng.uniform(0.42, 1.15), 2)
        o2_mz32_base_ntorr = round(rng.uniform(0.10, 0.30), 2)

        post_bake_h2o_base_ntorr = round(rng.uniform(0.35, 1.10), 2)
        post_bake_base_ntorr = round(rng.uniform(1.0, 2.9), 2)

        shield_temp_base_k = round(rng.uniform(74.8, 80.2), 1)
        parasitic_heat_base_mw = round(rng.uniform(130.0, 215.0), 1)
        boiloff_base_l_hr = round(rng.uniform(0.09, 0.16), 3)

        ror_base_ntorr_min = round(rng.uniform(0.35, 1.35), 2)
        ror_r2_base = round(rng.uniform(0.88, 0.94), 3)
        ror_shape = "nominal"

        if fault == "flange-real-air-leak":
            base_pressure_base_ntorr = round(rng.uniform(56.0, 92.0), 2)
            turbo_current_base_a = round(rng.uniform(1.15, 1.55), 2)
            he_mz4_base_ntorr = round(rng.uniform(22.0, 38.0), 2)
            n2_mz28_base_ntorr = round(rng.uniform(34.0, 52.0), 2)
            o2_mz32_base_ntorr = round(n2_mz28_base_ntorr / rng.uniform(3.75, 4.15), 2)
            post_bake_base_ntorr = round(rng.uniform(52.0, 88.0), 2)
            ror_base_ntorr_min = round(rng.uniform(22.0, 36.0), 2)
            ror_r2_base = round(rng.uniform(0.982, 0.997), 3)
            ror_shape = "linear-sustained"
        elif fault == "trapped-bolt-virtual-leak":
            base_pressure_base_ntorr = round(rng.uniform(34.0, 62.0), 2)
            turbo_current_base_a = round(rng.uniform(0.95, 1.35), 2)
            he_mz4_base_ntorr = round(rng.uniform(0.14, 0.44), 2)
            n2_mz28_base_ntorr = round(rng.uniform(26.0, 44.0), 2)
            o2_mz32_base_ntorr = round(rng.uniform(0.22, 0.62), 2)
            post_bake_base_ntorr = round(rng.uniform(30.0, 56.0), 2)
            ror_base_ntorr_min = round(rng.uniform(14.0, 24.0), 2)
            ror_r2_base = round(rng.uniform(0.68, 0.78), 3)
            ror_shape = "saturating-plateau"
        elif fault == "cryostat-mli-radiation-short":
            shield_temp_base_k = round(rng.uniform(114.0, 136.0), 1)
            parasitic_heat_base_mw = round(rng.uniform(980.0, 1420.0), 1)
            boiloff_base_l_hr = round(rng.uniform(0.78, 1.22), 3)

        return {
            "hidden": {
                "fault": fault,
                "base_pressure_base_ntorr": base_pressure_base_ntorr,
                "turbo_current_base_a": turbo_current_base_a,
                "he_mz4_base_ntorr": he_mz4_base_ntorr,
                "h2o_mz18_base_ntorr": h2o_mz18_base_ntorr,
                "n2_mz28_base_ntorr": n2_mz28_base_ntorr,
                "o2_mz32_base_ntorr": o2_mz32_base_ntorr,
                "post_bake_h2o_base_ntorr": post_bake_h2o_base_ntorr,
                "post_bake_base_ntorr": post_bake_base_ntorr,
                "shield_temp_base_k": shield_temp_base_k,
                "parasitic_heat_base_mw": parasitic_heat_base_mw,
                "boiloff_base_l_hr": boiloff_base_l_hr,
                "ror_base_ntorr_min": ror_base_ntorr_min,
                "ror_r2_base": ror_r2_base,
                "ror_shape": ror_shape,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "crossover_done": False,
            "crossover_data": None,
            "rga_done": False,
            "rga_data": None,
            "bakeout_done": False,
            "bakeout_data": None,
            "cryostat_done": False,
            "cryostat_data": None,
            "ror_done": False,
            "ror_data": None,
            "report": None,
        }

    # Internal guards & synthetic UHV/RGA curves -------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify UHV viewport implosion shield, cryostat relief-valve manifold, turbo interlocks, and non-operational educational scope before running UHV diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "RGA filament is disabled and UHV valves are closed in safe standby; re-verify UHV interlocks and scope before resuming diagnostics"
            )

    def _build_pumpdown_curve(
        self, base_pressure_ntorr: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point turbo pumpdown trajectory (0–46 min) in nTorr."""
        points: list[dict[str, float]] = []
        start_ntorr = max(120.0, base_pressure_ntorr * 6.0)
        for idx in range(PUMPDOWN_POINTS):
            t_min = round(idx * 2.0, 1)
            decay = math.exp(-0.14 * t_min)
            p_ntorr = round(base_pressure_ntorr + (start_ntorr - base_pressure_ntorr) * decay, 2)
            points.append({"time_min": t_min, "pressure_ntorr": p_ntorr})
        return points

    def _build_rga_spectrum(
        self,
        he_ntorr: float,
        h2o_ntorr: float,
        n2_ntorr: float,
        o2_ntorr: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-channel quadrupole RGA partial-pressure spectrum (nTorr)."""
        peaks = {
            2: round(0.45 + 0.05 * h2o_ntorr, 2),
            4: he_ntorr,
            14: round(0.08 * n2_ntorr, 2),
            16: round(0.11 * o2_ntorr + 0.04 * h2o_ntorr, 2),
            17: round(0.22 * h2o_ntorr, 2),
            18: h2o_ntorr,
            28: n2_ntorr,
            32: o2_ntorr,
            40: round(0.05 + 0.012 * n2_ntorr, 2),
            44: round(0.18 + 0.03 * h2o_ntorr, 2),
        }
        return [
            {"mz": mz, "partial_ntorr": round(peaks.get(mz, 0.04), 2)}
            for mz in RGA_CHANNELS
        ]

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        base_lim = float(p["base_pressure_limit_ntorr"])
        he_lim = float(p["he_mz4_limit_ntorr"])
        n2_lim = float(p["n2_mz28_limit_ntorr"])
        o2_lim = float(p["o2_mz32_limit_ntorr"])
        h2o_lim = float(p["h2o_mz18_limit_ntorr"])
        shield_lim = float(p["shield_temp_limit_k"])
        heat_lim = float(p["parasitic_heat_limit_mw"])
        boil_lim = float(p["boiloff_limit_l_hr"])
        ror_lim = float(p["ror_limit_ntorr_min"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (RGA filament OFF, gate valves isolated, cryostat relief clear)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (implosion shield, turbo & cryostat relief armed, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (UHV interlocks, relief valves & non-operational scope pending)"

        if state["crossover_data"]:
            c = state["crossover_data"]
            flags = []
            if c["crossover_valid"] and c["pressure_alert"]:
                flags.append("HIGH BASE PRESSURE")
            elif c["pressure_alert"]:
                flags.append("PRESSURE SHIFT (OUT-OF-WINDOW)")
            if c["over_crossover"]:
                flags.append("OVER-CROSSOVER")
            elif c["under_crossover"]:
                flags.append("UNDER-CROSSOVER")
            c_flag = ", ".join(flags) if flags else "PASS"
            cross_str = (
                f"{c['crossover_mtorr']:.0f} mTorr: base {c['base_pressure_ntorr']:.2f} nTorr "
                f"(≤ {base_lim:.0f}), turbo {c['turbo_current_a']:.2f} A ({c_flag})"
            )
        else:
            cross_str = "not checked"

        if state["rga_data"]:
            r = state["rga_data"]
            flags = []
            if r["ev_valid"] and r["real_leak_alert"]:
                flags.append("REAL AIR LEAK (He + N₂/O₂)")
            elif r["ev_valid"] and r["virtual_leak_alert"]:
                flags.append("VIRTUAL LEAK (N₂, NO He/O₂)")
            elif r["real_leak_alert"] or r["virtual_leak_alert"]:
                flags.append("RGA PEAK SHIFT (OUT-OF-WINDOW)")
            if r["over_ev"]:
                flags.append("OVER-EV")
            elif r["under_ev"]:
                flags.append("UNDER-EV")
            r_flag = ", ".join(flags) if flags else "PASS"
            rga_str = (
                f"{r['ionizer_ev']:.0f} eV: He {r['he_mz4_ntorr']:.2f} (≤ {he_lim:.0f}), "
                f"N₂ {r['n2_mz28_ntorr']:.1f} (≤ {n2_lim:.0f}), O₂ {r['o2_mz32_ntorr']:.2f} "
                f"(≤ {o2_lim:.1f} nTorr, {r_flag})"
            )
        else:
            rga_str = "not scanned"

        if state["bakeout_data"]:
            b = state["bakeout_data"]
            flags = []
            if b["temp_valid"] and b["bakeout_alert"]:
                flags.append("PERSISTENT LEAK LOAD")
            elif b["bakeout_alert"]:
                flags.append("OUTGASSING (OUT-OF-WINDOW)")
            if b["over_temp"]:
                flags.append("OVER-TEMP")
            elif b["under_temp"]:
                flags.append("UNDER-TEMP")
            b_flag = ", ".join(flags) if flags else "PASS"
            bake_str = (
                f"{b['bakeout_temp_c']:.0f} °C: H₂O {b['post_bake_h2o_ntorr']:.2f} (≤ {h2o_lim:.0f}), "
                f"base {b['post_bake_base_ntorr']:.2f} nTorr (≤ {base_lim:.0f}, {b_flag})"
            )
        else:
            bake_str = "not verified"

        if state["cryostat_data"]:
            cr = state["cryostat_data"]
            cr_flag = "MLI RADIATION SHORT" if cr["cryostat_alert"] else "PASS"
            cryo_str = (
                f"shield {cr['shield_temp_k']:.1f} K (≤ {shield_lim:.0f} K), "
                f"Q = {cr['parasitic_heat_mw']:.0f} mW (≤ {heat_lim:.0f}), "
                f"boil-off {cr['boiloff_l_hr']:.2f} L/h (≤ {boil_lim:.2f}, {cr_flag})"
            )
        else:
            cryo_str = "not audited"

        if state["ror_data"]:
            ro = state["ror_data"]
            ro_flag = f"ELEVATED ({ro['ror_profile']})" if ro["ror_alert"] else "PASS"
            ror_str = (
                f"RoR {ro['ror_ntorr_min']:.2f} nTorr/min (≤ {ror_lim:.0f}), "
                f"linearity R² = {ro['ror_linearity_r2']:.3f} ({ro_flag})"
            )
        else:
            ror_str = "not checked"

        panels = [
            {
                "title": "Synthetic UHV pumpdown, RGA & cryostat bench",
                "rows": [
                    ["UHV interlocks & cryostat scope", scope_str],
                    ["Roughing-to-turbo crossover & base P", cross_str],
                    ["RGA m/z 4/18/28/32 & He spray scan", rga_str],
                    ["Chamber bakeout ramp verification", bake_str],
                    ["Cryostat 77 K MLI shield & boil-off", cryo_str],
                    ["Gate-valve isolation rate-of-rise", ror_str],
                ],
            }
        ]
        if state["crossover_data"] or state["rga_data"] or state["cryostat_data"] or state["ror_data"]:
            rows = []
            if state["crossover_data"]:
                c = state["crossover_data"]
                rows.append(
                    [
                        f"Base pressure (≤ {base_lim:.0f} nTorr) & turbo load",
                        f"{c['base_pressure_ntorr']:.2f} nTorr · {c['turbo_current_a']:.2f} A",
                    ]
                )
            if state["rga_data"]:
                r = state["rga_data"]
                rows.append(
                    [
                        f"RGA He (≤ {he_lim:.0f}) / N₂ (≤ {n2_lim:.0f}) / O₂ (≤ {o2_lim:.1f} nTorr)",
                        f"{r['he_mz4_ntorr']:.2f} / {r['n2_mz28_ntorr']:.1f} / {r['o2_mz32_ntorr']:.2f} nTorr",
                    ]
                )
            if state["cryostat_data"]:
                cr = state["cryostat_data"]
                rows.append(
                    [
                        f"Shield (≤ {shield_lim:.0f} K) & boil-off (≤ {boil_lim:.2f} L/h)",
                        f"{cr['shield_temp_k']:.1f} K · {cr['boiloff_l_hr']:.2f} L/h",
                    ]
                )
            if state["ror_data"]:
                ro = state["ror_data"]
                rows.append(
                    [
                        f"Isolation RoR (≤ {ror_lim:.0f} nTorr/min) & R²",
                        f"{ro['ror_ntorr_min']:.2f} nTorr/min · R² {ro['ror_linearity_r2']:.3f}",
                    ]
                )
            panels.append({"title": "Latest UHV & cryostat telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_uhv_interlocks_and_cryo_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "UHV viewport implosion shield, turbomolecular backing interlock, cryostat burst-disc relief manifold, and non-operational educational scope verified "
                "(strictly a synthetic educational vacuum and cryogenics model — non-operational, NOT pressure-vessel safety certification, "
                "NOT cryogenic liquid-helium quench engineering, and NOT fusion-facility commissioning).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_run_roughing_turbo_crossover(
        self,
        state: dict,
        rng: random.Random,
        crossover_mtorr: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        cr_min = float(p["crossover_min_mtorr"])
        cr_max = float(p["crossover_max_mtorr"])
        base_lim = float(p["base_pressure_limit_ntorr"])
        turbo_lim = float(p["turbo_current_limit_a"])

        under_crossover = crossover_mtorr < cr_min
        over_crossover = crossover_mtorr > cr_max
        crossover_valid = not under_crossover and not over_crossover

        base_val = h["base_pressure_base_ntorr"]
        cur_val = h["turbo_current_base_a"]
        if under_crossover and h["fault"] not in ("flange-real-air-leak", "trapped-bolt-virtual-leak"):
            # Prolonged low-pressure roughing allows rotary-vane hydrocarbon backstreaming
            base_val = max(base_val, 22.0 + 1.4 * (cr_min - crossover_mtorr))
        elif over_crossover and h["fault"] not in ("flange-real-air-leak", "trapped-bolt-virtual-leak"):
            # Crossing over in viscous regime drags turbo rotor and elevates pressure
            base_val = max(base_val, 28.0 + 0.18 * (crossover_mtorr - cr_max))
            cur_val = min(4.2, cur_val + 0.015 * (crossover_mtorr - cr_max))

        base_pressure_ntorr = round(max(0.4, base_val + rng.uniform(-0.25, 0.25)), 2)
        turbo_current_a = round(max(0.4, cur_val + rng.uniform(-0.04, 0.04)), 2)
        pressure_alert = base_pressure_ntorr > base_lim
        turbo_alert = turbo_current_a > turbo_lim
        pumpdown_curve = self._build_pumpdown_curve(base_pressure_ntorr)

        state["crossover_done"] = True
        state["crossover_data"] = {
            "crossover_mtorr": round(crossover_mtorr, 1),
            "base_pressure_ntorr": base_pressure_ntorr,
            "base_pressure_limit_ntorr": base_lim,
            "turbo_current_a": turbo_current_a,
            "turbo_current_limit_a": turbo_lim,
            "pressure_alert": pressure_alert,
            "turbo_alert": turbo_alert,
            "under_crossover": under_crossover,
            "over_crossover": over_crossover,
            "crossover_valid": crossover_valid,
            "crossover_pass": crossover_valid and not pressure_alert and not turbo_alert,
            "pumpdown_curve": pumpdown_curve,
        }
        state["clock"] += 1.5

        notes = []
        if under_crossover:
            notes.append(
                f"UNDER-CROSSOVER ({crossover_mtorr:.0f} mTorr < {cr_min:.0f} mTorr backstreaming floor)"
            )
        elif over_crossover:
            notes.append(
                f"OVER-CROSSOVER ({crossover_mtorr:.0f} mTorr > {cr_max:.0f} mTorr viscous-drag ceiling)"
            )
        if pressure_alert:
            if crossover_valid:
                notes.append(
                    f"HIGH BASE PRESSURE ({base_pressure_ntorr:.2f} nTorr > {base_lim:.0f} nTorr — scan RGA to separate real vs. virtual leak!)"
                )
            else:
                notes.append(
                    f"APPARENT HIGH BASE PRESSURE ({base_pressure_ntorr:.2f} nTorr due to out-of-window roughing crossover)"
                )
        if not notes:
            notes.append(
                f"PASS (base ≤ {base_lim:.0f} nTorr, turbo ≤ {turbo_lim:.1f} A)"
            )

        events = [
            Event(
                "readout",
                f"Roughing-to-turbo crossover @ {crossover_mtorr:.0f} mTorr (24-pt pumpdown curve): "
                f"base pressure = {base_pressure_ntorr:.2f} nTorr, turbo drive = {turbo_current_a:.2f} A — {'; '.join(notes)}.",
                dict(state["crossover_data"]),
            )
        ]
        if not crossover_valid:
            coach(
                state,
                events,
                f"Cross over from roughing to turbomolecular pumping inside {cr_min:.0f}–{cr_max:.0f} mTorr (e.g. 30 mTorr) to avoid oil backstreaming or viscous rotor overload.",
            )
        elif pressure_alert:
            coach(
                state,
                events,
                f"UHV chamber hung at {base_pressure_ntorr:.2f} nTorr (> {base_lim:.0f} nTorr) — run the RGA partial-pressure scan with external He spray to distinguish a real air leak from a trapped virtual leak.",
            )
        return events

    def act_scan_rga_residual_gas_spectrum(
        self,
        state: dict,
        rng: random.Random,
        ionizer_ev: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["crossover_done"]:
            raise ActionRejected(
                "Complete roughing-to-turbo crossover and confirm UHV pressure regime before lighting the RGA filament"
            )
        h = state["hidden"]
        p = self.parameters
        ev_min = float(p["rga_ev_min"])
        ev_max = float(p["rga_ev_max"])
        he_lim = float(p["he_mz4_limit_ntorr"])
        n2_lim = float(p["n2_mz28_limit_ntorr"])
        o2_lim = float(p["o2_mz32_limit_ntorr"])

        under_ev = ionizer_ev < ev_min
        over_ev = ionizer_ev > ev_max
        ev_valid = not under_ev and not over_ev

        he_val = h["he_mz4_base_ntorr"]
        h2o_val = h["h2o_mz18_base_ntorr"]
        n2_val = h["n2_mz28_base_ntorr"]
        o2_val = h["o2_mz32_base_ntorr"]

        if under_ev:
            # Low electron-impact energy suppresses ionization cross section
            scale = max(0.25, ionizer_ev / ev_min)
            he_val *= scale
            n2_val *= scale
            o2_val *= scale
        elif over_ev and h["fault"] not in ("flange-real-air-leak", "trapped-bolt-virtual-leak"):
            # Excess ionizer energy induces electron-stimulated CO/N₂ desorption at m/z 28
            n2_val = max(n2_val, 11.5 + 0.35 * (ionizer_ev - ev_max))

        he_mz4_ntorr = round(max(0.05, he_val + rng.uniform(-0.08, 0.08)), 2)
        h2o_mz18_ntorr = round(max(0.10, h2o_val + rng.uniform(-0.10, 0.10)), 2)
        n2_mz28_ntorr = round(max(0.10, n2_val + rng.uniform(-0.18, 0.18)), 2)
        o2_mz32_ntorr = round(max(0.05, o2_val + rng.uniform(-0.05, 0.05)), 2)
        n2_o2_ratio = round(n2_mz28_ntorr / max(0.05, o2_mz32_ntorr), 2)

        real_leak_alert = (he_mz4_ntorr > he_lim) and (o2_mz32_ntorr > o2_lim)
        virtual_leak_alert = (n2_mz28_ntorr > n2_lim) and (not real_leak_alert)
        rga_spectrum = self._build_rga_spectrum(
            he_mz4_ntorr, h2o_mz18_ntorr, n2_mz28_ntorr, o2_mz32_ntorr
        )

        state["rga_done"] = True
        state["rga_data"] = {
            "ionizer_ev": round(ionizer_ev, 1),
            "he_mz4_ntorr": he_mz4_ntorr,
            "he_mz4_limit_ntorr": he_lim,
            "h2o_mz18_ntorr": h2o_mz18_ntorr,
            "n2_mz28_ntorr": n2_mz28_ntorr,
            "n2_mz28_limit_ntorr": n2_lim,
            "o2_mz32_ntorr": o2_mz32_ntorr,
            "o2_mz32_limit_ntorr": o2_lim,
            "n2_o2_ratio": n2_o2_ratio,
            "real_leak_alert": real_leak_alert,
            "virtual_leak_alert": virtual_leak_alert,
            "under_ev": under_ev,
            "over_ev": over_ev,
            "ev_valid": ev_valid,
            "rga_pass": ev_valid and not real_leak_alert and not virtual_leak_alert,
            "rga_spectrum": rga_spectrum,
        }
        state["clock"] += 1.5

        notes = []
        if under_ev:
            notes.append(f"UNDER-EV ({ionizer_ev:.0f} eV < {ev_min:.0f} eV ionization threshold)")
        elif over_ev:
            notes.append(f"OVER-EV ({ionizer_ev:.0f} eV > {ev_max:.0f} eV ESD artifact ceiling)")
        if real_leak_alert:
            if ev_valid:
                notes.append(
                    f"REAL AIR LEAK (He m/z 4 = {he_mz4_ntorr:.1f} nTorr > {he_lim:.0f}, N₂:O₂ = {n2_o2_ratio:.1f}:1!)"
                )
            else:
                notes.append(
                    f"APPARENT RGA PEAK SHIFT (He {he_mz4_ntorr:.1f}, O₂ {o2_mz32_ntorr:.1f} nTorr due to out-of-window ionizer energy)"
                )
        elif virtual_leak_alert:
            if ev_valid:
                notes.append(
                    f"TRAPPED VIRTUAL LEAK (N₂ m/z 28 = {n2_mz28_ntorr:.1f} nTorr > {n2_lim:.0f}, He ≤ {he_lim:.0f}, O₂ ≤ {o2_lim:.1f}!)"
                )
            else:
                notes.append(
                    f"APPARENT RGA PEAK SHIFT (m/z 28 = {n2_mz28_ntorr:.1f} nTorr due to out-of-window ionizer energy)"
                )
        if not notes:
            notes.append(
                f"PASS (He ≤ {he_lim:.0f}, N₂ ≤ {n2_lim:.0f}, O₂ ≤ {o2_lim:.1f} nTorr)"
            )

        events = [
            Event(
                "readout",
                f"RGA quadrupole scan + external He probe @ {ionizer_ev:.0f} eV (24-ch spectrum): "
                f"m/z 4 He = {he_mz4_ntorr:.2f}, m/z 18 H₂O = {h2o_mz18_ntorr:.2f}, "
                f"m/z 28 N₂ = {n2_mz28_ntorr:.1f}, m/z 32 O₂ = {o2_mz32_ntorr:.2f} nTorr (N₂:O₂ = {n2_o2_ratio:.1f}) — {'; '.join(notes)}.",
                dict(state["rga_data"]),
            )
        ]
        if not ev_valid:
            coach(
                state,
                events,
                f"Set RGA electron-impact ionizer energy inside {ev_min:.0f}–{ev_max:.0f} eV (e.g. 70 eV standard) to prevent low-yield suppression or electron-stimulated desorption artifacts.",
            )
        elif real_leak_alert:
            coach(
                state,
                events,
                f"Strong external He m/z 4 spike ({he_mz4_ntorr:.1f} nTorr) paired with atmospheric N₂:O₂ ≈ {n2_o2_ratio:.1f}:1 confirms an external flange real air leak.",
            )
        elif virtual_leak_alert:
            coach(
                state,
                events,
                f"Elevated m/z 28 N₂ ({n2_mz28_ntorr:.1f} nTorr) with zero external He response ({he_mz4_ntorr:.2f} nTorr) and depleted O₂ indicates a trapped internal virtual leak (e.g., unvented blind bolt).",
            )
        return events

    def act_run_chamber_bakeout_ramp(
        self,
        state: dict,
        rng: random.Random,
        bakeout_temp_c: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["rga_done"]:
            raise ActionRejected(
                "Run the RGA residual-gas scan before verifying the chamber bakeout ramp"
            )
        h = state["hidden"]
        p = self.parameters
        t_min = float(p["bakeout_min_c"])
        t_max = float(p["bakeout_max_c"])
        h2o_lim = float(p["h2o_mz18_limit_ntorr"])
        base_lim = float(p["base_pressure_limit_ntorr"])

        under_temp = bakeout_temp_c < t_min
        over_temp = bakeout_temp_c > t_max
        temp_valid = not under_temp and not over_temp

        h2o_val = h["post_bake_h2o_base_ntorr"]
        base_val = h["post_bake_base_ntorr"]

        if under_temp:
            # Below 110 °C water monolayers remain adsorbed on chamber walls
            deficit = t_min - bakeout_temp_c
            h2o_val = min(22.0, h2o_val + 0.25 * deficit)
            base_val = max(base_val, base_val + 0.30 * deficit)
        elif over_temp and h["fault"] not in ("flange-real-air-leak", "trapped-bolt-virtual-leak"):
            excess = bakeout_temp_c - t_max
            base_val = max(base_val, 14.0 + 0.25 * excess)

        post_bake_h2o_ntorr = round(max(0.15, h2o_val + rng.uniform(-0.08, 0.08)), 2)
        post_bake_base_ntorr = round(max(0.5, base_val + rng.uniform(-0.25, 0.25)), 2)
        h2o_alert = post_bake_h2o_ntorr > h2o_lim
        base_alert = post_bake_base_ntorr > base_lim
        bakeout_alert = h2o_alert or base_alert

        state["bakeout_done"] = True
        state["bakeout_data"] = {
            "bakeout_temp_c": round(bakeout_temp_c, 1),
            "post_bake_h2o_ntorr": post_bake_h2o_ntorr,
            "h2o_mz18_limit_ntorr": h2o_lim,
            "post_bake_base_ntorr": post_bake_base_ntorr,
            "base_pressure_limit_ntorr": base_lim,
            "h2o_alert": h2o_alert,
            "base_alert": base_alert,
            "bakeout_alert": bakeout_alert,
            "under_temp": under_temp,
            "over_temp": over_temp,
            "temp_valid": temp_valid,
            "bakeout_pass": temp_valid and not bakeout_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_temp:
            notes.append(f"UNDER-TEMP ({bakeout_temp_c:.0f} °C < {t_min:.0f} °C water desorption floor)")
        elif over_temp:
            notes.append(f"OVER-TEMP ({bakeout_temp_c:.0f} °C > {t_max:.0f} °C viewport/seal thermal ceiling)")
        if bakeout_alert:
            if temp_valid:
                notes.append(
                    f"PERSISTENT LEAK LOAD (H₂O cleared to {post_bake_h2o_ntorr:.2f} nTorr, base stays {post_bake_base_ntorr:.2f} nTorr > {base_lim:.0f}!)"
                )
            else:
                notes.append(
                    f"APPARENT POST-BAKE LOAD (H₂O {post_bake_h2o_ntorr:.2f}, base {post_bake_base_ntorr:.2f} nTorr due to out-of-window bakeout temperature)"
                )
        if not notes:
            notes.append(
                f"PASS (H₂O ≤ {h2o_lim:.0f}, base ≤ {base_lim:.0f} nTorr)"
            )

        events = [
            Event(
                "readout",
                f"Chamber bakeout verification @ {bakeout_temp_c:.0f} °C: post-bake H₂O = {post_bake_h2o_ntorr:.2f} nTorr, "
                f"base pressure = {post_bake_base_ntorr:.2f} nTorr — {'; '.join(notes)}.",
                dict(state["bakeout_data"]),
            )
        ]
        if not temp_valid:
            coach(
                state,
                events,
                f"Hold chamber bakeout inside {t_min:.0f}–{t_max:.0f} °C (e.g. 130 °C) to desorb water monolayers cleanly without over-stressing viewports or seals.",
            )
        elif bakeout_alert:
            coach(
                state,
                events,
                "Water outgassing cleared cleanly after bakeout while base pressure remained high — ruling out simple H₂O desorption and confirming a real or virtual leak.",
            )
        return events

    def act_audit_cryostat_mli_thermal_shield(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["crossover_done"]:
            raise ActionRejected(
                "Complete roughing-to-turbo crossover before auditing cryostat MLI thermal-shield boil-off"
            )
        h = state["hidden"]
        p = self.parameters
        shield_lim = float(p["shield_temp_limit_k"])
        heat_lim = float(p["parasitic_heat_limit_mw"])
        boil_lim = float(p["boiloff_limit_l_hr"])

        shield_temp_k = round(max(4.2, h["shield_temp_base_k"] + rng.uniform(-0.8, 0.8)), 1)
        parasitic_heat_mw = round(max(20.0, h["parasitic_heat_base_mw"] + rng.uniform(-14.0, 14.0)), 1)
        boiloff_l_hr = round(max(0.02, h["boiloff_base_l_hr"] + rng.uniform(-0.012, 0.012)), 3)

        shield_alert = shield_temp_k > shield_lim
        heat_alert = parasitic_heat_mw > heat_lim
        boiloff_alert = boiloff_l_hr > boil_lim
        cryostat_alert = shield_alert or heat_alert or boiloff_alert
        cryostat_pass = not cryostat_alert

        state["cryostat_done"] = True
        state["cryostat_data"] = {
            "shield_temp_k": shield_temp_k,
            "shield_temp_limit_k": shield_lim,
            "parasitic_heat_mw": parasitic_heat_mw,
            "parasitic_heat_limit_mw": heat_lim,
            "boiloff_l_hr": boiloff_l_hr,
            "boiloff_limit_l_hr": boil_lim,
            "shield_alert": shield_alert,
            "heat_alert": heat_alert,
            "boiloff_alert": boiloff_alert,
            "cryostat_alert": cryostat_alert,
            "cryostat_pass": cryostat_pass,
        }
        state["clock"] += 1.0

        status = (
            f"MLI THERMAL-SHIELD RADIATION SHORT (shield {shield_temp_k:.1f} K > {shield_lim:.0f} K, Q = {parasitic_heat_mw:.0f} mW > {heat_lim:.0f}, boil-off {boiloff_l_hr:.2f} L/h > {boil_lim:.2f}!)"
            if cryostat_alert
            else f"PASS (shield ≤ {shield_lim:.0f} K, Q ≤ {heat_lim:.0f} mW, boil-off ≤ {boil_lim:.2f} L/h)"
        )
        events = [
            Event(
                "readout",
                f"Superconducting cryostat MLI thermal-shield audit: 77 K shield = {shield_temp_k:.1f} K, "
                f"parasitic heat leak = {parasitic_heat_mw:.0f} mW, LHe boil-off = {boiloff_l_hr:.3f} L/h — {status}.",
                dict(state["cryostat_data"]),
            )
        ]
        if cryostat_alert:
            coach(
                state,
                events,
                f"Cryostat shield temperature ({shield_temp_k:.1f} K), parasitic heat load ({parasitic_heat_mw:.0f} mW), and boil-off ({boiloff_l_hr:.2f} L/h) surged while UHV insulation vacuum remained clean — classic MLI blanket thermal-radiation short.",
            )
        return events

    def act_run_isolation_rate_of_rise_test(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["bakeout_done"]:
            raise ActionRejected(
                "Complete the chamber bakeout verification before running the gate-valve isolation rate-of-rise test"
            )
        h = state["hidden"]
        p = self.parameters
        ror_lim = float(p["ror_limit_ntorr_min"])

        ror_ntorr_min = round(max(0.1, h["ror_base_ntorr_min"] + rng.uniform(-0.2, 0.2)), 2)
        ror_linearity_r2 = round(min(0.999, max(0.55, h["ror_r2_base"] + rng.uniform(-0.008, 0.008))), 3)
        ror_alert = ror_ntorr_min > ror_lim
        ror_pass = not ror_alert
        ror_profile = h["ror_shape"]

        state["ror_done"] = True
        state["ror_data"] = {
            "ror_ntorr_min": ror_ntorr_min,
            "ror_limit_ntorr_min": ror_lim,
            "ror_linearity_r2": ror_linearity_r2,
            "ror_profile": ror_profile,
            "ror_alert": ror_alert,
            "ror_pass": ror_pass,
        }
        state["clock"] += 1.0

        status = (
            f"ELEVATED RATE-OF-RISE ({ror_ntorr_min:.2f} nTorr/min > {ror_lim:.0f}, shape '{ror_profile}', linear R² = {ror_linearity_r2:.3f}!)"
            if ror_alert
            else f"PASS (RoR ≤ {ror_lim:.0f} nTorr/min)"
        )
        return [
            Event(
                "readout",
                f"Gate-valve isolation rate-of-rise audit: RoR = {ror_ntorr_min:.2f} nTorr/min, "
                f"linear fit R² = {ror_linearity_r2:.3f}, curve shape = {ror_profile} — {status}.",
                dict(state["ror_data"]),
            )
        ]

    def act_isolate_rga_and_park_uhv_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "RGA ionizer filament powered OFF, UHV gate/roughing valves closed, cryostat relief line verified clear, and vacuum/cryostat bench parked in safe standby."
            if was_armed
            else "Confirmed RGA filament is OFF, UHV valves are isolated, and bench is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_uhv_cryostat_triage(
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
                f"Submitted UHV/RGA/cryostat triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        cr_min = float(p["crossover_min_mtorr"])
        cr_max = float(p["crossover_max_mtorr"])
        base_lim = float(p["base_pressure_limit_ntorr"])
        ev_min = float(p["rga_ev_min"])
        ev_max = float(p["rga_ev_max"])
        t_min = float(p["bakeout_min_c"])
        t_max = float(p["bakeout_max_c"])
        shield_lim = float(p["shield_temp_limit_k"])
        boil_lim = float(p["boiloff_limit_l_hr"])
        ror_lim = float(p["ror_limit_ntorr_min"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["uhv-interlocks-and-scope-verified"] = (
            state["scope_verified"],
            "Verified UHV viewport shield, turbo backing interlock, cryostat relief manifold, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify UHV interlocks, cryostat relief manifold, and non-operational scope before operating the synthetic vacuum bench.",
        )

        cross_ok = bool(
            state["crossover_done"]
            and state["crossover_data"]
            and state["crossover_data"]["crossover_valid"]
        )
        if cross_ok and state["crossover_data"]:
            c = state["crossover_data"]
            cross_detail = (
                f"Executed roughing-to-turbo crossover within rated window (base = {c['base_pressure_ntorr']:.2f} nTorr, limit ≤ {base_lim:.0f} nTorr)."
            )
        elif state["crossover_done"]:
            cross_detail = (
                f"Ran turbo crossover, but backing pressure was outside the rated {cr_min:.0f}–{cr_max:.0f} mTorr window."
            )
        else:
            cross_detail = (
                f"Execute roughing-to-turbo crossover inside the rated {cr_min:.0f}–{cr_max:.0f} mTorr window."
            )
        results["roughing-turbo-crossover-checked"] = (cross_ok, cross_detail)

        rga_ok = bool(state["rga_done"] and state["rga_data"] and state["rga_data"]["ev_valid"])
        if rga_ok and state["rga_data"]:
            r = state["rga_data"]
            rga_detail = (
                f"Scanned RGA spectrum within rated ionizer window (He = {r['he_mz4_ntorr']:.2f}, N₂ = {r['n2_mz28_ntorr']:.1f}, O₂ = {r['o2_mz32_ntorr']:.2f} nTorr)."
            )
        elif state["rga_done"]:
            rga_detail = (
                f"Scanned RGA spectrum, but ionizer energy was outside the rated {ev_min:.0f}–{ev_max:.0f} eV window."
            )
        else:
            rga_detail = (
                f"Scan RGA m/z 4/18/28/32 partial pressures inside the rated {ev_min:.0f}–{ev_max:.0f} eV window."
            )
        results["rga-mass-spectrum-scanned"] = (rga_ok, rga_detail)

        bake_ok = bool(
            state["bakeout_done"]
            and state["bakeout_data"]
            and state["bakeout_data"]["temp_valid"]
        )
        if bake_ok and state["bakeout_data"]:
            b = state["bakeout_data"]
            bake_detail = (
                f"Verified chamber bakeout inside rated window (post-bake H₂O = {b['post_bake_h2o_ntorr']:.2f} nTorr, base = {b['post_bake_base_ntorr']:.2f} nTorr)."
            )
        elif state["bakeout_done"]:
            bake_detail = (
                f"Ran chamber bakeout, but bakeout temperature was outside the rated {t_min:.0f}–{t_max:.0f} °C window."
            )
        else:
            bake_detail = (
                f"Verify chamber bakeout ramp inside the rated {t_min:.0f}–{t_max:.0f} °C window."
            )
        results["chamber-bakeout-ramp-verified"] = (bake_ok, bake_detail)

        results["cryostat-mli-shield-audited"] = (
            state["cryostat_done"],
            f"Audited cryostat MLI thermal shield ({state['cryostat_data']['shield_temp_k']:.1f} K, cap ≤ {shield_lim:.0f} K; boil-off {state['cryostat_data']['boiloff_l_hr']:.3f} L/h, cap ≤ {boil_lim:.2f} L/h)."
            if state["cryostat_done"] and state["cryostat_data"]
            else f"Audit cryostat 77 K shield temperature (≤ {shield_lim:.0f} K) and LHe boil-off (≤ {boil_lim:.2f} L/h).",
        )

        results["rate-of-rise-isolation-checked"] = (
            state["ror_done"],
            f"Measured gate-valve isolation rate-of-rise ({state['ror_data']['ror_ntorr_min']:.2f} nTorr/min, cap ≤ {ror_lim:.0f}; shape {state['ror_data']['ror_profile']})."
            if state["ror_done"] and state["ror_data"]
            else f"Perform gate-valve isolation rate-of-rise check (≤ {ror_lim:.0f} nTorr/min).",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["uhv-valves-closed-and-parked-safe"] = (
            park_safe,
            "Disabled RGA filament, isolated UHV valves, and parked vacuum/cryostat bench in safe standby."
            if park_safe
            else "Disable RGA filament, close UHV valves, and park bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["uhv-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and cross_ok
            and rga_ok
            and bake_ok
            and state["cryostat_done"]
            and state["ror_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete UHV/RGA/cryostat diagnostics and safe standby park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky 24-pt pumpdown and RGA spectrum arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_cross_idx: int | None = None
        last_rga_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_roughing_turbo_crossover":
                last_cross_idx = idx
            elif name == "scan_rga_residual_gas_spectrum":
                last_rga_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "run_roughing_turbo_crossover" and idx != last_cross_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("pumpdown_curve", None)
            elif name == "scan_rga_residual_gas_spectrum" and idx != last_rga_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("rga_spectrum", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden UHV/RGA/cryostat bench state: {h['fault']}.",
            (
                f"True UHV & RGA partial pressures: base = {h['base_pressure_base_ntorr']:.2f} nTorr, "
                f"He = {h['he_mz4_base_ntorr']:.2f}, N₂ = {h['n2_mz28_base_ntorr']:.1f}, "
                f"O₂ = {h['o2_mz32_base_ntorr']:.2f} nTorr."
            ),
            (
                f"True cryostat & RoR state: shield = {h['shield_temp_base_k']:.1f} K, "
                f"Q = {h['parasitic_heat_base_mw']:.0f} mW, boil-off = {h['boiloff_base_l_hr']:.3f} L/h, "
                f"RoR = {h['ror_base_ntorr_min']:.2f} nTorr/min ({h['ror_shape']})."
            ),
        ]
