# GUM Measurement Uncertainty: Type A/B Components, Sensitivity Coefficients, and Correlated RSS Propagation

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Standard Uncertainty Classification: Type A vs. Type B

In the ISO/JCGM *Guide to the Expression of Uncertainty in Measurement* (GUM) and NIST Technical Note 1297, uncertainty components are classified by **how they are evaluated** rather than by ambiguous "random vs. systematic" labels (since a bias calibrated in one lab becomes a random draw across laboratories):

- **Type A evaluation:** Statistical analysis of $n$ repeated independent observations $x_1, \dots, x_n$. The standard uncertainty of the sample mean $\bar{x}$ is $u_A = s / \sqrt{n}$, where $s = \sqrt{\frac{1}{n-1}\sum_{k=1}^{n}(x_k - \bar{x})^2}$ carries $\nu_A = n - 1$ degrees of freedom.
- **Type B evaluation:** Non-statistical evaluation derived from calibration certificates, manufacturer datasheet tolerances, handbook bounds, or instrument quantization limits:
  - *Symmetric rectangular (uniform) bound $\pm a$* (e.g., digital least-count half-width): $u_B = a / \sqrt{3}$.
  - *Symmetric triangular bound $\pm a$*: $u_B = a / \sqrt{6}$.
  - *Symmetric U-shaped (arcsine) sinusoidal bound $\pm a$* (e.g., periodic thermal or AC phase cycle): $u_B = a / \sqrt{2}$.
  - *Normal expanded calibration certificate uncertainty $U$ at stated coverage factor $k_p$*: $u_B = U / k_p$ (commonly $k_p = 2$ for $\approx 95.4\%$ normal coverage).

## 2. Combined Standard Uncertainty and Correlated Law of Propagation

When a measurand $y = f(x_1, x_2, \dots, x_N)$ is determined from input estimates with standard uncertainties $u(x_i)$ and pairwise correlation coefficients $r(x_i, x_j) \in [-1, 1]$, first-order Taylor linearization yields the GUM **law of propagation of uncertainty**:

$$u_c^2(y) = \sum_{i=1}^{N} c_i^2\,u^2(x_i) + 2\sum_{i=1}^{N-1}\sum_{j=i+1}^{N} c_i\,c_j\,u(x_i)\,u(x_j)\,r(x_i, x_j), \qquad c_i = \frac{\partial f}{\partial x_i}.$$

For multiplicative power laws $y = K\,x_1^{a_1} x_2^{a_2}\cdots x_N^{a_N}$ with uncorrelated inputs ($r_{ij} = 0$), relative variances add directly: $(u_c(y)/y)^2 = \sum_i a_i^2 (u(x_i)/x_i)^2$. Shared calibration standards, common ADC voltage references, or room-temperature drift induce positive correlation ($r > 0$), which **increases** $u_c(y)$ when $c_1 c_2 > 0$ and **partially cancels** when $c_1 c_2 < 0$ (differential measurements). Treating correlated errors as independent can either dangerously understate uncertainty or miss beneficial common-mode rejection.

## 3. Welch–Satterthwaite Effective Degrees of Freedom and Coverage

To report an expanded uncertainty $U = k\,u_c(y)$ with finite-sample rigor, the **Welch–Satterthwaite formula** approximates the effective degrees of freedom $\nu_{\text{eff}}$ of the combined variance for uncorrelated components:

$$\nu_{\text{eff}} = \frac{u_c^4(y)}{\sum_{i=1}^{N} \dfrac{c_i^4\,u^4(x_i)}{\nu_i}}.$$

A Type B rectangular bound assumed exact has $\nu_i \to \infty$ (contributing zero to the denominator), whereas small-sample Type A replicates ($n = 4 \implies \nu = 3$) pull $\nu_{\text{eff}}$ downward and widen the Student-$t$ coverage factor $k = t_{1 - \alpha/2,\, \nu_{\text{eff}}}$.

## 4. First-Principles Derivation: Type B Moments, Covariance Propagation, and Welch–Satterthwaite

### 4.1 Exact Second-Moment Derivation of Type B Standard Uncertainties

Every Type B divisor follows directly from the variance $\text{Var}(X) = \int_{-a}^{a} x^2\,p(x)\,dx$ of a zero-mean error density $p(x)$ supported on $[-a, +a]$:

