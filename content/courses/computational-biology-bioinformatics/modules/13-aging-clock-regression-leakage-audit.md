# Epigenetic & Proteomic Aging-Clock Regression & Data-Leakage Audits

## Learning aims

High-dimensional omics clocks predict a continuous synthetic chronological-age proxy $y \in \mathbb{R}$ from thousands of DNA-methylation beta-values or circulating protein intensities $X \in \mathbb{R}^{n \times p}$ in the $p \gg n$ regime (for example, $p = 2{,}000$–$450{,}000$ features measured in $n = 120$–$500$ samples). Because ordinary least squares is unidentifiable whenever $p > n$, predictive clocks rely on penalized regression (Ridge, LASSO, and Elastic Net). Yet high-dimensional predictive modeling is notoriously vulnerable to **data leakage**, **batch confounding**, and **over-interpretation of residual errors** ("age acceleration"). In this module we derive penalized regression objectives, closed-form Ridge shrinkage, nested cross-validation, residual-acceleration de-biasing, and rigorous data-leakage audit diagnostics—strictly on synthetic, non-diagnostic datasets.

## Penalized regression in the high-dimensional $p \gg n$ regime

In standard Ordinary Least Squares (OLS), minimizing $\|y - X \beta\|_2^2$ leads to the normal equations $X^\top X \beta = X^\top y$. Whenever $p > n$, the $p \times p$ Gram matrix $X^\top X$ has rank at most $n < p$ and is strictly singular: infinitely many weight vectors $\beta$ interpolate the training labels with zero training error ($\mathrm{train\ MAE} = 0$, $\mathrm{train\ } R^2 = 1.0$) while failing catastrophically on unseen samples.

**Elastic Net**—the standard penalty family used in synthetic methylation and proteomic clocks—combines an $\ell_2$ (Ridge) quadratic penalty that stabilizes correlated collinear features with an $\ell_1$ (LASSO) penalty that induces exact sparsity:

$$\begin{aligned}
\hat{\beta}_{\mathrm{EN}}(\lambda, \alpha)
&= \arg\min_{\beta_0, \beta} \left\{ \frac{1}{2n} \sum_{i=1}^{n} \big(y_i - \beta_0 - x_i^\top \beta\big)^2
+ \lambda \left[ \alpha \|\beta\|_1 + \frac{1 - \alpha}{2} \|\beta\|_2^2 \right] \right\},
\end{aligned}$$

where $\lambda > 0$ governs overall regularization strength and $\alpha \in [0, 1]$ interpolates between pure Ridge ($\alpha = 0$) and pure LASSO ($\alpha = 1$). Notice the collinearity geometry: when two methylation sites in the same CpG island have correlation $r = 0.98$, pure LASSO arbitrarily selects one and zeroes the other (producing unstable feature lists across bootstrap resamples), whereas Elastic Net ($0 < \alpha < 1$) assigns correlated sites shared nonzero weights ("grouping effect").

### Residual "age acceleration" and regression-to-the-mean bias

Suppose a synthetic clock emits predicted value $\hat{y}_i$ for sample $i$ with true chronological value $y_i$. A naive residual $\Delta_i^{\mathrm{raw}} = \hat{y}_i - y_i$ is **negatively correlated with $y_i$** whenever the regularized predictor shrinks predictions toward the training mean $\bar{y}$! Specifically, if $\hat{y}_i \approx \bar{y} + s (y_i - \bar{y})$ with shrinkage slope $s \in (0, 1)$:

$$\Delta_i^{\mathrm{raw}} = \hat{y}_i - y_i = (s - 1)(y_i - \bar{y}) + \eta_i.$$

Thus young samples ($y_i < \bar{y}$) systematically look "accelerated" ($\Delta^{\mathrm{raw}} > 0$) and old samples ($y_i > \bar{y}$) systematically look "decelerated" ($\Delta^{\mathrm{raw}} < 0$) purely as an artifact of shrinkage! To remove this linear bias in statistical evaluation, clock residuals are orthogonalized against $y$ via a secondary regression $\hat{y}_i = a + b y_i + e_i$, defining age-adjusted residual $e_i = \hat{y}_i - (a + b y_i)$—and crucially, $(a, b)$ must also be fit strictly on the training set before evaluating held-out samples.

