# Functions, Domains, Difference Quotients, Transformations, and Inverse Mappings

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no institutional credit, placement equivalency, or review claims.

## 1. Function Definitions, Natural Domains, and Composite Set Algebra

A real-valued function $f: D \to \mathbb{R}$ is a deterministic rule assigning exactly one real output $f(x)$ to every input $x$ in its domain $D \subseteq \mathbb{R}$. The set of all realized outputs is the range $\operatorname{range}(f) = \{f(x) : x \in D\}$. When a function is specified solely by an algebraic formula without an explicit domain restriction, its **natural domain** consists of every real number $x$ for which all constituent operations yield a finite real number. In algebraic precalculus, two primary constraints govern natural domains:

1. **Zero-denominator exclusion:** Every rational denominator $Q(x)$ must satisfy $Q(x) \neq 0$.
2. **Even-index radical non-negativity:** Every even-index radicand $u(x)$ inside $\sqrt[2k]{u(x)}$ must satisfy $u(x) \ge 0$, or $u(x) > 0$ in a denominator.

For functions $f$ and $g$, the composition $(f \circ g)(x) = f(g(x))$ applies $g$ first and then $f$, with exact domain

$$\operatorname{dom}(f \circ g) = \bigl\{\, x \in \operatorname{dom}(g) \;\big|\; g(x) \in \operatorname{dom}(f) \,\bigr\}.$$

Algebraic simplification of $f(g(x))$ **never restores** points already excluded from $\operatorname{dom}(g)$. For example, composing $f(u) = u^2 + 1$ with $g(x) = \sqrt{x - 3}$ simplifies algebraically to $x - 2$, yet $\operatorname{dom}(f \circ g) = [3, \infty)$ because $g(x)$ is undefined for $x < 3$.

On domains symmetric about zero, a function is **even** when $f(-x) = f(x)$ and **odd** when $f(-x) = -f(x)$. If $p$ is odd and $q$ is even, then $r(x) = p(x)q(x)$ satisfies $r(-x) = (-p(x))q(x) = -r(x)$, proving that the product of an odd and an even function is strictly odd.

## 2. First-Principles Derivation: Difference Quotients Across Algebraic Families

For any function $f$ defined at $x$ and $x + h$ with nonzero step size $h \neq 0$, the **difference quotient**

$$D_h f(x) = \frac{f(x + h) - f(x)}{h}$$

equals the exact slope of the secant line connecting $(x, f(x))$ and $(x + h, f(x + h))$. Substituting $h = 0$ directly produces the indeterminate ratio $0/0$. The goal of precalculus difference-quotient algebra is to rewrite $f(x + h) - f(x)$ so that a common factor of $h$ cancels algebraically before any small-$h$ evaluation.

### 2.1 Quadratic Functions

Let $f(x) = a x^2 + b x + c$ with $a \neq 0$. Expanding $(x + h)^2 = x^2 + 2xh + h^2$ yields

$$f(x + h) - f(x) = a(x^2 + 2xh + h^2) + b(x + h) + c - (ax^2 + bx + c) = 2axh + ah^2 + bh = h\bigl(a(2x + h) + b\bigr).$$

Dividing by $h \neq 0$ removes the singularity identically:

$$\frac{f(x + h) - f(x)}{h} = a(2x + h) + b.$$

The constant offset $c$ vanishes because vertical shifts preserve every secant slope.

### 2.2 Reciprocal and Radical Difference Quotients

For $f(x) = \frac{1}{px + q}$ ($px + q \neq 0$ and $p(x + h) + q \neq 0$), combining over a common denominator cancels $h$ cleanly:

$$\frac{f(x + h) - f(x)}{h} = \frac{(px + q) - (px + ph + q)}{h\bigl(p(x + h) + q\bigr)(px + q)} = \frac{-p}{\bigl(p(x + h) + q\bigr)(px + q)}.$$

For $f(x) = \sqrt{px + q}$ ($px + q \ge 0$, $p(x + h) + q \ge 0$), multiply numerator and denominator by the **radical conjugate** $\sqrt{p(x + h) + q} + \sqrt{px + q}$ and apply $(\sqrt{A} - \sqrt{B})(\sqrt{A} + \sqrt{B}) = A - B$:

$$\frac{\sqrt{p(x + h) + q} - \sqrt{px + q}}{h} = \frac{\bigl(p(x + h) + q\bigr) - (px + q)}{h\left(\sqrt{p(x + h) + q} + \sqrt{px + q}\right)} = \frac{p}{\sqrt{p(x + h) + q} + \sqrt{px + q}}.$$

Besides canceling $h$ exactly, this rationalized form avoids subtracting nearly equal square roots when $|h|$ is tiny, preserving floating-point accuracy.

## 3. First-Principles Derivation: Coordinate Transformations and Bijective Inverses

### 3.1 Affine Coordinate Transformations

Consider a parent curve $y = f(u)$ and the transformed function

