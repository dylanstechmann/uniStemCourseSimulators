# Initial-Value ODEs: Explicit Runge–Kutta, Local/Global Error, and Adaptive Embedded Pairs

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Initial-Value Problems, Local Truncation Error, and Global Convergence

Consider the initial-value ordinary differential equation (ODE) $y'(t) = f(t, y(t))$ with $y(t_0) = y_0$ on $[t_0, t_f]$, where $f$ satisfies a uniform Lipschitz condition $\|f(t, u) - f(t, v)\| \le L\|u - v\|$ in $y$. A general one-step numerical method $y_{n+1} = y_n + h\,\Phi(t_n, y_n, h)$ advances the solution over step $h$.

Two distinct error measures characterize accuracy:
- **Local truncation error (LTE):** The single-step discrepancy when departing from the exact trajectory $y(t_n)$: $\tau_{n+1} = y(t_n + h) - y(t_n) - h\,\Phi(t_n, y(t_n), h) = O(h^{p+1})$ (some texts define the per-unit-step defect $d_{n+1} = \tau_{n+1}/h = O(h^p)$).
- **Global error:** Accumulated deviation $E_N = \|y(t_f) - y_N\|$ after $N = (t_f - t_0)/h$ steps. Because $N \propto h^{-1}$ steps each inject $O(h^{p+1})$ local error amplified at most exponentially by $e^{L(t_f - t_0)}$, the global error is strictly **one power of $h$ lower**, $E_N = O(h^p)$, defining a **$p$-th order** method.

## 2. Explicit Runge–Kutta Methods and Butcher Tableaux

An $s$-stage explicit Runge–Kutta (RK) scheme computes intermediate slopes $k_1, \dots, k_s$ sequentially without solving nonlinear equations:

$$k_i = f\!\left(t_n + c_i h,\; y_n + h \sum_{j=1}^{i-1} a_{ij} k_j\right), \qquad y_{n+1} = y_n + h \sum_{i=1}^s b_i k_i,$$

encoded in a strictly lower-triangular **Butcher tableau** $(c \mid A \mid b^T)$ with node consistency $c_i = \sum_{j=1}^{i-1} a_{ij}$ and weight consistency $\sum_{i=1}^s b_i = 1$. Canonical explicit schemes include:
- **Heun's / Explicit Trapezoidal (RK2, $p=2$):** $k_1 = f(t_n, y_n)$, $k_2 = f(t_n + h, y_n + h k_1)$, $y_{n+1} = y_n + \frac{h}{2}(k_1 + k_2)$.
- **Classical RK4 ($p=4$, $4$ stages):** $y_{n+1} = y_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$ with $c = [0, \frac{1}{2}, \frac{1}{2}, 1]^T$. For $p \ge 5$, Butcher barriers prove that matching all order conditions requires strictly more than $p$ stages (e.g., $6$ stages for RK5).

## 3. Embedded Pairs and Adaptive Step-Size Control

Rather than stepping uniformly with a worst-case tiny $h$, **embedded Runge–Kutta pairs**—such as Bogacki–Shampine RK3(2) and Dormand–Prince RK5(4)—reuse the same stage slopes $k_1, \dots, k_s$ with two weight vectors $b$ and $\hat{b}$ of orders $p$ and $p - 1$ (or $p + 1$) to compute a free local error estimate:

$$\mathrm{err}_{n+1} = \left\|h \sum_{i=1}^s (b_i - \hat{b}_i)\,k_i\right\|.$$

If $\mathrm{err}_{n+1} \le \mathrm{tol}$, the step is accepted; otherwise it is rejected and retried. In both cases, the controller updates $h$ using the scaling law $h_{\mathrm{new}} = s_{\mathrm{safe}}\,h\,(\mathrm{tol} / \mathrm{err}_{n+1})^{1/(q+1)}$, where $q = \min(p, \hat{p})$ is the lower order of the pair and $s_{\mathrm{safe}} \in [0.8, 0.9]$.

## 4. Linear Stability Function $R(z)$ for Explicit RK

Applying any $s$-stage explicit RK method of order $p = s \le 4$ to Dahlquist's test equation $y' = \lambda y$ with $z = h\lambda \in \mathbb{C}$ yields $y_{n+1} = R(z)\,y_n$, where $R(z)$ is the degree-$p$ truncated exponential Taylor polynomial:

$$R(z) = \sum_{k=0}^p \frac{z^k}{k!}.$$

Absolute stability demands $|R(z)| \le 1$. Along the negative real axis $z \le 0$, Forward Euler ($p = 1$) and RK2 ($p = 2$) require $-2 \le z \le 0$, while RK4 ($p = 4$) extends only to $-2.7853 \le z \le 0$. Every explicit RK method has a **bounded** stability region ($|R(z)| \to \infty$ as $|z| \to \infty$).

## 5. First-Principles Derivation

### A. Local Truncation Error to Global Error Accumulation via Discrete Grönwall Inequality

Assume the increment function $\Phi(t, y, h)$ is Lipschitz in $y$ with constant $L_\Phi$ (for explicit RK, $L_\Phi = L + O(h L^2)$) and the single-step local truncation error satisfies $|\tau_{n+1}| = |y(t_{n+1}) - y(t_n) - h\,\Phi(t_n, y(t_n), h)| \le C h^{p+1}$ across $[t_0, t_f]$. Subtracting the numerical step $y_{n+1} = y_n + h\,\Phi(t_n, y_n, h)$ from the exact relation $y(t_{n+1}) = y(t_n) + h\,\Phi(t_n, y(t_n), h) + \tau_{n+1}$ gives the global error recurrence for $e_n = y(t_n) - y_n$:

$$e_{n+1} = e_n + h\Big(\Phi(t_n, y(t_n), h) - \Phi(t_n, y_n, h)\Big) + \tau_{n+1}.$$

Applying the triangle inequality and the Lipschitz condition yields the scalar linear recurrence:

$$|e_{n+1}| \le (1 + h L_\Phi)|e_n| + C h^{p+1}.$$

Unrolling this recurrence inductively from exact initial data $e_0 = 0$ produces a finite geometric sum:

$$|e_N| \le C h^{p+1} \sum_{j=0}^{N-1} (1 + h L_\Phi)^j = C h^{p+1}\,\frac{(1 + h L_\Phi)^N - 1}{h L_\Phi} = \frac{C h^p}{L_\Phi}\Big((1 + h L_\Phi)^N - 1\Big).$$

Invoking the elementary convexity bound $1 + x \le e^x$ for $x = h L_\Phi \ge 0$ raises $(1 + h L_\Phi)^N \le e^{N h L_\Phi} = e^{L_\Phi(t_N - t_0)}$, establishing the **discrete Grönwall global convergence theorem**:

$$|e_N| \le \frac{C h^p}{L_\Phi}\left(e^{L_\Phi (t_f - t_0)} - 1\right) = O(h^p).$$

This derivation proves rigorously why dividing $h$ by $2$ cuts one-step LTE by $2^{p+1}$ yet cuts fixed-horizon global error by exactly $2^p$—the extra factor of $h^{-1}$ coming directly from summing $N = (t_f - t_0)/h$ steps.

### B. Explicit Runge–Kutta Order Conditions (RK2 Family and RK4 Structure)

For autonomous $y' = f(y)$ (which subsumes non-autonomous systems by appending $t' = 1$), differentiating $y' = f(y)$ repeatedly gives the exact Taylor expansion of $y(t_n + h)$:

$$y(t_n + h) = y_n + h f + \frac{h^2}{2} f_y f + \frac{h^3}{6}\left(f_{yy} f^2 + f_y^2 f\right) + O(h^4),$$

where $f$, $f_y$, and $f_{yy}$ are evaluated at $y_n$. Now expand the general $2$-stage explicit RK method $k_1 = f(y_n)$, $k_2 = f(y_n + h a_{21} k_1)$, $y_{n+1} = y_n + h(b_1 k_1 + b_2 k_2)$ via Taylor's theorem in $h$:

$$k_2 = f + h a_{21} f_y f + \frac{h^2}{2} a_{21}^2 f_{yy} f^2 + O(h^3),$$

$$y_{n+1} = y_n + h(b_1 + b_2) f + h^2 (b_2 a_{21}) f_y f + \frac{h^3}{2}(b_2 a_{21}^2) f_{yy} f^2 + O(h^4).$$

Matching powers of $h$ against the exact expansion up to $O(h^2)$ yields the **exact RK2 order conditions**:

$$b_1 + b_2 = 1, \qquad b_2 a_{21} = b_2 c_2 = \frac{1}{2}.$$

This two-equation system in three unknowns $(b_1, b_2, c_2)$ defines a one-parameter family of second-order methods: $c_2 = 1$ gives Heun's method ($b_1 = b_2 = \frac{1}{2}$), $c_2 = \frac{1}{2}$ gives the explicit midpoint rule ($b_1 = 0, b_2 = 1$), and $c_2 = \frac{2}{3}$ gives Ralston's minimum-error-bound RK2. Notice that the $O(h^3)$ term $f_y^2 f$ cannot be matched by $2$ stages because $k_2$ depends only linearly on $k_1$ (missing nested composition $a_{32} a_{21}$), proving $2$ stages cannot exceed order $2$. Extending the identical Butcher-tree expansion to order $4$ imposes **8 independent algebraic order conditions**:
1. Order 1: $\sum b_i = 1$;
2. Order 2: $\sum b_i c_i = \frac{1}{2}$;
3. Order 3: $\sum b_i c_i^2 = \frac{1}{3}$ and $\sum b_i a_{ij} c_j = \frac{1}{6}$;
4. Order 4: $\sum b_i c_i^3 = \frac{1}{4}$, $\sum b_i c_i a_{ij} c_j = \frac{1}{8}$, $\sum b_i a_{ij} c_j^2 = \frac{1}{12}$, and $\sum b_i a_{ij} a_{jk} c_k = \frac{1}{24}$.

Classical RK4 ($b = [\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6}]^T$, $c = [0, \frac{1}{2}, \frac{1}{2}, 1]^T$, $a_{21} = \frac{1}{2}$, $a_{32} = \frac{1}{2}$, $a_{43} = 1$) satisfies all $8$ identities simultaneously with only $4$ stages!

### C. Embedded RK4(5) Adaptive Step-Size Controller Derivation

Consider an embedded pair generating a $p$-th order solution $y_{n+1}$ (local error $O(h^{p+1})$) and a $(p+1)$-th order solution $\hat{y}_{n+1}$ (local error $O(h^{p+2})$)—for example, Fehlberg RK4(5) or Dormand–Prince RK5(4) where the lower order is $p = 4$. Subtracting the two local expansions eliminates the unknown exact solution $y(t_n + h)$:

$$\mathrm{err}(h) = \|\hat{y}_{n+1} - y_{n+1}\| = \big\|\big(y(t_n + h) - y_{n+1}\big) - \big(y(t_n + h) - \hat{y}_{n+1}\big)\big\| = K\,h^{p+1} + O(h^{p+2}),$$

where $K$ depends on local $(p+1)$-th derivatives of $f$ and is treated as approximately constant over one step. To choose a new step $h_{\mathrm{target}}$ whose local error hits the prescribed tolerance $\mathrm{tol}$, set $K\,h_{\mathrm{target}}^{p+1} = \mathrm{tol}$ and divide by $K\,h^{p+1} \approx \mathrm{err}(h)$:

$$\left(\frac{h_{\mathrm{target}}}{h}\right)^{p+1} = \frac{\mathrm{tol}}{\mathrm{err}(h)} \implies h_{\mathrm{target}} = h\left(\frac{\mathrm{tol}}{\mathrm{err}(h)}\right)^{1/(p+1)}.$$

Because higher-order $O(h^{p+2})$ neglected terms and local changes in $K$ would cause repeated step rejections if $h$ aimed strictly at the threshold, multiplying by a safety margin $s \in [0.8, 0.9]$ yields the canonical adaptive step controller:

$$h_{\mathrm{new}} = s\,h\left(\frac{\mathrm{tol}}{\mathrm{err}}\right)^{1/(p+1)}.$$

Advancing the trajectory with the *higher-order* estimate $\hat{y}_{n+1}$—called **local extrapolation** (standard in Dormand–Prince `RK45`)—retains the asymptotic step controller exponent $1/(p+1) = 1/5$ while delivering actual fifth-order accuracy on smooth steps.

## 6. Quantitative Scaling & Regime Comparison

