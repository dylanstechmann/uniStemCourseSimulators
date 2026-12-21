# Analytical Figures of Merit, Detection Limits, and Uncertainty Propagation

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Measurement Models and Performance Metrics

Quantitative chemical analysis converts an instrumental response $S$ (absorbance, peak area, current, or ion counts) into an analyte concentration $C$ through a calibrated response function $S = f(C) + \varepsilon$, characterized by four core figures of merit: **sensitivity**, **bias**, **precision**, and **detection/quantification limits**.

In a linear response regime, $S = m C + S_{\text{blank}}$, the **calibration sensitivity** is the slope $m = dS/dC$. Because electronic gain raises slope and baseline noise together without improving chemical discrimination, **analytical sensitivity** $\gamma_{\text{A}}$ normalizes slope by signal standard deviation:

$$\gamma_{\text{A}}(C) = \frac{m}{s_S(C)}.$$

Its reciprocal $1/\gamma_{\text{A}}$ carries units of concentration and measures the minimum concentration increment separated by one standard deviation of signal.

**Precision** quantifies dispersion among repeated measurements under specified conditions (repeatability within a single short run versus intermediate precision across days, operators, or synthetic calibration batches) via the sample standard deviation $s$ or relative standard deviation $\text{RSD} = s / \bar{x}$. **Bias** quantifies systematic deviation between the expected measured value $\mu_{\text{meas}}$ and a true or reference value $C_{\text{ref}}$:

$$\text{Bias} = \mu_{\text{meas}} - C_{\text{ref}}, \qquad \text{Relative Bias (\%)} = 100 \times \frac{\mu_{\text{meas}} - C_{\text{ref}}}{C_{\text{ref}}}.$$

Accuracy in modern metrology (ISO/NIST GUM usage) requires both low bias (**trueness**) and high precision. Replicating an analytical reading reduces the random standard error of the mean ($s/\sqrt{n}$) by $\sqrt{n}$, yet leaves systematic bias completely unchanged.

## 2. Signal-to-Noise Ratio, Limit of Detection (LOD), and Limit of Quantification (LOQ)

At trace levels, analyte signal competes with blank fluctuations ($\sigma_{\text{blank}}$ estimated from $n$ independent procedural blanks). Under linear slope $m$ and homoscedastic Gaussian noise, the IUPAC/ICH signal-based **limit of detection (LOD)** and **limit of quantification (LOQ)** are:

$$\text{LOD} = \frac{3\,\sigma_{\text{blank}}}{m}, \qquad \text{LOQ} = \frac{10\,\sigma_{\text{blank}}}{m}.$$

The multipliers $3$ and $10$ arise from hypothesis-testing error rates (Section 3.3) and a $10\%$ relative-uncertainty cap at the quantification floor ($\sigma_{\text{blank}} / (10\,\sigma_{\text{blank}}) = 10\%$).

## 3. First-Principles Derivation: GUM Uncertainty Propagation, Welch–Satterthwaite Degrees of Freedom, and Currie Detection Theory

### 3.1 First-Order GUM Law of Propagation of Uncertainty and Covariance Cancellation

Let an analytical measurand $Y = g(X_1, X_2, \dots, X_p)$ be a smooth function of $p$ input quantities $X_i$ with means $\mu_i$, standard uncertainties $u(X_i) = \sqrt{\text{Var}(X_i)}$, and pairwise covariances $\text{cov}(X_i, X_j) = r_{ij}\,u(X_i)\,u(X_j)$, where $r_{ij} \in [-1, 1]$ is the correlation coefficient. Expand $g$ in a first-order multivariate Taylor series about the mean vector $\boldsymbol{\mu} = (\mu_1, \dots, \mu_p)$:

$$Y - g(\boldsymbol{\mu}) \approx \sum_{i=1}^{p} c_i\,(X_i - \mu_i), \qquad c_i = \left.\frac{\partial g}{\partial X_i}\right|_{\boldsymbol{\mu}},$$

where $c_i$ is the **sensitivity coefficient** of input $X_i$. Squaring both sides and taking the statistical expectation $\mathbb{E}[\cdot]$ yields the **GUM combined standard uncertainty** $u_c(Y)$:

$$u_c^2(Y) = \mathbb{E}\!\left[\left(\sum_{i=1}^{p} c_i (X_i - \mu_i)\right)^2\right] = \sum_{i=1}^{p} c_i^2\,u^2(X_i) + 2 \sum_{i < j} c_i c_j\,\text{cov}(X_i, X_j).$$

