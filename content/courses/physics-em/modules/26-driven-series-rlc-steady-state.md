# Driven series RLC steady state: impedance, resonance, bandwidth and power

The [phasor lesson](13-phasors-loading-and-measurement-inference.md) introduced complex impedance and the [LC lesson](25-lc-oscillation-and-the-undriven-series-rlc-circuit.md) the natural oscillation and its damping. This lesson joins them: a sinusoidal source drives a series RLC loop, and the long-time current settles at the drive frequency with an amplitude and phase set by the whole impedance. The [MIT OCW 8.02 Spring 2007 class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) give sessions 28-29 to driven LRC circuits, its [session 28 summary](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/summary_w12d2.pdf) and [session 29 problem-solving note](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/solving09.pdf) develop the response, and [Chapter 12](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/cha12ac_circuits.pdf) treats impedance, resonance, power and the width of the peak. [Open Yale Courses PHYS 201 Lecture 13](https://oyc.yale.edu/physics/phys-201/lecture-13) approaches the same circuit with complex numbers and a variable-capacitance radio. All five are link-only comparators; every circuit and number below is original and synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate series RLC impedance, peak current and phase from stated R, L, C and a prescribed sinusoidal drive, and interpret current lead versus lag.
2. Relate resonance and quality factor to current maximum, reactive voltages and the exact half-power bandwidth.
3. Compute average power with RMS values and explain driven steady state, natural-response decay and ideal lumped-element limits.

## Convention and the driven loop equation

Write the source as $v_s(t)=V_{\text{peak}}\cos\omega t$ and represent it by the peak phasor $V_s=V_{\text{peak}}$ multiplying $\exp(j\omega t)$, with $j^2=-1$. The series current phasor is $I$, and the element laws are $V_R=RI$, $V_L=j\omega L I$, and $V_C=I/(j\omega C)$. Substituting into Kirchhoff's loop equation $V_s=V_R+V_L+V_C$ yields the complex series impedance:

$$
\begin{aligned}
V_s &= \left(R + j\omega L + \frac{1}{j\omega C}\right)I, \\
Z &= \frac{V_s}{I} = R+j\left(\omega L-\frac{1}{\omega C}\right) = R + jX.
\end{aligned}
$$

The net reactance $X = \omega L - 1/(\omega C)$ is signed. The steady-state time-domain current is $i(t)=I_{\text{peak}}\cos(\omega t-\phi)$ with

$$
I_{\text{peak}} = \frac{V_{\text{peak}}}{|Z|} = \frac{V_{\text{peak}}}{\sqrt{R^2 + X^2}},
\qquad
\phi=\arg Z = \arctan\!\left(\frac{X}{R}\right).
$$

A negative $\phi$ means the current leads the source; a positive $\phi$ means the current lags. Changing the time convention flips reactive signs, so state the convention before comparing phases.

## Impedance, phase and power factor

Impedance adds as a complex number because the same current passes through every series element, while magnitudes add in quadrature: $|Z|=\sqrt{R^2+X^2}$, not $R+|X|$. The resistor voltage is in phase with the current, the inductor voltage leads by $\pi/2$, and the capacitor voltage lags by $\pi/2$. The source voltage is their phasor sum, so it is generally out of phase with the current. The power factor is $\cos\phi = R/|Z|$; only the resistive part dissipates real energy in the ideal model.

## Low- and high-frequency limits

At low $\omega$, capacitive reactance $1/(\omega C)$ dominates ($X < 0$): the capacitor takes most of the source voltage, $|Z|$ is large, current is small, and current leads the source ($\phi < 0$). As $\omega \to 0$, the capacitor approaches an open circuit and $I_{\text{peak}} \to 0$. At high $\omega$, inductive reactance $\omega L$ dominates ($X > 0$): the inductor takes most of the source voltage, current is again small, and current lags ($\phi > 0$). As $\omega \to \infty$, the inductor approaches an open circuit. Between these limits $X(\omega)$ crosses zero cleanly.

## Resonance is not zero impedance

Resonance occurs where inductive and capacitive reactances cancel ($X(\omega_0) = 0$):

$$
\omega_0 L = \frac{1}{\omega_0 C}
\implies
\omega_0=\frac{1}{\sqrt{LC}},
\qquad
Z(\omega_0)=R,
\qquad
I_{\max} = \frac{V_{\text{peak}}}{R}.
$$

The resonant impedance is purely real and equal to $R$, not zero, so current stays finite, peaks at $I_{\max}$, and sits in phase with the source ($\phi = 0$, $\cos\phi = 1$). The voltages across $L$ and $C$ are equal in magnitude and opposite in phase ($V_L + V_C = 0$), so the source supplies only $V_R$. Claiming infinite resonant current confuses series resonance with an unphysical zero-resistance loop.

## Quality factor and the reactive voltages

For a driven series RLC loop, define the dimensionless quality factor

$$
Q = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{\omega_0}{\Delta\omega}.
$$

At resonance $\omega = \omega_0$, the peak voltages across $L$ and $C$ are amplified by $Q$:

$$
|V_L(\omega_0)| = \omega_0 L\,\frac{V_{\text{peak}}}{R} = QV_{\text{peak}},
\qquad
|V_C(\omega_0)| = \frac{1}{\omega_0 C}\,\frac{V_{\text{peak}}}{R} = QV_{\text{peak}}.
$$

These reactive voltages can greatly exceed $V_{\text{peak}}$ while cancelling around the loop. $Q$ is a dimensionless sharpness measure for this circuit; $Q$ is not charge, and the symbol is reused, not redefined. At fixed $L$ and $C$, lowering $R$ raises $Q$ and makes the current peak taller and narrower; changing $Q$ via $L$ or $C$ at fixed $R$ leaves $I_{\max} = V_{\text{peak}}/R$ unchanged while still scaling $QV_{\text{peak}}$.

## Exact half-power roots and bandwidth

Half-power points satisfy $P_{\text{avg}} = P_{\max}/2$, which requires $I = I_{\max}/\sqrt{2}$, $|Z| = \sqrt{2}\,R$, and therefore $X^2 = R^2$:

$$
\begin{aligned}
\left(\omega L - \frac{1}{\omega C}\right)^2 = R^2
&\iff \omega L - \frac{1}{\omega C} = \pm R \\
&\iff \omega^2 \mp \frac{R}{L}\,\omega - \omega_0^2 = 0.
\end{aligned}
$$

Selecting the positive root of each quadratic yields the exact lower and upper half-power angular frequencies and exact bandwidth $\Delta\omega$:

$$
\begin{aligned}
\omega_{\text{low}} &= -\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2},
\qquad
\omega_{\text{high}} = +\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2}, \\
\Delta\omega &= \omega_{\text{high}} - \omega_{\text{low}} = \frac{R}{L},
\qquad
\omega_{\text{low}}\,\omega_{\text{high}} = \omega_0^2 \implies \omega_0 = \sqrt{\omega_{\text{low}}\omega_{\text{high}}}.
\end{aligned}
$$

