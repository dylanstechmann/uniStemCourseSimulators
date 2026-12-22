# Trigonometric integrals, trigonometric substitution and completing the square

The [integration-methods lesson](07-integration-methods-and-domain-checks.md) chose substitution, parts or partial fractions from an integrand's structure, and it stated that it gave no catalog of trigonometric substitutions. This lesson fills that gap with three connected tools. Powers of sine and cosine are integrated by saving one factor or by halving the angle. Radicals such as $\sqrt{a^2 - x^2}$ are removed by substituting a trigonometric function whose Pythagorean identity collapses the radical. A general quadratic is reduced to one of those canonical forms by completing the square. Each result is checked by differentiation, by geometry or numerically. All functions and intervals are synthetic mathematical constructions.

The [MIT OCW 18.01SC Single Variable Calculus (Fall 2010) Unit 4 Part A](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-4-techniques-of-integration/part-a-trigonometric-powers-trigonometric-substitution-and-completing-the-square/) groups odd and even powers of sine and cosine, integrals of secant and its relatives, trigonometric substitution and completing the square before partial fractions and integration by parts. This lesson follows that grouping within the local week-2 methods block. It uses 18.01SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Integrate products of powers of sine and cosine by the odd-power substitution or by half-angle reduction, and integrate tangent and secant forms.
2. Choose and carry out a sine, tangent or secant substitution for the square root of a quadratic, convert the bounds, and return to $x$ with a reference triangle and the correct branch.
3. Complete the square to reduce a general quadratic to an arctangent or arcsine form, and check results by differentiation, geometry or numerical integration.

## Powers of sine and cosine

For $\int \sin^m x \cos^n x\,dx$, look first for an **odd exponent**. Split off one factor of the odd-powered function to form $du$, convert the remaining even power via $\sin^2 x + \cos^2 x = 1$, and substitute for the other function.

**Odd example.** In $\int_0^{\pi/2} \sin^3 x \cos^2 x\,dx$, the sine exponent $m = 3$ is odd. Rewrite $\sin^3 x = (1 - \cos^2 x)\sin x$ and set $u = \cos x$, so $du = -\sin x\,dx$ and the bounds transform from $x = 0, \frac{\pi}{2}$ to $u = 1, 0$:

$$
\begin{aligned}
\int_0^{\pi/2} \sin^3 x \cos^2 x\,dx
&= \int_1^0 -(1 - u^2) u^2\,du
= \int_0^1 \bigl(u^2 - u^4\bigr)\,du \\
&= \left[\frac{u^3}{3} - \frac{u^5}{5}\right]_0^1
= \frac{1}{3} - \frac{1}{5} = \frac{2}{15} \approx 0.1333.
\end{aligned}
$$

The saved factor $\sin x\,dx$ is exactly what $-du$ requires; without it, the substitution would leave an unmatched radical.

When **both exponents are even**, no odd factor can be saved. Lower the powers using the half-angle (power-reduction) identities:

$$
\sin^2 x = \frac{1 - \cos(2x)}{2},
\qquad
\cos^2 x = \frac{1 + \cos(2x)}{2},
\qquad
\sin x \cos x = \frac{1}{2}\sin(2x).
$$

**Even examples.** Over $[0, \pi]$, $\cos(2x)$ integrates to zero across one complete period, leaving

$$
\int_0^\pi \sin^2 x\,dx
= \int_0^\pi \frac{1 - \cos(2x)}{2}\,dx
= \left[\frac{x}{2} - \frac{\sin(2x)}{4}\right]_0^\pi = \frac{\pi}{2}.
$$

For $\int_0^{\pi/2} \sin^2 x \cos^2 x\,dx$, apply $\sin x\cos x = \frac{1}{2}\sin(2x)$ first and then halve the power once more:

$$
\begin{aligned}
\int_0^{\pi/2} \sin^2 x \cos^2 x\,dx
&= \frac{1}{4}\int_0^{\pi/2} \sin^2(2x)\,dx
= \frac{1}{4}\int_0^{\pi/2} \frac{1 - \cos(4x)}{2}\,dx \\
&= \frac{1}{8}\left[x - \frac{\sin(4x)}{4}\right]_0^{\pi/2}
= \frac{\pi}{16} \approx 0.1963.
\end{aligned}
$$

