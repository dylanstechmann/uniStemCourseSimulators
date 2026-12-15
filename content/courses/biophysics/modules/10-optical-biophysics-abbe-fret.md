# Optical Physics in Biology: Abbe Diffraction Limit, Shot-Noise SNR, Beer–Lambert & FRET Ruler

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Diffraction Limit vs. Single-Emitter Localization Precision

Visible-light microscopy is fundamentally bounded by wave diffraction through a circular objective aperture of numerical aperture $\text{NA} = n \sin\theta_{\max}$, where $n$ is the immersion refractive index and $\theta_{\max}$ is the half-angle of collected light. According to **Abbe's diffraction limit**, two point emitters separated laterally by less than $d_{\text{Abbe}}$ cannot be resolved as separate peaks by classical widefield optics:

$$d_{\text{Abbe}} = \frac{\lambda}{2\,\text{NA}}, \qquad d_z \approx \frac{2 n \lambda}{\text{NA}^2}\quad \text{(axial width)}.$$

Notice that *resolution* (separating two closely spaced emitters simultaneously) is distinct from *localization precision* (finding the centroid of a single isolated emitter). If a single fluorophore emits $N$ detected photons over a point-spread-function width $s \approx d_{\text{Abbe}}/2.35$, the Cramér–Rao shot-noise bound scales as $\sigma_{\text{loc}} \approx s / \sqrt{N}$ (ignoring background and pixelation), allowing nanometer-scale centroid fitting when $N \gg 10^3$ photons—the principle underlying single-molecule localization microscopy.

## 2. Photon Shot Noise and Signal-to-Noise Ratio (SNR)

Even in an ideal noiseless detector, discrete photon arrivals follow Poisson statistics: an expected count of $\mu$ photons exhibits intrinsic variance $\sigma^2 = \mu$. Combining signal photons $N_s$, background photons $N_b$ per pixel/ROI, and detector read-noise standard deviation $\sigma_{\text{read}}$ gives the single-frame **signal-to-noise ratio**:

$$\text{SNR} = \frac{N_s}{\sqrt{N_s + N_b + \sigma_{\text{read}}^2}}.$$

In the **shot-noise-limited regime** ($N_s \gg N_b + \sigma_{\text{read}}^2$), $\text{SNR} \approx \sqrt{N_s}$: quadrupling SNR requires sixteen times more excitation exposure or integration time, trading temporal precision against photobleaching.

## 3. Beer–Lambert Absorption and Fluorescence Resonance Energy Transfer (FRET)

When monochromatic light of incident intensity $I_0$ passes through an optically dilute homogeneous solution of molar concentration $c$, path length $\ell$, and molar decadic extinction coefficient $\varepsilon(\lambda)$, absorbance $A$ obeys the **Beer–Lambert law**:

$$A = -\log_{10}\!\left(\frac{I}{I_0}\right) = \varepsilon c \ell.$$

Note that $A = 1.0$ transmits $10\%$ of incident light ($I/I_0 = 0.10$), while $A = 2.0$ transmits only $1\%$; at high absorbance, inner-filter attenuation distorts quantitative fluorescence calibration.

Within a single macromolecule, non-radiative dipole–dipole coupling between an excited donor fluorophore ($D$) and a nearby acceptor chromophore ($A$) transfers energy with rate $k_{\text{FRET}} = \tau_D^{-1} (R_0 / r)^6$. Competing against intrinsic donor decay ($\tau_D^{-1}$), this produces the **Förster FRET efficiency**:

$$E = \frac{k_{\text{FRET}}}{k_{\text{FRET}} + \tau_D^{-1}} = \frac{1}{1 + (r / R_0)^6} = \frac{I_A}{I_A + \gamma_{\text{FRET}} I_D},$$

where $R_0$ is the Förster radius (typically $3\text{–}7\text{ nm}$, at which $E = 0.50$) and $\gamma_{\text{FRET}}$ corrects for differential quantum yield and detection efficiency. Because $E$ depends on $(r/R_0)^6$, FRET acts as a sharp spectroscopic ruler between roughly $0.5\,R_0$ and $1.5\,R_0$, and inverts to distance via $r = R_0 \left(\frac{1 - E}{E}\right)^{1/6}$.

## 4. Worked Example: Synthetic Optical Resolution, SNR, and FRET Distance

Consider a synthetic single-molecule imaging model `SynthOpt-10` using wavelength $\lambda = 520\text{ nm}$, objective $\text{NA} = 1.30$, donor/acceptor Förster radius $R_0 = 5.40\text{ nm}$ (assuming $\gamma_{\text{FRET}} = 1.0$, isotropic orientation factor $\kappa^2 = 2/3$), and ROI photon counts $N_s = 900$, $N_b = 64$, $\sigma_{\text{read}} = 6.0$.

1. **Abbe lateral diffraction limit:** $d_{\text{Abbe}} = \frac{520}{2 \times 1.30} = 200.0\text{ nm}$.
2. **Single-frame SNR:** $\text{SNR} = \frac{900}{\sqrt{900 + 64 + 36}} = \frac{900}{\sqrt{1000}} = \frac{900}{31.623} = 28.46$.
3. **FRET distance inversion:** If corrected acceptor/donor intensities give $I_A = 640$ and $I_D = 160$, then $E = \frac{640}{640 + 160} = 0.800$, and:
   $$r = 5.40 \left(\frac{1 - 0.800}{0.800}\right)^{1/6} = 5.40 (0.25)^{1/6} = 5.40 \times 0.79370 = 4.286\text{ nm}.$$

## 5. Model Assumptions and Boundaries

Abbe scaling assumes uniform incoherent illumination without super-resolution depletion or structured patterns; Beer–Lambert fails under scattering turbidity, aggregation, or high optical density; and FRET inversion requires knowing $\gamma_{\text{FRET}}$, spectral crosstalk, and the orientation factor $\kappa^2$ (rigidly oriented dyes can shift $R_0$ substantially). All parameters are synthetic teaching models; no microscope alignment procedure or clinical diagnostic device claim is supplied.
