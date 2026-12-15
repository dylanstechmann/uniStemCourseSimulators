# Virtual Lab: Synthetic ddPCR Titer, Empty/Full Capsid, and Off-Target NGS Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every vector lot, droplet count, qPCR cycle threshold, UV absorbance ratio, and NGS read count in [vector-assay-traces.csv](/api/v1/courses/gene-therapy/resources/labs/vector-assay-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real manufacturing lot, clinical product release test, or patient genomic assay.

## 1. Investigation Question and Learning Objectives

Quantitative gene-delivery characterization combines absolute droplet partitioning (ddPCR), standard-curve amplification (qPCR), dual-wavelength UV empty/full capsid deconvolution ($A_{260}/A_{280}$), and amplicon sequencing depth power (NGS). When synthetic assay records `GT01` through `GT06` are logged across two correlated lot sweeps (`lot-alpha-sweep` and `lot-beta-sweep`), how do we reconcile governing physical equations against recorded outputs while preserving blank unrecorded channels and correlated sweep provenance?

By completing this virtual lab, you will:
1. Recompute ddPCR Poisson copies per droplet $\hat{\lambda} = -\ln(N_{\text{neg}}/N_{\text{tot}})$ and qPCR amplification efficiency $E = 10^{-1/\text{slope}} - 1$, flagging calibration mismatches.
2. Deconvolve UV $A_{260}/A_{280}$ absorbance ratios into exact full-capsid fractions $f_{\text{full}}$ using Beer–Lambert extinction mixing rather than naive linear interpolation.
3. Evaluate off-target NGS binomial detection sensitivity and variant allele fractions while preserving blank unrecorded channels (`GT05`) and non-independent sweep structure.

## 2. Dataset and Data Dictionary

Download [vector-assay-traces.csv](/api/v1/courses/gene-therapy/resources/labs/vector-assay-traces.csv) and work on a preserved copy. Confirm **6** rows (`GT01` through `GT06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_lot` | string | Synthetic trace and lot identifiers (`Synthetic-Lot-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `lot-alpha-sweep` (`GT01..GT03`) and `lot-beta-sweep` (`GT04..GT06`) are correlated sweeps, not independent replicates |
| `ddpcr_total_droplets`, `ddpcr_negative_droplets`, `reported_ddpcr_copies_per_droplet` | droplets, droplets, copies/droplet | Total accepted droplets $N_{\text{tot}}$, negative droplets $N_{\text{neg}}$, and reported $\hat{\lambda}$ |
| `qpcr_cq_sample`, `qpcr_cq_ref`, `qpcr_slope`, `measured_qpcr_fold_vs_ref` | cycles, cycles, cycles/decade, ratio | Sample and reference $C_q$, standard-curve slope, and reported relative fold ratio |
| `uv_a260`, `uv_a280` | absorbance units | Purified capsid UV absorbance at $260\text{ nm}$ and $280\text{ nm}$ |
| `ngs_total_reads`, `ngs_alt_reads` | reads, reads | Aligned UMI-collapsed read depth $N_{\text{reads}}$ and variant read count $n_{\text{alt}}$; blank in `GT05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `ddpcr-qpcr-bias-mismatch`, or `offtarget-channel-unrecorded` |

## 3. Governing Equations

1. **ddPCR Poisson partitioning:**
   $$\hat{\lambda}_{\text{pred}} = -\ln\!\left(\frac{N_{\text{neg}}}{N_{\text{tot}}}\right) \quad [\text{copies/droplet}].$$
2. **qPCR efficiency and efficiency-corrected fold ratio:**
   $$E = 10^{-1/\text{slope}} - 1, \qquad R_{\text{pred}} = (1 + E)^{C_{q,\text{ref}} - C_{q,\text{sample}}}.$$
3. **UV $A_{260}/A_{280}$ full-capsid fraction** (with $R_E = 0.600$, $R_F = 1.350$, $\alpha = 1.250$, and $R_{\text{obs}} = A_{260}/A_{280}$):
   $$f_{\text{full}} = \frac{R_{\text{obs}} - 0.600}{(R_{\text{obs}} - 0.600) + 1.250\,(1.350 - R_{\text{obs}})}.$$
4. **Off-target $0.1\%$ binomial detection power and observed VAF:**
   $$P_{\text{det},0.1\%} = 1 - (1 - 0.001)^{N_{\text{reads}}}, \qquad \hat{p}_{\text{OT}} = \frac{n_{\text{alt}}}{N_{\text{reads}}}.$$

## 4. Worked Reconciliation of Record `GT01`

For `GT01` (`Synthetic-Lot-A1`, part of `lot-alpha-sweep`):
- **ddPCR:** $\hat{\lambda}_{\text{pred}} = -\ln(12130 / 20000) = 0.50005\text{ copies/droplet}$, matching the reported column exactly.
- **qPCR:** With $\text{slope} = -3.321928$, $E = 10^{1/3.321928} - 1 = 1.0000$, and $R_{\text{pred}} = (2.0000)^{20.0 - 18.0} = 4.000$, matching `measured_qpcr_fold_vs_ref`.
- **UV capsid purity:** With $R_{\text{obs}} = 1.210/1.000 = 1.210$:
  $$f_{\text{full}} = \frac{1.210 - 0.600}{(1.210 - 0.600) + 1.250\,(1.350 - 1.210)} = \frac{0.610}{0.610 + 0.175} = 0.77707\quad (77.71\%).$$
- **Off-target NGS:** $\hat{p}_{\text{OT}} = 4 / 5000 = 8.00 \times 10^{-4}$ and $P_{\text{det},0.1\%} = 1 - 0.999^{5000} = 0.9933$.

## 5. Analysis Sequence and Self-Check

1. Recompute $\hat{\lambda}_{\text{pred}}$, $E$, $R_{\text{pred}}$, and $f_{\text{full}}$ for all six rows (`GT01`–`GT06`). Explain why `GT04` fails qPCR–model reconciliation: its slope $-3.584963$ gives $E = 0.9008$ and $R_{\text{pred}} = 1.9008^{2.5} = 4.981$, yet `measured_qpcr_fold_vs_ref` reads $11.956$ ($2.40\times$ higher), pointing to non-specific primer-dimer amplification or uncalibrated matrix drift.
2. Compute $f_{\text{full}}$ and $\hat{p}_{\text{OT}}$ where recorded (`GT01`–`GT04`, `GT06`), and keep `GT05`'s blank `ngs_alt_reads` flagged as `offtarget-channel-unrecorded` rather than substituting zero (which would falsely certify zero off-target reads).
3. Recognize that `GT01`–`GT03` (`lot-alpha-sweep`) and `GT04`–`GT06` (`lot-beta-sweep`) share lot-level parameters ($N_{\text{tot}}$ and qPCR slope) and therefore are not six independent biological replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic ddPCR titer, empty/full capsid, and off-target NGS reconciliation`).

## 6. Limits and Provenance

All traces are synthetic analytical tables with zero measurement rain, spectral scatter, or PCR dropout bias. This lab provides no clinical diagnostic assay protocol, GMP lot-release qualification, or human dosing decision support. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
