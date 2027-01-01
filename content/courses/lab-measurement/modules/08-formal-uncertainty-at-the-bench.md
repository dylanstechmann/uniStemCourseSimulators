# Formal uncertainty treatment at the bench

A reported bench result is incomplete without a sense of how close it is likely to be to the value it estimates. This lesson introduces the vocabulary and arithmetic of a simple measurement-uncertainty budget: Type A and Type B components, standard uncertainties, sensitivity coefficients, combined and expanded uncertainty, and reporting with sensible significant figures. It uses the same first-order propagation ideas as the `uncertainty-propagation-sigfigs` study tool but develops them independently for bench calculations such as concentration = mass/volume. It is a teaching treatment, not an accreditation or calibration document.

## Learning objectives

By the end of this lesson, you should be able to:

1. Classify Type A and Type B uncertainty components and combine independent standard uncertainties in quadrature.
2. Compute sensitivity coefficients and propagate uncertainty through simple calculations such as concentration = mass/volume.
3. Report a result with an expanded uncertainty, a stated coverage factor and appropriate significant figures, and interpret a synthetic uncertainty budget.

## Type A and Type B components

An uncertainty budget lists every input that can move the result, estimates each input's **standard uncertainty** $u(x_i)$ (one standard deviation equivalent), and combines their contributions. The distinction between Type A and Type B is about how the standard uncertainty was evaluated, not about whether the effect is random or systematic.

- **Type A** components are evaluated statistically from repeated observations. For $n$ replicate measurements with sample standard deviation $s$, the standard uncertainty of the mean is $u_{\mathrm{A}} = s/\sqrt{n}$. Replicate weighings, repeated pipette deliveries, repeated absorbance readings and repeated titrations all supply Type A information.
- **Type B** components are evaluated from other information: calibration certificates, manufacturer tolerances, readability or resolution, drift, temperature coefficients, or expert judgement. A certificate quoting an expanded uncertainty $U$ with coverage factor $k$ gives a standard uncertainty $u = U/k$. A tolerance or half-width $a$ stated without a distribution is often treated as rectangular, giving $u = a/\sqrt{3}$; a triangular distribution gives $a/\sqrt{6}$.

Averaging more replicates reduces only the Type A contribution. A Type B component such as a flask tolerance or a balance calibration uncertainty is not reduced by taking more readings with the same instrument, and an uncorrected systematic bias is not made smaller by a small uncertainty budget.

## Sensitivity coefficients and combination

For a result $f(x_1, x_2, \dots)$ that depends on independent inputs, the **sensitivity coefficient** for input $x_i$ is the partial derivative $\partial f/\partial x_i$ evaluated at the input estimates. It converts an input uncertainty into the same units as the result. For $c = m/V$,

  ∂c/∂m = 1/V,  ∂c/∂V = −m/V²,

and the combined standard uncertainty is

  u_c(c) = √[ (∂c/∂m)² u_m² + (∂c/∂V)² u_V² ].

Because $c = m/V$ is a product of powers, the relative form is often easier to read:

  u_c(c)/c = √[ (u_m/m)² + (u_V/V)² ].

The terms are standard uncertainties, not tolerances or expanded uncertainties; convert each component to a standard uncertainty before combining. The variance share of a component is its squared contribution divided by the total variance, which shows at a glance which measurement deserves improvement.

## Synthetic uncertainty budget

A solid is weighed as the mean of ten replicate readings, $m = 0.50000\ \mathrm{g} = 500.00\ \mathrm{mg}$, and dissolved in a 500.0 mL volumetric flask, giving nominal $c = m/V = 1.000\ \mathrm{mg/mL} = 1.000\ \mathrm{g/L}$. The synthetic budget is:

| Quantity | Component | Type | Input or distribution | Standard uncertainty $u_i$ | Sensitivity coefficient $c_i$ | Contribution $|c_i|u_i$ | Variance share |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mass $m$ | Replicate weighing mean | A | $s = 0.100$ mg, $n = 10$, $u = s/\sqrt{10}$ | 0.0316 mg | $1/V = 0.00200\ \mathrm{mL^{-1}}$ | 0.0000632 mg/mL | 0.9% |
| Mass $m$ | Balance calibration | B | certificate $U = 0.080$ mg, $k = 2$, $u = U/2$ | 0.0400 mg | $1/V = 0.00200\ \mathrm{mL^{-1}}$ | 0.0000800 mg/mL | 1.5% |
| Mass $m$ | Display resolution | B | $d = 0.010$ mg, rectangular $d/(2\sqrt{3})$ | 0.00289 mg | $1/V = 0.00200\ \mathrm{mL^{-1}}$ | 0.00000577 mg/mL | <0.1% |
| Volume $V$ | Flask tolerance | B | ±0.20 mL, rectangular $a/\sqrt{3}$ | 0.115 mL | $m/V^2 = 0.00200\ \mathrm{mL^{-2}}$ | 0.000231 mg/mL | 12.3% |
| Volume $V$ | Temperature expansion | B | ±0.525 mL half-width, rectangular $a/\sqrt{3}$ | 0.303 mL | $m/V^2 = 0.00200\ \mathrm{mL^{-2}}$ | 0.000606 mg/mL | 84.6% |
| Volume $V$ | Flask filling repeatability | A | $s = 0.060$ mL, $n = 5$, $u = s/\sqrt{5}$ | 0.0268 mL | $m/V^2 = 0.00200\ \mathrm{mL^{-2}}$ | 0.0000537 mg/mL | 0.7% |

Combining each quantity's components in quadrature gives u_m = 0.0511 mg (0.0102% relative) and u_V = 0.325 mL (0.0651% relative). Because the relative terms are independent,

  u_c(c)/c = √[(0.0001021)² + (0.0006509)²] = 0.0006589 = 0.0659%,

so u_c(c) = 0.000659 mg/mL = 0.000659 g/L. With coverage factor k = 2 the expanded uncertainty is U = 2u_c = 0.00132 g/L, which rounds to 0.0013 g/L (two significant figures) or 0.001 g/L (one significant figure). Reporting the value to the same decimal place gives **c = (1.000 ± 0.001) g/L, k = 2**. Nearly 98% of the variance comes from the volume term, and about 85% of the total variance comes from the temperature half-width alone, so better temperature control or a calibrated flask would help far more than more replicate weighings.

## First-principles derivation

### 1. First-order propagation and sensitivity coefficients

Write the result as $f(\mathbf{x})$ and perturb each independent input by a small error $\delta x_i$. A first-order Taylor expansion around the input estimates gives

$$
f(\mathbf{x} + \delta\mathbf{x}) \approx f(\mathbf{x}) + \sum_i \frac{\partial f}{\partial x_i}\,\delta x_i
$$

For independent inputs with mean-zero errors and standard deviations $u(x_i)$, the variance of the sum is the sum of the variances because the cross terms vanish in expectation:

$$
u_c^2(f) = \sum_i \left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)
$$

For $c = m/V$ the derivatives are $\partial c/\partial m = 1/V$ and $\partial c/\partial V = -m/V^2$, so dividing by $c^2 = m^2/V^2$ gives the relative form directly:

$$
\frac{u_c(c)}{c}
= \sqrt{\left(\frac{1/V}{m/V}\right)^2 u_m^2 + \left(\frac{-m/V^2}{m/V}\right)^2 u_V^2}
= \sqrt{\left(\frac{u_m}{m}\right)^2 + \left(\frac{u_V}{V}\right)^2}
$$

The cancellation of $c$ in the relative form is why a ratio's relative uncertainty depends only on the relative uncertainties of its inputs.

### 2. Type A standard uncertainty of a mean

For $n$ independent replicate observations $x_1, \dots, x_n$, the sample variance estimates the variance of a single observation, and the variance of the mean is smaller by a factor $n$:

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2,
\qquad
u_{\mathrm{A}}(\bar{x}) = \sqrt{\frac{s^2}{n}} = \frac{s}{\sqrt{n}}
$$

