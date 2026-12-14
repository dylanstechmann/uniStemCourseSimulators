# Virtual Lab: Synthetic 2^3 Factorial, Gage R&R, and Weibull-Test Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every variance component, factorial contrast, and reliability value in [experimental-doe-msa-traces.csv](/api/v1/courses/engineering-design-experimental-methods/resources/labs/experimental-doe-msa-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real physical test campaign, clinical trial, or regulatory qualification.

## 1. Investigation Question and Learning Objectives

Experimental verification campaigns combine Measurement System Analysis (Gage R&R $\% \text{Tol}$ and $ndc$), two-level factorial contrast estimation ($\hat{E}$), and accelerated/nominal Weibull life verification ($R(t)$). When synthetic records `ED01` through `ED06` are logged across two correlated calibration blocks (`block-A` and `block-B`), how do we audit numerical consistency across channels while preserving unrecorded blanks and non-independent block provenance?

By completing this virtual lab, you will:
1. Recompute Gage R&R combined variation $\sigma_{\text{GRR}}$, percent tolerance $\% \text{Tol}_{GRR}$, and distinct category count $ndc$ across trace records `ED01`–`ED06`.
2. Verify factorial contrast consistency $\hat{E} = 2 C / N_{\text{total}}$ and detect the reported $\% \text{Tol}_{GRR}$ discrepancy in record `ED04`.
3. Reconcile Weibull survival $R(t)$ while preserving the blank unrecorded reliability channel in `ED05` and correlated block structure (`block-A` vs. `block-B`).

## 2. Dataset and Data Dictionary

Download [experimental-doe-msa-traces.csv](/api/v1/courses/engineering-design-experimental-methods/resources/labs/experimental-doe-msa-traces.csv) and work on a preserved copy. Confirm **6** rows (`ED01` through `ED06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_prototype` | string | Synthetic record and rig IDs (`Proto-Rig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `block-A` (`ED01..ED03`) and `block-B` (`ED04..ED06`) share transducer calibration blocks and are not independent replicates |
| `sigma_part_mm`, `sigma_repeat_mm`, `sigma_reprod_mm` | $\text{mm}$ | Part spread, repeatability, and reproducibility standard deviations |
| `tolerance_width_mm`, `measured_pct_tol_grr` | $\text{mm}$, $\%$ | Full tolerance $USL - LSL$ and reported Gage R&R $\% \text{Tol}$ |
| `doe_contrast_sum`, `doe_total_runs`, `measured_effect_mm` | $\text{mm}$, count, $\text{mm}$ | Factorial contrast sum $C$, total runs $N$, and reported effect $\hat{E}$ |
| `weibull_beta`, `weibull_eta_h`, `test_time_h`, `measured_reliability` | dimensionless, $\text{h}$, $\text{h}$, dimensionless | Weibull shape $\beta$, scale $\eta$, test time $t$, and survival $R(t)$ (blank in `ED05` means unrecorded, never zero!) |
| `evidence_status` | string | `complete`, `grr-tolerance-mismatch`, or `reliability-channel-unrecorded` |

## 3. Governing Equations

1. **Combined Gage R&R, %Tolerance, and Distinct Categories:**
   $$\sigma_{\text{GRR}} = \sqrt{\sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}, \qquad \% \text{Tol}_{GRR} = 100\,\frac{6\,\sigma_{\text{GRR}}}{USL - LSL}, \qquad ndc = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor.$$
2. **Two-level Factorial Effect ($N = n\,2^k$):**
   $$\hat{E} = \frac{C}{N / 2} = \frac{2\,C}{N}.$$
3. **Weibull Survival Function:**
   $$R_{\text{pred}}(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^{\beta}\right].$$

## 4. Worked Reconciliation of Record `ED01`

For `ED01` (`Proto-Rig-A1`, part of `block-A`):
- **Gage R&R:** $\sigma_{\text{GRR}} = \sqrt{0.0120^2 + 0.0090^2} = 0.0150\text{ mm}$. With $USL - LSL = 0.900\text{ mm}$, $\% \text{Tol}_{GRR} = 100 \times (6 \times 0.0150 / 0.900) = 10.00\%$, matching `measured_pct_tol_grr = 10.00`. Distinct categories: $ndc = \lfloor 1.41 \times (0.0600 / 0.0150) \rfloor = \lfloor 5.64 \rfloor = 5$.
- **DOE effect:** $\hat{E} = 2(19.20) / 16 = 2.400\text{ mm}$, matching `measured_effect_mm = 2.400`.
- **Weibull survival:** At $t = 1200.0\text{ h}$ with $\beta = 2.50$ and $\eta = 4500.0\text{ h}$, $(1200/4500)^{2.50} = (0.26667)^{2.50} = 0.036723$, so $R_{\text{pred}} = e^{-0.036723} = 0.963943$, matching `0.963943`.

## 5. Analysis Sequence and Self-Check

1. Recompute $\sigma_{\text{GRR}}$, $\% \text{Tol}_{GRR}$, and $\hat{E}$ for all six rows (`ED01`–`ED06`). Explain why `ED04` is flagged `grr-tolerance-mismatch`: its $\sigma_{\text{GRR}} = 0.0200\text{ mm}$ across $USL - LSL = 0.800\text{ mm}$ yields predicted $\% \text{Tol}_{GRR} = 15.00\%$, whereas the log recorded `2.50%`—missing the standard $6\sigma$ spread multiplier ($6\times$ too low).
2. Recompute $R_{\text{pred}}(t)$ for `ED01`–`ED04` and `ED06`, and keep `ED05` explicitly flagged as `reliability-channel-unrecorded` rather than substituting `0.0` (which would falsely report immediate total failure!).
3. Note that `ED01`–`ED03` (`block-A`) and `ED04`–`ED06` (`block-B`) share identical gage variance components within each block and cannot be pooled as six independent measurement systems.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic 2^3 factorial, Gage R&R, and Weibull-test reconciliation`).

## 6. Limits and Provenance

All records are synthetic deterministic outputs with zero instrument hardware connection. This lab establishes no clinical device validation, regulatory compliance, or production release approval. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
