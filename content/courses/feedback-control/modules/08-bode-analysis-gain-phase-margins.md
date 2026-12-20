# Frequency Response, Asymptotic Bode Plots, Gain Margin, and Phase Margin

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Sinusoidal Steady State and Asymptotic Bode Construction

When a stable LTI transfer function $L(s)$ is driven by a sinusoid $u(t) = A\cos(\omega t)$, all homogeneous modes decay and the steady-state output is $y_{ss}(t) = A|L(j\omega)|\cos\bigl(\omega t + \angle L(j\omega)\bigr)$. Factoring $L(j\omega)$ into Bode normalized form isolates elementary terms whose decibel magnitudes $20\log_{10}|L(j\omega)|$ and phases $\angle L(j\omega)$ **add linearly** against $\log_{10}\omega$:

$$L(j\omega) = K_{\text{dc}}\,(j\omega)^{\pm N}\,\frac{\prod_k (1 + j\omega / z_k)}{\prod_i (1 + j\omega / p_i)\,\prod_\ell \bigl(1 + 2\zeta_\ell(j\omega/\omega_{n\ell}) + (j\omega/\omega_{n\ell})^2\bigr)}.$$

The exact asymptotic building blocks are:
- **Constant gain $K_{\text{dc}}$:** Flat $20\log_{10}|K_{\text{dc}}|\text{ dB}$, phase $0^\circ$ ($K_{\text{dc}} > 0$) or $-180^\circ$ ($K_{\text{dc}} < 0$).
- **Origin poles/zeros $(j\omega)^{\pm N}$:** Straight line of slope $\pm 20N\text{ dB/decade}$ passing through $0\text{ dB}$ at $\omega = 1\text{ rad/s}$ (before $K_{\text{dc}}$), constant phase $\pm 90N^\circ$.
- **Simple LHP pole $(1 + j\omega/\omega_c)^{-1}$:** $0\text{ dB}$ asymptote below $\omega_c$ and $-20\text{ dB/dec}$ above $\omega_c$; exact corner error is $-20\log_{10}\sqrt{2} = -3.01\text{ dB}$ at $\omega = \omega_c$, while phase transitions smoothly from $0^\circ$ through $-45^\circ$ (at $\omega_c$) to $-90^\circ$ over roughly two decades $[0.1\omega_c, 10\omega_c]$.
- **Underdamped quadratic poles:** Slope shifts by $-40\text{ dB/dec}$ above $\omega_n$, with exact magnitude $1/(2\zeta)$ at $\omega = \omega_n$ and phase $-90^\circ$ at $\omega_n$.

## 2. First-Principles Derivation: Resonant Peak, Margins, $\mathrm{PM} \approx 100\zeta$, and Delay Margin

### 2.1 Resonant Peak $M_r$ and Closed-Loop $-3\text{ dB}$ Bandwidth

For a canonical second-order closed-loop response $T_2(j\omega) = \frac{1}{(1 - u^2) + j 2\zeta u}$ with normalized frequency $u = \omega/\omega_n$, maximizing $|T_2(j\omega)|$ is equivalent to minimizing the squared denominator $g(u) = (1 - u^2)^2 + 4\zeta^2 u^2$:

$$\frac{dg}{du} = -4u(1 - u^2) + 8\zeta^2 u = 4u\bigl(u^2 - (1 - 2\zeta^2)\bigr) = 0.$$

A positive interior minimum exists **if and only if $\zeta < 1/\sqrt{2} = 0.7071$**, occurring at resonant frequency $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$. Substituting $u_r^2 = 1 - 2\zeta^2$ gives $g(u_r) = 4\zeta^4 + 4\zeta^2(1 - 2\zeta^2) = 4\zeta^2(1 - \zeta^2)$, proving the exact resonant peak:

$$M_r = \sup_\omega |T_2(j\omega)| = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} \qquad \left(0 < \zeta < \frac{1}{\sqrt{2}}\right),$$

