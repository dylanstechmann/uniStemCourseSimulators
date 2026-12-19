# Metrology Fundamentals, Static Calibration Curves, and GUM Uncertainty Propagation

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Static Transfer Functions, Sensitivity, and Linearity

Every physical transducer maps a measurand $x$ (force, pressure, strain, temperature, or irradiance) to an electrical output $y$ (voltage, current, resistance, capacitance, or digital count) through an idealized static calibration curve $y_{\text{ideal}}(x) = S x + b$. Here $S = \partial y / \partial x$ denotes the local static sensitivity and $b$ is the zero-measurand offset. Across a calibrated domain $[x_{\min}, x_{\max}]$, the full-scale output span is $\text{FSS} = |y(x_{\max}) - y(x_{\min})|$. Real sensors depart from straight-line behavior because of elastic hysteresis, thermal zero shift, contact creep, and saturating constitutive laws.

To quantify static nonlinearity without overfitting random noise, engineers compare steady-state points $(x_i, y_i)$ against an endpoint line joining $(x_{\min}, y(x_{\min}))$ and $(x_{\max}, y(x_{\max}))$ or a least-squares fit. Normalizing the maximum residual $\Delta y_{\max} = \max_i |y_i - y_{\text{line}}(x_i)|$ by $\text{FSS}$ defines percent nonlinearity error:

$$\delta_{\text{NL}} = 100\% \times \frac{\max_i |y_i - y_{\text{line}}(x_i)|}{\text{FSS}}.$$

Metrology separates four distinct attributes: **resolution** (smallest detectable incremental step in $x$), **precision/repeatability** (spread $s$ across replicates under fixed conditions), **trueness** (absence of systematic bias $\delta_{\text{sys}} = \bar{y} - y_{\text{ref}}$, which replicate averaging cannot remove), and **accuracy/traceability** (overall closeness to an SI-traceable reference with documented uncertainty). A 24-bit readout with an uncalibrated $5\text{ mV}$ zero drift achieves microvolt resolution and high precision yet poor absolute accuracy.

## 2. Type A and Type B Uncertainty Classifications (NIST / ISO GUM)

Under NIST Technical Note 1297 and the ISO/IEC *Guide to the Expression of Uncertainty in Measurement* (GUM), standard uncertainties are classified strictly by evaluation method rather than legacy "random" versus "systematic" labels:

- **Type A evaluation:** Computed statistically from $n$ independent replicates $x_1, \dots, x_n$ with sample mean $\bar{x}$ and sample standard deviation $s = \sqrt{\frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2}$. The standard uncertainty of the mean is $u_A(\bar{x}) = s / \sqrt{n}$, with $\nu_A = n - 1$ degrees of freedom.
- **Type B evaluation:** Assigned from non-statistical information—manufacturer limits, ADC quantization intervals, or calibration certificates—via a modeled probability density function (PDF):
  - **Rectangular (uniform)** on $[x_0 - a, x_0 + a]$: $u_B = a / \sqrt{3}$.
  - **Triangular** peaking at $x_0$ over $[x_0 - a, x_0 + a]$: $u_B = a / \sqrt{6}$.
  - **Arcsine (U-shaped)** on $[x_0 - a, x_0 + a]$ (unsynchronized sinusoidal ripple): $u_B = a / \sqrt{2}$.
  - **Normal certificate** reported as expanded uncertainty $U_{\text{cert}}$ at coverage factor $k_{\text{cert}}$: $u_B = U_{\text{cert}} / k_{\text{cert}}$.

## First-Principles Derivation

### First-Order Taylor Propagation and Correlated Covariance Terms

Let an indirect measurand $Y = f(X_1, \dots, X_m)$ depend on random input variables $X_i$ with means $\mu_i = E[X_i]$, variances $u^2(x_i) = \operatorname{Var}(X_i)$, and covariances $\operatorname{cov}(x_i, x_j) = E[(X_i - \mu_i)(X_j - \mu_j)] = r_{ij}\,u(x_i)\,u(x_j)$, where $r_{ij} \in [-1, 1]$. Expanding $f$ in a first-order multivariate Taylor series around $\boldsymbol{\mu} = (\mu_1, \dots, \mu_m)$ gives:

$$Y - f(\boldsymbol{\mu}) \approx \sum_{i=1}^m c_i\,(X_i - \mu_i), \qquad c_i \equiv \left.\frac{\partial f}{\partial x_i}\right|_{\boldsymbol{\mu}},$$

where $c_i$ is the **sensitivity coefficient**. Squaring this deviation and taking the expectation produces the **GUM Law of Propagation of Uncertainty**:

$$u_c^2(y) = E\!\left[\left(\sum_{i=1}^m c_i\,(X_i - \mu_i)\right)^2\right] = \sum_{i=1}^m \left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i) + 2\sum_{i=1}^{m-1}\sum_{j=i+1}^m \left(\frac{\partial f}{\partial x_i}\right)\!\left(\frac{\partial f}{\partial x_j}\right)\operatorname{cov}(x_i, x_j).$$

Two immediate corollaries govern instrumentation budgets:
1. **Correlated sums vs. differences:** For $y = x_1 \pm x_2$, $u_c^2(y) = u_1^2 + u_2^2 \pm 2 r_{12} u_1 u_2$. Positive correlation ($r_{12} > 0$, such as shared reference drift or common ambient temperature) inflates sum uncertainty toward $u_1 + u_2$ while canceling difference uncertainty toward $|u_1 - u_2|$, which differential bridges and ratiometric ADCs exploit deliberately.
2. **Power-law propagation:** For $y = C\,x_1^p x_2^q$ with uncorrelated inputs, differentiating $\ln|y| = \ln|C| + p\ln|x_1| + q\ln|x_2|$ yields relative quadrature addition:

$$\frac{u_c(y)}{|y|} = \sqrt{\left(p\,\frac{u(x_1)}{x_1}\right)^2 + \left(q\,\frac{u(x_2)}{x_2}\right)^2}.$$

### Welch–Satterthwaite Effective Degrees of Freedom and Expanded Uncertainty

When $u_c^2(y) = \sum_{i=1}^m u_i^2(y)$ (where $u_i(y) \equiv |c_i|\,u(x_i)$) combines finite-sample Type A variances (each distributed as a scaled $\chi^2_{\nu_i}$ variable) with Type B components (assigned $\nu_i \to \infty$ for exact bounds, or $\nu_i \approx \frac{1}{2}[\Delta u(x_i)/u(x_i)]^{-2}$ when relative bound reliability is estimated), the composite variance is approximated by a single effective scaled chi-square variable $\frac{\sigma_c^2}{\nu_{\text{eff}}}\chi^2_{\nu_{\text{eff}}}$. Matching the variance of independent chi-square terms ($\operatorname{Var}(\chi^2_\nu) = 2\nu$) requires:

$$\frac{2\,u_c^4(y)}{\nu_{\text{eff}}} = \sum_{i=1}^m \frac{2\,u_i^4(y)}{\nu_i} \implies \nu_{\text{eff}} = \frac{u_c^4(y)}{\displaystyle\sum_{i=1}^m \frac{u_i^4(y)}{\nu_i}}.$$

Components with $\nu_i = \infty$ add zero to the denominator, lifting $\nu_{\text{eff}}$ whenever Type B terms dominate. Conversely, because terms scale as $u_i^4$, a single dominant small-sample Type A input pulls $\nu_{\text{eff}}$ tightly down toward $\nu_{\text{dom}}$.

Multiplying $u_c(y)$ by the two-sided Student-$t$ coverage factor $k_p = t_{1-(1-p)/2}(\lfloor\nu_{\text{eff}}\rfloor)$ yields expanded uncertainty $U = k_p\,u_c(y)$ at confidence level $p$ (conventionally $95\%$). When $\nu_{\text{eff}} \ge 30$, $t_{0.975} \approx 1.96\text{–}2.04$, justifying $k = 2$. At $\nu_{\text{eff}} = 4$, however, $t_{0.975}(4) = 2.776$, so using $k = 2$ understates the $95\%$ interval by nearly $39\%$.

## Quantitative Scaling & Regime Comparison

| Uncertainty Component / Regime | Governing Formula | Degrees of Freedom ($\nu_i$) | Typical Hardware Source | Dominant Scaling Behavior |
| --- | --- | --- | --- | --- |
| Type A replicate mean | $u_A = s / \sqrt{n}$ | $\nu_A = n - 1$ | Stationary electronic noise, repeatability | Shrinks as $n^{-1/2}$; fails on correlated drift |
| Type B rectangular ($\pm a$) | $u_B = a / \sqrt{3} \approx 0.577\,a$ | $\infty$ | ADC rounding ($\pm 0.5\text{ LSB}$), datasheet bounds | Constant floor; unaffected by replicate count |
| Type B triangular ($\pm a$) | $u_B = a / \sqrt{6} \approx 0.408\,a$ | $\infty$ | Sum of two equal uniform tolerances | Narrower variance than rectangular for equal $\pm a$ |
| Type B arcsine ($\pm a$) | $u_B = a / \sqrt{2} \approx 0.707\,a$ | $\infty$ | Unsynchronized sinusoidal ripple or thermal cycle | Largest variance for a fixed half-width $a$ |
| Correlated difference ($r \to +1$) | $u_c(x_1 - x_2) = |u_1 - u_2|$ | Combined via covariance | Differential bridge or ratiometric ADC pair | Common-mode drift cancels to first order |
| Small-$\nu_{\text{eff}}$ coverage | $U = t_{0.975}(\nu_{\text{eff}})\,u_c$ | $\nu_{\text{eff}} < 10$ | Small-sample ($n = 3\text{–}5$) dominant Type A | $k$ rises steeply above $2.0$ ($2.78$ at $\nu = 4$) |

