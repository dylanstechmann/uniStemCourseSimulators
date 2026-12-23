# Sensors, calibration, and uncertainty

A sensor converts a physical quantity into an electrical output through a transfer function. Calibration estimates that mapping using references with known values; validation asks whether the mapping remains useful for the intended samples, range and conditions. A calibration curve is conditional on its domain, model and reference uncertainty. It does not by itself prove accuracy in a new environment.

## Invert an affine calibration only within its range

For a linear sensor model, the forward transfer relation and its inverse recovery of the measurand $x$ are

$$
V = b + G x \qquad \Longleftrightarrow \qquad x = \frac{V - b}{G} \qquad (G \ne 0,\; x \in [x_{\min}, x_{\max}]),
$$

where $b$ is the zero-input offset (in $\mathrm{V}$) and $G$ is the sensitivity (in $\mathrm{V}$ per unit of $x$). Keep the offset and slope units visible, use unsaturated calibration points, and report the range $[x_{\min}, x_{\max}]$ over which the fit was checked. Hysteresis, drift, cross-sensitivity, temperature, mounting and nonlinear response can make one affine curve inadequate.

For the constructed calibration $V = 0.50\,x + 0.10\,\mathrm{V}$ ($G = 0.50\,\mathrm{V/unit}$, $b = 0.10\,\mathrm{V}$), a measured $V = 2.10\,\mathrm{V}$ with standard uncertainty $u_V = 0.02\,\mathrm{V}$ (treating the fitted calibration parameters as exact for this first check) yields

$$
\begin{aligned}
x &= \frac{V - b}{G} = \frac{2.10\,\mathrm{V} - 0.10\,\mathrm{V}}{0.50\,\mathrm{V/unit}} = 4\,\mathrm{units}, \\
u_x &= \left|\frac{\partial x}{\partial V}\right| u_V = \frac{u_V}{|G|} = \frac{0.02\,\mathrm{V}}{0.50\,\mathrm{V/unit}} = 0.04\,\mathrm{units}.
\end{aligned}
$$

This uncertainty statement is conditional: uncertainty in the reference values, fitted offset $b$ or sensitivity $G$ would add terms. Differentiating $x(V, b, G) = (V - b)/G$ with respect to all three quantities gives the sensitivity coefficients and combined variance for independent small uncertainties:

$$
\begin{aligned}
\frac{\partial x}{\partial V} &= \frac{1}{G}, \qquad \frac{\partial x}{\partial b} = -\frac{1}{G}, \qquad \frac{\partial x}{\partial G} = -\frac{V - b}{G^2}, \\
u_x^2 &\approx \left(\frac{u_V}{G}\right)^2 + \left(\frac{u_b}{G}\right)^2 + \left(\frac{(V - b)\,u_G}{G^2}\right)^2.
\end{aligned}
$$

If inputs are correlated (for example, fitted slope $G$ and intercept $b$ from ordinary least squares generally have nonzero covariance $u(b, G)$), covariance terms must be included:

$$
u_x^2 \approx \left(\frac{u_V}{G}\right)^2 + \left(\frac{u_b}{G}\right)^2 + \left(\frac{(V - b)\,u_G}{G^2}\right)^2 + 2\,\frac{V - b}{G^3}\,u(b, G).
$$

Treating correlated errors as independent can overstate or understate the result. The approximation also assumes the local linear model is suitable and the uncertainties are small enough for first-order propagation.

## Propagate uncertainty through a calculation

For a general derived quantity $y = f(a, b)$ with small standard uncertainties $u_a$, $u_b$ and correlation coefficient $\rho_{ab} = u(a, b)/(u_a u_b)$, first-order propagation expands $y$ to first order about the operating point:

$$
\begin{aligned}
u_y^2 &\approx \left(\frac{\partial f}{\partial a}\,u_a\right)^2 + \left(\frac{\partial f}{\partial b}\,u_b\right)^2 + 2\,\rho_{ab}\,\frac{\partial f}{\partial a}\,\frac{\partial f}{\partial b}\,u_a u_b, \\
u_y^2 &\approx \left(\frac{\partial f}{\partial a}\,u_a\right)^2 + \left(\frac{\partial f}{\partial b}\,u_b\right)^2 \qquad (\text{if } \rho_{ab} = 0).
\end{aligned}
$$

For $V = I R$ with independent $I = 2.00 \pm 0.02\,\mathrm{A}$ and $R = 10.0 \pm 0.1\,\Omega$, the partial derivatives are $\partial V/\partial I = R$ and $\partial V/\partial R = I$. The nominal value is $V = (2.00\,\mathrm{A})(10.0\,\Omega) = 20.0\,\mathrm{V}$, and the combined standard uncertainty is

$$
\begin{aligned}
u_V &= \sqrt{(R\,u_I)^2 + (I\,u_R)^2} \\
    &= \sqrt{(10.0\,\Omega \cdot 0.02\,\mathrm{A})^2 + (2.00\,\mathrm{A} \cdot 0.1\,\Omega)^2} \\
    &= \sqrt{(0.20\,\mathrm{V})^2 + (0.20\,\mathrm{V})^2} = \sqrt{0.08}\,\mathrm{V} \approx 0.283\,\mathrm{V}.
\end{aligned}
$$

Equivalently, in relative terms, $(u_V/V)^2 \approx (u_I/I)^2 + (u_R/R)^2 = (0.01)^2 + (0.01)^2 = 2 \times 10^{-4}$, giving $u_V/V \approx 1.414\%$. These are standard uncertainties under the stated independence assumption, not guaranteed bounds. Resolution, repeatability, standard uncertainty and a chosen confidence interval describe different evidence and should be named rather than combined informally.

## Keep calibration evidence traceable

Evaluate fit residuals across the checked calibration points $(x_k, V_k)$ and validate separately on independent check points before using the inverse model:

$$
r_k = V_k - (\hat{b} + \hat{G} x_k), \qquad k = 1, \dots, m, \qquad x_k \in [x_{\min}, x_{\max}].
$$

Record the reference values and uncertainties, instrument identity, calibration date, units, temperature and range, fit method, residuals $r_k$ and any excluded or clipped points. Use separate validation evidence to check performance under intended operating conditions. A high-resolution display does not remove offset, drift, hysteresis or calibration uncertainty, and extrapolating beyond tested references is not validated by a small residual inside the fitted range.

The calculations here use constructed sensor values. They establish no real sensor specification, biological measurement, traceable reference chain or experimental procedure. The later channel-diagnostic lesson examines clipping and common-mode evidence under its own explicitly synthetic model.
