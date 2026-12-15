# Root Locus Construction Rules, Asymptotes, Breakaway Points, and Gain Tuning

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Characteristic Equation, Angle Condition, and Magnitude Condition

For a negative-feedback loop whose open-loop transfer function depends linearly on scalar gain $K \ge 0$, the closed-loop poles are roots of $1 + K G(s)H(s) = 0$, where $G(s)H(s) = \frac{N(s)}{D(s)}$ has $m$ finite zeros $z_1, \dots, z_m$ and $n \ge m$ finite poles $p_1, \dots, p_n$. Rearranging into $G(s)H(s) = -1/K$ yields the two fundamental geometric laws governing every point $s$ on the root locus for $K > 0$:

$$\text{Angle condition:} \quad \sum_{j=1}^{m} \angle(s - z_j) - \sum_{i=1}^{n} \angle(s - p_i) = (2k + 1)\,180^\circ \quad (k \in \mathbb{Z}),$$

$$\text{Magnitude condition:} \quad K = \frac{\prod_{i=1}^{n} |s - p_i|}{\prod_{j=1}^{m} |s - z_j|}.$$

The angle condition alone defines the entire geometric locus in the $s$-plane; the magnitude condition then assigns the unique positive gain $K$ to each point on the locus.

## 2. Exact Construction Rules for Positive Gain ($K > 0$)

1. **Branches and endpoints:** There are $n$ branches starting at the open-loop poles ($K = 0$); $m$ branches terminate at finite zeros and $n - m$ branches escape to infinity as $K \to \infty$.
2. **Real-axis segments:** A real-axis point belongs to the root locus if and only if the total count of open-loop real poles and real zeros strictly to its **right** is **odd**.
3. **Asymptotes for $n > m$:** As $K \to \infty$, the $n - m$ unbounded branches approach straight lines intersecting the real axis at **centroid** $\sigma_a$ with angles $\theta_k$:

$$\sigma_a = \frac{\sum_{i=1}^{n} p_i - \sum_{j=1}^{m} z_j}{n - m}, \qquad \theta_k = \frac{(2k + 1)\,180^\circ}{n - m} \quad (k = 0, 1, \dots, n - m - 1).$$

4. **Breakaway and break-in points:** Real-axis points where multiple closed-loop poles coalesce and depart into (or enter from) the complex plane occur at local extrema of $K(s) = -D(s)/N(s)$, satisfying:

$$\frac{dK}{ds} = 0 \iff N(s)D'(s) - D(s)N'(s) = 0,$$

keeping only roots that actually lie on valid real-axis locus segments.
5. **Departure and arrival angles:** From a complex pole $p_q$ (multiplicity 1), $\phi_{\text{dep}} = 180^\circ + \sum \angle(p_q - z_j) - \sum_{i \neq q} \angle(p_q - p_i)$.
6. **Imaginary-axis crossings:** Set $s = j\omega$ in $D(s) + K N(s) = 0$ (or solve the Routh-Hurwitz zero-row auxiliary polynomial) to obtain exact crossover frequency $\omega$ and critical gain $K_{\text{crit}}$.

## 3. Worked Example: Synthetic Type 1 Third-Order Servo Locus

Consider $G(s)H(s) = \frac{1}{s(s + 2)(s + 6)}$ ($n = 3$, $m = 0$, poles at $0, -2, -6$).
- **Real-axis locus:** Segments $(-2, 0)$ and $(-\infty, -6)$ have an odd count (1 and 3) of poles to their right.
- **Asymptotes:** With $n - m = 3$, centroid $\sigma_a = \frac{0 - 2 - 6}{3} = -\frac{8}{3} = -2.667$, and angles are $\theta_k = 60^\circ, 180^\circ, 300^\circ$. Notice that $\sigma_a < 0$ is necessary—not sufficient—for stability at moderate $K$, because the $60^\circ$ asymptotes cross into the RHP at high gain!
- **Breakaway point:** $K(s) = -(s^3 + 8s^2 + 12s)$, so $\frac{dK}{ds} = -(3s^2 + 16s + 12) = 0$ gives $s = \frac{-16 \pm \sqrt{256 - 144}}{6} = -0.903\text{ and }-4.430$. Only $s_b = -0.903$ lies inside $(-2, 0)$ on the locus, with breakaway gain $K_b = -(-0.903^3 + 8(-0.903)^2 + 12(-0.903)) = 5.049$.
- **Imaginary-axis crossing:** Characteristic equation $s^3 + 8s^2 + 12s + K = 0$ yields Routh threshold $8 \times 12 = 96 = K_{\text{crit}}$, with crossing frequency $\omega_{\text{cross}} = \sqrt{12} = 3.464\text{ rad/s}$.
- **Tuning for $\zeta = 0.707$ ($45^\circ$ ray):** Searching along $s = -\sigma + j\sigma$ via the angle condition $\angle s + \angle(s+2) + \angle(s+6) = 180^\circ$ gives $\sigma \approx 0.793$, closed-loop poles $-0.793 \pm j0.793$ ($\omega_n = 1.121\text{ rad/s}$), and magnitude condition $K \approx 9.89$, leaving a healthy gain margin of $96/9.89 \approx 9.7$.

## 4. Model Assumptions and Scope Boundaries

Standard root-locus rules assume linear time-invariant rational transfer functions with a single nonnegative gain entering affinely. Pure time delays, actuator rate saturation, and non-affine multi-parameter couplings break straight-line asymptotes and require frequency-domain or numerical eigenvalue checks. All parameters here are synthetic.
