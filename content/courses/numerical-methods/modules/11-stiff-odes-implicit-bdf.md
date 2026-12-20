# Stiff ODEs, A-Stability, Implicit Solvers, and Backward Differentiation Formulas

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Stiffness, Fast–Slow Timescales, and Stability vs. Accuracy Limits

An ODE system $y' = f(t, y)$ is **stiff** when its Jacobian $J = \partial f / \partial y$ has eigenvalues $\lambda_i$ with $\operatorname{Re}(\lambda_i) < 0$ whose decay rates span orders of magnitude, giving a large stiffness ratio

$$S = \frac{\max_i |\operatorname{Re}(\lambda_i)|}{\min_i |\operatorname{Re}(\lambda_i)|} \gg 1,$$

or more practically when the step size $h$ enforced by an explicit solver's *stability* cap ($|h\lambda_{\max}| \lesssim 2.8$) is orders of magnitude smaller than the step size needed to resolve the slow *accuracy* timescale of interest. Even long after fast transient modes have decayed below $10^{-16}$, an explicit solver still cannot enlarge $h$ without triggering exponential blow-up.

## 2. $A$-Stability, $L$-Stability, Backward Euler, and Trapezoidal / Crank–Nicolson

A numerical integrator is **$A$-stable** if its absolute stability region $\mathcal{S} = \{z \in \mathbb{C} : |R(z)| \le 1\}$ contains the entire closed left half-plane $\operatorname{Re}(z) \le 0$. It is **$L$-stable** if it is $A$-stable and strongly damps infinitely stiff modes: $\lim_{\operatorname{Re}(z) \to -\infty} |R(z)| = 0$.

Two canonical implicit one-step schemes behave very differently at extreme stiffness:
- **Backward Euler ($p=1$):** $y_{n+1} = y_n + h\,f(t_{n+1}, y_{n+1})$ has $R_{\mathrm{BE}}(z) = \frac{1}{1 - z}$ ($A$-stable and $L$-stable).
- **Implicit Trapezoidal / Crank–Nicolson ($p=2$):** $y_{n+1} = y_n + \frac{h}{2}\big(f(t_n, y_n) + f(t_{n+1}, y_{n+1})\big)$ has $R_{\mathrm{TR}}(z) = \frac{1 + z/2}{1 - z/2}$, which is $A$-stable (and energy-preserving on $i\mathbb{R}$), yet approaches $R_{\mathrm{TR}}(-\infty) = -1$, producing persistent sign-alternating $(-1)^n$ ringing when $|h\lambda| \gg 2$.

## 3. Linear Multistep Methods, BDF Schemes, and Dahlquist Barriers

**Backward Differentiation Formulas (BDF)** approximate $y'(t_{n+1})$ via a backward interpolating polynomial through $y_{n+1}, y_n, \dots, y_{n+1-k}$:
- **BDF1 (Backward Euler):** $y_{n+1} - y_n = h f_{n+1}$ ($p = 1$, $A$- and $L$-stable).
- **BDF2:** $\frac{3}{2} y_{n+1} - 2 y_n + \frac{1}{2} y_{n-1} = h f_{n+1}$ ($p = 2$, $A$- and $L$-stable).
- **BDF3–BDF6:** $A(\alpha)$-stable on wedges $|\arg(-z)| < \alpha$ ($\alpha \approx 86^\circ, 73^\circ, 52^\circ, 18^\circ$); **BDF$k$ for $k \ge 7$ is zero-unstable** and diverges for every $h > 0$.

Dahlquist's second barrier proves that no $A$-stable linear multistep method can exceed order $p = 2$, and among order-$2$ $A$-stable linear multistep schemes, the trapezoidal rule has the smallest truncation error constant. Implicit Runge–Kutta methods such as Radau IIA overcome this barrier, delivering arbitrary order $2s - 1$ alongside $L$-stability at the expense of coupled $s n \times s n$ stage Newton solves.

## 4. First-Principles Derivation

### A. Dahlquist Linear Stability Function $R(z)$ and Explicit Stability Boundary

