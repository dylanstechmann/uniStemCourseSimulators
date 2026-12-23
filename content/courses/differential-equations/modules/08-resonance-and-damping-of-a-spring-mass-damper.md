# Resonance and damping: free decay and forced oscillation of a spring–mass–damper

A great deal of laboratory and biological mechanics reduces to a mass on a spring with some friction: a balance pan, a cantilever probe, a micropipette holder, the chest wall in breathing, a shaker platform for culture flasks. The second-order equation $m x'' + c x' + k x = F(t)$ describes how such a system rings down after a disturbance and how it responds when it is driven periodically. Driving near the natural frequency produces a large response, called resonance, which can be a useful amplifier or a hazard, and the damping decides how large it is. This lesson solves the free and the forced equation, defines the logarithmic decrement and the quality factor, and works the numbers for a synthetic balance pan. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Solve the free second-order equation and compute the natural frequency, damping ratio and damped period.
2. Use the logarithmic decrement to relate decay to damping, and the amplitude of successive oscillations.
3. Compute the steady-state amplitude of the forced oscillation across frequency and evaluate the resonance and its bandwidth.

## The free response

With $x(t)$ measured from static equilibrium, the unforced oscillator satisfies $m x'' + c x' + k x = 0$. Substituting $x(t) = e^{\lambda t}$ yields the characteristic quadratic and its roots:

$$
\begin{aligned}
m\lambda^2 + c\lambda + k &= 0
\implies \lambda = -\frac{c}{2m} \pm \sqrt{\left(\frac{c}{2m}\right)^2 - \frac{k}{m}}, \\
\omega_n = \sqrt{\frac{k}{m}}, \qquad c_c &= 2\sqrt{km}, \qquad \zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{km}}.
\end{aligned}
$$

Here $\omega_n$ is the **natural frequency**, $c_c$ is the critical damping coefficient, and $\zeta$ is the dimensionless **damping ratio**. Dividing by $m$ gives $x'' + 2\zeta\omega_n x' + \omega_n^2 x = 0$, whose roots split into three regimes (writing $j = \sqrt{-1}$):

$$
\lambda = \begin{cases}
-\zeta\omega_n \pm j\omega_d, \quad \omega_d = \omega_n\sqrt{1 - \zeta^2}, & 0 \le \zeta < 1 \quad (\text{underdamped}), \\[4pt]
-\omega_n \quad (\text{double root}), & \zeta = 1 \quad (\text{critically damped}), \\[4pt]
-\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}, & \zeta > 1 \quad (\text{overdamped}).
\end{cases}
$$

In the underdamped case ($\zeta < 1$), combining the complex modes gives a decaying oscillation $x(t) = A\,e^{-\zeta\omega_n t}\cos(\omega_d t - \phi)$. When $\zeta = 1$, the double real root produces the fastest return without oscillation; when $\zeta > 1$, two distinct negative real roots yield a slower nonoscillatory return.

**Synthetic balance pan:** $m = 0.2\,\mathrm{kg}$, $k = 80\,\mathrm{N/m}$, and $c = 1.2\,\mathrm{N\cdot s/m}$. Computing the canonical parameters gives

$$
\begin{aligned}
\omega_n &= \sqrt{\frac{80}{0.2}} = 20\,\mathrm{rad/s} \quad \left(f_n = \frac{\omega_n}{2\pi} \approx 3.18\,\mathrm{Hz}\right), \\
c_c &= 2\sqrt{80 \times 0.2} = 8\,\mathrm{N\cdot s/m}, \qquad \zeta = \frac{1.2}{8} = 0.15, \\
\lambda &= -\zeta\omega_n \pm j\omega_d = -3.0 \pm j\,19.77\,\mathrm{s}^{-1}, \\
\omega_d &= 20\sqrt{1 - 0.15^2} \approx 19.774\,\mathrm{rad/s}, \qquad T_d = \frac{2\pi}{\omega_d} \approx 0.3178\,\mathrm{s}.
\end{aligned}
$$

