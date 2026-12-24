# Gaussian Process Regression, Covariance Kernels & Posterior Variance

## Learning aims

Autonomous experimental loops operate in the low-data regime—often $10$ to $200$ expensive synthesis or assay runs—where knowing **how uncertain** a surrogate is matters just as much as its point prediction. Gaussian processes (GPs) place a nonparametric probability distribution directly over smooth functions $f(\mathbf{x})$, yielding exact closed-form posterior means and predictive variances that shrink near measured points and gracefully revert to the prior in unexplored regions. This module formulates GP priors and covariance kernels (RBF/squared-exponential and Matérn), derives the exact conditional Gaussian posterior mean and variance, computes the log marginal likelihood for hyperparameter evidence, and diagnoses kernel-smoothness mismatch.

## Gaussian process priors and positive-definite covariance kernels

A **Gaussian process** $f(\mathbf{x}) \sim \mathcal{GP}\!\left(m(\mathbf{x}),\, k(\mathbf{x}, \mathbf{x}')\right)$ is a collection of random variables, any finite subset of which follows a joint multivariate Gaussian distribution. It is completely specified by a mean function $m(\mathbf{x}) = \mathbb{E}[f(\mathbf{x})]$ (often centered to $0$ after subtracting the empirical baseline or an explicit physical trend) and a symmetric positive-semidefinite covariance kernel $k(\mathbf{x}, \mathbf{x}') = \operatorname{Cov}(f(\mathbf{x}), f(\mathbf{x}'))$.

The kernel encodes physical prior beliefs about smoothness, characteristic correlation length, and signal amplitude. Letting $r = \|\mathbf{x} - \mathbf{x}'\|_2$ denote Euclidean distance between two experimental conditions, three workhorse stationary kernels in scientific surrogates are:

1. **Squared-Exponential (RBF) kernel** (infinitely mean-square differentiable, $C^\infty$):

$$k_{\mathrm{RBF}}(r) = \sigma_f^2 \exp\!\left(-\frac{r^2}{2\ell^2}\right).$$

2. **Matérn-3/2 kernel** (once mean-square differentiable, suitable for rough physical processes with slope changes):

$$k_{\mathrm{Mat3/2}}(r) = \sigma_f^2 \left(1 + \frac{\sqrt{3}\, r}{\ell}\right) \exp\!\left(-\frac{\sqrt{3}\, r}{\ell}\right).$$

3. **Matérn-5/2 kernel** (twice mean-square differentiable, default in many scientific Bayesian optimization toolkits):

$$k_{\mathrm{Mat5/2}}(r) = \sigma_f^2 \left(1 + \frac{\sqrt{5}\, r}{\ell} + \frac{5 r^2}{3 \ell^2}\right) \exp\!\left(-\frac{\sqrt{5}\, r}{\ell}\right).$$

Here $\sigma_f^2 > 0$ is the prior signal variance (units of squared response) and $\ell > 0$ is the correlation **lengthscale** (units of input coordinate $\mathbf{x}$). When different experimental variables vary on distinct physical scales (e.g., pH vs. temperature), **Automatic Relevance Determination (ARD)** assigns an independent lengthscale $\ell_j$ per input coordinate via $r_{\mathrm{ARD}}^2 = \sum_{j=1}^d (x_j - x_j')^2 / \ell_j^2$; a very large $\ell_j$ automatically downweights an irrelevant covariate.

## Derivation: exact GP posterior mean, posterior variance, and log marginal likelihood

Suppose we observe $n$ noisy measurements $y_i = f(\mathbf{x}_i) + \varepsilon_i$ with independent Gaussian measurement noise $\varepsilon_i \sim \mathcal{N}(0, \sigma_n^2)$. Assemble the $n \times n$ training Gram matrix $\mathbf{K}_{ij} = k(\mathbf{x}_i, \mathbf{x}_j)$, the cross-covariance vector $\mathbf{k}_* \in \mathbb{R}^n$ with $(\mathbf{k}_*)_i = k(\mathbf{x}_i, \mathbf{x}_*)$ at a query condition $\mathbf{x}_*$, and the prior variance $k_{**} = k(\mathbf{x}_*, \mathbf{x}_*)$. Under a zero-mean prior, the observed vector $\mathbf{y}$ and latent query value $f_* = f(\mathbf{x}_*)$ are jointly Gaussian:

$$\begin{bmatrix} \mathbf{y} \\ f_* \end{bmatrix} \sim \mathcal{N}\!\left(\mathbf{0},\, \begin{bmatrix} \mathbf{K} + \sigma_n^2 \mathbf{I}_n & \mathbf{k}_* \\ \mathbf{k}_*^\top & k_{**} \end{bmatrix}\right).$$

Applying the standard Schur-complement conditioning theorem for multivariate Gaussians gives the exact posterior distribution $f_* \mid \mathbf{X}, \mathbf{y}, \mathbf{x}_* \sim \mathcal{N}\!\left(\mu_*,\, \sigma_*^2\right)$:

$$\begin{aligned}
\mu_* &= \mathbf{k}_*^\top \left(\mathbf{K} + \sigma_n^2 \mathbf{I}_n\right)^{-1} \mathbf{y} = \mathbf{k}_*^\top \boldsymbol{\alpha}, \\
\sigma_*^2 &= k_{**} - \mathbf{k}_*^\top \left(\mathbf{K} + \sigma_n^2 \mathbf{I}_n\right)^{-1} \mathbf{k}_*.
\end{aligned}$$

If we instead predict a **new noisy measurement** $y_* = f_* + \varepsilon_*$, independent observation noise adds directly to the variance: $\operatorname{Var}(y_* \mid \mathcal{D}) = \sigma_*^2 + \sigma_n^2$. Three structural properties of these equations govern all downstream experimental design:

1. **Positive-definiteness and variance reduction:** Because $\mathbf{K}_y = \mathbf{K} + \sigma_n^2 \mathbf{I}_n$ is symmetric positive definite, the quadratic information-gain term $q_* = \mathbf{k}_*^\top \mathbf{K}_y^{-1} \mathbf{k}_*$ satisfies $0 \le q_* \le k_{**}$. Thus adding observations **never increases** posterior latent variance ($\sigma_*^2 \le k_{**}$), and any numerical realization reporting $k_{**} - q_* \le 0$ signals a broken/non-positive-definite covariance matrix or numerical instability (which must be solved via Cholesky factorization $\mathbf{L}\mathbf{L}^\top = \mathbf{K}_y$ rather than explicit matrix inversion!).
2. **Far-field reversion to prior:** As $\mathbf{x}_*$ moves many lengthscales away from all observed points ($\|\mathbf{x}_* - \mathbf{x}_i\| \gg \ell$), $\mathbf{k}_* \to \mathbf{0}$, so $\mu_* \to m(\mathbf{x}_*)$ and $\sigma_*^2 \to k_{**} = \sigma_f^2$.
3. **Hyperparameter selection via Type-II Maximum Likelihood:** Integrating out the latent function analytically yields the **log marginal likelihood (log evidence)** for hyperparameters $\boldsymbol{\theta} = (\sigma_f, \ell, \sigma_n)$:

$$\ln p(\mathbf{y} \mid \mathbf{X}, \boldsymbol{\theta}) = \underbrace{-\frac{1}{2}\mathbf{y}^\top \mathbf{K}_y^{-1} \mathbf{y}}_{\text{data fit}} - \underbrace{\frac{1}{2}\ln|\mathbf{K}_y|}_{\text{complexity penalty}} - \frac{n}{2}\ln(2\pi).$$

This objective automatically balances Occam's razor: shrinking $\ell$ improves data fit $\mathbf{y}^\top \mathbf{K}_y^{-1}\mathbf{y}$ at the expense of inflating the log-determinant complexity penalty $\frac{1}{2}\ln|\mathbf{K}_y|$, guarding against arbitrary interpolation when $n$ is reasonable.

## Fully worked example

Consider a 1D zero-mean GP with RBF kernel ($\sigma_f^2 = 4.0$, $\ell = 1.0$) and observation noise variance $\sigma_n^2 = 0.25$. Suppose we have $n = 2$ synthetic assays: $y_1 = 6.0$ at $x_1 = 0.0$ and $y_2 = 10.0$ at $x_2 = 2.0$. Compute the exact posterior mean $\mu_*$, latent posterior variance $\sigma_*^2$, and predictive observation standard deviation $\sqrt{\sigma_*^2 + \sigma_n^2}$ at the midpoint $x_* = 1.0$.

First evaluate the kernel entries:
- $k(0, 0) = k(2, 2) = k_{**} = 4.0$.
- $k(0, 2) = 4.0 \exp(-2^2 / 2) = 4.0 e^{-2} = 4.0(0.135335) = 0.54134$.
- $k(0, 1) = k(2, 1) = 4.0 \exp(-1^2 / 2) = 4.0 e^{-0.5} = 4.0(0.606531) = 2.42612$.

Thus the noisy Gram matrix and cross-covariance vector are

$$\mathbf{K}_y = \begin{bmatrix} 4.25 & 0.54134 \\ 0.54134 & 4.25 \end{bmatrix}, \qquad \mathbf{k}_* = \begin{bmatrix} 2.42612 \\ 2.42612 \end{bmatrix}.$$

By symmetry of $\mathbf{K}_y$ and $\mathbf{k}_*$, $(4.25 + 0.54134) = 4.79134$ is the exact eigenvalue on the symmetric vector $(1, 1)^\top$! Therefore:

$$\mathbf{K}_y^{-1} \mathbf{k}_* = \frac{2.42612}{4.79134} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.50636 \\ 0.50636 \end{bmatrix}.$$

The posterior mean, latent variance, and predictive observation uncertainty follow immediately:

$$\begin{aligned}
\mu_* &= \left(\mathbf{K}_y^{-1}\mathbf{k}_*\right)^\top \mathbf{y} = 0.50636(6.0 + 10.0) = 8.1017\ \mathrm{units}, \\
q_* &= \mathbf{k}_*^\top \mathbf{K}_y^{-1}\mathbf{k}_* = 2 \times 2.42612 \times 0.50636 = 2.45697\ \mathrm{units}^2, \\
\sigma_*^2 &= 4.0000 - 2.45697 = 1.54303\ \mathrm{units}^2 \implies \sigma_* = 1.2422\ \mathrm{units}, \\
\sigma_{y,*} &= \sqrt{1.54303 + 0.25} = \sqrt{1.79303} = 1.3390\ \mathrm{units}.
\end{aligned}$$

Notice two subtle physical details: (1) $\mu_* = 8.1017$ slightly exceeds the simple midpoint average $8.0$ because the RBF weights sum to $2(0.50636) = 1.0127 > 1$ (a brief overshoot possible with positive-definite kernels under a zero prior mean), and (2) measuring at $x = 0$ and $x = 2$ cut the latent prior variance at $x = 1$ from $4.00$ down to $1.543$, leaving substantial epistemic uncertainty for exploration!

## Regimes and model breakdown

Exact GP inference scales as $O(n^3)$ time and $O(n^2)$ memory for Cholesky factorization of $\mathbf{K}_y$, making exact GPs effortless for $n \le 2{,}000$ wet-lab assays but prohibitive for $n > 10^4$ without sparse inducing-point or structured approximations. Standard stationary RBF/Matérn kernels also assume homoscedastic noise ($\sigma_n^2$ constant everywhere) and spatially uniform smoothness; discontinuous phase transitions, sharp reaction-cliff boundaries, or concentration-dependent heteroscedastic assay noise violate stationary GP assumptions and produce miscalibrated credible intervals. Moreover, on tiny datasets ($n < 15$), marginal likelihood can exhibit multiple local optima (e.g., short $\ell$ with tiny $\sigma_n$ vs. long $\ell$ with huge $\sigma_n$, investigated deeply in Lesson 17). All assay figures are synthetic and formative only.
