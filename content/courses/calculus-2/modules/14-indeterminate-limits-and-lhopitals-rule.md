# Indeterminate limits and L’Hôpital’s rule

## Learning objectives

1. Identify when direct substitution produces the indeterminate quotient forms $0/0$ or $\infty/\infty$.
2. Apply L’Hôpital’s rule only when its local hypotheses hold, and recheck the form after each use.
3. Select algebraic simplification, dominant terms, a transformed quotient or L’Hôpital’s rule for a limit.

## An indeterminate form is a question, not an answer

When direct substitution into a quotient $\frac{f(x)}{g(x)}$ yields the form $0/0$, both numerator and denominator approach zero; that fact alone determines no limit. As $x \to 0$, three simple quotients all carry the form $0/0$ yet exhibit completely different behaviors:

$$
\lim_{x \to 0} \frac{x}{x} = 1,
\qquad
\lim_{x \to 0} \frac{x^2}{x} = 0,
\qquad
\lim_{x \to 0} \frac{x}{x^2} = \lim_{x \to 0} \frac{1}{x} \quad (\text{does not exist}).
$$

Likewise, the form $\infty/\infty$ settles nothing by itself. Resolving an indeterminate limit requires comparing leading growth, simplifying algebraically, or applying a theorem whose hypotheses are explicitly verified.

**L’Hôpital’s rule** applies to a quotient $\frac{f(x)}{g(x)}$ near a finite point $a$ (or from one side, or as $x \to \pm\infty$) under four specific hypotheses:
1. $f$ and $g$ are differentiable on a punctured neighborhood of $a$ on the relevant side (or on an unbounded tail $(M, \infty)$);
2. $g(x) \ne 0$ and $g'(x) \ne 0$ throughout that punctured neighborhood;
3. the quotient has indeterminate form $0/0$ ($\lim f = \lim g = 0$) or $\infty/\infty$ ($\lim |f| = \lim |g| = \infty$);
4. the derivative ratio $\lim_{x \to a} \frac{f'(x)}{g'(x)} = L$ exists in $\mathbb{R} \cup \{-\infty, +\infty\}$.

When all four hypotheses hold, the original limit exists and equals the same value:

$$
\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)} = L.
$$

For a two-sided limit at $a$, check both one-sided neighborhoods or verify that both sides yield the same limit. The rule does not authorize differentiating numerator and denominator merely because a quotient looks messy. It does not apply directly to a nonzero-over-zero form ($c/0$, $c \ne 0$), a product ($0 \cdot \infty$), a difference ($\infty - \infty$), or an exponential power ($1^\infty$, $0^0$, $\infty^0$). If one L’Hôpital step leaves another $0/0$ or $\infty/\infty$ form, re-verify the hypotheses before applying the rule again.

## Verify the form, then differentiate

For $\lim_{x \to 0} \frac{e^{2x} - 1}{\sin(3x)}$, direct substitution yields $\frac{1 - 1}{0} = 0/0$. Both functions are smooth near $0$ with $\frac{d}{dx}\sin(3x) = 3\cos(3x) \ne 0$ near $0$, so one justified L’Hôpital step gives

$$
\lim_{x \to 0} \frac{e^{2x} - 1}{\sin(3x)}
\stackrel{\text{L'H}}{=} \lim_{x \to 0} \frac{2e^{2x}}{3\cos(3x)}
= \frac{2 \cdot 1}{3 \cdot 1} = \frac{2}{3}.
$$

Notice that the numerator and denominator are differentiated separately; this is **not** the quotient rule.

For $\lim_{x \to 0} \frac{x - \sin x}{x^3}$, direct substitution gives $0/0$, and rechecking the form after each step justifies three successive applications until the quotient ceases to be indeterminate:

$$
\begin{aligned}
\lim_{x \to 0} \frac{x - \sin x}{x^3}
&\stackrel{0/0}{=} \lim_{x \to 0} \frac{1 - \cos x}{3x^2} \\
&\stackrel{0/0}{=} \lim_{x \to 0} \frac{\sin x}{6x} \\
&\stackrel{0/0}{=} \lim_{x \to 0} \frac{\cos x}{6} = \frac{1}{6}.
\end{aligned}
$$

Stop immediately once the limit is no longer indeterminate ($\frac{\cos 0}{6} = \frac{1}{6}$); differentiating one more time would evaluate $-\frac{\sin x}{0}$ and break the calculation. Expanding $\sin x = x - \frac{x^3}{6} + O(x^5)$ independently confirms $\frac{x - \sin x}{x^3} \to \frac{1}{6}$, using Taylor series rather than repeated differentiation.

As $x \to \infty$, the rational quotient $\frac{5x^2 + 2}{2x^2 - 1}$ has the form $\infty/\infty$. L’Hôpital’s rule gives $\lim_{x \to \infty} \frac{10x}{4x} = \frac{5}{2}$, while dividing numerator and denominator by the dominant power $x^2$ avoids differentiation altogether:

$$
\lim_{x \to \infty} \frac{5x^2 + 2}{2x^2 - 1}
= \lim_{x \to \infty} \frac{5 + 2/x^2}{2 - 1/x^2}
= \frac{5}{2}.
$$

Dividing by the highest power works cleanly for rational functions with matching degrees, though it does not replace general limit theorems for transcendental quotients.

## Simplify before choosing the rule

Algebraic simplification frequently resolves $0/0$ limits faster and without differentiating. For $\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x}$, multiplying numerator and denominator by the conjugate $\sqrt{1 + x} + 1$ cancels the common factor $x$ on the punctured domain $x \ne 0$:

$$
\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x}
= \lim_{x \to 0} \frac{(1 + x) - 1}{x\bigl(\sqrt{1 + x} + 1\bigr)}
= \lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1} = \frac{1}{2}.
$$

