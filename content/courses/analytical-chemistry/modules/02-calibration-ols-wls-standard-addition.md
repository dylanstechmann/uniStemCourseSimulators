# Calibration Frameworks: OLS, Weighted Least Squares, Internal Standards, and Standard Additions

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Ordinary Least Squares (OLS) Calibration and Inverse Prediction Uncertainty

External calibration relates known reference concentrations $x_i$ ($i = 1, \dots, n$) to measured signals $y_i$ via the straight-line model $y_i = b_0 + b_1 x_i + \varepsilon_i$. Under **ordinary least squares (OLS)**—which assumes zero error in $x_i$, constant error variance $\text{Var}(\varepsilon_i) = \sigma^2$ (**homoscedasticity**), and independent Gaussian residuals—minimizing $\sum_{i=1}^n (y_i - b_0 - b_1 x_i)^2$ gives:

$$b_1 = \frac{S_{xy}}{S_{xx}}, \qquad b_0 = \bar{y} - b_1 \bar{x}, \qquad S_{xx} = \sum_{i=1}^n (x_i - \bar{x})^2, \qquad S_{xy} = \sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}).$$

The residual standard deviation about regression is $s_{y/x} = \sqrt{\frac{\sum (y_i - \hat{y}_i)^2}{n - 2}}$. When an unknown sample produces mean signal $\bar{y}_0$ across $m_{\text{rep}}$ replicate readings, the predicted concentration $\hat{x}_0 = (\bar{y}_0 - b_0)/b_1$ carries an inverse-regression standard uncertainty $s_{x_0}$:

$$s_{x_0} = \frac{s_{y/x}}{|b_1|}\sqrt{\frac{1}{m_{\text{rep}}} + \frac{1}{n} + \frac{(\bar{y}_0 - \bar{y})^2}{b_1^2 S_{xx}}}.$$

Notice two structural consequences: first, extrapolation beyond the calibration range inflates $(\bar{y}_0 - \bar{y})^2$ quadratically; second, replicating the unknown ($m_{\text{rep}} \to \infty$) cannot eliminate the $1/n$ term arising from finite calibration standards.

## 2. Heteroscedasticity and Weighted Least Squares (WLS)

Across multi-decade analytical dynamic ranges (for example, $0.1\ \mu\text{M}$ to $100\ \mu\text{M}$), noise is rarely constant; instead, standard deviation frequently scales proportionally with concentration ($\sigma_i \propto x_i$, constant relative standard deviation). Under heteroscedasticity, OLS allows high-concentration points with large absolute variance to dominate the fitted slope and intercept, producing severe percentage errors at low concentrations.

**Weighted least squares (WLS)** minimizes the weighted sum of squared residuals $\sum_{i=1}^n w_i (y_i - b_0 - b_1 x_i)^2$, where optimal inverse-variance weights are $w_i = 1/\sigma_i^2$ (commonly modeled empirically as $w_i \propto 1/x_i^2$ when RSD is constant, or $w_i \propto 1/x_i$ for Poisson shot-noise). Defining weighted centroids $\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$ and $\bar{y}_w = \frac{\sum w_i y_i}{\sum w_i}$, the WLS slope and intercept are:

$$b_{1,w} = \frac{\sum w_i (x_i - \bar{x}_w)(y_i - \bar{y}_w)}{\sum w_i (x_i - \bar{x}_w)^2}, \qquad b_{0,w} = \bar{y}_w - b_{1,w} \bar{x}_w.$$

Comparing OLS versus WLS on synthetic standards demonstrates why $R^2$ is a poor criterion for low-end accuracy: an unweighted OLS line can achieve $R^2 = 0.999$ while exhibiting $40\%$ relative bias at the lowest nonzero standard, whereas WLS ($w_i = 1/x_i^2$) reduces low-standard residual error by weighting each decade comparably.

## 3. Internal Standardization for Drift and Injection-Volume Correction

When sample introduction volume, nebulizer efficiency, or ionization yield fluctuates unpredictably from run to run by a multiplicative factor $\phi_k$, external calibration suffers proportional error. Adding a constant known concentration $C_{\text{IS}}$ of a structurally or physically matched **internal standard (IS)** to every standard and sample causes both analyte signal $S_A = k_A \phi_k C_A$ and internal-standard signal $S_{\text{IS}} = k_{\text{IS}} \phi_k C_{\text{IS}}$ to scale by $\phi_k$. Taking their ratio cancels $\phi_k$:

$$\frac{S_A}{S_{\text{IS}}} = F_{\text{resp}} \left(\frac{C_A}{C_{\text{IS}}}\right), \qquad F_{\text{resp}} = \frac{k_A}{k_{\text{IS}}},$$

