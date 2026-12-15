# Virtual Lab: Synthetic Chemostat Growth, Thermal Inactivation, and Phage Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Microbiology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every strain ID, chemostat dilution run, thermal inactivation trace, and phage multiplicity value in [microbial-kinetics-phage-traces.csv](/api/v1/courses/microbiology/resources/labs/microbial-kinetics-phage-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical laboratory measurement, clinical isolate evaluation, or wet-lab culturing protocol.

## 1. Investigation Question and Learning Objectives

Quantitative microbiology monitoring links steady-state chemostat substrate and biomass balances ($S^*$, $X^*$), thermal decimal-reduction inactivation ($D_T$, $\log_{10}$ reduction), and Poisson bacteriophage infection statistics ($P(0) = e^{-m}$). When synthetic traces `MB01` through `MB06` span two correlated parameter sweeps (`glucose-chemostat-sweep` and `thermal-phage-sweep`), how do we audit model predictions against recorded channels while preserving unrecorded blanks and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute Monod steady-state effluent substrate $S^*$ and biomass $X^*$ across synthetic dilution sweeps (`MB01`–`MB06`), flagging biomass discrepancies in `MB04`.
2. Verify thermal $Z$-value scaling $D_T = D_{\text{ref}}\,10^{(121.1 - T)/Z}$ and cumulative $\log_{10}$ reduction $t_{\text{hold}}/D_T$.
3. Reconcile Poisson uninfected host fraction $P(0) = e^{-\text{MOI}}$ while preserving the blank unrecorded channel in `MB05` and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [microbial-kinetics-phage-traces.csv](/api/v1/courses/microbiology/resources/labs/microbial-kinetics-phage-traces.csv) and work on a preserved copy. Confirm **6** rows (`MB01` through `MB06`) and **19** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_strain` | string | Synthetic trace and strain IDs (`Synthetic-K12-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `glucose-chemostat-sweep` (`MB01..MB03`) and `thermal-phage-sweep` (`MB04..MB06`) are correlated sweeps, not independent replicates |
| `s_in_g_l`, `k_s_g_l`, `mu_max_per_h`, `y_xs_g_g`, `dilution_per_h` | $\text{g/L}$, $\text{g/L}$, $\text{h}^{-1}$, $\text{g/g}$, $\text{h}^{-1}$ | Inlet feed $S_{\text{in}}$, Monod $K_s$, $\mu_{\max}$, observed yield $Y_{X/S}$, and dilution rate $D$ |
| `measured_s_out_g_l`, `measured_x_out_g_l` | $\text{g/L}$ | Recorded effluent substrate $S^*$ and steady-state biomass $X^*$ |
| `temp_c`, `d_ref_min`, `z_c`, `hold_min` | $^\circ\text{C}$, $\text{min}$, $^\circ\text{C}$, $\text{min}$ | Thermal holding temperature $T$, $D_{121.1}$, $Z$-value, and hold duration $t_{\text{hold}}$ |
| `measured_log_reduction` | decades | Recorded $\log_{10}(N_0 / N)$ thermal reduction |
| `phage_moi`, `measured_uninfected_frac` | dimensionless | Phage multiplicity $m$ and uninfected fraction $P(0)$; blank in `MB05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `chemostat-biomass-mismatch`, or `phage-channel-unrecorded` |

## 3. Governing Equations

1. **Monod chemostat steady state ($D < D_c$):**
   $$S^*_{\text{pred}} = \frac{K_s\,D}{\mu_{\max} - D} \quad [\text{g/L}], \qquad X^*_{\text{pred}} = Y_{X/S}\,(S_{\text{in}} - S^*_{\text{pred}}) \quad [\text{g/L}].$$
2. **Thermal $Z$-value scaling and $\log_{10}$ reduction:**
   $$D_T = D_{\text{ref}}\,10^{(121.1 - T)/Z} \quad [\text{min}], \qquad L_{\text{red,pred}} = \frac{t_{\text{hold}}}{D_T}.$$
3. **Poisson uninfected cell fraction:**
   $$P(0)_{\text{pred}} = e^{-\text{MOI}}.$$

## 4. Worked Reconciliation of Record `MB01`

For `MB01` (`Synthetic-K12-A1`, part of `glucose-chemostat-sweep`):
- **Chemostat steady state:** $S^*_{\text{pred}} = \frac{0.100 \times 0.200}{0.800 - 0.200} = 0.03333\text{ g/L}$ and $X^*_{\text{pred}} = 0.500\,(10.0 - 0.03333) = 4.9833\text{ g/L}$, matching the recorded columns closely.
- **Thermal inactivation:** At $T = 121.1\,^\circ\text{C}$, $D_T = 1.60\text{ min}$ and $L_{\text{red,pred}} = 19.20 / 1.60 = 12.000$ decades.
- **Phage MOI uninfected fraction:** $P(0)_{\text{pred}} = e^{-0.50} = 0.60653$, matching `measured_uninfected_frac = 0.60653`.

## 5. Analysis Sequence and Self-Check

1. Recompute $S^*_{\text{pred}}$ and $X^*_{\text{pred}}$ across all six traces. Explain why `MB04` flags `chemostat-biomass-mismatch`: its effluent substrate ($0.15000\text{ g/L}$) matches $S^*_{\text{pred}}$, yet recorded biomass ($2.1000\text{ g/L}$) sits $3.2325\text{ g/L}$ below $X^*_{\text{pred}} = 5.3325\text{ g/L}$, pointing to unmodeled maintenance diversion, overflow metabolite secretion, or biomass washout loss.
2. Recompute $D_T$ and $L_{\text{red,pred}}$ across all six rows, and compute $P(0)_{\text{pred}}$ where recorded while preserving `MB05` as explicitly unrecorded rather than substituting $0$ (which would falsely imply infinite phage multiplicity).
3. Remember that `MB01`–`MB03` (`glucose-chemostat-sweep`) share identical $(S_{\text{in}}, K_s, \mu_{\max}, Y_{X/S})$ and cannot be treated as independent biological replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic chemostat growth, thermal inactivation, and phage trace reconciliation`).

## 6. Limits and Provenance

All traces are deterministic synthetic outputs with no experimental noise, clinical microbiology relevance, or wet-lab validation. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
