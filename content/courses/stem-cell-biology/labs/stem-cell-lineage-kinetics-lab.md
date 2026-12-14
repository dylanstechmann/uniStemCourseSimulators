# Virtual Lab: Stem-Cell Branching Probability, Neutral-Drift Fixation, and RNA Velocity Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every clone identifier, division probability, niche count, RNA count, and rate parameter in [lineage-kinetics-traces.csv](/api/v1/courses/stem-cell-biology/resources/labs/lineage-kinetics-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, wet-lab protocol, or clinical claim.

## 1. Experimental Question and Learning Objectives

Modern clonal stem-cell profiling combines three distinct quantitative modalities: **stochastic branching probabilities** ($p, r, q$) governing self-renewal vs. differentiation, **spatial niche neutral-drift kinetics** ($N_{\text{eff}}, \lambda_{\text{rep}}$) governing monoclonal conversion, and **single-cell RNA velocity** ($u, s, \beta, \gamma$) estimating instantaneous transcriptional directionality. When these channels are reported together across synthetic clones `SC01` through `SC06`, how do we verify internal mathematical consistency, isolate channel-reconciliation mismatches, and preserve unrecorded unknowns without silent zero imputation?

By completing this virtual lab, you will:
1. Compute mean stem-cell offspring per division ($\mu$), net branching margin ($p - q$), single-founder extinction probability ($\pi_{\text{ext}}$), and single-division variance ($\sigma^2$) across synthetic clonal records.
2. Calculate neutral-drift monoclonal fixation probability ($1/N_{\text{eff}}$) and conditional mean fixation time ($\tau_{\text{fix}}$) in a 1D equipotent niche ring.
3. Recompute RNA velocity ($v = \beta u - \gamma s$) from unspliced/spliced counts and kinetic constants, flag reported-velocity discrepancies (`SC04`), and preserve explicitly unrecorded RNA channels (`SC05`) rather than substituting zero.

## 2. Dataset and Data Dictionary

Download [lineage-kinetics-traces.csv](/api/v1/courses/stem-cell-biology/resources/labs/lineage-kinetics-traces.csv) and inspect a preserved copy. Confirm there are **6** unique rows (`SC01` through `SC06`) and **14** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_clone` | string | Synthetic record and clone identifiers (`Fictional-Clone-S1..S6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `p_sym_self`, `r_asym`, `q_sym_diff` | probability | Symmetric self-renewal ($p$), asymmetric ($r$), and symmetric differentiation ($q$) probabilities ($p+r+q=1$) |
| `n_eff_niches`, `rep_rate_per_day` | count, $\text{d}^{-1}$ | Effective 1D niche stem-cell ring size ($N_{\text{eff}}$) and symmetric replacement rate ($\lambda_{\text{rep}}$) |
| `unspliced_u`, `spliced_s` | counts | Synthetic nascent unspliced ($u$) and mature spliced ($s$) mRNA counts; blank in `SC05` means unrecorded |
| `beta_splicing_per_h`, `gamma_decay_per_h` | $\text{h}^{-1}$ | First-order splicing rate constant ($\beta$) and spliced degradation rate ($\gamma$) |
| `reported_velocity_per_h` | $\text{h}^{-1}$ | Reported velocity channel for consistency comparison; blank in `SC05` means unrecorded |
| `evidence_status` | string | `complete`, `velocity-reconciliation-mismatch`, or `rna-velocity-unrecorded` |

Note that rows `SC01` through `SC06` represent **correlated scenario checks from a shared synthetic model generator**—they are not independent biological replicates, and computing pooled averages across mismatched or unrecorded rows is invalid.

## 3. Governing Equations

1. **Markov branching balance and extinction probability:**
   $$\mu = 2p + r = 1 + (p - q), \qquad \sigma^2 = p + q - (p - q)^2, \qquad \pi_{\text{ext}} = \min\!\left(1, \frac{q}{p}\right).$$
2. **1D neutral-drift ring fixation probability and conditional mean fixation time:**
   $$P_{\text{fix}} = \frac{1}{N_{\text{eff}}}, \qquad \tau_{\text{fix}} = \frac{N_{\text{eff}}^2 - 1}{6\,\lambda_{\text{rep}}} \quad [\text{d}].$$
3. **Instantaneous RNA velocity (when $u$ and $s$ are recorded):**
   $$v_{\text{calc}} = \beta u - \gamma s \quad [\text{h}^{-1}].$$

## 4. Worked Reconciliation of Record `SC01`

For `SC01` (`Fictional-Clone-S1`):
- **Branching metrics:** $p = 0.35$, $r = 0.40$, $q = 0.25$ (sum $= 1.00$). Mean stem offspring is $\mu = 1 + (0.35 - 0.25) = 1.10$ (supercritical), variance is $\sigma^2 = 0.35 + 0.25 - 0.10^2 = 0.5900$, and single-founder extinction probability is $\pi_{\text{ext}} = 0.25 / 0.35 = 0.7143$.
- **Neutral drift:** With $N_{\text{eff}} = 12$ and $\lambda_{\text{rep}} = 0.20\text{ d}^{-1}$, $P_{\text{fix}} = 1/12 = 0.08333$ and conditional mean fixation time is:
  $$\tau_{\text{fix}} = \frac{12^2 - 1}{6 \times 0.20} = \frac{143}{1.20} = 119.17\text{ d}.$$
- **RNA velocity:** With $u = 18.0$, $s = 24.0$, $\beta = 1.50\text{ h}^{-1}$, and $\gamma = 0.75\text{ h}^{-1}$:
  $$v_{\text{calc}} = 1.50(18.0) - 0.75(24.0) = 27.0 - 18.0 = +9.00\text{ h}^{-1},$$
  matching `reported_velocity_per_h = 9.00` identically (`complete`).

## 5. Analysis Sequence and Self-Check

1. Recompute $\mu$, $\sigma^2$, and $\pi_{\text{ext}}$ for all six rows (`SC01`–`SC06`), identifying which clones are supercritical (`SC01`, `SC03`, `SC05`), homeostatic critical (`SC02`, `SC04`), or subcritical (`SC06`).
2. Recompute $P_{\text{fix}}$ and $\tau_{\text{fix}}$ for all six rows.
3. Recompute $v_{\text{calc}} = \beta u - \gamma s$ for every row with recorded $u$ and $s$ (`SC01`–`SC04`, `SC06`). Verify why `SC04` fails reconciliation ($v_{\text{calc}} = 1.25(16.0) - 0.50(28.0) = +6.00\text{ h}^{-1}$ vs. `reported_velocity_per_h = -4.00\text{ h}^{-1}$), indicating a sign-inversion or kinetic-regime artifact rather than transcriptional repression.
4. Keep `SC05` explicitly marked as `rna-velocity-unrecorded` because `unspliced_u`, `spliced_s`, and `reported_velocity_per_h` are blank—never impute zero counts to compute $v = 0$.
5. Complete the public formative checks in **Practice gradebook** (`Virtual lab: stem-cell branching probability, neutral-drift fixation, and RNA velocity reconciliation`).

## 6. Limits and Provenance

All clone parameters and RNA counts are synthetic mathematical inputs with zero sequencing dropout noise, zero cell-cycle phase confounding, and idealized constant kinetic rates. This virtual lab supplies no wet-lab protocol, sequencing library recipe, or clinical inference. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
