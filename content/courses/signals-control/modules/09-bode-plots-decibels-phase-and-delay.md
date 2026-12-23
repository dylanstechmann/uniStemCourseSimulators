# Reading Bode plots: gain in decibels, phase, corner frequencies and the cost of a delay

A heater, a sensor or a controller responds differently to a slow change than to a fast one. If a sinusoid of angular frequency $\omega$ goes into a linear system, a sinusoid of the same frequency comes out, with a different amplitude and shifted in time. The ratio of the amplitudes, as a function of $\omega$, and the phase shift are the **frequency response** $G(j\omega)$, and plotting them against frequency on logarithmic axes gives the **Bode plot**. The plot shows at a glance which frequencies a system passes, how much time it loses to lags and delays, and how close a feedback loop around it is to oscillating, which the next lesson turns into numbers. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the magnitude in decibels and the phase of a first-order lag with a time delay at a given frequency.
2. Combine the magnitudes and phases of cascaded elements and convert a phase lag into a time lag.
3. Interpret the corner frequency, slopes and phase of a Bode plot and what a delay does to them.

## Magnitude, decibels and phase

For a transfer function $G(s)$, the frequency response $G(j\omega) = |G(j\omega)|\,e^{j\phi(\omega)}$ is a complex number with magnitude $|G(j\omega)|$ and phase $\phi(\omega) = \angle G(j\omega)$. Magnitude is expressed in **decibels (dB)** because logarithms turn products of cascaded blocks into sums:

$$
\begin{aligned}
|G(j\omega)|_{\mathrm{dB}} &= 20\log_{10}|G(j\omega)|, \\
G_{\mathrm{tot}}(j\omega) = G_1(j\omega)\,G_2(j\omega) &\implies \begin{cases}
|G_{\mathrm{tot}}|_{\mathrm{dB}} = |G_1|_{\mathrm{dB}} + |G_2|_{\mathrm{dB}}, \\
\angle G_{\mathrm{tot}}(j\omega) = \angle G_1(j\omega) + \angle G_2(j\omega).
\end{cases}
\end{aligned}
$$

Key benchmarks: a linear factor of $2$ is $+6.02\,\mathrm{dB}$, a factor of $10$ is $+20\,\mathrm{dB}$, and a factor of $0.5$ is $-6.02\,\mathrm{dB}$.

## The first-order lag

For a first-order lag $G(s) = \frac{K}{\tau s + 1}$ ($K > 0$, $\tau > 0$), evaluating at $s = j\omega$ gives magnitude, decibel gain, and phase:

$$
\begin{aligned}
|G(j\omega)| &= \frac{K}{\sqrt{1 + (\omega\tau)^2}}, \qquad |G(j\omega)|_{\mathrm{dB}} = 20\log_{10} K - 10\log_{10}\!\bigl(1 + (\omega\tau)^2\bigr), \\
\phi(\omega) &= -\arctan(\omega\tau).
\end{aligned}
$$

The **corner frequency** is $\omega_c = 1/\tau$: there $|G(j\omega_c)| = K/\sqrt{2}$ ($3.01\,\mathrm{dB}$ below the DC gain) and $\phi(\omega_c) = -45^\circ$. Well below the corner ($\omega\tau \ll 1$), the magnitude is flat at $20\log_{10} K$ and the phase is near $0^\circ$. Well above the corner ($\omega\tau \gg 1$), $|G|_{\mathrm{dB}} \approx 20\log_{10} K - 20\log_{10}(\omega\tau)$, so the magnitude rolls off at **$-20\,\mathrm{dB/decade}$** (every factor of $10$ in frequency drops the gain by $20\,\mathrm{dB}$) and the phase approaches $-90^\circ$.

## A pure delay

A pure transport or measurement delay of duration $\theta > 0$ has transfer function $G_{\mathrm{delay}}(s) = e^{-\theta s}$. Along $s = j\omega$:

$$
\left|e^{-j\omega\theta}\right| = 1 \quad (0\,\mathrm{dB}), \qquad \angle\!\left(e^{-j\omega\theta}\right) = -\omega\theta\,\mathrm{rad} = -\frac{180^\circ}{\pi}\,\omega\theta \approx -57.30\,\omega\theta^\circ.
$$

A pure delay leaves magnitude untouched at every frequency but subtracts phase linearly with $\omega$. On a logarithmic frequency axis, $-\omega\theta$ plunges downward ever more steeply as frequency rises—which is why even a modest delay imposes a strict ceiling on feedback loop speed.

## An incubator-like plant

**Synthetic plant (time in minutes):** Consider the first-order-plus-delay plant $G(s) = \frac{K e^{-\theta s}}{\tau s + 1}$ with $K = 0.5\,^\circ\mathrm{C/W}$, $\tau = 10\,\mathrm{min}$, and $\theta = 1\,\mathrm{min}$:

$$
\begin{aligned}
|G(0)| &= 0.5 \implies 20\log_{10}(0.5) = \mathbf{-6.02\,\mathrm{dB}}, \\
\omega_c &= \frac{1}{\tau} = \mathbf{0.1\,\mathrm{rad/min}} \quad \left(\text{period } T_c = \frac{2\pi}{0.1} \approx 63\,\mathrm{min}\right), \\
|G(j\omega_c)| &= \frac{0.5}{\sqrt{2}} = 0.3536 \implies 20\log_{10}(0.3536) = -9.03\,\mathrm{dB}.
\end{aligned}
$$

Now evaluate the plant at $\omega = 0.5\,\mathrm{rad/min}$ (a sinusoidal period of $2\pi/0.5 \approx 12.6\,\mathrm{min}$, where $\omega\tau = 5$):

