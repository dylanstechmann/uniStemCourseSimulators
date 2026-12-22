# Singular integrals, order and cutoff evidence

The regular-coordinate reading states conditions for exchanging the order of integration in a double integral. This original counterexample demonstrates why those hypotheses matter: both iterated integrals exist as finite elementary numbers yet disagree in sign when absolute integrability fails. It then compares distinct simultaneous corner cutoffs to show that the limiting value depends on how the singularity is excluded. The example is a signed mathematical function, not a nonnegative physical density or a model of oxygen demand. It is a bounded extension of the calculus discussion, not a general measure-theory treatment.

## Specify the singular function and domain

Consider the signed rational function on the open unit square $U = (0, 1) \times (0, 1)$:

$$
f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}, \qquad 0 < x < 1,\quad 0 < y < 1.
$$

The singularity sits at the origin $(0, 0)$, a corner approached by both lower integration limits. Assigning any finite value at that single corner point cannot control the unbounded oscillation in arbitrarily small neighborhoods around $(0, 0)$.

Holding any fixed $x > 0$, differentiate $\frac{y}{x^2 + y^2}$ with respect to $y$ by the quotient rule to confirm it is an exact $y$-antiderivative of $f(x, y)$:

$$
\frac{\partial}{\partial y}\!\left(\frac{y}{x^2 + y^2}\right)
= \frac{(x^2 + y^2) - y(2y)}{(x^2 + y^2)^2}
= \frac{x^2 - y^2}{(x^2 + y^2)^2} = f(x, y).
$$

Integrating $y$ first over $[0, 1]$ and then $x$ over $[0, 1]$ gives the finite iterated value $+\pi/4$:

$$
\int_0^1 \left(\int_0^1 \frac{x^2 - y^2}{(x^2 + y^2)^2}\,dy\right) dx
= \int_0^1 \left[\frac{y}{x^2 + y^2}\right]_{y=0}^{y=1} dx
= \int_0^1 \frac{1}{1 + x^2}\,dx
= \bigl[\arctan x\bigr]_0^1 = \frac{\pi}{4}.
$$

Each one-dimensional section is well-defined and continuous for every positive outer coordinate $x \in (0, 1]$.

Reversing the order, holding any fixed $y > 0$ gives the exact $x$-antiderivative $-\frac{x}{x^2 + y^2}$ (matching $f(y, x) = -f(x, y)$), and the opposite iterated order gives $-\pi/4$:

$$
\int_0^1 \left(\int_0^1 \frac{x^2 - y^2}{(x^2 + y^2)^2}\,dx\right) dy
= \int_0^1 \left[-\frac{x}{x^2 + y^2}\right]_{x=0}^{x=1} dy
= \int_0^1 \left(-\frac{1}{1 + y^2}\right) dy
= -\frac{\pi}{4}.
$$

A computer algebra system asked to execute a single iterated order may return $+\pi/4$ or $-\pi/4$ without flagging that the two orders disagree and that no ordinary order-independent double integral exists.

## Absolute integrability supplies the missing test

Fubini's theorem (together with Tonelli's theorem) guarantees equality of iterated integrals when the absolute integral $\iint_U |f(x, y)|\,dA$ is finite. Test that hypothesis on the quarter annulus $Q_\varepsilon = \{\varepsilon \le r \le 1,\; 0 \le \theta \le \pi/2\} \subset U$ for $0 < \varepsilon < 1$. In polar coordinates $x = r\cos\theta$, $y = r\sin\theta$,

$$
f(r\cos\theta, r\sin\theta) = \frac{r^2(\cos^2\theta - \sin^2\theta)}{r^4} = \frac{\cos(2\theta)}{r^2}, \qquad
|f|\,dA = \frac{|\cos(2\theta)|}{r^2} \cdot r\,dr\,d\theta = \frac{|\cos(2\theta)|}{r}\,dr\,d\theta.
$$

Splitting the angular integral at $\theta = \pi/4$ where $\cos(2\theta)$ changes sign evaluates the angular factor to exactly $1$:

$$
\begin{aligned}
\int_0^{\pi/2} |\cos(2\theta)|\,d\theta
&= \int_0^{\pi/4} \cos(2\theta)\,d\theta - \int_{\pi/4}^{\pi/2} \cos(2\theta)\,d\theta
= \frac{1}{2} - \left(-\frac{1}{2}\right) = 1, \\[6pt]
\iint_{Q_\varepsilon} |f(x, y)|\,dA
&= \left(\int_0^{\pi/2} |\cos(2\theta)|\,d\theta\right)\left(\int_\varepsilon^1 \frac{dr}{r}\right)
= \ln\!\left(\frac{1}{\varepsilon}\right).
\end{aligned}
$$

At $\varepsilon = 0.01$, this lower-region integral equals $\ln(100) \approx 4.6051702$, and as $\varepsilon \to 0^+$ it diverges logarithmically to $+\infty$. Because $Q_\varepsilon \subset U$ and $|f| \ge 0$, monotonicity proves

$$
\iint_U |f(x, y)|\,dA \ge \lim_{\varepsilon \to 0^+} \iint_{Q_\varepsilon} |f(x, y)|\,dA = \lim_{\varepsilon \to 0^+} \ln\!\left(\frac{1}{\varepsilon}\right) = +\infty.
$$

Both positive ($0 < \theta < \pi/4$) and negative ($\pi/4 < \theta < \pi/2$) sectors contribute unbounded mass near the corner. Signed cancellation under a particular exclusion geometry does not turn an unbounded absolute integral into an ordinary order-independent double integral. Fubini's theorem is never contradicted by an integrand outside its stated absolute-integrability hypothesis.

