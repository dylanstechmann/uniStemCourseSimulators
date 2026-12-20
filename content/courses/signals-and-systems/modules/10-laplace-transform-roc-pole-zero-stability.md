# Bilateral and Unilateral Laplace Transforms: Region of Convergence, Poles/Zeros, and Causal Stability

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. Bilateral vs. Unilateral Laplace Integrals and ROC Rules

The bilateral Laplace transform generalizes the CTFT to complex frequency $s = \sigma + j\omega$ by exponentially damping $x(t)$ with $e^{-\sigma t}$:

$$X(s) = \int_{-\infty}^{\infty} x(t)\,e^{-s t}\,dt, \qquad \mathrm{ROC} = \left\{s \in \mathbb{C} : \int_{-\infty}^{\infty} |x(t)| e^{-\sigma t}\,dt < \infty\right\}.$$

Because distinct time signals—such as $e^{-a t} u(t)$ ($\mathrm{Re}(s) > -a$) and $-e^{-a t} u(-t)$ ($\mathrm{Re}(s) < -a$)—share the identical algebraic expression $\frac{1}{s + a}$, **an algebraic rational function $X(s)$ is ambiguous without its Region of Convergence (ROC)**. For rational transforms, ROCs are open vertical strips parallel to the $j\omega$-axis containing no poles: right-half planes $\mathrm{Re}(s) > \sigma_{\max}$ for right-sided signals, left-half planes $\mathrm{Re}(s) < \sigma_{\min}$ for left-sided signals, and bounded strips $\sigma_1 < \mathrm{Re}(s) < \sigma_2$ for two-sided signals.

For causal initial-value problems starting at $t = 0^-$, the unilateral Laplace transform $X_+(s) = \int_{0^-}^{\infty} x(t)\,e^{-s t}\,dt$ incorporates pre-initial states directly without separately solving homogeneous constants.

## 2. Initial-Value and Final-Value Theorems

Provided $x(t)$ contains no impulses at $t = 0$ and $X_+(s)$ is strictly proper, the **Initial-Value Theorem (IVT)** gives $x(0^+) = \lim_{s\to\infty} s X_+(s)$. Provided **all poles of $s X_+(s)$ lie strictly in the open left-half plane** (equivalently, $X_+(s)$ has all poles in $\mathrm{Re}(s) < 0$ except at most one simple pole at $s = 0$), the **Final-Value Theorem (FVT)** yields:

$$\lim_{t\to\infty} x(t) = \lim_{s\to 0} s X_+(s).$$

Applying FVT blindly when $X_+(s)$ has imaginary-axis poles (such as $\frac{\omega_0}{s^2 + \omega_0^2}$ for $\sin(\omega_0 t)$) or right-half-plane poles yields meaningless finite numbers for oscillating or diverging signals.

## 3. First-Principles Derivation

### A. Integral Convergence and Vertical-Strip ROC Geometry Proof

Decompose the absolute convergence integral at $t = 0$ into causal ($t \ge 0$) and anti-causal ($t < 0$) halves, noting that $|e^{-s t}| = |e^{-(\sigma + j\omega) t}| = e^{-\sigma t}$ depends **solely on $\sigma = \mathrm{Re}(s)$**:

$$I(\sigma) = \int_{-\infty}^{\infty} |x(t)| e^{-\sigma t}\,dt = \underbrace{\int_{0}^{\infty} |x(t)| e^{-\sigma t}\,dt}_{I_+(\sigma)} + \underbrace{\int_{-\infty}^{0} |x(t)| e^{-\sigma t}\,dt}_{I_-(\sigma)}.$$

1. **Monotonicity of $I_+(\sigma)$:** Suppose $I_+(\sigma_1) < \infty$. For every $\sigma > \sigma_1$ and $t \ge 0$, $e^{-\sigma t} \le e^{-\sigma_1 t}$, so $I_+(\sigma) \le I_+(\sigma_1) < \infty$. Thus $I_+(\sigma)$ converges on an open right half-plane $\sigma > \sigma_+$, where $\sigma_+ = \inf\{\sigma : I_+(\sigma) < \infty\}$ is the abscissa of convergence.
2. **Monotonicity of $I_-(\sigma)$:** Suppose $I_-(\sigma_2) < \infty$. For every $\sigma < \sigma_2$ and $t \le 0$, $-\sigma t \le -\sigma_2 t$, so $e^{-\sigma t} \le e^{-\sigma_2 t}$ and $I_-(\sigma) \le I_-(\sigma_2) < \infty$. Thus $I_-(\sigma)$ converges on an open left half-plane $\sigma < \sigma_-$, where $\sigma_- = \sup\{\sigma : I_-(\sigma) < \infty\}$.
3. **Vertical-Strip Intersection:** Because $I(\sigma) < \infty$ iff both $I_+(\sigma) < \infty$ and $I_-(\sigma) < \infty$, the ROC is necessarily the intersection:
   $$\mathrm{ROC} = \left\{s \in \mathbb{C} : \sigma_+ < \mathrm{Re}(s) < \sigma_-\right\},$$
   a connected vertical strip independent of $\omega$ (or empty if $\sigma_+ \ge \sigma_-$). Moreover, wherever $I(\sigma) < \infty$, dominated convergence guarantees $X(s)$ is analytic (holomorphic) and finite, proving the ROC can **never contain any pole**; for rational $X(s)$, the strip boundaries $\sigma_+$ and $\sigma_-$ must pass directly through poles (or lie at $\pm\infty$).

