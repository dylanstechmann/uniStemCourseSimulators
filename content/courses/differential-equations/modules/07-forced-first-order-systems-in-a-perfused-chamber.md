# Forced first-order systems: steps, ramps, periodic inputs and decaying inputs in a perfused chamber

A well-mixed chamber that is perfused with medium is a first-order system driven by whatever concentration is in the feed. In the earlier lesson the feed was constant, and the chamber relaxed to it with a time constant. Real feeds change: a new medium is switched in (a step), a nutrient is ramped up, the supply varies with a pump or a daily cycle (a sinusoid), or a bolus of drug is washed through (a pulse or a decay). The same linear equation covers all of these, and the answers come in a handful of closed forms that tell you how much of a feed change the culture actually sees, how late it sees it and how long it lasts. This lesson derives them by the integrating factor, checks the limiting cases and uses linearity to build a pulse from steps. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write the chamber equation for a time-varying feed and solve it by an integrating factor.
2. Compute the response to a step, a ramp, a sinusoid and a decaying input, including the lag and attenuation.
3. Use linearity to build the response to a pulse and to interpret how long a feed change takes to reach the culture.
4. Resolve a simple periodic feed into Fourier harmonics and combine their first-order steady-state responses.

## The equation and the integrating factor

For a well-mixed chamber of volume $V$ perfused at flow rate $Q$ with time-varying feed concentration $c(t)$ and no internal reaction, solute balance $V\frac{dC}{dt} = Q\bigl(c(t) - C(t)\bigr)$ rearranges into the canonical first-order forced form

$$
\tau \frac{dC}{dt} + C = c(t), \qquad \tau = \frac{V}{Q}.
$$

**Synthetic chamber:** $V = 20\,\mathrm{mL}$ and $Q = 0.5\,\mathrm{mL/min}$, so the residence time constant is $\tau = \frac{20}{0.5} = 40\,\mathrm{min}$. Dividing by $\tau$ and multiplying by the integrating factor $\mu(t) = e^{t/\tau}$ turns the left-hand side into an exact derivative:

$$
\begin{aligned}
\frac{d}{dt}\!\left(e^{t/\tau} C(t)\right) &= \frac{1}{\tau}\,e^{t/\tau} c(t), \\
C(t) &= e^{-t/\tau}\left[C(0) + \frac{1}{\tau}\int_0^t e^{s/\tau} c(s)\,ds\right].
\end{aligned}
$$

Every response derived below evaluates this exact Duhamel integral for a specific feed schedule $c(s)$, starting from $C(0) = 0$ unless stated otherwise.

## A step

For a step input $c(t) = c_0$ switched on at $t = 0$ with $C(0) = 0$,

$$
\begin{aligned}
C(t) &= \frac{c_0}{\tau}\,e^{-t/\tau}\int_0^t e^{s/\tau}\,ds
= \frac{c_0}{\tau}\,e^{-t/\tau}\cdot\tau\bigl(e^{t/\tau} - 1\bigr)
= c_0\bigl(1 - e^{-t/\tau}\bigr).
\end{aligned}
$$

For our synthetic chamber ($\tau = 40\,\mathrm{min}$), after $60\,\mathrm{min}$ the chamber has reached a fraction $1 - e^{-60/40} = 1 - e^{-1.5} \approx 0.7769$ of the new concentration, and solving $1 - e^{-t_{95}/\tau} = 0.95$ gives the $95\%$ transition time:

$$
\frac{C(60)}{c_0} = 1 - e^{-60/40} \approx 0.7769,
\qquad
t_{95} = -\tau\ln(0.05) = 40\ln 20 \approx 119.8\,\mathrm{min},
$$

roughly three time constants. A culture therefore experiences a medium switch only gradually; two hours after switching feeds it has completed only $95\%$ of the change.

## A ramp

For a linearly rising feed $c(t) = a t$ ($t \ge 0$), integrating by parts with $u = s$ and $dv = \frac{1}{\tau}e^{s/\tau}\,ds$ yields

