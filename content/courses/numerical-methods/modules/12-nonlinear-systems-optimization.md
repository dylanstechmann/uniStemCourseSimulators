# Nonlinear Systems and Numerical Optimization: Multivariate Newton, Steepest Descent, and BFGS

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Multivariate Newton–Raphson for Nonlinear Systems

Solving a smooth vector system $F(x) = 0$ where $F: \mathbb{R}^n \to \mathbb{R}^n$ linearizes $F(x_k + \Delta x) \approx F(x_k) + J(x_k)\Delta x$, where $J_{ij}(x) = \partial F_i / \partial x_j$ is the Jacobian matrix. Instead of explicitly inverting $J(x_k)$, each iteration factors and solves the linear system:

$$J(x_k)\,\Delta x_k = -F(x_k), \qquad x_{k+1} = x_k + \alpha_k \Delta x_k.$$

When $J(x^*)$ is nonsingular and Lipschitz continuous near $x^*$, full steps ($\alpha_k = 1$) converge **quadratically**: $\|x_{k+1} - x^*\|_2 \le C \|x_k - x^*\|_2^2$. Globalizing Newton via **Armijo backtracking line search** shrinks $\alpha_k \in \{1, \frac{1}{2}, \frac{1}{4}, \dots\}$ until the merit function $\phi(x) = \frac{1}{2}\|F(x)\|_2^2$ satisfies sufficient decrease $\phi(x_k + \alpha_k \Delta x_k) \le \phi(x_k) + c_1 \alpha_k \nabla \phi(x_k)^T \Delta x_k$ with $c_1 \in (0, 1)$ (typically $10^{-4}$).

## 2. Unconstrained Optimization: Steepest Descent Conditioning vs. Newton

Minimizing a smooth scalar objective $f: \mathbb{R}^n \to \mathbb{R}$ seeks stationary points $\nabla f(x^*) = 0$ with positive semidefinite Hessian $H(x^*) = \nabla^2 f(x^*) \succeq 0$. **Steepest descent** steps along $p_k = -\nabla f(x_k)$. On a strongly convex quadratic $f(x) = \frac{1}{2} x^T Q x - b^T x$ with $Q \succ 0$ and condition number $\kappa = \lambda_{\max}(Q)/\lambda_{\min}(Q)$, exact line search obeys the Kantorovich contraction bound:

$$f(x_{k+1}) - f(x^*) \le \left(\frac{\kappa - 1}{\kappa + 1}\right)^2 \big(f(x_k) - f(x^*)\big).$$

When $\kappa \gg 1$ (narrow elongated valleys), $\left(\frac{\kappa - 1}{\kappa + 1}\right)^2 \approx 1 - \frac{4}{\kappa}$, causing slow orthogonal zig-zagging. **Damped Newton optimization** solves $H(x_k) p_k = -\nabla f(x_k)$ (adding a Levenberg–Marquardt shift $\mu I$ if $H$ is indefinite), eliminating coordinate-scale ill-conditioning at $O(n^3)$ Hessian-factorization cost.

## 3. Quasi-Newton Broyden / BFGS and Gauss–Newton Nonlinear Least Squares

To obtain superlinear convergence without $O(n^2)$ exact Hessian evaluations or $O(n^3)$ factorizations, quasi-Newton methods satisfy the **secant equation** $B_{k+1} s_k = y_k$ using step $s_k = x_{k+1} - x_k$ and gradient (or residual) change $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$. For nonlinear systems $F(x) = 0$, **Broyden's rank-1 update** sets $B_{k+1} = B_k + \frac{(y_k - B_k s_k) s_k^T}{s_k^T s_k}$. For unconstrained minimization, **BFGS** preserves symmetry and positive definiteness via a minimal rank-2 update:

$$B_{k+1} = B_k - \frac{B_k s_k s_k^T B_k}{s_k^T B_k s_k} + \frac{y_k y_k^T}{y_k^T s_k}.$$

Positive definiteness ($B_{k+1} \succ 0$) is preserved whenever the **curvature condition** $y_k^T s_k > 0$ holds (enforced by Wolfe line search). Limited-memory L-BFGS stores only the last $m \sim 10$ pairs $(s_j, y_j)$ for $O(mn)$ memory and work.

For nonlinear least squares $\min_x \frac{1}{2}\|r(x)\|_2^2$ with residual Jacobian $J_r$, the exact Hessian is $J_r^T J_r + \sum_i r_i \nabla^2 r_i$. Dropping the second-order residual sum gives **Gauss–Newton** $(J_r^T J_r)\Delta x = -J_r^T r$, or **Levenberg–Marquardt** $(J_r^T J_r + \lambda I)\Delta x = -J_r^T r$ when $J_r$ is rank-deficient or residuals are large.