1. **Rectangular (uniform) density** $p(x) = \frac{1}{2a}$:
   $$u_B^2 = \int_{-a}^{a} \frac{x^2}{2a}\,dx = \frac{1}{2a}\left[\frac{x^3}{3}\right]_{-a}^{a} = \frac{a^2}{3} \implies u_B = \frac{a}{\sqrt{3}} \approx 0.5774\,a.$$
2. **Symmetric triangular density** $p(x) = \frac{1}{a}\left(1 - \frac{|x|}{a}\right)$ (arising from the sum of two independent identical uniform bounds):
   $$u_B^2 = \frac{2}{a}\int_{0}^{a} x^2\left(1 - \frac{x}{a}\right)dx = \frac{2}{a}\left(\frac{a^3}{3} - \frac{a^3}{4}\right) = \frac{a^2}{6} \implies u_B = \frac{a}{\sqrt{6}} \approx 0.4082\,a.$$
3. **U-shaped (arcsine) density** $p(x) = \frac{1}{\pi\sqrt{a^2 - x^2}}$ (arising from sampling a sinusoid $X = a\sin\Theta$ at random uniform phase $\Theta \sim \mathcal{U}(0, 2\pi)$):
   $$u_B^2 = E[a^2\sin^2\Theta] = \frac{a^2}{2\pi}\int_{0}^{2\pi} \frac{1 - \cos 2\theta}{2}\,d\theta = \frac{a^2}{2} \implies u_B = \frac{a}{\sqrt{2}} \approx 0.7071\,a.$$

Notice the physical ordering: concentrating probability mass near the edges (U-shaped thermal cycling) produces $1.73\times$ larger standard uncertainty than concentrating mass near zero (triangular) for the exact same outer specification limit $\pm a$.

### 4.2 Matrix Taylor Derivation of Correlated RSS and Common-Mode Cancellation

Write input perturbations $\boldsymbol{\delta} = \mathbf{x} - \boldsymbol{\mu}$ with covariance matrix $\boldsymbol{\Sigma}$ ($\Sigma_{ii} = u_i^2$, $\Sigma_{ij} = r_{ij} u_i u_j$) and gradient vector $\mathbf{c} = \nabla f(\boldsymbol{\mu})$. First-order linearization gives $\delta y \approx \mathbf{c}^T \boldsymbol{\delta}$, whose exact variance is the quadratic form:

$$u_c^2(y) = E\!\left[(\mathbf{c}^T\boldsymbol{\delta})(\boldsymbol{\delta}^T\mathbf{c})\right] = \mathbf{c}^T \boldsymbol{\Sigma}\,\mathbf{c} = \sum_{i=1}^{N} c_i^2 u_i^2 + 2\sum_{i<j} c_i c_j u_i u_j r_{ij}.$$

Dividing both sides by $y^2$ for a power law $y = K\prod_i x_i^{a_i}$ (where $c_i / y = a_i / x_i$) yields the correlated relative-uncertainty law:

$$\left(\frac{u_c(y)}{y}\right)^2 = \sum_{i=1}^{N} a_i^2\left(\frac{u_i}{x_i}\right)^2 + 2\sum_{i<j} a_i a_j \left(\frac{u_i}{x_i}\right)\left(\frac{u_j}{x_j}\right) r_{ij}.$$

Now test two limiting correlation cases for a two-input model with $u_1, u_2 > 0$:

- **Additive or multiplicative measurement ($c_1 c_2 > 0$):** At $r_{12} = +1$, $u_c^2 = (|c_1|u_1 + |c_2|u_2)^2$, collapsing quadrature RSS into **linear worst-case addition** $u_c = |c_1|u_1 + |c_2|u_2$!
- **Differential measurement ($y = x_1 - x_2$, so $c_1 = +1, c_2 = -1$):** Here $u_c^2(y) = u_1^2 + u_2^2 - 2 r_{12} u_1 u_2$. When both probes share the same calibration bias ($u_1 = u_2 = u$, $r_{12} \to +1$), $u_c(y) = u\sqrt{2(1 - r_{12})} \to 0$: common-mode error cancels identically—the exact mathematical foundation of differential pressure gauges, Wheatstone bridges, and gauge-block comparator metrology.

### 4.3 Moment-Matching Derivation of Welch–Satterthwaite $\nu_{\text{eff}}$

