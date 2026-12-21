# Calibration Frameworks: OLS, Weighted Least Squares, Internal Standards, and Standard Additions

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Ordinary Least Squares (OLS) Calibration and Inverse Prediction

External calibration relates known reference concentrations $x_i$ ($i = 1, \dots, n$) to measured signals $y_i$ via the straight-line model $y_i = \beta_0 + \beta_1 x_i + \varepsilon_i$. Under **ordinary least squares (OLS)**—which assumes negligible error in $x_i$, constant error variance $\text{Var}(\varepsilon_i) = \sigma^2$ (**homoscedasticity**), and independent zero-mean Gaussian residuals—minimizing the residual sum of squares yields estimators $b_1 = S_{xy}/S_{xx}$ and $b_0 = \bar{y} - b_1 \bar{x}$, with residual standard deviation about regression $s_{y/x} = \sqrt{\frac{\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}{n - 2}}$.

When an unknown sample produces mean signal $\bar{y}_0$ across $m_{\text{rep}}$ independent replicate readings, inverting the calibration line gives $\hat{x}_0 = (\bar{y}_0 - b_0)/b_1$. Because $b_0$, $b_1$, and $\bar{y}_0$ are all uncertain, $\hat{x}_0$ inherits variance from both the unknown measurements and the finite calibration set, quantified by the inverse-regression standard uncertainty $s_{x_0}$ derived in Section 3.1.

## 2. Heteroscedasticity, Weighted Least Squares (WLS), Internal Standards, and Standard Additions

Across multi-decade analytical dynamic ranges (for example, $0.1\ \mu\text{M}$ to $100\ \mu\text{M}$), noise is rarely constant; instead, standard deviation frequently scales proportionally with concentration ($\sigma_i \propto x_i$, constant relative standard deviation) or with $\sqrt{x_i}$ (counting shot noise). Under heteroscedasticity, OLS allows high-concentration points with large absolute variance to dominate the fitted slope and intercept, producing severe percentage errors at low concentrations even when $R^2 > 0.999$.

**Weighted least squares (WLS)** assigns weight $w_i$ to each calibration standard and minimizes $Q_w = \sum_{i=1}^{n} w_i (y_i - b_0 - b_1 x_i)^2$. Defining weighted centroids $\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$ and $\bar{y}_w = \frac{\sum w_i y_i}{\sum w_i}$, the WLS estimators are:

$$b_{1,w} = \frac{\sum_{i=1}^{n} w_i (x_i - \bar{x}_w)(y_i - \bar{y}_w)}{\sum_{i=1}^{n} w_i (x_i - \bar{x}_w)^2}, \qquad b_{0,w} = \bar{y}_w - b_{1,w} \bar{x}_w.$$

When run-to-run injection volume, nebulizer efficiency, or detector gain fluctuates by a multiplicative factor $\phi_k$, adding a constant known concentration $C_{\text{IS}}$ of a matched **internal standard (IS)** causes both analyte signal $S_A = k_A \phi_k C_A$ and IS signal $S_{\text{IS}} = k_{\text{IS}} \phi_k C_{\text{IS}}$ to scale identically. Taking their ratio cancels $\phi_k$:

$$\frac{S_A}{S_{\text{IS}}} = F_{\text{resp}} \left(\frac{C_A}{C_{\text{IS}}}\right), \qquad F_{\text{resp}} = \frac{k_A}{k_{\text{IS}}},$$

where $F_{\text{resp}}$ is the relative **response factor**.

Finally, when sample matrix components alter the sensitivity slope ($m_{\text{matrix}} \neq m_{\text{neat}}$), **standard additions** calibrates directly inside the sample matrix:
- **Single-spike constant-volume form:** Raising concentration by $\Delta C$ with negligible dilution volume gives $S_0 = m_{\text{SA}} C_0$ and $S_1 = m_{\text{SA}}(C_0 + \Delta C)$, yielding:
  $$C_0 = \frac{S_0}{S_1 - S_0}\,\Delta C, \qquad m_{\text{SA}} = \frac{S_1 - S_0}{\Delta C}.$$
- **Variable-volume dilution form:** Mixing sample volume $V_x$ with spike volume $V_s$ (concentration $C_s$) diluted to total final volume $V_f$ yields $S$ linear in $C_{\text{add}} = C_s V_s / V_f$ with intercept $b_{\text{SA}} = m_{\text{SA}} C_x (V_x/V_f)$, so:
  $$C_x = \left(\frac{b_{\text{SA}}}{m_{\text{SA}}}\right)\left(\frac{V_f}{V_x}\right) = \frac{|x\text{-intercept}| \cdot V_f}{V_x}.$$

## 3. First-Principles Derivation: OLS Variance, Inverse Prediction $s_{x_0}$, BLUE Weighting, and Standard-Addition Bias