Other indeterminate forms must first be rewritten as equivalent quotients before checking L’Hôpital’s hypotheses. For the $0 \cdot (-\infty)$ product $x \ln x$ as $x \to 0^+$, move $x$ to the denominator as $1/x$ to obtain an $-\infty/\infty$ quotient:

$$
\lim_{x \to 0^+} x \ln x
= \lim_{x \to 0^+} \frac{\ln x}{1/x}
\stackrel{-\infty/\infty}{=} \lim_{x \to 0^+} \frac{1/x}{-1/x^2}
= \lim_{x \to 0^+} (-x) = 0.
$$

For an exponential form $u(x)^{v(x)} \to 1^\infty$ with strictly positive base $u(x) > 0$, take the natural logarithm $\ln\bigl(u(x)^{v(x)}\bigr) = v(x)\ln u(x)$ and apply continuity of the exponential function once the logarithmic limit is found. For $(1 + x)^{1/x}$ as $x \to 0^+$:

$$
\begin{aligned}
\lim_{x \to 0^+} \ln\!\Bigl((1 + x)^{1/x}\Bigr)
&= \lim_{x \to 0^+} \frac{\ln(1 + x)}{x}
\stackrel{0/0}{=} \lim_{x \to 0^+} \frac{1/(1 + x)}{1} = 1, \\
\lim_{x \to 0^+} (1 + x)^{1/x} &= e^1 = e.
\end{aligned}
$$

Positivity of the base $1 + x > 0$ near $0^+$ is essential for taking the real logarithm. An $\infty - \infty$ difference can similarly be combined over a common denominator or rationalized, provided every algebraic transformation preserves the original domain and limit.

## Why the hypotheses matter

Skipping hypothesis checks produces silent, confident errors. Consider the quotient $\frac{1 + x}{x}$ near $x = 0$: its numerator approaches $1 \ne 0$ while its denominator approaches $0$, so it is **not** $0/0$:

$$
\lim_{x \to 0^-} \frac{1 + x}{x} = -\infty,
\qquad
\lim_{x \to 0^+} \frac{1 + x}{x} = +\infty,
\qquad
\text{yet } \frac{\frac{d}{dx}(1 + x)}{\frac{d}{dx}(x)} = \frac{1}{1} = 1 \quad (\text{invalid!}).
$$

L’Hôpital’s rule is completely inapplicable because the indeterminate-form requirement fails.

Conversely, even a genuine $0/0$ quotient can fail the fourth hypothesis (existence of $\lim f'/g'$). For $x \to 0$, let $f(x) = x^2 \sin(1/x)$ and $g(x) = x$. Simplification and the squeeze theorem establish the true limit immediately:

$$
-|x| \le \frac{x^2 \sin(1/x)}{x} = x\sin\!\left(\frac{1}{x}\right) \le |x|
\implies \lim_{x \to 0} \frac{x^2 \sin(1/x)}{x} = 0.
$$

Yet the ratio of derivatives oscillates between $-1$ and $+1$ without approaching any limit as $x \to 0$:

$$
\frac{f'(x)}{g'(x)} = \frac{2x\sin(1/x) - \cos(1/x)}{1} = 2x\sin\!\left(\frac{1}{x}\right) - \cos\!\left(\frac{1}{x}\right) \quad (\text{no limit as } x \to 0).
$$

Here L’Hôpital’s rule is inconclusive, while the original limit still exists and equals $0$. Failure of a theorem's sufficient conditions never proves that the limit fails to exist.

## A practical method choice

1. Substitute and classify the resulting form ($c/d$, $c/0$, $0/0$, $\infty/\infty$, $0\cdot\infty$, $\infty - \infty$, $1^\infty$).
2. If the denominator tends to a nonzero value $d \ne 0$, apply continuity and direct substitution immediately.
3. For $0/0$, test factoring, conjugate rationalization, trigonometric identities or a known local Taylor approximation when those expose the cancellation cleanly.
4. For $0/0$ or $\infty/\infty$, verify all local hypotheses and inspect $\lim \frac{f'(x)}{g'(x)}$; apply L’Hôpital’s rule only when they hold, and recheck the form before any repeated step.
5. Rewrite products, differences or powers into an equivalent quotient on the valid domain (confirming $u(x) > 0$ before taking $\ln u$) and then classify the new quotient form.
6. As $x \to \pm\infty$, inspect dominant terms whenever the algebraic structure permits. After every calculation, verify that the limit's sign, scale and one-sided behavior agree with the original expression.

## Limits of this lesson

The examples develop selected quotient forms and simple transformations. They do not prove the full Cauchy mean-value theorem behind L’Hôpital’s rule, cover every oscillatory or multivariable limit, or replace a course in real analysis. All expressions are synthetic mathematical examples, not empirical models. Practice feedback checks selected values and choices rather than proof quality. The instruction is original with substantial AI assistance; MIT materials are linked only as a scope comparator.
