# Virtual Lab: Synthetic ELISA 4-PL, SPR Affinity, and Flow-Cytometry Spillover Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Immunology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every construct, association/dissociation rate, ELISA parameter, optical response, and flow-cytometry channel reading in [immune-binding-flow-traces.csv](/api/v1/courses/immunology/resources/labs/immune-binding-flow-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, clinical diagnostic cutoff, or wet-lab assay protocol.

## 1. Experimental Question and Learning Objectives

Quantitative immunology pipelines integrate binding kinetics (surface plasmon resonance, SPR), soluble concentration readouts (4-parameter logistic ELISA), and multiparameter single-cell cytometric gating (spillover-compensated fluorescence). When synthetic constructs `IM01` through `IM06` are measured across all three modalities, how do we verify kinetic-versus-equilibrium SPR self-consistency, invert 4-PL absorbance values while preserving unrecorded blanks, and solve the $2 \times 2$ spillover matrix?

By completing this virtual lab, you will:
1. Recompute kinetic dissociation constants $K_{d,\text{kin}} = k_{\text{off}} / k_{\text{on}}$ (converted to $\text{nM}$) and reconcile them against reported steady-state $K_{d,\text{eq}}$, flagging non-ideal discrepancies.
2. Invert 4-parameter logistic ELISA readouts into analyte concentrations while preserving unrecorded channels (`IM05`) as unknown rather than imputing zero.
3. Solve the $2 \times 2$ flow-cytometry spillover matrix $\mathbf{M}^{-1}\mathbf{y}$ for compensated channel intensities $x_1$ and $x_2$ and submit a reconciled CSV summary table.

## 2. Dataset and Data Dictionary

Download [immune-binding-flow-traces.csv](/api/v1/courses/immunology/resources/labs/immune-binding-flow-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`IM01` through `IM06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_construct` | string | Synthetic record and construct identifiers (`SynthAb-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `kon_per_m_s`, `koff_per_s` | $\text{M}^{-1}\text{s}^{-1}$, $\text{s}^{-1}$ | SPR association rate $k_{\text{on}}$ and dissociation rate $k_{\text{off}}$ |
| `kd_eq_nm` | $\text{nM}$ | Reported steady-state equilibrium $K_{d,\text{eq}}$ |
| `elisa_a`, `elisa_d`, `elisa_c_nm`, `elisa_b` | $\text{AU}, \text{AU}, \text{nM}, -$ | 4-PL asymptotes $A, D$, midpoint $C$, and Hill slope $B$ |
| `elisa_y_obs` | $\text{AU}$ | Measured optical signal $y$; blank in `IM05` means unrecorded |
| `flow_y1`, `flow_y2` | $\text{AU}$ | Uncompensated raw detector intensities $y_1, y_2$ |
| `spill_12`, `spill_21` | fraction | Spectral spillover fractions $s_{12}$ ($1 \to 2$) and $s_{21}$ ($2 \to 1$) |
| `evidence_status` | string | `complete`, `spr-equilibrium-mismatch`, or `elisa-channel-unrecorded` |

## 3. Governing Equations

1. **SPR kinetic dissociation constant:**
   $$K_{d,\text{kin}} = \left(\frac{k_{\text{off}}}{k_{\text{on}}}\right) \times 10^9 \quad [\text{nM}].$$
2. **ELISA 4-PL inversion (only when `elisa_y_obs` is recorded and $A < y < D$):**
   $$x_{\text{4PL}} = C \left(\frac{y - A}{D - y}\right)^{1/B} \quad [\text{nM}].$$
3. **2x2 Flow-cytometry spillover compensation:**
   $$\Delta = 1 - s_{12} s_{21}, \qquad x_1 = \frac{y_1 - s_{21} y_2}{\Delta}, \qquad x_2 = \frac{y_2 - s_{12} y_1}{\Delta}.$$

## 4. Worked Reconciliation of Record `IM01`

For `IM01` (`SynthAb-A1`):
- **SPR affinity check:** $K_{d,\text{kin}} = (0.0010 / 200000) \times 10^9 = 5.00\text{ nM}$, matching reported $K_{d,\text{eq}} = 5.0\text{ nM}$ (`evidence_status = complete`).
- **4-PL ELISA concentration:** With $A = 0.10$, $D = 2.50$, $C = 12.0\text{ nM}$, $B = 1.25$, and $y = 1.30$,
  $$x_{\text{4PL}} = 12.0 \left(\frac{1.30 - 0.10}{2.50 - 1.30}\right)^{0.80} = 12.00\text{ nM}.$$
- **Flow spillover compensation:** $\Delta = 1 - (0.25)(0.10) = 0.975$, giving $x_1 = (1000.0 - 45.0)/0.975 = 979.49\text{ AU}$ and $x_2 = (450.0 - 250.0)/0.975 = 205.13\text{ AU}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $K_{d,\text{kin}}$ for all six records (`IM01`–`IM06`). Confirm why `IM04` is flagged `spr-equilibrium-mismatch`: $K_{d,\text{kin}} = 0.0020 / 400000 \times 10^9 = 5.00\text{ nM}$, whereas $K_{d,\text{eq}} = 18.0\text{ nM}$ ($3.6\times$ discrepancy, signaling mass-transport limitation, incomplete equilibrium, or biphasic surface heterogeneity rather than a single 1:1 Langmuir site).
2. Recompute $x_{\text{4PL}}$ for recorded rows (`IM01`–`IM04`, `IM06`) and keep `IM05` explicitly unrecorded rather than substituting zero signal.
3. Recompute compensated flow intensities $(x_1, x_2)$ for all six rows, then prepare the 4-row complete-record summary CSV (`IM01`, `IM02`, `IM03`, `IM06`) excluding `IM04` and `IM05` for the formative upload check.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic ELISA 4-PL, SPR affinity, and flow-cytometry reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero experimental variance, ideal single-site Langmuir kinetics outside `IM04`, and noiseless PMT spillover fractions. This lab supplies no wet-lab pipetting instructions, cytometer voltage alignment procedures, clinical cutoffs, or diagnostic advice. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
