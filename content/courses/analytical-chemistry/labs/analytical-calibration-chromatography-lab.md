# Virtual Lab: Synthetic Standard-Addition, van Deemter, and Spike-Recovery Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every analyte, signal, blank standard deviation, van Deemter coefficient, and chromatographic parameter in [calibration-chromatography-qc.csv](/api/v1/courses/analytical-chemistry/resources/labs/calibration-chromatography-qc.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is a laboratory measurement, instrument SOP, or clinical/regulatory claim.

## 1. Experimental Question and Learning Objectives

Modern analytical workflows pair calibration quantification (detection limits and matrix-matched standard additions) with chromatographic separation performance (van Deemter plate height and Purnell resolution). When synthetic batch rows `AC01` through `AC06` report external calibration slopes, unspiked/spiked signals, van Deemter coefficients, and retention parameters side by side, how do we detect matrix suppression, preserve unrecorded spike channels without imputing zero, and diagnose band-broadening regimes?

By completing this virtual lab, you will:
1. Recompute $\text{LOD} = 3\sigma_{\text{blank}}/m$, $\text{LOQ} = 10\sigma_{\text{blank}}/m$, standard-addition concentration $C_{\text{SA}}$, and matrix sensitivity ratio $m_{\text{SA}}/m$ while preserving unrecorded spike channels as unknown.
2. Recompute van Deemter plate height $H(u) = A + B/u + C u$, optimal velocity $u_{\text{opt}} = \sqrt{B/C}$, plate count $N = L/H$, and Purnell resolution $R_s$ across synthetic operating velocities.
3. Distinguish correlated synthetic scenario rows from independent replicate measurements and explain why external calibration fails under multiplicative matrix suppression.

## 2. Dataset and Data Dictionary

