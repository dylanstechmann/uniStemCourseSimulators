# QbD Design Space, Multivariate Interactions, and Process Capability ($C_{pk}$)

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory filing, or quality-system release claims.

## 1. Response Surface Models and Coupled Design Space Boundaries

Quality by Design (QbD) maps Critical Process Parameters (CPPs, coded in $[-1, +1]$ as $x_1, x_2$) onto Critical Quality Attributes (CQAs) $y$ through designed multivariate experiments fitted by second-order response surface polynomials:

$$y(x_1, x_2) = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_{12} x_1 x_2 + \beta_{11} x_1^2 + \beta_{22} x_2^2.$$

A common error is defining a hypercube of independent univariate **Proven Acceptable Ranges (PARs)**—varying one parameter at a time while holding others at center—and assuming every corner inside that box passes CQA specifications. Whenever the cross-interaction $\beta_{12}$ or quadratic curvature $\beta_{ii}$ is nonzero, extreme corners such as $(+1, +1)$ can breach specification limits even though $(+1, 0)$ and $(0, +1)$ both pass. The true **Design Space** is the coupled multidimensional region $\{\mathbf{x} : \text{LSL} \le y(\mathbf{x}) \le \text{USL}\}$, which is non-rectangular under interaction.

## 2. Process Capability Indices ($C_p$ and $C_{pk}$)

For a stationary normal output distribution with mean $\mu$ and standard deviation $\sigma$ bounded by Lower and Upper Specification Limits ($\text{LSL}, \text{USL}$), potential capability $C_p$ compares specification width to $6\sigma$ spread, whereas actual centered capability $C_{pk}$ penalizes off-center drift toward the tighter limit:

$$C_p = \frac{\text{USL} - \text{LSL}}{6\,\sigma}, \qquad C_{pk} = \min\left(\frac{\text{USL} - \mu}{3\,\sigma}, \; \frac{\mu - \text{LSL}}{3\,\sigma}\right).$$

For one-sided limits (such as an upper HCP ceiling $\text{USL}$), only $C_{pu} = (\text{USL} - \mu)/(3\sigma)$ applies. A standard engineering screening benchmark requires $C_{pk} \ge 1.33$ ($4\sigma$ margin to the nearest bound).

## 3. Linearized Variance Propagation

When independent input parameters fluctuate with small standard deviations $\sigma_{x_i}$ around operating point $\mathbf{x}_0$, first-order Taylor propagation estimates CQA output standard deviation $\sigma_y$:

$$\sigma_y^2 \approx \sum_{i} \left(\frac{\partial y}{\partial x_i}\right)^2 \sigma_{x_i}^2.$$

## 4. Worked Example: Synthetic Interaction Corner and $C_{pk}$

Suppose monomer purity $y$ [$\%$] follows $y(x_1, x_2) = 97.5 - 0.8 x_1 - 0.9 x_2 - 0.7 x_1 x_2 - 0.4 x_1^2 - 0.3 x_2^2$ with $\text{LSL} = 95.0\%$, $\text{USL} = 100.0\%$:

1. **Univariate PAR checks:** At $(+1, 0)$, $y = 97.5 - 0.8 - 0.4 = 96.3\%$ (passes); at $(0, +1)$, $y = 97.5 - 0.9 - 0.3 = 96.3\%$ (passes).
2. **Corner interaction failure:** At $(+1, +1)$, $y = 97.5 - 0.8 - 0.9 - 0.7 - 0.4 - 0.3 = 94.4\% < 95.0\%$ (fails!).
3. **Process capability:** With operating mean $\mu = 98.0\%$ and $\sigma = 0.40\%$, $C_p = \frac{5.0}{2.40} = 2.083$, while $C_{pk} = \min\left(\frac{2.0}{1.20}, \frac{3.0}{1.20}\right) = 1.667 \ge 1.33$.

## 5. Model Assumptions and Scope Boundaries

Capability indices assume statistical stability (no unmodeled lot drift), normality, and negligible measurement-gage variance relative to process $\sigma$; quadratic polynomials apply locally inside the experimental region only. All data and thresholds are synthetic teaching abstractions.
