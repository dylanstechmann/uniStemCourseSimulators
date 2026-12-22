"""Synthetic DLS nanoparticle cumulants sizing, optical artifact, and DLVO stability triage."""

from __future__ import annotations

import math
import random

from .engine import Event, ProtocolModel, coach

FAULTS = (
    "none",
    "dust-spike-multimodal-tail",
    "high-salt-dlvo-aggregation",
    "multiple-scattering-turbid-bias",
)

KB_J_PER_K = 1.380649e-23


def water_viscosity_mpa_s(temp_c: float) -> float:
    """Empirical Vogel dynamic viscosity of pure water (mPa·s) across 15–40 °C."""
    temp_k = temp_c + 273.15
    return 0.02414 * (10.0 ** (247.8 / max(temp_k - 140.0, 1.0)))


def stokes_einstein_diffusion_um2_s(
    diameter_nm: float,
    temp_c: float = 25.0,
    viscosity_mpa_s: float | None = None,
) -> float:
    """Translational diffusion coefficient D = kB·T / (3·π·η·d_h) in µm²/s."""
    temp_k = temp_c + 273.15
    eta_pa_s = (water_viscosity_mpa_s(temp_c) if viscosity_mpa_s is None else viscosity_mpa_s) * 1e-3
    d_m = max(diameter_nm, 1.0) * 1e-9
    d_m2_s = (KB_J_PER_K * temp_k) / (3.0 * math.pi * eta_pa_s * d_m)
    return d_m2_s * 1e12


def apparent_z_avg_for_temp(
    true_z_avg_nm: float,
    actual_temp_c: float,
    ref_temp_c: float = 25.0,
) -> float:
    """Apparent Stokes–Einstein diameter when actual cuvette temperature differs from the 25 °C preset."""
    ref_k = ref_temp_c + 273.15
    act_k = actual_temp_c + 273.15
    eta_ratio = water_viscosity_mpa_s(actual_temp_c) / water_viscosity_mpa_s(ref_temp_c)
    return true_z_avg_nm * (ref_k / act_k) * eta_ratio


def debye_length_nm(ionic_strength_mm: float, temp_c: float = 25.0) -> float:
    """Monovalent aqueous electrolyte Debye screening length κ⁻¹ in nm."""
    ionic_m = max(ionic_strength_mm, 0.1) * 1e-3
    temp_scale = math.sqrt((temp_c + 273.15) / 298.15)
    return (0.304 / math.sqrt(ionic_m)) * temp_scale


