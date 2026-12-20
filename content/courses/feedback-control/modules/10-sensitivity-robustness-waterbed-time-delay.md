# Sensitivity $S(s)$, Complementary Sensitivity $T(s)$, Waterbed Limits, and Time Delays

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. The Algebraic $S + T = 1$ Constraint and Loop Performance Peaks

In unity negative feedback with open-loop $L(s) = G_c(s)G_p(s)$, external reference $R(s)$, output disturbance $D_y(s)$, input load disturbance $D_u(s)$, and measurement noise $N_s(s)$ map to output $Y(s)$ and tracking error $E(s) = R(s) - Y(s)$ via the **sensitivity function** $S(s)$ and **complementary sensitivity function** $T(s)$:

$$S(s) = \frac{1}{1 + L(s)}, \qquad T(s) = \frac{L(s)}{1 + L(s)}, \qquad S(s) + T(s) \equiv 1 \quad \forall\,s \in \mathbb{C},$$

$$Y(s) = T(s)\bigl(R(s) - N_s(s)\bigr) + S(s)D_y(s) + S(s)G_p(s)D_u(s).$$

Because $S(j\omega) + T(j\omega) = 1$ holds identically at every frequency, by the triangle inequality $|S(j\omega)| + |T(j\omega)| \ge 1$ everywhere: no LTI feedback controller can make both $|S|$ and $|T|$ simultaneously small at the same frequency! Loop shaping therefore separates objectives across frequency bands:
- **Low frequency ($\omega \ll \omega_{gc}$):** High loop gain $|L(j\omega)| \gg 1$ enforces $|S| \ll 1$ (tight tracking and disturbance rejection) while $|T| \approx 1$.
- **High frequency ($\omega \gg \omega_{gc}$):** Loop roll-off $|L(j\omega)| \ll 1$ enforces $|T| \ll 1$ (sensor-noise attenuation and robustness to unmodeled dynamics) while $|S| \approx 1$.
- **Crossover band ($\omega \approx \omega_{gc}$):** Worst-case sensitivity peak $M_s = \|S\|_\infty = 1/d_{\min}$ must stay bounded (classically $M_s \le 1.6\text{–}2.0$), guaranteeing $\mathrm{GM} \ge \frac{M_s}{M_s - 1}$ and $\mathrm{PM} \ge 2\arcsin\!\left(\frac{1}{2M_s}\right)$.

## 2. First-Principles Derivation: Bode Waterbed Integral, RHP-Zero Bandwidth Ceiling, and Small-Gain Robustness

### 2.1 Proof of Bode's Sensitivity Integral ("Waterbed Effect")

Suppose a closed-loop stable unity-feedback loop has open-loop $L(s)$ with **relative degree at least two** ($\lim_{|s|\to\infty} s L(s) = 0$, satisfied by all physical plants with actuator inertia/filtering) and finite open-loop RHP poles $p_1, \dots, p_m$ ($\mathrm{Re}(p_i) > 0$). Because $S(s) = \frac{1}{1 + L(s)}$ is analytic in the closed RHP (closed-loop stability), its zeros in the open RHP are *precisely* the open-loop RHP poles $\{p_i\}$ where $L(p_i) = \infty$.

Factor out all RHP zeros of $S(s)$ using the unit-magnitude **Blaschke product** $B_p(s) = \prod_{i=1}^m \frac{s - p_i}{s + \bar{p}_i}$ (note $|B_p(j\omega)| = 1$ for all real $\omega$):

$$S(s) = \tilde{S}(s)\,B_p(s), \qquad \text{where } \tilde{S}(s) \text{ has no poles or zeros in } \mathrm{Re}(s) \ge 0.$$

Therefore $\ln \tilde{S}(s)$ is analytic everywhere on and inside the closed right-half-plane D-contour $\Gamma_R$ (imaginary axis $[-jR, +jR]$ plus giant RHP semicircle $s = Re^{j\theta}$, $\theta \in [-\pi/2, +\pi/2]$). By **Cauchy's Integral Theorem**:

$$\oint_{\Gamma_R} \ln \tilde{S}(s)\,ds = 0 \implies \int_{-R}^{+R} \ln \tilde{S}(j\omega)\,j\,d\omega + \int_{-\pi/2}^{+\pi/2} \ln \tilde{S}(Re^{j\theta})\,jRe^{j\theta}\,d\theta = 0.$$

Taking real parts along the imaginary axis uses $\mathrm{Re}\ln\tilde{S}(j\omega) = \ln|\tilde{S}(j\omega)| = \ln|S(j\omega)|$ (even in $\omega$). Along the giant semicircle ($R \to \infty$), expand both $L(s) = \mathcal{O}(R^{-2})$ (so $\ln S(s) = -\ln(1 + L(s)) = \mathcal{O}(R^{-2})$, contributing zero as $R\to\infty$) and $\ln B_p(s) = \sum_{i=1}^m \ln\frac{1 - p_i/s}{1 + \bar{p}_i/s} = -\frac{2}{s}\sum_{i=1}^m \mathrm{Re}(p_i) + \mathcal{O}(R^{-2})$:

$$\lim_{R\to\infty} \int_{-\pi/2}^{+\pi/2} \ln \tilde{S}(Re^{j\theta})\,jRe^{j\theta}\,d\theta = \lim_{R\to\infty} \int_{-\pi/2}^{+\pi/2} \left(+\frac{2}{Re^{j\theta}}\sum_{i=1}^m \mathrm{Re}(p_i)\right)jRe^{j\theta}\,d\theta = 2\pi j \sum_{i=1}^m \mathrm{Re}(p_i).$$

Dividing the contour identity by $2j$ proves **Bode's Sensitivity Integral** (Stein / Freudenberg–Looze):

$$\int_0^\infty \ln\bigl|S(j\omega)\bigr|\,d\omega = \pi \sum_{i=1}^m \mathrm{Re}(p_i) \ge 0.$$

The physical consequence is inescapable: the area of disturbance attenuation ($\ln|S| < 0$) must be *at least* repaid by an equal area of sensitivity amplification ($\ln|S| > 0$) at higher frequencies—and every open-loop unstable pole adds a positive area penalty $\pi\,\mathrm{Re}(p_i)$! Quantitatively, if a controller enforces $|S(j\omega)| \le \epsilon < 1$ over $[0, \omega_1]$ and rolls off so $|S| \approx 1$ above $\omega_2$, then $\omega_1\ln\epsilon + (\omega_2 - \omega_1)\ln M_s \ge \pi\sum \mathrm{Re}(p_i)$, proving an explicit hard floor on the sensitivity peak:

$$M_s \ge \exp\!\left(\frac{\pi \sum \mathrm{Re}(p_i) + \omega_1 \ln(1/\epsilon)}{\omega_2 - \omega_1}\right).$$

### 2.2 RHP-Zero Bandwidth Ceiling ($\omega_{gc} \lesssim z/2$)

When an open-loop plant contains a real non-minimum-phase RHP zero at $s = +z$ ($z > 0$), $L(z) = 0$ forces the interpolation constraint $S(z) = 1$ (and $T(z) = 0$) for *every* stabilizing controller. Applying the **Poisson integral formula** to $\ln\tilde{S}(s)$ evaluated at $s = z$ weights low frequencies preferentially:

$$\int_0^\infty \ln\bigl|S(j\omega)\bigr|\,\frac{2z}{z^2 + \omega^2}\,d\omega = \pi \ln \prod_{i=1}^m \left|\frac{z + \bar{p}_i}{z - p_i}\right| \ge 0.$$

Because the Poisson kernel $\frac{2z}{z^2 + \omega^2}$ decays as $1/\omega^2$ above $\omega = z$, you can no longer push the sensitivity bulge out to arbitrarily high frequencies! Pushing sensitivity reduction past $\omega \approx z$ forces an exponential explosion in $M_s$. From a phase viewpoint, the RHP zero contributes $-\arctan(\omega/z)$ lag on top of minimum-phase roll-off: at $\omega_{gc} = z/2$, the RHP zero alone costs $\arctan(0.5) = 26.6^\circ$ of phase margin, establishing the classic design ceiling **$\omega_{gc} \lesssim z/2$** (and requiring $z \gg p$ whenever both an RHP pole $p$ and RHP zero $z$ coexist, since the Poisson penalty diverges as $z \to p$).

