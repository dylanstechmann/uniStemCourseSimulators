# Virtual Lab: Synthetic Thermal-Melting, SPR Sensorgram & Docking Enrichment Calibration

## Learning aims

Quantitative structural bioinformatics rarely arrives as clean, pre-filtered textbook equations: real biophysical and computational screening spreadsheets inevitably contain missing replicate wells, irreversible high-temperature precipitation artifacts, mass-transport-distorted biosensor channels, and decoy-biased virtual-screening splits mixed right alongside high-quality reference points. Silently zero-filling blank cells or feeding quarantined artifacts into nonlinear regression fits corrupts every inferred thermodynamic and enrichment parameter! This virtual lab integrates Modules 2, 5, 10, and 13 across three authored `synthetic-original` CSV tables in `labs/`, training learners to recompute Gibbs-Helmholtz melting stability, 1:1 Langmuir SPR kinetics, and virtual-screening $\mathrm{EF}_{1\%}$ enrichment independently while rigorously preserving blanks and quarantining physical or statistical failure modes.

## Dataset map and synthetic provenance

Every row across all three virtual-lab tables carries `data_status = synthetic-original`. No real experimental chromatograms, clinical assays, wet-lab laboratory notebooks, or proprietary drug-screening datasets are imported or referenced.

1. `labs/thermal-melting-stability-synthetic.csv` records ten thermal-denaturation assay rows (`TM_01` through `TM_10`) characterizing the benign synthetic fluorescent reporter `SynGFP-1` governed by the modified Gibbs-Helmholtz parameters $T_m = 340.0\ \mathrm{K}$, $\Delta H_m = 280.0\ \mathrm{kJ/mol}$, and $\Delta C_p = 4.50\ \mathrm{kJ/(mol \cdot K)}$ ($R = 8.3145 \times 10^{-3}\ \mathrm{kJ/(mol \cdot K)}$):
   - `TM_01` through `TM_08` span $T = 310.0\ \mathrm{K}$ to $355.0\ \mathrm{K}$ with complete uncorrupted triplicates (`rep_1_fn`, `rep_2_fn`, `rep_3_fn`) and exact model unfolding stability `dgu_kJ_mol` (`qc_status = ok`).
   - `TM_09` ($T = 338.0\ \mathrm{K}$) records `rep_1_fn = 0.6403` while intentionally leaving `rep_2_fn` and `rep_3_fn` **blank** (`qc_status = missing-replicates`). Learners must preserve blank cells rather than substituting zero (which would collapse its three-replicate mean from $0.6403$ down to a bogus $0.2134$!).
   - `TM_10` ($T = 362.0\ \mathrm{K}$) carries `qc_status = aggregation-precipitated` with blank `dgu_kJ_mol`: irreversible thermal precipitation and light scattering lock the apparent optical signal at $0.3500$ across all three wells, violating two-state equilibrium reversibility! It must be quarantined from Gibbs-Helmholtz and van 't Hoff fits.

2. `labs/spr-binding-kinetics-synthetic.csv` records eight analyte concentration injections (`SPR_01` through `SPR_08`) for benign synthetic scaffold binder `SynBind-1` ($k_{\mathrm{on}} = 250{,}000\ \mathrm{M^{-1}s^{-1}}$, $k_{\mathrm{off}} = 0.0050\ \mathrm{s}^{-1}$, $K_D = 20.0\ \mathrm{nM}$, $R_{\max} = 100.0\ \mathrm{RU}$):
   - `SPR_01` through `SPR_06` span $[L] = 5.0\ \mathrm{nM}$ ($0.25\,K_D$) through $160.0\ \mathrm{nM}$ ($8\,K_D$) with clean 1:1 Langmuir observables `k_obs_1_s`, `r_eq_ru`, and `theta_occ` (`qc_status = ok`).
   - `SPR_07` ($[L] = 100.0\ \mathrm{nM}$) carries `qc_status = mass-transport-limited` with blank `theta_occ`: excessive surface immobilization density depresses apparent $k_{\mathrm{obs}}$ to $0.01400\ \mathrm{s}^{-1}$ (less than half the true intrinsic $0.03000\ \mathrm{s}^{-1}$!). Including `SPR_07` in a linear $k_{\mathrm{obs}}$ versus $[L]$ regression severely underestimates $k_{\mathrm{on}}$ and biases kinetic $K_D$; it must be quarantined!
   - `SPR_08` ($[L] = 30.0\ \mathrm{nM}$) intentionally leaves `k_obs_1_s`, `r_eq_ru`, and `theta_occ` **blank** (`qc_status = missing-injection`); preserve blanks cleanly without zero-filling!

