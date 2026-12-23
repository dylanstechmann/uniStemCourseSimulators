# Forced linear equations: exponential response, complex replacement and undetermined coefficients

The [second-order systems lesson](02-second-order-systems-and-mechanical-response.md) solved unforced constant-coefficient equations through the characteristic equation. Most models are forced: a drive, a feed or a load appears on the right-hand side. The [resonance lesson](08-resonance-and-damping-of-a-spring-mass-damper.md) states the steady amplitude of a driven mass and spring; this lesson shows where that formula comes from, and gives methods that find a particular solution for exponential, sinusoidal and polynomial forcing, including the resonant cases where the usual guess fails. The [Laplace-transform lesson](14-laplace-transform-initial-value-problems.md) later solves the same problems another way. All equations and numbers are synthetic teaching examples.

The [MIT OCW 18.03SC Differential Equations (Fall 2011) Unit II](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/) gives sessions to the exponential response, undetermined coefficients, linear operators and pure resonance, after Unit I's sessions on complex arithmetic and sinusoidal functions, and the [Harvard Math 21b (Spring 2015) syllabus](https://people.math.harvard.edu/archive/21b_spring_15/syllabus.html) gives a lecture to inhomogeneous differential equations. Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write a constant-coefficient linear equation as $p(D)x = f(t)$, split its general solution into a particular and a homogeneous part, and fit the homogeneous constants to initial conditions.
2. Find particular solutions for exponential, sinusoidal and polynomial forcing with the exponential response formula, complex replacement and undetermined coefficients, using superposition for sums of forcing terms.
3. Handle the resonant cases in which the forcing exponent is a characteristic root, and read the amplitude and phase of a steady-state response.

## Operators and the shape of every solution

Write $D = \frac{d}{dt}$ for the differentiation operator. The forced equation $x'' + 3x' + 2x = f(t)$ takes the compact operator form

$$
p(D)x = f(t), \qquad p(D) = D^2 + 3D + 2.
$$

Because $p(D)$ is linear, two structural facts follow immediately: if $x_p(t)$ is any single particular solution ($p(D)x_p = f$) and $x_h(t)$ solves the unforced homogeneous equation ($p(D)x_h = 0$), then $p(D)(x_p + x_h) = f + 0 = f$; conversely, the difference of any two particular solutions solves the homogeneous equation. Therefore every solution has the decomposition

$$
x(t) = x_p(t) + x_h(t),
$$

where the arbitrary integration constants sit strictly inside $x_h(t)$. For $p(r) = r^2 + 3r + 2 = (r + 1)(r + 2)$, the characteristic roots are $-1$ and $-2$, giving $x_h(t) = c_1 e^{-t} + c_2 e^{-2t}$. Linearity also yields **superposition**: when $f(t) = f_1(t) + f_2(t)$, finding particular solutions $x_{p,1}$ and $x_{p,2}$ separately and summing gives $x_p = x_{p,1} + x_{p,2}$.

## The exponential response formula

Differentiating an exponential multiplies it by its exponent, $D^k(e^{rt}) = r^k e^{rt}$, so any constant-coefficient polynomial operator satisfies the eigenvalue identity

$$
p(D)\,e^{rt} = p(r)\,e^{rt}.
$$

Dividing both sides by the nonzero scalar $p(r)$ gives the **exponential response formula** (ERF) for forcing $A e^{rt}$ whenever $p(r) \neq 0$:

$$
p(D)x = A e^{rt} \implies x_p(t) = \frac{A\,e^{rt}}{p(r)} \qquad \bigl(p(r) \neq 0\bigr).
$$

For $x'' + 3x' + 2x = 6e^{-3t}$, evaluating the characteristic polynomial at $r = -3$ gives $p(-3) = (-3)^2 + 3(-3) + 2 = 9 - 9 + 2 = 2$, so

$$
x_p(t) = \frac{6e^{-3t}}{2} = 3e^{-3t}.
$$

No simultaneous algebraic equations are needed.

