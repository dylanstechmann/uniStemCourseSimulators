# Case Analysis: Model Discrimination & Parameter Identifiability in Quantitative Microscopy

## Learning aims

In quantitative microscopy and spectroscopy, achieving a clean curve fit to a single observation rarely proves that the underlying physical parameters are uniquely known. Multiple distinct optical explanations—reduced effective numerical aperture versus spherical aberration, elevated fluorophore concentration versus stronger excitation irradiance, or faint true emission versus spectral bleed-through—often reproduce the exact same scalar measurement to within experimental noise. This capstone case lesson applies Jacobian sensitivity analysis to separate **structural identifiability** from **practical identifiability**, computes quantitative model-discrimination margins, and designs minimal **orthogonal probes** to break parameter degeneracies.

## Setting up an optical model-discrimination problem

Consider two competing physical models explaining why a synthetic $40\times$ ($\mathrm{NA}_{\mathrm{nom}} = 0.65$) fluorescence microscope imaging a sub-diffraction bead at $\lambda = 520\text{ nm}$ measures a broadened lateral PSF width $\mathrm{FWHM}_{\mathrm{meas}} = 480\text{ nm}$ instead of the ideal diffraction-limited $\mathrm{FWHM}_0 = 0.514 \times 520 / 0.65 = 411.2\text{ nm}$:

- **Model M1 (Underfilled pupil / reduced effective NA):** The objective back aperture is underfilled or stopped down so the effective numerical aperture is $\mathrm{NA}_{\mathrm{eff}} = 0.514 \times 520 / 480 = 0.5568$, with zero wavefront aberration ($W_{\mathrm{rms}} = 0$).
- **Model M2 (Full nominal NA with coverslip spherical aberration):** The full pupil $\mathrm{NA} = 0.65$ is illuminated, but coverslip-thickness mismatch adds RMS spherical wavefront error $W_{\mathrm{rms}} > 0$ that broadens the focal spot to $480\text{ nm}$ at best focus while also depressing the Strehl ratio (peak intensity) and creating asymmetric axial diffraction rings above versus below focus.

At the single focal plane ($z = 0$) and single wavelength ($\lambda = 520\text{ nm}$), **both models predict the exact same lateral FWHM ($480\text{ nm}$)**. Repeating $100$ lateral measurements at $z = 0$ reduces random uncertainty on the $480\text{ nm}$ mean without moving one millimeter closer to distinguishing Model M1 from Model M2!

## Derivation: Sensitivity matrices, rank deficiency, and practical identifiability

Collect the unknown physical parameters into a vector $\boldsymbol{\theta} = (\theta_1, \ldots, \theta_p)^T$ and the measurable observables into $\mathbf{y}(\boldsymbol{\theta}) = (y_1, \ldots, y_m)^T$. Expanding small fractional perturbations yields the dimensionless **log-sensitivity (Jacobian) matrix**:

$$J_{ij} = \frac{\partial \ln y_i}{\partial \ln \theta_j} = \frac{\theta_j}{y_i}\frac{\partial y_i}{\partial \theta_j}.$$

- **Structural unidentifiability (rank deficiency):** If $\mathrm{rank}(\mathbf{J}) < p$, at least one nonzero vector $\mathbf{v}$ lies in the null space ($\mathbf{J}\mathbf{v} = \mathbf{0}$), meaning simultaneous parameter shifts along $\mathbf{v}$ leave **every** observable invariant even with zero measurement noise.
- **Example 1 — Multiplicative fluorescence chain:** For a single detected fluorescence signal $S = c_{\mathrm{fluor}}\,I_{\mathrm{ex}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}$ as a function of $\boldsymbol{\theta} = (c_{\mathrm{fluor}}, I_{\mathrm{ex}}, T_{\mathrm{filt}}, \eta_{\mathrm{QE}})^T$, the single row of $\mathbf{J}$ is
  $$\mathbf{J} = \begin{pmatrix} 1 & 1 & 1 & 1 \end{pmatrix}.$$
  Because $\mathrm{rank}(\mathbf{J}) = 1 < 4$, there is a three-dimensional null space: doubling fluorophore concentration while halving quantum efficiency leaves $S$ identically unchanged.
