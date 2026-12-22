# Derivatives of inverse functions, exponentials and logarithms

The [implicit-differentiation lesson](08-composite-implicit-and-related-rates.md) differentiated equations that relate $x$ and $y$ without solving for $y$. The same idea gives derivatives for functions defined as inverses: the natural logarithm undoes the exponential, arcsine undoes sine, and a cube-root-like function can undo a polynomial even without an elementary formula. This lesson derives the inverse-function rule, then uses it for logarithms, general exponentials and inverse trigonometric functions. It adds **logarithmic differentiation** for products, quotients and variable powers, and checks results numerically. All functions and data are synthetic mathematical constructions.

The [MIT OCW 18.01SC Single Variable Calculus (Fall 2010) Unit 1](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/1.-differentiation/) places implicit differentiation and inverse functions, the derivative of $a^x$, the exponential and its inverse, other exponential functions and a limit involving $e$ together in Part B (Sessions 13–20). This lesson follows that grouping within the local implicit-differentiation week. It uses 18.01SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Apply the inverse-function rule $(f^{-1})'(b) = 1 / f'(a)$, where $f(a) = b$, including at points where the inverse has no closed formula, and state when the inverse is differentiable.
2. Differentiate $\ln x$, logarithms in other bases, $a^x$, and arcsine and arctangent, and use the chain rule with them.
3. Use logarithmic differentiation for products, quotients and variable exponents, evaluate the limit that defines $e$, and use a logarithmic derivative to estimate a sensitivity.

## The inverse-function rule

If $f$ is differentiable and strictly monotone (strictly increasing or strictly decreasing) on an open neighborhood of $a$ with $f(a) = b$ and $f'(a) \ne 0$, then $f$ admits a local differentiable inverse $g = f^{-1}$ near $b$ satisfying $g(f(x)) = x$. Differentiating this identity by the chain rule yields

$$
\frac{d}{dx}\bigl[g(f(x))\bigr] = 1
\implies g'(f(x))\,f'(x) = 1
\implies g'(b) = \bigl(f^{-1}\bigr)'(b) = \frac{1}{f'(a)}, \qquad f(a) = b,\; f'(a) \ne 0.
$$

Geometrically, reflecting the graph of $f$ across the diagonal $y = x$ swaps horizontal and vertical increments ($\Delta x \leftrightarrow \Delta y$), turning a nonzero slope $m$ into $1/m$. Where $f'(a) = 0$, the reflected tangent becomes vertical and $g = f^{-1}$ fails to be differentiable at $b = f(a)$.

**Synthetic example.** Consider $f(x) = x^3 + x$. Because $f'(x) = 3x^2 + 1 \ge 1 > 0$ everywhere, $f$ is strictly increasing and globally invertible on $\mathbb{R}$. Even without writing out a closed cubic-root formula for $g = f^{-1}$, noting that $f(1) = 1^3 + 1 = 2$ and $f'(1) = 4$ gives g′(2) = 1/f′(1) = 1/4 = **0.25**. As a direct numerical check, solving $x^3 + x = 2.001$ by bisection yields x ≈ 1.000250, confirming that $g$ changes by about $0.000250$ per $0.001$ increment in $b$.

## Logarithms and exponentials

Let $y = \ln x$ for $x > 0$, defined as the inverse of $e^y = x$. Differentiating $e^y = x$ implicitly with respect to $x$ gives $e^y \frac{dy}{dx} = 1$, hence $\frac{dy}{dx} = \frac{1}{e^y} = \frac{1}{x}$. For $x < 0$, the chain rule applied to $\ln(-x)$ yields $\frac{-1}{-x} = \frac{1}{x}$ as well:

$$
\frac{d}{dx}\ln x = \frac{1}{x} \quad (x > 0),
\qquad
\frac{d}{dx}\ln|x| = \frac{1}{x} \quad (x \ne 0),
\qquad
\frac{d}{dx}\ln u(x) = \frac{u'(x)}{u(x)} \quad (u(x) > 0).
$$

For example, $\frac{d}{dx}\ln(x^2 + 1) = \frac{2x}{x^2 + 1}$, which is **0.8** at x = 2.

For any positive base $a > 0$ ($a \ne 1$), rewriting $a^x = e^{x \ln a}$ and $\log_a x = \frac{\ln x}{\ln a}$ immediately gives both general rules:

$$
\frac{d}{dx} a^x = \frac{d}{dx} e^{x \ln a} = a^x \ln a,
\qquad
\frac{d}{dx}\log_a x = \frac{1}{x \ln a} \qquad (x > 0).
$$

At $x = 3$, $\left.\frac{d}{dx} 2^x\right|_{x=3} = 2^3 \ln 2 =$ 8 ln 2 = **5.545**. Because $\ln 2 \approx 0.6931 < 1$, $2^x$ grows more slowly than $e^x$ at the same vertical value; $e$ is the unique base for which $\ln a = 1$ and the exponential equals its own derivative.

**The limit that defines $e$.** Since $\ln x$ is differentiable at $x = 1$ with derivative $1$, the difference quotient satisfies

$$
\lim_{h \to 0} \frac{\ln(1 + h) - \ln 1}{h} = \lim_{h \to 0} \frac{\ln(1 + h)}{h} = 1.
$$

Setting $h = 1/n$ with $n \to \infty$ gives $\lim_{n \to \infty} n\ln\!\left(1 + \frac{1}{n}\right) = \lim_{n \to \infty} \ln\!\left(1 + \frac{1}{n}\right)^n = 1$, and continuity of the exponential function yields

$$
\lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^n = e \approx 2.71828.
$$

Convergence is slow—only $O(1/n)$, with leading shortfall $e - (1 + 1/n)^n \approx \frac{e}{2n}$. At $n = 100$, the value is **2.7048**, short of e by 0.0135, closely matching the asymptotic estimate $\frac{e}{200} \approx 0.0136$.

## Inverse trigonometric functions

Because $\sin y$ is periodic and not one-to-one on $\mathbb{R}$, the principal inverse $y = \arcsin x$ is defined on $[-1, 1]$ with restricted range $-\frac{\pi}{2} \le y \le \frac{\pi}{2}$, where $\cos y \ge 0$. Differentiating $\sin y = x$ implicitly gives $\cos y \cdot y' = 1$, and substituting $\cos y = +\sqrt{1 - \sin^2 y} = \sqrt{1 - x^2}$ produces

$$
\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1 - x^2}}, \qquad -1 < x < 1.
$$

