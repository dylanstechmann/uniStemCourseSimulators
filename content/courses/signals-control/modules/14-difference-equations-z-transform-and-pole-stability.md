# Difference equations, the Z-transform, and discrete pole stability

A sampled controller and plant evolve one step at a time. A difference equation describes that update directly; its impulse response shows what the system does to a one-sample input; and the Z-transform turns repeated updates into an algebraic transfer function. For a minimal causal finite-order linear time-invariant (LTI) realization, the transfer poles represent its natural modes. A nonminimal state model can contain modes omitted from its reduced transfer. This lesson develops the connection for a first-order model, then uses it to analyze a simple feedback loop. All numerical values are synthetic.

## Start with the recurrence

Let input $x[k]$ and output $y[k]$ be related by the first-order causal difference equation

$$
y[k] = a\,y[k - 1] + b\,x[k], \qquad k \ge 0, \qquad y[-1] = 0,
$$

starting from rest ($y[-1] = 0$). The coefficient $a$ weights the stored previous output, while $b$ weights the current input. Both are dimensionless if input and output share units; otherwise $b$ carries output-per-input units. The index $k$ counts samples and $T$ is the elapsed time per sample ($t_k = kT$).

For $a = 0.8$, $b = 0.2$, and a unit-step input $x[k] = 1$ ($k \ge 0$), iterating the recurrence sample by sample avoids guessing the final value:

| Sample | Calculation | Output |
| --- | --- | ---: |
| $k=0$ | $0.8(0)+0.2(1)$ | 0.2000 |
| $k=1$ | $0.8(0.2000)+0.2(1)$ | 0.3600 |
| $k=2$ | $0.8(0.3600)+0.2(1)$ | 0.4880 |
| $k=3$ | $0.8(0.4880)+0.2(1)$ | 0.5904 |

Unrolling the recurrence from $y[-1] = 0$ sums a finite geometric series whenever $a \ne 1$, converging to the fixed-point balance $y_{\mathrm{ss}} = a y_{\mathrm{ss}} + b \implies y_{\mathrm{ss}} = \frac{b}{1 - a}$ when $|a| < 1$:

$$
\begin{aligned}
y[k] &= b\sum_{j=0}^{k} a^j = \frac{b}{1 - a}\left(1 - a^{k+1}\right) \qquad (|a| < 1), \\
y[9] &= \frac{0.2}{1 - 0.8}\left(1 - 0.8^{10}\right) = 1 - 0.8^{10} = 0.8926.
\end{aligned}
$$

A pole $a$ close to $1$ therefore decays slowly in sample time. If $a$ is negative with $|a| < 1$, successive powers $a^{k+1}$ alternate sign as the transient decays.

## The impulse response and transfer function

Apply a unit impulse $\delta[k]$ ($x[0] = 1$ and $x[k] = 0$ for $k \ge 1$) from rest. Then $y[0] = b$, $y[1] = ab$, and each subsequent sample multiplies by $a$:

$$
\begin{aligned}
h[k] &= b\,a^k \qquad (k \ge 0), \\
\sum_{k=0}^{\infty} h[k] &= b\sum_{k=0}^{\infty} a^k = \frac{b}{1 - a} \qquad (|a| < 1).
\end{aligned}
$$

For $a = 0.8$ and $b = 0.2$, the impulse response begins $0.2, 0.16, 0.128, 0.1024, \ldots$, and its infinite sum equals $b/(1 - a) = 1$, matching the steady unit-step gain.

Define the unilateral (one-sided) **Z-transform** $X(z) = \sum_{k=0}^{\infty} x[k]\,z^{-k}$. Using the right-shift identity $\mathcal{Z}\{y[k - 1]\} = z^{-1}Y(z) + y[-1]$ separates the zero-input initial-condition term from the zero-state transfer function:

$$
\begin{aligned}
Y(z) &= a\bigl(z^{-1}Y(z) + y[-1]\bigr) + b\,X(z) \implies Y(z) = \frac{a\,y[-1]}{1 - az^{-1}} + \frac{b}{1 - az^{-1}}\,X(z), \\
H(z) &= \left.\frac{Y(z)}{X(z)}\right|_{y[-1]=0} = \frac{b}{1 - a z^{-1}} = \frac{b z}{z - a}, \qquad \mathrm{ROC}:\; |z| > |a|.
\end{aligned}
$$

Under zero initial conditions ($y[-1] = 0$), the transfer function $H(z)$ has a single pole at $z = a$ and causal region of convergence $|z| > |a|$. The recurrence, impulse response $h[k]$, and transfer function $H(z)$ are three equivalent descriptions of the same LTI system; nonzero $y[-1]$ adds a zero-input term without moving the pole $z = a$.

## Read stability from the pole

With zero input ($x[k] = 0$ for $k \ge 0$), the homogeneous recurrence $y[k] = a\,y[k - 1]$ yields the geometric free response

$$
y[k] = a^{k+1}\,y[-1] \implies \lim_{k \to \infty} |y[k]| = \begin{cases}
0, & |a| < 1 \text{ (asymptotically stable)}, \\
|y[-1]|, & |a| = 1 \text{ (marginally stable, simple pole)}, \\
\infty, & |a| > 1 \text{ (unstable)}.
\end{cases}
$$

