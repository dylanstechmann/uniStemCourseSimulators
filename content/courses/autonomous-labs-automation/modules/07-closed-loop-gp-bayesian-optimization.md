# Closed-Loop Experimental Design I: Gaussian-Process Surrogates & Acquisition Functions (UCB / EI)

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Self-driving laboratories replace exhaustive grid sweeps with **closed-loop Bayesian optimization (BO)**: an analytical surrogate model estimates both the expected response surface and its epistemic uncertainty from prior plates, and an acquisition function selects the next reagent ratio or process parameter to test. Because every benchtop experiment consumes finite reagents and instrument hours, exact posterior variance and acquisition calculations determine search efficiency.

## 1. Gaussian-Process Prior & RBF Covariance Kernel

A Gaussian Process (GP) places a joint multivariate normal prior over any finite set of experimental design inputs $\mathbf{x}_1, \dots, \mathbf{x}_n$:

$$f(\mathbf{x}) \sim \mathcal{GP}\big(m(\mathbf{x}),\, k(\mathbf{x}, \mathbf{x}')\big)$$

With zero mean prior $m(\mathbf{x}) = 0$ and the squared-exponential (Radial Basis Function, RBF) covariance kernel of signal variance $\sigma_f^2$ and characteristic lengthscale $\ell$:

$$k(x, x') = \sigma_f^2 \exp\!\left(-\frac{(x - x')^2}{2\ell^2}\right)$$

Here $\sigma_f$ governs expected response amplitude and $\ell$ governs smoothness: two experiments separated by $|x - x'| \ll \ell$ share strong correlation, whereas $|x - x'| \gg \ell$ yields near-zero prior covariance.

## First-Principles Derivation

### Joint Gaussian Conditioning and Exact GP Posterior Mean & Variance

Suppose the autonomous lab collects $n$ noisy scalar assay outcomes $\mathbf{y} = (y_1, \dots, y_n)^T$ at experimental inputs $X = (x_1, \dots, x_n)$ modeled as $y_i = f(x_i) + \varepsilon_i$ with independent zero-mean Gaussian measurement noise $\varepsilon_i \sim \mathcal{N}(0, \sigma_n^2)$. Let $K \in \mathbb{R}^{n \times n}$ denote the Gram matrix with entries $K_{ij} = k(x_i, x_j)$, define the regularized observation covariance $C = K + \sigma_n^2 I_n$, and let $\mathbf{k}_* = [k(x_*, x_1), \dots, k(x_*, x_n)]^T$ denote the cross-covariance vector between a candidate query $x_*$ and the $n$ observed designs.

Under a zero-mean GP prior, training observations $\mathbf{y}$ and the noise-free latent response $f_* = f(x_*)$ are jointly multivariate Gaussian:

$$\begin{bmatrix} \mathbf{y} \\ f_* \end{bmatrix} \sim \mathcal{N}\!\left(\begin{bmatrix} \mathbf{0} \\ 0 \end{bmatrix},\ \begin{bmatrix} C & \mathbf{k}_* \\ \mathbf{k}_*^T & k(x_*, x_*) \end{bmatrix}\right), \qquad C = K + \sigma_n^2 I_n$$

To obtain the exact conditional distribution $p(f_* \mid X, \mathbf{y}, x_*)$, apply the block-LDU (Schur complement) factorization to the joint covariance matrix $\Sigma$:

$$\begin{bmatrix} C & \mathbf{k}_* \\ \mathbf{k}_*^T & k_{**} \end{bmatrix} = \begin{bmatrix} I_n & \mathbf{0} \\ \mathbf{k}_*^T C^{-1} & 1 \end{bmatrix} \begin{bmatrix} C & \mathbf{0} \\ \mathbf{0}^T & s_*^2 \end{bmatrix} \begin{bmatrix} I_n & C^{-1}\mathbf{k}_* \\ \mathbf{0}^T & 1 \end{bmatrix}$$

where $k_{**} = k(x_*, x_*)$ and the scalar Schur complement is $s_*^2 = k_{**} - \mathbf{k}_*^T C^{-1}\mathbf{k}_*$. Inverting the block-LDU factors directly gives the joint quadratic exponent:

$$\begin{bmatrix} \mathbf{y}^T & f_* \end{bmatrix} \Sigma^{-1} \begin{bmatrix} \mathbf{y} \\ f_* \end{bmatrix} = \mathbf{y}^T C^{-1}\mathbf{y} + \frac{\big(f_* - \mathbf{k}_*^T C^{-1}\mathbf{y}\big)^2}{s_*^2}$$

Holding $\mathbf{y}$ fixed, the exponent is strictly quadratic in $f_*$, proving that the posterior over the latent response is exact Gaussian $f_* \mid X, \mathbf{y}, x_* \sim \mathcal{N}\big(\mu_*(x_*),\, \sigma_*^2(x_*)\big)$ with:

$$\mu_*(x_*) = \mathbf{k}_*^T (K + \sigma_n^2 I_n)^{-1} \mathbf{y}, \qquad \sigma_*^2(x_*) = k(x_*, x_*) - \mathbf{k}_*^T (K + \sigma_n^2 I_n)^{-1} \mathbf{k}_*$$

Three rigorous structural corollaries follow directly from this derivation:
1. **Linear representer form:** Writing $\boldsymbol{\alpha} = (K + \sigma_n^2 I_n)^{-1}\mathbf{y}$ expresses prediction as a kernel expansion $\mu_*(x_*) = \sum_{i=1}^n \alpha_i k(x_*, x_i)$, while $\sigma_*^2(x_*)$ depends **exclusively** on design coordinates $X$ and kernel/noise hyperparameters, never on measured values $\mathbf{y}$.
2. **Guaranteed variance contraction:** Because $C = K + \sigma_n^2 I_n$ is strictly symmetric positive definite for $\sigma_n^2 > 0$, $\mathbf{k}_*^T C^{-1} \mathbf{k}_* \ge 0$, guaranteeing $0 \le \sigma_*^2(x_*) \le k(x_*, x_*) = \sigma_f^2$ everywhere; far from prior data ($\mathbf{k}_* \to \mathbf{0}$), the surrogate reverts smoothly to prior mean $0$ and prior standard deviation $\sigma_f$.
3. **Marginal likelihood hyperparameter trade-off:** Integrating out the latent function $\mathbf{f}$ yields the log marginal likelihood used to tune $(\sigma_f, \ell, \sigma_n)$:
   $$\ln p(\mathbf{y} \mid X, \boldsymbol{\theta}) = -\frac{1}{2}\mathbf{y}^T C^{-1}\mathbf{y} - \frac{1}{2}\ln|C| - \frac{n}{2}\ln(2\pi)$$
   where $-\frac{1}{2}\mathbf{y}^T C^{-1}\mathbf{y}$ rewards data fit while $-\frac{1}{2}\ln|C|$ automatically penalizes overly wiggly small-$\ell$ models (Bayesian Occam's razor).

### Closed-Form Expected Improvement Integral & UCB Exploration–Exploitation Gradient

Given posterior $f_* \sim \mathcal{N}(\mu_*, \sigma_*^2)$ and current incumbent value $y_{\text{best}} = \max_i y_i$ (or $\max_i \mu_*(x_i)$ under substantial noise), define the non-negative improvement random variable $I(x_*) = \max(0,\, f_* - y_{\text{best}})$. Parameterize $f_* = \mu_* + \sigma_* u$ with $u \sim \mathcal{N}(0, 1)$, so $f_* > y_{\text{best}}$ holds when $u > (y_{\text{best}} - \mu_*)/\sigma_* = -Z$, where $Z = (\mu_* - y_{\text{best}})/\sigma_*$ is the standardized improvement. Taking the expectation explicitly yields:

$$\text{EI}(x_*) = \mathbb{E}\big[I(x_*)\big] = \int_{-Z}^{\infty} \big((\mu_* - y_{\text{best}}) + \sigma_* u\big)\,\phi(u)\,du$$

where $\phi(u) = \frac{1}{\sqrt{2\pi}} e^{-u^2/2}$ and $\Phi(u) = \int_{-\infty}^u \phi(t)\,dt$. By symmetry of the standard normal density, $\int_{-Z}^{\infty} \phi(u)\,du = \Phi(Z)$. For the second integral, invoke the exact Gaussian derivative identity $\frac{d}{du}\phi(u) = -u\,\phi(u)$:

$$\int_{-Z}^{\infty} u\,\phi(u)\,du = \Big[-\phi(u)\Big]_{-Z}^{\infty} = 0 - \big(-\phi(-Z)\big) = \phi(Z)$$

Combining both terms yields the closed-form **Expected Improvement**:

$$\text{EI}(x_*) = (\mu_* - y_{\text{best}})\,\Phi(Z) + \sigma_*\,\phi(Z)$$

When $\mu_* = y_{\text{best}}$ ($Z = 0$), $\Phi(0) = 0.5$ and $\phi(0) = 1/\sqrt{2\pi} \approx 0.39894$, giving $\text{EI}(x_*) = 0.39894\,\sigma_* > 0$ strictly from upward epistemic uncertainty.

Differentiating $\text{EI}$ with respect to $\mu_*$ and $\sigma_*$ exposes its exact exploration–exploitation balance. Notice that terms multiplying $\partial Z/\partial \mu_*$ and $\partial Z/\partial \sigma_*$ cancel identically because $(\mu_* - y_{\text{best}})\phi(Z) - \sigma_* Z\,\phi(Z) = 0$:

$$\frac{\partial\,\text{EI}}{\partial \mu_*} = \Phi(Z) > 0, \qquad \frac{\partial\,\text{EI}}{\partial \sigma_*} = \phi(Z) > 0$$

Comparing against the **Upper Confidence Bound (UCB)** acquisition $\alpha_{\text{UCB}}(x_*) = \mu_*(x_*) + \kappa\,\sigma_*(x_*)$, whose marginal exploration-to-exploitation ratio is fixed everywhere at $\frac{\partial \alpha_{\text{UCB}}/\partial \sigma_*}{\partial \alpha_{\text{UCB}}/\partial \mu_*} = \kappa$, Expected Improvement adapts its effective local exploration weight continuously via the inverse Mills ratio:

$$\kappa_{\text{eff}}(Z) = \frac{\partial\,\text{EI}/\partial \sigma_*}{\partial\,\text{EI}/\partial \mu_*} = \frac{\phi(Z)}{\Phi(Z)}$$

In under-explored poor-mean regions ($Z < 0$), $\kappa_{\text{eff}}(Z)$ rises steeply (e.g., $\kappa_{\text{eff}}(-1) \approx 1.53$, $\kappa_{\text{eff}}(-2) \approx 2.37$), emphasizing uncertainty, whereas above the current optimum ($Z > 1$), $\kappa_{\text{eff}}(Z)$ drops smoothly below $0.30$ to focus exploitation.

## Quantitative Scaling & Regime Comparison

| Kernel / Acquisition Choice | Smoothness / Trade-Off Form | Effective Exploration Weight | Computational Complexity | Best Autonomous Lab Regime |
| --- | --- | --- | --- | --- |
| RBF kernel ($\nu \to \infty$) | Infinitely differentiable ($C^\infty$) | Controlled by lengthscale $\ell$ | $O(n^3)$ Cholesky fit | Smooth temperature / concentration surfaces |
| Matérn-$5/2$ kernel | Twice mean-square differentiable ($C^2$) | Less prone to overshoot | $O(n^3)$ Cholesky fit | Default physical chemistry & assay surfaces |
| Pure exploitation ($\kappa = 0$) | $\alpha(x) = \mu_*(x)$ | $0$ (zero exploration) | $O(n^2)$ per query | Final local refinement only; traps in local optima |
| Balanced UCB ($\kappa = 2.0$) | $\mu_*(x) + 2.0\,\sigma_*(x)$ | Constant $\kappa = 2.0$ | $O(n^2)$ per query | Tunable risk-aware exploration budgets |
| Expected Improvement (EI) | $(\mu_* - y_{\text{best}})\Phi(Z) + \sigma_*\phi(Z)$ | Adaptive $\kappa_{\text{eff}} = \phi(Z)/\Phi(Z)$ | $O(n^2)$ per query | General closed-loop campaigns without tuning $\kappa$ |

## 2. Worked Numerical Example: 2-Point GP Posterior & UCB/EI Update

Suppose a 1D GP model uses $\sigma_f^2 = 1.00$, $\ell = 1.00$, and noise variance $\sigma_n^2 = 0.050$. Two prior observations at $x_1 = 0.0$ and $x_2 = 2.0$ yielded $y_1 = 0.400$ and $y_2 = 0.800$ ($y_{\text{best}} = 0.800$). Evaluate candidate $x_* = 1.0$:

1. **Kernel entries:**
   - $k(0, 2) = \exp(-4 / 2) = e^{-2} = 0.13534$
   - $k(1, 0) = k(1, 2) = \exp(-1 / 2) = e^{-0.5} = 0.60653$
2. **Regularized matrix $C$:**
   $$C = \begin{bmatrix} 1.050 & 0.13534 \\ 0.13534 & 1.050 \end{bmatrix}$$
   Because $\mathbf{k}_*^T = [0.60653,\ 0.60653]$ is symmetric, solving $C\,\mathbf{w} = \mathbf{k}_*$ gives equal weights $w_1 = w_2 = \frac{0.60653}{1.050 + 0.13534} = 0.51169$.
3. **Posterior mean and standard deviation at $x_* = 1.0$:**
   $$\mu_*(1.0) = 0.51169(0.400) + 0.51169(0.800) = 0.6140$$
   $$\sigma_*^2(1.0) = 1.00 - 2(0.60653)(0.51169) = 1.00 - 0.62071 = 0.37929 \implies \sigma_*(1.0) = 0.6159$$
4. **UCB at $\kappa = 2.0$:** $\alpha_{\text{UCB}}(1.0) = 0.6140 + 2.0(0.6159) = 1.8458$.
5. **Expected Improvement and equivalent local exploration slope:** $Z = (0.6140 - 0.800) / 0.6159 = -0.3020$. With $\Phi(-0.3020) = 0.3813$ and $\phi(-0.3020) = 0.3809$:
   $$\text{EI}(1.0) = (-0.1860)(0.3813) + (0.6159)(0.3809) = 0.1637, \qquad \kappa_{\text{eff}} = \frac{0.3809}{0.3813} = 0.999$$

## Model Breakdown & Hardware Confounders

Exact stationary GP surrogates degrade in autonomous experimental campaigns under five common physical confounders:
- **Sharp phase boundaries and precipitation cliffs:** Isotropic RBF kernels assume infinite differentiability ($C^\infty$); across precipitation thresholds or gelation boundaries, RBF fits suffer Gibbs ringing and misleading confidence intervals, favoring Matérn kernels or warped inputs.
- **Heteroscedastic metrology noise:** Homoscedastic $\sigma_n^2 I_n$ fails when variance changes sharply across the domain—for example, high-absorbance detector saturation or low-volume edge wells exhibiting $5\times$ larger CV% than mid-plate wells.
- **Cholesky ill-conditioning and $O(n^3)$ scaling:** Repeated replicate measurements at identical inputs with tiny $\sigma_n^2$ drive the condition number of $C$ upward, requiring jitter stabilization ($\ge 10^{-6}\sigma_f^2$) and exact Cholesky solves (`L L^T = C`) rather than explicit matrix inversion; above $n \gtrsim 2000$ wells, sparse inducing-point GPs are required.
- **Non-stationary reagent aging and plate-to-plate drift:** Time-dependent enzyme degradation shifts $f(x, t)$ between plates, violating time-invariant $k(x, x')$ unless run timestamp or control-well baseline normalization is included.
- **Mixed discrete–continuous formulation spaces:** Choosing among categorical solvents, discrete catalysts, and continuous mole fractions breaks Euclidean distance assumptions unless specialized mixed kernels are encoded.

All surrogate calculations and parameters above are synthetic instructional models for formative study only; they provide no wet-lab synthesis protocol, clinical decision rule, or automated hardware actuation software.
