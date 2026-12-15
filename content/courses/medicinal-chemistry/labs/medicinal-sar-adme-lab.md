# Virtual Lab: Synthetic SAR–ADME Trace Reconciliation (Cheng–Prusoff, Microsomal $CL_{\text{int,u}}$, and PAMPA $P_e$)

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every affinity, enzyme rate, microsomal half-life, and PAMPA concentration in [sar-adme-traces.csv](/api/v1/courses/medicinal-chemistry/resources/labs/sar-adme-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real assay measurements, wet-lab synthesis protocols, clinical predictions, or human dosing.

## 1. Investigation Question and Learning Objectives

Integrated medicinal chemistry lead-profiling traces combine biochemical enzyme inhibition ($\text{IC}_{50}$, $[S]$, $K_m$, $K_i$), NADPH-dependent microsomal stability ($t_{1/2}$, $C_{\text{prot}}$, $f_{u,\text{inc}}$, $CL_{\text{int,u}}$), and PAMPA passive permeability ($P_e$). When synthetic records `MC01` through `MC06` are collected across two structural analog series (`quinazoline-series` and `indole-series`), how do we audit each recorded channel against governing physical equations while preserving unrecorded blanks and non-independent series structure?

By completing this virtual lab, you will:
1. Recompute competitive Cheng–Prusoff inhibition constants $K_{i,\text{pred}}$ across synthetic traces `MC01`–`MC06` and diagnose kinetic mismatches (`MC04`).
2. Verify unbound microsomal intrinsic clearance $CL_{\text{int,u}}$ from depletion half-life, protein concentration, and $f_{u,\text{inc}}$.
3. Reconcile exact logarithmic PAMPA effective permeability $P_e$ while preserving blank unrecorded channels (`MC05`) and correlated series provenance.

## 2. Dataset and Data Dictionary

Download [sar-adme-traces.csv](/api/v1/courses/medicinal-chemistry/resources/labs/sar-adme-traces.csv) and work on a preserved copy. Confirm **6** rows (`MC01` through `MC06`) and **20** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_compound` | string | Synthetic analog identifiers (`Synthetic-Quinazoline-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `quinazoline-series` (`MC01..MC03`) and `indole-series` (`MC04..MC06`) are correlated series, not independent replicates |
| `ic50_nM`, `substrate_uM`, `km_uM`, `recorded_ki_nM` | $\text{nM}$, $\mu\text{M}$, $\mu\text{M}$, $\text{nM}$ | Measured $\text{IC}_{50}$, substrate $[S]$, $K_m$, and reported $K_i$ |
| `t_half_mic_min`, `c_prot_mg_ml`, `fu_inc`, `recorded_cl_int_u_ul_min_mg` | $\text{min}$, $\text{mg/mL}$, dimensionless, $\mu\text{L}/(\text{min}\cdot\text{mg})$ | Microsomal depletion half-life, protein density, unbound fraction, and reported $CL_{\text{int,u}}$ |
| `pampa_vd_ml`, `pampa_va_ml`, `pampa_area_cm2`, `pampa_time_s`, `pampa_cd0_uM`, `pampa_ca_uM` | $\text{mL}$, $\text{mL}$, $\text{cm}^2$, $\text{s}$, $\mu\text{M}$, $\mu\text{M}$ | PAMPA donor/acceptor volumes, membrane area, duration, initial donor concentration, and acceptor concentration (blank in `MC05` means unrecorded, never zero!) |
| `recorded_pe_1e6_cm_s` | $10^{-6}\text{ cm/s}$ | Reported effective permeability; blank in `MC05` |
| `evidence_status` | string | `complete`, `ic50-cheng-prusoff-mismatch`, or `pampa-channel-unrecorded` |

## 3. Governing Equations

1. **Competitive Cheng–Prusoff equation:**
   $$K_{i,\text{pred}} = \frac{\text{IC}_{50}}{1 + [S]/K_m} \quad [\text{nM}].$$
2. **Unbound microsomal intrinsic clearance:**
   $$CL_{\text{int,u,pred}} = \frac{1000\,\ln 2}{t_{1/2}\,C_{\text{prot}}\,f_{u,\text{inc}}} \quad [\mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}].$$
3. **PAMPA effective permeability ($C_{\text{eq}} = \frac{V_D C_{D,0}}{V_D + V_A}$):**
   $$P_{e,\text{pred}} = -\frac{V_D\,V_A}{(V_D + V_A)\,A\,t}\ln\!\left(1 - \frac{C_A(t)}{C_{\text{eq}}}\right) \quad [\text{cm/s}], \qquad P_{e,10^{-6}} = P_{e,\text{pred}} \times 10^6.$$

## 4. Worked Reconciliation of Record `MC01`

For `MC01` (`Synthetic-Quinazoline-A1`, part of `quinazoline-series`):
- **Cheng–Prusoff $K_i$:** $K_{i,\text{pred}} = \frac{60.0}{1 + 40.0/20.0} = \frac{60.0}{3.00} = 20.0\text{ nM}$, matching `recorded_ki_nM = 20.0`.
- **Unbound microsomal clearance:**
  $$CL_{\text{int,u,pred}} = \frac{1000 \times 0.693147}{46.210 \times 0.50 \times 0.50} = 60.00\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}.$$
- **PAMPA $P_e$:** With $C_{\text{eq}} = \frac{0.200 \times 100.0}{0.400} = 50.0\ \mu\text{M}$:
  $$P_{e,10^{-6}} = -\frac{(0.200)(0.200) \times 10^6}{(0.400)(0.300)(14400)}\ln\!\left(1 - \frac{16.0}{50.0}\right) = -23.1481 \times \ln(0.680) = 8.9274 \times 10^{-6}\text{ cm/s}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $K_{i,\text{pred}}$ and $CL_{\text{int,u,pred}}$ for all six traces (`MC01`–`MC06`). Explain why `MC04` fails competitive Cheng–Prusoff consistency: its parameters yield $K_{i,\text{pred}} = 24.0\text{ nM}$, whereas `recorded_ki_nM = 80.0 nM` ($3.33\times$ higher), pointing to noncompetitive/uncompetitive inhibition or tight-binding $[E]_T$ depletion rather than simple competitive displacement.
2. Recompute $P_{e,10^{-6}}$ where `pampa_ca_uM` is recorded (`MC01`–`MC04`, `MC06`), and leave `MC05` explicitly flagged as unrecorded rather than substituting zero permeability (which would falsely score the compound as impermeable).
3. Note that `MC01`–`MC03` (`quinazoline-series`) and `MC04`–`MC06` (`indole-series`) are SAR congeneric series sharing common core scaffolds, not statistically independent random chemical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic SAR–ADME trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero analytical LC-MS/MS noise or formulation interactions. This lab provides no preparative synthesis protocol, biological tissue model, clinical translation guidance, or human dosing recommendation. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
