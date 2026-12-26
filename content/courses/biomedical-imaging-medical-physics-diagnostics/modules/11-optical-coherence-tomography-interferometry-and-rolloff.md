# Optical Coherence Tomography (OCT): Low-Coherence Interferometry, Axial Resolution & Depth Roll-Off

## Learning aims

Between deep macroscopic imaging modalities (CT, MRI, PET, and megahertz ultrasound operating at $0.2\text{–}2\ \mathrm{mm}$ resolution over $10\text{–}30\ \mathrm{cm}$) and cellular fluorescence microscopy (reaching $< 1\ \mu\mathrm{m}$ resolution over tens of micrometers), **optical coherence tomography (OCT)** fills a unique mesoscopic niche: cross-sectional depth profiling at **$1\text{–}10\ \mu\mathrm{m}$ axial resolution** across **$1\text{–}3\ \mathrm{mm}$** of layered polymer, silicone, or turbid Intralipid-agar phantoms! Physically, OCT acts as an optical analog of pulse-echo ultrasound—except because light travels $200{,}000\times$ faster than sound ($3 \times 10^8$ vs. $1540\ \mathrm{m/s}$), direct electronic echo timing at micrometer scale ($10\ \mathrm{fs}$) is impossible. Instead, OCT uses **broadband low-coherence interferometry** to gate backscattered light strictly by optical path delay! Focusing strictly on tomographic OCT depth profiling (distinct from brightfield/fluorescence microscopy), this lesson derives Gaussian coherence-gated axial resolution $\Delta z_{\mathrm{OCT}}$, optical-versus-physical layer thickness, Fourier-domain (spectral-domain SD-OCT) wavenumber interference and Nyquist imaging depth $z_{\max} = \lambda_0^2 / (4 n \delta\lambda)$, finite-pixel $\mathrm{sinc}^2$ sensitivity roll-off, $k$-linear spectrometer resampling, and the dramatic $M/2$ Fourier-domain SNR advantage over mechanical time-domain scanning.

Every layered polymer film, silicone-agar phantom, and spectrometer parameter modeled in this lesson is strictly a `synthetic-original` educational model from an AI-assisted personal hobby and learning STEM project. The material is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, making zero human ocular/retinal imaging, Class 3B/4 laser-safety certification, or FDA 510(k) device claims.

## Low-coherence gating and decoupled axial vs. lateral resolution

In a Michelson interferometer illuminated by a monochromatic laser of narrow linewidth, interference fringes persist over meters of optical path difference—offering zero depth sectioning. Replace that narrow laser with a **broadband low-coherence source** such as a superluminescent diode (SLD) centered at $\lambda_0 = 840\ \mathrm{nm}$ or $1310\ \mathrm{nm}$ with wide spectral FWHM bandwidth $\Delta\lambda = 50\text{–}100\ \mathrm{nm}$. Now coherent interference fringes appear **only** when the sample-arm optical path length matches the reference-arm optical path length within the source's ultra-short **coherence length** $\ell_c$ (a few micrometers)!

This yields one of OCT's defining structural superpowers: **complete decoupling of axial and lateral spatial resolutions**.
- **Axial resolution ($\Delta z_{\mathrm{OCT}}$)** depends exclusively on source center wavelength $\lambda_0$, spectral bandwidth $\Delta\lambda$, and phantom refractive index $n$—completely independent of objective lens numerical aperture!
- **Lateral resolution ($\Delta x_{\mathrm{OCT}}$)** depends independently on the weakly focused sample-arm Gaussian beam waist ($\propto \lambda_0 / \mathrm{NA}$). A benchtop OCT scanner can therefore use a low-NA lens (providing a long millimeter-scale confocal depth of focus across the entire B-scan depth!) while still achieving crisp $4\ \mu\mathrm{m}$ axial sectioning!

## Derivation: Gaussian axial resolution, SD-OCT wavenumber interferogram, $z_{\max}$, roll-off & SNR gain

Model a broadband light source with Gaussian power spectral density in angular wavenumber $k = 2\pi / \lambda$ centered at $k_0 = 2\pi / \lambda_0$ with FWHM wavenumber bandwidth $\Delta k \approx (2\pi / \lambda_0^2)\,\Delta\lambda$. By the Wiener–Khinchin theorem, the normalized temporal coherence envelope $|\gamma(\Delta L)|$ as a function of round-trip optical path difference $\Delta L = 2 n \Delta z$ equals the inverse Fourier transform of the Gaussian spectrum:

$$
S(k) \propto \exp\!\left(-4\ln 2\,\frac{(k - k_0)^2}{\Delta k^2}\right) \xrightarrow{\mathcal{F}^{-1}} |\gamma(\Delta L)| = \exp\!\left(-\frac{\Delta k^2\,\Delta L^2}{16\ln 2}\right).
$$