For $N$ independent normal variance estimates $s_i^2$ with $\nu_i$ degrees of freedom, each scaled term satisfies $\nu_i s_i^2 / \sigma_i^2 \sim \chi^2_{\nu_i}$. Using $E[\chi^2_\nu] = \nu$ and $\text{Var}(\chi^2_\nu) = 2\nu$, the mean and variance of each variance estimator are $E[s_i^2] = \sigma_i^2$ and $\text{Var}(s_i^2) = 2\sigma_i^4 / \nu_i$. Hence the combined sample variance $u_c^2 = \sum_{i=1}^{N} c_i^2 s_i^2$ has exact first two moments:

$$E[u_c^2] = \sum_{i=1}^{N} c_i^2 \sigma_i^2 = \sigma_c^2, \qquad \text{Var}(u_c^2) = \sum_{i=1}^{N} c_i^4\,\text{Var}(s_i^2) = 2\sum_{i=1}^{N} \frac{c_i^4 \sigma_i^4}{\nu_i}.$$

Welch and Satterthwaite approximated the distribution of $u_c^2$ by a single scaled chi-square variable $(\sigma_c^2 / \nu_{\text{eff}})\,\chi^2_{\nu_{\text{eff}}}$, which has the same mean $\sigma_c^2$ and variance $2\sigma_c^4 / \nu_{\text{eff}}$. Equating the two variances and substituting sample estimates $u_i$ for $\sigma_i$ immediately yields:

$$\frac{2\,u_c^4}{\nu_{\text{eff}}} = 2\sum_{i=1}^{N} \frac{c_i^4 u_i^4}{\nu_i} \implies \nu_{\text{eff}} = \frac{u_c^4}{\sum_{i=1}^{N} (c_i u_i)^4 / \nu_i}.$$

Two essential corollaries follow directly: (1) $\nu_{\text{eff}}$ is bounded below by the smallest individual $\nu_i$ whenever that component dominates, yet grows rapidly above $\nu_A$ when a high-DOF Type B term dominates; (2) for an imperfectly known Type B bound whose own relative uncertainty is $\Delta u_i / u_i$, GUM Annex G approximates its finite degrees of freedom from $\text{Var}(s_i)/E[s_i]^2 \approx \frac{1}{2\nu_i}$ as $\nu_i \approx \frac{1}{2}(\Delta u_i / u_i)^{-2}$ (e.g., $25\%$ relative uncertainty in $u_B$ corresponds to $\nu_B \approx 8$, not $\infty$). In practice, $\nu_{\text{eff}}$ is truncated downward to an integer before reading $t_{1 - \alpha/2,\,\nu_{\text{eff}}}$ so coverage is never overstated.

## 5. Quantitative Scaling and Regime Comparison

| Uncertainty Source & Distribution | Support / Spec Form | Standard Uncertainty $u$ | Effective $\nu_i$ | Excess Kurtosis | Typical Experimental Origin |
| --- | --- | --- | --- | --- | --- |
| Type A sample mean ($n$ repeats) | Sample scatter $s$ | $s / \sqrt{n}$ | $n - 1$ | $0$ (normal parent) | Bench repeatability, electronic noise |
| Type B rectangular (uniform) | $\pm a$ hard bound | $a / \sqrt{3} \approx 0.577 a$ | $\infty$ (or $\frac{1}{2}(\Delta u/u)^{-2}$) | $-1.20$ | ADC quantization ($\pm \frac{1}{2}\text{LSB}$), datasheet limits |
| Type B triangular | $\pm a$ center-peaked | $a / \sqrt{6} \approx 0.408 a$ | $\infty$ (if bound exact) | $-0.60$ | Sum of two uniform tolerances, zeroing error |
| Type B U-shaped (arcsine) | $\pm a$ cyclic | $a / \sqrt{2} \approx 0.707 a$ | $\infty$ (if amplitude exact) | $-1.50$ | Unsynchronized HVAC thermal cycle, AC ripple |
| Type B normal certificate | $\pm U$ at factor $k_p$ | $U / k_p$ | From cert (often $\ge 50$) | $0$ | Traceable gauge-block / multimeter calibration |

## 6. Worked Example: Synthetic DC Power Dissipation with Correlated Shunt Drift

