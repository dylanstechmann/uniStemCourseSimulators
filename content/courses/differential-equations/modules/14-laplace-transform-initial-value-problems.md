# Laplace transforms for initial-value problems: initial data and delayed steps

Laplace transforms turn a constant-coefficient linear differential equation into an algebraic equation in a new complex frequency variable $s$. The initial values enter that algebra directly, and a shifted unit step represents a forcing input that turns on after a delay. This lesson develops those transform tools for first- and second-order initial-value problems, then verifies every answer against direct time-domain solutions and initial conditions. All numerical examples are synthetic.

This is one bounded part of the broader transform unit in MIT OpenCourseWare's undergraduate [18.03SC, Differential Equations (Fall 2011), Unit III](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iii-fourier-series-and-laplace-transform/). The linked course is a curriculum comparator only; this lesson does not reproduce its text or problems. Fourier series, impulse inputs, convolution, and a full transfer-function treatment remain outside this lesson; the companion week-6 reading takes up impulses, convolution and transfer functions.

## Learning objectives

By the end of this lesson, you should be able to:

1. Transform first and second derivatives while retaining the initial values.
2. Solve a constant-coefficient initial-value problem by algebra and partial fractions, then check it in the original equation.
3. Represent a delayed step input and verify the response's initial conditions and continuity at the delay.

## Transform rules used here

For a function $y(t)$ defined for $t \ge 0$, write its Laplace transform as $Y(s) = \mathcal{L}\{y(t)\}$. For piecewise-continuous functions of exponential order (meaning $|y(t)| \le M e^{c t}$ for some constants $M, c$), the improper integral converges for all $\operatorname{Re}(s) > c$:

$$
Y(s) = \mathcal{L}\{y(t)\} = \int_0^\infty e^{-st} y(t)\,dt.
$$

The derivative rules follow directly from integration by parts, using $\lim_{t \to \infty} e^{-st} y(t) = 0$ for sufficiently large $\operatorname{Re}(s)$:

$$
\begin{aligned}
\mathcal{L}\{y'(t)\} &= \int_0^\infty e^{-st} y'(t)\,dt
= \bigl[e^{-st} y(t)\bigr]_0^\infty + s\int_0^\infty e^{-st} y(t)\,dt
= s Y(s) - y(0), \\[4pt]
\mathcal{L}\{y''(t)\} &= s\,\mathcal{L}\{y'(t)\} - y'(0)
= s\bigl(s Y(s) - y(0)\bigr) - y'(0)
= s^2 Y(s) - s\,y(0) - y'(0).
\end{aligned}
$$

The initial data $y(0)$ and $y'(0)$ are built directly into these formulas; dropping either boundary term solves a different initial-value problem. A compact transform table covers all examples in this lesson:

| Time function $f(t)$ ($t \ge 0$) | Laplace transform $F(s) = \mathcal{L}\{f(t)\}$ |
|---|---|
| $1$ | $\dfrac{1}{s}$ |
| $e^{at}$ | $\dfrac{1}{s - a}$ |
| $t\,e^{at}$ | $\dfrac{1}{(s - a)^2}$ |
| $\sin(\omega t)$ | $\dfrac{\omega}{s^2 + \omega^2}$ |
| $\cos(\omega t)$ | $\dfrac{s}{s^2 + \omega^2}$ |
| $H(t - a)\,g(t - a)$ ($a \ge 0$) | $e^{-as} G(s)$, where $G(s) = \mathcal{L}\{g(t)\}$ |

Here the Heaviside unit step function $H(t - a)$ equals $0$ for $t < a$ and $1$ for $t \ge a$. The second shifting rule follows by substituting $\tau = t - a$ into the transform integral:

$$
\mathcal{L}\bigl\{H(t - a)\,g(t - a)\bigr\}
= \int_a^\infty e^{-st} g(t - a)\,dt
= e^{-as}\int_0^\infty e^{-s\tau} g(\tau)\,d\tau
= e^{-as} G(s).
$$

Always express the delayed signal as a function of the elapsed time $(t - a)$ before applying the rule. For example, $H(t - 3)(t - 3)\,e^{-2(t - 3)}$ has unshifted base function $g(\tau) = \tau e^{-2\tau}$ with $G(s) = \frac{1}{(s + 2)^2}$, so its transform is $\frac{e^{-3s}}{(s + 2)^2}$. Writing the delay with $H(t - a)$ guarantees that the forced contribution stays strictly zero before $t = a$.

## Worked example: nonzero initial data

Solve the homogeneous initial-value problem with nonzero initial displacement:

$$
y'' + 3y' + 2y = 0, \qquad y(0) = 1, \quad y'(0) = 0.
$$

Let $Y(s) = \mathcal{L}\{y(t)\}$. Transform every term while inserting $y(0) = 1$ and $y'(0) = 0$, solve algebraically for $Y(s)$, and decompose by partial fractions:

$$
\begin{aligned}
\bigl(s^2 Y(s) - s \cdot 1 - 0\bigr) + 3\bigl(s Y(s) - 1\bigr) + 2 Y(s) &= 0, \\
(s^2 + 3s + 2)\,Y(s) &= s + 3, \\
Y(s) = \frac{s + 3}{(s + 1)(s + 2)} &= \frac{A}{s + 1} + \frac{B}{s + 2}.
\end{aligned}
$$

Using the Heaviside cover-up evaluation at the simple poles $s = -1$ and $s = -2$ gives

$$
A = \left.\frac{s + 3}{s + 2}\right|_{s = -1} = \frac{2}{1} = 2,
\qquad
B = \left.\frac{s + 3}{s + 1}\right|_{s = -2} = \frac{1}{-1} = -1,
$$

so $Y(s) = \frac{2}{s + 1} - \frac{1}{s + 2}$. Inverting term by term yields

$$
y(t) = 2e^{-t} - e^{-2t}.
$$

**Independent check.** Testing the initial data gives $y(0) = 2 - 1 = 1$ and $y'(0) = -2 + 2 = 0$. Directly in the time domain, the characteristic equation $(r + 1)(r + 2) = 0$ yields $y(t) = A e^{-t} + B e^{-2t}$, and imposing $A + B = 1$, $-A - 2B = 0$ reproduces $A = 2$, $B = -1$. This independent verification immediately catches algebra and sign slips.

## Worked example: a delayed constant input

Consider a normalized second-order system initially at rest driven by a unit step that turns on at $t = 2$:

$$
x'' + 3x' + 2x = H(t - 2), \qquad x(0) = 0, \quad x'(0) = 0.
$$

Because both initial conditions are zero and $\mathcal{L}\{H(t - 2)\} = \frac{e^{-2s}}{s}$, transforming both sides yields

$$
\begin{aligned}
(s^2 + 3s + 2)\,X(s) &= \frac{e^{-2s}}{s}, \\
X(s) &= \frac{e^{-2s}}{s(s + 1)(s + 2)}
= e^{-2s}\left(\frac{1}{2s} - \frac{1}{s + 1} + \frac{1}{2(s + 2)}\right).
\end{aligned}
$$

Here the cover-up residues on $\frac{1}{s(s+1)(s+2)}$ are $\frac{1}{1 \cdot 2} = \frac{1}{2}$ at $s = 0$, $\frac{1}{(-1)(1)} = -1$ at $s = -1$, and $\frac{1}{(-2)(-1)} = \frac{1}{2}$ at $s = -2$. Invert the rational factor inside the parentheses first to obtain $g(\tau) = \frac{1}{2} - e^{-\tau} + \frac{1}{2}e^{-2\tau}$, then apply the time shift $\tau = t - 2$ associated with $e^{-2s}$:

$$
x(t) = H(t - 2)\left[\frac{1}{2} - e^{-(t - 2)} + \frac{1}{2}e^{-2(t - 2)}\right].
$$

**Continuity and ODE verification.** Before $t = 2$, $x(t) \equiv 0$ and $x'(t) \equiv 0$. For $t > 2$, writing $\tau = t - 2 \ge 0$ gives

$$
\begin{aligned}
g(\tau) &= \frac{1}{2} - e^{-\tau} + \frac{1}{2}e^{-2\tau}, & g(0) &= \frac{1}{2} - 1 + \frac{1}{2} = 0, \\
g'(\tau) &= e^{-\tau} - e^{-2\tau}, & g'(0) &= 1 - 1 = 0, \\
g''(\tau) &= -e^{-\tau} + 2e^{-2\tau}, & g''(0^+) &= -1 + 2 = 1.
\end{aligned}
$$

Thus both displacement $x(t)$ and velocity $x'(t)$ are continuous across the switch $t = 2$, while the acceleration $x''(t)$ jumps by $+1$ when the unit force turns on. Substituting into the left-hand side for $\tau > 0$ confirms

$$
g''(\tau) + 3g'(\tau) + 2g(\tau)
= (-e^{-\tau} + 2e^{-2\tau}) + 3(e^{-\tau} - e^{-2\tau}) + 2\!\left(\frac{1}{2} - e^{-\tau} + \frac{1}{2}e^{-2\tau}\right) = 1.
$$

Before $t = 2$, $x = 0$ satisfies the homogeneous equation with zero forcing. The piecewise trajectory therefore satisfies the ODE and initial conditions on both intervals.

## Partial fractions and checks

After isolating $Y(s)$ as a proper rational function (possibly multiplied by delay exponentials $e^{-as}$), factor its denominator completely and decompose into elementary fractions. For distinct linear factors $\frac{N(s)}{\prod_k (s - r_k)} = \sum_k \frac{A_k}{s - r_k}$, each residue follows by clearing denominators and evaluating at $s = r_k$, or by equating polynomial coefficients. A pole at $s = 0$ ($1/s$) yields a constant steady-state term, whereas poles at $s = -a$ ($1/(s + a)$) produce decaying exponentials $e^{-at}$. Keep all initial-value terms inside the numerator of $Y(s)$ until the algebraic isolation is complete.

Before accepting any inverse Laplace transform, verify four checks:

- The solution matches the stated initial value $y(0)$ and, for second-order problems, the stated initial slope $y'(0)$.
- Direct substitution into the original differential equation recovers the stated forcing on every time interval.
- Any delayed forcing produces a response that stays zero before the switch and satisfies the appropriate continuity across the switch.
- The long-time limit agrees with the pole locations and with any constant-forcing steady state.

## Limits of this lesson

The examples use ordinary step forcing and constant-coefficient equations. They do not introduce Dirac impulses, convolution integrals, Fourier series, or transfer-function analysis. Those topics appear in the broader 18.03SC unit; the companion week-6 reading on impulse response, convolution and transfer functions introduces the delta function, convolution and transfer functions, while Fourier series remain limited to the week-3 harmonic example. All variables here are mathematical teaching examples, not fitted models of a real device or organism.
