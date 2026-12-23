# Feedback, stability, and robustness

## Learning objectives

1. Derive the closed-loop transfer function for a single-input, single-output negative unity-feedback model.
2. Explain nominal stability, gain margin, and robustness to model uncertainty without treating them as interchangeable guarantees.

## Close the loop by comparing output with reference

An open-loop model describes a forward path from a command to an output. Feedback adds a measurement of the output and compares it with a desired reference $R(s)$. For **negative unity feedback**, the measured output $Y(s)$ is subtracted from the reference to form the tracking error $E(s) = R(s) - Y(s)$, and a forward transfer function $G(s)$ maps that error to the output via $Y(s) = G(s)E(s)$. These equations establish both the sign convention and the chosen system boundary before any algebra begins.

Substituting the error equation into the forward relation and solving for $Y(s)/R(s)$ yields the closed-loop transfer function $T(s)$:

$$
\begin{aligned}
E(s) &= R(s) - Y(s), \qquad Y(s) = G(s)\,E(s), \\
Y(s) &= G(s)\bigl(R(s) - Y(s)\bigr) = G(s)\,R(s) - G(s)\,Y(s), \\
\bigl(1 + G(s)\bigr)\,Y(s) &= G(s)\,R(s) \implies T(s) = \frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)}.
\end{aligned}
$$

The plus sign in the denominator $1 + G(s)$ follows directly from negative feedback: the summing junction subtracts the measured output. For positive feedback ($E = R + Y$), the corresponding ideal expression would be $G(s)/(1 - G(s))$, so reversing the summing-junction sign alters the characteristic equation and can destabilize an otherwise stable loop. The preserved unity-feedback practice question asks for the negative-feedback expression $G/(1 + G)$.

The [MIT OpenCourseWare analysis-of-feedback lecture](https://ocw.mit.edu/courses/2-004-systems-modeling-and-control-ii-fall-2007/resources/lecture12/) is a link-only reference for loop modeling. Unity feedback means the measurement path has unit transfer ($H(s) = 1$), not that the forward plant has unit gain. If the sensor has transfer function $H(s)$, the measured signal is $H(s)Y(s)$ and the loop algebra gives a distinct closed-loop transfer:

$$
E(s) = R(s) - H(s)\,Y(s), \qquad Y(s) = G(s)\bigl(R(s) - H(s)\,Y(s)\bigr) \implies \frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)\,H(s)},
$$

with loop transfer function $L(s) = G(s)H(s)$. That non-unity block diagram must never be silently replaced by the unity-feedback formula.

## Follow reference tracking and disturbances separately

The denominator $1 + G(s)$ is the **closed-loop characteristic factor** in this unity-feedback model. Writing a rational forward transfer function as $G(s) = N(s)/D(s)$ makes the pole movement explicit:

$$
1 + G(s) = \frac{D(s) + N(s)}{D(s)}, \qquad T(s) = \frac{G(s)}{1 + G(s)} = \frac{N(s)}{D(s) + N(s)}.
$$

Closing the loop replaces the open-loop poles (roots of $D(s) = 0$) with the closed-loop poles (roots of $D(s) + N(s) = 0$), provided the transfer functions are proper and no unstable internal mode is canceled. A stable open-loop plant does not guarantee a stable closed loop: closing the loop introduces $1 + G(s)$, whose roots can move into the right half-plane. Conversely, a stable closed-loop response is only a property of the stated model and assumptions.

For unity feedback, define the **sensitivity function** $S(s)$ and the **complementary sensitivity function** $T(s)$:

$$
\begin{aligned}
S(s) &= \frac{E(s)}{R(s)} = \frac{1}{1 + G(s)}, \qquad T(s) = \frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)}, \\
S(s) + T(s) &= \frac{1}{1 + G(s)} + \frac{G(s)}{1 + G(s)} = 1, \qquad \frac{\partial T / T}{\partial G / G} = \frac{1}{1 + G(s)} = S(s).
\end{aligned}
$$

The reference reaches the output through $T(s)$, while the reference-to-error ratio and the fractional sensitivity of $T$ to small plant variations are both given by $S(s)$. Where loop gain $|G(j\omega)| \gg 1$ with favorable phase, $|S(j\omega)| \ll 1$ and $|T(j\omega)| \approx 1$, reducing low-frequency tracking errors and parameter sensitivity. Where $|G(j\omega)| \ll 1$, $|S(j\omega)| \approx 1$ and $|T(j\omega)| \approx |G(j\omega)|$, so the output follows the open-loop plant more closely.

Disturbances and sensor noise enter at different points in a block diagram and therefore travel through distinct closed-loop transfer functions. Splitting the forward path into controller $C(s)$ and plant $P(s)$ ($L = CP$), with load disturbance $D(s)$ entering at the plant input and measurement noise $N(s)$ entering in the sensor path ($E = R - (Y + N)$, $Y = P(CE + D)$), yields

