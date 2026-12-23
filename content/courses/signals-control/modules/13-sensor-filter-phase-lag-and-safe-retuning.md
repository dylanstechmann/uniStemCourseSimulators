# When a sensor filter makes a fast loop oscillate: phase lag, crossover and a safe retuning sequence

This lesson works through the course case. A temperature controller tracks its setpoint quickly. A noisy sensor reading then prompts someone to add a low-pass filter to the measurement, and afterwards the loop oscillates. Nothing about the heater or the incubator has changed, and the filter even does what it was meant to do. The cause is in the loop, not the parts: every lag in a feedback path costs phase at the crossover frequency, and the margin that was adequate before is not afterwards. The questions are how to see this from numbers you already have, which changes restore the margin, and in what order to make and test them. The course case has a three-criterion self-assessment checklist; try it first, then compare your answer with the analysis below. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain, with the phase and the crossover frequency, why a measurement filter can turn a well-damped loop into an oscillatory one.
2. Compute the phase margin before and after the filter, the gain that restores a target margin, and the trade-off with noise.
3. Outline a retuning sequence that changes one thing at a time and verifies the measured margin, saturation and disturbance behavior before deployment.

## The synthetic loop

The plant is the synthetic incubator of the earlier lessons (time in minutes): $G(s) = \frac{0.5\,e^{-s}}{10s + 1}$, controlled by a lag-cancellation PI controller ($T_i = \tau = 10\,\mathrm{min}$) with the aggressive speed setting $\lambda = 0.5\,\mathrm{min}$:

$$
\begin{aligned}
K_p &= \frac{10}{0.5 \times (0.5 + 1)} = \frac{40}{3} \approx 13.33\,\mathrm{W}/^\circ\mathrm{C}, \qquad T_i = 10\,\mathrm{min}, \\
L_0(s) &= C(s)\,G(s) = \frac{K_p K}{\tau}\,\frac{e^{-s}}{s} = \frac{2}{3}\,\frac{e^{-s}}{s} = \frac{0.6667\,e^{-s}}{s}, \\
\omega_{\mathrm{gc}} &= \mathbf{0.6667\,\mathrm{rad/min}}, \qquad \mathrm{PM}_0 = 90^\circ - \frac{180^\circ}{\pi}(0.6667 \times 1) = 90^\circ - 38.20^\circ = \mathbf{51.8^\circ}.
\end{aligned}
$$

By the approximation $\zeta \approx \mathrm{PM}/100$, the unfiltered closed loop has $\zeta \approx 0.52$ and an overshoot of about $15\%$: fast and reasonably well damped.

## What the filter does

Because the probe is noisy, a first-order low-pass measurement filter $F(s) = \frac{1}{\tau_f s + 1}$ with $\tau_f = 1\,\mathrm{min}$ is inserted in the feedback path, forming the modified open loop

$$
L_1(s) = L_0(s)\,F(s) = \frac{0.6667\,e^{-s}}{s(\tau_f s + 1)}.
$$

At the original crossover $\omega_{\mathrm{gc},0} = 0.6667\,\mathrm{rad/min}$, the filter alone introduces phase lag $-\arctan(0.6667 \times 1) = \mathbf{-33.69^\circ}$—almost $34^\circ$ of extra lag—while its attenuation $|F(j\omega)| < 1$ pulls the gain crossover down to a new frequency $\omega_{\mathrm{gc},1}$ satisfying $|L_1(j\omega_{\mathrm{gc},1})| = 1$. Squaring both sides yields a quadratic in $\omega_{\mathrm{gc},1}^2$ that solves in closed form for $\tau_f = 1\,\mathrm{min}$:

$$
\begin{aligned}
\frac{2/3}{\omega_{\mathrm{gc},1}\sqrt{1 + \omega_{\mathrm{gc},1}^2}} &= 1 \implies \omega_{\mathrm{gc},1}^4 + \omega_{\mathrm{gc},1}^2 - \frac{4}{9} = 0, \\
\omega_{\mathrm{gc},1}^2 &= \frac{-1 + \sqrt{1 + 16/9}}{2} = \frac{-1 + 5/3}{2} = \frac{1}{3} \implies \omega_{\mathrm{gc},1} = \frac{1}{\sqrt{3}} = \mathbf{0.5774\,\mathrm{rad/min}}.
\end{aligned}
$$

Evaluating total phase, new phase margin, and delay margin at $\omega_{\mathrm{gc},1} = 0.5774\,\mathrm{rad/min}$:

$$
\begin{aligned}
\angle L_1(j\omega_{\mathrm{gc},1}) &= -90^\circ - \frac{180^\circ}{\pi}(0.5774) - \arctan(0.5774) = -90^\circ - 33.08^\circ - 30.00^\circ = -153.08^\circ, \\
\mathrm{PM}_1 &= 180^\circ - 153.08^\circ = \mathbf{26.9^\circ} = 0.4698\,\mathrm{rad}, \\
\mathrm{DM}_1 &= \frac{0.4698\,\mathrm{rad}}{0.5774\,\mathrm{rad/min}} = 0.81\,\mathrm{min}.
\end{aligned}
$$

Thus the **phase margin falls from $51.8^\circ$ to $26.9^\circ$**, and $\zeta \approx \mathrm{PM}_1/100 \approx 0.27$ predicts an overshoot of about $42\%$. The loop is not unstable, yet it rings sharply; if the real plant gain is $30\%$ higher than modeled, the phase margin drops to just $14.2^\circ$.

## The trade-off

The filter is not a mistake; it suppresses high-frequency sensor noise by the amplitude ratio $|F(j\omega_n)| = \frac{1}{\sqrt{1 + (\omega_n\tau_f)^2}}$. Holding $K_p = 13.33\,\mathrm{W}/^\circ\mathrm{C}$ fixed and sweeping $\tau_f$ contrasts stability margin against noise transmission at $\omega_n = 6\,\mathrm{rad/min}$ (period about $1\,\mathrm{min}$):

| $\tau_f$ ($\mathrm{min}$) | $\omega_{\mathrm{gc}}$ ($\mathrm{rad/min}$) | Phase margin | Noise amplitude ratio at $6\,\mathrm{rad/min}$ |
|---|---|---|---|
| 0 | 0.667 | 51.8° | 1.000 |
| 0.25 | 0.658 | 43.0° | 0.555 |
| 0.5 | 0.635 | 36.0° | 0.316 |
| 1 | 0.577 | 26.9° | 0.164 |
| 2 | 0.481 | 18.6° | 0.083 |

A faster filter ($\tau_f = 0.25\,\mathrm{min}$) preserves a $43.0^\circ$ margin but passes $0.555/0.164 \approx 3.4$ times more noise at $6\,\mathrm{rad/min}$ than the $1\,\mathrm{min}$ filter. There is no free choice inside the loop: either the filter is slow and the loop gain must be lowered, or the filter is fast and more noise passes to the actuator. Three in-loop options restore margin—lower $K_p$, shorten $\tau_f$, or add phase lead (derivative action, which re-amplifies the very noise the filter was added to remove). A fourth option moves the filter **outside** the feedback loop: smooth the logged or displayed signal while keeping the faster, lightly filtered measurement inside the controller.

## Lowering the gain

To restore $\mathrm{PM} = 45^\circ$ while keeping $\tau_f = 1\,\mathrm{min}$, first find the crossover frequency where $\angle L_1 = -135^\circ$, then scale $K_p$ so $|L_1(j\omega_{\mathrm{gc}})| = 1$ there:

$$
\begin{aligned}
90^\circ + \frac{180^\circ}{\pi}\,\omega_{\mathrm{gc}} + \arctan(\omega_{\mathrm{gc}}) &= 135^\circ \quad \bigl(\text{i.e., } 90^\circ + 57.30\,\omega_{\mathrm{gc}} + \arctan(\omega_{\mathrm{gc}}) = 135^\circ\bigr) \\
&\implies \omega_{\mathrm{gc}} = \mathbf{0.4026\,\mathrm{rad/min}}, \\
\frac{K_p K}{\tau} &= \omega_{\mathrm{gc}}\sqrt{1 + \omega_{\mathrm{gc}}^2} = 0.4340, \\
K_p &= \frac{0.4340 \times 10}{0.5} = \mathbf{8.68\,\mathrm{W}/^\circ\mathrm{C}}, \qquad \frac{13.33 - 8.68}{13.33} = \mathbf{35\%}\text{ reduction}.
\end{aligned}
$$

The retuned loop is slower ($\omega_{\mathrm{gc}} = 0.40$ instead of $0.67\,\mathrm{rad/min}$) but well damped, and even if the plant gain is $30\%$ higher than modeled, the phase margin remains $34.4^\circ$.

## A safe retuning sequence

