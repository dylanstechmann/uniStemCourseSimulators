# Capstone Project Guide: Five-Link Synthetic Epigenetic & Aging Biomarker Audit

## Project purpose

This optional, ungraded self-assessment capstone asks learners to integrate five quantitative pillars of modern epigenomics and aging-biomarker modeling—bisulfite conversion and binomial read-depth quality control ($\varepsilon_{\mathrm{nc}}$, $p_{\mathrm{corr}}$, $\mathrm{SE}_{\max}$), bulk cell-type deconvolution and composition-confounding bounds (NNLS residual and $\Delta\beta_{\mathrm{comp}}$), technical-noise reliability and longitudinal pace noise ($\mathrm{ICC}$ and $\mathrm{SD}(\hat{p}_{1\mathrm{yr}})$), Cox and Gompertz longitudinal survival calibration ($\mathrm{HR}_{1\mathrm{SD}}$, $\Delta t_{\mathrm{eq}}$, and Harrell's $C$-index), and theoretical partial-reprogramming somatic identity preservation (`identity_score` versus `pulse_age_reset_pct`)—into one deterministic, reproducible audit memo. Every candidate record represents a strictly benign, abstract synthetic biomarker panel evaluated purely against authored pedagogical screening inequalities. No real patient cohort, clinical diagnostic assay, human dosing regimen, longevity therapy, or actionable wet-lab protocol is designed, validated, or qualified.

## Data provenance and file layout

Two `synthetic-original` CSV tables in `assignments/` drive this capstone, paired with a separate step-by-step worked verification memo:
1. `assignments/capstone-rehearsal.csv` contains two rehearsal biomarker panels (`R_BIO_1` and `R_BIO_2`) whose exact intermediate metrics and per-link pass/fail flags are verified line by line in `assignments/capstone-worked-example.md`, allowing learners to unit-test their audit script before screening the evaluation table.
2. `assignments/capstone-candidates.csv` contains four evaluation biomarker panels (`P_BIO_1`, `P_BIO_2`, `P_BIO_3`, and `P_BIO_4`) specifically engineered to expose distinct multi-layer failure modes: one robust all-pass reference panel, one composition-confounded and low-ICC noisy panel hiding behind an attractive survival C-index, one shallow-read-depth and weakly calibrated survival panel, and one deceptive high-reset candidate masking severe somatic identity collapse alongside an unmodeled NNLS residual and blank reliability and survival columns.

Both CSV tables share identical columns: `candidate_id`, `data_status`, `obs_beta_low`, `conv_eff_pct`, `read_depth_n`, `nnls_residual`, `delta_f_imm`, `beta_imm_diff`, `sigma_bio_yr`, `sigma_tech_yr`, `cox_beta_per_sd`, `gompertz_alpha_yr`, `c_index`, `identity_score`, `pulse_age_reset_pct`, and `notes`. Every row carries `data_status = synthetic-original`.

## Derivation: The five coupled synthetic epigenetic biomarker audit links

For every candidate row, evaluate all five links independently using the exact equations derived in Modules 4, 8, 9, 10, and 12, and output an explicit per-link set of failure flags without collapsing heterogeneous statistical, compositional, and biological failures into a single weighted composite score:

### Link 1 — Bisulfite conversion fidelity & binomial read-depth QC (Module 4)

From observed low-methylation locus readout `obs_beta_low`, spike-in bisulfite conversion percentage `conv_eff_pct`, and per-CpG sequencing depth `read_depth_n` ($N$), compute non-conversion error rate $\varepsilon_{\mathrm{nc}}$, conversion-corrected true methylation $p_{\mathrm{corr}}$, and worst-case binomial standard error $\mathrm{SE}_{\max}$ at $p = 0.50$:

$$\begin{aligned}
\varepsilon_{\mathrm{nc}} &= 1 - \frac{\mathrm{conv\_eff\_pct}}{100}, \qquad p_{\mathrm{corr}} = \frac{\beta_{\mathrm{obs}} - \varepsilon_{\mathrm{nc}}}{1 - \varepsilon_{\mathrm{nc}}}, \\
\mathrm{SE}_{\max} &= \sqrt{\frac{0.25}{N}} = \frac{0.50}{\sqrt{N}}.
\end{aligned}$$

*Synthetic teaching screen:* if either `conv_eff_pct` or `read_depth_n` is blank, preserve the blank explicitly and flag `missing-bisulfite-qc`. Otherwise require `conv_eff_pct >= 98.5` (else flag `low-conversion`) AND `read_depth_n >= 400` ($\mathrm{SE}_{\max} \le 0.025$, else flag `low-read-depth`). Enforcing both prevents unmethylated promoter inflation and high-noise shallow sequencing from corrupting downstream clocks.

### Link 2 — Bulk cell-type deconvolution & Simpson's-paradox confounding audit (Module 8)

From the constrained NNLS reconstruction residual `nnls_residual`, immune-cell shift magnitude `delta_f_imm` ($|\Delta f_{\mathrm{imm}}|$), and inter-lineage methylation contrast `beta_imm_diff` ($|\beta_{\mathrm{imm}} - \beta_{\mathrm{epi}}|$), compute the composition-induced bulk beta shift:

$$\begin{aligned}
\Delta\beta_{\mathrm{comp}} &= |\Delta f_{\mathrm{imm}}|\cdot|\beta_{\mathrm{imm}} - \beta_{\mathrm{epi}}|.
\end{aligned}$$

*Synthetic teaching screen:* require `nnls_residual <= 0.050` (otherwise flag `unmodeled-celltype-residual`, diagnosing an unrepresented lineage violating reference completeness!) AND $\Delta\beta_{\mathrm{comp}} \le 0.040$ (otherwise flag `composition-confounded`, diagnosing unacceptable unadjusted Simpson's-paradox drift!).

### Link 3 — Technical-noise ICC reliability & longitudinal pace-slope noise (Module 9)

From biological age-residual SD $\sigma_{\mathrm{bio}}$ (`sigma_bio_yr`) and replicate technical SD $\sigma_{\mathrm{tech}}$ (`sigma_tech_yr`), compute reliability $\mathrm{ICC}$ and 1-year two-point longitudinal pace technical noise $\mathrm{SD}(\hat{p}_{1\mathrm{yr}})$:

$$\begin{aligned}
\mathrm{ICC} &= \frac{\sigma_{\mathrm{bio}}^2}{\sigma_{\mathrm{bio}}^2 + \sigma_{\mathrm{tech}}^2}, \qquad \mathrm{SD}(\hat{p}_{1\mathrm{yr}}) = \sqrt{2}\,\sigma_{\mathrm{tech}}.
\end{aligned}$$

*Synthetic teaching screen:* if `sigma_tech_yr` is blank, preserve the blank explicitly and flag `missing-reliability-audit` without zero-filling! Otherwise require $\mathrm{ICC} \ge 0.90$ ($90.0\%$) AND $\sigma_{\mathrm{tech}} \le 0.80\ \text{yr}$ (otherwise flag `low-icc-noise`).

### Link 4 — Longitudinal Cox & Gompertz survival calibration (Module 10)

From standardized Cox log-hazard coefficient $\beta_{\mathrm{Cox}}$ (`cox_beta_per_sd`), cohort Gompertz exponential slope $\alpha_{\mathrm{Gomp}}$ (`gompertz_alpha_yr`), and Harrell's concordance `c_index`, compute 1-SD Hazard Ratio and equivalent chronological-age hazard shift:

$$\begin{aligned}
\mathrm{HR}_{1\mathrm{SD}} &= \exp(\beta_{\mathrm{Cox}}), \qquad \Delta t_{\mathrm{eq}} = \frac{\beta_{\mathrm{Cox}}}{\alpha_{\mathrm{Gomp}}}.
\end{aligned}$$

*Synthetic teaching screen:* if `c_index` is blank, preserve the blank explicitly and flag `missing-survival-audit` without imputing zero! Otherwise require BOTH $\mathrm{HR}_{1\mathrm{SD}} \ge 1.25$ AND `c_index >= 0.70` (otherwise flag `weak-survival-calibration`).

### Link 5 — Somatic cell-identity attractor preservation bound (Module 12)

Audit `identity_score` (on $[0, 1]$) jointly with theoretical pulse age-residual reduction `pulse_age_reset_pct`:

$$\begin{aligned}
\mathrm{identity\_score} &\ge 0.75 \qquad \text{AND} \qquad \mathrm{pulse\_age\_reset\_pct} \ge 20.0\%.
\end{aligned}$$

*Synthetic teaching screen:* first check the severe dedifferentiation collapse floor `identity_score >= 0.60` (whenever `identity_score < 0.60`, flag `identity-collapsed` explicitly so severe lineage loss is separated cleanly from moderate `identity-erosion` in $[0.60, 0.75)$!); then require `pulse_age_reset_pct >= 20.0` (else flag `insufficient-reset`).

## Fully worked example summary and milestones (M1–M5)

As verified step by step in `assignments/capstone-worked-example.md`:
- Rehearsal panel **`R_BIO_1`** achieves $99.0\%$ conversion ($p_{\mathrm{corr}} = 0.1000$, $N = 625$, $\mathrm{SE}_{\max} = 0.0200$), NNLS residual $0.024$ with $\Delta\beta_{\mathrm{comp}} = 0.030$, $\mathrm{ICC} = 97.80\%$ ($\sigma_{\mathrm{tech}} = 0.60\ \text{yr}$), $\mathrm{HR}_{1\mathrm{SD}} = 1.3771$ ($\Delta t_{\mathrm{eq}} = 4.00\ \text{yr}$, $C = 0.76$), and `identity_score = 0.84` with $32.0\%$ reset—passing all five synthetic screens (`0` failed links).
- Rehearsal panel **`R_BIO_2`** clears survival ($\mathrm{HR} = 1.3499$, $C = 0.74$) and identity (`0.82`, $28.0\%$), yet fails Link 1 (`low-conversion` at $96.0\%$, inflating `obs_beta_low` to $0.1360$), fails Link 2 (`composition-confounded`, $\Delta\beta_{\mathrm{comp}} = 0.090$), and fails Link 3 (`low-icc-noise`, $\mathrm{ICC} = 86.21\%$ with $\sigma_{\mathrm{tech}} = 1.60\ \text{yr}$).

Learners self-assess their audit across five ungraded milestones in Case Studio (`rubrics/case-studio.json`):
- **M1 (`project-m1-pipeline`):** Build the deterministic five-link Python audit pipeline for `assignments/capstone-rehearsal.csv` and `assignments/capstone-candidates.csv` with exact conversion de-biasing, composition shift, ICC, Cox/Gompertz calibration, identity-collapse separation, and blank-cell preservation.
- **M2 (`project-m2-rehearsal`):** Reconcile `R_BIO_1` and `R_BIO_2` against all five screens and verify exact numerical match with `assignments/capstone-worked-example.md`.
- **M3 (`project-m3-candidates`):** Complete the five-link audit table for `P_BIO_1` through `P_BIO_4`, proving why `P_BIO_1` is the sole all-pass evaluation panel (`ICC = 98.78%`, `HR = 1.4333`, `C = 0.79`), why `P_BIO_2` fails `composition-confounded` ($\Delta\beta_{\mathrm{comp}} = 0.130$) and `low-icc-noise` ($\mathrm{ICC} = 80.00\%$), why `P_BIO_3` fails `low-read-depth` ($N = 100$) and `weak-survival-calibration`, and why `P_BIO_4` triggers `unmodeled-celltype-residual`, `missing-reliability-audit`, `missing-survival-audit`, and `identity-collapsed` despite a headline $68.0\%$ reset!
- **M4 (`project-m4-sensitivity`):** Perturb conversion efficiency, $\Delta f_{\mathrm{imm}}$, $\sigma_{\mathrm{tech}}$, follow-up interval $\Delta t$, and $\beta_{\mathrm{Cox}}$ across threshold boundaries and quantify variance-budget sensitivity.
- **M5 (`project-m5-scope`):** Document at least two modeling idealizations per link, specify non-operational computational checks, and write an explicit non-clinical, non-diagnostic, zero-human-dosing scope boundary statement.

## Self-check audit checklist

Before finalizing your self-assessment memo, confirm every checkpoint independently:
1. Verify `P_BIO_1` achieves $\mathrm{ICC} = 20.25 / 20.50 = 98.78\%$ and $\Delta t_{\mathrm{eq}} = 0.36 / 0.080 = 4.50\ \text{yr}$ while passing all five screens.
2. Verify `P_BIO_2` fails Link 2 ($\Delta\beta_{\mathrm{comp}} = 0.20 \times 0.65 = 0.130 > 0.040$) and Link 3 ($\mathrm{ICC} = 12.96 / 16.20 = 80.00\% < 90\%$) despite clearing Link 1, Link 4 ($C = 0.75$), and Link 5.
3. Verify `P_BIO_3` fails Link 1 on shallow read depth ($N = 100 \implies \mathrm{SE}_{\max} = 0.0500 > 0.025$) and Link 4 ($\mathrm{HR} = 1.1735 < 1.25$, $C = 0.63 < 0.70$).
4. Verify `P_BIO_4` triggers `identity-collapsed` (`0.48 < 0.60`), `unmodeled-celltype-residual` (`0.095 > 0.050`), `missing-reliability-audit`, and `missing-survival-audit` without zero-filling blank fields or letting its $68.0\%$ nominal reset override failure flags.

## Regimes, model breakdown and non-clinical scope

The five algebraic screening inequalities (`conv_eff_pct >= 98.5` and `read_depth_n >= 400`; `nnls_residual <= 0.050` and `delta_beta_comp <= 0.040`; `ICC >= 0.90` and `sigma_tech_yr <= 0.80`; `HR_1SD >= 1.25` and `c_index >= 0.70`; `identity_score >= 0.75` and `pulse_age_reset_pct >= 20.0`) are strictly authored pedagogical thresholds created to practice constraint-first biomarker auditing and failure-mode separation. Passing all five synthetic screens does **not** establish clinical diagnostic accuracy, CLIA/IVD qualification, individual longevity forecasting, human dosing safety, or therapeutic efficacy. This capstone is ungraded, unreviewed, formative-only, strictly benign, non-clinical, and non-diagnostic, with zero wet-lab or biohazard protocol scope.
