# Virtual Lab: Synthetic CpG Epimutation Drift, Cell Deconvolution & Gompertz Hazard Calibration

## Learning aims

Quantitative epigenomics and demographic aging-biomarker pipelines rarely operate on pre-sanitized textbook arrays: real analytical tables routinely contain missing technical replicates, incomplete bisulfite conversion batches, unmodeled infiltrating cell populations with elevated NNLS residuals, young-adult Makeham extrinsic mortality floors, and sparse right-censored advanced-age bins mixed directly alongside clean calibration points. Silently zero-filling blank cells or feeding unquarantined failure rows into regression fits systematically corrupts epimutation drift constants, inferred cell fractions, and Gompertz mortality slopes! This virtual lab integrates Modules 3, 4, 8, and 10 across three authored `synthetic-original` CSV tables in `labs/`, training learners to recompute mitotic CpG drift trajectories, two-cell-type deconvolution and spurious clock shifts, and Gompertz log-hazard curves independently while enforcing rigorous blank preservation and artifact quarantine.

## Dataset map and synthetic provenance

Every row across all three virtual-lab tables carries `data_status = synthetic-original`. No real human cohort spreadsheets, clinical sequencing runs, patient demographics, or proprietary epigenomic datasets are imported or referenced.

1. `labs/cpg-epimutation-drift-synthetic.csv` records ten longitudinal mitotic-division checkpoints (`CPG_01` through `CPG_10`) for the synthetic somatic CpG locus `SynMeth-L1` governed by initial methylation $m_0 = 0.900$, maintenance fidelity $E_m = 0.980$, and de novo methylation rate $E_d = 0.005$ (equilibrium $m^* = 0.200$, contraction factor $r = E_m - E_d = 0.975$):
   - `CPG_01` through `CPG_08` span $n = 0$ through $n = 120$ cell divisions with complete triplicates (`rep_1_beta`, `rep_2_beta`, `rep_3_beta`), exact model methylation `model_beta`, and binary site Shannon entropy `shannon_H_bits` (`qc_status = ok`).
   - `CPG_09` ($n = 50$) records `rep_1_beta = 0.3974` while intentionally leaving `rep_2_beta` and `rep_3_beta` **blank** (`qc_status = missing-replicates`). Learners must preserve blanks explicitly rather than substituting zero (which would falsely drag the three-replicate mean down from $0.3974$ to $0.1325$!).
   - `CPG_10` ($n = 100$) carries `qc_status = incomplete-bisulfite-conversion` with blank `model_beta` and `shannon_H_bits`: an $88.0\%$ bisulfite conversion failure ($\varepsilon_{\mathrm{nc}} = 0.12$) artificially inflates observed methylation upward to $0.3450$ instead of the true drift value $0.2557$ because unconverted unmethylated cytosines read out as 5mC! It must be quarantined from epimutation drift parameter fits.

2. `labs/bulk-deconvolution-panel-synthetic.csv` records eight bulk tissue specimens (`DEC_01` through `DEC_08`) profiled on the two-lineage synthetic panel `SynDeconv-P1` with constant cell-intrinsic reference profiles $\beta_{\mathrm{epi}} = 0.2000$ and $\beta_{\mathrm{imm}} = 0.8000$, paired with an unadjusted linear epigenetic clock assigning weight $+40.0\ \text{years per unit }\beta$ centered at reference composition $f_{\mathrm{imm}} = 0.40$ ($\beta_{\mathrm{ref}} = 0.4400$):
   - `DEC_01` through `DEC_06` span $f_{\mathrm{imm}} = 0.20$ through $0.80$ with exact linear mixing `beta_bulk`, exact inverted fraction `inferred_f_imm`, low NNLS reconstruction residuals ($\le 0.018$), and pure composition-driven `spurious_clock_shift_yr` (`qc_status = ok`).
   - `DEC_07` carries `qc_status = unmodeled-stromal-infiltration` with blank `inferred_f_imm` and `spurious_clock_shift_yr`: an elevated NNLS residual of `0.1850` signals an unmodeled third stromal population absent from the two-lineage reference matrix, invalidating simple two-type inversion!
   - `DEC_08` carries `qc_status = missing-beta-readout` with blank `beta_bulk`, `inferred_f_imm`, `nnls_residual`, and `spurious_clock_shift_yr`; preserve all blanks without zero-filling!

