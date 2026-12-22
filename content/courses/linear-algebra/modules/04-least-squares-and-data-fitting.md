# Least squares and data fitting

An overdetermined system has more equations than unknowns ($m > n$), and measured data rarely satisfy every equation exactly. Least squares chooses the parameter vector whose predicted outputs are closest to the observations in squared Euclidean distance. The algebra gives a precise fitting rule; residual analysis and study design determine what the fitted model can reasonably tell us.

## Learning objectives

By the end of this lesson, you should be able to:

1. Derive normal equations for a full-rank linear model.
2. Interpret residuals and avoid overclaiming from fit quality.

## Set up the model and residual

Write the overdetermined linear model as

$$
A\mathbf{x} \approx \mathbf{b}, \qquad A \in \mathbb{R}^{m \times n}, \quad \mathbf{x} \in \mathbb{R}^n, \quad \mathbf{b} \in \mathbb{R}^m,
$$

where each row of $A$ contains the predictors for one observation, $\mathbf{x}$ contains the unknown coefficients, and $\mathbf{b}$ contains the observed outcomes. For a line $y = a + m t$, the coefficient vector is $\mathbf{x} = (a, m)^\top$, and the row for a measurement at predictor value $t_i$ is $\begin{bmatrix}1 & t_i\end{bmatrix}$. The fitted values are $\hat{\mathbf{b}} = A\mathbf{x}$. Define the residual vector as

$$
\mathbf{r} = \mathbf{b} - A\mathbf{x}.
$$

The sign convention is observed minus predicted. Ordinary least squares minimizes the sum of squared residuals:

$$
J(\mathbf{x}) = \|A\mathbf{x} - \mathbf{b}\|_2^2 = (A\mathbf{x} - \mathbf{b})^\top (A\mathbf{x} - \mathbf{b}).
$$

Squaring makes positive and negative residuals contribute to the total discrepancy without canceling. It also gives larger residuals more influence because their contributions grow quadratically. That weighting can be useful for some error models, but it makes least squares sensitive to outliers.

## Derive the normal equations

Expand the quadratic objective using $(A\mathbf{x})^\top\mathbf{b} = \mathbf{b}^\top(A\mathbf{x})$:

$$
J(\mathbf{x}) = \mathbf{x}^\top A^\top A\mathbf{x} - 2\mathbf{x}^\top A^\top\mathbf{b} + \mathbf{b}^\top\mathbf{b}.
$$

Its gradient with respect to $\mathbf{x}$ is $\nabla J(\mathbf{x}) = 2A^\top A\mathbf{x} - 2A^\top\mathbf{b}$. Setting the gradient to $\mathbf{0}$ yields the normal equations:

$$
A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}.
$$

To confirm that $\hat{\mathbf{x}}$ is a global minimum rather than merely a stationary point, substitute $\mathbf{x} = \hat{\mathbf{x}} + \boldsymbol{\delta}$ and use $A^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$:

$$
\|A(\hat{\mathbf{x}} + \boldsymbol{\delta}) - \mathbf{b}\|_2^2 = \|A\hat{\mathbf{x}} - \mathbf{b}\|_2^2 + \|A\boldsymbol{\delta}\|_2^2 \ge \|A\hat{\mathbf{x}} - \mathbf{b}\|_2^2.
$$

If the columns of $A$ are linearly independent, $A$ has full column rank ($N(A) = \{\mathbf{0}\}$), so $\|A\boldsymbol{\delta}\|_2^2 > 0$ for every $\boldsymbol{\delta} \ne \mathbf{0}$ and $A^\top A$ is symmetric positive definite and invertible. The unique minimizer and orthogonal projection onto $C(A)$ are then

$$
\hat{\mathbf{x}} = (A^\top A)^{-1}A^\top\mathbf{b}, \qquad \hat{\mathbf{b}} = A\hat{\mathbf{x}} = P\mathbf{b}, \qquad P = A(A^\top A)^{-1}A^\top.
$$

If the columns of $A$ are dependent, some coefficient combinations produce the same fitted values; least squares may still find a best prediction $\hat{\mathbf{b}} \in C(A)$, but the coefficients $\hat{\mathbf{x}}$ are not uniquely identified without an added convention or constraint.

The geometric interpretation is orthogonal projection. The fitted vector $A\hat{\mathbf{x}}$ lies in the column space $C(A)$, and it is the closest vector in that space to $\mathbf{b}$. At the minimum, the residual is orthogonal to every column of $A$:

$$
A^\top\mathbf{r} = A^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}, \qquad \mathbf{r} \in N(A^\top).
$$

This orthogonality condition is algebraically equivalent to the normal equations. It says the remaining error cannot be reduced by moving the fitted vector in any direction allowed by the model's columns. It does not say the model is true or that the residuals are random.

## Worked example: fit three observations

Consider the synthetic observations $(t, y) = (0, 1), (1, 2), (2, 2)$, and fit $y = a + m t$. Then

$$
A = \begin{bmatrix}1 & 0 \\ 1 & 1 \\ 1 & 2\end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix}1 \\ 2 \\ 2\end{bmatrix}.
$$

Computing the Gram matrix $A^\top A$ and right-hand side $A^\top\mathbf{b}$ produces the normal equations:

$$
A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}
\implies
\begin{bmatrix}3 & 3 \\ 3 & 5\end{bmatrix}\begin{bmatrix}a \\ m\end{bmatrix} = \begin{bmatrix}5 \\ 6\end{bmatrix}.
$$

