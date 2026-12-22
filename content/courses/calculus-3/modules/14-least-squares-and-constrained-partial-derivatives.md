# Least-squares fitting and partial derivatives with non-independent variables

The [Hessian lesson](09-hessians-constraints-and-boundary-optima.md) solved stationary equations together and classified the result with the second-derivative test. This lesson applies both steps to one of the most common optimization problems in science: choosing the line that best fits measured points. The unknowns are the line's slope and intercept, and the function being minimized is the total squared error. The second half returns to constraints from another direction. When variables are tied by an equation, "the partial derivative of $w$ with respect to $x$" is ambiguous until it says which other variable is held fixed. Differentials resolve the ambiguity. All data and relations are synthetic mathematical constructions.

The undergraduate [MIT OCW 18.02SC Multivariable Calculus (Fall 2010) Unit 2](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/) places least squares (Session 29) between optimization problems and the second-derivative test, and closes the unit with constrained differentials and the notation for held variables (Sessions 42–43). This lesson follows that pairing within the local optimization weeks. It uses 18.02SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Set up the squared-error function for a straight-line fit, derive and solve its normal equations, and confirm the minimum with the second-derivative test.
2. Fit an exponential model by taking logarithms, and explain why the result differs from a direct least-squares fit of the original data.
3. Compute partial derivatives of a function whose variables satisfy a constraint, state which variable is held fixed, and check the result with differentials or the triple-product rule.

## The squared-error function

Suppose measurements $(x_1, y_1), \dots, (x_n, y_n)$ should lie near a straight line $y = ax + b$. For a candidate slope $a$ and intercept $b$, the **residual** at point $i$ is $e_i = y_i - (ax_i + b)$, the vertical gap between the measurement and the line. Ordinary least squares chooses $(a, b)$ to minimize the sum of squared residuals:

$$
D(a, b) = \sum_{i=1}^n \bigl[y_i - (a x_i + b)\bigr]^2.
$$

Here the data pairs $(x_i, y_i)$ are fixed numbers and $(a, b)$ are the optimization variables. Squaring makes every gap nonnegative, penalizes large misses more heavily than small ones, and produces a smooth quadratic objective in $(a, b)$ whose global minimum can be found explicitly with calculus.

## The normal equations

Setting both first partial derivatives of $D(a, b)$ to zero yields the stationarity conditions

$$
\begin{aligned}
\frac{\partial D}{\partial a} &= -2 \sum_{i=1}^n x_i \bigl[y_i - (a x_i + b)\bigr] = 0, \\
\frac{\partial D}{\partial b} &= -2 \sum_{i=1}^n \bigl[y_i - (a x_i + b)\bigr] = 0.
\end{aligned}
$$

Dividing by $-2$ and expanding the sums gives a $2 \times 2$ linear system known as the **normal equations**:

$$
\begin{aligned}
a \sum_{i=1}^n x_i^2 + b \sum_{i=1}^n x_i &= \sum_{i=1}^n x_i y_i, \\
a \sum_{i=1}^n x_i + b\,n &= \sum_{i=1}^n y_i.
\end{aligned}
$$

**Synthetic example.** For the four points $(1, 2)$, $(2, 3)$, $(3, 5)$ and $(4, 6)$, the summary sums are $n = 4$, $\sum x_i = 10$, $\sum x_i^2 = 30$, $\sum y_i = 16$ and $\sum x_i y_i = 47$. Solving the normal equations gives

$$
\begin{bmatrix} 30 & 10 \\ 10 & 4 \end{bmatrix}
\begin{bmatrix} a \\ b \end{bmatrix}
= \begin{bmatrix} 47 \\ 16 \end{bmatrix}
\implies a = 1.4, \qquad b = 0.5.
$$

The fitted line $y = 1.4x + 0.5$ predicts $1.9, 3.3, 4.7, 6.1$, leaving residuals $0.1, -0.3, 0.3, -0.1$ and minimum squared error

$$
D(1.4, 0.5) = (0.1)^2 + (-0.3)^2 + (0.3)^2 + (-0.1)^2 = 0.20.
$$

The second normal equation states $\sum e_i = 0$: the residuals always sum to zero when an intercept $b$ is included, providing an immediate arithmetic check. The first normal equation states $\sum x_i e_i = 0$ (residuals are orthogonal to the predictor vector); here $(1)(0.1) + (2)(-0.3) + (3)(0.3) + (4)(-0.1) = 0.1 - 0.6 + 0.9 - 0.4 = 0$.

## Is it really a minimum?

Differentiating the normal equations once more shows that the Hessian matrix of $D(a, b)$ is constant across the entire $(a, b)$-plane:

$$
H_D = \begin{bmatrix} D_{aa} & D_{ab} \\ D_{ba} & D_{bb} \end{bmatrix}
= \begin{bmatrix} 2\sum x_i^2 & 2\sum x_i \\ 2\sum x_i & 2n \end{bmatrix}, \qquad
\det H_D = 4\left[n\sum_{i=1}^n x_i^2 - \left(\sum_{i=1}^n x_i\right)^2\right].
$$

For the synthetic example above,

$$
H_D = \begin{bmatrix} 60 & 20 \\ 20 & 8 \end{bmatrix}, \qquad
\det H_D = (60)(8) - (20)^2 = 480 - 400 = 80 > 0, \qquad
D_{aa} = 60 > 0.
$$

Hence the stationary point $(1.4, 0.5)$ is a strict local minimum, and because $H_D$ is constant and positive definite everywhere, it is the unique global minimum.

In general, rewriting the determinant in terms of the sample mean $\bar{x} = \frac{1}{n}\sum x_i$ gives

$$
\det H_D = 4n \sum_{i=1}^n (x_i - \bar{x})^2 \ge 0,
$$

which is strictly positive (by Cauchy–Schwarz) whenever at least two $x_i$ values differ. If all $x_i$ were identical, $\det H_D = 0$ and infinitely many lines through $(\bar{x}, \bar{y})$ would share the exact same squared error.

## Fitting an exponential by taking logarithms

Many decay or growth models follow $y = c\,e^{kx}$ with $c > 0$. Taking natural logarithms converts the nonlinear curve into a linear relation in the unknowns $(\ln c,\, k)$:

$$
\ln y = \ln c + k x.
$$

Fitting an ordinary least-squares line to the transformed pairs $(x_i, \ln y_i)$ yields $k$ as slope and $\ln c$ as intercept.

**Synthetic example.** For $(0, 5)$, $(1, 3)$ and $(2, 2)$, the log values are $\ln 5 \approx 1.609$, $\ln 3 \approx 1.099$ and $\ln 2 \approx 0.693$. Solving the normal equations in $(x_i, \ln y_i)$ gives

$$
k = -0.458, \qquad \ln c \approx 1.592 \implies c = e^{1.592} \approx 4.91.
$$

This log-linear fit does **not** minimize the direct squared error $\sum [y_i - c\,e^{k x_i}]^2$ in the original units. Instead, it minimizes $\sum [\ln y_i - (\ln c + k x_i)]^2$, which weights a fixed *relative* error equally at every observation (since $\Delta(\ln y) \approx \Delta y / y$). Solving the direct nonlinear least-squares problem numerically gives $c \approx 4.97$ and $k \approx -0.474$, with squared error $0.0152$ in $y$ against $0.0203$ for the log-linearized fit. Neither method is wrong; they answer different statistical questions. Roughly constant relative noise favors the log fit, whereas roughly constant absolute noise favors the direct fit. A power law $y = c\,x^p$ transforms analogously via $\ln y = \ln c + p \ln x$.

## Partial derivatives when the variables are tied

Now consider $w = xyz$ when the three variables are coupled by the constraint $z = x + y$. Because only two variables can vary independently, the bare symbol $\partial w / \partial x$ is ambiguous until the held variable is named explicitly:

$$
\begin{aligned}
\text{Hold } y \text{ fixed } (z = x + y): &\quad w = xy(x + y) = x^2 y + x y^2
\implies \left(\frac{\partial w}{\partial x}\right)_y = 2xy + y^2, \\[6pt]
\text{Hold } z \text{ fixed } (y = z - x): &\quad w = x(z - x)z = x z^2 - x^2 z
\implies \left(\frac{\partial w}{\partial x}\right)_z = z^2 - 2xz.
\end{aligned}
$$

Evaluating both derivatives at $(x, y, z) = (1, 2, 3)$ gives $(\partial w/\partial x)_y = 2(1)(2) + 2^2 = 8$ and $(\partial w/\partial x)_z = 3^2 - 2(1)(3) = 3$. The subscript naming the held variable is part of the derivative's definition, not optional decoration.

**Differentials give both at once.** Taking total differentials of both $w = xyz$ and $z = x + y$ at $(1, 2, 3)$ yields

$$
\begin{aligned}
dw &= yz\,dx + xz\,dy + xy\,dz = 6\,dx + 3\,dy + 2\,dz, \\
dz &= dx + dy.
\end{aligned}
$$

- To hold $y$ fixed, set $dy = 0$: then $dz = dx$ and $dw = (6 + 2)\,dx = 8\,dx$, so $(\partial w/\partial x)_y = 8$.
- To hold $z$ fixed, set $dz = 0$: then $dy = -dx$ and $dw = (6 - 3)\,dx = 3\,dx$, so $(\partial w/\partial x)_z = 3$.