Thus ten weighings with $s = 0.100$ mg give $u_{\mathrm{A}} = 0.100/\sqrt{10} = 0.0316$ mg; taking one hundred weighings would reduce that component only to 0.0100 mg, while the Type B calibration component of 0.0400 mg would remain unchanged.

### 3. Rectangular Type B distribution

If a bound $\pm a$ is known but no preference is given to values inside it, the rectangular distribution has constant probability density $1/(2a)$ on $[-a, a]$ and zero outside. Its variance is the second moment

$$
\sigma^2 = \int_{-a}^{a} \frac{x^2}{2a}\,dx
= \frac{1}{2a}\left[\frac{x^3}{3}\right]_{-a}^{a}
= \frac{a^2}{3},
\qquad
u_{\mathrm{B}} = \frac{a}{\sqrt{3}}
$$

A triangular distribution on the same half-width has variance $a^2/6$ and standard uncertainty $a/\sqrt{6}$; the divisor depends on the assumed shape of the distribution, so record the assumption explicitly. A normal distribution quoted as an expanded uncertainty uses $u = U/k$, where $k$ is the stated coverage factor.

### 4. Expanded uncertainty and variance shares

The expanded uncertainty multiplies the combined standard uncertainty by a coverage factor $k$:

$$
U = k\,u_c
$$

For a normal distribution and a well-estimated combined standard uncertainty, $k = 1$, $2$ and $3$ correspond to coverage probabilities of about 68.3%, 95.4% and 99.7%; $k = 2$ is therefore described as roughly 95% coverage only under those assumptions, not as an exact guarantee for every distribution or small sample. The variance share of component $i$ is

$$
\text{share}_i = \frac{(c_i u_i)^2}{u_c^2} \times 100\%
$$

Summing the shares checks that every contribution is accounted for and identifies which input dominates the budget.

## Quantitative scaling and regime comparison

The conversion from a stated bound to a standard uncertainty depends on the distribution assumed:

| Stated information | Distribution | Standard uncertainty | Typical bench example |
| --- | --- | --- | --- |
| Half-width $\pm a$ | Rectangular | $a/\sqrt{3}$ | Manufacturer tolerance, temperature range, readability |
| Half-width $\pm a$ | Triangular | $a/\sqrt{6}$ | Sum of two similar bounded effects |
| Expanded uncertainty $U$ with stated $k$ | Normal | $U/k$ | Calibration certificate with $k = 2$ |
| Replicate mean of $n$ observations with $s$ | Normal (Type A) | $s/\sqrt{n}$ | Repeated weighings, deliveries or readings |
| Single observation with standard deviation $s$ | Normal (Type A) | $s$ | One weighing characterised by historical repeats |

Coverage factors for a normal model scale the interval width:

| Coverage factor $k$ | Interval | Approximate coverage |
| --- | --- | --- |
| 1 | $c \pm u_c$ | 68.3% |
| 2 | $c \pm 2u_c$ | 95.4% |
| 3 | $c \pm 3u_c$ | 99.7% |

Relative uncertainty also shows the regime where first-order propagation is comfortable. When the combined relative standard uncertainty is a few percent or less, second-order terms are usually negligible; above roughly 10–20%, the linearization can fail and a Monte Carlo or exact propagation is safer. Dominance matters more than total count: in the synthetic budget, six components collapse to one volume term carrying nearly all the variance.

## Model breakdown and bench confounders