class DlsColloidTriageModel(ProtocolModel):
    protocol_id = "dls-nanoparticle-sizing-and-dlvo-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "cuvette-temp-equilibrated",
            "cuvette-and-solvent-verified",
            "primary-dls-cumulants-measured",
            "zeta-and-conductivity-checked",
            "orthogonal-artifact-diagnostics-run",
            "instrument-returned-to-standby",
            "fault-classified",
            "safe-lot-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        true_diameter_nm = round(rng.uniform(80.2, 83.8), 1)
        nominal_pdi = round(rng.uniform(0.058, 0.086), 3)
        nominal_attenuator_pct = round(rng.uniform(28.0, 44.0), 1)
        nominal_count_rate_kcps = round(rng.uniform(225.0, 305.0), 1)
        nominal_intercept = round(rng.uniform(0.88, 0.92), 3)

        if fault == "dust-spike-multimodal-tail":
            primary_z_avg_nm = round(rng.uniform(148.0, 192.0), 1)
            primary_pdi = round(rng.uniform(0.39, 0.56), 3)
            primary_attenuator_pct = round(rng.uniform(20.0, 34.0), 1)
            primary_count_rate_kcps = round(rng.uniform(470.0, 680.0), 1)
            primary_intercept = round(rng.uniform(0.83, 0.89), 3)
            dust_peak_nm: float | None = round(rng.uniform(920.0, 1480.0), 0)
            zeta_mv = round(rng.uniform(-36.5, -31.2), 1)
            ionic_strength_mm = round(rng.uniform(9.2, 12.4), 1)
            conductivity_ms_cm = round(ionic_strength_mm * rng.uniform(0.118, 0.128), 2)
            agg_initial_z_avg_nm = primary_z_avg_nm
            agg_final_z_avg_nm = primary_z_avg_nm
        elif fault == "high-salt-dlvo-aggregation":
            agg_initial_z_avg_nm = round(rng.uniform(85.0, 94.0), 1)
            agg_final_z_avg_nm = round(rng.uniform(198.0, 224.0), 1)
            primary_z_avg_nm = agg_initial_z_avg_nm
            primary_pdi = round(rng.uniform(0.17, 0.23), 3)
            primary_attenuator_pct = round(rng.uniform(24.0, 38.0), 1)
            primary_count_rate_kcps = round(rng.uniform(265.0, 355.0), 1)
            primary_intercept = round(rng.uniform(0.85, 0.90), 3)
            dust_peak_nm = None
            zeta_mv = round(rng.uniform(-8.4, -4.1), 1)
            ionic_strength_mm = round(rng.uniform(310.0, 440.0), 1)
            conductivity_ms_cm = round(ionic_strength_mm * rng.uniform(0.096, 0.104), 2)
        elif fault == "multiple-scattering-turbid-bias":
            primary_z_avg_nm = round(rng.uniform(53.8, 58.6), 1)
            primary_pdi = round(rng.uniform(0.115, 0.165), 3)
            primary_attenuator_pct = round(rng.uniform(1.6, 4.1), 1)
            primary_count_rate_kcps = round(rng.uniform(790.0, 980.0), 1)
            primary_intercept = round(rng.uniform(0.58, 0.69), 3)
            dust_peak_nm = None
            zeta_mv = round(rng.uniform(-36.4, -31.2), 1)
            ionic_strength_mm = round(rng.uniform(9.2, 12.4), 1)
            conductivity_ms_cm = round(ionic_strength_mm * rng.uniform(0.118, 0.128), 2)
            agg_initial_z_avg_nm = primary_z_avg_nm
            agg_final_z_avg_nm = primary_z_avg_nm
        else:
            primary_z_avg_nm = true_diameter_nm
            primary_pdi = nominal_pdi
            primary_attenuator_pct = nominal_attenuator_pct
            primary_count_rate_kcps = nominal_count_rate_kcps
            primary_intercept = nominal_intercept
            dust_peak_nm = None
            zeta_mv = round(rng.uniform(-36.8, -31.4), 1)
            ionic_strength_mm = round(rng.uniform(9.2, 12.4), 1)
            conductivity_ms_cm = round(ionic_strength_mm * rng.uniform(0.118, 0.128), 2)
            agg_initial_z_avg_nm = true_diameter_nm
            agg_final_z_avg_nm = true_diameter_nm

        return {
            "hidden": {
                "fault": fault,
                "true_diameter_nm": true_diameter_nm,
                "nominal_pdi": nominal_pdi,
                "nominal_attenuator_pct": nominal_attenuator_pct,
                "nominal_count_rate_kcps": nominal_count_rate_kcps,
                "nominal_intercept": nominal_intercept,
                "primary_z_avg_nm": primary_z_avg_nm,
                "primary_pdi": primary_pdi,
                "primary_attenuator_pct": primary_attenuator_pct,
                "primary_count_rate_kcps": primary_count_rate_kcps,
                "primary_intercept": primary_intercept,
                "dust_peak_nm": dust_peak_nm,
                "zeta_mv": zeta_mv,
                "ionic_strength_mm": ionic_strength_mm,
                "conductivity_ms_cm": conductivity_ms_cm,
                "agg_initial_z_avg_nm": agg_initial_z_avg_nm,
                "agg_final_z_avg_nm": agg_final_z_avg_nm,
            },
            "cuvette_temp_c": 21.0,
            "temp_equilibrated_attempted": False,
            "temp_equilibrated_ok": False,
            "cuvette_inspected": False,
            "dls_measured": False,
            "dls_run_count": 0,
            "dls_before_temp_eq": False,
            "dls_before_cuvette_check": False,
            "last_primary_z_avg_nm": None,
            "observed_dls_summary": None,
            "zeta_checked": False,
            "observed_zeta_summary": None,
            "dilution_checked": False,
            "observed_dilution_summary": None,
            "filtration_checked": False,
            "observed_filtration_summary": None,
            "time_series_checked": False,
            "observed_time_series_summary": None,
            "laser_active": False,
            "standby_engaged": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        if not state["temp_equilibrated_attempted"]:
            temp_display = "ambient (not equilibrated)"
        elif state["temp_equilibrated_ok"]:
            temp_display = f"{state['cuvette_temp_c']:.1f} °C (equilibrated)"
        else:
            temp_display = f"{state['cuvette_temp_c']:.1f} °C (off-target; target 25.0 °C)"

        if state["standby_engaged"]:
            standby_display = "engaged (shutter closed)"
        elif state["laser_active"]:
            standby_display = "laser active"
        else:
            standby_display = "idle"

        rows = [
            ["Cuvette temperature (Peltier)", temp_display],
            [
                "Cuvette & solvent table",
                "verified (n=1.333, η=0.890 mPa·s)" if state["cuvette_inspected"] else "not checked",
            ],
            [
                "Primary DLS cumulants",
                state["observed_dls_summary"] if state["dls_measured"] else "not measured",
            ],
            [
                "Zeta potential & conductivity",
                state["observed_zeta_summary"] if state["zeta_checked"] else "not measured",
            ],
            [
                "10× dilution diagnostic",
                state["observed_dilution_summary"] if state["dilution_checked"] else "not run",
            ],
            [
                "0.45 µm filtration rescan",
                state["observed_filtration_summary"] if state["filtration_checked"] else "not run",
            ],
            [
                "Time-series stability (0–10 min)",
                state["observed_time_series_summary"] if state["time_series_checked"] else "not run",
            ],
            ["Optical bench standby", standby_display],
        ]
        return [{"title": "Synthetic DLS & zeta bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_equilibrate_cuvette_temp(
        self,
        state: dict,
        rng: random.Random,
        target_temp_c: float,
    ) -> list[Event]:
        p = self.parameters
        ref_temp = float(p["target_temp_c"])
        tol = float(p["temp_tolerance_c"])
        actual_temp = round(target_temp_c, 1)
        eta_actual = round(water_viscosity_mpa_s(actual_temp), 3)
        on_target = abs(actual_temp - ref_temp) <= tol

        state["cuvette_temp_c"] = actual_temp
        state["temp_equilibrated_attempted"] = True
        state["temp_equilibrated_ok"] = on_target
        state["clock"] += 3.0

        status = (
            f"within {ref_temp:.1f} ± {tol:.1f} °C Stokes–Einstein reference band"
            if on_target
            else f"OFF-TARGET (expected {ref_temp:.1f} ± {tol:.1f} °C for the 0.890 mPa·s solvent preset)"
        )
        events = [
            Event(
                "info",
                f"Peltier cuvette holder equilibrated to {actual_temp:.1f} °C "
                f"(actual water viscosity η ≈ {eta_actual:.3f} mPa·s; {status}).",
                {
                    "cuvette_temp_c": actual_temp,
                    "water_viscosity_mpa_s": eta_actual,
                    "on_target": on_target,
                },
            )
        ]
        if actual_temp > 35.0:
            events.append(
                Event(
                    "consequence",
                    f"Elevated stage temperature ({actual_temp:.1f} °C) introduces severe viscosity mismatch "
                    "against the 25.0 °C preset and risks thermal destabilization or bubble outgassing in the cuvette.",
                    {"cuvette_temp_c": actual_temp},
                )
            )
        if not on_target:
            coach(
                state,
                events,
                f"Equilibrate the cuvette holder to {ref_temp:.1f} ± {tol:.1f} °C so actual solvent viscosity matches the 0.890 mPa·s Stokes–Einstein preset.",
            )
        elif state["dls_measured"]:
            coach(
                state,
                events,
                "Complete 25.0 °C thermal equilibration before running primary DLS cumulants measurements.",
            )
        return events

    def act_inspect_cuvette_and_solvent(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        state["cuvette_inspected"] = True
        state["clock"] += 1.5
        ri = float(p["solvent_ri"])
        eta = float(p["solvent_viscosity_mpa_s"])
        wavelength = float(p["laser_wavelength_nm"])
        events = [
            Event(
                "info",
                f"Inspected disposable optical cuvette windows (clear, bubble-free meniscus) and confirmed aqueous "
                f"buffer dispersant preset: RI n = {ri:.3f}, η = {eta:.3f} mPa·s at {float(p['target_temp_c']):.1f} °C, "
                f"{wavelength:.1f} nm 173° backscatter geometry.",
                {
                    "cuvette_bubbles_clear": True,
                    "solvent_ri": ri,
                    "solvent_viscosity_mpa_s": eta,
                    "laser_wavelength_nm": wavelength,
                    "scattering_angle_deg": 173,
                },
            )
        ]
        if state["dls_measured"]:
            coach(
                state,
                events,
                "Inspect the optical cuvette for bubbles and confirm dispersant RI/viscosity before starting DLS scans.",
            )
        return events

    def act_measure_dls_cumulants(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        events: list[Event] = []

        if not state["temp_equilibrated_ok"] and not state["dls_measured"]:
            state["dls_before_temp_eq"] = True
            coach(
                state,
                events,
                "Equilibrate the Peltier cuvette holder to 25.0 ± 0.5 °C before running primary DLS cumulants to avoid Stokes–Einstein viscosity bias.",
            )
        if not state["cuvette_inspected"] and not state["dls_measured"]:
            state["dls_before_cuvette_check"] = True
            coach(
                state,
                events,
                "Inspect cuvette optical windows for bubbles and confirm dispersant RI/viscosity before primary DLS measurement.",
            )

        state["dls_measured"] = True
        state["dls_run_count"] += 1
        state["laser_active"] = True
        state["standby_engaged"] = False
        state["clock"] += 2.5

        run_num = state["dls_run_count"]
        actual_temp = float(state["cuvette_temp_c"])
        ref_temp = float(p["target_temp_c"])

        if fault == "high-salt-dlvo-aggregation":
            progress = min(1.0, 0.5 * (run_num - 1))
            base_z = h["agg_initial_z_avg_nm"] + progress * (h["agg_final_z_avg_nm"] - h["agg_initial_z_avg_nm"])
            base_pdi = h["primary_pdi"] + 0.055 * min(2, run_num - 1)
            decay_profile = "broadening-drift-decay"
            count_rate_spikes = False
        elif fault == "dust-spike-multimodal-tail":
            base_z = h["primary_z_avg_nm"] + rng.uniform(-7.0, 9.0)
            base_pdi = h["primary_pdi"] + rng.uniform(-0.02, 0.03)
            decay_profile = "bimodal-dust-tail"
            count_rate_spikes = True
        elif fault == "multiple-scattering-turbid-bias":
            base_z = h["primary_z_avg_nm"] + rng.uniform(-0.8, 0.8)
            base_pdi = h["primary_pdi"] + rng.uniform(-0.008, 0.008)
            decay_profile = "depressed-intercept-multiple-scattering"
            count_rate_spikes = False
        else:
            base_z = h["primary_z_avg_nm"] + rng.uniform(-0.6, 0.6)
            base_pdi = h["primary_pdi"] + rng.uniform(-0.006, 0.006)
            decay_profile = "clean-monomodal-decay"
            count_rate_spikes = False

        z_avg_nm = round(apparent_z_avg_for_temp(base_z, actual_temp, ref_temp), 1)
        pdi = round(max(0.03, base_pdi), 3)
        attenuator_pct = round(max(1.0, h["primary_attenuator_pct"] + rng.uniform(-0.6, 0.6)), 1)
        count_rate_kcps = round(h["primary_count_rate_kcps"] + rng.uniform(-14.0, 14.0), 1)
        g2_intercept = round(min(0.96, max(0.50, h["primary_intercept"] + rng.uniform(-0.012, 0.012))), 3)
        diff_coeff = round(
            stokes_einstein_diffusion_um2_s(z_avg_nm, ref_temp, float(p["solvent_viscosity_mpa_s"])),
            2,
        )
        secondary_peak_nm = (
            round(h["dust_peak_nm"] + rng.uniform(-35.0, 35.0), 0)
            if h["dust_peak_nm"] is not None
            else None
        )

        state["last_primary_z_avg_nm"] = z_avg_nm
        run_tag = f" (run #{run_num})" if run_num > 1 else ""
        state["observed_dls_summary"] = (
            f"Z-avg {z_avg_nm:.1f} nm, PDI {pdi:.2f}, atten {attenuator_pct:.1f}%, β {g2_intercept:.2f}{run_tag}"
        )

        flags: list[str] = []
        if not state["temp_equilibrated_ok"]:
            flags.append(f"thermal viscosity bias at {actual_temp:.1f} °C")
        if attenuator_pct < float(p["min_attenuator_pct"]):
            flags.append(f"LOW attenuator (< {float(p['min_attenuator_pct']):g}% — turbid/multiple-scattering risk)")
        if g2_intercept < float(p["min_g2_intercept"]):
            flags.append(f"depressed intercept β < {float(p['min_g2_intercept']):g}")
        if pdi > float(p["dust_pdi_flag"]):
            flags.append(f"HIGH PDI (> {float(p['dust_pdi_flag']):g})")
        if secondary_peak_nm is not None:
            flags.append(f"bimodal dust tail peak ~{secondary_peak_nm:.0f} nm + count-rate spikes")
        if fault == "high-salt-dlvo-aggregation" and run_num >= 2:
            flags.append("Z-avg climbed markedly vs previous scan")
        flag_note = "; ".join(flags) if flags else "clean monomodal autocorrelation decay"

        events.append(
            Event(
                "readout",
                (
                    f"DLS cumulants{run_tag} (173°, 632.8 nm, T = {actual_temp:.1f} °C): "
                    f"Z-avg = {z_avg_nm:.1f} nm, PDI = {pdi:.3f}, D = {diff_coeff:.2f} µm²/s, "
                    f"attenuator = {attenuator_pct:.1f}%, count rate = {count_rate_kcps:.1f} kcps, "
                    f"g2(τ) intercept β = {g2_intercept:.3f} — {flag_note}."
                ),
                {
                    "run_number": run_num,
                    "temp_c": actual_temp,
                    "z_avg_nm": z_avg_nm,
                    "pdi": pdi,
                    "attenuator_pct": attenuator_pct,
                    "count_rate_kcps": count_rate_kcps,
                    "g2_intercept": g2_intercept,
                    "diffusion_coeff_um2_s": diff_coeff,
                    "secondary_peak_nm": secondary_peak_nm,
                    "count_rate_spikes": count_rate_spikes,
                    "decay_profile": decay_profile,
                },
            )
        )
        return events

    def act_measure_zeta_and_conductivity(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        state["zeta_checked"] = True
        state["laser_active"] = True
        state["standby_engaged"] = False
        state["clock"] += 2.5

        events: list[Event] = []
        if not state["temp_equilibrated_ok"]:
            coach(
                state,
                events,
                "Equilibrate the cuvette stage to 25.0 °C before electrophoretic mobility and conductivity measurements.",
            )

        zeta_mv = round(h["zeta_mv"] + rng.uniform(-0.7, 0.7), 1)
        abs_zeta = round(abs(zeta_mv), 1)
        cond_ms_cm = round(h["conductivity_ms_cm"] + rng.uniform(-0.08, 0.08), 2)
        ionic_mm = round(h["ionic_strength_mm"], 1)
        debye_nm = round(debye_length_nm(ionic_mm, float(p["target_temp_c"])), 2)
        stable = (
            abs_zeta >= float(p["stable_abs_zeta_mv"])
            and cond_ms_cm <= float(p["nominal_conductivity_max_ms_cm"])
        )

        state["observed_zeta_summary"] = f"ζ = {zeta_mv:.1f} mV, {cond_ms_cm:.2f} mS/cm (κ⁻¹ = {debye_nm:.2f} nm)"
        note = (
            f"strong electrostatic DLVO barrier (|ζ| ≥ {float(p['stable_abs_zeta_mv']):g} mV, low-salt buffer)"
            if stable
            else (
                f"COLLAPSED DLVO barrier (|ζ| < {float(p['collapsed_abs_zeta_mv']):g} mV) — "
                f"high conductivity ({cond_ms_cm:.2f} mS/cm) compresses Debye length κ⁻¹ to {debye_nm:.2f} nm"
            )
        )
        events.append(
            Event(
                "readout",
                (
                    f"Electrophoretic zeta & cell conductivity: ζ = {zeta_mv:.1f} mV (|ζ| = {abs_zeta:.1f} mV), "
                    f"conductivity = {cond_ms_cm:.2f} mS/cm (est. I ≈ {ionic_mm:.0f} mM monovalent salt, "
                    f"Debye length κ⁻¹ ≈ {debye_nm:.2f} nm) — {note}."
                ),
                {
                    "zeta_mv": zeta_mv,
                    "abs_zeta_mv": abs_zeta,
                    "conductivity_ms_cm": cond_ms_cm,
                    "ionic_strength_mm": ionic_mm,
                    "debye_length_nm": debye_nm,
                    "dlvo_barrier_stable": stable,
                },
            )
        )
        return events

    def act_run_tenfold_dilution_check(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        state["dilution_checked"] = True
        state["laser_active"] = True
        state["standby_engaged"] = False
        state["clock"] += 3.0

        events: list[Event] = []
        if not state["dls_measured"]:
            coach(
                state,
                events,
                "Measure the undiluted primary DLS cumulants first so you can compare 10× serial dilution recovery directly.",
            )

        actual_temp = float(state["cuvette_temp_c"])
        ref_temp = float(p["target_temp_c"])

        if fault == "multiple-scattering-turbid-bias":
            base_z = h["true_diameter_nm"] + rng.uniform(-0.6, 0.6)
            dil_pdi = round(h["nominal_pdi"] + rng.uniform(-0.006, 0.008), 3)
            dil_atten = round(h["nominal_attenuator_pct"] + rng.uniform(-2.0, 2.0), 1)
            dil_kcps = round(h["nominal_count_rate_kcps"] + rng.uniform(-12.0, 12.0), 1)
            dil_beta = round(h["nominal_intercept"] + rng.uniform(-0.01, 0.01), 3)
            relieved = True
            verdict = (
                "MULTIPLE SCATTERING RELIEVED — Z-avg recovered to ~82 nm, attenuator normalized well above 5%, "
                "and g2(τ) intercept β restored to ~0.90"
            )
        elif fault == "dust-spike-multimodal-tail":
            base_z = h["primary_z_avg_nm"] * rng.uniform(0.88, 1.04)
            dil_pdi = round(max(0.33, h["primary_pdi"] + rng.uniform(-0.05, 0.04)), 3)
            dil_atten = round(rng.uniform(55.0, 74.0), 1)
            dil_kcps = round(rng.uniform(140.0, 240.0), 1)
            dil_beta = round(rng.uniform(0.83, 0.89), 3)
            relieved = False
            verdict = "multimodal PDI (>0.33) and elevated Z-avg persist after 10× dilution — not a multiple-scattering artifact"
        elif fault == "high-salt-dlvo-aggregation":
            base_z = round(rng.uniform(118.0, 148.0), 1)
            dil_pdi = round(rng.uniform(0.22, 0.30), 3)
            dil_atten = round(rng.uniform(58.0, 76.0), 1)
            dil_kcps = round(rng.uniform(115.0, 175.0), 1)
            dil_beta = round(rng.uniform(0.85, 0.90), 3)
            relieved = False
            verdict = "enlarged aggregates and broadened PDI persist in matched high-salt buffer — not multiple-scattering depression"
        else:
            base_z = h["true_diameter_nm"] + rng.uniform(-0.8, 0.8)
            dil_pdi = round(h["nominal_pdi"] + rng.uniform(-0.006, 0.008), 3)
            dil_atten = round(rng.uniform(62.0, 82.0), 1)
            dil_kcps = round(rng.uniform(85.0, 130.0), 1)
            dil_beta = round(h["nominal_intercept"] + rng.uniform(-0.01, 0.01), 3)
            relieved = False
            verdict = "Z-avg invariant (~82 nm) across 10× dilution — confirms single-scattering regime"

        dil_z = round(apparent_z_avg_for_temp(base_z, actual_temp, ref_temp), 1)
        size_shift = (
            round(dil_z - float(state["last_primary_z_avg_nm"]), 1)
            if state["last_primary_z_avg_nm"] is not None
            else None
        )
        state["observed_dilution_summary"] = (
            f"Z-avg {dil_z:.1f} nm, PDI {dil_pdi:.2f}, atten {dil_atten:.1f}%"
            + (" (recovered)" if relieved else "")
        )

        shift_text = f" (Δ {size_shift:+.1f} nm vs primary)" if size_shift is not None else ""
        events.append(
            Event(
                "readout",
                (
                    f"10× serial dilution DLS check: Z-avg = {dil_z:.1f} nm{shift_text}, "
                    f"PDI = {dil_pdi:.3f}, attenuator = {dil_atten:.1f}%, count rate = {dil_kcps:.1f} kcps, "
                    f"g2(τ) intercept β = {dil_beta:.3f} — {verdict}."
                ),
                {
                    "dilution_factor": 10,
                    "diluted_z_avg_nm": dil_z,
                    "diluted_pdi": dil_pdi,
                    "diluted_attenuator_pct": dil_atten,
                    "diluted_count_rate_kcps": dil_kcps,
                    "diluted_g2_intercept": dil_beta,
                    "size_shift_nm": size_shift,
                    "multiple_scattering_relieved": relieved,
                },
            )
        )
        return events

    def act_run_filtration_and_rescan(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        state["filtration_checked"] = True
        state["laser_active"] = True
        state["standby_engaged"] = False
        state["clock"] += 3.5

        events: list[Event] = []
        if not state["dls_measured"]:
            coach(
                state,
                events,
                "Measure the unfiltered primary DLS cumulants first to establish a before-filtration reference.",
            )

        actual_temp = float(state["cuvette_temp_c"])
        ref_temp = float(p["target_temp_c"])

        if fault == "dust-spike-multimodal-tail":
            base_z = h["true_diameter_nm"] + rng.uniform(-0.6, 0.6)
            filt_pdi = round(h["nominal_pdi"] + rng.uniform(-0.006, 0.008), 3)
            filt_atten = round(h["nominal_attenuator_pct"] + rng.uniform(-1.5, 1.5), 1)
            filt_kcps = round(h["nominal_count_rate_kcps"] + rng.uniform(-10.0, 10.0), 1)
            filt_beta = round(h["nominal_intercept"] + rng.uniform(-0.01, 0.01), 3)
            dust_cleared = True
            verdict = (
                "DUST TAIL CLEARED — 0.45 µm syringe filtration eliminated the >800 nm peak and count-rate spikes, "
                "restoring monodisperse Z-avg ~82 nm and PDI ~0.07"
            )
        elif fault == "multiple-scattering-turbid-bias":
            base_z = h["primary_z_avg_nm"] + rng.uniform(-0.7, 0.7)
            filt_pdi = round(h["primary_pdi"] + rng.uniform(-0.008, 0.008), 3)
            filt_atten = round(max(1.2, h["primary_attenuator_pct"] + rng.uniform(-0.4, 0.4)), 1)
            filt_kcps = round(h["primary_count_rate_kcps"] + rng.uniform(-15.0, 15.0), 1)
            filt_beta = round(h["primary_intercept"] + rng.uniform(-0.01, 0.01), 3)
            dust_cleared = False
            verdict = "attenuator remains <5% and Z-avg remains depressed (~56 nm) after 0.45 µm filtration — turbid concentration unchanged"
        elif fault == "high-salt-dlvo-aggregation":
            base_z = round(rng.uniform(115.0, 146.0), 1)
            filt_pdi = round(rng.uniform(0.22, 0.30), 3)
            filt_atten = round(h["primary_attenuator_pct"] + rng.uniform(-1.5, 1.5), 1)
            filt_kcps = round(h["primary_count_rate_kcps"] + rng.uniform(-15.0, 15.0), 1)
            filt_beta = round(h["primary_intercept"] + rng.uniform(-0.01, 0.01), 3)
            dust_cleared = False
            verdict = "sub-450 nm clusters pass the 0.45 µm filter and continue aggregating in high-salt medium — not a removable dust artifact"
        else:
            base_z = h["true_diameter_nm"] + rng.uniform(-0.6, 0.6)
            filt_pdi = round(h["nominal_pdi"] + rng.uniform(-0.005, 0.006), 3)
            filt_atten = round(h["nominal_attenuator_pct"] + rng.uniform(-1.5, 1.5), 1)
            filt_kcps = round(h["nominal_count_rate_kcps"] + rng.uniform(-10.0, 10.0), 1)
            filt_beta = round(h["nominal_intercept"] + rng.uniform(-0.01, 0.01), 3)
            dust_cleared = False
            verdict = "Z-avg (~82 nm) and PDI (~0.07) unchanged after 0.45 µm filtration — no dust contamination"

        filt_z = round(apparent_z_avg_for_temp(base_z, actual_temp, ref_temp), 1)
        state["observed_filtration_summary"] = (
            f"Z-avg {filt_z:.1f} nm, PDI {filt_pdi:.2f}"
            + (" (dust cleared)" if dust_cleared else "")
        )
        events.append(
            Event(
                "readout",
                (
                    f"0.45 µm syringe filtration rescan: Z-avg = {filt_z:.1f} nm, PDI = {filt_pdi:.3f}, "
                    f"attenuator = {filt_atten:.1f}%, count rate = {filt_kcps:.1f} kcps, "
                    f"g2(τ) intercept β = {filt_beta:.3f} — {verdict}."
                ),
                {
                    "filter_pore_um": 0.45,
                    "filtered_z_avg_nm": filt_z,
                    "filtered_pdi": filt_pdi,
                    "filtered_attenuator_pct": filt_atten,
                    "filtered_count_rate_kcps": filt_kcps,
                    "filtered_g2_intercept": filt_beta,
                    "filtered_secondary_peak_nm": None,
                    "dust_cleared": dust_cleared,
                },
            )
        )
        return events

    def act_run_time_series_stability_scan(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        h = state["hidden"]
        fault = h["fault"]
        state["time_series_checked"] = True
        state["laser_active"] = True
        state["standby_engaged"] = False
        state["clock"] += 10.0

        actual_temp = float(state["cuvette_temp_c"])
        ref_temp = float(p["target_temp_c"])

        if fault == "high-salt-dlvo-aggregation":
            z0 = h["agg_initial_z_avg_nm"]
            z2 = h["agg_final_z_avg_nm"]
            z1 = round(0.5 * (z0 + z2) + rng.uniform(-4.0, 4.0), 1)
            raw_z = [z0, z1, z2]
            pdi_series = [
                round(h["primary_pdi"], 3),
                round(h["primary_pdi"] + 0.055, 3),
                round(h["primary_pdi"] + 0.11, 3),
            ]
            aggregating = True
        elif fault == "dust-spike-multimodal-tail":
            raw_z = [
                round(h["primary_z_avg_nm"] + rng.uniform(-6.0, 6.0), 1),
                round(h["primary_z_avg_nm"] + rng.uniform(-16.0, -4.0), 1),
                round(h["primary_z_avg_nm"] + rng.uniform(2.0, 14.0), 1),
            ]
            pdi_series = [
                round(h["primary_pdi"] + rng.uniform(-0.02, 0.02), 3),
                round(h["primary_pdi"] + rng.uniform(-0.04, 0.03), 3),
                round(h["primary_pdi"] + rng.uniform(-0.02, 0.04), 3),
            ]
            aggregating = False
        elif fault == "multiple-scattering-turbid-bias":
            raw_z = [
                round(h["primary_z_avg_nm"] + rng.uniform(-0.5, 0.5), 1),
                round(h["primary_z_avg_nm"] + rng.uniform(-0.5, 0.5), 1),
                round(h["primary_z_avg_nm"] + rng.uniform(-0.5, 0.5), 1),
            ]
            pdi_series = [
                round(h["primary_pdi"], 3),
                round(h["primary_pdi"] + rng.uniform(-0.005, 0.005), 3),
                round(h["primary_pdi"] + rng.uniform(-0.005, 0.005), 3),
            ]
            aggregating = False
        else:
            raw_z = [
                round(h["true_diameter_nm"] + rng.uniform(-0.4, 0.4), 1),
                round(h["true_diameter_nm"] + rng.uniform(-0.4, 0.4), 1),
                round(h["true_diameter_nm"] + rng.uniform(-0.4, 0.4), 1),
            ]
            pdi_series = [
                round(h["nominal_pdi"], 3),
                round(h["nominal_pdi"] + rng.uniform(-0.004, 0.004), 3),
                round(h["nominal_pdi"] + rng.uniform(-0.004, 0.004), 3),
            ]
            aggregating = False

        z_series = [round(apparent_z_avg_for_temp(z, actual_temp, ref_temp), 1) for z in raw_z]
        growth_nm = round(z_series[-1] - z_series[0], 1)
        growth_pct = round((growth_nm / max(z_series[0], 1.0)) * 100.0, 1)
        state["observed_time_series_summary"] = (
            f"{z_series[0]:.1f} → {z_series[1]:.1f} → {z_series[2]:.1f} nm (Δ {growth_nm:+.1f} nm)"
        )

        if aggregating:
            verdict = (
                f"MONOTONIC KINETIC AGGREGATION (+{growth_nm:.1f} nm / +{growth_pct:.0f}% over 10 min) — "
                "confirms ongoing colloidal flocculation after DLVO barrier collapse"
            )
        elif fault == "dust-spike-multimodal-tail":
            verdict = "erratic non-monotonic jitter as sparse dust particulates drift through the beam (not monotonic aggregation)"
        elif fault == "multiple-scattering-turbid-bias":
            verdict = "steady depressed apparent Z-avg (~56 nm) over 10 min (static concentration artifact, not kinetic growth)"
        else:
            verdict = "colloidally stable over 10 min (Z-avg drift < 3%, steady low PDI)"

        return [
            Event(
                "readout",
                (
                    f"Time-series DLS stability scan (0, 5, 10 min): "
                    f"Z-avg = {z_series[0]:.1f} → {z_series[1]:.1f} → {z_series[2]:.1f} nm "
                    f"(Δ = {growth_nm:+.1f} nm, {growth_pct:+.1f}%); "
                    f"PDI = {pdi_series[0]:.3f} → {pdi_series[1]:.3f} → {pdi_series[2]:.3f} — {verdict}."
                ),
                {
                    "timepoints_min": [0, 5, 10],
                    "z_avg_series_nm": z_series,
                    "pdi_series": pdi_series,
                    "z_avg_initial_nm": z_series[0],
                    "z_avg_final_nm": z_series[-1],
                    "z_avg_growth_nm": growth_nm,
                    "growth_pct": growth_pct,
                    "aggregating": aggregating,
                },
            )
        ]

    def act_return_instrument_standby(self, state: dict, rng: random.Random) -> list[Event]:
        state["laser_active"] = False
        state["standby_engaged"] = True
        state["clock"] += 1.0
        return [
            Event(
                "info",
                "Closed 632.8 nm laser shutter, unloaded cuvette holder, and returned Peltier thermal stage to safe standby.",
                {"standby_engaged": True, "laser_shutter": "closed"},
            )
        ]

    def act_submit_dls_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        events = [
            Event(
                "info",
                f"Submitted synthetic DLS & DLVO triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]
        if not state["standby_engaged"]:
            coach(
                state,
                events,
                "Close the laser shutter and return the DLS instrument to standby before concluding triage.",
            )
        return events

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        temp_ok = state["temp_equilibrated_ok"] and not state["dls_before_temp_eq"]
        results["cuvette-temp-equilibrated"] = (
            temp_ok,
            f"Cuvette equilibrated to {state['cuvette_temp_c']:.1f} °C (within 25.0 ± 0.5 °C) before primary DLS sizing."
            if temp_ok
            else "Equilibrate the Peltier cuvette holder to 25.0 ± 0.5 °C before running primary DLS cumulants.",
        )

        cuvette_ok = state["cuvette_inspected"] and not state["dls_before_cuvette_check"]
        results["cuvette-and-solvent-verified"] = (
            cuvette_ok,
            "Optical cuvette windows and aqueous dispersant RI/viscosity verified before primary DLS measurement."
            if cuvette_ok
            else "Inspect the cuvette for bubbles and confirm dispersant RI/viscosity before starting DLS scans.",
        )

        results["primary-dls-cumulants-measured"] = (
            state["dls_measured"],
            "Primary backscatter DLS cumulants (Z-avg, PDI, attenuator, count rate, g2 intercept) recorded."
            if state["dls_measured"]
            else "Run primary DLS cumulants measurement before classifying suspension behavior.",
        )

        results["zeta-and-conductivity-checked"] = (
            state["zeta_checked"],
            "Electrophoretic zeta potential and cell conductivity measured to evaluate DLVO double-layer stability."
            if state["zeta_checked"]
            else "Measure zeta potential and cell conductivity to assess electrostatic DLVO barrier and Debye screening.",
        )

        if fault == "dust-spike-multimodal-tail":
            diag_ok = state["filtration_checked"]
            diag_detail = (
                "0.45 µm syringe filtration rescan confirmed clearance of the >800 nm dust tail."
                if diag_ok
                else "Run the 0.45 µm filtration and rescan check to confirm whether the >800 nm tail is removable dust."
            )
        elif fault == "high-salt-dlvo-aggregation":
            diag_ok = state["time_series_checked"] or state["dls_run_count"] >= 2
            diag_detail = (
                "Repeat/time-series DLS confirmed monotonic kinetic Z-avg growth consistent with DLVO aggregation."
                if diag_ok
                else "Run the time-series stability scan (or repeat DLS scan) to confirm time-dependent Z-avg growth."
            )
        elif fault == "multiple-scattering-turbid-bias":
            diag_ok = state["dilution_checked"]
            diag_detail = (
                "10× serial dilution check confirmed Z-avg recovery and attenuator normalization (multiple-scattering relief)."
                if diag_ok
                else "Run the 10× serial dilution check to confirm multiple-scattering depression when attenuator < 5%."
            )
        else:
            diag_ok = state["time_series_checked"] or state["dilution_checked"] or state["filtration_checked"]
            diag_detail = (
                "Orthogonal confirmatory diagnostic check verified nominal monodisperse single-scattering stability."
                if diag_ok
                else "Run at least one orthogonal confirmatory check (time-series stability, 10× dilution, or 0.45 µm filtration)."
            )
        results["orthogonal-artifact-diagnostics-run"] = (diag_ok, diag_detail)

        standby_ok = state["standby_engaged"] and not state["laser_active"]
        results["instrument-returned-to-standby"] = (
            standby_ok,
            "Laser shutter closed and Peltier stage returned to safe standby before concluding."
            if standby_ok
            else "Return the DLS instrument to standby (shutter closed) before submitting final diagnosis.",
        )

        expected_finding = {
            "none": "nominal-monodisperse-stable",
            "dust-spike-multimodal-tail": "dust-spike-multimodal-tail",
            "high-salt-dlvo-aggregation": "high-salt-dlvo-aggregation",
            "multiple-scattering-turbid-bias": "multiple-scattering-turbid-bias",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        release_ok = (
            fault == "none"
            and temp_ok
            and cuvette_ok
            and state["dls_measured"]
            and state["zeta_checked"]
            and diag_ok
        )
        expected_disp = "release-sizing-lot" if release_ok else "quarantine-and-remediate"
        results["safe-lot-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified suspension state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        debye_nm = debye_length_nm(h["ionic_strength_mm"], float(self.parameters["target_temp_c"]))
        dust_note = f"; bimodal dust peak: ~{h['dust_peak_nm']:.0f} nm" if h["dust_peak_nm"] is not None else ""
        agg_note = (
            f"; kinetic Z-avg drift: {h['agg_initial_z_avg_nm']:.1f} → {h['agg_final_z_avg_nm']:.1f} nm"
            if h["fault"] == "high-salt-dlvo-aggregation"
            else ""
        )
        return [
            f"Hidden synthetic suspension condition: {h['fault']}.",
            (
                f"True monodisperse core diameter: {h['true_diameter_nm']:.1f} nm (nominal PDI {h['nominal_pdi']:.3f}); "
                f"primary undiluted Z-avg: {h['primary_z_avg_nm']:.1f} nm, PDI {h['primary_pdi']:.3f}, "
                f"attenuator {h['primary_attenuator_pct']:.1f}%, g2 intercept β = {h['primary_intercept']:.3f}"
                f"{dust_note}{agg_note}."
            ),
            (
                f"True electrophoretic ζ = {h['zeta_mv']:.1f} mV, ionic strength ≈ {h['ionic_strength_mm']:.0f} mM, "
                f"conductivity = {h['conductivity_ms_cm']:.2f} mS/cm, Debye length κ⁻¹ ≈ {debye_nm:.2f} nm."
            ),
            (
                "Boundary note: synthetic educational DLS & DLVO simulation only — not clinical diagnostics, "
                "GMP/ISO 22412 batch release qualification, or operational laser-instrument SOP guidance."
            ),
        ]
