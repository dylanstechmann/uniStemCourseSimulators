# Optical Sectioning: Confocal Pinholes, Light-Sheet (SPIM) & Two-Photon Concepts

## Learning aims

In a thick fluorescent specimen (such as a $50\,\mu\text{m}$ synthetic hydrogel or multicellular tissue phantom), widefield epifluorescence excites fluorophores throughout the entire illumination double-cone above and below the focal plane. Every out-of-focus plane sends the same integrated photon flux onto the camera as the in-focus plane, burying crisp focal structures inside a bright blurry haze. This lesson derives the physical mechanisms and quantitative trade-offs of the three pillars of **optical sectioning**: confocal laser scanning microscopy (CLSM), light-sheet fluorescence microscopy (SPIM), and two-photon excitation microscopy (2PE).

## Why widefield microscopy lacks optical sectioning

Consider a uniform horizontal sheet of fluorophores at axial defocus $z$ from the focal plane. Under widefield illumination, the beam cross-sectional area grows as $A(z) \propto z^2$, so the excitation irradiance falls as $I(z) \propto 1/z^2$. Simultaneously, the number of excited fluorophores within the beam grows as $A(z) \propto z^2$. The two factors cancel identically: every defocus plane emits the **exact same integrated total fluorescence power** into the objective! Although blurred over a larger disk on the camera, out-of-focus light from many planes sums linearly into an overwhelming background $B$ that crushes contrast and inflates shot noise ($\sqrt{S + B}$).

## Derivation: Confocal pinhole sizing, light-sheet SPIM trade-offs, and two-photon quadratic confinement

### 1. Confocal laser scanning microscopy (CLSM)

Marvin Minsky's confocal microscope illuminates only one diffraction-limited spot at a time and places a small physical **pinhole** in a conjugate image plane directly in front of a point detector (PMT or HyD). Light emitted from the focal plane focuses tightly through the pinhole, while light from defocus plane $z$ arrives as a wide defocused disk of radius proportional to $|z|$, so only the tiny fraction passing the pinhole reaches the detector—causing integrated signal from a uniform fluorescent plane to fall off rapidly as $\sim 1/z^2$!

Pinhole size is standardized in **Airy units (AU)**, where $1\text{ AU}$ equals the diameter of the first dark ring of the emission Airy disk in the pinhole plane:

$$d_{\mathrm{AU}} = M_{\mathrm{pin}}\,\frac{1.22\,\lambda_{\mathrm{em}}}{\mathrm{NA}},$$

with $M_{\mathrm{pin}}$ the total magnification from specimen to pinhole plane. Back-projected to the specimen plane, $1\text{ AU} = 1.22\,\lambda_{\mathrm{em}}/\mathrm{NA}$.
- In the idealized limit of an infinitesimally small pinhole ($d_{\mathrm{pin}} \to 0$), the effective confocal PSF is the **product** of excitation and emission PSFs:
  $$\mathrm{PSF}_{\mathrm{conf}}(\mathbf{r}) = \mathrm{PSF}_{\mathrm{ex}}(\mathbf{r})\,\mathrm{PSF}_{\mathrm{em}}(\mathbf{r}) \approx [\mathrm{PSF}(\mathbf{r})]^2.$$
  Squaring a Gaussian PSF narrows its FWHM by $\sqrt{2} \approx 1.41\times$ laterally (from $\approx 0.51\lambda/\mathrm{NA}$ toward $\approx 0.37\lambda/\mathrm{NA}$) and suppresses Airy sidelobes quadratically—at the prohibitive cost of rejecting almost all photons!
- Therefore practical confocal microscopy sets the pinhole near **$1.0\text{ AU}$** (transmitting $\sim 84\%$ of focal Airy energy while rejecting most out-of-focus haze). At $1\text{ AU}$, the approximate confocal axial sectioning FWHM is
  $$\mathrm{FWHM}_{z,\mathrm{conf}} \approx \frac{1.4\,n\,\lambda_{\mathrm{em}}}{\mathrm{NA}^2}$$
  (roughly $30\%$ tighter than widefield depth of field, and with true out-of-focus background rejection). However, note the crucial limitation of single-photon confocal scanning: **excitation light still illuminates and photobleaches the entire double-cone above and below focus** on every slice of a $z$-stack!

### 2. Light-sheet fluorescence microscopy (SPIM)

Selective-plane illumination microscopy (SPIM / light-sheet) solves photobleaching by decoupling illumination and detection onto **two orthogonal optical axes**. A cylindrical lens or scanned low-NA illumination objective forms a thin sheet of light lying solely in the focal plane of a perpendicular high-NA detection objective, captured simultaneously across millions of pixels on an sCMOS camera.

Modeling the light sheet as a focused Gaussian beam of waist $w_0$ along the detection axis ($z$) propagating across the specimen ($x$), the sheet thickness ($\mathrm{FWHM}_{\mathrm{sheet}} = \sqrt{2\ln 2}\,w_0 \approx 1.177\,w_0$, or $1/e^2$ full thickness $2 w_0$) directly sets optical sectioning thickness, while the **useful uniform field of view** along $x$ is the confocal parameter $b = 2 z_R$:

$$\mathrm{FOV}_{\mathrm{SPIM}} = 2 z_R = \frac{2\pi n\,w_0^2}{\lambda_{\mathrm{ex}}}.$$

This produces the fundamental **Gaussian light-sheet trade-off**: thinning the sheet by a factor of $2$ shrinks the uniform field of view by a factor of $4$! Because only the imaged slice is illuminated at any instant, acquiring a $100$-slice $z$-stack exposes each fluorophore to roughly $100\times$ less photobleaching energy than widefield or single-photon confocal microscopy.

