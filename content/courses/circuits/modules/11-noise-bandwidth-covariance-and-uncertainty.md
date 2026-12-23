# Noise bandwidth, covariance and uncertainty

## Learning objectives

1. Convert a supplied amplitude noise density into RMS noise using a stated bandwidth model.
2. Propagate selected correlated or independent contributions without confusing variance and amplitude.
3. Evaluate calibration uncertainty, repeatability and unsupported confidence claims.

## Density is not total noise

An amplitude spectral density $e_n$ (in $\mathrm{V}/\sqrt{\mathrm{Hz}}$) is not already an RMS voltage. Under a declared one-sided power spectral density $S_v(f) = e_n^2(f)$ (in $\mathrm{V}^2/\mathrm{Hz}$), the output noise variance through a linear transfer function $H(j2\pi f)$ integrates the squared density weighted by the squared transfer magnitude:

$$
\sigma_{\mathrm{out}}^2 = \int_0^\infty e_n^2(f)\,|H(j2\pi f)|^2\,df, \qquad
\mathrm{ENBW} = \frac{1}{|H_0|^2}\int_0^\infty |H(j2\pi f)|^2\,df.
$$

The square and the frequency convention matter: adding amplitude densities as though they were variances changes the result.

Stipulate a synthetic white input amplitude density $e_n = 6\,\mathrm{nV}/\sqrt{\mathrm{Hz}}$ and a unity-DC-gain ($|H_0| = 1$) first-order low-pass filter with cutoff $f_c = 100\,\mathrm{Hz}$, whose squared magnitude is $|H(j2\pi f)|^2 = 1/[1 + (f/f_c)^2]$. Evaluating the equivalent noise bandwidth ($\mathrm{ENBW}$) via the substitution $u = f/f_c$ ($df = f_c\,du$) yields

$$
\begin{aligned}
\mathrm{ENBW} &= \int_0^\infty \frac{df}{1 + (f/f_c)^2} = f_c \int_0^\infty \frac{du}{1 + u^2} = f_c \Bigl[\arctan u\Bigr]_0^\infty = \frac{\pi}{2}\,f_c, \\
\mathrm{ENBW} &= \frac{\pi}{2}\,(100\,\mathrm{Hz}) \approx 157.079633\,\mathrm{Hz}.
\end{aligned}
$$

The $\mathrm{ENBW}$ exceeds the $-3\,\mathrm{dB}$ cutoff $f_c$ by a factor $\pi/2 \approx 1.571$ because the gradual first-order roll-off passes noise above $f_c$ rather than cutting off abruptly.

Integrating the white input noise over this bandwidth and scaling by a stated constant gain $G = 20$ over the modeled band gives the input-referred and output-referred RMS voltages:

$$
\begin{aligned}
v_{n,\mathrm{in,rms}} &= e_n\sqrt{\mathrm{ENBW}} = \left(6\,\frac{\mathrm{nV}}{\sqrt{\mathrm{Hz}}}\right)\sqrt{157.079633\,\mathrm{Hz}} \approx 75.198848\,\mathrm{nV}, \\
v_{n,\mathrm{out,rms}} &= |G|\,v_{n,\mathrm{in,rms}} = 20 \times 75.198848\,\mathrm{nV} \approx 1503.977\,\mathrm{nV} = 1.503977\,\mu\mathrm{V}.
\end{aligned}
$$

These values are independent constructed parameters, not measured specifications for an actual amplifier or tissue signal. A frequency-dependent gain $G(j2\pi f)$ would need to remain inside the variance integral rather than pulling outside as a constant factor.

The mathematical one-pole formula integrates a tail to infinity. Real spectra, additional poles and bandwidth limits require their own characterization. A low-frequency excess-noise ($1/f$) component cannot be described by the white-density constant merely because one datasheet number is available. Likewise, a density quoted at one frequency does not establish that density everywhere.

## Variances add conditionally

