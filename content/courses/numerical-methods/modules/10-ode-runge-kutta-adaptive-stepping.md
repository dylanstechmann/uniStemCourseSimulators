# Initial-Value ODEs: Explicit Runge–Kutta, Local/Global Error, and Adaptive Embedded Pairs

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Initial-Value Problems, Local Truncation Error, and Global Convergence

Consider the initial-value ordinary differential equation (ODE) $y'(t) = f(t, y(t))$ with $y(t_0) = y_0$ on $[t_0, t_f]$, where $f$ is Lipschitz continuous in $y$ with constant $L$. A one-step numerical method $y_{n+1} = y_n + h\,\Phi(t_n, y_n, h)$ advances over step $h$.

Two distinct error measures characterize accuracy:
- **Local truncation error (LTE):** The single-step residual when starting from the exact solution $y(t_n)$: $\tau_{n+1} = y(t_n + h) - y(t_n) - h\,\Phi(t_n, y(t_n), h) = O(h^{p+1})$.
- **Global error:** Accumulated error $E_N = |y(t_f) - y_N|$ after $N = (t_f - t_0)/h$ steps. Because $N \propto h^{-1}$ steps each contribute $O(h^{p+1})$ local error amplified at most by $e^{L(t_f - t_0)}$, the global error is **one order lower**, $E_N = O(h^p)$, defining a **$p$-th order** method.

## 2. Explicit Runge–Kutta Methods and Butcher Tableaux

An $s$-stage explicit Runge–Kutta (RK) scheme computes intermediate slopes $k_1, \dots, k_s$ without nonlinear solves:

$$k_i = f\!\left(t_n + c_i h,\; y_n + h \sum_{j=1}^{i-1} a_{ij} k_j\right), \qquad y_{n+1} = y_n + h \sum_{i=1}^s b_i k_i,$$

compactly written in a lower-triangular **Butcher tableau** $(c \mid A \mid b^T)$ with row-sum consistency $c_i = \sum_{j} a_{ij}$ and $\sum_i b_i = 1$. Key explicit schemes include:
- **Heun's / Explicit Trapezoidal (RK2, $p=2$):** $k_1 = f(t_n, y_n)$, $k_2 = f(t_n + h, y_n + h k_1)$, $y_{n+1} = y_n + \frac{h}{2}(k_1 + k_2)$.
- **Classical RK4 ($p=4$, 4 stages):** $y_{n+1} = y_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$ with $c = [0, \frac{1}{2}, \frac{1}{2}, 1]^T$. For $p \ge 5$, matching Taylor order conditions requires strictly more than $p$ stages (Butcher barriers: e.g., 6 stages for RK5).

## 3. Embedded Pairs and Adaptive Step-Size Control

Rather than stepping uniformly with an overly conservative $h$, **embedded Runge–Kutta pairs** (e.g., Bogacki–Shampine RK3(2) and Dormand–Prince RK5(4)) reuse the same stage evaluations $k_1, \dots, k_s$ with two weight vectors $b$ (order $p$) and $\hat{b}$ (order $p-1$ or $p+1$) to estimate the local error at almost zero extra cost:

$$\text{err}_{n+1} = \left\|h \sum_{i=1}^s (b_i - \hat{b}_i)\,k_i\right\|.$$

If $\text{err}_{n+1} \le \text{tol}$, the step is accepted; otherwise it is rejected and retried. In both cases, because the error estimate scales as $O(h^{q+1})$ (where $q = \min(p, \hat{p})$), the controller updates the step size via:

$$h_{\text{new}} = s_{\text{safe}}\,h\,\left(\frac{\text{tol}}{\text{err}_{n+1}}\right)^{1/(q+1)},$$

typically with safety factor $s_{\text{safe}} \in [0.8, 0.9]$ and growth/shrinkage clamps.

## 4. Linear Stability Function $R(z)$ for Explicit RK

Applying an explicit $s$-stage RK method of order $p = s \le 4$ to Dahlquist's test equation $y' = \lambda y$ with $z = h\lambda \in \mathbb{C}$ yields $y_{n+1} = R(z)\,y_n$, where $R(z)$ is the truncated Taylor polynomial of $e^z$:

$$R(z) = \sum_{k=0}^p \frac{z^k}{k!}.$$

Absolute stability requires $|R(z)| \le 1$. On the negative real axis $z \le 0$:
- Forward Euler ($p=1$): $-2 \le z \le 0$.
- RK2 ($p=2$): $-2 \le z \le 0$.
- Classical RK4 ($p=4$): $-2.785 \le z \le 0$.

Every explicit RK method has a **bounded** stability region ($|R(z)| \to \infty$ as $|z| \to \infty$), forcing tiny $h$ when $|\lambda|$ is large.

## 5. Worked Example: Classical RK4 Step, Adaptive Step Scaling, and Stability Check

Consider $y' = -2y + t$, $y(0) = 1$ with step $h = 0.20$:

1. **One RK4 step:**
   - $k_1 = f(0, 1) = -2.0000$.
   - $k_2 = f(0.1, 1 + 0.1(-2.0)) = f(0.1, 0.8) = -1.6 + 0.1 = -1.5000$.
   - $k_3 = f(0.1, 1 + 0.1(-1.5)) = f(0.1, 0.85) = -1.7 + 0.1 = -1.6000$.
   - $k_4 = f(0.2, 1 + 0.2(-1.6)) = f(0.2, 0.68) = -1.36 + 0.2 = -1.1600$.
   - $y_1 = 1 + \frac{0.20}{6}\big[-2.0 + 2(-1.5) + 2(-1.6) - 1.16\big] = 1 + \frac{0.20}{6}(-9.36) = 1 - 0.3120 = 0.6880$.
   (Exact value: $y(0.2) = \frac{1}{2}(0.2) - \frac{1}{4} + \frac{5}{4}e^{-0.4} = 0.687900$, error only $1.00 \times 10^{-4}$!).
2. **Adaptive step update:** Suppose an embedded RK3(2) pair ($q = 2$, so exponent $1/(q+1) = 1/3$) at $h = 0.10$ yields $\text{err} = 8.0 \times 10^{-5}$ against $\text{tol} = 1.0 \times 10^{-5}$ with safety factor $s_{\text{safe}} = 0.90$. Then:
   $$h_{\text{new}} = 0.90 \times 0.10 \times \left(\frac{1.0 \times 10^{-5}}{8.0 \times 10^{-5}}\right)^{1/3} = 0.090 \times 0.50 = 0.045.$$
3. **Stability bound:** For $y' = -50 y$, RK4 requires $|-50 h| \le 2.785 \implies h \le 0.0557$.

## 6. Model Assumptions and Scope Boundaries

Local error estimates assume $f$ is sufficiently smooth across $(t_n, t_n + h)$; step discontinuities or non-smooth event boundaries degrade order and require event-detection root finding. Adaptive tolerances control *local* error per step, not cumulative global drift over long horizons, and explicit RK schemes must not be confused with symplectic integrators that preserve Hamiltonian invariants. All examples are synthetic numerical exercises.