### 3.1 Exact OLS Normal Equations, Centroid Orthogonality, and Inverse Uncertainty $s_{x_0}$

Re-parameterize the linear calibration around the sample centroid $\bar{x}$ as $y_i = a + b_1 (x_i - \bar{x}) + \varepsilon_i$, where $a = b_0 + b_1 \bar{x}$ is the fitted value at $\bar{x}$. Setting partial derivatives of $Q(a, b_1) = \sum_{i=1}^{n} \left(y_i - a - b_1 (x_i - \bar{x})\right)^2$ to zero and using $\sum_{i=1}^{n}(x_i - \bar{x}) = 0$ decouples the two normal equations immediately:

$$\frac{\partial Q}{\partial a} = -2\sum_{i=1}^{n}(y_i - a) = 0 \implies \hat{a} = \bar{y},$$

$$\frac{\partial Q}{\partial b_1} = -2\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y} - b_1(x_i - \bar{x})) = 0 \implies b_1 = \frac{S_{xy}}{S_{xx}},$$

where $S_{xx} = \sum_{i=1}^{n}(x_i - \bar{x})^2$ and $S_{xy} = \sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})$. Because $\hat{a} = \sum_{i=1}^{n} \frac{1}{n} y_i$ and $b_1 = \sum_{i=1}^{n} \frac{x_i - \bar{x}}{S_{xx}} y_i$ are linear combinations of independent errors with $\text{Var}(y_i) = \sigma^2$, their exact variances and covariance are:

$$\text{Var}(\bar{y}) = \frac{\sigma^2}{n}, \qquad \text{Var}(b_1) = \frac{\sigma^2}{S_{xx}}, \qquad \text{Cov}(\bar{y}, b_1) = \frac{\sigma^2}{n S_{xx}}\sum_{i=1}^{n}(x_i - \bar{x}) = 0.$$

The zero covariance between $\bar{y}$ and $b_1$ is crucial! Rewrite the inverse concentration estimate using $\bar{y}$ and $b_1$ rather than correlated $(b_0, b_1)$:

$$\hat{x}_0 = \bar{x} + \frac{\bar{y}_0 - \bar{y}}{b_1}.$$

Since $\bar{y}_0$ (from $m_{\text{rep}}$ independent unknown readings, $\text{Var}(\bar{y}_0) = \sigma^2 / m_{\text{rep}}$), $\bar{y}$, and $b_1$ are mutually independent, first-order GUM propagation gives:

$$\text{Var}(\hat{x}_0) \approx \left(\frac{1}{b_1}\right)^2 \text{Var}(\bar{y}_0) + \left(-\frac{1}{b_1}\right)^2 \text{Var}(\bar{y}) + \left(-\frac{\bar{y}_0 - \bar{y}}{b_1^2}\right)^2 \text{Var}(b_1).$$

Substituting $\text{Var}(\bar{y}_0) = \sigma^2/m_{\text{rep}}$, $\text{Var}(\bar{y}) = \sigma^2/n$, $\text{Var}(b_1) = \sigma^2/S_{xx}$, and replacing unknown $\sigma$ with $s_{y/x}$ yields the exact inverse-prediction standard uncertainty:

$$s_{x_0} = \frac{s_{y/x}}{|b_1|}\sqrt{\frac{1}{m_{\text{rep}}} + \frac{1}{n} + \frac{(\bar{y}_0 - \bar{y})^2}{b_1^2 S_{xx}}}.$$

Three design consequences follow directly from this identity:
1. $s_{x_0}$ is **minimized at the calibration centroid** ($\bar{y}_0 = \bar{y}$), where slope-pivot leverage vanishes.
2. Extrapolating beyond the standards inflates $(\bar{y}_0 - \bar{y})^2$ quadratically.
3. Replicating the unknown indefinitely ($m_{\text{rep}} \to \infty$) cannot erase the $1/n$ finite-calibration floor; wide spacing of standards (maximizing $S_{xx}$ across the linear range) directly tightens slope uncertainty.

### 3.2 Inverse-Variance WLS Proof (Gauss–Markov Optimality)

Suppose measurement errors remain independent but exhibit heteroscedastic variance $\text{Var}(\varepsilon_i) = \sigma_i^2$. Rescaling every observation equation by $1/\sigma_i$ defines transformed variables $y_i^* = y_i / \sigma_i$ and predictors $(1/\sigma_i,\ x_i/\sigma_i)$ whose transformed error $\varepsilon_i^* = \varepsilon_i / \sigma_i$ now has constant unit variance $\text{Var}(\varepsilon_i^*) = 1$. Applying OLS to the homoscedastic transformed system minimizes:

$$\sum_{i=1}^{n} \left(\frac{y_i - b_0 - b_1 x_i}{\sigma_i}\right)^2 = \sum_{i=1}^{n} w_i (y_i - b_0 - b_1 x_i)^2, \qquad w_i = \frac{1}{\sigma_i^2}.$$

By the Gauss–Markov theorem, $w_i = 1/\sigma_i^2$ yields the minimum-variance linear unbiased estimator (BLUE). In practice, three noise laws map directly to canonical weights:
- Constant absolute noise ($\sigma_i = \sigma_0$): $w_i = 1$ (OLS).
- Poisson counting/shot noise ($\sigma_i \propto \sqrt{x_i}$): $w_i \propto 1/x_i$.
- Constant relative precision / flicker noise ($\sigma_i \propto x_i$): $w_i \propto 1/x_i^2$.

### 3.3 Standard-Addition Extrapolation Variance and Additive-Interferent Blind Spot

In multi-point constant-volume standard additions ($S_i = b_{\text{SA}} + m_{\text{SA}}\,C_{\text{add},i}$), the unknown concentration is estimated at the **extrapolated** zero-signal point $y = 0$, where $\hat{C}_0 = b_{\text{SA}}/m_{\text{SA}}$. Substituting $\bar{y}_0 = 0$ and omitting the $1/m_{\text{rep}}$ term (since $0$ is an exact target, not a measured signal) gives the standard-addition extrapolation uncertainty:

$$s_{C_0,\text{SA}} = \frac{s_{y/x}}{|m_{\text{SA}}|}\sqrt{\frac{1}{n} + \frac{\bar{S}^2}{m_{\text{SA}}^2 S_{xx}}}.$$

Because $0$ always sits strictly outside the measured signal range $[S_0, S_{\max}]$, $\bar{S}^2/(m_{\text{SA}}^2 S_{xx})$ is inherently larger than the centroid leverage of external interpolation—meaning standard additions trades higher random variance for elimination of multiplicative matrix bias!

Now suppose the sample contains **both** multiplicative matrix factor $\gamma_M = m_{\text{SA}}/m_{\text{neat}}$ **and** an unsubtracted additive interferent signal $S_{\text{int}}$: $S(C_{\text{add}}) = \gamma_M m_{\text{neat}}(C_{\text{true}} + C_{\text{add}}) + S_{\text{int}}$. Differentiating with respect to $C_{\text{add}}$ recovers the matrix slope $m_{\text{SA}} = \gamma_M m_{\text{neat}}$, while the intercept is $b_{\text{SA}} = m_{\text{SA}} C_{\text{true}} + S_{\text{int}}$. Dividing intercept by slope gives:

$$\hat{C}_{\text{SA}} = \frac{b_{\text{SA}}}{m_{\text{SA}}} = C_{\text{true}} + \frac{S_{\text{int}}}{m_{\text{SA}}}.$$

Multiplicative $\gamma_M$ cancels completely from the first term, proving why standard additions cures proportional matrix suppression/enhancement—yet the additive offset $S_{\text{int}}/m_{\text{SA}}$ remains **completely uncorrected** (and is actually amplified when matrix suppression lowers $m_{\text{SA}}$!).

## 4. Quantitative Scaling and Regime Comparison

| Calibration Strategy | Variance / Bias Model | Error Source Cured | Inherent Blind Spot | Uncertainty Behavior |
| --- | --- | --- | --- | --- |
| External OLS | Constant $\sigma_i = \sigma_0$, no matrix shift | Random homoscedastic noise | Heteroscedastic low-end bias; matrix suppression; drift | Minimized at $\bar{y}$; finite $1/n$ floor |
| External WLS ($1/x^2$) | Constant RSD ($\sigma_i \propto x_i$) | Low-end leverage distortion across decades | Matrix slope shifts; multiplicative drift | Matches fractional accuracy across $3+$ decades |
| Internal Standard (IS) | $S_A / S_{\text{IS}} = F_{\text{resp}}(C_A/C_{\text{IS}})$ | Injection volume & common instrumental drift $\phi_k$ | Selective suppression of analyte without IS | Shared multiplicative error cancels in ratio |
| Constant-Volume SA | $C_0 = S_0 \Delta C / (S_1 - S_0)$ | Multiplicative matrix slope ($m_{\text{SA}} \neq m_{\text{neat}}$) | Additive background $S_{\text{int}}$; nonlinearity | Larger variance from $y = 0$ extrapolation |
| Variable-Volume SA | $C_x = (b_{\text{SA}}/m_{\text{SA}})(V_f/V_x)$ | Matrix slope when spikes dilute total volume | Matrix-dilution change if $V_x/V_f$ varies | Requires constant matrix fraction $V_x/V_f$ across flasks |