Diagonalize a constant-coefficient linear system $y' = J y$ into decoupled scalar modes $u_i' = \lambda_i u_i$. Every linear mode reduces to Dahlquist's test equation $y' = \lambda y$, whose exact solution advances over step $h$ by $y(t_n + h) = e^z y(t_n)$ with dimensionless complex step $z = h\lambda \in \mathbb{C}$.

For any $s$-stage Runge–Kutta method $(A, b, c)$, applying the stage equations to $f(t, y) = \lambda y$ gives vector $K = \lambda (y_n \mathbf{1} + h A K) \implies (I - z A) K = \lambda y_n \mathbf{1}$. Substituting into $y_{n+1} = y_n + h b^T K$ yields the universal rational stability function:

$$R(z) = 1 + z\,b^T (I - z A)^{-1} \mathbf{1}.$$

- **Explicit RK ($A$ strictly lower-triangular):** Because $A$ is nilpotent ($A^s = 0$), $(I - z A)^{-1} = \sum_{m=0}^{s-1} z^m A^m$ is a finite **polynomial** of degree at most $s$. By the fundamental theorem of algebra, every non-constant polynomial satisfies $\lim_{|z|\to\infty} |R(z)| = \infty$. Hence **no explicit Runge–Kutta method can ever be $A$-stable**: its stability region $\mathcal{S} = \{z : |R(z)| \le 1\}$ is necessarily compact! For Forward Euler ($R(z) = 1 + z$), $|1 + z| \le 1$ is the closed unit disk centered at $-1$, intersecting the negative real axis on $[-2, 0]$. For classical RK4, $R(z) = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}$ crosses $R(z) = +1$ at $z = 0$ and again at $z \approx -2.785294$, bounding $h \le 2.785294 / |\lambda_{\max}|$.

### B. Proof of $A$-Stability and $L$-Stability for Backward Euler and BDF2

**Backward Euler ($p = 1$):** Solving $y_{n+1} = y_n + z y_{n+1}$ gives $R_{\mathrm{BE}}(z) = (1 - z)^{-1}$. Writing $z = \alpha + i\beta$ with $\alpha = \operatorname{Re}(z) \le 0$:

$$|1 - z|^2 = (1 - \alpha)^2 + \beta^2 \ge (1 - \alpha)^2 \ge 1 \implies |R_{\mathrm{BE}}(z)| = \frac{1}{|1 - z|} \le 1 \quad \forall\,\operatorname{Re}(z) \le 0,$$

proving $A$-stability. Taking $\alpha \to -\infty$ yields $|R_{\mathrm{BE}}(z)| \le (1 - \alpha)^{-1} \to 0$, proving $L$-stability. By contrast, for the Trapezoidal rule $R_{\mathrm{TR}}(z) = \frac{2 + z}{2 - z}$, $|2 + \alpha + i\beta|^2 - |2 - \alpha - i\beta|^2 = 8\alpha \le 0$ proves $A$-stability, yet $\lim_{\alpha \to -\infty} R_{\mathrm{TR}}(\alpha) = -1 \neq 0$, disproving $L$-stability.

**Two-Step BDF2 ($p = 2$):** Differentiating the quadratic interpolant through $(t_{n-1}, y_{n-1})$, $(t_n, y_n)$, $(t_{n+1}, y_{n+1})$ at $t_{n+1}$ yields $\frac{3}{2} y_{n+1} - 2 y_n + \frac{1}{2} y_{n-1} = h f(t_{n+1}, y_{n+1})$. Applying BDF2 to $y' = \lambda y$ and seeking geometric solutions $y_n = r^n$ gives the characteristic polynomial:

$$\left(\frac{3}{2} - z\right) r^2 - 2 r + \frac{1}{2} = 0.$$