## 3. Worked Example: Power Dissipation and Effective Degrees of Freedom

Consider a synthetic resistive load at $V = 8.00\text{ V}$ ($u(V) = 0.040\text{ V}$) and $R = 16.0\ \Omega$ ($u(R) = 0.24\ \Omega$), with uncorrelated uncertainties. Nominal power is $P = V^2 / R = 4.00\text{ W}$. Power-law propagation ($p = 2$, $q = -1$) gives:

$$\frac{u_c(P)}{P} = \sqrt{\left(2 \times \frac{0.040}{8.00}\right)^2 + \left(\frac{0.24}{16.0}\right)^2} = \sqrt{0.010^2 + 0.015^2} = 0.018028,$$

so $u_c(P) = 0.0721\text{ W}$ and $U = 2\,u_c = 0.144\text{ W}$.

Separately, suppose $n = 16$ replicate voltage readings give $s = 1.20\text{ mV}$ ($u_A = 1.20 / \sqrt{16} = 0.300\text{ mV}$, $\nu_A = 15$) alongside a rectangular digitization half-width $a = 0.6928\text{ mV}$ ($u_B = 0.6928 / \sqrt{3} = 0.400\text{ mV}$, $\nu_B = \infty$). Combining in quadrature gives $u_c = \sqrt{0.300^2 + 0.400^2} = 0.500\text{ mV}$ and Welch–Satterthwaite effective degrees of freedom:

$$\nu_{\text{eff}} = \frac{0.500^4}{0.300^4 / 15 + 0} = \frac{0.0625}{0.00054} = 115.7.$$

Because $\nu_{\text{eff}} \gg 30$, $k = 2$ ($t_{0.975}(115) \approx 1.981$) is well justified and yields $U = 1.00\text{ mV}$. If instead $u_A = 0.400\text{ mV}$ came from only $n = 4$ replicates ($\nu_A = 3$) alongside $u_B = 0.300\text{ mV}$ ($\nu_B = \infty$), $\nu_{\text{eff}}$ would collapse to $0.500^4 / (0.400^4 / 3) = 7.32$ ($\lfloor\nu_{\text{eff}}\rfloor = 7$, $t_{0.975}(7) = 2.365$), raising $U$ to $1.18\text{ mV}$.

## Model Breakdown & Hardware Confounders

First-order GUM propagation and Welch–Satterthwaite bounds fail systematically when hardware violates linearity, independence, or symmetry:

- **Strong local nonlinearity (Hessian curvature):** Near stationary points ($\partial f / \partial x_i = 0$) or steep exponential transducers (NTC thermistors, diodes), first-order linearization omits bias $\frac{1}{2}\sum_i (\partial^2 f / \partial x_i^2) u^2(x_i)$ and higher-order variance; GUM Supplement 1 Monte Carlo PDF propagation is then required.
- **Hidden cross-channel correlation:** Treating readings sharing one reference regulator, calibration standard, or thermal block as uncorrelated ($r_{ij} = 0$) understates sum variance and overstates ratiometric difference variance.
- **Autocorrelated time series and $1/f$ drift:** Applying $u_A = s / \sqrt{n}$ to rapidly sampled readings carrying slow thermal drift or $1/f$ noise falsely shrinks apparent uncertainty by $\sqrt{n}$ because samples are not independent; Allan variance or block decimation is needed.
- **Asymmetric or physical-boundary PDFs:** Backlash hysteresis, unidirectional leakage, or nonnegative physical quantities near zero produce skewed output PDFs where symmetric $\pm U$ bounds misrepresent tail probabilities.

All uncertainty budgets here are synthetic engineering exercises and confer no laboratory accreditation, clinical diagnostic threshold, or medical-device regulatory clearance.
