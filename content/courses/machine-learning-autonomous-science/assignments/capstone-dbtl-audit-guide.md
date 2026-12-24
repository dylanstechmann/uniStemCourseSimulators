# Capstone Project Guide: Synthetic DBTL Surrogate, Calibration & Stopping-Budget Audit

## Project purpose

This optional, ungraded capstone integrates the course's supervised learning, Gaussian process uncertainty, Bayesian optimization acquisition, probability calibration, distribution-shift auditing, and experimental stopping-budget methods into one end-to-end synthetic audit. The scenario is a fictional autonomous assay optimization campaign evaluating candidate surrogate pipelines proposing the next synthetic plate round. No real wet-lab facility, robotic liquid handler, chemical synthesis procedure, or clinical diagnostic system is represented. The deliverable is a quantitative screening table, sensitivity/identifiability analysis, and honest scope-boundary memo—not authorization to execute physical lab automation or clinical decisions.

## Data and provenance

Two synthetic CSV files support the capstone audit:
- `assignments/capstone-rehearsal.csv` holds two rehearsal candidates (`R_ML_1` and `R_ML_2`) paired with the separate step-by-step reference calculation in `assignments/capstone-worked-example.md`.
- `assessment-specs/dbtl-audit-candidates.csv` holds four independent evaluation candidates (`P_ML_1` through `P_ML_4`).

Both files share identical columns: `candidate_id`, `data_status`, `val_mse`, `val_n`, `gp_prior_var`, `gp_info_gain`, `gp_mean`, `incumbent_best`, `ucb_kappa`, `ece_bins_n1`, `ece_gap1`, `ece_bins_n2`, `ece_gap2`, `ece_bins_n3`, `ece_gap3`, `shift_f1_id`, `shift_f1_ood`, `assay_cost_units`, `value_per_yield_unit`, and `notes`. Every row is labeled `synthetic-original` in `data_status`. No derived output columns are supplied; learners must calculate all five coupled links directly from the raw inputs.

## Derivation: the five coupled audit links

1. **Surrogate grouped-validation accuracy (Link 1):** From the held-out plate-grouped validation MSE, compute

$$\mathrm{RMSE}_{\mathrm{val}} = \sqrt{\mathrm{val\_mse}}.$$

   Synthetic screen 1 requires $\mathrm{RMSE}_{\mathrm{val}} \le 1.25$ units.

2. **GP posterior validity guard and UCB acquisition (Link 2):** Compute latent posterior variance $\sigma_*^2 = k_{**} - q_*$. Verify the strict positive-definiteness guard $\sigma_*^2 > 0$ **before** extracting $\sigma_* = \sqrt{\sigma_*^2}$ and

$$\alpha_{\mathrm{UCB}} = \mu + \kappa\,\sigma_*.$$

   If $\sigma_*^2 \le 0$, flag the row immediately (`invalid-posterior-variance`); do not clip variance to zero or proceed to UCB/EI. Synthetic screen 2 requires $\alpha_{\mathrm{UCB}} \ge 12.0$ units.

3. **Expected Improvement and economic stopping ratio (Link 3):** For valid rows ($\sigma_* > 0$), compute

$$\begin{aligned}
z &= \frac{\mu - y^+}{\sigma_*}, \qquad \mathrm{EI} = (\mu - y^+)\,\Phi(z) + \sigma_*\,\phi(z), \\
\mathrm{BCR}_{\mathrm{stop}} &= \frac{V_0\,\mathrm{EI}}{c_{\mathrm{assay}}}.
\end{aligned}$$

   Here $V_0$ (`value_per_yield_unit`) is an explicitly arbitrary synthetic bookkeeping scale converting expected yield units into normalized budget units. Synthetic screen 3 requires $\mathrm{BCR}_{\mathrm{stop}} \ge 1.00$ (otherwise the economic stopping rule halts the loop).

4. **Weighted reliability calibration (Link 4):** From the three validation probability bins $(n_b, g_b)$ where $g_b = |\bar{y}_b - \bar{p}_b|$, compute

$$\mathrm{ECE} = \frac{n_1 g_1 + n_2 g_2 + n_3 g_3}{n_1 + n_2 + n_3}.$$

   Synthetic screen 4 requires $\mathrm{ECE} \le 0.050$ ($5.0$ percentage points).

5. **Distribution-shift robustness (Link 5):** Compare grouped in-distribution $F_1$ against prospective shifted-plate $F_1$:

$$\Delta F_1 = F_{1,\mathrm{ID}} - F_{1,\mathrm{OOD}}.$$

   Synthetic screen 5 requires $\Delta F_1 \le 0.100$ ($10.0$ percentage points).

