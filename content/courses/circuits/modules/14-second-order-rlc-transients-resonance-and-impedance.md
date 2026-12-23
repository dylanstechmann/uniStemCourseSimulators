# Second-order RLC transients, damping, resonance and impedance

A resistor, inductor and capacitor can store and dissipate energy while producing a response that changes over time. This lesson uses one constructed series RLC circuit to connect its step response with its sinusoidal steady state. The values are ideal teaching parameters, not a design specification.

## Natural frequency and damping

Applying KVL around an unforced series loop with constant $R$, $L$, and $C$ (using $i = dq/dt$, $v_R = R i$, $v_L = L\,di/dt$, and $v_C = q/C$) gives the second-order homogeneous charge equation and its characteristic polynomial:

$$
\begin{aligned}
L\,\frac{d^2 q}{dt^2} + R\,\frac{dq}{dt} + \frac{q}{C} &= 0 \implies \frac{d^2 q}{dt^2} + 2\alpha\,\frac{dq}{dt} + \omega_0^2\,q = 0, \\
s^2 + 2\alpha s + \omega_0^2 &= 0 \implies s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}.
\end{aligned}
$$

The undamped natural angular frequency $\omega_0$, neper damping coefficient $\alpha$, dimensionless damping ratio $\zeta$, and underdamped oscillation angular frequency $\omega_d$ are

$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{LC}}, \qquad \alpha = \frac{R}{2L}, \\
\zeta &= \frac{\alpha}{\omega_0} = \frac{R}{2}\sqrt{\frac{C}{L}}, \qquad \omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2} \quad (\zeta < 1).
\end{aligned}
$$

The characteristic roots partition the natural response into three regimes: if $\zeta < 1$, the roots are complex conjugates $s_{1,2} = -\alpha \pm j\omega_d$ and the response oscillates inside an exponentially decaying envelope; if $\zeta = 1$, there is a repeated real root $s = -\alpha$ (critically damped); if $\zeta > 1$, there are two distinct negative real roots (overdamped).

Use the constructed values $R = 20\,\Omega$, $L = 10\,\mathrm{mH} = 0.010\,\mathrm{H}$ and $C = 10\,\mu\mathrm{F} = 10 \times 10^{-6}\,\mathrm{F}$:

$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{(0.010\,\mathrm{H})(10 \times 10^{-6}\,\mathrm{F})}} = \sqrt{10^7}\,\mathrm{rad/s} \approx 3162.3\,\mathrm{rad/s}, \qquad
f_0 = \frac{\omega_0}{2\pi} \approx 503.3\,\mathrm{Hz}, \\
\alpha &= \frac{20\,\Omega}{2(0.010\,\mathrm{H})} = 1000\,\mathrm{s}^{-1}, \qquad
\zeta = \frac{1000}{3162.3} \approx 0.3162 < 1, \\
\omega_d &= \sqrt{10^7 - 10^6}\,\mathrm{rad/s} = \sqrt{9 \times 10^6}\,\mathrm{rad/s} = 3000\,\mathrm{rad/s}.
\end{aligned}
$$

Because $\zeta \approx 0.3162 < 1$, the circuit is underdamped with damped frequency $\omega_d = 3000\,\mathrm{rad/s}$.

## A step transient and the long-time limit

For a positive voltage step $V_s$ applied at $t = 0$ with zero initial current ($i(0^+) = 0$) and an initially uncharged capacitor ($v_C(0^+) = 0$), KVL at $t = 0^+$ fixes the initial current slope $L\,di/dt\big|_{0^+} = V_s$, yielding the unique underdamped current trajectory:

$$
\begin{aligned}
i(0^+) &= 0, \qquad \left.\frac{di}{dt}\right|_{0^+} = \frac{V_s}{L}, \\
i(t) &= \frac{V_s}{L\,\omega_d}\,e^{-\alpha t}\sin(\omega_d t), \qquad t \ge 0.
\end{aligned}
$$

Take positive current from the source through $R$, $L$ and $C$. At $t = 0$, current is zero while its initial slope is $V_s/L > 0$: a positive step produces a positive initial rise. With a $V_s = 1.0\,\mathrm{V}$ step and the values above, evaluating the current at $t = 0.50\,\mathrm{ms} = 0.50 \times 10^{-3}\,\mathrm{s}$ gives $\alpha t = 0.50$ and $\omega_d t = 1.50\,\mathrm{rad}$:

$$
i(0.50\,\mathrm{ms}) = \frac{1.0\,\mathrm{V}}{(0.010\,\mathrm{H})(3000\,\mathrm{rad/s})}\,e^{-0.50}\sin(1.50) = \frac{1}{30}\,e^{-0.50}\sin(1.50)\,\mathrm{A} \approx 0.02017\,\mathrm{A} = 20.17\,\mathrm{mA}.
$$

