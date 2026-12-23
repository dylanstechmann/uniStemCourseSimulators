# Multiple regression, residualization and prediction

A simple regression line describes one response against a single predictor. If another predictor correlates with both, the simple slope conflates their contributions. **Multiple linear regression** fits a joint mean surface and makes that conditional comparison algebraically explicit. It still does not create random assignment, repair unmeasured confounders, or prove a causal mechanism. This original foundation develops the matrix normal equations, residualization (Frisch–Waugh–Lovell), rank diagnostics, and prediction uncertainty for two predictors.

## Fit the specified model rather than three separate lines

Stipulate a linear mean model $E[y_i \mid x_i, z_i] = a + b x_i + c z_i$ with intercept $a$ and known predictor values $(x_i, z_i)$. Stacking the $n$ rows into design matrix $X = [\,\mathbf{1}\;\; x\;\; z\,] \in \mathbb{R}^{n \times 3}$ and parameter vector $\beta = (a, b, c)^{\top}$, minimizing $\|y - X\beta\|_2^2$ yields the **normal equations**:

$$
X^{\top} X \hat{\beta} = X^{\top} y, \qquad \hat{\beta} = (X^{\top} X)^{-1} X^{\top} y \quad \text{whenever } \operatorname{rank}(X) = 3.
$$

Uniqueness of $\hat{\beta}$ requires linearly independent columns in $X$. If $z_i = x_i$ identically for every row, then $\operatorname{rank}(X) = 2 < 3$ and

$$
a + b x_i + c z_i = a + (b + c)\,x_i,
$$

so the data identify only the sum $b + c$, never $b$ and $c$ individually (for instance $\beta = (1, 2, 3)^{\top}$ and $\beta = (1, 4, 1)^{\top}$ generate identical fitted values $X\beta$). An optimizer that returns one arbitrary solution vector does not supply information missing from the design.

For a worked orthogonal (balanced) synthetic design with $n = 6$ rows, let $x = (-1, -1, 0, 0, 1, 1)^{\top}$, $z = (-1, 1, -1, 1, -1, 1)^{\top}$, and $y = 5 + 2x + 3z + e$ with constructed residual vector $e = (1, -1, -2, 2, 1, -1)^{\top}$. Because $X^{\top} e = \mathbf{0}$, the fitted parameters recover $(5, 2, 3)^{\top}$ exactly and the Gram matrix is diagonal:

$$
\begin{aligned}
X^{\top} X &= \begin{pmatrix} 6 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 6 \end{pmatrix}, \qquad \hat{\beta} = \begin{pmatrix} 5 \\ 2 \\ 3 \end{pmatrix}, \qquad X^{\top} e = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}, \\
\mathrm{SSE} &= e^{\top} e = 1 + 1 + 4 + 4 + 1 + 1 = 12, \qquad \mathrm{df} = n - \operatorname{rank}(X) = 6 - 3 = 3, \qquad \mathrm{MSE} = \frac{\mathrm{SSE}}{\mathrm{df}} = \frac{12}{3} = 4.
\end{aligned}
$$

These residuals are constructed algebraic teaching inputs. Computing $\mathrm{MSE} = 4$ does not turn constructed numbers into sampled independent normal errors or biological replicates.

## A distinct rehearsal with correlated predictors

Now examine a six-row synthetic table in which $x$ and $z$ are positively correlated:

| Row | $x$ | $z$ | $y$ |
| --- | ---: | ---: | ---: |
| 1 | 0 | 0 | 2 |
| 2 | 0 | 1 | 3 |
| 3 | 1 | 1 | 4 |
| 4 | 1 | 2 | 11 |
| 5 | 2 | 2 | 12 |
| 6 | 2 | 3 | 13 |

Solving the full-rank multiple regression gives $\hat{\beta} = (a, b, c)^{\top} = (1, 2, 3)^{\top}$ with the exact same residual vector $e = (1, -1, -2, 2, 1, -1)^{\top}$, $\mathrm{SSE} = 12$, $\mathrm{df} = 3$, and $\mathrm{MSE} = 4$. In contrast, regressing $y$ on $x$ alone yields a simple slope of $b_{\text{simple}} = 5$. Because the sample slope of $z$ on $x$ is $\operatorname{Cov}(x, z) / \operatorname{Var}(x) = 1$ (using consistent sums of squares), the omitted-variable projection identity decomposes the shift exactly:

$$
b_{\text{simple}} = b + c\,\frac{\sum_{i=1}^{n}(x_i - \bar{x})(z_i - \bar{z})}{\sum_{i=1}^{n}(x_i - \bar{x})^2} = 2 + 3(1) = 5 \implies b_{\text{simple}} - b = 3.
$$

This is an exact algebraic identity for linear least-squares projections, not proof that either $x$ or $z$ exerts a causal effect on $y$.

**Residualization (Frisch–Waugh–Lovell theorem)** provides an equivalent geometric route to $b$. Let $Z = [\,\mathbf{1}\;\; z\,]$ hold the intercept and nuisance predictor, define the orthogonal residual-maker matrix $M_Z = I - Z(Z^{\top} Z)^{-1} Z^{\top}$, and project out $Z$ from both $x$ and $y$:

$$
r_x = M_Z x, \qquad r_y = M_Z y, \qquad b = \frac{r_x^{\top} r_y}{r_x^{\top} r_x} = 2 \qquad (r_x^{\top} r_x > 0).
$$

