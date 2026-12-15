# Nonlinear Systems and Numerical Optimization: Multivariate Newton, Steepest Descent, and BFGS

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Multivariate Newton-Raphson for Nonlinear Systems

Solving a smooth vector system $F(x) = 0$ where $F: \mathbb{R}^n \to \mathbb{R}^n$ linearizes $F(x_k + \Delta x) \approx F(x_k) + J(x_k)\Delta x$, where $J_{ij}(x) = \partial F_i / \partial x_j$ is the Jacobian matrix. Instead of inverting $J(x_k)$, each iteration factors and solves the linear system:

$$J(x_k)\,\Delta x_k = -F(x_k), \qquad x_{k+1} = x_k + \alpha_k \Delta x_k.$$

When $J(x^*)$ is nonsingular and Lipschitz continuous near $x^*$, full steps ($\alpha_k = 1$) converge **quadratically**: $\|x_{k+1} - x^*\|_2 \le C \|x_k - x^*\|_2^2$. Globalizing Newton via **Armijo backtracking line search** shrinks $\alpha_k \in \{1, \frac{1}{2}, \frac{1}{4}, \dots\}$ until the merit function $\phi(x) = \frac{1}{2}\|F(x)\|_2^2$ decreases sufficiently: $\phi(x_k + \alpha_k \Delta x_k) \le \phi(x_k) + c_1 \alpha_k \nabla \phi(x_k)^T \Delta x_k$ with $c_1 \in (0, 1)$ (often $10^{-4}$).

## 2. Unconstrained Optimization: Steepest Descent Conditioning vs. Newton

Minimizing a smooth scalar objective $f: \mathbb{R}^n \to \mathbb{R}$ seeks stationary points $\nabla f(x^*) = 0$ with positive semidefinite Hessian $H(x^*) = \nabla^2 f(x^*) \succeq 0$. **Steepest descent** steps along $p_k = -\nabla f(x_k)$. On a strongly convex quadratic $f(x) = \frac{1}{2} x^T Q x - b^T x$ with $Q \succ 0$ and condition number $\kappa = \lambda_{\max}(Q)/\lambda_{\min}(Q)$, exact line search yields the Kantorovich contraction bound:

$$f(x_{k+1}) - f(x^*) \le \left(\frac{\kappa - 1}{\kappa + 1}\right)^2 \big(f(x_k) - f(x^*)\big).$$

When $\kappa \gg 1$ (elongated valleys), $\left(\frac{\kappa - 1}{\kappa + 1}\right)^2 \approx 1 - \frac{4}{\kappa}$, causing slow orthogonal zig-zagging. **Damped Newton optimization** solves $H(x_k) p_k = -\nabla f(x_k)$ (adding Levenberg–Marquardt shift $\mu I$ if $H$ is indefinite), eliminating coordinate-scale ill-conditioning at $O(n^3)$ Hessian-factorization cost.

## 3. Quasi-Newton BFGS and Gauss–Newton Nonlinear Least Squares

To achieve superlinear convergence without $O(n^2)$ Hessian evaluations or $O(n^3)$ factorizations, **Broyden–Fletcher–Goldfarb–Shanno (BFGS)** maintains an SPD Hessian approximation $B_k$ (or inverse $H_k = B_k^{-1}$) using only gradient differences $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$ and step $s_k = x_{k+1} - x_k$. Enforcing the secant equation $B_{k+1} s_k = y_k$ via minimal rank-2 update yields:

$$B_{k+1} = B_k - \frac{B_k s_k s_k^T B_k}{s_k^T B_k s_k} + \frac{y_k y_k^T}{y_k^T s_k}.$$

Positive definiteness ($B_{k+1} \succ 0$) is preserved whenever the **curvature condition** $y_k^T s_k > 0$ holds (guaranteed by Wolfe line search). Limited-memory L-BFGS stores only the last $m \sim 10$ pairs $(s_j, y_j)$ for $O(mn)$ memory.

For nonlinear least squares $\min_x \frac{1}{2}\|r(x)\|_2^2$ with residual Jacobian $J_r$, the exact Hessian is $J_r^T J_r + \sum_i r_i \nabla^2 r_i$. Dropping the second-order residual term yields the **Gauss–Newton** normal step $(J_r^T J_r)\Delta x = -J_r^T r$, or **Levenberg–Marquardt** $(J_r^T J_r + \lambda I)\Delta x = -J_r^T r$ when $J_r$ is rank-deficient or residuals are large.

## 4. Worked Example: Multivariate Newton, Steepest Descent Ratio, and BFGS Update

1. **Multivariate Newton step:** Solve $F(x_1, x_2) = \begin{bmatrix} x_1^2 + x_2^2 - 5 \\ x_1 - x_2 - 1 \end{bmatrix} = 0$ from $x^{(0)} = [2.0, 0.5]^T$:
   - $F(x^{(0)}) = [4 + 0.25 - 5,\, 2 - 0.5 - 1]^T = [-0.75,\, 0.50]^T$.
   - $J(x^{(0)}) = \begin{bmatrix} 2x_1 & 2x_2 \\ 1 & -1 \end{bmatrix} = \begin{bmatrix} 4 & 1 \\ 1 & -1 \end{bmatrix}$, $\det J = -5$.
   - Solving $J \Delta x = -F$: $4\Delta x_1 + \Delta x_2 = 0.75$ and $\Delta x_1 - \Delta x_2 = -0.50 \implies 5\Delta x_1 = 0.25 \implies \Delta x_1 = 0.05$, $\Delta x_2 = 0.55$, so $x^{(1)} = [2.05, 1.05]^T$ (close to exact $[2, 1]^T$).
2. **Steepest descent Kantorovich ratio:** For $\kappa = 25$, $\left(\frac{25 - 1}{25 + 1}\right)^2 = \left(\frac{24}{26}\right)^2 = \left(\frac{12}{13}\right)^2 = \frac{144}{169} \approx 0.85207$.
3. **BFGS secant curvature:** With $B_0 = I_2$, $s_0 = [1, 0]^T$, and $y_0 = [2, 1]^T$ ($y_0^T s_0 = 2 > 0$):
   $$B_1 = I_2 - \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 1.5 \end{bmatrix},$$
   which satisfies $B_1 s_0 = [2, 1]^T = y_0$ and $\det B_1 = 3 - 1 = 2 > 0$.

## 5. Model Assumptions and Scope Boundaries

Local Newton and BFGS proofs assume $C^2$ smoothness and non-degenerate Hessians/Jacobians at the optimum. Nonconvex objectives admit multiple local minima or saddle points that gradient methods cannot distinguish globally without multi-start or convex relaxations. Gauss–Newton loses quadratic speed when optimal residuals $r(x^*)$ are large. All examples are synthetic numerical illustrations.
