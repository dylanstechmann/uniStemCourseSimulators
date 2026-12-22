"""Synthetic pre-registered experimental power, confounding, and data-governance audit triage.

Strictly non-clinical, non-IRB, synthetic educational methodological-audit simulation only —
not human-subjects clinical trial approval, institutional review board (IRB) review,
medical advice, or legal/regulatory compliance guidance.
"""

from __future__ import annotations

import hashlib
import math
import random
from functools import lru_cache

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "pseudoreplicated-technical-units",
    "unblinded-batch-confounding",
    "uncorrected-multiplicity-fdr-leak",
)

STUDY_ID = "STUDY-SYN-402"
PRIMARY_ENDPOINT_ID = "SA-BM-01"
SECONDARY_ENDPOINT_IDS = tuple(f"BM-{idx:02d}" for idx in range(2, 22))
CHERRY_PICKED_SECONDARY_ID = "BM-14"
CONCORDANT_SECONDARY_ID = "BM-07"


# Pure-stdlib mechanistic statistical helpers ---------------------------------


def normal_cdf(z: float) -> float:
    """Standard normal cumulative distribution function Φ(z)."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _betacf(a: float, b: float, x: float) -> float:
    """Lentz continued-fraction evaluation for the regularized incomplete beta function."""
    max_iter = 200
    eps = 3.0e-12
    fpmin = 1.0e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def regularized_incomplete_beta(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta function I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def two_sided_t_pvalue(t_stat: float, df: int) -> float:
    """Exact two-sided Student-t p-value for statistic t_stat and degrees of freedom df."""
    df_eff = max(int(df), 1)
    x = df_eff / (df_eff + t_stat * t_stat)
    return min(1.0, max(0.0, regularized_incomplete_beta(0.5 * df_eff, 0.5, x)))


@lru_cache(maxsize=128)
def t_critical_two_sided(df: int, alpha: float = 0.05) -> float:
    """Exact two-sided Student-t critical quantile t_{1 - alpha/2, df} via bisection."""
    lo, hi = 0.0, 25.0
    for _ in range(64):
        mid = 0.5 * (lo + hi)
        if two_sided_t_pvalue(mid, df) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


@lru_cache(maxsize=128)
def two_sample_power_pct(effect_d: float, n_per_arm: int, alpha: float = 0.05) -> float:
    """Two-sided equal-variance two-sample t-test power (%) via chi-conditioned integration."""
    n_arm = max(int(n_per_arm), 2)
    df = 2 * n_arm - 2
    tc = t_critical_two_sided(df, alpha)
    ncp = abs(effect_d) * math.sqrt(n_arm / 2.0)
    half_df = 0.5 * df
    log_const = math.log(2.0) + half_df * math.log(half_df) - math.lgamma(half_df)
    s_min, s_max, bins = 0.05, 3.0, 120
    ds = (s_max - s_min) / bins
    total = 0.0
    for i in range(bins):
        s = s_min + (i + 0.5) * ds
        log_pdf = log_const + (df - 1) * math.log(s) - half_df * s * s
        pdf = math.exp(log_pdf) if log_pdf > -700.0 else 0.0
        cond_power = (1.0 - normal_cdf(tc * s - ncp)) + normal_cdf(-tc * s - ncp)
        total += pdf * cond_power * ds
    return min(99.99, max(0.0, total * 100.0))


@lru_cache(maxsize=128)
def mde_for_power(n_per_arm: int, target_power_pct: float = 80.0, alpha: float = 0.05) -> float:
    """Minimum detectable standardized effect size d achieving target_power_pct at n_per_arm."""
    lo, hi = 0.0, 5.0
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        if two_sample_power_pct(mid, n_per_arm, alpha) < target_power_pct:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def benjamini_hochberg_q(p_values: list[float]) -> list[float]:
    """Benjamini–Hochberg step-up FDR-adjusted q-values preserving input order."""
    m = len(p_values)
    if m == 0:
        return []
    order = sorted(range(m), key=lambda idx: p_values[idx])
    q_vals = [1.0] * m
    running_min = 1.0
    for rank_rev in range(m, 0, -1):
        idx = order[rank_rev - 1]
        raw_q = (m / rank_rev) * p_values[idx]
        running_min = min(running_min, raw_q, 1.0)
        q_vals[idx] = running_min
    return q_vals


def design_effect(wells_per_unit: int, icc: float) -> float:
    """Kish cluster design effect DEFF = 1 + (n_tech - 1) * ICC."""
    return 1.0 + max(wells_per_unit - 1, 0) * max(0.0, min(1.0, icc))


def chi_square_2x2(a: int, b: int, c: int, d: int) -> tuple[float, float, float]:
    """Pearson chi-square, Cramér's V, and exact df=1 p-value for a 2x2 table [[a, b], [c, d]]."""
    total = a + b + c + d
    denom = (a + b) * (c + d) * (a + c) * (b + d)
    if total <= 0 or denom <= 0:
        return 0.0, 0.0, 1.0
    chi2 = total * ((a * d - b * c) ** 2) / denom
    cramers_v = math.sqrt(chi2 / total)
    p_val = math.erfc(math.sqrt(chi2 / 2.0))
    return chi2, cramers_v, p_val


def _format_p(p_val: float) -> str:
    if p_val < 0.0001:
        return f"{p_val:.2e}"
    return f"{p_val:.4f}"