1. **Record the baseline.** Before changing anything, log a small setpoint step (about $1\,^\circ\mathrm{C}$, small enough that the heater does not saturate): record the overshoot, the settling time, the heater power and the fraction of time spent at actuator limits.
2. **Predict before acting.** Compute the phase lost to the filter at the present crossover and the new margin. Do not leave the old gain in place with the new filter.
3. **Change one thing at a time.** Lower $K_p$ in stages (here $13.3$, then about $11.0$, then $8.7\,\mathrm{W}/^\circ\mathrm{C}$), repeating the small step test at each stage.
4. **Measure the margins.** Check the phase margin and gain margin with a frequency test (small sinusoids in heater power, as in the Bode lesson) or a relay test, accepting a stage only if $\mathrm{PM} \ge 45^\circ$ and $\mathrm{GM} \ge 2$.
5. **Test saturation and disturbances.** Run a large start-up step with the anti-windup clamp active and check overshoot, then apply a disturbance (open the door, shift room temperature) and verify recovery without oscillation.
6. **Check robustness and log it.** Repeat with the plant gain varied by $\pm 30\%$ if testable, and record the final settings, margins and test results.

## Common mistakes

- Adding a filter to the feedback path and leaving controller gain unchanged.
- Judging a filter solely by the noise it removes rather than the phase lag it introduces at crossover.
- Restoring margin by adding derivative action without checking high-frequency noise amplification.
- Retuning without a baseline measurement, so no change can be attributed cleanly.
- Changing gain and filter time constant in the same step.
- Accepting a tuning from a small-step test alone, without testing saturation and load disturbances.

## Worked example

**Problem.** A synthetic plant has $K = 1.2$, $\tau = 5\,\mathrm{min}$ and $\theta = 2\,\mathrm{min}$, with a PI controller tuned by lag cancellation using $\lambda = 2\,\mathrm{min}$. A measurement filter with $\tau_f = 1.5\,\mathrm{min}$ is added. Find the phase margin before and after the filter, and the gain $K_p$ that restores $\mathrm{PM} = 45^\circ$.

**Step 1: baseline PI loop (before filter).**

$$
\begin{aligned}
K_p &= \frac{5}{1.2 \times (2 + 2)} = 1.0417, \qquad \frac{K_p K}{\tau} = 0.2500\,\mathrm{rad/min}, \\
\omega_{\mathrm{gc},0} &= 0.2500\,\mathrm{rad/min}, \qquad \mathrm{PM}_0 = 90^\circ - \frac{180^\circ}{\pi}(0.2500 \times 2) = 90^\circ - 28.65^\circ = \mathbf{61.4^\circ}.
\end{aligned}
$$

**Step 2: with the $\tau_f = 1.5\,\mathrm{min}$ filter.** Solving $|L_1(j\omega_{\mathrm{gc},1})| = 1$ gives

$$
\begin{aligned}
\frac{0.2500}{\omega_{\mathrm{gc},1}\sqrt{1 + (1.5\,\omega_{\mathrm{gc},1})^2}} &= 1 \implies \omega_{\mathrm{gc},1} = 0.2357\,\mathrm{rad/min}, \\
\mathrm{PM}_1 &= 90^\circ - \frac{180^\circ}{\pi}(0.2357 \times 2) - \arctan(1.5 \times 0.2357) = \mathbf{43.5^\circ},
\end{aligned}
$$

a phase-margin loss of $61.4^\circ - 43.5^\circ = 17.8^\circ$.

**Step 3: restoring $\mathrm{PM} = 45^\circ$.** Finding $\omega_{\mathrm{gc}}$ where $\angle L_1 = -135^\circ$ and solving for $K_p$:

$$
\begin{aligned}
\frac{180^\circ}{\pi}(2\,\omega_{\mathrm{gc}}) + \arctan(1.5\,\omega_{\mathrm{gc}}) &= 45^\circ \implies \omega_{\mathrm{gc}} = 0.2280\,\mathrm{rad/min}, \\
\frac{K_p K}{\tau} &= \omega_{\mathrm{gc}}\sqrt{1 + (1.5\,\omega_{\mathrm{gc}})^2} = 0.2409 \implies K_p = \frac{0.2409 \times 5}{1.2} = \mathbf{1.004},
\end{aligned}
$$

compared with the baseline gain $1.0417$.

## Limits of this lesson

All numbers are synthetic. The lesson treats a lag-plus-delay plant tuned by cancellation and a first-order filter; the rule $\zeta \approx \mathrm{PM}/100$ is an approximation, and the retuning sequence is an outline of how to reason, not a procedure for any real incubator or process, whose limits, alarms and safety interlocks come first.
