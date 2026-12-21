# Virtual Lab: Synthetic Culture-QC Trace Reconciliation (Growth, Buffering, Oxygen Diffusion, and Bayesian Mycoplasma)

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only).
**Data status:** every passage density, bicarbonate setpoint, oxygen consumption rate, aggregate radius, and mycoplasma posterior in [culture-qc-traces.csv](/api/v1/courses/cell-culture-stem-cell-lab/resources/labs/culture-qc-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real stem-cell lines, diagnostic reports, or clinical lot release.

## 1. Investigation Question and Learning Objectives

Laboratory quality-control logs frequently integrate cell proliferation counts, incubator $\text{CO}_2$–bicarbonate measurements, clump oxygen-diffusion limits, and mycoplasma PCR diagnostics across multi-passage series. When synthetic records `CC01` through `CC06` span two correlated reagent/incubator series (`lot-alpha-series` and `lot-beta-series`), how do we reconcile predicted first-principles metrics against logged channels while respecting unrecorded fields and non-independent series structure?

By completing this virtual lab, you will:
1. Recompute PDL-based doubling times $t_{d,\text{pred}}$ and Henderson–Hasselbalch $\text{pH}$ across `CC01`–`CC06`.
2. Verify spherical aggregate normoxic radius limits $R_{\max}$ and Bayesian mycoplasma $\text{PPV}$, flagging `CC04` for an internal growth-ledger discrepancy.
3. Preserve blank unrecorded channels (`CC05`) and correlated series provenance (`lot-alpha-series`, `lot-beta-series`) without zero-substitution or false statistical independence.

## 2. Dataset and Data Dictionary

Download [culture-qc-traces.csv](/api/v1/courses/cell-culture-stem-cell-lab/resources/labs/culture-qc-traces.csv) and inspect a preserved copy. Confirm **6** rows (`CC01` through `CC06`) and **19** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_line` | string | Trace and synthetic line identifiers (`SynthLine-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `lot-alpha-series` (`CC01..CC03`) and `lot-beta-series` (`CC04..CC06`) are correlated series |
| `n0_cells_cm2`, `nf_cells_cm2`, `elapsed_h`, `recorded_td_h` | $\text{cells/cm}^2$, $\text{h}$ | Seeded/harvested density, elapsed interval, and logged doubling time |
| `bicarbonate_mM`, `pco2_atm` | $\text{mM}$, $\text{atm}$ | Medium $[\text{HCO}_3^-]$ and incubator $p_{\text{CO}_2}$ ($\text{p}K_a' = 6.10$, $K_H = 30.0\text{ mM/atm}$) |
| `c0_o2_mM`, `q_o2_mM_s`, `aggregate_radius_um` | $\text{mM}$, $\text{mM/s}$, $\mu\text{m}$ | Surface oxygen $C_0$, consumption $q_{O_2}$, and aggregate radius ($D_{O_2} = 2.00 \times 10^{-5}\text{ cm}^2/\text{s}$) |
| `myco_prior_pi`, `myco_se`, `myco_sp` | dimensionless | Prior prevalence $\pi$, PCR sensitivity $\text{Se} = 0.960$, specificity $\text{Sp} = 0.990$ |
| `myco_pcr_result`, `myco_ppv_recorded` | string / fraction | Assay readout and logged $\text{PPV}$; blank in `CC05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `pdl-doubling-mismatch`, or `qc-channel-unrecorded` |

## 3. Governing Equations

1. **Exponential doubling time ($t_{\text{lag}} = 0$):**
   $$t_{d,\text{pred}} = \frac{t_{\text{elapsed}}}{\log_2(N_f / N_0)} \quad [\text{h}].$$
2. **Henderson–Hasselbalch $\text{pH}$:**
   $$\text{pH} = 6.10 + \log_{10}\!\left(\frac{[\text{HCO}_3^-]}{30.0\,p_{\text{CO}_2}}\right).$$
3. **Zero-$C_{\text{crit}}$ normoxic aggregate radius:**
   $$R_{\max} = 10^4\sqrt{\frac{6\,D_{O_2}\,C_0}{q_{O_2}}} \quad [\mu\text{m}].$$
4. **Bayesian mycoplasma $\text{PPV}$:**
   $$\text{PPV} = \frac{\text{Se}\,\pi}{\text{Se}\,\pi + (1 - \text{Sp})(1 - \pi)}.$$

## 4. Worked Reconciliation of Record `CC01`

For `CC01` (`SynthLine-A1`, part of `lot-alpha-series`):
- **Doubling time:** $\Delta\text{PDL} = \log_2(160000/20000) = 3.00$, so $t_{d,\text{pred}} = 60.0/3.00 = 20.000\text{ h}$, matching `recorded_td_h = 20.000`.
- **Buffer pH:** $\text{pH} = 6.10 + \log_{10}(26.0 / (30.0 \times 0.0469)) = 7.3667$.
- **Aggregate oxygen:** $R_{\max} = 10^4\sqrt{6(2.00 \times 10^{-5})(0.200)/0.0600} = 200.0\text{ }\mu\text{m}$; since $R_{\text{agg}} = 160.0\text{ }\mu\text{m} < 200.0\text{ }\mu\text{m}$, the aggregate remains normoxic ($\rho_{O_2} = 0.800$).
- **Mycoplasma PPV:** $\text{PPV} = \frac{0.960(0.020)}{0.960(0.020) + 0.010(0.980)} = 0.6621$, matching `myco_ppv_recorded`.

## 5. Analysis Sequence and Self-Check

1. Recompute $t_{d,\text{pred}}$ across all six traces and verify why `CC04` fails reconciliation: its counts imply $\Delta\text{PDL} = 3.00$ over $60.0\text{ h}$ ($t_{d,\text{pred}} = 20.000\text{ h}$), yet `recorded_td_h = 31.500 h` ($11.5\text{ h}$ discrepancy indicating an unlogged lag correction or transcription fault).
2. Leave `CC05` mycoplasma fields explicitly marked as unrecorded rather than substituting `0.0` (which would falsely report $0\%$ contamination risk without an assay).
3. Note that `CC01`–`CC03` share identical bicarbonate (`26.0 mM`) and stock lineage (`lot-alpha-series`) and cannot be pooled as independent biological replicates.
4. Complete the six formative checks in **Practice gradebook** (`Virtual lab: synthetic culture-QC trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero wet-lab noise or clinical diagnostic validity. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