Each half-angle step cuts an even exponent in half while doubling the frequency, so the reduction always terminates.

## Tangent and secant

Two foundational antiderivatives arise from logarithmic substitution. Writing $\tan x = \frac{\sin x}{\cos x}$ with $u = \cos x$ ($du = -\sin x\,dx$), and multiplying $\sec x$ by $\frac{\sec x + \tan x}{\sec x + \tan x}$ so the numerator equals $\frac{d}{dx}(\sec x + \tan x)$, give

$$
\begin{aligned}
\int \tan x\,dx &= -\ln|\cos x| + C, \\
\int \sec x\,dx &= \int \frac{\sec^2 x + \sec x \tan x}{\sec x + \tan x}\,dx = \ln|\sec x + \tan x| + C.
\end{aligned}
$$

Evaluating both over $\left[0, \frac{\pi}{4}\right]$ (strictly away from the poles at $\pm\frac{\pi}{2}$) yields

$$
\begin{aligned}
\int_0^{\pi/4} \tan x\,dx &= -\ln\frac{1}{\sqrt{2}} = \ln\sqrt{2} \approx 0.3466, \\
\int_0^{\pi/4} \sec x\,dx &= \ln\bigl(\sqrt{2} + 1\bigr) - \ln(1 + 0) = \ln(1 + \sqrt{2}) \approx 0.8814.
\end{aligned}
$$

Products of tangent and secant follow the same factor-saving strategy using $d(\tan x) = \sec^2 x\,dx$ and $d(\sec x) = \sec x \tan x\,dx$. Setting $u = \tan x$ converts

$$
\int_0^{\pi/4} \sec^2 x \tan x\,dx = \int_0^1 u\,du = \left[\frac{u^2}{2}\right]_0^1 = \frac{1}{2}.
$$

Differentiation checks are immediate: $\frac{d}{dx}\bigl(-\ln|\cos x|\bigr) = \frac{\sin x}{\cos x} = \tan x$ wherever $\cos x \ne 0$. That domain condition is essential: any interval containing $\frac{\pi}{2}$ crosses a vertical asymptote and requires the improper-integral limit analysis of week 3.

## Trigonometric substitution

A radical of a quadratic resists direct $u$-substitution when no linear derivative factor sits outside the root. Choose $x(\theta)$ so a Pythagorean identity eliminates the square root on a restricted one-to-one branch:

| Radical | Substitution | Identity used | Principal range of $\theta$ |
| --- | --- | --- | --- |
| $\sqrt{a^2 - x^2}$ | $x = a\sin\theta$ | $1 - \sin^2\theta = \cos^2\theta$ | $-\frac{\pi}{2} \le \theta \le \frac{\pi}{2}$ |
| $\sqrt{a^2 + x^2}$ | $x = a\tan\theta$ | $1 + \tan^2\theta = \sec^2\theta$ | $-\frac{\pi}{2} < \theta < \frac{\pi}{2}$ |
| $\sqrt{x^2 - a^2}$ | $x = a\sec\theta$ | $\sec^2\theta - 1 = \tan^2\theta$ | $0 \le \theta < \frac{\pi}{2}$ for $x \ge a$ |

The $\theta$ ranges are chosen so the map is invertible and the positive square root simplifies without an absolute-value sign ambiguity: on $-\frac{\pi}{2} \le \theta \le \frac{\pi}{2}$, $\cos\theta \ge 0$, so $\sqrt{a^2 - a^2\sin^2\theta} = a|\cos\theta| = a\cos\theta$ (for $a > 0$).

**Sine substitution and a geometric check.** For $\int_0^3 \sqrt{9 - x^2}\,dx$, set $x = 3\sin\theta$, $dx = 3\cos\theta\,d\theta$, with $\theta$ running from $0$ ($x = 0$) to $\frac{\pi}{2}$ ($x = 3$):

