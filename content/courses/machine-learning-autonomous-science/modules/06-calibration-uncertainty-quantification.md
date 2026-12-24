# Probability Calibration (Brier Score, ECE) & Uncertainty Quantification

## Learning aims

A classifier can rank positive compounds perfectly (AUROC $= 1.0$) while outputting wildly overconfident probabilities—claiming $98\%$ confidence on predictions that are right only $72\%$ of the time. In autonomous experimentation and scientific risk budgeting, downstream decisions (Bayes-optimal thresholds, expected utility, stopping rules) depend on probabilities meaning what they say. This module defines proper scoring rules, derives the Brier score reliability-resolution decomposition, computes Expected Calibration Error (ECE), formulates post-hoc temperature scaling, and distinguishes aleatoric from epistemic uncertainty alongside split conformal prediction intervals.

## Calibration, proper scoring rules, and reliability diagrams

A probabilistic binary classifier emitting $\hat{p} = f(\mathbf{x}) \in [0, 1]$ is **perfectly calibrated** if, among all samples assigned predicted probability $q$, the true empirical frequency of positive outcomes equals $q$:

$$\mathbb{P}(Y = 1 \mid \hat{p} = q) = q \qquad \forall\, q \in [0, 1].$$

Calibration is distinct from **sharpness** (concentration of predictions near $0$ or $1$) and **discrimination** (ranking positives above negatives). A trivial model that outputs the constant base rate $\hat{p} = \pi$ for every compound is perfectly calibrated yet scientifically useless! To reward both calibration and sharpness simultaneously, evaluation requires a **strictly proper scoring rule** $S(\hat{p}, y)$ whose expected loss $\mathbb{E}_{y \sim \mathrm{Bern}(p)}[S(\hat{p}, y)]$ is uniquely minimized at $\hat{p} = p$. Two canonical strictly proper scoring rules are:

1. **Brier score (squared probability error):**

$$\mathrm{BS} = \frac{1}{N} \sum_{i=1}^{N} (\hat{p}_i - y_i)^2.$$

2. **Negative log-likelihood (log-loss / cross-entropy):**

$$\mathrm{NLL} = -\frac{1}{N} \sum_{i=1}^{N} \left[y_i \ln \hat{p}_i + (1 - y_i)\ln(1 - \hat{p}_i)\right].$$

Compared with Brier score (bounded in $[0, 1]$), NLL assigns an unbounded penalty as $\hat{p}_i \to 0$ when $y_i = 1$, making NLL extremely sensitive to overconfident wrong predictions.

## Derivation: Murphy Brier decomposition, ECE, temperature scaling, and conformal coverage

Group $N$ validation predictions into $M$ disjoint probability bins $B_1, \dots, B_M$ with bin sizes $n_m = |B_m|$, mean predicted confidence $\bar{p}_m = \frac{1}{n_m}\sum_{i \in B_m} \hat{p}_i$, empirical positive frequency (bin accuracy) $\bar{y}_m = \frac{1}{n_m}\sum_{i \in B_m} y_i$, and overall base rate $\bar{y} = \frac{1}{N}\sum_{i=1}^N y_i$. When predictions take bin-constant values $\hat{p}_i = \bar{p}_m$ on each bin, expanding $(\bar{p}_m - y_i)^2 = [(\bar{p}_m - \bar{y}_m) + (\bar{y}_m - y_i)]^2$ and noting $\sum_{i \in B_m}(\bar{y}_m - y_i) = 0$ yields the classic Murphy three-term Brier decomposition:

$$\begin{aligned}
\mathrm{BS} &= \frac{1}{N}\sum_{m=1}^{M} n_m (\bar{p}_m - \bar{y}_m)^2 + \frac{1}{N}\sum_{m=1}^{M}\sum_{i \in B_m} (y_i - \bar{y}_m)^2 \\
&= \underbrace{\frac{1}{N}\sum_{m=1}^{M} n_m (\bar{p}_m - \bar{y}_m)^2}_{\text{Reliability (calibration error, }\downarrow\text{)}} - \underbrace{\frac{1}{N}\sum_{m=1}^{M} n_m (\bar{y}_m - \bar{y})^2}_{\text{Resolution (signal separation, }\uparrow\text{)}} + \underbrace{\bar{y}(1 - \bar{y})}_{\text{Uncertainty (base rate)}}.
\end{aligned}$$

The identity proves that Brier score decreases when reliability error shrinks (predictions align with empirical frequencies) OR when resolution grows (bin frequencies spread far from the overall base rate $\bar{y}$).

The **Expected Calibration Error (ECE)** summarizes the reliability diagram into a weighted $L_1$ gap across bins:

$$\mathrm{ECE} = \sum_{m=1}^{M} \frac{n_m}{N}\left|\bar{y}_m - \bar{p}_m\right|.$$

Plotting $\bar{y}_m$ against $\bar{p}_m$ produces a **reliability diagram**: points below the $45^\circ$ diagonal indicate overconfidence ($\bar{p}_m > \bar{y}_m$), while points above indicate underconfidence.

For overconfident neural classifiers whose logits $\mathbf{z}$ have excessive magnitude, **temperature scaling** divides every logit by a single scalar temperature $T > 0$ fitted by minimizing NLL on a held-out calibration split:

$$\hat{p}_{\mathrm{cal}}(y = k \mid \mathbf{x}) = \frac{\exp(z_k / T)}{\sum_{j=1}^K \exp(z_j / T)}.$$

Setting $T > 1$ softens extreme probabilities toward uniform without changing the argmax ranking ($\arg\max_k (z_k / T) = \arg\max_k z_k$), preserving accuracy and AUROC while slashing ECE and NLL!