3. `labs/docking-enrichment-benchmark-synthetic.csv` records eight virtual-screening scoring protocol benchmarks (`VS_01` through `VS_08`) on the benign synthetic esterase pocket `SynEst-1` ($N_{\mathrm{tot}} = 10{,}000$, $N_{\mathrm{act}} = 100$, top-$1\%$ cutoff $N_{\mathrm{sel}} = 100$):
   - `VS_01` through `VS_05` evaluate strictly `property-matched` decoy libraries, spanning random ranking (`VS_01`), rigid docking (`VS_02`), ensemble flexible docking (`VS_03`), physics-rescored solvation docking (`VS_04`), and a **late-enrichment trap** (`VS_05`: global $\mathrm{ROC\text{-}AUC} = 0.830$ paired with dismal early recognition $\mathrm{EF}_{1\%} = 4.00$).
   - `VS_06` (`decoy_status = property-mismatched`, apparent $\mathrm{EF}_{1\%} = 65.0$, $\mathrm{AUC} = 0.940$) and `VS_07` (`decoy_status = analog-biased`, apparent $\mathrm{EF}_{1\%} = 52.0$, $\mathrm{AUC} = 0.910$) illustrate benchmark inflation artifacts that must be quarantined before claiming 3D structural generalization!
   - `VS_08` leaves `top1_actives`, `ef1_fold`, and `roc_auc` **blank** (`decoy_status = missing-benchmark-split`); preserve blanks explicitly without imputing zero!

## Derivation: Calibration and reconciliation formulas across all three lab CSVs

### 1. Thermal-melting Gibbs-Helmholtz and replicate-mean verification

For every `qc_status = ok` row $i$ at temperature $T_i$ with triplicates $(r_{i,1}, r_{i,2}, r_{i,3})$:

$$\begin{aligned}
\bar{f}_{N,i} &= \frac{r_{i,1} + r_{i,2} + r_{i,3}}{3}, \\
\Delta G_u(T_i) &= \Delta H_m\!\left(1 - \frac{T_i}{T_m}\right) - \Delta C_p\!\left[(T_m - T_i) - T_i \ln\!\left(\frac{T_m}{T_i}\right)\right], \\
f_{N,\mathrm{model}}(T_i) &= \frac{1}{1 + \exp\!\left(-\Delta G_u(T_i) / (R T_i)\right)}.
\end{aligned}$$

Check exact sign reversal across the melting midpoint `TM_05` ($T = 340.0\ \mathrm{K}$): $\Delta G_u > 0$ and $f_N > 0.50$ below $T_m$, $\Delta G_u = 0$ and $f_N = 0.5000$ at $T_m$, and $\Delta G_u < 0$ with $f_N < 0.50$ above $T_m$—until `TM_10` breaks reversibility via thermal precipitation!

### 2. SPR 1:1 Langmuir kinetic and steady-state self-consistency check

For every `qc_status = ok` injection $j$ at molar concentration $[L]_j = c_j \times 10^{-9}\ \mathrm{M}$:

$$\begin{aligned}
k_{\mathrm{obs}}([L]_j) &= k_{\mathrm{on}}[L]_j + k_{\mathrm{off}}, \\
\theta([L]_j) &= \frac{[L]_j}{K_D + [L]_j} = \frac{c_j}{20.0 + c_j}, \\
R_{\mathrm{eq}}([L]_j) &= R_{\max}\,\theta([L]_j) = 100.0\,\theta([L]_j).
\end{aligned}$$

Notice the built-in cross-check: linear regression of `k_obs_1_s` versus `[L]` across `SPR_01`–`SPR_06` recovers slope $k_{\mathrm{on}} = 250{,}000\ \mathrm{M^{-1}s^{-1}}$ and intercept $k_{\mathrm{off}} = 0.0050\ \mathrm{s}^{-1}$, yielding kinetic $K_D = 20.0\ \mathrm{nM}$ matching the steady-state midpoint `SPR_03` ($[L] = 20.0\ \mathrm{nM}$, $R_{\mathrm{eq}} = 50.00\ \mathrm{RU}$) identically!

### 3. Virtual-screening $\mathrm{EF}_{1\%}$ and decoy-hygiene gate

For every non-missing row in `labs/docking-enrichment-benchmark-synthetic.csv`:

$$\begin{aligned}
\mathrm{EF}_{1\%} &= \frac{n_{\mathrm{act},1\%} / N_{\mathrm{sel},1\%}}{N_{\mathrm{act}} / N_{\mathrm{tot}}}.
\end{aligned}$$