$$
\begin{aligned}
C(t) &= a\,e^{-t/\tau}\left(\left[s\,e^{s/\tau}\right]_0^t - \int_0^t e^{s/\tau}\,ds\right) \\
&= a\,e^{-t/\tau}\bigl(t e^{t/\tau} - \tau e^{t/\tau} + \tau\bigr)
= a\bigl(t - \tau + \tau e^{-t/\tau}\bigr).
\end{aligned}
$$

Once the transient $\tau e^{-t/\tau}$ decays, $C(t) \approx a(t - \tau)$: the chamber tracks the ramp with the exact same slope $a$ but trails behind it by a constant time lag $\tau$, corresponding to a constant concentration offset $a\tau$. For a feed rising at $a = 0.02\,\mathrm{mM/min}$, the steady concentration offset is

$$
c(t) - C(t) \longrightarrow a\tau = 0.02 \times 40 = 0.8\,\mathrm{mM},
$$

so the culture experiences the nutrient ramp $40\,\mathrm{min}$ late.

## A sinusoid

For a sinusoidal feed $c(t) = A\sin(\omega t)$, writing $\sin(\omega t) = \operatorname{Im}\bigl(e^{i\omega t}\bigr)$ and solving the complexified ODE $\tau\dot{Z} + Z = A e^{i\omega t}$ with steady-state trial $Z_p(t) = \frac{A}{1 + i\omega\tau}\,e^{i\omega t}$ gives

$$
\begin{aligned}
\frac{1}{1 + i\omega\tau} &= \frac{1 - i\omega\tau}{1 + (\omega\tau)^2}
= \frac{e^{-i\phi}}{\sqrt{1 + (\omega\tau)^2}},
\qquad
\phi = \arctan(\omega\tau), \\
C_{\mathrm{ss}}(t) &= \operatorname{Im}\!\left(\frac{A\,e^{i(\omega t - \phi)}}{\sqrt{1 + (\omega\tau)^2}}\right)
= \frac{A}{\sqrt{1 + (\omega\tau)^2}}\sin(\omega t - \phi).
\end{aligned}
$$

After the transient $e^{-t/\tau}$ dies out, the chamber acts as a first-order low-pass filter that attenuates the oscillation by $\frac{1}{\sqrt{1 + (\omega\tau)^2}}$ and delays it by phase angle $\phi = \arctan(\omega\tau)$, or time lag $\Delta t = \phi/\omega$. For a feed cycling with period $T = 120\,\mathrm{min}$ and $\tau = 40\,\mathrm{min}$,

$$
\begin{aligned}
\omega &= \frac{2\pi}{120} \approx 0.05236\,\mathrm{rad/min}, \qquad \omega\tau = \frac{2\pi}{3} \approx 2.094, \\
\frac{1}{\sqrt{1 + (\omega\tau)^2}} &\approx 0.4309, \\
\phi &= \arctan(2.094) \approx 64.5^\circ \approx 1.125\,\mathrm{rad}, \qquad \frac{\phi}{\omega} \approx 21.5\,\mathrm{min}.
\end{aligned}
$$

Fast fluctuations are filtered out far more strongly than slow ones: a rapid cycle with period $T = 10\,\mathrm{min}$ has $\omega\tau = \frac{2\pi}{10}(40) = 8\pi \approx 25.13$, so its amplitude is attenuated to

$$
\frac{1}{\sqrt{1 + (8\pi)^2}} \approx 0.040
$$

of the feed amplitude.

## A periodic input with more than one frequency

A single sinusoid contains one frequency. A periodic waveform with sharper transitions can be expanded into a sum of **Fourier harmonics**, allowing the same first-order transfer response to treat multiple frequencies simultaneously by superposition. For an idealized zero-mean square-wave feed alternating between $+A$ and $-A$ with period $T$ and fundamental angular frequency $\omega = 2\pi/T$, the Fourier sine series is

