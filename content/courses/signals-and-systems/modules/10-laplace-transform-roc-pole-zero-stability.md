# Bilateral and Unilateral Laplace Transforms: Region of Convergence, Poles/Zeros, and Causal Stability

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical claims.

## 1. Bilateral vs. Unilateral Laplace Integrals and Regions of Convergence

The bilateral Laplace transform generalizes the CTFT to complex frequency $s = \sigma + j\omega$ by weighting $x(t)$ with $e^{-\sigma t}$:

$$X(s) = \int_{-\infty}^{\infty} x(t)\,e^{-s t}\,dt, \qquad \text{ROC} = \left\{s \in \mathbb{C} : \int_{-\infty}^{\infty} |x(t)| e^{-\sigma t}\,dt < \infty\right\}.$$

Because two distinct time signals—for example $e^{-a t} u(t)$ and $-e^{-a t} u(-t)$—share the identical algebraic fraction $\frac{1}{s + a}$, **an algebraic expression $X(s)$ is incomplete without its Region of Convergence (ROC)**. Key geometric rules govern the ROC of rational $X(s)$:
- The ROC consists of vertical strips parallel to the $j\omega$-axis containing **no poles**.
- Right-sided signals ($x(t) = 0$ for $t < t_0$) have right-half-plane ROCs $\text{Re}(s) > \sigma_{\max}$ lying to the right of the rightmost pole.
- Left-sided signals have left-half-plane ROCs $\text{Re}(s) < \sigma_{\min}$ lying to the left of the leftmost pole.
- Two-sided signals produce bounded vertical strips $\sigma_1 < \text{Re}(s) < \sigma_2$, or empty ROC if $\sigma_1 \ge \sigma_2$.

An LTI system $H(s)$ is **BIBO stable** if and only if its ROC includes the imaginary axis $\text{Re}(s) = 0$ (where $H(j\omega)$ exists). Combining causality (ROC right of rightmost pole) with BIBO stability yields the canonical theorem: **a causal rational LTI system is BIBO stable if and only if all of its poles lie strictly in the open left-half plane ($\text{Re}(p_k) < 0$)**.

## 2. Unilateral Laplace Transform for Initial-Value Problems (IVPs)

For causal signals starting at $t = 0^-$, the unilateral Laplace transform $X_+(s) = \int_{0^-}^{\infty} x(t) e^{-s t}\,dt$ incorporates initial conditions directly via integration by parts:

$$\mathcal{L}_+\{x'(t)\} = s X_+(s) - x(0^-), \qquad \mathcal{L}_+\{x''(t)\} = s^2 X_+(s) - s x(0^-) - x'(0^-).$$

Resolving partial fractions breaks total response cleanly into zero-input (initial state) and zero-state (forced) components without guessing homogeneous constants.

## 3. Initial-Value and Final-Value Theorems

Provided $x(t)$ contains no impulses at $t = 0$ and $X_+(s)$ is strictly proper, the **Initial-Value Theorem** gives $x(0^+) = \lim_{s\to\infty} s X_+(s)$. Provided **all poles of $s X_+(s)$ lie strictly in the open left-half plane** (with at most one simple pole of $X_+(s)$ at $s = 0$), the **Final-Value Theorem (FVT)** yields:

$$\lim_{t\to\infty} x(t) = \lim_{s\to 0} s X_+(s).$$

Applying FVT blindly when $X_+(s)$ has $j\omega$-axis poles (such as $\frac{\omega_0}{s^2 + \omega_0^2}$ for $\sin(\omega_0 t)$) or right-half-plane poles produces false finite numbers for oscillating or diverging responses!

## 4. Worked Example: Two-Sided ROC, FVT, and Unilateral IVP

1. **Two-Sided Bilateral Inversion:** Let $H(s) = \frac{4}{s + 3} - \frac{2}{s - 5}$ with ROC $-3 < \text{Re}(s) < 5$. Because the ROC lies right of $s = -3$ and left of $s = 5$, $h(t) = 4 e^{-3t} u(t) + 2 e^{5t} u(-t)$, which is non-causal yet BIBO stable ($0 \in (-3, 5)$). At $t = -0.2\text{ s}$, $h(-0.2) = 2 e^{-1} \approx 0.7358$.
2. **Causal FVT:** For $H(s) = \frac{10(s + 3)}{(s + 1)(s + 6)}$ driven by unit step $X(s) = 1/s$, poles of $s Y(s) = H(s)$ are $-1, -6$ (strict LHP), so $y(\infty) = H(0) = 30 / 6 = 5.0$.
3. **Unilateral IVP:** Solve $y'' + 4 y' + 3 y = 0$ with $y(0^-) = 2$, $y'(0^-) = 0$:
   $$Y_+(s) = \frac{2s + 8}{(s + 1)(s + 3)} = \frac{3}{s + 1} - \frac{1}{s + 3} \implies y(t) = \left(3 e^{-t} - e^{-3t}\right) u(t).$$

## 5. Model Assumptions and Scope Boundaries

Rational transfer functions assume lumped, finite-order linear differential models without pure transport delays $e^{-s T_d}$ (whose transcendental poles require Padé approximations or Nyquist contour criteria). Always verify pole locations in the open left-half plane before invoking the Final-Value Theorem.
