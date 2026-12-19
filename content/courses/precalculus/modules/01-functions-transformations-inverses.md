# Functions, Domains, Difference Quotients, Transformations, and Inverse Mappings

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no institutional credit, placement equivalency, or review claims.

## 1. Function Definitions, Natural Domains, and Composition

A real-valued function $f: D \to \mathbb{R}$ assigns exactly one real output $f(x)$ to every input $x$ in its domain $D \subseteq \mathbb{R}$. When a formula is stated without an explicit domain, its natural domain consists of all real numbers $x$ for which every algebraic operation produces a finite real number. Two primary algebraic restrictions govern precalculus domains: denominators cannot equal zero, and even-index radicands (such as $\sqrt{u}$) must satisfy $u \ge 0$ (or $u > 0$ when the radical appears in a denominator).

Given two functions $f$ and $g$, the composite function $(f \circ g)(x) = f(g(x))$ applies $g$ first and then $f$. An input $x$ belongs to $\operatorname{dom}(f \circ g)$ if and only if two conditions hold simultaneously: $x \in \operatorname{dom}(g)$ and $g(x) \in \operatorname{dom}(f)$. Simplifying the final algebraic expression for $f(g(x))$ never restores points excluded by the inner function $g$; domain constraints must always be evaluated prior to algebraic cancellation.

## 2. Difference Quotients as Secant Slopes

For any function $f$ defined at $x$ and $x + h$ with $h \neq 0$, the difference quotient

$$\frac{f(x + h) - f(x)}{h}$$

measures the exact slope of the secant line joining $(x, f(x))$ and $(x + h, f(x + h))$. Expanding and factoring out $h$ isolates the linear dependence on the step size $h$. For a general quadratic $f(x) = a x^2 + b x + c$,

$$\frac{f(x + h) - f(x)}{h} = \frac{a(x^2 + 2xh + h^2) + b(x + h) + c - (ax^2 + bx + c)}{h} = a(2x + h) + b.$$

For radical expressions $\sqrt{u(x)}$, multiplying numerator and denominator by the conjugate $\sqrt{u(x + h)} + \sqrt{u(x)}$ cancels the $h$ factor cleanly before any limiting analysis.

## 3. Coordinate Transformations and Inverse Functions

Starting from a parent graph $y = f(x)$, the transformed function

$$g(x) = a\,f\bigl(b(x - c)\bigr) + d$$

maps each parent point $(u, f(u))$ to $(x, y) = \left(\frac{u}{b} + c,\; a\,f(u) + d\right)$ when $b \neq 0$. Horizontal scaling ($1/|b|$) and reflection ($b < 0$) must be factored from the shift $c$ before applying the horizontal translation by $c$; otherwise, writing $bx - c_0$ shifts the graph by $c_0 / b$ rather than $c_0$. Vertical scaling by $|a|$ (with reflection across the $x$-axis if $a < 0$) precedes vertical translation by $d$.

A function $f: D \to R$ admits an inverse function $f^{-1}: R \to D$ if and only if $f$ is one-to-one on $D$ (passing the horizontal line test: $f(x_1) = f(x_2) \implies x_1 = x_2$). Geometrically, the graph of $f^{-1}$ is the reflection of $f$ across the line $y = x$, exchanging domain and range: $\operatorname{dom}(f^{-1}) = \operatorname{range}(f)$ and $\operatorname{range}(f^{-1}) = \operatorname{dom}(f)$. For a non-injective function such as $x^2$, restricting the domain to $[0, \infty)$ or $(-\infty, 0]$ creates a monotone branch on which an inverse exists.

## 4. Worked Example: Difference Quotient, Inverse, and Transformation

Consider $f(x) = 2x^2 - 3x + 5$, the fractional linear map $p(x) = \frac{3x + 2}{x - 4}$ ($x \neq 4$), and the shifted radical $h(u) = \sqrt{u - 3}$.

1. **Difference quotient of $f$ at $x = 5, h = 0.20$:** Using $a(2x + h) + b = 2(10 + 0.20) - 3 = 20.40 - 3 = 17.40$. Direct evaluation confirms $f(5.2) = 54.08 - 15.6 + 5 = 43.48$, $f(5) = 50 - 15 + 5 = 40$, and $(43.48 - 40)/0.20 = 17.40$.
2. **Inverse of $p(x)$ at $y = 7$:** Solving $7 = \frac{3x + 2}{x - 4}$ gives $7x - 28 = 3x + 2 \implies 4x = 30 \implies x = 7.50$. Checking $p(7.50) = 24.5 / 3.5 = 7$ confirms $p^{-1}(7) = 7.50$.
3. **Transformation domain:** For $T(x) = -3\sqrt{2(x - 1) - 3} + 4 = -3\sqrt{2x - 5} + 4$, requiring $2x - 5 \ge 0$ restricts the domain to $[2.5, \infty)$ with range $(-\infty, 4]$.

## 5. Model Assumptions and Scope Boundaries

All algebraic domains above assume real-valued outputs unless complex numbers are explicitly introduced. Difference quotients here evaluate secant slopes for nonzero step size $h \neq 0$; formal instantaneous derivatives and differential rules are deferred to `calculus-1`. All expressions are synthetic pedagogical examples establishing no institutional placement or credit.