$$g(x) = a\,f\bigl(b(x - c)\bigr) + d \qquad (a \neq 0,\; b \neq 0).$$

To track how each parent point $(u, v) = (u, f(u))$ moves onto the graph of $g$, match the inner argument $u = b(x - c)$. Solving explicitly for the new horizontal coordinate $x$ gives

$$b(x - c) = u \implies x - c = \frac{u}{b} \implies x = \frac{u}{b} + c, \qquad y = g(x) = a\,f(u) + d = a v + d.$$

This coordinate map $(u, v) \mapsto \left(\frac{u}{b} + c,\; av + d\right)$ proves two rules that learners frequently invert by intuition:

- **Horizontal inversion:** Multiplying the input by $b$ scales horizontal coordinates by $1/|b|$ (compressing when $|b| > 1$, stretching when $0 < |b| < 1$) and reflects across the $y$-axis when $b < 0$.
- **Mandatory factoring of $b$:** Writing an unfactored argument $bx - c_0 = b\!\left(x - \frac{c_0}{b}\right)$ shifts the graph horizontally by $c_0/b$, not by $c_0$. Scaling happens before translating by $c$ in the factored form $b(x - c)$, whereas vertical scaling by $|a|$ (with $x$-axis reflection if $a < 0$) precedes vertical translation by $d$.

### 3.2 Bijection, Strict Monotonicity, and Inverse Existence

A function $f: D \to R$ (with $R = \operatorname{range}(f)$) is **invertible** if there exists a function $f^{-1}: R \to D$ satisfying $(f^{-1} \circ f)(x) = x$ for all $x \in D$ and $(f \circ f^{-1})(y) = y$ for all $y \in R$. Existence of $f^{-1}$ requires $f$ to be **one-to-one (injective)** on $D$:

$$f(x_1) = f(x_2) \implies x_1 = x_2 \quad \text{for all } x_1, x_2 \in D.$$

**Theorem (Strict Monotonicity Implies Invertibility).** *If $f$ is strictly increasing on an interval $I$ (meaning $x_1 < x_2 \implies f(x_1) < f(x_2)$), then $f$ is one-to-one on $I$, admits an inverse $f^{-1}$ on $\operatorname{range}(f)$, and $f^{-1}$ is itself strictly increasing.*

*Proof.* Take any $x_1, x_2 \in I$ with $x_1 \neq x_2$. Either $x_1 < x_2$ or $x_2 < x_1$, so strict monotonicity gives $f(x_1) \neq f(x_2)$; hence $f$ is injective and $f^{-1}$ exists uniquely on $R = \operatorname{range}(f)$. For $y_1 < y_2$ in $R$ with $x_1 = f^{-1}(y_1)$ and $x_2 = f^{-1}(y_2)$, assuming $x_1 \ge x_2$ would yield $y_1 = f(x_1) \ge f(x_2) = y_2$, a contradiction; therefore $f^{-1}(y_1) < f^{-1}(y_2)$. The strictly decreasing case is symmetric. $\blacksquare$

Geometrically, swapping $(x, y) \leftrightarrow (y, x)$ reflects the graph across $y = x$ and exchanges domain with range. Restricting a non-injective parabola $h(x) = (x - h_0)^2 + k_0$ to $[h_0, \infty)$ or $(-\infty, h_0]$ yields a strictly monotone invertible branch.

### 3.3 Explicit Inverse of Fractional-Linear (Möbius) Maps

Consider the rational family $f(x) = \frac{ax + b}{cx + d}$ on $x \neq -d/c$ (with $c \neq 0$). Solving $y = \frac{ax + b}{cx + d}$ for $x$ proceeds by clearing the denominator:

$$y(cx + d) = ax + b \implies x(cy - a) = -dy + b \implies f^{-1}(y) = \frac{-dy + b}{cy - a}.$$

Checking injectivity directly via $f(x_1) - f(x_2) = \frac{(ad - bc)(x_1 - x_2)}{(cx_1 + d)(cx_2 + d)}$ proves that $f$ is one-to-one if and only if the determinant-like invariant $ad - bc \neq 0$; if $ad - bc = 0$, the numerator is a constant multiple of the denominator and $f$ collapses to a constant function with a hole. Whenever $ad - bc \neq 0$, the horizontal asymptote $y = a/c$ of $f$ becomes the excluded vertical asymptote of $f^{-1}$, and the vertical asymptote $x = -d/c$ of $f$ becomes the horizontal asymptote of $f^{-1}$.

## 4. Quantitative Scaling and Regime Comparison

