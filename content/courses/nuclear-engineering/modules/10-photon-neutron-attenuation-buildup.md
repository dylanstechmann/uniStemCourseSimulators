# Photon and Neutron Radiation Attenuation, Mass Attenuation Coefficients, and Point-Kernel Buildup Factors

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Photon Interaction Mechanisms and Exponential Attenuation

High-energy photons (gamma rays and X-rays) traverse matter with zero electric charge and interact via three principal mechanisms:
1. **Photoelectric absorption ($\tau_{\text{pe}}$):** Dominates at low photon energy ($E_\gamma \lesssim 0.1\text{ MeV}$ in heavy elements) and scales strongly with absorber atomic number as $\sim Z^{4\text{–}5} / E_\gamma^3$.
2. **Compton incoherent scattering ($\sigma_C$):** Dominates intermediate energies ($\sim 0.2\text{–}3\text{ MeV}$), scattering off atomic electrons with cross section per atom proportional to $Z$, so mass attenuation $\mu_C/\rho \propto Z/A \approx 0.4\text{–}0.5\text{ cm}^2/\text{g}$ is nearly material-independent.
3. **Pair production ($\kappa_{\text{pp}}$):** Requires photon energy above threshold $2 m_e c^2 = 1.022\text{ MeV}$ near a nuclear Coulomb field and scales roughly as $Z^2 \ln(E_\gamma)$.

Summing probabilities defines the total **linear attenuation coefficient** $\mu = \tau_{\text{pe}} + \sigma_C + \kappa_{\text{pp}}$ ($\text{cm}^{-1}$), and dividing by absorber density $\rho$ yields the **mass attenuation coefficient** $\mu/\rho$ ($\text{cm}^2/\text{g}$), which is invariant to physical density compression or phase. For a narrow, well-collimated monoenergetic photon beam passing through slab thickness $x$, uncollided intensity decays exponentially:

$$I_{\text{uncoll}}(x) = I_0\,e^{-\mu x} = I_0\,e^{-(\mu/\rho)(\rho x)},$$

where $\mu x$ is the dimensionless number of mean free paths (mfp). Two standard thickness metrics follow immediately: the **half-value layer** ($\text{HVL} = \ln(2) / \mu$) and **tenth-value layer** ($\text{TVL} = \ln(10) / \mu$). For homogeneous mixtures or compounds with elemental weight fractions $w_i$, mass attenuation coefficients obey Bragg's additivity rule:

$$\left(\frac{\mu}{\rho}\right)_{\text{mix}} = \sum_i w_i \left(\frac{\mu}{\rho}\right)_i.$$

## 2. Broad-Beam Scattering and Point-Kernel Buildup Factors

In realistic bulk shielding slabs (broad-beam geometry), photons undergoing Compton scattering are deflected at small angles rather than removed completely, reaching the far side of the shield alongside uncollided photons. Consequently, uncollided $e^{-\mu x}$ strictly *underpredicts* transmitted flux or energy fluence!

Point-kernel shielding corrects for scattered radiation using a multiplicative **buildup factor** $B(E_\gamma, \mu x) \ge 1$:

$$\phi_{\text{tot}}(x) = \phi_0\,B(E_\gamma, \mu x)\,e^{-\mu x},$$

and for an isotropic point source emitting $S$ photons/s at distance $r$ inside an attenuating medium of thickness $r$:

$$\phi_{\text{tot}}(r) = \frac{S}{4\pi r^2}\,B(E_\gamma, \mu r)\,e^{-\mu r}.$$

Two simple analytical parametrizations represent buildup in introductory calculations:
- **Linear buildup:** $B(\mu x) \approx 1 + \alpha_{\text{lin}} \mu x$ (approximate for moderate optical depths).
- **Taylor two-exponential form:** $B(\mu x) = A\,e^{-\alpha_1 \mu x} + (1 - A)\,e^{-\alpha_2 \mu x}$ (preserving $B(0) = 1$ exactly while matching deep-penetration data).

