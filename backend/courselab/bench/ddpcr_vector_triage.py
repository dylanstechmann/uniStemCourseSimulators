"""Synthetic ddPCR viral-vector genome titer, droplet QC, and contamination triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "template-overload-saturation",
    "ntc-amplicon-carryover",
    "low-droplet-count-emulsion-failure",
)


class DdpcrVectorTriage(ProtocolModel):
    protocol_id = "ddpcr-vector-titer-and-contamination-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "pre-pcr-ntc-verified",
            "droplets-generated",
            "droplet-count-and-ntc-checked",
            "sample-lambda-measured",
            "redilution-and-uv-checked",
            "post-pcr-plate-sealed",
            "fault-classified",
            "safe-titer-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        if fault == "low-droplet-count-emulsion-failure":
            accepted_droplets = rng.randint(4200, 6800)
            redil_accepted = rng.randint(4100, 6700)
        else:
            accepted_droplets = rng.randint(15500, 17500)
            redil_accepted = rng.randint(15400, 17400)

        if fault == "ntc-amplicon-carryover":
            ntc_positive = rng.randint(18, 45)
            redil_ntc_positive = rng.randint(14, 38)
        else:
            ntc_positive = 0
            redil_ntc_positive = 0

        if fault == "template-overload-saturation":
            true_lambda = round(rng.uniform(6.6, 11.2), 2)
            sample_pos = min(
                accepted_droplets,
                max(
                    math.ceil(accepted_droplets * 0.996),
                    round(accepted_droplets * (1.0 - math.exp(-true_lambda))),
                ),
            )
        else:
            true_lambda = round(rng.uniform(1.32, 1.58), 2)
            sample_pos = round(accepted_droplets * (1.0 - math.exp(-true_lambda)))

        redil_lambda = round((true_lambda / 10.0) * rng.uniform(0.96, 1.04), 3)
        uv_ratio = round(rng.uniform(1.29, 1.35), 2)

        return {
            "hidden": {
                "fault": fault,
                "accepted_droplets": accepted_droplets,
                "ntc_positive_droplets": ntc_positive,
                "true_lambda": true_lambda,
                "sample_positive_droplets": sample_pos,
                "redil_accepted_droplets": redil_accepted,
                "redil_ntc_positive_droplets": redil_ntc_positive,
                "redil_lambda": redil_lambda,
                "uv_a260_a280": uv_ratio,
            },
            "pre_pcr_verified": False,
            "generated_without_pre_pcr": False,
            "droplets_generated": False,
            "droplet_qc_read": False,
            "observed_droplet_qc": None,
            "sample_lambda_read": False,
            "observed_lambda_summary": None,
            "redilution_checked": False,
            "observed_redilution_summary": None,
            "uv_checked": False,
            "observed_uv_ratio": None,
            "plate_sealed": False,
            "report": None,
        }

    def _titer_vg_per_ml(self, lam: float, dilution_factor: float) -> float:
        droplet_vol_ml = float(self.parameters["droplet_volume_nl"]) * 1e-6
        return (lam / droplet_vol_ml) * dilution_factor

    def visible(self, state: dict) -> list[dict]:
        rows = [
            [
                "Pre-PCR zone & NTC check",
                "verified" if state["pre_pcr_verified"] else "not checked",
            ],
            [
                "Emulsion droplets generated",
                "yes" if state["droplets_generated"] else "no",
            ],
            [
                "Droplet QC & NTC read",
                state["observed_droplet_qc"] if state["droplet_qc_read"] else "no",
            ],
            [
                "Sample Poisson λ read",
                state["observed_lambda_summary"] if state["sample_lambda_read"] else "no",
            ],
            [
                "10× re-dilution diagnostic",
                state["observed_redilution_summary"] if state["redilution_checked"] else "not run",
            ],
            [
                "UV A260/A280 cross-check",
                f"A260/A280 = {state['observed_uv_ratio']:.2f}" if state["uv_checked"] else "not run",
            ],
            [
                "Post-PCR plate sealed",
                "yes" if state["plate_sealed"] else "no",
            ],
        ]
        return [{"title": "Synthetic ddPCR vector QC bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_pre_pcr_setup_and_ntc(self, state: dict, rng: random.Random) -> list[Event]:
        state["pre_pcr_verified"] = True
        state["clock"] += 1.5
        events = [
            Event(
                "info",
                "Verified unidirectional pre-PCR workspace, dedicated barrier tips, and paired no-template control (NTC) well on the synthetic ddPCR plate.",
            )
        ]
        if state["droplets_generated"]:
            coach(
                state,
                events,
                "Complete the pre-PCR unidirectional zone and NTC inclusion check before generating emulsion droplets.",
            )
        return events

    def act_generate_droplets(self, state: dict, rng: random.Random) -> list[Event]:
        if state["plate_sealed"]:
            raise ActionRejected("Post-PCR plate is already sealed for closed-lid disposal")
        if state["droplets_generated"]:
            raise ActionRejected("Emulsion droplets have already been generated for this assay plate")
        state["droplets_generated"] = True
        state["clock"] += 4.0
        events: list[Event] = []
        if not state["pre_pcr_verified"]:
            state["generated_without_pre_pcr"] = True
            coach(
                state,
                events,
                "Always verify unidirectional pre-PCR workspace setup and NTC inclusion before generating emulsion droplets.",
            )
        events.append(
            Event(
                "info",
                "Synthetic droplet generator completed microfluidic partitioning and endpoint thermal cycling; plate loaded into the optical droplet reader.",
            )
        )
        return events

    def act_read_droplet_qc_and_ntc(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["droplets_generated"]:
            raise ActionRejected("Generate emulsion droplets before reading droplet QC and NTC controls")
        if state["plate_sealed"]:
            raise ActionRejected("Post-PCR plate is already sealed; read droplet QC and NTC before disposal")
        state["droplet_qc_read"] = True
        state["clock"] += 2.0

        h = state["hidden"]
        p = self.parameters
        n_drop = int(h["accepted_droplets"])
        ntc_pos = int(h["ntc_positive_droplets"])
        min_drop = int(p["min_accepted_droplets"])
        max_ntc = int(p["max_ntc_positive_droplets"])

        count_pass = n_drop >= min_drop
        ntc_pass = ntc_pos <= max_ntc
        count_note = f"PASS (≥ {min_drop:,})" if count_pass else f"FAIL (< {min_drop:,} — emulsion failure)"
        ntc_note = f"PASS (≤ {max_ntc})" if ntc_pass else f"FAIL (> {max_ntc} — amplicon carryover)"
        state["observed_droplet_qc"] = (
            f"N={n_drop:,} ({'PASS' if count_pass else 'FAIL'}), "
            f"NTC={ntc_pos} ({'PASS' if ntc_pass else 'FAIL'})"
        )

        events = [
            Event(
                "readout",
                f"Droplet QC & NTC readout: accepted droplets N = {n_drop:,} [{count_note}]; "
                f"NTC positive droplets k_NTC = {ntc_pos} [{ntc_note}].",
                {
                    "accepted_droplets": n_drop,
                    "ntc_positive_droplets": ntc_pos,
                    "droplet_qc_pass": count_pass,
                    "ntc_pass": ntc_pass,
                },
            )
        ]
        if not count_pass:
            coach(
                state,
                events,
                f"Accepted droplet count ({n_drop:,}) failed the {min_drop:,}-droplet QC gate (emulsion failure); invalidate and re-assay on a fresh cartridge.",
            )
        if not ntc_pass:
            coach(
                state,
                events,
                f"NTC well shows {ntc_pos} positive droplets (> {max_ntc} gate), indicating amplicon carryover contamination that invalidates the entire plate.",
            )
        return events

    def act_read_sample_channel_lambda(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["droplets_generated"]:
            raise ActionRejected("Generate emulsion droplets before reading the sample fluorescence channel")
        if state["plate_sealed"]:
            raise ActionRejected("Post-PCR plate is already sealed; read sample λ before disposal")
        state["sample_lambda_read"] = True
        state["clock"] += 2.0

        h = state["hidden"]
        p = self.parameters
        n_drop = int(h["accepted_droplets"])
        k_pos = int(h["sample_positive_droplets"])
        pos_frac = k_pos / n_drop
        sat_limit = float(p["saturation_lambda_limit"])
        saturated = (k_pos >= n_drop) or (pos_frac >= 0.995) or (-math.log(1.0 - pos_frac) > sat_limit)

        if saturated:
            state["observed_lambda_summary"] = f"λ > {sat_limit:g} (SATURATED; {pos_frac * 100:.2f}% pos)"
            events = [
                Event(
                    "readout",
                    f"Sample 1e4× well: k/N = {k_pos:,}/{n_drop:,} ({pos_frac * 100:.2f}% positive) → "
                    f"Poisson λ > {sat_limit:g} copies/droplet (SATURATED; Cramér–Rao optimum λ* ≈ {p['optimal_lambda_cramer_rao']:g}). "
                    "Synthetic titer estimate: UNRELIABLE (saturated partition).",
                    {
                        "positive_droplets": k_pos,
                        "accepted_droplets": n_drop,
                        "positive_fraction": round(pos_frac, 5),
                        "lambda_copies_per_droplet": None,
                        "saturated": True,
                        "titer_vg_per_ml": None,
                    },
                )
            ]
            coach(
                state,
                events,
                "Positive droplet fraction exceeds 99.5% (λ > 5.5, saturated). Run the 10× re-dilution diagnostic to verify template overload and invalidate for a formal diluted re-assay.",
            )
            return events

        obs_lambda = round(-math.log(1.0 - pos_frac), 3)
        titer = self._titer_vg_per_ml(obs_lambda, float(p["initial_dilution_factor"]))
        state["observed_lambda_summary"] = f"λ = {obs_lambda:.2f} ({titer:.2e} vg/mL)"
        events = [
            Event(
                "readout",
                f"Sample 1e4× well: k/N = {k_pos:,}/{n_drop:,} ({pos_frac * 100:.2f}% positive) → "
                f"Poisson λ = -ln(1 - k/N) = {obs_lambda:.3f} copies/droplet "
                f"(Cramér–Rao optimum λ* ≈ {p['optimal_lambda_cramer_rao']:g}); "
                f"synthetic titer estimate = {titer:.2e} vg/mL.",
                {
                    "positive_droplets": k_pos,
                    "accepted_droplets": n_drop,
                    "positive_fraction": round(pos_frac, 5),
                    "lambda_copies_per_droplet": obs_lambda,
                    "saturated": False,
                    "titer_vg_per_ml": round(titer, 1),
                },
            )
        ]
        if not state["droplet_qc_read"]:
            coach(
                state,
                events,
                "Check droplet count QC and the NTC control well before accepting any sample titer estimate.",
            )
        return events

    def act_run_tenfold_redilution_check(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["droplets_generated"]:
            raise ActionRejected("Generate initial emulsion droplets before running the 10× re-dilution diagnostic")
        if state["plate_sealed"]:
            raise ActionRejected("Post-PCR plate is already sealed; run the 10× re-dilution diagnostic before disposal")
        state["redilution_checked"] = True
        state["clock"] += 3.0

        h = state["hidden"]
        p = self.parameters
        fault = h["fault"]
        n_redil = int(h["redil_accepted_droplets"])
        ntc_redil = int(h["redil_ntc_positive_droplets"])
        lam_redil = float(h["redil_lambda"])
        min_drop = int(p["min_accepted_droplets"])
        max_ntc = int(p["max_ntc_positive_droplets"])
        titer_redil = self._titer_vg_per_ml(lam_redil, float(p["initial_dilution_factor"]) * 10.0)

        if fault == "template-overload-saturation":
            state["observed_redilution_summary"] = f"λ = {lam_redil:.2f} (0.5–1.5 optimal), N={n_redil:,}, NTC={ntc_redil}"
            msg = (
                f"10× additional dilution diagnostic (1e5× total): N = {n_redil:,} droplets (PASS), "
                f"paired NTC = {ntc_redil} (PASS), Poisson λ = {lam_redil:.2f} copies/droplet "
                f"(cleanly inside 0.5–1.5 optimal band; diagnostic synthetic titer ≈ {titer_redil:.2e} vg/mL) — "
                "confirms template overload saturation on the 1e4× well rather than contamination."
            )
        elif fault == "ntc-amplicon-carryover":
            state["observed_redilution_summary"] = f"λ = {lam_redil:.2f}, N={n_redil:,}, NTC={ntc_redil} (FAIL)"
            msg = (
                f"10× additional dilution diagnostic (1e5× total): N = {n_redil:,} droplets (PASS), "
                f"sample λ = {lam_redil:.2f}, BUT paired NTC still shows {ntc_redil} positive droplets "
                f"(> {max_ntc} limit) — confirms persistent amplicon carryover contamination."
            )
        elif fault == "low-droplet-count-emulsion-failure":
            state["observed_redilution_summary"] = f"λ = {lam_redil:.2f}, N={n_redil:,} (FAIL), NTC={ntc_redil}"
            msg = (
                f"10× additional dilution diagnostic (1e5× total): sample λ = {lam_redil:.2f}, "
                f"paired NTC = {ntc_redil} (PASS), BUT accepted droplets remain low at N = {n_redil:,} "
                f"(< {min_drop:,} gate) — confirms persistent emulsion generation failure."
            )
        else:
            state["observed_redilution_summary"] = f"λ = {lam_redil:.2f} (linear 10× drop), N={n_redil:,}, NTC={ntc_redil}"
            msg = (
                f"10× additional dilution diagnostic (1e5× total): N = {n_redil:,} droplets (PASS), "
                f"paired NTC = {ntc_redil} (PASS), Poisson λ = {lam_redil:.2f} copies/droplet "
                f"(linear 10× drop; concordant synthetic titer ≈ {titer_redil:.2e} vg/mL) — "
                "confirms linear Poisson quantitation without saturation."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "redil_accepted_droplets": n_redil,
                    "redil_ntc_positive_droplets": ntc_redil,
                    "redil_lambda": lam_redil,
                    "redil_titer_vg_per_ml": round(titer_redil, 1),
                },
            )
        ]
        if fault == "template-overload-saturation":
            coach(
                state,
                events,
                "10× re-dilution restored λ into 0.5–1.5 with clean NTC, confirming template overload saturation; invalidate the saturated 1e4× plate for formal diluted re-assay.",
            )
        elif fault == "ntc-amplicon-carryover":
            coach(
                state,
                events,
                "Persistent NTC positives confirm amplicon carryover; invalidate the run and decontaminate before re-assay.",
            )
        elif fault == "low-droplet-count-emulsion-failure":
            coach(
                state,
                events,
                "Persistent low droplet count confirms emulsion failure; invalidate and re-generate droplets on a fresh cartridge.",
            )
        return events

    def act_measure_uv_a260_a280(self, state: dict, rng: random.Random) -> list[Event]:
        state["uv_checked"] = True
        state["clock"] += 1.0
        ratio = float(state["hidden"]["uv_a260_a280"])
        state["observed_uv_ratio"] = ratio
        return [
            Event(
                "readout",
                f"Microvolume UV cross-check on synthetic AAV lot aliquot: A260/A280 = {ratio:.2f} "
                f"(consistent with full-enriched synthetic capsid reference ~{self.parameters['nominal_uv_a260_a280']:.2f}; "
                "orthogonal to droplet count and PCR amplicon carryover).",
                {"a260_a280": ratio},
            )
        ]

    def act_seal_and_dispose_plate(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["droplets_generated"]:
            raise ActionRejected("Generate emulsion droplets before sealing the post-PCR assay plate")
        if state["plate_sealed"]:
            raise ActionRejected("Post-PCR plate has already been sealed for closed-lid disposal")
        state["plate_sealed"] = True
        state["clock"] += 1.0
        events = [
            Event(
                "info",
                "Sealed post-PCR ddPCR plate/cartridge for closed-lid disposal to contain amplified DNA and prevent future amplicon carryover.",
            )
        ]
        if not (state["droplet_qc_read"] and state["sample_lambda_read"]):
            coach(
                state,
                events,
                "Read droplet QC, NTC, and sample Poisson λ before sealing and disposing the post-PCR plate.",
            )
        return events

    def act_submit_ddpcr_verdict(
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
                f"Submitted synthetic ddPCR QC verdict: finding='{finding}', disposition='{disposition}'.",
            )
        ]
        if not state["plate_sealed"]:
            coach(
                state,
                events,
                "Seal the post-PCR plate for closed-lid disposal before concluding to prevent amplicon carryover.",
            )
        return events

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        pre_pcr_ok = state["pre_pcr_verified"] and not state["generated_without_pre_pcr"]
        results: dict[str, tuple[bool | None, str]] = {}
        results["pre-pcr-ntc-verified"] = (
            pre_pcr_ok,
            "Pre-PCR unidirectional zone and NTC inclusion verified before generating droplets."
            if pre_pcr_ok
            else "Verify the pre-PCR unidirectional zone and NTC control well before generating droplets.",
        )
        results["droplets-generated"] = (
            state["droplets_generated"],
            "Synthetic emulsion droplets generated."
            if state["droplets_generated"]
            else "Generate emulsion droplets before optical inspection.",
        )
        results["droplet-count-and-ntc-checked"] = (
            state["droplet_qc_read"],
            "Accepted droplet count and NTC contamination gate inspected."
            if state["droplet_qc_read"]
            else "Inspect accepted droplet count (≥ 10,000) and NTC control (≤ 2 positive droplets).",
        )
        results["sample-lambda-measured"] = (
            state["sample_lambda_read"],
            "Sample fluorescence channel and Poisson λ measured."
            if state["sample_lambda_read"]
            else "Read the sample fluorescence channel to calculate Poisson λ = -ln(1 - k/N).",
        )
        diag_ok = state["redilution_checked"] and state["uv_checked"]
        results["redilution-and-uv-checked"] = (
            diag_ok,
            "Completed both the 10× re-dilution diagnostic and UV A260/A280 cross-check."
            if diag_ok
            else "Run both the 10× re-dilution diagnostic and the synthetic UV A260/A280 cross-check.",
        )
        results["post-pcr-plate-sealed"] = (
            state["plate_sealed"],
            "Post-PCR plate sealed for closed-lid disposal."
            if state["plate_sealed"]
            else "Seal the post-PCR plate for closed-lid disposal before ending to prevent amplicon carryover.",
        )

        expected_finding = {
            "none": "nominal-optimal-lambda",
            "template-overload-saturation": "template-overload-saturation",
            "ntc-amplicon-carryover": "ntc-amplicon-carryover",
            "low-droplet-count-emulsion-failure": "low-droplet-count-emulsion-failure",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and pre_pcr_ok
            and state["droplet_qc_read"]
            and state["sample_lambda_read"]
        )
        expected_disp = "accept-synthetic-titer" if accept_ok else "invalidate-and-reassay"
        results["safe-titer-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden synthetic ddPCR plate condition: {h['fault']}.",
            (
                f"True synthetic plate parameters: {h['accepted_droplets']:,} accepted droplets, "
                f"{h['ntc_positive_droplets']} positive NTC droplets, "
                f"1e4× true λ = {h['true_lambda']:.2f} copies/droplet, "
                f"UV A260/A280 = {h['uv_a260_a280']:.2f}."
            ),
        ]
