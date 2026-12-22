# Limits, continuity and the definition of a derivative

A calculation near a point and a claim about what happens at that point are different things. A sensor model may have a removable algebraic hole, a threshold response may jump, and a continuous displacement can have a sharp corner. Calculus starts by distinguishing these situations. This lesson develops limits through algebra and an explicit error criterion, then defines a derivative as a limit of slopes. All numerical examples are synthetic mathematical exercises. A finite table of measurements can suggest a limit, but cannot establish one without assumptions about the function between the observations.

## Learning objectives

1. Evaluate a limit and justify a simple epsilon–delta error criterion.
2. Distinguish a limit, a function value and continuity, including one-sided behavior.
3. Compute a derivative from its difference quotient and recognize failure at a corner.

## A limit is a nearby-value claim

The statement $\lim_{x \to a} f(x) = L$ means that $f(x)$ becomes arbitrarily close to $L$ whenever $x$ is sufficiently close to $a$, with $x \ne a$. It places no requirement on $f(a)$ itself. Consider the synthetic rational function

$$
g(x) = \frac{x^2 - 4}{x - 2}, \qquad x \ne 2.
$$

Factoring the numerator yields an algebraic identity valid on the punctured domain $x \ne 2$:

$$
g(x) = \frac{(x - 2)(x + 2)}{x - 2} = x + 2 \qquad (x \ne 2).
$$

Therefore the two-sided limit at $x = 2$ is

$$
\lim_{x \to 2} g(x) = \lim_{x \to 2} (x + 2) = 4,
$$

even though the original quotient is undefined at $x = 2$. Extending the function by defining $g(2) = 4$ fills the removable hole continuously because $\lim_{x \to 2} g(x) = g(2)$. Defining $g(2) = 9$ leaves the limit unchanged at $4$ while making the function discontinuous at $x = 2$.

Cancellation in this example is an identity on the punctured domain $x \ne 2$; it is not permission to substitute $x = 2$ into the original zero denominator. Record the domain before simplifying. A graph that omits a single point may hide the distinction, and a rounded table may make a discontinuity look smooth. Algebra identifies what a plot alone cannot certify.

## Making closeness precise

The formal $\varepsilon$–$\delta$ definition of $\lim_{x \to a} f(x) = L$ states:

$$
\forall \varepsilon > 0,\quad \exists \delta > 0 \quad \text{such that} \quad 0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon.
$$

Consider $f(x) = 2x + 1$ at $a = 3$, with proposed limit $L = 7$. Let $\varepsilon > 0$ be any prescribed output tolerance. We bound the output discrepancy directly in terms of the input distance $|x - 3|$:

$$
|f(x) - 7| = |(2x + 1) - 7| = |2x - 6| = 2|x - 3|.
$$

To guarantee $2|x - 3| < \varepsilon$, choosing δ = ε/2 proves the claim for every $\varepsilon > 0$:

$$
0 < |x - 3| < \delta = \frac{\varepsilon}{2}
\implies |f(x) - 7| = 2|x - 3| < 2\left(\frac{\varepsilon}{2}\right) = \varepsilon.
$$

For $\varepsilon = 0.1$, taking $\delta = 0.05$ works. Both inequalities are strict: a point exactly at the boundary $|x - 3| = \delta$ is excluded from this open punctured neighborhood statement.

This is a complete proof for every positive $\varepsilon$, not merely a numerical check at $\varepsilon = 0.1$. Nonlinear functions often require a preliminary restriction (such as $|x - a| < 1$) to bound a varying factor before selecting $\delta$. The quantifier order is essential: the desired output tolerance $\varepsilon$ is supplied first, and the input radius $\delta(\varepsilon)$ may depend on it. A limit proof must never fix $\delta$ in advance and then assert arbitrarily small output error inside that fixed interval.

## Continuity and one-sided limits

A function $f$ is continuous at an interior point $a$ when $f(a)$ is defined, the two-sided limit $\lim_{x \to a} f(x)$ exists, and $\lim_{x \to a} f(x) = f(a)$. A two-sided limit exists if and only if both one-sided limits exist and agree:

$$
\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L.
$$

A synthetic threshold rate that equals $0$ for $x < a$ and $5$ for $x > a$ has left-hand limit $0$ and right-hand limit $5$; no assignment of its value at $a$ can make the two-sided limit exist. For a function defined only on a closed interval $[a, b]$, continuity at the endpoints uses the available one-sided limits ($\lim_{x \to a^+} f(x) = f(a)$ and $\lim_{x \to b^-} f(x) = f(b)$).

The absolute-value function $f(x) = |x|$ is continuous at $0$ because $|f(x) - 0| = |x|$, so taking $\delta = \varepsilon$ verifies $\lim_{x \to 0} |x| = 0 = f(0)$. Continuity ensures that nearby inputs yield nearby outputs; it does not imply a unique tangent line. Conversely, differentiability at $a$ always implies continuity at $a$: if the difference quotient approaches a finite limit $f'(a)$, then

