# Dataset Leakage, Distribution Shift & Spurious-Correlation Failure Audits

## Learning aims

More scientific machine-learning models fail in translation from retrospective benchmarks to prospective lab runs because of evaluation flaws than because of architecture choices. A model that reports $F_1 = 0.92$ under leaky preprocessing or naive random splitting can collapse to chance performance when deployed on a new 96-well plate, a new reagent lot, or an unseen chemical scaffold. This module formalizes the mathematical taxonomy of dataset leakage and distribution shift (covariate shift, label/prior shift, and concept drift), derives importance-weighted risk estimation and Population Stability Index (PSI) shift diagnostics, analyzes spurious shortcut learning, and specifies non-leaky nested cross-validation protocols.

## Anatomy of dataset leakage in scientific pipelines

**Dataset leakage** occurs whenever information from the held-out evaluation set influences feature preprocessing, feature selection, hyperparameter choice, resampling, or label construction during training. Four failure patterns recur across scientific workflows:

1. **Preprocessing leakage:** Computing global z-score means/standard deviations, PCA loadings, or median imputation on the *combined* dataset before splitting into train and validation folds. Every transform parameter must be fit strictly inside the training fold and applied unchanged to validation/test folds (`Pipeline` discipline).
2. **Duplicate, replicate, and group leakage:** Splitting technical replicates, adjacent microscopy crops from the same slide, consecutive time-series spectra from one bioreactor run, or close chemical analogs sharing a Murcko scaffold randomly across train and test sets. Random splits test interpolation across technical replicates rather than generalization to a new plate or scaffold; **group-grouped** (`GroupKFold`) or **time-ordered forward splits** are mandatory.
3. **Target and post-outcome leakage:** Including covariates recorded *after* the event of interest—such as plate-reader QC flags triggered by failed reactions, or downstream purification yields—that appear correlated with $y$ in retrospective databases yet are unavailable at prospective decision time.
4. **Validation-set overfitting (adaptive test leakage):** Iteratively tuning model architectures, thresholds, and hyperparameters across dozens of runs on a single test set turns the test set into a secondary training set, introducing optimistic selection bias.

## Derivation: distribution shift factorization, importance weighting, and PSI

Let $P_{\mathrm{tr}}(\mathbf{x}, y)$ denote the training joint distribution and $P_{\mathrm{te}}(\mathbf{x}, y)$ denote the prospective deployment (test) distribution. Factoring $P(\mathbf{x}, y) = P(\mathbf{x})\,P(y \mid \mathbf{x}) = P(y)\,P(\mathbf{x} \mid y)$ isolates three distinct shift regimes:

1. **Covariate shift:** $P_{\mathrm{te}}(\mathbf{x}) \ne P_{\mathrm{tr}}(\mathbf{x})$ while the physical input-output mechanism stays invariant, $P_{\mathrm{te}}(y \mid \mathbf{x}) = P_{\mathrm{tr}}(y \mid \mathbf{x})$ (for example, shifting reagent screening to higher temperature or a new chemical scaffold). Under absolute continuity ($P_{\mathrm{te}}(\mathbf{x}) = 0$ whenever $P_{\mathrm{tr}}(\mathbf{x}) = 0$), the target population risk can be written as an importance-weighted training expectation:

$$\begin{aligned}
R_{\mathrm{te}}(h) &= \mathbb{E}_{(\mathbf{x}, y) \sim P_{\mathrm{te}}}\!\left[\ell(h(\mathbf{x}), y)\right] \\
&= \int \ell(h(\mathbf{x}), y)\, \frac{p_{\mathrm{te}}(\mathbf{x})}{p_{\mathrm{tr}}(\mathbf{x})}\, p_{\mathrm{tr}}(\mathbf{x})\, p(y \mid \mathbf{x})\, d\mathbf{x}\, dy \\
&= \mathbb{E}_{(\mathbf{x}, y) \sim P_{\mathrm{tr}}}\!\left[w(\mathbf{x})\,\ell(h(\mathbf{x}), y)\right], \qquad w(\mathbf{x}) = \frac{p_{\mathrm{te}}(\mathbf{x})}{p_{\mathrm{tr}}(\mathbf{x})}.
\end{aligned}$$

However, importance-weighted estimation degrades rapidly when support overlap is poor: the **Kish effective sample size** of $n$ weighted training observations with weights $\{w_i\}_{i=1}^n$ is

$$n_{\mathrm{eff}} = \frac{\left(\sum_{i=1}^{n} w_i\right)^2}{\sum_{i=1}^{n} w_i^2} \le n.$$

If a handful of training points carry huge density ratios $w_i$, $n_{\mathrm{eff}}$ collapses to single digits, exploding estimator variance!

2. **Label (prior) shift:** $P_{\mathrm{te}}(y) \ne P_{\mathrm{tr}}(y)$ while class-conditional spectra stay fixed, $P_{\mathrm{te}}(\mathbf{x} \mid y) = P_{\mathrm{tr}}(\mathbf{x} \mid y)$ (for example, screening a rarer-hit library with lower prevalence $\pi_{\mathrm{te}} < \pi_{\mathrm{tr}}$). Exact Bayesian log-odds recalibration (Lesson 5) restores posterior probabilities.
3. **Concept drift:** $P_{\mathrm{te}}(y \mid \mathbf{x}) \ne P_{\mathrm{tr}}(y \mid \mathbf{x})$ (for example, degraded catalyst lot, enzyme denaturation, or altered buffer pH changing the true response at identical recorded $\mathbf{x}$). No purely input-space reweighting can fix concept drift without fresh labeled measurements or drift-detecting covariates.

