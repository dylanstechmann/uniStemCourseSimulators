# Second-Order Dynamic Sensor Response: Seismic and MEMS Accelerometers

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Spring-Mass-Damper Transducer Equations and Damping Regimes

Inertial accelerometers, pressure diaphragms, moving-coil geophones, and MEMS capacitive proof-mass sensors store kinetic energy $\frac{1}{2} m \dot{y}^2$ in a proof mass $m$ and elastic potential energy $\frac{1}{2} k y^2$ in a suspension flexure of stiffness $k$, while viscous or squeeze-film damping $c$ dissipates power $c \dot{y}^2$. Applying Newton's second law in the accelerating housing frame—where housing displacement $z(t)$ creates inertial force $-m \ddot{z}(t) = -m a(t)$ on the proof mass—yields the governing ODE for relative deflection $y(t)$:

$$m\ddot{y}(t) + c\dot{y}(t) + k y(t) = m a(t).$$

Dividing by $m$ and defining undamped natural angular frequency $\omega_n = \sqrt{k/m}$, damping ratio $\zeta = \frac{c}{2\sqrt{mk}}$, and static sensitivity $K = m/k = 1/\omega_n^2$ gives the canonical second-order equation:

$$\ddot{y}(t) + 2\zeta\omega_n \dot{y}(t) + \omega_n^2 y(t) = K\omega_n^2 u(t), \qquad \frac{1}{\omega_n^2}\ddot{y} + \frac{2\zeta}{\omega_n}\dot{y} + y = K u(t),$$

with $u(t) = a(t)$. This exposes the fundamental electromechanical **sensitivity–bandwidth trade-off**: softening $k$ or increasing $m$ raises static sensitivity $K = 1/\omega_n^2$ quadratically as $f_n^{-2}$, while simultaneously lowering $f_n = \omega_n / (2\pi)$ and narrowing usable bandwidth.

The characteristic roots $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$ partition step transients into three regimes:
- **Underdamped ($0 < \zeta < 1$):** Oscillates at damped frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$, peaking at $t_p = \pi / \omega_d$ with fractional overshoot $M_p = \exp\!\left(-\pi\zeta / \sqrt{1 - \zeta^2}\right)$.
- **Critically damped ($\zeta = 1$):** Repeated pole $s = -\omega_n$; fastest monotonic approach with zero overshoot.
- **Overdamped ($\zeta > 1$):** Two distinct real poles; the slower pole creates sluggish settling.

## First-Principles Derivation

### Underdamped Step Overshoot and Peak Time

For a unit step input $u(t) = u_0$ ($t \ge 0$) applied to a quiescent underdamped transducer ($0 < \zeta < 1$, $y(0) = \dot{y}(0) = 0$), solving $\ddot{y} + 2\zeta\omega_n\dot{y} + \omega_n^2 y = K\omega_n^2 u_0$ with complex roots $-\zeta\omega_n \pm j\omega_d$ ($\omega_d = \omega_n\sqrt{1 - \zeta^2}$) yields:

$$\frac{y(t)}{K u_0} = 1 - e^{-\zeta\omega_n t}\!\left(\cos\omega_d t + \frac{\zeta}{\sqrt{1 - \zeta^2}}\sin\omega_d t\right) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1 - \zeta^2}}\sin(\omega_d t + \theta), \qquad \theta = \arccos\zeta.$$

Differentiating gives $\frac{\dot{y}(t)}{K u_0} = \frac{\omega_n}{\sqrt{1 - \zeta^2}} e^{-\zeta\omega_n t}\sin(\omega_d t)$, whose first positive zero occurs at $\omega_d t_p = \pi$, proving $t_p = \pi / \omega_d$. Substituting $\omega_d t_p = \pi$ back into $y(t)$ yields fractional peak overshoot $M_p = \frac{y(t_p) - K u_0}{K u_0} = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right)$, a pure function of $\zeta$ independent of $\omega_n$.

### Transfer Function, Resonant Frequency, and Peak Magnification $M_r$

Setting $d/dt \to j\omega$ and defining frequency ratio $r \equiv \omega / \omega_n = f / f_n$ gives the complex frequency response:

$$H(j\omega) = \frac{K\omega_n^2}{(\omega_n^2 - \omega^2) + j(2\zeta\omega_n\omega)} = \frac{K}{(1 - r^2) + j(2\zeta r)},$$