$$
\begin{aligned}
|G(j0.5)| &= \frac{0.5}{\sqrt{1 + 5^2}} = 0.09806 \implies 20\log_{10}(0.09806) = \mathbf{-20.17\,\mathrm{dB}}, \\
\phi_{\mathrm{lag}} &= -\arctan(5) = -78.69^\circ, \qquad \phi_{\mathrm{delay}} = -0.5 \times 1\,\mathrm{rad} = -28.65^\circ, \\
\phi_{\mathrm{total}} &= -78.69^\circ - 28.65^\circ = \mathbf{-107.34^\circ} = -1.8734\,\mathrm{rad}, \\
\Delta t_{\mathrm{lag}} &= \frac{|\phi_{\mathrm{total}}|\,(\mathrm{rad})}{\omega} = \frac{1.8734\,\mathrm{rad}}{0.5\,\mathrm{rad/min}} = \mathbf{3.747\,\mathrm{min}}.
\end{aligned}
$$

Thus at $\omega = 0.5\,\mathrm{rad/min}$, the temperature sinusoid lags the heater-power sinusoid by $3.747\,\mathrm{min}$.

## Cascades

A temperature probe introduces its own lag. Cascading a probe with transfer function $F(s) = \frac{1}{2s + 1}$ multiplies the frequency response by $F(j\omega)$, adding decibel gains and phases at $\omega = 0.5\,\mathrm{rad/min}$ (where $\omega\tau_p = 0.5 \times 2 = 1$):

$$
\begin{aligned}
|F(j0.5)| &= \frac{1}{\sqrt{1 + (0.5 \times 2)^2}} = 0.7071 \quad (-3.01\,\mathrm{dB}), \qquad \angle F(j0.5) = -\arctan(1) = -45^\circ, \\
|G(j0.5)\,F(j0.5)|_{\mathrm{dB}} &= -20.17 + (-3.01) = \mathbf{-23.18\,\mathrm{dB}}, \\
\angle\!\bigl(G(j0.5)\,F(j0.5)\bigr) &= -107.34^\circ - 45^\circ = \mathbf{-152.34^\circ}.
\end{aligned}
$$

The extra probe lag pushes the total phase well past $-90^\circ$ toward $-180^\circ$; inside a closed feedback loop, that loss of phase margin matters greatly.

## Slopes and measurement

Between $\omega = 1\,\mathrm{rad/min}$ and $\omega = 10\,\mathrm{rad/min}$, the first-order lag term alone changes magnitude by

$$
20\log_{10}\!\left(\frac{\sqrt{1 + 10^2}}{\sqrt{1 + 100^2}}\right) = -19.96\,\mathrm{dB},
$$

very close to the high-frequency asymptote of $-20\,\mathrm{dB/decade}$. A real frequency response is measured by driving the system with sinusoids of several frequencies (with amplitude small enough to stay within the linear range of the actuator) and recording the output-to-input amplitude ratio and the peak time shift $\Delta t$:

$$
\phi(\omega)\;[\text{degrees}] = -360^\circ \times \frac{\Delta t}{T_{\mathrm{period}}}, \qquad T_{\mathrm{period}} = \frac{2\pi}{\omega}.
$$

Plotting the measured decibel ratio and phase against $\log\omega$ gives the empirical Bode plot.

## Common mistakes

- Using $10\log_{10}$ where $20\log_{10}$ is needed for an amplitude ratio.
- Mixing hertz and radians per second, or minutes and seconds, in the dimensionless products $\omega\tau$ and $\omega\theta$.
- Forgetting that a pure delay has unit magnitude ($0\,\mathrm{dB}$): it changes only the phase.
- Reporting a phase lag as a positive angle in one place and a negative angle in another.
- Adding linear magnitudes of cascaded elements instead of multiplying them (or adding their decibels).
- Reading the phase of a first-order lag at its corner frequency as $-90^\circ$ instead of $-45^\circ$.

## Worked example

**Problem.** A synthetic plant has $K = 2$, $\tau = 4\,\mathrm{min}$ and $\theta = 0.5\,\mathrm{min}$. Find the magnitude in decibels, the phase and the time lag at $\omega = 0.5\,\mathrm{rad/min}$.

**Step 1: magnitude.** With $\omega\tau = 0.5 \times 4 = 2$:

$$
|G(j0.5)| = \frac{2}{\sqrt{1 + (0.5 \times 4)^2}} = \frac{2}{\sqrt{5}} = 0.8944 \implies 20\log_{10}(0.8944) = \mathbf{-0.97\,\mathrm{dB}}.
$$

**Step 2: phase.** Combining the first-order lag and pure delay contributions:

$$
\begin{aligned}
\phi_{\mathrm{lag}} &= -\arctan(2) = -63.43^\circ, \qquad \phi_{\mathrm{delay}} = -0.5 \times 0.5\,\mathrm{rad} = -0.25\,\mathrm{rad} = -14.32^\circ, \\
\phi_{\mathrm{total}} &= -63.43^\circ - 14.32^\circ = \mathbf{-77.76^\circ} = -1.3571\,\mathrm{rad}.
\end{aligned}
$$

**Step 3: time lag.** Converting total phase lag (in radians) to minutes:

$$
\Delta t_{\mathrm{lag}} = \frac{1.3571\,\mathrm{rad}}{0.5\,\mathrm{rad/min}} = \mathbf{2.714\,\mathrm{min}}.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats linear time-invariant elements with a single lag and a pure delay; real systems have several lags, delays that vary with flow and nonlinear actuators, and the Bode plot of a real system must be measured, not assumed.