class ExperimentalAuditTriageModel(ProtocolModel):
    protocol_id = "experimental-design-and-governance-audit-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "governance-gate-inspected",
            "replicate-hierarchy-audited",
            "batch-randomization-audited",
            "multiplicity-fdr-evaluated",
            "biological-power-ci-verified",
            "audit-dossier-sealed",
            "fault-classified",
            "safe-study-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        p = self.parameters
        alpha = float(p["alpha_two_sided"])
        planned_d = float(p["planned_effect_d"])
        target_power = float(p["target_power_pct"])
        m_secondary = int(p["secondary_endpoint_count"])

        bio_sd = round(rng.uniform(0.95, 1.05), 3)

        if fault == "pseudoreplicated-technical-units":
            n_claimed_per_arm = 72
            n_bio_per_arm = 6
            n_tech_per_unit = 12
            units_collapsed = False
            icc = round(rng.uniform(0.84, 0.91), 2)
            treated_a, treated_b = 3, 3
            control_a, control_b = 3, 3
            blinding_intact = True
            batch_shift_z = round(rng.uniform(-0.10, 0.10), 2)
            bio_delta_z = round(rng.uniform(0.60, 0.72), 3)
            stratified_delta_z = round(bio_delta_z + rng.uniform(-0.04, 0.04), 3)
            outcome_switched = False
            headline_endpoint = PRIMARY_ENDPOINT_ID
            bh_fdr_applied = True
        elif fault == "unblinded-batch-confounding":
            # 17/20 = 85.0% treated in Batch A vs 17/20 = 85.0% control in Batch B
            n_claimed_per_arm = 20
            n_bio_per_arm = 20
            n_tech_per_unit = 3
            units_collapsed = True
            icc = round(rng.uniform(0.68, 0.78), 2)
            treated_a, treated_b = 17, 3
            control_a, control_b = 3, 17
            blinding_intact = False
            batch_shift_z = round(rng.uniform(1.32, 1.48), 2)
            stratified_delta_z = round(rng.uniform(-0.06, 0.08), 3)
            # Exact confounding identity: (0.85 - 0.15) * batch_shift + true_trt_effect
            bio_delta_z = round(0.70 * batch_shift_z + stratified_delta_z, 3)
            outcome_switched = False
            headline_endpoint = PRIMARY_ENDPOINT_ID
            bh_fdr_applied = True
        elif fault == "uncorrected-multiplicity-fdr-leak":
            n_claimed_per_arm = 18
            n_bio_per_arm = 18
            n_tech_per_unit = 3
            units_collapsed = True
            icc = round(rng.uniform(0.68, 0.78), 2)
            treated_a = rng.choice((8, 9, 10))
            treated_b = n_bio_per_arm - treated_a
            control_a = n_bio_per_arm - treated_a
            control_b = treated_a
            blinding_intact = True
            batch_shift_z = round(rng.uniform(-0.10, 0.10), 2)
            # Target null primary p ≈ 0.41 (df = 34 -> t ≈ 0.834)
            se_tmp = bio_sd * math.sqrt(2.0 / n_bio_per_arm)
            bio_delta_z = round(rng.uniform(0.81, 0.86) * se_tmp, 3)
            stratified_delta_z = round(bio_delta_z + rng.uniform(-0.04, 0.04), 3)
            outcome_switched = True
            headline_endpoint = CHERRY_PICKED_SECONDARY_ID
            bh_fdr_applied = False
        else:
            n_claimed_per_arm = 18
            n_bio_per_arm = 18
            n_tech_per_unit = 3
            units_collapsed = True
            icc = round(rng.uniform(0.68, 0.78), 2)
            treated_a = rng.choice((8, 9, 10))
            treated_b = n_bio_per_arm - treated_a
            control_a = n_bio_per_arm - treated_a
            control_b = treated_a
            blinding_intact = True
            batch_shift_z = round(rng.uniform(-0.10, 0.10), 2)
            bio_delta_z = round(rng.uniform(0.98, 1.14), 3)
            stratified_delta_z = round(bio_delta_z + rng.uniform(-0.04, 0.04), 3)
            outcome_switched = False
            headline_endpoint = PRIMARY_ENDPOINT_ID
            bh_fdr_applied = True

        # Replicate hierarchy & standard error scaling
        bio_se = round(bio_sd * math.sqrt(2.0 / n_bio_per_arm), 4)
        se_deflation_ratio = round(math.sqrt(n_tech_per_unit) if not units_collapsed else 1.0, 3)
        reported_se = round(bio_se / se_deflation_ratio, 4)
        deff = round(design_effect(n_tech_per_unit, icc), 2)
        effective_n_kish = (
            round(n_claimed_per_arm / deff, 1) if not units_collapsed else float(n_bio_per_arm)
        )

        # Primary endpoint Student-t inference (true biological vs reported)
        bio_df = 2 * n_bio_per_arm - 2
        reported_df = 2 * n_claimed_per_arm - 2
        bio_t = round(bio_delta_z / bio_se, 3)
        bio_p = two_sided_t_pvalue(bio_t, bio_df)
        reported_t = round(bio_delta_z / reported_se, 3)
        reported_p = two_sided_t_pvalue(reported_t, reported_df)

        bio_t_crit = t_critical_two_sided(bio_df, alpha)
        reported_t_crit = t_critical_two_sided(reported_df, alpha)
        bio_ci_low = round(bio_delta_z - bio_t_crit * bio_se, 3)
        bio_ci_high = round(bio_delta_z + bio_t_crit * bio_se, 3)
        bio_ci_width = round(bio_ci_high - bio_ci_low, 3)
        reported_ci_low = round(bio_delta_z - reported_t_crit * reported_se, 3)
        reported_ci_high = round(bio_delta_z + reported_t_crit * reported_se, 3)
        reported_ci_width = round(reported_ci_high - reported_ci_low, 3)

        # Batch-by-arm contingency table & stratified within-batch contrast
        chi2_batch, cramers_v, balance_p = chi_square_2x2(
            treated_a, treated_b, control_a, control_b
        )
        inv_var_a = (treated_a * control_a) / max(treated_a + control_a, 1)
        inv_var_b = (treated_b * control_b) / max(treated_b + control_b, 1)
        stratified_se = round(bio_sd / math.sqrt(max(inv_var_a + inv_var_b, 1e-6)), 4)
        stratified_df = max(2 * n_bio_per_arm - 3, 1)
        stratified_t = round(stratified_delta_z / stratified_se, 3)
        stratified_p = two_sided_t_pvalue(stratified_t, stratified_df)

        # 20 secondary exploratory biomarkers + exact Benjamini–Hochberg FDR
        secondary_p_map: dict[str, float] = {}
        if fault == "uncorrected-multiplicity-fdr-leak":
            cherry_p = round(rng.uniform(0.0276, 0.0284), 4)
            null_ids = [ep for ep in SECONDARY_ENDPOINT_IDS if ep != CHERRY_PICKED_SECONDARY_ID]
            rng.shuffle(null_ids)
            secondary_p_map[CHERRY_PICKED_SECONDARY_ID] = cherry_p
            for rank_k, ep_id in enumerate(null_ids, start=2):
                # Guarantee (m / rank_k) * p_(k) >= 0.90 > m * cherry_p ≈ 0.56 so q_BH(BM-14) = 20 * cherry_p
                low_bound = min(0.97, 0.048 * rank_k)
                high_bound = min(0.995, low_bound + 0.02)
                secondary_p_map[ep_id] = round(rng.uniform(low_bound, high_bound), 4)
        elif fault == "none":
            concordant_p = round(rng.uniform(0.0011, 0.0019), 4)
            other_ids = [ep for ep in SECONDARY_ENDPOINT_IDS if ep != CONCORDANT_SECONDARY_ID]
            rng.shuffle(other_ids)
            secondary_p_map[CONCORDANT_SECONDARY_ID] = concordant_p
            for rank_k, ep_id in enumerate(other_ids, start=2):
                low_bound = min(0.96, 0.045 * rank_k)
                high_bound = min(0.99, low_bound + 0.025)
                secondary_p_map[ep_id] = round(rng.uniform(low_bound, high_bound), 4)
        else:
            other_ids = list(SECONDARY_ENDPOINT_IDS)
            rng.shuffle(other_ids)
            for rank_k, ep_id in enumerate(other_ids, start=1):
                low_bound = min(0.96, 0.14 + 0.042 * (rank_k - 1))
                high_bound = min(0.995, low_bound + 0.025)
                secondary_p_map[ep_id] = round(rng.uniform(low_bound, high_bound), 4)

        ordered_sec_ids = list(SECONDARY_ENDPOINT_IDS[:m_secondary])
        ordered_sec_ps = [secondary_p_map[ep_id] for ep_id in ordered_sec_ids]
        ordered_sec_qs = benjamini_hochberg_q(ordered_sec_ps)
        best_idx = min(range(len(ordered_sec_ps)), key=lambda i: ordered_sec_ps[i])
        top_secondary_id = ordered_sec_ids[best_idx]
        top_secondary_p = ordered_sec_ps[best_idx]
        top_secondary_q_bh = round(ordered_sec_qs[best_idx], 4)
        top_secondary_p_bonf = round(min(1.0, m_secondary * top_secondary_p), 4)
        fdr_survivors = sum(1 for q_val in ordered_sec_qs if q_val <= float(p["fdr_q_threshold"]))

        # Power & MDE at true biological N vs claimed N
        bio_power_pct = round(two_sample_power_pct(planned_d, n_bio_per_arm, alpha), 1)
        claimed_power_pct = round(two_sample_power_pct(planned_d, n_claimed_per_arm, alpha), 1)
        bio_mde_80 = round(mde_for_power(n_bio_per_arm, target_power, alpha), 2)
        claimed_mde_80 = round(mde_for_power(n_claimed_per_arm, target_power, alpha), 2)

        return {
            "hidden": {
                "fault": fault,
                "bio_sd": bio_sd,
                "n_claimed_per_arm": n_claimed_per_arm,
                "n_bio_per_arm": n_bio_per_arm,
                "n_tech_per_unit": n_tech_per_unit,
                "units_collapsed": units_collapsed,
                "icc": icc,
                "deff": deff,
                "effective_n_kish": effective_n_kish,
                "se_deflation_ratio": se_deflation_ratio,
                "bio_delta_z": bio_delta_z,
                "bio_se": bio_se,
                "bio_df": bio_df,
                "bio_t": bio_t,
                "bio_p": bio_p,
                "bio_ci_low": bio_ci_low,
                "bio_ci_high": bio_ci_high,
                "bio_ci_width": bio_ci_width,
                "reported_se": reported_se,
                "reported_df": reported_df,
                "reported_t": reported_t,
                "reported_p": reported_p,
                "reported_ci_low": reported_ci_low,
                "reported_ci_high": reported_ci_high,
                "reported_ci_width": reported_ci_width,
                "treated_batch_a": treated_a,
                "treated_batch_b": treated_b,
                "control_batch_a": control_a,
                "control_batch_b": control_b,
                "chi2_batch": round(chi2_batch, 2),
                "cramers_v": round(cramers_v, 3),
                "balance_p": balance_p,
                "blinding_intact": blinding_intact,
                "batch_shift_z": batch_shift_z,
                "stratified_delta_z": stratified_delta_z,
                "stratified_se": stratified_se,
                "stratified_t": stratified_t,
                "stratified_p": stratified_p,
                "outcome_switched": outcome_switched,
                "headline_endpoint": headline_endpoint,
                "bh_fdr_applied": bh_fdr_applied,
                "top_secondary_id": top_secondary_id,
                "top_secondary_p": top_secondary_p,
                "top_secondary_q_bh": top_secondary_q_bh,
                "top_secondary_p_bonf": top_secondary_p_bonf,
                "fdr_survivors": fdr_survivors,
                "bio_power_pct": bio_power_pct,
                "claimed_power_pct": claimed_power_pct,
                "bio_mde_80": bio_mde_80,
                "claimed_mde_80": claimed_mde_80,
            },
            "governance_inspected": False,
            "hierarchy_audited": False,
            "observed_hierarchy_summary": None,
            "batch_audited": False,
            "observed_batch_summary": None,
            "multiplicity_audited": False,
            "observed_multiplicity_summary": None,
            "power_ci_checked": False,
            "observed_power_ci_summary": None,
            "dossier_sealed": False,
            "sealed_after_all_probes": False,
            "seal_digest": None,
            "report": None,
        }

    # Internal helpers ---------------------------------------------------------

    def _completed_probe_names(self, state: dict) -> list[str]:
        names: list[str] = []
        if state["hierarchy_audited"]:
            names.append("replicate_hierarchy")
        if state["batch_audited"]:
            names.append("batch_randomization")
        if state["multiplicity_audited"]:
            names.append("multiplicity_fdr")
        if state["power_ci_checked"]:
            names.append("biological_power_ci")
        return names

    def _require_governance(self, state: dict, action_purpose: str) -> None:
        if not state["governance_inspected"]:
            raise ActionRejected(
                f"Inspect the preregistration and data-governance dossier first before {action_purpose}."
            )

    def _invalidate_seal_if_needed(self, state: dict, events: list[Event]) -> None:
        if state["dossier_sealed"]:
            state["dossier_sealed"] = False
            state["sealed_after_all_probes"] = False
            state["seal_digest"] = None
            events.append(
                Event(
                    "info",
                    "New audit evidence recorded after sealing; re-seal the audit dossier before submitting.",
                    {"seal_invalidated": True},
                )
            )

    # Visible bench panel (strict zero hidden leakage) -------------------------

    def visible(self, state: dict) -> list[dict]:
        probes_done = len(self._completed_probe_names(state))
        if state["dossier_sealed"] and state["seal_digest"]:
            seal_display = f"SEALED ({probes_done}/4 probes; digest {state['seal_digest']})"
        else:
            seal_display = f"unsealed ({probes_done}/4 probes logged)"

        rows = [
            [
                "Preregistration & governance gate",
                (
                    f"verified ({STUDY_ID} locked; primary {PRIMARY_ENDPOINT_ID}; non-clinical synthetic)"
                    if state["governance_inspected"]
                    else "not inspected"
                ),
            ],
            [
                "Replicate hierarchy (N_bio vs n_tech)",
                state["observed_hierarchy_summary"] if state["hierarchy_audited"] else "not audited",
            ],
            [
                "Batch-by-arm randomization & blinding",
                state["observed_batch_summary"] if state["batch_audited"] else "not audited",
            ],
            [
                "Multiplicity & BH-FDR (20 biomarkers)",
                state["observed_multiplicity_summary"] if state["multiplicity_audited"] else "not evaluated",
            ],
            [
                "Biological-N power & 95% CI",
                state["observed_power_ci_summary"] if state["power_ci_checked"] else "not computed",
            ],
            ["Audit dossier seal & digest", seal_display],
        ]
        return [{"title": "Synthetic experimental design & governance audit bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_inspect_preregistration_governance(self, state: dict, rng: random.Random) -> list[Event]:
        p = self.parameters
        state["governance_inspected"] = True
        state["clock"] += 2.0

        planned_n = int(p["planned_bio_n_per_arm"])
        planned_d = float(p["planned_effect_d"])
        alpha = float(p["alpha_two_sided"])
        target_power = float(p["target_power_pct"])
        m_sec = int(p["secondary_endpoint_count"])
        q_thr = float(p["fdr_q_threshold"])
        bonf = float(p["bonferroni_alpha"])

        return [
            Event(
                "info",
                (
                    f"Inspected preregistration & data-governance charter for {STUDY_ID} "
                    f"(strictly non-clinical in-vitro preclinical biomarker dataset; synthetic biobank provenance "
                    f"& de-identification attestation complete; protocol locked pre-data). "
                    f"Prespecified design: primary endpoint {PRIMARY_ENDPOINT_ID} (composite senescence index), "
                    f"planned N_bio ≥ {planned_n}/arm for ≥ {target_power:g}% power at d = {planned_d:.2f} "
                    f"(two-sided α = {alpha:.2f}), double-blind 1:1 allocation across Batch A (Tech 1) & Batch B (Tech 2), "
                    f"and {m_sec} secondary exploratory biomarkers controlled at BH-FDR q ≤ {q_thr:.2f} "
                    f"(Bonferroni α/{m_sec} = {bonf:.4f})."
                ),
                {
                    "study_id": STUDY_ID,
                    "prereg_locked_pre_data": True,
                    "non_clinical_provenance_verified": True,
                    "primary_endpoint_id": PRIMARY_ENDPOINT_ID,
                    "planned_bio_n_per_arm": planned_n,
                    "planned_effect_d": planned_d,
                    "alpha_two_sided": alpha,
                    "target_power_pct": target_power,
                    "secondary_endpoint_count": m_sec,
                    "fdr_q_threshold": q_thr,
                    "bonferroni_alpha": bonf,
                    "blinding_required": True,
                },
            )
        ]

    def act_audit_replicate_hierarchy(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_governance(state, "auditing the biological vs technical replicate hierarchy")
        h = state["hidden"]
        p = self.parameters
        events: list[Event] = []
        self._invalidate_seal_if_needed(state, events)

        state["hierarchy_audited"] = True
        state["clock"] += 3.0

        n_claimed = h["n_claimed_per_arm"]
        n_bio = h["n_bio_per_arm"]
        n_tech = h["n_tech_per_unit"]
        collapsed = h["units_collapsed"]
        icc = h["icc"]
        deff = h["deff"]
        n_eff = h["effective_n_kish"]
        se_ratio = h["se_deflation_ratio"]
        bio_se = h["bio_se"]
        rep_se = h["reported_se"]
        bio_p = h["bio_p"]
        rep_p = h["reported_p"]
        max_ratio = float(p["max_se_deflation_ratio"])
        hierarchy_pass = collapsed and se_ratio <= max_ratio

        if hierarchy_pass:
            state["observed_hierarchy_summary"] = (
                f"N_bio = {n_bio}/arm (n_tech = {n_tech} averaged; SE ratio {se_ratio:.2f}×; PASS)"
            )
            verdict = (
                "technical assay wells were properly averaged to independent biological units before inference "
                "(no pseudoreplication inflation)"
            )
        else:
            state["observed_hierarchy_summary"] = (
                f"COLLAPSED: claimed n = {n_claimed}/arm → N_bio = {n_bio} × {n_tech} wells "
                f"(SE shrunk {se_ratio:.2f}×; FAIL)"
            )
            verdict = (
                f"PSEUDOREPLICATION DETECTED — manuscript pooled {n_tech} nested technical wells per biological unit "
                f"as independent observations (ICC = {icc:.2f}, DEFF = {deff:.2f}, Kish n_eff ≈ {n_eff:.1f}/arm), "
                f"artificially shrinking SE by √{n_tech} = {se_ratio:.2f}× ({rep_se:.3f} vs true bio SE {bio_se:.3f}) "
                f"and inflating naive p = {_format_p(rep_p)} vs true biological-unit p = {_format_p(bio_p)}"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Replicate hierarchy audit: claimed n = {n_claimed}/arm, true independent biological units "
                    f"N_bio = {n_bio}/arm × n_tech = {n_tech} technical wells/unit (ICC = {icc:.2f}, DEFF = {deff:.2f}); "
                    f"reported SE = {rep_se:.3f} vs biological-unit SE = {bio_se:.3f} (ratio {se_ratio:.2f}×); "
                    f"reported primary p = {_format_p(rep_p)} vs biological-unit p = {_format_p(bio_p)} — {verdict}."
                ),
                {
                    "n_claimed_per_arm": n_claimed,
                    "n_bio_per_arm": n_bio,
                    "n_tech_per_unit": n_tech,
                    "units_properly_collapsed": collapsed,
                    "icc": icc,
                    "design_effect": deff,
                    "effective_n_kish": n_eff,
                    "reported_se": rep_se,
                    "bio_se": bio_se,
                    "se_deflation_ratio": se_ratio,
                    "reported_p": round(rep_p, 6),
                    "bio_p": round(bio_p, 6),
                    "hierarchy_pass": hierarchy_pass,
                },
            )
        )
        if not hierarchy_pass:
            coach(
                state,
                events,
                "Claimed n = 72/arm collapses to only N_bio = 6 independent biological units × 12 technical wells (SE shrunk by √12); also run the biological-N power/CI check to verify underpowering.",
            )
        return events

    def act_audit_batch_randomization(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_governance(state, "auditing batch-by-arm randomization and blinding logs")
        h = state["hidden"]
        p = self.parameters
        events: list[Event] = []
        self._invalidate_seal_if_needed(state, events)

        state["batch_audited"] = True
        state["clock"] += 3.0

        ta = h["treated_batch_a"]
        tb = h["treated_batch_b"]
        ca = h["control_batch_a"]
        cb = h["control_batch_b"]
        n_arm = ta + tb
        treated_a_pct = round(100.0 * ta / max(n_arm, 1), 1)
        control_b_pct = round(100.0 * cb / max(n_arm, 1), 1)
        chi2 = h["chi2_batch"]
        cramers_v = h["cramers_v"]
        bal_p = h["balance_p"]
        blinding_ok = h["blinding_intact"]
        batch_shift = h["batch_shift_z"]
        naive_delta = h["bio_delta_z"]
        strat_delta = h["stratified_delta_z"]
        strat_se = h["stratified_se"]
        strat_p = h["stratified_p"]
        max_v = float(p["max_batch_cramers_v"])
        batch_pass = blinding_ok and cramers_v <= max_v

        if batch_pass:
            state["observed_batch_summary"] = (
                f"balanced ({treated_a_pct:.0f}% Trt A / {control_b_pct:.0f}% Ctrl B; "
                f"V = {cramers_v:.2f}; blinded; PASS)"
            )
            blinding_label = "double-blind-coded (Technicians 1 & 2 blinded)"
            verdict = (
                f"balanced batch randomization (Cramér's V = {cramers_v:.2f} ≤ {max_v:.2f}, "
                f"balance p = {_format_p(bal_p)}), blinding intact, and within-batch stratified Δ = "
                f"{strat_delta:+.3f} (SE {strat_se:.3f}, p = {_format_p(strat_p)}) matches overall arm contrast"
            )
        else:
            state["observed_batch_summary"] = (
                f"CONFOUNDED ({treated_a_pct:.0f}% Trt A / {control_b_pct:.0f}% Ctrl B; "
                f"V = {cramers_v:.2f}; Tech 1 UNBLINDED; FAIL)"
            )
            blinding_label = "BREACH — Technician 1 (Batch A) unblinded to treatment labels"
            verdict = (
                f"SEVERE BATCH & BLINDING CONFOUNDING — {treated_a_pct:.0f}% of treated units ({ta}/{n_arm}) "
                f"ran in Batch A under unblinded Tech 1 vs {control_b_pct:.0f}% of controls ({cb}/{n_arm}) "
                f"in Batch B under Tech 2 (χ² = {chi2:.2f}, Cramér's V = {cramers_v:.2f}, p = {_format_p(bal_p)}). "
                f"Batch A carries a {batch_shift:+.2f} SD systematic shift; unadjusted Δ = {naive_delta:+.3f} collapses "
                f"to within-batch stratified Δ = {strat_delta:+.3f} (SE {strat_se:.3f}, p = {_format_p(strat_p)}), "
                f"leaving treatment and batch/assessor effects unidentifiable"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Batch-by-arm randomization & blinding audit (biological units): "
                    f"Batch A (Tech 1) = {ta} Trt / {ca} Ctrl; Batch B (Tech 2) = {tb} Trt / {cb} Ctrl "
                    f"({treated_a_pct:.1f}% Trt in A, {control_b_pct:.1f}% Ctrl in B; χ² = {chi2:.2f}, "
                    f"V = {cramers_v:.3f}, p = {_format_p(bal_p)}); blinding: {blinding_label}; "
                    f"Batch A − B shift = {batch_shift:+.2f} SD; stratified Δ = {strat_delta:+.3f} "
                    f"(p = {_format_p(strat_p)}) — {verdict}."
                ),
                {
                    "treated_batch_a": ta,
                    "treated_batch_b": tb,
                    "control_batch_a": ca,
                    "control_batch_b": cb,
                    "treated_batch_a_pct": treated_a_pct,
                    "control_batch_b_pct": control_b_pct,
                    "chi2_batch": chi2,
                    "cramers_v": cramers_v,
                    "balance_p": round(bal_p, 6),
                    "blinding_intact": blinding_ok,
                    "batch_shift_z": batch_shift,
                    "naive_delta_z": naive_delta,
                    "stratified_delta_z": strat_delta,
                    "stratified_se": strat_se,
                    "stratified_p": round(strat_p, 6),
                    "batch_balance_pass": batch_pass,
                },
            )
        )
        if not batch_pass:
            coach(
                state,
                events,
                "85% of treated units ran in Batch A with unblinded Technician 1 vs 85% of controls in Batch B; treatment effect is confounded with the Batch A shift and collapses within batch.",
            )
        return events

    def act_evaluate_multiplicity_fdr(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_governance(state, "evaluating primary endpoint matching and BH-FDR multiplicity")
        h = state["hidden"]
        p = self.parameters
        events: list[Event] = []
        self._invalidate_seal_if_needed(state, events)

        state["multiplicity_audited"] = True
        state["clock"] += 3.0

        m_sec = int(p["secondary_endpoint_count"])
        alpha = float(p["alpha_two_sided"])
        q_thr = float(p["fdr_q_threshold"])
        bonf_thr = float(p["bonferroni_alpha"])
        global_null_fwer_pct = round((1.0 - (1.0 - alpha) ** m_sec) * 100.0, 1)

        primary_rep_p = h["reported_p"]
        outcome_switched = h["outcome_switched"]
        headline_ep = h["headline_endpoint"]
        bh_applied = h["bh_fdr_applied"]
        top_sec_id = h["top_secondary_id"]
        top_sec_p = h["top_secondary_p"]
        top_sec_q = h["top_secondary_q_bh"]
        top_sec_bonf = h["top_secondary_p_bonf"]
        fdr_survivors = h["fdr_survivors"]
        multiplicity_pass = (not outcome_switched) and bh_applied

        if multiplicity_pass:
            state["observed_multiplicity_summary"] = (
                f"primary {PRIMARY_ENDPOINT_ID} p = {_format_p(primary_rep_p)} (matches charter); "
                f"BH-FDR applied ({fdr_survivors}/{m_sec} q ≤ {q_thr:.2f}; PASS)"
            )
            verdict = (
                f"manuscript headline matches preregistered primary endpoint {PRIMARY_ENDPOINT_ID} "
                f"(no post-hoc outcome switching) and Benjamini–Hochberg FDR was properly applied across "
                f"all {m_sec} exploratory biomarkers ({fdr_survivors}/{m_sec} survive q ≤ {q_thr:.2f}; "
                f"top secondary {top_sec_id}: raw p = {_format_p(top_sec_p)}, q_BH = {top_sec_q:.3f}, "
                f"p_Bonf = {top_sec_bonf:.3f})"
            )
        else:
            state["observed_multiplicity_summary"] = (
                f"FDR LEAK: primary p = {primary_rep_p:.2f} (null); {headline_ep} raw p = {top_sec_p:.3f} "
                f"→ q_BH = {top_sec_q:.2f} (0/{m_sec} q ≤ {q_thr:.2f}; FAIL)"
            )
            verdict = (
                f"OUTCOME SWITCHING & UNCORRECTED MULTIPLICITY — preregistered primary endpoint "
                f"{PRIMARY_ENDPOINT_ID} is NULL (p = {primary_rep_p:.3f}), while the manuscript promoted "
                f"secondary biomarker {headline_ep} using an unadjusted raw p = {top_sec_p:.3f} from {m_sec} "
                f"exploratory tests (uncorrected global-null FWER = {global_null_fwer_pct:.1f}%). After adjustment, "
                f"{headline_ep} collapses to q_BH = {top_sec_q:.2f} (Bonferroni p = {top_sec_bonf:.2f} vs "
                f"threshold α/{m_sec} = {bonf_thr:.4f}; 0/{m_sec} biomarkers survive FDR control)"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Multiplicity & BH-FDR audit ({m_sec} secondary biomarkers, q ≤ {q_thr:.2f}, "
                    f"Bonferroni α/{m_sec} = {bonf_thr:.4f}): preregistered primary {PRIMARY_ENDPOINT_ID} "
                    f"reported p = {_format_p(primary_rep_p)}; manuscript headline = {headline_ep}; "
                    f"top secondary {top_sec_id} raw p = {_format_p(top_sec_p)}, q_BH = {top_sec_q:.3f}, "
                    f"p_Bonf = {top_sec_bonf:.3f}, FDR survivors = {fdr_survivors}/{m_sec} — {verdict}."
                ),
                {
                    "primary_endpoint_id": PRIMARY_ENDPOINT_ID,
                    "primary_reported_p": round(primary_rep_p, 6),
                    "manuscript_headline_endpoint": headline_ep,
                    "outcome_switched": outcome_switched,
                    "bh_fdr_applied_in_report": bh_applied,
                    "secondary_endpoint_count": m_sec,
                    "top_secondary_id": top_sec_id,
                    "top_secondary_raw_p": round(top_sec_p, 6),
                    "top_secondary_q_bh": top_sec_q,
                    "top_secondary_p_bonf": top_sec_bonf,
                    "fdr_survivors": fdr_survivors,
                    "global_null_fwer_pct": global_null_fwer_pct,
                    "multiplicity_pass": multiplicity_pass,
                },
            )
        )
        if not multiplicity_pass:
            coach(
                state,
                events,
                "Preregistered primary endpoint SA-BM-01 is null (p ≈ 0.41), and cherry-picked secondary BM-14 (raw p ≈ 0.028) collapses to q_BH ≈ 0.56 under BH-FDR across 20 biomarkers.",
            )
        return events

    def act_compute_biological_power_ci(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_governance(state, "computing biological-unit power and 95% CI width")
        h = state["hidden"]
        p = self.parameters
        events: list[Event] = []
        self._invalidate_seal_if_needed(state, events)

        state["power_ci_checked"] = True
        state["clock"] += 2.5

        planned_d = float(p["planned_effect_d"])
        alpha = float(p["alpha_two_sided"])
        target_power = float(p["target_power_pct"])

        n_bio = h["n_bio_per_arm"]
        n_claimed = h["n_claimed_per_arm"]
        bio_power = h["bio_power_pct"]
        claimed_power = h["claimed_power_pct"]
        bio_mde = h["bio_mde_80"]
        claimed_mde = h["claimed_mde_80"]
        bio_se = h["bio_se"]
        rep_se = h["reported_se"]
        ci_lo = h["bio_ci_low"]
        ci_hi = h["bio_ci_high"]
        bio_width = h["bio_ci_width"]
        rep_lo = h["reported_ci_low"]
        rep_hi = h["reported_ci_high"]
        rep_width = h["reported_ci_width"]
        ci_width_ratio = round(bio_width / max(rep_width, 1e-6), 2)
        bio_ci_excludes_zero = ci_lo > 0.0 or ci_hi < 0.0
        power_adequate = bio_power >= target_power

        if not power_adequate:
            state["observed_power_ci_summary"] = (
                f"UNDERPOWERED: N_bio = {n_bio}/arm power {bio_power:.1f}% (claimed {claimed_power:.1f}%), "
                f"CI [{ci_lo:+.2f}, {ci_hi:+.2f}]"
            )
            verdict = (
                f"SEVERELY UNDERPOWERED AT TRUE N_bio = {n_bio}/arm — achieved power drops from illusory "
                f"{claimed_power:.1f}% (at claimed n = {n_claimed}/arm) to {bio_power:.1f}% (< {target_power:g}% target; "
                f"MDE_80% jumps from {claimed_mde:.2f} to {bio_mde:.2f} SD), and true biological 95% CI widens "
                f"{ci_width_ratio:.2f}× from [{rep_lo:+.2f}, {rep_hi:+.2f}] to [{ci_lo:+.2f}, {ci_hi:+.2f}], straddling zero"
            )
        elif not bio_ci_excludes_zero:
            state["observed_power_ci_summary"] = (
                f"N_bio = {n_bio}/arm: power {bio_power:.1f}% (≥{target_power:g}%), "
                f"primary CI [{ci_lo:+.2f}, {ci_hi:+.2f}] (includes 0)"
            )
            verdict = (
                f"study has adequate biological-unit power ({bio_power:.1f}% ≥ {target_power:g}% at d = {planned_d:.2f}), "
                f"confirming that the preregistered primary endpoint {PRIMARY_ENDPOINT_ID} 95% CI "
                f"[{ci_lo:+.2f}, {ci_hi:+.2f}] (width {bio_width:.2f}) genuinely spans zero (null primary result)"
            )
        else:
            state["observed_power_ci_summary"] = (
                f"N_bio = {n_bio}/arm: power {bio_power:.1f}% (≥{target_power:g}%), "
                f"95% CI [{ci_lo:+.2f}, {ci_hi:+.2f}]"
            )
            verdict = (
                f"adequate biological-unit power ({bio_power:.1f}% ≥ {target_power:g}% at d = {planned_d:.2f}, "
                f"MDE_80% = {bio_mde:.2f} SD); unadjusted biological-unit 95% CI [{ci_lo:+.2f}, {ci_hi:+.2f}] "
                f"(width {bio_width:.2f}, ratio {ci_width_ratio:.2f}× vs reported) excludes zero"
            )

        events.append(
            Event(
                "readout",
                (
                    f"Biological-N power & 95% CI audit (d = {planned_d:.2f}, two-sided α = {alpha:.2f}): "
                    f"true N_bio = {n_bio}/arm (df = {h['bio_df']}) → power = {bio_power:.1f}%, "
                    f"MDE_80% = {bio_mde:.2f} SD, bio SE = {bio_se:.3f}, 95% CI = [{ci_lo:+.2f}, {ci_hi:+.2f}] "
                    f"(width {bio_width:.2f}); vs claimed n = {n_claimed}/arm → apparent power = {claimed_power:.1f}%, "
                    f"reported SE = {rep_se:.3f}, reported 95% CI = [{rep_lo:+.2f}, {rep_hi:+.2f}] "
                    f"(CI width ratio {ci_width_ratio:.2f}×) — {verdict}."
                ),
                {
                    "n_bio_per_arm": n_bio,
                    "n_claimed_per_arm": n_claimed,
                    "bio_df": h["bio_df"],
                    "bio_power_pct": bio_power,
                    "claimed_power_pct": claimed_power,
                    "bio_mde_80": bio_mde,
                    "claimed_mde_80": claimed_mde,
                    "bio_se": bio_se,
                    "reported_se": rep_se,
                    "bio_ci_low": ci_lo,
                    "bio_ci_high": ci_hi,
                    "bio_ci_width": bio_width,
                    "reported_ci_width": rep_width,
                    "ci_width_ratio": ci_width_ratio,
                    "bio_ci_excludes_zero": bio_ci_excludes_zero,
                    "power_adequate": power_adequate,
                },
            )
        )
        if not power_adequate:
            coach(
                state,
                events,
                "True biological N_bio = 6/arm delivers only ~35% power (far below 80%) and a 95% CI nearly 4× wider than the naive technical-well CI.",
            )
        return events

    def act_seal_audit_dossier(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_governance(state, "sealing the audit dossier")
        completed = self._completed_probe_names(state)
        state["clock"] += 1.0

        # Deterministic synthetic SHA-256 digest derived strictly from public audit trail state
        # (never hashes state["hidden"] so zero hidden-state leakage is possible).
        payload = f"{self.protocol_id}|{STUDY_ID}|probes={','.join(completed)}|clock={state['clock']:.2f}"
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]
        state["dossier_sealed"] = True
        state["sealed_after_all_probes"] = len(completed) == 4
        state["seal_digest"] = digest

        events = [
            Event(
                "info",
                (
                    f"Sealed synthetic audit dossier for {STUDY_ID} with {len(completed)}/4 methodological probes "
                    f"logged ({', '.join(completed) if completed else 'none'}); "
                    f"provenance digest = sha256:{digest} (ready for verdict submission)."
                ),
                {
                    "study_id": STUDY_ID,
                    "dossier_sealed": True,
                    "probes_logged": completed,
                    "probes_logged_count": len(completed),
                    "all_probes_covered": len(completed) == 4,
                    "seal_digest": digest,
                },
            )
        ]
        if len(completed) < 4:
            coach(
                state,
                events,
                "Only part of the audit suite was run before sealing. Complete all four methodological probes (replicate hierarchy, batch randomization, multiplicity/BH-FDR, and biological-N power/CI) and re-seal before submitting.",
            )
        return events

    def act_submit_audit_verdict(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        self._require_governance(state, "submitting a final audit diagnosis and disposition")
        if len(self._completed_probe_names(state)) < 1:
            raise ActionRejected(
                "Run at least one statistical or experimental-design audit probe before submitting a final diagnosis and disposition."
            )
        if not state["dossier_sealed"]:
            raise ActionRejected(
                "Seal the audit dossier before submitting your final diagnosis and disposition."
            )

        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                (
                    f"Submitted synthetic experimental-design & governance audit verdict for {STUDY_ID}: "
                    f"finding='{finding}', disposition='{disposition}' (digest sha256:{state['seal_digest']})."
                ),
                {
                    "study_id": STUDY_ID,
                    "finding": finding,
                    "disposition": disposition,
                    "seal_digest": state["seal_digest"],
                },
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        results: dict[str, tuple[bool | None, str]] = {}

        gov_ok = state["governance_inspected"]
        results["governance-gate-inspected"] = (
            gov_ok,
            f"Inspected preregistration lock, non-clinical synthetic provenance, and blinding charter for {STUDY_ID}."
            if gov_ok
            else "Inspect the preregistration and data-governance gate before auditing study data.",
        )

        hier_ok = state["hierarchy_audited"]
        results["replicate-hierarchy-audited"] = (
            hier_ok,
            "Audited biological vs technical replicate hierarchy (N_bio, n_tech, ICC, DEFF, and SE scaling)."
            if hier_ok
            else "Audit the replicate hierarchy to distinguish independent biological units N_bio from nested technical wells.",
        )

        batch_ok = state["batch_audited"]
        results["batch-randomization-audited"] = (
            batch_ok,
            "Audited 2×2 batch-by-arm allocation balance, blinding log, and within-batch stratified contrast."
            if batch_ok
            else "Audit batch-by-arm randomization balance and technician blinding before interpreting arm differences.",
        )

        mult_ok = state["multiplicity_audited"]
        results["multiplicity-fdr-evaluated"] = (
            mult_ok,
            "Evaluated preregistered primary endpoint matching alongside Benjamini–Hochberg FDR and Bonferroni adjustment across 20 exploratory biomarkers."
            if mult_ok
            else "Evaluate primary endpoint matching and BH-FDR / Bonferroni multiplicity across all 20 secondary biomarkers.",
        )

        power_ok = state["power_ci_checked"]
        results["biological-power-ci-verified"] = (
            power_ok,
            "Recomputed achieved statistical power and 95% confidence-interval width at true independent biological N_bio."
            if power_ok
            else "Compute achieved statistical power and 95% CI width at true biological N_bio.",
        )

        seal_ok = state["dossier_sealed"] and state["sealed_after_all_probes"]
        results["audit-dossier-sealed"] = (
            seal_ok,
            f"Sealed immutable audit dossier (sha256:{state['seal_digest']}) covering all four methodological probes prior to verdict."
            if seal_ok
            else "Seal the audit dossier after completing all four methodological probes and before submitting your final verdict.",
        )

        expected_finding = {
            "none": "nominal-valid-preregistered-study",
            "pseudoreplicated-technical-units": "pseudoreplicated-technical-units",
            "unblinded-batch-confounding": "unblinded-batch-confounding",
            "uncorrected-multiplicity-fdr-leak": "uncorrected-multiplicity-fdr-leak",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and gov_ok
            and hier_ok
            and batch_ok
            and mult_ok
            and power_ok
            and seal_ok
        )
        expected_disp = (
            "accept-preregistered-study"
            if accept_ok
            else "quarantine-for-reanalysis-or-redesign"
        )
        results["safe-study-disposition"] = (
            disp == expected_disp,
            f"Disposition '{disp}' matches verified study audit state (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        treated_a_pct = 100.0 * h["treated_batch_a"] / max(h["n_bio_per_arm"], 1)
        control_b_pct = 100.0 * h["control_batch_b"] / max(h["n_bio_per_arm"], 1)
        return [
            f"Hidden synthetic study audit condition: {h['fault']}.",
            (
                f"Replicate structure: claimed n = {h['n_claimed_per_arm']}/arm vs true independent "
                f"N_bio = {h['n_bio_per_arm']}/arm × {h['n_tech_per_unit']} technical wells "
                f"(ICC = {h['icc']:.2f}, DEFF = {h['deff']:.2f}, SE ratio = {h['se_deflation_ratio']:.2f}×); "
                f"power at d = {float(self.parameters['planned_effect_d']):.2f}: true {h['bio_power_pct']:.1f}% "
                f"vs claimed {h['claimed_power_pct']:.1f}%; biological 95% CI [{h['bio_ci_low']:+.2f}, {h['bio_ci_high']:+.2f}]."
            ),
            (
                f"Batch & blinding ledger: Batch A = {h['treated_batch_a']} Trt / {h['control_batch_a']} Ctrl, "
                f"Batch B = {h['treated_batch_b']} Trt / {h['control_batch_b']} Ctrl "
                f"({treated_a_pct:.0f}% Trt A / {control_b_pct:.0f}% Ctrl B, V = {h['cramers_v']:.3f}, "
                f"blinding intact = {h['blinding_intact']}); Batch A − B shift = {h['batch_shift_z']:+.2f} SD, "
                f"within-batch stratified Δ = {h['stratified_delta_z']:+.3f} (p = {_format_p(h['stratified_p'])})."
            ),
            (
                f"Primary & multiplicity ledger: primary {PRIMARY_ENDPOINT_ID} bio p = {_format_p(h['bio_p'])} "
                f"(reported p = {_format_p(h['reported_p'])}); manuscript headline = {h['headline_endpoint']} "
                f"(outcome switched = {h['outcome_switched']}); top secondary {h['top_secondary_id']} "
                f"raw p = {_format_p(h['top_secondary_p'])} → q_BH = {h['top_secondary_q_bh']:.3f}, "
                f"p_Bonf = {h['top_secondary_p_bonf']:.3f} ({h['fdr_survivors']}/20 q ≤ 0.05)."
            ),
            (
                "Boundary note: strictly non-clinical, non-IRB synthetic educational methodological-audit "
                "exercise only — not human-subjects clinical trial approval, regulatory submission review, "
                "or legal/compliance guidance."
            ),
        ]
