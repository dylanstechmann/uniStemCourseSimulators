# QbD Design Space, Multivariate Interactions, and Process Capability ($C_{pk}$)

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory filing, or quality-system release claims.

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

## 4. First-Principles Derivation: Second-Order Response Geometry, Capability Tail Probabilities, and Correlated Variance Propagation

### 4.1 Matrix Response-Surface Geometry and PAR-vs.-Design-Space Divergence

For $p$ coded CPPs $\mathbf{x} \in [-1, +1]^p$, write the general second-order response surface (fitted from a Central Composite or Box–Behnken design) in canonical quadratic matrix form:

$$y(\mathbf{x}) = \beta_0 + \mathbf{b}^T \mathbf{x} + \mathbf{x}^T \mathbf{B}\,\mathbf{x},$$

where $\mathbf{b} = [\beta_1, \dots, \beta_p]^T$ is the linear gradient at the origin and symmetric matrix $\mathbf{B}$ holds pure quadratic terms $B_{ii} = \beta_{ii}$ on its diagonal and half-interaction terms $B_{ij} = B_{ji} = \frac{1}{2}\beta_{ij}$ off the diagonal. Computing the gradient vector $\nabla y(\mathbf{x})$ and constant Hessian matrix $\mathbf{H}$ gives:

$$\nabla y(\mathbf{x}) = \mathbf{b} + 2\,\mathbf{B}\,\mathbf{x}, \qquad \mathbf{H} = \nabla^2 y(\mathbf{x}) = 2\,\mathbf{B}.$$

Setting $\nabla y(\mathbf{x}_s) = \mathbf{0}$ identifies the stationary point $\mathbf{x}_s = -\frac{1}{2}\mathbf{B}^{-1}\mathbf{b}$, whose eigenvalues classify the surface as a true maximum (all $\lambda_i < 0$), minimum (all $\lambda_i > 0$), or saddle ridge (mixed signs). For two CPPs, diagonalizing $\mathbf{B}$ rotates the principal axes of the iso-CQA contour ellipses by angle $\phi$ satisfying:

$$\tan(2\phi) = \frac{\beta_{12}}{\beta_{11} - \beta_{22}}.$$

Whenever $\beta_{12} \neq 0$, the contour ellipses tilt diagonally relative to the coordinate axes! Consequently, testing one-factor-at-a-time along $x_1 = 0$ and $x_2 = 0$ samples only the axis intercepts of the tilted ellipse, missing the steep diagonal descent along $x_1 = x_2$ (when $\text{sign}(\beta_{12}) = \text{sign}(\beta_1) = \text{sign}(\beta_2)$) where the coupled interaction pushes the corner $(+1, +1)$ outside the Design Space while every univariate PAR point remains comfortably inside. Defining a safe rectangular **Normal Operating Range (NOR)** therefore requires inscribing a box strictly inside the curved Design Space manifold, leaving margin for both parameter control tolerances and model prediction uncertainty.

### 4.2 Process Capability Off-Centering Identity and Exact Gaussian Tail Risk

Let $M = (\text{USL} + \text{LSL})/2$ be the specification midpoint and $h = (\text{USL} - \text{LSL})/2$ be the half-width, so $\text{USL} = M + h$ and $\text{LSL} = M - h$. Define the dimensionless off-centering ratio $k_{\text{off}} \equiv |\mu - M| / h \in [0, 1]$ (for $\mu \in [\text{LSL}, \text{USL}]$). Substituting into the definition of $C_{pk}$ proves the exact decomposition linking potential capability $C_p = h / (3\sigma)$ to actual centered capability $C_{pk}$:

$$C_{pk} = \frac{\min(M + h - \mu, \; \mu - M + h)}{3\,\sigma} = \frac{h - |\mu - M|}{3\,\sigma} = C_p\left(1 - k_{\text{off}}\right).$$

Thus, even an ultra-tight process ($C_p = 2.00$) loses half its capability ($C_{pk} = 1.00$) if mean $\mu$ drifts halfway toward a specification limit ($k_{\text{off}} = 0.50$). For an independent stationary normal CQA $Y \sim \mathcal{N}(\mu, \sigma^2)$, the upper and lower tail distances in units of $\sigma$ are exactly $z_u = (\text{USL} - \mu)/\sigma = 3\,C_{pu}$ and $z_l = (\mu - \text{LSL})/\sigma = 3\,C_{pl}$. Integrating both Gaussian tails gives the exact out-of-specification (OOS) batch probability:

$$p_{\text{OOS}} = P(Y > \text{USL}) + P(Y < \text{LSL}) = \Phi(-3\,C_{pu}) + \Phi(-3\,C_{pl}) = 1 - \Phi(3\,C_{pu}) + \Phi(-3\,C_{pl}),$$

where $\Phi$ is the standard normal CDF. For a symmetric centered process ($C_{pu} = C_{pl} = C_{pk}$), $C_{pk} = 1.00$ ($3\sigma$ margin) corresponds to $2\,\Phi(-3) = 2700\text{ ppm}$ ($0.27\%$) OOS risk, whereas $C_{pk} = 1.333$ ($4\sigma$ margin) drops two-sided risk $42\times$ to $2\,\Phi(-4) = 63.3\text{ ppm}$ ($31.7\text{ ppm}$ one-sided).

### 4.3 Correlated CPP Variance Propagation and Gage-Noise Attenuation

Around operating point $\mathbf{x}_0$, linearizing $y(\mathbf{x}) \approx y(\mathbf{x}_0) + \mathbf{g}^T (\mathbf{x} - \mathbf{x}_0)$ where local sensitivity vector $g_i = \left.\frac{\partial y}{\partial x_i}\right|_{\mathbf{x}_0} = \beta_i + 2\beta_{ii} x_{i,0} + \sum_{j \neq i}\beta_{ij} x_{j,0}$ propagates the full input covariance matrix $\boldsymbol{\Sigma}_x$ (with entries $\Sigma_{ij} = \rho_{ij}\sigma_{x_i}\sigma_{x_j}$). Adding independent analytical assay / measurement gage variance $\sigma_{\text{gage}}^2$ gives the total observed CQA variance:

$$\sigma_{y,\text{obs}}^2 = \mathbf{g}^T \boldsymbol{\Sigma}_x\,\mathbf{g} + \sigma_{\text{gage}}^2 = \sum_{i=1}^p g_i^2\,\sigma_{x_i}^2 + 2\sum_{1 \le i < j \le p} \rho_{ij}\,g_i\,g_j\,\sigma_{x_i}\,\sigma_{x_j} + \sigma_{\text{gage}}^2.$$

Two critical engineering insights emerge directly from this quadratic form:
1. **Sign-dependent correlation amplification:** When two CPPs drift together ($\rho_{12} > 0$, e.g., feed pH and conductivity shifting jointly from a stock buffer preparation error) and share the same sensitivity sign ($g_1 g_2 > 0$), the cross-covariance term $+2\rho_{12} g_1 g_2 \sigma_{x_1}\sigma_{x_2}$ **amplifies** output variance above the independent quadrature estimate; conversely, opposite sensitivity signs can partially cancel correlated drift.
2. **Measurement-gage attenuation of observed capability:** Writing true process standard deviation $\sigma_{\text{proc}} = \sqrt{\mathbf{g}^T\boldsymbol{\Sigma}_x\mathbf{g}}$, observed capability shrinks systematically relative to true capability:
   $$C_{pk,\text{obs}} = \frac{C_{pk,\text{true}}}{\sqrt{1 + \left(\sigma_{\text{gage}}/\sigma_{\text{proc}}\right)^2}}.$$
   A noisy assay with $\sigma_{\text{gage}} = 0.50\,\sigma_{\text{proc}}$ depresses observed $C_{pk}$ by $10.6\%$ purely through measurement scatter, underscoring why Gage R&R control is inseparable from process capability evaluation.

## 5. Worked Example: Synthetic Interaction Corner and $C_{pk}$

Suppose monomer purity $y$ [$\%$] follows $y(x_1, x_2) = 97.5 - 0.8 x_1 - 0.9 x_2 - 0.7 x_1 x_2 - 0.4 x_1^2 - 0.3 x_2^2$ with $\text{LSL} = 95.0\%$, $\text{USL} = 100.0\%$:

1. **Univariate PAR checks:** At $(+1, 0)$, $y = 97.5 - 0.8 - 0.4 = 96.3\%$ (passes); at $(0, +1)$, $y = 97.5 - 0.9 - 0.3 = 96.3\%$ (passes).
2. **Corner interaction failure:** At $(+1, +1)$, $y = 97.5 - 0.8 - 0.9 - 0.7 - 0.4 - 0.3 = 94.4\% < 95.0\%$ (fails!).
3. **Process capability and correlated variance check:** With operating mean $\mu = 98.0\%$ and $\sigma = 0.40\%$, $C_p = \frac{5.0}{2.40} = 2.083$, off-centering $k_{\text{off}} = |98.0 - 97.5|/2.5 = 0.20$, and $C_{pk} = 2.083(1 - 0.20) = 1.667 \ge 1.33$. At origin $(0, 0)$ ($\mathbf{g} = (-0.8, -0.9)$), independent $\sigma_{x_1} = \sigma_{x_2} = 0.25$ plus $\sigma_{\text{gage}} = 0.15\%$ gives $\sigma_{y,\text{obs}} = \sqrt{0.0400 + 0.0506 + 0.0225} = 0.336\%$; adding $\rho_{12} = +0.50$ adds $+0.0450$ to variance and inflates $\sigma_{y,\text{obs}}$ to $0.398\%$.

## 6. Quantitative Scaling & Regime Comparison Table

| QbD / Capability Regime | Controlling Parameter / Criterion | Exact Scaling Law | Process Control Implication |
| --- | --- | --- | --- |
| Non-interacting linear RSM | $\beta_{12} = 0$, $\beta_{ii} = 0$ | Rectangular Design Space = PAR box | Univariate screening predicts corners accurately |
| Coupled interactive RSM | $\beta_{12} \neq 0$, $\tan(2\phi) = \frac{\beta_{12}}{\beta_{11}-\beta_{22}}$ | Rotated non-rectangular boundary | Univariate PAR corners fail; inscribed NOR required |
| Centered capable process | $k_{\text{off}} = 0$, $C_{pk} = C_p = 1.333$ | $p_{\text{OOS}} = 2\,\Phi(-4) = 63.3\text{ ppm}$ | $4\sigma$ margin to both specification limits |
| Off-centered capable spread | $C_p \ge 1.67$, $k_{\text{off}} > 0$ | $C_{pk} = C_p(1 - k_{\text{off}})$ | Re-centering mean restores $C_{pk}$ without reducing $\sigma$ |
| Correlated CPP drift | $\rho_{12} g_1 g_2 > 0$ | $\Delta\sigma_y^2 = +2\rho_{12} g_1 g_2 \sigma_{x_1}\sigma_{x_2}$ | Independent quadrature underestimates true OOS tail risk |
| Gage-limited analytical CQA | $\sigma_{\text{gage}}/\sigma_{\text{proc}} \gtrsim 0.5$ | $C_{pk,\text{obs}} = C_{pk,\text{true}}/\sqrt{1 + (\sigma_{\text{gage}}/\sigma_{\text{proc}})^2}$ | False capability alarms unless analytical precision improves |

## 7. Model Breakdown & Process Confounders

Quadratic response surfaces and classical $C_{pk}$ indices break down under four practical confounders:
1. **Non-normal, bounded, and skewed CQA distributions:** Purity near $100\%$ or trace HCP near $0\text{ ppm}$ cannot follow unbounded symmetric Gaussian tails; applying standard $C_{pk}$ to skewed or log-normal impurity data severely distorts OOS probability estimates unless evaluated on a variance-stabilizing transform (e.g., $\ln(\text{HCP})$) or via non-parametric percentile quantiles.
2. **Between-campaign lot drift ($P_{pk}$ vs. $C_{pk}$):** Short-term within-campaign standard deviation $\sigma_{\text{within}}$ (used in $C_{pk}$) ignores raw-material lot switches (media peptones, resin batches, cell-bank age) that shift process mean slowly across months; long-term performance index $P_{pk}$ using total pooled variance $\sigma_{\text{total}}$ often falls far below short-term $C_{pk}$.
3. **Extrapolation outside experimental DOE bounds and model uncertainty:** Second-order polynomials fit local curvature inside $[-1, +1]^p$ but diverge rapidly outside tested corners; rigorous probabilistic design-space bounds must integrate regression parameter covariance ($\text{Var}[\hat{y}(\mathbf{x})]$) rather than treating fitted $\hat{\beta}$ coefficients as exact constants.
4. **Non-operational scope boundaries:** All response-surface models, specification limits, and $C_{pk}$ thresholds are synthetic pedagogical exercises; no regulatory QbD filing dossiers, commercial release acceptance criteria, or clinical quality-system authorizations are supplied.
