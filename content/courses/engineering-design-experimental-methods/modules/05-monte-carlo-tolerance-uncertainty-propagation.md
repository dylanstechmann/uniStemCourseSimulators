# Monte Carlo Uncertainty Propagation, Nonlinear Bias, and First-Order vs. Second-Order Error Budgets

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. When First-Order Linearization Breaks Down

First-order GUM propagation ($u_c^2 \approx \sum c_i^2 u_i^2$) assumes the measurement or assembly model $y = f(\mathbf{x})$ behaves as a flat tangent hyperplane across $\mathbf{x} \pm 2\mathbf{u}$. Whenever $f$ exhibits substantial curvature—such as quadratic dynamic pressure $q = \frac{1}{2}\rho V^2$, Joule power $P = I^2 R$, orifice flow $\dot{m} \propto \sqrt{\Delta p}$, resonant frequency $f_0 \propto 1/\sqrt{LC}$, or hard geometric assembly stops—nonlinearities introduce two systematic errors into naive linear RSS:

1. **Expectation bias (Jensen's inequality):** Even if input perturbations $\delta x_i$ have strictly zero mean ($E[\delta x_i] = 0$), a second-order Taylor expansion shifts the expected output away from $f(\boldsymbol{\mu})$:
   $$E[y] \approx f(\boldsymbol{\mu}) + \frac{1}{2}\sum_{i=1}^{N} \frac{\partial^2 f}{\partial x_i^2}\,u^2(x_i).$$
   For $y = x^2$ centered at $\mu = 0$ with $u(x) > 0$, the first-order sensitivity $c = 2\mu = 0$ falsely predicts $u_c(y) = 0$ and $E[y] = 0$, whereas the true mean is $u^2(x) > 0$ and the true standard deviation is $\sqrt{2}\,u^2(x)$!
2. **Second-order variance contribution:** For independent normal inputs $x_i \sim \mathcal{N}(\mu_i, u_i^2)$, quadratic curvature and cross-curvature terms strictly increase output variance $\text{Var}(y)$ above the linear RSS estimate.

## 2. GUM Supplement 1 Monte Carlo Method (MCM)

When input probability densities are non-Gaussian (rectangular, triangular, truncated, skewed) or $f(\mathbf{x})$ is strongly nonlinear, implicit, or piecewise, **Monte Carlo propagation (GUM Supplement 1)** draws $M$ random input vectors $\mathbf{x}^{(m)}$ ($m = 1, \dots, M$) from their assigned joint PDF and evaluates $y^{(m)} = f(\mathbf{x}^{(m)})$ directly without computing analytical derivatives:

- **Sample mean and Monte Carlo standard error:** $\bar{y} = \frac{1}{M}\sum_{m=1}^{M} y^{(m)}$ estimates $E[y]$ with sampling standard error $SE(\bar{y}) = s_y / \sqrt{M}$. Because convergence scales as $M^{-1/2}$, cutting Monte Carlo noise by a factor of $10$ requires $100\times$ more trials!
- **Asymmetric coverage intervals:** Sorting the $M$ outputs $y_{(1)} \le \dots \le y_{(M)}$ yields empirical coverage intervals directly—either the equal-tailed $[y_{(\lfloor 0.025 M \rfloor)},\, y_{(\lceil 0.975 M \rceil)}]$ interval or the shortest $95\%$ coverage interval for strongly skewed outputs (such as $\chi^2$-like squared errors).
- **Tolerance-stack comparison:** In mechanical assemblies, worst-case limits sum linearly ($T_{\text{WC}} = \sum |c_i| t_i$), statistical RSS assumes independent centered Gaussian components ($T_{\text{RSS}} = \sqrt{\sum c_i^2 t_i^2}$), while Monte Carlo captures arbitrary non-normal, shifted, or truncated process distributions.

## 3. Sensitivity-Weighted Uncertainty Budgets

To reduce measurement or assembly dispersion cost-effectively, engineers rank each source by its fractional variance share:

$$w_{\text{var},i} = \frac{c_i^2\,u_i^2}{u_c^2(y)}, \qquad \sum_{i=1}^{N} w_{\text{var},i} = 1.$$

Because variances add in quadrature, completely eliminating a minor source holding $4\%$ of total variance reduces $u_c$ by only $1 - \sqrt{0.96} \approx 2.0\%$, whereas halving a dominant contributor holding $80\%$ of variance cuts $u_c$ by $1 - \sqrt{0.20 + 0.80(0.5)^2} = 1 - \sqrt{0.40} \approx 36.8\%$.

## 4. First-Principles Derivation: Second-Order Moments, Tolerance Stacks, and MCM Precision

### 4.1 Multivariate Second-Order Taylor Mean and Normal Variance

Expand $y = f(\boldsymbol{\mu} + \boldsymbol{\delta})$ to second order around nominal $\boldsymbol{\mu}$, denoting gradient $c_i = \partial f / \partial x_i$ and symmetric Hessian $H_{ij} = \partial^2 f / (\partial x_i \partial x_j)$:

$$y \approx f(\boldsymbol{\mu}) + \sum_{i=1}^{N} c_i\,\delta_i + \frac{1}{2}\sum_{i=1}^{N} H_{ii}\,\delta_i^2 + \sum_{i=1}^{N-1}\sum_{j=i+1}^{N} H_{ij}\,\delta_i \delta_j.$$

Assume independent zero-mean normal inputs $\delta_i \sim \mathcal{N}(0, u_i^2)$, which satisfy exact central moments $E[\delta_i] = 0$, $E[\delta_i^2] = u_i^2$, $E[\delta_i^3] = 0$, and $E[\delta_i^4] = 3 u_i^4$. Taking the expectation eliminates all linear and cross terms ($E[\delta_i \delta_j] = 0$ for $i \neq j$), yielding the second-order expectation shift:

$$E[y] = f(\boldsymbol{\mu}) + \frac{1}{2}\sum_{i=1}^{N} H_{ii}\,u_i^2.$$

Subtracting $E[y]$ leaves the centered quadratic fluctuation:

$$y - E[y] = \sum_{i=1}^{N} c_i\,\delta_i + \frac{1}{2}\sum_{i=1}^{N} H_{ii}\left(\delta_i^2 - u_i^2\right) + \sum_{i<j} H_{ij}\,\delta_i \delta_j.$$

Because all three groups are pairwise uncorrelated under symmetry ($E[\delta_i(\delta_i^2 - u_i^2)] = E[\delta_i^3] = 0$), variances add cleanly. Using $\text{Var}(\delta_i^2 - u_i^2) = E[\delta_i^4] - u_i^4 = 3 u_i^4 - u_i^4 = 2 u_i^4$ and $\text{Var}(\delta_i \delta_j) = u_i^2 u_j^2$ gives the exact GUM second-order normal variance formula:

$$\text{Var}(y) = \sum_{i=1}^{N} c_i^2\,u_i^2 + \frac{1}{2}\sum_{i=1}^{N} H_{ii}^2\,u_i^4 + \sum_{i=1}^{N-1}\sum_{j=i+1}^{N} H_{ij}^2\,u_i^2 u_j^2.$$

For a one-dimensional quadratic $y = a x^2$ ($c = 2 a \mu$, $H = 2a$), the dimensionless ratio of quadratic-to-linear variance is $\frac{\frac{1}{2}(2a)^2 u^4}{(2a\mu)^2 u^2} = \frac{1}{2}\left(\frac{u}{\mu}\right)^2$: at $10\%$ relative input uncertainty ($u/\mu = 0.10$), curvature adds $0.5\%$ to variance, whereas at $50\%$ relative uncertainty it adds $12.5\%$ and produces a skewed non-central $\chi^2$ tail that symmetric $\pm 2u_c$ bounds misrepresent.

### 4.2 Worst-Case, RSS, and Mean-Shifted Mechanical Tolerance Stack-Ups

Consider a linear 1D assembly gap $g = g_0 + \sum_{i=1}^{N} c_i\,(x_i - \mu_{0,i})$ where component $i$ carries symmetric bilateral print half-tolerance $\pm t_i$:

1. **Worst-Case (WC) stack-up:** Setting every dimension simultaneously to its worst boundary ($\pm t_i$ aligned with $\text{sgn}(c_i)$) guarantees $100\%$ assembly interchangeability with half-tolerance:
   $$T_{\text{WC}} = \sum_{i=1}^{N} |c_i|\,t_i.$$
2. **Statistical RSS stack-up:** If each component is independently produced from a centered normal process with $t_i = 3\sigma_i$ ($C_p = C_{pk} = 1.00$), then $\sigma_g = \sqrt{\sum c_i^2 (t_i/3)^2}$ and the $3\sigma_g$ statistical assembly half-tolerance is:
   $$T_{\text{RSS}} = 3\sigma_g = \sqrt{\sum_{i=1}^{N} c_i^2\,t_i^2}.$$
   By the Cauchy–Schwarz inequality, $1 \le T_{\text{WC}} / T_{\text{RSS}} \le \sqrt{N}$, achieving the maximum compression $\sqrt{N}$ **only** when all $|c_i| t_i$ are identical; when one tolerance dominates, $T_{\text{WC}} / T_{\text{RSS}} \to 1$.
3. **Non-centered mean-shift penalty (Modified RSS):** Manufacturing processes rarely stay centered at $\mu_0$. If each part experiences an uncompensated mean shift $|\delta\mu_i| = f_i t_i$ (e.g., tool wear or setup bias $f_i \in [0, 0.25]$), the deterministic mean shift sums linearly (or partially) while random scatter sums in quadrature:
   $$T_{\text{shifted}} = \sum_{i=1}^{N} |c_i\,\delta\mu_i| + \sqrt{\sum_{i=1}^{N} c_i^2\,(3\sigma_i)^2}.$$
   Ignoring systematic mean shifts makes pure RSS overly optimistic; engineers frequently apply a Bender/modified inflation factor $T_{\text{MRSS}} = f_{\text{infl}}\,T_{\text{RSS}}$ (commonly $f_{\text{infl}} = 1.5$ for $N \ge 4$) or run full Monte Carlo over shifted capability distributions.

### 4.3 Monte Carlo Quantile Precision, Correlated Sampling, and Variance-Budget Leverage

While the MCM sample mean converges with $SE(\bar{y}) = s_y / \sqrt{M}$, tail coverage endpoints converge more slowly because fewer samples populate the extreme tails. By asymptotic order-statistic theory, the standard error of an empirical $p$-quantile $\hat{q}_p$ drawn from output density $f_Y(y)$ is:

$$SE(\hat{q}_p) = \frac{\sqrt{p(1 - p)}}{f_Y(q_p)\,\sqrt{M}}.$$

For a standard normal output at the $97.5\text{th}$ percentile ($p = 0.975$, $f_Y(1.96) = 0.0584$), $SE(\hat{q}_{0.975}) \approx 2.67\,\sigma / \sqrt{M}$—nearly $2.7\times$ noisier than the mean! Consequently, GUM Supplement 1 recommends $M \ge 10^5\text{–}10^6$ draws (or adaptive convergence checks) for stable two-significant-digit $95\%$ coverage bounds.

When inputs carry known covariance $\boldsymbol{\Sigma}$, correlated normal vectors are generated via the lower-triangular **Cholesky factor** $\mathbf{L}$ ($\mathbf{L}\mathbf{L}^T = \boldsymbol{\Sigma}$): drawing independent standard normals $\mathbf{z}^{(m)} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$ and setting $\mathbf{x}^{(m)} = \boldsymbol{\mu} + \mathbf{L}\mathbf{z}^{(m)}$ reproduces $\text{Cov}(\mathbf{x}) = \mathbf{L}\mathbf{I}\mathbf{L}^T = \boldsymbol{\Sigma}$ identically. Finally, scaling contributor $i$'s standard uncertainty by a factor $\gamma \in [0, 1]$ reduces combined uncertainty by the exact leverage law:

$$\frac{u_c'}{u_c} = \sqrt{1 - w_{\text{var},i}\left(1 - \gamma^2\right)}.$$

## 5. Quantitative Scaling and Regime Comparison

| Propagation Method | Captures Curvature Bias? | Captures Non-Gaussian / Skewed PDFs? | Handles Input Correlation? | Typical Cost | Primary Failure Mode |
| --- | --- | --- | --- | --- | --- |
| First-order GUM RSS | No ($E[y] = f(\boldsymbol{\mu})$) | No (normal/t approximation) | Yes ($\mathbf{c}^T\boldsymbol{\Sigma}\mathbf{c}$) | Closed-form ($O(N^2)$) | Strong curvature or zero nominal slope ($c_i = 0$) |
| Second-order analytical Taylor | Yes ($\frac{1}{2}\sum H_{ii} u_i^2$) | Partial (normal kurtosis assumed) | Complex (4th-moment terms) | Closed-form Hessian | Piecewise/non-smooth limit states; strong skew |
| Worst-Case Tolerance Stack | N/A (boundary extrema) | Distribution-free guarantee | Implicit (all aligned worst) | Linear sum ($O(N)$) | Over-tight, costly tolerances for large $N$ |
| Statistical RSS Stack | No (linearized) | Assumes centered normal $3\sigma$ | Usually omitted | Closed-form ($O(N)$) | Under-predicts rejects under mean shift $\delta\mu_i \neq 0$ |
| GUM Supplement 1 MCM | **Yes** (exact model eval) | **Yes** (arbitrary PDFs/quantiles) | **Yes** (Cholesky / copula) | $10^4\text{–}10^6$ model calls | Slow $M^{-1/2}$ tail noise; wrong input PDFs/correlations |

## 6. Worked Example: Nonlinear Orifice Squared-Velocity Bias and Variance Budget

Suppose a synthetic flow sensor models dynamic pressure $q = \frac{1}{2}\rho V^2$ at fixed density $\rho = 1.20\text{ kg/m}^3$ and nominal velocity $\mu_V = 10.0\text{ m/s}$ with independent Gaussian noise $u(V) = 1.00\text{ m/s}$ ($10\%$ relative error):

1. **First-order linear estimate:** With $\partial q / \partial V = \rho V = 12.0\text{ Pa}/(\text{m/s})$, linear propagation yields nominal $q_0 = \frac{1}{2}(1.20)(10.0)^2 = 60.0\text{ Pa}$ and $u_{\text{lin}}(q) = 12.0 \times 1.00 = 12.00\text{ Pa}$.
2. **Exact second-order mean bias and normal variance:** With $\partial^2 q / \partial V^2 = \rho = 1.20\text{ Pa}/(\text{m/s})^2$, the exact expectation shifts upward by:
   $$\Delta E[q] = \frac{1}{2}(1.20)(1.00)^2 = +0.600\text{ Pa} \implies E[q] = 60.60\text{ Pa}.$$
   The exact normal variance adds $\frac{1}{2}\rho^2 u_V^4$:
   $$\text{Var}(q) = 12.0^2(1.00)^2 + \frac{1}{2}(1.20)^2(1.00)^4 = 144.0 + 0.720 = 144.72\text{ Pa}^2 \implies u_{\text{exact}}(q) = \sqrt{144.72} = 12.030\text{ Pa}.$$
3. **Monte Carlo precision:** Running $M = 10{,}000$ independent draws estimates $E[q]$ with $SE(\bar{q}) = 12.030 / \sqrt{10{,}000} = 0.1203\text{ Pa}$ ($0.20\%$ of nominal), whereas estimating the $97.5\text{th}$ percentile requires roughly $M \approx 100{,}000$ draws to hold quantile sampling error below $0.10\text{ Pa}$.
4. **Variance-budget leverage check:** If density also had an uncorrelated uncertainty contributing $u_q(\rho) = 3.00\text{ Pa}$ alongside $u_q(V) = 12.00\text{ Pa}$, total linear variance would be $144.0 + 9.0 = 153.0\text{ Pa}^2$ ($u_c = 12.369\text{ Pa}$). Density holds only $w_{\text{var},\rho} = 9/153 = 5.88\%$ of variance—eliminating density error completely shrinks $u_c$ by just $3.0\%$, confirming that engineering effort belongs on velocity calibration ($w_{\text{var},V} = 94.12\%$).

## 7. Model Breakdown and Experimental Confounders

1. **Omitted Cross-Input Correlation in MCM:** Drawing independent random inputs when machining tolerances share a single CNC fixture offset or thermal expansion coefficient yields falsely narrow Monte Carlo intervals just as severely as ignoring $r_{ij}$ in analytical RSS.
2. **Tail-Quantile Undersampling:** Stopping Monte Carlo at $M = 1{,}000$ trials produces unstable $95\%$ or $99.7\%$ tolerance-stack defect estimates because only $1\text{–}25$ samples fall outside each tail; always report $SE(\hat{q}_p)$ or verify stability across independent random seeds.
3. **Input PDF Misspecification:** Assuming smooth Gaussian tails for sorted supplier components (which are truncated at inspection gates) or bimodal multi-cavity molded parts distorts extreme assembly interference probabilities regardless of how large $M$ is.
4. **Unmodeled Geometric & Contact Nonlinearities:** In 2D/3D mechanical tolerance stacks (pin-in-hole clearances, angular tilt), worst-case and 1D scalar RSS miss radial vector summation; explicit kinematic models evaluated inside MCM are needed when mating features rotate or self-center.

## 8. Assumptions and Scope Boundaries

Monte Carlo propagation assumes verified input PDFs, faithful forward physics models, and properly modeled dependence structures (Cholesky covariance or copula sampling). Second-order analytical variance formulas assume independent Gaussian inputs and negligible third- and higher-order derivatives. All examples here are original synthetic mechanical and instrumentation tolerance exercises with no clinical, PE-stamping, regulatory, or commercial product-release claims.
