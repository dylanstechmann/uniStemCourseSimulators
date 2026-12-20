# Root Locus Construction Rules, Asymptotes, Breakaway Points, and Gain Tuning

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Characteristic Equation, Angle Condition, and Magnitude Condition

For a negative-feedback loop whose open-loop transfer function depends affinely on a scalar gain parameter $K \ge 0$, closed-loop poles are the roots of the characteristic equation $1 + K G(s)H(s) = 0$. Write $G(s)H(s) = \frac{N(s)}{D(s)}$ as a ratio of monic polynomials of degrees $m$ and $n$ ($n \ge m$), with finite zeros $z_1, \dots, z_m$ and finite poles $p_1, \dots, p_n$. Rearranging into $G(s)H(s) = -1/K$ decomposes the single complex equation into two exact scalar laws for every point $s \in \mathbb{C}$ on the positive-gain root locus ($K > 0$):

$$\text{Angle condition:} \quad \sum_{j=1}^{m} \angle(s - z_j) - \sum_{i=1}^{n} \angle(s - p_i) = (2k + 1)\,180^\circ \quad (k \in \mathbb{Z}),$$

$$\text{Magnitude condition:} \quad K = \frac{|D(s)|}{|N(s)|} = \frac{\prod_{i=1}^{n} |s - p_i|}{\prod_{j=1}^{m} |s - z_j|}.$$

Because $K > 0$ is real and positive, the angle condition *alone* defines the complete geometry of all $n$ root-locus branches in the $s$-plane; the magnitude condition then assigns the unique positive gain $K$ to each point along those branches. (For negative feedback parameter $K < 0$ or positive feedback, the angle condition shifts to $2k\cdot 180^\circ$, forming the complementary $0^\circ$ root locus.)

## 2. First-Principles Derivation: Asymptotes, Breakaway Points, Departure Angles, and $j\omega$-Crossings

### 2.1 Branch Endpoints and Real-Axis Segments

Rewriting $1 + K N(s)/D(s) = 0$ as $D(s) + K N(s) = 0$ shows by continuity of polynomial roots that as $K \to 0^+$, the $n$ closed-loop poles originate at the $n$ roots of $D(s) = 0$ (open-loop poles). Dividing by $K$ gives $\frac{1}{K}D(s) + N(s) = 0$, so as $K \to \infty$, $m$ branches converge to the $m$ roots of $N(s) = 0$ (finite open-loop zeros) while the remaining $r = n - m$ branches diverge to $|s| \to \infty$.

For any test point $s = \sigma \in \mathbb{R}$ on the real axis, every complex conjugate pole or zero pair contributes angles $\theta + (-\theta) = 0^\circ$ (net zero), every real pole or zero strictly to the left of $\sigma$ contributes $0^\circ$, and every real pole or zero strictly to the right of $\sigma$ contributes $+180^\circ$. Hence the angle condition $\sum \angle(s - z_j) - \sum \angle(s - p_i) \equiv 180^\circ \pmod{360^\circ}$ holds if and only if the **total count of open-loop real poles plus real zeros strictly to the right of $\sigma$ is odd**.

### 2.2 Asymptote Centroid and Angles via Laurent Expansion

When the relative degree $r = n - m > 0$, expand the monic polynomials $D(s)$ and $N(s)$ using Vieta's formulas for the sum of roots:

$$D(s) = s^n - \left(\sum_{i=1}^n p_i\right)s^{n-1} + \cdots, \qquad N(s) = s^m - \left(\sum_{j=1}^m z_j\right)s^{m-1} + \cdots.$$

Performing polynomial division for large $|s|$ gives the leading two terms of the Laurent expansion of $D(s)/N(s)$:

$$\frac{D(s)}{N(s)} = s^{r} - \left(\sum_{i=1}^n p_i - \sum_{j=1}^m z_j\right)s^{r-1} + \mathcal{O}(s^{r-2}).$$

Now compare this with the binomial expansion of $(s - \sigma_a)^r = s^r - r\sigma_a s^{r-1} + \mathcal{O}(s^{r-2})$. Matching the $s^{r-1}$ coefficients proves that for large $|s|$, $\frac{D(s)}{N(s)} = (s - \sigma_a)^r\bigl(1 + \mathcal{O}(s^{-2})\bigr)$ with exact real-axis **centroid**:

$$\sigma_a = \frac{\sum_{i=1}^{n} p_i - \sum_{j=1}^{m} z_j}{n - m}.$$

Notice that imaginary parts of conjugate poles and zeros cancel automatically, so $\sigma_a$ is always real. Substituting $(s - \sigma_a)^r = -K = K e^{j(2k+1)\pi}$ and taking the $r$-th root gives the $r = n - m$ straight-line **asymptote angles**:

$$\theta_k = \frac{(2k + 1)\,180^\circ}{n - m}, \qquad k = 0, 1, \dots, n - m - 1.$$

Crucially, for relative degree $r = n - m \ge 3$, at least two asymptotes point into the open right half-plane ($\pm 60^\circ$ for $r = 3$; $\pm 45^\circ$ for $r = 4$), proving that *every* plant with $n - m \ge 3$ eventually becomes closed-loop unstable at sufficiently high proportional gain $K$, regardless of how far left $\sigma_a$ lies!

### 2.3 Breakaway/Break-In Points via Multiple-Root Differentiation

A real-axis **breakaway** (two real poles colliding and departing as a conjugate pair) or **break-in** (conjugate pair arriving onto the real axis) occurs precisely where $P(s) = D(s) + K N(s) = 0$ possesses a **repeated root** of multiplicity $\ge 2$. By calculus, $s_b$ is a repeated root of $P(s)$ if and only if both $P(s_b) = 0$ and $P'(s_b) = 0$:

$$D(s_b) + K N(s_b) = 0, \qquad D'(s_b) + K N'(s_b) = 0.$$

Eliminating $K = -D(s_b)/N(s_b)$ yields the equivalent stationary-gain condition:

$$\frac{dK}{ds} = -\frac{d}{ds}\!\left(\frac{D(s)}{N(s)}\right) = -\frac{N(s)D'(s) - D(s)N'(s)}{N(s)^2} = 0 \iff N(s)D'(s) - D(s)N'(s) = 0.$$

Using logarithmic differentiation on $K(s) = -\prod (s - p_i)/\prod (s - z_j)$ gives the compact reciprocal-distance form $\sum_{i=1}^n \frac{1}{s_b - p_i} = \sum_{j=1}^m \frac{1}{s_b - z_j}$. Only roots $s_b$ lying on a valid positive-gain segment ($K(s_b) > 0$) are true breakaway/break-in points; roots yielding $K < 0$ belong to the complementary $0^\circ$ locus.

### 2.4 Complex Pole Departure Angles and $j\omega$-Axis Crossings

To find the tangent **departure angle** $\phi_{\text{dep}}$ from a simple complex pole $p_q$, evaluate the angle condition at an infinitesimal circle $s = p_q + \varepsilon e^{j\phi_{\text{dep}}}$ ($\varepsilon \to 0^+$). Then $\angle(s - p_q) = \phi_{\text{dep}}$, while every other vector approaches $p_q - z_j$ or $p_q - p_i$, solving directly to:

$$\phi_{\text{dep}} = 180^\circ + \sum_{j=1}^{m} \angle(p_q - z_j) - \sum_{i \neq q} \angle(p_q - p_i) \pmod{360^\circ}.$$

Analogously, arrival angles at a simple complex zero $z_q$ satisfy $\phi_{\text{arr}} = 180^\circ - \sum_{j \neq q} \angle(z_q - z_j) + \sum_{i=1}^{n} \angle(z_q - p_i)$. Finally, exact **imaginary-axis crossings** $s = \pm j\omega_{\text{cross}}$ occur where $D(j\omega) + K_{\text{crit}} N(j\omega) = 0$—computed either by separating real and imaginary parts at $s = j\omega$ or directly from the all-zero-row auxiliary polynomial of the Routh–Hurwitz array for $D(s) + K N(s)$.

## 3. Quantitative Scaling & Regime Comparison Table

