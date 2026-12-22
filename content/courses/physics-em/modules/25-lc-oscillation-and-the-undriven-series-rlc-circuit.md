# LC oscillation and the undriven series RLC circuit

The [inductor-energy lesson](12-induction-lenz-and-inductor-energy.md) showed that an inductor stores a current state, and the [RC switching lesson](10-rc-switching-initial-conditions-and-energy.md) that a capacitor stores a voltage state. Connect a charged capacitor to an inductor and the two states trade places. Charge drains from the capacitor into a growing current, the current recharges the capacitor with the opposite polarity, and the exchange repeats. This lesson develops that oscillation, adds resistance, and classifies the three kinds of natural response a series RLC loop can show. All components, voltages, and times are synthetic teaching values.

The [MIT OCW 8.02 Physics II: Electricity and Magnetism (Spring 2007) class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) give session 27 to LC and undriven LRC circuits, after RL circuits and before driven LRC circuits, and [Open Yale Courses PHYS 201](https://oyc.yale.edu/physics/phys-201) gives two lectures to LCR circuits, first with DC and then with AC voltage. Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Derive the LC equation from the loop rule and the element laws, and calculate the oscillation frequency, period and the charge and current amplitudes from stated initial conditions.
2. Track how energy moves between the capacitor's electric field and the inductor's magnetic field, and use energy conservation to check amplitudes and timing.
3. Classify a series RLC circuit's natural response as underdamped, critically damped or overdamped, and calculate its decay rate, damped frequency, quality factor and the energy left after each period.

## Two storage elements in one loop

A capacitor $C$ is initially charged to voltage $V_0$, holding charge $q_0 = C V_0$, while an ideal inductor $L$ carries zero initial current. An ideal switch closes the single loop at $t = 0$. Let $q(t)$ be the charge on the plate that starts positive and $i(t) = dq/dt$ the current flowing into that plate. Summing the inductor voltage $L\,di/dt$ and capacitor voltage $q/C$ around the closed loop gives the simple harmonic oscillator equation:

$$
L\,\frac{di}{dt} + \frac{q}{C} = 0
\quad\Longrightarrow\quad
\frac{d^2 q}{dt^2} + \frac{1}{L C}\,q = 0,
\qquad
\omega_0 = \frac{1}{\sqrt{L C}}, \qquad f_0 = \frac{\omega_0}{2\pi}, \qquad T = \frac{2\pi}{\omega_0}.
$$

Charge accelerates back toward zero in direct proportion to its displacement from zero, exactly as a mass on a spring does, so the general solution is a sinusoid at angular frequency $\omega_0$.

Two continuity rules from earlier lessons fix the integration constants: capacitor charge cannot jump ($q(0^+) = q_0$) and inductor current cannot jump ($i(0^+) = 0$). Solving for the trajectory and differentiating yields

$$
q(t) = q_0\cos(\omega_0 t),
\qquad
i(t) = \frac{dq}{dt} = -\omega_0 q_0\sin(\omega_0 t) = -\frac{V_0}{\sqrt{L/C}}\sin(\omega_0 t),
$$

where $Z_0 = \sqrt{L/C}$ is the characteristic impedance of the LC loop—the ratio of voltage amplitude to current amplitude.

For a synthetic loop with $L = 25\,\mathrm{mH}$, $C = 2.5\,\mu\mathrm{F}$, and $V_0 = 12\,\mathrm{V}$, evaluating the oscillation parameters directly gives

$$
\begin{aligned}
L C &= \left(25 \times 10^{-3}\,\mathrm{H}\right)\left(2.5 \times 10^{-6}\,\mathrm{F}\right) = 6.25 \times 10^{-8}\,\mathrm{s}^2, \\
\omega_0 &= \frac{1}{\sqrt{L C}} = 4000\,\mathrm{rad/s}, \qquad f_0 = \frac{\omega_0}{2\pi} = 636.6\,\mathrm{Hz}, \qquad T = \frac{2\pi}{\omega_0} = 1.571\,\mathrm{ms}, \\
q_0 &= C V_0 = 30\,\mu\mathrm{C}, \qquad \sqrt{\frac{L}{C}} = 100\,\Omega, \qquad I_{\max} = \omega_0 q_0 = \frac{V_0}{\sqrt{L/C}} = 0.120\,\mathrm{A}.
\end{aligned}
$$

Trace the timeline over one cycle. At $t = 0^+$ the current is zero, yet its slope is maximal because the full initial capacitor voltage sits across the inductor: $|di/dt| = V_0/L = 12/0.025 = 480\,\mathrm{A/s}$. Current magnitude peaks at $T/4 = 0.393\,\mathrm{ms}$, when the capacitor is momentarily uncharged ($q = 0$). At $T/2 = 0.785\,\mathrm{ms}$ the capacitor reaches reversed polarity ($-q_0$) and current momentarily vanishes. At $t = T$ the loop returns to its initial state.

## Energy moves between two fields

The capacitor stores $U_C = q^2/(2C)$ in its electric field and the inductor stores $U_L = \frac{1}{2}L i^2$ in its magnetic field. Substituting $q(t)$ and $i(t)$ and using $L\omega_0^2 = 1/C$ verifies exact conservation of total energy $U$:

$$
\begin{aligned}
U_C(t) &= \frac{q_0^2}{2 C}\cos^2(\omega_0 t) = U\cos^2(\omega_0 t) = \frac{U}{2}\bigl(1 + \cos(2\omega_0 t)\bigr), \\
U_L(t) &= \frac{1}{2}L(\omega_0 q_0)^2\sin^2(\omega_0 t) = U\sin^2(\omega_0 t) = \frac{U}{2}\bigl(1 - \cos(2\omega_0 t)\bigr), \\
U &= U_C(t) + U_L(t) = \frac{q_0^2}{2 C} = \frac{1}{2}C V_0^2 = \frac{1}{2}L I_{\max}^2.
\end{aligned}
$$

For the synthetic circuit, $U = \frac{1}{2}(2.5\,\mu\mathrm{F})(12\,\mathrm{V})^2 = 180\,\mu\mathrm{J}$, and at the current peak $\frac{1}{2}(0.025\,\mathrm{H})(0.120\,\mathrm{A})^2 = 180\,\mu\mathrm{J}$ as well. Each individual energy share oscillates at **$2\omega_0$** around a cycle average of $U/2$. The two field energies are first equal when $\cos^2(\omega_0 t) = \sin^2(\omega_0 t) = \frac{1}{2}$, at $T/8 = 0.196\,\mathrm{ms}$, when $|q| = q_0/\sqrt{2} = 21.2\,\mu\mathrm{C}$.

In this ideal lumped model no energy leaves the loop: electric-field energy between the plates and magnetic-field energy inside the coil simply take turns. Fields that carry energy away belong to the [radiating-source lesson](radiating-sheet-reflection-and-standing-energy.md); a real circuit radiates a tiny fraction, which this lumped model neglects. The mechanical analogy is exact: $L \leftrightarrow m$, $1/C \leftrightarrow k$, $q \leftrightarrow x$, and $i \leftrightarrow v$, so $\frac{1}{2}Li^2$ parallels kinetic energy and $q^2/(2C)$ parallels spring potential energy. The [Mechanics oscillations lesson](../../physics-mechanics/modules/11-oscillations-damping-and-energy-balance.md) develops the same mathematics for a physical oscillator.

## Adding resistance

Inserting a series resistor $R$ into the loop adds a damping drop $R\,dq/dt$ and converts stored field energy into Joule heat at rate $i^2 R$:

$$
L\,\frac{d^2 q}{dt^2} + R\,\frac{dq}{dt} + \frac{q}{C} = 0,
\qquad
\frac{d}{dt}\!\left(\frac{q^2}{2 C} + \frac{1}{2} L i^2\right) = -i^2 R \le 0.
$$

Trying $q(t) = e^{st}$ produces the characteristic quadratic $L s^2 + R s + 1/C = 0$, whose roots are governed by the decay rate $\alpha = R/(2L)$ and undamped frequency $\omega_0 = 1/\sqrt{LC}$:

$$
s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2},
\qquad
\alpha = \frac{R}{2 L},
\qquad
R_c = 2\sqrt{\frac{L}{C}}.
$$