## Derivation: Ridge closed-form shrinkage, evaluation metrics, and data leakage

### 1. Closed-form Ridge estimator and effective degrees of freedom

For standardized predictors ($\sum_i x_{ij} = 0$) and centered response ($\bar{y} = 0$), setting $\alpha = 0$ with penalty $\frac{\lambda_R}{2} \|\beta\|_2^2$ yields a strictly convex quadratic objective whose gradient vanishes uniquely:

$$\begin{aligned}
\nabla_\beta \left(\frac{1}{2}\|y - X\beta\|_2^2 + \frac{\lambda_R}{2}\|\beta\|_2^2\right)
&= -X^\top(y - X\beta) + \lambda_R \beta = 0, \\
\hat{\beta}_{\mathrm{Ridge}} &= (X^\top X + \lambda_R I_p)^{-1} X^\top y.
\end{aligned}$$

Substituting the SVD $X = U D V^\top$ with singular values $d_1, \dots, d_r$ reveals how Ridge acts along each orthogonal principal direction $v_j$:

$$\begin{aligned}
X \hat{\beta}_{\mathrm{Ridge}} &= \sum_{j=1}^{r} \frac{d_j^2}{d_j^2 + \lambda_R} \, u_j (u_j^\top y), \\
\mathrm{df}(\lambda_R) &= \mathrm{tr}\!\Big(X (X^\top X + \lambda_R I_p)^{-1} X^\top\Big) = \sum_{j=1}^{r} \frac{d_j^2}{d_j^2 + \lambda_R}.
\end{aligned}$$

Directions with tiny singular values ($d_j^2 \ll \lambda_R$, noise-dominated collinear combinations) are shrunk nearly to zero, controlling variance at the price of shrinkage bias.

### 2. Predictive accuracy metrics and leakage pathology

On any held-out evaluation fold $\mathcal{V}$ of size $n_{\mathcal{V}}$, prediction error and explained variance are quantified by **Mean Absolute Error (MAE)**, **Root Mean Squared Error (RMSE)**, and **held-out $R^2$**:

$$\begin{aligned}
\mathrm{MAE} &= \frac{1}{n_{\mathcal{V}}} \sum_{i \in \mathcal{V}} |y_i - \hat{y}_i|, \\
\mathrm{RMSE} &= \sqrt{\frac{1}{n_{\mathcal{V}}} \sum_{i \in \mathcal{V}} (y_i - \hat{y}_i)^2}, \\
R^2_{\mathrm{eval}} &= 1 - \frac{\sum_{i \in \mathcal{V}} (y_i - \hat{y}_i)^2}{\sum_{i \in \mathcal{V}} (y_i - \bar{y}_{\mathcal{V}})^2}.
\end{aligned}$$

Notice that unlike training OLS $R^2 \in [0, 1]$, held-out $R^2_{\mathrm{eval}}$ can be **negative** whenever the model's squared errors exceed predicting the constant sample mean $\bar{y}_{\mathcal{V}}$.

Now observe **pre-split feature-selection leakage**: suppose $p = 2{,}000$ features are pure random Gaussian noise independent of $y$ across $n = 120$ samples. If an analyst first computes all $2{,}000$ feature-target correlations on the *entire* $120$-sample dataset, selects the top $50$ most correlated features, and *then* performs $5$-fold cross-validation on those $50$ features, the validation fold's labels $y_{\mathcal{V}}$ already influenced which $50$ features survived! Consequently, cross-validation reports spuriously small MAE and inflated $R^2 > 0.90$ even when true generalization signal is zero!

The only valid remedy is **strict nested cross-validation**: inside *every* outer training split $\mathcal{T}_k$, perform ALL data-dependent operations—missing-value imputation, scaling/centering, batch normalization, feature screening, and inner-loop tuning of $(\lambda, \alpha)$—and apply those frozen parameters unchanged to outer test fold $\mathcal{V}_k$. When samples come from grouped donors, families, or assay plates, splitting must also be **group-aware** (GroupKFold) so replicates of the same donor or plate never straddle train and test splits.

## Fully worked example

Inspect the synthetic audit table in `labs/aging-clock-cv-synthetic.csv` ($p = 2{,}000$ synthetic methylation/proteomic features, $n = 120$ synthetic samples).