| Pole–Zero Excess $r = n - m$ | Asymptote Angles $\theta_k$ | High-Gain Stability ($K \to \infty$) | Effect of Adding an Open-Loop Pole vs. Zero | Tuning / Compensation Implication |
| --- | --- | --- | --- | --- |
| $r = 0$ ($n = m$) | None (all branches end at finite zeros) | Stable iff all finite zeros lie in open LHP | Proper; direct feedthrough changes step jump | RHP zero attracts a branch into RHP as $K$ grows |
| $r = 1$ | $180^\circ$ | Stable for large $K$ if all zeros in LHP | Pulls locus left along negative real axis | Unconditionally stable for minimum-phase plants |
| $r = 2$ | $+90^\circ,\; -90^\circ$ | Stable if $\sigma_a < 0$, but $\zeta \to 0$ | Centroid $\sigma_a = \frac{\sum p_i - \sum z_j}{2}$ | High gain increases speed at cost of heavy ringing |
| $r = 3$ | $+60^\circ,\; 180^\circ,\; -60^\circ$ | Always unstable for $K > K_{\text{crit}}$ | Extra LHP zero pulls $\sigma_a$ left and lowers $r$ to $2$ | Requires PD/lead zero to bend branches back left |
| $r = 4$ | $\pm 45^\circ,\; \pm 135^\circ$ | Always unstable for $K > K_{\text{crit}}$ | Extra LHP pole pushes $\sigma_a$ right and steepens angles | Severely constrained bandwidth without lead stages |

## 4. Worked Example: Synthetic Type 1 Third-Order Servo Locus

Consider $G(s)H(s) = \frac{1}{s(s + 2)(s + 6)}$ ($n = 3$, $m = 0$, poles at $0, -2, -6$).
- **Real-axis segments:** Segments $(-2, 0)$ and $(-\infty, -6)$ have an odd number (1 and 3) of open-loop poles to their right.
- **Asymptotes:** With $r = 3$, centroid $\sigma_a = \frac{0 - 2 - 6}{3} = -\frac{8}{3} = -2.667$ and angles $\theta_k = 60^\circ, 180^\circ, 300^\circ$. Even though $\sigma_a < 0$, the $\pm 60^\circ$ asymptotes inevitably enter the RHP at high gain.
- **Breakaway point:** $K(s) = -(s^3 + 8s^2 + 12s)$, so $\frac{dK}{ds} = -(3s^2 + 16s + 12) = 0$ yields $s = \frac{-16 \pm \sqrt{256 - 144}}{6} = -0.903$ and $-4.430$. Only $s_b = -0.903$ lies inside $(-2, 0)$, with breakaway gain $K_b = 5.049$ ($-4.430$ belongs to the negative-$K$ locus).
- **Imaginary-axis crossing:** Setting $D(s) + K = s^3 + 8s^2 + 12s + K = 0$ in the Routh array gives $K_{\text{crit}} = 8 \times 12 = 96.0$ and auxiliary equation $8s^2 + 96 = 0 \implies \omega_{\text{cross}} = \sqrt{12} = 3.464\text{ rad/s}$.
- **Tuning for $\zeta = 0.707$ ($45^\circ$ ray):** Searching along $s = -\sigma + j\sigma$ via the angle condition $\angle s + \angle(s+2) + \angle(s+6) = 180^\circ$ locates closed-loop poles at $-0.793 \pm j0.793$ ($\omega_n = 1.121\text{ rad/s}$) with magnitude gain $K \approx 9.89$, leaving gain margin $96.0/9.89 \approx 9.7$.

## 5. Model Breakdown & Physical Confounders

1. **Pure time delays break rational asymptotes:** Multiplying $G(s)$ by $e^{-s\tau_d}$ introduces infinitely many branches bending toward the RHP; standard finite-$r$ asymptotes fail once $\omega\tau_d \gtrsim 0.5\text{ rad}$, requiring frequency-domain Bode/Nyquist evaluation.
2. **Non-affine multi-parameter couplings:** Physical damping or spring stiffness rarely enters only as an isolated scalar loop gain $K$; when parameters perturb multiple coefficients simultaneously, one must rewrite the equation into $1 + \Delta\theta\,\tilde{G}(s) = 0$ (root contours) rather than scaling $G(s)$.
3. **High-order pole sensitivity near breakaway points:** Near a multiplicity-2 breakaway point $s_b$, root displacement scales as $\Delta s \propto \sqrt{\Delta K}$ (infinite slope $ds/dK$!), making closed-loop damping highly sensitive to tiny plant gain drift.
4. **Actuator saturation and unmodeled flexible modes:** Placing dominant poles far left along a steep locus demands large $K$ that saturates real actuators and excites lightly damped structural poles neglected in the low-order $G(s)$.

All open-loop transfer functions and gain examples here are original synthetic teaching exercises with no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
