# First- and Second-Order Transient Response, Dominant Poles, and Extra Zeros

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. First-Order Dynamics and Standard Second-Order Parameterization

A stable first-order transfer function $T_1(s) = \frac{K}{\tau s + 1}$ with real pole at $s = -1/\tau$ ($\tau > 0$) responds to a unit step $R(s) = 1/s$ via partial fractions $\frac{K}{s(\tau s + 1)} = K\!\left(\frac{1}{s} - \frac{1}{s + 1/\tau}\right)$ as $y(t) = K\bigl(1 - e^{-t/\tau}\bigr)$ for $t \ge 0$. It exhibits zero overshoot, $10\%\text{–}90\%$ rise time $t_r = \tau(\ln 10 - \ln(10/9)) = \tau\ln 9 \approx 2.197\,\tau$, and $2\%$ settling time $t_{s,2\%} = \tau\ln 50 \approx 3.912\,\tau \approx 4\tau$ ($e^{-4} = 0.0183 < 0.02$).

Canonical unity-DC-gain second-order systems with no finite zeros are parameterized by undamped natural frequency $\omega_n > 0$ and dimensionless damping ratio $\zeta \ge 0$:

$$T_2(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}.$$

The roots of the characteristic polynomial $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$, namely $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$, partition the dynamics into four regimes:
- **Undamped ($\zeta = 0$):** Purely imaginary poles at $s = \pm j\omega_n$, sustaining constant-amplitude sinusoidal oscillation $y(t) = 1 - \cos(\omega_n t)$.
- **Underdamped ($0 < \zeta < 1$):** Complex conjugate poles $s = -\sigma \pm j\omega_d$, where real decay rate $\sigma = \zeta\omega_n$ and damped oscillation frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ subtend angle $\theta = \arccos(\zeta)$ from the negative real axis.
- **Critically damped ($\zeta = 1$):** Repeated real pole at $s = -\omega_n$, delivering the fastest monotonic (zero-overshoot) step convergence for a fixed natural frequency.
- **Overdamped ($\zeta > 1$):** Two distinct negative real poles $s_{1,2} = -\omega_n\bigl(\zeta \pm \sqrt{\zeta^2 - 1}\bigr)$; for $\zeta \gg 1$, the slower pole near $-\omega_n/(2\zeta)$ dominates settling speed.

## 2. First-Principles Derivation: Exact Step Responses, Overshoot, and RHP-Zero Undershoot

### 2.1 Exact Second-Order Step Response Across All Three Damping Regimes

For a unit step $R(s) = 1/s$, decompose $Y(s) = \frac{\omega_n^2}{s(s^2 + 2\zeta\omega_n s + \omega_n^2)}$ by partial fractions:

$$Y(s) = \frac{1}{s} - \frac{s + 2\zeta\omega_n}{(s + \zeta\omega_n)^2 + \omega_n^2(1 - \zeta^2)}.$$

Completing the square in the denominator yields exact closed-form expressions in each regime:
1. **Underdamped ($0 < \zeta < 1$, $\sigma = \zeta\omega_n$, $\omega_d = \omega_n\sqrt{1 - \zeta^2}$):** Split the numerator as $(s + \sigma) + \frac{\sigma}{\omega_d}\omega_d$ and invert term-by-term:
   $$y(t) = 1 - e^{-\sigma t}\!\left(\cos\omega_d t + \frac{\zeta}{\sqrt{1 - \zeta^2}}\sin\omega_d t\right) = 1 - \frac{e^{-\sigma t}}{\sqrt{1 - \zeta^2}}\sin(\omega_d t + \phi),$$
   where $\cos\phi = \zeta$ and $\sin\phi = \sqrt{1 - \zeta^2}$ ($\phi = \arccos\zeta = \arctan\frac{\sqrt{1-\zeta^2}}{\zeta}$).
