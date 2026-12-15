# Stiff ODEs, A-Stability, Implicit Solvers, and Backward Differentiation Formulas

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Stiffness, Fast–Slow Timescales, and Stability vs. Accuracy Limits

An ODE system $y' = f(t, y)$ is **stiff** when its Jacobian $J = \partial f / \partial y$ has eigenvalues $\lambda_i$ with $\operatorname{Re}(\lambda_i) < 0$ whose decay rates span orders of magnitude, giving a large stiffness ratio $S = \max_i |\operatorname{Re}(\lambda_i)| / \min_i |\operatorname{Re}(\lambda_i)| \gg 1$, or more practically when the step size $h$ required by an explicit solver's *stability* limit ($|h\lambda_{\max}| \lesssim 2.8$) is vastly smaller than the step size needed to resolve the slow *accuracy* timescale of interest. Once fast modes decay to equilibrium, an explicit solver still cannot increase $h$ without triggering exponential blow-up.

## 2. $A$-Stability, $L$-Stability, Backward Euler, and Trapezoidal / Crank–Nicolson

A numerical integrator is **$A$-stable** if its absolute stability region $\{z \in \mathbb{C} : |R(z)| \le 1\}$ contains the entire open left half-plane $\operatorname{Re}(z) \le 0$. It is **$L$-stable** if it is $A$-stable and strongly damps infinitely stiff modes: $\lim_{\operatorname{Re}(z) \to -\infty} |R(z)| = 0$.

Two canonical implicit one-step schemes behave very differently at extreme stiffness:
- **Backward Euler ($p=1$):** $y_{n+1} = y_n + h\,f(t_{n+1}, y_{n+1})$ has stability function:
  $$R_{\text{BE}}(z) = \frac{1}{1 - z}.$$
  For every $\operatorname{Re}(z) \le 0$, $|1 - z| \ge 1 \implies |R_{\text{BE}}(z)| \le 1$ ($A$-stable), and as $z \to -\infty$, $|R_{\text{BE}}(z)| \to 0$ ($L$-stable).
- **Implicit Trapezoidal / Crank–Nicolson ($p=2$):** $y_{n+1} = y_n + \frac{h}{2}[f(t_n, y_n) + f(t_{n+1}, y_{n+1})]$ has stability function:
  $$R_{\text{TR}}(z) = \frac{1 + z/2}{1 - z/2}.$$
  Since $|1 + z/2| \le |1 - z/2|$ throughout $\operatorname{Re}(z) \le 0$, it is $A$-stable (and even energy-preserving on the imaginary axis). However, as $z \to -\infty$, $R_{\text{TR}}(z) \to -1$, so extremely stiff modes ($|h\lambda| \gg 2$) do not decay cleanly—instead exhibiting persistent sign-alternating $(-1)^n$ ringing!

## 3. Linear Multistep Methods, BDF Schemes, and Dahlquist Barriers

**Backward Differentiation Formulas (BDF)** approximate $y'(t_{n+1})$ via a backward interpolant through $y_{n+1}, y_n, \dots, y_{n+1-k}$:
- **BDF1:** Backward Euler, $y_{n+1} - y_n = h f_{n+1}$ ($p=1$, $L$-stable).
- **BDF2:** $\frac{3}{2}y_{n+1} - 2y_n + \frac{1}{2}y_{n-1} = h f_{n+1}$ ($p=2$, $A$-stable and $L$-stable!).
- **BDF3–BDF6:** $A(\alpha)$-stable (covering wide wedges around the negative real axis) with $\alpha$ shrinking as $k$ rises; **BDF$k$ for $k \ge 7$ is zero-unstable** and cannot converge for any step size.

Dahlquist's second barrier proves that no $A$-stable linear multistep method can exceed order $p = 2$, and among all $A$-stable linear multistep schemes of order $2$, the trapezoidal rule achieves the smallest error constant. Implicit Runge–Kutta schemes such as Radau IIA bypass this barrier, achieving both arbitrary high order and $L$-stability at the price of coupled stage Newton solves.

## 4. Worked Example: Stiff Decay, Trapezoidal Ringing, and Nonlinear Newton Step

1. **Backward Euler vs. Trapezoidal amplification at $z = h\lambda = -40$:**
   - Backward Euler: $R_{\text{BE}}(-40) = \frac{1}{1 - (-40)} = \frac{1}{41} \approx +0.02439$ (strong monotonic damping).
   - Trapezoidal: $R_{\text{TR}}(-40) = \frac{1 - 20}{1 + 20} = -\frac{19}{21} \approx -0.90476$ (slowly decaying sign-alternating oscillation).
   - Forward Euler: $R_{\text{FE}}(-40) = 1 - 40 = -39.0$ (catastrophic divergence).
2. **Stiffness ratio and explicit step waste:** Consider $y_1' = -1000 y_1 + y_2$, $y_2' = -0.5 y_2$ on $[0, 10]$ with eigenvalues $\lambda_1 = -1000$ and $\lambda_2 = -0.5$. The stiffness ratio is $S = 1000 / 0.5 = 2000$. Forward Euler requires $h \le 2/1000 = 0.002$ ($5000$ steps to reach $t = 10$), whereas BDF2 resolves the slow mode to $O(10^{-3})$ at $h = 0.1$ ($100$ steps).
3. **Implicit nonlinear solve:** Applying Backward Euler ($h = 0.2$) to $y' = -y^2$ from $y_0 = 1.0$ solves $g(y_1) = y_1 + 0.2 y_1^2 - 1.0 = 0$. One Newton step from $y_1^{(0)} = 1.0$: $g(1.0) = 0.2$, $g'(1.0) = 1 + 0.4(1.0) = 1.4 \implies y_1^{(1)} = 1.0 - 0.2/1.4 \approx 0.85714$.

## 5. Model Assumptions and Scope Boundaries

Each implicit step requires solving a linear or nonlinear algebraic system $(I - h \gamma J)\Delta y = -G(y)$; Jacobian accuracy and linear-solve cost dominate per-step runtime. $A$-stability analysis strictly describes linear constant-coefficient systems; strongly nonlinear stiff equations can exhibit order reduction or Newton non-convergence if $h$ is too large. All examples are synthetic numerical illustrations.