Regressing $r_y$ on $r_x$ reproduces the multiple-regression partial slope $b = 2$ exactly whenever $r_x \ne \mathbf{0}$. This derivation makes the phrase “holding $z$ linearly fixed” mathematically concrete and exposes collinearity immediately: as $x$ approaches a linear combination of $(\mathbf{1}, z)$, $\|r_x\|_2^2 \to 0$ and the slope variance blows up.

## Residual variance and coefficient uncertainty

Under a correctly specified fixed-design linear model $y = X\beta + \varepsilon$ with independent homoscedastic errors $E[\varepsilon] = \mathbf{0}$ and $\operatorname{Cov}(\varepsilon) = \sigma^2 I$, the sampling covariance matrix of $\hat{\beta}$ and its plug-in estimate are

$$
\operatorname{Cov}(\hat{\beta}) = \sigma^2 (X^{\top} X)^{-1}, \qquad \widehat{\operatorname{Cov}}(\hat{\beta}) = \mathrm{MSE}\cdot(X^{\top} X)^{-1}.
$$

Exact small-sample $t$ intervals additionally require normal errors $\varepsilon \sim \mathcal{N}(\mathbf{0}, \sigma^2 I)$. Independence and constant variance are assumptions to diagnose, not automatic consequences of solving the normal equations.

For the correlated-predictor rehearsal, inverting the $3 \times 3$ Gram matrix gives

$$
(X^{\top} X)^{-1} = \begin{pmatrix}
7/12 & 1/12 & -1/3 \\
1/12 & 11/12 & -2/3 \\
-1/3 & -2/3 & 2/3
\end{pmatrix}.
$$

Compare the diagonal entry $(X^{\top} X)^{-1}_{22} = 11/12 \approx 0.917$ against $1/4 = 0.25$ in the orthogonal design (which had the exact same marginal sum of squares $\sum (x_i - \bar{x})^2 = 4$): predictor correlation inflates the variance of $\hat{b}$ nearly fourfold and induces negative covariance ($-2/3$) between $\hat{b}$ and $\hat{c}$. Consequently, coefficient signs and individual $p$-values can shift substantially as predictors are added or dropped without establishing biological interaction or removing unmeasured confounding.

## Mean response versus a new noisy observation

Evaluate prediction at $x_0 = 1$, $z_0 = 1.5$, represented by row vector $h = (1,\; 1,\; 1.5)$. The fitted response and leverage $h(X^{\top} X)^{-1} h^{\top}$ are

$$
\begin{aligned}
\hat{y}_0 &= h\hat{\beta} = 1 + 2(1) + 3(1.5) = 7.5 = \frac{15}{2}, \\
h(X^{\top} X)^{-1} h^{\top} &= \begin{pmatrix} 1 & 1 & 1.5 \end{pmatrix}\begin{pmatrix} 7/12 & 1/12 & -1/3 \\ 1/12 & 11/12 & -2/3 \\ -1/3 & -2/3 & 2/3 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 1.5 \end{pmatrix} = \frac{1}{6}.
\end{aligned}
$$

Two fundamentally different prediction targets arise at this point—estimating the conditional mean surface $E[Y_0 \mid h] = h\beta$ versus forecasting one independent new noisy observation $Y_{\text{new}} = h\beta + \varepsilon_{\text{new}}$:

$$
\begin{aligned}
\widehat{\operatorname{SE}}(\hat{y}_0) &= \sqrt{\mathrm{MSE}\cdot h(X^{\top} X)^{-1} h^{\top}} = \sqrt{4 \cdot \frac{1}{6}} = \sqrt{\frac{2}{3}} \approx 0.81649658, \\
\widehat{\operatorname{SE}}(Y_{\text{new}} - \hat{y}_0) &= \sqrt{\mathrm{MSE}\cdot\bigl(1 + h(X^{\top} X)^{-1} h^{\top}\bigr)} = \sqrt{4\!\left(1 + \frac{1}{6}\right)} = \sqrt{\frac{14}{3}} \approx 2.1602469.
\end{aligned}
$$

Notice that $\widehat{\operatorname{SE}}_{\text{new}}^2 - \widehat{\operatorname{SE}}_{\text{mean}}^2 = \mathrm{MSE} = 4$: the extra $+1$ inside the square root accounts for irreducible variance of the new observation $\varepsilon_{\text{new}}$, not an extra fitted parameter.

These quantities are standard errors, not complete intervals until a confidence level, $t$ critical value on $\mathrm{df} = n - p$, and prediction target are specified. Extrapolation outside the design hull, predictor measurement error, shifted populations, or heteroscedasticity can invalidate their interpretation. High $R^2$ certifies neither the mean specification nor the new-observation error model.

## Retain a reproducible diagnosis

Always verify design rank, raw rows, fitted values, residual orthogonality ($X^{\top} e = \mathbf{0}$), and residual degrees of freedom ($n - \operatorname{rank}(X)$). Plot residuals against every predictor and against fitted values with explicit units and plain-text descriptions. Compare the full and reduced models explicitly, and inspect a deliberately collinear design to see rank deficiency directly. A conditional regression slope requires design evidence before supporting causal claims; adjusting for recorded covariates does not prove that all confounding has been removed.

[MIT OCW 18.05 Spring 2022 calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) class 26 supplies link-only linear/multiple-regression scope. All rows, derivations, and tasks are original and AI-assisted; no source table, code, or exercise is imported. Generalized linear models, broad model selection, and qualified statistical review remain open; the package remains partial and unreviewed.
