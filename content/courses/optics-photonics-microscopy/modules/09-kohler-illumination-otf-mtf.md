# Köhler Illumination, Conjugate Planes & Optical Transfer Function (MTF)

## Learning aims

A diffraction-limited objective alone does not guarantee a high-contrast, uniformly illuminated microscope image. If the light source filament or LED die is focused directly onto the specimen ("critical illumination"), source hotspots print across the sample and ruin quantitative intensity measurements. This lesson develops Köhler illumination's two interlaced sets of conjugate planes, derives the incoherent circular-aperture optical transfer function (OTF) and modulation transfer function (MTF), cascades optical and detector MTFs, and explains how defocus creates phase-reversed spurious resolution.

## Köhler illumination and conjugate planes

August Köhler solved non-uniform illumination in 1893 by defocusing the light source completely at the specimen plane while keeping the illumination beam well-defined. Properly aligned Köhler illumination establishes **two interleaved, mutually Fourier-conjugate sets of optical planes**:

1. **Image-forming (field) conjugate planes:**
   $$\text{Field diaphragm} \;\leftrightarrow\; \text{Specimen plane} \;\leftrightarrow\; \text{Intermediate image plane} \;\leftrightarrow\; \text{Camera sensor (or retina)}.$$
   Closing the field diaphragm trims the illuminated area on the specimen to match the camera field of view, cutting stray scattered glare without reducing numerical aperture or resolution.
2. **Illuminating (aperture / Fourier) conjugate planes:**
   $$\text{Light source (lamp/LED)} \;\leftrightarrow\; \text{Condenser aperture diaphragm} \;\leftrightarrow\; \text{Objective back focal plane} \;\leftrightarrow\; \text{Exit pupil (eyepoint)}.$$
   Because the light source is imaged onto the condenser aperture and objective back focal plane (the Fourier plane of the specimen), every point on the source sends a nearly planar wave across the entire specimen, giving spatially uniform illumination across the field of view even when the lamp filament itself is structured!

Meanwhile, adjusting the **condenser aperture diaphragm** controls the illumination numerical aperture $\mathrm{NA}_{\mathrm{cond}}$. In transmitted-light brightfield microscopy, the effective resolution obeys the Abbe–Hopkins relation

$$d_{\mathrm{brightfield}} = \frac{\lambda}{\mathrm{NA}_{\mathrm{obj}} + \mathrm{NA}_{\mathrm{cond}}} \qquad (\mathrm{NA}_{\mathrm{cond}} \le \mathrm{NA}_{\mathrm{obj}}).$$

Closing the condenser iris shrinks $\mathrm{NA}_{\mathrm{cond}}$, which *increases* depth of field and edge contrast for transparent phase specimens at the direct cost of degrading lateral resolution (up to $2\times$ worse when $\mathrm{NA}_{\mathrm{cond}} \to 0$) and introducing coherent diffraction ringing. Standard practice sets $\mathrm{NA}_{\mathrm{cond}} \approx 0.7$–$0.8\,\mathrm{NA}_{\mathrm{obj}}$ as a deliberate contrast–resolution balance.

## Derivation: Linear shift-invariant imaging, OTF, and circular-aperture MTF

Under spatially incoherent, isoplanatic (shift-invariant) imaging, the 2D image irradiance $I_{\mathrm{img}}(x, y)$ is the 2D convolution of the geometric object intensity $I_{\mathrm{obj}}(x, y)$ with the intensity point-spread function $h(x, y) = |\mathrm{PSF}_{\mathrm{amp}}(x, y)|^2$:

$$I_{\mathrm{img}}(x, y) = \big(I_{\mathrm{obj}} * h\big)(x, y).$$

Taking the 2D spatial Fourier transform converts convolution into multiplication:

$$\tilde{I}_{\mathrm{img}}(f_x, f_y) = \mathcal{H}(f_x, f_y)\,\tilde{I}_{\mathrm{obj}}(f_x, f_y),$$

where the normalized Fourier transform of the intensity PSF is the **optical transfer function (OTF)**:

$$\mathcal{H}(f_x, f_y) = \frac{\iint h(x, y)\,e^{-i 2\pi(f_x x + f_y y)}\,dx\,dy}{\iint h(x, y)\,dx\,dy} = |\mathcal{H}|\,e^{i\Phi(f_x, f_y)}.$$

Its magnitude $\mathrm{MTF}(f) = |\mathcal{H}(f)| \in [0, 1]$ is the **modulation transfer function**, expressing the exact ratio of output sinusoidal contrast to input sinusoidal contrast at spatial frequency $f$:

$$\mathrm{MTF}(f) = \frac{C_{\mathrm{out}}(f)}{C_{\mathrm{in}}(f)}, \qquad C = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}}.$$

Its argument $\Phi(f)$ is the **phase transfer function (PTF)**. By the autocorrelation theorem (since $h = |\mathcal{F}\{P\}|^2$ where $P(\xi, \eta)$ is the coherent pupil function), the incoherent OTF equals the **normalized 2D autocorrelation of the exit pupil function**:

$$\mathcal{H}(\mathbf{f}) = \frac{\iint P(\boldsymbol{\rho})\,P^*(\boldsymbol{\rho} - \lambda f_{\mathrm{obj}}\mathbf{f})\,d^2\boldsymbol{\rho}}{\iint |P(\boldsymbol{\rho})|^2\,d^2\boldsymbol{\rho}}.$$

For an aberration-free, clear circular pupil of radius $R_p$, the normalized overlap area of two circles of radius $R_p$ shifted by normalized frequency $\nu = f / f_c \in [0, 1]$ (where $f_c = 2\,\mathrm{NA}/\lambda$ is the exact Abbe cutoff frequency) evaluates in closed form:

$$\mathrm{MTF}_{\mathrm{diff}}(\nu) = \frac{2}{\pi}\left(\arccos\nu - \nu\sqrt{1 - \nu^2}\right), \qquad 0 \le \nu = \frac{f}{f_c} \le 1,$$

and $\mathrm{MTF}_{\mathrm{diff}}(\nu) = 0$ for $\nu \ge 1$. Notice two critical quantitative features:
1. At half the cutoff frequency ($\nu = 0.50$), $\mathrm{MTF}_{\mathrm{diff}}(0.50) = \frac{2}{\pi}(\frac{\pi}{3} - \frac{\sqrt{3}}{4}) = 0.3910$: even a **perfect**, zero-aberration lens loses over $60\%$ of object contrast halfway to its diffraction limit!
2. Near $\nu \to 0$, $\mathrm{MTF}_{\mathrm{diff}}(\nu) \approx 1 - \frac{4}{\pi}\nu$, dropping linearly right away.

### Cascaded system MTF and pixel sampling blur

When an optical system images onto a camera with square active pixel width $w_{\mathrm{obj}}$ (projected into object space, $w_{\mathrm{obj}} \le p_{\mathrm{obj}}$), integrating intensity over each square pixel acts as a spatial boxcar filter whose Fourier transform is the **detector pixel MTF**:

$$\mathrm{MTF}_{\mathrm{pix}}(f) = \left|\frac{\sin(\pi w_{\mathrm{obj}} f)}{\pi w_{\mathrm{obj}} f}\right| = |\mathrm{sinc}(w_{\mathrm{obj}} f)|.$$

For independent linear stages (optics + pixel aperture + residual motion/stage blur), the overall system MTF multiplies at every spatial frequency:

$$\mathrm{MTF}_{\mathrm{sys}}(f) = \mathrm{MTF}_{\mathrm{opt}}(f)\,\mathrm{MTF}_{\mathrm{pix}}(f)\,\mathrm{MTF}_{\mathrm{motion}}(f).$$

### Defocus, aberration, and spurious resolution

Adding quadratic wavefront defocus or spherical aberration attaches a phase factor $e^{i k W(\boldsymbol{\rho})}$ inside the pupil autocorrelation integral. By Cauchy–Schwarz, $|\mathcal{H}_{\mathrm{aberr}}(\mathbf{f})| \le \mathcal{H}_{\mathrm{diff}}(\mathbf{f})$ at every spatial frequency: aberrations **never** increase MTF above the diffraction limit, and they depress mid-spatial frequencies ($\nu \approx 0.2$–$0.6$) most severely. Under strong defocus, the real OTF crosses zero and swings **negative** ($\Phi = \pi$ phase reversal): bright stripes turn dark and dark stripes turn bright, a deceptive artifact called **spurious resolution** where bars remain faintly visible even though the contrast is inverted!

## Fully worked example

Evaluate a synthetic aberration-free fluorescence objective ($\mathrm{NA} = 0.80$, $\lambda = 500\text{ nm} = 0.500\,\mu\text{m}$) paired with a camera whose 100%-fill-factor square pixels project to $w_{\mathrm{obj}} = 125\text{ nm} = 0.125\,\mu\text{m}$ in object space.
1. **Incoherent cutoff spatial frequency:**
   $$f_c = \frac{2\,\mathrm{NA}}{\lambda} = \frac{2(0.80)}{0.500\,\mu\text{m}} = 3.20\,\mu\text{m}^{-1} = 3200\text{ mm}^{-1}.$$
   The Nyquist frequency of the pixel grid is $f_{\mathrm{Nyq}} = 1/(2 w_{\mathrm{obj}}) = 1/(0.250\,\mu\text{m}) = 4.00\,\mu\text{m}^{-1} > 3.20\,\mu\text{m}^{-1}$, so the entire optical passband is safely Nyquist-sampled.
2. **Optical, pixel, and system MTF at $f = 1.60\,\mu\text{m}^{-1}$ ($\nu = f/f_c = 0.50$):**
   $$\mathrm{MTF}_{\mathrm{diff}}(0.50) = \frac{2}{\pi}\left(\arccos(0.50) - 0.50\sqrt{1 - 0.25}\right) = \frac{2}{\pi}\left(1.04720 - 0.43301\right) = 0.3910.$$
   For the pixel aperture, $w_{\mathrm{obj}} f = (0.125\,\mu\text{m})(1.60\,\mu\text{m}^{-1}) = 0.200$, so
   $$\mathrm{MTF}_{\mathrm{pix}}(1.60) = \frac{\sin(0.200\pi)}{0.200\pi} = \frac{0.58779}{0.62832} = 0.9355.$$
   The cascaded system MTF at $1.60\,\mu\text{m}^{-1}$ is
   $$\mathrm{MTF}_{\mathrm{sys}}(1.60) = 0.3910 \times 0.9355 = 0.3658.$$
   If the specimen carries a sinusoidal grating of input contrast $C_{\mathrm{in}} = 0.80$, the imaged contrast before noise is $C_{\mathrm{out}} = 0.80 \times 0.3658 = 0.2926$.

## Regimes and model breakdown

The scalar incoherent MTF model assumes spatially incoherent emission (valid for fluorescence, invalid for coherent laser imaging or partially coherent brightfield where cross-spectral transmission coefficients are needed), spatial shift invariance across the field of view (broken by off-axis coma, astigmatism, and vignetting), and negligible noise (in practice, usable resolution terminates where $\mathrm{MTF}_{\mathrm{sys}}(f)$ drops into the detector noise floor, well below $f_c$). All optical trains and MTF curves here are synthetic instructional models and do not constitute commercial objective specifications or clinical imaging standards.
