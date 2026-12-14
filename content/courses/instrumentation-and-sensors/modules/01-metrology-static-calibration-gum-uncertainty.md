# Metrology Fundamentals, Static Calibration Curves, and GUM Uncertainty Propagation

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Static Transfer Functions, Sensitivity, and Linearity

Every physical transducer maps a measurand $x$ (force, pressure, strain, temperature, or irradiance) to an electrical output $y$ (voltage, current, resistance, or capacitance) through an idealized static calibration curve $y_{\text{ideal}}(x) = S x + b$. Here $S = \partial y / \partial x$ denotes the local static sensitivity and $b$ is the zero-measurand offset. When a transducer covers a calibrated input span $[x_{\min}, x_{\max}]$, its full-scale output span is $\text{FSS} = |y(x_{\max}) - y(x_{\min})|$. Real sensors deviate from the ideal straight line because of elastic hysteresis, thermal zero shift, and quadratic or saturating material constitutive laws.

To quantify static nonlinearity without overfitting noise, engineers compare measured steady-state points against an endpoint straight line joining $(x_{\min}, y(x_{\min}))$ and $(x_{\max}, y(x_{\max}))$ or a best-fit least-squares line. The maximum absolute deviation $\Delta y_{\max} = \max_i |y_i - y_{\text{line}}(x_i)|$ normalized by $\text{FSS}$ defines the percent nonlinearity error:

$$\delta_{\text{NL}} = 100\% \times \frac{\max_i |y_i - y_{\text{line}}(x_i)|}{\text{FSS}}.$$

Resolution (the smallest incremental change in $x$ producing a detectable output step) is distinct from accuracy (closeness to a traceable reference) and precision (repeatability across replicate measurements under fixed conditions). A high-resolution digital readout with an uncalibrated offset drift exhibits excellent repeatability yet poor absolute accuracy.

## 2. Type A, Type B, and Combined Standard Uncertainty (GUM)

Under the NIST/ISO *Guide to the Expression of Uncertainty in Measurement* (GUM), standard uncertainties are classified by evaluation method rather than arbitrary "random" versus "systematic" labels:
- **Type A evaluation:** Estimated statistically from $n$ independent replicate observations $x_1, \dots, x_n$ with sample mean $\bar{x}$ and sample standard deviation $s = \sqrt{\frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2}$. The standard uncertainty of the mean is $u_A(\bar{x}) = s / \sqrt{n}$.
- **Type B evaluation:** Estimated from non-statistical specifications such as manufacturer tolerance bands, quantization intervals, or reference certificates. When a quantity is bounded symmetrically within $[x_0 - a, x_0 + a]$ with no further shape information, modeling it as a uniform (rectangular) probability distribution gives standard uncertainty $u_B = a / \sqrt{3}$. For a symmetric triangular bound of half-width $a$, $u_B = a / \sqrt{6}$.

When an output measurand $y = f(x_1, x_2, \dots, x_m)$ depends on $m$ uncorrelated inputs with standard uncertainties $u(x_i)$, first-order Taylor expansion gives the combined standard uncertainty:

$$u_c(y) = \sqrt{\sum_{i=1}^m \left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)}.$$

If inputs share a correlation coefficient $r_{ij}$, cross-terms $2 \frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j} r_{ij} u(x_i) u(x_j)$ enter inside the radical: positive correlation increases uncertainty in a sum $x_1 + x_2$ while partially canceling uncertainty in a difference $x_1 - x_2$. Multiplying $u_c(y)$ by a coverage factor $k$ (typically $k = 2$ for approximately 95% confidence under normality) yields expanded uncertainty $U = k\,u_c(y)$. For multiplicative power-law relationships $y = C\,x_1^p x_2^q$, relative standard uncertainties add in quadrature:

$$\frac{u_c(y)}{|y|} = \sqrt{\left(p\,\frac{u(x_1)}{x_1}\right)^2 + \left(q\,\frac{u(x_2)}{x_2}\right)^2}.$$

## 3. Worked Example: Power Dissipation and Calibration Uncertainty

Consider a synthetic resistive load monitored at $V = 8.00\text{ V}$ with combined standard uncertainty $u(V) = 0.040\text{ V}$ and resistance $R = 16.0\ \Omega$ with $u(R) = 0.24\ \Omega$. Nominal power is $P = V^2 / R = 64.0 / 16.0 = 4.00\text{ W}$. Applying power-law propagation with exponents $p = 2$ on $V$ and $q = -1$ on $R$:

$$\frac{u_c(P)}{P} = \sqrt{\left(2 \times \frac{0.040}{8.00}\right)^2 + \left(\frac{0.24}{16.0}\right)^2} = \sqrt{0.010^2 + 0.015^2} = 0.018028.$$

Thus $u_c(P) = 4.00 \times 0.018028 = 0.0721\text{ W}$, and expanded uncertainty ($k = 2$) is $U = 0.144\text{ W}$. Separately, if $n = 16$ replicate voltage readings exhibit $s = 1.20\text{ mV}$ ($u_A = 1.20 / \sqrt{16} = 0.300\text{ mV}$) alongside a rectangular digitization half-width $a = 0.6928\text{ mV}$ ($u_B = 0.6928 / \sqrt{3} = 0.400\text{ mV}$), then $u_c = \sqrt{0.300^2 + 0.400^2} = 0.500\text{ mV}$ and $U = 2(0.500) = 1.00\text{ mV}$.

## 4. Model Assumptions and Scope Boundaries

First-order GUM propagation assumes smooth local linearity across $\pm u(x_i)$ and negligible higher-order Hessian curvature; strongly nonlinear thresholds or asymmetric bounds require Monte Carlo PDF propagation. All uncertainty budgets presented here are synthetic engineering exercises and confer no ISO/IEC 17025 accreditation, clinical diagnostic threshold, or medical-device regulatory clearance.
