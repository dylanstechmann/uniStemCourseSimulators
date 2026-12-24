# Case Analysis: Model Discrimination & Kernel-Noise-Prior Identifiability

## Learning aims

Two competing Gaussian process surrogates with completely different physical interpretations—one asserting a rough response landscape with low measurement noise, the other asserting a smooth landscape with high measurement noise—can fit a sparse laboratory dataset equally well and emit the exact same predictive uncertainty at a single held-out validation distance. Yet those two models recommend radically different next experiments! This capstone case module formalizes **structural versus practical identifiability**, derives exact kernel-noise degeneracy curves in 1D GP regression, quantifies discrimination separation across competing probe distances, and designs minimal **orthogonal experimental probes** (specifically technical replicates versus far extrapolation queries) to break hyperparameter collinearity.

## Structural versus practical identifiability in GP surrogates

Suppose a scientist fits a zero-mean stationary RBF Gaussian process with known prior signal variance $\sigma_f^2 = 4.0\ \mathrm{units}^2$ to an observation at $x_1 = 0.0$, leaving two unknown hyperparameters $\boldsymbol{\theta} = (\ell, \sigma_n^2)$: correlation lengthscale $\ell > 0$ and observation noise variance $\sigma_n^2 > 0$. At any query distance $d = |x_* - x_1|$, the latent posterior variance is

$$\sigma^2(d;\, \ell, \sigma_n^2) = \sigma_f^2 - \frac{\sigma_f^4 \exp(-d^2 / \ell^2)}{\sigma_f^2 + \sigma_n^2},$$

and the predictive variance for a noisy new measurement at distance $d$ is $\sigma_y^2(d;\, \ell, \sigma_n^2) = \sigma^2(d;\, \ell, \sigma_n^2) + \sigma_n^2$.

Now consider evaluating predictive variance at a single validation distance $d_0 = 1.0$. Setting $\sigma^2(d_0; \ell, \sigma_n^2) = v_0$ defines an entire one-dimensional **degeneracy curve** in $(\ell, \sigma_n^2)$ space:

$$\sigma_n^2(\ell) = \frac{\sigma_f^4 \exp(-d_0^2 / \ell^2)}{\sigma_f^2 - v_0} - \sigma_f^2.$$

Increasing the lengthscale $\ell$ raises $\exp(-d_0^2/\ell^2)$, which can be compensated *exactly* at $d = d_0$ by increasing the observation noise $\sigma_n^2$! From scalar observations restricted to one distance $d_0$, the Jacobian $\mathbf{J} = \left[\partial \sigma^2/\partial \ell,\ \partial \sigma^2/\partial \sigma_n^2\right]$ has rank $1 < 2$: the two parameters are **structurally non-identifiable** at $d_0$ alone.

Even when multiple distances exist (making the model structurally identifiable in the zero-noise limit), finite-sample variance estimation introduces **practical non-identifiability**: if the difference $\Delta \sigma^2(d_1) = |\sigma_{\mathrm{G1}}^2(d_1) - \sigma_{\mathrm{G2}}^2(d_1)|$ at a second probe distance $d_1$ is smaller than the sampling standard error of empirical variance estimates, real finite data still cannot discriminate the two hypotheses!

## Derivation: exact Model G1 vs. Model G2 discrimination and orthogonal probe design

Construct two concrete competing GP hypotheses tuned to match latent posterior variance at $d_0 = 1.0$ with shared prior signal variance $\sigma_f^2 = 4.00\ \mathrm{units}^2$:
- **Model G1 (rough signal, low instrument noise):** $\ell_1 = 1.00$, $\sigma_{n,1}^2 = 0.250\ \mathrm{units}^2$.
- **Model G2 (smooth signal, high instrument noise):** $\ell_2 = 1.25$, $\sigma_{n,2}^2 = 2.092\ \mathrm{units}^2$.

Verify exact matching at the single calibration distance $d_0 = 1.0$. Because the covariance is $k(d) = \sigma_f^2 \exp(-d^2 / (2\ell^2))$, its square is $k(d)^2 = \sigma_f^4 \exp(-d^2 / \ell^2)$. Evaluating at $d_0 = 1.0$ with $\exp(-1.0) = 0.367879$ and $\exp(-1.0 / 1.25^2) = \exp(-0.64) = 0.527292$:

$$\begin{aligned}
\sigma_{\mathrm{G1}}^2(1.0) &= 4.00 - \frac{16.0(0.367879)}{4.00 + 0.250} = 4.00 - 1.38496 = 2.6150\ \mathrm{units}^2, \\
\sigma_{\mathrm{G2}}^2(1.0) &= 4.00 - \frac{16.0(0.527292)}{4.00 + 2.092} = 4.00 - 1.38488 = 2.6151\ \mathrm{units}^2.
\end{aligned}$$

At $d_0 = 1.0$, Models G1 and G2 agree to four significant figures ($\sigma_{\mathrm{G1}}(1.0) = \sigma_{\mathrm{G2}}(1.0) = 1.6171$ units)! Now test **two orthogonal probe locations**:

