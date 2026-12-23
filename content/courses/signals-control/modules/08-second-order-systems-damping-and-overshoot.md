# Second-order systems: damping, overshoot and ringing in a pressure transducer

Many measuring and mechanical systems store energy in two ways at once and so respond like a mass on a spring: a fluid-filled catheter connected to a pressure transducer (the fluid has inertia, the tubing and diaphragm have compliance), a cantilever probe, a micropipette holder, a balance pan. Such a system is second-order. Depending on its damping it creeps to the new value, reaches it as fast as it can without overshoot, or rings around it, and the ringing can distort a measured waveform badly. This lesson gives the standard second-order model, the formulas for overshoot, peak time and settling time, the link between damping and the frequency response, and what these mean for a measuring line. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the poles, damped frequency, overshoot, peak time and settling time of an underdamped second-order system.
2. Choose a damping ratio for a given overshoot specification.
3. Evaluate how damping and natural frequency shape the amplitude ratio of a measuring system at the frequencies of its signal.

## The standard model

The canonical second-order transfer function with unit DC gain ($G(0) = 1$) is parameterized by its **natural frequency** $\omega_n$ (in $\mathrm{rad/s}$) and dimensionless **damping ratio** $\zeta$:

$$
\begin{aligned}
G(s) &= \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}, \\
s_{1,2} &= -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1} = \begin{cases}
-\zeta\omega_n \pm j\omega_d, \quad \omega_d = \omega_n\sqrt{1 - \zeta^2}, & 0 \le \zeta < 1 \text{ (underdamped)}, \\
-\omega_n \text{ (double pole)}, & \zeta = 1 \text{ (critically damped)}, \\
-\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}, & \zeta > 1 \text{ (overdamped)}.
\end{cases}
\end{aligned}
$$

In the underdamped regime ($0 < \zeta < 1$), the real part $-\sigma = -\zeta\omega_n$ governs the exponential decay envelope $e^{-\zeta\omega_n t}$, while the imaginary part $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ is the **damped frequency** at which the response rings. For $\zeta = 1$ (critical damping) a double real pole gives the fastest non-oscillatory approach without overshoot; for $\zeta > 1$ (overdamped) two distinct real poles yield a slower creep.

Matching coefficients against a specific polynomial—for example $s^2 + 12s + 100$—reads off both parameters directly:

$$
\omega_n^2 = 100 \implies \omega_n = \sqrt{100} = 10\,\mathrm{rad/s}, \qquad 2\zeta\omega_n = 12 \implies \zeta = \frac{12}{2 \times 10} = \mathbf{0.6}.
$$

## Step response measures

For $0 < \zeta < 1$, inverting $Y(s) = \frac{\omega_n^2}{s(s^2 + 2\zeta\omega_n s + \omega_n^2)}$ by completing the square yields the unit step response, and setting $\frac{dy}{dt} = 0$ derives the peak time and fractional overshoot directly:

$$
\begin{aligned}
y(t) &= 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1 - \zeta^2}}\,\sin(\omega_d t + \phi), \qquad \cos\phi = \zeta, \quad \sin\phi = \sqrt{1 - \zeta^2}, \\
\frac{dy}{dt} &= \frac{\omega_n}{\sqrt{1 - \zeta^2}}\,e^{-\zeta\omega_n t}\,\sin(\omega_d t) = 0 \implies t_p = \frac{\pi}{\omega_d}, \\
M_p &= y(t_p) - 1 = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right), \qquad t_s \approx \frac{4}{\zeta\omega_n} \quad (2\%\text{ envelope}).
\end{aligned}
$$

These three summary metrics characterize any underdamped second-order step response:
- **Overshoot** $M_p = \exp\!\bigl(-\pi\zeta/\sqrt{1 - \zeta^2}\bigr)$, the fraction by which the first peak exceeds the steady value (depends exclusively on $\zeta$);
- **Peak time** $t_p = \pi/\omega_d$, when the first peak occurs;
- **Settling time** (to within $2\%$) $t_s \approx 4/(\zeta\omega_n)$, where the decay envelope $e^{-\zeta\omega_n t}$ falls below $e^{-4} \approx 0.0183 \approx 2\%$.

**Synthetic catheter and transducer:** Natural frequency $f_n = 20\,\mathrm{Hz}$ and damping ratio $\zeta = 0.25$:

$$
\begin{aligned}
\omega_n &= 2\pi \times 20 = 125.7\,\mathrm{rad/s}, \qquad \omega_d = \omega_n\sqrt{1 - 0.25^2} = \mathbf{121.67\,\mathrm{rad/s}}, \\
s_{1,2} &= -\zeta\omega_n \pm j\omega_d = -31.4 \pm j\,121.7\,\mathrm{rad/s}, \\
M_p &= \exp\!\left(-\frac{\pi \times 0.25}{\sqrt{1 - 0.25^2}}\right) = \mathbf{44.43\%}, \\
t_p &= \frac{\pi}{121.67} = \mathbf{25.82\,\mathrm{ms}}, \qquad t_s \approx \frac{4}{0.25 \times 125.7} = \mathbf{127.3\,\mathrm{ms}}.
\end{aligned}
$$

A pressure step is overshot by nearly half ($44.43\%$) before the ringing dies away.

## Choosing the damping

A specification of the form “overshoot no more than $M_p$” fixes the required damping ratio uniquely by inverting $M_p = \exp\!\bigl(-\pi\zeta/\sqrt{1-\zeta^2}\bigr)$:

$$
\begin{aligned}
-\ln M_p &= \frac{\pi\zeta}{\sqrt{1 - \zeta^2}} \implies (\ln M_p)^2(1 - \zeta^2) = \pi^2\zeta^2, \\
\zeta &= \frac{-\ln M_p}{\sqrt{\pi^2 + (\ln M_p)^2}}.
\end{aligned}
$$

