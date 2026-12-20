# BIBO vs. Internal Stability and the Routh-Hurwitz Criterion

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. BIBO Stability, Asymptotic Stability, and Internal Stability

An LTI system with proper rational transfer function $T(s)$ is **Bounded-Input, Bounded-Output (BIBO) stable** if and only if its impulse response is absolutely integrable ($\int_0^\infty |h(t)|\,dt < \infty$), which holds if and only if every **un-canceled** pole of $T(s)$ lies strictly in the open left half-plane ($\mathrm{Re}(s) < 0$).

However, inspecting only the command-to-output transfer function $T_{yr}(s) = \frac{G_c G_p}{1 + G_c G_p}$ fails catastrophically whenever a compensator attempts to cancel an unstable plant pole or zero! A feedback loop is **internally stable** if and only if every transfer function from external injections $(r, d_u, d_y)$ to internal signals $(y, u)$ is BIBO stable. Summarizing the **Gang of Four** from $(R, D_u)$ to $(Y, U)$ in unity feedback:

$$\begin{bmatrix} Y(s) \\ U(s) \end{bmatrix} = \frac{1}{1 + G_c(s)G_p(s)} \begin{bmatrix} G_c(s)G_p(s) & G_p(s) \\ G_c(s) & -G_c(s)G_p(s) \end{bmatrix} \begin{bmatrix} R(s) \\ D_u(s) \end{bmatrix}.$$

All four entries (together with $S = \frac{1}{1 + G_c G_p}$) are simultaneously BIBO stable if and only if the **closed-loop characteristic polynomial** $D_{cl}(s) = N_c(s)N_p(s) + D_c(s)D_p(s)$—formed from coprime polynomial factorizations $G_c = N_c / D_c$ and $G_p = N_p / D_p$ *without* canceling common factors between $G_c$ and $G_p$—is strictly Hurwitz (all roots in $\mathrm{Re}(s) < 0$).

## 2. First-Principles Derivation: Cauchy Argument Principle, Routh Array, Auxiliary Symmetry, and Cancellation Failure

### 2.1 From Cauchy's Argument Principle to the Routh–Hurwitz Recursion

Let $P(s) = a_n s^n + a_{n-1} s^{n-1} + \cdots + a_1 s + a_0$ ($a_n > 0$) be a real polynomial with no roots on the imaginary axis. Factor $P(s) = a_n \prod_{k=1}^n (s - r_k)$. As $s = j\omega$ sweeps upward along the entire imaginary axis from $\omega = -\infty$ to $\omega = +\infty$:
- Each **LHP root** ($\mathrm{Re}(r_k) < 0$) increases $\arg(j\omega - r_k)$ from $-\pi/2$ to $+\pi/2$, contributing a net phase change of $+\pi$.
- Each **RHP root** ($\mathrm{Re}(r_k) > 0$) decreases $\arg(j\omega - r_k)$ from $+3\pi/2$ to $+\pi/2$, contributing a net phase change of $-\pi$.

If $P(s)$ has $n_-$ LHP roots and $n_+$ RHP roots ($n_- + n_+ = n$), Cauchy's Argument Principle gives the exact total phase change along the imaginary axis:

$$\Delta_{\omega: -\infty \to +\infty} \arg P(j\omega) = (n_- - n_+)\pi.$$

Therefore $P(s)$ is strictly Hurwitz ($n_+ = 0$) if and only if $\arg P(j\omega)$ increases monotonically by $+n\pi$ as $\omega$ runs from $-\infty$ to $+\infty$. Decompose $P(j\omega) = U(\omega) + j V(\omega)$ into its real (even-index) and imaginary (odd-index) parts, which correspond directly to the first two rows of the Routh table:

$$P(s) = P_0(s) + P_1(s), \qquad P_0(s) = a_n s^n + a_{n-2} s^{n-2} + \cdots, \qquad P_1(s) = a_{n-1} s^{n-1} + a_{n-3} s^{n-3} + \cdots.$$

For $\arg P(j\omega)$ to advance strictly counter-clockwise through $n$ quadrants (the **Hermite–Biehler interlacing theorem**), the roots of $P_0(j\omega) = 0$ and $P_1(j\omega) = 0$ must all be real, simple, and strictly interlaced, and the **Cauchy index** of the rational ratio $P_1(j\omega)/P_0(j\omega)$ must equal $n$. Performing one step of Euclidean polynomial division eliminates the highest power $s^n$ from $P_0(s)$ using $P_1(s)$:

$$P_2(s) = P_0(s) - \frac{a_n}{a_{n-1}} s\,P_1(s) = \left(a_{n-2} - \frac{a_n a_{n-3}}{a_{n-1}}\right)s^{n-2} + \left(a_{n-4} - \frac{a_n a_{n-5}}{a_{n-1}}\right)s^{n-4} + \cdots.$$