- **Example 2 — PSF broadening with aberration vs. effective NA:** Consider two wavelengths $\lambda_1 = 480\text{ nm}$ and $\lambda_2 = 640\text{ nm}$ where a simplified synthetic teaching model represents lateral FWHM as quadrature combination of diffraction width and wavelength-independent geometric/spherical blur $\sigma_s$:
  $$\mathrm{FWHM}(\lambda) = \sqrt{\left(\frac{0.514\,\lambda}{\mathrm{NA}_{\mathrm{eff}}}\right)^2 + w_{\mathrm{aberr}}^2}.$$
  Model M1 has $\mathrm{NA}_{\mathrm{eff}} = 0.5568$, $w_{\mathrm{aberr}} = 0\text{ nm}$, so FWHM scales **strictly linearly** with $\lambda$:
  $$\mathrm{FWHM}_{M1}(\lambda) = \frac{0.514\,\lambda}{0.5568} = 0.9231\,\lambda.$$
  Model M2 has $\mathrm{NA}_{\mathrm{eff}} = 0.6500$ and aberration blur tuned to match $480.0\text{ nm}$ at $\lambda_0 = 520\text{ nm}$:
  $$w_{\mathrm{aberr}} = \sqrt{480.0^2 - 411.2^2} = \sqrt{230400 - 169085} = 247.62\text{ nm}.$$
  Now evaluate both models at a **second probe wavelength** $\lambda_2 = 640\text{ nm}$:
  $$\mathrm{FWHM}_{M1}(640) = 0.9231 \times 640 = 590.8\text{ nm},$$
  $$\mathrm{FWHM}_{M2}(640) = \sqrt{\left(\frac{0.514 \times 640}{0.6500}\right)^2 + 247.62^2} = \sqrt{506.09^2 + 247.62^2} = 563.4\text{ nm}.$$
  The two models diverge by $\Delta\mathrm{FWHM} = 590.8 - 563.4 = 27.4\text{ nm}$ ($4.64\%$ of M1)!
- **Practical identifiability (separation vs. uncertainty):** Even though the two-wavelength Jacobian now has full rank $2$, the models are **practically distinguishable** only if the predicted separation $\Delta y$ significantly exceeds the combined measurement standard uncertainty $\sigma_{\Delta y} = \sqrt{\sigma_{y,1}^2 + \sigma_{y,2}^2}$ (for example, $z_{\mathrm{disc}} = |\Delta y| / \sigma_{\Delta y} \ge 3$). If bead-size variation and noise impose $\sigma_{\Delta y} = 18\text{ nm}$, then $z_{\mathrm{disc}} = 27.4 / 18 = 1.52$—the two-wavelength probe alone is *structurally* identifiable yet *practically* inconclusive!

## Designing orthogonal optical probes

To break degeneracy cleanly and maximize $z_{\mathrm{disc}}$, design probes whose sensitivity rows point in nearly orthogonal directions:
1. **Axial $z$-stack bead profile (separating NA from spherical aberration):** Spherical aberration produces strong axial asymmetry (flare rings on one side of focus, sharp drop on the other) and shifts axial width far differently from the symmetric $d_z = 2n\lambda/\mathrm{NA}^2$ profile of a clean underfilled pupil.
2. **Photon-transfer variance-vs-mean sweep (separating camera gain/QE from optical flux):** Measuring pixel variance $\sigma_{\mathrm{ADU}}^2 = (1/g)\mu_{\mathrm{ADU}} + \sigma_{r,\mathrm{ADU}}^2$ across exposure times isolates camera conversion gain $g$ and read noise $\sigma_r$ independently of incident lamp power or fluorophore concentration.
3. **Single-dye bleed-through control slides (separating crosstalk from co-localization):** Imaging Fluor 1 alone and Fluor 2 alone fills the off-diagonal mixing coefficients $\beta_{12}, \beta_{21}$ directly without guessing from nominal filter datasheets.
4. **Multi-line grating calibration (separating linear dispersion from spectrograph curvature):** Adding a third known reference wavelength tests quadratic residuals that a two-point linear fit mathematically conceals.
5. **Dual-method optical tweezers calibration (power spectrum + Stokes drag or Faxén height sweep):** Comparing $\kappa_{\mathrm{PSD}}$ vs. $\kappa_{\mathrm{eq}}$ diagnoses electronic bandwidth roll-off or low-frequency stage drift, while varying bead-to-coverslip height $h$ separates true laser stiffness from Faxén wall-drag bias.