where $F_{\text{resp}}$ is the relative **response factor**. Internal standardization fails if $\phi_k$ affects analyte and IS unequally—for instance, when an analyte co-elutes with a matrix interferent that selectively suppresses its ESI ionization while leaving a non-coeluting IS unaffected.

## 4. Standard Additions for Multiplicative Matrix Effects

Matrix components (dissolved salts, proteins, co-extracted organics) often alter calibration sensitivity ($m_{\text{matrix}} \neq m_{\text{neat}}$) even when a matching blank is subtracted. **Standard additions** calibrates the analyte directly inside the sample matrix by adding known analyte spikes to aliquots of the unknown.

- **Single-spike constant-volume form:** If a negligible volume of concentrated spike raises sample concentration by $\Delta C$ (from $C_0$ to $C_0 + \Delta C$) without changing matrix sensitivity $m_{\text{SA}}$ or background, the unspiked signal $S_0 = m_{\text{SA}} C_0$ and spiked signal $S_1 = m_{\text{SA}} (C_0 + \Delta C)$ yield:
  $$C_0 = \frac{S_0}{S_1 - S_0}\,\Delta C, \qquad m_{\text{SA}} = \frac{S_1 - S_0}{\Delta C}.$$
- **Variable-volume dilution form:** When a spike volume $V_s$ of concentration $C_s$ is added to sample volume $V_x$ and diluted to total final volume $V_f$, linear regression of signal $S$ against added concentration $C_{\text{add}} = C_s V_s / V_f$ gives slope $m_{\text{SA}}$ and intercept $b_{\text{SA}} = m_{\text{SA}} C_x (V_x / V_f)$, so the original sample concentration is:
  $$C_x = \left(\frac{b_{\text{SA}}}{m_{\text{SA}}}\right)\left(\frac{V_f}{V_x}\right) = \frac{|x\text{-intercept}| \cdot V_f}{V_x}.$$

Standard additions corrects **proportional (multiplicative) matrix effects** ($m_{\text{SA}} / m_{\text{neat}} \neq 1$), but it **cannot** correct additive spectral interference (a baseline offset from an interferent that produces signal even when $C_x = 0$), nonlinear detector saturation, or wrong-species bias if the spike equilibrates differently from native analyte.

## 5. Worked Example: Comparing Neat Calibration, Standard Addition, and WLS

Suppose an environmental synthetic sample `SynthWater-2` gives an unspiked signal $S_0 = 24.0\text{ counts}$ (blank-corrected). An external neat calibration curve gives $m_{\text{neat}} = 6.00\text{ counts}/\mu\text{M}$. Adding a constant-volume spike of $\Delta C = 4.00\ \mu\text{M}$ yields $S_1 = 42.0\text{ counts}$.

1. **Naive external calibration estimate:** $C_{\text{naive}} = 24.0 / 6.00 = 4.00\ \mu\text{M}$.
2. **Standard addition sensitivity and concentration:**
   $$m_{\text{SA}} = \frac{42.0 - 24.0}{4.00} = 4.50\text{ counts}/\mu\text{M}, \qquad C_0 = \frac{24.0}{42.0 - 24.0} \times 4.00 = 5.333\ \mu\text{M}.$$
3. **Matrix suppression diagnosis:** The sensitivity ratio is $m_{\text{SA}} / m_{\text{neat}} = 4.50 / 6.00 = 0.750$, indicating $25.0\%$ multiplicative matrix suppression. Relying on the neat slope alone introduces a $-25.0\%$ systematic bias ($4.00$ vs. $5.333\ \mu\text{M}$).

Separately, consider two synthetic standards $(x_1, y_1) = (1.0, 4.2)$ and $(x_2, y_2) = (10.0, 40.0)$ with $w_1 = 1.00$ and $w_2 = 0.010$ ($w_i = 1/x_i^2$). Weighted centroids are $\bar{x}_w = \frac{1.0(1.0) + 0.01(10.0)}{1.01} = 1.0891$ and $\bar{y}_w = \frac{1.0(4.2) + 0.01(40.0)}{1.01} = 4.5545$, giving exact two-point slope $3.9778$ and strongly anchoring low-concentration fit precision when intermediate standards are present.

## 6. Model Boundaries and Non-Operational Scope

All regression equations assume linearity over the working range, zero concentration error in standards, and correctly specified variance weights. This material is a synthetic mathematical framework and supplies no laboratory dilution SOP, instrument tuning setting, or clinical/regulatory compliance guidance.