Look at those remainder coefficients:

$$b_1 = \frac{a_{n-1}a_{n-2} - a_n a_{n-3}}{a_{n-1}}, \qquad b_2 = \frac{a_{n-1}a_{n-4} - a_n a_{n-5}}{a_{n-1}}!$$

They are *identically* the Routh array's $s^{n-2}$ row! Iterating this Sturm–Euclidean reduction $P_{k+1}(s) = P_{k-1}(s) - \frac{c_{k-1}}{c_k} s\,P_k(s)$ reduces the polynomial degree by one at each step while preserving the Sturm sign-variation count across $\omega \in (-\infty, \infty)$. By Sturm's theorem, the net number of RHP roots $n_+$ equals the exact number of sign changes in the sequence of leading coefficients $\{c_0, c_1, c_2, \dots, c_n\}$—the **first column of the Routh array**!

For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, the first column is $\{1,\; a_2,\; (a_2 a_1 - a_0)/a_2,\; a_0\}$, proving that all roots lie strictly in the open LHP iff $a_2 > 0$, $a_0 > 0$, and $a_2 a_1 > a_0$.

### 2.2 Special Zero-Row Symmetry Proof and the Auxiliary Polynomial

Two degeneracies interrupt the Euclidean division $c_{k-1}/c_k$:
1. **Zero pivot in column 1 with nonzero trailing entries:** Replacing the zero by $\epsilon > 0$ perturbs the Sturm sequence infinitesimally without crossing the imaginary axis, so $\lim_{\epsilon \to 0^+}$ preserves the exact sign-change count $n_+$.
2. **Entire row of zeros ($P_{k+1}(s) \equiv 0$):** The preceding nonzero row $A(s) = P_k(s)$ is the greatest common divisor of $P_0(s)$ and $P_1(s)$ and divides $P(s)$ evenly. Because $A(s)$ contains only even (or only odd) powers of $s$, it obeys exact origin symmetry $A(-s) = (-1)^{\deg A} A(s) \implies A(r) = 0 \iff A(-r) = 0$. Combined with conjugate symmetry, roots of $A(s)$ form symmetric sets ($\pm j\omega$, $\pm r$, or quadruples $\pm\sigma \pm j\omega$). Substituting $A'(s) = dA/ds$ for the zero row corresponds to the perturbation $A(s) + \epsilon s A'(s)$, shifting every root by $\delta r_i = -\epsilon r_i$ so the remaining Sturm sign changes still count strictly RHP roots of $A(s)$ while the roots of $A(s) = 0$ yield exact $j\omega$-axis crossings.

### 2.3 Proof That Unstable Pole-Zero Cancellation Destroys Internal Stability

Suppose an unstable plant $G_p(s) = \frac{N_p(s)}{(s - p)\tilde{D}_p(s)}$ ($p > 0$) is placed in series with a controller containing an exact matching zero $G_c(s) = \frac{(s - p)\tilde{N}_c(s)}{D_c(s)}$. Evaluating the reference-to-output transfer function naively cancels $(s - p)$:

$$T_{yr}(s) = \frac{G_c G_p}{1 + G_c G_p} = \frac{\tilde{N}_c N_p}{D_c \tilde{D}_p + \tilde{N}_c N_p},$$

which can appear completely stable! Now evaluate the load-disturbance-to-output transfer function in the Gang of Four *without* dropping common factors from $D_{cl}(s) = (s - p)\bigl(D_c\tilde{D}_p + \tilde{N}_c N_p\bigr)$:

$$T_{y d_u}(s) = \frac{G_p(s)}{1 + G_c(s)G_p(s)} = \frac{N_p(s) D_c(s)}{(s - p)\bigl(D_c(s)\tilde{D}_p(s) + \tilde{N}_c(s)N_p(s)\bigr)}.$$

The unstable factor $(s - p)$ survives un-canceled in the denominator! Any infinitesimal load disturbance $d_u(t)$ or nonzero initial condition excites the unbounded exponential mode $e^{+pt}$, saturating or destroying the plant even while $T_{yr}(s)$ looks benign. Similarly, canceling an unstable plant zero with an unstable controller pole leaves $(s - z)$ un-canceled inside $T_{u r}(s) = \frac{G_c}{1 + G_c G_p}$, blowing up the actuator command $u(t)$.

## 3. Quantitative Scaling & Regime Comparison Table

