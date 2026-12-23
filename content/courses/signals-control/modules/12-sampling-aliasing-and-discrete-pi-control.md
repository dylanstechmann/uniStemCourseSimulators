# Sampling, aliasing and a discrete-time PI controller

A controller that runs on a microcontroller does not see the continuous temperature; it sees numbers taken at fixed instants, and it commands the heater with numbers held constant between instants. Two things follow. First, anything in the signal that varies faster than half the sampling rate is not lost but folded back to a lower frequency, where it looks like a real signal; once sampled, it cannot be told apart from one. Second, holding the output between samples introduces a delay that the loop must tolerate. This lesson explains aliasing and the anti-alias filter, estimates the phase cost of sampling, chooses a sampling period and writes the PI controller as a difference equation. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the apparent frequency of a sampled component and the attenuation of a first-order anti-alias filter.
2. Estimate the phase margin lost to the zero-order hold and choose a sampling period for a loop.
3. Write the discrete PI update and the discrete form of a first-order plant, and compute them for given values.

## Sampling and aliasing

Sampling a continuous signal $x(t)$ every $T$ seconds produces the discrete sequence $x[k] = x(kT)$ at sampling frequency $f_s = 1/T$. By the Nyquist–Shannon sampling theorem, a sinusoidal component at frequency $f$ is represented without ambiguity only when $f < f_s/2$ (the **Nyquist frequency**). Any higher-frequency component folds into $[0, f_s/2]$ at the **alias frequency**

$$
f_{\mathrm{alias}} = \min_{n \in \mathbb{Z}} |f - n f_s| \in \left[0,\,\frac{f_s}{2}\right].
$$

**Synthetic example:** With sampling rate $f_s = 80\,\mathrm{Hz}$ (Nyquist frequency $40\,\mathrm{Hz}$), mains interference at $50\,\mathrm{Hz}$ and a higher component at $140\,\mathrm{Hz}$ fold to

$$
\begin{aligned}
f = 50\,\mathrm{Hz}: &\quad f_{\mathrm{alias}} = |50 - 80| = \mathbf{30\,\mathrm{Hz}}, \\
f = 140\,\mathrm{Hz}: &\quad f_{\mathrm{alias}} = |140 - 2 \times 80| = \mathbf{20\,\mathrm{Hz}}.
\end{aligned}
$$

| Input frequency ($\mathrm{Hz}$) | Alias ($\mathrm{Hz}$) |
|---|---|
| 10 | 10 |
| 30 | 30 |
| 50 | 30 |
| 70 | 10 |
| 100 | 20 |
| 140 | 20 |

Filtering after sampling cannot remove an alias, because aliasing has already moved the interference into the baseband. The defense is an analog **anti-alias filter** ahead of the ADC that attenuates energy above $f_s/2$. For a first-order RC filter with corner frequency $f_c = 20\,\mathrm{Hz}$, the amplitude ratio at $f = 50\,\mathrm{Hz}$ is

$$
|H_{\mathrm{AA}}(j2\pi f)| = \frac{1}{\sqrt{1 + (f/f_c)^2}} = \frac{1}{\sqrt{1 + (50/20)^2}} = \frac{1}{\sqrt{7.25}} = \mathbf{0.3714} \quad (-8.6\,\mathrm{dB}).
$$

A single-pole roll-off is gentle, which is why practical anti-alias stages use higher-order analog filters or oversample well above the signal band and decimate digitally after digital low-pass filtering.

## The cost of holding

A digital-to-analog converter holds each command constant over a full period $T$ (**zero-order hold**, ZOH). Its normalized frequency factor is

$$
H_{\mathrm{ZOH}}(j\omega) = \frac{1 - e^{-j\omega T}}{j\omega T} = e^{-j\omega T/2}\,\operatorname{sinc}\!\left(\frac{\omega T}{2}\right), \qquad \operatorname{sinc}(x) = \frac{\sin x}{x}.
$$