**Fitting initial conditions.** Because the integration constants live inside $x_h(t)$, always add $x_p(t) + x_h(t)$ *before* imposing initial data. Starting from rest ($x(0) = 0$, $x'(0) = 0$) on $x(t) = 3e^{-3t} + c_1 e^{-t} + c_2 e^{-2t}$ gives

$$
\begin{aligned}
x(0) &= 3 + c_1 + c_2 = 0, \\
x'(0) &= -9 - c_1 - 2c_2 = 0
\implies c_1 = 3, \quad c_2 = -6, \\
x(t) &= 3e^{-3t} + 3e^{-t} - 6e^{-2t}.
\end{aligned}
$$

Fitting constants to $x_h$ before adding $x_p$ (or to $x_p$ alone) is a frequent error.

## Complex exponentials

Write $j$ for $\sqrt{-1}$, matching the second-order and phase-portrait lessons (many mathematics texts write $i$). **Euler's formula** links complex exponentials directly to sinusoids:

$$
e^{j\theta} = \cos\theta + j\sin\theta,
\qquad
\cos(\omega t) = \operatorname{Re}\bigl(e^{j\omega t}\bigr),
\qquad
\sin(\omega t) = \operatorname{Im}\bigl(e^{j\omega t}\bigr).
$$

A nonzero complex number $a + jb$ has polar form $R\,e^{j\phi}$ with magnitude $R = \sqrt{a^2 + b^2}$ and argument $\phi$ satisfying $\tan\phi = b/a$ in the quadrant of $(a, b)$. Dividing by $R\,e^{j\phi}$ divides by the magnitude $R$ and subtracts the angle $\phi$. The damped oscillator's complex roots $-\zeta\omega_n \pm j\omega_d$ use the same identity:

$$
e^{(-\zeta\omega_n + j\omega_d)t} = e^{-\zeta\omega_n t}\bigl(\cos(\omega_d t) + j\sin(\omega_d t)\bigr).
$$

## Complex replacement for sinusoidal forcing

Because $p(D)$ has real coefficients, taking the real (or imaginary) part commutes with $p(D)$. For cosine forcing $F\cos(\omega t) = \operatorname{Re}\bigl(F e^{j\omega t}\bigr)$, solve the complexified equation $p(D)z = F e^{j\omega t}$ with the exponential response formula and take the real part:

$$
\begin{aligned}
z_p(t) &= \frac{F\,e^{j\omega t}}{p(j\omega)} = \frac{F}{|p(j\omega)|}\,e^{j(\omega t - \phi)},
\qquad
\phi = \arg p(j\omega), \\
x_p(t) &= \operatorname{Re}\bigl(z_p(t)\bigr) = \frac{F}{|p(j\omega)|}\cos(\omega t - \phi).
\end{aligned}
$$

The single complex number $p(j\omega)$ encodes both steady amplitude and phase lag. For the driven mass–spring–damper $m x'' + c x' + k x = F\cos(\omega t)$, substituting $D \mapsto j\omega$ gives $p(j\omega) = (k - m\omega^2) + j c\omega$, and factoring out $k$ reproduces the resonance lesson's magnification formula:

$$
\begin{aligned}
|p(j\omega)| &= \sqrt{(k - m\omega^2)^2 + (c\omega)^2}
= k\sqrt{\left(1 - \frac{\omega^2}{\omega_n^2}\right)^2 + \left(2\zeta\frac{\omega}{\omega_n}\right)^2}, \\
X &= \frac{F}{|p(j\omega)|} = \frac{F/k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}},
\qquad
r = \frac{\omega}{\omega_n}.
\end{aligned}
$$

Applying this directly to the resonance lesson's synthetic balance pan ($m = 0.2\,\mathrm{kg}$, $k = 80\,\mathrm{N/m}$, $c = 1.2\,\mathrm{N\cdot s/m}$, $F = 0.5\,\mathrm{N}$):

$$
\begin{aligned}
\omega = 20\,\mathrm{rad/s}:\quad & p(j20) = (80 - 0.2 \times 400) + j(1.2 \times 20) = j24, \\
& X = \frac{0.5}{24}\,\mathrm{m} \approx 20.83\,\mathrm{mm}, \qquad \phi = 90^\circ, \\[4pt]
\omega = 10\,\mathrm{rad/s}:\quad & p(j10) = (80 - 0.2 \times 100) + j(1.2 \times 10) = 60 + j12, \\
& X = \frac{0.5}{\sqrt{60^2 + 12^2}}\,\mathrm{m} \approx 8.17\,\mathrm{mm}, \qquad \phi = \arctan\!\left(\frac{12}{60}\right) \approx 11.3^\circ,
\end{aligned}
$$