### B. Interaction of Causality (Right-Sided ROC) and BIBO Stability ($j\omega$-Axis in ROC)

For an LTI system with rational transfer function $H(s) = \int_{-\infty}^{\infty} h(t) e^{-s t}\,dt$:
- **Causality constraint:** $h(t) = 0$ for $t < 0$ sets $I_-(\sigma) \equiv 0$, so $\sigma_- = +\infty$ and the ROC is strictly the open right half-plane to the right of the rightmost pole:
  $$\mathrm{ROC}_{\text{causal}} = \left\{s \in \mathbb{C} : \mathrm{Re}(s) > \max_k \mathrm{Re}(p_k)\right\}.$$
- **BIBO stability constraint:** From Module 3, BIBO stability holds iff $\int_{-\infty}^{\infty} |h(t)|\,dt < \infty$, which is identically the condition $I(\sigma = 0) < \infty$—i.e., **the imaginary axis $\mathrm{Re}(s) = 0$ lies strictly inside the ROC** (guaranteeing $H(j\omega) = \left.H(s)\right|_{s=j\omega}$ exists).

Intersecting these two geometric conditions proves two fundamental theorems simultaneously:
1. A **causal** rational LTI system is BIBO stable if and only if $\max_k \mathrm{Re}(p_k) < 0$ (all poles lie strictly in the open left-half plane).
2. A **non-causal** rational LTI system having poles in both half-planes (e.g., $p_1 = -3$ and $p_2 = +5$) can still be BIBO stable by choosing the two-sided strip ROC $-3 < \mathrm{Re}(s) < 5$, which contains $\mathrm{Re}(s) = 0$ (producing a causal decaying tail for $p_1$ and an anti-causal decaying tail for $p_2$). Conversely, if a rational system has a pole right on the $j\omega$-axis ($\mathrm{Re}(p_k) = 0$), **no** ROC can contain $\mathrm{Re}(s) = 0$, so no choice of causality makes it BIBO stable.

### C. Unilateral Initial-Condition Differentiation Theorem and FVT Proof

