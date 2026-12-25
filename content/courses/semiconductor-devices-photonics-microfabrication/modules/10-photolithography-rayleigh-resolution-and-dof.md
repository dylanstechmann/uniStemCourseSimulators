# Photolithography Rayleigh Resolution (R = k_1 λ / NA), Depth of Focus & Exposure Budgets

## Learning aims

Optical photolithography is the printing press of modern microelectronics and MEMS fabrication: every transistor gate, photodiode window, metal wire, and silicon cantilever outline begins as a light-projected shadow transferred from a quartz photomask into a light-sensitive polymer film (**photoresist**). Shrinking transistor feature sizes by more than a factor of one thousand over half a century has forced optical engineers right up against the fundamental wave-diffraction laws of light—balancing exposure wavelength $\lambda$, projection lens numerical aperture $\mathrm{NA}$, resolution-enhancement process factor $k_1$, and a shrinking **depth of focus (DOF)** that demands atomically flat wafer surfaces. This lesson derives **Rayleigh's resolution criterion** $R = k_1 \lambda / \mathrm{NA}$ and **depth of focus** $\mathrm{DOF} = k_2 \lambda / \mathrm{NA}^2$, analyzes the $1 / \mathrm{NA}$ versus $1 / \mathrm{NA}^2$ focus collapse, explains water immersion ($\mathrm{NA} > 1$) and single-exposure diffraction limits ($k_1 \ge 0.25$), computes photoresist exposure-time budgets, and connects positive/negative resists, antireflective coatings, and chemical-mechanical planarization (CMP).

## Projection optics, photoresist tones, and mask transfer

Early semiconductor workshops used contact or proximity aligners where the mask sat directly atop (or microns above) the wafer, suffering rapid mask wear and Fresnel diffraction blurring. Modern step-and-repeat ("stepper") and step-and-scan ("scanner") projection tools image a $4\times$-magnified chrome-on-quartz reticle through a precision multi-element reduction lens onto a die field on the wafer.

The wafer is first spin-coated with a uniform micron- or sub-micron-thick layer of **photoresist**:
- In **positive-tone photoresist**, UV photon absorption triggers a photochemical reaction (such as diazonaphthoquinone conversion or acid-catalyzed deprotection in chemically amplified deep-UV resists) that makes **exposed** regions soluble in aqueous alkaline developer, washing away illuminated zones to replicate opaque mask patterns directly.
- In **negative-tone photoresist** (such as SU-8 widely used in thick microfluidic and MEMS molds), UV exposure triggers polymer cross-linking so **exposed** regions harden and remain behind while unexposed regions wash away.

Monochromatic reflections bouncing off the underlying silicon or aluminum substrate interfere with incoming exposure light inside the resist film, creating periodic vertical intensity maxima and minima spaced by $\lambda / (2 n_{\mathrm{resist}})$—**standing-wave ripples** that corrugate resist sidewalls. Modern lithography eliminates standing waves through two synergistic steps: coating a thin absorbing **bottom antireflective coating (BARC)** beneath the resist to damp substrate reflection, and applying a **post-exposure bake (PEB)** so photogenerated acid diffuses slightly across half a standing-wave period to smooth sidewall profiles.

## Derivation: Rayleigh resolution, depth of focus, immersion, and dose budgets

Consider imaging a periodic grating of equal lines and spaces with minimum **half-pitch** $R$ (so spatial period is $p = 2 R$) through a projection objective lens of numerical aperture $\mathrm{NA} = n \sin\theta_{\max}$, where $n$ is the refractive index of the medium between final lens element and wafer ($n = 1.00$ in air/dry steppers; $n \approx 1.44$ in purified-water immersion at $193\ \mathrm{nm}$) and $\theta_{\max}$ is the maximum half-angle accepted by the pupil.

By Fourier optics (Abbe diffraction theory), a periodic grating of period $p = 2 R$ diffracts normally incident plane-wave illumination of wavelength $\lambda$ into discrete diffraction orders at angles satisfying $\sin\theta_m = m \lambda / (n p)$. Reconstructing any sinusoidal intensity modulation at the wafer requires capturing at least the $0$th order and the $\pm 1$st diffraction orders inside the lens aperture ($\sin\theta_1 \le \sin\theta_{\max} = \mathrm{NA} / n$), yielding the coherent single-exposure limit $R = \lambda / (2\,\mathrm{NA})$ ($k_1 = 0.50$). Tilting illumination to the pupil edge (**off-axis illumination**) lets the $0$th order pass near one lens rim while the $+1$st order passes near the opposite rim, doubling maximum accepted spatial frequency to $2\,\mathrm{NA} / \lambda$ and setting the absolute single-exposure physical diffraction floor at $R = 0.25\,\lambda / \mathrm{NA}$ ($k_1 = 0.25$)!

