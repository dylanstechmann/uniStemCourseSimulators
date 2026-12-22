# Least squares, rank and scaled coordinates

**Status:** original formative instruction with substantial AI assistance. All observations and coefficients below are synthetic. A solver returning numbers is not enough evidence that the data identify a meaningful model. Prerequisites are functions, array axes and floating-point cancellation.

## Learning objectives

1. Fit and check a small affine model using centered coordinates and residuals.
2. Diagnose rank loss and distinguish predictions from separately identifiable coefficients.
3. Compare stable numerical calculation with statistical validation and measurement uncertainty.

## Define the residual and the loss

For $y_i \approx a + b x_i$, let the residual be $r_i = y_i - (a + b x_i)$. Ordinary least squares chooses $(a, b)$ to minimize the sum of squared residuals $\mathrm{SSE} = \|\mathbf{r}\|_2^2 = \sum_{i=1}^n r_i^2$. It assumes the declared loss is appropriate; it does not infer why errors occurred. Large residuals receive disproportionately large weight. A single corrupted row can influence both coefficients, which connects fitting back to parsing and input contracts.

For a full-rank affine model, center the predictor via $z_i = x_i - \bar{x}$ so that the constant column $\mathbf{1}$ and centered column $\mathbf{z}$ are orthogonal ($\mathbf{1}^\top \mathbf{z} = \sum_{i=1}^n z_i = 0$). The centered model $y_i \approx a_c + b z_i$ decouples the two parameters cleanly:

$$
\hat{a}_c = \bar{y}, \qquad \hat{b} = \frac{\sum_{i=1}^{n} z_i (y_i - \bar{y})}{\sum_{i=1}^{n} z_i^2}, \qquad \hat{a} = \bar{y} - \hat{b}\,\bar{x}.
$$

Transforming back gives $\hat{a} = \bar{y} - \hat{b}\,\bar{x}$. Centering separates the offset and slope columns and reduces avoidable cancellation when $x_i$ values share a large common baseline.

The centered design matrix $\mathbf{X} \in \mathbb{R}^{n \times 2}$ has rows $[1, z_i]$. Matrix multiplication $\hat{\mathbf{y}} = \mathbf{X}\hat{\boldsymbol{\beta}}$ with $\hat{\boldsymbol{\beta}} = [\hat{a}_c, \hat{b}]^\top$ produces one prediction per observation, and the optimal residual satisfies the geometric orthogonality condition $\mathbf{X}^\top \mathbf{r} = \mathbf{0}$. Shape checks do not establish rank, and rank does not establish that an affine relationship is appropriate. Those are different checks with different evidence.

## Exact fitting is not always parameter identification

If all $x_i$ values equal $2$, the uncentered design columns $[\mathbf{1}, \mathbf{x}]$ are linearly dependent ($\operatorname{rank}(\mathbf{X}) = 1 < 2$). The observations constrain only the linear combination $a + 2b$, and cannot separately determine $a$ and $b$. A rank-revealing solver returns the unique minimum-norm coefficient vector $\hat{\boldsymbol{\beta}}^+ = \arg\min\{\|\boldsymbol{\beta}\|_2 : \mathbf{X}\boldsymbol{\beta} = \hat{\mathbf{y}}\}$, which is a numerical convention among infinitely many solutions. That pair is not an experimental identification of both parameters.

For repeated $y = 5$ at $x = 2$, $[a, b] = [1, 2]$ and $[5, 0]$ make identical in-sample predictions ($1 + 2(2) = 5 = 5 + 0(2)$). Their different slopes imply different extrapolations ($1 + 2(3) = 7 \ne 5$ at $x = 3$). A zero residual therefore coexists with unidentified extrapolation behavior. Collecting many more observations at the same $x$ improves information about the combined level under a suitable noise model, but does not create the missing independent direction.

Near rank loss is a conditioning problem. Very closely spaced $x_i$ values yield a tiny denominator $\sum z_i^2$ for slope estimation. Small changes in observations can then cause large coefficient changes. Rescaling a variable can improve numerical representation and make coefficients easier to interpret, but it does not create new experimental variation. Condition and identifiability should be discussed together without treating them as identical.

## Avoid squaring conditioning unnecessarily

The **normal equations** form the Gram matrix $\mathbf{X}^\top \mathbf{X}$ and solve $\mathbf{X}^\top \mathbf{X}\boldsymbol{\beta} = \mathbf{X}^\top \mathbf{y}$. If $\mathbf{X} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^\top$ is the thin singular value decomposition with singular values $\sigma_1 \ge \dots \ge \sigma_p > 0$, then $\mathbf{X}^\top \mathbf{X} = \mathbf{V}\boldsymbol{\Sigma}^2 \mathbf{V}^\top$ has singular values $\sigma_k^2$, so forming the normal equations **squares the spectral condition number**:

$$
\kappa_2(\mathbf{X}) = \frac{\sigma_1}{\sigma_p}, \qquad \kappa_2(\mathbf{X}^\top \mathbf{X}) = \frac{\sigma_1^2}{\sigma_p^2} = \bigl[\kappa_2(\mathbf{X})\bigr]^2.
$$

