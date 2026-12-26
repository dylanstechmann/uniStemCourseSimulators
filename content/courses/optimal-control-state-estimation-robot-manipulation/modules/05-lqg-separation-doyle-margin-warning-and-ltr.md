# LQG Control, Separation Principle, Doyle's Vanishing-Margin Warning & Loop Transfer Recovery (LTR)

## Learning aims

Lessons 3 and 4 delivered two astonishing mathematical successes independently: continuous-time full-state LQR enjoys universal $60^\circ$ phase margins and $[0.5, \infty)$ gain margins, while the Kalman filter delivers optimal minimum-variance state estimation with identical dual margins at the sensor output. Combining them into a **Linear–Quadratic–Gaussian (LQG)** output-feedback compensator—feeding the Kalman state estimate $\hat{x}(t)$ straight into the LQR gain $u(t) = -K \hat{x}(t)$—looks at first glance like a guaranteed recipe for optimal *and* rock-solid robust control.

In fact, LQG represents one of the most instructive cautionary tales in all of control engineering. While the **Separation Principle** proves that nominal LQG optimality separates cleanly into deterministic LQR plus Kalman estimation (leaving the closed-loop eigenvalues equal to the disjoint union of regulator and observer poles), John Doyle stunned the control community in 1978 with a four-paragraph proof titled *"Guaranteed Margins for LQG Regulators"* whose entire abstract read: **"There are none."** Arbitrarily well-tuned LQG compensators can exhibit vanishingly small stability margins—destabilizing under a $1\%$ actuator gain perturbation! Mastering why LQG loses LQR's margins, how to test multiplicative gain robustness directly, and how **Loop Transfer Recovery (LTR)** asymptotically restores LQR margins (alongside its sensor-noise and non-minimum-phase zero ceilings) is indispensable for safe feedback architecture.

## LQG output-feedback architecture and separation principle

Consider a stochastic LTI plant with Gaussian process noise $w$ (intensity $Q_w$) and sensor noise $v$ (intensity $R_v$):

$$
\dot{x} = A x + B u + w, \qquad y = C x + v,
$$

minimizing expected infinite-horizon quadratic cost rate $J_{\mathrm{LQG}} = \lim_{T \to \infty} \frac{1}{T} \mathbb{E} \int_0^T (x^\top Q_c x + u^\top R_c u)\,dt$ using only causal output history $\{y(\tau) : \tau \le t\}$. The **Certainty-Equivalence / Separation Theorem** establishes that the globally optimal causal dynamic compensator consists of:
1. The exact deterministic LQR feedback gain $K = R_c^{-1} B^\top P_c$ solving controller CARE;
2. The exact Kalman filter $\dot{\hat{x}} = A \hat{x} + B u + L (y - C \hat{x})$ with $L = P_f C^\top R_v^{-1}$ solving estimator CARE;
3. The direct interconnection $u(t) = -K \hat{x}(t)$.

Define the estimation error $e \equiv x - \hat{x}$. Expressing the closed-loop $2 n$-dimensional state dynamics in coordinates $[x^\top,\, e^\top]^\top$ produces an exact **block upper-triangular** closed-loop matrix:

$$
\begin{bmatrix} \dot{x} \\ \dot{e} \end{bmatrix} = \begin{bmatrix} A - B K & B K \\ 0 & A - L C \end{bmatrix} \begin{bmatrix} x \\ e \end{bmatrix} + \begin{bmatrix} I & 0 \\ I & -L \end{bmatrix} \begin{bmatrix} w \\ v \end{bmatrix}.
$$

Because the matrix is block upper-triangular, its characteristic polynomial factors cleanly into $\det(s I - (A - B K))\,\det(s I - (A - L C)) = 0$: the closed-loop poles are the exact **union** of the LQR regulator eigenvalues and the Kalman observer eigenvalues! Moreover, steady-state expected quadratic cost decomposes additively into the irreducible full-state process-noise floor plus the estimation-error surcharge:

$$
J_{\mathrm{LQG}} = \mathrm{tr}(P_c Q_w) + \mathrm{tr}\bigl(P_f K^\top R_c K\bigr).
$$