with normalized magnitude and phase:

$$M(r) \equiv \frac{|H(j\omega)|}{K} = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \phi(r) = -\operatorname{atan2}\!\left(2\zeta r,\; 1 - r^2\right).$$

To locate any resonant maximum, minimize the denominator radicand $D(w) = (1 - w)^2 + 4\zeta^2 w$ with respect to $w \equiv r^2 \ge 0$:

$$\frac{dD}{dw} = -2(1 - w) + 4\zeta^2 = 0 \implies w_r = r_r^2 = 1 - 2\zeta^2.$$

An interior peak ($r_r > 0$) exists **if and only if** $\zeta < 1/\sqrt{2} \approx 0.7071$, occurring at $f_r = f_n\sqrt{1 - 2\zeta^2}$. Substituting $w_r = 1 - 2\zeta^2$ gives $D(w_r) = 4\zeta^4 + 4\zeta^2(1 - 2\zeta^2) = 4\zeta^2(1 - \zeta^2)$, yielding the exact **resonant peak magnification**:

$$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} \qquad \left(0 < \zeta < \frac{1}{\sqrt{2}}\right).$$

Lightly damped MEMS resonators ($\zeta = 0.05$) amplify near-resonant vibrations by $M_r = 10.01 \approx Q = 1/(2\zeta)$, risking mechanical stop impact or ADC saturation.

### Optimal Damping: Maximally Flat Passband vs. Linear Phase Fidelity

1. **Maximally flat magnitude ($\zeta = 1/\sqrt{2} \approx 0.7071$):** Substituting $2\zeta^2 = 1$ cancels the $r^2$ term in $D(r^2) = 1 + r^4$, giving Butterworth response $M(r) = (1 + r^4)^{-1/2}$ with zero resonant peaking, amplitude flat within $2\%$ up to $r = 0.452$, and modest $4.32\%$ step overshoot.
2. **Linear phase and pulse fidelity ($\zeta \approx 0.65\text{–}0.707$):** Preserving multi-harmonic pulse shapes requires constant group delay $\tau_g(\omega) = -d\phi / d\omega$. Differentiating $\phi(r)$ yields:
   $$\omega_n \tau_g(r) = -\frac{d\phi}{dr} = \frac{2\zeta(1 + r^2)}{(1 - r^2)^2 + 4\zeta^2 r^2} = 2\zeta\!\left[1 + (3 - 4\zeta^2)r^2 + \mathcal{O}(r^4)\right].$$
   Zeroing the $r^2$ dispersion term gives the 2nd-order Bessel point $\zeta = \sqrt{3}/2 \approx 0.866$, while balancing flat passband gain against near-linear phase across $r < 0.8$ places practical accelerometer damping around $\zeta \approx 0.65\text{–}0.707$.

### Accelerometer vs. Seismic Vibrometer Frequency-Band Duality

For harmonic housing displacement $z(t) = Z_0 e^{j\omega t}$, housing acceleration is $a(t) = -\omega^2 Z_0 e^{j\omega t}$, yielding the displacement-to-displacement transfer ratio:

$$\frac{Y(j\omega)}{Z(j\omega)} = \frac{r^2}{(1 - r^2) + j(2\zeta r)}, \qquad \left|\frac{Y}{Z}\right| = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}.$$

Two asymptotic bands give opposite physical instruments from the same mechanism:
- **Accelerometer band ($r \ll 1$, stiff spring, high $f_n$):** $|Y| \approx r^2 |Z| = |a| / \omega_n^2$, so deflection tracks **base acceleration** $a(t)$.
- **Seismic vibrometer band ($r \gg 1$, soft spring, low $f_n$):** $|Y| / |Z| \to 1$ ($\phi \to -180^\circ$). The proof mass stays inertially stationary while the housing moves around it, so $y(t) \approx -z(t)$ directly senses **housing displacement** (or velocity via an inductive coil).

## Quantitative Scaling & Regime Comparison