$$
\int_0^3 \sqrt{9 - x^2}\,dx
= \int_0^{\pi/2} (3\cos\theta)(3\cos\theta\,d\theta)
= 9\int_0^{\pi/2} \cos^2\theta\,d\theta
= 9\cdot\frac{\pi}{4} = \frac{9\pi}{4} \approx 7.069.
$$

Because $y = \sqrt{9 - x^2}$ on $[0, 3]$ traces the first-quadrant quarter-circle of radius $3$, its exact geometric area is $\frac{1}{4}\pi(3^2) = \frac{9\pi}{4}$, independently confirming the substitution.

**Tangent substitution.** For $\int_0^1 \frac{dx}{(1 + x^2)^{3/2}}$, set $x = \tan\theta$, $dx = \sec^2\theta\,d\theta$, with $\theta \in \left[0, \frac{\pi}{4}\right]$ and $\sqrt{1 + x^2} = \sec\theta > 0$:

$$
\int_0^1 \frac{dx}{(1 + x^2)^{3/2}}
= \int_0^{\pi/4} \frac{\sec^2\theta}{\sec^3\theta}\,d\theta
= \int_0^{\pi/4} \cos\theta\,d\theta
= \bigl[\sin\theta\bigr]_0^{\pi/4} = \frac{\sqrt{2}}{2} \approx 0.7071.
$$

The parameterized version $\int \frac{d\,dx}{(x^2 + d^2)^{3/2}}$ arises when summing inverse-square projections along a line at perpendicular distance $d > 0$; over $-1 \le x \le 1$ with $d = 1$, symmetry doubles the $[0, 1]$ result to $\frac{2}{\sqrt{2}} \approx 1.414$.

**Secant substitution.** For $\int_2^4 \frac{dx}{x\sqrt{x^2 - 4}}$, set $x = 2\sec\theta$, $dx = 2\sec\theta\tan\theta\,d\theta$, and $\sqrt{x^2 - 4} = 2\tan\theta$ on $0 \le \theta < \frac{\pi}{2}$, with bounds $\theta(2) = 0$ and $\theta(4) = \frac{\pi}{3}$:

$$
\int_2^4 \frac{dx}{x\sqrt{x^2 - 4}}
= \int_0^{\pi/3} \frac{2\sec\theta\tan\theta}{(2\sec\theta)(2\tan\theta)}\,d\theta
= \int_0^{\pi/3} \frac{1}{2}\,d\theta
= \frac{\pi}{6} \approx 0.5236.
$$

Although the integrand becomes unbounded as $x \to 2^+$, the cancellation of $\tan\theta$ reveals that this endpoint singularity is integrable, yielding the finite value $\frac{\pi}{6}$.

**Returning to $x$.** For an indefinite integral, draw a right reference triangle encoding the substitution. With $x = a\sin\theta$, the opposite leg is $x$, the hypotenuse is $a$, and the adjacent leg is $\sqrt{a^2 - x^2}$, so $\cos\theta = \frac{\sqrt{a^2 - x^2}}{a}$ and $\tan\theta = \frac{x}{\sqrt{a^2 - x^2}}$ follow immediately. For a definite integral, converting the bounds to $\theta$ as above avoids back-substitution altogether.

## Completing the square

Any quadratic containing a linear term reduces to a sum or difference of squares after completing the square:

$$
\begin{aligned}
x^2 + 4x + 13 = (x + 2)^2 + 9 &\implies \int_{-2}^1 \frac{dx}{x^2 + 4x + 13}
= \left[\frac{1}{3}\arctan\!\left(\frac{x + 2}{3}\right)\right]_{-2}^1
= \frac{1}{3}\arctan(1) = \frac{\pi}{12} \approx 0.2618, \\
5 + 4x - x^2 = 9 - (x - 2)^2 &\implies \int_2^{3.5} \frac{dx}{\sqrt{5 + 4x - x^2}}
= \left[\arcsin\!\left(\frac{x - 2}{3}\right)\right]_2^{3.5}
= \arcsin(0.5) = \frac{\pi}{6}.
\end{aligned}
$$