whereas for $\zeta \ge 1/\sqrt{2}$, $|T_2(j\omega)|$ decreases monotonically from $1$ ($M_r = 1$). Solving $g(u_{BW}) = 2$ for the $-3\text{ dB}$ bandwidth ($|T_2| = 1/\sqrt{2}$) yields $\omega_{BW} = \omega_n\sqrt{1 - 2\zeta^2 + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$.

### 2.2 Stability Margins and Bode's Gain–Phase Slope Relation

For an open-loop stable, minimum-phase $L(s)$ with single crossovers, the closed-loop characteristic equation $1 + L(j\omega) = 0$ defines two critical crossover frequencies:
- **Gain crossover $\omega_{gc}$:** $|L(j\omega_{gc})| = 1$ ($0\text{ dB}$), giving **Phase Margin** $\mathrm{PM} = 180^\circ + \angle L(j\omega_{gc})$.
- **Phase crossover $\omega_{pc}$:** $\angle L(j\omega_{pc}) = -180^\circ$, giving **Gain Margin** $\mathrm{GM}_{\text{lin}} = \frac{1}{|L(j\omega_{pc})|}$ and $\mathrm{GM}_{\text{dB}} = -20\log_{10}|L(j\omega_{pc})|$.

Why do classical loop-shaping guidelines insist on crossing $0\text{ dB}$ at a slope near $-20\text{ dB/dec}$ rather than $-40\text{ dB/dec}$? By **Bode's Gain–Phase Theorem** (derived from Hilbert/Cauchy contour integration on $\ln L(s)$ for minimum-phase systems), phase at any frequency $\omega_0$ is governed by a weighted average of the local log-magnitude slope:

$$\angle L(j\omega_0) \approx \frac{\pi}{2}\left.\frac{d\ln|L(j\omega)|}{d\ln\omega}\right|_{\omega = \omega_0} \quad [\text{rad}] \iff \angle L(j\omega_0) \approx 90^\circ \times \left(\text{slope in multiples of } 20\text{ dB/dec}\right).$$

Thus a $-20\text{ dB/dec}$ crossover region naturally yields $\angle L \approx -90^\circ$ ($\mathrm{PM} \approx 60^\circ\text{–}90^\circ$), whereas a $-40\text{ dB/dec}$ crossover region drags phase close to $-180^\circ$, collapsing phase margin toward zero!

### 2.3 Exact Proof of the $\mathrm{PM} \approx 100^\circ\zeta$ Damping Approximation

Consider the canonical Type 1 open-loop transfer function $L(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)}$, whose closed-loop transfer function is identically $T_2(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. Setting $|L(j\omega_{gc})|^2 = 1$ with normalized variable $x = (\omega_{gc}/\omega_n)^2 > 0$:

$$\frac{\omega_n^4}{\omega_{gc}^2(\omega_{gc}^2 + 4\zeta^2\omega_n^2)} = 1 \implies x^2 + 4\zeta^2 x - 1 = 0 \implies x = \sqrt{1 + 4\zeta^4} - 2\zeta^2.$$

Now evaluate the exact phase margin at $\omega_{gc} = \omega_n\sqrt{x}$:

$$\mathrm{PM} = 180^\circ - 90^\circ - \arctan\!\left(\frac{\omega_{gc}}{2\zeta\omega_n}\right) = 90^\circ - \arctan\!\left(\frac{\sqrt{x}}{2\zeta}\right) = \arctan\!\left(\frac{2\zeta}{\sqrt{\sqrt{1 + 4\zeta^4} - 2\zeta^2}}\right).$$

Expanding for small-to-moderate damping ($\zeta \le 0.65$) shows $\mathrm{PM}(\zeta)$ is remarkably linear with slope $\frac{d\,\mathrm{PM}}{d\zeta}\big|_{\zeta=0} = \frac{360^\circ}{\pi} \approx 114.6^\circ$, flattening gently so that across $\zeta \in [0.2, 0.65]$ the secant matches $\mathrm{PM} \approx 100^\circ\,\zeta$ to within $3^\circ$ (for instance, $\zeta = 0.500$ gives exact $\mathrm{PM} = 51.83^\circ$ vs. $50^\circ$, and $\zeta = 0.600$ gives exact $59.19^\circ$ vs. $60^\circ$).

### 2.4 Time-Delay Phase Lag and Maximum Delay Margin $\tau_{\max}$

Multiplying any open-loop $L_0(s)$ by pure transport or compute delay $e^{-s\tau_d}$ preserves magnitude identically because $|e^{-j\omega\tau_d}| = 1$ for all $\omega \ge 0$, leaving $\omega_{gc}$ completely unchanged. However, its phase drops linearly without bound, $\angle e^{-j\omega\tau_d} = -\omega\tau_d\text{ rad}$, subtracting directly from phase margin:

$$\mathrm{PM}(\tau_d) = \mathrm{PM}_0 - \frac{180^\circ}{\pi}\,\omega_{gc}\,\tau_d.$$

Marginal instability ($\mathrm{PM} = 0^\circ$) occurs at the exact **delay margin**:

$$\tau_{\max} = \frac{\mathrm{PM}_{0,\text{rad}}}{\omega_{gc}} = \frac{\pi}{180^\circ}\,\frac{\mathrm{PM}_{0,\text{deg}}}{\omega_{gc}}.$$

Raising crossover bandwidth $\omega_{gc}$ therefore shrinks tolerable loop latency inversely—a fundamental trade-off between closed-loop speed and communication/actuator delay robustness.

## 3. Quantitative Scaling & Regime Comparison Table

| Crossover / Margin Regime | Bode Metric Range | Equivalent Damping / Peak $M_r$ | Delay Tolerance ($\tau_{\max}\omega_{gc}$) | Stability & Loop-Shaping Assessment |
| --- | --- | --- | --- | --- |
| Severely underdamped | $\mathrm{PM} < 25^\circ$, $\mathrm{GM} < 3\text{ dB}$ | $\zeta \lesssim 0.25$, $M_r > 2.07$ | $< 0.44\text{ rad}$ | Heavy ringing; fragile to gain or latency drift |
| Marginal servo band | $\mathrm{PM} \in [30^\circ, 45^\circ]$, $\mathrm{GM} \in [4, 6]\text{ dB}$ | $\zeta \approx 0.30\text{–}0.45$, $M_r \approx 1.2\text{–}1.7$ | $0.52\text{–}0.79\text{ rad}$ | Fast response; needs lead margin if delay exists |
| Robust classical target | $\mathrm{PM} \in [45^\circ, 65^\circ]$, $\mathrm{GM} \ge 6\text{ dB}$ | $\zeta \approx 0.45\text{–}0.70$, $M_r \le 1.25$ | $0.79\text{–}1.13\text{ rad}$ | Standard robust target ($\approx -20\text{ dB/dec}$ crossover) |
| Overdamped / conservative | $\mathrm{PM} > 70^\circ$, $\mathrm{GM} > 12\text{ dB}$ | $\zeta > 0.80$, $M_r = 1.00$ | $> 1.22\text{ rad}$ | Very robust to delay; potentially sluggish disturbance rejection |
| Delay-dominated crossover | $\omega_{gc}\tau_d \gtrsim 0.5\text{ rad}$ | Rapid phase roll-off ($-57.3^\circ$ per rad) | $\tau_d$ consumes $> 28.6^\circ$ PM | Must lower $\omega_{gc}$ rather than adding aggressive lead |

## 4. Worked Example: Synthetic Third-Order Bode Crossover and Delay Audit

Consider $L(s) = \frac{40}{s(s + 2)(s + 5)}$.
- **Phase crossover and GM:** Setting $\angle L(j\omega_{pc}) = -90^\circ - \arctan(\omega_{pc}/2) - \arctan(\omega_{pc}/5) = -180^\circ$ requires $\arctan(\omega_{pc}/2) + \arctan(\omega_{pc}/5) = 90^\circ \implies \omega_{pc} = \sqrt{2 \times 5} = \sqrt{10} = 3.1623\text{ rad/s}$. Evaluating magnitude gives $|L(j\sqrt{10})| = \frac{40}{\sqrt{10}\sqrt{14}\sqrt{35}} = \frac{40}{70} = 0.5714$, so $\mathrm{GM}_{\text{lin}} = 1.750$ ($\mathrm{GM}_{\text{dB}} = 4.861\text{ dB}$).
- **Gain crossover, PM, and delay margin:** Solving $\omega_{gc}\sqrt{\omega_{gc}^2 + 4}\sqrt{\omega_{gc}^2 + 25} = 40$ numerically gives $\omega_{gc} = 2.257\text{ rad/s}$, where $\angle L(j2.257) = -90^\circ - 48.45^\circ - 24.30^\circ = -162.75^\circ$, leaving $\mathrm{PM} = 17.25^\circ$ ($\zeta \approx 0.17$, heavy ringing). Even a modest latency of $\tau_{\max} = \frac{17.25 \times \pi/180}{2.257} = 0.133\text{ s}$ drives this loop unstable unless lead compensation raises $\mathrm{PM}$ above $45^\circ$.

## 5. Model Breakdown & Physical Confounders

1. **Open-loop unstable or conditionally stable plants:** Reading $\mathrm{GM} > 1$ and $\mathrm{PM} > 0^\circ$ on a Bode plot fails whenever $L(s)$ has open-loop RHP poles ($P > 0$) or multiple gain/phase crossovers; the full Nyquist criterion is mandatory in those cases.
2. **Non-minimum-phase zeros break Bode's gain–phase relation:** An RHP zero adds $+20\text{ dB/dec}$ magnitude slope just like an LHP zero, yet contributes $-90^\circ$ phase *lag*, violating the slope-to-phase rule and eroding phase margin unexpectedly.
3. **Generous GM/PM hiding poor sensitivity peak $M_s$:** A Nyquist curve can exhibit both $\mathrm{GM} > 6\text{ dB}$ and $\mathrm{PM} > 45^\circ$ while swinging dangerously close to $-1 + j0$ at an intermediate frequency where both gain and phase vary simultaneously (large $M_s$).
4. **Nonlinear frequency distortion (describing functions):** Actuator saturation and backlash introduce harmonics during sinusoidal frequency sweeps, causing apparent gain and phase to depend on test-signal amplitude and invalidating linear Bode superposition.

All transfer functions and margin audits here are original synthetic educational examples carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