$$
c(t) = \frac{4A}{\pi}\sum_{\substack{n = 1 \\ n\text{ odd}}}^{\infty} \frac{\sin(n\omega t)}{n}
= \frac{4A}{\pi}\left[\sin(\omega t) + \frac{\sin(3\omega t)}{3} + \frac{\sin(5\omega t)}{5} + \cdots\right].
$$

Because $\tau\frac{dC}{dt} + C = c(t)$ is linear, in periodic steady state each odd harmonic $n$ passes through the chamber at its own angular frequency $n\omega$, with input amplitude $\frac{4A}{n\pi}$, output amplitude $\frac{4A}{n\pi\sqrt{1 + (n\omega\tau)^2}}$, and phase lag $\phi_n = \arctan(n\omega\tau)$:

$$
C_{\mathrm{ss}}(t) = \sum_{\substack{n = 1 \\ n\text{ odd}}}^{\infty} \frac{4A}{n\pi\sqrt{1 + (n\omega\tau)^2}}\sin\bigl(n\omega t - \phi_n\bigr),
\qquad
\phi_n = \arctan(n\omega\tau).
$$

Adding the filtered output harmonics approximates the periodic chamber response. Never apply the fundamental frequency's gain or phase lag to every harmonic: evaluate the third harmonic at $3\omega$, the fifth at $5\omega$, and so forth.

**Synthetic example.** Take $A = 1\,\mathrm{mM}$, $T = 120\,\mathrm{min}$, and $\tau = 40\,\mathrm{min}$, so $\omega\tau = \frac{2\pi}{3} \approx 2.094$:

$$
\begin{aligned}
n = 1: &\quad c_1 = \frac{4}{\pi} \approx 1.273\,\mathrm{mM}, \qquad C_1 = \frac{4/\pi}{\sqrt{1 + (2\pi/3)^2}} \approx 0.5486 \approx 0.549\,\mathrm{mM}, \qquad \phi_1 \approx 64.5^\circ, \\
n = 3: &\quad c_3 = \frac{4}{3\pi} \approx 0.4244 \approx 0.424\,\mathrm{mM}, \qquad C_3 = \frac{4/(3\pi)}{\sqrt{1 + (2\pi)^2}} \approx 0.0667\,\mathrm{mM}.
\end{aligned}
$$

Higher harmonics decay both from the $1/n$ Fourier input factor and from the extra $1/\sqrt{1 + (n\omega\tau)^2}$ chamber filtering, so they contribute progressively less. Even though the ideal square wave jumps discontinuously, the chamber concentration $C(t)$ remains continuous. At each jump discontinuity, the input Fourier series converges to the midpoint of the two one-sided limits, and finite partial sums display oscillatory overshoot (Gibbs phenomenon) near the jump.

## A decaying input and a pulse

When the feed concentration decays exponentially as $c(t) = c_0 e^{-t/T}$ (for example, an upstream bolus clearing with time constant $T \neq \tau$) and $C(0) = 0$, the integrating-factor integral yields a difference of two exponentials:

$$
\begin{aligned}
C(t) &= \frac{c_0}{\tau}\,e^{-t/\tau}\int_0^t e^{s(1/\tau - 1/T)}\,ds
= \frac{c_0 T}{T - \tau}\bigl(e^{-t/T} - e^{-t/\tau}\bigr).
\end{aligned}
$$

Setting $\frac{dC}{dt} = 0$ gives $\frac{1}{T}e^{-t_{\mathrm{peak}}/T} = \frac{1}{\tau}e^{-t_{\mathrm{peak}}/\tau}$, locating the unique peak time and height:

$$
t_{\mathrm{peak}} = \frac{\ln(T/\tau)}{\frac{1}{\tau} - \frac{1}{T}}.
$$

With $T = 100\,\mathrm{min}$ and $\tau = 40\,\mathrm{min}$,

$$
t_{\mathrm{peak}} = \frac{\ln(100/40)}{\frac{1}{40} - \frac{1}{100}} \approx 61.1\,\mathrm{min},
\qquad
C(t_{\mathrm{peak}}) = \frac{100}{60}\bigl(e^{-61.1/100} - e^{-61.1/40}\bigr)\,c_0 \approx 0.5429\,c_0.
$$