The linear shift $u = x + 2$ or $u = x - 2$ is an ordinary substitution with $du = dx$. Always factor out a negative leading coefficient before completing the square, and verify that the expression under a square root stays strictly positive on the interior of the integration interval — here $9 - (x - 2)^2 > 0$ on $(-1, 5)$, which comfortably contains $[2, 3.5]$.

## Common mistakes

- Forgetting to split off one factor in the odd-power method, leaving no $du$ for substitution.
- Using half-angle identities with swapped signs: remember $\sin^2 x = \frac{1 - \cos(2x)}{2}$ and $\cos^2 x = \frac{1 + \cos(2x)}{2}$.
- Writing $\sqrt{\cos^2\theta} = \cos\theta$ without verifying that $\theta$ lies in a branch where $\cos\theta \ge 0$.
- Converting the integrand and differential to $\theta$ while accidentally retaining the original $x$-bounds.
- Choosing $x = a\sin\theta$ for $\sqrt{a^2 + x^2}$, which yields $\sqrt{1 + \sin^2\theta}$ and fails to collapse the radical.
- Completing the square incorrectly when the coefficient of $x^2$ is not $+1$.
- Integrating $\tan x$ or $\sec x$ across $\frac{\pi}{2}$ as though the antiderivative were continuous there.

## Worked example

**Problem.** Evaluate $\int_0^{1.5} \frac{x^2}{\sqrt{9 - x^2}}\,dx$ exactly and check the result numerically.

**Step 1: choose the substitution.** The radical has the form $\sqrt{a^2 - x^2}$ with $a = 3$, so set $x = 3\sin\theta$, $dx = 3\cos\theta\,d\theta$, and $\sqrt{9 - x^2} = 3\cos\theta$ on $\theta \in \left[0, \frac{\pi}{2}\right]$.

**Step 2: convert the bounds.** At $x = 0$, $\sin\theta = 0 \implies \theta = 0$. At $x = 1.5$, $\sin\theta = \frac{1.5}{3} = 0.5 \implies \theta = \frac{\pi}{6}$.

**Step 3: simplify and integrate.** Substituting into the integral cancels $3\cos\theta$ and leaves an even sine power, evaluated via half-angle reduction:

$$
\begin{aligned}
\int_0^{1.5} \frac{x^2}{\sqrt{9 - x^2}}\,dx
&= \int_0^{\pi/6} \frac{9\sin^2\theta}{3\cos\theta}\cdot (3\cos\theta\,d\theta)
= 9\int_0^{\pi/6} \sin^2\theta\,d\theta \\
&= 9\int_0^{\pi/6} \frac{1 - \cos(2\theta)}{2}\,d\theta
= 9\left[\frac{\theta}{2} - \frac{\sin(2\theta)}{4}\right]_0^{\pi/6} \\
&= 9\left(\frac{\pi}{12} - \frac{\sqrt{3}}{8}\right) \approx 0.4076.
\end{aligned}
$$

**Step 4: numerical check.** A midpoint Riemann sum with $200{,}000$ panels yields $0.407637$, agreeing with $9\left(\frac{\pi}{12} - \frac{\sqrt{3}}{8}\right)$ to six significant digits. Because the integrand is positive, vanishes at $x = 0$, and rises to $\frac{2.25}{\sqrt{6.75}} \approx 0.866$ at $x = 1.5$, a value near $0.41$ on an interval of width $1.5$ passes an immediate scale check.

## Limits of this lesson

All integrands and intervals are synthetic. The lesson covers the three standard substitutions, low powers of sine, cosine, tangent and secant, and completing the square. It does not develop reduction formulas for high powers, the Weierstrass $t = \tan(x/2)$ substitution, hyperbolic substitutions or integrands without elementary antiderivatives. Practice checks selected numerical values and method choices; it does not grade a written derivation, a reference triangle or the branch argument. Original explanation and examples were developed with substantial AI assistance. The course remains partial, unreviewed and formative-only.
