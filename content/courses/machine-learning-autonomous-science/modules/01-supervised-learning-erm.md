# Supervised Learning & Empirical Risk Minimization

## Learning aims

Scientific laboratories increasingly rely on predictive models to map experimental inputs—reagent concentrations, thermal annealing schedules, spectroscopy features, or molecular descriptors—to measured assay responses. This opening module establishes the formal statistical framework behind supervised learning: population risk, empirical risk minimization (ERM), Bayes-optimal predictors under squared and absolute losses, the normal equations for linear least squares, and the generalization gap between in-sample training error and out-of-sample risk. Mastering this foundation prevents the most pervasive error in scientific machine learning: equating a low training residual with a physically valid, generalizable predictor.

## Data-generating distributions and risk functionals

Let $\mathbf{x} \in \mathcal{X} \subseteq \mathbb{R}^d$ denote a vector of experimental covariates and $y \in \mathcal{Y}$ denote the measured outcome drawn jointly from an unknown probability distribution $P(\mathbf{x}, y)$. A hypothesis $h: \mathcal{X} \to \hat{\mathcal{Y}}$ belongs to a specified model class $\mathcal{H}$. Evaluating prediction quality requires a nonnegative loss function $\ell(h(\mathbf{x}), y) \ge 0$. The true population risk (expected generalization error) of $h$ is

$$R(h) = \mathbb{E}_{(\mathbf{x}, y) \sim P}\!\left[\ell(h(\mathbf{x}), y)\right] = \int_{\mathcal{X} \times \mathcal{Y}} \ell(h(\mathbf{x}), y)\, dP(\mathbf{x}, y).$$

Because $P(\mathbf{x}, y)$ is unknown in practice, a laboratory collects a finite training sample $\mathcal{D}_n = \{(\mathbf{x}_i, y_i)\}_{i=1}^n$ assumed to be independent and identically distributed (i.i.d.) draws from $P$. The empirical risk replaces the population expectation with the sample average:

$$\hat{R}_n(h) = \frac{1}{n} \sum_{i=1}^{n} \ell(h(\mathbf{x}_i), y_i).$$

Empirical risk minimization selects a predictor $\hat{h}_n \in \arg\min_{h \in \mathcal{H}} \hat{R}_n(h)$. Choosing $\ell$ is not an arbitrary software setting; it encodes the decision geometry of the assay. Squared error $\ell_2(\hat{y}, y) = (\hat{y} - y)^2$ heavily penalizes outliers and targets the conditional mean $\mathbb{E}[y \mid \mathbf{x}]$, whereas absolute error $\ell_1(\hat{y}, y) = |\hat{y} - y|$ targets the conditional median and is more resistant to occasional pipetting glitches or detector spikes. Huber loss interpolates smoothly between quadratic curvature near zero residual and linear slope beyond a threshold $\delta$, providing both differentiable gradients and outlier robustness.

## Bayes risk and irreducible noise

Even an oracle with exact knowledge of $P(\mathbf{x}, y)$ cannot reduce population risk to zero when replicate measurements at identical settings $\mathbf{x}$ exhibit stochastic measurement noise. Define the Bayes-optimal predictor $h^* = \arg\min_{h} R(h)$ over all measurable functions and its Bayes risk $R^* = R(h^*)$. Under squared error loss, adding and subtracting the conditional mean $f^*(\mathbf{x}) = \mathbb{E}[y \mid \mathbf{x}]$ yields the orthogonal decomposition

$$R(h) = \mathbb{E}\!\left[(h(\mathbf{x}) - y)^2\right] = \mathbb{E}\!\left[(h(\mathbf{x}) - f^*(\mathbf{x}))^2\right] + \mathbb{E}\!\left[(f^*(\mathbf{x}) - y)^2\right].$$

The cross term $2\,\mathbb{E}\!\left[(h(\mathbf{x}) - f^*(\mathbf{x}))(f^*(\mathbf{x}) - y)\right]$ vanishes by the law of iterated expectations because $\mathbb{E}[f^*(\mathbf{x}) - y \mid \mathbf{x}] = 0$. Consequently, $h^*(\mathbf{x}) = f^*(\mathbf{x})$ uniquely minimizes squared-error population risk, and the irreducible noise floor is $\sigma_\varepsilon^2 = \mathbb{E}[\operatorname{Var}(y \mid \mathbf{x})]$. No model complexity, deeper architecture, or larger training set can beat $\sigma_\varepsilon^2$ without modifying the measurement hardware or incorporating new informative covariates that reduce conditional variance.

## Excess risk decomposition: approximation versus estimation error

Let $h_{\mathcal{H}}^* = \arg\min_{h \in \mathcal{H}} R(h)$ be the best predictor inside the chosen model class $\mathcal{H}$. The excess risk of the ERM solution $\hat{h}_n$ splits cleanly into two conceptually distinct terms:

$$R(\hat{h}_n) - R(h^*) = \underbrace{\left(R(h_{\mathcal{H}}^*) - R(h^*)\right)}_{\text{approximation error}} + \underbrace{\left(R(\hat{h}_n) - R(h_{\mathcal{H}}^*)\right)}_{\text{estimation error}}.$$

Approximation error arises when the hypothesis class $\mathcal{H}$ is too restrictive to represent the true underlying response surface $f^*$—for instance, fitting an affine plane to a strongly sigmoidal Michaelis-Menten kinetics curve. Estimation error arises from optimizing $\hat{R}_n$ on a finite noisy sample instead of $R$. Enlarging $\mathcal{H}$ lowers approximation error but expands the capacity to memorize sample noise, raising estimation error unless $n$ grows commensurately. Furthermore, $\hat{R}_n(\hat{h}_n)$ is optimistically biased as an estimator of $R(\hat{h}_n)$ because the same observations both select $\hat{h}_n$ and evaluate it; the generalization gap $G = R(\hat{h}_n) - \hat{R}_n(\hat{h}_n)$ must be estimated on an independent held-out validation split.

## Derivation: ordinary least squares normal equations and projection geometry

Consider the linear hypothesis class $h_{\mathbf{w}}(\mathbf{x}) = \mathbf{x}^\top \mathbf{w}$ where an intercept is accommodated by augmenting $\mathbf{x}$ with a constant coordinate $1$. Stacking the $n$ training inputs as rows of the design matrix $\mathbf{X} \in \mathbb{R}^{n \times p}$ and outcomes into $\mathbf{y} \in \mathbb{R}^n$, the empirical squared risk is

$$\begin{aligned}
\hat{R}_n(\mathbf{w}) &= \frac{1}{n}\|\mathbf{X}\mathbf{w} - \mathbf{y}\|_2^2 \\
&= \frac{1}{n}\left(\mathbf{w}^\top \mathbf{X}^\top \mathbf{X} \mathbf{w} - 2\mathbf{y}^\top \mathbf{X}\mathbf{w} + \mathbf{y}^\top \mathbf{y}\right).
\end{aligned}$$

Differentiating with respect to $\mathbf{w}$ and checking the Hessian matrix gives

$$\begin{aligned}
\nabla_{\mathbf{w}} \hat{R}_n(\mathbf{w}) &= \frac{2}{n}\left(\mathbf{X}^\top \mathbf{X}\mathbf{w} - \mathbf{X}^\top \mathbf{y}\right), \\
\nabla_{\mathbf{w}}^2 \hat{R}_n(\mathbf{w}) &= \frac{2}{n}\mathbf{X}^\top \mathbf{X} \succeq \mathbf{0}.
\end{aligned}$$

Because $\mathbf{X}^\top \mathbf{X}$ is positive semidefinite for every design matrix $\mathbf{X}$, the objective is convex. Setting $\nabla_{\mathbf{w}} \hat{R}_n(\mathbf{w}) = \mathbf{0}$ yields the normal equations:

$$\mathbf{X}^\top \mathbf{X}\hat{\mathbf{w}}_{\mathrm{OLS}} = \mathbf{X}^\top \mathbf{y}.$$

When $\mathbf{X}$ has full column rank $p \le n$, $\mathbf{X}^\top \mathbf{X}$ is strictly positive definite and invertible, giving the unique minimizer $\hat{\mathbf{w}}_{\mathrm{OLS}} = (\mathbf{X}^\top \mathbf{X})^{-1}\mathbf{X}^\top \mathbf{y}$. Geometrically, the fitted vector $\hat{\mathbf{y}} = \mathbf{X}\hat{\mathbf{w}}_{\mathrm{OLS}} = \mathbf{P}\mathbf{y}$ is the orthogonal projection of $\mathbf{y}$ onto the column space $\operatorname{col}(\mathbf{X})$, where the hat matrix $\mathbf{P} = \mathbf{X}(\mathbf{X}^\top \mathbf{X})^{-1}\mathbf{X}^\top$ is symmetric and idempotent ($\mathbf{P}^2 = \mathbf{P}$) with trace $\operatorname{tr}(\mathbf{P}) = p$.

Under the homoscedastic linear noise model $\mathbf{y} = \mathbf{X}\mathbf{w}^* + \boldsymbol{\varepsilon}$ with $\mathbb{E}[\boldsymbol{\varepsilon}] = \mathbf{0}$ and $\operatorname{Cov}(\boldsymbol{\varepsilon}) = \sigma^2 \mathbf{I}_n$, the residual vector is $\mathbf{r} = (\mathbf{I}_n - \mathbf{P})\boldsymbol{\varepsilon}$. Its expected empirical squared risk is