For independent inputs ($\text{cov}(X_i, X_j) = 0$), two ubiquitous special cases govern analytical calculations:
- **Linear combinations** $Y = a X_1 \pm b X_2$: here $c_1 = a$ and $c_2 = \pm b$, so $c_2^2 = b^2 > 0$ regardless of sign. Subtracting a noisy procedural blank ($S_{\text{net}} = S_{\text{meas}} - S_{\text{blank}}$) therefore **increases** absolute variance:
  $$u(S_{\text{net}}) = \sqrt{u^2(S_{\text{meas}}) + u^2(S_{\text{blank}})}.$$
- **Power-product combinations** $Y = k X_1^{a} X_2^{b}$: logarithmic differentiation gives $\frac{dY}{Y} = a\,\frac{dX_1}{X_1} + b\,\frac{dX_2}{X_2}$, so relative variances add in quadrature:
  $$\left(\frac{u_c(Y)}{Y}\right)^2 = a^2\left(\frac{u(X_1)}{X_1}\right)^2 + b^2\left(\frac{u(X_2)}{X_2}\right)^2 + 2 a b\,r_{12}\left(\frac{u(X_1)}{X_1}\right)\left(\frac{u(X_2)}{X_2}\right).$$

Observe how shared systematic inputs behave when $r_{12} > 0$. Consider two concentrations $C_1 = a D$ and $C_2 = b D$ sharing an uncertain calibration slope or dilution factor $D$. For their **ratio** $R = C_1 / C_2$ ($a_{\text{exp}} = +1, b_{\text{exp}} = -1$), the cross-term $2(1)(-1)r_{12}$ carries a negative sign and cancels the shared variance of $D$ identically ($R = a/b$ is independent of $D$!). Conversely, for their **sum** $T = C_1 + C_2$ ($c_1 = +1, c_2 = +1$), the positive covariance term $+2\text{cov}(C_1, C_2)$ **inflates** $u_c(T)$ above independent quadrature. Failing to recognize shared covariance systematically overestimates uncertainty in ratios (such as internal-standard normalization) and underestimates uncertainty in summed totals (such as total congeners or mass balances).

### 3.2 Welch–Satterthwaite Effective Degrees of Freedom and Expanded Uncertainty

A combined standard uncertainty $u_c(Y)$ summarizes one standard deviation of dispersion, but reporting a confidence interval (expanded uncertainty $U = k\,u_c(Y)$ at level $1 - \alpha$) requires the Student-$t$ coverage factor $k = t_{1-\alpha/2,\nu_{\text{eff}}}$ when any variance component $u_i = |c_i|\,u(X_i)$ is estimated from a small sample size ($n_i$ replicates, degrees of freedom $\nu_i = n_i - 1$).

Each independent Type A variance estimate $s_i^2$ follows a scaled chi-squared distribution, $\frac{\nu_i s_i^2}{\sigma_i^2} \sim \chi^2_{\nu_i}$, which has mean $\sigma_i^2$ and variance $\text{Var}(s_i^2) = \frac{2\sigma_i^4}{\nu_i}$. Consequently, the combined variance estimator $\hat{u}_c^2 = \sum_{i=1}^{p} c_i^2 s_i^2$ has mean $u_c^2$ and variance:

$$\text{Var}(\hat{u}_c^2) = \sum_{i=1}^{p} c_i^4\,\text{Var}(s_i^2) = 2 \sum_{i=1}^{p} \frac{c_i^4 \sigma_i^4}{\nu_i}.$$

The **Welch–Satterthwaite approximation** matches both the mean and the variance of $\hat{u}_c^2$ to a single effective scaled chi-squared random variable $\frac{u_c^2}{\nu_{\text{eff}}}\chi^2_{\nu_{\text{eff}}}$, whose variance is $\frac{2 u_c^4}{\nu_{\text{eff}}}$. Equating the two variances and substituting sample estimates $u_i = |c_i|\,u(X_i)$ yields:

$$\frac{2 u_c^4}{\nu_{\text{eff}}} = 2 \sum_{i=1}^{p} \frac{u_i^4}{\nu_i} \implies \nu_{\text{eff}} = \frac{u_c^4(Y)}{\sum_{i=1}^{p} \dfrac{u_i^4}{\nu_i}}.$$

Because each contribution enters to the **fourth power** ($u_i^4$), $\nu_{\text{eff}}$ is governed almost entirely by the largest uncertainty terms:
- A Type B uncertainty evaluated from a manufacturer's tolerance specification with high reliability has $\nu_i \to \infty$, contributing $u_i^4/\infty = 0$ to the denominator while still adding $u_i^2$ to the numerator $u_c^2$.
- Conversely, if a single dominant Type A component carries $\nu_1 = 3$ (only $4$ replicates), $\nu_{\text{eff}}$ remains small even when all other terms have large $\nu_i$, forcing a larger coverage factor ($t_{0.975, 4} = 2.776$ versus $z_{0.975} = 1.960$ as $\nu_{\text{eff}} \to \infty$).