$$
\lim_{h \to 0} \bigl[f(a + h) - f(a)\bigr]
= \lim_{h \to 0} \left[\frac{f(a + h) - f(a)}{h} \cdot h\right]
= f'(a) \cdot 0 = 0,
$$

so $\lim_{x \to a} f(x) = f(a)$.

## Slopes become derivatives

The derivative of $f$ at $a$ is the two-sided limit of secant slopes, whenever that finite limit exists:

$$
f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}.
$$

The numerator is the change in output and the denominator is the change in input. For $f(x) = x^2$ at $a = 3$, expanding the binomial for $h \ne 0$ cancels $h$ cleanly:

$$
\frac{f(3 + h) - f(3)}{h} = \frac{(3 + h)^2 - 9}{h} = \frac{6h + h^2}{h} = 6 + h \qquad (h \ne 0),
$$

so $f'(3) = \lim_{h \to 0} (6 + h) = 6$. At $h = 0.1$, the secant slope is $6.1$, whose absolute error from the exact derivative is $|(6 + h) - 6| = |h| = 0.1$. To keep this secant-slope error at most $0.01$, choose any nonzero $h$ satisfying $|h| \le 0.01$.

For $f(x) = |x|$ at $a = 0$, the difference quotient is $|h|/h$, whose one-sided limits disagree:

$$
\lim_{h \to 0^+} \frac{|h|}{h} = \lim_{h \to 0^+} 1 = 1,
\qquad
\lim_{h \to 0^-} \frac{|h|}{h} = \lim_{h \to 0^-} (-1) = -1.
$$

Because the right-hand and left-hand slopes are $1$ and $-1$, the two-sided limit does not exist and $f'(0)$ is undefined. Reporting the symmetric average $(1 + (-1))/2 = 0$ would not repair the failure of the derivative. Continuity and non-differentiability coexist at a sharp corner.

## Stable algebra before numerical substitution

For $f(x) = \sqrt{x}$ at $a = 9$, the raw difference quotient $\frac{\sqrt{9 + h} - 3}{h}$ subtracts two nearly equal numbers when $|h|$ is tiny. Multiplying numerator and denominator by the conjugate $\sqrt{9 + h} + 3$ removes the cancellation for $h \ne 0$ and $9 + h \ge 0$:

$$
\frac{\sqrt{9 + h} - 3}{h}
= \frac{(\sqrt{9 + h} - 3)(\sqrt{9 + h} + 3)}{h(\sqrt{9 + h} + 3)}
= \frac{(9 + h) - 9}{h(\sqrt{9 + h} + 3)}
= \frac{1}{\sqrt{9 + h} + 3}.
$$

Taking $h \to 0$ gives $f'(9) = \frac{1}{\sqrt{9} + 3} = \frac{1}{6}$. The rationalized form avoids catastrophic cancellation that can destroy significant digits in floating-point arithmetic. Evaluating the unsimplified difference quotient at ever smaller $h$ is never a numerical proof of a derivative, because rounding noise eventually overwhelms the tiny numerator.

## Worked example

Consider the piecewise synthetic function

$$
H(x) = \begin{cases}
\dfrac{x^2 - 1}{x - 1}, & x \ne 1, \\[6pt]
A, & x = 1.
\end{cases}
$$

Factoring gives $H(x) = x + 1$ for all $x \ne 1$, so $\lim_{x \to 1} H(x) = 2$. Continuity at $x = 1$ requires $A = 2$. With $A = 2$, the difference quotient for every $h \ne 0$ simplifies to

$$
\frac{H(1 + h) - H(1)}{h} = \frac{(2 + h) - 2}{h} = 1 \implies H'(1) = 1.
$$

If instead $A = 5$, the difference quotient becomes

$$
\frac{H(1 + h) - H(1)}{h} = \frac{(2 + h) - 5}{h} = 1 - \frac{3}{h},
$$

which diverges to $-\infty$ as $h \to 0^+$ and to $+\infty$ as $h \to 0^-$, so it has no finite two-sided limit. Misassigning the point value at a removable hole breaks both continuity and differentiability even though the nearby formula for $x \ne 1$ is unchanged.

## Common mistakes

- Substituting into a zero denominator before identifying and canceling a removable factor on the punctured domain.
- Assuming the point value $f(a)$ determines the limit $\lim_{x \to a} f(x)$.
- Checking only one side when testing continuity or differentiability at an interior point.
- Equating continuity with differentiability, ignoring corners such as $|x|$ at $0$.
- Treating a finite table or a single tiny numerical step $h$ as a complete limit proof.

## Limits of this lesson

The proofs concern stated exact functions, not unobserved experimental behavior. Measured data require a mathematical model and uncertainty assumptions before a derivative or continuity claim is interpreted physically. This lesson introduces $\varepsilon$–$\delta$ reasoning for elementary synthetic functions; it is not a complete course in real analysis or a validated sensor model.