In its main lobe ($0 < \omega T < 2\pi$), the ZOH introduces phase lag $-\omega T/2$ (equivalent to half a sample period of delay, $T/2$), while its amplitude factor $\operatorname{sinc}(\omega T/2)$ is strictly less than $1$ for $\omega > 0$. The phase-budget approximation below keeps the half-period phase term and omits the amplitude attenuation; it is a quick rule of thumb rather than a complete sampled-loop stability proof.

For the PI-controlled incubator of the previous lesson ($\omega_{\mathrm{gc}} = 0.3333\,\mathrm{rad/min}$, $\mathrm{PM} = 70.9^\circ$), sampling at $T = 0.5\,\mathrm{min}$ creates a half-sample hold delay of $T/2 = 0.25\,\mathrm{min}$:

$$
\begin{aligned}
\Delta\mathrm{PM}_{\mathrm{ZOH}} &\approx \omega_{\mathrm{gc}}\,\frac{T}{2} = 0.3333 \times 0.25 = 0.0833\,\mathrm{rad} = \mathbf{4.77^\circ}, \\
\mathrm{PM}_{\mathrm{sampled}} &\approx 70.9^\circ - 4.77^\circ = 66.1^\circ.
\end{aligned}
$$

A common rule of thumb is to sample at least ten times per closed-loop time constant ($T \le \frac{1}{10\,\omega_{\mathrm{gc}}}$). Here $1/\omega_{\mathrm{gc}} = 3\,\mathrm{min}$, so $T$ should not exceed

$$
T_{\max} = \frac{1}{10\,\omega_{\mathrm{gc}}} = \frac{3\,\mathrm{min}}{10} = \mathbf{0.3\,\mathrm{min}}.
$$

## The discrete PI controller

Approximating the continuous PI integral by a backward Riemann sum gives the positional discrete PI law $u[k] = K_p e[k] + \frac{K_p T}{T_i}\sum_{j=0}^{k} e[j]$. Subtracting $u[k-1]$ from $u[k]$ eliminates the running sum and produces the **incremental (velocity) form**:

$$
\begin{aligned}
u[k] - u[k - 1] &= K_p\bigl(e[k] - e[k - 1]\bigr) + K_p\,\frac{T}{T_i}\,e[k], \\
u[k] &= u[k - 1] + K_p\bigl(e[k] - e[k - 1]\bigr) + K_p\,\frac{T}{T_i}\,e[k].
\end{aligned}
$$

The first increment responds to the change in error, and the second adds one sample period's integral action. Evaluating with $K_p = 6.667\,\mathrm{W}/^\circ\mathrm{C}$, $T_i = 10\,\mathrm{min}$, $T = 0.25\,\mathrm{min}$, $e[k - 1] = 1.2\,^\circ\mathrm{C}$, $e[k] = 0.9\,^\circ\mathrm{C}$, and $u[k - 1] = 22.0\,\mathrm{W}$ gives

$$
u[k] = 22.0 + 6.667 \times (0.9 - 1.2) + 6.667 \times \frac{0.25}{10} \times 0.9 = \mathbf{20.15\,\mathrm{W}}.
$$

One declared clamped incremental implementation clips $u[k]$ to the actuator bounds before storing it as $u[k - 1]$, discarding the excess increment in that policy. That is a specific nonlinear storage rule, not a general anti-windup or stability proof; the plant must receive the stated delivered command.

## The discrete plant

When the first-order lag $\tau\frac{dy}{dt} = -y + Ku$ is driven by a piecewise-constant zero-order-hold input $u(t) = u[k]$ on $[kT, (k + 1)T)$, integrating the linear ODE exactly over one sample interval yields the **exact ZOH discrete-time plant**:

$$
\begin{aligned}
y\bigl((k + 1)T\bigr) &= e^{-T/\tau}\,y(kT) + \int_0^T \frac{K}{\tau}\,e^{-(T - \xi)/\tau}\,u[k]\,d\xi \\
&= a\,y[k] + K(1 - a)\,u[k], \qquad a = e^{-T/\tau}.
\end{aligned}
$$

For $\tau = 10\,\mathrm{min}$ and $T = 0.25\,\mathrm{min}$, the discrete pole is $a = e^{-0.25/10} = e^{-0.025} = \mathbf{0.97531}$. Iterating from $y[0] = 0$ under a constant input $u[k] = u$ sums a finite geometric series:

$$
\begin{aligned}
y[n] &= K u(1 - a)\sum_{j=0}^{n - 1} a^j = K u\,(1 - a^n), \\
y[40] &= 0.5 \times 20 \times \left(1 - e^{-40 \times 0.025}\right) = 10\left(1 - e^{-1}\right) = 6.3212\,^\circ\mathrm{C},
\end{aligned}
$$

which is $63.2\%$ of the final $10\,^\circ\mathrm{C}$ rise after $n = 40$ samples ($10\,\mathrm{min} = 1\tau$). A pure plant delay of $\theta = 1\,\mathrm{min}$ corresponds to $\theta/T = 4$ samples of $0.25\,\mathrm{min}$, so the output does not begin to move until $4$ samples after the input step.

## Common mistakes

- Placing the anti-alias filter after the converter, or omitting it.
- Assuming that a sample rate just above twice the signal frequency is enough once noise is included.
- Forgetting the phase cost of the zero-order hold and of computation delay.
- Writing the integral increment without the factor $T/T_i$, or using $T$ and $T_i$ in mismatched time units.
- Letting the stored controller output exceed actuator limits, which winds up the integral.
- Using a sampling period that is long compared with the closed-loop time constant.

## Worked example

**Problem.** A synthetic system is sampled at $f_s = 100\,\mathrm{Hz}$ with $60\,\mathrm{Hz}$ interference and a first-order anti-alias filter with corner $f_c = 15\,\mathrm{Hz}$. The closed-loop time constant is $5\,\mathrm{min}$. A PI controller has $K_p = 0.833$, $T_i = 5\,\mathrm{min}$ and $T = 0.5\,\mathrm{min}$. Find the alias frequency, the filter attenuation at $60\,\mathrm{Hz}$, the longest sampling period by the ten-per-time-constant rule and the next controller output given $e[k - 1] = 2.0$, $e[k] = 1.5$ and $u[k - 1] = 3.0$.

**Step 1: alias frequency.**

$$
f_{\mathrm{alias}} = |60 - 100| = \mathbf{40\,\mathrm{Hz}}.
$$

**Step 2: anti-alias attenuation.**

$$
|H_{\mathrm{AA}}(j2\pi \times 60)| = \frac{1}{\sqrt{1 + (60/15)^2}} = \frac{1}{\sqrt{17}} = \mathbf{0.2425}.
$$

**Step 3: sampling period bound.**

$$
T_{\max} = \frac{5\,\mathrm{min}}{10} = \mathbf{0.5\,\mathrm{min}};
$$

the chosen period $T = 0.5\,\mathrm{min}$ sits right at the rule-of-thumb limit.

**Step 4: incremental PI update.**

$$
u[k] = 3.0 + 0.833 \times (1.5 - 2.0) + 0.833 \times \frac{0.5}{5} \times 1.5 = \mathbf{2.7083}.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats uniform sampling, a zero-order hold and a linear plant, and the half-period phase budget omits hold-amplitude effects; it does not cover quantization noise, computation delay, jitter, multirate sampling or the design of the anti-alias filter beyond its first-order attenuation, and the ten-per-time-constant rule is a rule of thumb.

The [exact sampled PI companion](exact-sampled-pi-states-and-schur-stability.md) specifies a separate old-integrator state contract and derives its full two-state characteristic. Do not transfer gain limits between different incremental/state implementations without deriving their actual updates.