2. **Critically damped ($\zeta = 1$):** $Y(s) = \frac{1}{s} - \frac{1}{s + \omega_n} - \frac{\omega_n}{(s + \omega_n)^2}$, inverting to:
   $$y_{\text{crit}}(t) = 1 - (1 + \omega_n t)e^{-\omega_n t}, \qquad \dot{y}_{\text{crit}}(t) = \omega_n^2 t\,e^{-\omega_n t} \ge 0.$$
3. **Overdamped ($\zeta > 1$):** Let $\alpha = \omega_n\sqrt{\zeta^2 - 1}$, so poles sit at $-p_1 = -\sigma + \alpha$ and $-p_2 = -\sigma - \alpha$. Partial fractions yield:
   $$y_{\text{over}}(t) = 1 - e^{-\sigma t}\!\left(\cosh\alpha t + \frac{\zeta}{\sqrt{\zeta^2 - 1}}\sinh\alpha t\right) = 1 - \frac{p_2 e^{-p_1 t} - p_1 e^{-p_2 t}}{p_2 - p_1}.$$

### 2.2 Derivation of Exact Peak Time, Percent Overshoot, and Settling Bounds

Differentiating the underdamped step response directly—or inverting $s Y(s) = T_2(s)$ to obtain the impulse response $\dot{y}(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}} e^{-\sigma t}\sin(\omega_d t)$—immediately locates all stationary points where $\dot{y}(t) = 0$:

$$\sin(\omega_d t) = 0 \implies t_k = \frac{k\pi}{\omega_d} \quad (k = 1, 2, 3, \dots).$$

The first positive maximum ($k = 1$) defines the exact **peak time** $t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n\sqrt{1 - \zeta^2}}$. Evaluating $y(t_p)$ using $\sin(\pi + \phi) = -\sin\phi = -\sqrt{1 - \zeta^2}$ cancels the denominator radical cleanly:

$$y(t_p) = 1 - \frac{e^{-\sigma \pi / \omega_d}}{\sqrt{1 - \zeta^2}}(-\sqrt{1 - \zeta^2}) = 1 + \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right).$$

Therefore, the fractional overshoot $M_p = y(t_p) - 1$ and percent overshoot $\%\text{OS} = 100 M_p$ depend *exclusively* on damping ratio $\zeta$:

$$M_p = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right), \qquad \zeta = \frac{-\ln M_p}{\sqrt{\pi^2 + \ln^2 M_p}}.$$

For settling time, the oscillation amplitude is bounded by the exponential envelope $\left|y(t) - 1\right| \le \frac{e^{-\sigma t}}{\sqrt{1 - \zeta^2}}$. Setting the envelope equal to tolerance $\delta$ ($\delta = 0.02$ or $0.05$) gives the conservative envelope bound:

$$t_{s,\delta} \le \frac{-\ln\!\left(\delta\sqrt{1 - \zeta^2}\right)}{\zeta\omega_n}.$$

For moderate damping ($0.4 \le \zeta \le 0.8$), $-\ln(0.02\sqrt{1-\zeta^2})$ lies between $4.0$ and $4.4$, justifying the standard engineering estimates $t_{s,2\%} \approx \frac{4}{\sigma}$ and $t_{s,5\%} \approx \frac{3}{\sigma}$—while reminding us that true $t_{s,2\%}$ jumps discontinuously whenever an oscillatory lobe dips just inside or outside the $\pm 2\%$ band. Geometrically in the $s$-plane, $t_s \le T_{\text{spec}}$ constrains poles left of $\mathrm{Re}(s) = -4/T_{\text{spec}}$, $M_p \le M_{p,\text{spec}}$ confines poles inside the cone $|\theta| \le \arccos\zeta$, and $t_p \le t_{p,\text{spec}}$ requires $|\mathrm{Im}(s)| = \omega_d \ge \pi/t_{p,\text{spec}}$.

### 2.3 Proof of Non-Minimum-Phase RHP Zero Undershoot

