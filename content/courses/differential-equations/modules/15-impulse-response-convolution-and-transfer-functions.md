# Impulse response, convolution and transfer functions

The [Laplace lesson](14-laplace-transform-initial-value-problems.md) solved initial-value problems with step inputs and explicitly left out impulses, convolution and transfer functions. Those three ideas belong together. An **impulse** is an idealized blow, such as a hammer strike or a rapid injection, delivered in an instant. The response of a system at rest to a unit impulse, its **impulse response**, turns out to contain everything needed to predict its response to any input, through an integral called a **convolution**. The Laplace transform of the impulse response is the **transfer function**. Its poles decide stability, and its values on the imaginary axis give the amplitude and phase of the steady response to sinusoidal forcing. All systems and numbers here are synthetic teaching examples.

This lesson follows the sequence of step and delta functions, impulse response, convolution, transfer functions and poles in MIT OpenCourseWare's undergraduate [18.03SC, Differential Equations (Fall 2011), Unit III](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iii-fourier-series-and-laplace-transform/). That course is a scope comparator only; no text or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Represent an impulsive input with the delta function, find the unit impulse response of a first- or second-order constant-coefficient equation, and interpret an impulse as a sudden jump in velocity.
2. Compute a response from rest as the convolution of the impulse response with the input, and check it with the convolution theorem.
3. Form the transfer function, judge stability from its poles, and compute the gain, phase lag and peak-gain frequency of the steady response to sinusoidal input.

## The delta function as an ideal blow

Consider a rectangular pulse $\delta_h(t)$ of height $1/h$ lasting from $t = 0$ to $t = h$, so $\int_{-\infty}^\infty \delta_h(t)\,dt = 1$ for every $h > 0$. As $h \to 0^+$, the pulse grows taller and narrower while keeping unit area, and its effect on a smooth system converges to a fixed limit written $\delta(t)$, the **unit impulse** (Dirac delta). It is not an ordinary pointwise function; it is defined operationally through its **sifting property** inside an integral:

$$
\int_{I} f(t)\,\delta(t - a)\,dt = f(a)
$$

for every continuous function $f$ and any open interval $I$ containing $a$. Applying this sifting property directly to the Laplace kernel $e^{-st}$ gives its Laplace transform:

$$
\mathcal{L}\{\delta(t - a)\} = \int_0^\infty e^{-st}\,\delta(t - a)\,dt = e^{-as} \quad (a \ge 0),
\qquad
\mathcal{L}\{\delta(t)\} = 1.
$$

Physically, an impulse of total momentum $J$ applied to a mass $m$ in $m x'' + b x' + k x = J\,\delta(t)$ starting from rest ($x(0^-) = 0$, $x'(0^-) = 0$) can be integrated across an infinitesimal interval $[0^-, 0^+]$ around $t = 0$:

$$
m\bigl(x'(0^+) - x'(0^-)\bigr) + b\bigl(x(0^+) - x(0^-)\bigr) + k\int_{0^-}^{0^+} x(t)\,dt = J\int_{0^-}^{0^+} \delta(t)\,dt = J.
$$

Because position remains continuous ($x(0^+) = x(0^-) = 0$), the last two terms vanish, leaving a pure velocity jump:

$$
x(0^+) = 0, \qquad x'(0^+) = \frac{J}{m}.
$$

For $t > 0$ the forcing is zero, so the response to an impulse at $t = 0$ is identical to the free response launched from $x(0) = 0$ and $x'(0^+) = J/m$—an equivalent time-domain method requiring no Laplace transforms.

## Impulse responses

The **unit impulse response** $w(t)$ is the solution of $p(D)w = \delta(t)$ starting from rest ($w(t) = 0$ for $t < 0$), where $p(D)$ is a constant-coefficient linear differential operator.

**First order.** For $y' + k y = \delta(t)$ from rest, taking the Laplace transform gives $(s + k)W(s) = 1$:

$$
W(s) = \frac{1}{s + k} \implies w(t) = e^{-kt} \qquad (t \ge 0).
$$

Here the unit impulse jumps the state immediately to $w(0^+) = 1$, after which it decays freely.

**Second order.** For $x'' + 4x' + 13x = \delta(t)$ from rest, completing the square in $p(s) = s^2 + 4s + 13 = (s + 2)^2 + 9$ yields

$$
W(s) = \frac{1}{s^2 + 4s + 13} = \frac{1}{(s + 2)^2 + 3^2}
\implies
w(t) = \frac{1}{3}e^{-2t}\sin(3t) \qquad (t \ge 0).
$$

Checking the post-impulse initial data confirms $w(0^+) = 0$ (continuous position) and $w'(0^+) = \frac{1}{3}(3) = 1$ (unit velocity jump). A hammer blow of $J = 0.5\,\mathrm{N\cdot s}$ on this unit-mass system produces $x(t) = 0.5\,w(t) = \frac{1}{6}e^{-2t}\sin(3t)$. Setting $x'(t) = 0$ gives $3\cos(3t) - 2\sin(3t) = 0 \implies \tan(3t) = 1.5$, locating the peak displacement at

$$
t_{\mathrm{peak}} = \frac{\arctan(1.5)}{3} \approx 0.328\,\mathrm{s},
\qquad
x(t_{\mathrm{peak}}) = \frac{1}{6}e^{-2(0.328)}\sin(3 \times 0.328) \approx 0.0720
$$

in the system's length units.

Because the unit step is the integral of the unit impulse, the **step response** from rest is the time integral of $w(t)$. For $y' + 2y = H(t)$ with $w(t) = e^{-2t}$,

$$
y_{\mathrm{step}}(t) = \int_0^t e^{-2u}\,du = \frac{1 - e^{-2t}}{2},
\qquad
y_{\mathrm{step}}(1) = \frac{1 - e^{-2}}{2} \approx 0.432.
$$

## Convolution: building any response from impulses

Decompose an arbitrary forcing function $f(t)$ ($t \ge 0$) into thin slices of width $du$: each slice delivered at time $u$ acts like a small impulse of strength $f(u)\,du$, producing the shifted elementary response $w(t - u)\,f(u)\,du$ at later time $t \ge u$. Summing all slices from $u = 0$ to $u = t$ by linearity and time invariance yields the **convolution integral** for the zero-initial-state response:

$$
y(t) = (w * f)(t) = \int_0^t w(t - u)\,f(u)\,du = \int_0^t w(\tau)\,f(t - \tau)\,d\tau.
$$

**Synthetic example.** For $y' + 2y = t$ starting from rest ($y(0) = 0$), the impulse response is $w(t) = e^{-2t}$. Integrating by parts evaluates the convolution directly:

$$
\begin{aligned}
y(t) &= \int_0^t e^{-2(t - u)}\,u\,du
= e^{-2t}\left[\frac{u\,e^{2u}}{2} - \frac{e^{2u}}{4}\right]_0^t \\
&= \frac{t}{2} - \frac{1}{4} + \frac{e^{-2t}}{4}.
\end{aligned}
$$

Evaluating at $t = 1$ gives

$$
y(1) = 0.5 - 0.25 + 0.0338 = 0.2838.
$$

Direct substitution confirms both the ODE and initial condition: $y'(t) + 2y(t) = \left(\frac{1}{2} - \frac{1}{2}e^{-2t}\right) + \left(t - \frac{1}{2} + \frac{1}{2}e^{-2t}\right) = t$, and $y(0) = 0$.

The **convolution theorem** connects this time-domain integral directly to Laplace-domain multiplication:

$$
\mathcal{L}\{w * f\}(s) = W(s)\,F(s).
$$