### 2.3 Small-Gain Robust Stability Bound ($\|W_2 T\|_\infty < 1$) and Delay Ceiling

Model unmodeled high-frequency plant dynamics as a multiplicative uncertainty family $\tilde{G}_p(s) = G_p(s)\bigl(1 + W_2(s)\Delta(s)\bigr)$, where stable uncertainty $\Delta(s)$ satisfies $\|\Delta\|_\infty \le 1$ (so $|\Delta_m(j\omega)| \le |W_2(j\omega)| = W_m(\omega)$) and $\tilde{G}_p$ preserves the nominal open-loop RHP pole count. At every frequency $\omega$, the perturbed loop $L_{\text{pert}}(j\omega) = L(j\omega) + L(j\omega)W_2(j\omega)\Delta(j\omega)$ traces a disk of radius $|L(j\omega)W_2(j\omega)|$ centered at nominal $L(j\omega)$. By the Nyquist criterion, encirclement count $N$ cannot change for *any* admissible $\Delta$ if and only if every uncertainty disk excludes $-1 + j0$:

$$\bigl|L(j\omega)W_2(j\omega)\bigr| < \bigl|1 + L(j\omega)\bigr| \quad \forall\,\omega \ge 0 \iff \bigl|W_2(j\omega)\,T(j\omega)\bigr| < 1 \iff \|W_2 T\|_\infty < 1.$$

Similarly, a pure time delay $e^{-s\tau_d}$ introduces exact phase erosion $-\omega\tau_d\text{ rad}$ without altering $|L(j\omega)|$, yielding $\mathrm{PM}(\tau_d) = \mathrm{PM}_0 - \frac{180^\circ}{\pi}\omega_{gc}\tau_d$ and maximum delay ceiling $\tau_{\max} = \mathrm{PM}_{0,\text{rad}}/\omega_{gc}$. Its first-order Padé model $e^{-s\tau_d} \approx \frac{1 - s\tau_d/2}{1 + s\tau_d/2}$ exposes a direct equivalence to an RHP zero at $z = +2/\tau_d$, explaining why $\omega_{gc} \lesssim z/2 = 1/\tau_d$ (valid for $\omega\tau_d \lesssim 1$) bounds achievable bandwidth in delayed loops.

## 3. Quantitative Scaling & Regime Comparison Table

| Fundamental Limitation | Governing Mathematical Identity | Hard Performance / Bandwidth Ceiling | What Fails If Violated | Mitigation Strategy |
| --- | --- | --- | --- | --- |
| Algebraic complementarity | $S(s) + T(s) \equiv 1$ | Cannot make $|S| \ll 1$ and $|T| \ll 1$ at same $\omega$ | Sensor noise directly enters $Y(s)$ | Separate tracking band ($\omega < \omega_{gc}$) from noise band ($\omega > \omega_{gc}$) |
| Bode waterbed (stable plant) | $\int_0^\infty \ln|S(j\omega)|\,d\omega = 0$ ($r \ge 2$) | Deep low-$\omega$ attenuation forces $M_s > 1$ bulge | High sensitivity peak amplifies mid-band disturbances | Widen roll-off window $\omega_2 - \omega_1$; accept moderate $\epsilon$ |
| Open-loop RHP pole $p > 0$ | $\int_0^\infty \ln|S|\,d\omega = \pi p$ | Minimum bandwidth $\omega_{gc} \gtrsim 2p$ needed | Exponential blow-up of $M_s$ if $\omega_{gc}$ too low | Ensure actuator speed exceeds $2p$ by healthy margin |
| Non-minimum-phase RHP zero $z > 0$ | Poisson weighted integral ($S(z) = 1$) | Maximum bandwidth $\omega_{gc} \lesssim z/2$ | Severe undershoot and runaway $M_s$ peak | Lower $\omega_{gc}$ or relocate sensor to eliminate RHP zero |
| Pure time delay $\tau_d$ | $\mathrm{PM}(\tau_d) = \mathrm{PM}_0 - \frac{180^\circ}{\pi}\omega_{gc}\tau_d$ | $\tau_{\max} = \mathrm{PM}_{0,\text{rad}}/\omega_{gc}$ ($\omega_{gc} \lesssim 1/\tau_d$) | Sustained oscillation and instability | Reduce latency, lower $\omega_{gc}$, or add Smith predictor |
| Multiplicative uncertainty $W_2$ | $\|W_2 T\|_\infty < 1$ | $|T(j\omega)| < 1/W_m(\omega)$ everywhere | Nyquist disk touches $-1 + j0$ (robust instability) | Roll off $|T|$ well before frequency where $W_m(\omega) \to 1$ |