Suppose DC electrical power $P = V\,I$ is measured on a synthetic heater load at $V = 12.00\text{ V}$ and $I = 2.50\text{ A}$ ($P = 30.00\text{ W}$), with $u(V) = 0.060\text{ V}$ and $u(I) = 0.020\text{ A}$. Sensitivity coefficients are $c_V = \partial P / \partial V = I = 2.50\text{ A}$ and $c_I = \partial P / \partial I = V = 12.00\text{ V}$, giving weighted contributions $c_V u(V) = 0.150\text{ W}$ and $c_I u(I) = 0.240\text{ W}$:

1. **Uncorrelated RSS ($r_{VI} = 0$):**
   $$u_c(P) = \sqrt{(2.50 \times 0.060)^2 + (12.00 \times 0.020)^2} = \sqrt{0.150^2 + 0.240^2} = \sqrt{0.0225 + 0.0576} = 0.2830\text{ W}.$$
2. **Positive correlation ($r_{VI} = +0.50$) from shared reference drift:**
   $$u_c^2(P) = 0.0801 + 2(0.150)(0.240)(0.50) = 0.0801 + 0.0360 = 0.1161\text{ W}^2 \implies u_c(P) = 0.34073\text{ W} \approx 0.3407\text{ W}.$$
   Ignoring the $+0.50$ reference correlation would understate combined uncertainty by $17\%$!
3. **Expanded uncertainty ($k = 2.00$):** Retaining full intermediate precision, $U_{95} = 2.00 \times 0.34073 = 0.6815\text{ W}$ ($2.27\%$ relative expanded uncertainty).
4. **Welch–Satterthwaite check (uncorrelated case):** If $u(V)$ were a Type A mean of $n = 5$ runs ($\nu_V = 4$) and $u(I)$ a certificate bound ($\nu_I \to \infty$), then $\nu_{\text{eff}} = (0.0801)^2 / (0.150^4 / 4) = 0.006416 / 0.0001266 = 50.7 \implies \lfloor \nu_{\text{eff}} \rfloor = 50$, keeping $t_{0.975,\,50} = 2.009$ very close to $2.00$ because the larger infinite-DOF current term dominates the fourth-power denominator.

## 7. Model Breakdown and Experimental Confounders

1. **Autocorrelated High-Rate Sampling (Inflated $n$):** Logging $n = 10{,}000$ voltage samples at $1\text{ kHz}$ over $10\text{ s}$ does *not* reduce slow thermal-drift uncertainty by $1/\sqrt{10{,}000} = 1/100$. When adjacent residuals exhibit lag-1 autocorrelation $\rho_1 > 0$, the effective independent sample count drops to $n_{\text{eff}} \approx n\,\frac{1 - \rho_1}{1 + \rho_1}$, and dividing $s$ by $\sqrt{n}$ severely understates $u_A$.
2. **Uncorrected Known Systematic Bias:** GUM requires correcting all recognized systematic offsets (such as zero-load tare error or known thermal expansion bias) *before* propagating uncertainties; folding a known uncorrected offset into RSS breaks coverage-interval calibration.
3. **Hidden Common-Mode Correlations:** Measuring resistance via $R = V/I$ using two channels sharing one drifting $2.500\text{ V}$ ADC reference induces $r_{VI} \approx +1$ with opposite relative sensitivities ($a_V = +1, a_I = -1$), cancelling reference drift—whereas power $P = V I$ ($a_V = +1, a_I = +1$) reinforces it. Treating $r_{VI} = 0$ fails in both directions.
4. **Non-Gaussian Dominance & Curvature:** When one rectangular Type B term holds $> 90\%$ of total variance, the output PDF is trapezoidal or uniform rather than Gaussian, so $k = 2$ yields $100\%$ coverage rather than $95\%$ (overly conservative); conversely, strong model curvature invalidates linear $c_i$ entirely and requires Module 5's second-order or Monte Carlo propagation.

## 8. Assumptions and Scope Boundaries

First-order GUM propagation assumes smooth differentiability, small relative input uncertainties ($u_i / |x_i| \ll 1$), and corrected systematic offsets. Welch–Satterthwaite applies strictly to uncorrelated components and assumes approximate normality of the output distribution. All calculations here represent synthetic benchtop engineering metrology models and exclude ISO/IEC 17025 accredited calibration-lab certification, PE compliance sign-off, or clinical diagnostic decision limits.