Suppose a stable, strictly proper unity-DC-gain system $T(s)$ has a real right-half-plane (RHP) zero at $s = +z$ ($z > 0$), so $T(z) = 0$. Write $Y(s) = T(s)/s$ for its unit step response $y(t)$ with steady-state value $y(\infty) = T(0) = 1 > 0$. By the definition of the Laplace transform evaluated at the positive real number $s = z$ (which lies strictly inside the region of convergence $\mathrm{Re}(s) > 0$ because $T(s)$ is stable):

$$\int_0^\infty y(t)\,e^{-zt}\,dt = Y(z) = \frac{T(z)}{z} = 0.$$

Because $e^{-zt} > 0$ for all $t \ge 0$ and $y(t) \to +1 > 0$ as $t \to \infty$, the integrand cannot remain nonnegative everywhere: $y(t)$ **must become strictly negative** over some finite initial time interval—an unavoidable **inverse response (undershoot)** independent of the pole locations!

To quantify the peak undershoot analytically, consider a critically damped plant augmented with a single RHP zero, $T_{\text{nmp}}(s) = \frac{\omega_n^2(1 - s/z)}{(s + \omega_n)^2} = T_{\text{crit}}(s) - \frac{s}{z}T_{\text{crit}}(s)$. Because $y_{\text{crit}}(0) = 0$, linearity of the Laplace derivative gives:

$$y(t) = y_{\text{crit}}(t) - \frac{1}{z}\dot{y}_{\text{crit}}(t) = 1 - \left[1 + \omega_n\!\left(1 + \frac{\omega_n}{z}\right)t\right]e^{-\omega_n t}.$$

Differentiating gives $\dot{y}(t) = \frac{\omega_n^2}{z}\bigl((z + \omega_n)t - 1\bigr)e^{-\omega_n t}$, which begins strictly negative ($\dot{y}(0^+) = -\omega_n^2/z < 0$) and reaches its unique global minimum (peak undershoot) at $t_{\min} = \frac{1}{z + \omega_n}$. Substituting $t_{\min}$ yields the exact peak undershoot magnitude:

$$y(t_{\min}) = 1 - \left(1 + \frac{\omega_n}{z}\right)\exp\!\left(-\frac{\omega_n}{z + \omega_n}\right) < 0.$$

Notice the fundamental scaling: pushing closed-loop speed $\omega_n$ past the RHP zero frequency $z$ ($\omega_n / z > 1$) makes the peak undershoot grow almost linearly with $\omega_n / z$, imposing a hard physical speed ceiling on non-minimum-phase plants (such as bicycle counter-steering, hydroelectric turbine penstocks, and flexible non-collocated beams). By contrast, an extra LHP zero at $s = -z$ ($1 + s/z$) adds $+\frac{1}{z}\dot{y}_0(t)$, shortening rise time while amplifying positive overshoot.

## 3. Quantitative Scaling & Regime Comparison Table

| Pole / Zero Regime | Characteristic Pole-Zero Ratio | Peak / Overshoot Behavior | Settling Time Scaling | Design Trade-Off / Threshold |
| --- | --- | --- | --- | --- |
| Lightly underdamped | $0 < \zeta < 0.4$ | $M_p > 25.4\%$ (heavy ringing) | $t_{s,2\%} \approx 4/(\zeta\omega_n)$ slow | Excessive resonant peak $M_r$; unacceptable for precision positioning |
| Balanced underdamped | $0.5 \le \zeta \le 0.707$ | $M_p \in [4.32\%,\; 16.3\%]$ | Near-optimal $t_{s,2\%} \approx 4/(\zeta\omega_n)$ | Classic servo target ($\zeta = 0.707 \implies 4.32\%$ OS, flat Bode) |
| Critically damped | $\zeta = 1.0$ | $M_p = 0\%$ (monotonic) | $t_{s,2\%} = 5.83/\omega_n$ | Fastest zero-overshoot convergence for fixed $\omega_n$ |
| Overdamped | $\zeta > 1.5$ | $M_p = 0\%$ | Dominated by slow pole $\approx 8\zeta/\omega_n$ | Sluggish transient; acts effectively first-order |
| Dominant pair + extra LHP pole | $p_3 / (\zeta\omega_n) > 5$ | Slight overshoot reduction ($< 2\%$) | Perturbation $< 5\%$ | Dominance rule breaks down once $p_3 \lesssim 3\zeta\omega_n$ |
| Dominant pair + LHP zero | $z / (\zeta\omega_n) \lesssim 3$ | Derivative kick raises $M_p$ strongly | Minor change unless $z \ll \zeta\omega_n$ | Can violate $M_p$ spec even when $\zeta = 0.707$ |
| Non-minimum-phase RHP zero | $\omega_n / z$ | Exact undershoot $> 0$ for all $\omega_n > 0$ | Delays zero-crossing time | Must hold $\omega_n \lesssim z/2$ to keep undershoot modest ($< 10\%$) |