## Derivation: Doyle's vanishing-margin mechanism and Loop Transfer Recovery (LTR)

### 1. Why nominal separation fails under plant gain perturbation

The block-triangular separation above holds **only when the observer's internal $(A, B, C)$ model matches the physical plant identically**! Suppose the real actuator experiences a tiny multiplicative gain drift $m \neq 1$ (say $m = 1.05$ from battery voltage drift or gearbox friction change), so the true plant obeys $\dot{x} = A x + m B u$ while the Kalman observer still assumes $\dot{\hat{x}} = A \hat{x} + B u + L(y - C \hat{x})$. Subtracting the two equations yields a **nonzero lower-left coupling term** $(m - 1) B K$ inside $\dot{e}$:

$$
\dot{e} = (m - 1) B K x + \bigl(A - L C - (m - 1) B K\bigr) e.
$$

The triangular decoupling is shattered! In Doyle's 1978 counterexample—an unstable two-state plant $A = [[1, 1], [0, 1]]$, $B = [0, 1]^\top$, $C = [1, 0]$—pushing state weight or process noise high produces large regulator gain $K$ and observer gain $L$ that cancel cleanly at nominal $m = 1$, yet the loop transfer function $L_{\mathrm{LQG}}(s) = K_{\mathrm{comp}}(s) G(s)$ dips right past the critical point $(-1, 0)$ in the Nyquist plane! Checking the closed-loop characteristic polynomial under multiplicative gain $m$ via **Routh–Hurwitz** reveals just how tightly margins can collapse. For example, a synthetic monic quadratic closed-loop polynomial under gain drift $m$:

$$
p(s; m) = s^2 + (6.00 - 5.00 m)\,s + (4.00 m - 3.00) = 0
$$

is strictly Hurwitz at nominal $m = 1.00$ ($s^2 + s + 1 = 0$), yet Routh–Hurwitz positivity requires **both** $6.00 - 5.00 m > 0$ and $4.00 m - 3.00 > 0$:

$$
0.750 < m < 1.20.
$$

Instead of full-state LQR's guaranteed $[0.500, \infty)$ gain margin, this LQG loop destabilizes at $+20\%$ upward gain drift ($+1.58\ \mathrm{dB}$) or $-25\%$ downward gain loss!

### 2. Loop Transfer Recovery (LTR) at the plant input

How can we restore full-state LQR robustness at the actuator input $u$ without adding extra sensors? **Doyle–Stein Loop Transfer Recovery (LTR)** exploits the fact that the Kalman filter is a design tuning knob rather than an immutable physical law. Hold the desired LQR gain $K$ fixed, and re-solve the estimator CARE using **fictitious inflated input-directed process noise**:

$$
Q_{\mathrm{LTR}} = Q_0 + q^2 B B^\top,
$$

where scalar recovery parameter $q > 0$ is swept upward while verifying the actual Nyquist/Bode loop gain $L_{\mathrm{LQG}}(j\omega)$ broken at the plant input. Doyle and Stein proved that if the square plant $G(s) = C(s I - A)^{-1} B$ is **minimum phase** (no transmission zeros in the closed right half-plane $\mathrm{Re}(z) \ge 0$), then as $q \to \infty$, the Kalman gain satisfies $L(q) / q \to B W$ for an orthogonal matrix $W$, and the LQG open-loop return ratio converges pointwise at every frequency directly back to full-state LQR:

$$
\lim_{q \to \infty} L_{\mathrm{LQG}}(j\omega; q) = K(j\omega I - A)^{-1} B = L_{\mathrm{LQR}}(j\omega).
$$

### 3. Two hard engineering ceilings on LTR

