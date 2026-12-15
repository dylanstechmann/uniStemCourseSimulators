# Cumulative Quantitative Synthesis: Weighted Least-Squares Calibration and Uncertainty

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Heteroscedastic Weighted Least-Squares (WLS) Sensor Calibration

Real calibration standards often exhibit non-uniform measurement uncertainty $\sigma_i$ across decades of range—for instance, thermal drift or shot noise scaling with signal level. Ordinary least squares gives noisy high-variance points the same influence as precision low-variance points. Weighting each point $(x_i, y_i)$ inversely by its variance $w_i = 1 / \sigma_i^2$ yields the maximum-likelihood **Weighted Least-Squares (WLS)** linear estimator $y = \hat{m} x + \hat{b}$:

$$S_w = \sum_{i=1}^n w_i, \quad S_{wx} = \sum_{i=1}^n w_i x_i, \quad S_{wy} = \sum_{i=1}^n w_i y_i, \quad S_{wxx} = \sum_{i=1}^n w_i x_i^2, \quad S_{wxy} = \sum_{i=1}^n w_i x_i y_i,$$

$$\Delta = S_w S_{wxx} - S_{wx}^2, \qquad \hat{m} = \frac{S_w S_{wxy} - S_{wx} S_{wy}}{\Delta}, \qquad \hat{b} = \frac{S_{wxx} S_{wy} - S_{wx} S_{wxy}}{\Delta}.$$

Parameter standard errors and parameter covariance follow directly from the inverse Fisher information matrix:

$$\sigma_{\hat{m}} = \sqrt{\frac{S_w}{\Delta}}, \qquad \sigma_{\hat{b}} = \sqrt{\frac{S_{wxx}}{\Delta}}, \qquad \text{cov}(\hat{m}, \hat{b}) = -\frac{S_{wx}}{\Delta}.$$

Notice that $\text{cov}(\hat{m}, \hat{b})$ vanishes when inputs are centered at the weighted centroid $\bar{x}_w = S_{wx}/S_w$; when predicting at an uncentered point $x_0$, ignoring the negative covariance term $-2 x_0 S_{wx} / \Delta$ overstates prediction variance near $\bar{x}_w$:

$$\text{Var}(\hat{y}(x_0)) = \frac{1}{S_w} + \frac{(x_0 - \bar{x}_w)^2 S_w}{\Delta}.$$

## 2. Chi-Square Goodness-of-Fit and End-to-End Uncertainty Budgets

To test whether a straight-line model explains the calibration residuals relative to stated uncertainties $\sigma_i$, compute the dimensionless **chi-square** statistic and reduced chi-square with $\nu = n - 2$ degrees of freedom:

$$\chi^2 = \sum_{i=1}^n \frac{(y_i - \hat{m} x_i - \hat{b})^2}{\sigma_i^2}, \qquad \chi_\nu^2 = \frac{\chi^2}{n - 2}.$$

A reduced $\chi_\nu^2 \approx 1$ indicates consistency with the linear model and stated error bars; $\chi_\nu^2 \gg 1$ warns of unmodeled transducer nonlinearity or underestimated $\sigma_i$, whereas $\chi_\nu^2 \ll 1$ suggests inflated uncertainty bounds. Combining calibration model uncertainty $\sigma_{\hat{y}}$ with downstream ADC quantization $e_q$ and amplifier noise $V_{n,\text{amp}}$ in quadrature completes the end-to-end measurement uncertainty ledger.

## 3. Worked Example: Synthetic Three-Point Heteroscedastic WLS Fit

Calibrate a synthetic transducer at $(x_i, y_i, \sigma_i) = (0.0, 0.10, 0.05)$, $(5.0, 2.65, 0.10)$, $(10.0, 5.10, 0.10)$ (arbitrary units):
1. **Weights and sums:** $w = [400, 100, 100]$, so $S_w = 600$, $S_{wx} = 1500$, $S_{wy} = 40 + 265 + 510 = 815$, $S_{wxx} = 100(25 + 100) = 12500$, and $S_{wxy} = 100(5 \times 2.65 + 10 \times 5.10) = 6425$.
2. **Determinant and fit:** $\Delta = 600(12500) - 1500^2 = 5.250 \times 10^6$, giving slope $\hat{m} = \frac{600(6425) - 1500(815)}{5.250\times 10^6} = 0.50143$ and intercept $\hat{b} = \frac{12500(815) - 1500(6425)}{5.250\times 10^6} = 0.10476$.
3. **Standard errors and $\chi_\nu^2$:** $\sigma_{\hat{m}} = \sqrt{600 / 5.250\times 10^6} = 0.01069$, $\sigma_{\hat{b}} = \sqrt{12500 / 5.250\times 10^6} = 0.04880$. Residuals are $[-0.00476, +0.03810, -0.01905]$, yielding $\chi^2 = 400(-0.00476)^2 + 100(0.03810)^2 + 100(-0.01905)^2 = 0.1905$ ($\nu = 1$, $\chi_\nu^2 = 0.1905$).

## 4. Model Assumptions and Scope Boundaries

WLS assumes negligible error in the reference stimulus $x_i$ ($\sigma_x \ll \sigma_y / |m|$), independent Gaussian residuals, and known $\sigma_i$ weights. Clinical diagnostic calibration curves and regulatory analytical method validations (FDA/ICH) are excluded from this unit.