The **critical resistance** $R_c = 2\sqrt{L/C}$ marks the boundary $\alpha = \omega_0$. For release from rest ($q(0) = q_0$, $i(0) = 0$), the three natural-response regimes are:

$$
q(t) = \begin{cases}
q_0\,e^{-\alpha t}\!\left(\cos(\omega_d t) + \dfrac{\alpha}{\omega_d}\sin(\omega_d t)\right), & R < R_c \quad (\text{underdamped},\; \omega_d = \sqrt{\omega_0^2 - \alpha^2}), \\[10pt]
q_0\,(1 + \alpha t)\,e^{-\alpha t}, & R = R_c \quad (\text{critically damped},\; \alpha = \omega_0), \\[10pt]
q_0\,\dfrac{-s_2 e^{s_1 t} + s_1 e^{s_2 t}}{s_1 - s_2}, & R > R_c \quad (\text{overdamped},\; s_2 < s_1 < 0).
\end{cases}
$$

- **Underdamped ($R < R_c$):** the charge oscillates with damped angular frequency $\omega_d$ inside an exponentially decaying envelope.
- **Critically damped ($R = R_c$):** the charge returns to zero as quickly as possible without crossing zero.
- **Overdamped ($R > R_c$):** both roots $s_1$ and $s_2$ are real and negative; the charge decays without crossing zero, but the slower root $s_1$ makes settling sluggish.