The exponential envelope $e^{-\alpha t}$ represents energy lost as heat in the resistor during the unforced decay. After a DC step has settled ($t \to \infty$), the ideal capacitor is charged to the source voltage ($v_C(\infty) = V_s$), the inductor voltage is zero ($v_L(\infty) = 0$), and the series current vanishes ($i(\infty) = 0$). This steady-state check guards against treating an initial oscillation as a permanent DC current.

The capacitor and inductor store electrostatic and magnetic energy according to

$$
\begin{aligned}
E_C &= \frac{1}{2}\,C v_C^2, \qquad E_L = \frac{1}{2}\,L i^2, \\
\frac{d}{dt}\bigl(E_C + E_L\bigr) &= v_C i + L i\,\frac{di}{dt} = -R i^2 \le 0 \quad (\text{unforced}).
\end{aligned}
$$

For example, a $1.0\,\mathrm{V}$ capacitor state stores $E_C = \frac{1}{2}(10\,\mu\mathrm{F})(1.0\,\mathrm{V})^2 = 5.0\,\mu\mathrm{J}$. In an ideal unforced LC exchange ($R = 0$), energy oscillates losslessly between electric and magnetic fields; with $R > 0$, the resistor dissipates power $R i^2$ and the natural response decays.

## Sinusoidal steady state, impedance and phase

For a sinusoidal source at angular frequency $\omega = 2\pi f$, adding the series impedances $R$, $j\omega L$, and $1/(j\omega C) = -j/(\omega C)$ gives the complex impedance, its magnitude, and its phase angle:

$$
\begin{aligned}
Z(\omega) &= R + j\left(\omega L - \frac{1}{\omega C}\right) = R + j(X_L - X_C), \\
|Z(\omega)| &= \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}, \qquad
\angle Z(\omega) = \arctan\!\left(\frac{X_L - X_C}{R}\right).
\end{aligned}
$$

The sign of the net reactance $X_L - X_C$ determines the phase relationship between voltage and current. Below resonance ($f < f_0$), $X_L - X_C < 0$, so impedance is net capacitive ($\angle Z < 0$) and current leads the source voltage. Above resonance ($f > f_0$), $X_L - X_C > 0$ and current lags. At resonance ($f = f_0$, where $\omega_0 L = 1/(\omega_0 C)$), the reactances cancel, $Z(\omega_0) = R$ is purely real, and the source current is in phase with the voltage. For a fixed sinusoidal source amplitude, the ideal series-circuit current magnitude $|I| = |V_s|/|Z|$ reaches its maximum $|V_s|/R$ at resonance, remaining finite whenever $R > 0$.

For the same constructed circuit driven at $f = 250\,\mathrm{Hz}$ ($\omega = 500\pi\,\mathrm{rad/s}$),

$$
\begin{aligned}
X_L &= 2\pi(250\,\mathrm{Hz})(0.010\,\mathrm{H}) \approx 15.71\,\Omega, \qquad
X_C = \frac{1}{2\pi(250\,\mathrm{Hz})(10 \times 10^{-6}\,\mathrm{F})} \approx 63.66\,\Omega, \\
X_L - X_C &\approx -47.95\,\Omega, \qquad
|Z(250\,\mathrm{Hz})| = \sqrt{20^2 + (-47.95)^2}\,\Omega \approx 51.96\,\Omega, \\
\angle Z &= \arctan\!\left(\frac{-47.95}{20}\right) \approx -67.4^\circ, \qquad
I_{\mathrm{rms}} = \frac{1.0\,\mathrm{V}}{51.96\,\Omega} \approx 19.2\,\mathrm{mA}.
\end{aligned}
$$

Thus a $1.0\,\mathrm{V}$ RMS source drives about $19.2\,\mathrm{mA}$ RMS, with current leading the source voltage by about $67.4^\circ$. The series quality factor $Q$ at resonance relates directly to the damping ratio:

$$
Q = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{2\zeta} = \frac{\sqrt{0.010 / (10 \times 10^{-6})}}{20} = \frac{\sqrt{1000}}{20} \approx 1.58.
$$

Larger $Q$ means a narrower, less damped resonance ($\Delta f / f_0 = 1/Q$) in this idealized model; it is not a general guarantee about a component's measured behavior.

## Limits and relation to a circuits course

The calculations assume a lumped, linear series circuit with constant ideal components and an ideal source. They omit source resistance, inductor winding resistance, capacitor equivalent series resistance, parasitics, component tolerances, nonlinear devices, wiring and measurement loading. Tolerances can shift both the resonant frequency and damping; a real network may not have the predicted response. Do not use these examples as a hardware design or safety limit.

MIT OCW 6.002, *Circuits and Electronics* (Spring 2007), is an undergraduate comparator. Its calendar proceeds from second-order transients (L16), through damping (L17), sinusoidal frequency response (L18), impedance methods (L19), and filters and Q (L20), then returns to energy and power (L24). This short original lesson is one local topic unit; it is not a reconstruction of the course's digital, transistor, amplifier, lab or assessment sequence.
