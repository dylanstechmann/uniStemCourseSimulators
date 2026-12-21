# Spectrophotometry and standard curves

Many bench measurements end with a number read from a spectrophotometer or plate reader: a protein assay, an enzyme rate, a cell-density reading, a colorimetric test. This lesson covers the Beer–Lambert law and its limits, blanks, the linear range, and how to build and use a standard curve without fooling yourself.

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate absorbance, transmittance, path length and concentration through the Beer–Lambert law, and compute a concentration from an absorbance and an extinction coefficient.
2. Choose the right blank, and recognise readings outside the linear range of an assay or instrument.
3. Fit a straight-line standard curve by least squares, check its residuals, and interpolate an unknown.
4. Handle unknowns above the top standard by dilution rather than extrapolation, and back-calculate the original concentration.

## Absorbance and the Beer–Lambert law

A spectrophotometer measures the fraction of light transmitted through a sample, T = I/I₀. Absorbance is A = −log₁₀ T, so A = 1 means 10% of the light gets through and A = 2 means 1%. For a dilute solution of one absorbing species,

  A = ε l c,

where ε is the molar extinction coefficient at that wavelength, l the path length and c the concentration. NADH at 340 nm has ε = 6220 M⁻¹ cm⁻¹, so a reading of A₃₄₀ = 0.311 in a 1 cm cuvette means c = 0.311/(6220 × 1) = 5.00 × 10⁻⁵ M, or 50.0 µM. Plate readers have a path length set by the liquid depth, not 1 cm, so either correct for it or calibrate with standards in the same plate.

The law holds only over a limited range. At high absorbance so little light reaches the detector that stray light dominates, and many instruments become unreliable above an absorbance of roughly 1.5–2. At high concentration molecules interact and ε changes. Colorimetric assays such as protein dye-binding assays are often curved even at moderate absorbance. Treat the linear range as something to check, not assume.

## Blanks

The blank sets the instrument's zero and should contain everything the sample contains except the analyte: the same buffer, reagent and cuvette or plate type. A reagent blank in a protein assay is buffer plus dye, not water. For an assay with a standard curve, the zero standard serves as the blank, and blank-subtracted absorbances are used in the fit.

## Building a standard curve

Prepare standards spanning the range you expect, ideally by a [parallel dilution series](02-dilutions-and-dilution-series.md) from one stock, and treat them exactly like the samples.

**Example.** Blank-subtracted absorbances for protein standards are:

| Standard (mg/mL) | 0 | 0.125 | 0.250 | 0.500 | 1.000 |
| --- | --- | --- | --- | --- | --- |
| A₅₉₅ | 0.000 | 0.081 | 0.158 | 0.322 | 0.640 |

A least-squares straight line gives slope b = 0.6404 per (mg/mL) and intercept a = 0.00005, effectively zero. The residuals (observed minus fitted) are all within ±0.0022 and show no pattern, so a straight line describes these standards. A run of residuals that are positive in the middle and negative at the ends would signal curvature, and a non-linear fit or a narrower range would be needed.

An unknown reading A = 0.254 interpolates to c = (0.254 − a)/b = 0.397 mg/mL.

## Unknowns outside the range

An unknown reading 0.812 lies above the top standard (0.640). The fitted line would give 1.27 mg/mL, but that is an extrapolation: nothing shows the response is still linear there. Dilute the sample into the range and measure again. If a fourfold dilution (one part sample plus three parts buffer) reads 0.406, the diluted concentration is 0.634 mg/mL and the original is 4 × 0.634 = 2.54 mg/mL. That differs from the extrapolated value, as it often will for a curving assay. Dilute in the same buffer as the standards.

Below the lowest non-zero standard, results are also unreliable; report them as below the range of the curve rather than as a number.

## Replicates and records

Run standards and unknowns in replicate (duplicates at least, triplicates where the assay is noisy), and report the mean with the spread. Record the wavelength, path length or plate type, blank, standards with their source and preparation, the fitted equation and the range. Make a new curve for each run; standards and reagents age, and a curve from last week does not describe today's reagents.

## First-principles derivation

Quantitative spectrophotometry combines a differential law for photon absorption with two optical and statistical error bounds: stray-light saturation, Ringbom transmittance noise, and ordinary least-squares (OLS) inverse calibration uncertainty.

### 1. Differential photon-attenuation proof of the Beer–Lambert law

Consider a collimated, monochromatic beam of radiant power $I(x)$ passing along axis $x$ through a homogeneous absorbing solution of molar concentration $c$ in a cuvette of path length $l$. Inside an infinitesimal slice of thickness $dx$, the fraction of photons captured is proportional to the number of absorbing molecules per unit area ($c\,dx$) and an effective molecular absorption coefficient $\kappa = (\ln 10)\,\varepsilon$:

$$
\frac{dI}{I} = -\kappa\,c\,dx = -(\ln 10)\,\varepsilon\,c\,dx
$$

