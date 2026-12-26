# Nuclear Emission Tomography: PET $511\ \mathrm{keV}$ Coincidence Lines of Response, Randoms/Scatter & Attenuation Correction

## Learning aims

Whereas X-ray CT illuminates an inert phantom externally to map structural attenuation $\mu(x, y)$, emission tomography maps the 3D spatial distribution of an internal positron-emitting tracer concentration inside a synthetic NEMA-style calibration phantom. Single-photon emission computed tomography (SPECT) relies on thick absorptive lead mechanical collimators that discard over $99.9\%$ of emitted gamma photons simply to infer arrival direction. Positron emission tomography (PET) achieves roughly two orders of magnitude higher geometric sensitivity through an elegant kinematic principle: **electronic coincidence collimation**. When an emitted positron slows down and annihilates with an ambient electron, conservation of energy and momentum produces two $511\ \mathrm{keV}$ annihilation photons flying back-to-back ($180^\circ$ apart), constraining the emission site along a straight **line of response (LOR)** connecting two opposing detector crystals firing within a few nanoseconds! This lesson focuses specifically on tomographic PET coincidence physics (distinct from single-detector nuclear counting or MCA spectroscopy): depth-independent total-chord attenuation correction $e^{-\mu D}$, accidental random coincidence rates $R_{\mathrm{rand}} = 2\tau S_1 S_2$, scatter and noise-equivalent count rate ($\mathrm{NECR}$), time-of-flight (TOF) along-LOR localization $\Delta x_{\mathrm{TOF}} = c_0\Delta t / 2$, and ring-diameter photon non-collinearity resolution limits.

Every PET ring geometry, count rate, and water-phantom cylinder analyzed here is strictly a `synthetic-original` educational physics simulation from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, providing zero radiopharmaceutical handling instructions, zero human imaging or patient dosimetry protocols, and zero nuclear-regulatory or FDA 510(k) authorization.

## Annihilation kinematics and electronic coincidence lines of response

Inside a synthetic water phantom doped with a simulated positron emitter, an emitted positron ($e^+$) loses kinetic energy via ionization over a millimeter-scale **positron range** before annihilating with a nearly stationary atomic electron ($e^-$). Converting the combined rest mass of both particles ($2 m_e c_0^2 = 1.022\ \mathrm{MeV}$) into electromagnetic radiation while conserving linear momentum ($\mathbf{p}_{\mathrm{tot}} \approx \mathbf{0}$) spawns **two opposing $511.0\ \mathrm{keV}$ photons** traveling approximately $180^\circ$ apart.

A cylindrical PET phantom scanner surrounds the water cylinder with a closed ring of scintillation detector blocks of diameter $D_{\mathrm{ring}}$. Whenever two opposing detectors register $511\ \mathrm{keV}$ events within a narrow electronic coincidence timing window $\pm\tau$ (full window $2\tau \approx 4\text{–}10\ \mathrm{ns}$), the scanner records a valid coincidence along the straight **line of response (LOR)** joining those two crystal faces—eliminating absorptive lead collimators completely! Sorting all recorded LORs by radial offset $s$ and azimuthal angle $\theta$ generates a 2D emission sinogram ready for filtered back-projection (Module 2) or Poisson maximum-likelihood iterative reconstruction (MLEM/OSEM).

## Derivation: depth-independent attenuation, randoms/NECR, TOF-PET & non-collinearity

First prove PET's most remarkable mathematical advantage over SPECT: **depth-independent attenuation correction along every LOR**. Consider an annihilation occurring at unknown position $x_1$ along a chord of total length $D = x_1 + x_2$ through a uniform water phantom having $511\ \mathrm{keV}$ linear attenuation coefficient $\mu_{511} = 0.0960\ \mathrm{cm}^{-1}$ (nearly half of $70\ \mathrm{keV}$ water attenuation!). For a true coincidence to register, **both** photons must escape along their respective half-chords $x_1$ and $x_2$ without photoelectric or Compton interaction. Assuming independent survival along opposite directions:

$$
P_{\mathrm{surv}} = P_1\,P_2 = e^{-\mu_{511} x_1}\,e^{-\mu_{511} x_2} = e^{-\mu_{511}(x_1 + x_2)} = e^{-\mu_{511} D}.
$$

For an inhomogeneous phantom $\mu(x, y)$ measured via a paired CT attenuation map (scaled to $511\ \mathrm{keV}$), the survival factor generalizes to the Radon exponent along the entire LOR:

$$
P_{\mathrm{surv}}(\mathrm{LOR}) = \exp\!\left(-\int_{\mathrm{LOR}} \mu_{511}(\ell)\,d\ell\right), \qquad \mathrm{ACF}(\mathrm{LOR}) = \frac{1}{P_{\mathrm{surv}}(\mathrm{LOR})} = \exp\!\left(+\int_{\mathrm{LOR}} \mu_{511}(\ell)\,d\ell\right).
$$