## Calculate a simultaneous rectangular cutoff

On any strictly positive sub-rectangle $R(\varepsilon_x, \varepsilon_y) = [\varepsilon_x, 1] \times [\varepsilon_y, 1]$ with $\varepsilon_x > 0$ and $\varepsilon_y > 0$, the integrand $f(x, y)$ is smooth and bounded, so ordinary Fubini order exchange holds without qualification. Direct integration gives the exact closed form

$$
\begin{aligned}
I(\varepsilon_x, \varepsilon_y)
&= \int_{\varepsilon_x}^1 \int_{\varepsilon_y}^1 \frac{x^2 - y^2}{(x^2 + y^2)^2}\,dy\,dx
= \int_{\varepsilon_x}^1 \left(\frac{1}{x^2 + 1} - \frac{\varepsilon_y}{x^2 + \varepsilon_y^2}\right) dx \\
&= \left[\arctan x - \arctan\!\left(\frac{x}{\varepsilon_y}\right)\right]_{\varepsilon_x}^1
= \frac{\pi}{4} - \arctan\varepsilon_x - \arctan\!\left(\frac{1}{\varepsilon_y}\right) + \arctan\!\left(\frac{\varepsilon_x}{\varepsilon_y}\right).
\end{aligned}
$$

Now shrink both cutoffs simultaneously along a fixed aspect-ratio ray $\varepsilon_x = c\,\varepsilon_y$ with constant $c > 0$. As $\varepsilon_y \to 0^+$, $\arctan(c\,\varepsilon_y) \to 0$ and $\arctan(1/\varepsilon_y) \to \pi/2$, leaving a limit that varies continuously across $(-\pi/4,\, +\pi/4)$ with $c$:

$$
\lim_{\varepsilon_y \to 0^+} I(c\,\varepsilon_y, \varepsilon_y)
= \frac{\pi}{4} - 0 - \frac{\pi}{2} + \arctan c
= \arctan c - \frac{\pi}{4}
= \arctan\!\left(\frac{c - 1}{c + 1}\right).
$$

Comparing specific cutoff ratios illustrates the path dependence sharply:

$$
\begin{aligned}
c = 2: &\quad \lim_{\varepsilon_y \to 0^+} I(2\varepsilon_y, \varepsilon_y) = \arctan(2) - \frac{\pi}{4} = \arctan\!\left(\frac{1}{3}\right) \approx 0.32175055, \\
c = \frac{1}{2}: &\quad \lim_{\varepsilon_y \to 0^+} I\!\left(\frac{\varepsilon_y}{2}, \varepsilon_y\right) = -\arctan\!\left(\frac{1}{3}\right) \approx -0.32175055, \\
c = 1: &\quad \lim_{\varepsilon \to 0^+} I(\varepsilon, \varepsilon) = \arctan(1) - \frac{\pi}{4} = 0.
\end{aligned}
$$

Every finite rectangle permits Fubini and can be integrated to high numerical precision, yet the limiting value as the corner is restored depends entirely on the chosen aspect ratio $c$. Passing a quadrature grid-refinement check on one cutoff shape does not establish a unique excluded-corner limit.

## Balanced cancellation is a declared operation

A symmetric radial exclusion (removing the quarter disk $r < \varepsilon$ from $U$) also produces zero for every $\varepsilon > 0$ because swapping $x \leftrightarrow y$ negates $f(x, y)$ while mapping the symmetric region onto itself. That value is well-defined as a *declared balanced cutoff* (a Cauchy-principal-value convention), but it neither overrides the two unequal iterated limits $\pm\pi/4$ nor establishes ordinary absolute integrability.

This counterexample does not imply that every singular integrand fails. Any continuous function on a compact rectangle satisfies Fubini automatically, and many unbounded improper integrands — for instance $r^{-\alpha}$ on the unit disk whenever $\alpha < 2$ — have finite absolute integrals and order-independent limits. One must test the actual integrand and domain rather than either exchanging integration orders blindly or rejecting every singular expression by name.

Similarly, inserting a small fixed positive shift into the denominator (replacing $x^2 + y^2$ by $x^2 + y^2 + \delta^2$) defines a modified family of smooth functions that are integrable for every $\delta > 0$, yet taking $\delta \to 0^+$ still requires separate justification. A silent denominator floor buried inside numerical code can invisibly select one particular regularization convention.

## Independent numerical and conceptual checks

Always derive both antiderivatives explicitly, differentiate them back to verify $f(x, y)$, and evaluate finite cutoff rectangles $R(\varepsilon_x, \varepsilon_y)$ in both iterated orders. Compare at least two distinct cutoff ratios (such as $c = 2$ and $c = 1/2$) while separating numerical quadrature error on a fixed rectangle from domain-cutoff dependence as $\varepsilon \to 0^+$. Sketch or describe the opposite-sign sectors $x > y$ and $x < y$ alongside the logarithmic divergence $\ln(1/\varepsilon)$ of the absolute integral; a coarse plotting grid can miss the corner singularity while its nearby mass dominates.

Retain the domain, integration order, verified antiderivative, absolute lower bound, cutoff ratio and explicit theorem-applicability conclusion. A single accurate decimal returned by a numerical routine is not a proof of integrability. [MIT OCW 18.02SC Fall 2010 Unit 3 Part A](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/) supplies link-only order-exchange/integration scope; this original signed counterexample makes the existing qualification concrete. No source proof, problem, figure, code or data is imported. All instruction is AI-assisted and remains partial and unreviewed; general integration theory, measured workload and qualified review remain open.