The roots are geometric about $\omega_0$, not an arithmetic midpoint. The displayed values $9.39\times10^{3}$ and $1.06\times10^{4}\,\mathrm{rad/s}$ below are rounded to three significant figures, so recomputing the product and difference from the rounded pair is only approximate. Half power also does not mean half current; current drops to $1/\sqrt{2}$ of $I_{\max}$.

## Average power and RMS values

For a zero-mean sinusoid, $V_{\text{rms}} = V_{\text{peak}}/\sqrt{2}$ and $I_{\text{rms}} = I_{\text{peak}}/\sqrt{2}$. Cycle-averaging instantaneous resistor power yields

$$
P_{\text{avg}} = V_{\text{rms}}I_{\text{rms}}\cos\phi = I_{\text{rms}}^2 R = \frac{V_{\text{rms}}^2 R}{R^2 + X^2},
\qquad
P_{\max} = \frac{V_{\text{peak}}^2}{2 R}.
$$

The ideal inductor and capacitor exchange energy reversibly each cycle with zero average real power, though their instantaneous powers are not zero. Substituting peak current into $I^2 R$ without the factor of $\frac{1}{2}$ overstates average power by two.

## Driven steady state versus the natural response

The phasor solution is the long-time steady state at drive frequency $\omega$. After switch-on, the full solution superposes the homogeneous natural response at damped frequency $\omega_d = \sqrt{\omega_0^2 - (R/2L)^2}$, decaying as $\exp(-Rt/(2L))$. The natural response fades from the long-time record yet governs the switch-on transient. When $Q<1/2$ the natural response does not oscillate, but a driven circuit still exhibits a broad current maximum near $\omega_0$: damping removes ringing, not driven resonance.

