# Optical Spectroscopy, Grating Equation, Dispersion & Resolving Power

## Learning aims

Optical spectrometers separate light by wavelength to identify atomic emission lines, characterize fluorescence emission bands and filter cutoffs, and measure Raman vibrational shifts. Rather than relying on glass prism dispersion—which is strongly nonlinear in wavelength—modern Czerny–Turner and echelle spectrographs employ reflection or transmission diffraction gratings. This lesson derives the grating interference equation, angular and reciprocal linear dispersion, free spectral range and order overlap, blaze angle, and the competition between grating-limited resolving power and entrance-slit bandpass.

## Diffraction grating equation and multi-slit interference

A planar diffraction grating consists of $N$ equally spaced grooves (or slits) separated by groove pitch $d = 1 / G$, where $G$ is the groove density (commonly $300$, $600$, or $1200\text{ grooves/mm}$). When a collimated monochromatic beam of wavelength $\lambda$ illuminates the grating at angle of incidence $\theta_i$ relative to the grating normal, the optical path difference between rays diffracted at angle $\theta_m$ from adjacent grooves is $d(\sin\theta_i + \sin\theta_m)$ (sign convention for a reflection grating: $\theta_i$ and $\theta_m$ carry the same sign on the same side of the grating normal; for a transmission grating at normal incidence $\theta_i = 0$, this reduces directly to $d\sin\theta_m = m\lambda$). Constructive interference occurs at integer diffraction orders $m = 0, \pm 1, \pm 2, \ldots$ satisfying the **grating equation**:

$$d(\sin\theta_i + \sin\theta_m) = m\lambda.$$

The $0$th order ($m = 0$, $\theta_0 = -\theta_i$) is pure specular reflection with zero wavelength dispersion. Higher orders spread wavelengths across angle, bounded physically by $|\sin\theta_m| \le 1$, which restricts the maximum observable order to $|m_{\max}| \le (2d)/\lambda$ (or $d/\lambda$ at normal incidence).

For $N$ identical illuminated grooves, the far-field Fraunhofer irradiance multiplies a single-groove diffraction envelope $I_{\mathrm{groove}}(\theta)$ by the sharp $N$-beam interference factor:

$$I(\theta) = I_{\mathrm{groove}}(\theta)\,\left(\frac{\sin(N\gamma)}{\sin\gamma}\right)^2, \qquad \gamma = \frac{\pi d}{\lambda}(\sin\theta_i + \sin\theta).$$

Principal maxima occur where $\gamma = m\pi$, with peak height scaling as $N^2$ and angular half-width to the first adjacent zero shrinking inversely as $1/N$: $\Delta\gamma = \pi/N$. To avoid wasting optical power in the undispersed $0$th order, ruled reflection gratings tilt each groove facet at a **blaze angle** $\theta_B$ so specular reflection off the tilted facet coincides with the desired diffraction order (typically in the Littrow configuration $\theta_i = \theta_m = \theta_B$, where $2d\sin\theta_B = m\lambda_{\mathrm{blaze}}$).

## Derivation: Angular dispersion, linear dispersion, free spectral range, and resolving power

Differentiating the grating equation $d(\sin\theta_i + \sin\theta_m) = m\lambda$ with respect to $\lambda$ at fixed incidence angle $\theta_i$ yields the **angular dispersion**:

$$\mathcal{D}_\theta = \frac{d\theta_m}{d\lambda} = \frac{m}{d\cos\theta_m}.$$

When a focusing mirror or camera lens of focal length $f$ focuses the diffracted beams onto a linear photodiode array or sCMOS detector, the spatial position along the dispersion axis is $x \approx f\theta_m$, giving the **linear dispersion** $dx/d\lambda = f\,\mathcal{D}_\theta$ and its more commonly tabulated inverse, the **reciprocal linear dispersion** (plate factor, in $\text{nm/mm}$):

$$\mathcal{P} = \frac{d\lambda}{dx} = \frac{d\cos\theta_m}{m f}.$$

A detector array with pixel pitch $p_{\mathrm{pix}}$ therefore spans a wavelength increment per pixel of $\delta\lambda_{\mathrm{pix}} = \mathcal{P}\,p_{\mathrm{pix}}$.

### Free spectral range and order overlap

Because the grating equation depends only on the product $m\lambda$, wavelength $\lambda$ in order $m$ diffracts to the **exact same angle** as wavelength $\lambda' = m\lambda / (m + 1)$ in order $m + 1$ (for instance, $600\text{ nm}$ in $m = 1$ overlaps $300\text{ nm}$ in $m = 2$). The largest wavelength span free from overlap by the adjacent order $m + 1$ is the **free spectral range (FSR)**:

$$\Delta\lambda_{\mathrm{FSR}} = \frac{\lambda}{m}$$

(or more precisely $\lambda_{\mathrm{short}}/m$ above a starting short wavelength $\lambda_{\mathrm{short}}$). Whenever a spectrometer covers more than one octave in wavelength ($\lambda_{\max} > 2\lambda_{\min}$), an order-sorting longpass filter must be inserted to prevent second-order UV/blue lines from contaminating first-order red spectra!

### Grating-limited resolving power versus slit-limited bandpass

