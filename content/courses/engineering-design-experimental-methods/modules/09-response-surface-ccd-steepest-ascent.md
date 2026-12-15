# Response Surface Methodology (RSM): Steepest Ascent, Central Composite Designs, and Canonical Optimization

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Sequential Exploration and the Path of Steepest Ascent

Two-level factorials locate active factors and detect curvature, yet industrial optimization requires moving smoothly toward an operating maximum or minimum. **Response Surface Methodology (RSM)** proceeds sequentially in two phases:
1. **Phase I (First-order steepest ascent):** Fit a planar model $\hat{y} = b_0 + \sum_{i=1}^k b_i x_i$ in coded units far from the optimum. Moving along the gradient $\nabla \hat{y} = (b_1, \dots, b_k)^T$ maximizes predicted gain per unit Euclidean step in coded space. Choosing a reference step $\Delta x_m$ on the steepest or base coordinate sets every other factor step proportionally:
   $$\Delta x_i = \frac{b_i}{b_m}\,\Delta x_m, \qquad x_{i,\text{nat}} = x_{i,0} + \Delta x_i\,S_i,$$
   where $S_i$ is the natural half-range scaling factor corresponding to $x_i = 1$. Engineers march along this ray until observed response peaks and begins to drop or curvature becomes dominant.

## 2. Central Composite Designs (CCD) and Rotatability

Near a curved optimum, a full **second-order quadratic model** is required:

$$\hat{y}(\mathbf{x}) = b_0 + \mathbf{x}^T\mathbf{b} + \mathbf{x}^T\mathbf{B}\,\mathbf{x}, \qquad B_{ii} = b_{ii}, \quad B_{ij} = \frac{b_{ij}}{2}\;(i \neq j).$$

A **Central Composite Design (CCD)** builds cleanly on prior Phase I runs without discarding them: it combines $n_F = 2^k$ (or Resolution V $2^{k-p}$) factorial corners at $(\pm 1, \dots, \pm 1)$, $n_C$ center points at $\mathbf{0}$, and $2k$ **axial (star) points** at $(\pm \alpha, 0, \dots, 0), \dots, (0, \dots, \pm \alpha)$. Total runs equal $N = n_F + 2k + n_C$.

Choosing the axial distance $\alpha = n_F^{1/4} = 2^{(k-p)/4}$ makes the CCD **rotatable**—prediction variance $\text{Var}(\hat{y}(\mathbf{x}))$ depends solely on Euclidean radius $\|\mathbf{x}\|$ from the design center, not direction. For $k=2$ ($n_F=4$), $\alpha = 4^{1/4} = \sqrt{2} \approx 1.4142$; for $k=3$ ($n_F=8$), $\alpha = 8^{1/4} \approx 1.6818$; when physical bounds prohibit exceeding $[-1, +1]$, a **face-centered CCD** sets $\alpha = 1.0$ (sacrificing rotatability to stay within box limits).

## 3. Stationary Point and Canonical Eigenvalue Classification

Setting the gradient $\nabla \hat{y} = \mathbf{b} + 2\mathbf{B}\mathbf{x}_s = \mathbf{0}$ yields the **stationary point**:

$$\mathbf{x}_s = -\frac{1}{2}\mathbf{B}^{-1}\mathbf{b}.$$

Shifting coordinates to $\mathbf{w} = \mathbf{x} - \mathbf{x}_s$ and diagonalizing symmetric matrix $\mathbf{B}$ gives eigenvalues $\lambda_1, \dots, \lambda_k$ in canonical form $\hat{y} = \hat{y}_s + \sum_{i=1}^k \lambda_i z_i^2$:
- All $\lambda_i < 0$: $\mathbf{x}_s$ is a strict **maximum** (elliptic peak).
- All $\lambda_i > 0$: $\mathbf{x}_s$ is a strict **minimum** (elliptic bowl).
- Mixed signs ($\lambda_1 > 0, \lambda_2 < 0$): $\mathbf{x}_s$ is a **saddle point** (minimax), guiding movement along the positive-curvature ridge rather than stopping at $\mathbf{x}_s$.

## 4. Worked Example: Synthetic Two-Factor Quadratic Stationary Point and CCD Size

Consider a rotatable $k=2$ CCD ($n_F = 4$, $2k = 4$ star points at $\alpha = \sqrt{2} = 1.4142$, $n_C = 5$ center runs $\implies N = 13$ total runs) fitting synthetic yield $\hat{y} = 82.0 + 4.0 x_1 + 2.0 x_2 - 2.0 x_1^2 - 2.5 x_2^2 + 2.0 x_1 x_2$:

1. **Matrix form:** $\mathbf{b} = \begin{pmatrix}4.0 \\ 2.0\end{pmatrix}$ and $\mathbf{B} = \begin{pmatrix}-2.0 & 1.0 \\ 1.0 & -2.5\end{pmatrix}$, with $\det(\mathbf{B}) = (-2.0)(-2.5) - 1.0^2 = 4.0$.
2. **Stationary point:**
   $$\mathbf{x}_s = -\frac{1}{2} \cdot \frac{1}{4.0}\begin{pmatrix}-2.5 & -1.0 \\ -1.0 & -2.0\end{pmatrix}\begin{pmatrix}4.0 \\ 2.0\end{pmatrix} = -\frac{1}{8}\begin{pmatrix}-12.0 \\ -8.0\end{pmatrix} = \begin{pmatrix}1.50 \\ 1.00\end{pmatrix}.$$
3. **Peak prediction & curvature:** $\text{tr}(\mathbf{B}) = -4.5 < 0$ and $\det(\mathbf{B}) = +4.0 > 0$, confirming both eigenvalues are negative (strict maximum!) with $\hat{y}_s = 82.0 + \frac{1}{2}(4.0 \times 1.50 + 2.0 \times 1.00) = 86.0$.

## 5. Assumptions and Scope Boundaries

Second-order polynomials are local Taylor approximations valid inside the fitted experimental region; extrapolating $\mathbf{x}_s$ outside $\|\mathbf{x}\| \le \alpha$ is unreliable and must be experimentally verified. All optimization models here are synthetic engineering simulations and exclude pharmacological dose-escalation or clinical trial optimization.