For a $10\%$ overshoot specification ($M_p = 0.10$), this yields $\zeta = \mathbf{0.5912}$. Checking the earlier $s^2 + 12s + 100$ system ($\zeta = 0.6$) gives an overshoot of $9.48\%$, just under the $10\%$ limit. More damping suppresses ringing but slows the rise, so the choice is a compromise; for second-order measuring systems, a damping ratio near $\zeta \approx 0.64$ to $0.7$ (the maximally flat Butterworth point is $\zeta = 1/\sqrt{2} \approx 0.707$) gives the flattest amplitude response up to a large fraction of $\omega_n$.

## Damping and the frequency response

Evaluating $G(s)$ at $s = j\omega$ in terms of the dimensionless frequency ratio $r = f/f_n = \omega/\omega_n$ yields the sinusoidal amplitude ratio and phase:

$$
\begin{aligned}
G(j\omega) &= \frac{1}{(1 - r^2) + j(2\zeta r)}, \qquad r = \frac{f}{f_n} = \frac{\omega}{\omega_n}, \\
|G(j\omega)| &= \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \angle G(j\omega) = -\operatorname{atan2}\!\bigl(2\zeta r,\,1 - r^2\bigr).
\end{aligned}
$$

At the natural frequency ($r = 1$), the real part of the denominator vanishes and the magnitude reduces to $|G| = \frac{1}{2\zeta}$, which equals $\mathbf{2.0}$ for $\zeta = 0.25$: a sinusoidal component at $20\,\mathrm{Hz}$ is doubled in amplitude. (When $\zeta < 1/\sqrt{2}$, a resonant peak occurs slightly below $r = 1$ at $r_{\mathrm{res}} = \sqrt{1 - 2\zeta^2}$.)

Consider a blood-pressure-like waveform at fundamental frequency $1.2\,\mathrm{Hz}$. Its tenth harmonic lies at $12\,\mathrm{Hz}$, corresponding to $r = 12/20 = 0.6$:

$$
\begin{aligned}
\zeta = 0.25,\; r = 0.6: &\quad |G| = \frac{1}{\sqrt{(1 - 0.6^2)^2 + (2 \times 0.25 \times 0.6)^2}} = 1.415, \\
\zeta = 0.64,\; r = 0.6: &\quad |G| = \frac{1}{\sqrt{(1 - 0.6^2)^2 + (2 \times 0.64 \times 0.6)^2}} = 1.0003.
\end{aligned}
$$

At $\zeta = 0.25$, the $12\,\mathrm{Hz}$ harmonic is exaggerated by $41\%$ and the recorded waveform shows spurious peaks; at $\zeta = 0.64$, the amplitude ratio is $1.0003$—virtually flat. The physical remedy is not merely to filter the displayed waveform, but to add damping or raise the natural frequency (for example with a shorter, stiffer fluid line).

## Common mistakes

- Using the natural frequency $\omega_n$ in place of the damped frequency $\omega_d$ to compute the peak time $t_p = \pi/\omega_d$.
- Reading the damping ratio $\zeta$ as a percentage, or using $\zeta$ and $\omega_n$ interchangeably.
- Applying the overshoot formula to an overdamped or critically damped system ($\zeta \ge 1$), which has no overshoot.
- Applying the settling-time formula $4/(\zeta\omega_n)$ to a system whose poles are not a single dominant complex pair.
- Forgetting to convert hertz to radians per second ($\omega = 2\pi f$).
- Assuming that more damping always improves a measurement; excessive damping slows the response and rolls off useful signal frequencies early.

## Worked example

**Problem.** A synthetic measuring line has natural frequency $f_n = 10\,\mathrm{Hz}$ and damping ratio $\zeta = 0.4$. Find the damped frequency, overshoot, peak time, settling time and the amplitude ratio at $6\,\mathrm{Hz}$.

**Step 1: natural and damped frequencies.** Converting $f_n$ to $\mathrm{rad/s}$ gives

$$
\begin{aligned}
\omega_n &= 2\pi \times 10 = 62.83\,\mathrm{rad/s}, \\
\omega_d &= 62.83 \times \sqrt{1 - 0.4^2} = 57.59\,\mathrm{rad/s}.
\end{aligned}
$$

**Step 2: overshoot.**

$$
M_p = \exp\!\left(-\frac{\pi \times 0.4}{\sqrt{1 - 0.4^2}}\right) = 25.38\%.
$$

**Step 3: peak time and $2\%$ settling time.**

$$
\begin{aligned}
t_p &= \frac{\pi}{57.59} = 0.0546\,\mathrm{s} = 54.55\,\mathrm{ms}, \\
t_s &= \frac{4}{0.4 \times 62.83} = 0.1592\,\mathrm{s} = 159.2\,\mathrm{ms}.
\end{aligned}
$$

**Step 4: amplitude ratio at $6\,\mathrm{Hz}$ and at $f_n$.** At $6\,\mathrm{Hz}$, $r = 6/10 = 0.6$, giving

$$
|G|_{r=0.6} = \frac{1}{\sqrt{(1 - 0.36)^2 + (2 \times 0.4 \times 0.6)^2}} = \mathbf{1.250}, \qquad |G|_{r=1} = \frac{1}{2 \times 0.4} = 1.25.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats a linear second-order model with unit DC gain; it does not cover air bubbles or other changes in a real line that alter its damping, nonlinear damping, or higher-order dynamics, and a real measuring line must be tested (for example by a fast flush) to find its natural frequency and damping. The companion reading this week derives $\omega_n$ and $\zeta$ from component values.
