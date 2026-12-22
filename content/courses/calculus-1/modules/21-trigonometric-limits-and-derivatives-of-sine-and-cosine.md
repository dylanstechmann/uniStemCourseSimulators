# Trigonometric limits and the derivatives of sine and cosine

The [derivative-rules lesson](02-derivative-rules-and-chain-rule.md) built a toolbox for products, quotients and nested functions, and the [limits lesson](07-limits-continuity-and-derivative-definition.md) defined the derivative as a limit of difference quotients. Neither differentiated a sine or a cosine, yet oscillating quantities such as pulsatile flow, a breathing signal or a vibrating sensor are modeled with them. Their derivatives need two special limits that cannot be found by substituting the limit point. This lesson proves those limits with the squeeze theorem, derives the derivatives of sine, cosine and tangent, and uses them to read the slope of a sinusoidal signal. Angles are in radians throughout, and every signal here is synthetic.

[MIT OCW 18.01SC Single Variable Calculus (Fall 2010), Unit 1 Part A](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/1.-differentiation/part-a-definition-and-basic-rules/) has sessions titled "Derivatives of Sine and Cosine" and "Limits of Sine and Cosine". The [Harvard Math 1a (Spring 2005) calendar](https://abel.math.harvard.edu/archive/1a_spring_05/calendar_mwf.html) has meetings on "Calculating Limits using the Limit Laws" and "Derivatives of Trigonometric Functions". Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Prove and use the limits of $\frac{\sin h}{h}$ and $\frac{\cos h - 1}{h}$ with the squeeze theorem, and evaluate related trigonometric limits.
2. Differentiate sine, cosine and tangent, alone and combined through the product, quotient and chain rules.
3. Interpret the derivative of a sinusoidal model: its largest slope, its zero-slope points, the oscillator relation $x'' = -\omega^2 x$, the factor that radians introduce, and the small-angle approximation.

## Why sine needs two special limits

Applying the angle-addition identity $\sin(x + h) = \sin x\cos h + \cos x\sin h$ reorganizes the difference quotient of $\sin x$ into two $x$-independent quotients:

$$
\frac{\sin(x + h) - \sin x}{h}
= \frac{\sin x\cos h + \cos x\sin h - \sin x}{h}
= \sin x \cdot \frac{\cos h - 1}{h} + \cos x \cdot \frac{\sin h}{h}.
$$

Thus the derivative of sine exists at every $x \in \mathbb{R}$ once both fundamental limits as $h \to 0$ are established. Direct substitution $h = 0$ yields the indeterminate form $0/0$ for each quotient, so numerical exploration motivates the conjecture first:

| h | (sin h)/h | (cos h − 1)/h |
| ---: | ---: | ---: |
| 0.5 | 0.9589 | −0.2448 |
| 0.1 | 0.9983 | −0.0500 |
| 0.01 | 0.99998 | −0.0050 |
| 0.001 | 0.9999998 | −0.0005 |

The first column appears to approach $1$ and the second $0$. A table motivates a conjecture, though; a mathematical proof requires an inequality argument.

## The squeeze theorem

Suppose $g(h) \le f(h) \le k(h)$ holds on a punctured neighborhood $0 < |h - a| < \delta$ of $a$, and both outer functions share the same limit $L$:

$$
g(h) \le f(h) \le k(h) \quad \text{and} \quad \lim_{h \to a} g(h) = \lim_{h \to a} k(h) = L
\implies \lim_{h \to a} f(h) = L.
$$

The squeeze theorem converts a tricky indeterminate limit into two simpler limits whose values agree.

## The limit of $(\sin h)/h$

For an acute radian angle $0 < \theta < \frac{\pi}{2}$ on the unit circle, compare three nested planar regions: the inscribed right triangle of area $\frac{1}{2}\sin\theta$, the circular sector of central angle $\theta$ and area $\frac{1}{2}\theta$, and the circumscribed right triangle of area $\frac{1}{2}\tan\theta$. Area monotonicity gives

$$
\frac{1}{2}\sin\theta < \frac{1}{2}\theta < \frac{1}{2}\tan\theta
\implies \sin\theta < \theta < \frac{\sin\theta}{\cos\theta}.
$$

Dividing by $\sin\theta > 0$ yields $1 < \frac{\theta}{\sin\theta} < \frac{1}{\cos\theta}$, and taking reciprocals reverses the inequalities:

$$
\cos\theta < \frac{\sin\theta}{\theta} < 1, \qquad 0 < \theta < \frac{\pi}{2}.
$$

Because $\cos\theta$ and $\frac{\sin\theta}{\theta}$ are both even functions ($\frac{\sin(-\theta)}{-\theta} = \frac{\sin\theta}{\theta}$), the same double inequality holds for all $0 < |\theta| < \frac{\pi}{2}$ (equivalently $\cos h < \frac{\sin h}{h} < 1$ for $0 < |h| < \frac{\pi}{2}$). Since $\lim_{\theta \to 0} \cos\theta = 1$ by continuity, the squeeze theorem proves the fundamental trigonometric limit:

$$
\lim_{\theta \to 0} \frac{\sin\theta}{\theta} = 1.
$$

At $h = 0.5$, the squeeze bounds are cos 0.5 = 0.8776 and $1$, and (sin 0.5)/0.5 = 0.9589 sits cleanly between them. Because the sector area formula $\frac{1}{2}\theta$ holds exclusively when $\theta$ is measured in radians, this limit—and every trigonometric derivative built on it—depends on radian measure.

## The limit of $(\cos h - 1)/h$

Multiplying numerator and denominator by the conjugate $\cos h + 1$ converts $1 - \cos^2 h$ into $\sin^2 h$:

$$
\frac{\cos h - 1}{h}
= \frac{\cos^2 h - 1}{h(\cos h + 1)}
= \frac{-\sin^2 h}{h(\cos h + 1)}
= -\left(\frac{\sin h}{h}\right)\left(\frac{\sin h}{\cos h + 1}\right)
\longrightarrow -1 \cdot \frac{0}{2} = 0
\qquad (h \to 0).
$$

The same algebraic factorization resolves closely related trigonometric limits:

$$
\lim_{x \to 0} \frac{1 - \cos x}{x^2}
= \lim_{x \to 0} \left(\frac{\sin x}{x}\right)^2 \frac{1}{1 + \cos x}
= 1^2 \cdot \frac{1}{2} = \frac{1}{2},
$$

and at x = 0.1 the quotient is already 0.4996. Likewise, rescaling the variable inside $\sin(kx)$ matches the denominator to the argument:

$$
\lim_{x \to 0} \frac{\sin(3x)}{x} = \lim_{x \to 0} 3 \cdot \frac{\sin(3x)}{3x} = 3 \cdot 1 = 3,
$$

that is, sin(3x)/x = 3·sin(3x)/(3x) → 3·1 = 3.

## The derivatives

Substituting $\lim_{h \to 0}\frac{\cos h - 1}{h} = 0$ and $\lim_{h \to 0}\frac{\sin h}{h} = 1$ into the difference quotients of $\sin x$ and $\cos x$ yields both foundational derivatives:

$$
\frac{d}{dx}\sin x = \sin x \cdot 0 + \cos x \cdot 1 = \cos x,
$$

$$
\frac{d}{dx}\cos x
= \lim_{h \to 0} \frac{\cos x(\cos h - 1) - \sin x\sin h}{h}
= \cos x \cdot 0 - \sin x \cdot 1
= -\sin x.
$$

A numerical check at $x = 1\,\mathrm{rad}$ gives a central-difference slope of the sine of 0.540302, which equals cos 1. Applying the quotient rule to $\tan x = \frac{\sin x}{\cos x}$ wherever $\cos x \ne 0$ gives

$$
\frac{d}{dx}\tan x
= \frac{\cos x \cdot \cos x - \sin x \cdot (-\sin x)}{\cos^2 x}
= \frac{\cos^2 x + \sin^2 x}{\cos^2 x}
= \frac{1}{\cos^2 x} = \sec^2 x,
$$

which is 2 at x = π/4 because $\cos(\pi/4) = \frac{\sqrt{2}}{2}$.

For a general sinusoid with amplitude $A$, angular frequency $\omega$, and phase $\varphi$, the chain rule multiplies by the inner derivative $\omega$:

$$
\frac{d}{dt}\bigl[A\sin(\omega t + \varphi)\bigr] = A\omega\cos(\omega t + \varphi),
\qquad
\frac{d}{dt}\bigl[A\cos(\omega t + \varphi)\bigr] = -A\omega\sin(\omega t + \varphi).
$$

Higher angular frequency $\omega$ therefore produces proportionally steeper slopes.

## Slope and the oscillator relation

Consider a synthetic pulsatile flow $Q(t) = 5 + 2\sin\!\left(\frac{2\pi t}{0.8}\right)\,\mathrm{mL/s}$ with period $T = 0.8\,\mathrm{s}$ and angular frequency $\omega = \frac{2\pi}{0.8} \approx 7.854\,\mathrm{rad/s}$. Differentiating via the chain rule yields

$$
Q'(t) = 2\left(\frac{2\pi}{0.8}\right)\cos\!\left(\frac{2\pi t}{0.8}\right)
= \frac{4\pi}{0.8}\cos\!\left(\frac{2\pi t}{0.8}\right)
\approx 15.71\cos(7.854t)\,\mathrm{mL/s}^2,
$$

that is, $Q'(t)$ = 15.71 cos(7.854t) mL/s². The largest slope is Aω = 15.71 mL/s², attained at $t = 0\,\mathrm{s}$ and every $0.8\,\mathrm{s}$ thereafter as the flow crosses its baseline $5\,\mathrm{mL/s}$ upward. The slope vanishes at the peak (7 mL/s, at t = 0.2 s) and at the trough ($3\,\mathrm{mL/s}$, at $t = 0.6\,\mathrm{s}$). At $t = 0.1\,\mathrm{s}$, the flow is 6.41 mL/s and still rising at 11.11 mL/s².

Differentiating any sinusoid $x(t) = A\sin(\omega t)$ twice produces the defining harmonic-oscillator differential equation:

$$
x'(t) = A\omega\cos(\omega t),
\qquad
x''(t) = -A\omega^2\sin(\omega t) = -\omega^2 x(t).
$$

For $x(t) = 3\sin(2t)$ ($\omega = 2$), this reads x″ = −12 sin 2t = −4x. Acceleration always points back toward the equilibrium baseline in proportion to displacement, which characterizes simple harmonic oscillation; the [second-order systems lesson](../../differential-equations/modules/02-second-order-systems-and-mechanical-response.md) of the Differential Equations course solves this equation in general.

## Radians matter

If an angle $x$ is measured in degrees rather than radians, converting to radians writes $\sin(x^\circ) = \sin\!\left(\frac{\pi x}{180}\right)$, so the chain rule introduces the conversion factor $\frac{\pi}{180}$:

$$
\frac{d}{dx}\sin(x^\circ) = \frac{\pi}{180}\cos(x^\circ) \approx 0.01745\cos(x^\circ).
$$

At x = 30° the slope is 0.01511 per degree, not 0.866. Applying $\frac{d}{dx}\sin x = \cos x$ to degree inputs would be off by a factor of 57.3 ($\frac{180}{\pi} \approx 57.30$), and the unit-circle sector area $\frac{1}{2}\theta$ in the squeeze proof fails outside radian measure—this is why calculus standardizes on radians.

## The small-angle approximation

Because $\sin 0 = 0$ and $\left.\frac{d}{dx}\sin x\right|_{x=0} = \cos 0 = 1$, the tangent-line approximation at $x = 0$ gives

$$
\sin x \approx x \qquad (|x| \ll 1),
$$

an instance of local linearization from the [approximation lesson](12-local-approximations-newton-and-sensitivity.md). Since $\sin x = x - \frac{x^3}{6} + \cdots$, the leading relative error grows quadratically as $\frac{x - \sin x}{\sin x} \approx \frac{x^2}{6}$: its exact relative error is 0.67% at x = 0.2, 4.29% at x = 0.5 and 18.8% at x = 1.0, confirming that the approximation holds only for small radian angles.

## Common mistakes

- Using degrees where $\frac{d}{dx}\sin x = \cos x$ and $\lim_{\theta \to 0}\frac{\sin\theta}{\theta} = 1$ require radians.
- Writing $\frac{d}{dx}\cos x = +\sin x$, dropping the minus sign.
- Omitting the inner chain factor $\omega$, writing $\cos(\omega t)$ instead of $\omega\cos(\omega t)$ for $\frac{d}{dt}\sin(\omega t)$.
- Substituting $h = 0$ directly into $\frac{\sin h}{h}$, or "canceling" $\sin$ as if it were an algebraic factor.
- Invoking the squeeze theorem when the lower and upper bounding functions approach different limits.
- Differentiating $\sin^2 x$ as $2\cos x$ instead of $2\sin x\cos x$.

## Worked example

**Problem.** A synthetic sensor signal is $S(t) = 10 + 4\sin(0.5t - 0.6)$, with $t$ in seconds. Find $S'(t)$, the largest rate of change and when it occurs, $S'(2)$ and $S''(2)$, and verify the oscillator relation.

**Step 1: derivative.** Differentiating with the chain rule ($\omega = 0.5\,\mathrm{rad/s}$) gives

$$
S'(t) = 4(0.5)\cos(0.5t - 0.6) = 2\cos(0.5t - 0.6),
$$

written compactly as S′(t) = 4·0.5·cos(0.5t − 0.6) = 2 cos(0.5t − 0.6).

**Step 2: largest slope.** Because $\cos(0.5t - 0.6) \le 1$, the maximum slope $S' = 2$ occurs when $0.5t - 0.6 = 0$, so t = 1.2 s. At that crossing, $S(1.2) = 10$, the baseline.

**Step 3: slope at $2\,\mathrm{s}$.** Evaluating at $t = 2\,\mathrm{s}$ gives phase $0.5(2) - 0.6 = 0.4\,\mathrm{rad}$, so S′(2) = 2 cos 0.4 = 1.842.

**Step 4: curvature and oscillator check.** Differentiating once more gives

$$
S''(t) = -2(0.5)\sin(0.5t - 0.6) = -\sin(0.5t - 0.6) = -0.25\bigl(S(t) - 10\bigr).
$$

At $t = 2\,\mathrm{s}$, S″(2) = −sin 0.4 = −0.389. Since S(2) = 10 + 4 sin 0.4 = 11.558, the oscillator relation $S'' = -\omega^2(S - 10)$ with $\omega^2 = 0.25$ gives −0.25 × 1.558 = −0.389, matching identically.

**Step 5: numerical check and peak.** A central finite difference of $S$ with step $h = 10^{-5}$ at $t = 2\,\mathrm{s}$ gives 1.8421, confirming Step 3. The signal peaks at S = 14 where $\sin(0.5t - 0.6) = 1$ ($S' = 0$), at $0.5t - 0.6 = \frac{\pi}{2}$, i.e., t = 2(π/2 + 0.6) = 4.34 s.

## Limits of this lesson

All signals and flows are synthetic mathematical models. The squeeze argument for $\frac{\sin h}{h}$ relies on the area of a circular sector in radians, and a fully formal treatment, which defines sine by a power series or an integral, belongs beyond Calculus I. The lesson covers sinusoids of constant amplitude and frequency; damping, Fourier series and the derivatives of general periodic functions are not developed. Nothing here is a model of a real flow, sensor or measurement. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