A valid benchmark comparison requires BOTH exact arithmetic agreement on `ef1_fold` AND `decoy_status == "property-matched"`!

## Fully worked example

Walk through exact reconciliation checkpoints across all three synthetic lab tables:

1. **Thermal-melting reconciliation (`labs/thermal-melting-stability-synthetic.csv`):**
   - **`TM_02` ($T = 325.0\ \mathrm{K}$):** triplicates $(0.9802, 0.9822, 0.9842)$ average to $\bar{f}_N = 0.9822$. Evaluating Gibbs-Helmholtz gives:

$$\begin{aligned}
\Delta G_u(325.0) &= 280.0\!\left(1 - \frac{325.0}{340.0}\right) - 4.50\!\left[15.0 - 325.0 \ln\!\left(\frac{340.0}{325.0}\right)\right] \\
&= 12.3529 - 4.50(0.33586) = 12.3529 - 1.5114 = 10.8416\ \mathrm{kJ/mol}, \\
f_N(325.0) &= \frac{1}{1 + \exp(-10.8416 / (0.0083145 \times 325.0))} = \frac{1}{1 + \exp(-4.0121)} = 0.9822.
\end{aligned}$$

   - **`TM_03` ($T = 332.0\ \mathrm{K}$):** triplicates average to $0.9031$, matching $\Delta G_u(332.0) = 6.5882 - 4.50(0.09487) = 6.1613\ \mathrm{kJ/mol}$ and $f_N = 0.9031$!
   - **`TM_09`** retains only `rep_1_fn = 0.6403` with two blanks preserved; **`TM_10`** is quarantined as `aggregation-precipitated`.

2. **SPR sensorgram reconciliation (`labs/spr-binding-kinetics-synthetic.csv`):**
   - **`SPR_04` ($[L] = 40.0\ \mathrm{nM} = 4.00 \times 10^{-8}\ \mathrm{M}$):**

$$\begin{aligned}
k_{\mathrm{obs}} &= (250{,}000)(4.00 \times 10^{-8}) + 0.0050 = 0.0100 + 0.0050 = 0.01500\ \mathrm{s}^{-1}, \\
\theta &= \frac{40.0}{20.0 + 40.0} = 0.6667, \qquad R_{\mathrm{eq}} = 66.67\ \mathrm{RU}.
\end{aligned}$$

   - **`SPR_07` ($100.0\ \mathrm{nM}$):** observed $k_{\mathrm{obs}} = 0.01400\ \mathrm{s}^{-1}$ falls $53\%$ below the intrinsic prediction $0.03000\ \mathrm{s}^{-1}$, confirming `mass-transport-limited` quarantine; **`SPR_08`** preserves blank injection fields.

3. **Virtual-screening benchmark reconciliation (`labs/docking-enrichment-benchmark-synthetic.csv`):**
   - **`VS_03` (`property-matched`):** $\mathrm{EF}_{1\%} = (32 / 100) / (100 / 10{,}000) = 32.00$-fold, $\mathrm{AUC} = 0.840$.
   - **`VS_04` (`property-matched`):** top valid protocol at $\mathrm{EF}_{1\%} = 38.00$-fold, $\mathrm{AUC} = 0.870$.
   - **`VS_05` (`property-matched`):** exposes late-enrichment dissociation ($\mathrm{AUC} = 0.830$ yet $\mathrm{EF}_{1\%} = 4.00$!).
   - **`VS_06` & `VS_07`:** despite inflated scores ($65.0$ and $52.0$), quarantined due to `property-mismatched` and `analog-biased` decoy flaws; **`VS_08`** preserves blank split fields.

## Regimes, model breakdown and biosafety/non-clinical scope

Reconciling these three tables demonstrates a universal auditing discipline across computational structural biology: **data hygiene precedes model fitting**. Zero-filling `TM_09` or `SPR_08` silently invents fictitious zero-signal measurements; fitting `TM_10` creates an artificial post-transition baseline that flattens $\Delta H_{\mathrm{vH}}$; fitting `SPR_07` depresses $k_{\mathrm{on}}$ and breaks kinetic-equilibrium agreement; and promoting `VS_06` over `VS_04` selects a property-bias artifact that fails on prospective scaffolds.

All three virtual-lab CSV files are strictly `synthetic-original` teaching tables describing benign abstract model proteins (`SynGFP-1`, `SynBind-1`, `SynEst-1`). This lab is unreviewed, formative-only, non-clinical, and non-GMP, with zero laboratory protocols or therapeutic claims.
