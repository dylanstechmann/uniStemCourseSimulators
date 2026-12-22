# Rolle's Theorem, the Mean Value Theorem and consequences

The derivative gives local rates. The Mean Value Theorem (MVT) connects one of those local rates to the average rate across an entire interval. Its hypotheses matter: without continuity at the endpoints or differentiability inside, the conclusion can fail. The examples below use exact synthetic functions, not measured data.

## Learning objectives

1. Verify continuity and differentiability hypotheses, then apply Rolle's Theorem or the MVT.
2. Use the theorem to justify monotonicity and uniqueness, while separating existence from uniqueness of the point guaranteed by MVT.
3. Turn a derivative bound into a finite-interval change bound and state what assumptions support it.

## The theorem and its hypotheses

**Rolle's Theorem.** Suppose $f$ is continuous on the closed bounded interval $[a, b]$, differentiable on the open interval $(a, b)$, and satisfies $f(a) = f(b)$. Then there exists at least one interior point $c \in (a, b)$ such that

$$
f'(c) = 0.
$$

**Mean Value Theorem (MVT).** Suppose $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$. Then there exists at least one interior point $c \in (a, b)$ such that

$$
f'(c) = \frac{f(b) - f(a)}{b - a}.
$$

The right-hand side is the secant slope (average rate of change) across $[a, b]$. The theorem is a pure existence statement: it does not locate $c$, and multiple points in $(a, b)$ may satisfy the equation. Notice the sharp division of hypotheses: continuity is required on the entire closed interval $[a, b]$ (including endpoints), whereas differentiability is required only on the open interior $(a, b)$.

**Proof of MVT from Rolle's Theorem.** Construct the secant line $L(x)$ joining $(a, f(a))$ and $(b, f(b))$, and define the vertical discrepancy $g(x) = f(x) - L(x)$:

$$
g(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a}\,(x - a).
$$

Because $L$ is linear, $g$ inherits continuity on $[a, b]$ and differentiability on $(a, b)$, and directly satisfies $g(a) = 0$ and $g(b) = 0$. Applying Rolle's Theorem to $g$ produces at least one $c \in (a, b)$ with $g'(c) = 0$. Differentiating $g$ yields

$$
0 = g'(c) = f'(c) - \frac{f(b) - f(a)}{b - a}
\implies f'(c) = \frac{f(b) - f(a)}{b - a}.
$$

Rolle's Theorem is conversely the special case $f(a) = f(b)$, where the secant slope vanishes.

- For $f(x) = x^2$ on $[1, 3]$, the polynomial is continuous on $[1, 3]$ and differentiable on $(1, 3)$. The secant slope is $\frac{3^2 - 1^2}{3 - 1} = \frac{8}{2} = 4$. Solving $f'(c) = 2c = 4$ gives the unique point $c = 2 \in (1, 3)$.
- For $f(x) = x^2 - 1$ on $[-1, 1]$, we have $f(-1) = f(1) = 0$, and solving $f'(c) = 2c = 0$ gives Rolle's point $c = 0 \in (-1, 1)$.

## Why the hypotheses cannot be dropped

Both topological hypotheses—closed-interval continuity and open-interval differentiability—are indispensable.

1. **Failure of endpoint continuity.** Define the jump function

$$
f(x) = \begin{cases}
0, & x = 0, \\
1, & 0 < x \le 1.
\end{cases}
$$

Here $f$ is differentiable at every interior point $x \in (0, 1)$ with $f'(x) = 0$, yet the secant slope across $[0, 1]$ is $\frac{f(1) - f(0)}{1 - 0} = 1 \ne 0$. No $c \in (0, 1)$ can satisfy $f'(c) = 1$, because $f$ fails continuity at the left endpoint $x = 0$.

2. **Failure of interior differentiability.** Take $f(x) = |x|$ on $[-1, 1]$. It is continuous on $[-1, 1]$ and satisfies $f(-1) = f(1) = 1$, so the secant slope is $0$. Yet

$$
f'(x) = \begin{cases}
-1, & -1 < x < 0, \\
+1, & 0 < x < 1,
\end{cases}
$$

