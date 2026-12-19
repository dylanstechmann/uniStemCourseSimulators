# Closed-Loop Experimental Design I: Gaussian-Process Surrogates & Acquisition Functions (UCB / EI)

Self-driving laboratories replace exhaustive grid sweeps with **closed-loop Bayesian optimization (BO)**: an analytical surrogate model estimates both the expected response surface and its epistemic uncertainty from prior plates, and an acquisition function selects the next reagent ratio or process parameter to test. Because every benchtop experiment consumes finite reagents and instrument hours, exact posterior variance and acquisition calculations determine search efficiency.

## 1. Gaussian-Process Prior & RBF Covariance Kernel

A Gaussian Process (GP) places a joint multivariate normal prior over any finite set of experimental design inputs $\mathbf{x}_1, \dots, \mathbf{x}_n$:

$$f(\mathbf{x}) \sim \mathcal{GP}\big(m(\mathbf{x}),\, k(\mathbf{x}, \mathbf{x}')\big)$$

With zero mean prior $m(\mathbf{x}) = 0$ and the squared-exponential (Radial Basis Function, RBF) covariance kernel of signal variance $\sigma_f^2$ and characteristic lengthscale $\ell$:

$$k(x, x') = \sigma_f^2 \exp\!\left(-\frac{(x - x')^2}{2\ell^2}\right)$$

Here $\sigma_f$ governs expected response amplitude and $\ell$ governs smoothness: two experiments separated by $|x - x'| \ll \ell$ share strong correlation, whereas $|x - x'| \gg \ell$ yields near-zero prior covariance.

## 2. Exact Posterior Mean & Predictive Variance

Given noisy scalar observations $\mathbf{y} = (y_1, \dots, y_n)^T$ collected at inputs $X = (x_1, \dots, x_n)$ with independent Gaussian observation noise variance $\sigma_n^2$, define the regularized training covariance matrix $C = K(X, X) + \sigma_n^2 I_n$ and cross-covariance vector $\mathbf{k}_* = [k(x_*, x_1), \dots, k(x_*, x_n)]^T$ for a candidate query point $x_*$. Conditioning the joint Gaussian gives closed-form predictive mean and latent-function variance:

$$\mu_*(x_*) = \mathbf{k}_*^T C^{-1} \mathbf{y}, \qquad \sigma_*^2(x_*) = k(x_*, x_*) - \mathbf{k}_*^T C^{-1} \mathbf{k}_*$$

Notice two structural properties:
1. Predictive variance $\sigma_*^2(x_*)$ depends **only** on input locations $X$ and kernel/noise hyperparameters, not on observed values $\mathbf{y}$.
2. Near densely sampled regions ($\mathbf{k}_*^T C^{-1} \mathbf{k}_* \to \sigma_f^2$), $\sigma_*^2(x_*)$ shrinks toward zero (for small $\sigma_n^2$), whereas far from prior observations ($\mathbf{k}_* \to \mathbf{0}$), $\sigma_*(x_*) \to \sigma_f$.

## 3. Acquisition Functions: UCB vs. Expected Improvement (EI)

To balance **exploitation** (high $\mu_*(x_*)$) against **exploration** (high $\sigma_*(x_*)$), autonomous optimizers maximize an acquisition function $\alpha(x_*)$:

- **Upper Confidence Bound (UCB):**
  $$\alpha_{\text{UCB}}(x_*) = \mu_*(x_*) + \kappa\, \sigma_*(x_*)$$
  where $\kappa > 0$ tunes exploration weight explicitly.
- **Expected Improvement (EI):** Let $y_{\text{best}} = \max_i y_i$ be the best observation so far (or best posterior mean $\mu_{\text{best}}$ in noisy settings). Defining standardized improvement $Z = \frac{\mu_*(x_*) - y_{\text{best}}}{\sigma_*(x_*)}$ for $\sigma_*(x_*) > 0$:
  $$\text{EI}(x_*) = (\mu_*(x_*) - y_{\text{best}})\,\Phi(Z) + \sigma_*(x_*)\,\phi(Z)$$
  where $\Phi(Z)$ and $\phi(Z) = \frac{1}{\sqrt{2\pi}} e^{-Z^2/2}$ are the standard normal CDF and PDF. When $\mu_*(x_*) = y_{\text{best}}$ ($Z = 0$), $\Phi(0) = 0.5$ and $\phi(0) = 1/\sqrt{2\pi} \approx 0.39894$, yielding $\text{EI}(x_*) = 0.39894\, \sigma_*(x_*)$ strictly from upward uncertainty!

## 4. Worked Numerical Example: 2-Point GP Posterior & UCB/EI Update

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
5. **Expected Improvement:** $Z = (0.6140 - 0.800) / 0.6159 = -0.3020$. With $\Phi(-0.3020) = 0.3813$ and $\phi(-0.3020) = 0.3809$:
   $$\text{EI}(1.0) = (-0.1860)(0.3813) + (0.6159)(0.3809) = 0.1637$$

## 5. Model Boundaries

Isotropic stationary RBF kernels fail when response surfaces contain sharp phase boundaries, step discontinuities, or non-stationary noise heteroscedasticity.
