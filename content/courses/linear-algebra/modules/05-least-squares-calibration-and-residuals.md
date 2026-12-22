# Least squares as linear algebra: fitting a calibration line, normal equations and reading residuals

Almost every quantitative assay depends on a calibration curve: known standards are measured, a line is fitted, and unknown samples are read off it. The fit is a least-squares problem, and least squares is linear algebra: an overdetermined system $A\mathbf{x} \approx \mathbf{b}$ with more equations than unknowns. This lesson sets up a calibration fit as a matrix problem, solves the normal equations by hand, interprets the residuals geometrically, and uses the fitted line to read an unknown, with the cautions that apply.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write a straight-line fit as an overdetermined system $A\mathbf{x} \approx \mathbf{b}$ and form and solve the normal equations $A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}$.
2. Compute residuals and $R^2$, and explain why the residual vector is orthogonal to the columns of $A$.
3. Use a fitted calibration to estimate an unknown and evaluate when the fit or its use is unreliable.

## The overdetermined system

**Synthetic calibration data:** standards at concentrations $x_i \in \{0.0, 1.0, 2.0, 3.0, 4.0\}\;\mu\text{M}$ give signals $y_i \in \{0.1, 2.1, 3.9, 6.2, 7.9\}$ (arbitrary units). We fit the affine model $y \approx \beta_0 + \beta_1 x$. Each standard supplies one row of the design matrix $A \in \mathbb{R}^{5 \times 2}$, yielding the overdetermined matrix equation $A\mathbf{x} \approx \mathbf{b}$:

$$
A = \begin{bmatrix}
1 & x_1 \\
1 & x_2 \\
1 & x_3 \\
1 & x_4 \\
1 & x_5
\end{bmatrix}
=
\begin{bmatrix}
1 & 0.0 \\
1 & 1.0 \\
1 & 2.0 \\
1 & 3.0 \\
1 & 4.0
\end{bmatrix},
\qquad
\mathbf{x} = \begin{bmatrix}\beta_0 \\ \beta_1\end{bmatrix},
\qquad
\mathbf{b} = \begin{bmatrix}0.1 \\ 2.1 \\ 3.9 \\ 6.2 \\ 7.9\end{bmatrix}.
$$

Five equations in two unknowns have no exact solution when the points are not perfectly collinear ($\mathbf{b} \notin C(A)$). Ordinary least squares chooses $\hat{\mathbf{x}} = (\hat{\beta}_0, \hat{\beta}_1)^\top$ to minimize the sum of squared residuals:

$$
\min_{\mathbf{x} \in \mathbb{R}^2} \|\mathbf{b} - A\mathbf{x}\|_2^2 = \min_{\beta_0, \beta_1} \sum_{i=1}^5 \left(y_i - \beta_0 - \beta_1 x_i\right)^2.
$$

## The normal equations

Setting the gradient of $\|\mathbf{b} - A\mathbf{x}\|_2^2$ to zero yields the normal equations $A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}$. For any straight-line fit with $n$ standards, the $2 \times 2$ Gram matrix and right-hand side take the closed form

$$
A^\top A = \begin{bmatrix}
n & \sum_{i=1}^n x_i \\
\sum_{i=1}^n x_i & \sum_{i=1}^n x_i^2
\end{bmatrix}
=
\begin{bmatrix}
5 & 10 \\
10 & 30
\end{bmatrix},
\qquad
A^\top\mathbf{b} = \begin{bmatrix}
\sum_{i=1}^n y_i \\
\sum_{i=1}^n x_i y_i
\end{bmatrix}
=
\begin{bmatrix}
20.2 \\
60.1
\end{bmatrix}.
$$

The determinant of $A^\top A$ is $\det(A^\top A) = n\sum_{i=1}^n x_i^2 - \left(\sum_{i=1}^n x_i\right)^2 = 5(30) - 10^2 = 50$. Notice that by the Cauchy–Schwarz inequality, $n\sum x_i^2 - (\sum x_i)^2 = n\sum (x_i - \bar{x})^2 > 0$ whenever the standard concentrations are not all identical. Solving the $2 \times 2$ normal system by Cramer's rule gives

$$
\hat{\beta}_1 = \frac{n\sum_{i=1}^n x_i y_i - \left(\sum_{i=1}^n x_i\right)\left(\sum_{i=1}^n y_i\right)}{\det(A^\top A)} = \frac{5(60.1) - 10(20.2)}{50} = \frac{98.5}{50} = 1.970,
$$

$$
\hat{\beta}_0 = \frac{\left(\sum_{i=1}^n y_i\right)\left(\sum_{i=1}^n x_i^2\right) - \left(\sum_{i=1}^n x_i\right)\left(\sum_{i=1}^n x_i y_i\right)}{\det(A^\top A)} = \frac{20.2(30) - 10(60.1)}{50} = \frac{5.0}{50} = 0.100.
$$

The fitted calibration line is $\hat{y} = 0.100 + 1.970x$. The Gram matrix $A^\top A$ is invertible if and only if the columns of $A$ are linearly independent, which for a line means the standards span more than one distinct concentration $x$. A design with standards bunched tightly together makes $\sum (x_i - \bar{x})^2$ small, leaving $A^\top A$ poorly conditioned and the slope poorly determined.

## Residuals and their geometry

