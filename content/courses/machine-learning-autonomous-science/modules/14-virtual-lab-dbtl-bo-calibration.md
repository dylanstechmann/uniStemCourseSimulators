# Virtual Lab: Synthetic DBTL Bayesian Optimization, Calibration & Stopping Audit

## Learning aims

This virtual lab integrates the Gaussian process posterior, Bayesian optimization acquisition, probability calibration, distribution-shift audit, and experimental stopping-budget tools of the course inside one reproducible synthetic workbook. Every CSV record is authored for instruction and labeled `synthetic-original`; no real wet-lab plate, chemical compound, automated liquid handler, or clinical dataset is represented. The scientific objective is to execute a clean, non-leaky calculation pipeline, verify mathematical validity guards before evaluating downstream quantities, preserve missing cells without silent imputation, and identify which conclusions are constrained by the data versus dependent on untestable modeling assumptions.

## Dataset map

Three synthetic CSV tables support this virtual lab, each targeting a distinct audit link:

1. `labs/dbtl-bo-campaigns-synthetic.csv` contains six synthetic Design-Build-Test-Learn (DBTL) campaign rows, `B1` through `B6`. Columns are `round_id`, `data_status`, `gp_prior_var`, `gp_info_gain`, `gp_mean`, `incumbent_best`, `ucb_kappa`, `obs_noise_var`, `assay_cost_units`, `value_per_yield_unit`, and `notes`. There is no precomputed posterior variance, UCB, EI, or stopping-ratio column: every acquisition and budget metric must be derived from the listed GP inputs. Three rows deliberately test pipeline integrity:
   - `B4` leaves `obs_noise_var` and `assay_cost_units` **blank (missing)**—they must stay missing rather than being silently zero-filled or mean-imputed.
   - `B5` has `gp_prior_var = 4.00` and `gp_info_gain = 4.36`, yielding an **invalid negative posterior variance** $\sigma_*^2 = 4.00 - 4.36 = -0.36 \le 0$; the pipeline must flag `B5` as numerically/structurally invalid rather than taking a square root of a negative number or clipping to zero.
   - `B6` has valid positive variance ($\sigma_*^2 = 0.36$, $\sigma_* = 0.60$) but a negative standardized improvement ($z = -1.1667$) and tiny Expected Improvement ($\mathrm{EI} = 0.03603$ units), placing its benefit-to-cost ratio ($\mathrm{BCR} = 0.05404$) far below the $1.00$ stopping threshold.

2. `labs/calibration-reliability-synthetic.csv` contains 10 synthetic probability calibration bins (`bin_id` 1 through 10) with columns `bin_id`, `data_status`, `mean_confidence`, `bin_count`, `observed_accuracy`, and `notes`. Bins 5 and 6 intentionally leave `observed_accuracy` **blank (missing)** because no validation hits fell in those held-out confirmation intervals. Computing ECE and Murphy Brier terms over the 8 populated bins ($N_{\mathrm{valid}} = 800$) requires skipping missing rows explicitly rather than filling blanks with $0.0$ (which would manufacture catastrophic fake calibration gaps!).

3. `labs/shift-leakage-audit-synthetic.csv` contains five split-protocol confusion-matrix records (`S1` through `S5`) with columns `split_id`, `data_status`, `split_protocol`, `tp`, `fp`, `fn`, `tn`, `ece`, and `notes`. It tracks the exact progression from leaky random splitting (`S1`) to clean random splitting (`S2`), scaffold-grouped in-distribution validation (`S3`), prospective plate-shifted OOD evaluation (`S4`), and a spurious batch-shortcut collapse (`S5`).

## Derivation: coupled lab equations and validity guards

### Link 1: GP posterior variance, UCB, EI, and stopping BCR

For each campaign row with prior variance $k_{**}$ and information gain $q_* = \mathbf{k}_*^\top (\mathbf{K} + \sigma_n^2 \mathbf{I})^{-1} \mathbf{k}_*$, enforce the strict positive-definiteness guard **before** any downstream acquisition evaluation:

$$\sigma_*^2 = k_{**} - q_* > 0 \implies \sigma_* = \sqrt{k_{**} - q_*}.$$

Whenever $\sigma_*^2 \le 0$ (as in `B5`), stop and flag the row as invalid (indicating a non-positive-definite covariance matrix, jitter failure, or corrupted Cholesky solve). When $\sigma_* > 0$, evaluate UCB, standardized improvement $z$, Expected Improvement $\mathrm{EI}$, and the economic stopping ratio $\mathrm{BCR}_{\mathrm{stop}}$:

$$\begin{aligned}
\alpha_{\mathrm{UCB}} &= \mu + \kappa\,\sigma_*, & z &= \frac{\mu - y^+}{\sigma_*}, \\
\mathrm{EI} &= (\mu - y^+)\,\Phi(z) + \sigma_*\,\phi(z), & \mathrm{BCR}_{\mathrm{stop}} &= \frac{V_0\,\mathrm{EI}}{c_{\mathrm{assay}}}.
\end{aligned}$$

Notice the dependency of `B4`: because `assay_cost_units` is missing while `gp_prior_var`, `gp_info_gain`, `gp_mean`, `incumbent_best`, and `ucb_kappa` are present, $\sigma_*$, $\alpha_{\mathrm{UCB}}$, and $\mathrm{EI}$ are evaluable, whereas $\mathrm{BCR}_{\mathrm{stop}}$ and predictive observation variance $\sigma_*^2 + \sigma_n^2$ must remain explicitly unevaluated (`missing-cost`, `missing-noise`).

### Link 2: Missing-aware reliability ECE and Murphy Brier decomposition

Let $\mathcal{M}_{\mathrm{valid}}$ be the subset of calibration bins with non-missing `observed_accuracy`, and define $N_{\mathrm{valid}} = \sum_{m \in \mathcal{M}_{\mathrm{valid}}} n_m$. Then

$$\begin{aligned}
\mathrm{ECE} &= \frac{1}{N_{\mathrm{valid}}} \sum_{m \in \mathcal{M}_{\mathrm{valid}}} n_m \left|\bar{y}_m - \bar{p}_m\right|, \qquad \bar{y} = \frac{1}{N_{\mathrm{valid}}} \sum_{m \in \mathcal{M}_{\mathrm{valid}}} n_m \bar{y}_m, \\
\mathrm{BS} &= \underbrace{\frac{1}{N_{\mathrm{valid}}} \sum_{m \in \mathcal{M}_{\mathrm{valid}}} n_m (\bar{p}_m - \bar{y}_m)^2}_{\mathrm{Reliability}} - \underbrace{\frac{1}{N_{\mathrm{valid}}} \sum_{m \in \mathcal{M}_{\mathrm{valid}}} n_m (\bar{y}_m - \bar{y})^2}_{\mathrm{Resolution}} + \underbrace{\bar{y}(1 - \bar{y})}_{\mathrm{Uncertainty}}.
\end{aligned}$$

### Link 3: Leakage inflation and OOD shift degradation

From each confusion-matrix row in `labs/shift-leakage-audit-synthetic.csv`, compute $P = \mathrm{TP}/(\mathrm{TP}+\mathrm{FP})$, $R = \mathrm{TP}/(\mathrm{TP}+\mathrm{FN})$, and $F_1 = 2PR/(P+R)$. Then separate:
- **Leakage inflation:** $\Delta F_{1,\mathrm{leak}} = F_1(\mathrm{S1}) - F_1(\mathrm{S3})$ (apparent performance added by preprocessing and group leakage).
- **Distribution-shift drop:** $\Delta F_{1,\mathrm{shift}} = F_1(\mathrm{S3}) - F_1(\mathrm{S4})$ (genuine performance loss on a shifted assay plate).

## Fully worked example

Reconcile key rows across all three lab CSVs step by step:

1. **DBTL row `B1` (`labs/dbtl-bo-campaigns-synthetic.csv`):** $k_{**} = 4.00$, $q_* = 2.56$, $\mu = 10.60$, $y^+ = 10.20$, $\kappa = 2.0$, $\sigma_n^2 = 0.25$, $c_{\mathrm{assay}} = 4.0$, $V_0 = 6.0$.
   - Latent posterior variance: $\sigma_*^2 = 4.00 - 2.56 = 1.44 > 0 \implies \sigma_* = 1.200$ units (predictive observation std $\sqrt{1.44 + 0.25} = 1.300$ units).
   - UCB: $\alpha_{\mathrm{UCB}} = 10.60 + 2.0(1.200) = 13.000$ units.
   - Standardized improvement: $z = (10.60 - 10.20)/1.200 = +0.3333$, giving $\Phi(0.3333) = 0.63056$ and $\phi(0.3333) = 0.37738$.
   - Expected Improvement: $\mathrm{EI} = 0.40(0.63056) + 1.20(0.37738) = 0.25222 + 0.45286 = 0.70508$ units.
   - Stopping ratio: $\mathrm{BCR}_{\mathrm{stop}} = 6.0(0.70508)/4.0 = 1.0576 \ge 1.00$ (passes economic continuation screen!).
   Compare with row `B6` ($k_{**} = 4.00, q_* = 3.64, \mu = 10.50, y^+ = 11.20$): $\sigma_* = 0.600$, $z = -1.1667$, $\mathrm{EI} = 0.03603$ units, and $\mathrm{BCR}_{\mathrm{stop}} = 0.05404 \ll 1.00$—clearly triggering the stopping rule!

2. **Calibration table (`labs/calibration-reliability-synthetic.csv`):** Excluding missing bins 5 and 6 leaves 8 bins of $100$ samples each ($N_{\mathrm{valid}} = 800$). Absolute gaps $|\bar{y}_m - \bar{p}_m|$ across bins $(1, 2, 3, 4, 7, 8, 9, 10)$ are $(0.01, 0.03, 0.03, 0.04, 0.06, 0.07, 0.08, 0.08)$, averaging cleanly to

$$\mathrm{ECE} = \frac{0.01 + 0.03 + 0.03 + 0.04 + 0.06 + 0.07 + 0.08 + 0.08}{8} = \frac{0.40}{8} = 0.05000\ (5.00\ \mathrm{pp}).$$

   The overall empirical positive rate is $\bar{y} = 0.45000$, yielding $\mathrm{Uncertainty} = 0.24750$, $\mathrm{Reliability} = 0.00310$, $\mathrm{Resolution} = 0.08760$, and bin-level Brier score $\mathrm{BS} = 0.00310 - 0.08760 + 0.24750 = 0.16300$. Had a careless script zero-filled bins 5 and 6 ($\bar{p}_5 = 0.45, \bar{p}_6 = 0.55$), fake gaps of $0.45$ and $0.55$ would have inflated ECE from $0.0500$ to $0.1400$!

3. **Shift-leakage table (`labs/shift-leakage-audit-synthetic.csv`):** `S1` gives $F_1 = 0.9000$, `S3` gives $F_1 = 0.7800$, and `S4` gives $F_1 = 0.6200$. Thus leakage inflated $F_1$ by $+0.1200$, and prospective plate shift cut $F_1$ by $-0.1600$ while more than doubling ECE from $0.041$ to $0.095$.

## Regimes and model breakdown

A clean reconciliation across all three lab CSVs confirms internal mathematical consistency, missing-data hygiene, and numerical validity checks—nothing more. It does **not** verify that a real laboratory assay follows Gaussian homoscedastic noise, that $V_0 = 6.0$ reflects genuine research economics, or that a surrogate passing in-distribution calibration will stay calibrated on an unseen plate. All data are synthetic-original and formative only; this lab provides no physical-actuator authorization, wet-lab protocol approval, or clinical decision support.