To monitor covariate shift quantitatively across $B$ binned feature intervals with training proportions $p_b > 0$ and test proportions $q_b > 0$, laboratories frequently compute the **Population Stability Index (PSI)** (equivalently the symmetric Jeffreys divergence $D_{\mathrm{KL}}(q \parallel p) + D_{\mathrm{KL}}(p \parallel q)$):

$$\mathrm{PSI} = \sum_{b=1}^{B} (q_b - p_b)\,\ln\!\left(\frac{q_b}{p_b}\right) \ge 0.$$

By Gibbs' inequality, $\mathrm{PSI} = 0$ if and only if $q_b = p_b$ for every bin; conventional heuristic monitoring thresholds treat $\mathrm{PSI} < 0.10$ as negligible shift, $0.10 \le \mathrm{PSI} < 0.25$ as moderate shift warranting audit, and $\mathrm{PSI} \ge 0.25$ as major covariate shift invalidating unchecked surrogate extrapolation.

**Spurious correlations (shortcut learning)** occur when an unmeasured confounder $E$ (such as plate barcode, illumination gradient, instrument operator, or well-edge evaporation) correlates strongly with label $y$ inside training batches but reverses or vanishes in prospective plates. If $P_{\mathrm{tr}}(y = 1 \mid \text{Plate A}) = 0.85$ and $P_{\mathrm{tr}}(y = 1 \mid \text{Plate B}) = 0.15$, a high-capacity neural network can memorize subtle Plate-A background noise instead of genuine molecular or cellular signal, collapsing to random guessing when Plate-A covariates are flipped!

## Fully worked example

Audit a synthetic assay classifier across three diagnostic checks:
1. **Leakage vs. shift decomposition:** A model achieves $F_1 = 0.900$ under random splitting with leaked global scaling, $F_1 = 0.780$ under clean scaffold-grouped validation (in-distribution), and $F_1 = 0.620$ on a held-out prospective plate lot (out-of-distribution).
2. **Covariate PSI calculation:** A normalized descriptor is binned into three intervals with training proportions $(p_1, p_2, p_3) = (0.50, 0.30, 0.20)$ and prospective plate proportions $(q_1, q_2, q_3) = (0.20, 0.30, 0.50)$.
3. **Effective sample size under importance weighting:** Four training points carry density-ratio weights $\mathbf{w} = (0.20, 0.20, 0.60, 3.00)$.

Compute the leakage inflation, the OOD shift drop, the PSI, and $n_{\mathrm{eff}}$.

1. **Leakage inflation and OOD shift drop:**
   - Apparent leakage inflation: $\Delta F_{1,\mathrm{leak}} = 0.900 - 0.780 = 0.120$ ($12.0$ percentage points of illusory performance caused solely by leaky splitting/scaling!).
   - Prospective distribution-shift drop: $\Delta F_{1,\mathrm{shift}} = 0.780 - 0.620 = 0.160$ ($16.0$ percentage points of real generalization degradation across plate lots).
2. **Population Stability Index:**

$$\begin{aligned}
\mathrm{PSI} &= (0.20 - 0.50)\ln\!\left(\frac{0.20}{0.50}\right) + (0.30 - 0.30)\ln\!\left(\frac{0.30}{0.30}\right) + (0.50 - 0.20)\ln\!\left(\frac{0.50}{0.20}\right) \\
&= (-0.30)(-0.91629) + 0 + (0.30)(0.91629) \\
&= 0.27489 + 0.27489 = 0.5498.
\end{aligned}$$

Since $\mathrm{PSI} = 0.5498 \gg 0.25$, the prospective plate sits under severe covariate shift, explaining the sharp drop in $F_1$ and warning against trusting uncalibrated probabilities.
3. **Effective sample size:** $\sum w_i = 0.20 + 0.20 + 0.60 + 3.00 = 4.00$ and $\sum w_i^2 = 0.04 + 0.04 + 0.36 + 9.00 = 9.44$, so

$$n_{\mathrm{eff}} = \frac{4.00^2}{9.44} = \frac{16.00}{9.44} = 1.695\ \text{effective samples (out of 4)}.$$

Even though the weights sum to $4$, one heavy weight dominates the variance, cutting effective sample size by $57.6\%$.

## Regimes and model breakdown

Leakage audits and shift metrics catch structural evaluation failures, yet they cannot replace prospective experimental replication. PSI is univariate and bin-dependent: two distributions can match every 1D marginal histogram ($\mathrm{PSI} = 0$ on every feature individually) while flipping a pairwise correlation (detectable only via multivariate Mahalanobis distance, kernel MMD, or classifier two-sample tests). Conversely, a modest covariate shift ($\mathrm{PSI} \approx 0.20$) along an irrelevant covariate may leave predictive accuracy intact, whereas a tiny unrecorded concept drift in reagent purity can shatter predictions even when $\mathrm{PSI} = 0$. Therefore, rigorous scientific audits always report split grouping, preprocessing boundaries, shift diagnostics, and prospective calibration error jointly. All failure audits in this package use synthetic tables for formative education and do not substitute for regulatory validation or clinical safety governance.
