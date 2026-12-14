# Analytical Figures of Merit, Detection Limits, and Uncertainty Propagation

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Measurement Models and Performance Metrics

Quantitative chemical analysis translates an instrumental response $S$ (absorbance, peak area, current, or ion counts) into an analyte concentration or mass fraction $C$ through a calibrated response function $S = f(C) + \varepsilon$, where $\varepsilon$ represents stochastic measurement noise. Before comparing analytical methods or reporting a concentration, an analyst must characterize four distinct figures of merit: **sensitivity**, **bias**, **precision**, and **detection/quantification limits**.

In a linear response regime, $S = m C + S_{\text{blank}}$, the **calibration sensitivity** is the slope $m = dS/dC$. Calibration sensitivity alone, however, does not determine whether two closely spaced concentrations can be distinguished, because a large slope accompanied by proportionally large noise provides no real gain in discrimination. **Analytical sensitivity** $\gamma_{\text{A}}$ resolves this ambiguity by normalizing the slope to the measurement standard deviation at concentration $C$:

$$\gamma_{\text{A}}(C) = \frac{m}{s_S(C)}.$$

Its reciprocal $1/\gamma_{\text{A}}$ has units of concentration and measures the minimum concentration difference separated by one standard deviation of signal.

**Precision** quantifies dispersion among repeated measurements under specified conditions (repeatability within a single short run versus intermediate precision across days or synthetic calibration lots) via the sample standard deviation $s$ or relative standard deviation $\text{RSD} = s / \bar{x}$. **Bias** quantifies systematic deviation between the expected measured value $\mu_{\text{meas}}$ and a true or reference value $C_{\text{ref}}$:

$$\text{Bias} = \mu_{\text{meas}} - C_{\text{ref}}, \qquad \text{Relative Bias (\%)} = 100 \times \frac{\mu_{\text{meas}} - C_{\text{ref}}}{C_{\text{ref}}}.$$

Accuracy in modern metrology (ISO/NIST GUM usage) requires both low bias (trueness) and high precision. Replicating an analytical reading reduces random standard error of the mean ($s/\sqrt{n}$) but leaves systematic bias completely unchanged.

## 2. Signal-to-Noise Ratio, Limit of Detection (LOD), and Limit of Quantification (LOQ)

At trace concentrations, analyte signal competes directly with baseline fluctuations in the reagent or procedural blank. Under Gaussian homoscedastic noise with blank standard deviation $\sigma_{\text{blank}}$ (estimated from $n$ independent procedural blanks with sufficient degrees of freedom) and linear slope $m$, the IUPAC/ICH signal-based **limit of detection (LOD)** and **limit of quantification (LOQ)** are defined as:

$$\text{LOD} = \frac{3\,\sigma_{\text{blank}}}{m}, \qquad \text{LOQ} = \frac{10\,\sigma_{\text{blank}}}{m}.$$

Why do the multipliers $3$ and $10$ arise? Consider hypothesis testing against a zero-concentration blank distribution $S_{\text{blank}} \sim \mathcal{N}(\mu_0, \sigma_{\text{blank}}^2)$. Choosing a decision threshold (critical signal $L_C$) at $\mu_0 + 1.645\,\sigma_{\text{blank}}$ fixes the false-positive probability (Type I error, $\alpha$) at $5\%$ for a one-sided normal test. However, if the true analyte concentration sat right at $1.645\,\sigma_{\text{blank}}/m$, then $50\%$ of real samples would fall below $L_C$ (a $50\%$ false-negative rate, $\beta = 0.50$). Shifting the true detection limit up to $\approx 3.3\,\sigma_{\text{blank}}/m$ (conventionally rounded to $3\,\sigma_{\text{blank}}/m$) keeps both $\alpha$ and $\beta$ near $5\%$. Requiring $\text{LOQ} = 10\,\sigma_{\text{blank}}/m$ ensures that the relative standard deviation of the signal at the quantification floor is at most $\sigma_{\text{blank}} / (10\,\sigma_{\text{blank}}) = 10\%$, preventing unacceptably wide relative uncertainty intervals on reported quantities.

Important failure modes arise when these idealized formulas are misapplied:
1. **Heteroscedastic noise:** Instrument variance often grows with signal ($\sigma_S^2 = \sigma_0^2 + k S^2$). Using $\sigma_{\text{blank}}$ still bounds LOD near zero concentration, but uncertainty at higher concentrations cannot be extrapolated from blank noise.
2. **Calibration-intercept uncertainty:** When $\sigma_{\text{blank}}$ is replaced by the residual standard error of regression $s_{y/x}$ without checking leverage near zero, LOD can be inflated by curvature or heteroscedasticity at high standards.
3. **Correlated drift:** Serial baseline drift violates independence across consecutive blank injections, underestimating true multi-hour $\sigma_{\text{blank}}$ when calculated from rapid back-to-back replicates.