## Fully worked example: Quantitative discrimination decision matrix

Suppose a synthetic fluorescence microscope shows a lateral bead width of $480.0\text{ nm}$ at $\lambda_1 = 520\text{ nm}$ and $565.0 \pm 8.0\text{ nm}$ at $\lambda_2 = 640\text{ nm}$, plus a measured axial depth of field $d_{z,\mathrm{meas}} = 2720 \pm 90\text{ nm}$ in air ($n = 1.00$) at $\lambda_1 = 520\text{ nm}$:
1. **Check axial depth predictions at $\lambda_1 = 520\text{ nm}$:**
   - Under Model M1 (clean underfilled pupil, $\mathrm{NA}_{\mathrm{eff}} = 0.5568$):
     $$d_{z,M1} = \frac{2(1.00)(520)}{0.5568^2} = 3354\text{ nm}.$$
   - Under Model M2 (full pupil $\mathrm{NA} = 0.65$, ideal baseline $d_{z,0} = 2(1.00)(520)/0.65^2 = 2462\text{ nm}$ moderately broadened by $+10\%$ aberration to $\approx 2708\text{ nm}$ with visible axial asymmetry).
2. **Compute discrimination scores:**
   - At $\lambda_2 = 640\text{ nm}$: M1 predicts $590.8\text{ nm}$ (residual $-25.8\text{ nm}$, or $3.23\sigma$ discrepancy!), whereas M2 predicts $563.4\text{ nm}$ (residual $+1.6\text{ nm}$, $0.20\sigma$—fully consistent).
   - On axial depth at $520\text{ nm}$: M1 predicts $3354\text{ nm}$ (residual $-634\text{ nm}$, $7.04\sigma$ discrepancy!), decisively rejecting pure pupil underfilling in favor of aberration-affected full-pupil imaging!

| Observable | Measured | Model M1 ($\mathrm{NA}_{\mathrm{eff}} = 0.5568$) | Model M2 ($\mathrm{NA} = 0.65$, $w_{\mathrm{aberr}} = 247.6\text{ nm}$) | Verdict |
|---|---|---|---|---|
| Lateral FWHM at $520\text{ nm}$ | $480.0 \pm 6.0\text{ nm}$ | $480.0\text{ nm}$ ($0.0\sigma$) | $480.0\text{ nm}$ ($0.0\sigma$) | Degenerate (tied) |
| Lateral FWHM at $640\text{ nm}$ | $565.0 \pm 8.0\text{ nm}$ | $590.8\text{ nm}$ ($3.23\sigma$) | $563.4\text{ nm}$ ($0.20\sigma$) | Rejects M1 |
| Axial width at $520\text{ nm}$ | $2720 \pm 90\text{ nm}$ | $3354\text{ nm}$ ($7.04\sigma$) | $2708\text{ nm}$ ($0.13\sigma$) | Strongly favors M2 |

## Regimes, limits of discrimination, and explicit scope disclaimer

Rejecting Model M1 does **not** prove Model M2 is exact: a third unmodeled mechanism—such as finite bead diameter ($200\text{ nm}$ beads convolved with the PSF) combined with coverslip tilt—could also match both wavelengths and the axial width! Responsible scientific analysis therefore reports (a) the set of models consistent with current probes, (b) the parameter combinations that remain non-identifiable, (c) the smallest orthogonal check (for example, imaging a $100\text{ nm}$ vs. $200\text{ nm}$ bead pair or checking pupil back-aperture filling directly) that would distinguish remaining hypotheses, and (d) explicit parameter bounds rather than overconfident point claims. All models, bead widths, and optical trains in this case are synthetic formative exercises and do not constitute laser-safety sign-off, clinical diagnostic validation, or traceable metrology certification.