## 4. Worked Example: Synthetic Sensitivity Peak, Waterbed Bound, and Delay Ceiling

Consider a synthetic loop with minimum Nyquist distance $d_{\min} = 0.550$, gain crossover $\omega_{gc} = 6.00\text{ rad/s}$, and delay-free phase margin $\mathrm{PM}_0 = 54.0^\circ$.
- **Sensitivity peak and guaranteed margins:** $M_s = 1/0.550 = 1.8182$, guaranteeing $\mathrm{GM} \ge \frac{1.8182}{0.8182} = 2.222$ and $\mathrm{PM} \ge 2\arcsin\!\left(\frac{1}{2 \times 1.8182}\right) = 31.90^\circ$.
- **Small-gain robustness:** At a frequency where $|T(j\omega)| = 1.25$, multiplicative uncertainty $W_m = 0.60$ clears $|T|W_m = 0.75 < 1$, whereas $W_m = 0.85$ violates $1.25 \times 0.85 = 1.0625 > 1$.
- **Delay limit:** $\tau_{\max} = \frac{54.0 \times \pi/180}{6.00} = 0.1571\text{ s}$; adding $\tau_d = 0.050\text{ s}$ lowers $\mathrm{PM}$ to $54.0 - \frac{180}{\pi}(6.00)(0.050) = 36.81^\circ$.
- **Waterbed floor:** If an open-loop unstable plant with pole $p = 2.00\text{ rad/s}$ requires $|S| \le 0.100$ over $[0, 4.00]\text{ rad/s}$ and rolls off by $\omega_2 = 24.0\text{ rad/s}$, Bode's integral forces $M_s \ge \exp\!\left(\frac{2\pi + 4.00\ln 10}{20.0}\right) = 2.170$, proving that $M_s \le 2.0$ is mathematically unattainable without relaxing $\epsilon$ or expanding $\omega_2$.

## 5. Model Breakdown & Physical Confounders

1. **Conservatism of unstructured multiplicative uncertainty $W_2$:** Modeling real parametric uncertainty (such as known inertia variation $\pm 20\%$ with zero phase error) as an arbitrary complex disk $|\Delta(j\omega)| \le W_m(\omega)$ can over-penalize achievable bandwidth; structured singular value ($\mu$) analysis is needed to remove excess conservatism.
2. **Relative-degree-1 exception in idealized models:** A pure integrator $L(s) = \omega_c / s$ has relative degree $1$ and yields $\int_0^\infty \ln|S|\,d\omega = -\frac{\pi}{2}\omega_c < 0$ (no waterbed peak), yet *every* physical actuator eventually rolls off at relative degree $\ge 2$, restoring the waterbed law at higher frequencies.
3. **Time-varying jitter vs. constant pure delay:** Networked control loops exhibit stochastic packet jitter rather than a fixed $\tau_d$; using mean latency in $\tau_{\max}$ underpredicts instability triggered by worst-case latency bursts.
4. **Padé approximation failure above $\omega\tau_d > 1$:** First-order Padé tracks delay phase accurately only for $\omega\tau_d \lesssim 1$; above that frequency its phase saturates at $-180^\circ$ while true $e^{-j\omega\tau_d}$ continues wrapping indefinitely.

All transfer bounds and robustness audits here are original synthetic teaching examples carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