Assuming $\varepsilon$ is independent of both position $x$ and concentration $c$, integrate from the entrance face ($x = 0$, $I = I_0$) to the exit face ($x = l$, $I = I$):

$$
\int_{I_0}^{I} \frac{dI'}{I'} = -(\ln 10)\,\varepsilon\,c \int_0^l dx \implies \ln\!\left(\frac{I}{I_0}\right) = -(\ln 10)\,\varepsilon\,c\,l
$$

Converting from natural logarithm to base-10 logarithm via $\log_{10} T = \ln T / \ln 10$ defines transmittance $T = I/I_0$ and recovers the Beer–Lambert law:

$$
A = -\log_{10}\!\left(\frac{I}{I_0}\right) = -\log_{10} T = \varepsilon\,l\,c
$$

### 2. Stray-light ceiling and downward curvature

Real monochromators leak a small fractional stray-light power $\alpha = I_s / I_0$ (light of off-band wavelengths or scattered photons that bypass absorption and reach the detector directly). Because both the blank and the sample receive the stray light $I_s$, the measured apparent transmittance and apparent absorbance become

$$
T_{\text{app}} = \frac{I_0\,10^{-A} + \alpha I_0}{I_0 + \alpha I_0} = \frac{10^{-A} + \alpha}{1 + \alpha}, \qquad A_{\text{app}} = -\log_{10}\!\left(\frac{10^{-A} + \alpha}{1 + \alpha}\right)
$$

Even as true absorbance $A \to \infty$ (zero transmitted signal $10^{-A} \to 0$), the apparent reading cannot exceed the **stray-light ceiling**:

$$
A_{\max} = \lim_{A \to \infty} A_{\text{app}} = \log_{10}\!\left(\frac{1 + \alpha}{\alpha}\right)
$$

For $\alpha = 0.01$ ($1\%$ stray light), $A_{\max} = \log_{10}(101) = 2.004$; already at true $A = 1.50$, the instrument reports $A_{\text{app}} = 1.385$ ($-7.7\%$ low), and at $A = 2.00$, it reports $1.703$ ($-14.9\%$ low), bending standard curves downward at the top end.

### 3. Ringbom optimal transmittance and absorbance

Suppose a photometer's detector exhibits constant readout standard deviation $\sigma_T$ in transmittance $T$ (typical of thermal-noise-limited detectors). Since $c = -\frac{\ln T}{(\ln 10)\,\varepsilon l}$, first-order error propagation gives $\sigma_c = \left|\frac{dc}{dT}\right|\sigma_T = \frac{\sigma_T}{(\ln 10)\,\varepsilon l\,T}$. Dividing by $c = -\frac{\ln T}{(\ln 10)\,\varepsilon l}$ cancels $\varepsilon l$ and yields the relative concentration uncertainty:

$$
\frac{\sigma_c}{c} = \frac{\sigma_T}{-T\ln T} = \frac{0.4343\,\sigma_T}{A\cdot 10^{-A}}
$$

Minimizing $\sigma_c / c$ is equivalent to maximizing the denominator $g(T) = -T\ln T$. Setting its derivative to zero gives

$$
\frac{dg}{dT} = -\ln T - 1 = 0 \implies T_{\text{opt}} = e^{-1} \approx 0.3679\;(36.8\%), \qquad A_{\text{opt}} = -\log_{10}(e^{-1}) = \log_{10} e \approx 0.4343
$$

Because $g(T)$ has a broad minimum, relative error stays within roughly $1.5\times$ of its minimum across $A \in [0.15, 1.0]$, explaining why bench assays target working absorbances near $0.2\text{--}0.8$ and dilute samples outside that window.

### 4. OLS inverse-calibration prediction uncertainty $s_{x_0}$

When a straight-line standard curve $\hat{y} = a + b x$ is fitted by ordinary least squares to $N$ calibration standards $(x_i, y_i)$ with centroid $(\bar{x}, \bar{y})$, sum of squares $S_{xx} = \sum_{i=1}^N (x_i - \bar{x})^2$, and residual standard deviation $s_{y/x} = \sqrt{\frac{1}{N - 2}\sum_{i=1}^N (y_i - \hat{y}_i)^2}$, interpolating an unknown concentration $x_0 = (\bar{y}_0 - a)/b$ from the mean $\bar{y}_0$ of $m$ replicate measurements carries standard uncertainty:

$$
s_{x_0} = \frac{s_{y/x}}{|b|}\sqrt{\frac{1}{m} + \frac{1}{N} + \frac{(\bar{y}_0 - \bar{y})^2}{b^2 S_{xx}}}
$$