Because $x_1$ cancels identically out of $x_1 + x_2 = D$, each measured LOR sinogram bin simply multiplies by its exact **attenuation correction factor** $\mathrm{ACF}(\mathrm{LOR})$ *before* tomographic reconstruction—something impossible in single-photon SPECT where attenuation depends nonlinearly on unknown emission depth!

Next analyze the three classes of coincidence events recorded inside the electronic coincidence window $2\tau$:
1. **True coincidences ($T$):** Both $511\ \mathrm{keV}$ photons originate from the same annihilation and reach opposing crystals unscattered. $T$ scales linearly with phantom activity $A$ (before dead time).
2. **Scattered coincidences ($S$):** At least one photon undergoes Compton scattering inside the water phantom, losing energy and bending onto a wrong detector crystal, creating a broad low-frequency hazy background unless rejected by narrow energy windows (e.g., $435\text{–}650\ \mathrm{keV}$) and model-based scatter subtraction. $S$ also scales linearly with activity $A$.
3. **Random (accidental) coincidences ($R$):** Two completely unrelated annihilations each lose one photon while sending their remaining single photons into opposing crystals within window $2\tau$. If detector 1 sees uncorrelated singles rate $S_1$ and detector 2 sees singles rate $S_2$ ($\tau S \ll 1$), the probability that a photon hits detector 2 inside interval $[-\tau, +\tau]$ around any hit in detector 1 is $2\tau S_2$, giving exact **accidental random coincidence rate**:
   $$
   R_{\mathrm{rand}} = 2\,\tau\,S_1\,S_2.
   $$

Notice the critical scaling divergence! Because singles rates $S_1$ and $S_2$ both scale linearly with phantom activity $A$, randoms grow **quadratically** ($R_{\mathrm{rand}} \propto A^2$) while trues grow only **linearly** ($T \propto A$). Even if mean scatter and mean randoms are subtracted from the sinogram, their Poisson counting variances still add irreversibly to total projection noise! Quantifying effective statistical quality via an ideal scatter-free, randoms-free equivalent true count rate defines the **Noise-Equivalent Count Rate ($\mathrm{NECR}$)**:

$$
\mathrm{NECR} = \frac{T^2}{T + S + k\,R},
$$

where $k = 1$ for smooth (delayed-window variance-reduced or singles-based) randoms estimation and $k = 2$ for direct noisy delayed-window subtraction (whose variance doubles randoms noise). Because the denominator grows as $A^2$ at high activity while $T^2$ grows as $A^2$ (and drops under detector dead time), $\mathrm{NECR}(A)$ rises, reaches a distinct peak, and then falls—proving why cranking phantom activity ever higher eventually **degrades** PET image SNR!

Now derive **Time-of-Flight (TOF) PET localization**. Suppose fast scintillation crystals and timing electronics measure the arrival-time difference $\Delta t = t_2 - t_1$ between the two $511\ \mathrm{keV}$ photons with coincidence timing resolution $\Delta t_{\mathrm{FWHM}}$. Shifting the annihilation point along the LOR by distance $\Delta x$ shortens one photon path by $\Delta x$ and lengthens the opposite path by $\Delta x$, changing path-length difference by $2\Delta x = c_0\Delta t$. Therefore, timing uncertainty $\Delta t_{\mathrm{FWHM}}$ confines the annihilation along the LOR to spatial Gaussian uncertainty:

$$
\Delta x_{\mathrm{TOF}} = \frac{c_0\,\Delta t_{\mathrm{FWHM}}}{2}.
$$

Even when $\Delta x_{\mathrm{TOF}}$ (tens of millimeters) is coarser than crystal spatial resolution ($\sim 4\ \mathrm{mm}$), restricting back-projection noise along each LOR from full phantom diameter $D$ down to $\Delta x_{\mathrm{TOF}}$ boosts effective reconstructed SNR roughly as $\mathrm{SNR}_{\mathrm{TOF}} / \mathrm{SNR}_{\mathrm{non\text{-}TOF}} \approx \sqrt{D / \Delta x_{\mathrm{TOF}}}$!

Finally, inspect **physical spatial resolution limits** unique to PET: because the annihilating electron–positron pair carries slight residual thermal momentum, the two photons deviate from exact $180^\circ$ by $\pm 0.25^\circ$ FWHM (**photon non-collinearity**). Across a ring of diameter $D_{\mathrm{ring}}$, angular error $\Delta\theta \approx 0.0044\ \mathrm{rad}$ at center radius $R_{\mathrm{ring}} = D_{\mathrm{ring}} / 2$ introduces geometric LOR blur:

$$
\mathrm{FWHM}_{\mathrm{nc}} = 0.0022\,D_{\mathrm{ring}} = 0.0044\,R_{\mathrm{ring}},
$$

which adds in quadrature with detector crystal width ($d_{\mathrm{cryst}}/2$) and isotope positron range—meaning larger ring diameters strictly **worsen** non-collinearity blur!

## Fully worked example

Evaluate five synthetic NEMA-style water-phantom PET ring calculations ($\mu_{511} = 0.0960\ \mathrm{cm}^{-1}$, $c_0 = 2.99792 \times 10^8\ \mathrm{m/s}$):

1. **Depth-independent total-chord coincidence survival ($D = 20.0\ \mathrm{cm}$ vs. $15.0\ \mathrm{cm}$):**
   For a $20.0\ \mathrm{cm}$ water cylinder, $\mu_{511} D = (0.0960)(20.0) = 1.920$, yielding coincidence survival:
   $$
   100\,P_{\mathrm{surv}}(20.0\ \mathrm{cm}) = 100\,e^{-1.920} = 14.66\% \qquad (\mathrm{ACF} = e^{+1.920} = 6.821),
   $$
   identically whether the source sits at the exact center ($x_1 = x_2 = 10\ \mathrm{cm}$) or $1\ \mathrm{cm}$ from the wall ($x_1 = 1\ \mathrm{cm}, x_2 = 19\ \mathrm{cm}$)! In a smaller $15.0\ \mathrm{cm}$ phantom, survival climbs to $100\,e^{-1.440} = 23.69\%$.

2. **Accidental random coincidence rate ($S_1 = 2.00 \times 10^5\ \mathrm{cps}$, $S_2 = 2.50 \times 10^5\ \mathrm{cps}$, $\tau = 4.00\ \mathrm{ns}$):**
   With full coincidence window $2\tau = 8.00 \times 10^{-9}\ \mathrm{s}$:
   $$
   R_{\mathrm{rand}} = (8.00 \times 10^{-9}\ \mathrm{s})(2.00 \times 10^5\ \mathrm{s}^{-1})(2.50 \times 10^5\ \mathrm{s}^{-1}) = 400.0\ \mathrm{cps}.
   $$

3. **TOF-PET spatial localization ($\Delta t_{\mathrm{FWHM}} = 300.0\ \mathrm{ps} = 3.00 \times 10^{-10}\ \mathrm{s}$):**
   $$
   \Delta x_{\mathrm{TOF}} = \frac{(2.99792 \times 10^8\ \mathrm{m/s})(3.00 \times 10^{-10}\ \mathrm{s})}{2} = 0.04497\ \mathrm{m} = 44.97\ \mathrm{mm}.
   $$
   Across a $200\ \mathrm{mm}$ water phantom, $45\ \mathrm{mm}$ TOF localization improves effective SNR by roughly $\sqrt{200 / 45} \approx 2.1\times$ (a $4.4\times$ effective count gain!).

4. **Phantom NECR ($T = 60.0\ \mathrm{kHz}$, $S = 20.0\ \mathrm{kHz}$, $R = 20.0\ \mathrm{kHz}$, smooth randoms $k = 1$):**
   $$
   \mathrm{NECR} = \frac{60.0^2}{60.0 + 20.0 + 20.0} = \frac{3600}{100.0} = 36.00\ \mathrm{kHz}.
   $$

5. **Photon non-collinearity resolution blur ($D_{\mathrm{ring}} = 800.0\ \mathrm{mm}$):**
   $$
   \mathrm{FWHM}_{\mathrm{nc}} = 0.0022(800.0\ \mathrm{mm}) = 1.760\ \mathrm{mm}.
   $$
   In a compact $150\ \mathrm{mm}$ preclinical phantom ring, $\mathrm{FWHM}_{\mathrm{nc}}$ shrinks to just $0.33\ \mathrm{mm}$!

## Regimes and model breakdown

Three realistic effects modify idealized PET ring equations:

- **Depth-of-interaction (DOI) radial parallax blur:** Off-center LORs strike cylindrical detector crystals at oblique angles, penetrating variable crystal depths and blurring radial spatial resolution near the edge of the phantom FOV unless dual-layer DOI detectors are modeled.
- **High-activity paralyzable/non-paralyzable dead time:** Above peak NECR, pulse pile-up causes true coincidence rate $T$ to saturate or bend downward while randoms continue climbing.
- **Attenuation-map misregistration:** Computing $\mathrm{ACF}(\mathrm{LOR})$ from a spatially shifted or beam-hardened CT phantom scan introduces severe false cold/hot boundary artifacts along phantom walls.

All PET coincidence rates, ring geometries, and phantom simulations in this lesson are `synthetic-original` educational physics exercises from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging, radiopharmaceutical handling, or FDA 510(k) device claims.