For $y' + 2y = t$, we have $W(s) = \frac{1}{s + 2}$ and $F(s) = \frac{1}{s^2}$, so partial fractions on $Y(s) = \frac{1}{s^2(s + 2)} = \frac{1}{2s^2} - \frac{1}{4s} + \frac{1}{4(s + 2)}$ return the identical solution $y(t) = \frac{t}{2} - \frac{1}{4} + \frac{1}{4}e^{-2t}$. With zero initial conditions, $Y(s) = W(s)F(s)$ explains why Laplace algebra solves forced linear IVPs so cleanly.

Convolution also handles inputs that lack clean closed-form Laplace transforms, including sampled experimental waveforms. Remember its hypotheses: the system must be linear and time-invariant and start from rest; nonzero initial data add a separate homogeneous free response $y_h(t)$.

## Transfer functions and poles

For the constant-coefficient linear equation $p(D)x = f(t)$, the **transfer function** is the rational function $W(s) = \mathcal{L}\{w(t)\} = \frac{1}{p(s)}$, and its **poles** are the roots of the characteristic polynomial $p(s) = 0$. For $p(s) = s^2 + 4s + 13$, the poles are $s = -2 \pm 3i$.

- **Asymptotic and BIBO stability:** if every pole satisfies $\operatorname{Re}(s_k) < 0$, then $w(t)$ decays exponentially, every bounded input produces a bounded output, and free transients die out. The system is **stable**.
- **Instability and marginal resonance:** any pole with $\operatorname{Re}(s_k) > 0$ produces exponential blowup. A pole on the imaginary axis ($\operatorname{Re}(s_k) = 0$) produces undamped oscillation, and sinusoidal forcing at that frequency drives unbounded resonant growth.

The imaginary parts of the poles set the natural oscillation frequencies of $w(t)$, while the real parts set their exponential decay or growth rates.

## Sinusoidal input: gain and phase

For a stable system driven by $\cos(\omega t)$, substituting $s = i\omega$ into the transfer function $W(s) = 1/p(s)$ yields the steady periodic response directly:

$$
x_p(t) = |W(i\omega)|\cos(\omega t - \phi),
\qquad
|W(i\omega)| = \frac{1}{|p(i\omega)|},
\qquad
\phi(\omega) = \arg p(i\omega) = -\arg W(i\omega).
$$

The **gain** $|W(i\omega)|$ scales the sinusoidal amplitude, and $\phi(\omega)$ is the phase lag behind the input. For $x'' + 4x' + 13x$, evaluating at $\omega = 3$ and at DC ($\omega = 0$) gives

$$
\begin{aligned}
p(3i) &= (13 - 3^2) + 4(3i) = 4 + 12i, \qquad |p(3i)| = \sqrt{4^2 + 12^2} = \sqrt{160} \approx 12.65, \\
|W(3i)| &= \frac{1}{\sqrt{160}} \approx 0.0791, \qquad \phi(3) = \arctan\!\left(\frac{12}{4}\right) \approx 71.6^\circ, \\
|W(0)| &= \frac{1}{13} \approx 0.0769 \quad (\text{DC gain}).
\end{aligned}
$$

To find the **peak-gain frequency** $\omega_r$ for $p(s) = s^2 + bs + k$, minimize $|p(i\omega)|^2 = (k - \omega^2)^2 + b^2\omega^2$ with respect to $\omega^2$:

$$
\frac{d}{d(\omega^2)}\Bigl[(k - \omega^2)^2 + b^2\omega^2\Bigr] = -2(k - \omega^2) + b^2 = 0
\implies
\omega_r = \sqrt{k - \frac{b^2}{2}} \qquad \bigl(b^2 < 2k\bigr).
$$

For $b = 4$, $k = 13$, this yields $13 - \omega_r^2 = 8$, so

$$
\omega_r = \sqrt{5} \approx 2.236,
\qquad
|W(i\omega_r)| = \frac{1}{\sqrt{(13 - 5)^2 + 16(5)}} = \frac{1}{\sqrt{144}} = \frac{1}{12} \approx 0.0833.
$$