Download [calibration-chromatography-qc.csv](/api/v1/courses/analytical-chemistry/resources/labs/calibration-chromatography-qc.csv) and work on a preserved copy. Confirm there are **6** rows (`AC01` through `AC06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_analyte` | string | Scenario identifiers (`AC01..AC06`, `SynthAnalyte-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `blank_sd_signal`, `calib_slope_sig_per_um` | signal, signal/$\mu$M | Procedural blank standard deviation $\sigma_{\text{blank}}$ and neat calibration slope $m$ |
| `unspiked_signal`, `spike_conc_um`, `spiked_signal` | signal, $\mu$M, signal | Constant-volume standard-addition signals $S_0$, spike $\Delta C$, and $S_1$; blank in `AC05` means unrecorded |
| `column_length_mm`, `van_a_um`, `van_b_um2_per_s`, `van_c_ms` | mm, $\mu$m, $\mu\text{m}^2/\text{s}$, ms | Column length $L$ and van Deemter terms $A$, $B$, $C$ |
| `velocity_mm_per_s` | mm/s | Average mobile-phase linear velocity $u$ ($1\text{ mm/s} = 1000\ \mu\text{m/s}$) |
| `k1`, `k2`, `alpha` | dimensionless | Retention factors $k_1', k_2'$ and selectivity $\alpha = k_2'/k_1'$ |
| `evidence_status` | string | `complete`, `matrix-suppression-drift`, or `spike-channel-unrecorded` |

**Important statistical boundary:** Rows `AC01`–`AC06` represent distinct synthetic scenario conditions (not independent replicate injections of a single homogeneous sample), so never pool them into a single standard deviation.

## 3. Governing Equations and Unit Conversions

1. **Detection and quantification limits (neat calibration slope $m$):**
   $$\text{LOD} = \frac{3\,\sigma_{\text{blank}}}{m} \quad [\mu\text{M}], \qquad \text{LOQ} = \frac{10\,\sigma_{\text{blank}}}{m} \quad [\mu\text{M}].$$
2. **Constant-volume standard addition (when `spiked_signal` is recorded):**
   $$m_{\text{SA}} = \frac{S_1 - S_0}{\Delta C}, \qquad C_{\text{SA}} = \frac{S_0}{S_1 - S_0}\,\Delta C \quad [\mu\text{M}], \qquad \text{Matrix Ratio} = \frac{m_{\text{SA}}}{m}.$$
   By contrast, naive external calibration estimates $C_{\text{ext}} = S_0 / m$.
3. **van Deemter plate height, plate count, and Purnell resolution:**
   Convert $u_{\mu\text{m/s}} = 1000\,u_{\text{mm/s}}$ and $C_{\text{s}} = C_{\text{ms}} \times 10^{-3}\text{ s}$ (note $C_{\text{ms}} \cdot u_{\text{mm/s}}$ numerically equals $\mu\text{m}$ directly!). Then:
   $$H = A + \frac{B}{1000\,u_{\text{mm/s}}} + C_{\text{ms}}\,u_{\text{mm/s}} \quad [\mu\text{m}], \qquad N = \frac{1000\,L_{\text{mm}}}{H},$$
   $$R_s = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2'}{1 + k_2'}\right).$$

## 4. Worked Reconciliation of Record `AC01`

For `AC01` (`SynthAnalyte-A1`):
- **LOD and LOQ:** $\text{LOD} = 3(0.36) / 4.50 = 0.240\ \mu\text{M}$; $\text{LOQ} = 10(0.36) / 4.50 = 0.800\ \mu\text{M}$.
- **Standard addition vs. neat calibration:** $m_{\text{SA}} = (36.00 - 18.00)/4.00 = 4.50\text{ sig}/\mu\text{M}$, matching $m = 4.50$ ($\text{Matrix Ratio} = 1.000$). Both methods give $C = 4.00\ \mu\text{M}$.
- **van Deemter and Purnell:** $H = 2.00 + 2400/1000 + 3.00(1.00) = 7.40\ \mu\text{m}$, giving $N = 150{,}000 / 7.40 = 20{,}270.3$ plates and $R_s = \frac{\sqrt{20{,}270.3}}{4}\left(\frac{0.12}{1.12}\right)\left(\frac{2.80}{3.80}\right) = 2.811$.

## 5. Analysis Sequence and Self-Check

1. Recompute $m_{\text{SA}}$, $C_{\text{SA}}$, $C_{\text{ext}}$, and $m_{\text{SA}}/m$ across all recorded rows (`AC01`–`AC04`, `AC06`). Inspect `AC04`: $m_{\text{SA}} = 2.40$ vs. $m = 4.00$ ($\text{Matrix Ratio} = 0.600$, $-40.0\%$ matrix suppression), causing naive external calibration ($3.60\ \mu\text{M}$) to underestimate the standard-addition concentration ($6.00\ \mu\text{M}$) by $40\%$.
2. Inspect `AC05`: `spiked_signal` is blank (`spike-channel-unrecorded`). Preserve this field as unknown rather than substituting zero (substituting zero would yield nonsensical negative $m_{\text{SA}}$), while still computing $H = 6.30\ \mu\text{m}$, $N = 23{,}809.5$, and $R_s = 2.695$.
3. Compare `AC02` ($u = 2.00\text{ mm/s}$, $C u = 6.00\ \mu\text{m}$ mass-transfer dominant) against `AC03` ($u = 0.40\text{ mm/s}$, $B/u = 6.00\ \mu\text{m}$ axial-diffusion dominant), noting both produce $H = 9.20\ \mu\text{m}$ on opposite sides of $u_{\text{opt}} = 0.8944\text{ mm/s}$.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: standard-addition, van Deemter, and spike-recovery reconciliation`).

## 6. Limits and Provenance

All traces and QC records are deterministic synthetic outputs assuming zero injector volume variance, Gaussian peak shapes, and ideal linear matrix dilution. This lab provides no instrument calibration SOPs, column conditioning instructions, or regulatory batch-release rules. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
