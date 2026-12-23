# Stability margins: gain margin, phase margin and how much delay a loop can take

Feedback makes a system faster and less sensitive to its own gain, and the same feedback can make it oscillate. A loop is unstable when a signal, after traveling around the loop with its gain, lags and delays, returns reinforcing itself instead of opposing the error—i.e., when the open-loop frequency response reaches $-1$ (magnitude $1$ and phase $-180^\circ$). The Bode plot of the open loop shows how close that is. Two numbers, the **gain margin** and the **phase margin**, quantify how much extra gain or extra phase lag the loop can tolerate before oscillating steadily, and they predict how much ringing the closed loop has long before it reaches that limit. This lesson defines them, computes them for the incubator-like plant of the previous lesson and uses them to choose a gain. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Find the gain crossover and phase crossover frequencies of a loop with a lag and a delay.
2. Compute the phase margin, gain margin and delay margin, and the largest gain that keeps the loop stable.
3. Choose a controller gain for a target phase margin and relate the margin to the ringing of the closed loop.

## The open loop and the two crossovers

With controller $C(s)$ and plant $G(s)$ in series and unity negative feedback, the **open-loop transfer function** is $L(s) = C(s)G(s)$. By the Nyquist criterion, for an open-loop stable plant with a single monotone magnitude and phase crossing, closed-loop stability reduces to two checks on the Bode plot of $L(j\omega)$:

$$
\begin{aligned}
\text{Gain crossover } \omega_{\mathrm{gc}}: &\quad |L(j\omega_{\mathrm{gc}})| = 1 \; (0\,\mathrm{dB}), \qquad \mathrm{PM} = 180^\circ + \angle L(j\omega_{\mathrm{gc}}), \\
\text{Phase crossover } \omega_{\mathrm{pc}}: &\quad \angle L(j\omega_{\mathrm{pc}}) = -180^\circ, \qquad \mathrm{GM} = \frac{1}{|L(j\omega_{\mathrm{pc}})|}, \quad \mathrm{GM}_{\mathrm{dB}} = -20\log_{10}|L(j\omega_{\mathrm{pc}})|, \\
\text{Delay margin } \mathrm{DM}: &\quad \mathrm{DM} = \frac{\mathrm{PM}\,(\mathrm{rad})}{\omega_{\mathrm{gc}}}.
\end{aligned}
$$

- The **phase margin** $\mathrm{PM}$ measures how many degrees of additional phase lag at $\omega_{\mathrm{gc}}$ would bring $\angle L$ to $-180^\circ$.
- The **gain margin** $\mathrm{GM}$ is the scalar factor by which loop gain can multiply before $|L(j\omega_{\mathrm{pc}})|$ reaches $1$.
- The **delay margin** $\mathrm{DM}$ converts phase margin into the spare pure time delay that would drive the loop to oscillation.

A single-crossover open-loop stable system with $\mathrm{PM} > 0^\circ$ and $\mathrm{GM} > 1$ ($> 0\,\mathrm{dB}$) is closed-loop stable. Common design targets are $\mathrm{PM} \ge 45^\circ$ and $\mathrm{GM} \ge 2$ ($6\,\mathrm{dB}$), leaving room for the physical plant to differ from the nominal model.

## The incubator loop with proportional control

**Synthetic plant (time in minutes):** $G(s) = \frac{0.5\,e^{-s}}{10s + 1}$, controlled by proportional gain $K_p$ (in $\mathrm{W}/^\circ\mathrm{C}$), so $L(s) = K_p G(s)$. For $K_p = 20\,\mathrm{W}/^\circ\mathrm{C}$, the DC loop gain is $K_p K = 20 \times 0.5 = 10$.

**Gain crossover and phase margin.** Setting $|L(j\omega_{\mathrm{gc}})| = 1$ solves directly for $\omega_{\mathrm{gc}}$:

$$
\begin{aligned}
\frac{10}{\sqrt{1 + 100\omega_{\mathrm{gc}}^2}} &= 1 \implies 1 + 100\omega_{\mathrm{gc}}^2 = 100 \implies \omega_{\mathrm{gc}} = \frac{\sqrt{99}}{10} = \mathbf{0.995\,\mathrm{rad/min}}, \\
\angle L(j\omega_{\mathrm{gc}}) &= -\arctan(9.95) - 0.995\,\mathrm{rad} = -84.26^\circ - 57.01^\circ = -141.27^\circ, \\
\mathrm{PM} &= 180^\circ - 141.27^\circ = \mathbf{38.7^\circ} = 0.6760\,\mathrm{rad}.
\end{aligned}
$$

**Phase crossover and gain margin.** Setting $\angle L(j\omega_{\mathrm{pc}}) = -\pi$ gives a transcendental equation solved numerically for $\omega_{\mathrm{pc}}$:

$$
\begin{aligned}
\arctan(10\omega_{\mathrm{pc}}) + \omega_{\mathrm{pc}} &= \pi \implies \omega_{\mathrm{pc}} = \mathbf{1.632\,\mathrm{rad/min}}, \\
|L(j\omega_{\mathrm{pc}})| &= \frac{10}{\sqrt{1 + (10 \times 1.632)^2}} = \frac{10}{\sqrt{1 + 266.3}} = 0.6116, \\
\mathrm{GM} &= \frac{1}{0.6116} = \mathbf{1.635} \quad (4.27\,\mathrm{dB}), \\
K_u &= K_p \times \mathrm{GM} = 20 \times 1.635 = \mathbf{32.7\,\mathrm{W}/^\circ\mathrm{C}}, \qquad P_u = \frac{2\pi}{1.632} = 3.85\,\mathrm{min}.
\end{aligned}
$$

Thus the proportional gain can rise to the ultimate gain $K_u = 32.7\,\mathrm{W}/^\circ\mathrm{C}$ before the loop enters sustained oscillation with period $3.85\,\mathrm{min}$.

**Delay margin.** Converting the phase margin into spare time delay:

$$
\mathrm{DM} = \frac{\mathrm{PM}\,(\mathrm{rad})}{\omega_{\mathrm{gc}}} = \frac{0.6760\,\mathrm{rad}}{0.995\,\mathrm{rad/min}} = \mathbf{0.679\,\mathrm{min}}.
$$

If the plant delay (from a slower probe or longer air path) grew from $1\,\mathrm{min}$ by an additional $0.679\,\mathrm{min}$, the loop would reach the edge of instability.

## Margins and ringing

As $K_p$ rises, the gain crossover moves to higher frequency where the pure delay extracts more phase lag $-\omega\theta$, shrinking the phase margin:

| $K_p$ ($\mathrm{W}/^\circ\mathrm{C}$) | DC loop gain | $\omega_{\mathrm{gc}}$ ($\mathrm{rad/min}$) | Phase margin |
|---|---|---|---|
| 10 | 5 | 0.490 | 73.5° |
| 20 | 10 | 0.995 | 38.7° |
| 30 | 15 | 1.497 | 8.1° |

For closed loops dominated by a single underdamped complex pole pair, a standard approximation links damping ratio and phase margin (with $\mathrm{PM}$ in degrees up to about $60^\circ$):

$$
\zeta \approx \frac{\mathrm{PM}}{100}.
$$

For $\mathrm{PM} = 38.7^\circ$ this predicts $\zeta \approx 0.39$ and a step overshoot of about $27\%$, so the closed loop rings noticeably. At $K_p = 30\,\mathrm{W}/^\circ\mathrm{C}$, the phase margin drops to $8.1^\circ$ and the response is nearly a sustained oscillation.

To design directly for $\mathrm{PM} = 45^\circ$, first locate the frequency where $\angle L = -135^\circ = -3\pi/4$, then choose $K_p$ so $|L(j\omega_{\mathrm{gc}})| = 1$ there:

$$
\begin{aligned}
\arctan(10\omega_{\mathrm{gc}}) + \omega_{\mathrm{gc}} &= \frac{3\pi}{4} \implies \omega_{\mathrm{gc}} = 0.896\,\mathrm{rad/min}, \\
K_p K &= \sqrt{1 + 100 \times 0.896^2} = 9.02 \implies K_p = \frac{9.02}{0.5} = \mathbf{18.04\,\mathrm{W}/^\circ\mathrm{C}}.
\end{aligned}
$$