With the synthetic $L = 25\,\mathrm{mH}$ and $C = 2.5\,\mu\mathrm{F}$, critical resistance is $R_c = 2\sqrt{L/C} = 200\,\Omega$. Comparing three resistances:

- At $R = 20\,\Omega$ (underdamped): $\alpha = 400\,\mathrm{s}^{-1}$ and $\omega_d = 3980\,\mathrm{rad/s}$ (only $0.5\%$ below $\omega_0$). The charge swings past zero to about $-0.73\,q_0$ after half a damped period and takes about $11\,\mathrm{ms}$ to stay within $1\%$ of zero.
- At $R = 200\,\Omega$ (critically damped): charge stays within $1\%$ of zero after about $1.66\,\mathrm{ms}$.
- At $R = 500\,\Omega$ (overdamped): the real roots are about $-835\,\mathrm{s}^{-1}$ and $-19{,}165\,\mathrm{s}^{-1}$, the slow mode has a $1.20\,\mathrm{ms}$ time constant, and the charge stays within $1\%$ only after about $5.57\,\mathrm{ms}$. Adding resistance past $R_c$ slows settling rather than speeding it up.

## Quality factor and energy per cycle

The dimensionless **quality factor** $Q$ of a series RLC loop relates its undamped frequency to its decay rate:

$$
Q = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{\omega_0}{2\alpha}.
$$

For $R = 20\,\Omega$, $Q = 5.0$. Critical damping corresponds to $Q = \frac{1}{2}$, and oscillatory underdamped motion requires $Q > \frac{1}{2}$. The charge envelope decays as $e^{-\alpha t}$ with amplitude time constant $2L/R = 2.5\,\mathrm{ms}$. Because energy scales as the square of amplitude, light-damping stored energy decays as $e^{-2\alpha t} = e^{-Rt/L}$ with energy time constant $L/R = 1.25\,\mathrm{ms}$—twice as fast as amplitude.

At each positive charge maximum the current is momentarily zero, so all remaining energy resides in the capacitor. Successive same-sign peaks are separated by one damped period $T_d = 2\pi/\omega_d$, giving the exact per-period charge and energy ratios:

$$
\begin{aligned}
T_d &= \frac{2\pi}{\omega_d}, \qquad \frac{q(t + T_d)}{q(t)} = e^{-\alpha T_d}, \\
\frac{U(t + T_d)}{U(t)} &= e^{-2\alpha T_d} = \exp\!\left(-\frac{2\pi}{Q\sqrt{1 - 1/(4Q^2)}}\right).
\end{aligned}
$$

For $R = 20\,\Omega$ ($Q = 5.0$), $T_d = 1.579\,\mathrm{ms}$, the exact charge ratio is $0.532$, and the exact energy ratio $e^{-2\alpha T_d}$ is $0.283$—so about $72\%$ of stored energy turns into heat during each damped period. The commonly quoted small-loss rule $\Delta U / U \approx 2\pi / Q$ applies only when $2\pi/Q \ll 1$: at $Q = 5$ it predicts an unphysical $126\%$ loss, whereas at $Q = 100$ it gives $6.3\%$ against the exact $6.1\%$.

