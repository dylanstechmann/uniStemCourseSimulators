# Joint laws, conditioning and total variance

A marginal distribution describes one random quantity. A **joint law** describes which combinations $(X, Y)$ can occur together and how probability is distributed across them. It supplies the full information needed for conditional prediction, covariance, and dependence. Separate marginal means and standard deviations do not determine the joint law. This original foundation extends the introductory probability reading from event denominators to explicit discrete and continuous joint models.

## A discrete dependence that correlation misses

Let $X$ take the values $-1$, $0$, and $1$ with equal probabilities $1/3$, and define $Y = X^2$. The three possible pairs $(-1, 1)$, $(0, 0)$, and $(1, 1)$ each carry probability $1/3$. Evaluating the marginal moments, covariance, and correlation directly yields

$$
\begin{aligned}
E[X] &= \frac{-1 + 0 + 1}{3} = 0, \qquad E[Y] = \frac{1 + 0 + 1}{3} = \frac{2}{3}, \\
\operatorname{Var}(X) &= E[X^2] - (E[X])^2 = \frac{2}{3}, \qquad \operatorname{Var}(Y) = E[Y^2] - (E[Y])^2 = \frac{2}{3} - \frac{4}{9} = \frac{2}{9}, \\
\operatorname{Cov}(X, Y) &= E[XY] - E[X]\,E[Y] = E[X^3] - 0 = \frac{-1 + 0 + 1}{3} = 0 \implies \operatorname{Corr}(X, Y) = 0.
\end{aligned}
$$

Both variances are strictly positive, yet the linear correlation vanishes. Nevertheless $X$ and $Y$ are strongly dependent: knowing $Y = 0$ forces $X = 0$ with certainty, whereas independence requires the joint mass function to factor at every pair:

$$
P(X = 0,\, Y = 0) = \frac{1}{3} \ne \frac{1}{3}\cdot\frac{1}{3} = P(X = 0)\,P(Y = 0).
$$

Zero covariance constrains only one bilinear average; it does not imply factorization. A scatter plot here lies on the exact parabola $Y = X^2$ even though linear correlation is zero.

## A continuous rehearsal with a declared support

For a distinct continuous model, stipulate the joint probability density

$$
f(x, y) = \begin{cases}
2, & 0 < y < x < 1, \\
0, & \text{otherwise.}
\end{cases}
$$

Because the triangular support $T = \{(x, y) : 0 < y < x < 1\}$ has area $1/2$, integrating $f(x, y) = 2$ over $T$ normalizes cleanly to $\int_0^1 \int_0^x 2\,dy\,dx = 1$. A density value can exceed $1$; probabilities over regions—obtained by integrating $f$—always remain in $[0, 1]$.

Obtaining each marginal density requires integrating over the slice permitted by the triangular support $0 < y < x < 1$:

$$
\begin{aligned}
f_X(x) &= \int_0^x 2\,dy = 2x \qquad (0 < x < 1), \\
f_Y(y) &= \int_y^1 2\,dx = 2(1 - y) \qquad (0 < y < 1).
\end{aligned}
$$

Both marginals integrate to $1$ on $(0, 1)$. Evaluating the marginal first and second moments, product expectation, covariance, and correlation gives

$$
\begin{aligned}
E[X] &= \int_0^1 x(2x)\,dx = \frac{2}{3}, & E[X^2] &= \int_0^1 x^2(2x)\,dx = \frac{1}{2}, & \operatorname{Var}(X) &= \frac{1}{2} - \frac{4}{9} = \frac{1}{18}, \\
E[Y] &= \int_0^1 y\cdot 2(1 - y)\,dy = \frac{1}{3}, & E[Y^2] &= \int_0^1 y^2\cdot 2(1 - y)\,dy = \frac{1}{6}, & \operatorname{Var}(Y) &= \frac{1}{6} - \frac{1}{9} = \frac{1}{18}, \\
E[XY] &= \int_0^1 \int_0^x 2xy\,dy\,dx = \int_0^1 x^3\,dx = \frac{1}{4}, \\
\operatorname{Cov}(X, Y) &= \frac{1}{4} - \left(\frac{2}{3}\right)\!\left(\frac{1}{3}\right) = \frac{1}{36}, & \operatorname{Corr}(X, Y) &= \frac{1/36}{\sqrt{(1/18)(1/18)}} = \frac{1}{2}.
\end{aligned}
$$

These values characterize the invented triangular model, not a measured biological relationship. Notice that an independent joint model with the exact same marginals $f_X(x)\,f_Y(y) = 4x(1 - y)$ would assign positive density on the upper triangle $y > x$, where the true joint density is zero. Non-rectangular support geometry immediately proves dependence even before computing covariance.