Lowering $K_p$ only slightly below $20\,\mathrm{W}/^\circ\mathrm{C}$ (to $18.04\,\mathrm{W}/^\circ\mathrm{C}$) buys $6.3^\circ$ of extra phase margin.

## Why the margins are needed

A model is never exact. Plant gain drifts with operating temperature and airflow, transport delay shifts with probe placement, and actuators saturate. A gain margin of $1.64$ means a plant with $63\%$ higher gain than modeled would already oscillate; a phase margin of $39^\circ$ means $0.68\,\mathrm{min}$ of unmodeled lag would do the same. A loop tuned near the stability boundary leaves no allowance for either uncertainty.

## Common mistakes

- Computing phase margin at the phase crossover $\omega_{\mathrm{pc}}$ instead of the gain crossover $\omega_{\mathrm{gc}}$.
- Mixing degrees and radians when adding delay phase $\omega\theta$ to lag phase $\arctan(\omega\tau)$.
- Reading a gain margin of $1.2$ as comfortable simply because it exceeds $1$.
- Taking phase margin at face value for a loop whose magnitude crosses unity multiple times.
- Applying $\zeta \approx \mathrm{PM}/100$ to a loop whose phase falls steeply near crossover (such as a long delay).
- Forgetting that delay margin carries the same time unit as $1/\omega$.

## Worked example

**Problem.** A synthetic plant is $G(s) = \frac{1.2\,e^{-2s}}{5s + 1}$ with time in minutes and $K_p = 2$. Find the gain and phase crossover frequencies, the phase margin, the gain margin and the delay margin.

**Step 1: gain crossover.** The DC loop gain is $K_p K = 2 \times 1.2 = 2.4$, so setting $|L(j\omega_{\mathrm{gc}})| = 1$ gives

$$
\frac{2.4}{\sqrt{1 + 25\omega_{\mathrm{gc}}^2}} = 1 \implies \omega_{\mathrm{gc}} = \frac{\sqrt{2.4^2 - 1}}{5} = 0.4363\,\mathrm{rad/min}.
$$

**Step 2: phase margin.** Evaluating $\angle L(j\omega_{\mathrm{gc}})$ with $\omega_{\mathrm{gc}}\tau = 2.182$ and $\omega_{\mathrm{gc}}\theta = 0.8727\,\mathrm{rad}$:

$$
\begin{aligned}
\angle L(j\omega_{\mathrm{gc}}) &= -\arctan(2.182) - 0.8727\,\mathrm{rad} = -65.38^\circ - 50.00^\circ = -115.38^\circ, \\
\mathrm{PM} &= 180^\circ - 115.38^\circ = \mathbf{64.6^\circ} = 1.1279\,\mathrm{rad}.
\end{aligned}
$$

**Step 3: phase crossover and gain margin.** Solving $\arctan(5\omega_{\mathrm{pc}}) + 2\omega_{\mathrm{pc}} = \pi$ gives

$$
\omega_{\mathrm{pc}} = 0.8953\,\mathrm{rad/min}, \qquad |L(j\omega_{\mathrm{pc}})| = \frac{2.4}{\sqrt{1 + (5 \times 0.8953)^2}} = 0.5232, \qquad \mathrm{GM} = \frac{1}{0.5232} = \mathbf{1.911} \quad (5.63\,\mathrm{dB}).
$$

**Step 4: delay margin.**

$$
\mathrm{DM} = \frac{1.1279\,\mathrm{rad}}{0.4363\,\mathrm{rad/min}} = \mathbf{2.585\,\mathrm{min}},
$$

compared with the existing plant delay of $2\,\mathrm{min}$.

## Limits of this lesson

All numbers are synthetic. The lesson treats a stable plant with a single lag and delay and a proportional controller, for which the two margins settle stability; plants with unstable poles, several crossovers or a changing delay need the full Nyquist criterion, and the rule $\zeta \approx \mathrm{PM}/100$ is an approximation.