| Polynomial / Routh Structure | First-Column / Algebraic Criterion | Root Geometry in $s$-Plane | Closed-Loop Time Behavior | Engineering Margin Strategy |
| --- | --- | --- | --- | --- |
| Strict Hurwitz polynomial | All $n + 1$ entries of col. 1 strictly $> 0$ | All $n$ roots in $\mathrm{Re}(s) < 0$ | Exponentially decaying transients | Verify $\alpha$-shift via $s = \tilde{s} - \alpha$ |
| Cubic $s^3 + a_2 s^2 + a_1 s + a_0$ | $a_2, a_1, a_0 > 0$ and $a_2 a_1 > a_0$ | All roots in open LHP | Stable for $0 < a_0 < a_2 a_1$ | Boundary $a_0 = a_2 a_1$ oscillates at $\omega = \sqrt{a_1}$ |
| Zero pivot only ($c_k = 0$, row $\neq 0$) | Replace $0 \to \epsilon > 0$, evaluate $\epsilon \to 0^+$ | At least one RHP root (sign flip guaranteed) | Exponentially diverging | Never interpret zero pivot as marginal stability |
| Entire zero row ($A(s) = P_k(s)$) | Roots of $A(s) = 0$ divide $P(s)$; replace by $A'(s)$ | Symmetric roots ($\pm j\omega$, $\pm r$, or quadruples) | Sustained oscillation if simple $\pm j\omega$, unstable if repeated or $\pm r$ | Directly yields exact critical gain $K_{\text{crit}}$ and $\omega_{\text{cross}}$ |
| Shifted Hurwitz ($s = \tilde{s} - \alpha$) | Routh col. 1 of $P(\tilde{s} - \alpha)$ all $> 0$ | All roots left of $\mathrm{Re}(s) = -\alpha$ | Guarantees $t_{s,2\%} \lesssim 4/\alpha$ | Converts algebraic stability into decay-rate bound |
| RHP pole-zero cancellation | Common RHP factor in $N_c D_p$ or $N_p D_c$ | Hidden unstable factor in $D_{cl}(s)$ | Unbounded internal signal $u(t)$ or $y_d(t)$ | Strictly forbidden in feedback synthesis |

## 4. Worked Example: Parametric Stability Window, Auxiliary Frequency, and $\alpha$-Shift

Consider a synthetic feedback loop with characteristic polynomial $P(s) = s^3 + 6s^2 + 11s + (6 + K) = 0$ for real gain $K$. Necessary positivity requires $6 + K > 0 \implies K > -6$. Constructing the Routh array:
- Row $s^3$: $[1,\; 11]$
- Row $s^2$: $[6,\; 6 + K]$
- Row $s^1$: $\left[\frac{6(11) - 1(6 + K)}{6},\; 0\right] = \left[\frac{60 - K}{6},\; 0\right]$
- Row $s^0$: $[6 + K]$

Every first-column entry is strictly positive if and only if $-6 < K < 60$. At the upper stability boundary $K = 60$, row $s^1$ becomes an **entire row of zeros**. Forming the auxiliary polynomial from row $s^2$ gives $A(s) = 6s^2 + (6 + 60) = 6s^2 + 66 = 0$, revealing the exact sustained oscillation frequency $\omega = \sqrt{11} = 3.3166\text{ rad/s}$ (indeed, $P(s) = (s + 6)(s^2 + 11)$ at $K = 60$).

To enforce a relative stability margin $\mathrm{Re}(s) < -1.0$ (settling envelope faster than $4\text{ s}$) on a higher-damped plant $Q(s) = s^3 + 11s^2 + 38s + (40 + K)$, substitute $s = \tilde{s} - 1$:

$$Q(\tilde{s} - 1) = (\tilde{s} - 1)^3 + 11(\tilde{s} - 1)^2 + 38(\tilde{s} - 1) + 40 + K = \tilde{s}^3 + 8\tilde{s}^2 + 19\tilde{s} + (12 + K).$$

Applying the cubic Routh inequality $8 \times 19 > 12 + K$ caps the gain at $K < 140.0$ for $\mathrm{Re}(s) < -1.0$, well below the unshifted instability limit $11 \times 38 - 40 = 378.0$.

## 5. Model Breakdown & Physical Confounders

1. **Infinite-dimensional time delays:** Transport latency $e^{-s\tau_d}$ produces quasi-polynomials with infinitely many roots, requiring Nyquist analysis or bounded Padé approximants rather than raw Routh tables.
2. **Wilkinson coefficient fragility:** For high-degree polynomials ($n \ge 6$), small physical parameter drift can shift nominally Hurwitz roots into the RHP unless Kharitonov bounds or frequency-domain $M_s$ margins are verified.
3. **Binary stability hides margin collapse:** Confirming $K < 60$ does not reveal that damping and phase margin have already collapsed by $K = 55$.
4. **Inexact cancellation under drift:** A perturbed zero $(s - p - \delta)$ never removes an unstable plant pole; it leaves a closed-loop pole adjacent to $+p$ that still destabilizes internal states.

All polynomials and worked stability margins here are original synthetic educational exercises with no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
