# Bode Magnitude and Phase Plots: Asymptotes, Corner Corrections, and RHP Zeros

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Standard Bode Factorization and Elementary Asymptotic Rules

Evaluating a strictly BIBO-stable rational transfer function $H(s)$ along the imaginary axis $s = j\omega$ gives the sinusoidal steady-state frequency response $H(j\omega) = |H(j\omega)|\,\angle H(j\omega)$. Expressing magnitude in **decibels** ($\text{dB}$) via $|H(j\omega)|_{\mathrm{dB}} = 20\log_{10}|H(j\omega)|$ turns products of poles and zeros into linear sums on a logarithmic frequency axis $\log_{10}\omega$. First factor $H(j\omega)$ into **Bode standard (time-constant) form**, normalizing every nonzero corner's constant term to $1$:

$$H(j\omega) = K_0\,(j\omega)^N\,\frac{\prod_k \left(1 + j\frac{\omega}{\omega_{zk}}\right)\prod_q \left(1 - \left(\frac{\omega}{\omega_{nq}}\right)^2 + j2\zeta_q\frac{\omega}{\omega_{nq}}\right)}{\prod_i \left(1 + j\frac{\omega}{\omega_{pi}}\right)\prod_r \left(1 - \left(\frac{\omega}{\omega_{nr}}\right)^2 + j2\zeta_r\frac{\omega}{\omega_{nr}}\right)},$$

where $K_0$ is the low-frequency (or midband) Bode gain constant—strictly distinct from the leading pole-zero gain $K$ unless every corner frequency equals $1\text{ rad/s}$! Each canonical factor obeys straightforward straight-line rules:
1. **Constant gain $K_0$:** Flat magnitude $20\log_{10}|K_0|\text{ dB}$; phase $0^\circ$ ($K_0 > 0$) or $-180^\circ$ ($K_0 < 0$).
2. **Origin pole/zero $(j\omega)^N$:** Exact straight line of slope $+20N\text{ dB/decade}$ passing through $0\text{ dB}$ at $\omega = 1\text{ rad/s}$ (before adding $20\log_{10}|K_0|$), with exact constant phase $+90^\circ \cdot N$ across all $\omega > 0$.
3. **Simple LHP corner $(1 + j\omega/\omega_c)^{\pm 1}$:** Magnitude asymptote stays at $0\text{ dB}$ below $\omega_c$ and transitions to slope $\pm 20\text{ dB/dec}$ above $\omega_c$; phase asymptote runs linearly from $0^\circ$ at $0.1\omega_c$ through $\pm 45^\circ$ at $\omega_c$ to $\pm 90^\circ$ at $10\omega_c$ (slope $\pm 45^\circ/\text{dec}$).
4. **Underdamped quadratic pair $\left[1 - (\omega/\omega_0)^2 + j2\zeta(\omega/\omega_0)\right]^{\mp 1}$:** Slope breaks by $\mp 40\text{ dB/dec}$ above $\omega_0$ and phase transitions by $\mp 180^\circ$ around $\omega_0$, with strong resonant peaking or notching when $\zeta$ is small.

## 2. First-Principles Derivation: Logarithmic Decomposition, Second-Order Resonant Peak $M_r$, and Maximum Phase Slope

### 2.1 Logarithmic dB/Decade Decomposition and Exact Corner Errors of Real Poles and Zeros

Take $20\log_{10}|\cdot|$ and $\arg(\cdot)$ of the Bode standard factorization directly:

$$|H(j\omega)|_{\mathrm{dB}} = 20\log_{10}|K_0| + 20N\log_{10}\omega + \sum_k 20\log_{10}\sqrt{1 + \left(\frac{\omega}{\omega_{zk}}\right)^2} - \sum_i 20\log_{10}\sqrt{1 + \left(\frac{\omega}{\omega_{pi}}\right)^2} + \text{quad. terms},$$

$$\angle H(j\omega) = \angle K_0 + 90^\circ N + \sum_k \arctan\!\left(\frac{\omega}{\omega_{zk}}\right) - \sum_i \arctan\!\left(\frac{\omega}{\omega_{pi}}\right) + \text{quad. terms}.$$