| Function Family | Natural Domain $D$ | Simplified Difference Quotient $D_h f(x)$ | Injectivity and Monotone Branch | Transformation Sensitivity under $a\,f(b(x-c))+d$ |
| --- | --- | --- | --- | --- |
| Linear $mx + k$ ($m \neq 0$) | $(-\infty, \infty)$ | $m$ (independent of $x, h$) | Globally bijective on $\mathbb{R}$ | Slope scales to $abm$; horizontal and vertical shifts couple |
| Quadratic $ax^2 + bx + c$ ($a \neq 0$) | $(-\infty, \infty)$ | $a(2x + h) + b$ (linear in $x, h$) | Not globally injective; split at vertex $x_v = -b/(2a)$ | Vertex shifts to $(c, d)$; curvature scales as $ab^2$ |
| Radical $\sqrt{px + q}$ ($p > 0$) | $[-q/p, \infty)$ | $\frac{p}{\sqrt{p(x+h)+q} + \sqrt{px+q}}$ | Strictly increasing on full domain $[-q/p, \infty)$ | Domain boundary moves to $c - q/(pb)$; range flips if $a < 0$ |
| Reciprocal $\frac{1}{px + q}$ ($p \neq 0$) | $\mathbb{R} \setminus \{-q/p\}$ | $\frac{-p}{(p(x+h)+q)(px+q)}$ | Strictly monotone on each half-line; globally injective | Pole shifts to $c - q/(pb)$; horizontal asymptote moves to $d$ |
| Möbius $\frac{ax + b}{cx + d}$ ($ad - bc \neq 0$) | $\mathbb{R} \setminus \{-d/c\}$ | $\frac{ad - bc}{(c(x+h)+d)(cx+d)}$ | Globally injective; range $\mathbb{R} \setminus \{a/c\}$ | Swaps vertical/horizontal asymptotes under inversion |

## 5. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Domain loss through premature cancellation:** Simplifying $\frac{1}{(1/x) - 2} = \frac{x}{1 - 2x}$ hides the inner restriction $x \neq 0$, which never belongs to $\operatorname{dom}(f \circ g)$.
2. **Unfactored horizontal shift confusion:** In $f(3x - 6) = f(3(x - 2))$, shifting right by $6$ instead of $2$ produces a $3\times$ positioning error.
3. **Catastrophic floating-point cancellation:** Evaluating $(f(x + h) - f(x))/h$ numerically for tiny $h$ subtracts nearly equal values; conjugate rationalization eliminates subtraction cancellation.
4. **Principal-root branch collapse:** Writing $\sqrt{x^2} = x$ instead of $|x|$ fails for $x < 0$; inverting $y = (x - 4)^2 + 1$ selects $+$ on $[4, \infty)$ and $-$ on $(-\infty, 4]$.
5. **Degenerate Möbius collapse:** When $ad - bc = 0$, $\frac{ax + b}{cx + d}$ collapses to a punctured constant and admits no inverse.

## 6. Worked Example: Difference Quotient, Inverse, and Transformation

Consider $f(x) = 2x^2 - 3x + 5$, the fractional linear map $p(x) = \frac{3x + 2}{x - 4}$ ($x \neq 4$), and the shifted radical $h(u) = \sqrt{u - 3}$.

1. **Difference quotient of $f$ at $x = 5, h = 0.20$:** Applying the quadratic identity $a(2x + h) + b$ gives $2(2(5) + 0.20) - 3 = 2(10.20) - 3 = 17.40$. Direct evaluation confirms $f(5.2) = 54.08 - 15.60 + 5 = 43.48$, $f(5) = 50 - 15 + 5 = 40$, and $(43.48 - 40)/0.20 = 17.40$.
2. **Inverse of $p(x)$ at $y = 7$:** First check the Möbius non-degeneracy invariant $ad - bc = 3(-4) - 2(1) = -14 \neq 0$, confirming global injectivity on $\mathbb{R} \setminus \{4\}$. Applying $p^{-1}(y) = \frac{4y + 2}{y - 3}$ at $y = 7$ (or solving $7 = \frac{3x + 2}{x - 4} \implies 7x - 28 = 3x + 2 \implies 4x = 30$) gives $p^{-1}(7) = 7.50$. Verification: $p(7.50) = 24.5 / 3.5 = 7$.
3. **Transformation domain and range:** For $T(x) = -3\sqrt{2(x - 1) - 3} + 4 = -3\sqrt{2x - 5} + 4 = -3\sqrt{2(x - 2.5)} + 4$, requiring $2x - 5 \ge 0$ restricts the domain to $[2.5, \infty)$. Because $\sqrt{2x - 5} \ge 0$ and the vertical factor $a = -3 < 0$ reflects downward, $-3\sqrt{2x - 5} \le 0$, giving range $(-\infty, 4]$.

## 7. Model Assumptions and Scope Boundaries

All algebraic domains above assume real-valued outputs unless complex numbers are explicitly introduced. Difference quotients here evaluate exact secant slopes for nonzero step size $h \neq 0$; formal instantaneous derivatives, limit proofs of differentiability, and differential rules are deferred to `calculus-1`. All expressions are synthetic pedagogical examples establishing no institutional placement or credit.