| Damping / Operating Regime | Parameter Condition | Resonant Peak $M_r$ | Step Overshoot $M_p$ | Primary Engineering Trade-Off |
| --- | --- | --- | --- | --- |
| Lightly damped resonator | $\zeta \le 0.1$ | $\approx 1/(2\zeta) \ge 5.0$ | $\ge 72.9\%$ | High $Q$ narrowband sensing; severe ringing and clip risk |
| Moderate underdamping | $\zeta = 0.30$ | $1.747$ at $0.906\,f_n$ | $37.2\%$ | Fast rise, poor amplitude flatness above $\sim 0.25\,f_n$ |
| Optimal flat / pulse band | $\zeta = 0.65\text{–}0.707$ | $1.000\text{–}1.012$ | $4.3\%\text{–}6.8\%$ | Broad flat band ($r \lesssim 0.45$ within $2\%$), low phase error |
| Bessel linear-phase point | $\zeta = \sqrt{3}/2 \approx 0.866$ | None ($1.000$ at DC) | $0.43\%$ | Flattest group delay $\tau_g$; narrower amplitude band |
| Critically damped | $\zeta = 1.00$ | None | $0\%$ | Fastest non-oscillatory settling; $-6\text{ dB}$ at $f_n$ |
| Accelerometer vs. vibrometer | $r \ll 1$ vs. $r \gg 1$ | Avoid $r \approx 1$ | Mode-dependent | High $f_n$ senses acceleration; low $f_n$ senses displacement |

## 3. Worked Example: Synthetic MEMS Capacitive Accelerometer

Consider a synthetic MEMS accelerometer with $m = 4.00 \times 10^{-8}\text{ kg}$, $k = 1.579\text{ N/m}$, and $c = 1.508 \times 10^{-4}\text{ N}\cdot\text{s/m}$.

1. **Natural frequency and static sensitivity:** $\omega_n = \sqrt{1.579 / (4.00 \times 10^{-8})} = 6283\text{ rad/s}$, $f_n = 1000\text{ Hz}$, and $K = 1/\omega_n^2 = 2.533 \times 10^{-8}\text{ m/(m/s}^2)$ ($248.5\text{ nm}$ per $1\,g$).
2. **Damping and step transient:** $\zeta = \frac{1.508 \times 10^{-4}}{2\sqrt{4.00 \times 10^{-8} \times 1.579}} = 0.300$. Damped frequency $\omega_d = 6283\sqrt{1 - 0.09} = 5993\text{ rad/s}$ gives $t_p = \pi / 5993 = 0.5242\text{ ms}$ and overshoot $M_p = \exp(-\pi \times 0.300 / \sqrt{0.91}) = 37.23\%$.
3. **Harmonic resonance:** Since $\zeta < 0.7071$, peaking occurs at $f_r = 1000\sqrt{1 - 0.18} = 905.5\text{ Hz}$ with $M_r = \frac{1}{2(0.300)\sqrt{0.91}} = 1.747$ ($+4.85\text{ dB}$). Raising damping to $c = 3.554 \times 10^{-4}\text{ N}\cdot\text{s/m}$ ($\zeta = 0.7071$) removes the resonant peak, cuts overshoot to $4.32\%$, and holds amplitude within $2\%$ up to $452\text{ Hz}$.

## Model Breakdown & Hardware Confounders

Real inertial sensors depart from the linear single-DOF spring-mass-damper equation under mechanical and packaging parasitics:

- **Nonlinear squeeze-film gas damping:** In narrow MEMS gaps ($d_0 \sim 1\text{–}3\ \mu\text{m}$), trapped gas exhibits amplitude-dependent damping $c(y) \propto (1 - y/d_0)^{-3}$, high-frequency pneumatic spring stiffening, and temperature-dependent viscosity drift.
- **Electrostatic spring softening:** Bias voltage $V_b$ across capacitive sense electrodes lowers effective stiffness to $k_{\text{eff}} = k_{\text{mech}} - \varepsilon_0 A V_b^2 / d_0^3$, reducing $f_n$ and causing irreversible pull-in instability at excessive bias.
- **Cross-axis coupling and mounting resonance:** Flexure asymmetry introduces $1\%\text{–}5\%$ transverse-axis crosstalk, while compliant adhesive pads or mounting fixtures create external resonances below the datasheet $f_n$.
- **Thermomechanical Brownian floor:** Viscous damping $c$ generates white acceleration noise $a_n = \sqrt{4 k_B T c} / m = \sqrt{4 k_B T \omega_n / (m Q)}$, bounding resolution on sub-microgram proof masses.

All parameters above are synthetic teaching data with no aerospace qualification, vibration certification, or clinical biomechanics validation.