For a single real LHP factor $F(ju) = (1 + ju)^{\pm 1}$ with normalized frequency $u = \omega/\omega_c$, expanding in the asymptotic regimes $u \ll 1$ and $u \gg 1$ gives exact dB slope and corner error:
- **Below corner ($u \ll 1$):** $\pm 10\log_{10}(1 + u^2) \approx \pm\frac{10}{\ln 10}u^2 \to 0\text{ dB}$ (zero slope).
- **Above corner ($u \gg 1$):** $\pm 10\log_{10}(u^2 + 1) = \pm 20\log_{10} u \pm 10\log_{10}(1 + u^{-2}) \to \pm 20\log_{10} u$, confirming an exact slope of $\pm 20\text{ dB}$ per factor-of-10 increase in $\omega$ ($\pm 6.021\text{ dB/octave}$).
- **Exact corner & octave errors:** Evaluating the difference between exact $\pm 10\log_{10}(1 + u^2)$ and the straight-line asymptote gives:
  - At $u = 1$ ($\omega = \omega_c$): $\Delta_{\mathrm{dB}}(1) = \pm 10\log_{10}(2) = \pm 3.0103\text{ dB}$.
  - At $u = 0.5$ or $u = 2$ (one octave away): $\Delta_{\mathrm{dB}} = \pm 10\log_{10}(1.25) = \pm 0.9691\text{ dB}$ (symmetrical in $\log\omega$!).
  - At $u = 0.1$ or $u = 10$ (one decade away): $\Delta_{\mathrm{dB}} = \pm 10\log_{10}(1.01) = \pm 0.0432\text{ dB}$ (negligible).
- **Exact phase error of the two-decade straight line:** At $u = 0.1$, exact phase is $\pm\arctan(0.1) = \pm 5.711^\circ$ vs. $0^\circ$ asymptote (error $\pm 5.71^\circ$); at $u = 10$, exact phase is $\pm\arctan(10) = \pm 84.289^\circ$ vs. $\pm 90^\circ$ (identical $\mp 5.71^\circ$ error); at $u = 1$, exact and asymptotic phases agree identically at $\pm 45.0^\circ$.

### 2.2 Exact Second-Order Resonant Peak Magnitude $M_r$ and Frequency $\omega_r$

Consider the canonical normalized second-order low-pass quadratic factor

$$H_2(ju) = \frac{1}{(1 - u^2) + j 2\zeta u}, \qquad u \triangleq \frac{\omega}{\omega_0} > 0, \qquad \zeta > 0.$$

Maximizing $|H_2(ju)| = 1/\sqrt{g(u)}$ over $u > 0$ is equivalent to minimizing the squared denominator polynomial $g(u) \triangleq (1 - u^2)^2 + 4\zeta^2 u^2 = u^4 + 2(2\zeta^2 - 1)u^2 + 1$. Differentiating with respect to $u$:

$$\frac{dg}{du} = 4u^3 + 4(2\zeta^2 - 1)u = 4u\Bigl(u^2 - \bigl(1 - 2\zeta^2\bigr)\Bigr) = 0.$$

Because $u > 0$, a real positive stationary point exists **if and only if $1 - 2\zeta^2 > 0$, i.e., $\zeta < 1/\sqrt{2} \approx 0.7071$**! (Checking the second derivative $g''(u_r) = 8(1 - 2\zeta^2) > 0$ confirms a strict global minimum of $g$, hence a strict peak of $|H_2|$.) Solving for $\omega_r = u_r \omega_0$ and substituting $u_r^2 = 1 - 2\zeta^2$ back into $g(u_r)$ gives

$$g(u_r) = \bigl(2\zeta^2\bigr)^2 + 4\zeta^2\bigl(1 - 2\zeta^2\bigr) = 4\zeta^2\bigl(1 - \zeta^2\bigr),$$

which proves the **exact resonant peak frequency and peak magnitude**:

$$\omega_r = \omega_0\sqrt{1 - 2\zeta^2}, \qquad M_r \triangleq \max_{\omega \ge 0}|H_2(j\omega)| = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} \qquad \left(0 < \zeta < \frac{1}{\sqrt{2}}\right).$$

For $\zeta \ge 1/\sqrt{2}$, $g'(u) > 0$ for all $u > 0$, so $|H_2(j\omega)|$ decreases monotonically from its DC value $M_r = 1$ ($0\text{ dB}$) with **zero resonant peaking**—precisely why $\zeta = 1/\sqrt{2}$ defines the second-order maximally flat Butterworth filter! Compare the three distinct characteristic frequencies of an underdamped second-order circuit whenever $0 < \zeta < 1/\sqrt{2}$:

$$\omega_r = \omega_0\sqrt{1 - 2\zeta^2} \;<\; \omega_d = \omega_0\sqrt{1 - \zeta^2} \;<\; \omega_0,$$