For a higher-order minimal causal LTI realization, every natural mode decays to zero if and only if all poles lie strictly inside the unit circle ($|z_i| < 1$); nonminimal state models also require their hidden eigenmodes to be checked. Repeated poles on the unit circle ($|z| = 1$) grow polynomially like $k\,z^k$ and are unstable.

| Pole $a$ | Natural response | Interpretation |
| ---: | --- | --- |
| $0.8$ | positive and decaying | stable, nonalternating mode |
| $-0.7$ | alternating sign and decaying | stable, oscillatory mode |
| $1.02$ | increasing positive magnitude | unstable mode |

For the zero-order-hold first-order plant from the sampled-implementation lesson, $a = e^{-T/\tau}$. Whenever $\tau > 0$ and $T > 0$, this exact discretization automatically satisfies $0 < a < 1$, and $a$ gives the fraction of the previous output retained over one sample period. Other difference equations, controller updates or approximations can place poles outside the unit circle, so their discrete poles must be computed explicitly rather than assumed from continuous-time stability.

## A proportional feedback example

Close unity negative feedback with proportional gain $K_c = 2$ around the direct-feedthrough plant $P(z) = \frac{0.2}{1 - 0.8z^{-1}}$:

$$
\begin{aligned}
T(z) &= \frac{K_c\,P(z)}{1 + K_c\,P(z)} = \frac{\dfrac{0.4}{1 - 0.8z^{-1}}}{1 + \dfrac{0.4}{1 - 0.8z^{-1}}} = \frac{0.4}{1.4 - 0.8z^{-1}} \\
&= \frac{2/7}{1 - (4/7)\,z^{-1}} = \frac{(2/7)\,z}{z - 4/7}.
\end{aligned}
$$

Its closed-loop pole is $z = \frac{4}{7} \approx 0.571$, strictly inside the unit circle ($|4/7| < 1$), so this ideal linear model predicts a decaying geometric response. This linear pole check says nothing about actuator saturation, quantization, unmodeled delay, noise or whether the model matches a real process, and it complements rather than replaces frequency-response margin analysis.

## Common mistakes

- Treating sample index $k$ as time in seconds without multiplying by the sampling period $T$.
- Omitting the zero-initial-condition assumption ($y[-1] = 0$) when forming $H(z) = Y(z)/X(z)$.
- Confusing the pole $a$ with the steady-state gain $b/(1 - a)$.
- Declaring a negative pole unstable even when $|a| < 1$.
- Checking only the open-loop plant pole and ignoring the closed-loop poles after feedback.
- Treating a stable linear recurrence as proof that a saturated or delayed implementation is safe.

## Worked example

**Problem.** A synthetic system follows $y[k] = 0.75\,y[k - 1] + 0.25\,x[k]$ from rest ($y[-1] = 0$). Find the first four outputs to a unit step, its impulse response, transfer function and stability classification.

**Step 1: unit step response ($k = 0, 1, 2, 3$).** Using $y[k] = 1 - (0.75)^{k+1}$ or iterating directly:

$$
\begin{aligned}
y[0] &= 0.25, \qquad y[1] = 0.75(0.25) + 0.25 = 0.4375, \\
y[2] &= 0.75(0.4375) + 0.25 = 0.578125, \qquad y[3] = 0.75(0.578125) + 0.25 = 0.683594.
\end{aligned}
$$

**Step 2: impulse response.**

$$
h[k] = 0.25\,(0.75)^k \quad (k \ge 0) \implies h[0] = 0.25, \quad h[1] = 0.1875, \quad h[2] = 0.140625.
$$

**Step 3: Z-transform transfer function.**

$$
H(z) = \frac{0.25}{1 - 0.75\,z^{-1}} = \frac{0.25\,z}{z - 0.75}, \qquad z_{\mathrm{pole}} = 0.75.
$$

**Step 4: stability and steady state.** Since $|0.75| < 1$, the natural response decays monotonically to zero, and the unit step tends to $H(1) = \frac{0.25}{1 - 0.75} = 1$.

## Limits and course comparison

The derivation covers a first-order causal LTI recurrence and one proportional feedback example. It does not develop general Fourier analysis, discrete frequency response, the full set of transform properties, controller synthesis, quantization, or nonlinear and switched systems. MIT OpenCourseWare's undergraduate [6.003 Signals and Systems (Fall 2011) calendar](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/calendar/) places discrete-time systems, feedback/poles and the Z-transform in its early sequence; its [Lecture 5: Z transform](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-5-z-transform/) connects the unit-sample response with the system function. The related [2.004 Dynamics and Control II (Spring 2008) calendar](https://www.ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/calendar/) provides a separate continuous-time control comparator. These links informed scope only; no source text, figure, assessment or data is reproduced.

The recurrence in this reading uses current input $x[k]$ in $y[k]$ and therefore has direct feedthrough (proportional closed-loop pole $z = \frac{a}{1 + b K_c}$). The held physical plant $y[k + 1] = a\,y[k] + b\,u[k]$ instead has a one-sample input-to-output shift (proportional closed-loop pole $z = a - b K_c$). Their feedback characteristics differ even when $a$ and $b$ match. The [sampled-state companion](exact-sampled-pi-states-and-schur-stability.md) fixes that timing explicitly, and the [state/hidden-mode companion](state-feedback-observation-and-hidden-modes.md) distinguishes transfer stability from internal initial-state growth.