## Fully worked example (rehearsal summary)

For rehearsal candidate `R_ML_1` (`val_mse = 1.21`, $k_{**} = 4.00$, $q_* = 2.56$, $\mu = 10.60$, $y^+ = 10.20$, $\kappa = 2.0$, bin gaps $0.02, 0.04, 0.05$ with counts $200, 150, 150$, $F_{1,\mathrm{ID}} = 0.84$, $F_{1,\mathrm{OOD}} = 0.78$, $c_{\mathrm{assay}} = 4.0$, $V_0 = 6.0$):
- $\mathrm{RMSE}_{\mathrm{val}} = \sqrt{1.21} = 1.100 \le 1.25$ (pass).
- $\sigma_*^2 = 4.00 - 2.56 = 1.44 > 0 \implies \sigma_* = 1.200$, $\alpha_{\mathrm{UCB}} = 10.60 + 2.0(1.200) = 13.000 \ge 12.0$ (pass).
- $z = 0.40 / 1.200 = 0.3333 \implies \mathrm{EI} = 0.70508$ units $\implies \mathrm{BCR}_{\mathrm{stop}} = 6.0(0.70508)/4.0 = 1.0576 \ge 1.00$ (pass).
- $\mathrm{ECE} = (200\times 0.02 + 150\times 0.04 + 150\times 0.05)/500 = 17.5 / 500 = 0.0350 \le 0.050$ (pass).
- $\Delta F_1 = 0.84 - 0.78 = 0.0600 \le 0.100$ (pass).

By contrast, rehearsal candidate `R_ML_2` passes $\mathrm{RMSE}_{\mathrm{val}}$ ($1.000$) and $\alpha_{\mathrm{UCB}}$ ($12.600$) yet fails three screens simultaneously: $\mathrm{BCR}_{\mathrm{stop}} = 0.03517 < 1.00$ (since $\mu = 11.00$ sits $1.5\sigma$ below $y^+ = 12.20$), $\mathrm{ECE} = 0.0800 > 0.050$, and $\Delta F_1 = 0.1500 > 0.100$. Full arithmetic for both rehearsal rows and the four candidate rows appears in `assignments/capstone-worked-example.md`.

## Milestones (self-assessment in Case Studio)

- **M1 (Pipeline setup):** Implement all five links, explicit $\sigma_*^2 > 0$ validity guards, unit bookkeeping, and missing-value rules without silent imputation.
- **M2 (Rehearsal reconciliation):** Reproduce all five computed metrics for `R_ML_1` and `R_ML_2`, verify against `assignments/capstone-worked-example.md`, and report per-link pass/fail patterns rather than a collapsed scalar score.
- **M3 (Candidate screening):** Complete the five-link audit table for `P_ML_1` through `P_ML_4`, flagging `P_ML_4` for invalid negative posterior variance ($\sigma_*^2 = -0.20$) rather than fabricating UCB/EI values.
- **M4 (Sensitivity and identifiability):** Perturb posterior variance $\sigma_*^2$, utility scale $V_0$, exploration weight $\kappa$, and calibration bin gaps within plausible ranges to identify which near-boundary decisions (such as `P_ML_2`'s narrow $\mathrm{BCR}_{\mathrm{stop}} = 1.0236$ margin!) flip from pass to fail, and explain why a single validation distance cannot separately identify GP kernel lengthscale $\ell$ and observation noise $\sigma_n^2$.
- **M5 (Scope and governance boundaries):** State at least two idealizing assumptions (Gaussian homoscedastic noise, stationary kernel, fixed utility scale $V_0$, bin-constant calibration, static OOD shift) with non-operational analytical checks, and explicitly disclaim autonomous physical-actuator authorization, wet-lab safety approval, clinical decision support, and regulatory validation.

## Regimes and model breakdown

The five synthetic thresholds ($1.25$ units RMSE, $12.0$ units UCB, $1.00$ BCR, $0.050$ ECE, $0.100$ $\Delta F_1$) are pedagogical screening gates designed to make candidates pass or fail for instructive mathematical reasons. Passing all five synthetic screens establishes only algebraic consistency under the assumed model—never that a real surrogate is safe for closed-loop physical robot actuation, hazardous reagent mixing, or clinical patient triage. A candidate such as `P_ML_2` passes every screen on paper while sitting only $2.36\%$ above the $\mathrm{BCR}_{\mathrm{stop}} = 1.00$ stopping threshold, meaning even a $3\%$ shift in $V_0$ or $\sigma_*$ reverses the continuation recommendation. Rigorous auditing always reports margins, invalid-row flags, and model limits alongside point estimates.
