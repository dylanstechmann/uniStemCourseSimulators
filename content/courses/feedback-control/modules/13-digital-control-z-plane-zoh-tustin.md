# Discrete-Time Control: Sampling, Zero-Order Hold, Tustin Pre-Warping, and Jury Stability

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. $s$-to-$z$ Mapping, Zero-Order Hold, and Sample-Hold Phase Lag

Digital controllers sample sensor signals every $T_s$ seconds and hold actuator commands constant across each interval $[kT_s, (k+1)T_s)$ via a **Zero-Order Hold (ZOH)**. Under exact impulse-modulated sampling, continuous poles $s_i$ map to discrete $z$-plane poles via:

$$z_i = e^{s_i T_s} = e^{\sigma_i T_s} e^{j\omega_i T_s},$$

mapping the open left half-plane ($\text{Re}(s) < 0$) strictly inside the **open unit disk** ($|z| < 1$), the imaginary axis to the unit circle $|z| = 1$, and constant damping-ratio lines to logarithmic spirals.

For a continuous plant $G_p(s)$, the exact ZOH-equivalent discrete plant is:

$$G_{\text{ZOH}}(z) = (1 - z^{-1})\,\mathcal{Z}\!\left\{\frac{G_p(s)}{s}\right\}.$$

For a first-order plant $G_p(s) = \frac{K_p}{s + a}$, this gives $G_{\text{ZOH}}(z) = \frac{K_p(1 - e^{-aT_s})}{a(z - e^{-aT_s})}$, matching DC gain $K_p/a$ exactly. In the frequency domain, holding a stair-step output creates an effective half-sample average delay of $T_s/2$, subtracting $\Delta\phi_{\text{ZOH}} \approx \frac{180}{\pi}\,\omega_{gc}\,\frac{T_s}{2}$ degrees of phase margin near crossover $\omega_{gc}$. Choosing sampling frequency $\omega_s = 2\pi/T_s \ge 10\text{–}20\,\omega_{gc}$ keeps hold lag modest.

## 2. Tustin Bilinear Discretization and Frequency Pre-Warping

To convert a continuous compensator $C(s)$ into a difference equation without recomputing partial fractions, the **Tustin (bilinear) transform** approximates integration via trapezoidal rule:

$$s \leftarrow \frac{2}{T_s}\,\frac{z - 1}{z + 1}.$$

Tustin preserves LHP-to-unit-disk stability identically, but nonlinearly warps frequency: $\omega_d$ in discrete time corresponds to continuous frequency $\omega_a = \frac{2}{T_s}\tan\!\left(\frac{\omega_d T_s}{2}\right)$. To preserve a critical notch or crossover frequency $\omega_0$ exactly, replace $\frac{2}{T_s}$ with **pre-warped** scaling factor:

$$K_w = \frac{\omega_0}{\tan(\omega_0 T_s / 2)}, \qquad s \leftarrow K_w\,\frac{z - 1}{z + 1}.$$

## 3. Schur-Cohn / Jury Stability Conditions for Second-Order Discrete Loops

For a monic quadratic discrete characteristic polynomial $P(z) = z^2 + a_1 z + a_2 = 0$, all roots satisfy $|z| < 1$ (asymptotic discrete stability) if and only if the three **Jury / Schur stability triangle** inequalities hold simultaneously:

$$P(1) = 1 + a_1 + a_2 > 0, \qquad P(-1) = 1 - a_1 + a_2 > 0, \qquad |a_2| < 1.$$

Violating $P(1) > 0$ places a real pole at $z \ge 1$ (monotonic divergence); violating $P(-1) > 0$ places a pole at $z \le -1$ (alternating sign oscillation at Nyquist frequency $\pi/T_s$); violating $|a_2| < 1$ sends complex conjugate poles outside the unit circle.

## 4. Worked Example: Synthetic ZOH Plant, Jury Gain Limit, and Tustin Pre-Warping

Consider $G_p(s) = \frac{2.0}{s + 2.0}$ sampled with ZOH at $T_s = 0.10\text{ s}$.
- **ZOH plant:** $e^{-a T_s} = e^{-0.20} = 0.81873$, and $\frac{K_p}{a}(1 - e^{-0.20}) = 1.0(1 - 0.81873) = 0.18127$, giving $G_{\text{ZOH}}(z) = \frac{0.18127}{z - 0.81873}$.
- **Proportional stability limit:** Under discrete proportional gain $K$, $P(z) = z - 0.81873 + 0.18127 K = 0$ puts the single pole at $z = 0.81873 - 0.18127 K$. Stability ($|z| < 1$) holds for $-1 < 0.81873 - 0.18127 K < 1$, giving upper limit $K_{\max} = \frac{1.81873}{0.18127} = 10.033$ (whereas the continuous loop was stable for *all* $K > 0$!).
- **Second-order Jury check:** For $P(z) = z^2 - 1.20 z + 0.45$, $P(1) = 0.25 > 0$, $P(-1) = 2.65 > 0$, and $0.45 < 1$, confirming $|z| < 1$ (specifically $|z| = \sqrt{0.45} = 0.6708$).
- **Tustin pre-warping at $\omega_0 = 5.0\text{ rad/s}$, $T_s = 0.10\text{ s}$:** $K_w = \frac{5.0}{\tan(0.25)} = \frac{5.0}{0.25534} = 19.582\text{ rad/s}$ (versus unwarped $2/T_s = 20.0\text{ rad/s}$).

## 5. Model Assumptions and Scope Boundaries

Discrete equivalence assumes ideal synchronous uniform sampling, negligible ADC quantization, zero computational latency beyond $T_s/2$ hold lag, and anti-alias analog prefiltering below Nyquist frequency $\pi/T_s$. All examples are synthetic mathematical models.
