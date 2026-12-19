# Virtual Lab: Synthetic Downstream Purification-Train Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every flow rate, column load, elution mass, salt washout, and HCP reading in [downstream-train-traces.csv](/api/v1/courses/biotherapeutic-manufacturing/resources/labs/downstream-train-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real facility batch records, GMP testing, or regulatory release evidence.

## 1. Investigation Question and Learning Objectives

Downstream bioprocess monitoring couples primary centrifugation clarification ($Q/\Sigma$), Protein A affinity capture mass balance ($M_{\text{eluted}} / M_{\text{load}}$), and tangential-flow diafiltration solute washout ($C_{\text{salt,res}}$). When synthetic traces `BM01` through `BM06` are logged across two correlated parameter sweeps (`resin-load-sweep` and `flux-diafiltration-sweep`), how do we reconcile governing unit-operation equations against recorded channels while flagging inconsistent mass balances and preserving missing measurements?

By completing this virtual lab, you will:
1. Recompute centrifuge recovery, Protein A capture yield, and TFF diafiltration salt washout across `BM01`–`BM06`.
2. Identify mass-balance capture-yield mismatch in trace `BM04` by comparing reported capture yield against `eluted_mass_g / load_mass_g`.
3. Reconcile correlated operating sweeps while preserving blank unrecorded `BM05` HCP channels without zero-imputation.

## 2. Dataset and Data Dictionary

Download [downstream-train-traces.csv](/api/v1/courses/biotherapeutic-manufacturing/resources/labs/downstream-train-traces.csv) and work on a preserved copy. Confirm **6** rows (`BM01` through `BM06`) and **18** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_train` | string | Synthetic trace and train identifiers (`Synthetic-Train-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `resin-load-sweep` (`BM01..BM03`) and `flux-diafiltration-sweep` (`BM04..BM06`) are correlated sweeps, not independent replicates |
| `feed_flow_l_h`, `sigma_area_m2`, `harv_recovery_frac` | $\text{L/h}$, $\text{m}^2$, dimensionless | Centrifuge flow $Q$, $\Sigma$, and predicted clarification recovery $Y_{\text{cent}}$ |
| `col_vol_l`, `dbc_10_g_l`, `load_mass_g`, `eluted_mass_g` | $\text{L}$, $\text{g/L}$, $\text{g}$, $\text{g}$ | Capture bed volume $V_{\text{col}}$, $\text{DBC}_{10\%}$, loaded mass, and eluted mass |
| `reported_cap_yield` | dimensionless | Logged capture step yield (must reconcile with $M_{\text{eluted}}/M_{\text{load}}$) |
| `diavolumes_nd`, `salt_sieving_sigma`, `initial_salt_mm`, `residual_salt_mm` | dimensionless, dimensionless, $\text{mM}$, $\text{mM}$ | TFF diavolumes $N_D$, rejection $\sigma_s$, initial salt $C_0$, and residual salt |
| `post_tff_hcp_ppm` | $\text{ppm}$ ($\text{mg/kg}$) | Post-TFF HCP; blank in `BM05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `capture-yield-mismatch`, or `hcp-channel-unrecorded` |

## 3. Governing Equations

1. **Centrifuge harvest recovery model ($k_c = 0.040\text{ m}^2\cdot\text{h/L}$):**
   $$Y_{\text{cent,pred}} = \exp\!\left(-0.040\,\frac{Q}{\Sigma}\right).$$
2. **Capture mass-balance yield and cycle count:**
   $$Y_{\text{cap,calc}} = \frac{M_{\text{eluted}}}{M_{\text{load}}}, \qquad N_{\text{cyc}} = \frac{M_{\text{load}}}{\text{DBC}_{10\%}\,V_{\text{col}}}.$$
3. **TFF diafiltration salt washout:**
   $$C_{\text{salt,pred}} = C_0\,\exp\!\left(-N_D\,(1 - \sigma_s)\right) \quad [\text{mM}].$$

## 4. Worked Reconciliation of Record `BM01`

For `BM01` (`Synthetic-Train-A1`, part of `resin-load-sweep`):
- **Centrifuge recovery:** $Q/\Sigma = 1500/1000 = 1.500\text{ L}/(\text{m}^2\cdot\text{h})$, giving $Y_{\text{cent,pred}} = e^{-0.040 \times 1.500} = 0.94176$.
- **Capture balance:** $Y_{\text{cap,calc}} = 2898.0 / 3150.0 = 0.9200$ (matching `reported_cap_yield`), across $N_{\text{cyc}} = 3150.0 / (42.0 \times 25.0) = 3.00$ cycles.
- **TFF washout:** $C_{\text{salt,pred}} = 150.0\,e^{-6.0(1 - 0.05)} = 150.0\,e^{-5.70} = 0.5019\text{ mM}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $Y_{\text{cent,pred}}$, $Y_{\text{cap,calc}}$, $N_{\text{cyc}}$, and $C_{\text{salt,pred}}$ across `BM01`–`BM06`. Explain why `BM04` fails mass-balance reconciliation: `eluted_mass_g / load_mass_g` gives $4334.4 / 5040.0 = 0.8600$, whereas `reported_cap_yield` logs $0.9450$ ($+0.0850$ discrepancy).
2. Leave `BM05` `post_tff_hcp_ppm` explicitly unrecorded rather than substituting $0\text{ ppm}$ (which would falsely imply infinite impurity clearance).
3. Note that `BM01`–`BM03` share identical column geometry, $\Sigma$, and TFF diavolumes and cannot be treated as independent statistical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic downstream purification-train trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero analytical assay noise or GMP batch provenance. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