Integrate $\mathcal{L}_+\{x'(t)\} = \int_{0^-}^{\infty} x'(t)\,e^{-s t}\,dt$ by parts with $u = e^{-s t}$ ($du = -s e^{-s t}\,dt$) and $dv = x'(t)\,dt$ ($v = x(t)$), assuming $\mathrm{Re}(s)$ lies in the ROC so $\lim_{t\to\infty} x(t) e^{-s t} = 0$:

$$\mathcal{L}_+\{x'(t)\} = \Big[x(t) e^{-s t}\Big]_{0^-}^{\infty} + s \int_{0^-}^{\infty} x(t)\,e^{-s t}\,dt = s X_+(s) - x(0^-).$$

Applying the identity recursively to $x''(t) = (x')'(t)$ yields:

$$\mathcal{L}_+\{x''(t)\} = s \mathcal{L}_+\{x'(t)\} - x'(0^-) = s^2 X_+(s) - s x(0^-) - x'(0^-).$$

Using the **pre-initial** limit $0^-$ rather than $0^+$ is critical: any Dirac impulse $\alpha\,\delta(t)$ inside a forcing input $x(t)$ at $t = 0$ integrates cleanly inside $[0^-, \infty)$ and produces an instantaneous state jump $x(0^+) - x(0^-)$ automatically handled by $X_+(s)$.

To prove the **Final-Value Theorem**, note that $\mathcal{L}_+\{x'(t)\} = s X_+(s) - x(0^-)$. Taking $\lim_{s\to 0}$ inside the integral is valid by dominated convergence **only if** $x'(t)$ is integrable on $[0^-, \infty)$—equivalently, all poles of $s X_+(s)$ lie strictly in $\mathrm{Re}(s) < 0$ so every transient mode decays exponentially to zero:

$$\lim_{s \to 0} \left(s X_+(s) - x(0^-)\right) = \int_{0^-}^{\infty} x'(t)\,dt = \lim_{t \to \infty} x(t) - x(0^-) \implies \lim_{t \to \infty} x(t) = \lim_{s \to 0} s X_+(s).$$

When a pole lies on $\mathrm{Re}(s) = 0$ ($s = \pm j\omega_0$) or in $\mathrm{Re}(s) > 0$, $\lim_{t\to\infty} x(t)$ does not exist and exchanging $\lim_{s\to 0}$ with $\int_{0^-}^\infty$ fails completely.

## 4. Quantitative Scaling & Regime Comparison

| Pole Geometry & ROC Choice | Time-Domain Character | Causality | BIBO Stability | CTFT $H(j\omega)$ Existence |
| --- | --- | --- | --- | --- |
| All $\mathrm{Re}(p_k) < 0$; $\mathrm{Re}(s) > \sigma_{\max}$ | Decaying causal modes $e^{p_k t} u(t)$ | Causal | Stable ($0 \in \mathrm{ROC}$) | Exists everywhere on $j\omega$-axis |
| $\sigma_1 < 0 < \sigma_2$; $\sigma_1 < \mathrm{Re}(s) < \sigma_2$ | Two-sided decaying tails | Non-causal | Stable ($0 \in \mathrm{ROC}$) | Exists everywhere on $j\omega$-axis |
| Any $\mathrm{Re}(p_k) > 0$; $\mathrm{Re}(s) > \sigma_{\max}$ | Growing causal exponential | Causal | Unstable ($0 \notin \mathrm{ROC}$) | Does not converge |
| All $\mathrm{Re}(p_k) > 0$; $\mathrm{Re}(s) < \sigma_{\min}$ | Decaying anti-causal modes ($t < 0$) | Anti-causal | Stable ($0 \in \mathrm{ROC}$) | Exists everywhere on $j\omega$-axis |
| Simple pole at $s = \pm j\omega_0$ | Persistent undamped sinusoid | Either side | Unstable ($j\omega_0 \notin \mathrm{ROC}$) | Generalized Dirac impulses only |

## 5. Worked Example: Two-Sided ROC, Causal FVT, and Forced Unilateral IVP

1. **Two-Sided Bilateral Inversion:** For $H(s) = \frac{4}{s + 3} - \frac{2}{s - 5}$ with ROC $-3 < \mathrm{Re}(s) < 5$, $h(t) = 4 e^{-3t} u(t) + 2 e^{5t} u(-t)$ is non-causal yet BIBO stable ($0 \in (-3, 5)$), with $h(-0.2) = 2 e^{-1} \approx 0.7358$.
2. **Causal FVT & Homogeneous IVP:** For $H(s) = \frac{10(s + 3)}{(s + 1)(s + 6)}$ with unit step $X(s) = 1/s$, poles of $s Y(s) = H(s)$ are $-1, -6$ (strict LHP), so $y(\infty) = H(0) = 5.0$. Solving $y'' + 4 y' + 3 y = 0$ ($y(0^-) = 2, y'(0^-) = 0$) gives $Y_+(s) = \frac{2s + 8}{(s+1)(s+3)} = \frac{3}{s+1} - \frac{1}{s+3} \implies y(t) = (3 e^{-t} - e^{-3t}) u(t)$.
3. **Forced Unilateral IVP with Nonzero Initial States:** Solve $y'' + 5 y' + 6 y = 12 e^{-t} u(t)$ with $y(0^-) = 1.0$, $y'(0^-) = -1.0$:
   $$(s^2 + 5s + 6) Y_+(s) = s(1) + (-1) + 5(1) + \frac{12}{s + 1} = (s + 4) + \frac{12}{s + 1}.$$
   Factoring $s^2 + 5s + 6 = (s + 2)(s + 3)$ separates zero-input and zero-state responses:
   $$Y_+(s) = \underbrace{\left(\frac{2}{s + 2} - \frac{1}{s + 3}\right)}_{Y_{\text{zi}}(s)} + \underbrace{\left(\frac{6}{s + 1} - \frac{12}{s + 2} + \frac{6}{s + 3}\right)}_{Y_{\text{zs}}(s)} = \frac{6}{s + 1} - \frac{10}{s + 2} + \frac{5}{s + 3}.$$
   Inverting gives $y(t) = (6 e^{-t} - 10 e^{-2t} + 5 e^{-3t}) u(t)$, so at $t = 0.5\text{ s}$, $y(0.5) = 6 e^{-0.5} - 10 e^{-1.0} + 5 e^{-1.5} \approx 1.0760$.

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Unstable pole–zero cancellation hides internal divergence:** Algebraically canceling $(s - 2)/(s - 2)$ in $H(s)$ deletes the pole from the input–output transfer function, yet any nonzero initial condition or noise excites the unstable $e^{2t}$ state mode internally.
2. **Pure transport delays break rationality:** Transmission lines and acoustic propagation introduce $e^{-s T_d}$, which has infinitely many poles/essential singularities at infinity and requires Padé rational approximations or Nyquist contour analysis rather than finite partial fractions.
3. **Initial-condition jumps ($0^-$ vs. $0^+$) under impulsive drives:** Applying $0^+$ instead of $0^-$ drops impulsive excitation terms at $t = 0$ and violates conservation of charge or flux across switching events in RLC networks.
4. **FVT misapplication on lightly damped or marginally stable systems:** Resonators with poles at $s = \pm j\omega_0$ or hidden RHP poles yield finite numbers from $\lim_{s\to 0} s X_+(s)$ even though $x(t)$ never settles; always inspect every pole of $s X_+(s)$ first.

All transfer functions and initial-value models here are original synthetic teaching examples and make no physical control-system certification, hardware reliability, or clinical diagnostic claims.
