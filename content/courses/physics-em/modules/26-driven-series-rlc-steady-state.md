# Driven series RLC steady state: impedance, resonance, bandwidth and power

The [phasor lesson](13-phasors-loading-and-measurement-inference.md) introduced complex impedance and the [LC lesson](25-lc-oscillation-and-the-undriven-series-rlc-circuit.md) the natural oscillation and its damping. This lesson joins them: a sinusoidal source drives a series RLC loop, and the long-time current settles at the drive frequency with an amplitude and phase set by the whole impedance. The [MIT OCW 8.02 Spring 2007 class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) give sessions 28-29 to driven LRC circuits, its [session 28 summary](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/summary_w12d2.pdf) and [session 29 problem-solving note](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/solving09.pdf) develop the response, and [Chapter 12](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/cha12ac_circuits.pdf) treats impedance, resonance, power and the width of the peak. [Open Yale Courses PHYS 201 Lecture 13](https://oyc.yale.edu/physics/phys-201/lecture-13) approaches the same circuit with complex numbers and a variable-capacitance radio. All five are link-only comparators; every circuit and number below is original and synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate series RLC impedance, peak current and phase from stated R, L, C and a prescribed sinusoidal drive, and interpret current lead versus lag.
2. Relate resonance and quality factor to current maximum, reactive voltages and the exact half-power bandwidth.
3. Compute average power with RMS values and explain driven steady state, natural-response decay and ideal lumped-element limits.

## Convention and the driven loop equation

Write the source as \(v_s(t)=V_{\text{peak}}\cos\omega t\) and represent it by the peak phasor \(V_s=V_{\text{peak}}\) multiplying \(\exp(j\omega t)\), with \(j^2=-1\). The series current phasor is \(I\), and the element laws are \(V_R=RI\), \(V_L=j\omega L I\) and \(V_C=I/(j\omega C)\). The loop equation \(V_s=V_R+V_L+V_C\) therefore gives

\[
Z=\frac{V_s}{I}=R+j\left(\omega L-\frac{1}{\omega C}\right)=R+jX .
\]

The reactance \(X=\omega L-1/(\omega C)\) is signed. The current is \(i(t)=I_{\text{peak}}\cos(\omega t-\phi)\) with \(I_{\text{peak}}=V_{\text{peak}}/|Z|\) and \(\phi=\arg Z=\arctan(X/R)\). A negative \(\phi\) means the current leads the source; a positive \(\phi\) means it lags. Changing the time convention changes some signs, so state it before comparing phases.

## Impedance, phase and power factor

Impedance adds as a complex number because the same current passes through every series element, but magnitudes do not add: \(|Z|=\sqrt{R^2+X^2}\), not \(R+|X|\). The resistor voltage is in phase with the current, the inductor voltage leads by a quarter cycle and the capacitor voltage lags by a quarter cycle. The source voltage is their phasor sum, so it is generally out of phase with the current. The power factor is \(\cos\phi=R/|Z|\); only the resistive part dissipates energy in the ideal model.

## Low- and high-frequency limits

At low \(\omega\), \(1/(\omega C)\) dominates. The capacitor takes most of the source voltage, \(|Z|\) is large, the current is small and it leads the source (\(\phi<0\)). As \(\omega\to0\), the capacitor approaches an open circuit and the current approaches zero. At high \(\omega\), \(\omega L\) dominates, the inductor takes most of the source voltage, the current is again small and the current lags (\(\phi>0\)). As \(\omega\to\infty\), the inductor approaches an open circuit. Between the limits the reactance passes through zero.

## Resonance is not zero impedance

Resonance occurs where the reactances cancel:

\[
\omega_0=\frac{1}{\sqrt{LC}},\qquad Z(\omega_0)=R .
\]

The impedance is purely real, not zero, so the current is finite. It is maximum and in phase with the source, and the power factor is one. The voltages across L and C are individually large but opposite in phase, so their phasor sum is zero and the source supplies only the resistor voltage. A claim of infinite resonant current confuses series resonance with an ideal zero-resistance loop.

## Quality factor and the reactive voltages

For a series loop define

\[
Q=\frac{\omega_0L}{R}=\frac{1}{R}\sqrt{\frac{L}{C}}=\frac{\omega_0}{\Delta\omega}.
\]

At resonance the peak reactive voltages are \(V_L=V_C=QV_{\text{peak}}\). They can greatly exceed the source voltage while cancelling in the loop. \(Q\) is a dimensionless sharpness measure for this circuit; Q is not charge, and the symbol is reused, not redefined. For fixed \(L\) and \(C\), a smaller \(R\) raises \(Q\) and makes the current peak taller and narrower; changing \(Q\) through \(L\) or \(C\) at fixed \(R\) instead leaves the resonant current height \(V_{\text{peak}}/R\) unchanged, although the reactive voltages still scale with \(Q\).

## Exact half-power roots and bandwidth

Half power means \(|Z|=\sqrt{2}R\) and \(I=I_{\max}/\sqrt{2}\), which gives \(P=P_{\max}/2\). Squaring the reactance condition,

\[
\left(\omega L-\frac{1}{\omega C}\right)^2=R^2,
\]

yields the two positive roots

\[
\omega_{\text{low}}=-\frac{R}{2L}+\sqrt{\left(\frac{R}{2L}\right)^2+\omega_0^2},
\qquad
\omega_{\text{high}}=\frac{R}{2L}+\sqrt{\left(\frac{R}{2L}\right)^2+\omega_0^2}.
\]

The product of the unrounded roots is \(\omega_0^2\) and their difference is the bandwidth \(\Delta\omega=R/L\); the displayed \(9.39\times10^{3}\) and \(1.06\times10^{4}\) rad/s are rounded to three significant figures, so recomputing the identities from the display pair is only approximate. The roots are geometric about \(\omega_0\), not an arithmetic midpoint: \(\omega_0=\sqrt{\omega_{\text{low}}\omega_{\text{high}}}\). Half power also does not mean half current; the current is \(1/\sqrt{2}\) of its maximum there.

## Average power and RMS values

For a zero-mean sinusoid, \(V_{\text{rms}}=V_{\text{peak}}/\sqrt{2}\) and \(I_{\text{rms}}=I_{\text{peak}}/\sqrt{2}\). The cycle-average power in the resistor is

\[
P_{\text{avg}}=V_{\text{rms}}I_{\text{rms}}\cos\phi=I_{\text{rms}}^2R
=\frac{V_{\text{rms}}^2R}{R^2+X^2}.
\]

At resonance \(P_{\max}=V_{\text{peak}}^2/(2R)\). The ideal inductor and capacitor exchange energy each cycle with zero average real power; their instantaneous powers are not zero. Using peak values in \(I^2R\) without the factor of one half overstates the average by two.

## Driven steady state versus the natural response

The phasor solution is the long-time steady state at the drive frequency. After a source is switched on, the total response also contains the natural response at the damped frequency \(\omega_d=\sqrt{\omega_0^2-(R/2L)^2}\), decaying as \(\exp(-Rt/(2L))\). The natural part is absent from the long-time record, but it shapes the approach to steady state. When \(Q<1/2\) the natural response does not oscillate, yet a driven circuit still has a broad current maximum near \(\omega_0\). Damping suppresses ringing, not the driven resonance itself.

## Worked synthetic example

Take \(L=0.040\) H, \(C=2.5\times10^{-7}\) F, \(R=50\) Ω and \(V_{\text{peak}}=20\) V, driven at \(\omega=8000\) rad/s. Then \(\omega_0=1/\sqrt{LC}=1.00\times10^{4}\) rad/s and \(f_0=\omega_0/(2\pi)=1.59\times10^{3}\) Hz. Also \(\sqrt{L/C}=400\) Ω, so \(Q=400/50=8.00\), \(\Delta\omega=R/L=1.25\times10^{3}\) rad/s and \(\Delta f=\Delta\omega/(2\pi)=199\) Hz.

At 8000 rad/s, \(X_L=\omega L=320\) Ω and \(X_C=1/(\omega C)=500\) Ω, hence \(X=-180\) Ω. The impedance magnitude is \(|Z|=\sqrt{50^2+180^2}=187\) Ω, the peak current is \(20/187=0.107\) A and the phase is \(\phi=\arctan(-180/50)=-1.30\) rad, so the current leads. The RMS current is \(0.107/\sqrt{2}=0.0757\) A, which is not the peak value.

At resonance the current is \(20/50=0.400\) A peak and \(0.283\) A RMS, and the average resistor power is \(0.283^2\times50=4.00\) W. Each reactive peak voltage is \(QV_{\text{peak}}=8.00\times20=160\) V. The half-power roots, rounded here to three significant figures, are \(9.39\times10^{3}\) and \(1.06\times10^{4}\) rad/s; the identities product \(=1.00\times10^{8}\) (rad/s)² \(=\omega_0^2\) and difference \(=1.25\times10^{3}\) rad/s use the unrounded roots. At either root \(|Z|=\sqrt{2}\times50=70.7\) Ω, the peak current is \(0.283\) A and the average power is \(2.00\) W.

## Common mistakes

- Reporting \(\omega_0\) in hertz; it is an angular frequency in rad/s, and \(f_0=\omega_0/(2\pi)\).
- Saying the resonant impedance is zero or the resonant current infinite.
- Reversing the phase sign, or treating a leading current as a lagging one.
- Adding resistance and reactance arithmetically instead of in quadrature.
- Calling the half-power current half the maximum, or placing the half-power roots at the arithmetic midpoint.
- Using peak rather than RMS values in an average-power calculation.
- Treating a large reactive voltage as extra source voltage, or confusing \(Q\) with charge.
- Expecting the natural oscillation to survive at long times, or expecting \(Q<1/2\) to remove the driven peak.

## Limits of the ideal lumped model

The model assumes ideal lumped elements: a linear resistor, a lossless linear inductor, an ideal capacitor, no stray wiring impedance and a stiff sinusoidal source. Real components vary with frequency and temperature, and a real inductor has winding resistance and core loss. The model also says nothing about component ratings, parasitic capacitance, shielding, grounding or thermal design. It predicts steady-state amplitudes and phases, not switch-on details or a unique physical realization. At very high frequency the lumped assumption itself fails.

All values and circuits are synthetic and no apparatus is specified. Original instruction has substantial AI assistance; the source pages are link-only and no text, figure or problem is imported. The package remains partial, unreviewed and formative-only.
