# Virtual Lab: Synthetic Receptor Occupancy, Schild Shift, and Two-Compartment Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Pharmacology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every preparation, receptor constant, compartmental rate, and measured response in [receptor-compartment-traces.csv](/api/v1/courses/pharmacology/resources/labs/receptor-compartment-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents clinical assays, patient measurements, or regulatory submissions.

## 1. Investigation Question and Learning Objectives

Quantitative pharmacology experiments frequently pair equilibrium receptor-antagonist occupancy measurements ($\theta$) with two-compartment mass-balance traces ($V_{\text{ss}}, \text{AUC}_{0\to\infty}$). When six synthetic records (`PH01` through `PH06`) span two correlated sweeps (`ligand-sweep` and `chamber-sweep`), how do we audit theoretical consistency while preserving unrecorded channels and non-independent sweep structure?

By completing this virtual lab, you will:
1. Recompute Gaddum competitive receptor occupancy $\theta_{\text{pred}}$ across varying agonist and antagonist concentrations and flag kinetic or allosteric discrepancies.
2. Recompute steady-state distribution volume $V_{\text{ss}}$ and total exposure $\text{AUC}_{0\to\infty}$ from two-compartment micro-rate constants $(V_1, k_{10}, k_{12}, k_{21}, M_0)$.
3. Preserve blank unrecorded fields without zero-imputation and recognize correlated sweeps (`ligand-sweep`, `chamber-sweep`) as non-independent observations.

## 2. Dataset and Data Dictionary

Download [receptor-compartment-traces.csv](/api/v1/courses/pharmacology/resources/labs/receptor-compartment-traces.csv) and inspect its **6** rows (`PH01` through `PH06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_prep` | string | Trace and preparation identifiers (`Synthetic-Prep-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `ligand-sweep` (`PH01..PH03`) and `chamber-sweep` (`PH04..PH06`) are correlated sweeps |
| `agonist_nm`, `kd_nm`, `antagonist_nm`, `kb_nm` | $\text{nM}$ | Agonist $[A]$, $K_d$, competitive antagonist $[B]$, and $K_B$ |
| `measured_occupancy` | dimensionless | Recorded fractional receptor occupancy $\theta$ |
| `v1_l`, `k10_per_h`, `k12_per_h`, `k21_per_h`, `input_mass_mg` | $\text{L}$, $\text{h}^{-1}$, $\text{mg}$ | Central volume $V_1$, micro-rate constants, and impulse mass $M_0$ |
| `measured_vss_l`, `measured_auc_mg_h_l` | $\text{L}$, $\text{mg}\cdot\text{h/L}$ | Recorded $V_{\text{ss}}$ and $\text{AUC}_{0\to\infty}$; blank in `PH05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `occupancy-mismatch`, or `auc-channel-unrecorded` |

## 3. Governing Equations

1. **Gaddum competitive occupancy:**
   $$\theta_{\text{pred}} = \frac{[A]/K_d}{1 + [A]/K_d + [B]/K_B}.$$
2. **Two-compartment steady-state volume:**
   $$V_{\text{ss,pred}} = V_1\left(1 + \frac{k_{12}}{k_{21}}\right) \quad [\text{L}].$$
3. **Total compartmental exposure:**
   $$\text{AUC}_{\text{pred}} = \frac{M_0}{k_{10}\,V_1} \quad [\text{mg}\cdot\text{h/L}].$$

## 4. Worked Reconciliation of Record `PH01`

For `PH01` (`Synthetic-Prep-A1`, part of `ligand-sweep`):
- **Occupancy:** $[A]/K_d = 20.0/10.0 = 2.0$, $[B]/K_B = 0.0$, so $\theta_{\text{pred}} = 2.0 / (1 + 2.0 + 0.0) = 0.6667$, matching `measured_occupancy = 0.6667`.
- **Distribution volume:** $V_{\text{ss,pred}} = 15.0(1 + 0.30/0.15) = 15.0(3.0) = 45.00\text{ L}$, matching `measured_vss_l = 45.00`.
- **Total exposure:** $\text{AUC}_{\text{pred}} = 120.0 / (0.20 \times 15.0) = 120.0 / 3.0 = 40.0000\text{ mg}\cdot\text{h/L}$, matching `measured_auc_mg_h_l = 40.0000`.

## 5. Analysis Sequence and Self-Check

1. Recompute $\theta_{\text{pred}}$, $V_{\text{ss,pred}}$, and $\text{AUC}_{\text{pred}}$ for all six records (`PH01`–`PH06`). Verify why `PH04` fails occupancy reconciliation: Gaddum predicts $\theta_{\text{pred}} = (24/8)/(1 + 24/8 + 40/20) = 3.0/6.0 = 0.5000$, whereas the trace records $0.7500$ (+$0.2500$ excess), signaling an unmodeled positive allosteric or receptor-reserve artifact despite matching $V_{\text{ss}}$ and $\text{AUC}$.
2. Recompute $\text{AUC}_{\text{pred}}$ for `PH05` ($160 / (0.25 \times 20) = 32.00\text{ mg}\cdot\text{h/L}$) while keeping `measured_auc_mg_h_l` explicitly flagged as missing rather than substituting zero.
3. Note that `PH01`–`PH03` share identical compartmental constants $(V_1, k_{10}, k_{12}, k_{21}, M_0)$ and cannot be treated as independent replicates of chamber clearance.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic receptor occupancy, Schild shift, and two-compartment trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero biological assay variability. This lab provides no clinical laboratory validation, therapeutic administration, or regulatory evidence. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