1. **Zero-stability ($z = 0$):** $\frac{3}{2} r^2 - 2 r + \frac{1}{2} = \frac{1}{2}(3r - 1)(r - 1) = 0$ has simple principal root $r_1 = 1$ and damped parasitic root $r_2 = \frac{1}{3}$ ($|r_2| < 1$), confirming zero-stability.
2. **$A$-stability via boundary locus:** Setting $r = e^{i\theta}$ ($\theta \in [0, 2\pi]$) solves for the stability boundary $z(\theta) = \frac{3}{2} - 2 e^{-i\theta} + \frac{1}{2} e^{-2i\theta}$. Taking the real part using $\cos 2\theta = 2\cos^2\theta - 1$ gives:
   $$\operatorname{Re}\big(z(\theta)\big) = \frac{3}{2} - 2\cos\theta + \frac{1}{2}(2\cos^2\theta - 1) = 1 - 2\cos\theta + \cos^2\theta = (1 - \cos\theta)^2 \ge 0.$$
   Because the entire stability boundary lies in the *right* half-plane $\operatorname{Re}(z) \ge 0$ and the roots satisfy $|r| < 1$ inside $\operatorname{Re}(z) < 0$, every $z$ with $\operatorname{Re}(z) \le 0$ is stable, proving **$A$-stability**!