## 4. First-Principles Derivation

### A. Multivariable Newton–Raphson Quadratic Norm Contraction Proof

Let $F \in C^1(\mathbb{R}^n, \mathbb{R}^n)$ satisfy $F(x^*) = 0$, assume $J(x^*)$ is nonsingular with $\|J(x^*)^{-1}\|_2 \le \beta$, and assume $J$ is Lipschitz continuous in a ball $B_\delta(x^*)$: $\|J(u) - J(v)\|_2 \le L \|u - v\|_2$. By the Fundamental Theorem of Calculus along the segment $x^* + t e_k$ ($e_k = x_k - x^*$, $t \in [0, 1]$):

$$F(x_k) - F(x^*) = \int_0^1 J(x^* + t e_k)\,e_k\,dt.$$

Subtracting $J(x_k) e_k = \int_0^1 J(x_k)\,e_k\,dt$ from both sides and substituting $F(x^*) = 0$ gives the exact vector Newton error identity:

$$e_{k+1} = x_{k+1} - x^* = e_k - J(x_k)^{-1} F(x_k) = J(x_k)^{-1} \int_0^1 \big(J(x_k) - J(x^* + t e_k)\big)\,e_k\,dt.$$

Taking Euclidean norms and applying the Lipschitz bound $\|J(x_k) - J(x^* + t e_k)\|_2 \le L(1 - t)\|e_k\|_2$ yields:

$$\|e_{k+1}\|_2 \le \|J(x_k)^{-1}\|_2 \int_0^1 L(1 - t)\|e_k\|_2^2\,dt = \frac{L}{2}\,\|J(x_k)^{-1}\|_2\,\|e_k\|_2^2.$$

By the Banach perturbation lemma, whenever $\|J(x^*)^{-1}\|_2 \|J(x_k) - J(x^*)\|_2 \le \beta L \|e_k\|_2 \le \frac{1}{2}$, we have $\|J(x_k)^{-1}\|_2 \le 2\beta$, proving local **quadratic convergence**:

$$\|e_{k+1}\|_2 \le (\beta L)\,\|e_k\|_2^2,$$

provided the initial guess satisfies $\beta L \|e_0\|_2 < \frac{1}{2}$. Notice that $p_k = -J(x_k)^{-1} F(x_k)$ is automatically a descent direction for the merit function $\phi(x) = \frac{1}{2}\|F(x)\|_2^2$, because $\nabla \phi(x_k)^T p_k = (J_k^T F_k)^T (-J_k^{-1} F_k) = -\|F(x_k)\|_2^2 = -2\phi(x_k) < 0$.

### B. Steepest-Descent Zigzagging Rate $\left(\frac{\kappa - 1}{\kappa + 1}\right)^2$ via Kantorovich Inequality

Consider minimizing $f(x) = \frac{1}{2} x^T Q x - b^T x$ ($Q \succ 0$) with gradient $g_k = Q x_k - b = Q e_k$ and energy error $E(x_k) = f(x_k) - f(x^*) = \frac{1}{2} e_k^T Q e_k = \frac{1}{2} g_k^T Q^{-1} g_k$. Along $x_{k+1} = x_k - \alpha_k g_k$, minimizing the quadratic in $\alpha_k$ yields the exact line-search step $\alpha_k = \frac{g_k^T g_k}{g_k^T Q g_k}$ (forcing consecutive gradients to be orthogonal: $g_{k+1}^T g_k = 0$, hence the zig-zag geometry). Substituting $\alpha_k$ into $E(x_{k+1})$ gives:

$$E(x_{k+1}) = E(x_k) - \frac{1}{2}\frac{(g_k^T g_k)^2}{g_k^T Q g_k} = \left(1 - \frac{(g_k^T g_k)^2}{(g_k^T Q g_k)(g_k^T Q^{-1} g_k)}\right) E(x_k).$$

To bound the Rayleigh product $(g_k^T Q g_k)(g_k^T Q^{-1} g_k)/(g_k^T g_k)^2$, expand $g_k$ in orthonormal eigenvectors of $Q$ with weights $w_i \ge 0$, $\sum w_i = 1$, and eigenvalues $\lambda_{\min} \le \lambda_i \le \lambda_{\max}$. Since $\lambda \mapsto \lambda^{-1}$ is convex on $[\lambda_{\min}, \lambda_{\max}]$, it lies below the secant chord joining its endpoints: $\lambda_i^{-1} \le \frac{\lambda_{\max} + \lambda_{\min} - \lambda_i}{\lambda_{\max}\lambda_{\min}}$. Multiplying by $w_i$, summing over $i$ (setting $\bar{\lambda} = \sum w_i \lambda_i$), and applying AM–GM yields the **Kantorovich inequality**:

$$\left(\sum_i w_i \lambda_i\right)\!\left(\sum_i w_i \lambda_i^{-1}\right) \le \frac{\bar{\lambda}(\lambda_{\max} + \lambda_{\min} - \bar{\lambda})}{\lambda_{\max}\lambda_{\min}} \le \frac{(\lambda_{\max} + \lambda_{\min})^2}{4\,\lambda_{\max}\lambda_{\min}} = \frac{(\kappa + 1)^2}{4\kappa}.$$

Inverting this bound and subtracting from $1$ proves the sharp steepest-descent contraction law:

$$\frac{f(x_{k+1}) - f(x^*)}{f(x_k) - f(x^*)} \le 1 - \frac{4\kappa}{(\kappa + 1)^2} = \left(\frac{\kappa - 1}{\kappa + 1}\right)^2.$$

### C. BFGS Curvature Condition ($s_k^T y_k > 0$) and Armijo–Wolfe Step Interval

**SPD preservation in BFGS:** Assume $B_k \succ 0$ and $s_k^T y_k > 0$. First verify the secant equation directly:

$$B_{k+1} s_k = B_k s_k - \frac{B_k s_k (s_k^T B_k s_k)}{s_k^T B_k s_k} + \frac{y_k (y_k^T s_k)}{y_k^T s_k} = y_k.$$

Next take any nonzero vector $v \in \mathbb{R}^n$ and evaluate the quadratic form $v^T B_{k+1} v$:

$$v^T B_{k+1} v = \left(v^T B_k v - \frac{(v^T B_k s_k)^2}{s_k^T B_k s_k}\right) + \frac{(v^T y_k)^2}{y_k^T s_k}.$$

By Cauchy–Schwarz in the $B_k$-inner product $\langle u, w \rangle_{B_k} = u^T B_k w$, the parenthesized term is strictly non-negative, vanishing if and only if $v = c\,s_k$ ($c \neq 0$). In that case, the second term equals $c^2 (s_k^T y_k)^2 / (y_k^T s_k) = c^2 (y_k^T s_k) > 0$ precisely because $s_k^T y_k > 0$! Hence $v^T B_{k+1} v > 0$ for every $v \neq 0$, proving **$B_{k+1} \succ 0$ iff $s_k^T y_k > 0$**.

**Armijo–Wolfe line search bounds:** Requiring both the Armijo sufficient-decrease condition $f(x_k + \alpha p_k) \le f(x_k) + c_1 \alpha g_k^T p_k$ and the Wolfe curvature condition $\nabla f(x_k + \alpha p_k)^T p_k \ge c_2 g_k^T p_k$ ($0 < c_1 < c_2 < 1$, $g_k^T p_k < 0$) automatically guarantees $s_k^T y_k = \alpha\big(\nabla f(x_{k+1})^T p_k - g_k^T p_k\big) \ge -(1 - c_2)\alpha g_k^T p_k > 0$! On a convex quadratic $f(x) = \frac{1}{2} x^T Q x - b^T x$, expanding $f(x_k + \alpha p_k) = f(x_k) + \alpha g_k^T p_k + \frac{1}{2}\alpha^2 p_k^T Q p_k$ and $\nabla f(x_k + \alpha p_k)^T p_k = g_k^T p_k + \alpha p_k^T Q p_k$ yields the exact closed-form admissible Armijo–Wolfe interval in terms of the exact line-search minimizer $\alpha_{\mathrm{exact}} = (-g_k^T p_k)/(p_k^T Q p_k)$:

$$(1 - c_2)\,\alpha_{\mathrm{exact}} \le \alpha \le 2(1 - c_1)\,\alpha_{\mathrm{exact}}.$$

## 5. Quantitative Scaling & Regime Comparison