$$\begin{aligned}
\mathbb{E}\!\left[\hat{R}_n(\hat{\mathbf{w}}_{\mathrm{OLS}})\right] &= \frac{1}{n}\mathbb{E}\!\left[\boldsymbol{\varepsilon}^\top (\mathbf{I}_n - \mathbf{P})\boldsymbol{\varepsilon}\right] \\
&= \frac{\sigma^2}{n}\operatorname{tr}(\mathbf{I}_n - \mathbf{P}) = \sigma^2\!\left(1 - \frac{p}{n}\right).
\end{aligned}$$

Meanwhile, the expected squared prediction error at a fresh test draw having the same design geometry is $\sigma^2(1 + p/n)$ in fixed-design expectation. Subtracting the two reveals why training MSE systematically underestimates test MSE by an expected gap of $2\sigma^2 p / n$, which blows up as the parameter-to-sample ratio $p/n$ approaches one.

## Fully worked example

Consider a synthetic enzymatic rate dataset with $n = 4$ paired observations of normalized substrate concentration $x_i$ and measured reaction velocity $y_i$ (in synthetic assay units): $(1, 3.0)$, $(2, 5.2)$, $(3, 6.8)$, and $(4, 9.0)$. Fit an affine model $\hat{y} = w_0 + w_1 x$ by empirical squared-risk minimization, compute training MSE and MAE, and compare with a held-out validation pair $(5, 10.6)$.

First compute the sample means: $\bar{x} = (1 + 2 + 3 + 4)/4 = 2.50$ and $\bar{y} = (3.0 + 5.2 + 6.8 + 9.0)/4 = 6.00$. The centered sum of squares and cross-products are

$$\begin{aligned}
S_{xx} &= \sum_{i=1}^4 (x_i - \bar{x})^2 = (-1.5)^2 + (-0.5)^2 + (0.5)^2 + (1.5)^2 = 5.00, \\
S_{xy} &= \sum_{i=1}^4 (x_i - \bar{x})(y_i - \bar{y}) = (-1.5)(-3.0) + (-0.5)(-0.8) + (0.5)(0.8) + (1.5)(3.0) = 9.80.
\end{aligned}$$

The normal equations therefore yield slope $\hat{w}_1 = S_{xy}/S_{xx} = 9.80 / 5.00 = 1.96$ and intercept $\hat{w}_0 = \bar{y} - \hat{w}_1 \bar{x} = 6.00 - 1.96(2.50) = 1.10$. The training predictions are $\hat{y}_1 = 3.06$, $\hat{y}_2 = 5.02$, $\hat{y}_3 = 6.98$, and $\hat{y}_4 = 8.94$, producing residuals $-0.06$, $+0.18$, $-0.18$, and $+0.06$ (summing identically to zero). The training MSE is

$$\hat{R}_{\mathrm{MSE}} = \frac{(-0.06)^2 + 0.18^2 + (-0.18)^2 + 0.06^2}{4} = \frac{0.0720}{4} = 0.0180\ \mathrm{units}^2,$$

corresponding to training RMSE $\sqrt{0.0180} = 0.1342$ units, while training MAE is $(0.06 + 0.18 + 0.18 + 0.06)/4 = 0.1200$ units. Notice the degrees-of-freedom bias correction: an unbiased residual variance estimate divides by $n - p = 4 - 2 = 2$, yielding $\hat{\sigma}^2 = 0.0720 / 2 = 0.0360\ \mathrm{units}^2$, twice the empirical training MSE! On the held-out point $(5, 10.6)$, the model predicts $\hat{y}_5 = 1.10 + 1.96(5) = 10.90$, giving squared validation error $(10.90 - 10.60)^2 = 0.0900\ \mathrm{units}^2$—five times the training MSE because the held-out point sits outside the training range and exposes both estimation variance and any unmodeled curvature.

## Regimes and model breakdown

Unregularized ERM with ordinary least squares works cleanly when $n \gg p$, features are well-conditioned (low collinearity), observations are independent draws from a stationary distribution, and measurement noise has finite variance with no severe outliers. It breaks down immediately when $p \ge n$ (infinite zero-training-error solutions, singular $\mathbf{X}^\top \mathbf{X}$), when correlated physical descriptors inflate the condition number $\kappa(\mathbf{X}^\top \mathbf{X})$ and amplify noise in $\hat{\mathbf{w}}_{\mathrm{OLS}}$, when experimental batches violate the i.i.d. assumption (plate effects, temporal drift), or when heavy-tailed sensor spikes dominate squared residuals. In those regimes, regularization (Lesson 2), robust losses, and group-aware validation (Lesson 13) are mandatory. All examples in this course are synthetic and formative only; they do not authorize physical laboratory instrumentation control or clinical decision support.