## The logarithmic decrement

Successive peaks of the free underdamped oscillation occur one damped period $T_d = 2\pi/\omega_d$ apart. Because $\cos(\omega_d t - \phi)$ repeats every $T_d$, the ratio of consecutive peak heights depends only on the exponential envelope and defines the **logarithmic decrement** $\delta$:

$$
\frac{x_n}{x_{n+1}} = \frac{e^{-\zeta\omega_n t_n}}{e^{-\zeta\omega_n(t_n + T_d)}} = e^{\zeta\omega_n T_d} = e^{\delta},
\qquad
\delta = \zeta\omega_n T_d = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}.
$$

Measuring the peak decay of a ringing system therefore determines $\zeta$ directly without knowing $m$ or $k$. Over $N$ full cycles, peak height shrinks by $e^{-N\delta}$. For the synthetic balance pan ($\zeta = 0.15$),

$$
\begin{aligned}
\delta &= \frac{2\pi \times 0.15}{\sqrt{1 - 0.15^2}} \approx 0.9533, \\
\frac{x_3}{x_0} &= e^{-3\delta} \approx 0.0573, \qquad \frac{x_{10}}{x_0} = e^{-10\delta} \approx 7.2 \times 10^{-5} \approx 0.007\%.
\end{aligned}
$$

After three cycles the peak amplitude has fallen to $0.0573$ of its initial value, and after ten cycles it is $0.007\%$ of it. A lightly damped system with $\zeta = 0.01$ would require many more cycles to settle, which is why sensitive probes and balances require added damping or a long settling wait.

## Forced oscillation and resonance

Now drive the system with a sinusoidal force $F(t) = F\cos(\omega t)$. After the free transient dies out (several multiples of $\frac{1}{\zeta\omega_n}$), the steady periodic solution oscillates at the driving frequency $\omega$, $x_p(t) = X\cos(\omega t - \phi)$. Using the frequency ratio $r = \omega/\omega_n$, complex replacement gives both the steady-state amplitude $X$ and phase lag $\phi$:

$$
\begin{aligned}
X(r) &= \frac{F/k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad r = \frac{\omega}{\omega_n}, \\
\phi(r) &= \operatorname{atan2}\bigl(2\zeta r,\, 1 - r^2\bigr).
\end{aligned}
$$

For the synthetic balance pan driven with $F = 0.5\,\mathrm{N}$, the static deflection is $F/k = 0.5/80 = 0.00625\,\mathrm{m} = 6.25\,\mathrm{mm}$. At $r = 1$ ($\omega = \omega_n$), the denominator reduces to $2\zeta$, so the amplitude equals the static deflection multiplied by the **quality factor** $Q = \frac{1}{2\zeta}$:

$$
Q = \frac{1}{2\zeta} = \frac{1}{2 \times 0.15} \approx 3.33,
\qquad
X(1) = \frac{F/k}{2\zeta} = \frac{6.25\,\mathrm{mm}}{0.30} \approx 20.83\,\mathrm{mm}.
$$

Thus at $r = 1$ the resonant amplitude is **20.83 mm**. Minimizing the denominator $D(r) = (1 - r^2)^2 + (2\zeta r)^2$ with respect to $r^2$ gives $\frac{dD}{d(r^2)} = -2(1 - r^2) + 4\zeta^2 = 0$, so a peak at nonzero frequency exists only when $\zeta < \frac{1}{\sqrt{2}} \approx 0.7071$:

$$
\begin{aligned}
r_{\mathrm{peak}} &= \sqrt{1 - 2\zeta^2} = \sqrt{1 - 2(0.15)^2} \approx 0.9772, \\
X_{\max} &= X(r_{\mathrm{peak}}) = \frac{F/k}{2\zeta\sqrt{1 - \zeta^2}} \approx 21.07\,\mathrm{mm}.
\end{aligned}
$$

For $\zeta \ge 1/\sqrt{2}$, the amplitude decreases monotonically from its static value $F/k$ as frequency increases. Below resonance, at half the natural frequency ($r = 0.5$), the response is only

$$
X(0.5) = \frac{6.25\,\mathrm{mm}}{\sqrt{(1 - 0.25)^2 + (2 \times 0.15 \times 0.5)^2}} = \frac{6.25\,\mathrm{mm}}{\sqrt{0.585}} \approx 8.17\,\mathrm{mm},
$$

and well above resonance ($r \gg 1$) the amplitude falls as $r^{-2}$ toward zero. For light damping, the **half-power bandwidth** $\Delta\omega$ (the frequency span over which $X \ge X_{\max}/\sqrt{2}$, i.e., half the peak squared amplitude) is approximated by

$$
\Delta\omega \approx 2\zeta\omega_n = \frac{\omega_n}{Q} = 2 \times 0.15 \times 20 = 6.0\,\mathrm{rad/s}.
$$

A narrower bandwidth corresponds to a higher $Q$ and sharper frequency selectivity.

The phase lag $\phi(r)$ increases smoothly from near $0^\circ$ at low frequency ($r \ll 1$), passes strictly through $90^\circ$ at the undamped natural frequency $r = 1$ ($\omega = \omega_n$, rather than at the slightly lower amplitude peak $r_{\mathrm{peak}}$), and approaches $180^\circ$ at high frequency ($r \gg 1$). At high frequency, the displacement caused by a fixed direct force becomes small. Vibration isolation also uses a soft support with $\omega_n$ well below the disturbance frequency, though motion imposed through the base of a mount obeys a different transfer function from the direct-force model derived here.

## Common mistakes

- Using the damped frequency $\omega_d$ where $\omega_n$ belongs in the amplitude formula.
- Confusing the damping coefficient $c$ with the dimensionless damping ratio $\zeta$.
- Computing the log decrement from the ratio of peak heights over several cycles without dividing by the number of cycles.
- Treating the peak of the forced response as the natural frequency (it sits at $\sqrt{1 - 2\zeta^2}\,\omega_n$, which is lower).
- Applying the steady-state amplitude before the free transient has died out.
- Mixing units: millimetres and metres in $F/k$.

## Worked example

**Problem.** A synthetic mount has $m = 0.05\,\mathrm{kg}$, $k = 20\,\mathrm{N/m}$, and $c = 0.4\,\mathrm{N\cdot s/m}$, and a sinusoidal force of amplitude $F = 0.2\,\mathrm{N}$ is applied. Find $\omega_n$, $\zeta$, $\omega_d$, the logarithmic decrement $\delta$, the amplitude at resonance ($r = 1$), and $Q$.

**Step 1: frequencies.**

$$
\begin{aligned}
\omega_n &= \sqrt{\frac{20}{0.05}} = 20\,\mathrm{rad/s}, \\
\zeta &= \frac{0.4}{2\sqrt{20 \times 0.05}} = \frac{0.4}{2} = 0.2, \\
\omega_d &= 20\sqrt{1 - 0.2^2} = 20\sqrt{0.96} \approx 19.596\,\mathrm{rad/s}.
\end{aligned}
$$

**Step 2: decay.**

$$
\delta = \frac{2\pi \times 0.2}{\sqrt{1 - 0.2^2}} = \frac{0.4\pi}{\sqrt{0.96}} \approx 1.2825.
$$

**Step 3: resonance.** The static deflection is $F/k = 0.2/20 = 0.010\,\mathrm{m} = 10.0\,\mathrm{mm}$. At $r = 1$,

$$
X(1) = \frac{10.0\,\mathrm{mm}}{2 \times 0.2} = 25.0\,\mathrm{mm},
\qquad
Q = \frac{1}{2 \times 0.2} = 2.5.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats a single linear mass with viscous damping and a sinusoidal force; real structures have several modes, friction that is not viscous and forces that are not sinusoidal, and the amplitude formulas hold only in steady state.
