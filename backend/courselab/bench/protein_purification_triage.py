"""Synthetic recombinant-protein purification, SEC polishing & SDS-PAGE triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "low-lysis-inclusion-body-loss",
    "imac-imidazole-carryover",
    "sec-column-overload-aggregation",
    "sds-page-incomplete-reduction",
)

EXPECTED_FINDING = {fault: fault for fault in FAULTS}

EXPECTED_CORRECTIVE_ACTION = {
    "low-lysis-inclusion-body-loss": (
        "optimize-lysis-and-solubilize-inclusion-bodies-before-imac"
    ),
    "imac-imidazole-carryover": (
        "buffer-exchange-to-remove-imidazole-before-sec-and-recheck-purity"
    ),
    "sec-column-overload-aggregation": (
        "reduce-sec-load-and-recondition-column-before-repolishing"
    ),
    "sds-page-incomplete-reduction": (
        "prepare-fresh-reducing-sample-buffer-and-boil-before-sds-page"
    ),
}

CHROMATOGRAM_POINTS = 24
SDS_BANDS = 6


class ProteinPurificationTriageModel(ProtocolModel):
    protocol_id = "recombinant-protein-purification-and-sds-page-purity-triage"
    latest_only_readout_fields = {
        "run_sec_polish": "chromatogram_points",
        "run_sds_page_and_densitometry": "band_rows",
    }
    expensive_action_limits = {
        "run_sec_polish": 25,
        "run_sds_page_and_densitometry": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "purification-biosafety-and-scope-verified",
            "lysate-clarification-and-yield-measured",
            "imac-elution-within-window",
            "sec-load-and-resolution-audited",
            "a280-and-bradford-quantified",
            "sds-page-purity-and-reduction-assessed",
            "buffer-exchange-and-endotoxin-checked",
            "columns-flushed-and-parked-safe",
            "protein-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        lysis_base_pct = round(rng.uniform(90.0, 96.0), 1)
        soluble_yield_base = round(rng.uniform(7.5, 10.5), 2)
        pellet_target_base_pct = round(rng.uniform(3.0, 8.0), 1)

        imac_purity_base_pct = round(rng.uniform(92.0, 97.0), 1)
        carryover_base_mm = round(rng.uniform(4.0, 12.0), 1)
        eluate_volume_base_ml = round(rng.uniform(1.8, 2.6), 2)

        sec_resolution_base = round(rng.uniform(1.8, 2.4), 2)
        sec_pressure_base_bar = round(rng.uniform(1.8, 2.6), 2)
        aggregate_base_pct = round(rng.uniform(0.6, 1.8), 2)
        monomer_base_pct = round(rng.uniform(96.0, 98.5), 1)

        a280_base = round(rng.uniform(0.8, 1.5), 2)
        bradford_base = round(rng.uniform(0.82, 1.48), 2)
        mass_recovery_base_pct = round(rng.uniform(62.0, 82.0), 1)

        dimer_base_pct = round(rng.uniform(0.5, 1.5), 1)
        sds_monomer_base_pct = round(rng.uniform(96.0, 98.2), 1)

        conductivity_base = round(rng.uniform(2.0, 3.5), 2)
        endotoxin_base = round(rng.uniform(0.02, 0.06), 3)

        if fault == "low-lysis-inclusion-body-loss":
            lysis_base_pct = round(rng.uniform(52.0, 64.0), 1)
            soluble_yield_base = round(rng.uniform(1.4, 2.4), 2)
            pellet_target_base_pct = round(rng.uniform(55.0, 70.0), 1)
        elif fault == "imac-imidazole-carryover":
            imac_purity_base_pct = round(rng.uniform(68.0, 78.0), 1)
            carryover_base_mm = round(rng.uniform(38.0, 58.0), 1)
            aggregate_base_pct = round(rng.uniform(6.0, 10.0), 2)
            sec_resolution_base = round(rng.uniform(1.1, 1.4), 2)
        elif fault == "sec-column-overload-aggregation":
            sec_resolution_base = round(rng.uniform(0.55, 0.85), 2)
            sec_pressure_base_bar = round(rng.uniform(6.2, 8.4), 2)
            aggregate_base_pct = round(rng.uniform(14.0, 22.0), 2)
            monomer_base_pct = round(rng.uniform(72.0, 84.0), 1)
        elif fault == "sds-page-incomplete-reduction":
            dimer_base_pct = round(rng.uniform(22.0, 34.0), 1)
            sds_monomer_base_pct = round(rng.uniform(62.0, 75.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "lysis_base_pct": lysis_base_pct,
                "soluble_yield_base": soluble_yield_base,
                "pellet_target_base_pct": pellet_target_base_pct,
                "imac_purity_base_pct": imac_purity_base_pct,
                "carryover_base_mm": carryover_base_mm,
                "eluate_volume_base_ml": eluate_volume_base_ml,
                "sec_resolution_base": sec_resolution_base,
                "sec_pressure_base_bar": sec_pressure_base_bar,
                "aggregate_base_pct": aggregate_base_pct,
                "monomer_base_pct": monomer_base_pct,
                "a280_base": a280_base,
                "bradford_base": bradford_base,
                "mass_recovery_base_pct": mass_recovery_base_pct,
                "dimer_base_pct": dimer_base_pct,
                "sds_monomer_base_pct": sds_monomer_base_pct,
                "conductivity_base": conductivity_base,
                "endotoxin_base": endotoxin_base,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "lysate_done": False,
            "lysate_data": None,
            "imac_done": False,
            "imac_data": None,
            "sec_done": False,
            "sec_data": None,
            "quant_done": False,
            "quant_data": None,
            "sds_done": False,
            "sds_data": None,
            "buffer_done": False,
            "buffer_data": None,
            "report": None,
        }

    # Internal helpers ---------------------------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify BSL-1 containment, non-hazardous synthetic lysate, column pressure limits, and non-operational scope before running purification diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Chromatography columns are flushed and the bench is parked in safe standby; re-verify safety and scope before resuming diagnostics"
            )

    def _build_sec_chromatogram(
        self,
        resolution: float,
        monomer_purity_pct: float,
        aggregate_pct: float,
    ) -> list[dict[str, float]]:
        """Generate 24 deterministic SEC elution samples with monomer and aggregate peaks."""
        aggregate_center = 7.2 if resolution < 1.5 else 5.8
        monomer_center = 13.4 if resolution < 1.5 else 15.2
        sigma = max(1.5, 2.8 - 0.35 * max(0.0, resolution))
        points: list[dict[str, float]] = []
        for idx in range(CHROMATOGRAM_POINTS):
            elution_ml = round(2.0 + idx * 4.0, 1)
            aggregate_peak = math.exp(-0.5 * ((idx - aggregate_center) / sigma) ** 2)
            monomer_peak = math.exp(-0.5 * ((idx - monomer_center) / (sigma + 0.4)) ** 2)
            overflow = 1.0 if resolution < 1.2 else 0.45
            aggregate_mau = round(max(0.0, 420.0 * aggregate_peak * (overflow + aggregate_pct / 8.0)), 1)
            monomer_mau = round(max(0.0, 980.0 * monomer_peak * (monomer_purity_pct / 100.0)), 1)
            points.append(
                {
                    "elution_ml": elution_ml,
                    "aggregate_mau": aggregate_mau,
                    "monomer_mau": monomer_mau,
                    "a280_mau": round(aggregate_mau + monomer_mau, 1),
                }
            )
        return points

    def _build_sds_bands(
        self,
        monomer_purity_pct: float,
        dimer_pct: float,
        aggregate_pct: float,
    ) -> list[dict[str, float | str]]:
        """Generate six densitometry bands for a synthetic reducing/non-reducing gel."""
        host = round(max(0.2, 100.0 - monomer_purity_pct - dimer_pct), 1)
        bands = [
            ("Aggregate", 148.0, min(12.0, aggregate_pct)),
            ("Dimer", 86.0, dimer_pct),
            ("Target monomer", 43.0, monomer_purity_pct),
            ("Host protein A", 31.0, round(host * 0.55, 1)),
            ("Host protein B", 24.0, round(host * 0.45, 1)),
            ("Lysozyme front", 14.0, round(max(0.1, host * 0.12), 1)),
        ]
        return [
            {"band": label, "relative_mw_kda": mw, "density_pct": round(value, 1)}
            for label, mw, value in bands[:SDS_BANDS]
        ]

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        lysis_min = float(p["lysis_efficiency_min_pct"])
        yield_min = float(p["soluble_yield_min_mg_per_l"])
        pellet_max = float(p["pellet_target_max_pct"])
        imid_min = float(p["imac_imidazole_min_mm"])
        imid_max = float(p["imac_imidazole_max_mm"])
        carry_max = float(p["imidazole_carryover_max_mm"])
        load_min = float(p["sec_load_min_pct"])
        load_max = float(p["sec_load_max_pct"])
        res_min = float(p["sec_resolution_min"])
        pres_max = float(p["sec_pressure_max_bar"])
        mono_min = float(p["monomer_purity_min_pct"])
        agg_max = float(p["aggregate_limit_pct"])
        dtt_min = float(p["dtt_min_mm"])
        dtt_max = float(p["dtt_max_mm"])
        sds_min = float(p["sds_purity_min_pct"])
        dimer_max = float(p["dimer_limit_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (columns flushed, system depressurized, bench standby)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (BSL-1 benign lysate, column pressure limits, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (BSL-1 containment, column limits & non-operational scope pending)"

        if state["lysate_data"]:
            ly = state["lysate_data"]
            ly_flag = "LYSIS / YIELD ALERT" if ly["lysate_alert"] else "PASS"
            lysate_str = (
                f"lysis = {ly['lysis_efficiency_pct']:.1f}% (≥ {lysis_min:.0f}%), "
                f"yield = {ly['soluble_yield_mg_per_l']:.2f} mg/L (≥ {yield_min:.1f}), "
                f"pellet = {ly['pellet_target_pct']:.1f}% (≤ {pellet_max:.0f}%, {ly_flag})"
            )
        else:
            lysate_str = "not measured"

        if state["imac_data"]:
            im = state["imac_data"]
            im_flag = "IMIDAZOLE CARRYOVER / PURITY ALERT" if im["imac_alert"] else "PASS"
            imac_str = (
                f"elution {im['imidazole_elution_mm']:.0f} mM ({imid_min:.0f}–{imid_max:.0f}), "
                f"purity = {im['eluate_purity_pct']:.1f}% (≥ 90%), "
                f"carryover = {im['imidazole_carryover_mm']:.1f} mM (≤ {carry_max:.0f}, {im_flag})"
            )
        else:
            imac_str = "not run"

        if state["sec_data"]:
            se = state["sec_data"]
            se_flag = "SEC OVERLOAD / AGGREGATION ALERT" if se["sec_alert"] else "PASS"
            sec_str = (
                f"load {se['load_volume_pct']:.1f}% CV ({load_min:.0f}–{load_max:.0f}), "
                f"Rs = {se['resolution']:.2f} (≥ {res_min:.1f}), "
                f"{se['pressure_bar']:.2f} bar (≤ {pres_max:.1f}), "
                f"aggregate = {se['aggregate_pct']:.2f}% (≤ {agg_max:.1f}), "
                f"monomer = {se['monomer_purity_pct']:.1f}% (≥ {mono_min:.0f}, {se_flag})"
            )
        else:
            sec_str = "not polished"

        if state["quant_data"]:
            q = state["quant_data"]
            quant_str = (
                f"A280 = {q['a280_mg_ml']:.2f} mg/mL, Bradford = {q['bradford_mg_ml']:.2f} mg/mL, "
                f"mass recovery = {q['mass_recovery_pct']:.1f}%"
            )
        else:
            quant_str = "not quantified"

        if state["sds_data"]:
            sd = state["sds_data"]
            sd_flag = "SDS-PAGE PURITY / REDUCTION ALERT" if sd["sds_alert"] else "PASS"
            sds_str = (
                f"{sd['acrylamide_pct']:.0f}% gel, DTT {sd['dtt_mm']:.0f} mM "
                f"({dtt_min:.0f}–{dtt_max:.0f}), monomer = {sd['monomer_purity_pct']:.1f}% "
                f"(≥ {sds_min:.0f}), dimer = {sd['dimer_pct']:.1f}% (≤ {dimer_max:.1f}, {sd_flag})"
            )
        else:
            sds_str = "not assessed"

        if state["buffer_data"]:
            bf = state["buffer_data"]
            bf_flag = "BUFFER / ENDOTOXIN ALERT" if not bf["buffer_pass"] else "PASS"
            buffer_str = (
                f"conductivity = {bf['conductivity_ms_cm']:.2f} mS/cm (≤ 5.0), "
                f"endotoxin = {bf['endotoxin_eu_ml']:.3f} EU/mL (≤ 0.10, {bf_flag})"
            )
        else:
            buffer_str = "not verified"

        panels = [
            {
                "title": "Synthetic recombinant-protein purification bench",
                "rows": [
                    ["BSL-1 containment & scope", scope_str],
                    ["Lysate lysis, yield & pellet", lysate_str],
                    ["IMAC elution & carryover", imac_str],
                    ["SEC load, resolution & aggregate", sec_str],
                    ["A280 & Bradford quantification", quant_str],
                    ["SDS-PAGE purity & reduction", sds_str],
                    ["Buffer exchange & endotoxin", buffer_str],
                ],
            }
        ]
        if state["sec_data"] or state["sds_data"]:
            rows = []
            if state["sec_data"]:
                se = state["sec_data"]
                rows.append(
                    [
                        f"SEC Rs (≥ {res_min:.1f}) & aggregate (≤ {agg_max:.1f}%)",
                        f"{se['resolution']:.2f} · {se['aggregate_pct']:.2f}%",
                    ]
                )
            if state["sds_data"]:
                sd = state["sds_data"]
                rows.append(
                    [
                        f"SDS monomer (≥ {sds_min:.0f}%) & dimer (≤ {dimer_max:.1f}%)",
                        f"{sd['monomer_purity_pct']:.1f}% · {sd['dimer_pct']:.1f}%",
                    ]
                )
            panels.append({"title": "Latest purification telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_purification_biosafety_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Verified BSL-1 containment, non-hazardous synthetic E. coli lysate, chromatography column pressure limits, and non-operational educational scope "
                "(strictly a synthetic downstream-processing model — NOT cGMP purification, clinical manufacturing, or release testing).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_measure_lysate_clarification_and_yield(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        lysis_min = float(p["lysis_efficiency_min_pct"])
        yield_min = float(p["soluble_yield_min_mg_per_l"])
        pellet_max = float(p["pellet_target_max_pct"])

        lysis_efficiency_pct = round(max(20.0, h["lysis_base_pct"] + rng.uniform(-1.2, 1.2)), 1)
        soluble_yield_mg_per_l = round(max(0.2, h["soluble_yield_base"] + rng.uniform(-0.18, 0.18)), 2)
        pellet_target_pct = round(max(0.5, min(92.0, h["pellet_target_base_pct"] + rng.uniform(-1.0, 1.0))), 1)
        lysate_alert = (
            lysis_efficiency_pct < lysis_min
            or soluble_yield_mg_per_l < yield_min
            or pellet_target_pct > pellet_max
        )

        state["lysate_done"] = True
        state["lysate_data"] = {
            "lysis_efficiency_pct": lysis_efficiency_pct,
            "lysis_efficiency_min_pct": lysis_min,
            "soluble_yield_mg_per_l": soluble_yield_mg_per_l,
            "soluble_yield_min_mg_per_l": yield_min,
            "pellet_target_pct": pellet_target_pct,
            "pellet_target_max_pct": pellet_max,
            "lysate_alert": lysate_alert,
            "lysate_pass": not lysate_alert,
        }
        state["clock"] += 1.5

        status = (
            f"LYSIS / INCLUSION-BODY ALERT (lysis {lysis_efficiency_pct:.1f}% < {lysis_min:.0f}%, yield {soluble_yield_mg_per_l:.2f} mg/L < {yield_min:.1f}, pellet {pellet_target_pct:.1f}% > {pellet_max:.0f}%)"
            if lysate_alert
            else f"PASS (lysis ≥ {lysis_min:.0f}%, yield ≥ {yield_min:.1f} mg/L, pellet ≤ {pellet_max:.0f}%)"
        )
        events = [
            Event(
                "readout",
                f"Clarified-lysate yield: lysis efficiency = {lysis_efficiency_pct:.1f}%, "
                f"soluble target = {soluble_yield_mg_per_l:.2f} mg/L, pellet target = {pellet_target_pct:.1f}% — {status}.",
                dict(state["lysate_data"]),
            )
        ]
        if lysate_alert:
            coach(
                state,
                events,
                f"Low lysis ({lysis_efficiency_pct:.1f}%) and high pellet target ({pellet_target_pct:.1f}%) show the target was left in inclusion bodies — optimize lysis and solubilization before capture.",
            )
        return events

    def act_run_imac_bind_wash_elution(
        self, state: dict, rng: random.Random, imidazole_elution_mm: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["lysate_done"]:
            raise ActionRejected(
                "Measure clarified-lysate lysis efficiency and yield before running IMAC capture"
            )
        h = state["hidden"]
        p = self.parameters
        imid_min = float(p["imac_imidazole_min_mm"])
        imid_max = float(p["imac_imidazole_max_mm"])
        purity_min = float(p["imac_purity_min_pct"])
        carry_max = float(p["imidazole_carryover_max_mm"])

        under_elution = imidazole_elution_mm < imid_min
        over_elution = imidazole_elution_mm > imid_max
        elution_valid = not under_elution and not over_elution

        purity_val = h["imac_purity_base_pct"]
        carry_val = h["carryover_base_mm"]
        if over_elution and h["fault"] != "imac-imidazole-carryover":
            excess = imidazole_elution_mm - imid_max
            carry_val = min(160.0, carry_val + 0.55 * excess)
            purity_val = max(45.0, purity_val - 0.12 * excess)
        elif under_elution and h["fault"] != "imac-imidazole-carryover":
            deficit = imid_min - imidazole_elution_mm
            purity_val = max(40.0, purity_val - 0.18 * deficit)

        eluate_purity_pct = round(max(30.0, min(99.5, purity_val + rng.uniform(-0.8, 0.8))), 1)
        imidazole_carryover_mm = round(max(0.5, min(180.0, carry_val + rng.uniform(-1.2, 1.2))), 1)
        eluate_volume_ml = round(max(0.5, h["eluate_volume_base_ml"] + rng.uniform(-0.12, 0.12)), 2)
        imac_alert = eluate_purity_pct < purity_min or imidazole_carryover_mm > carry_max

        state["imac_done"] = True
        state["imac_data"] = {
            "imidazole_elution_mm": round(imidazole_elution_mm, 0),
            "eluate_purity_pct": eluate_purity_pct,
            "imac_purity_min_pct": purity_min,
            "imidazole_carryover_mm": imidazole_carryover_mm,
            "imidazole_carryover_max_mm": carry_max,
            "eluate_volume_ml": eluate_volume_ml,
            "under_elution": under_elution,
            "over_elution": over_elution,
            "elution_valid": elution_valid,
            "imac_alert": imac_alert,
            "imac_pass": elution_valid and not imac_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_elution:
            notes.append(
                f"UNDER-ELUTION ({imidazole_elution_mm:.0f} mM < {imid_min:.0f} mM rated floor)"
            )
        elif over_elution:
            notes.append(
                f"OVER-ELUTION ({imidazole_elution_mm:.0f} mM > {imid_max:.0f} mM rated ceiling)"
            )
        if imac_alert:
            if elution_valid:
                notes.append(
                    f"IMIDAZOLE CARRYOVER / LOW PURITY (purity = {eluate_purity_pct:.1f}% < {purity_min:.0f}%, carryover = {imidazole_carryover_mm:.1f} mM > {carry_max:.0f} mM!)"
                )
            else:
                notes.append(
                    f"APPARENT IMAC SHIFT (purity = {eluate_purity_pct:.1f}%, carryover = {imidazole_carryover_mm:.1f} mM due to out-of-window elution)"
                )
        if not notes:
            notes.append(f"PASS (purity ≥ {purity_min:.0f}%, carryover ≤ {carry_max:.0f} mM)")

        events = [
            Event(
                "readout",
                f"IMAC capture @ {imidazole_elution_mm:.0f} mM imidazole: eluate purity = {eluate_purity_pct:.1f}%, "
                f"carryover = {imidazole_carryover_mm:.1f} mM, volume = {eluate_volume_ml:.2f} mL — {'; '.join(notes)}.",
                dict(state["imac_data"]),
            )
        ]
        if not elution_valid:
            coach(
                state,
                events,
                f"Elute inside the rated {imid_min:.0f}–{imid_max:.0f} mM imidazole band (e.g. 300 mM) so operator elution strength does not mimic carryover or low purity.",
            )
        elif imac_alert:
            coach(
                state,
                events,
                f"At nominal elution, carryover reached {imidazole_carryover_mm:.1f} mM with {eluate_purity_pct:.1f}% purity — imidazole carryover is destabilizing the pool before SEC.",
            )
        return events

    def act_run_sec_polish(
        self, state: dict, rng: random.Random, load_volume_pct: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["imac_done"]:
            raise ActionRejected(
                "Run IMAC bind/wash/elution before polishing the eluate by SEC"
            )
        h = state["hidden"]
        p = self.parameters
        load_min = float(p["sec_load_min_pct"])
        load_max = float(p["sec_load_max_pct"])
        res_min = float(p["sec_resolution_min"])
        pressure_max = float(p["sec_pressure_max_bar"])
        monomer_min = float(p["monomer_purity_min_pct"])
        aggregate_max = float(p["aggregate_limit_pct"])

        under_load = load_volume_pct < load_min
        over_load = load_volume_pct > load_max
        load_valid = not under_load and not over_load

        res_val = h["sec_resolution_base"]
        pressure_val = h["sec_pressure_base_bar"]
        aggregate_val = h["aggregate_base_pct"]
        monomer_val = h["monomer_base_pct"]

        if over_load and h["fault"] != "sec-column-overload-aggregation":
            excess = load_volume_pct - load_max
            res_val = max(0.25, res_val - 0.38 * excess)
            pressure_val = min(14.0, pressure_val + 1.05 * excess)
            aggregate_val = min(48.0, aggregate_val + 1.65 * excess)
            monomer_val = max(30.0, monomer_val - 1.7 * excess)
        elif under_load:
            monomer_val = min(99.0, monomer_val + 0.08 * (load_min - load_volume_pct))

        resolution = round(max(0.2, res_val + rng.uniform(-0.05, 0.05)), 2)
        pressure_bar = round(max(0.2, pressure_val + rng.uniform(-0.08, 0.08)), 2)
        aggregate_pct = round(max(0.0, min(55.0, aggregate_val + rng.uniform(-0.18, 0.18))), 2)
        monomer_purity_pct = round(max(30.0, min(99.5, monomer_val + rng.uniform(-0.25, 0.25))), 1)
        sec_alert = (
            resolution < res_min
            or pressure_bar > pressure_max
            or aggregate_pct > aggregate_max
            or monomer_purity_pct < monomer_min
        )
        chromatogram_points = self._build_sec_chromatogram(
            resolution, monomer_purity_pct, aggregate_pct
        )

        state["sec_done"] = True
        state["sec_data"] = {
            "load_volume_pct": round(load_volume_pct, 1),
            "resolution": resolution,
            "resolution_min": res_min,
            "pressure_bar": pressure_bar,
            "pressure_max_bar": pressure_max,
            "aggregate_pct": aggregate_pct,
            "aggregate_limit_pct": aggregate_max,
            "monomer_purity_pct": monomer_purity_pct,
            "monomer_purity_min_pct": monomer_min,
            "under_load": under_load,
            "over_load": over_load,
            "load_valid": load_valid,
            "sec_alert": sec_alert,
            "sec_pass": load_valid and not sec_alert,
            "chromatogram_points": chromatogram_points,
        }
        state["clock"] += 2.0

        notes = []
        if under_load:
            notes.append(f"UNDER-LOAD ({load_volume_pct:.1f}% < {load_min:.1f}% CV)")
        elif over_load:
            notes.append(f"OVER-LOAD ({load_volume_pct:.1f}% > {load_max:.1f}% CV)")
        if sec_alert:
            if load_valid:
                notes.append(
                    f"SEC AGGREGATION / RESOLUTION ALERT (Rs = {resolution:.2f} < {res_min:.1f}, pressure = {pressure_bar:.2f} bar, aggregate = {aggregate_pct:.2f}% > {aggregate_max:.1f}%, monomer = {monomer_purity_pct:.1f}%)"
                )
            else:
                notes.append(
                    f"APPARENT SEC SHIFT (Rs = {resolution:.2f}, pressure = {pressure_bar:.2f} bar, aggregate = {aggregate_pct:.2f}% due to out-of-window load)"
                )
        if not notes:
            notes.append(
                f"PASS (Rs ≥ {res_min:.1f}, pressure ≤ {pressure_max:.1f} bar, aggregate ≤ {aggregate_max:.1f}%, monomer ≥ {monomer_min:.0f}%)"
            )

        events = [
            Event(
                "readout",
                f"SEC polish @ {load_volume_pct:.1f}% CV load (24-point chromatogram): Rs = {resolution:.2f}, "
                f"pressure = {pressure_bar:.2f} bar, aggregate = {aggregate_pct:.2f}%, monomer = {monomer_purity_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["sec_data"]),
            )
        ]
        if not load_valid:
            coach(
                state,
                events,
                "Load 1–5% of column volume (e.g. 3% CV) so band broadening and pressure do not masquerade as column fouling.",
            )
        elif sec_alert:
            coach(
                state,
                events,
                f"SEC resolution fell to {resolution:.2f} with {aggregate_pct:.2f}% aggregate and {pressure_bar:.2f} bar at nominal load — column overload/aggregation.",
            )
        return events

    def act_quantify_a280_and_bradford(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["sec_done"]:
            raise ActionRejected(
                "Polish the IMAC eluate by SEC before quantifying the pooled protein"
            )
        h = state["hidden"]
        a280_mg_ml = round(max(0.05, h["a280_base"] + rng.uniform(-0.04, 0.04)), 2)
        bradford_mg_ml = round(max(0.05, h["bradford_base"] + rng.uniform(-0.04, 0.04)), 2)
        mass_recovery_pct = round(max(10.0, min(99.0, h["mass_recovery_base_pct"] + rng.uniform(-1.2, 1.2))), 1)

        state["quant_done"] = True
        state["quant_data"] = {
            "a280_mg_ml": a280_mg_ml,
            "bradford_mg_ml": bradford_mg_ml,
            "mass_recovery_pct": mass_recovery_pct,
            "assays_agree": abs(a280_mg_ml - bradford_mg_ml) <= 0.15,
        }
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"Pool quantification: A280 = {a280_mg_ml:.2f} mg/mL, Bradford = {bradford_mg_ml:.2f} mg/mL, "
                f"mass recovery = {mass_recovery_pct:.1f}%.",
                dict(state["quant_data"]),
            )
        ]

    def act_run_sds_page_and_densitometry(
        self,
        state: dict,
        rng: random.Random,
        acrylamide_pct: float,
        dtt_mm: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["quant_done"]:
            raise ActionRejected(
                "Quantify the polished pool before running SDS-PAGE and densitometry"
            )
        h = state["hidden"]
        p = self.parameters
        dtt_min = float(p["dtt_min_mm"])
        dtt_max = float(p["dtt_max_mm"])
        sds_min = float(p["sds_purity_min_pct"])
        dimer_max = float(p["dimer_limit_pct"])

        dtt_valid = dtt_min <= dtt_mm <= dtt_max
        dimer_val = h["dimer_base_pct"]
        monomer_val = h["sds_monomer_base_pct"]
        if not dtt_valid and h["fault"] != "sds-page-incomplete-reduction":
            if dtt_mm < dtt_min:
                deficit = dtt_min - dtt_mm
                dimer_val = min(38.0, dimer_val + 0.35 * deficit)
                monomer_val = max(48.0, monomer_val - 0.32 * deficit)
            else:
                excess = dtt_mm - dtt_max
                dimer_val = min(20.0, dimer_val + 0.08 * excess)
                monomer_val = max(60.0, monomer_val - 0.05 * excess)

        dimer_pct = round(max(0.0, min(52.0, dimer_val + rng.uniform(-0.4, 0.4))), 1)
        aggregate_pct = round(max(0.0, min(18.0, h["aggregate_base_pct"] * 0.45 + rng.uniform(-0.2, 0.2))), 1)
        monomer_purity_pct = round(max(35.0, min(99.2, monomer_val + rng.uniform(-0.5, 0.5))), 1)
        sds_alert = monomer_purity_pct < sds_min or dimer_pct > dimer_max
        band_rows = self._build_sds_bands(monomer_purity_pct, dimer_pct, aggregate_pct)

        state["sds_done"] = True
        state["sds_data"] = {
            "acrylamide_pct": round(acrylamide_pct, 1),
            "dtt_mm": round(dtt_mm, 1),
            "dtt_valid": dtt_valid,
            "monomer_purity_pct": monomer_purity_pct,
            "sds_purity_min_pct": sds_min,
            "dimer_pct": dimer_pct,
            "dimer_limit_pct": dimer_max,
            "aggregate_pct": aggregate_pct,
            "sds_alert": sds_alert,
            "sds_pass": dtt_valid and not sds_alert,
            "band_rows": band_rows,
        }
        state["clock"] += 2.0

        notes = []
        if not dtt_valid:
            notes.append(
                f"DTT OUT OF WINDOW ({dtt_mm:.0f} mM outside {dtt_min:.0f}–{dtt_max:.0f} mM)"
            )
        if sds_alert:
            if dtt_valid:
                notes.append(
                    f"INCOMPLETE REDUCTION / LOW PURITY (monomer = {monomer_purity_pct:.1f}% < {sds_min:.0f}%, dimer = {dimer_pct:.1f}% > {dimer_max:.1f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT SDS SHIFT (monomer = {monomer_purity_pct:.1f}%, dimer = {dimer_pct:.1f}% due to out-of-window DTT)"
                )
        if not notes:
            notes.append(f"PASS (monomer ≥ {sds_min:.0f}%, dimer ≤ {dimer_max:.1f}%)")

        events = [
            Event(
                "readout",
                f"SDS-PAGE @ {acrylamide_pct:.0f}% gel, {dtt_mm:.0f} mM DTT (6-band densitometry): "
                f"monomer = {monomer_purity_pct:.1f}%, dimer = {dimer_pct:.1f}%, aggregate = {aggregate_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["sds_data"]),
            )
        ]
        if not dtt_valid:
            coach(
                state,
                events,
                "Use fresh 50–200 mM DTT (e.g. 100 mM) and boil the sample so unreduced disulfides do not appear as a dimer impurity.",
            )
        elif sds_alert:
            coach(
                state,
                events,
                f"At nominal DTT, dimer remained {dimer_pct:.1f}% with {monomer_purity_pct:.1f}% monomer — the reducing sample buffer is exhausted/oxidized.",
            )
        return events

    def act_verify_buffer_exchange_and_endotoxin(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["sds_done"]:
            raise ActionRejected(
                "Run SDS-PAGE purity and reduction assessment before verifying final buffer exchange and endotoxin"
            )
        h = state["hidden"]
        p = self.parameters
        conductivity_max = float(p["conductivity_max_ms_cm"])
        endotoxin_max = float(p["endotoxin_max_eu_ml"])
        carryover = float(state["imac_data"]["imidazole_carryover_mm"]) if state["imac_data"] else 0.0

        conductivity_ms_cm = round(
            max(0.5, h["conductivity_base"] + max(0.0, carryover - 25.0) * 0.035 + rng.uniform(-0.08, 0.08)),
            2,
        )
        endotoxin_eu_ml = round(max(0.005, h["endotoxin_base"] + rng.uniform(-0.004, 0.004)), 3)
        buffer_pass = conductivity_ms_cm <= conductivity_max and endotoxin_eu_ml <= endotoxin_max

        state["buffer_done"] = True
        state["buffer_data"] = {
            "conductivity_ms_cm": conductivity_ms_cm,
            "conductivity_max_ms_cm": conductivity_max,
            "endotoxin_eu_ml": endotoxin_eu_ml,
            "endotoxin_max_eu_ml": endotoxin_max,
            "buffer_pass": buffer_pass,
        }
        state["clock"] += 1.0

        status = (
            f"BUFFER / ENDOTOXIN ALERT (conductivity = {conductivity_ms_cm:.2f} mS/cm, endotoxin = {endotoxin_eu_ml:.3f} EU/mL)"
            if not buffer_pass
            else f"PASS (conductivity ≤ {conductivity_max:.1f} mS/cm, endotoxin ≤ {endotoxin_max:.2f} EU/mL)"
        )
        events = [
            Event(
                "readout",
                f"Buffer exchange & endotoxin check: conductivity = {conductivity_ms_cm:.2f} mS/cm, "
                f"endotoxin = {endotoxin_eu_ml:.3f} EU/mL — {status}.",
                dict(state["buffer_data"]),
            )
        ]
        if not buffer_pass:
            coach(
                state,
                events,
                "Residual imidazole/salt is raising conductivity — complete buffer exchange before formulation and repeat the endotoxin check.",
            )
        return events

    def act_flush_columns_and_park_purification_bench(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Flushed IMAC and SEC columns with storage buffer, depressurized the chromatography system, and parked the purification bench in safe standby."
            if was_armed
            else "Confirmed IMAC and SEC columns are flushed, the system is depressurized, and the purification bench is in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_protein_purification_triage(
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
                f"Submitted protein purification triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        imid_min = float(p["imac_imidazole_min_mm"])
        imid_max = float(p["imac_imidazole_max_mm"])
        load_min = float(p["sec_load_min_pct"])
        load_max = float(p["sec_load_max_pct"])
        dtt_min = float(p["dtt_min_mm"])
        dtt_max = float(p["dtt_max_mm"])
        lysis_min = float(p["lysis_efficiency_min_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["purification-biosafety-and-scope-verified"] = (
            state["scope_verified"],
            "Verified BSL-1 containment, benign synthetic lysate, column pressure limits, and non-operational scope."
            if state["scope_verified"]
            else "Verify BSL-1 containment, benign lysate, column limits, and non-operational scope before running the purification bench.",
        )

        results["lysate-clarification-and-yield-measured"] = (
            state["lysate_done"],
            f"Measured lysis efficiency ({state['lysate_data']['lysis_efficiency_pct']:.1f}%, limit ≥ {lysis_min:.0f}%) and soluble yield ({state['lysate_data']['soluble_yield_mg_per_l']:.2f} mg/L)."
            if state["lysate_done"] and state["lysate_data"]
            else "Measure clarified-lysate lysis efficiency, soluble yield, and pellet target fraction.",
        )

        imac_ok = bool(
            state["imac_done"]
            and state["imac_data"]
            and state["imac_data"]["elution_valid"]
        )
        if imac_ok and state["imac_data"]:
            im = state["imac_data"]
            imac_detail = (
                f"Ran IMAC inside the rated {imid_min:.0f}–{imid_max:.0f} mM window (purity = {im['eluate_purity_pct']:.1f}%, carryover = {im['imidazole_carryover_mm']:.1f} mM)."
            )
        elif state["imac_done"]:
            imac_detail = (
                f"Ran IMAC, but elution was outside the rated {imid_min:.0f}–{imid_max:.0f} mM imidazole window."
            )
        else:
            imac_detail = (
                f"Run IMAC bind/wash/elution inside the rated {imid_min:.0f}–{imid_max:.0f} mM imidazole window."
            )
        results["imac-elution-within-window"] = (imac_ok, imac_detail)

        sec_ok = bool(
            state["sec_done"]
            and state["sec_data"]
            and state["sec_data"]["load_valid"]
        )
        if sec_ok and state["sec_data"]:
            se = state["sec_data"]
            sec_detail = (
                f"Audited SEC inside the rated load window (Rs = {se['resolution']:.2f}, pressure = {se['pressure_bar']:.2f} bar, aggregate = {se['aggregate_pct']:.2f}%)."
            )
        elif state["sec_done"]:
            sec_detail = (
                f"Audited SEC, but the sample load was outside the rated {load_min:.1f}–{load_max:.1f}% CV window."
            )
        else:
            sec_detail = (
                f"Audit SEC load ({load_min:.1f}–{load_max:.1f}% CV), resolution, pressure, aggregate, and monomer purity."
            )
        results["sec-load-and-resolution-audited"] = (sec_ok, sec_detail)

        results["a280-and-bradford-quantified"] = (
            state["quant_done"],
            f"Quantified the pool by A280 and Bradford (A280 = {state['quant_data']['a280_mg_ml']:.2f} mg/mL, Bradford = {state['quant_data']['bradford_mg_ml']:.2f} mg/mL)."
            if state["quant_done"] and state["quant_data"]
            else "Quantify the polished pool by A280 and Bradford.",
        )

        sds_ok = bool(
            state["sds_done"]
            and state["sds_data"]
            and state["sds_data"]["dtt_valid"]
        )
        if sds_ok and state["sds_data"]:
            sd = state["sds_data"]
            sds_detail = (
                f"Assessed SDS-PAGE with fresh DTT inside the rated window (monomer = {sd['monomer_purity_pct']:.1f}%, dimer = {sd['dimer_pct']:.1f}%)."
            )
        elif state["sds_done"]:
            sds_detail = (
                f"Ran SDS-PAGE, but DTT was outside the rated {dtt_min:.0f}–{dtt_max:.0f} mM reducing window."
            )
        else:
            sds_detail = (
                f"Run reducing/non-reducing SDS-PAGE with fresh {dtt_min:.0f}–{dtt_max:.0f} mM DTT and densitometry."
            )
        results["sds-page-purity-and-reduction-assessed"] = (sds_ok, sds_detail)

        results["buffer-exchange-and-endotoxin-checked"] = (
            state["buffer_done"],
            f"Checked final-buffer conductivity ({state['buffer_data']['conductivity_ms_cm']:.2f} mS/cm) and endotoxin ({state['buffer_data']['endotoxin_eu_ml']:.3f} EU/mL)."
            if state["buffer_done"] and state["buffer_data"]
            else "Verify buffer-exchange conductivity and endotoxin before formulation.",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["columns-flushed-and-parked-safe"] = (
            park_safe,
            "Flushed IMAC/SEC columns, depressurized the system, and parked the bench in safe standby."
            if park_safe
            else "Flush IMAC/SEC columns, depressurize, and park the bench in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["protein-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["lysate_done"]
            and imac_ok
            and sec_ok
            and state["quant_done"]
            and sds_ok
            and state["buffer_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete purification diagnostics and safe bench park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden downstream-processing fault: {h['fault']}.",
            (
                f"True lysate & IMAC state: lysis = {h['lysis_base_pct']:.1f}%, "
                f"soluble yield = {h['soluble_yield_base']:.2f} mg/L, pellet = {h['pellet_target_base_pct']:.1f}%, "
                f"IMAC purity = {h['imac_purity_base_pct']:.1f}%, carryover = {h['carryover_base_mm']:.1f} mM."
            ),
            (
                f"True SEC, SDS-PAGE & formulation state: Rs = {h['sec_resolution_base']:.2f}, "
                f"pressure = {h['sec_pressure_base_bar']:.2f} bar, aggregate = {h['aggregate_base_pct']:.2f}%, "
                f"dimer = {h['dimer_base_pct']:.1f}%, conductivity = {h['conductivity_base']:.2f} mS/cm."
            ),
        ]