If the circuit is driven sinusoidally instead of released from rest, the same $Q$ measures how sharply its response peaks near $\omega_0$. The [driven series-RLC steady-state lesson](26-driven-series-rlc-steady-state.md) develops that response after the [phasor lesson](13-phasors-loading-and-measurement-inference.md), the optional [series-resonance project guide](../assignments/series-resonance-project-guide.md) applies it to a separate project circuit, and the [Circuits second-order lesson](../../circuits/modules/14-second-order-rlc-transients-resonance-and-impedance.md) treats step responses and impedance further.

## Common mistakes

- Reporting $1/\sqrt{LC}$ in hertz; it is an angular frequency $\omega_0$ in $\mathrm{rad/s}$, and $f_0 = \omega_0/(2\pi)$.
- Expecting current to peak when the capacitor is fully charged; charge and current peaks are separated by $T/4$.
- Letting inductor current jump discontinuously at the switching instant.
- Claiming each element's energy oscillates at $\omega_0$; each oscillates at $2\omega_0$, while their sum stays constant in the lossless case.
- Assuming any nonzero resistance kills oscillation; oscillation disappears only for $R \ge R_c = 2\sqrt{L/C}$.
- Assuming larger resistance always settles faster; beyond critical damping the slow real root lengthens settling time.
- Using amplitude decay rate $\alpha$ in place of the energy decay rate $2\alpha$.
- Applying the small-loss $2\pi/Q$ rule when $Q$ is small.

## Worked example

**Problem.** A synthetic series loop has $L = 25\,\mathrm{mH}$ and $C = 2.5\,\mu\mathrm{F}$, with the capacitor charged to $V_0 = 12\,\mathrm{V}$ and initial current zero. It is released through $R = 20\,\Omega$. Find $\omega_0$ and $f_0$, the initial rate of change of current, the lossless current amplitude, the damping regime, $Q$ and $\omega_d$, and the energy left after one damped period.

**Steps 1–5: frequency, slope, lossless check, damping regime, and one-period energy ledger.**

$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{(0.025\,\mathrm{H})\left(2.5 \times 10^{-6}\,\mathrm{F}\right)}} = 4000\,\mathrm{rad/s}, \qquad f_0 = \frac{4000}{2\pi} = 636.6\,\mathrm{Hz}, \\
\left|\frac{di}{dt}\right|_{t=0^+} &= \frac{V_0}{L} = \frac{12\,\mathrm{V}}{0.025\,\mathrm{H}} = 480\,\mathrm{A/s}, \qquad q_0 = 30\,\mu\mathrm{C}, \qquad \omega_0 q_0 = 0.120\,\mathrm{A}, \\
\alpha &= \frac{R}{2L} = \frac{20}{2(0.025)} = 400\,\mathrm{s}^{-1} < \omega_0 \quad (\text{underdamped},\; R_c = 200\,\Omega), \\
\omega_d &= \sqrt{4000^2 - 400^2} = 3980\,\mathrm{rad/s}, \qquad Q = \frac{\omega_0 L}{R} = 5.0, \qquad T_d = \frac{2\pi}{3980} = 1.579\,\mathrm{ms}, \\
e^{-2\alpha T_d} &= e^{-1.263} = 0.283 \implies U(T_d) = 0.283(180\,\mu\mathrm{J}) = 50.9\,\mu\mathrm{J}, \qquad E_R = 129.1\,\mu\mathrm{J}.
\end{aligned}
$$

Lossless energy check: $\frac{1}{2}CV_0^2 = \frac{1}{2}LI_{\max}^2 = 180\,\mu\mathrm{J}$. After one damped period, $50.9\,\mu\mathrm{J}$ remains stored and $129.1\,\mu\mathrm{J}$ has been dissipated as resistor heat.

**Step 6: numerical integral check.** The $129.1\,\mu\mathrm{J}$ energy loss must equal $\int_0^{T_d} i(t)^2 R\,dt$. Integrating the underdamped ODE numerically reproduces this equality to full precision, confirming both sign conventions and energy conservation.

## Limits of this lesson

All components, voltages, and times are synthetic. The model uses ideal lumped elements: a linear capacitor, a linear inductor without core loss, connecting wires with no resistance beyond the stated $R$, an ideal switch, and no radiation. Real components add resistance, capacitance, and losses that depend on frequency, which can change both the frequency and the damping. Driven response, resonance curves, and bandwidth are developed in the [driven series-RLC steady-state lesson](26-driven-series-rlc-steady-state.md); the optional series-resonance guide applies them to a separate project circuit. Nothing here is a circuit design, component specification, switching practice, or safety procedure. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
