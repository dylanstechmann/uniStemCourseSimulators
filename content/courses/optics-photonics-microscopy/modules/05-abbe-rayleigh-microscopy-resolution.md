# Fourier Optics, Abbe Diffraction Theory & Rayleigh Microscopy Resolution

## Learning aims

Why can a light microscope not resolve two proteins separated by $20\text{ nm}$ simply by stacking stronger eyepieces? Ernst Abbe answered this question in 1873 by recognizing that a microscope objective acts not merely as a ray bender, but as a **spatial-frequency low-pass filter**. This lesson connects Fourier diffraction directly to microscopy resolution, derives the Abbe coherent cutoff ($d_{\mathrm{Abbe}} = \lambda / (2\,\mathrm{NA})$), the Rayleigh two-point criterion ($d_R = 0.61\lambda / \mathrm{NA}$), axial depth of field, immersion-objective gains, and digital Nyquist pixel-sampling limits.

## Abbe's theory of coherent image formation

Consider a periodic specimen grating of spatial period $\Lambda$ (spatial frequency $f_0 = 1/\Lambda$) placed in the front focal plane of an infinity-corrected microscope objective of focal length $f_{\mathrm{obj}}$ and numerical aperture

$$\mathrm{NA} = n \sin\theta_{\max},$$

where $n$ is the refractive index of the immersion medium between specimen and front lens element ($n \approx 1.00$ air, $1.33$ water, $1.515$ immersion oil) and $\theta_{\max}$ is the maximum acceptance half-angle. Under normal plane-wave illumination, the specimen diffracts light into discrete orders at angles $n\sin\theta_m = m\lambda / \Lambda$ (using vacuum wavelength $\lambda$, since $\lambda_n = \lambda / n$). The objective lens collects all orders satisfying $|\sin\theta_m| \le \sin\theta_{\max}$, focusing each order to a distinct spot in the **back focal plane (Fourier plane)** at radial coordinate $\rho_m = f_{\mathrm{obj}}\sin\theta_m$. These focused orders then act as secondary sources interfering in the image plane to reconstruct the periodic specimen.

For the periodic structure to appear at all in the image, at least **two** consecutive diffraction orders must pass through the objective's entrance pupil. Under on-axis coherent illumination, the $0$th and $\pm 1$st orders pass only if $\lambda/\Lambda \le \mathrm{NA}$, giving minimum resolvable period $\Lambda_{\min} = \lambda / \mathrm{NA}$. However, illuminating obliquely at the maximum condenser angle $\theta_{\mathrm{ill}} = \theta_{\max}$ shifts the $0$th order to one rim of the pupil and lets the $+1$st order enter at the opposite rim ($2\,\mathrm{NA}$ angular span), doubling the cutoff spatial frequency to

$$f_c = \frac{2\,\mathrm{NA}}{\lambda}, \qquad d_{\mathrm{Abbe}} = \frac{1}{f_c} = \frac{\lambda}{2\,\mathrm{NA}}.$$

Because spatially incoherent self-luminous fluorophores radiate independently across all angles within the objective cone, an incoherent fluorescence microscope achieves the same spatial-frequency cutoff $f_c = 2\,\mathrm{NA}/\lambda$ as maximally oblique illumination.

## Derivation: Rayleigh lateral resolution, axial resolution, and Nyquist sampling

For two equal-intensity, **spatially incoherent** point emitters (such as two fluorescent molecules or sub-diffraction calibration beads), the total image irradiance is the direct sum of two shifted Airy point-spread functions (PSFs):

$$I(r) = I_{\mathrm{PSF}}(r) + I_{\mathrm{PSF}}(|\mathbf{r} - \mathbf{s}|), \qquad I_{\mathrm{PSF}}(r) = I_0\left[\frac{2 J_1(k\,\mathrm{NA}\,r)}{k\,\mathrm{NA}\,r}\right]^2.$$

In 1879, Lord Rayleigh proposed a practical contrast threshold: two incoherent point sources are **just resolved** when the principal maximum of the second Airy disk falls onto the first zero of the first Airy disk. Setting $k\,\mathrm{NA}\,d_R = (2\pi/\lambda)\,\mathrm{NA}\,d_R = 3.8317$ yields the **Rayleigh lateral resolution limit**:

$$d_R = \frac{3.8317}{2\pi}\,\frac{\lambda}{\mathrm{NA}} = 0.6098\,\frac{\lambda}{\mathrm{NA}} \approx \frac{0.61\,\lambda}{\mathrm{NA}}.$$

At separation $d_R$, the irradiance at the midpoint drops to $73.5\%$ of the twin peak maxima—a $26.5\%$ dip easily visible to the eye or camera. By contrast, the **Sparrow limit** ($d_S \approx 0.47\lambda/\mathrm{NA}$) marks where the central dip vanishes completely ($\partial^2 I / \partial x^2 = 0$), and the **PSF full width at half maximum** is $\mathrm{FWHM}_{\mathrm{lat}} \approx 0.514\,\lambda/\mathrm{NA}$ (for an aberration-free Airy PSF). Notice the tight ordering across definitions:

$$d_{\mathrm{Abbe}} = \frac{0.50\,\lambda}{\mathrm{NA}} < \mathrm{FWHM}_{\mathrm{lat}} \approx \frac{0.51\,\lambda}{\mathrm{NA}} < d_R = \frac{0.61\,\lambda}{\mathrm{NA}}.$$

