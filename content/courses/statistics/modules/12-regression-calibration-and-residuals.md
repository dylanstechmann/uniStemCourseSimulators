# Regression and calibration: least squares, residuals, R² and prediction

Fitting a line is the most common modelling step in a laboratory. A calibration curve turns an instrument signal into a concentration, a dose–response line summarizes how an outcome changes with an exposure, and a trend over time summarizes drift. The arithmetic of a least-squares line is simple, and doing it by hand shows what each reported number measures: the slope and its uncertainty, the scatter around the line, the share of variation explained, and the extra uncertainty that appears when the line is run backwards to estimate an unknown. It also shows the three ways in which a fit can look excellent and still be wrong. This lesson works through one synthetic calibration, one example in which a high $R^2$ hides the wrong model, and the limits of extrapolation and of reading a regression causally.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the least-squares slope, intercept, residual standard deviation, $R^2$ and standard error of the slope from data.
2. Use a calibration line to estimate an unknown and describe how its uncertainty depends on the data.
3. Evaluate a fit using residuals, and state when $R^2$, extrapolation or causal readings of a slope are unjustified.

## Least squares

Given $n$ data pairs $(x_1, y_1), \dots, (x_n, y_n)$, ordinary least squares (OLS) chooses the intercept $a$ and slope $b$ of the fitted line $\hat{y}_i = a + b x_i$ to minimize the sum of squared residuals $Q(a, b) = \sum_{i=1}^n (y_i - a - b x_i)^2$. Setting $\partial Q/\partial a = 0$ and $\partial Q/\partial b = 0$ yields the normal equations and closed-form estimators:

$$
\begin{aligned}
S_{xx} &= \sum_{i=1}^{n}(x_i - \bar{x})^2, \qquad S_{xy} = \sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y}), \\
b &= \frac{S_{xy}}{S_{xx}}, \qquad a = \bar{y} - b\bar{x}.
\end{aligned}
$$

**Synthetic calibration:** concentrations $x = 0, 2, 4, 6, 8, 10\;\mu\text{M}$ ($n = 6$) and signals $y = 6.0, 24.0, 47.5, 62.0, 88.5, 101.0$ (arbitrary units). Evaluating the means, sums of squares, and OLS parameters gives

$$
\begin{aligned}
\bar{x} &= 5\;\mu\text{M}, \qquad \bar{y} = \frac{329.0}{6} \approx 54.83, \qquad S_{xx} = 70, \qquad S_{xy} = 683, \\
b &= \frac{683}{70} \approx 9.757\text{ signal units per }\mu\text{M}, \\
a &= 54.833 - 9.757 \times 5 \approx 6.048\text{ signal units}.
\end{aligned}
$$

| $x$ ($\mu\text{M}$) | $y$ | Fitted $\hat{y}$ | Residual $e_i = y_i - \hat{y}_i$ |
|---:|---:|---:|---:|
| 0 | 6.0 | 6.05 | −0.05 |
| 2 | 24.0 | 25.56 | −1.56 |
| 4 | 47.5 | 45.08 | +2.42 |
| 6 | 62.0 | 64.59 | −2.59 |
| 8 | 88.5 | 84.10 | +4.40 |
| 10 | 101.0 | 103.62 | −2.62 |

## Scatter, $R^2$ and the uncertainty of the slope

Because two parameters ($a$ and $b$) are estimated from $n$ points, the residuals satisfy $\sum e_i = 0$ and $\sum x_i e_i = 0$, leaving $n - 2$ residual degrees of freedom. The **residual standard deviation** $s$, total sum of squares $\mathrm{SST}$, and **coefficient of determination** $R^2$ are

$$
\begin{aligned}
\mathrm{SSE} &= \sum_{i=1}^{n}(y_i - \hat{y}_i)^2 \approx 41.20, \qquad \mathrm{SST} = \sum_{i=1}^{n}(y_i - \bar{y})^2 \approx 6705.3, \\
s &= \sqrt{\frac{\mathrm{SSE}}{n - 2}} = \sqrt{\frac{41.20}{6 - 2}} = \sqrt{10.30} \approx 3.210, \\
R^2 &= 1 - \frac{\mathrm{SSE}}{\mathrm{SST}} = 1 - \frac{41.20}{6705.3} \approx 0.9939.
\end{aligned}
$$

Under independent homoscedastic errors with variance $\sigma^2$, the sampling variance of the slope is $\operatorname{Var}(b) = \sigma^2 / S_{xx}$. Substituting $s$ for $\sigma$ gives the standard error and two-sided $95\%$ confidence interval for the slope ($t^*_{0.025,\,4} = 2.776$):

$$
\begin{aligned}
\operatorname{SE}(b) &= \frac{s}{\sqrt{S_{xx}}} = \frac{3.210}{\sqrt{70}} \approx 0.384, \\
\operatorname{CI}_{0.95}(\beta_1) &= b \pm t^*_{0.025,\,4}\,\operatorname{SE}(b) = 9.757 \pm 2.776 \times 0.384 = (8.69,\; 10.82).
\end{aligned}
$$

The slope interval is narrow in relative terms when scatter $s$ is small compared with the spread $\sqrt{S_{xx}}$ of the $x$ standards. Adding more standards or spanning a wider calibrated $x$ range increases $S_{xx}$ and shrinks $\operatorname{SE}(b)$.

## Running the line backwards

An unknown sample produces a single instrument reading $y_0 = 55$. Inverting the fitted line estimates its concentration $\hat{x}_0$, and propagating both the scatter of the new reading ($1$) and the uncertainty of the fitted intercept and slope ($1/n + (\hat{x}_0 - \bar{x})^2/S_{xx}$) yields an approximate standard error for inverse calibration:

$$
\begin{aligned}
\hat{x}_0 &= \frac{y_0 - a}{b} = \frac{55 - 6.048}{9.757} \approx 5.017\;\mu\text{M}, \\
\operatorname{SE}(\hat{x}_0) &\approx \frac{s}{|b|}\sqrt{1 + \frac{1}{n} + \frac{(\hat{x}_0 - \bar{x})^2}{S_{xx}}} = \frac{3.210}{9.757}\sqrt{1 + \frac{1}{6} + \frac{(5.017 - 5)^2}{70}} \approx 0.355\;\mu\text{M}, \\
\text{half-width}_{0.95} &\approx t^*_{0.025,\,4}\,\operatorname{SE}(\hat{x}_0) = 2.776 \times 0.355 \approx \pm 0.99\;\mu\text{M}.
\end{aligned}
$$

The inverse-prediction uncertainty is strictly larger than slope uncertainty alone because it includes the noise of the new observation. Notice the quadratic term $(\hat{x}_0 - \bar{x})^2 / S_{xx}$: uncertainty is smallest near the centroid $\bar{x}$ and grows rapidly toward and beyond the ends of the calibrated range, which is why unknowns should fall well inside the calibration standards.

## When a good fit is a wrong fit

- **A high $R^2$ does not show the model is right.** A second synthetic data set on $x = 0, 2, 4, 6, 8, 10$ with saturating signals $y = 0, 18, 33, 44, 52, 57$ achieves $R^2 = 0.956$ for a straight line, yet its residuals follow a systematic concave arch:

$$
e = (-5.6,\; +1.1,\; +4.7,\; +4.3,\; +0.9,\; -5.4).
$$

A line through curved data gives biased predictions near both ends and in the middle even though $R^2$ looks high. Always plot residuals against $x$ or $\hat{y}$; they should display neither curvature nor a megaphone-shaped spread.
- **Extrapolation is not supported.** The line was fitted across $0$ to $10\;\mu\text{M}$. Predicting the signal at $20\;\mu\text{M}$ gives $\hat{y}(20) \approx 6.048 + 9.757(20) \approx 201$, but nothing in the standards establishes linearity there, and real detectors saturate.
- **A few points can dominate.** The leverage of standard $i$,

$$
h_{ii} = \frac{1}{n} + \frac{(x_i - \bar{x})^2}{S_{xx}},
$$

grows quadratically with distance from $\bar{x}$; a single extreme-$x$ point with high leverage can pull the fitted line strongly. Check influence by refitting without it.
- **A slope is an association unless the design supports a causal reading.** A line through observational data does not show that intervening on $x$ would shift $y$; confounders can create, reverse, or mask a slope.
- **Variance often changes with the signal.** If residual spread grows with the fitted value (heteroscedasticity), weighted least squares or a variance-stabilizing transformation is appropriate.

## Common mistakes

- Reporting $R^2$ without inspecting the residuals.
- Extrapolating beyond the calibrated range.
- Treating the uncertainty of an inverse prediction as that of the slope alone.
- Dividing $\mathrm{SSE}$ by $n$ instead of $n - 2$ degrees of freedom when computing the residual standard deviation $s$.
- Fitting a line through repeated readings of the same sample as if they were independent standards.
- Reading a regression slope from observational data as an effect of intervening on $x$.

## Worked example

**Problem.** A second synthetic calibration has $x = 1, 2, 3, 4, 5$ ($n = 5$) and $y = 3.1, 4.9, 7.2, 8.8, 11.1$. Find the least-squares line, $R^2$, and $\operatorname{SE}(b)$.

$$
\begin{aligned}
\bar{x} &= 3, \qquad \bar{y} = 7.02, \qquad S_{xx} = 10, \qquad S_{xy} = 19.9, \\
b &= \frac{19.9}{10} = 1.99, \qquad a = 7.02 - 1.99 \times 3 = 1.05, \\
\mathrm{SSE} &= 0.107, \qquad \mathrm{SST} = 39.708, \qquad s = \sqrt{\frac{0.107}{5 - 2}} = \sqrt{\frac{0.107}{3}} \approx 0.189, \\
R^2 &= 1 - \frac{0.107}{39.708} \approx 0.9973, \qquad \operatorname{SE}(b) = \frac{0.189}{\sqrt{10}} \approx 0.060.
\end{aligned}
$$

**Step 1: sums.** $\bar{x} = 3$, $\bar{y} = 7.02$, $S_{xx} = 10$, and $S_{xy} = 19.9$.

**Step 2: line.** $b = 19.9/10 = 1.99$ and $a = 7.02 - 1.99 \times 3 = 1.05$.

**Step 3: scatter and $R^2$.** $\mathrm{SSE} = 0.107$, $s = \sqrt{0.107/3} \approx 0.189$, and $R^2 = 1 - 0.107/39.708 \approx 0.9973$.

**Step 4: slope uncertainty.** $\operatorname{SE}(b) = 0.189/\sqrt{10} \approx 0.060$.

**Step 5: reading the result.** The fit is tight for these five points, but with only $n - 2 = 3$ residual degrees of freedom the confidence interval for the slope remains sensitive to individual points, and residuals should be plotted before relying on the calibration.

## Limits of this lesson

All values are synthetic. The standard errors assume independent errors with constant variance and a correctly specified straight-line mean model. Real laboratory calibrations are often weighted, nonlinear, or fitted with multiple independent replicates per standard, and the inverse-prediction standard error is a first-order approximation.