For continuous regression targets, predictive uncertainty decomposes via the law of total variance across model parameter posterior $p(\boldsymbol{\theta} \mid \mathcal{D})$:

$$\operatorname{Var}(y \mid \mathbf{x}, \mathcal{D}) = \underbrace{\mathbb{E}_{\boldsymbol{\theta}}[\operatorname{Var}(y \mid \mathbf{x}, \boldsymbol{\theta})]}_{\text{aleatoric (irreducible noise)}} + \underbrace{\operatorname{Var}_{\boldsymbol{\theta}}(\mathbb{E}[y \mid \mathbf{x}, \boldsymbol{\theta}])}_{\text{epistemic (model uncertainty)}}.$$

Aleatoric uncertainty stems from intrinsic measurement variability and cannot be eliminated by collecting more training data at the same $\mathbf{x}$ (though replicate averaging reduces the variance of the sample mean). Epistemic uncertainty reflects ignorance about the true function due to finite data coverage and shrinks as new experiments explore sparse regions—making epistemic uncertainty the driving signal for active learning and Bayesian optimization.

When parametric Gaussian assumptions are suspect, **split conformal prediction** delivers distribution-free finite-sample coverage under exchangeability. Using $n_{\mathrm{cal}}$ held-out calibration points, compute nonconformity residuals $r_i = |y_i - \hat{f}(\mathbf{x}_i)|$ and let $\hat{q}_{1-\alpha}$ be the $\lceil (n_{\mathrm{cal}} + 1)(1 - \alpha) \rceil$-th smallest value among $\{r_1, \dots, r_{n_{\mathrm{cal}}}\}$. For a fresh exchangeable test point $(\mathbf{x}_{n+1}, y_{n+1})$, the interval $[\hat{f}(\mathbf{x}_{n+1}) - \hat{q}_{1-\alpha},\, \hat{f}(\mathbf{x}_{n+1}) + \hat{q}_{1-\alpha}]$ satisfies the exact finite-sample guarantee

$$\mathbb{P}\!\left(y_{n+1} \in \hat{C}(\mathbf{x}_{n+1})\right) \ge 1 - \alpha.$$

## Fully worked example

A synthetic assay classifier is evaluated on $N = 500$ held-out validation compounds partitioned into three probability bins:
- Bin 1: $n_1 = 200$, mean confidence $\bar{p}_1 = 0.20$, empirical hit rate $\bar{y}_1 = 0.16$.
- Bin 2: $n_2 = 150$, mean confidence $\bar{p}_2 = 0.55$, empirical hit rate $\bar{y}_2 = 0.50$.
- Bin 3: $n_3 = 150$, mean confidence $\bar{p}_3 = 0.90$, empirical hit rate $\bar{y}_3 = 0.80$.

Compute the ECE, overall base rate $\bar{y}$, and the three-term Murphy Brier score (assuming bin-constant predictions), plus a single-logit temperature scaling check at $z = 2.40$ with $T = 1.50$.

1. **Expected Calibration Error:**

$$\begin{aligned}
\mathrm{ECE} &= \frac{200}{500}|0.16 - 0.20| + \frac{150}{500}|0.50 - 0.55| + \frac{150}{500}|0.80 - 0.90| \\
&= 0.40(0.04) + 0.30(0.05) + 0.30(0.10) \\
&= 0.016 + 0.015 + 0.030 = 0.0610\ (6.10\ \mathrm{pp}).
\end{aligned}$$

Every bin sits below the diagonal ($\bar{y}_m < \bar{p}_m$), showing systematic overconfidence.
2. **Base rate and Murphy Brier decomposition:** The overall positive rate is $\bar{y} = (200\times 0.16 + 150\times 0.50 + 150\times 0.80)/500 = (32 + 75 + 120)/500 = 227/500 = 0.4540$.
- $\mathrm{Uncertainty} = \bar{y}(1 - \bar{y}) = 0.4540 \times 0.5460 = 0.24788$.
- $\mathrm{Reliability} = 0.40(0.04)^2 + 0.30(0.05)^2 + 0.30(0.10)^2 = 0.00064 + 0.00075 + 0.00300 = 0.00439$.
- $\mathrm{Resolution} = 0.40(0.16 - 0.454)^2 + 0.30(0.50 - 0.454)^2 + 0.30(0.80 - 0.454)^2 = 0.034574 + 0.000635 + 0.035915 = 0.07112$.
- $\mathrm{BS} = 0.00439 - 0.07112 + 0.24788 = 0.18115$.
3. **Temperature scaling check:** At $z = 2.40$, raw probability is $\sigma(2.40) = 0.91683$. Scaling by $T = 1.50$ lowers the logit to $2.40 / 1.50 = 1.60$, giving $\sigma(1.60) = 0.83202$—pulling an overconfident $91.7\%$ prediction back toward the empirical $80\%$ bin accuracy without altering compound ranking.

## Regimes and model breakdown

ECE depends on bin width and bin count; sparse bins introduce high finite-sample variance, and equal-mass (quantile) binning often gives more stable diagnostics than equal-width binning when probabilities cluster near $0$ or $1$. Temperature scaling corrects uniform logit overconfidence on in-distribution validation data, but it **cannot** fix non-monotonic calibration errors or preserve calibration under severe covariate shift (Lesson 13). Similarly, split conformal guarantees marginal coverage only when test points are exchangeable with calibration points; under assay batch drift or adaptive Bayesian optimization selection, weighted or adaptive conformal extensions are needed. All figures here are synthetic educational models, never clinical decision-support probabilities.
