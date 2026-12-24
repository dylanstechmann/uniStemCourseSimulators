# Wave Superposition, Temporal Coherence & Michelson/Fabry–Pérot Interferometry

## Learning aims

Geometrical optics fails whenever path-length differences approach or lie within a source's coherence length, because optical fields add as complex amplitudes rather than scalar intensities. This lesson builds quantitative interferometry from Maxwell's wave superposition: two-beam interference visibility, temporal coherence length and spectral bandwidth, Michelson displacement and refractive-index sensing, and multiple-beam Fabry–Pérot Airy transmission, finesse, free spectral range, and resolving power.

## Complex superposition, fringe visibility, and temporal coherence

Represent a quasi-monochromatic scalar electric field component at observation point $\mathbf{r}$ as the real part of a complex analytic signal $E(\mathbf{r}, t) = \mathrm{Re}\{\tilde{E}(\mathbf{r}) e^{-i\omega t}\}$. Optical detectors respond to time-averaged irradiance $I \propto \langle |E|^2 \rangle = \frac{1}{2}|\tilde{E}|^2$ (dropping constant impedance factors $\varepsilon_0 c$). When two mutually coherent beams of irradiances $I_1$ and $I_2$ superpose with relative phase difference $\Delta\phi = k_0\,\mathrm{OPD}$, the resultant irradiance is

$$I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,|\gamma_{12}(\tau)|\cos(\Delta\phi + \alpha_{12}),$$

where $|\gamma_{12}(\tau)| \in [0, 1]$ is the magnitude of the complex degree of temporal coherence at delay $\tau = \mathrm{OPD}/c$. For ideal monochromatic sources ($|\gamma_{12}| = 1$) with equal beam irradiances ($I_1 = I_2 = I_0$), this simplifies to $I = 4 I_0 \cos^2(\Delta\phi / 2)$.

Michelson's **fringe visibility** (contrast) quantifies modulation depth:

$$V = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}} = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2}\,|\gamma_{12}(\tau)|.$$

Visibility drops below unity either from unbalanced beam intensities ($I_1 \ne I_2$) or from partial coherence ($|\gamma_{12}(\tau)| < 1$). By the Wiener–Khinchin theorem, the temporal coherence function $\gamma(\tau)$ is the normalized Fourier transform of the source power spectral density $S(\nu)$. For a source with center wavelength $\lambda_0$ and spectral bandwidth $\Delta\lambda$ ($\Delta\nu = c\,\Delta\lambda / \lambda_0^2$), the characteristic coherence time is $\tau_c \sim 1/\Delta\nu$ and the **coherence length** is

$$L_c = c\tau_c \approx \frac{\lambda_0^2}{\Delta\lambda}$$

(with an exact prefactor depending on spectral lineshape: $\frac{2\ln 2}{\pi}\frac{\lambda_0^2}{\Delta\lambda_{\mathrm{FWHM}}} \approx 0.44\,\lambda_0^2/\Delta\lambda_{\mathrm{FWHM}}$ for a Gaussian spectrum, or $0.318\,\lambda_0^2/\Delta\lambda_{\mathrm{FWHM}}$ for a Lorentzian spectrum). Broadband LEDs and halogen lamps exhibit short coherence lengths of a few micrometers—ideal for eliminating speckle in microscopy and enabling axial gating in optical coherence tomography (OCT)—whereas single-frequency stabilized lasers achieve coherence lengths from meters to kilometers.

## Michelson interferometry

In a Michelson interferometer, a 50/50 beamsplitter divides an incident wave into two orthogonal arms of physical lengths $L_1$ and $L_2$. Because each beam traverses its arm twice, the round-trip optical path difference is $\mathrm{OPD} = 2(n_2 L_2 - n_1 L_1)$. Moving one mirror by $\Delta L$ shifts the OPD by $2\Delta L$ (in air, $n \approx 1$), causing $m$ bright fringes to cross the detector where

$$2\,\Delta L = m\,\lambda_0 \implies \Delta L = \frac{m\,\lambda_0}{2}.$$

Equivalently, inserting a transparent gas cell or thin film of physical thickness $t$ and index $n$ into one arm increases the round-trip OPD by $2(n - 1)t$, shifting the fringe pattern by $m = 2(n - 1)t / \lambda_0$. Notice that integer fringe counting alone cannot resolve absolute $m$ across a discontinuous step without white-light (short-coherence) zero-OPD referencing or dual-wavelength phase unwrapping.

## Derivation: Multiple-beam Fabry–Pérot Airy function and resolving power

A Fabry–Pérot etalon consists of two parallel, highly reflective mirrors of intensity reflectance $R$ (and transmittance $T = 1 - R$, assuming lossless coatings) separated by optical spacing $n d$. An incident plane wave at internal angle $\theta$ generates an infinite geometric series of transmitted partial waves, each delayed in round-trip phase by

$$\delta = \frac{4\pi n d \cos\theta}{\lambda}.$$

With amplitude reflection coefficient $r$ ($|r|^2 = R$) and transmission $t$ ($|t|^2 = T$), the transmitted complex amplitude sums to

$$\tilde{E}_t = \tilde{E}_0\,T\sum_{p=0}^{\infty} \left(R\,e^{i\delta}\right)^p = \tilde{E}_0\,\frac{T}{1 - R\,e^{i\delta}}.$$

Taking the squared modulus yields the **Airy transmission function**:

$$\mathcal{T}(\delta) = \frac{I_t}{I_0} = \frac{(1 - R)^2}{(1 - R)^2 + 4R\sin^2(\delta/2)} = \frac{1}{1 + F\sin^2(\delta/2)}, \qquad F = \frac{4R}{(1 - R)^2},$$

