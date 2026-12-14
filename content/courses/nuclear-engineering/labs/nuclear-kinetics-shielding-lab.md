# Virtual Lab: Synthetic Criticality, Inhour Kinetics, and Gamma-Shielding Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every core geometry, reactivity insertion, period trace, and gamma flux value in [kinetics-shielding-traces.csv](/api/v1/courses/nuclear-engineering/resources/labs/kinetics-shielding-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real reactor measurement, operational startup procedure, or regulatory safety evaluation.

## 1. Investigation Question and Learning Objectives

Multi-channel nuclear physics diagnostics combine static core criticality ($k_{\text{eff}}$), dynamic step-reactivity transients (prompt jump and asymptotic reactor period $T$), and ex-core broad-beam gamma shielding measurements ($\phi_{\text{tot}}$). When synthetic traces `NE01` through `NE06` are logged across two correlated parameter sweeps (`alpha-sweep` and `beta-sweep`), how do we reconcile predicted models against recorded channels while preserving missing measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute bare modified one-group criticality $k_{\text{eff}}$ and reactivity margins from $k_\infty$, $M^2$, and geometric buckling $B_g^2$.
2. Verify dynamic step-reactivity consistency between prompt-jump amplitude $n(0^+)/n_0$ and the one-group delayed-asymptotic inhour period $T$, flagging kinetic mismatches.
3. Reconcile broad-beam point-kernel gamma transmission $\phi_{\text{tot}} = \phi_0 B e^{-\mu x}$ while preserving blank unrecorded channels and non-independent correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [kinetics-shielding-traces.csv](/api/v1/courses/nuclear-engineering/resources/labs/kinetics-shielding-traces.csv) and work on a preserved copy. Confirm **6** rows (`NE01` through `NE06`) and **18** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_core` | string | Synthetic trace and core identifiers (`Synthetic-Core-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `alpha-sweep` (`NE01..NE03`) and `beta-sweep` (`NE04..NE06`) are correlated sweeps, not independent replicates |
| `k_inf`, `migration_area_cm2`, `buckling_cm2` | dimensionless, $\text{cm}^2$, $\text{cm}^{-2}$ | Core multiplication $k_\infty$, migration area $M^2$, and geometric buckling $B_g^2$ |
| `beta_eff`, `lambda_bar_per_s`, `step_reactivity_pcm` | dimensionless, $\text{s}^{-1}$, $\text{pcm}$ | Delayed fraction $\beta_{\text{eff}}$, effective decay constant $\bar{\lambda}$, and step insertion $\rho_0$ ($1\text{ pcm} = 10^{-5}$) |
| `measured_prompt_jump_ratio`, `measured_period_s` | dimensionless, $\text{s}$ | Recorded prompt-jump ratio $n(0^+)/n_0$ and asymptotic period $T$ |
| `incident_gamma_flux_cm2_s`, `shield_mu_per_cm`, `shield_thickness_cm`, `buildup_factor` | $\text{cm}^{-2}\cdot\text{s}^{-1}$, $\text{cm}^{-1}$, $\text{cm}$, dimensionless | Incident flux $\phi_0$, attenuation $\mu$, thickness $x$, and buildup $B$ |
| `transmitted_gamma_flux_cm2_s` | $\text{cm}^{-2}\cdot\text{s}^{-1}$ | Transmitted flux $\phi_{\text{tot}}$; blank in `NE05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `inhour-period-mismatch`, or `shielding-channel-unrecorded` |

## 3. Governing Equations

1. **Modified one-group criticality:**
   $$k_{\text{eff}} = \frac{k_\infty}{1 + M^2 B_g^2}.$$
2. **Prompt-jump ratio and delayed-asymptotic inhour period ($\rho_0 = \text{pcm} \times 10^{-5} < \beta_{\text{eff}}$, $\Lambda \to 0$ limit):**
   $$\frac{n(0^+)}{n_0} = \frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho_0}, \qquad T_{\text{pred}} = \frac{\beta_{\text{eff}} - \rho_0}{\bar{\lambda}\,\rho_0} \quad [\text{s}].$$
3. **Broad-beam gamma transmission:**
   $$\phi_{\text{tot,pred}} = \phi_0\,B\,e^{-\mu x} \quad [\text{cm}^{-2}\cdot\text{s}^{-1}].$$

## 4. Worked Reconciliation of Record `NE01`

For `NE01` (`Synthetic-Core-A1`, part of `alpha-sweep`):
- **Criticality:** $k_{\text{eff}} = \frac{1.240}{1 + 60.0 \times 0.00320} = \frac{1.240}{1.192} = 1.04027$.
- **Kinetics:** With $\rho_0 = 130.0 \times 10^{-5} = 0.00130$ and $\beta_{\text{eff}} = 0.00650$:
  $$\frac{n(0^+)}{n_0} = \frac{0.00650}{0.00650 - 0.00130} = 1.2500, \qquad T_{\text{pred}} = \frac{0.00520}{0.080 \times 0.00130} = 50.00\text{ s}.$$
  Both match the recorded trace values identically.
- **Gamma shielding:** $\mu x = 0.420 \times 12.0 = 5.040$, so:
  $$\phi_{\text{tot,pred}} = 1.00 \times 10^8 \times 4.50 \times e^{-5.040} = 4.50 \times 10^8 \times 6.4737 \times 10^{-3} = 2.9132 \times 10^6\text{ cm}^{-2}\cdot\text{s}^{-1}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $k_{\text{eff}}$, prompt jump, and $T_{\text{pred}}$ for all six records (`NE01`–`NE06`). Explain why `NE04` fails dynamic consistency: its prompt jump ($1.2500$) matches $\rho_0 = 140\text{ pcm}$ ($\rho_{\$} = \$0.200$), yet its recorded period ($112.94\text{ s}$) is $2.40\times$ slower than $T_{\text{pred}} = 47.06\text{ s}$, indicating an unmodeled delayed-precursor weighting shift or dynamic feedback drift.
2. Recompute $\phi_{\text{tot,pred}}$ where transmitted flux exists (`NE01`–`NE04`, `NE06`), and leave `NE05` explicitly flagged as unrecorded rather than substituting zero transmission (which would falsely imply infinite shielding).
3. Note that `NE01`–`NE03` (`alpha-sweep`) share identical $(k_\infty, M^2, \beta_{\text{eff}}, \bar{\lambda})$ and cannot be treated as independent statistical samples of core physics.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic criticality, inhour kinetics, and gamma-shielding`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero instrumentation noise or operational control coupling. This lab provides no reactor startup protocol, radiation detector calibration procedure, or regulatory safety compliance claim. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
