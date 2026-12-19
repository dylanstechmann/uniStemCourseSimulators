# Virtual Lab: Synthetic HTS, SPR Kinetics, and Hepatocyte $CL_{\text{int}}$ Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every assay readout, kinetic rate, clearance slope, and compound label in [discovery-assay-traces.csv](/api/v1/courses/drug-discovery-translation/resources/labs/discovery-assay-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real compound screen, clinical pharmacology study, regulatory filing, or human dosing recommendation.

## 1. Investigation Question and Learning Objectives

Translational discovery pipelines merge primary high-throughput screening quality controls ($Z'$-factor), surface plasmon resonance (SPR) target-engagement kinetics ($k_{\text{on}}, k_{\text{off}}, K_D$), and in-vitro hepatocyte substrate-depletion clearance ($CL_{\text{int,u}}$) into unified compound dossiers. When synthetic records `DD01` through `DD06` span two correlated analog series (`scaffold-alpha` and `scaffold-beta`), how do we audit quantitative channel consistency while isolating kinetic artifacts and preserving unrecorded fields?

By completing this virtual lab, you will:
1. Recompute HTS plate $Z'$-factor from positive and negative control statistics across synthetic records `DD01`–`DD06`.
2. Verify thermodynamic-kinetic consistency between SPR $K_{D,\text{pred}} = (k_{\text{off}}/k_{\text{on}}) \times 10^9\text{ nM}$ and recorded `measured_kd_nm`, flagging the kinetic mismatch in `DD04`.
3. Reconcile unbound hepatocyte intrinsic clearance $CL_{\text{int,u}}$ while preserving blank unrecorded cells (`DD05`) and correlated series provenance.

## 2. Dataset and Data Dictionary

Download [discovery-assay-traces.csv](/api/v1/courses/drug-discovery-translation/resources/labs/discovery-assay-traces.csv) and inspect a preserved working copy. Confirm **6** rows (`DD01` through `DD06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_compound` | string | Synthetic trace and compound identifiers (`Synthetic-Cmpd-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `scaffold-alpha` (`DD01..DD03`) and `scaffold-beta` (`DD04..DD06`) are correlated chemical series, not independent replicates |
| `pos_mean_rfu`, `neg_mean_rfu`, `pos_sd_rfu`, `neg_sd_rfu` | RFU | HTS positive and negative control means and standard deviations |
| `measured_z_prime` | dimensionless | Recorded plate $Z'$-factor |
| `k_on_per_m_s`, `k_off_per_s`, `measured_kd_nm` | $\text{M}^{-1}\text{s}^{-1}$, $\text{s}^{-1}$, $\text{nM}$ | SPR association rate, dissociation rate, and reported $K_D$ |
| `k_dep_per_min`, `cell_conc_1e6_per_ml`, `f_u_inc` | $\text{min}^{-1}$, $10^6\text{ cells/mL}$, dimensionless | Hepatocyte depletion rate, cell concentration, and unbound incubation fraction |
| `measured_cl_int_u_ul_min_1e6` | $\mu\text{L/(min}\cdot 10^6\text{ cells)}$ | Unbound intrinsic clearance; blank in `DD05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `spr-kd-mismatch`, or `hepatocyte-channel-unrecorded` |

## 3. Governing Equations

1. **HTS $Z'$-factor:**
   $$Z' = 1 - \frac{3(\sigma_p + \sigma_n)}{|\mu_p - \mu_n|}.$$
2. **SPR kinetic $K_D$ and residence time:**
   $$K_{D,\text{pred}} = \frac{k_{\text{off}}}{k_{\text{on}}} \times 10^9 \quad [\text{nM}], \qquad \tau = \frac{1}{k_{\text{off}}} \quad [\text{s}].$$
3. **Unbound hepatocyte intrinsic clearance:**
   $$CL_{\text{int,u,pred}} = \frac{k_{\text{dep}} \times 1000}{C_{\text{cell}}\,f_{u,\text{inc}}} \quad \left[\frac{\mu\text{L}}{\text{min}\cdot 10^6\text{ cells}}\right].$$

## 4. Worked Reconciliation of Record `DD01`

For `DD01` (`Synthetic-Cmpd-A1`, part of `scaffold-alpha`):
- **HTS $Z'$-factor:** With $\mu_p = 12{,}000$, $\mu_n = 2{,}000$, $\sigma_p = 600$, and $\sigma_n = 400$:
  $$Z' = 1 - \frac{3(600 + 400)}{12{,}000 - 2{,}000} = 1 - \frac{3{,}000}{10{,}000} = 0.7000.$$
- **SPR kinetics:** With $k_{\text{on}} = 2.50 \times 10^5\text{ M}^{-1}\text{s}^{-1}$ and $k_{\text{off}} = 1.25 \times 10^{-2}\text{ s}^{-1}$:
  $$K_{D,\text{pred}} = \frac{1.25 \times 10^{-2}}{2.50 \times 10^5} \times 10^9 = 50.00\text{ nM}, \qquad \tau = \frac{1}{1.25 \times 10^{-2}} = 80.0\text{ s}.$$
  Predicted $K_D$ matches `measured_kd_nm = 50.00` identically.
- **Hepatocyte clearance:** With $k_{\text{dep}} = 0.0160\text{ min}^{-1}$, $C_{\text{cell}} = 1.00 \times 10^6\text{ cells/mL}$, and $f_{u,\text{inc}} = 0.80$:
  $$CL_{\text{int,u,pred}} = \frac{0.0160 \times 1000}{1.00 \times 0.80} = 20.00\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)},$$
  matching `measured_cl_int_u_ul_min_1e6 = 20.00` cleanly.

## 5. Analysis Sequence and Self-Check

1. Recompute $Z'$, $K_{D,\text{pred}}$, and $CL_{\text{int,u,pred}}$ across all six records (`DD01`–`DD06`). Identify why `DD03` fails the HTS gate ($Z' = 0.4600 < 0.500$) while `DD04` fails SPR kinetic reconciliation: $k_{\text{off}}/k_{\text{on}} = 10.00\text{ nM}$, yet `measured_kd_nm = 42.00\text{ nM}$ ($4.20\times$ discrepancy, indicating mass-transport limitation, conformational slow phase, or non-1:1 heterogeneity).
2. Reconcile $CL_{\text{int,u}}$ wherever recorded (`DD01`–`DD04`, `DD06`), and preserve `DD05` (`hepatocyte-channel-unrecorded`) as missing rather than substituting zero (which would falsely certify total metabolic stability!).
3. Note that `DD01`–`DD03` (`scaffold-alpha`) share identical plate control means and chemical core and cannot be treated as six independent chemical series.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic HTS, SPR kinetics, and hepatocyte clearance reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero analytical noise beyond controlled mismatch checks. This lab provides no clinical pharmacology prediction, regulatory dossier evidence, or human dosing guidance. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