Never treat $q \to \infty$ blindly on hardware! Two physical walls bound recovery:
1. **Sensor-noise amplification:** Inflating $Q_{\mathrm{LTR}}$ drives observer gain $L(q)$ upward proportionally with $q$, widening observer bandwidth and piping high-frequency encoder/sensor noise directly into actuator torque commands $u = -K \hat{x}$ (heating motors and exciting structural chatter). Engineers therefore stop increasing $q$ as soon as $L_{\mathrm{LQG}}(j\omega)$ matches $L_{\mathrm{LQR}}(j\omega)$ through the crossover decade!
2. **Non-minimum-phase (RHP-zero) barrier:** As $q \to \infty$, a subset of Kalman observer poles migrate asymptotically onto the plant's transmission zeros (reflected into the LHP when stabilizing). Whenever a flexible robotic link (non-collocated tip sensor) or inverted balance system contains a right-half-plane zero $z_{\mathrm{rhp}} > 0$, asymptotic LTR cannot recover full LQR margins above $\omega \approx z_{\mathrm{rhp}} / 2$—a fundamental Bode sensitivity integral limit.

## Fully worked example

Evaluate five LQG separation, Doyle-margin, and LTR calculations matching our Module 5 practice bank:

1. **Separation-principle pole ratio ($a = 2.00\ \mathrm{s^{-1}}$, $c = 1$, $K = 6.00\ \mathrm{s^{-1}}$, $L = 12.0\ \mathrm{s^{-1}}$):**
   Regulator pole is $\lambda_{\mathrm{ctrl}} = a - K = 2.00 - 6.00 = -4.00\ \mathrm{s^{-1}}$ and observer pole is $\lambda_{\mathrm{obs}} = a - L = 2.00 - 12.0 = -10.0\ \mathrm{s^{-1}}$, giving speed ratio:
   $$
   \left|\frac{\lambda_{\mathrm{obs}}}{\lambda_{\mathrm{ctrl}}}\right| = \frac{10.0}{4.00} = 2.50.
   $$
   (For $a = 1.00$, $K = 5.00$, $L = 13.0$, $\lambda_{\mathrm{ctrl}} = -4.00$ and $\lambda_{\mathrm{obs}} = -12.0$, giving ratio $3.00$.)

2. **Steady-state LQG cost decomposition ($P_c = 4.00$, $q_w = 0.500$, $P_f = 0.800$, $K = 3.00$, $r = 0.250$):**
   $$
   J_{\mathrm{LQG}} = P_c q_w + P_f K^2 r = (4.00)(0.500) + (0.800)(9.00)(0.250) = 2.00 + 1.80 = 3.80.
   $$
   Notice that estimation error accounts for $47.4\%$ of the total control cost!

3. **Doyle-type LQG multiplicative gain bounds ($s^2 + (6.00 - 5.00 m) s + (4.00 m - 3.00) = 0$):**
   Enforcing positive Routh–Hurwitz coefficients gives:
   $$
   m_{\max} = \frac{6.00}{5.00} = 1.20, \qquad m_{\min} = \frac{3.00}{4.00} = 0.750.
   $$
   Both upper and lower gain margins are drastically narrower than full-state LQR's $[0.500, \infty)$.

4. **LTR fictitious process-noise scaling ($Q_0 = 2.00$, $b = 2.00$, $q = 5.00$):**
   $$
   Q_{\mathrm{LTR}} = Q_0 + q^2 b^2 = 2.00 + (5.00)^2(2.00)^2 = 2.00 + 100.0 = 102.0.
   $$

## Regimes and model breakdown

Three operational rules protect real robotic loops from LQG fragility:
- **Always break the loop and plot Nyquist/Bode margins explicitly:** Never accept an LQG compensator solely because CARE and estimator CARE solved cleanly; inspect both input-broken and output-broken sensitivity peaks $\|S\|_\infty$ and $\|T\|_\infty$.
- **Balance LTR recovery against sensor noise floor:** Check actuator RMS torque driven by encoder noise ($\sigma_u \propto \|K L\|\,\sigma_v$) alongside phase margin before locking in $q$.
- **Switch to $H_\infty$ loop shaping on strongly non-minimum-phase plants:** When RHP zeros block LTR recovery, explicit $H_\infty$ mixed-sensitivity synthesis bounds $\|W_1 S\|_\infty$ and $\|W_2 K S\|_\infty$ directly.

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