The chamber concentration rises to $0.5429\,c_0$ at $61.1\,\mathrm{min}$ and then falls: it never reaches the initial feed peak $c_0$ because the feed has already dropped before the chamber finishes filling.

Linearity and time invariance directly construct finite pulses from steps. A rectangular pulse of height $c_0$ lasting from $t = 0$ to $t = t_p = 30\,\mathrm{min}$ equals a step at $t = 0$ minus an identical step delayed to $t = 30\,\mathrm{min}$, $c(t) = c_0\bigl[H(t) - H(t - 30)\bigr]$:

$$
C(t) = \begin{cases}
c_0\bigl(1 - e^{-t/\tau}\bigr), & 0 \le t \le 30\,\mathrm{min}, \\[6pt]
c_0\bigl[\bigl(1 - e^{-t/\tau}\bigr) - \bigl(1 - e^{-(t - 30)/\tau}\bigr)\bigr]
= c_0\bigl(e^{-(t - 30)/\tau} - e^{-t/\tau}\bigr), & t > 30\,\mathrm{min}.
\end{cases}
$$

Evaluating at $t = 30\,\mathrm{min}$ (end of the pulse) and $t = 60\,\mathrm{min}$ (after $30\,\mathrm{min}$ of washout) gives

$$
\begin{aligned}
C(30) &= c_0\bigl(1 - e^{-30/40}\bigr) = c_0\bigl(1 - e^{-0.75}\bigr) \approx 0.5276\,c_0, \\
C(60) &= c_0\bigl(e^{-0.75} - e^{-1.5}\bigr) \approx 0.2492\,c_0.
\end{aligned}
$$

## Common mistakes

- Using $V/Q$ with $V$ in millilitres and $Q$ in microlitres per minute, which gives a time constant that is wrong by a factor of $1000$.
- Expecting the culture concentration to equal the feed concentration immediately.
- Applying the sinusoidal steady-state formulas before the transient has decayed (about $3\tau$).
- Forgetting that a ramp is followed with a constant lag $a\tau$, not with a constant ratio.
- Adding the responses of nonlinear terms by superposition; it holds only for linear equations.
- Applying the fundamental-frequency response to every Fourier harmonic instead of evaluating each at its own frequency.
- Reading the peak of the decaying-input response as the feed concentration.

## Worked example

**Problem.** A synthetic chamber has $V = 15\,\mathrm{mL}$ and $Q = 0.4\,\mathrm{mL/min}$. Find $\tau$, the fraction reached $50\,\mathrm{min}$ after a step, and the amplitude ratio, phase lag and time lag for a feed cycle with a period of $90\,\mathrm{min}$.

**Step 1: time constant.**

$$
\tau = \frac{V}{Q} = \frac{15}{0.4} = 37.5\,\mathrm{min}.
$$

**Step 2: step.**

$$
\frac{C(50)}{c_0} = 1 - e^{-50/37.5} \approx 0.7364.
$$

**Step 3: sinusoid.**

$$
\begin{aligned}
\omega &= \frac{2\pi}{90} \approx 0.06981\,\mathrm{rad/min}, \qquad \omega\tau = 0.06981 \times 37.5 \approx 2.618, \\
\frac{1}{\sqrt{1 + (\omega\tau)^2}} &= \frac{1}{\sqrt{1 + 6.854}} \approx 0.3568.
\end{aligned}
$$

**Step 4: lag.**

$$
\phi = \arctan(2.618) \approx 69.1^\circ \approx 1.206\,\mathrm{rad},
\qquad
\Delta t = \frac{\phi}{\omega} \approx 17.3\,\mathrm{min}.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats a perfectly mixed chamber with constant volume and flow and a linear first-order equation. The Fourier example assumes an ideal periodic square input and a stable linear model; finite harmonic sums approximate the input near its jumps. Real chambers have mixing delays, dead volumes and consumption of the substance, and the amplitude and lag formulas hold only after the transient has decayed.
