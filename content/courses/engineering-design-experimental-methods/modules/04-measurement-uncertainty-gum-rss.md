# GUM Measurement Uncertainty: Type A/B Components, Sensitivity Coefficients, and Correlated RSS Propagation

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Standard Uncertainty Classification: Type A vs. Type B

In the ISO/JCGM *Guide to the Expression of Uncertainty in Measurement* (GUM) and NIST Technical Note 1297, uncertainty components are grouped by evaluation method rather than arbitrary "random vs. systematic" labels:
- **Type A evaluation:** Statistical analysis of repeated independent observations $x_1, \dots, x_n$. The standard uncertainty of the sample mean $\bar{x}$ is $u_A = s / \sqrt{n}$, where $s$ is the sample standard deviation with $\nu_A = n - 1$ degrees of freedom.
- **Type B evaluation:** Non-statistical engineering judgment from calibration certificates, datasheet bounds, or resolution limits:
  - *Symmetric rectangular (uniform) bound $\pm a$* (e.g., digital least-count half-width): $u_B = a / \sqrt{3}$.
  - *Symmetric triangular bound $\pm a$*: $u_B = a / \sqrt{6}$.
  - *Normal expanded calibration uncertainty $U$ at coverage factor $k_p$*: $u_B = U / k_p$ (e.g., $k_p = 2$ for ~95% normal confidence).

## 2. Combined Standard Uncertainty and Correlated Law of Propagation

When a measurand $y = f(x_1, x_2, \dots, x_N)$ is computed from input estimates with standard uncertainties $u(x_i)$ and pairwise correlation coefficients $r(x_i, x_j) \in [-1, 1]$, first-order Taylor linearization yields the GUM **law of propagation of uncertainty**:

$$u_c^2(y) = \sum_{i=1}^{N} c_i^2\,u^2(x_i) + 2\sum_{i=1}^{N-1}\sum_{j=i+1}^{N} c_i\,c_j\,u(x_i)\,u(x_j)\,r(x_i, x_j), \qquad c_i = \frac{\partial f}{\partial x_i}.$$

For multiplicative power laws $y = K\,x_1^{a_1} x_2^{a_2}\cdots x_N^{a_N}$ with uncorrelated inputs ($r_{ij} = 0$), relative variances add directly: $(u_c(y)/y)^2 = \sum_i a_i^2 (u(x_i)/x_i)^2$. Notice how shared calibration instruments or common temperature drift induce positive correlation ($r > 0$), which **increases** $u_c(y)$ when $c_1 c_2 > 0$ and **partially cancels** when $c_1 c_2 < 0$ (differential measurements). Ignoring positive correlation systematically underestimates uncertainty!

## 3. Welch–Satterthwaite Effective Degrees of Freedom and Coverage

To report an expanded uncertainty $U = k\,u_c(y)$ with finite-sample rigor, the **Welch–Satterthwaite formula** approximates the effective degrees of freedom $\nu_{\text{eff}}$ of the combined variance (for uncorrelated components):

$$\nu_{\text{eff}} = \frac{u_c^4(y)}{\sum_{i=1}^{N} \dfrac{c_i^4\,u^4(x_i)}{\nu_i}}.$$

A Type B rectangular bound assumed exact has $\nu_i \to \infty$ (contributing zero to the denominator), whereas small-sample Type A replicates ($
 = 4 \implies \nu = 3$) pull $\nu_{\text{eff}}$ downward and widen the Student-$t$ coverage factor $k = t_{1 - \alpha/2,\, \nu_{\text{eff}}}$.

## 4. Worked Example: Synthetic DC Power Dissipation with Correlated Shunt Drift

Suppose DC electrical power $P = V\,I$ is measured on a synthetic heater load at $V = 12.00\text{ V}$ and $I = 2.50\text{ A}$ ($P = 30.00\text{ W}$), with $u(V) = 0.060\text{ V}$ and $u(I) = 0.020\text{ A}$. Sensitivity coefficients are $c_V = \partial P / \partial V = I = 2.50\text{ A}$ and $c_I = \partial P / \partial I = V = 12.00\text{ V}$:

1. **Uncorrelated RSS ($r_{VI} = 0$):**
   $$u_c(P) = \sqrt{(2.50 \times 0.060)^2 + (12.00 \times 0.020)^2} = \sqrt{0.150^2 + 0.240^2} = \sqrt{0.0225 + 0.0576} = 0.2830\text{ W}.$$
2. **Positive correlation ($r_{VI} = +0.50$) from shared reference drift:**
   $$u_c^2(P) = 0.0801 + 2(0.150)(0.240)(0.50) = 0.0801 + 0.0360 = 0.1161\text{ W}^2 \implies u_c(P) = 0.3407\text{ W}.$$
3. **Expanded uncertainty ($k = 2.00$):** Under $r_{VI} = +0.50$, $U = 2.00 \times 0.3407 = 0.6815\text{ W}$ ($2.27\%$ relative expanded uncertainty).

## 5. Assumptions and Scope Boundaries

First-order GUM propagation assumes smooth differentiability and small relative input uncertainties ($u_i / |x_i| \ll 1$) so higher-order curvature remains negligible. Welch–Satterthwaite assumes approximate normality of the output distribution. All calculations here represent benchtop engineering metrology models and exclude accredited calibration-lab certification or clinical diagnostic decision limits.