If $\kappa_2(\mathbf{X}) \approx 10^8$, then $\kappa_2(\mathbf{X}^\top \mathbf{X}) \approx 10^{16} \approx \varepsilon_{\text{mach}}^{-1}$, wiping out all double-precision digits when forming $\mathbf{X}^\top \mathbf{X}$. Factorizing $\mathbf{X}$ directly via thin QR ($\mathbf{X} = \mathbf{Q}\mathbf{R}$ with orthonormal columns $\mathbf{Q}^\top \mathbf{Q} = \mathbf{I}$) or SVD avoids squaring $\kappa_2(\mathbf{X})$ and exposes rank deficiency through small singular values:

$$
\text{QR: } \mathbf{R}\hat{\boldsymbol{\beta}} = \mathbf{Q}^\top \mathbf{y}, \qquad \text{SVD: } \hat{\boldsymbol{\beta}}^+ = \mathbf{V}\boldsymbol{\Sigma}^+ \mathbf{U}^\top \mathbf{y} = \sum_{\sigma_k > \tau} \frac{\mathbf{u}_k^\top \mathbf{y}}{\sigma_k}\,\mathbf{v}_k.
$$

An explicit matrix inverse is also unnecessary for solving a linear system.

A library call is useful when its outputs are interpreted. The following original example uses synthetic centered observations. It specifies the rank threshold argument explicitly, then recomputes residuals rather than assuming the returned residual array is always populated.

```python
import numpy as np

z = np.array([-1., 0., 1.])
y = np.array([2., 3., 5.])
design = np.column_stack((np.ones(z.size), z))
coef, _, rank, singular_values = np.linalg.lstsq(design, y, rcond=None)
residual = y - design @ coef
sse = residual @ residual
```

An empty residual array from a least-squares routine can describe rank or matrix-shape conditions; it does not necessarily mean zero residual error. Recomputing predictions and the intended loss makes that distinction explicit. Singular values and rank also depend on scale and the chosen numerical cutoff $\tau$, which belong in the analysis record.

## Worked example

For $\mathbf{z} = [-1, 0, 1]^\top$ and $\mathbf{y} = [2, 3, 5]^\top$, the mean response is $\hat{a}_c = \bar{y} = \frac{10}{3}$ and the slope is $\hat{b} = \frac{(-1)(2) + 0(3) + 1(5)}{1 + 0 + 1} = \frac{3}{2} = 1.5$. Predictions are $\hat{\mathbf{y}} = \left[\frac{11}{6}, \frac{10}{3}, \frac{29}{6}\right]^\top$, with residuals $\mathbf{r} = \left[\frac{1}{6}, -\frac{1}{3}, \frac{1}{6}\right]^\top$. Their sum is $\mathbf{1}^\top \mathbf{r} = 0$, and their inner product with $\mathbf{z}$ is $\mathbf{z}^\top \mathbf{r} = 0$. These orthogonality checks follow from $\mathbf{X}^\top \mathbf{r} = \mathbf{0}$ and provide a separate way to assess the fit. The sum of squared residuals is $\mathrm{SSE} = \frac{1}{36} + \frac{4}{36} + \frac{1}{36} = \frac{1}{6}$.

There are $n = 3$ observations and $p = 2$ fitted coefficients, leaving $n - p = 1$ residual degree of freedom. The residual standard error is

$$
\mathrm{RSE} = \sqrt{\frac{\mathrm{SSE}}{n - p}} = \sqrt{\frac{1/6}{3 - 2}} = \sqrt{\frac{1}{6}} \approx 0.408248.
$$

That quantity requires an appropriate error model to support inference. It is neither a held-out prediction score nor an automatic confidence interval. A line with two observations ($n = p = 2$) has zero residual degrees of freedom for this estimate even if it fits exactly.

Now label $\mathbf{x} = [100{,}000{,}001,\; 100{,}000{,}002,\; 100{,}000{,}003]^\top$ and $\mathbf{z} = \mathbf{x} - 100{,}000{,}002$. The centered fit still has slope $\hat{b} = 1.5$ and centered intercept $\hat{a}_c = 10/3$. The uncentered intercept is $\hat{a} = \frac{10}{3} - 1.5(100{,}000{,}002) \approx -149{,}999{,}999.666667$. Its huge magnitude reflects the remote origin, not a large local measured response. Reporting the centered equation makes the observed-domain meaning clearer.

The preserved floating-point lesson estimates spacing near $10^8$ using $|x|\,\varepsilon_{\text{mach}}$. That is a scale estimate, not the exact adjacent-float spacing. In binary64, $10^8$ lies in the binade $[2^{26}, 2^{27})$ (since $2^{26} = 67{,}108{,}864 \le 10^8 < 134{,}217{,}728 = 2^{27}$), so the exact spacing is

$$
\operatorname{ulp}(10^8) = 2^{26 - 52} = 2^{-26} \approx 1.490116 \times 10^{-8}.
$$

The existing approximate question and key are preserved. Distinguishing the exact binade value prevents treating the approximation as a library result.

## Common mistakes

Interpreting a minimum-norm pair as uniquely measured coefficients, calling an empty residual array a perfect fit, and extrapolating a local centered model without checking its domain all mislead. Computing tiny variation as the difference of two huge second moments invites cancellation. A stable algorithm fixes numerical loss; it cannot establish a biological mechanism or eliminate sampling bias.

## Limits of this lesson

The lesson covers small affine least-squares problems. Robust losses, correlated errors, regularization and nonlinear model uncertainty need further work. Formative items assess coefficients and selected decisions without running learner code. The [NumPy least-squares reference](https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html) is link-only; its examples are not imported. The original code and numerical construction are CC BY 4.0, with no qualified review.