For two zero-mean noise or error contributions $X$ and $Y$ with standard deviations $\sigma_X$, $\sigma_Y$ and correlation coefficient $\rho = \mathrm{cov}(X, Y)/(\sigma_X \sigma_Y) \in [-1, 1]$, the variances of their sum and difference satisfy

$$
\sigma_{X \pm Y}^2 = \sigma_X^2 + \sigma_Y^2 \pm 2\rho\,\sigma_X\sigma_Y, \qquad
\sigma_{X \pm Y} = \sqrt{\sigma_X^2 + \sigma_Y^2 \pm 2\rho\,\sigma_X\sigma_Y}.
$$

For $\sigma_X = 3\,\mu\mathrm{V}$ and $\sigma_Y = 4\,\mu\mathrm{V}$, comparing independence ($\rho = 0$) against positive correlation ($\rho = 0.50$) demonstrates how covariance alters both sum and difference channels:

$$
\begin{aligned}
\text{Independent } (\rho = 0): &\qquad \sigma_{X+Y} = \sqrt{3^2 + 4^2} = \sqrt{25} = 5\,\mu\mathrm{V} \quad (< 3 + 4 = 7\,\mu\mathrm{V}), \\
\text{Correlated sum } (\rho = 0.50): &\qquad \sigma_{X+Y}^2 = 9 + 16 + 2(0.50)(3)(4) = 37\,\mu\mathrm{V}^2 \implies \sigma_{X+Y} = \sqrt{37} \approx 6.082763\,\mu\mathrm{V}, \\
\text{Correlated diff. } (\rho = 0.50): &\qquad \sigma_{X-Y}^2 = 9 + 16 - 2(0.50)(3)(4) = 13\,\mu\mathrm{V}^2 \implies \sigma_{X-Y} = \sqrt{13} \approx 3.605551\,\mu\mathrm{V}.
\end{aligned}
$$

Directly adding $3 + 4 = 7\,\mu\mathrm{V}$ corresponds to $\rho = +1$ (a conservative worst-case amplitude bound rather than the independent RMS result). Shared disturbances can therefore reinforce or cancel depending on how channels are combined.

Correlations are not established merely because two numbers were recorded simultaneously. Nor are independently labeled replicates necessarily independent physical preparations. The new lab's balanced variants deliberately reproduce a construction; their count does not justify estimating a real noise law. An uncertainty model needs a defensible account of shared sources and how observations were generated.

## A calibration is a measurement equation

Suppose a separate affine sensor relation is $V = g x + b$, so inversion recovers $x = (V - b)/g$. With $V = 2.10\,\mathrm{V}$, $b = 0.10\,\mathrm{V}$ and $g = 0.50\,\mathrm{V/unit}$, the inferred measurand is $x = (2.10 - 0.10)/0.50 = 4.00\,\mathrm{units}$. Small uncertainties propagate through the partial-derivative sensitivity coefficients evaluated at this operating point:

$$
\begin{aligned}
\frac{\partial x}{\partial V} &= \frac{1}{g} = \frac{1}{0.50} = 2.0\,\mathrm{unit/V}, \\
\frac{\partial x}{\partial b} &= -\frac{1}{g} = -\frac{1}{0.50} = -2.0\,\mathrm{unit/V}, \\
\frac{\partial x}{\partial g} &= -\frac{V - b}{g^2} = -\frac{2.00}{(0.50)^2} = -8.0\,\mathrm{unit/(V/unit)}.
\end{aligned}
$$

Stipulate independent standard uncertainties $u_V = 0.020\,\mathrm{V}$, $u_b = 0.010\,\mathrm{V}$ and $u_g = 0.005\,\mathrm{V/unit}$. The three component contributions and their quadrature sum are

$$
\begin{aligned}
\left|\frac{\partial x}{\partial V}\right| u_V &= 0.040, \qquad
\left|\frac{\partial x}{\partial b}\right| u_b = 0.020, \qquad
\left|\frac{\partial x}{\partial g}\right| u_g = 0.040, \\
u_x &= \sqrt{(0.040)^2 + (0.020)^2 + (0.040)^2} = \sqrt{0.0016 + 0.0004 + 0.0016} = \sqrt{0.0036} = 0.060\,\mathrm{units}.
\end{aligned}
$$

