# Rational Functions, Vertical/Horizontal/Slant Asymptotes, Holes, and Sign-Chart Inequalities

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Domain Reduction: Removable Holes vs. Vertical Asymptotes

A rational function $R(x) = \frac{N(x)}{D(x)}$ ($D(x) \not\equiv 0$) is defined wherever $D(x) \neq 0$. Factoring both numerator and denominator completely reveals common zeros:
- If $(x - a)^k$ divides $D(x)$ and $(x - a)^m$ divides $N(x)$ with $m \ge k \ge 1$, then $(x - a)^k$ cancels from the denominator. The original function $R(x)$ remains undefined at $x = a$, exhibiting a **removable discontinuity (hole)** at $(a, R_{\text{red}}(a))$ where $R_{\text{red}}$ is the reduced form.
- If the denominator retains $(x - a)^{k-m}$ with $k > m$, then $|R(x)| \to \infty$ as $x \to a$, producing a **vertical asymptote** $x = a$. The parity of the residual multiplicity $k - m$ determines whether $R(x)$ changes sign across $x = a$ (odd multiplicity) or diverges with matching sign on both sides (even multiplicity).

## 2. End Behavior: Horizontal and Slant (Oblique) Asymptotes

Let $N(x) = a_n x^n + \dots + a_0$ and $D(x) = b_m x^m + \dots + b_0$ ($a_n, b_m \neq 0$). Dividing numerator and denominator by $x^m$ isolates asymptotic behavior as $|x| \to \infty$:
- If $n < m$, then $R(x) \to 0$, giving horizontal asymptote $y = 0$.
- If $n = m$, then $R(x) \to \frac{a_n}{b_m}$, giving horizontal asymptote $y = \frac{a_n}{b_m}$.
- If $n = m + 1$, Euclidean polynomial division writes $R(x) = (p x + q) + \frac{r(x)}{D(x)}$ with $\deg(r) < m$, so $R(x) - (px + q) \to 0$ as $|x| \to \infty$, defining the **slant (oblique) asymptote** $y = px + q$.

Unlike vertical asymptotes—which a graph can never cross because the function is undefined there—a rational graph may cross its horizontal or slant asymptote at finite $x$ where $r(x) = 0$.

## 3. Nonlinear Polynomial and Rational Sign-Chart Inequalities

To solve $\frac{P(x)}{Q(x)} \ge 0$ (or $< 0, \le 0, > 0$), never multiply both sides by $Q(x)$ when the sign of $Q(x)$ depends on $x$. Instead, collect all terms onto one side over a single common denominator, factor numerator and denominator completely, and mark all **critical points** where either $P(x) = 0$ or $Q(x) = 0$ on a number line. Each open subinterval between consecutive critical points preserves a constant sign. Endpoints where $P(x) = 0$ (and $Q(x) \neq 0$) are included for $\le$ or $\ge$, whereas zeros of $Q(x)$ are strictly excluded for every inequality type.

## 4. Worked Example: Hole, Asymptotes, and Sign Chart

Analyze $R(x) = \frac{2x^2 - 2x - 12}{x^2 - 9}$ and $S(x) = \frac{3x^2 - 4x + 2}{x - 2}$.

1. **Hole and asymptotes of $R(x)$:** Factoring gives $R(x) = \frac{2(x - 3)(x + 2)}{(x - 3)(x + 3)}$. Canceling $(x - 3)$ leaves $R_{\text{red}}(x) = \frac{2(x + 2)}{x + 3}$ for $x \neq 3$. Hence $R(x)$ has a hole at $(3, \frac{2(5)}{6}) = (3, \frac{5}{3})$, a vertical asymptote at $x = -3$, and a horizontal asymptote at $y = 2$.
2. **Slant asymptote of $S(x)$:** Dividing $3x^2 - 4x + 2$ by $x - 2$ yields $3x + 2$ with remainder $6$, so $S(x) = 3x + 2 + \frac{6}{x - 2}$. The slant asymptote is $y = 3x + 2$, which evaluates to $32$ at $x = 10$.
3. **Sign chart for $R_{\text{red}}(x) \le 0$:** Critical points are $x = -3$ (excluded pole) and $x = -2$ (included zero). Testing intervals shows $R_{\text{red}}(x) \le 0$ on $(-3, -2]$.

## 5. Model Assumptions and Scope Boundaries

Rational asymptotic behavior describes algebraic end-state ratios over unbounded domains; epsilon-delta formal limits at infinity and L'Hôpital indeterminate evaluations are developed in `calculus-1` and `calculus-2`.