### 3. Two-photon excitation microscopy (2PE)

In two-photon microscopy (Göppert-Mayer 1931; Denk, Strickler & Webb 1990), a fluorophore absorbs **two** lower-energy near-infrared (NIR) photons ($\lambda_{\mathrm{2P}} \approx 2\lambda_{\mathrm{1P}}$, e.g., $920\text{ nm}$ instead of $460\text{ nm}$) nearly simultaneously (within $\sim 10^{-16}\text{ s}$) via a virtual intermediate state. The instantaneous absorption probability scales with the **square of excitation irradiance**, $P_{\mathrm{2P}} \propto I^2(\mathbf{r})$.

Integrating $I^2(z) \propto (1/z^2)^2 = 1/z^4$ over the beam area $A(z) \propto z^2$ gives integrated plane excitation scaling as $1/z^2$: **excitation itself is intrinsically confined to the focal volume**, achieving optical sectioning and out-of-focus bleaching suppression *without needing a detection pinhole*! Even scattered emission photons emerging from deep inside turbid specimens ($300$–$800\,\mu\text{m}$ deep, aided by lower Rayleigh/Mie scattering of NIR light) can be collected directly onto a large-area non-descanned PMT.

To achieve usable $I^2$ rates at safe average optical power $P_{\mathrm{avg}}$, 2PE uses ultrashort mode-locked pulsed lasers of pulse duration $\tau_p$ (e.g., $100\text{ fs} = 1.0\times 10^{-13}\text{ s}$) and repetition rate $f_{\mathrm{rep}}$ (e.g., $80\text{ MHz} = 8.0\times 10^{7}\text{ Hz}$). The duty cycle is $D = f_{\mathrm{rep}}\tau_p$, so peak pulse power is $P_{\mathrm{peak}} = P_{\mathrm{avg}} / D$. Because time-averaged two-photon rate scales as $\langle P(t)^2 \rangle = D\,P_{\mathrm{peak}}^2 = P_{\mathrm{avg}}^2 / D$, pulsing boosts the two-photon fluorescence rate over a continuous-wave beam of identical average power by the **pulsed enhancement factor**

$$G_{\mathrm{2P}} = \frac{1}{f_{\mathrm{rep}}\,\tau_p}.$$

## Fully worked example

1. **Confocal pinhole sizing:** A synthetic confocal microscope uses a $60\times$ oil objective ($n = 1.515$, $\mathrm{NA} = 1.40$) imaging $\lambda_{\mathrm{em}} = 520\text{ nm}$ with total magnification $M_{\mathrm{pin}} = 60$ to the pinhole plane.
   - $1\text{ AU}$ back-projected diameter: $1.22 \times 520 / 1.40 = 453.1\text{ nm}$.
   - Physical $1\text{ AU}$ pinhole diameter: $d_{\mathrm{AU}} = 60 \times 453.1\text{ nm} = 27189\text{ nm} = 27.19\,\mu\text{m}$.
   - Approximate $1\text{ AU}$ axial sectioning FWHM:
     $$\mathrm{FWHM}_{z,\mathrm{conf}} \approx \frac{1.4(1.515)(520\text{ nm})}{1.40^2} = \frac{1102.9}{1.96} = 562.7\text{ nm}.$$
2. **Light-sheet SPIM field of view:** A synthetic water-immersion SPIM sheet ($n = 1.33$, $\lambda_{\mathrm{ex}} = 488\text{ nm} = 0.488\,\mu\text{m}$) is focused to waist $w_0 = 2.00\,\mu\text{m}$ ($\mathrm{FWHM}_{\mathrm{sheet}} = 2.35\,\mu\text{m}$). Its uniform confocal field of view is
   $$\mathrm{FOV}_{\mathrm{SPIM}} = \frac{2\pi(1.33)(2.00\,\mu\text{m})^2}{0.488\,\mu\text{m}} = 68.50\,\mu\text{m}.$$
   Halving the waist to $w_0 = 1.00\,\mu\text{m}$ doubles axial sharpness but compresses the uniform field of view to just $17.13\,\mu\text{m}$.
3. **Two-photon pulsed gain:** For a synthetic pulsed beam with $\tau_p = 100\text{ fs} = 1.0\times 10^{-13}\text{ s}$ and $f_{\mathrm{rep}} = 80\text{ MHz} = 8.0\times 10^{7}\text{ Hz}$, the duty cycle is $D = (8.0\times 10^{7})(1.0\times 10^{-13}) = 8.0\times 10^{-6}$, delivering a two-photon fluorescence enhancement factor of
   $$G_{\mathrm{2P}} = \frac{1}{8.0\times 10^{-6}} = 1.25\times 10^{5}$$
   relative to a continuous-wave beam of identical average power!

## Regimes and model breakdown

Real confocal axial resolution depends strongly on pinhole diameter (widening past $1\text{ AU}$ rapidly loses axial sectioning back toward widefield) and spherical aberration from sample refractive-index mismatch. In SPIM, orthogonal mounting constrains sample geometry and scattering stripes create striping shadows across the field. In two-photon microscopy, doubling the excitation wavelength actually *widens* the individual excitation focal spot relative to single-photon blue excitation (partially offset by $I^2$ squaring), and ultrashort pulses broaden via group-velocity dispersion inside thick objective glass unless pre-chirped. High peak intensities can also trigger nonlinear plasma/thermal photodamage. All laser pulse parameters and sectioning layouts here are synthetic teaching models and do not authorize physical femtosecond/confocal laser operation or biological tissue experiments.