- **Correlated inputs.** The quadrature rule assumes independent inputs. Repeating a mass and a volume measured on the same day with the same temperature drift, or using the same calibration standard for two inputs, creates covariance terms that must be added rather than ignored. Shared glassware or a shared dilution factor can also correlate numerator and denominator.
- **Non-linearity.** The first-order Taylor expansion drops second-order terms proportional to $(\delta x)^2$ and to curvature of $f$. For $c = m/V$, large relative errors in $V$ or an equation with a strong square or exponential term make the linear estimate incomplete.
- **Small degrees of freedom.** With few replicates, $s$ is itself uncertain and a coverage factor of 2 based on a normal approximation can understate the interval; a $t$ factor with effective degrees of freedom would be larger. A Type B-dominated budget is less affected, which is why the synthetic budget's 85% temperature term behaves more like a fixed bound than a noisy mean.
- **What is not an uncertainty component.** An uncorrected systematic bias (a mis-set zero, an uncalibrated stopcock, a wrong formula) shifts the result and is not made acceptable by quoting a small uncertainty. Correct known biases or report them separately as a limitation.
- **Resolution and rounding.** Readability and rounding can be included as small rectangular Type B components, but they are often negligible compared with tolerance or repeatability; do not omit them silently when they dominate, as with a coarse top-loading balance.
- **Coverage claims.** Multiplying by 2 does not create a 95% confidence interval from a skewed or dominant-rectangular budget, and an expanded uncertainty is not a tolerance or a pass/fail specification without an explicit decision rule.

## Common mistakes

- Calling a manufacturer tolerance or a certificate's expanded uncertainty a standard uncertainty without converting it.
- Treating Type A as random and Type B as systematic, then adding only one of them.
- Adding independent standard uncertainties linearly instead of in quadrature.
- Omitting the sensitivity coefficient and comparing input units directly with result units.
- Averaging more replicates to shrink a Type B component that does not depend on the number of readings.
- Reporting a value to six digits with an uncertainty rounded to one digit, or quoting a coverage factor without stating it.
- Claiming that $k = 2$ guarantees a 95% interval for every budget.
- Treating an uncorrected bias as part of the uncertainty instead of fixing or reporting it.

## Worked example

**Problem.** A 0.50000 g portion of solid is weighed as the mean of ten replicates and made up to 500.0 mL in a volumetric flask. Estimate the concentration and its expanded uncertainty with $k = 2$ from the synthetic budget above.

**Step 1: nominal result.** $c = m/V = 500.00\ \mathrm{mg}/500.0\ \mathrm{mL} = 1.000\ \mathrm{mg/mL} = 1.000\ \mathrm{g/L}$.

**Step 2: mass components.** Type A repeatability $u = 0.100/\sqrt{10} = 0.0316$ mg; Type B calibration $u = 0.080/2 = 0.0400$ mg; Type B resolution $u = 0.010/(2\sqrt{3}) = 0.00289$ mg. Combined: $u_m = 0.0511$ mg.

**Step 3: volume components.** Type B flask tolerance $u = 0.20/\sqrt{3} = 0.115$ mL; Type B temperature half-width $u = 0.525/\sqrt{3} = 0.303$ mL; Type A filling repeatability $u = 0.060/\sqrt{5} = 0.0268$ mL. Combined: $u_V = 0.325$ mL.

**Step 4: combine.** $u_c/c = \sqrt{(0.0511/500.00)^2 + (0.325/500.0)^2} = 0.000659$, so $u_c = 0.000659$ g/L. The variance shares are 2.4% for mass and 97.6% for volume.

**Step 5: expand and report.** $U = 2 \times 0.000659 = 0.00132$ g/L, rounded to 0.0013 g/L (two significant figures) or 0.001 g/L (one significant figure). Align the value to the same decimal place: **c = (1.000 ± 0.001) g/L, k = 2**, with the temperature-expansion term identified as the largest contributor.

## Limits of this lesson

The budget is synthetic and simplified: it assumes independent inputs, a normal model for the coverage factor, and first-order propagation. It does not treat covariance, effective degrees of freedom in detail, non-linear or Monte Carlo propagation, weighted calibration fits, or formal conformity and decision rules. It is a teaching calculation, not a calibration certificate or an accredited uncertainty statement; your laboratory's own procedures would define which components to include and how to round them.
