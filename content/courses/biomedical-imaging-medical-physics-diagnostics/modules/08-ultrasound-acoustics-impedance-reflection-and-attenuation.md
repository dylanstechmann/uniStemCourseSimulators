# Ultrasound Acoustics: Wave Speed, Acoustic Impedance $Z = \rho c$, Normal/Oblique Reflection & Attenuation

## Learning aims

Medical ultrasound replaces ionizing X-rays and strong static magnets with megahertz mechanical pressure waves ($2\text{–}15\ \mathrm{MHz}$) launched into synthetic water, agar, silicone, and acrylic phantoms by piezoelectric crystal arrays. Unlike optical or X-ray transmission imaging, pulse-echo B-mode ultrasound builds its entire contrast map from **acoustic impedance discontinuities** along the propagation path: whenever a longitudinal compression wave strikes a boundary between two materials of differing specific acoustic impedance $Z = \rho c$, a fraction of acoustic intensity reflects back to the transducer as a measurable echo while the remainder transmits deeper—losing amplitude exponentially along the way through absorption and scattering. This lesson derives longitudinal acoustic wave speed $c = \sqrt{K / \rho}$ and specific acoustic impedance $Z = \rho c$, proves exact normal-incidence pressure and intensity reflection/transmission coefficients $R_I = ((Z_2 - Z_1)/(Z_2 + Z_1))^2$, explains why aqueous coupling gel and quarter-wavelength matching layers ($Z_m = \sqrt{Z_1 Z_2}$) are indispensable, quantifies two-way linear-in-frequency attenuation loss in decibels, and establishes Snell's law refraction and critical-angle total internal reflection at oblique phantom interfaces.

Every acoustic phantom block, transducer impedance, and attenuation slope in this lesson is strictly a `synthetic-original` teaching model authored for an AI-assisted personal hobby and learning STEM project. The material is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, providing zero human imaging guidance, zero clinical thermal/mechanical-index patient exposure authorization, and zero FDA 510(k) clearance.

## Longitudinal acoustic waves, speed, wavelength, and impedance

In fluids and soft tissue-mimicking hydrogels (water, agar, gelatin, silicone), shear restoring forces are negligible compared with volumetric compressibility, so megahertz ultrasound propagates predominantly as **longitudinal compression–rarefaction pressure waves** governed by the 1D linear acoustic wave equation for excess acoustic pressure $p(x, t)$:

$$
\frac{\partial^2 p}{\partial x^2} = \frac{1}{c^2}\,\frac{\partial^2 p}{\partial t^2}, \qquad c = \sqrt{\frac{K}{\rho}} = \frac{1}{\sqrt{\kappa\,\rho}}, \qquad \lambda = \frac{c}{f},
$$

where $\rho$ is equilibrium mass density ($\mathrm{kg/m^3}$), $K$ is adiabatic bulk modulus ($\mathrm{Pa}$), and $\kappa = 1 / K$ is adiabatic compressibility. In degassed distilled water at $20\ ^\circ\mathrm{C}$, $c \approx 1480\ \mathrm{m/s}$; in standard tissue-mimicking graphite-agar phantoms calibrated to match soft acoustic media, $c = 1540.0\ \mathrm{m/s}$ and $\rho = 1040.0\ \mathrm{kg/m^3}$; in rigid PMMA acrylic phantom blocks, high stiffness raises sound speed to $c = 2700.0\ \mathrm{m/s}$ ($\rho = 1180.0\ \mathrm{kg/m^3}$). At $f_0 = 5.00\ \mathrm{MHz}$ in an agar phantom, acoustic wavelength is remarkably compact: $\lambda = 1540 / (5.00 \times 10^6) = 0.308\ \mathrm{mm}$, enabling sub-millimeter pulse-echo resolution!

For a plane harmonic progressive wave traveling in the $+x$ direction, linear momentum conservation $\rho\,(\partial u / \partial t) = -\partial p / \partial x$ fixes a constant proportionality ratio between local acoustic pressure $p$ and local particle velocity $u$—defining the medium's **specific acoustic impedance** $Z$:

$$
Z \equiv \frac{p}{u} = \rho\,c = \sqrt{\rho\,K}.
$$

Inspect the SI units carefully! Multiplying $\mathrm{kg/m^3}$ by $\mathrm{m/s}$ yields $\mathrm{kg/(m^2\cdot s)} = \mathrm{Pa\cdot s/m}$, historically named the **Rayl**. Because water, agar, and polymers sit near $10^6\ \mathrm{Pa\cdot s/m}$, acoustics literature routinely uses **MRayl**, which equals **$\mathrm{MPa\cdot s/m}$** identically:

$$
1\ \mathrm{MRayl} = 10^6\ \mathrm{kg/(m^2\cdot s)} = 1\ \mathrm{MPa\cdot s/m}.
$$

