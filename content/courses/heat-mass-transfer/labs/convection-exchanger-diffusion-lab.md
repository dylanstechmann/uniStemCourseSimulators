# Virtual Lab: Convective Heat Transfer, Counterflow Exchanger & Chilton–Colburn Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every pipe Reynolds number, heat-transfer coefficient, exchanger duty, and molar mass flux in [convection-exchanger-diffusion-traces.csv](/api/v1/courses/heat-mass-transfer/resources/labs/convection-exchanger-diffusion-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical test-rig calibration or plant qualification certificate.

## 1. Investigation Question and Learning Objectives

Multi-channel transport rigs simultaneously log internal turbulent convection ($h$), counterflow heat-exchanger duty ($\dot{Q}$), and evaporative/sublimative mass flux ($N''_A$). When synthetic traces `HM01` through `HM06` are recorded across two correlated parameter sweeps (`reynolds-sweep` and `ntu-sweep`), how do we reconcile first-principles predictions against recorded channels while preserving unrecorded channels and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute turbulent Dittus–Boelter Nusselt numbers and convection coefficients $h_{\text{pred}}$ across `HM01`–`HM06`.
2. Reconcile counterflow $\varepsilon$–NTU heat-exchanger duty $\dot{Q}_{\text{pred}}$ against recorded `measured_q_w`, diagnosing energy-balance mismatches (`HM04`).
3. Apply the Chilton–Colburn analogy $h_m = h / (\rho c_p\,Le^{2/3})$ to predict molar flux $N''_{A,\text{pred}}$ while preserving blank unrecorded channels (`HM05`) and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [convection-exchanger-diffusion-traces.csv](/api/v1/courses/heat-mass-transfer/resources/labs/convection-exchanger-diffusion-traces.csv) and work on a preserved copy. Confirm **6** rows (`HM01`–`HM06`) and **20** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_rig` | string | Synthetic trace and rig identifiers (`Synthetic-Col-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `reynolds-sweep` (`HM01..HM03`) and `ntu-sweep` (`HM04..HM06`) are correlated sweeps, not independent replicates |
| `reynolds_d`, `prandtl`, `k_fluid_w_m_k`, `tube_d_m` | dimensionless, dimensionless, $\text{W}/(\text{m}\cdot\text{K})$, $\text{m}$ | Pipe Reynolds number $Re_D$, Prandtl number $Pr$, fluid conductivity $k_f$, diameter $D$ |
| `c_min_w_k`, `c_max_w_k`, `ua_w_k`, `t_hot_in_k`, `t_cold_in_k` | $\text{W/K}$, $\text{W/K}$, $\text{W/K}$, $\text{K}$, $\text{K}$ | Counterflow heat-exchanger capacity rates, $UA$, and inlet temperatures |
| `rho_cp_j_m3_k`, `lewis_number`, `delta_c_a_mol_m3` | $\text{J}/(\text{m}^3\cdot\text{K})$, dimensionless, $\text{mol/m}^3$ | Volumetric heat capacity $\rho c_p$, Lewis number $Le$, and driving concentration difference $\Delta c_A$ |
| `measured_h_w_m2_k`, `measured_q_w` | $\text{W}/(\text{m}^2\cdot\text{K})$, $\text{W}$ | Recorded convection coefficient $h$ and heat exchanger duty $\dot{Q}$ |
| `measured_mass_flux_mol_m2_s` | $\text{mol}/(\text{m}^2\cdot\text{s})$ | Recorded molar flux $N''_A$; blank in `HM05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `energy-balance-mismatch`, or `mass-channel-unrecorded` |

## 3. Governing Equations

1. **Dittus–Boelter turbulent tube convection (heating, $n = 0.4$):**
   $$Nu_D = 0.023\,Re_D^{0.8}\,Pr^{0.4}, \qquad h_{\text{pred}} = \frac{Nu_D\,k_f}{D}.$$
2. **Counterflow heat exchanger ($C_r = C_{\min}/C_{\max}$, $\text{NTU} = UA / C_{\min}$):**
   $$\varepsilon_{\text{pred}} = \frac{1 - \exp[-\text{NTU}(1 - C_r)]}{1 - C_r\exp[-\text{NTU}(1 - C_r)]}, \qquad \dot{Q}_{\text{pred}} = \varepsilon_{\text{pred}}\,C_{\min}(T_{h,\text{in}} - T_{c,\text{in}}).$$
3. **Chilton–Colburn mass-transfer analogy:**
   $$h_{m,\text{pred}} = \frac{h_{\text{pred}}}{\rho c_p\,Le^{2/3}}, \qquad N''_{A,\text{pred}} = h_{m,\text{pred}}\,\Delta c_A.$$

## 4. Worked Reconciliation of Record `HM01`

For `HM01` (`Synthetic-Col-A1`, part of `reynolds-sweep`):
- **Convection:** $Nu_D = 0.023(18{,}000)^{0.8}(0.710)^{0.4} = 50.869$, so $h_{\text{pred}} = \frac{50.869 \times 0.0265}{0.0250} = 53.921\text{ W}/(\text{m}^2\cdot\text{K})$.
- **Heat exchanger:** $\text{NTU} = 420.0/300.0 = 1.400$, $C_r = 300.0/450.0 = 0.6667$, giving $\varepsilon_{\text{pred}} = 0.64081$ and $\dot{Q}_{\text{pred}} = 0.64081(300.0)(400.0 - 300.0) = 19{,}224.2\text{ W}$, matching `measured_q_w`.
- **Mass transfer:** $h_{m,\text{pred}} = \frac{53.921}{1180.0(1.12)^{2/3}} = 0.04237\text{ m/s}$, so $N''_{A,\text{pred}} = 0.04237(0.0450) = 1.9067 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$.

## 5. Analysis Sequence and Self-Check

1. Recompute $h_{\text{pred}}$, $\dot{Q}_{\text{pred}}$, and $N''_{A,\text{pred}}$ for all six traces (`HM01`–`HM06`). Explain why `HM04` fails energy-balance reconciliation: its predicted duty is $18{,}654.6\text{ W}$ ($\text{NTU} = 1.200$, $C_r = 0.500$), yet `measured_q_w` records only $14{,}550.6\text{ W}$ ($22\%$ deficit, flagging unmodeled shell heat loss or fouling).
2. Recompute $N''_{A,\text{pred}}$ for `HM05` from the analogy ($2.6398 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$) while leaving the missing empirical channel explicitly marked `mass-channel-unrecorded` rather than substituting zero.
3. Note that `HM01`–`HM03` share identical $(C_{\min}, C_{\max}, UA)$ and `HM04`–`HM06` share identical $(Re_D, Pr, k_f, D)$, so neither sweep forms independent statistical replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: convective heat transfer, exchanger & diffusion traces`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero sensor noise or facility qualification claims. Original text and CSV: CC BY 4.0, AI-assisted authoring.
