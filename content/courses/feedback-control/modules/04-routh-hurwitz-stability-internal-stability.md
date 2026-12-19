# BIBO vs. Internal Stability and the Routh-Hurwitz Criterion

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. BIBO Stability, Asymptotic Stability, and Internal Stability

An LTI system with proper transfer function $T(s)$ is **Bounded-Input, Bounded-Output (BIBO) stable** if and only if its impulse response is absolutely integrable ($\int_0^\infty |h(t)|\,dt < \infty$), which holds if and only if every **un-canceled** pole of $T(s)$ lies strictly in the open left half-plane ($\text{Re}(s) < 0$).

However, checking only the reference-to-output transfer function $T_{yr}(s) = \frac{G_c G_p}{1 + G_c G_p}$ is dangerous when a controller attempts to cancel an unstable plant pole or zero! A feedback loop is **internally stable** if and only if all four closed-loop transfer functions in the Gang of Four—from $(r, d)$ to $(y, u)$—are BIBO stable:

$$\begin{bmatrix} Y(s) \\ U(s) \end{bmatrix} = \frac{1}{1 + G_c(s)G_p(s)} \begin{bmatrix} G_c(s)G_p(s) & G_p(s) \\ G_c(s) & -G_c(s)G_p(s) \end{bmatrix} \begin{bmatrix} R(s) \\ D(s) \end{bmatrix}.$$

Equivalently, the **closed-loop characteristic polynomial** $D_{cl}(s) = N_c(s)N_p(s) + D_c(s)D_p(s)$ must have all roots in the open left half-plane. Any unstable pole-zero cancellation between $G_c(s)$ and $G_p(s)$ leaves an unstable factor in $D_{cl}(s)$ that blows up in $U(s)$ or $Y_d(s)$ under the smallest disturbance or initial condition.

## 2. The Routh-Hurwitz Stability Criterion

For a real characteristic polynomial $P(s) = a_n s^n + a_{n-1} s^{n-1} + \cdots + a_1 s + a_0$ with $a_n > 0$:
1. **Necessary condition:** Every coefficient $a_k$ must exist and have the same strict sign ($a_k > 0$ for all $k$). Missing or non-positive coefficients immediately guarantee at least one root with $\text{Re}(s) \ge 0$.
2. **Sufficient condition (Routh array):** Construct rows from $s^n$ down to $s^0$. Row $s^n$ holds $(a_n, a_{n-2}, a_{n-4}, \dots)$ and row $s^{n-1}$ holds $(a_{n-1}, a_{n-3}, a_{n-5}, \dots)$. Each subsequent entry is computed as the negative $2 \times 2$ determinant divided by the pivot directly above in column 1:

$$b_1 = \frac{a_{n-1}a_{n-2} - a_n a_{n-3}}{a_{n-1}}, \qquad b_2 = \frac{a_{n-1}a_{n-4} - a_n a_{n-5}}{a_{n-1}}.$$

Provided no special row zero occurs, the number of **sign changes** in the first column equals the exact number of roots strictly in the open right half-plane ($\text{Re}(s) > 0$). For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open LHP iff $a_2 > 0$, $a_0 > 0$, and $a_2 a_1 > a_0$.

## 3. Routh Array Special Cases: Zero Pivot and Whole Zero Row

Two algebraic degeneracies require exact handling:
- **Zero only in column 1 (other entries nonzero):** Replace the zero pivot by a small positive parameter $\epsilon > 0$, complete the array symbolically, and evaluate signs as $\epsilon \to 0^+$. Sign changes in column 1 still count RHP roots accurately.
- **Entire row of zeros:** This signals symmetric roots about the origin—either a conjugate imaginary pair $\pm j\omega$, real opposite pairs $\pm r$, or quadruple symmetry. Form the **auxiliary polynomial** $A(s)$ from the preceding nonzero row (using even or odd powers matching that row), differentiate $\frac{dA(s)}{ds}$, substitute its coefficients for the zero row, and continue. Crucially, the roots of $A(s) = 0$ are roots of $P(s)$ itself, directly yielding exact stability-boundary crossover frequencies $\omega$.

## 4. Worked Example: Parametric Stability Window and Imaginary Crossing

Consider a synthetic feedback loop with characteristic polynomial $P(s) = s^3 + 6s^2 + 11s + (6 + K) = 0$ for real gain $K$. Necessary conditions require $6 + K > 0 \implies K > -6$. Forming the Routh array:
- Row $s^3$: $[1,\; 11]$
- Row $s^2$: $[6,\; 6 + K]$
- Row $s^1$: $\left[\frac{6(11) - 1(6+K)}{6},\; 0\right] = \left[\frac{60 - K}{6},\; 0\right]$
- Row $s^0$: $[6 + K]$

Strict open-LHP stability requires every first-column entry positive: $-6 < K < 60$. At the upper stability boundary $K = 60$, row $s^1$ becomes an **entire row of zeros**! Forming the auxiliary polynomial from row $s^2$ gives $A(s) = 6s^2 + (6 + 60) = 6s^2 + 66 = 0$, revealing the exact sustained oscillation frequency $\omega = \sqrt{11} = 3.3166\text{ rad/s}$. Notice also that shifting the origin by $s = \tilde{s} - \alpha$ lets Routh-Hurwitz verify whether all roots satisfy a relative stability margin $\text{Re}(s) < -\alpha$.

## 5. Model Assumptions and Scope Boundaries

Routh-Hurwitz applies strictly to finite-degree polynomials with constant real coefficients; systems containing pure time delays $e^{-s\tau_d}$ have infinitely many poles and cannot be tested directly without Nyquist analysis or bounded Padé approximations. All examples are synthetic stability exercises with no physical commissioning claims.