and note that the exact peak $M_r = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$ always sits slightly *higher* than the exact magnitude at $\omega = \omega_0$, $|H_2(j\omega_0)| = \frac{1}{2\zeta}$ (for example, at $\zeta = 0.200$, $M_r = 2.5516 = +8.136\text{ dB}$ at $\omega_r = 0.9592\,\omega_0$, compared to $|H_2(j\omega_0)| = 2.500 = +7.959\text{ dB}$).

### 2.3 Exact Maximum Phase Slope and Minimum-Phase vs. Non-Minimum-Phase (RHP) Zeros

How steep does the true phase curve actually become on a logarithmic frequency plot? Let $x = \log_{10} u = \frac{\ln u}{\ln 10}$ (frequency measured in **decades**), so $u = 10^x$ and $\frac{du}{dx} = u\ln 10$. For a simple real LHP corner $\phi_1(u) = \pm\arctan(u)$ (in radians), apply the chain rule:

$$\frac{d\phi_1}{dx} = \frac{d\phi_1}{du}\frac{du}{dx} = \pm\frac{1}{1 + u^2}\cdot u\ln 10 = \pm\frac{\ln 10}{u + u^{-1}} \quad \text{[rad/decade]}.$$

By the AM–GM inequality $u + u^{-1} \ge 2$ with equality uniquely at $u = 1$ ($\omega = \omega_c$), the phase slope reaches its exact **global maximum** strictly at the corner frequency $\omega_c$:

$$\left|\frac{d\phi_1}{d(\log_{10}\omega)}\right|_{\max} = \frac{\ln 10}{2}\text{ rad/dec} = \frac{180^\circ}{\pi}\cdot\frac{2.30259}{2} = 65.96^\circ/\text{dec},$$

nearly $47\%$ steeper than the $\pm 45^\circ/\text{dec}$ two-decade straight-line secant! Repeating the identical differentiation on the underdamped quadratic pole phase $\phi_2(u) = -\arctan\!\left(\frac{2\zeta u}{1 - u^2}\right)$ yields

$$\frac{d\phi_2}{d(\log_{10}\omega)} = -\frac{2\zeta u(1 + u^2)\ln 10}{(1 - u^2)^2 + 4\zeta^2 u^2} \implies \left.\frac{d\phi_2}{d(\log_{10}\omega)}\right|_{u = 1} = -\frac{\ln 10}{\zeta}\text{ rad/dec} = -\frac{131.93^\circ}{\zeta}\text{ per decade}.$$

Thus, as $\zeta$ becomes small, the phase drop around $\omega_0$ steepens inversely with $\zeta$ (a $\zeta = 0.10$ pole plunges at $-1319^\circ/\text{dec}$ right through $-90^\circ$!).

Finally, compare an LHP zero $(1 + j\omega/\omega_z)$ with its mirror **right-half-plane (RHP) zero** $(1 - j\omega/\omega_z)$: both share the identical magnitude $\sqrt{1 + (\omega/\omega_z)^2}$ at *every* frequency, yet their phases are exact negatives ($\pm\arctan(\omega/\omega_z)$), creating a frequency-dependent **non-minimum-phase deficit**:

$$\Delta\phi_{\mathrm{NMP}}(\omega) = \angle(1 - j\omega/\omega_z) - \angle(1 + j\omega/\omega_z) = -2\arctan\!\left(\frac{\omega}{\omega_z}\right) \in \bigl(0^\circ, -180^\circ\bigr).$$

Bode magnitude sweeps alone can therefore never distinguish an LHP zero from an RHP zero; phase measurement (or step initial undershoot) is strictly required.

## 3. Quantitative Scaling & Regime Comparison Table