Differential bookkeeping avoids solving the constraint explicitly, which is indispensable when the constraint cannot be isolated in closed form.

## The triple-product rule

For any smooth implicit constraint $F(x, y, z) = 0$ with nonzero partial derivatives $F_x, F_y, F_z$, setting $dF = F_x\,dx + F_y\,dy + F_z\,dz = 0$ gives $(\partial x/\partial y)_z = -F_y/F_x$, $(\partial y/\partial z)_x = -F_z/F_y$ and $(\partial z/\partial x)_y = -F_x/F_z$. Multiplying all three cyclic derivatives yields the **triple-product rule**:

$$
\left(\frac{\partial x}{\partial y}\right)_z
\left(\frac{\partial y}{\partial z}\right)_x
\left(\frac{\partial z}{\partial x}\right)_y
= \left(-\frac{F_y}{F_x}\right)\left(-\frac{F_z}{F_y}\right)\left(-\frac{F_x}{F_z}\right)
= -1.
$$

The minus sign is essential: treating constrained partial derivatives as ordinary fractions that cancel to $+1$ is an algebraic error.

**Synthetic example.** Take the state relation $PV = 10T$ at $P = 2$, $V = 5$ and $T = 1$:

$$
\begin{aligned}
\left(\frac{\partial P}{\partial V}\right)_T &= -\frac{10T}{V^2} = -\frac{P}{V} = -0.4, \\
\left(\frac{\partial V}{\partial T}\right)_P &= \frac{10}{P} = 5, \\
\left(\frac{\partial T}{\partial P}\right)_V &= \frac{V}{10} = 0.5, \\[4pt]
(-0.4)(5)(0.5) &= -1.
\end{aligned}
$$

Thermodynamics relies heavily on subscripted partial-derivative notation because a system's state can be parameterized by multiple pairs of variables, and every rate depends on which state variable is held fixed.

## Common mistakes

- Minimizing the sum of signed residuals $\sum e_i$ rather than $\sum e_i^2$; positive and negative gaps cancel, so every line through $(\bar{x}, \bar{y})$ scores zero.
- Treating the fixed data $(x_i, y_i)$ as variables and $(a, b)$ as constants when differentiating $D(a, b)$.
- Reporting a log-transformed fit as if it minimized squared error in the original $y$ units.
- Taking logarithms of zero or negative values in an exponential or power-law fit.
- Writing $\partial w / \partial x$ for constrained variables without stating which variable is held fixed.
- Cancelling the cyclic triple product to $+1$ instead of $-1$.

## Worked example

**Problem.** Measurements $(0, 1)$, $(1, 3)$, $(2, 4)$ and $(3, 6)$ are synthetic. Find the least-squares line, confirm it is the global minimum, and check the residuals.

**Step 1 (sums).** Count $n = 4$ and compute $\sum x_i = 6$, $\sum x_i^2 = 14$, $\sum y_i = 14$ and $\sum x_i y_i = 29$.

**Step 2 (normal equations).** Solve the $2 \times 2$ linear system:

$$
\begin{aligned}
14a + 6b &= 29, \\
6a + 4b &= 14
\end{aligned}
\implies a = 1.6, \qquad b = 1.1.
$$

**Step 3 (Hessian classification).** The constant Hessian is

$$
H_D = \begin{bmatrix} 28 & 12 \\ 12 & 8 \end{bmatrix}, \qquad
\det H_D = (28)(8) - (12)^2 = 224 - 144 = 80 > 0, \qquad
D_{aa} = 28 > 0,
$$

confirming that $(1.6, 1.1)$ is the unique global minimum.

**Step 4 (residual and curvature check).** The fitted values are $1.1, 2.7, 4.3, 5.9$ and the residuals are $-0.1, 0.3, -0.3, 0.1$, which sum to $0$ and give $D(1.6, 1.1) = 0.20$. Shifting the intercept up by $\Delta b = 0.1$ raises $D$ by $4 \times (0.1)^2 = 0.04$, matching the exact quadratic Taylor increment $\tfrac{1}{2} D_{bb}(\Delta b)^2 = \tfrac{1}{2}(8)(0.01) = 0.04$.

## Limits of this lesson

All data, models and relations are synthetic. The lesson fits lines and log-linearized exponentials by ordinary least squares with vertical residuals. It does not develop weighted or total least squares, matrix formulations, uncertainty in the fitted parameters, outliers, model selection or statistical inference. Direct nonlinear fits are mentioned only for comparison. Practice checks selected numerical values and interpretations; it does not grade a derivation or a choice of model. Original explanation and examples were developed with substantial AI assistance. The course remains partial, unreviewed and formative-only.