| Explicit Integrator | Stages $s$ | Global Order $p$ | LTE Scaling | Real Stability Interval $[-z_{\max}, 0]$ | Primary Use Regime |
| --- | --- | --- | --- | --- | --- |
| Forward Euler | $1$ | $1$ | $O(h^2)$ | $[-2.000,\; 0]$ | Pedagogical baseline; high drift |
| Heun / Midpoint (RK2) | $2$ | $2$ | $O(h^3)$ | $[-2.000,\; 0]$ | Moderate tolerances ($\sim 10^{-3}$) |
| Bogacki–Shampine RK3(2) | $4$ (FSAL: $3$) | $3$ ($q = 2$) | $O(h^3)$ est. | $[-2.513,\; 0]$ | Coarse/moderate adaptive solves (`RK23`) |
| Classical RK4 | $4$ | $4$ | $O(h^5)$ | $[-2.785,\; 0]$ | Fixed-step smooth non-stiff ODEs |
| Dormand–Prince RK5(4) | $7$ (FSAL: $6$) | $5$ ($q = 4$) | $O(h^5)$ est. | $[-3.307,\; 0]$ | Default general-purpose non-stiff solver (`RK45`) |

## 7. Worked Example: Classical RK4 Step, Adaptive Step Scaling, and Stability Check

Consider $y' = -2y + t$, $y(0) = 1$ with step $h = 0.20$:

1. **One RK4 step:**
   - $k_1 = f(0, 1) = -2.0000$.
   - $k_2 = f(0.1, 1 + 0.1(-2.0)) = f(0.1, 0.8) = -1.6 + 0.1 = -1.5000$.
   - $k_3 = f(0.1, 1 + 0.1(-1.5)) = f(0.1, 0.85) = -1.7 + 0.1 = -1.6000$.
   - $k_4 = f(0.2, 1 + 0.2(-1.6)) = f(0.2, 0.68) = -1.36 + 0.2 = -1.1600$.
   - $y_1 = 1 + \frac{0.20}{6}\big(-2.0 + 2(-1.5) + 2(-1.6) - 1.16\big) = 1 + \frac{0.20}{6}(-9.36) = 1 - 0.3120 = 0.6880$.
   (Exact value: $y(0.2) = \frac{1}{2}(0.2) - \frac{1}{4} + \frac{5}{4}e^{-0.4} = 0.687900$, error only $1.00 \times 10^{-4}$.)
2. **Adaptive step update:** Suppose an embedded RK3(2) pair ($q = 2$, exponent $1/(q+1) = 1/3$) at $h = 0.10$ yields $\mathrm{err} = 8.0 \times 10^{-5}$ against $\mathrm{tol} = 1.0 \times 10^{-5}$ with safety factor $s_{\mathrm{safe}} = 0.90$. Then:
   $$h_{\mathrm{new}} = 0.90 \times 0.10 \times \left(\frac{1.0 \times 10^{-5}}{8.0 \times 10^{-5}}\right)^{1/3} = 0.090 \times 0.50 = 0.045.$$
3. **Stability bound:** For $y' = -50 y$, RK4 requires $|-50 h| \le 2.785 \implies h \le 0.0557$.

## 8. Model Breakdown & Floating-Point/Solver Confounders

1. **Unlocated discontinuities causing step-size thrashing:** Whenever $f(t, y)$ jumps across a switching threshold or discontinuous forcing inside $(t_n, t_n + h)$, the smooth $O(h^{p+1})$ Taylor expansion breaks down, causing adaptive controllers to collapse $h \to O(u)$ across the switch unless explicit event root-finding stops precisely at the discontinuity.
2. **Local tolerance is not a global error guarantee:** Setting $\mathrm{tol} = 10^{-6}$ controls *per-step* error only; on unstable systems with positive Lyapunov exponents ($L > 0$), Grönwall amplification $e^{L(t_f - t_0)}$ grows global error exponentially over long horizons.
3. **Secular energy drift in conservative Hamiltonian systems:** Explicit RK schemes are not symplectic; even with tiny $\mathrm{tol}$, integrating orbital or harmonic oscillators over thousands of periods produces systematic secular energy drift unless symplectic Störmer–Verlet or Gauss–Legendre collocation integrators are used.
4. **Stiffness trapping adaptive explicit solvers:** On stiff systems, adaptive RK4(5) automatically pins $h$ right along the linear stability boundary $|R(h\lambda_{\max})| \approx 1$, wasting thousands of tiny steps with oscillating acceptance/rejection cycles instead of switching to an implicit stiff solver.

All ODE benchmarks and error bounds here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