## Condition on the right reference set

For any interior $x \in (0, 1)$ where $f_X(x) = 2x > 0$, the conditional density of $Y$ given $X = x$ is uniform on $(0, x)$:

$$
\begin{aligned}
f_{Y \mid X}(y \mid x) &= \frac{f(x, y)}{f_X(x)} = \frac{2}{2x} = \frac{1}{x}, \qquad 0 < y < x, \\
E[Y \mid X = x] &= \frac{x}{2}, \qquad \operatorname{Var}(Y \mid X = x) = \frac{x^2}{12}.
\end{aligned}
$$

At $x = 0.6$, the conditional mean is $E[Y \mid X = 0.6] = 0.3$, distinct from the unconditional mean $E[Y] = 1/3$. Conditioning on $X = x$ is defined through the ratio of densities rather than dividing two zero-probability exact-point events; it applies wherever $f_X(x) > 0$, up to standard probability-zero conventions. Conditioning and causal intervention also remain distinct: a mathematical conditional density alone supplies no randomized causal comparison.

For the event $\{Y < 1/4\}$, integrating the marginal density $f_Y$ and integrating the joint density over the trapezoidal slice $\{0 < y < 1/4,\; y < x < 1\}$ give the exact same probability:

$$
P\!\left(Y < \frac{1}{4}\right) = \int_0^{1/4} 2(1 - y)\,dy = \int_0^{1/4}\!\int_y^1 2\,dx\,dy = \left[2y - y^2\right]_0^{1/4} = 2\!\left(\frac{1}{4}\right) - \left(\frac{1}{4}\right)^2 = \frac{7}{16}.
$$

Using a naive rectangular integration domain $(0, 1) \times (0, 1/4)$ would integrate over impossible pairs with $y > x$ and produce the wrong probability.

## Derive the total-variance ledger

Decompose $Y - E[Y] = \bigl(Y - E[Y \mid X]\bigr) + \bigl(E[Y \mid X] - E[Y]\bigr)$. Because the residual $Y - E[Y \mid X]$ has conditional mean zero given $X$, the cross-product expectation vanishes by the tower property, yielding the **Law of Total Variance (Eve's law)**:

$$
\begin{aligned}
\operatorname{Var}(Y) &= E\!\left[\operatorname{Var}(Y \mid X)\right] + \operatorname{Var}\!\bigl(E[Y \mid X]\bigr), \\
E\!\left[\operatorname{Var}(Y \mid X)\right] &= E\!\left[\frac{X^2}{12}\right] = \frac{1/2}{12} = \frac{1}{24}, \\
\operatorname{Var}\!\bigl(E[Y \mid X]\bigr) &= \operatorname{Var}\!\left(\frac{X}{2}\right) = \frac{1}{4}\operatorname{Var}(X) = \frac{1}{4}\cdot\frac{1}{18} = \frac{1}{72}, \\
\frac{1}{24} + \frac{1}{72} &= \frac{3 + 1}{72} = \frac{4}{72} = \frac{1}{18} = \operatorname{Var}(Y).
\end{aligned}
$$

The two nonnegative terms partition total variance into expected *within-$X$* variance ($1/24$) and *between-$X$* variance of the conditional mean ($1/72$), closing cleanly to $1/18$. Those algebraic pieces are not automatically instrument and biological variance components; that physical interpretation requires an explicit scientific measurement model.

For any two variables with finite nonzero variances, the Cauchy–Schwarz inequality enforces the covariance and correlation bounds:

$$
\bigl|\operatorname{Cov}(X, Y)\bigr| \le \sqrt{\operatorname{Var}(X)\,\operatorname{Var}(Y)} \iff -1 \le \operatorname{Corr}(X, Y) \le 1.
$$

Our triangular values satisfy $1/36 \le 1/18$ ($\rho = 1/2 \in [-1, 1]$). Passing this check is necessary for any valid moment specification, but it neither identifies the full joint law nor establishes independence.

## Verify and communicate the law

Always state the declared support, normalization check, marginals, and units before reporting moments. Cross-check event probabilities by two integration orders and verify the total-variance decomposition independently. A simulation cloud can illustrate a joint law numerically, but finite simulated points are neither a normalization proof nor evidence that an empirical population obeys the law. Likewise, an approximately normal sample mean under the Central Limit Theorem does not make the raw triangular observations jointly normal or independent.

[MIT OCW 18.05 Spring 2022 calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) classes 4–7 provide link-only random-variable/joint-law scope. All examples and derivations are original with substantial AI assistance; no source problem, prose, figure, or data is imported. General measure-theoretic conditioning and broad distribution families remain outside this selected undergraduate treatment. The package remains partial and unreviewed.