Setting $|\gamma(\Delta L_{\mathrm{FWHM}}/2)| = 1/2$ gives round-trip coherence FWHM $\Delta L_{\mathrm{FWHM}} = (8\ln 2) / \Delta k$. Because light travels **round-trip** inside a phantom of refractive index $n$ ($\Delta L = 2 n z$), dividing by $2 n$ yields the exact **Gaussian-source OCT axial resolution** inside the phantom:

$$
\Delta z_{\mathrm{OCT}} = \frac{\Delta L_{\mathrm{FWHM}}}{2\,n} = \frac{4\ln 2}{n\,\Delta k} = \frac{2\ln 2}{\pi}\,\frac{\lambda_0^2}{n\,\Delta\lambda} \approx 0.44127\,\frac{\lambda_0^2}{n\,\Delta\lambda}.
$$

Notice also that because interferometric phase responds directly to optical path length rather than bare geometric thickness, a transparent calibration film of physical thickness $d$ and group refractive index $n_g$ appears in an unscaled air-calibrated A-scan at apparent **optical thickness**:

$$
d_{\mathrm{opt}} = n_g\,d.
$$

Early **time-domain OCT (TD-OCT)** scanned the reference mirror mechanically across depth $z$, recording one depth point at a time while discarding light from all other depths. Modern **spectral-domain OCT (SD-OCT)** freezes the reference mirror stationary and disperses the combined sample + reference beam across an $M$-pixel grating spectrometer ($M \sim 1024\text{–}2048$). For a phantom containing discrete reflective interfaces at physical depths $z_m$ (reflectivities $r_m$), the spectral interference pattern recorded as a function of wavenumber $k$ is:

$$
I(k) = S(k)\left[R_r + \sum_m R_m + 2\sqrt{R_r}\sum_m \sqrt{R_m}\,\cos(2\,k\,n\,z_m) + \text{auto-correlation terms}\right].
$$

Look closely at the cross-interference term $\cos(2 k n z_m)$! Each reflector at depth $z_m$ encodes a pure sinusoidal fringe oscillation in **$k$-space** whose oscillation frequency is proportional directly to depth $2 n z_m$! Taking a single discrete inverse FFT of $I(k)$ recovers the entire depth profile (**A-scan**) simultaneously with zero moving reference mirror!

Three critical engineering equations follow immediately from $I(k)$:

1. **Mandatory $k$-linear resampling:** Grating spectrometers sample nearly uniformly in **wavelength** $\lambda$, NOT wavenumber $k = 2\pi / \lambda$. Because $k(\lambda)$ is nonlinear, taking an FFT directly on uniform $\lambda$ pixels produces a frequency-chirped sinusoid whose depth PSF smears severely at larger $z_m$. Resampling $I(\lambda)$ onto a uniform $\Delta k$ grid before FFT restores transform-limited axial resolution across depth.
2. **Nyquist maximum unambiguous imaging depth ($z_{\max}$):** Sampling uniformly at spectral pixel spacing $\delta k \approx (2\pi / \lambda_0^2)\,\delta\lambda$ resolves at most $\pi$ radians of fringe phase change per pixel ($2\,\delta k\,n\,z_{\max} = \pi$), fixing the exact **SD-OCT Nyquist depth range**:
   $$
   z_{\max} = \frac{\pi}{2\,n\,\delta k} = \frac{\lambda_0^2}{4\,n\,\delta\lambda}.
   $$
   Reflectors positioned deeper than $z_{\max}$ violate Nyquist sampling and mirror-alias back across $z_{\max}$!
3. **Finite-pixel spectrometer sensitivity roll-off:** Each spectrometer pixel integrates optical power across finite pixel width $w_k \approx \delta k$ (rect-function convolution in $k$-space). Multiplying in the conjugate depth domain $z$ by the squared Fourier transform of a boxcar of width $\delta k$ yields the ideal **intensity sensitivity roll-off**:
   $$
   R_{\mathrm{int}}(z) = \mathrm{sinc}^2\!\left(\frac{z}{2\,z_{\max}}\right) = \left[\frac{\sin\!\bigl(\pi z / (2 z_{\max})\bigr)}{\pi z / (2 z_{\max})}\right]^2.
   $$
   Even with ideal diffraction-limited optics, intensity sensitivity drops to $(2/\pi)^2 = 40.5\%$ ($-3.92\ \mathrm{dB}$) right at $z = z_{\max}$, and falls faster when finite spectrometer optical spot size blurs neighboring pixels!