reproducing the exact values stated in the resonance lesson. For sine forcing $F\sin(\omega t) = \operatorname{Im}\bigl(F e^{j\omega t}\bigr)$, solve the identical complex equation and take the imaginary part instead.

## Undetermined coefficients for polynomial forcing

When $f(t)$ is a polynomial of degree $n$ and $p(0) \neq 0$, propose a general trial polynomial of degree $n$ with undetermined coefficients and match powers of $t$. For $x'' + 3x' + 2x = 4t + 2$, set $x_p(t) = a t + b$ (so $x_p' = a$, $x_p'' = 0$):

$$
\begin{aligned}
0 + 3a + 2(at + b) &= 4t + 2 \implies 2a t + (3a + 2b) = 4t + 2, \\
2a = 4,\quad 3a + 2b = 2 &\implies a = 2, \quad b = -2, \qquad x_p(t) = 2t - 2.
\end{aligned}
$$

By superposition, combining exponential and polynomial forcing into $x'' + 3x' + 2x = 6e^{-3t} + 4t + 2$ immediately yields $x_p(t) = 3e^{-3t} + 2t - 2$. Products of polynomials and exponentials, such as $t e^{rt}$, are handled the same way by taking the trial form $(at + b)e^{rt}$ (when $p(r) \neq 0$).

## When the forcing matches a characteristic root

If $p(r) = 0$, the exponential response formula divides by zero because $e^{rt}$ already lies in the null space of $p(D)$: no scalar multiple of $e^{rt}$ can generate $A e^{rt}$. Applying the exponential shift rule $p(D)\bigl(e^{rt} u(t)\bigr) = e^{rt} p(D + r)u(t)$ to $u(t) = t$ yields