Notice that $\omega_r = \sqrt{5} \approx 2.236$ lies strictly below both the undamped natural frequency $\sqrt{13} \approx 3.61$ and the impulse response's damped oscillation frequency $3$. When damping is heavy ($b^2 \ge 2k$), no positive stationary point exists and the gain decreases monotonically from its DC value $|W(0)| = 1/k$.

The single function $W(s)$ therefore unifies three distinct descriptions of the system: impulse response via $w(t) = \mathcal{L}^{-1}\{W\}$, general zero-state response via convolution $w * f$, and steady sinusoidal frequency response via $W(i\omega)$.

## Common mistakes

- Treating $\delta(t)$ as an ordinary function with value $1$ at $t = 0$; it is defined only by its integral.
- Expecting an impulse to make the position jump; for a second-order mechanical system it makes the velocity jump.
- Writing the convolution as $\int_0^t w(u)f(u)\,du$ without the time-reversal shift $t - u$.
- Applying convolution with nonzero initial conditions and forgetting the homogeneous free response.
- Calling a system stable because its impulse response oscillates within bounds; a pole on the imaginary axis is not asymptotically stable and resonates without bound.
- Using the undamped natural frequency as the peak-gain frequency for a damped system.
- Using the transfer-function gain to predict a transient; it describes only the steady periodic response.

## Worked example

**Problem.** A synthetic system $x'' + 2x' + 10x = f(t)$ starts at rest. Find its impulse response, its response at $t = 0.5$ to a unit impulse, its gain and phase lag at $\omega = 3$, and its peak-gain frequency.

**Step 1: transfer function and poles.** Completing the square gives $p(s) = s^2 + 2s + 10 = (s + 1)^2 + 9$, with poles $s = -1 \pm 3i$. Both poles have negative real part ($-1 < 0$), so the system is stable.

**Step 2: impulse response.**

$$
W(s) = \frac{1}{(s + 1)^2 + 3^2} \implies w(t) = \frac{1}{3}e^{-t}\sin(3t),
\qquad
w(0.5) = \frac{1}{3}(0.6065)(0.9975) \approx 0.2017.
$$

**Step 3: gain and phase at $\omega = 3$.**

$$
\begin{aligned}
p(3i) &= (10 - 9) + 6i = 1 + 6i, \qquad |p(3i)| = \sqrt{37} \approx 6.083, \\
|W(3i)| &= \frac{1}{\sqrt{37}} \approx 0.1644, \qquad \phi(3) = \arctan(6) \approx 80.5^\circ.
\end{aligned}
$$

**Step 4: peak-gain frequency.**

$$
\omega_r = \sqrt{10 - \frac{2^2}{2}} = \sqrt{8} \approx 2.828,
$$

which lies below the undamped natural frequency $\sqrt{10} \approx 3.16$.

**Step 5: consistency check.** At DC ($\omega = 0$), $|W(0)| = \frac{1}{10} = 0.1$. At $\omega_r = \sqrt{8}$,

$$
|W(i\sqrt{8})| = \frac{1}{|p(i\sqrt{8})|} = \frac{1}{\sqrt{(10 - 8)^2 + 4(8)}} = \frac{1}{\sqrt{4 + 32}} = \frac{1}{6} \approx 0.167,
$$

exceeding both the DC gain $0.1$ and the gain $0.1644$ at $\omega = 3$, as a resonance peak must.

## Limits of this lesson

All systems and numbers are synthetic. The lesson treats linear, time-invariant, constant-coefficient equations of first and second order with zero initial conditions unless stated. The delta function is introduced through its sifting property without distribution theory. Fourier series, Bode plots, higher-order and multi-input systems, time-varying coefficients and nonlinear systems are not developed. Practice checks selected values and interpretations; it does not grade a derivation. Original explanation and examples were developed with substantial AI assistance. The course remains partial, unreviewed and formative-only.
