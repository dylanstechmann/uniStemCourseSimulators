# Response Surface Methodology (RSM): Steepest Ascent, Central Composite Designs, and Canonical Optimization

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Sequential Exploration and the Path of Steepest Ascent

Two-level factorials identify active main effects, quantify interactions, and flag curvature via center points, yet engineering process optimization requires navigating smoothly from an initial operating point to a true response peak or trough. **Response Surface Methodology (RSM)** executes this search sequentially in two phases:

1. **Phase I (First-order path of steepest ascent):** Far from an optimum, fit a local planar model $\hat{y} = b_0 + \sum_{i=1}^{k} b_i x_i$ in coded units ($x_i \in [-1, +1]$). Moving along the coded gradient $\nabla\hat{y} = (b_1, \dots, b_k)^T$ maximizes predicted response gain per unit Euclidean step in coded space. Fixing a base step $\Delta x_m$ on one reference coordinate (typically the largest-slope factor) determines every other coordinate step proportionally:
   $$\Delta x_i = \frac{b_i}{b_m}\,\Delta x_m, \qquad x_{i,\text{nat}} = x_{i,0} + \Delta x_i\,S_i,$$
   where $S_i$ is the natural half-range scaling unit corresponding to $x_i = +1$. Engineers execute single confirmatory runs along this ray until observed response peaks and turns downward—indicating entry into the curved optimum neighborhood.

## 2. Central Composite Designs (CCD) and Rotatability

Near a curved optimum (confirmed by significant center-point curvature $SS_{\text{curv}}$), a full **second-order quadratic response surface** is required:

$$\hat{y}(\mathbf{x}) = b_0 + \mathbf{x}^T\mathbf{b} + \mathbf{x}^T\mathbf{B}\,\mathbf{x}, \qquad B_{ii} = b_{ii}, \quad B_{ij} = \frac{b_{ij}}{2}\;(i \neq j).$$

A **Central Composite Design (CCD)** reuses Phase I runs sequentially without waste: it combines $n_F = 2^k$ (or Resolution V $2^{k-p}$) factorial corner points at $(\pm 1, \dots, \pm 1)$, $n_C$ center points at $\mathbf{0}$, and $2k$ **axial (star) points** at $(\pm \alpha, 0, \dots, 0), \dots, (0, \dots, \pm \alpha)$, totaling $N = n_F + 2k + n_C$ runs.

Choosing axial distance $\alpha = n_F^{1/4} = 2^{(k-p)/4}$ makes the CCD **rotatable**: prediction variance $\text{Var}(\hat{y}(\mathbf{x}))$ depends strictly on Euclidean radius $\|\mathbf{x}\|_2$ from the design center, independent of direction. For $k = 2$ ($n_F = 4$), $\alpha = 4^{1/4} = \sqrt{2} \approx 1.4142$; for $k = 3$ ($n_F = 8$), $\alpha = 8^{1/4} \approx 1.6818$; when physical hardware limits forbid operating outside $[-1, +1]^k$, a **face-centered CCD (CCF)** sets $\alpha = 1.0$, sacrificing strict rotatability to keep every run inside the safe box.

## 3. Stationary Point and Canonical Eigenvalue Classification

Setting the gradient $\nabla\hat{y}(\mathbf{x}) = \mathbf{b} + 2\mathbf{B}\mathbf{x}_s = \mathbf{0}$ locates the **stationary point**:

$$\mathbf{x}_s = -\frac{1}{2}\mathbf{B}^{-1}\mathbf{b}, \qquad \hat{y}_s = b_0 + \frac{1}{2}\mathbf{x}_s^T\mathbf{b}.$$

Translating coordinates to $\mathbf{x} - \mathbf{x}_s$ and orthogonally diagonalizing symmetric matrix $\mathbf{B} = \mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T$ produces the **canonical form** $\hat{y} = \hat{y}_s + \sum_{i=1}^{k} \lambda_i w_i^2$, where the eigenvalues $\lambda_1, \dots, \lambda_k$ of $\mathbf{B}$ classify local geometry:

- All $\lambda_i < 0$: $\mathbf{x}_s$ is a strict **maximum** (elliptic peak).
- All $\lambda_i > 0$: $\mathbf{x}_s$ is a strict **minimum** (elliptic bowl).
- Mixed signs ($\lambda_1 > 0, \lambda_2 < 0$): $\mathbf{x}_s$ is a **saddle point** (minimax), directing optimization outward along the eigenvector of $\lambda_{\max} > 0$ rather than stopping at $\mathbf{x}_s$.
- One eigenvalue near zero ($\lambda_i \approx 0$): a **stationary or rising ridge**, revealing a continuous valley of near-optimal operating settings that engineers can exploit to minimize cost or maximize robustness.