4. **Fourier-domain ($M/2$) shot-noise SNR advantage:** Because SD-OCT integrates backscattered light from every depth continuously over the entire A-scan exposure across $M$ parallel spectrometer channels (whereas TD-OCT gates each depth sequentially for only $\sim 2/M$ of the time while passing broadband shot noise across all channels), SD-OCT achieves a massive shot-noise SNR power advantage:
   $$
   G_{\mathrm{FDOCT}} \approx \frac{M}{2}, \qquad G_{\mathrm{FDOCT,dB}} = 10\log_{10}\!\left(\frac{M}{2}\right).
   $$

## Fully worked example

Compute five benchtop spectral-domain OCT synthetic phantom specifications:

1. **Axial resolution at $840\ \mathrm{nm}$ ($\Delta\lambda = 50.0\ \mathrm{nm}$, $n = 1.40$) vs. $1310\ \mathrm{nm}$ ($\Delta\lambda = 100.0\ \mathrm{nm}$, $n = 1.38$):**
   Using $2\ln 2 / \pi = 0.441271$:
   $$
   \Delta z_{\mathrm{OCT}}(840\ \mathrm{nm}) = 0.441271\,\frac{(840.0\ \mathrm{nm})^2}{(1.40)(50.0\ \mathrm{nm})} = 4448.0\ \mathrm{nm} = 4.448\ \mu\mathrm{m}.
   $$
   At $\lambda_0 = 1310.0\ \mathrm{nm}$ (chosen for deeper penetration in turbid Intralipid-agar phantoms because scattering drops steeply at longer wavelengths), doubling bandwidth to $100.0\ \mathrm{nm}$ gives $\Delta z_{\mathrm{OCT}} = 0.441271(1310^2)/(1.38 \times 100) = 5.487\ \mu\mathrm{m}$.

2. **SD-OCT Nyquist maximum depth ($\lambda_0 = 840.0\ \mathrm{nm}$, $\delta\lambda = 0.0500\ \mathrm{nm}$, $n = 1.40$):**
   $$
   z_{\max} = \frac{(840.0 \times 10^{-9}\ \mathrm{m})^2}{4(1.40)(0.0500 \times 10^{-9}\ \mathrm{m})} = \frac{7.056 \times 10^{-13}}{2.80 \times 10^{-10}} = 0.002520\ \mathrm{m} = 2.520\ \mathrm{mm}.
   $$

3. **Optical path thickness of a $250.0\ \mu\mathrm{m}$ polymer layer ($n_g = 1.48$):**
   $$
   d_{\mathrm{opt}} = (1.48)(250.0\ \mu\mathrm{m}) = 370.0\ \mu\mathrm{m}.
   $$

4. **Ideal spectrometer roll-off at half maximum depth ($z = 0.50\,z_{\max}$):**
   Argument $\pi z / (2 z_{\max}) = \pi / 4$, where $\sin(\pi/4) / (\pi/4) = 2\sqrt{2} / \pi = 0.90032$:
   $$
   100\,R_{\mathrm{int}}(0.50\,z_{\max}) = 100\left(\frac{2\sqrt{2}}{\pi}\right)^2 = \frac{800}{\pi^2} = 81.06\% \quad (-0.91\ \mathrm{dB}).
   $$

5. **Fourier-domain SNR sensitivity advantage for an $M = 1024$-pixel spectrometer:**
   $$
   G_{\mathrm{FDOCT,dB}} = 10\log_{10}\!\left(\frac{1024}{2}\right) = 10\log_{10}(512) = 27.09\ \mathrm{dB},
   $$
   corresponding to more than a $500$-fold reduction in required integration time at equal sensitivity!

## Regimes and model breakdown

Three optical effects degrade real OCT phantom A-scans beyond the ideal Gaussian-source equation:

- **Chromatic dispersion mismatch:** If the phantom exhibits nonzero group-velocity dispersion ($d n_g / d\lambda \ne 0$) uncompensated in the reference arm, a quadratic phase error $\phi_2(k - k_0)^2$ broadens the axial PSF with depth unless removed numerically in post-processing.
- **Complex-conjugate mirror ambiguity:** Because real-valued $I(k)$ is symmetric in positive and negative depths $\pm z$, placing the phantom across zero optical path delay ($z = 0$) folds negative-depth reflections right onto positive depths unless phase-shifting full-range reconstruction is added.
- **Multiple scattering in dense turbid phantoms:** Beyond roughly $5\text{–}10$ optical scattering mean free paths ($1\text{–}2\ \mathrm{mm}$ in Intralipid-agar), multiply scattered photons lose ballistic phase coherence and wash out contrast into a speckle floor.

All OCT interferograms, polymer thicknesses, and turbid phantom specifications in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human ocular imaging, laser-safety certification, or FDA 510(k) device claims.
