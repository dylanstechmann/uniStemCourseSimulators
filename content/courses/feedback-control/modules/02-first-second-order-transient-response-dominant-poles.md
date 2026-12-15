# First- and Second-Order Transient Response, Dominant Poles, and Extra Zeros

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. First-Order Dynamics and Standard Second-Order Parameterization

A stable first-order transfer function $T_1(s) = \frac{K}{\tau s + 1}$ with pole $s = -1/\tau$ responds to a unit step with $y(t) = K(1 - e^{-t/\tau})$, exhibiting zero overshoot, rise time $t_r(10\%\text{–}90\%) = \tau\ln 9 \approx 2.197\,\tau$, and 2% settling time $t_s \approx 4\tau$ ($e^{-4} = 0.0183 < 0.02$).

Canonical unity-DC-gain second-order systems are parameterized by natural frequency $\omega_n > 0$ and damping ratio $\zeta$:

$$T_2(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}.$$

The characteristic poles classify four dynamic regimes:
- **Undamped ($\zeta = 0$):** Purely imaginary poles at $s = \pm j\omega_n$, sustaining constant-amplitude oscillation.
- **Underdamped ($0 < \zeta < 1$):** Complex conjugate poles $s = -\sigma \pm j\omega_d$, where real decay rate $\sigma = \zeta\omega_n$ and damped oscillation frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ form pole angle $\theta = \arccos(\zeta)$ from the negative real axis.
- **Critically damped ($\zeta = 1$):** Repeated real pole at $s = -\omega_n$, giving the fastest non-overshooting step response.
- **Overdamped ($\zeta > 1$):** Two distinct real poles $-\omega_n\left(\zeta \pm \sqrt{\zeta^2 - 1}\right)$.

## 2. Underdamped Step Performance Metrics

For an ideal canonical second-order system ($0 < \zeta < 1$, zero finite zeros) subjected to a unit step, solving $y(t) = 1 - \frac{e^{-\sigma t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \arccos\zeta)$ yields exact peak time $t_p$ and fractional/percent overshoot $\%\text{OS}$, together with the envelope 2% and 5% settling times:

$$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}, \qquad \%\text{OS} = 100\,\exp\!\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right),$$

$$t_{s,2\%} \approx \frac{4}{\zeta\omega_n} = \frac{4}{\sigma}, \qquad t_{s,5\%} \approx \frac{3}{\zeta\omega_n} = \frac{3}{\sigma}.$$

Inverting the overshoot relation gives the target damping ratio directly from a maximum overshoot specification $M_p = \%\text{OS}/100$:

$$\zeta = \frac{-\ln(M_p)}{\sqrt{\pi^2 + \ln^2(M_p)}}.$$

Geometrically, $t_s \le T_{\text{spec}}$ constrains poles to the left of vertical line $\text{Re}(s) = -4/T_{\text{spec}}$, $\%\text{OS} \le M_p$ constrains poles inside the cone $|\theta| \le \arccos\zeta$, and $t_p \le t_{p,\text{spec}}$ requires $|\text{Im}(s)| = \omega_d \ge \pi/t_{p,\text{spec}}$.

## 3. Dominant-Pole Approximation and Effects of Extra Poles and Zeros

Higher-order closed-loop systems frequently pair two slow complex poles at $-\zeta\omega_n \pm j\omega_d$ with a fast real pole at $s = -p_3$ (or a finite zero at $s = -z$).
- **Extra LHP pole ($p_3 > 5\zeta\omega_n$):** When the fast pole lies at least five times farther into the left half-plane than $\sigma = \zeta\omega_n$, its transient residue decays rapidly, leaving the second-order formulas accurate to within a few percent; closer LHP poles add lag, increasing rise time and slightly reducing overshoot.
- **Extra LHP zero ($s + z$, $z > 0$):** Writing $T(s) = \frac{\omega_n^2(s/z + 1)}{s^2 + 2\zeta\omega_n s + \omega_n^2} = T_2(s) + \frac{1}{z}\dot{T}_2(s)$ adds a positive derivative kick to the step response, **increasing overshoot** and shortening rise time whenever $z$ is comparable to $\zeta\omega_n$.
- **Extra RHP zero ($1 - s/z$, $z > 0$, non-minimum phase):** Subtracting $\frac{1}{z}\dot{T}_2(s)$ forces the initial step slope negative, producing **initial inverse response (undershoot)** before tracking the positive steady-state target.

## 4. Worked Example: Synthetic Pitch-Rate Loop Specification Mapping

Suppose a synthetic actuator loop requires $\%\text{OS} \le 10.0\%$ and 2% settling time $t_{s,2\%} \le 0.80\text{ s}$. First, invert $M_p = 0.10$:

$$\zeta = \frac{-\ln(0.10)}{\sqrt{\pi^2 + \ln^2(0.10)}} = \frac{2.3026}{\sqrt{9.8696 + 5.3019}} = 0.5912.$$

Setting $\zeta = 0.600$ provides margin ($\text{OS} = 9.48\%$). Next, $t_{s,2\%} = \frac{4}{\sigma} \le 0.80\text{ s}$ requires real decay rate $\sigma = \zeta\omega_n \ge 5.00\text{ rad/s}$, hence $\omega_n \ge \frac{5.00}{0.600} = 8.333\text{ rad/s}$. Choosing $\omega_n = 10.0\text{ rad/s}$ and $\zeta = 0.600$ places poles at $-6.00 \pm j8.00\text{ rad/s}$, achieving $t_p = \frac{\pi}{8.00} = 0.3927\text{ s}$ and $t_{s,2\%} = \frac{4}{6.00} = 0.6667\text{ s}$. Adding an extra fast pole at $s = -40\text{ rad/s}$ ($40/6 = 6.67 > 5$) leaves the dominant behavior intact, whereas a left-half-plane zero at $s = -6.0\text{ rad/s}$ would sharply elevate overshoot beyond $10\%$.

## 5. Model Assumptions and Scope Boundaries

Canonical overshoot and settling equations assume zero initial energy, linear step inputs without rate or amplitude saturation, and exact pole dominance without nearby LHP/RHP zeros. All examples are synthetic mathematical models and do not constitute hardware tuning or flight/clinical qualification.