| Elementary Bode Factor | High-$\omega$ Mag Slope | Corner / Peak Correction (Exact vs. Asymptote) | Exact Max Phase Slope (at $\omega_c$ or $\omega_0$) | Total Phase Swing ($0 \to \infty$) |
| --- | --- | --- | --- | --- |
| Simple LHP pole $(1 + j\omega/\omega_p)^{-1}$ | $-20\text{ dB/dec}$ | $-3.01\text{ dB}$ at $\omega_p$; $-0.97\text{ dB}$ at $\omega_p/2, 2\omega_p$ | $-65.96^\circ/\text{dec}$ (vs. $-45^\circ/\text{dec}$ approx.) | $0^\circ \to -90^\circ$ |
| Simple LHP zero $(1 + j\omega/\omega_z)$ | $+20\text{ dB/dec}$ | $+3.01\text{ dB}$ at $\omega_z$; $+0.97\text{ dB}$ at $\omega_z/2, 2\omega_z$ | $+65.96^\circ/\text{dec}$ | $0^\circ \to +90^\circ$ |
| Simple RHP zero $(1 - j\omega/\omega_z)$ | $+20\text{ dB/dec}$ | $+3.01\text{ dB}$ (identical mag to LHP zero!) | $-65.96^\circ/\text{dec}$ (phase *lag*!) | $0^\circ \to -90^\circ$ |
| Quadratic pole ($\zeta = 0.7071$) | $-40\text{ dB/dec}$ | $-3.01\text{ dB}$ at $\omega_0$; $M_r = 0\text{ dB}$ (no peak) | $-186.6^\circ/\text{dec}$ at $\omega_0$ | $0^\circ \to -180^\circ$ |
| Quadratic pole ($\zeta = 0.200$) | $-40\text{ dB/dec}$ | $+7.96\text{ dB}$ at $\omega_0$; peak $M_r = +8.14\text{ dB}$ at $0.959\omega_0$ | $-659.6^\circ/\text{dec}$ at $\omega_0$ | $0^\circ \to -180^\circ$ |

## 4. Worked Example: Exact vs. Asymptotic Bode Audit

Consider the transfer function $H(s) = \frac{20.0\,(1 + s/100)}{(1 + s/10.0)(1 + s/1000)}$.

1. **DC level and asymptotic magnitude:** At low frequencies ($\omega \ll 10\text{ rad/s}$), $20\log_{10}(20.0) = +26.02\text{ dB}$. From $\omega = 10$ to $\omega = 100\text{ rad/s}$, the pole at $10$ drops the asymptote at $-20\text{ dB/dec}$ to $26.02 - 20.00 = +6.02\text{ dB}$ at $\omega = 100\text{ rad/s}$. Above $100\text{ rad/s}$, the zero at $100$ flattens the slope to $0\text{ dB/dec}$ until the second pole at $1000\text{ rad/s}$ resumes $-20\text{ dB/dec}$.
2. **Exact magnitude and phase at $\omega = 100\text{ rad/s}$:**
   $$H(j100) = \frac{20.0\,(1 + j1.00)}{(1 + j10.0)(1 + j0.100)} \implies |H(j100)| = \frac{20\sqrt{2}}{\sqrt{101}\sqrt{1.01}} = 2.8004 = +8.944\text{ dB}.$$
   The exact value $+8.944\text{ dB}$ sits $+2.92\text{ dB}$ above the $+6.02\text{ dB}$ corner asymptote—specifically $+3.010\text{ dB}$ from the zero corner minus $2 \times 0.0432 = 0.086\text{ dB}$ from the two poles sitting one decade above and below! Meanwhile, exact phase at $\omega = 100\text{ rad/s}$ is
   $$\angle H(j100) = \arctan(1) - \arctan(10) - \arctan(0.1) = 45^\circ - 84.29^\circ - 5.71^\circ = -45.0^\circ.$$

## 5. Model Breakdown & Bench Confounders

1. **Unstable RHP Poles Have No Physical Steady-State Bode Sweep:** Algebraically substituting $s = j\omega$ into $H(s) = 1/(s - 10)$ produces a smooth magnitude curve, yet no physical network analyzer can measure it open-loop because the unstable natural mode $e^{+10t}$ immediately rails the circuit.
2. **Phase Wrapping ($\pm 180^\circ$ Discontinuity):** Network analyzers and oscilloscopes report phase modulo $360^\circ$ in $(-180^\circ, +180^\circ]$; failing to unwrap phase across multiple poles hides true cumulative lag and can confuse an RHP zero with a polarity inversion.
3. **Log-Sweep Frequency Resolution Missing High-$Q$ Peaks:** Stepping a discrete frequency sweep too coarsely (e.g., 10 points/decade) skips right over a narrow resonant peak $\omega_r$ when $\zeta < 0.05$, severely underestimating $M_r$ and misreporting $\omega_r$.
4. **Noise Floor and Capacitive Feedthrough Flattening Deep Stopbands:** In real bench Bode sweeps, stray board capacitance and analyzer noise floors cap measurable attenuation around $-60$ to $-90\text{ dB}$, causing the measured stopband slope to flatten out rather than falling indefinitely at $-40$ or $-60\text{ dB/dec}$.

All transfer functions and Bode sweeps in this module are original synthetic teaching examples carrying no hardware loop-commissioning, utility stability, or clinical device claims.