## 4. Worked Example: Synthetic Pitch-Rate Loop Specification Mapping

Suppose a synthetic actuator loop requires $\%\text{OS} \le 10.0\%$ and $2\%$ settling time $t_{s,2\%} \le 0.80\text{ s}$. First invert $M_p = 0.10$:

$$\zeta = \frac{-\ln(0.10)}{\sqrt{\pi^2 + \ln^2(0.10)}} = \frac{2.3026}{\sqrt{9.8696 + 5.3019}} = 0.5912.$$

Selecting $\zeta = 0.600$ provides margin ($\text{OS} = 9.48\%$). Next, $t_{s,2\%} = \frac{4}{\sigma} \le 0.80\text{ s}$ demands real decay rate $\sigma = \zeta\omega_n \ge 5.00\text{ rad/s}$, hence $\omega_n \ge \frac{5.00}{0.600} = 8.333\text{ rad/s}$. Choosing $\omega_n = 10.0\text{ rad/s}$ and $\zeta = 0.600$ places dominant poles at $-6.00 \pm j8.00\text{ rad/s}$, yielding exact $t_p = \frac{\pi}{8.00} = 0.3927\text{ s}$ and envelope $t_{s,2\%} \approx \frac{4}{6.00} = 0.6667\text{ s}$. Adding a fast LHP pole at $s = -40\text{ rad/s}$ ($40/6 = 6.67 > 5$) leaves dominant performance virtually unchanged, whereas introducing a nearby LHP zero at $s = -6.0\text{ rad/s}$ elevates overshoot well above $10\%$. If instead the plant had a critically damped double pole at $-6.0\text{ rad/s}$ and an RHP zero at $+3.0\text{ rad/s}$, the exact formula predicts peak inverse undershoot of $100\bigl((1 + 6/3)e^{-6/9} - 1\bigr) = 54.03\%$ at $t_{\min} = 1/9 = 0.1111\text{ s}$.

## 5. Model Breakdown & Physical Confounders

1. **Actuator saturation and slew limits:** Canonical $M_p$ and $t_s$ scale linearly with step amplitude, whereas voltage or torque ceilings lengthen rise time and trigger windup overshoot on large steps.
2. **Hidden closed-loop zeros from PI/lead stages:** A PI controller adds an LHP zero at $s = -K_I/K_P$ to $T(s)$; applying pure second-order $M_p(\zeta)$ underpredicts overshoot unless a setpoint prefilter cancels it.
3. **Settling-time envelope discontinuities:** Near $\zeta \approx 0.69$, where the first peak crosses $\pm 2\%$, tiny shifts in $\zeta$ cause abrupt jumps in exact $t_{s,2\%}$.
4. **Nonzero initial energy and sensor filtering:** Residual velocity $\dot{y}(0) \neq 0$ or anti-aliasing filters add extra poles and initial transients absent from the zero-state canonical step response.

All examples here are synthetic mathematical teaching models and do not constitute hardware tuning, aerospace flight qualification, or clinical therapeutic dosing guidance.