and $f'(0)$ does not exist. Thus $f'(c) = 0$ has no solution in $(-1, 1)$, confirming that Rolle's Theorem cannot bypass an interior corner.

## Monotonicity and uniqueness

The Mean Value Theorem converts local derivative-sign information into global interval conclusions. Let $x < y$ be any two points in an interval $I$ where $f$ is continuous on $[x, y]$ and differentiable on $(x, y)$. Applying MVT on $[x, y]$ produces $c \in (x, y)$ such that

$$
f(y) - f(x) = f'(c)(y - x).
$$

Because $y - x > 0$, the sign of $f'(c)$ immediately governs the order of $f(x)$ and $f(y)$:

$$
\begin{aligned}
f'(t) = 0 \;\; \forall t \in I &\implies f(y) = f(x) \quad (f \text{ is constant on } I), \\
f'(t) > 0 \;\; \forall t \in I &\implies f(y) > f(x) \quad (f \text{ is strictly increasing on } I), \\
f'(t) \ge 0 \;\; \forall t \in I &\implies f(y) \ge f(x) \quad (f \text{ is nondecreasing on } I).
\end{aligned}
$$

This corollary is the rigorous foundation behind derivative-sign charts and guarantees that two functions with identical derivatives on an interval differ only by a constant.

**Existence versus uniqueness of roots.** Consider $p(x) = x^3 + x - 1$ on $[0, 1]$.
- **Existence (IVT):** $p$ is continuous on $[0, 1]$ with $p(0) = -1 < 0 < 1 = p(1)$, so the Intermediate Value Theorem guarantees at least one root in $(0, 1)$.
- **Uniqueness (MVT / Rolle):** $p'(x) = 3x^2 + 1 \ge 1 > 0$ for all $x \in \mathbb{R}$. If two distinct roots $r_1 < r_2$ existed, Rolle's Theorem would force $p'(c) = 0$ for some $c \in (r_1, r_2)$, a contradiction.

Combining IVT and MVT proves that $p$ has **exactly one** real root in $(0, 1)$. A positive derivative alone establishes uniqueness (at most one root), never existence: $e^x$ has strictly positive derivative everywhere yet zero real roots.

## A finite-change bound

If $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and satisfies a uniform derivative bound $|f'(t)| \le M$ for all $t \in (a, b)$, then MVT delivers a global Lipschitz (finite-change) bound:

$$
|f(b) - f(a)| = |f'(c)|\,|b - a| \le M\,|b - a|.
$$

For example, consider $f(x) = e^{-x}$ on $[0, 0.1]$. Its derivative satisfies $|f'(x)| = e^{-x} \le 1$ throughout $[0, 0.1]$, so $M = 1$ certifies

$$
\bigl|e^{-0.1} - e^0\bigr| \le 1 \cdot |0.1 - 0| = 0.1.
$$

The actual change is $1 - e^{-0.1} \approx 0.0952$, strictly inside the bound $0.1$. A conservative bound remains mathematically valid; it is a worst-case ceiling, not an estimate of the actual change or a statistical confidence interval unless the model and derivative bound are justified across the full interval.

## Common mistakes

- Checking differentiability at the closed endpoints $a, b$ instead of continuity on $[a, b]$ and differentiability on the open interior $(a, b)$.
- Applying MVT or Rolle's Theorem across an interior jump discontinuity or sharp corner.
- Treating MVT's existence guarantee for $c \in (a, b)$ as a claim that $c$ is unique.
- Claiming a root exists solely from $f' > 0$ without invoking a sign change (IVT) or another existence proof.
- Applying a derivative bound $|f'| \le M$ beyond the interval where that bound was actually established.

## Limits of this lesson

The results apply to real-valued, single-variable functions on stated intervals. They do not supply a derivative bound automatically, identify a physical model, or justify extrapolation outside $[a, b]$. This unit presents Rolle's Theorem, the Mean Value Theorem, and their immediate consequences; antiderivative families and differential equations appear in later units and courses.