3. `labs/gompertz-hazard-cohort-synthetic.csv` records eight age-stratified demographic mortality bins (`SURV_01` through `SURV_08`) for synthetic cohort `SynSurv-C1` governed in adult ages $35$–$85$ by pure Gompertz parameters $h_0 = 0.00010\ \mathrm{yr}^{-1}$ ($\ln h_0 = -9.21034$) and $\alpha = 0.080\ \mathrm{yr}^{-1}$ ($\mathrm{MRDT} = 8.6643\ \text{yr}$):
   - `SURV_01` through `SURV_06` span ages $35$ to $85\ \text{yr}$ with exact `annual_hazard_1_yr`, `ln_hazard`, and constant `mrdt_yr` (`qc_status = ok`).
   - `SURV_07` ($t = 20\ \text{yr}$) carries `qc_status = makeham-extrinsic-floor` with blank `mrdt_yr`: an age-independent Makeham extrinsic mortality floor $c = 0.00120\ \mathrm{yr}^{-1}$ elevates observed hazard to $0.001695\ \mathrm{yr}^{-1}$ ($\ln h = -6.3799$, far above the pure Gompertz extrapolation $-7.6103$!). Including `SURV_07` in a linear regression of $\ln h(t)$ versus $t$ artificially flattens inferred $\alpha$ and overestimates $\mathrm{MRDT}$!
   - `SURV_08` ($t = 95\ \text{yr}$) carries `qc_status = right-censored-sparse` with blank hazard fields; preserve blanks without imputing zero mortality!

## Derivation: Reconciliation and calibration equations across all three lab CSVs

### 1. CpG epimutation drift and site Shannon entropy verification

For every `qc_status = ok` row $i$ at division count $n_i$ with triplicates $(r_{i,1}, r_{i,2}, r_{i,3})$:

$$\begin{aligned}
\bar{\beta}_i &= \frac{r_{i,1} + r_{i,2} + r_{i,3}}{3}, \\
m(n_i) &= m^* + (m_0 - m^*)(E_m - E_d)^{n_i} = 0.200 + 0.700\,(0.975)^{n_i}, \\
H\big(m(n_i)\big) &= -m(n_i)\log_2 m(n_i) - \big(1 - m(n_i)\big)\log_2\!\big(1 - m(n_i)\big).
\end{aligned}$$

Notice the non-monotonic entropy trajectory: as $m(n_i)$ drifts downward from $0.9000$ (`CPG_01`, $H = 0.4690\ \text{bits}$) across $0.50$, site entropy peaks near `CPG_04` ($n = 30$, $m = 0.5275$, $H = 0.9978\ \text{bits}$) and `CPG_05` ($n = 40$, $m = 0.4543$, $H = 0.9940\ \text{bits}$) before declining gently toward $H(0.200) = 0.7219\ \text{bits}$ at asymptotic equilibrium!

### 2. Bulk tissue two-lineage deconvolution and spurious clock shift

For every `qc_status = ok` sample $j$ in `labs/bulk-deconvolution-panel-synthetic.csv`:

$$\begin{aligned}
\beta_{\mathrm{bulk},j} &= 0.2000 + 0.6000\,f_{\mathrm{imm},j}, \\
\hat{f}_{\mathrm{imm},j} &= \frac{\beta_{\mathrm{bulk},j} - 0.2000}{0.8000 - 0.2000}, \\
\Delta E_{\mathrm{spurious},j} &= 40.0\,\big(\beta_{\mathrm{bulk},j} - 0.4400\big).
\end{aligned}$$

Every `ok` row keeps `nnls_residual <= 0.020`, whereas `DEC_07` flags an order-of-magnitude jump to `0.1850`, exposing reference-matrix misspecification immediately.

### 3. Gompertz log-hazard linearity and doubling-time invariance

For every `qc_status = ok` demographic bin $k$ at age $t_k \in [35, 85]$:

$$\begin{aligned}
h(t_k) &= 0.00010\,\exp(0.080\,t_k), \\
\ln h(t_k) &= \ln(0.00010) + 0.080\,t_k = -9.21034 + 0.080\,t_k, \\
\mathrm{MRDT} &= \frac{\ln 2}{0.080} = 8.6643\ \text{years}.
\end{aligned}$$

Every $10$-year step between `SURV_01` and `SURV_06` advances $\ln h(t)$ by exactly $+0.8000$, confirming exact exponential scaling once Makeham floor `SURV_07` and sparse censored bin `SURV_08` are properly handled.

## Fully worked example

Verify three core numerical checkpoints across all three virtual-lab tables:

1. **CpG epimutation drift checkpoints (`CPG_05` and `CPG_06`):**
   - At `CPG_05` ($n = 40$ divisions, $0.975^{40} = 0.363236$):

$$\begin{aligned}
m_{40} &= 0.200 + 0.700(0.363236) = 0.454265 \quad (45.43\%), \\
\bar{\beta}_{\mathrm{CPG\_05}} &= \frac{0.4513 + 0.4543 + 0.4573}{3} = 0.4543, \qquad H(0.4543) = 0.9940\ \text{bits}.
\end{aligned}$$

   - At `CPG_06` ($n = 60$ divisions, $0.975^{60} = 0.218923$): $m_{60} = 0.200 + 0.700(0.218923) = 0.353246$ ($35.32\%$), matching triplicates $(0.3502, 0.3532, 0.3562)$ and $H = 0.9369\ \text{bits}$.
   - `CPG_09` retains `rep_1_beta = 0.3974` with two blanks preserved; `CPG_10` is quarantined due to $88\%$ incomplete bisulfite conversion inflating apparent $\beta$ upward to $0.3450$.

2. **Bulk deconvolution checkpoint (`DEC_05`):**
   At immune fraction $f_{\mathrm{imm}} = 0.65$:

$$\begin{aligned}
\beta_{\mathrm{bulk}} &= 0.2000 + 0.6000(0.65) = 0.5900, \\
\hat{f}_{\mathrm{imm}} &= \frac{0.5900 - 0.2000}{0.6000} = 0.6500, \\
\Delta E_{\mathrm{spurious}} &= 40.0\,(0.5900 - 0.4400) = 40.0 \times 0.1500 = +6.00\ \text{years}.
\end{aligned}$$

   Even with zero intracellular epigenetic change, myeloid skewing from $0.40$ to $0.65$ manufactures $+6.00\ \text{years}$ of apparent bulk clock acceleration! Meanwhile `DEC_07` (`nnls_residual = 0.1850`) is quarantined and `DEC_08` blanks are preserved.

3. **Gompertz mortality hazard checkpoint (`SURV_04`):**
   At chronological age $t = 65\ \text{yr}$:

$$\begin{aligned}
\ln h(65) &= \ln(0.00010) + 0.080 \times 65 = -9.210340 + 5.2000 = -4.01034, \\
h(65) &= \exp(-4.01034) = 0.018127\ \mathrm{yr}^{-1}.
\end{aligned}$$

   Comparing `SURV_07` ($t = 20\ \text{yr}$, observed $\ln h = -6.3799$ versus pure Gompertz $-7.6103$) confirms the $+1.23$ log-unit Makeham distortion that requires quarantining young-adult extrinsic floors before fitting pure Gompertz slopes.

## Regimes, model breakdown and non-clinical scope

Reconciling these three synthetic tables enforces a foundational quantitative rule across epigenomics and demographic aging analysis: **hygiene auditing must precede parameter estimation**. Replacing blank cells in `CPG_09`, `DEC_08`, or `SURV_08` with zeros injects fabricated unmethylated or immortal observations; fitting `CPG_10` underestimates epimutation decay rate; inverting `DEC_07` assigns unmodeled stromal DNA falsely to immune or epithelial lineages; and pooling `SURV_07` into linear Gompertz regression biases $\alpha$ downward and inflates $\mathrm{MRDT}$.

All three virtual-lab CSV files are strictly `synthetic-original` teaching tables describing benign abstract models (`SynMeth-L1`, `SynDeconv-P1`, `SynSurv-C1`). This lab is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, with zero real human records, zero wet-lab protocols, and zero therapeutic claims.