Subtracting the first scalar equation ($3a + 3m = 5$) from the second ($3a + 5m = 6$) gives $2m = 1$, so $m = 1/2$; substituting back gives $a = 7/6$. The fitted line is $\hat{y} = \frac{7}{6} + \frac{1}{2}t$, with fitted values $\hat{\mathbf{b}} = (7/6, 5/3, 13/6)^\top$ and residual vector

$$
\mathbf{r} = \mathbf{b} - A\hat{\mathbf{x}} = \begin{bmatrix}1 - 7/6 \\ 2 - 5/3 \\ 2 - 13/6\end{bmatrix} = \begin{bmatrix}-1/6 \\ 1/3 \\ -1/6\end{bmatrix}.
$$

Their sum is $-\frac{1}{6} + \frac{1}{3} - \frac{1}{6} = 0$ and their predictor-weighted sum is $0\cdot(-\frac{1}{6}) + 1\cdot(\frac{1}{3}) + 2\cdot(-\frac{1}{6}) = 0$, confirming $A^\top\mathbf{r} = \mathbf{0}$. The residual sum of squares is $\|\mathbf{r}\|_2^2 = \frac{1}{36} + \frac{4}{36} + \frac{1}{36} = \frac{1}{6}$. The data are not exactly on a line, so the residuals show the remaining mismatch rather than disappearing into a perfect-fit claim. All values here are synthetic teaching data.

## Read the residuals, not just a score

Residuals help reveal which errors remain after fitting. Plot them against predictor values, fitted values, time, or other design variables. A curved pattern may suggest a missing nonlinear term; a trend over time may suggest drift; a widening spread may indicate changing variance; and a cluster or isolated large residual may reveal a subgroup, data issue, or influential observation. These patterns are diagnostic clues, not automatic instructions to add parameters. Use the design and subject context to decide what follow-up is justified.

A high $R^2$ or small average error does not establish that the functional form is appropriate, that important predictors are included, or that the model predicts new observations well. A model can fit the observed range and extrapolate poorly. It can also be predictive without identifying a causal relationship. Residual checks, uncertainty estimates, validation on data not used to fit the model, and a clear account of the domain all matter.

## Rank, scaling, and numerical solution

For a line with an intercept, the columns of $A$ are the constant vector $\mathbf{1}$ and the predictor vector $\mathbf{t}$. If all predictor values are identical, those columns are dependent ($\operatorname{rank}(A) = 1$) and slope and intercept cannot both be uniquely determined from the data. If they vary only slightly, the design may be full rank but poorly conditioned: small measurement changes can produce large coefficient changes. Centering or rescaling predictors can improve numerical behavior and interpretation, but it does not add information to the observations.

Although the normal equations are useful for derivation, explicitly forming $A^\top A$ can amplify conditioning problems: in the $2$-norm, for a full-column-rank matrix $A$,

$$
\kappa_2(A^\top A) = \kappa_2(A)^2.
$$

Numerical software commonly uses $QR$ factorization or singular value decomposition (SVD) for a more stable solution. The following lessons develop calibration fits, geometric projection, and the $QR$ approach. A computed coefficient should be reported with units, data range, assumptions, and uncertainty appropriate to the application.

## Weighted least squares

If observation errors have different known variances, a justified weighted objective can give less influence to noisier measurements. For independent errors with known variances $\sigma_i^2 > 0$, choose the diagonal weight matrix $W = \operatorname{diag}(1/\sigma_1^2, \dots, 1/\sigma_m^2)$ and minimize

$$
J_W(\mathbf{x}) = (\mathbf{b} - A\mathbf{x})^\top W (\mathbf{b} - A\mathbf{x}) = \sum_{i=1}^m \frac{(b_i - (A\mathbf{x})_i)^2}{\sigma_i^2}
\implies
A^\top W A\hat{\mathbf{x}}_W = A^\top W\mathbf{b}.
$$

Weights should come from a measurement model or a stated design rationale, not from a desire to make residuals look better. Weighting changes the objective and estimand; it does not remove bias, correct an omitted variable, or guarantee an adequate model.

## Common reasoning errors

- Applying ordinary least squares when the design matrix does not have full column rank and reporting a unique coefficient vector.
- Assuming the residuals must sum to zero even when the model has no intercept column.
- Treating residual orthogonality ($A^\top\mathbf{r} = \mathbf{0}$) as evidence that the model assumptions are correct.
- Using $R^2$ alone to dismiss systematic residual structure.
- Solving normal equations numerically without considering conditioning ($\kappa_2(A^\top A) = \kappa_2(A)^2$).
- Choosing weights after looking at the desired result or using weights as a substitute for a measurement model.
- Interpreting a fitted association as a causal effect or extrapolating beyond the observed predictor range without support.

## Further study

MIT OpenCourseWare 18.06SC, *Linear Algebra*, Massachusetts Institute of Technology, offers independent study materials for [Projection Matrices and Least Squares](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/projection-matrices-and-least-squares/) and [Orthogonal Vectors and Subspaces](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/orthogonal-vectors-and-subspaces/). These links are for further study; no source text or problem has been reused in this reading.

## Limits of this lesson

The worked data are synthetic and the least-squares derivation assumes a linear model in its coefficients. Real analyses also require a justified error model, appropriate sampling, uncertainty estimation, and validation in the intended use domain. A small residual cannot establish causality or validate those assumptions.