| Optimization / Root Solver | Per-Iteration Cost | Memory | Local Convergence Rate | Key Curvature / Global Requirement |
| --- | --- | --- | --- | --- |
| Steepest descent (exact/Armijo) | $O(n)$ gradient | $O(n)$ | Linear: $\left(\frac{\kappa - 1}{\kappa + 1}\right)^2$ | Slow zig-zagging when $\kappa \gg 1$ |
| Multivariate Newton ($J \Delta x = -F$) | $O(n^3)$ dense LU + $J$ | $O(n^2)$ | Quadratic: $O(\|e_k\|^2)$ | Needs nonsingular $J$ + Armijo globalization |
| Broyden rank-1 (systems) | $O(n^2)$ inverse update | $O(n^2)$ | Superlinear (Dennis–Moré) | Does not preserve Hessian symmetry |
| BFGS quasi-Newton | $O(n^2)$ rank-2 update | $O(n^2)$ | Superlinear | Preserves $B_k \succ 0$ iff $y_k^T s_k > 0$ (Wolfe) |
| L-BFGS (history $m \approx 10$) | $O(m n)$ two-loop | $O(m n)$ | Superlinear / fast linear | Scales cleanly to $n > 10^6$ variables |
| Gauss–Newton / Levenberg–Marquardt | $O(m n^2)$ QR/Cholesky | $O(m n)$ | Quadratic (zero residual) / linear | $\lambda > 0$ interpolates GN to steepest descent |

## 6. Worked Example: Multivariate Newton, Steepest Descent Ratio, and BFGS Update

1. **Multivariate Newton step:** Solve $F(x_1, x_2) = \begin{bmatrix} x_1^2 + x_2^2 - 5 \\ x_1 - x_2 - 1 \end{bmatrix} = 0$ from $x^{(0)} = [2.0, 0.5]^T$:
   - $F(x^{(0)}) = [4 + 0.25 - 5,\, 2 - 0.5 - 1]^T = [-0.75,\, 0.50]^T$.
   - $J(x^{(0)}) = \begin{bmatrix} 2x_1 & 2x_2 \\ 1 & -1 \end{bmatrix} = \begin{bmatrix} 4 & 1 \\ 1 & -1 \end{bmatrix}$, $\det J = -5$.
   - Solving $J \Delta x = -F$: $4\Delta x_1 + \Delta x_2 = 0.75$ and $\Delta x_1 - \Delta x_2 = -0.50 \implies 5\Delta x_1 = 0.25 \implies \Delta x_1 = 0.05$, $\Delta x_2 = 0.55$, so $x^{(1)} = [2.05, 1.05]^T$ (close to exact $[2, 1]^T$).
2. **Steepest descent Kantorovich ratio:** For $\kappa = 25$, $\left(\frac{25 - 1}{25 + 1}\right)^2 = \left(\frac{24}{26}\right)^2 = \left(\frac{12}{13}\right)^2 = \frac{144}{169} \approx 0.85207$.
3. **BFGS secant curvature:** With $B_0 = I_2$, $s_0 = [1, 0]^T$, and $y_0 = [2, 1]^T$ ($y_0^T s_0 = 2 > 0$):
   $$B_1 = I_2 - \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 1.5 \end{bmatrix},$$
   satisfying $B_1 s_0 = [2, 1]^T = y_0$ and $\det B_1 = 3 - 1 = 2 > 0$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Indefinite Hessians and saddle-point attraction in pure Newton:** On nonconvex landscapes, solving $H(x_k) p_k = -\nabla f(x_k)$ where $H$ has negative eigenvalues can step *uphill* toward a saddle point or local maximum unless modified Cholesky or trust-region damping enforces $p_k^T \nabla f(x_k) < 0$.
2. **Maratos effect rejecting quadratic Newton steps:** Near curved constraints or steep narrow merit valleys, a full quadratic step $\alpha_k = 1$ can temporarily increase $\|F(x)\|_2$ even while shrinking $\|x - x^*\|_2$, causing naive Armijo backtracking to cut $\alpha_k$ and degrade quadratic speed unless non-monotone or second-order correction steps are allowed.
3. **BFGS loss of positive definiteness under inaccurate gradients:** If $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$ is estimated by noisy finite differences, roundoff can flip $s_k^T y_k \le 0$ near the minimum, destroying $B_{k+1} \succ 0$ unless the update is skipped or Powell-damped whenever $s_k^T y_k \le 10^{-8}\|s_k\|\|y_k\|$.
4. **Large-residual Gauss–Newton failure:** When the optimal least-squares residual $\|r(x^*)\|_2$ is large and nonlinear curvature $\sum r_i \nabla^2 r_i$ dominates $J_r^T J_r$, Gauss–Newton loses quadratic convergence and can even diverge unless damped by Levenberg–Marquardt or hybrid full-Hessian steps.

All nonlinear-system and optimization benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