Three design consequences drop directly out of this formula: (1) measuring the unknown in triplicate ($m = 3$) shrinks the dominant $1/m$ term threefold; (2) uncertainty is minimized at the calibration centroid $\bar{y}_0 = \bar{y}$; and (3) extrapolating above the top standard makes $(\bar{y}_0 - \bar{y})^2$ grow quadratically *at the same time* that stray light and assay saturation invalidate the linear model itself. For this lesson's five-point curve ($\bar{x} = 0.375$, $\bar{y} = 0.2402$, $S_{xx} = 0.625$, $b = 0.6404$, $s_{y/x} = 0.00170$), triplicate unknowns at $\bar{y}_0 = 0.287$ achieve $s_{x_0} = 0.0020\text{ mg/mL}$ ($0.44\%$ relative), whereas a single extrapolated point at $y_0 = 0.812$ inflates $s_{x_0}$ more than twofold even before counting nonlinearity bias.

## Quantitative scaling and regime comparison

The table below quantifies Ringbom relative concentration error (for $\sigma_T = 0.0020$) and stray-light compression across absorbance regimes:

| True absorbance $A$ | Transmittance $T$ | Ringbom $\sigma_c / c$ ($\sigma_T = 0.002$) | $A_{\text{app}}$ at $\alpha = 0.1\%$ | $A_{\text{app}}$ at $\alpha = 1.0\%$ | Bench reliability regime |
| --- | --- | --- | --- | --- | --- |
| $0.050$ | $89.1\%$ | $1.95\%$ | $0.050$ | $0.049$ | Blank-noise dominated; low SNR |
| $0.200$ | $63.1\%$ | $0.69\%$ | $0.200$ | $0.197$ | Lower edge of optimal window |
| $0.434$ | $36.8\%$ | $0.54\%$ | $0.434$ | $0.427$ | Ringbom minimum ($T = e^{-1}$) |
| $0.800$ | $15.8\%$ | $0.69\%$ | $0.798$ | $0.778$ | Upper edge of optimal window |
| $1.500$ | $3.16\%$ | $1.83\%$ | $1.487$ | $1.385$ | Stray-light curvature begins ($-7.7\%$ at $1\%$) |
| $2.000$ | $1.00\%$ | $4.34\%$ | $1.959$ | $1.703$ | Severe compression toward $A_{\max}$; dilute sample |

## Model breakdown and bench confounders

- **Polychromatic bandwidth bias.** If the monochromator slit bandpass $\Delta\lambda$ is wide relative to a sharp absorption peak, $\varepsilon(\lambda)$ varies across the slit. Because the average of exponentials exceeds the exponential of the average (Jensen's inequality), polychromatic light always causes downward negative curvature at high $A$; measuring on a broad absorbance maximum $\lambda_{\max}$ rather than a steep shoulder minimizes this effect.
- **Scattering and turbidity ($\text{OD}_{600}$).** Suspensions of bacteria, yeast, or precipitated protein attenuate light primarily by Mie and Rayleigh scattering rather than true electronic absorption. The apparent optical density depends strongly on detector acceptance geometry and deviates sharply from linearity above $\text{OD}_{600} \approx 0.6\text{--}0.8$ due to multiple scattering; cell suspensions must be diluted into the instrument's verified linear range.
- **Meniscus path-length variation in microplates.** In vertical-beam 96-well plate readers, path length $l$ depends on fill volume, well geometry, and liquid surface tension (meniscus curvature). Adding detergent or changing solvent alters meniscus shape and shifts effective $l$ by $5\text{--}15\%$ unless matched standards are run in the same plate and buffer.
- **Chemical equilibria and dye depletion.** Colorimetric protein assays (Bradford, BCA) bind a finite concentration of dye or copper reagent; as protein concentration rises, free reagent depletes and complex stoichiometry shifts, creating chemical curvature well below the optical stray-light ceiling.

## Common mistakes

- Blanking with water when the reagent itself absorbs.
- Extrapolating beyond the highest standard instead of diluting.
- Forgetting the dilution factor when back-calculating.
- Fitting a straight line to a curved assay because the correlation coefficient looks high; inspect the residuals.
- Reusing an old standard curve with new reagents.

## Worked example

**Problem.** Using the curve above, triplicate wells of a sample diluted 1:10 (one part in ten parts total) read 0.287, 0.291 and 0.283. What is the protein concentration of the undiluted sample?

**Step 1: mean absorbance.** (0.287 + 0.291 + 0.283)/3 = 0.287.

**Step 2: interpolate.** (0.287 − 0.00005)/0.6404 = 0.448 mg/mL, inside the range of the standards.

**Step 3: undo the dilution.** 10 × 0.448 = 4.48 mg/mL.

**Step 4: report.** 4.48 mg/mL from triplicate readings of a 1:10 dilution, interpolated within a 0–1.000 mg/mL standard curve.

## Limits of this lesson

Absorbance values are synthetic. The extinction coefficient of NADH is a standard value used for illustration. Weighted and non-linear fits, the uncertainty of an interpolated value, scattering samples such as cell suspensions, and fluorescence are not covered.