Folding illumination coherence, phase-shifting masks, optical proximity correction (OPC), and resist contrast into the dimensionless process factor $k_1$ produces **Rayleigh's photolithography resolution equation**:

$$
R = k_1\,\frac{\lambda}{\mathrm{NA}}.
$$

To find how far the wafer surface can shift vertically out of the ideal focal plane before spherical wavefront phase error $\Delta \phi$ blurs the aerial image past contrast tolerance, compute the optical path difference between an axial ray and a marginal ray at angle $\theta_{\max}$ for a small defocus displacement $\delta z$ in medium $n$:

$$
\mathrm{OPD} = n\,\delta z\,(1 - \cos\theta_{\max}) \approx \frac{1}{2}\,n\,\delta z\,\sin^2\theta_{\max} = \frac{\mathrm{NA}^2}{2 n}\,\delta z.
$$

Requiring $|\mathrm{OPD}|$ to stay within a fraction of one wavelength ($\sim \lambda / 4$ on either side of best focus, absorbing medium index and process margin into factor $k_2$, typically $0.5\text{–}1.0$) defines total usable **depth of focus (DOF)**:

$$
\mathrm{DOF} = k_2\,\frac{\lambda}{\mathrm{NA}^2}.
$$

Compare the two exponents on $\mathrm{NA}$! Doubling $\mathrm{NA}$ shrinks minimum resolvable feature size $R$ by a factor of $2$, yet simultaneously shrinks depth of focus by a factor of **$4$** ($\mathrm{DOF} \propto 1 / \mathrm{NA}^2$). At $\lambda = 193\ \mathrm{nm}$ and $\mathrm{NA} = 0.85$, total DOF drops near $134\ \mathrm{nm}$—far thinner than unplanarized metal/dielectric steps or tall MEMS cantilevers! That quadratic focus collapse explains two revolutionary fab technologies:
1. **Chemical-mechanical planarization (CMP):** Global slurry polishing flattens every interconnect dielectric layer to within tens of nanometers across a $300\ \mathrm{mm}$ wafer so high-$\mathrm{NA}$ scanners remain in focus everywhere.
2. **Water-immersion lithography and EUV:** Raising $\mathrm{NA}$ above $1.0$ via $n = 1.44$ water immersion (up to $\mathrm{NA} = 1.35$ at $\lambda = 193\ \mathrm{nm}$) actually preserves better DOF at a given $\mathrm{NA}$ than air because the angle $\theta$ inside water is shallower; pushing past single-exposure $193\ \mathrm{nm}$ immersion requires either **multiple patterning** (splitting dense lines across two or four masks so each mask stays above $k_1 > 0.25$) or jumping $14\times$ shorter in wavelength to **extreme ultraviolet (EUV, $\lambda = 13.5\ \mathrm{nm}$)** using all-reflective $\mathrm{Mo/Si}$ Bragg mirrors in vacuum.

Finally, photoresist exposure requires delivering a threshold optical energy density (**dose-to-clear** $D_{\mathrm{clear}}$ in $\mathrm{J/cm^2}$ or $\mathrm{mJ/cm^2}$) at wafer-plane irradiance $I_0$ ($\mathrm{W/cm^2}$), setting per-field exposure duration $t_{\mathrm{exp}}$:

$$
t_{\mathrm{exp}} = \frac{D_{\mathrm{clear}}}{I_0}.
$$

Shorter exposure times directly increase wafer throughput (wafers per hour), motivating high-sensitivity chemically amplified resists—at the cost of higher photon **shot noise** (line-edge roughness) at ultra-low EUV doses.

## Fully worked example

Compare three synthetic optical lithography tools spanning MEMS i-line processing through deep-UV ArF immersion:

1. **Dry ArF deep-UV stepper ($\lambda = 193\ \mathrm{nm}$, $\mathrm{NA} = 0.85$, $k_1 = 0.40$, $k_2 = 0.50$):**
   $$
   R_{\mathrm{dry}} = \frac{(0.40)(193\ \mathrm{nm})}{0.85} = 90.82\ \mathrm{nm}, \qquad \mathrm{DOF}_{\mathrm{dry}} = \frac{(0.50)(193\ \mathrm{nm})}{(0.85)^2} = \frac{96.5}{0.7225} = 133.6\ \mathrm{nm}.
   $$
   Upgrading to **water-immersion ArF** ($\lambda = 193\ \mathrm{nm}$, $\mathrm{NA} = 1.35$, $k_1 = 0.35$) pushes single-exposure half-pitch down to:
   $$
   R_{\mathrm{imm}} = \frac{(0.35)(193\ \mathrm{nm})}{1.35} = 50.04\ \mathrm{nm}.
   $$

2. **MEMS i-line stepper ($\lambda = 365\ \mathrm{nm}$, $\mathrm{NA} = 0.50$, $k_1 = 0.50$, $k_2 = 0.50$):**
   $$
   R_{\mathrm{i\text{-}line}} = \frac{(0.50)(365)}{0.50} = 365.0\ \mathrm{nm}, \qquad \mathrm{DOF}_{\mathrm{i\text{-}line}} = \frac{(0.50)(365)}{(0.50)^2} = 730.0\ \mathrm{nm}.
   $$
   Notice why MEMS and open-hardware sensor lines frequently prefer moderate-$\mathrm{NA}$ i-line steppers: $730\ \mathrm{nm}$ of focus margin easily accommodates micron-scale topography! If an engineer blindly doubles $\mathrm{NA}$ from $0.50$ to $1.00$ at $365\ \mathrm{nm}$, resolution halves to $182.5\ \mathrm{nm}$, yet DOF collapses four-fold to:
   $$
   \mathrm{DOF}(\mathrm{NA} = 1.00) = \frac{(0.50)(365)}{(1.00)^2} = 182.5\ \mathrm{nm},
   $$
   violating any $> 200\ \mathrm{nm}$ MEMS step budget immediately!

3. **Photoresist exposure time budget:** Clearing a synthetic positive photoresist with dose-to-clear $D_{\mathrm{clear}} = 0.120\ \mathrm{J/cm^2}$ ($120\ \mathrm{mJ/cm^2}$) under uniform wafer-plane irradiance $I_0 = 0.040\ \mathrm{W/cm^2}$ requires:
   $$
   t_{\mathrm{exp}} = \frac{0.120\ \mathrm{J/cm^2}}{0.040\ \mathrm{W/cm^2}} = 3.00\ \mathrm{s}
   $$
   per stepped die field.

## Regimes and model breakdown

Four practical realities sit outside scalar Rayleigh estimates:

- **High-$\mathrm{NA}$ vector polarization:** Once $\mathrm{NA} \gtrsim 0.8$, paraxial scalar diffraction fails; transverse-electric (TE) polarized light retains high image contrast while transverse-magnetic (TM) components interfere destructively at steep convergence angles, requiring azimuthal polarized illumination.
- **Mask-to-wafer overlay error:** Shrinking CD means nothing if layer $N$ shifts horizontally relative to layer $N-1$; overlay budgets ($\lesssim 20\text{–}30\%$ of half-pitch) across thermal wafer expansion and stage vibrations often bottleneck yield as tightly as CD resolution.
- **Stochastic photon shot noise in EUV:** At $\lambda = 13.5\ \mathrm{nm}$, each photon carries $91.8\ \mathrm{eV}$—$14\times$ fewer photons per millijoule than $193\ \mathrm{nm}$—making random Poisson photon arrival fluctuations a major source of line-edge roughness and micro-bridging defects.
- **Thick-resist MEMS sidewall slope:** When patterning $10\text{–}100\ \mu\mathrm{m}$ thick SU-8 microfluidic channels, optical attenuation and diffraction through the resist depth far exceed paraxial DOF, necessitating collimated low-$\mathrm{NA}$ exposure and careful soft-bake stress control.

All stepper parameters, resist doses, and optical calculations in this course are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, offering zero Class 3B/4 UV/EUV laser safety certification, photoresist solvent/TMAH developer chemical safety authorization, foundry tape-out sign-off, or academic credit.
