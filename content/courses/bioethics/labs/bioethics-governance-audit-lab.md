# Virtual Lab: Synthetic Privacy, Algorithmic Fairness, and Publication-Bias Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every cohort, bias parameter, differential-privacy noise term, and fairness confusion-matrix rate in [bioethics-governance-traces.csv](/api/v1/courses/bioethics/resources/labs/bioethics-governance-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real participant data, institutional IRB audits, or clinical software validation.

## 1. Investigation Question and Learning Objectives

Translational research governance audits combine statistical integrity ($\text{PPV}$ under bias $u$), differential-privacy allele-frequency noise ($\sigma_{\text{DP}}$), and algorithmic subgroup calibration consistency ($\text{FPR}$ implied by Chouldechova's identity). When synthetic governance traces `BG01` through `BG06` are logged across two correlated cohort sweeps (`cohort-alpha` and `cohort-beta`), how do we reconcile predicted equations against reported channels while preserving blank unrecorded entries and avoiding false independence?

By completing this virtual lab, you will:
1. Recompute Bayesian positive predictive value ($\text{PPV}$) from prior odds $R$, significance $\alpha$, power $1 - \beta$, and analytical bias $u$ across `BG01`–`BG06`.
2. Reconcile Laplace differential-privacy noise $\sigma_{\text{DP}} = \sqrt{2} / (n\,\varepsilon)$ while preserving blank unrecorded privacy parameters in `BG05` (`dp_epsilon_used` blank—never substitute zero!).
3. Test Chouldechova's calibration identity $\text{FPR}_{\text{pred}} = \frac{p}{1-p}\frac{1-\text{PPV}_g}{\text{PPV}_g}\text{TPR}_g$, flagging `BG04` as mathematically inconsistent, and account for correlated sweep provenance (`cohort-alpha` and `cohort-beta`).

## 2. Dataset and Data Dictionary

Download [bioethics-governance-traces.csv](/api/v1/courses/bioethics/resources/labs/bioethics-governance-traces.csv) and work on a preserved copy. Confirm **6** rows (`BG01` through `BG06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_cohort` | string | Synthetic trace and cohort identifiers (`Synthetic-Cohort-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `cohort-alpha` (`BG01..BG03`) and `cohort-beta` (`BG04..BG06`) are correlated sweeps, not independent replicates |
| `pre_study_odds_r`, `alpha_level`, `power_one_minus_beta`, `bias_u` | dimensionless | Pre-study odds $R$, significance $\alpha$, power $1-\beta$, and bias fraction $u$ |
| `reported_ppv` | dimensionless | Logged Bayesian Positive Predictive Value |
| `cohort_size_n`, `dp_epsilon_used`, `reported_dp_noise_std` | count, dimensionless | Cohort size $n$, privacy budget $\varepsilon$ (blank in `BG05` means unrecorded, never zero), and Laplace std $\sigma_{\text{DP}}$ |
| `subgroup_base_rate_p`, `subgroup_tpr`, `subgroup_ppv`, `reported_subgroup_fpr` | dimensionless | Subgroup prevalence $p$, sensitivity $\text{TPR}$, calibration $\text{PPV}_g$, and logged $\text{FPR}$ |
| `evidence_status` | string | `complete`, `calibration-disparity-mismatch`, or `privacy-channel-unrecorded` |

## 3. Governing Equations

1. **Ioannidis Bayesian PPV ($\beta = 1 - \text{power}$):**
   $$\text{PPV} = \frac{(1 - \beta)\,R + u\,\beta\,R}{(1 - \beta)\,R + \alpha + u\,\beta\,R + u\,(1 - \alpha)}.$$
2. **Differential-privacy allele-frequency Laplace standard deviation ($\Delta f = 1/n$):**
   $$\sigma_{\text{DP}} = \frac{\sqrt{2}}{n\,\varepsilon}.$$
3. **Chouldechova subgroup FPR identity:**
   $$\text{FPR}_{\text{pred}} = \frac{p}{1 - p}\,\frac{1 - \text{PPV}_g}{\text{PPV}_g}\,\text{TPR}_g.$$

## 4. Worked Reconciliation of Record `BG01`

For `BG01` (`Synthetic-Cohort-A1`, part of `cohort-alpha`):
- **Study PPV:** With $R = 0.35$, $\alpha = 0.05$, $1 - \beta = 0.85$ ($\beta = 0.15$), and $u = 0.05$:
  $$\text{PPV} = \frac{0.85(0.35) + 0.05(0.15)(0.35)}{0.85(0.35) + 0.05 + 0.05(0.15)(0.35) + 0.05(0.95)} = \frac{0.300125}{0.397625} = 0.75479.$$
- **Differential-privacy noise:** With $n = 2{,}000$ and $\varepsilon = 0.50$:
  $$\sigma_{\text{DP}} = \frac{\sqrt{2}}{2000 \times 0.50} = 1.4142 \times 10^{-3}.$$
- **Chouldechova FPR:** With $p = 0.20$, $\text{TPR} = 0.84$, and $\text{PPV}_g = 0.75$:
  $$\text{FPR}_{\text{pred}} = \frac{0.20}{0.80} \times \frac{0.25}{0.75} \times 0.84 = 0.07000,$$
  matching `reported_subgroup_fpr = 0.07000` identically.

## 5. Analysis Sequence and Self-Check

1. Recompute $\text{PPV}$, $\sigma_{\text{DP}}$, and $\text{FPR}_{\text{pred}}$ for all six records (`BG01`–`BG06`). Explain why `BG04` fails Chouldechova consistency: at $p = 0.30$, $\text{PPV}_g = 0.70$, and $\text{TPR} = 0.84$, implied $\text{FPR}_{\text{pred}} = \frac{0.30}{0.70}\frac{0.30}{0.70}(0.84) = 0.15429$, whereas the trace logs `0.27429` ($+0.1200$ excess false positives incompatible with the claimed subgroup $\text{PPV}_g$).
2. Recompute $\sigma_{\text{DP}}$ where $\varepsilon$ is recorded (`BG01`–`BG04`, `BG06`), and leave `BG05` explicitly flagged as unrecorded rather than substituting $\varepsilon = 0$ (which would imply infinite noise / zero release).
3. Note that `BG01`–`BG03` (`cohort-alpha`) share identical $(R, \alpha, p, \text{PPV}_g)$ and `BG04`–`BG06` (`cohort-beta`) share identical $(R, \alpha, p, \text{PPV}_g)$, so neither sweep represents independent institutional cohorts.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic privacy, fairness, and publication-bias traces`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero real participant records or clinical risk scoring. This lab provides no HIPAA/GDPR legal compliance determination, FDA/EMA software validation, or institutional IRB certification. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