$$
\begin{aligned}
\bigl(1 + C(s)P(s)\bigr)\,Y(s) &= C(s)P(s)\,R(s) + P(s)\,D(s) - C(s)P(s)\,N(s), \\
Y(s) &= T(s)\,R(s) + P(s)\,S(s)\,D(s) - T(s)\,N(s), \\
U(s) &= C(s)\,S(s)\,\bigl(R(s) - N(s)\bigr) - T(s)\,D(s).
\end{aligned}
$$

Because $S(j\omega) + T(j\omega) = 1$ at every frequency, $|S|$ and $|T|$ cannot both be made small at the same frequency. Measurement noise is injected directly into the sensor path and passes to the output through $-T(s)$ and to the actuator through $-C(s)S(s)$, so raising loop gain to suppress low-frequency errors can simultaneously amplify actuator activity and measurement noise at higher frequencies. This course uses “negative feedback” to specify the intended subtraction; real sensor polarity and wiring still have to agree with that model.

## Stability and performance answer different questions

For a continuous-time linear model, asymptotic stability means every natural mode decays to zero after an initial disturbance ($\Re(s_i) < 0$ for all closed-loop poles $s_i$ of a minimal realization). A response can be asymptotically stable yet too slow, too noisy, or inaccurate for a specified task. Stability alone does not establish acceptable tracking or uncertainty tolerance.

A nominal model uses one fixed set of parameters and dynamics. A physical system can differ because a gain is uncertain, a time constant drifts, a sensor adds delay, or a neglected high-frequency mode becomes significant. Representing fractional model uncertainty as a multiplicative perturbation $L_\Delta(s) = \bigl(1 + \Delta(s)\bigr)L(s)$ shows how nominal proximity to the critical point $-1$ controls robustness:

$$
1 + L_\Delta(j\omega) = \bigl(1 + L(j\omega)\bigr)\!\left(1 + \Delta(j\omega)\,T(j\omega)\right) \neq 0 \iff |\Delta(j\omega)| < \frac{1}{|T(j\omega)|} \quad \text{(sufficient condition)}.
$$

Robustness asks whether stability or performance persists across a stated range of such model changes. A conclusion is only as broad as the uncertainty set examined: testing a few parameter values does not prove behavior under every possible change.

## Read the gain-margin item in its limited setting

**Gain margin** compares a nominal loop with the additional scalar gain factor that brings the open-loop magnitude to unity at a **phase-crossover frequency** $\omega_{\mathrm{pc}}$ where the open-loop phase reaches the critical $-180^\circ$ condition. If the loop magnitude there is $|L(j\omega_{\mathrm{pc}})| = 0.4$, the linear gain-margin factor and its decibel equivalent are

$$
\begin{aligned}
\angle L(j\omega_{\mathrm{pc}}) &= -180^\circ, \qquad |L(j\omega_{\mathrm{pc}})| = 0.4, \\
\mathrm{GM} &= \frac{1}{|L(j\omega_{\mathrm{pc}})|} = \frac{1}{0.4} = 2.5, \\
\mathrm{GM}_{\mathrm{dB}} &= 20\log_{10}(\mathrm{GM}) = 20\log_{10}(2.5) \approx 7.96\,\mathrm{dB}.
\end{aligned}
$$

The preserved practice item asks for the linear factor $\mathrm{GM} = 2.5$. It is not $2.5\,\mathrm{dB}$; converting to decibels requires $20\log_{10}(2.5) \approx 7.96\,\mathrm{dB}$. The later stability-margin lesson develops gain and phase crossover frequencies, phase margin, delay margin, and cases with more complicated crossings.

This calculation is conditional on a nominal open-loop frequency response and the stated crossover. It does not independently prove that the full closed-loop realization is stable, that all relevant crossings were found, or that a real process can safely tolerate a $2.5$-fold gain increase. Unmodeled dynamics, delays, actuator saturation and changed operating conditions can invalidate the simple prediction. The [MIT OpenCourseWare gain- and phase-margin notes](https://ocw.mit.edu/courses/2-004-systems-modeling-and-control-ii-fall-2007/resources/lecture30/) are a link-only technical reference; detailed margin analysis is reserved for the following stability-margin unit.

## Treat feedback as a model, not a device instruction

An algebraic loop diagram is useful only if the reference, measured output, feedback sign, controller, plant, disturbance locations and noise path are labeled. Moving a sensor or adding a filter changes the model. The later PI and sampled-control lessons examine integral action, actuator saturation, implementation delay and measurement filtering in more detail. This lesson does not prescribe a controller gain or test procedure for an incubator, medical sensor or other physical device; its systems and parameters are teaching models.

When checking the loop equation, write the signed error first and substitute it into the forward relation. For negative unity feedback, $Y = G(R - Y)$ must yield $T(s) = G(s)/(1 + G(s))$. Then distinguish the reference path $T(s)$ from the error path $S(s)$ and disturbance path $P(s)S(s)$. Interpret the roots and gain margin only for the model and frequency conditions provided, and state separately what remains uncertain about the physical system.
