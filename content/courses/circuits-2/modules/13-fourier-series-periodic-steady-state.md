# Fourier Series and Periodic Steady-State Circuit Response

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Trigonometric and Exponential Fourier Series and Symmetry Rules

Any piecewise-smooth periodic waveform $x(t)$ with fundamental period $T$ and fundamental angular frequency $\omega_0 = 2\pi / T$ decomposes into an infinite orthogonal sum of DC and sinusoidal harmonics $n\omega_0$ ($n = 1, 2, 3, \dots$):

$$x(t) = a_0 + \sum_{n=1}^{\infty}\left(a_n \cos n\omega_0 t + b_n \sin n\omega_0 t\right) = a_0 + \sum_{n=1}^{\infty} C_n \cos(n\omega_0 t + \theta_n),$$

where $C_n = \sqrt{a_n^2 + b_n^2}$, $\theta_n = -\operatorname{atan2}(b_n, a_n)$, and the Fourier coefficients follow from inner-product integrals over any full period:

$$a_0 = \frac{1}{T}\int_0^T x(t)\,dt, \qquad a_n = \frac{2}{T}\int_0^T x(t)\cos(n\omega_0 t)\,dt, \qquad b_n = \frac{2}{T}\int_0^T x(t)\sin(n\omega_0 t)\,dt.$$

Equivalently, Euler's identity yields the two-sided **complex exponential Fourier series** $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ with $c_0 = a_0$ and $c_n = \frac{1}{2}(a_n - jb_n) = c_{-n}^*$ for real $x(t)$. Waveform symmetry eliminates entire harmonic classes before integration:
- **Even symmetry ($x(-t) = x(t)$):** all $b_n = 0$ (cosine terms only).
- **Odd symmetry ($x(-t) = -x(t)$):** $a_0 = 0$ and all $a_n = 0$ (sine terms only).
- **Half-wave symmetry ($x(t + T/2) = -x(t)$):** $a_0 = 0$ and **all even harmonics vanish** ($a_{2k} = b_{2k} = 0$, leaving only odd harmonics $n = 1, 3, 5, \dots$).

## 2. Harmonic Phasor Superposition, Parseval Power, THD, and True Power Factor

For a linear time-invariant circuit with transfer function or impedance evaluated at each harmonic $\omega_n = n\omega_0$, **frequency-by-frequency phasor superposition** computes each harmonic output phasor $\mathbf{Y}_n = H(jn\omega_0)\,\mathbf{X}_n$ independently and reassembles the periodic steady-state time waveform:

$$y(t) = y_{\text{dc}} + \sum_{n=1}^{\infty} |H(jn\omega_0)|\,X_n \cos\!\left(n\omega_0 t + \phi_n + \angle H(jn\omega_0)\right).$$

By orthogonality of distinct harmonics over one full period $T$, cross-frequency power products integrate to zero, giving **Parseval's power relation** for RMS amplitude and total average power:

$$I_{\text{rms}} = \sqrt{I_{\text{dc}}^2 + \sum_{n=1}^{\infty} I_{n,\text{rms}}^2} = \sqrt{I_{\text{dc}}^2 + \sum_{n=1}^{\infty} \frac{I_{n,\text{peak}}^2}{2}}, \qquad P_{\text{avg}} = V_{\text{dc}}I_{\text{dc}} + \sum_{n=1}^{\infty} V_{n,\text{rms}}I_{n,\text{rms}}\cos\theta_n.$$

To quantify harmonic pollution in AC waveforms with zero DC offset, **Total Harmonic Distortion (THD)** compares total RMS harmonic content to the fundamental RMS component:

$$\text{THD}_I = \frac{\sqrt{\sum_{n=2}^{\infty} I_{n,\text{rms}}^2}}{I_{1,\text{rms}}}.$$

When a **purely sinusoidal** voltage $v(t) = \sqrt{2}V_{\text{rms}}\cos(\omega_0 t)$ feeds a nonlinear load drawing harmonic currents, only the fundamental current ($n=1$) delivers nonzero average power $P = V_{\text{rms}}I_{1,\text{rms}}\cos\theta_1$, while higher harmonics inflate total $I_{\text{rms}} = I_{1,\text{rms}}\sqrt{1 + \text{THD}_I^2}$. Consequently, true power factor factors into displacement power factor times distortion factor:

$$\text{PF}_{\text{true}} = \frac{P}{V_{\text{rms}} I_{\text{rms}}} = \underbrace{\cos\theta_1}_{\text{displacement PF}} \cdot \underbrace{\frac{1}{\sqrt{1 + \text{THD}_I^2}}}_{\text{distortion factor}}.$$

## 3. Worked Example: Periodic Steady-State Power and Harmonic Current THD

A synthetic periodic voltage $v(t) = 10.0 + 12.0\cos(\omega_0 t) + 4.00\cos(3\omega_0 t)\text{ V}$ drives a series $RL$ load having $R = 4.00\ \Omega$ and $\omega_0 L = 3.00\ \Omega$ (so $\mathbf{Z}(jn\omega_0) = 4.00 + j\,3.00 n\ \Omega$).

1. **Harmonic currents:**
   - DC ($n=0$): $I_{\text{dc}} = 10.0 / 4.00 = 2.500\text{ A}$.
   - Fundamental ($n=1$): $|\mathbf{Z}(j\omega_0)| = \sqrt{4^2 + 3^2} = 5.00\ \Omega \implies I_{1,\text{peak}} = 12.0/5.00 = 2.400\text{ A}$.
   - Third harmonic ($n=3$): $|\mathbf{Z}(j3\omega_0)| = \sqrt{4^2 + 9^2} = \sqrt{97} = 9.8489\ \Omega \implies I_{3,\text{peak}} = 4.00 / 9.8489 = 0.4061\text{ A}$.
2. **Total average power and AC harmonic THD:** By Parseval's theorem,
   $$P_{\text{avg}} = I_{\text{dc}}^2 R + \frac{1}{2}I_{1,\text{peak}}^2 R + \frac{1}{2}I_{3,\text{peak}}^2 R = (2.50)^2(4) + 0.5(2.40)^2(4) + 0.5(0.40614)^2(4) = 25.00 + 11.52 + 0.3299 = 36.85\text{ W}.$$
   Comparing the AC third harmonic to the fundamental gives $\text{THD}_{I,\text{ac}} = \frac{I_{3,\text{peak}}}{I_{1,\text{peak}}} = \frac{0.40614}{2.400} = 0.1692 = 16.92\%$.

## 4. Model Assumptions and Scope Boundaries

Fourier-series steady-state superposition applies strictly to periodic excitation of linear time-invariant circuits after natural transients decay. Estimating true harmonic currents from nonlinear diode/switching rectifiers requires nonlinear circuit solvers beyond linear phasor superposition, and IEEE 519 utility compliance audits lie outside this module.