$$
p(D)\bigl(t e^{rt}\bigr) = e^{rt}\bigl(p(r) t + p'(r)\bigr) = p'(r)\,e^{rt} \qquad \bigl(\text{when } p(r) = 0\bigr).
$$

Whenever $r$ is a simple root ($p(r) = 0$ and $p'(r) \neq 0$), multiplying by one extra factor of $t$ yields the **resonant exponential response formula**:

$$
p(D)x = A e^{rt} \implies x_p(t) = \frac{A\,t\,e^{rt}}{p'(r)} \qquad \bigl(p(r) = 0,\ p'(r) \neq 0\bigr).
$$

For $x'' + 3x' + 2x = 5e^{-t}$, we have $p(-1) = 0$ and $p'(r) = 2r + 3 \implies p'(-1) = 1$, giving

$$
x_p(t) = \frac{5 t e^{-t}}{1} = 5t e^{-t}.
$$

Direct substitution confirms that all $t e^{-t}$ terms cancel identically and $5e^{-t}$ remains.

**Pure resonance** is the undamped oscillatory version. For $x'' + 16x = 0.8\cos(4t)$, the driving frequency matches the natural frequency $\omega_n = 4$, so $p(j4) = (j4)^2 + 16 = 0$ while $p'(r) = 2r$ gives $p'(j4) = j8$. Using complex replacement with the resonant ERF:

$$
\begin{aligned}
z_p(t) &= \frac{0.8\,t\,e^{j4t}}{j8} = -0.1j\,t\bigl(\cos 4t + j\sin 4t\bigr) = 0.1\,t\sin(4t) - 0.1j\,t\cos(4t), \\
x_p(t) &= \operatorname{Re}\bigl(z_p(t)\bigr) = 0.1\,t\sin(4t).
\end{aligned}
$$

The oscillation envelope grows linearly without bound in the undamped linear model. With any positive viscous damping ($c > 0$), $p(j\omega) = (k - m\omega^2) + jc\omega$ never vanishes for real $\omega > 0$, keeping the steady response finite and governed by $\zeta$.

## Steady state and transient

When every characteristic root has strictly negative real part (positive damping), every term in $x_h(t)$ decays exponentially to zero. Consequently, under sinusoidal forcing, the particular solution $x_p(t)$ is the **steady state** approached at long times, while $x_h(t)$ is the **transient** that enforces the initial conditions. The decay rate of the homogeneous modes—not the driving frequency—determines how long the transient persists.

## Worked example

**Problem.** A synthetic mount has $m = 0.5\,\mathrm{kg}$, $c = 2.0\,\mathrm{N\cdot s/m}$, and $k = 50\,\mathrm{N/m}$, and starts from rest ($x(0) = 0$, $x'(0) = 0$). A sinusoidal force $F(t) = 1.0\cos(8t)\,\mathrm{N}$ is applied. Find the steady amplitude and phase lag, cross-check against the resonance lesson's dimensionless formula, and describe the transient.

**Step 1: complex gain.** Evaluating $p(s) = 0.5s^2 + 2.0s + 50$ at $s = j8$:

$$
\begin{aligned}
p(j8) &= (50 - 0.5 \times 64) + j(2.0 \times 8) = 18 + j16, \\
|p(j8)| &= \sqrt{18^2 + 16^2} = \sqrt{580} \approx 24.08\,\mathrm{N/m}, \\
\phi &= \arctan\!\left(\frac{16}{18}\right) \approx 41.6^\circ.
\end{aligned}
$$

**Step 2: steady state.**

$$
x_p(t) = \frac{1.0}{24.08}\cos(8t - 41.6^\circ)\,\mathrm{m} \implies X \approx 0.0415\,\mathrm{m} = 41.5\,\mathrm{mm}.
$$

**Step 3: dimensionless cross-check.** Computing $\omega_n$, $\zeta$, and $r$:

$$
\begin{aligned}
\omega_n &= \sqrt{\frac{50}{0.5}} = 10\,\mathrm{rad/s}, \qquad
\zeta = \frac{2.0}{2\sqrt{50 \times 0.5}} = 0.2, \qquad
r = \frac{8}{10} = 0.8, \\
X &= \frac{F/k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}
= \frac{0.020\,\mathrm{m}}{\sqrt{0.36^2 + 0.32^2}}
= \frac{0.020\,\mathrm{m}}{\sqrt{0.1296 + 0.1024}} \approx 41.5\,\mathrm{mm},
\end{aligned}
$$

matching the complex-replacement amplitude identically.

**Step 4: transient.** The characteristic equation $0.5r^2 + 2.0r + 50 = 0$ has roots

$$
r_{1,2} = -2 \pm j\sqrt{100 - 4} = -2 \pm j\,9.80\,\mathrm{s}^{-1},
$$

so $x_h(t) = e^{-2t}\bigl(A\cos(9.80t) + B\sin(9.80t)\bigr)$. Imposing $x(0) = x_p(0) + A = 0$ and $x'(0) = x_p'(0) - 2A + 9.80B = 0$ fixes

$$
A \approx -31.0\,\mathrm{mm}, \qquad B \approx -28.9\,\mathrm{mm}.
$$

By $t = 2.5\,\mathrm{s}$, the transient envelope $e^{-2t}$ drops to $e^{-5} \approx 0.0067 \approx 0.7\%$ of its starting amplitude, leaving the $41.5\,\mathrm{mm}$ steady oscillation virtually alone.

## Common mistakes

- Fitting initial conditions to the particular solution alone, or before adding it.
- Using $A e^{rt}/p(r)$ when $p(r) = 0$; the resonant case needs $A t e^{rt}/p'(r)$.
- Taking the real part before solving the complex equation, or dropping the phase.
- Guessing a polynomial of the wrong degree, or omitting lower-degree terms from the guess.
- Treating the steady state as the whole solution while the transient is still large.
- Applying superposition to a nonlinear equation, where it does not hold.

## Limits of this lesson

All equations and parameters are synthetic. The methods cover linear equations with constant coefficients and exponential, sinusoidal or polynomial forcing, and their products and sums. Variation of parameters, variable coefficients, forcing that is not of these forms and partial differential equations are not developed. Nothing here is an equipment specification or a design rule. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