Notice how enormous the impedance contrast spans across common benchtop phantom materials: dry air sits at $Z_{\mathrm{air}} \approx 0.00040\ \mathrm{MPa\cdot s/m}$, agar gel sits near $1.60\ \mathrm{MPa\cdot s/m}$, PMMA acrylic sits near $3.19\ \mathrm{MPa\cdot s/m}$, and lead zirconate titanate (PZT) piezoelectric transducer ceramic sits near $30.0\ \mathrm{MPa\cdot s/m}$!

## Derivation: normal reflection/transmission, quarter-wave matching, attenuation & Snell's law

Consider a smooth planar boundary at $x = 0$ (much wider than wavelength $\lambda$) separating semi-infinite medium 1 ($Z_1$) and medium 2 ($Z_2$). An incident plane pressure wave $p_i e^{i(\omega t - k_1 x)}$ strikes at normal incidence ($\theta_i = 0$), spawning a reflected wave $p_r e^{i(\omega t + k_1 x)}$ in medium 1 (with opposite particle-velocity sign $u_r = -p_r / Z_1$) and a transmitted wave $p_t e^{i(\omega t - k_2 x)}$ in medium 2 ($u_t = p_t / Z_2$). Enforcing mechanical continuity of **both** acoustic pressure and normal particle velocity at $x = 0$ gives two simultaneous equations:

$$
p_i + p_r = p_t, \qquad \frac{p_i - p_r}{Z_1} = \frac{p_t}{Z_2}.
$$

Eliminating $p_t$ solves immediately for the **pressure reflection coefficient** $R_p = p_r / p_i$ and **pressure transmission coefficient** $T_p = p_t / p_i$:

$$
R_p = \frac{Z_2 - Z_1}{Z_2 + Z_1}, \qquad T_p = 1 + R_p = \frac{2\,Z_2}{Z_1 + Z_2}.
$$

Look closely at the sign of $R_p$: whenever a wave reflects from a **lower-impedance** medium ($Z_2 < Z_1$, such as agar onto air), $R_p < 0$, inverting the reflected pressure waveform by $180^\circ$! Because time-averaged acoustic wave intensity (power per unit area) equals $I = |p|^2 / (2 Z)$, dividing reflected intensity $I_r = |p_r|^2 / (2 Z_1)$ and transmitted intensity $I_t = |p_t|^2 / (2 Z_2)$ by incident intensity $I_i = |p_i|^2 / (2 Z_1)$ produces the **intensity reflection ($R_I$) and transmission ($T_I$) coefficients**:

$$
R_I = \left(\frac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2, \qquad T_I = 1 - R_I = \frac{4\,Z_1\,Z_2}{(Z_1 + Z_2)^2}.
$$

Observe two engineering pillars directly from $R_I$ and $T_I$:
1. **Air-gap blockade & acoustic coupling gel:** At an agar–air interface ($Z_1 = 1.60$, $Z_2 = 0.00040\ \mathrm{MPa\cdot s/m}$), $T_I \approx 4(0.00040 / 1.60) = 0.0010 = 0.10\%$—more than **$99.9\%$** of acoustic power bounces straight back! Applying aqueous coupling gel ($Z \approx 1.5\ \mathrm{MPa\cdot s/m}$) eliminates the air pocket completely.
2. **Quarter-wavelength acoustic matching layer:** Bare PZT ceramic ($Z_{\mathrm{PZT}} = 30\ \mathrm{MPa\cdot s/m}$) against water-agar ($1.5\ \mathrm{MPa\cdot s/m}$) still reflects $((30 - 1.5)/31.5)^2 = 81.9\%$ of power. Inserting an epoxy-composite layer of thickness $L_m = \lambda_m / 4$ creates destructive interference between front-face and back-face reflections at center frequency $f_0$ whenever its acoustic impedance equals the exact geometric mean:
   $$
   Z_m = \sqrt{Z_1\,Z_2}.
   $$

As an ultrasound pulse travels distance $x$ through a graphite-agar scattering phantom, viscous relaxation and Rayleigh/Mie scattering attenuate pressure amplitude exponentially as $p(x) = p_0 e^{-\alpha_{\mathrm{Np}} x}$ (intensity $I(x) = I_0 e^{-2\alpha_{\mathrm{Np}} x}$). In acoustics metrology, attenuation is expressed logarithmically in **decibels ($\mathrm{dB}$)** using $\mathrm{Loss}_{\mathrm{dB}} = 10\log_{10}(I_0 / I) = 20\log_{10}(p_0 / p)$. Across synthetic agar-graphite phantoms, attenuation grows nearly linearly with carrier frequency ($\alpha(f) = \alpha_0\,f$, typically $\alpha_0 = 0.50\ \mathrm{dB/(cm\cdot MHz)}$). Because a pulse-echo target at depth $d$ requires both an outbound transmit leg ($d$) and an inbound echo leg ($d$, total path $2d$), **two-way acoustic attenuation loss** equals:

$$
\mathrm{Loss}_{\mathrm{2w}}\,(\mathrm{dB}) = \alpha_0\,f_0\,(2\,d).
$$

Notice a vital spectral side effect: because higher frequency components inside a short broadband pulse attenuate faster than lower frequencies, the pulse's center frequency shifts progressively **downward** with increasing phantom depth!

Finally, when an acoustic beam strikes a planar interface at oblique angle $\theta_i$ relative to the surface normal, matching tangential wavefront trace speeds enforces **Snell's law**:

$$
\frac{\sin\theta_i}{c_1} = \frac{\sin\theta_t}{c_2}, \qquad \theta_r = \theta_i.
$$

Whenever a beam travels from a **slower** medium into a **faster** medium ($c_2 > c_1$, such as agar $1540\ \mathrm{m/s}$ into acrylic $2700\ \mathrm{m/s}$), the transmitted ray bends away from the normal until $\sin\theta_t = 1$ at the **critical angle**:

$$
\theta_c = \arcsin\!\left(\frac{c_1}{c_2}\right),
$$

above which ($\theta_i \ge \theta_c$) **total internal reflection** occurs (producing crisp acoustic shadows behind curved acrylic rods!).

## Fully worked example

Compute five foundational synthetic ultrasound phantom acoustics benchmarks:

1. **Specific acoustic impedance of agar ($\rho = 1040\ \mathrm{kg/m^3}$, $c = 1540\ \mathrm{m/s}$) vs. PMMA acrylic ($\rho = 1180\ \mathrm{kg/m^3}$, $c = 2700\ \mathrm{m/s}$):**
   $$
   Z_{\mathrm{agar}} = \frac{(1040.0)(1540.0)}{10^6} = 1.6016\ \mathrm{MPa\cdot s/m}, \qquad Z_{\mathrm{acrylic}} = \frac{(1180.0)(2700.0)}{10^6} = 3.1860\ \mathrm{MPa\cdot s/m}.
   $$

2. **Normal-incidence intensity reflection at an agar–acrylic step ($Z_1 = 1.60$, $Z_2 = 3.20\ \mathrm{MPa\cdot s/m}$):**
   $$
   100\,R_I = 100\left(\frac{3.20 - 1.60}{3.20 + 1.60}\right)^2 = 100\left(\frac{1}{3}\right)^2 = 11.11\%,
   $$
   leaving $88.89\%$ of acoustic power transmitting into the acrylic block.

3. **Uncoupled agar–air boundary transmission ($Z_1 = 1.60$, $Z_2 = 0.00040\ \mathrm{MPa\cdot s/m}$):**
   $$
   100\,T_I = 100\,\frac{4(1.60)(0.00040)}{(1.60 + 0.00040)^2} = \frac{0.2560}{2.56128} = 0.09995\% \approx 0.100\%,
   $$
   proving quantitatively why dry probes produce blank echo screens until aqueous gel displaces the air gap.

4. **Ideal quarter-wave matching layer between PZT ($30.0\ \mathrm{MPa\cdot s/m}$) and agar ($1.50\ \mathrm{MPa\cdot s/m}$):**
   $$
   Z_m = \sqrt{(30.0)(1.50)} = \sqrt{45.0} = 6.708\ \mathrm{MPa\cdot s/m}.
   $$

5. **Two-way attenuation loss in graphite-agar ($\alpha_0 = 0.50\ \mathrm{dB/(cm\cdot MHz)}$, $f_0 = 5.00\ \mathrm{MHz}$, target depth $d = 6.00\ \mathrm{cm}$):**
   Total round-trip path length is $2d = 12.0\ \mathrm{cm}$, giving:
   $$
   \mathrm{Loss}_{\mathrm{2w}} = (0.50)(5.00)(12.0) = 30.0\ \mathrm{dB},
   $$
   corresponding to an intensity reduction of $10^{30/10} = 1000\times$ (requiring time-gain compensation amplification along depth!).

## Regimes and model breakdown

Three acoustic regimes extend beyond linear planar normal-incidence acoustics:

- **Sub-wavelength Rayleigh diffuse scattering (speckle):** Unlike smooth planar phantom blocks, microscopic graphite or glass-bead scatterers ($a \ll \lambda$) scatter isotropically with intensity $\propto f^4$; coherent interference among hundreds of randomly phased scatterers inside one resolution cell creates the grainy **ultrasound speckle** texture of agar phantoms.
- **Nonlinear finite-amplitude harmonic generation:** At high transmit acoustic pressures, compressed wave crests travel slightly faster than rarefaction troughs, steepening the waveform and transferring energy into second harmonic $2 f_0$ (exploited in harmonic imaging, yet violating linear superposition).
- **Mode conversion in rigid solids:** Oblique incidence on solid acrylic or aluminum phantom cylinders converts part of the incident longitudinal wave into transverse shear waves traveling at a slower shear speed $c_s < c_L$.

All acoustic impedance, reflection, and attenuation calculations in this lesson are `synthetic-original` water, agar, and acrylic phantom models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging or FDA 510(k) device claims.