### 3.3 Currie Decision Limit ($L_C$) vs. Detection Limit ($L_D$) Derivation

To separate **false positives** (Type I error, $\alpha$) from **false negatives** (Type II error, $\beta$), model the net blank signal under the null hypothesis $H_0$ ($C = 0$) as $S_{\text{net}} \sim \mathcal{N}(0, \sigma_0^2)$. First, set a one-sided **critical decision limit** $L_C$ so that a true blank exceeds $L_C$ with probability $\alpha$:

$$P(S_{\text{net}} > L_C \mid C = 0) = \alpha \implies L_C = z_{1-\alpha}\,\sigma_0.$$

At $\alpha = 0.05$, $z_{0.95} = 1.645$, so $L_C = 1.645\,\sigma_0$. However, if a real sample had mean net signal equal to $L_C$, the symmetry of the normal distribution implies that $50\%$ of measurements would fall below $L_C$ ($\beta = 0.50$, unacceptable false-negative risk).

To guarantee that a sample truly at the **detection limit** $L_D$ fails to exceed $L_C$ with probability at most $\beta$, shift the signal distribution upward until its lower $\beta$-quantile coincides with $L_C$:

$$P(S_{\text{net}} \le L_C \mid \mu_S = L_D) = \beta \implies L_D - z_{1-\beta}\,\sigma_D = L_C = z_{1-\alpha}\,\sigma_0.$$

Under the homoscedastic trace assumption $\sigma_D = \sigma_0$ and symmetric error control $\alpha = \beta = 0.05$ ($z_{0.95} = 1.645$), this gives:

$$L_D = (z_{1-\alpha} + z_{1-\beta})\,\sigma_0 = 3.29\,\sigma_0, \qquad \text{LOD} = \frac{L_D}{m} \approx \frac{3.3\,\sigma_{\text{blank}}}{m} \quad (\text{conventionally rounded to } \frac{3\,\sigma_{\text{blank}}}{m}).$$

When $\sigma_0$ is estimated from only $n_0$ blanks ($\nu_0 = n_0 - 1$) and the blank mean $\bar{S}_{\text{blank}}$ is subtracted from a single sample reading, net variance rises to $\sigma_{\text{net}}^2 = \sigma_0^2(1 + 1/n_0)$ and $z_{0.95}$ widens to Student's $t_{0.95,\nu_0}$ (for example, $t_{0.95, 6} = 1.943$, giving $2 t_{0.95, 6}\sqrt{1 + 1/7} = 4.15$ instead of $3.29$!).

## 4. Quantitative Scaling and Regime Comparison

| Analytical Regime | Governing Relation | Dominant Uncertainty Term | Scaling with Replicates ($n$) | Key Decision Threshold |
| --- | --- | --- | --- | --- |
| Decision cutoff ($L_C$) | $L_C = z_{1-\alpha}\sigma_{\text{blank}}$ | Blank noise $\sigma_{\text{blank}}$ | $\sigma_{\bar{S}} \propto n^{-1/2}$ | $\alpha = 5\%$ false positive; $\beta = 50\%$ if used as LOD |
| Detection floor ($\text{LOD}$) | $L_D / m \approx 3.3\,\sigma_{\text{blank}} / m$ | Blank noise & blank $\nu_0$ | Widens via $t_{0.95,\nu_0}$ for small $n_0$ | $\alpha \approx \beta \approx 5\%$ detection reliability |
| Quantification floor ($\text{LOQ}$) | $10\,\sigma_{\text{blank}} / m$ | Blank noise & intercept | Signal $\text{RSD} = 10\%$ at $n = 1$ | Minimum concentration for bounded relative precision |
| Mid-range multiplicative budget | $(u_c/C)^2 = \sum (u_i/X_i)^2$ | Largest squared stage RSD | Only Type A terms shrink with $n$ | Type B / calibration bias floors total precision |
| Shared-factor ratio ($C_1/C_2$) | $2 a b\,r_{12} u_{\text{rel},1} u_{\text{rel},2} < 0$ | Non-shared random noise | Shared systematic error cancels | Internal standard / isotope-ratio normalization |
| Small-$\nu$ expanded interval | $U = t_{1-\alpha/2,\nu_{\text{eff}}}\,u_c$ | Dominant low-$\nu_i$ via $u_i^4/\nu_i$ | Increasing $n$ on largest $u_i$ raises $\nu_{\text{eff}}$ | $k \to 1.96$ only once $\nu_{\text{eff}} \gtrsim 30$ |

## 5. Worked Example: Synthetic Spectrometric Dilution and Welch–Satterthwaite Budget