1. **Probe A — Technical replicate at $d = 0.0$ (measuring the same input condition again):**
   At $d = 0$, $\exp(-0^2/\ell^2) = 1$ independently of $\ell$! Thus $\partial \sigma^2(0)/\partial \ell = 0$, making a technical replicate completely **orthogonal** to lengthscale and pinning down $\sigma_n^2$ directly!

$$\begin{aligned}
\sigma_{\mathrm{G1}}^2(0.0) &= 4.00 - \frac{16.0}{4.250} = 4.00 - 3.76471 = 0.2353\ \mathrm{units}^2 \quad (\sigma_{y,\mathrm{G1}}^2(0) = 0.2353 + 0.250 = 0.4853), \\
\sigma_{\mathrm{G2}}^2(0.0) &= 4.00 - \frac{16.0}{6.092} = 4.00 - 2.62640 = 1.3736\ \mathrm{units}^2 \quad (\sigma_{y,\mathrm{G2}}^2(0) = 1.3736 + 2.092 = 3.4656).
\end{aligned}$$

   The latent variance separation at $d = 0.0$ is $\Delta \sigma^2(0.0) = 1.3736 - 0.2353 = 1.1383\ \mathrm{units}^2$, and the directly observable replicate variance ratio is $3.4656 / 0.4853 = 7.14\times$!

2. **Probe B — Far extrapolation at $d = 1.5$:**

$$\begin{aligned}
\sigma_{\mathrm{G1}}^2(1.5) &= 4.00 - \frac{16.0\,e^{-2.25}}{4.250} = 4.00 - 0.39679 = 3.6032\ \mathrm{units}^2, \\
\sigma_{\mathrm{G2}}^2(1.5) &= 4.00 - \frac{16.0\,e^{-2.25/1.5625}}{6.092} = 4.00 - \frac{16.0\,e^{-1.44}}{6.092} = 4.00 - 0.62230 = 3.3777\ \mathrm{units}^2.
\end{aligned}$$

   Notice the sign reversal: beyond $d_0 = 1.0$, the shorter-lengthscale model G1 loses correlation faster and rises *above* G2 ($\Delta \sigma^2(1.5) = -0.2255\ \mathrm{units}^2$), yet the magnitude of separation at $d = 1.5$ ($0.2255$) is **five times smaller** than at the technical replicate probe $d = 0.0$ ($1.1383$)!

## Fully worked example: case decision matrix and discrimination power

Summarize the two models across candidate probes assuming an empirical variance-estimation standard error of $u_v = 0.25\ \mathrm{units}^2$ for latent variance differences:

| Probe location | Model G1 $\sigma^2$ | Model G2 $\sigma^2$ | Separation $|\Delta \sigma^2|$ | Signal-to-noise $|\Delta \sigma^2| / u_v$ | Identifiability verdict |
|---|---|---|---|---|---|
| $d = 0.0$ (technical replicate) | $0.2353$ | $1.3736$ | $1.1383$ | $4.55\,\sigma$ | Strong discrimination; pins down $\sigma_n^2$ orthogonally |
| $d = 0.5$ (near interpolation) | $1.0680$ | $1.7619$ | $0.6939$ | $2.78\,\sigma$ | Moderate discrimination; still mixes $\ell$ and $\sigma_n^2$ |
| $d = 1.0$ (calibration distance) | $2.6150$ | $2.6151$ | $0.0001$ | $0.00\,\sigma$ | Completely degenerate; zero discrimination |
| $d = 1.5$ (extrapolation) | $3.6032$ | $3.3777$ | $0.2255$ | $0.90\,\sigma$ | Below $1\,\sigma$; practically unidentifiable alone |

This matrix answers the autonomous-science design question crisply: repeating additional single-distance validations at $d = 1.0$ narrows random estimation noise around $2.615$ but **never** separates Model G1 from Model G2. Running a **pair of orthogonal probes**—a technical replicate at $d = 0.0$ (directly measuring $\sigma_n^2$) plus an intermediate distance $d = 0.5$ or $1.0$ (constraining $\ell$ once $\sigma_n^2$ is fixed)—restores full Jacobian rank!

What conclusions survive even *before* running the replicate probe? Both G1 and G2 agree that posterior latent variance at $d = 1.0$ is $\approx 2.615\ \mathrm{units}^2$ (std $1.617$ units) and that uncertainty approaches the prior ceiling $4.0\ \mathrm{units}^2$ by $d \ge 2.0$. By contrast, claims about how tightly a new assay pins down the local optimum at $d = 0.0$—and whether Expected Improvement justifies stopping or continuing near $d \approx 0.2$—are **not identifiable** until $\sigma_n^2$ is independently measured.

## Regimes and model breakdown

Model discrimination between G1 and G2 is not model validation: *both* G1 and G2 assume a stationary RBF kernel and constant homoscedastic Gaussian noise, so both could still be misspecified if the underlying assay contains sharp activity cliffs, skewed fluorescence noise, or plate-lot drift. A disciplined scientific case report therefore states (1) the exact family of parameter pairs consistent with existing data, (2) the smallest orthogonal probe set needed to break degeneracies above measurement uncertainty, (3) which bounds survive ambiguity, and (4) explicit non-operational boundaries. All models, CSVs, and case matrices in this course are synthetic-original and formative only, providing neither physical-actuator authorization nor clinical decision support.
