# Second-Order Dynamic Sensor Response: Seismic and MEMS Accelerometers

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Spring-Mass-Damper Transducer Equations and Damping Regimes

Inertial sensors, pressure diaphragms, and MEMS capacitive accelerometers store both kinetic energy in a proof mass $m$ and potential energy in a suspension flexure of stiffness $k$, while viscous or squeeze-film damping $c$ dissipates mechanical power. Relative displacement $y(t)$ under base acceleration $a(t)$ (or applied force $m a(t)$) satisfies the standard second-order differential equation:

$$\frac{1}{\omega_n^2}\ddot{y}(t) + \frac{2\zeta}{\omega_n}\dot{y}(t) + y(t) = K\,a(t), \qquad \omega_n = \sqrt{\frac{k}{m}}, \quad \zeta = \frac{c}{2\sqrt{mk}}, \quad K = \frac{m}{k} = \frac{1}{\omega_n^2}.$$

Notice the fundamental electromechanical gain-bandwidth trade-off: making a MEMS flexure softer (lowering $k$) or adding proof mass $m$ increases static displacement sensitivity $K = 1/\omega_n^2$, yet simultaneously lowers the natural frequency $f_n = \omega_n / (2\pi)$ and narrows usable measurement bandwidth.

Three damping regimes govern transient step behavior:
- **Underdamped ($0 < \zeta < 1$):** The response oscillates at the damped natural frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$, peaking at $t_p = \pi / \omega_d$ with fractional overshoot $M_p = \exp(-\pi\zeta / \sqrt{1 - \zeta^2})$.
- **Critically damped ($\zeta = 1$):** Fastest monotonic step approach with zero overshoot.
- **Overdamped ($\zeta > 1$):** Sluggish non-oscillatory settling governed by two real poles.

## 2. Frequency Response, Resonance Magnification, and Optimal Damping

For harmonic excitation at frequency ratio $r = \omega / \omega_n = f / f_n$, the normalized transfer magnitude and phase are:

$$\frac{|H(j\omega)|}{K} = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \phi(r) = -\arctan\left(\frac{2\zeta r}{1 - r^2}\right).$$

When $\zeta < 1/\sqrt{2} \approx 0.7071$, the magnitude exhibits a resonant peak at $r_r = \sqrt{1 - 2\zeta^2}$ with peak magnification factor $M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$. Lightly damped MEMS devices ($\zeta = 0.05$) can amplify near-resonant vibrations by more than $10\times$, risking mechanical stops or ADC saturation. Choosing $\zeta = 1/\sqrt{2}$ eliminates magnitude peaking completely (maximally flat Butterworth passband), while $\zeta \approx 0.65\text{–}0.70$ yields nearly linear phase $\phi(\omega) \propto -\omega$ across $r < 0.8$, preserving multi-harmonic pulse shapes without phase dispersion. By contrast, seismic vibrometers intentionally operate well above resonance ($r \gg 1$), where relative displacement tracks housing displacement rather than acceleration.

## 3. Worked Example: Synthetic MEMS Capacitive Accelerometer

Consider a synthetic MEMS accelerometer with proof mass $m = 4.00 \times 10^{-8}\text{ kg}$, suspension stiffness $k = 1.579\text{ N/m}$, and damping coefficient $c = 1.508 \times 10^{-4}\text{ N}\cdot\text{s/m}$. Its undamped natural frequency is:

$$\omega_n = \sqrt{\frac{1.579}{4.00 \times 10^{-8}}} = 6283\text{ rad/s}, \qquad f_n = \frac{6283}{2\pi} = 1000\text{ Hz}.$$

Its damping ratio is $\zeta = \frac{1.508 \times 10^{-4}}{2\sqrt{4.00 \times 10^{-8} \times 1.579}} = 0.300$. Under a unit step acceleration, $\omega_d = 6283\sqrt{1 - 0.300^2} = 5993\text{ rad/s}$, producing peak time $t_p = \pi / 5993 = 0.5242\text{ ms}$ and overshoot $M_p = \exp(-\pi \times 0.300 / \sqrt{0.91}) = 37.23\%$. In steady-state harmonic excitation, resonance peaks at $f_r = 1000\sqrt{1 - 2(0.09)} = 905.5\text{ Hz}$ with magnification $M_r = \frac{1}{2(0.300)\sqrt{0.91}} = 1.747$.

## 4. Model Assumptions and Scope Boundaries

This linear lumped spring-mass-damper model assumes small deflections within Hooke's law, frequency-independent viscous damping $c$, and single-axis decoupling. Real MEMS packages exhibit nonlinear squeeze-film air damping at high amplitudes and cross-axis mechanical coupling. All parameters are synthetic teaching data with no aerospace qualification or clinical biomechanics certification.