Consider a fictional UV-absorbing compound `SynthChrom-1` evaluated from a linear response $S_{\text{net}} = S_{\text{meas}} - S_{\text{blank}}$ with slope $m = 2.50\text{ AU}/\mu\text{M}$ (relative slope uncertainty $1.20\%$), blank standard deviation $\sigma_{\text{blank}} = 0.0040\text{ AU}$, measured sample signal $S_{\text{meas}} = 0.620\text{ AU}$ ($u = 0.0050\text{ AU}$), mean blank $S_{\text{blank}} = 0.020\text{ AU}$ ($u = 0.0040\text{ AU}$), and volumetric dilution factor $D_{\text{vol}} = 10.0$ (relative uncertainty $0.80\%$).

1. **Detection and quantification limits (undiluted response):**
   $$\text{LOD} = \frac{3(0.0040)}{2.50} = 0.00480\ \mu\text{M}, \qquad \text{LOQ} = \frac{10(0.0040)}{2.50} = 0.0160\ \mu\text{M}.$$
   Under the stricter Currie $3.29\,\sigma$ rule, $L_D / m = 0.00526\ \mu\text{M}$, whereas the critical cutoff $L_C / m = 1.645(0.0040)/2.50 = 0.00263\ \mu\text{M}$ marks the one-sided detection decision threshold.
2. **Net signal and its absolute uncertainty:**
   $$S_{\text{net}} = 0.620 - 0.020 = 0.600\text{ AU}, \qquad u(S_{\text{net}}) = \sqrt{0.0050^2 + 0.0040^2} = 0.006403\text{ AU},$$
   corresponding to a relative signal uncertainty of $0.006403 / 0.600 = 1.067\%$.
3. **Original concentration and combined standard uncertainty:**
   $$C_{\text{orig}} = \frac{S_{\text{net}}}{m}\,D_{\text{vol}} = \frac{0.600}{2.50} \times 10.0 = 2.40\ \mu\text{M}.$$
   Assuming independent signal, slope, and dilution errors:
   $$\frac{u_c(C_{\text{orig}})}{C_{\text{orig}}} = \sqrt{(1.067\%)^2 + (1.20\%)^2 + (0.80\%)^2} = \sqrt{1.139 + 1.440 + 0.640}\,\% = 1.794\%,$$
   so $u_c(C_{\text{orig}}) = 2.40 \times 0.01794 = 0.0431\ \mu\text{M}$.
4. **Welch–Satterthwaite effective degrees of freedom:** Suppose the three relative contributions carry $\nu_{\text{sig}} = 5$, $\nu_m = 8$, and Type B volumetric tolerance $\nu_{\text{vol}} \to \infty$. Substituting the percentage contributions directly (units cancel between numerator and denominator):
   $$\nu_{\text{eff}} = \frac{(1.794)^4}{\dfrac{(1.067)^4}{5} + \dfrac{(1.20)^4}{8} + 0} = \frac{10.358}{0.259 + 0.259} = 20.0,$$
   yielding a $95\%$ coverage factor $t_{0.975, 20} = 2.086$ and expanded uncertainty $U_{95} = 2.086 \times 0.0431 = 0.090\ \mu\text{M}$ ($C_{\text{orig}} = 2.40 \pm 0.09\ \mu\text{M}$).

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Heteroscedastic noise across dynamic range:** Instrumental variance typically follows $\sigma_S^2 = \sigma_0^2 + k S^2$. Blank $\sigma_{\text{blank}}$ bounds LOD near zero, but extrapolating $\sigma_{\text{blank}}$ to high concentrations underestimates uncertainty, whereas unweighted regression residuals $s_{y/x}$ from high standards inflate LOD.
2. **Correlated baseline drift:** Rapid back-to-back blank readings miss multi-hour thermal or lamp drift; positive autocorrelation underestimates true inter-run $\sigma_{\text{blank}}$ and inflates false positives.
3. **Censored or skewed blank distributions:** Integrators that clip negative noise to zero violate symmetric Gaussian quantiles ($z_{0.95} = 1.645$).
4. **Nonlinear Taylor remainder and Type B shape:** Large relative errors ($> 10\%$) near steep nonlinear transforms introduce second-order $\frac{1}{2}g'' u^2$ bias, and rectangular ($a/\sqrt{3}$) versus triangular ($a/\sqrt{6}$) tolerances must match physical error bounds.

### 6.2 Scope Boundaries

All figures of merit above describe idealized synthetic models assuming local linearity, Gaussian errors, and known covariance structure. This reading does not establish clinical diagnostic cutoffs, regulatory method-validation acceptance protocols (FDA/EMA/ICH/GLP compliance), or physical laboratory operating recipes.