## 4. First-Principles Derivation: Steepest Ascent, Rotatability $\alpha = n_F^{1/4}$, and Ridge Analysis

### 4.1 Constrained Optimization Proof of Steepest Ascent and Scale Non-Invariance

Suppose we seek the coded step $\Delta\mathbf{x} \in \mathbb{R}^k$ maximizing linearized response gain $\Delta\hat{y} = \mathbf{b}^T\Delta\mathbf{x}$ subject to fixed Euclidean step length $\|\Delta\mathbf{x}\|_2^2 = \rho^2$. Forming the Lagrangian:

$$\mathcal{L}(\Delta\mathbf{x}, \lambda) = \mathbf{b}^T\Delta\mathbf{x} - \lambda\!\left(\Delta\mathbf{x}^T\Delta\mathbf{x} - \rho^2\right)$$

and setting $\nabla_{\Delta\mathbf{x}}\mathcal{L} = \mathbf{b} - 2\lambda\,\Delta\mathbf{x} = \mathbf{0}$ yields $\Delta\mathbf{x}^* = \frac{1}{2\lambda}\mathbf{b}$. Enforcing $\|\Delta\mathbf{x}^*\|_2 = \rho$ with $\lambda > 0$ (for ascent) gives:

$$\Delta\mathbf{x}^* = \rho\,\frac{\mathbf{b}}{\|\mathbf{b}\|_2} \implies \frac{\Delta x_i^*}{\Delta x_m^*} = \frac{b_i}{b_m}.$$

Crucially, check what happens when natural units $z_i = z_{i,0} + S_i x_i$ are rescaled! The natural gradient is $g_i = \partial\hat{y}/\partial z_i = b_i / S_i$, so $b_i = S_i g_i$. Thus the natural step vector scales as $\Delta z_i^* = S_i \Delta x_i^* \propto S_i^2 g_i$: doubling the chosen coding half-range $S_1$ quadruple-weights factor $1$'s natural step relative to factor $2$! Because steepest ascent is **not invariant to natural-unit scaling**, engineers must choose factor spans $S_i$ reflecting physically comparable perturbation ranges before running Phase I.

### 4.2 Exact Derivation of the CCD Rotatability Criterion $\alpha = n_F^{1/4}$

