# Bias-Variance Decomposition, Ridge & LASSO Regularization

## Learning aims

Increasing model complexity almost always reduces training error, yet validation error typically follows a U-shaped curve that drops at first and then climbs sharply as the model begins fitting measurement noise. This module derives the exact bias-variance decomposition of expected squared prediction error, connects overfitting directly to small singular values of the design matrix, and develops $\ell_2$ (ridge) and $\ell_1$ (LASSO) regularization from both constrained optimization and shrinkage-operator viewpoints.

## The bias-variance decomposition

Fix a deterministic target regression function $f(\mathbf{x})$ corrupted by zero-mean additive noise $\varepsilon$ with variance $\sigma^2$, so $y = f(\mathbf{x}) + \varepsilon$. For a given test point $\mathbf{x}_0$, an estimator $\hat{f}_{\mathcal{D}}(\mathbf{x}_0)$ trained on a random training set $\mathcal{D}$ is itself a random variable with mean $\bar{f}(\mathbf{x}_0) = \mathbb{E}_{\mathcal{D}}[\hat{f}_{\mathcal{D}}(\mathbf{x}_0)]$. Expanding the expected squared test error at $\mathbf{x}_0$ by adding and subtracting $f(\mathbf{x}_0)$ and $\bar{f}(\mathbf{x}_0)$ yields

$$\begin{aligned}
\mathbb{E}_{\mathcal{D}, \varepsilon}\!\left[(y_0 - \hat{f}_{\mathcal{D}}(\mathbf{x}_0))^2\right]
&= \mathbb{E}_{\varepsilon}\!\left[(y_0 - f(\mathbf{x}_0))^2\right] + \mathbb{E}_{\mathcal{D}}\!\left[(f(\mathbf{x}_0) - \hat{f}_{\mathcal{D}}(\mathbf{x}_0))^2\right] \\
&= \sigma^2 + \underbrace{\left(f(\mathbf{x}_0) - \bar{f}(\mathbf{x}_0)\right)^2}_{\mathrm{Bias}^2(\mathbf{x}_0)} + \underbrace{\mathbb{E}_{\mathcal{D}}\!\left[(\hat{f}_{\mathcal{D}}(\mathbf{x}_0) - \bar{f}(\mathbf{x}_0))^2\right]}_{\mathrm{Var}(\mathbf{x}_0)}.
\end{aligned}$$

Every cross term vanishes because $\varepsilon$ is zero-mean and independent of $\mathcal{D}$, and $\mathbb{E}_{\mathcal{D}}[\hat{f}_{\mathcal{D}}(\mathbf{x}_0) - \bar{f}(\mathbf{x}_0)] = 0$. The identity explains the classic validation U-curve: low-capacity models (such as degree-1 polynomials applied to nonlinear spectral curves) have large squared bias and small variance; high-capacity models (such as degree-8 polynomials fit to a small plate) eliminate bias on the training support but suffer exploding variance across replicate training sets. Crucially, adding regularization intentionally introduces a small, controlled bias in exchange for a much larger reduction in variance, lowering total test MSE whenever variance dominates.

## Ridge regression ($\ell_2$ regularization) and spectral shrinkage

Penalized empirical risk minimization adds a complexity penalty $\lambda \Omega(\mathbf{w})$ with $\lambda > 0$. Ridge regression uses the squared Euclidean norm:

$$J_{\mathrm{ridge}}(\mathbf{w}) = \sum_{i=1}^{n} (y_i - \mathbf{x}_i^\top \mathbf{w})^2 + \lambda \|\mathbf{w}\|_2^2 = \|\mathbf{X}\mathbf{w} - \mathbf{y}\|_2^2 + \lambda \|\mathbf{w}\|_2^2.$$

Note that the intercept $w_0$ is conventionally left unpenalized (achieved by centering $\mathbf{X}$ and $\mathbf{y}$ before solving) so predictions remain invariant to vertical shifts in measurement offset. Setting the gradient $2\mathbf{X}^\top(\mathbf{X}\mathbf{w} - \mathbf{y}) + 2\lambda \mathbf{w} = \mathbf{0}$ yields the closed-form ridge estimator:

$$\hat{\mathbf{w}}_{\mathrm{ridge}}(\lambda) = \left(\mathbf{X}^\top \mathbf{X} + \lambda \mathbf{I}_p\right)^{-1}\mathbf{X}^\top \mathbf{y}.$$

Because every eigenvalue of $\mathbf{X}^\top \mathbf{X}$ is nonnegative, adding $\lambda > 0$ shifts every eigenvalue to $\sigma_j^2 + \lambda > 0$, making $\mathbf{X}^\top \mathbf{X} + \lambda \mathbf{I}_p$ strictly positive definite and invertible even when $p > n$ or features are perfectly collinear.

## Derivation: SVD filter factors, effective degrees of freedom, and LASSO soft-thresholding

Let the thin singular value decomposition of the centered design matrix be $\mathbf{X} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^\top$, where $\mathbf{U} \in \mathbb{R}^{n \times r}$ and $\mathbf{V} \in \mathbb{R}^{p \times r}$ have orthonormal columns and $\boldsymbol{\Sigma} = \operatorname{diag}(d_1, \dots, d_r)$ holds the singular values $d_1 \ge \dots \ge d_r > 0$. Substituting into the ridge estimator yields

$$\begin{aligned}
\hat{\mathbf{w}}_{\mathrm{ridge}}(\lambda) &= \mathbf{V}\left(\boldsymbol{\Sigma}^2 + \lambda \mathbf{I}_r\right)^{-1}\boldsymbol{\Sigma}\mathbf{U}^\top \mathbf{y} \\
&= \sum_{j=1}^{r} \frac{d_j}{d_j^2 + \lambda} \left(\mathbf{u}_j^\top \mathbf{y}\right) \mathbf{v}_j.
\end{aligned}$$

The fitted vector $\hat{\mathbf{y}}_{\mathrm{ridge}} = \mathbf{X}\hat{\mathbf{w}}_{\mathrm{ridge}} = \sum_{j=1}^r \frac{d_j^2}{d_j^2 + \lambda} (\mathbf{u}_j^\top \mathbf{y})\mathbf{u}_j$ shrinks each principal direction by the filter factor $f_j(\lambda) = d_j^2 / (d_j^2 + \lambda) \in (0, 1)$. High-variance input directions ($d_j^2 \gg \lambda$) pass nearly unchanged, while nearly collinear low-singular-value directions ($d_j^2 \ll \lambda$)—precisely the directions along which OLS amplifies noise by $1/d_j$—are heavily damped. The effective degrees of freedom of ridge regression is the trace of its smoother matrix:

$$\mathrm{df}(\lambda) = \operatorname{tr}\!\left(\mathbf{X}(\mathbf{X}^\top \mathbf{X} + \lambda \mathbf{I}_p)^{-1}\mathbf{X}^\top\right) = \sum_{j=1}^{r} \frac{d_j^2}{d_j^2 + \lambda},$$

which decreases smoothly from $r$ at $\lambda = 0$ to $0$ as $\lambda \to \infty$. For the scalar (1D zero-intercept) case with $n$ unit-magnitude inputs ($x_i^2 = 1$, so $\sum x_i^2 = n$) and cross-product $s = \sum_{i=1}^n x_i y_i$, the ridge estimator reduces directly to the rational expression

$$\hat{w}_{\mathrm{ridge}} = \frac{s}{n + \lambda} = \frac{\hat{w}_{\mathrm{OLS}}}{1 + \lambda/n}.$$

Now replace the $\ell_2^2$ penalty with the $\ell_1$ penalty (LASSO):

$$J_{\mathrm{LASSO}}(\mathbf{w}) = \frac{1}{2}\|\mathbf{X}\mathbf{w} - \mathbf{y}\|_2^2 + \lambda \|\mathbf{w}\|_1.$$

Because $|w_j|$ has a sharp corner (non-differentiable kink) at $w_j = 0$, its subdifferential at $0$ is the entire interval $[-1, +1]$. For an orthonormal design matrix ($\mathbf{X}^\top \mathbf{X} = \mathbf{I}_p$) with OLS coordinate $z_j = \mathbf{x}_j^\top \mathbf{y}$, the subgradient optimality condition $0 \in (w_j - z_j) + \lambda\,\partial |w_j|$ solves uniquely via the soft-thresholding operator:

$$\hat{w}_j^{\mathrm{LASSO}} = \mathcal{S}_\lambda(z_j) = \operatorname{sign}(z_j)\max\!\left(|z_j| - \lambda,\, 0\right).$$

Whereas ridge shrinks small coefficients proportionally toward zero without ever setting them identically to zero, LASSO sets any coordinate with $|z_j| \le \lambda$ strictly to zero, performing continuous variable selection. Geometrically, the $\ell_1$ constraint ball $\{\mathbf{w} : \|\mathbf{w}\|_1 \le t\}$ is a cross-polytope whose vertices lie on the coordinate axes, so elliptical squared-loss contours generically make first contact at corners where subset coordinates vanish.

## Fully worked example

Suppose a synthetic high-throughput assay fits a two-feature linear model with orthonormal design columns ($\mathbf{X}^\top \mathbf{X} = \mathbf{I}_2$, so $d_1 = d_2 = 1$ for unscaled sum of squares) and OLS projections $z_1 = 4.20$ and $z_2 = 0.65$. Compare OLS, ridge regression at $\lambda = 0.80$, and LASSO at $\lambda = 0.80$, and evaluate a scalar bias-variance decomposition where an unregularized estimator has $\mathrm{Bias} = 0.20$, $\mathrm{Var} = 1.96$, and irreducible noise $\sigma^2 = 0.64$, while a regularized estimator has $\mathrm{Bias} = 0.50$ and $\mathrm{Var} = 0.49$.

First, for the orthonormal two-feature comparison at $\lambda = 0.80$:
- **OLS:** $\hat{w}_1 = 4.20$, $\hat{w}_2 = 0.65$, total $\mathrm{df} = 2.00$.
- **Ridge ($\lambda = 0.80$):** $\hat{w}_j^{\mathrm{ridge}} = z_j / (1 + 0.80) = z_j / 1.80$, giving $\hat{w}_1^{\mathrm{ridge}} = 4.20 / 1.80 = 2.3333$ and $\hat{w}_2^{\mathrm{ridge}} = 0.65 / 1.80 = 0.3611$. Both coordinates remain nonzero; effective degrees of freedom are $\mathrm{df}(0.80) = 2 \times (1 / 1.80) = 1.1111$.
- **LASSO ($\lambda = 0.80$):** applying soft-thresholding gives $\hat{w}_1^{\mathrm{LASSO}} = \operatorname{sign}(4.20)\max(4.20 - 0.80, 0) = 3.4000$ and $\hat{w}_2^{\mathrm{LASSO}} = \operatorname{sign}(0.65)\max(0.65 - 0.80, 0) = 0$. Feature 2 is eliminated completely because its signal strength $|z_2| = 0.65$ does not exceed the penalty threshold $\lambda = 0.80$.

Second, for the bias-variance comparison:
- **Unregularized test MSE:** $\mathrm{MSE}_{\mathrm{unreg}} = \sigma^2 + \mathrm{Bias}^2 + \mathrm{Var} = 0.64 + 0.20^2 + 1.96 = 0.64 + 0.04 + 1.96 = 2.64$.
- **Regularized test MSE:** $\mathrm{MSE}_{\mathrm{reg}} = 0.64 + 0.50^2 + 0.49 = 0.64 + 0.25 + 0.49 = 1.38$.

Regularization increased squared bias by $0.21$, yet slashed variance by $1.47$, producing a net reduction of $1.26$ (47.7%) in expected test MSE.

## Regimes and model breakdown

Feature standardization (zero mean, unit variance) is essential before applying either ridge or LASSO penalties; otherwise changing a concentration column from mM to $\mu$M rescales its weight by $10^3$ and arbitrarily alters which variables get penalized. Ridge regression excels when many correlated scientific descriptors jointly carry weak signal (e.g., dense vibrational spectroscopy channels), whereas LASSO excels when the true generative physics is sparse. However, when two relevant predictors are tightly collinear, LASSO tends to select one arbitrarily and zero out the other, causing unstable feature attribution across bootstrap resamples—elastic net ($\lambda_1 \|\mathbf{w}\|_1 + \lambda_2 \|\mathbf{w}\|_2^2$) mitigates this instability. Finally, $\lambda$ must be selected by cross-validation on training folds only (never on the test set) to avoid hyperparameter leakage. All calculations here are synthetic and formative only.