This first-order result includes uncertainty in the calibration parameters rather than treating a fitted slope and intercept as exact by default.

The [NIST combined-standard-uncertainty guidance](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty) is a link-only reference for measurement-equation sensitivity and covariance concepts. The parameters and arithmetic here are original teaching constructions. No NIST table, example or prose was imported, and an illustrative calculation is not a calibrated real instrument.

If fitted gain $g$ and offset $b$ are correlated, the general matrix form $u_x^2 = \mathbf{J}^\top \boldsymbol{\Sigma}\,\mathbf{J}$ adds the covariance cross-term:

$$
u_x^2 = \left(\frac{u_V}{g}\right)^2 + \left(\frac{u_b}{g}\right)^2 + \left(\frac{(V - b)\,u_g}{g^2}\right)^2 + 2\,\frac{V - b}{g^3}\,u(b, g).
$$

Ignoring covariance can understate or overstate uncertainty. Close to zero gain ($g \to 0$), inversion becomes ill-conditioned and the small-error approximation may fail. A nonlinear, clipped or strongly uncertain relation can need a more complete treatment than this local linearization.

## Resolution, uncertainty and bias

Resolution describes a reporting increment; repeatability describes dispersion under specified repeated conditions; standard uncertainty describes an assigned uncertainty in a result under its model. A known bias correction changes the estimate, while uncertainty in that correction remains in the uncertainty budget. These quantities can coexist and should not be collapsed into one number of displayed digits.

Averaging $N$ independent repeats reduces only the uncorrelated random contribution, leaving shared calibration or offset uncertainty intact:

$$
u_{\bar{x}}^2 = \frac{\sigma_{\mathrm{rand}}^2}{N} + u_{\mathrm{shared}}^2 \xrightarrow{N \to \infty} u_{\mathrm{shared}}^2.
$$

A stable common offset does not average away when all observations share it. Reporting the standard error of constructed variants as total instrument accuracy would omit the measurement equation and shared sources.

Standard uncertainty is not automatically a hard worst-case bound or a $95\%$ interval. Coverage statements require a distributional model or appropriate coverage method and the relevant degrees of freedom or assumptions. The synthetic examples supply standard uncertainties for algebraic practice, without a real coverage claim. A small propagated number also does not prove the model omitted no important effect.

## Worked example

Integrate the squared first-order response for $\mathrm{ENBW} = \pi f_c/2 \approx 157.079633\,\mathrm{Hz}$, then multiply its square root by $e_n = 6\,\mathrm{nV}/\sqrt{\mathrm{Hz}}$ to obtain $75.198848\,\mathrm{nV}$. Apply the declared constant gain $20$ to RMS (or $20^2 = 400$ to variance) to get $1.503977\,\mu\mathrm{V}$. Combine $3$ and $4\,\mu\mathrm{V}$ first under independence ($5\,\mu\mathrm{V}$) and then under $\rho = 0.50$ ($\sqrt{37} \approx 6.082763\,\mu\mathrm{V}$) to expose the covariance term. For the separate affine inversion, compute all three sensitivities ($2, -2, -8$) and recover $u_x = 0.060$ $x$ units.

## Common mistakes

Do not treat cutoff $f_c$ as an abrupt brick-wall bandwidth, add independent RMS contributions linearly or infer independence from labels. Do not ignore gain/offset uncertainty, turn standard uncertainty into a guaranteed bound or assume displayed resolution demonstrates accuracy. State spectral, covariance and measurement-equation assumptions.

## Limits of this lesson

Every density, bandwidth, gain and uncertainty is synthetic. Selected white-noise and local-linear models do not certify a real instrument's precision or coverage. No hardware procedure is supplied. Original instruction has substantial AI assistance. Qualified review, accessibility review and workload measurement remain absent; the course stays partial, unreviewed and formative-only.
