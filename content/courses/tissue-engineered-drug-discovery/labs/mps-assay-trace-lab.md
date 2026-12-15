# Virtual Lab: Synthetic MPS Shear, Permeability, PDMS Sorption, and Z'-Factor Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every chip dimension, flow rate, resistance, partition coefficient, and assay signal in [mps-assay-traces.csv](/api/v1/courses/tissue-engineered-drug-discovery/resources/labs/mps-assay-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real experimental lot data, clinical assays, or regulatory submissions.

## 1. Investigation Question and Learning Objectives

Microphysiological drug-screening platforms integrate hydrodynamic conditioning ($\tau_w$), barrier electrical integrity ($\text{TEER}_{\text{net}}$), sorption-corrected apparent permeability ($P_{\text{app}}$), and plate-level statistical quality ($Z'$-factor). When six synthetic traces `MPS01` through `MPS06` span two correlated device-material batches (`pdms-batch` and `coc-batch`), how do we reconcile measured outputs against governing equations while catching sorption-normalization errors, preserving blank unrecorded channels, and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute parallel-plate wall shear stress $\tau_w$, net unit-area $\text{TEER}_{\text{net}}$, and HTS $Z'$-factor across synthetic trace records `MPS01`–`MPS06`.
2. Reconcile sorption-corrected donor free concentration $C_{\text{free}}$ and apparent permeability $P_{\text{app}}$, diagnosing the `MPS04` nominal-vs-free normalization mismatch.
3. Preserve blank unrecorded TEER channels (`MPS05`) without zero-imputation and recognize correlated batch provenance across `pdms-batch` and `coc-batch`.

## 2. Dataset and Data Dictionary

Download [mps-assay-traces.csv](/api/v1/courses/tissue-engineered-drug-discovery/resources/labs/mps-assay-traces.csv) and inspect **6** rows (`MPS01` through `MPS06`) and **24** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_chip` | string | Synthetic trace and chip identifiers (`Synthetic-Chip-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `pdms-batch` (`MPS01..MPS03`) and `coc-batch` (`MPS04..MPS06`) are correlated device batches, not independent replicates |
| `flow_ul_min`, `width_um`, `height_um`, `viscosity_pa_s` | $\mu\text{L/min}$, $\mu\text{m}$, $\mu\text{m}$, $\text{Pa}\cdot\text{s}$ | Perfusate flow $Q$, channel width $w$, height $h$, and dynamic viscosity $\mu$ |
| `r_total_ohm`, `r_blank_ohm`, `area_cm2` | $\Omega$, $\Omega$, $\text{cm}^2$ | Total resistance $R_{\text{tot}}$ (blank in `MPS05`), cell-free blank $R_{\text{blank}}$, and membrane area $A_{\text{mem}}$ |
| `k_pdms`, `v_pdms_over_v_med`, `c_nom_uM`, `flux_pmol_cm2_s` | dimensionless, dimensionless, $\mu\text{M}$, $\text{pmol}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$ | Partition coefficient $K_{\text{PDMS}}$, volume ratio $r_V$, nominal concentration $C_{\text{nom}}$, and receiver flux $J$ |
| `mu_pos`, `mu_neg`, `sigma_pos`, `sigma_neg` | RLU | Positive and negative control means and standard deviations |
| `measured_tau_w_pa`, `measured_teer_ohm_cm2`, `measured_p_app_cm_s`, `measured_z_prime` | $\text{Pa}$, $\Omega\cdot\text{cm}^2$, $\text{cm/s}$, dimensionless | Recorded channels; `measured_teer_ohm_cm2` blank in `MPS05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `sorption-normalization-mismatch`, or `teer-channel-unrecorded` |

## 3. Governing Equations

1. **Wall shear stress** ($Q_{\text{SI}} = Q_{\mu\text{L/min}} \times 10^{-9}/60\text{ m}^3/\text{s}$, $w$ and $h$ in $\text{m}$):
   $$\tau_w = \frac{6\,\mu\,Q_{\text{SI}}}{w\,h^2} \quad [\text{Pa}].$$
2. **Net unit-area TEER:**
   $$\text{TEER}_{\text{net}} = \left(R_{\text{total}} - R_{\text{blank}}\right)\,A_{\text{mem}} \quad [\Omega\cdot\text{cm}^2].$$
3. **Sorption-corrected free donor concentration and apparent permeability** ($1\ \mu\text{M} = 1000\text{ pmol/cm}^3$):
   $$f_{\text{free}} = \frac{1}{1 + K_{\text{PDMS}}\,r_V}, \qquad C_{\text{free}} = f_{\text{free}}\,C_{\text{nom}}, \qquad P_{\text{app,pred}} = \frac{J}{1000\,C_{\text{free}}} \quad [\text{cm/s}].$$
4. **HTS $Z'$-factor:**
   $$Z' = 1 - \frac{3\,(\sigma_p + \sigma_n)}{|\mu_p - \mu_n|}.$$

## 4. Worked Reconciliation of Record `MPS01`

For `MPS01` (`Synthetic-Chip-A1`, part of `pdms-batch`):
- **Wall shear stress:** $Q_{\text{SI}} = 10.0 \times 10^{-9}/60 = 1.6667 \times 10^{-10}\text{ m}^3/\text{s}$, $w = 5.00 \times 10^{-4}\text{ m}$, $h = 1.00 \times 10^{-4}\text{ m}$, giving $\tau_w = \frac{6(8.00 \times 10^{-4})(1.6667 \times 10^{-10})}{5.00 \times 10^{-4} \times 1.00 \times 10^{-8}} = 0.1600\text{ Pa}$.
- **Net TEER:** $\text{TEER}_{\text{net}} = (1120 - 120) \times 0.33 = 330.0\ \Omega\cdot\text{cm}^2$.
- **Sorption-corrected permeability:** $f_{\text{free}} = \frac{1}{1 + 0.50 \times 4.00} = 0.33333$, so $C_{\text{free}} = 3.3333\ \mu\text{M} = 3333.3\text{ pmol/cm}^3$ and $P_{\text{app,pred}} = \frac{0.045}{3333.3} = 1.3500 \times 10^{-5}\text{ cm/s}$.
- **$Z'$-factor:** $Z' = 1 - \frac{3(55.0 + 25.0)}{|1000 - 200|} = 0.7000$.

## 5. Analysis Sequence and Self-Check

1. Recompute $\tau_w$, $\text{TEER}_{\text{net}}$, $P_{\text{app,pred}}$, and $Z'$ for all six records (`MPS01`–`MPS06`). Explain why `MPS04` fails permeability reconciliation: with $K_{\text{PDMS}} = 10.0$ and $r_V = 0.10$, $f_{\text{free}} = 0.500$, giving $P_{\text{app,pred}} = 2.00 \times 10^{-5}\text{ cm/s}$, whereas `measured_p_app_cm_s` ($1.00 \times 10^{-5}\text{ cm/s}$) was erroneously normalized against nominal $C_{\text{nom}}$ instead of $C_{\text{free}}$.
2. Leave `MPS05` explicitly flagged as `teer-channel-unrecorded` rather than substituting zero TEER (which would falsely indicate complete tight-junction lysis).
3. Note that `MPS01`–`MPS03` share identical channel geometry, $r_V$, and $R_{\text{blank}}$ (`pdms-batch`) and cannot be treated as independent statistical samples of chip fabrication.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic MPS shear, permeability, PDMS sorption, and Z'-factor`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero experimental measurement noise. This lab provides no clinical assay qualification, human dosing rule, or regulatory clearance claim. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