## 5. Worked Example: Neat Calibration, Standard Addition, OLS $s_{x_0}$, and WLS

Suppose an environmental synthetic sample `SynthWater-2` gives an unspiked signal $S_0 = 24.0\text{ counts}$ (blank-corrected). An external neat calibration curve gives $m_{\text{neat}} = 6.00\text{ counts}/\mu\text{M}$. Adding a constant-volume spike of $\Delta C = 4.00\ \mu\text{M}$ yields $S_1 = 42.0\text{ counts}$.

1. **Naive external calibration estimate:** $C_{\text{naive}} = 24.0 / 6.00 = 4.00\ \mu\text{M}$.
2. **Standard addition sensitivity and concentration:**
   $$m_{\text{SA}} = \frac{42.0 - 24.0}{4.00} = 4.50\text{ counts}/\mu\text{M}, \qquad C_0 = \frac{24.0}{42.0 - 24.0} \times 4.00 = 5.333\ \mu\text{M}.$$
3. **Matrix suppression diagnosis:** The sensitivity ratio is $m_{\text{SA}} / m_{\text{neat}} = 4.50 / 6.00 = 0.750$, indicating $25.0\%$ multiplicative matrix suppression. Relying on the neat slope alone introduces a $-25.0\%$ systematic bias ($4.00$ vs. $5.333\ \mu\text{M}$).
4. **OLS inverse prediction uncertainty budget:** Suppose the neat calibration used $n = 6$ standards spanning $0\text{–}10\ \mu\text{M}$ with $\bar{y} = 30.0\text{ counts}$, $S_{xx} = 70.0\ \mu\text{M}^2$, and $s_{y/x} = 0.450\text{ counts}$. Measuring an unknown ($m_{\text{rep}} = 3$) at $\bar{y}_0 = 54.0\text{ counts}$ ($\hat{x}_0 = 9.00\ \mu\text{M}$) gives:
   $$s_{x_0} = \frac{0.450}{6.00}\sqrt{\frac{1}{3} + \frac{1}{6} + \frac{(54.0 - 30.0)^2}{6.00^2 \times 70.0}} = 0.0750\sqrt{0.3333 + 0.1667 + 0.2286} = 0.0640\ \mu\text{M}.$$
   Notice that moving to the centroid ($\bar{y}_0 = 30.0$) eliminates the $0.2286$ leverage term and lowers $s_{x_0}$ to $0.0750\sqrt{0.500} = 0.0530\ \mu\text{M}$.
5. **Weighted centroid illustration:** For two synthetic standards $(x_1, y_1) = (1.0, 4.2)$ and $(x_2, y_2) = (10.0, 40.0)$ with $w_1 = 1.00$ and $w_2 = 0.010$ ($w_i = 1/x_i^2$), weighted centroids are $\bar{x}_w = \frac{1.0(1.0) + 0.01(10.0)}{1.01} = 1.0891$ and $\bar{y}_w = \frac{1.0(4.2) + 0.01(40.0)}{1.01} = 4.5545$, giving exact two-point slope $3.9778$ and strongly anchoring low-concentration fit precision when intermediate standards are added across the range.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Errors-in-variables attenuation:** OLS assumes exact $x_i$. If serial dilutions propagate appreciable volumetric error into standard concentrations $x_i$, ordinary least squares suffers downward **attenuation bias** in $b_1$ unless Deming or York orthogonal regression is applied.
2. **Illusion of linearity from high $R^2$:** Across a $100\times$ dynamic range, even severe quadratic curvature or $30\%$ low-end bias can still yield $R^2 = 0.998$. Always inspect **normalized residual plots** $(y_i - \hat{y}_i)/\sigma_i$ and Mandel lack-of-fit $F$-tests rather than $R^2$ alone.
3. **Differential internal-standard failure:** If a structural analog internal standard elutes $1.5\text{ min}$ away from the analyte in LC-MS, co-eluting salts can suppress $k_A$ while leaving $k_{\text{IS}}$ unchanged, corrupting $F_{\text{resp}}$ by $\text{MF}_A / \text{MF}_{\text{IS}}$.
4. **Nonlinear saturation and spike-equilibration bias in standard additions:** If the highest spike enters a detector saturation region, the apparent slope $m_{\text{SA}}$ flattens and **overestimates** $C_0 = b_{\text{SA}}/m_{\text{SA}}$; conversely, if spiked free analyte fails to equilibrate with matrix-bound native species, $m_{\text{SA}}$ reflects only the unbound spike.

### 6.2 Scope Boundaries

All regression equations assume linearity over the working range, negligible error in standard concentrations, and correctly specified variance weights. This material is a synthetic mathematical framework and supplies no laboratory dilution SOP, instrument tuning setting, or clinical/regulatory compliance guidance.