Along the optical axis ($z$), the on-axis Airy-like diffraction intensity varies as $\mathrm{sinc}^2(\mathrm{NA}^2 z / (2 n \lambda))$ in the paraxial limit (or more generally with refractive index $n$ via the phase sag $n(1 - \cos\theta_{\max}) \approx \mathrm{NA}^2 / (2n)$). The first axial zero yields the **Rayleigh axial resolution (diffraction depth of field)**:

$$d_z = \frac{2 n \lambda}{\mathrm{NA}^2}.$$

Because $d_z \propto 1/\mathrm{NA}^2$ whereas $d_R \propto 1/\mathrm{NA}$, axial resolution is typically $2.5$ to $4$ times coarser than lateral resolution (an elongated football-shaped 3D PSF), and increasing NA tightens axial focus quadratically faster than lateral focus.

### Digital Nyquist sampling and empty magnification

A scientific camera with physical pixel pitch $p_{\mathrm{cam}}$ placed after a microscope of total magnification $M$ samples the specimen at object-space pixel pitch $p_{\mathrm{obj}} = p_{\mathrm{cam}} / M$. Since the incoherent optical transfer function carries zero spatial frequencies above $f_c = 2\,\mathrm{NA}/\lambda$, the Shannon–Nyquist sampling theorem requires at least two pixels per minimum resolvable Abbe period $d_{\mathrm{Abbe}}$:

$$p_{\mathrm{obj}} \le p_{\mathrm{Nyq}} = \frac{1}{2 f_c} = \frac{d_{\mathrm{Abbe}}}{2} = \frac{\lambda}{4\,\mathrm{NA}}.$$

Sampling coarser than $p_{\mathrm{Nyq}}$ aliases high-frequency specimen features into false low-frequency Moiré fringes and artificially broadens fitted PSF widths. Conversely, magnifying far beyond the point where $p_{\mathrm{obj}} \approx p_{\mathrm{Nyq}}/1.5$ yields **empty magnification**: the image grows larger on screen without revealing any finer optical detail, while spreading the finite photon budget across more pixels ($S \propto M^{-2}$) and lowering per-pixel SNR!

## Fully worked example

Compare two synthetic microscope objectives imaging green fluorescence at $\lambda = 520\text{ nm}$ onto an sCMOS camera with physical pixel pitch $p_{\mathrm{cam}} = 6.50\,\mu\text{m} = 6500\text{ nm}$:
- **Objective A:** $20\times$ air objective ($n = 1.00$, $\mathrm{NA} = 0.50$).
- **Objective B:** $60\times$ oil-immersion objective ($n = 1.515$, $\mathrm{NA} = 1.40$).

For Objective A:
$$d_{\mathrm{Abbe},A} = \frac{520}{2(0.50)} = 520.0\text{ nm}, \qquad d_{R,A} = \frac{0.61(520)}{0.50} = 634.4\text{ nm},$$
$$d_{z,A} = \frac{2(1.00)(520)}{0.50^2} = 4160\text{ nm} = 4.16\,\mu\text{m}, \qquad p_{\mathrm{Nyq},A} = \frac{520}{4(0.50)} = 260.0\text{ nm}.$$
The camera's projected pixel pitch is $p_{\mathrm{obj},A} = 6500 / 20 = 325.0\text{ nm} > 260.0\text{ nm}$, so Objective A is mildly **undersampled** by a factor $325 / 260 = 1.25$ relative to the Abbe cutoff (a $1.5\times$ tube-lens relay or $4.5\,\mu\text{m}$ camera pixel would restore full Nyquist sampling).

For Objective B:
$$d_{\mathrm{Abbe},B} = \frac{520}{2(1.40)} = 185.7\text{ nm}, \qquad d_{R,B} = \frac{0.61(520)}{1.40} = 226.6\text{ nm},$$
$$d_{z,B} = \frac{2(1.515)(520)}{1.40^2} = 803.9\text{ nm} \approx 0.80\,\mu\text{m}, \qquad p_{\mathrm{Nyq},B} = \frac{520}{4(1.40)} = 92.9\text{ nm}.$$
The camera's projected pixel pitch is $p_{\mathrm{obj},B} = 6500 / 60 = 108.3\text{ nm}$—just slightly above the strict Abbe Nyquist pitch $92.9\text{ nm}$ (ratio $1.17$), whereas switching to a $100\times$ objective ($p_{\mathrm{obj}} = 65.0\text{ nm}$) safely oversamples the full optical passband. Note also how dramatically axial depth shrinks: going from $\mathrm{NA} = 0.50$ to $1.40$ improves lateral resolution by $2.8\times$ while tightening axial depth by $5.2\times$.

## Regimes and model breakdown

Classical Abbe and Rayleigh limits apply to far-field, linear, stationary widefield imaging with uniform pupil illumination. Three important regimes modify these numbers:
1. **High-NA vector diffraction:** Above $\mathrm{NA} \approx 0.9$, polarization components along $z$ slightly elongate the focal spot along the incident polarization axis relative to scalar Airy theory.
2. **Aberrations and noise:** Spherical aberration, refractive-index mismatch, or low photon SNR degrades practical two-point resolvability far worse than $0.61\lambda/\mathrm{NA}$; resolution is always jointly limited by optics and SNR.
3. **Super-resolution methods:** Structured illumination microscopy (SIM) shifts higher spatial frequencies into the objective passband (up to $2\times$ improvement), while nonlinear fluorophore state switching (STED, PALM, STORM) bypasses the linear diffraction limit by localizing sparse emitters—still governed by photon-count precision $\sigma_{\mathrm{loc}} \sim s/\sqrt{N}$ rather than escaping physics.

All objective specifications and bead examples here are synthetic instructional configurations and do not represent commercial microscope performance warranties or clinical diagnostic imaging clearances.