For a second-order model in $k$ factors with regressor vector $\mathbf{f}(\mathbf{x}) = (1,\, x_1, \dots, x_k,\, x_1^2, \dots, x_k^2,\, x_1 x_2, \dots)^T$, prediction variance at point $\mathbf{x}$ is $\text{Var}(\hat{y}(\mathbf{x})) = \sigma^2\,\mathbf{f}(\mathbf{x})^T (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{f}(\mathbf{x})$. By symmetry of the CCD corners $(\pm 1, \dots, \pm 1)$, axial points $(\pm\alpha, 0, \dots)$, and center points $\mathbf{0}$, every odd design moment vanishes ($\sum_u x_{iu} = \sum_u x_{iu}^3 = \sum_u x_{iu} x_{ju} = 0$), leaving three nonzero even moment sums:

$$S_2 = \sum_{u=1}^{N} x_{iu}^2 = n_F + 2\alpha^2, \qquad S_4 = \sum_{u=1}^{N} x_{iu}^4 = n_F + 2\alpha^4, \qquad S_{22} = \sum_{u=1}^{N} x_{iu}^2 x_{ju}^2 = n_F \quad (i \neq j).$$

For the quadratic form $\mathbf{f}(\mathbf{x})^T(\mathbf{X}^T\mathbf{X})^{-1}\mathbf{f}(\mathbf{x})$ to depend solely on the rotationally invariant squared radius $r^2 = \sum_{i=1}^{k} x_i^2$, the fourth-order cross-term $(x_i x_j)^2$ weight and pure-quadratic $x_i^4$ weight must combine strictly into $(\sum x_i^2)^2 = \sum x_i^4 + 2\sum_{i<j} x_i^2 x_j^2$. Box and Hunter proved that this spherical isotropy holds if and only if the fourth-moment ratio satisfies $S_4 = 3\,S_{22}$:

$$n_F + 2\alpha^4 = 3\,n_F \implies 2\alpha^4 = 2\,n_F \implies \alpha = n_F^{1/4}.$$

For a full-factorial core ($n_F = 2^k$), $\alpha = 2^{k/4}$; for a half-fraction Resolution V core ($k = 5, n_F = 16$), $\alpha = 16^{1/4} = 2.000$ exactly! Notice also that $n_C$ does not affect $\alpha$, yet choosing $n_C \ge 3\text{–}5$ stabilizes center prediction variance ("uniform precision") and guards against singular $(\mathbf{X}^T\mathbf{X})$ when $\alpha = \sqrt{k}$.

### 4.3 Canonical Diagonalization and Constrained Ridge Analysis

Substituting $\mathbf{x} = \mathbf{x}_s + \mathbf{u}$ into $\hat{y}(\mathbf{x}) = b_0 + \mathbf{x}^T\mathbf{b} + \mathbf{x}^T\mathbf{B}\mathbf{x}$ and using $\mathbf{b} + 2\mathbf{B}\mathbf{x}_s = \mathbf{0}$ cancels the linear term cleanly:

$$\hat{y}(\mathbf{x}_s + \mathbf{u}) = \underbrace{b_0 + \mathbf{x}_s^T\mathbf{b} + \mathbf{x}_s^T\mathbf{B}\mathbf{x}_s}_{\hat{y}_s = b_0 + \frac{1}{2}\mathbf{x}_s^T\mathbf{b}} + \mathbf{u}^T\mathbf{B}\mathbf{u}.$$

Because $\mathbf{B}$ is real symmetric, its eigenvectors form an orthogonal matrix $\mathbf{Q}$ ($\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$) with $\mathbf{Q}^T\mathbf{B}\mathbf{Q} = \text{diag}(\lambda_1, \dots, \lambda_k)$. Setting $\mathbf{w} = \mathbf{Q}^T\mathbf{u}$ decouples the quadratic surface into $\hat{y} = \hat{y}_s + \sum_{i=1}^{k}\lambda_i w_i^2$. For $k = 2$, eigenvalues follow immediately from trace and determinant: $\lambda_{\max,\min} = \frac{1}{2}\!\left[\text{tr}(\mathbf{B}) \pm \sqrt{\text{tr}(\mathbf{B})^2 - 4\det(\mathbf{B})}\right]$.

When $\mathbf{x}_s$ is a saddle point or falls **outside the experimental radius** ($\|\mathbf{x}_s\|_2 > \alpha$), unconstrained extrapolation is unsafe. **Ridge analysis** finds the global maximum (or minimum) of $\hat{y}(\mathbf{x})$ strictly on spheres of radius $\|\mathbf{x}\|_2 = R \le \alpha$ by solving the stationary condition of $\mathcal{L}(\mathbf{x}, \mu) = b_0 + \mathbf{x}^T\mathbf{b} + \mathbf{x}^T\mathbf{B}\mathbf{x} - \mu(\mathbf{x}^T\mathbf{x} - R^2)$:

$$(\mathbf{B} - \mu\,\mathbf{I})\,\mathbf{x}(\mu) = -\frac{1}{2}\mathbf{b}.$$

Sweeping the scalar multiplier $\mu > \lambda_{\max}$ traces the exact **maximum-response ridge** outward from the origin ($\mu \to +\infty \implies R \to 0$) to the design boundary $R = \alpha$ without ever extrapolating beyond tested data; sweeping $\mu < \lambda_{\min}$ traces the minimum-response ridge.

## 5. Quantitative Scaling and Regime Comparison

| Second-Order Design | Runs ($k=2$) | Runs ($k=3$) | Runs ($k=4$) | Factor Levels | Rotatable? | Sequential Reuse of $2^k$? | Operating Envelope Notes |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| Full $3^k$ Factorial ($n_C = 1$) | $9$ | $27$ | $81$ | $3$ | No | No (different spacing) | Exponential run explosion for $k \ge 3$ |
| Rotatable CCD (CCC, $n_C = 5$) | $13$ | $19$ | $29$ | $5$ ($\pm\alpha,\pm 1,0$) | **Yes** ($\alpha = n_F^{1/4}$) | **Yes** (adds $2k$ star runs) | Star points exceed $[-1, +1]$ box |
| Face-Centered CCD (CCF, $n_C = 5$) | $13$ | $19$ | $29$ | $3$ ($\pm 1, 0$) | No ($\alpha = 1$) | **Yes** | Stays strictly inside hardware box limits |
| Inscribed CCD (CCI, $n_C = 5$) | $13$ | $19$ | $29$ | $5$ (scaled inside $\pm 1$) | **Yes** (rescaled) | No (corners shrunk to $\pm 1/\alpha$) | Rotatable inside strict box bounds |
| Box–Behnken (BBD, $n_C = 3$) | N/A ($k \ge 3$) | $15$ | $27$ | $3$ ($\pm 1, 0$) | Near-rotatable ($k=4$ exact) | No | Avoids all extreme corners $(\pm 1, \dots, \pm 1)$ |

## 6. Worked Example: Synthetic Two-Factor Quadratic Stationary Point and CCD Size

Consider a rotatable $k = 2$ CCD ($n_F = 4$ corners, $2k = 4$ axial star points at $\alpha = 4^{1/4} = \sqrt{2} = 1.4142$, and $n_C = 5$ center runs $\implies N = 13$ total runs) fitting synthetic process yield $\hat{y} = 82.0 + 4.0 x_1 + 2.0 x_2 - 2.0 x_1^2 - 2.5 x_2^2 + 2.0 x_1 x_2$:

1. **Matrix form:** Notice $B_{12} = b_{12}/2 = 2.0/2 = 1.0$, giving:
   $$\mathbf{b} = \begin{pmatrix}4.0 \\ 2.0\end{pmatrix}, \qquad \mathbf{B} = \begin{pmatrix}-2.0 & 1.0 \\ 1.0 & -2.5\end{pmatrix}, \qquad \det(\mathbf{B}) = (-2.0)(-2.5) - 1.0^2 = +4.0.$$
2. **Stationary point:**
   $$\mathbf{x}_s = -\frac{1}{2}\cdot\frac{1}{4.0}\begin{pmatrix}-2.5 & -1.0 \\ -1.0 & -2.0\end{pmatrix}\begin{pmatrix}4.0 \\ 2.0\end{pmatrix} = -\frac{1}{8}\begin{pmatrix}-12.0 \\ -8.0\end{pmatrix} = \begin{pmatrix}1.50 \\ 1.00\end{pmatrix}.$$
3. **Peak prediction & canonical eigenvalues:** Since $\text{tr}(\mathbf{B}) = -4.5 < 0$ and $\det(\mathbf{B}) = +4.0 > 0$, both eigenvalues are strictly negative:
   $$\lambda_{1,2} = \frac{-4.5 \pm \sqrt{(-4.5)^2 - 4(4.0)}}{2} = \frac{-4.5 \pm \sqrt{4.25}}{2} = \{-1.219,\; -3.281\},$$
   confirming a strict elliptic maximum with $\hat{y}_s = 82.0 + \frac{1}{2}(4.0 \times 1.50 + 2.0 \times 1.00) = 86.0$.
4. **Extrapolation & radius audit:** Computing the Euclidean distance of the predicted peak from the CCD center gives $\|\mathbf{x}_s\|_2 = \sqrt{1.50^2 + 1.00^2} = \sqrt{3.25} = 1.803 > \alpha = 1.4142$! Because $\mathbf{x}_s$ sits outside the fitted star sphere, engineers must run ridge analysis at $R \le 1.414$ and execute physical confirmation runs near $(1.50, 1.00)$ before trusting $\hat{y}_s = 86.0$.

## 7. Model Breakdown and Experimental Confounders

1. **Extrapolation Beyond $\|\mathbf{x}\|_2 \le \alpha$:** Second-order polynomials diverge quadratically outside the tested design sphere; predicting a maximum at $\|\mathbf{x}_s\|_2 = 3.0$ from an $\alpha = 1.414$ CCD frequently fails catastrophically on confirmation runs due to higher-order cliffs or saturation.
2. **Forgetting the Factor of $1/2$ in Off-Diagonal $B_{ij}$:** Writing $B_{12} = b_{12}$ instead of $b_{12}/2$ doubles cross-curvature in $\mathbf{x}^T\mathbf{B}\mathbf{x}$, distorting both $\mathbf{x}_s$ and the sign of $\det(\mathbf{B})$ (potentially misclassifying an elliptic peak as a saddle point!).
3. **Phase I–to–Phase II Block Shift:** Because star points are often run days after Phase I corners, unmodeled time drift enters pure quadratic estimates $b_{ii}$ unless orthogonal CCD blocking ($\alpha_{\text{orth}}$) is applied and a block indicator term is included in the regression.
4. **Inadequate Lack-of-Fit Checking:** A high $R^2$ does not validate a quadratic surface if $F_{\text{LOF}} = MS_{\text{LOF}} / MS_{PE}$ is significant—skewed physical phenomena (such as Arrhenius kinetics or saturation asymptotes) often require response transformation ($\ln y$ or Box–Cox) or narrower experimental step windows.

## 8. Assumptions and Scope Boundaries

Second-order RSM polynomials are local Taylor approximations valid inside the tested experimental radius $\|\mathbf{x}\|_2 \le \alpha$ under independent, homoscedastic normal errors. Predicted optima and ridge paths require physical confirmation runs prior to process freeze. All optimization models here are original synthetic engineering simulations and exclude pharmacological dose-escalation, clinical trial adaptive designs, PE certification, or commercial process release claims.