1. **Comparing proper nested CV vs. pre-split feature-selection leakage:**
   - Nested 5-fold CV rows (`CV_1`, `CV_2`, `CV_3`) yield held-out MAEs $[4.2, 4.5, 4.8]$ (mean $\mathrm{MAE} = 4.50$ synthetic age units) and held-out $R^2$ $[0.72, 0.69, 0.66]$ (mean $R^2 = 0.690$).
   - Leaky pre-split screening rows (`LEAK_1`, `LEAK_2`, `LEAK_3`) yield deceptive CV MAEs $[1.6, 1.8, 1.7]$ (mean $\mathrm{MAE} = 1.70$) and $R^2$ $[0.94, 0.92, 0.93]$ (mean $R^2 = 0.930$)—an apparent $62.2\%$ error reduction!
   - When that exact leaky model is evaluated on an unseen external synthetic cohort (`LEAK_EXT`, $n = 80$), error explodes to $\mathrm{MAE} = 6.8$ and $R^2$ collapses to $0.34$—worse than the clean nested-CV model!

2. **Ridge effective degrees of freedom calculation:**
   Suppose a synthetic $n \times p$ standardized feature block has four nonzero singular values $d = [10, 6, 2, 1]$ and Ridge penalty $\lambda_R = 16$. The squared singular values are $d^2 = [100, 36, 4, 1]$, so

$$\begin{aligned}
\mathrm{df}(16) &= \frac{100}{100 + 16} + \frac{36}{36 + 16} + \frac{4}{4 + 16} + \frac{1}{1 + 16} \\
                &= 0.8621 + 0.6923 + 0.2000 + 0.0588 = 1.8132.
\end{aligned}$$

Strong regularization compresses four nominal dimensions down to $1.81$ effective degrees of freedom by aggressively damping the small-singular-value directions ($d_3 = 2$, $d_4 = 1$).

3. **Held-out MAE and $R^2$ calculation:**
   Given four held-out synthetic true values $y = [30, 40, 50, 60]$ ($\bar{y} = 45$, $\mathrm{SST} = 225 + 25 + 25 + 225 = 500$) and predictions $\hat{y} = [33, 38, 52, 55]$, the absolute errors are $[3, 2, 2, 5]$ and squared errors are $[9, 4, 4, 25]$ ($\mathrm{SSE} = 42$):

$$\begin{aligned}
\mathrm{MAE} &= \frac{3 + 2 + 2 + 5}{4} = 3.00\ \text{synthetic units}, \\
\mathrm{RMSE} &= \sqrt{\frac{42}{4}} = \sqrt{10.5} = 3.240, \\
R^2_{\mathrm{eval}} &= 1 - \frac{42}{500} = 1 - 0.084 = 0.916.
\end{aligned}$$

## Regimes, model breakdown and non-clinical scope

High-dimensional penalized clocks are powerful **correlational predictors** on well-matched cohorts, yet correlation is never causation:
- **Cell-type composition confounding:** in bulk blood or tissue profiles, shifts in leukocyte or cell-subtype proportions drive large methylation and protein shifts; a clock can achieve high $R^2$ simply by tracking cell-composition shifts rather than cell-intrinsic molecular aging.
- **Technical batch and platform shift:** as row `BATCH_1` in `labs/aging-clock-cv-synthetic.csv` illustrates ($\mathrm{eval\ MAE} = 7.4$, $R^2 = 0.22$ when evaluated on a held-out assay plate), plate-age correlation in training mimics biological signal until tested out-of-batch.
- **Non-identifiability of selected CpG/protein panels:** because thousands of features are collinear, many completely disjoint $50$-feature subsets achieve indistinguishable held-out MAE; selecting a feature into an Elastic Net clock does *not* identify it as a causal regulator or therapeutic target!

**Explicit non-clinical and non-diagnostic boundary:** All methylation/proteomic clock metrics, regression splits, and age-proxy units in this module are strictly synthetic-original educational simulations. They are **not** clinical biomarkers, do **not** diagnose biological aging, disease risk, or life expectancy, and must never be used for personal health advice, clinical decision-making, or anti-aging intervention evaluation.