where $F$ is the **coefficient of finesse**. Transmission reaches unity whenever $\delta = 2\pi m$ ($2 n d \cos\theta = m\lambda$). Near a resonance peak $\delta = 2\pi m + \epsilon$ ($\epsilon \ll 1$), setting $\mathcal{T} = 1/2$ gives $F(\epsilon/2)^2 \approx 1$, so the full width at half maximum in phase is $\Delta\delta_{\mathrm{FWHM}} \approx 4/\sqrt{F} = 2(1 - R)/\sqrt{R}$. The **finesse** $\mathcal{F}$ is the ratio of fringe spacing ($2\pi$) to fringe FWHM:

$$\mathcal{F} = \frac{2\pi}{\Delta\delta_{\mathrm{FWHM}}} = \frac{\pi\sqrt{R}}{1 - R}.$$

Adjacent longitudinal modes separated by $\Delta m = 1$ define the **free spectral range (FSR)**:

$$\Delta\nu_{\mathrm{FSR}} = \frac{c}{2 n d \cos\theta}, \qquad \Delta\lambda_{\mathrm{FSR}} = \frac{\lambda^2}{2 n d \cos\theta}.$$

Because the resolvable spectral linewidth is $\delta\nu_{\mathrm{FWHM}} = \Delta\nu_{\mathrm{FSR}} / \mathcal{F}$, the chromatic **resolving power** in interference order $m = 2 n d \cos\theta / \lambda$ is

$$\mathcal{R} = \frac{\lambda}{\delta\lambda_{\mathrm{FWHM}}} = m\,\mathcal{F}.$$

Thus a compact $d = 5\text{ mm}$ air-spaced etalon ($m \approx 20000$ at $500\text{ nm}$) with finesse $\mathcal{F} = 50$ achieves $\mathcal{R} \approx 10^6$, rivaling meter-scale diffraction gratings for narrow-band laser-line spectroscopy—at the cost of a small FSR requiring pre-filtering to prevent order overlap.

## Fully worked example

Consider a synthetic air-spaced Fabry–Pérot etalon ($n = 1.00$, normal incidence $\theta = 0$) with mirror spacing $d = 2.50\text{ mm}$ and lossless intensity reflectance $R = 0.90$ operating near $\lambda_0 = 500.0\text{ nm}$.
1. **Free spectral range:**
   $$\Delta\nu_{\mathrm{FSR}} = \frac{2.9979\times 10^{8}\text{ m/s}}{2(1.00)(2.50\times 10^{-3}\text{ m})} = 5.996\times 10^{10}\text{ Hz} = 59.96\text{ GHz},$$
   $$\Delta\lambda_{\mathrm{FSR}} = \frac{(500.0\text{ nm})^2}{2(2.50\times 10^{6}\text{ nm})} = \frac{2.50\times 10^{5}}{5.00\times 10^{6}} = 0.0500\text{ nm}.$$
2. **Coefficient of finesse and reflective finesse:**
   $$F = \frac{4(0.90)}{(1 - 0.90)^2} = \frac{3.60}{0.01} = 360, \qquad \mathcal{F} = \frac{\pi\sqrt{0.90}}{0.10} = 29.80.$$
3. **Interference order and minimum resolvable wavelength separation:**
   $$m = \frac{2 d}{\lambda_0} = \frac{5.00\times 10^{6}\text{ nm}}{500.0\text{ nm}} = 10000, \qquad \mathcal{R} = m\mathcal{F} = 2.980\times 10^{5},$$
   $$\delta\lambda_{\mathrm{FWHM}} = \frac{\Delta\lambda_{\mathrm{FSR}}}{\mathcal{F}} = \frac{0.0500\text{ nm}}{29.80} = 1.678\times 10^{-3}\text{ nm}\ (1.68\text{ pm}).$$

Meanwhile, in a synthetic Michelson interferometer illuminated at $\lambda_0 = 632.8\text{ nm}$, translating one mirror until $m = 400$ bright fringes cross a photodiode corresponds to a physical mirror displacement $\Delta L = m\lambda_0 / 2 = 400 \times 632.8 / 2 = 1.2656\times 10^{5}\text{ nm} = 126.56\,\mu\text{m}$. If the same interferometer illuminates an LED at $\lambda_0 = 550\text{ nm}$ with $\Delta\lambda = 25\text{ nm}$, the approximate coherence length $L_c \approx \lambda_0^2/\Delta\lambda = 12.1\,\mu\text{m}$ means visibility vanishes once mirror mismatch $|\Delta L|$ exceeds about $6\,\mu\text{m}$.

## Regimes and model breakdown

Ideal Airy theory assumes perfectly flat, parallel, lossless mirrors and a collimated beam of infinite aperture. Real etalons suffer mirror surface roughness ($\mathcal{F}_{\mathrm{flatness}} \approx \lambda / (2\delta_{\mathrm{rms}})$), coating absorption $A$ (reducing peak transmission by $[T/(1-R)]^2 = [1 - A/(1-R)]^2$), and finite-aperture walk-off, so effective finesse combines inversely in quadrature: $\mathcal{F}_{\mathrm{eff}}^{-2} = \mathcal{F}_R^{-2} + \mathcal{F}_{\mathrm{flat}}^{-2} + \mathcal{F}_{\mathrm{ap}}^{-2}$. Similarly, Michelson fringe counting assumes stable air refractive index (thermal and barometric drift shifts $n_{\mathrm{air}}$ by roughly $10^{-6}\text{ K}^{-1}$) and stationary mechanical mounts. All interferometers here are synthetic teaching models and do not constitute laser-safety instructions or traceable dimensional metrology calibration.