At $x = 0.6$, $\sqrt{1 - 0.36} = 0.8$, so the derivative is 1/0.8 = **1.25**. As $x \to \pm 1$, the denominator vanishes and the tangent line to $\arcsin x$ becomes vertical.

Similarly, restricting $\tan y$ to $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ defines $y = \arctan x$ on all of $\mathbb{R}$. Implicitly differentiating $\tan y = x$ gives $\sec^2 y \cdot y' = 1$, and using the Pythagorean identity $\sec^2 y = 1 + \tan^2 y = 1 + x^2$ yields

$$
\frac{d}{dx}\arctan x = \frac{1}{1 + x^2}, \qquad x \in \mathbb{R},
$$

which equals $0.5$ at $x = 1$. The range restriction is an essential part of the definition: selecting a different branch where $\cos y \le 0$ flips the sign of $\sqrt{1 - x^2}$ and reverses the derivative of arcsine.

## Logarithmic differentiation

Taking natural logarithms converts products into sums, quotients into differences, and exponents into multipliers. Whenever $y(x) > 0$, differentiating $\ln y(x)$ yields $\frac{y'(x)}{y(x)}$, so multiplying through by $y(x)$ recovers $y'(x)$ cleanly:

$$
y'(x) = y(x)\,\frac{d}{dx}\bigl[\ln y(x)\bigr].
$$

**Variable exponent.** For $y = x^x$ ($x > 0$), neither the constant-exponent power rule nor the constant-base exponential rule applies because both base and exponent vary. Taking logarithms gives $\ln y = x \ln x$, and differentiating via the product rule yields

$$
\frac{y'}{y} = (1)\ln x + x\left(\frac{1}{x}\right) = \ln x + 1
\implies y' = x^x(\ln x + 1).
$$

At $x = 2$, this evaluates to 4(ln 2 + 1) = **6.773**.

**Product and quotient.** For $y(x) = \frac{(x + 1)^2\sqrt{x + 3}}{(x + 2)^3}$ at $x = 1$, direct substitution gives $y(1) = \frac{4 \times 2}{27} \approx 0.2963$. Taking $\ln y = 2\ln(x + 1) + \frac{1}{2}\ln(x + 3) - 3\ln(x + 2)$ and differentiating term by term gives

$$
\frac{y'(x)}{y(x)} = \frac{2}{x + 1} + \frac{1}{2(x + 3)} - \frac{3}{x + 2}.
$$

At $x = 1$, $\frac{y'(1)}{y(1)} = 1 + 0.125 - 1 = 0.125$, so $y'(1) =$ 0.2963 × 0.125 = **0.0370**. Each factor contributes one simple rational term, avoiding nested product-and-quotient algebra.

**Logarithmic derivatives as sensitivities.** The ratio $\frac{y'}{y} = \frac{d(\ln y)}{dx}$ measures the relative rate of change per unit $x$. Conversely, for $\mathrm{pH}(c) = -\log_{10} c = -\frac{\ln c}{\ln 10}$, differentiating gives

$$
\frac{d\,\mathrm{pH}}{dc} = -\frac{1}{c \ln 10}
\implies \Delta\mathrm{pH} \approx -\frac{1}{\ln 10}\,\frac{\Delta c}{c}.
$$

A synthetic $10\%$ increase in $c$ ($\Delta c / c = 0.10$) lowers pH by about 0.043 in this linear estimate, compared with the exact change $-\log_{10} 1.1 \approx -0.041$. The differential estimate is tight for small relative perturbations and degrades as $|\Delta c / c|$ grows.

## Common mistakes

- Writing $(f^{-1})'(b) = 1 / f'(b)$ instead of $1 / f'(a)$ with $a = f^{-1}(b)$.
- Dropping the chain factor in logarithmic derivatives: $\frac{d}{dx}\ln(3x) = \frac{3}{3x} = \frac{1}{x}$, not $\frac{1}{3x}$.
- Misapplying the power rule to $a^x$ and writing $x \cdot a^{x - 1}$ instead of $a^x \ln a$.
- Ignoring the range restriction that defines the principal branch of $\arcsin x$ and sets the sign of $\sqrt{1 - x^2}$.
- Applying the power rule to a variable exponent such as $x^x$.
- Taking $\ln y$ where $y$ can vanish or turn negative without using absolute values $|y|$ on open nonzero intervals.
- Treating $(1 + 1/n)^n$ at moderate $n$ as already equal to $e$.

## Worked example

**Problem.** The synthetic function $f(x) = x^3 + 2x$ has inverse $g = f^{-1}$. Find $g'(3)$. Then, for $y = x^x$, evaluate $y'(3)$, and compare the linear estimate with the exact $\mathrm{pH}$ shift for a synthetic $25\%$ increase in concentration $c$.

**Step 1: inverse slope.** Because $f'(x) = 3x^2 + 2 \ge 2 > 0$, $f$ is strictly increasing, and $f(1) = 1^3 + 2(1) = 3$. Applying the inverse-function rule gives

$$
g'(3) = \frac{1}{f'(1)} = \frac{1}{3(1)^2 + 2} = \frac{1}{5} = 0.2.
$$

**Step 2: variable power.** Using $y'(x) = x^x(\ln x + 1)$ at $x = 3$ gives

$$
y'(3) = 3^3(\ln 3 + 1) \approx 27(1.0986 + 1) = 56.66,
$$

yielding 27(1.0986 + 1) = 56.66.

**Step 3: sensitivity.** For $\frac{\Delta c}{c} = 0.25$, the linear estimate and exact logarithmic shift are

$$
\Delta\mathrm{pH}_{\text{lin}} = -\frac{0.25}{\ln 10} \approx -0.109,
\qquad
\Delta\mathrm{pH}_{\text{exact}} = -\log_{10}(1.25) \approx -0.097.
$$

Thus the linear estimate overstates the change by about 12%, because a $25\%$ perturbation is no longer small.

**Step 4: numerical check.** A central finite difference of $x^x$ with step $h = 10^{-5}$ reproduces $56.66$ at $x = 3$. Solving $x^3 + 2x = 3.001$ by bisection gives an increment $\Delta x \approx 0.0002$ per $0.001$ step in $b$, matching $g'(3) = 0.2$.

## Limits of this lesson

All functions and data are synthetic. The lesson assumes differentiable, strictly monotone functions near the evaluation points, real-valued logarithms, and the principal branches of arcsine and arctangent. Hyperbolic functions, the axiomatic construction of $e^x$ and $\ln x$, complex logarithms, and multivariable inverse-function theorems are not developed here. Practice checks selected numerical values and interpretations; it does not grade a written derivation. The $\mathrm{pH}$ example illustrates a mathematical logarithmic sensitivity, not a laboratory procedure. Original explanation and examples were developed with substantial AI assistance. The course remains partial, unreviewed and formative-only.
