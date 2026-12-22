# Interpolation: exact fit at nodes, error between them

Regression estimates a trend from observations under a chosen loss function. Interpolation solves a different problem: it constructs a function that passes through the supplied tabulated values. This lesson builds a quadratic interpolant, checks it against a known function between nodes, and shows why interpolation does not automatically justify extrapolation.

## Learning objectives

By the end of this lesson, you should be able to:

1. Construct and evaluate a low-degree Lagrange interpolant from tabulated values.
2. Compare interpolated values with a known function and describe the error and domain limits.
3. Choose between interpolation and regression for exact tables and noisy measurements.

## Lagrange interpolation

For $n + 1$ distinct nodes $x_0, x_1, \dots, x_n$ with tabulated values $y_0, y_1, \dots, y_n$, the unique polynomial $p_n$ of degree at most $n$ passing through every pair $(x_i, y_i)$ is written in **Lagrange form** as

$$
p_n(x) = \sum_{i=0}^{n} y_i L_i(x), \qquad L_i(x) = \prod_{\substack{j=0\\j \ne i}}^{n} \frac{x - x_j}{x_i - x_j}.
$$

Each Lagrange cardinal basis polynomial satisfies the Kronecker delta property $L_i(x_k) = \delta_{ik}$ (equal to $1$ at $x_i$ and $0$ at every other node $x_k$, $k \ne i$). Therefore $p_n(x_i) = y_i$ for every supplied pair. That exact match is part of the construction; it does not show that the table has no measurement noise or that the function is accurately represented between nodes.

## Worked example: a quadratic between three nodes

Take the smooth function $f(x) = \frac{1}{1 + x^2}$ and the synthetic table

| $x_i$ | $0$ | $1$ | $2$ |
|---:|---:|---:|---:|
| $y_i = f(x_i)$ | $1$ | $0.5$ | $0.2$ |

Constructing the three quadratic Lagrange basis polynomials explicitly gives

$$
L_0(x) = \frac{(x - 1)(x - 2)}{(0 - 1)(0 - 2)} = \frac{x^2 - 3x + 2}{2}, \qquad
L_1(x) = \frac{x(x - 2)}{(1 - 0)(1 - 2)} = -x^2 + 2x, \qquad
L_2(x) = \frac{x(x - 1)}{(2 - 0)(2 - 1)} = \frac{x^2 - x}{2}.
$$

Combining $p_2(x) = 1 \cdot L_0(x) + 0.5 \cdot L_1(x) + 0.2 \cdot L_2(x)$ simplifies to

$$
p_2(x) = 1 - 0.6x + 0.1x^2.
$$

At $x = 0.5$, the interpolant gives $p_2(0.5) = 1 - 0.3 + 0.025 = 0.725$ (with $L_2(0.5) = (0.5)(-0.5)/2 = -0.125$), whereas the known function gives $f(0.5) = \frac{1}{1 + 0.25} = 0.8$. The signed interpolation error $p_2(0.5) - f(0.5)$ is $-0.075$. A straight-line interpolation using only the first two nodes $(0, 1)$ and $(1, 0.5)$ gives $0.75$ at the same point, so adding a node did not improve this particular local estimate. Error depends on the function, node locations and degree.

## Interpolation error, extrapolation and Runge oscillation

When $f \in C^{n+1}(I)$ on an interval $I$ containing both the nodes $x_0, \dots, x_n$ and the evaluation point $x$, the **Cauchy polynomial interpolation remainder theorem** gives

$$
f(x) - p_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\,\omega_{n+1}(x), \qquad \omega_{n+1}(x) = \prod_{i=0}^{n} (x - x_i),
$$

for some $\xi \in I$. The error splits into two distinct factors: the $(n+1)$th derivative of $f$ and the **nodal polynomial** $\omega_{n+1}(x)$. Inside $[0, 2]$ at $x = 0.5$, $|\omega_3(0.5)| = |(0.5)(-0.5)(-1.5)| = 0.375$. At $x = 4$, outside the sampled interval $[0, 2]$, the nodal product explodes to $|\omega_3(4)| = (4)(3)(2) = 24$ (a $64$-fold amplification!), and the same quadratic gives $p_2(4) = 1 - 2.4 + 1.6 = 0.2$, while $f(4) = \frac{1}{17} \approx 0.0588$. This is extrapolation, where the data provide far less control over the result.

Even strictly *inside* an interval, raising the degree $n$ on equally spaced nodes does not guarantee convergence — the **Runge phenomenon**, classically demonstrated on $f(x) = \frac{1}{1 + 25x^2}$ on $[-1, 1]$, where $\max_{[-1,1]} |f(x) - p_n(x)| \to \infty$ as $n \to \infty$ near the interval endpoints. Clustering nodes near the endpoints using **Chebyshev nodes** minimizes the worst-case nodal product on $[-1, 1]$:

$$
x_k = \cos\!\left(\frac{2k + 1}{2n + 2}\,\pi\right) \quad (k = 0, \dots, n) \implies \max_{x \in [-1, 1]} \left|\prod_{k=0}^{n} (x - x_k)\right| = \frac{1}{2^n},
$$

giving the tightest uniform polynomial bound $|f(x) - p_n(x)| \le \frac{1}{2^n (n+1)!}\max_{[-1,1]} |f^{(n+1)}|$.

## Interpolation or regression?

- Interpolation is suitable when the supplied values are to be reproduced exactly, such as a trusted table or a deterministic model sampled at selected inputs.
- Regression is usually preferable when observations contain noise and the goal is to estimate a trend or relationship. A least-squares fit generally will not pass through every noisy point.
- High-degree global polynomials on equally spaced nodes can oscillate violently near interval endpoints (Runge phenomenon). Piecewise methods (such as cubic splines) or Chebyshev nodes can be far more stable, though their choice and error properties require separate analysis.
- Neither a small interpolation error on one example nor an exact match at the nodes establishes validity outside the sampled domain.

MIT OCW 2.086 Fall 2014 places interpolation in its opening numerical-calculus unit and later treats least-squares fitting and regression. This lesson is a small original comparison, not that full numerical-methods sequence; the course still omits a systematic interpolation algorithm and implementation study.