Notice a key distinction between **energy-absorption** and **attenuation**: $\mu$ governs *removal* of primary photons from the beam, whereas the **mass energy-absorption coefficient** $\mu_{\text{en}}/\rho < \mu/\rho$ governs local kinetic energy deposited in matter by secondary electrons, excluding energy carried away by scattered photons or bremsstrahlung.

## 3. Fast Neutron Attenuation and Removal Cross Sections

Unlike photons, fast fission neutrons ($E \sim 1\text{–}10\text{ MeV}$) must first be slowed down by inelastic scattering (heavy nuclei) and elastic scattering (hydrogenous materials) before thermal capture occurs. In thick hydrogenous shields backed by high-$Z$ pre-shields, fast-neutron attenuation is modeled empirically via an effective **macroscopic removal cross section** $\Sigma_R$ ($\text{cm}^{-1}$), where roughly $\Sigma_R \approx (0.6\text{–}0.75)\,\Sigma_t$ at fission energies for non-hydrogenous metals coupled to sufficient hydrogen:

$$\phi_{\text{fast}}(x) \approx \phi_{\text{fast},0}\,e^{-\Sigma_R x}.$$

Because radiative $(n,\gamma)$ capture of slowed neutrons inside hydrogen or steel emits secondary capture gamma rays ($2.2\text{ MeV}$ in ${}^1\text{H}$, $\sim 7.6\text{ MeV}$ in ${}^{56}\text{Fe}$), effective multi-layer shields sequence heavy inelastic/gamma-attenuating layers with hydrogenous/borated layers.

## 4. Worked Example: Synthetic Alloy Shield Attenuation, HVL, and Taylor Buildup

Consider a synthetic gamma shield alloy of density $\rho = 8.00\text{ g/cm}^3$ composed by weight of $75.0\%$ element $A$ ($\mu_A/\rho_A = 0.0520\text{ cm}^2/\text{g}$ at $1.5\text{ MeV}$) and $25.0\%$ element $B$ ($\mu_B/\rho_B = 0.0480\text{ cm}^2/\text{g}$ at $1.5\text{ MeV}$), modeled with Taylor buildup parameters $A = 8.00$, $\alpha_1 = -0.0600$, and $\alpha_2 = +0.0800$:

1. **Mixture mass and linear attenuation coefficients:**
   $$\left(\frac{\mu}{\rho}\right)_{\text{mix}} = 0.750(0.0520) + 0.250(0.0480) = 0.0390 + 0.0120 = 0.0510\text{ cm}^2/\text{g},$$
   $$\mu = 8.00 \times 0.0510 = 0.4080\text{ cm}^{-1}.$$
2. **Half-value and tenth-value layers:**
   $$\text{HVL} = \frac{\ln(2)}{0.4080} = 1.699\text{ cm}, \qquad \text{TVL} = \frac{\ln(10)}{0.4080} = 5.644\text{ cm}.$$
3. **Transmitted broad-beam fraction through $x = 12.0\text{ cm}$:**
   - Optical thickness: $\mu x = 0.4080 \times 12.0 = 4.896\text{ mfp}$.
   - Uncollided transmission: $e^{-4.896} = 7.476 \times 10^{-3}$.
   - Taylor buildup factor:
     $$B(4.896) = 8.00\,e^{+0.0600 \times 4.896} + (1 - 8.00)\,e^{-0.0800 \times 4.896} = 8.00(1.3415) - 7.00(0.6759) = 10.732 - 4.731 = 6.000.$$
   - Broad-beam transmission ratio: $T_{\text{broad}} = B\,e^{-\mu x} = 6.000 \times 7.476 \times 10^{-3} = 0.04486$ (nearly $6\times$ larger than uncollided transmission!).

## 5. Model Assumptions and Scope Boundaries

Point-kernel buildup factors apply to infinite or thick homogeneous slabs of single-material equivalence and neglect complex streaming ducts, backscatter from external walls, and secondary bremsstrahlung from high-energy electrons. All attenuation coefficients and Taylor parameters above are synthetic teaching inputs; human biological radiation dosimetry, medical radiotherapy, regulatory exposure limits, and licensed shield certification are explicitly excluded from this course.