## Worked synthetic example

Take $L = 0.040\,\mathrm{H}$, $C = 2.5\times10^{-7}\,\mathrm{F}$, $R = 50\,\Omega$, and $V_{\text{peak}} = 20\,\mathrm{V}$, driven at $\omega = 8000\,\mathrm{rad/s}$:

$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{LC}} = 1.00\times10^{4}\,\mathrm{rad/s}, \qquad f_0 = \frac{\omega_0}{2\pi} = 1.59\times10^{3}\,\mathrm{Hz}, \\
\sqrt{\frac{L}{C}} &= 400\,\Omega, \qquad Q = \frac{400}{50} = 8.00, \qquad \Delta\omega = \frac{R}{L} = 1.25\times10^{3}\,\mathrm{rad/s}, \qquad \Delta f = 199\,\mathrm{Hz}.
\end{aligned}
$$

Off resonance at $\omega = 8000\,\mathrm{rad/s}$, $X_L = \omega L = 320\,\Omega$ and $X_C = 1/(\omega C) = 500\,\Omega$, so $X = -180\,\Omega$:

$$
|Z| = \sqrt{50^2 + 180^2} = 187\,\Omega, \qquad I_{\text{peak}} = \frac{20}{187} = 0.107\,\mathrm{A}, \qquad \phi = \arctan\!\left(-\frac{180}{50}\right) = -1.30\,\mathrm{rad}.
$$

Thus the current leads, with $I_{\text{rms}} = 0.107/\sqrt{2} = 0.0757\,\mathrm{A}$ (distinct from $I_{\text{peak}}$).

At resonance, $I_{\text{peak}} = 20/50 = 0.400\,\mathrm{A}$, $I_{\text{rms}} = 0.283\,\mathrm{A}$, $P_{\max} = (0.283)^2(50) = 4.00\,\mathrm{W}$, and each reactive voltage peaks at $QV_{\text{peak}} = 8.00\times20 = 160\,\mathrm{V}$. The three-figure half-power roots are $9.39\times10^{3}$ and $1.06\times10^{4}\,\mathrm{rad/s}$ (unrounded product $1.00\times10^{8}\,(\mathrm{rad/s})^2 = \omega_0^2$, difference $1.25\times10^{3}\,\mathrm{rad/s}$). At either root $|Z| = \sqrt{2}\times50 = 70.7\,\Omega$, $I_{\text{peak}} = 0.283\,\mathrm{A}$, and $P_{\text{avg}} = 2.00\,\mathrm{W}$.

## Common mistakes

- Reporting $\omega_0$ in hertz; it is an angular frequency in $\mathrm{rad/s}$, and $f_0 = \omega_0/(2\pi)$.
- Saying resonant impedance is zero or resonant current is infinite.
- Reversing the sign of $\phi$, or confusing a leading current with a lagging one.
- Adding resistance and reactance arithmetically instead of in quadrature.
- Calling half-power current half the maximum, or placing half-power roots at the arithmetic midpoint.
- Using peak rather than RMS values in an average-power formula.
- Treating a large reactive voltage as extra source voltage, or confusing $Q$ with charge.
- Expecting the natural oscillation to survive at long times, or expecting $Q<1/2$ to erase the driven peak.

## Limits of the ideal lumped model

The model assumes ideal lumped elements: a linear resistor, lossless linear inductor, ideal capacitor, zero stray wiring impedance, and a stiff sinusoidal source. Real components drift with frequency and temperature, and real inductors have winding resistance and core loss. Nothing here specifies component ratings, parasitic capacitance, shielding, grounding, or thermal design, nor switch-on transients or a unique physical realization. At very high frequency the lumped assumption itself fails.

All values and circuits are synthetic and no apparatus is specified. Original instruction has substantial AI assistance; the source pages are link-only and no text, figure or problem is imported. The package remains partial, unreviewed and formative-only.
