# Monte Carlo Uncertainty Propagation, Nonlinear Bias, and First-Order vs. Second-Order Error Budgets

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. When First-Order Linearization Breaks Down

First-order GUM propagation ($u_c^2 \approx \sum c_i^2 u_i^2$) assumes the measurement model $y = f(\mathbf{x})$ is locally linear across $\mathbf{x} \pm 2\mathbf{u}$. Whenever $f$ exhibits strong curvature—such as quadratic kinetic/resistive power $P = I^2 R$, orifice flow $\dot{m} \propto \sqrt{\Delta p}$, resonant frequency $f_0 \propto 1/\sqrt{LC}$, or hard geometric assembly clearances—nonlinearities produce two distinct errors in a naive linear RSS:
1. **Expectation bias (Jensen's inequality):** Even if input error $\delta x_i$ has zero mean ($E[\delta x_i] = 0$), a second-order Taylor expansion gives a shifted mean response:
   $$E[y] \approx f(\boldsymbol{\mu}) + \frac{1}{2}\sum_{i=1}^{N} \frac{\partial^2 f}{\partial x_i^2}\,u^2(x_i).$$
   For $y = x^2$ with $\mu = 0$ and $u(x) > 0$, the linear sensitivity $c = 2\mu = 0$ falsely predicts $u_c(y) = 0$ and $E[y] = 0$, whereas the true mean is $u^2(x) > 0$!
2. **Second-order variance term:** For independent normal inputs $x_i \sim \mathcal{N}(\mu_i, u_i^2)$, including quadratic curvature adds $\frac{1}{2}\sum_i \left(\frac{\partial^2 f}{\partial x_i^2}\right)^2 u_i^4$ to the output variance $\text{Var}(y)$.

## 2. GUM Supplement 1 Monte Carlo Method (MCM)

When distributions are non-Gaussian (rectangular, triangular, skewed) or $f(\mathbf{x})$ is strongly nonlinear or piecewise, **Monte Carlo propagation** samples $M$ independent random input vectors $\mathbf{x}^{(m)}$ from their assigned probability density functions and evaluates $y^{(m)} = f(\mathbf{x}^{(m)})$ directly without derivatives.

Key numerical precision properties of MCM:
- **Sample mean and standard deviation:** $\bar{y} = \frac{1}{M}\sum y^{(m)}$ estimates $E[y]$ with Monte Carlo standard error $SE(\bar{y}) = s_y / \sqrt{M}$. Reducing Monte Carlo sampling noise by a factor of $10$ requires $100\times$ more draws!
- **Coverage intervals without symmetry:** Sorting $y^{(m)}$ gives exact empirical quantiles (for 95% coverage, the $2.5\text{th}$ and $97.5\text{th}$ percentiles, or the shortest coverage interval for asymmetric distributions).
- **Tolerance-stack comparison:** In mechanical assembly stacks, worst-case limits sum linearly ($T_{WC} = \sum |c_i| t_i$), statistical RSS assumes independent centered components ($T_{RSS} = \sqrt{\sum c_i^2 t_i^2}$), while Monte Carlo captures non-normal uniform/truncated process distributions and skewed mating clearances.

## 3. Sensitivity-Weighted Uncertainty Budgets

To improve an experiment or tolerance budget cost-effectively, engineers rank each source by its fractional variance contribution:

$$w_{\text{var},i} = \frac{c_i^2\,u_i^2}{u_c^2(y)}, \qquad \sum_{i=1}^{N} w_{\text{var},i} = 1.$$

Because variances add in quadrature, cutting a minor contributor that holds $4\%$ of total variance to zero reduces $u_c$ by only $1 - \sqrt{0.96} \approx 2.0\%$, whereas halving a dominant contributor holding $80\%$ of variance cuts $u_c$ by $1 - \sqrt{0.20 + 0.20} \approx 36.8\%$.

## 4. Worked Example: Nonlinear Orifice Squared-Velocity Bias and Variance Budget

Suppose a synthetic flow sensor models dynamic pressure $q = \frac{1}{2}\rho V^2$ at fixed density $\rho = 1.20\text{ kg/m}^3$ and nominal velocity $\mu_V = 10.0\text{ m/s}$ with Gaussian noise $u(V) = 1.00\text{ m/s}$ ($10\%$ relative error):

1. **First-order linear estimate:** $\partial q / \partial V = \rho V = 12.0\text{ Pa}/(\text{m/s})$, giving $q_0 = 60.0\text{ Pa}$ and $u_{\text{lin}}(q) = 12.0 \times 1.00 = 12.00\text{ Pa}$.
2. **Second-order mean bias and variance:** With $\partial^2 q / \partial V^2 = \rho = 1.20\text{ Pa}/(\text{m/s})^2$, the exact normal expectation shifts upward by $\Delta E[q] = \frac{1}{2}(1.20)(1.00)^2 = +0.600\text{ Pa}$ to $60.60\text{ Pa}$. The exact normal variance is $\text{Var}(q) = 12.0^2(1.00)^2 + \frac{1}{2}(1.20)^2(1.00)^4 = 144.0 + 0.720 = 144.72\text{ Pa}^2$, so $u_{\text{exact}}(q) = \sqrt{144.72} = 12.030\text{ Pa}$.
3. **Monte Carlo standard error:** Running $M = 10{,}000$ independent draws estimates $E[q]$ with $SE = 12.030 / \sqrt{10{,}000} = 0.1203\text{ Pa}$ ($0.20\%$ of nominal).

## 5. Assumptions and Scope Boundaries

Monte Carlo propagation assumes accurate input PDFs and independent pseudo-random draws (unless joint copula/covariance sampling is explicitly modeled). Ignoring spatial or temporal drift correlation corrupts MCM intervals just as it corrupts analytical RSS. All examples here are synthetic mechanical/instrumentation tolerance exercises with no clinical or regulatory claims.