## 3. First-Order Variance Propagation (GUM Law of Propagation of Uncertainty)

Suppose an analytical quantity $Y = g(X_1, X_2, \dots, X_p)$ is computed from measured inputs $X_i$ with standard uncertainties $u(X_i)$ and pairwise covariances $\text{cov}(X_i, X_j)$. Expanding $g$ in a first-order Taylor series about the mean yields the **combined standard uncertainty** $u_c(Y)$:

$$u_c^2(Y) = \sum_{i=1}^{p} \left(\frac{\partial g}{\partial X_i}\right)^2 u^2(X_i) + 2 \sum_{i < j} \left(\frac{\partial g}{\partial X_i}\right)\left(\frac{\partial g}{\partial X_j}\right)\text{cov}(X_i, X_j).$$

For independent inputs ($\text{cov}(X_i, X_j) = 0$), two ubiquitous special cases govern analytical workflows:
- **Additive/linear combinations** $Y = a X_1 \pm b X_2$: absolute variances add, $u_c(Y) = \sqrt{a^2 u^2(X_1) + b^2 u^2(X_2)}$. Subtracting a noisy blank ($S_{\text{net}} = S_{\text{sample}} - S_{\text{blank}}$) increases absolute variance: $u(S_{\text{net}}) = \sqrt{u^2(S_{\text{sample}}) + u^2(S_{\text{blank}})}$.
- **Multiplicative/power combinations** $Y = k X_1^{a} X_2^{b}$: relative variances add in quadrature,
  $$\left(\frac{u_c(Y)}{Y}\right)^2 = a^2\left(\frac{u(X_1)}{X_1}\right)^2 + b^2\left(\frac{u(X_2)}{X_2}\right)^2.$$

When two inputs share a common systematic source—such as using the same pipette or calibration slope in a ratio $C_1 / C_2$—their positive covariance partially cancels in the ratio, whereas in a sum $C_1 + C_2$ positive covariance **increases** total variance above the independent quadrature sum.

## 4. Worked Example: Synthetic Spectrometric Dilution Budget

Consider a fictional UV-absorbing compound `SynthChrom-1` evaluated from a linear response $S_{\text{net}} = S_{\text{meas}} - S_{\text{blank}}$ with slope $m = 2.50\text{ AU}/\mu\text{M}$ (relative slope uncertainty $1.20\%$), blank standard deviation $\sigma_{\text{blank}} = 0.0040\text{ AU}$, measured sample signal $S_{\text{meas}} = 0.620\text{ AU}$ ($u = 0.0050\text{ AU}$), mean blank $S_{\text{blank}} = 0.020\text{ AU}$ ($u = 0.0040\text{ AU}$), and volumetric dilution factor $D_{\text{vol}} = 10.0$ (relative uncertainty $0.80\%$).

1. **Detection and quantification limits (undiluted response):**
   $$\text{LOD} = \frac{3(0.0040)}{2.50} = 0.00480\ \mu\text{M}, \qquad \text{LOQ} = \frac{10(0.0040)}{2.50} = 0.0160\ \mu\text{M}.$$
2. **Net signal and its absolute uncertainty:**
   $$S_{\text{net}} = 0.620 - 0.020 = 0.600\text{ AU}, \qquad u(S_{\text{net}}) = \sqrt{0.0050^2 + 0.0040^2} = 0.006403\text{ AU},$$
   corresponding to a relative signal uncertainty of $0.006403 / 0.600 = 1.067\%$.
3. **Original concentration and combined standard uncertainty:**
   $$C_{\text{orig}} = \frac{S_{\text{net}}}{m}\,D_{\text{vol}} = \frac{0.600}{2.50} \times 10.0 = 2.40\ \mu\text{M}.$$
   Assuming independent signal, slope, and dilution errors:
   $$\frac{u_c(C_{\text{orig}})}{C_{\text{orig}}} = \sqrt{(1.067\%)^2 + (1.20\%)^2 + (0.80\%)^2} = \sqrt{1.139 + 1.440 + 0.640}\,\% = 1.794\%,$$
   so $u_c(C_{\text{orig}}) = 2.40 \times 0.01794 = 0.0431\ \mu\text{M}$.

## 5. Model Boundaries and Non-Operational Scope

All figures of merit above describe idealized synthetic models assuming local linearity, Gaussian errors, and known covariance structure. This reading does not establish clinical diagnostic cutoffs, regulatory method-validation acceptance protocols (FDA/EMA/ICH compliance), or instrument operating recipes.