Evaluating the fitted values $\hat{\mathbf{b}} = A\hat{\mathbf{x}} = (0.100, 2.070, 4.040, 6.010, 7.980)^\top$ yields the residual vector

$$
\mathbf{r} = \mathbf{b} - A\hat{\mathbf{x}} = \begin{bmatrix}0.000 \\ 0.030 \\ -0.140 \\ 0.190 \\ -0.080\end{bmatrix}.
$$

Two algebraic conservation laws follow directly from rearranging the normal equations into $A^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$:

$$
A^\top\mathbf{r} = \mathbf{0} \iff \sum_{i=1}^n r_i = 0 \quad \text{and} \quad \sum_{i=1}^n x_i r_i = 0.
$$

Because the first column of $A$ is $\mathbf{1}$, the residuals sum to zero ($0.000 + 0.030 - 0.140 + 0.190 - 0.080 = 0$); because the second column is $\mathbf{x}$, the residuals are orthogonal to (uncorrelated with) $x$. Geometrically, $\hat{\mathbf{b}} = A\hat{\mathbf{x}} = P\mathbf{b}$ with projection matrix $P = A(A^\top A)^{-1}A^\top$ is the orthogonal projection of $\mathbf{b}$ onto the column space $C(A)$, and $\mathbf{r} = (I - P)\mathbf{b} \in N(A^\top)$ is the component of $\mathbf{b}$ that the linear model cannot represent.

The sum of squared residuals is $\mathrm{SSR} = \|\mathbf{r}\|_2^2 = 0.000^2 + 0.030^2 + (-0.140)^2 + 0.190^2 + (-0.080)^2 = 0.0630$. With mean signal $\bar{y} = 20.2 / 5 = 4.040$, the total sum of squares about the mean is $\mathrm{SST} = \sum_{i=1}^5 (y_i - \bar{y})^2 = 38.872$, giving the coefficient of determination

$$
R^2 = 1 - \frac{\mathrm{SSR}}{\mathrm{SST}} = 1 - \frac{\|\mathbf{b} - A\hat{\mathbf{x}}\|_2^2}{\|\mathbf{b} - \bar{y}\mathbf{1}\|_2^2} = 1 - \frac{0.0630}{38.872} = 0.9984.
$$

A high $R^2$ does not show that the model is right: a curved response sampled over a short range can give a high $R^2$ with a straight line, while the residuals show a systematic pattern (positive at the ends and negative in the middle, say). Plotting $r_i$ against $x_i$ is the essential diagnostic; random scatter around zero supports the linear specification, whereas structured residuals suggest curvature, detector saturation, or an outlier.

## Using the calibration

An unknown sample gives signal $y_{\mathrm{unk}} = 5.0$. Inverting the fitted calibration line yields the estimated concentration:

$$
\hat{x}_{\mathrm{unk}} = \frac{y_{\mathrm{unk}} - \hat{\beta}_0}{\hat{\beta}_1} = \frac{5.0 - 0.100}{1.970} = 2.487\;\mu\text{M}.
$$

This inverse prediction is reliable only inside the calibrated range $[0.0, 4.0]\;\mu\text{M}$ of the standards; outside it, the line is an extrapolation, and real assays often saturate at high concentration or hit noise floors at low concentration. The uncertainty in the read-back value grows with distance $|x - \bar{x}|$ from the mean of the standards and is larger than the residual scatter alone suggests, because $\hat{\beta}_0$ and $\hat{\beta}_1$ are themselves uncertain estimates from finite data.

## Common mistakes

- Forcing the line through the origin ($\beta_0 = 0$) without checking whether the blank truly gives zero signal.
- Reading unknown samples outside the calibrated range of standards.
- Judging fit quality by $R^2$ alone without inspecting the residual vector $\mathbf{r}$ against $x$.
- Fitting a polynomial with as many coefficients as there are points: it passes through every standard, gives $\|\mathbf{r}\|_2 = 0$, and predicts unreliably between standards.
- Placing all standards close together, which shrinks $\det(A^\top A)$ and leaves the slope $\hat{\beta}_1$ poorly determined.

## Worked example

**Problem.** Suppose the top standard at $x_5 = 4.0\;\mu\text{M}$ had read $y_5 = 6.5$ instead of $7.9$ (signal saturating). Without refitting, what would its residual be against the original line, and what should be done?

**Step 1.** Compute the predicted value at $x_5 = 4.0$:

$$
\hat{y}_5 = \hat{\beta}_0 + \hat{\beta}_1 x_5 = 0.100 + 1.970 \times 4.0 = 7.980.
$$

**Step 2.** Subtract predicted from observed to form the residual:

$$
r_5 = y_5 - \hat{y}_5 = 6.5 - 7.980 = -1.480,
$$

an order of magnitude larger than every residual in the original fit.

**Step 3.** A single large negative residual at the upper end of the concentration range is the characteristic signature of assay saturation. The remedy is to restrict the linear calibration to the validated linear range or adopt a justified nonlinear response model, and to report the concentration range explicitly rather than deleting the point silently.

## Limits of this lesson

All calibration data are synthetic. Ordinary least squares assumes measurement errors only in $y$ with constant variance and exact standard concentrations $x$; weighted least squares and errors-in-variables methods address heteroscedastic noise and uncertain standards.