3. **$L$-stability at extreme stiffness:** Examining the discriminant $\Delta(z) = (-2)^2 - 4(\frac{3}{2} - z)(\frac{1}{2}) = 1 + 2z$, for every real $z < -\frac{1}{2}$ the roots form a complex conjugate pair whose squared modulus follows directly from Vieta's product:
   $$|r_{1,2}(z)|^2 = r_1 r_2 = \frac{1/2}{3/2 - z} = \frac{1}{3 - 2z} \implies |r_{1,2}(z)| = \frac{1}{\sqrt{3 - 2z}}.$$
   As $z \to -\infty$, $|r_{1,2}(z)| \sim |2z|^{-1/2} \to 0$, proving **strict $L$-stability** (unlike Crank–Nicolson's $-1$ limit)!

### C. Stiffness Ratio and Explicit-vs.-Implicit Step-Count Divergence

Consider a two-timescale linear system with eigenvalues $\lambda_{\mathrm{fast}} < \lambda_{\mathrm{slow}} < 0$ and stiffness ratio $S = |\lambda_{\mathrm{fast}}| / |\lambda_{\mathrm{slow}}| \gg 1$. Resolving the slow solution over horizon $T = c / |\lambda_{\mathrm{slow}}|$ (for $c \sim 5$ decay constants) to relative accuracy $\varepsilon$ with a $p$-th order implicit $L$-stable solver requires accuracy step $h_{\mathrm{acc}} \approx \varepsilon^{1/p} / |\lambda_{\mathrm{slow}}|$, taking $N_{\mathrm{imp}} \approx c\,\varepsilon^{-1/p}$ steps—completely **independent of $S$**! By contrast, an explicit solver with real stability radius $r_{\mathrm{stab}}$ ($2$ for FE/RK2, $2.785$ for RK4) is capped at $h_{\mathrm{exp}} \le r_{\mathrm{stab}} / |\lambda_{\mathrm{fast}}|$, requiring

$$N_{\mathrm{exp}} \ge \frac{T}{h_{\mathrm{exp}}} = \frac{c}{r_{\mathrm{stab}}}\,\frac{|\lambda_{\mathrm{fast}}|}{|\lambda_{\mathrm{slow}}|} = \frac{c}{r_{\mathrm{stab}}}\,S$$

steps—scaling linearly with the stiffness ratio $S$. When $S = 10^6$, implicit BDF2 can finish in $\sim 100$ linear solves while explicit RK4 burns over $1.8 \times 10^6$ steps.

## 5. Quantitative Scaling & Regime Comparison

| ODE Integrator | Order $p$ | Stability Class | Behavior as $z \to -\infty$ | Per-Step Algebra | Stiff Performance |
| --- | --- | --- | --- | --- | --- |
| Forward Euler / RK4 | $1$ / $4$ | Bounded explicit | $|R(z)| \to \infty$ | Explicit evaluations only | Fails unless $h \lesssim r_{\mathrm{stab}} / |\lambda_{\max}|$ |
| Backward Euler (BDF1) | $1$ | $A$-stable & $L$-stable | $R(z) \sim -1/z \to 0$ | $1$ nonlinear solve ($n \times n$) | Robust monotonic damping; low order |
| Trapezoidal / Crank–Nicolson | $2$ | $A$-stable (not $L$-stable) | $R(z) \to -1$ | $1$ nonlinear solve ($n \times n$) | Ringing $(-1)^n$ on under-resolved fast modes |
| BDF2 | $2$ | $A$-stable & $L$-stable | $|r(z)| = (3 - 2z)^{-1/2} \to 0$ | $1$ nonlinear solve ($n \times n$) | Gold standard for strongly stiff $p = 2$ solves |
| BDF3–BDF5 | $3\text{–}5$ | $A(\alpha)$-stable ($\alpha < 90^\circ$) | $|r(z)| \to 0$ on $\mathbb{R}_-$ | $1$ nonlinear solve ($n \times n$) | Excellent for dissipative stiff systems; weak on pure $i\mathbb{R}$ |
| Radau IIA ($s = 3$) | $5$ | $A$-stable & $L$-stable | $R(z) \to 0$ | Coupled $3n \times 3n$ Newton | High accuracy even on stiff oscillatory / DAE systems |

## 6. Worked Example: Stiff Decay, Trapezoidal Ringing, and Nonlinear Newton Step

1. **Backward Euler vs. Trapezoidal amplification at $z = h\lambda = -40$:**
   - Backward Euler: $R_{\mathrm{BE}}(-40) = \frac{1}{1 - (-40)} = \frac{1}{41} \approx +0.02439$ (strong monotonic damping).
   - Trapezoidal: $R_{\mathrm{TR}}(-40) = \frac{1 - 20}{1 + 20} = -\frac{19}{21} \approx -0.90476$ (slowly decaying sign-alternating oscillation).
   - Forward Euler: $R_{\mathrm{FE}}(-40) = 1 - 40 = -39.0$ (catastrophic divergence).
2. **Stiffness ratio and explicit step waste:** Consider $y_1' = -1000 y_1 + y_2$, $y_2' = -0.5 y_2$ on $[0, 10]$ with eigenvalues $\lambda_1 = -1000$ and $\lambda_2 = -0.5$. The stiffness ratio is $S = 1000 / 0.5 = 2000$. Forward Euler requires $h \le 2/1000 = 0.002$ ($5000$ steps to reach $t = 10$), whereas BDF2 resolves the slow mode to $O(10^{-3})$ at $h = 0.1$ ($100$ steps).
3. **Implicit nonlinear solve:** Applying Backward Euler ($h = 0.2$) to $y' = -y^2$ from $y_0 = 1.0$ solves $g(y_1) = y_1 + 0.2 y_1^2 - 1.0 = 0$. One Newton step from $y_1^{(0)} = 1.0$: $g(1.0) = 0.2$, $g'(1.0) = 1 + 0.4(1.0) = 1.4 \implies y_1^{(1)} = 1.0 - 0.2/1.4 \approx 0.85714$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Non-normal Jacobian transient amplification:** Even when all eigenvalues satisfy $\operatorname{Re}(\lambda_i) < 0$, strongly non-normal Jacobians can exhibit transient growth before decay; linear eigenvalue stiffness ratios alone can understate sensitivity to step size.
2. **Nonlinear Newton divergence inside implicit steps:** Solving $G(y_{n+1}) = y_{n+1} - h\gamma f(t_{n+1}, y_{n+1}) - \psi_n = 0$ requires factoring $(I - h\gamma J)$; if $h$ is too large or $J$ is stale/inaccurate, Newton fails to converge even though linear stability allows arbitrarily large $h$.
3. **Order reduction in stiff Runge–Kutta and BDF startup:** Strongly stiff time-dependent forcing ($y' = \lambda(y - \phi(t)) + \phi'(t)$) can drop high-order implicit RK accuracy down to stage order $q < p$, while BDF2–BDF5 require accurate one-step startup (typically BDF1/Radau) so initial step error does not pollute subsequent steps.
4. **High-order BDF failure on lightly damped oscillations:** Because BDF3–BDF5 exclude wedges near the imaginary axis ($\alpha < 90^\circ$), lightly damped mechanical or electrical oscillators with eigenvalues near $\pm i\omega$ can grow artificially unstable under BDF4/BDF5 despite being physically stable.

All stiff ODE benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