By Rayleigh's criterion applied to the $N$-slit interference pattern, wavelength $\lambda + \Delta\lambda$ in order $m$ is just resolved from $\lambda$ when its principal maximum ($N\gamma' = N m\pi$) falls on the first adjacent minimum of $\lambda$ ($N\gamma = N m\pi + \pi$), giving $\Delta\gamma / \gamma = 1/(m N)$ and hence the **chromatic resolving power**:

$$\mathcal{R} = \frac{\lambda}{\Delta\lambda_{\min}} = m N = \frac{W(\sin\theta_i + \sin\theta_m)}{\lambda},$$

where $W = N d$ is the **total illuminated width** of the grating. Remarkably, for fixed illuminated width $W$ and diffraction angles, resolving power depends only on the maximum optical path difference $W(\sin\theta_i + \sin\theta_m)$ across the grating, not on groove spacing $d$ separately (finer grooves simply shift the same path difference into lower order $m$ with wider FSR).

In practical spectrographs, however, an entrance slit of physical width $w_s$ (imaged onto the detector with magnification $M_{\mathrm{spec}} \approx 1$) imposes a geometric **slit-limited spectral bandpass**:

$$\Delta\lambda_{\mathrm{slit}} = \mathcal{P}\,w_s = \frac{d\cos\theta_m}{m f}\,w_s.$$

Because throughput scales linearly with $w_s$ (or $w_s^2$ for dual-slit monochromators), spectroscopists routinely operate with $\Delta\lambda_{\mathrm{slit}} > \Delta\lambda_{\mathrm{grating}}$ to preserve SNR, keeping the slit wide enough to collect signal yet narrow enough that $\Delta\lambda_{\mathrm{slit}}$ remains at least $2$–$3$ detector pixels (Nyquist spectral sampling).

## Fully worked example

Analyze a synthetic Czerny–Turner spectrograph using a reflection grating with groove density $G = 1200\text{ mm}^{-1}$ (pitch $d = 1/1200\text{ mm} = 833.33\text{ nm}$), illuminated width $W = 25.0\text{ mm}$, focusing focal length $f = 300.0\text{ mm}$, and normal incidence ($\theta_i = 0$) observing $\lambda = 500.0\text{ nm}$ in first order ($m = 1$).
1. **Diffraction angle $\theta_1$:**
   $$\sin\theta_1 = \frac{m\lambda}{d} = \frac{1 \times 500.0\text{ nm}}{833.33\text{ nm}} = 0.6000 \implies \theta_1 = 36.87^\circ\ (0.6435\text{ rad}), \quad \cos\theta_1 = 0.8000.$$
2. **Angular dispersion and reciprocal linear dispersion:**
   $$\mathcal{D}_\theta = \frac{1}{(833.33\text{ nm})(0.8000)} = 1.500\times 10^{-3}\text{ rad/nm},$$
   $$\mathcal{P} = \frac{d\cos\theta_1}{m f} = \frac{(833.33\text{ nm})(0.8000)}{1 \times 300.0\text{ mm}} = 2.222\text{ nm/mm}.$$
3. **Grating-limited resolution vs. slit-limited bandpass:** The total number of illuminated grooves is $N = W \cdot G = 25.0\text{ mm} \times 1200\text{ mm}^{-1} = 30000$, giving theoretical resolving power
   $$\mathcal{R} = m N = 30000 \implies \Delta\lambda_{\mathrm{grating}} = \frac{500.0\text{ nm}}{30000} = 0.01667\text{ nm}\ (16.7\text{ pm}).$$
   If the entrance slit is opened to $w_s = 50.0\,\mu\text{m} = 0.0500\text{ mm}$ for fluorescence brightness, the slit-limited bandpass is
   $$\Delta\lambda_{\mathrm{slit}} = (2.222\text{ nm/mm})(0.0500\text{ mm}) = 0.1111\text{ nm},$$
   which is $6.7\times$ wider than the diffraction limit! On an array with $p_{\mathrm{pix}} = 10\,\mu\text{m}$ ($0.010\text{ mm}$), each pixel spans $0.0222\text{ nm}$, so the $50\,\mu\text{m}$ slit projects across $5.0$ pixels—comfortably oversampling the instrumental line profile.
4. **Order overlap check:** At the same angle $\theta_1 = 36.87^\circ$, second order ($m = 2$) places $\lambda_2 = 500.0/2 = 250.0\text{ nm}$ onto the identical detector pixel unless blocked by a UV-cutting order-sorting filter.

## Regimes and model breakdown

The ideal grating equation assumes perfectly collimated plane-wave incidence, uniform groove spacing, and negligible stray-light ghosts. Real ruled gratings exhibit periodic ruling errors (Rowland ghosts), polarization-dependent diffraction efficiency anomalies (Wood's anomalies where surface plasmons or passing-off orders create sharp efficiency dips), and astigmatism/coma from off-axis spherical Czerny–Turner mirrors that slightly curve the slit image ("smile") and vary plate factor $\mathcal{P}$ nonlinearly across wide detectors—which is why pixel-to-wavelength calibration requires multi-line polynomial fits rather than blind single-angle linear extrapolation. All grating designs here are synthetic teaching examples and do not represent calibrated laboratory reference spectrometers.
