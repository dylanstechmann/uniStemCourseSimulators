# Photon and Neutron Radiation Attenuation, Mass Attenuation Coefficients, and Point-Kernel Buildup Factors

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Photon Interaction Mechanisms and Attenuation Coefficients

High-energy photons (gamma rays and X-rays) traverse matter with zero electric charge and interact via three principal mechanisms:
1. **Photoelectric absorption ($\tau_{\text{pe}}$):** Dominates at low photon energy ($E_\gamma \lesssim 0.1\text{ MeV}$ in heavy elements), ejecting a tightly bound inner-shell electron with atomic cross section scaling steeply as $\sim Z^{4\text{–}5} / E_\gamma^{3\text{–}3.5}$.
2. **Compton incoherent scattering ($\sigma_C$):** Dominates intermediate energies ($\sim 0.2\text{–}3\text{ MeV}$), scattering off atomic electrons with atomic cross section proportional to $Z$, making mass attenuation $\mu_C/\rho \propto Z/A \approx 0.4\text{–}0.5\text{ cm}^2/\text{g}$ nearly independent of absorber identity.
3. **Pair production ($\kappa_{\text{pp}}$):** Converts a photon into an electron–positron pair inside a nuclear Coulomb field strictly above threshold $E_\gamma > 2 m_e c^2 = 1.022\text{ MeV}$, scaling approximately as $Z^2 \ln(E_\gamma)$.

Summing linear interaction probabilities per unit path length yields the total **linear attenuation coefficient** $\mu = \tau_{\text{pe}} + \sigma_C + \kappa_{\text{pp}}$ ($\text{cm}^{-1}$), while dividing by absorber density $\rho$ gives the density-invariant **mass attenuation coefficient** $\mu/\rho$ ($\text{cm}^2/\text{g}$). For a homogeneous mixture or alloy with elemental mass fractions $w_i$, mass attenuation obeys **Bragg's additivity rule**:

$$\left(\frac{\mu}{\rho}\right)_{\text{mix}} = \sum_i w_i \left(\frac{\mu}{\rho}\right)_i, \qquad \mu_{\text{mix}} = \rho_{\text{mix}}\left(\frac{\mu}{\rho}\right)_{\text{mix}}.$$

## 2. First-Principles Derivations

### 2.1 Relativistic Compton Kinematics, Compton Edge, and Klein–Nishina Scaling

Consider an incident photon of energy $E_\gamma$ and momentum $p_\gamma = E_\gamma / c$ scattering through angle $\theta$ off a stationary free electron (rest energy $m_e c^2 = 0.5110\text{ MeV}$), emerging with energy $E'_\gamma$ and recoil electron momentum $\mathbf{p}_e$ and total energy $E_e = \sqrt{p_e^2 c^2 + m_e^2 c^4}$. Conserving relativistic four-momentum gives:

$$E_\gamma + m_e c^2 = E'_\gamma + E_e \quad \Longrightarrow \quad E_e^2 = \left(E_\gamma - E'_\gamma + m_e c^2\right)^2,$$
$$p_e^2 c^2 = \left(\mathbf{p}_\gamma - \mathbf{p}'_\gamma\right)^2 c^2 = E_\gamma^2 + (E'_\gamma)^2 - 2 E_\gamma E'_\gamma \cos\theta.$$

Subtracting the second equation from the first and enforcing $E_e^2 - p_e^2 c^2 = m_e^2 c^4$ cancels $E_\gamma^2$, $(E'_\gamma)^2$, and $m_e^2 c^4$ identically:

$$2 m_e c^2 (E_\gamma - E'_\gamma) = 2 E_\gamma E'_\gamma (1 - \cos\theta).$$

Defining the dimensionless photon energy parameter $\alpha_\gamma = E_\gamma / (m_e c^2)$ solves directly for the **scattered photon energy** and the **recoil electron kinetic energy** $T_e(\theta) = E_\gamma - E'_\gamma(\theta)$:

$$E'_\gamma(\theta) = \frac{E_\gamma}{1 + \alpha_\gamma (1 - \cos\theta)}, \qquad T_e(\theta) = E_\gamma\,\frac{\alpha_\gamma(1 - \cos\theta)}{1 + \alpha_\gamma(1 - \cos\theta)}.$$

Two hallmark experimental limits appear at $180^\circ$ backscatter ($\theta = \pi$, $1 - \cos\theta = 2$):
- The scattered photon drops to $E'_\gamma(\pi) = \frac{E_\gamma}{1 + 2\alpha_\gamma}$, which for high-energy photons ($\alpha_\gamma \gg 1$) approaches the universal **backscatter ceiling** $E'_\gamma(\pi) \to m_e c^2 / 2 = 0.2555\text{ MeV}$ regardless of how large $E_\gamma$ is!
- The recoil electron receives its maximum kinetic energy—the **Compton edge**:
  $$T_{e,\max} = E_\gamma - E'_\gamma(\pi) = E_\gamma\,\frac{2\alpha_\gamma}{1 + 2\alpha_\gamma}.$$

Quantum electrodynamics yields the **Klein–Nishina** differential scattering cross section per electron ($r_e = 2.818 \times 10^{-13}\text{ cm}$ is the classical electron radius):

$$\frac{d\sigma_C}{d\Omega} = \frac{r_e^2}{2}\left(\frac{E'_\gamma}{E_\gamma}\right)^2\left(\frac{E'_\gamma}{E_\gamma} + \frac{E_\gamma}{E'_\gamma} - \sin^2\theta\right).$$

Integrating over solid angle gives two key asymptotic regimes: as $\alpha_\gamma \to 0$, $E'_\gamma / E_\gamma \to 1$ and $\sigma_C$ recovers the symmetric **Thomson cross section** $\sigma_T = \frac{8\pi}{3} r_e^2 = 0.6652\text{ b/electron}$; as $\alpha_\gamma \gg 1$, scattering peaks strongly forward and total $\sigma_C$ falls smoothly as $\pi r_e^2\,\frac{\ln(2\alpha_\gamma) + 1/2}{\alpha_\gamma}$.

### 2.2 Uncollided Point-Kernel Flux vs. Taylor and Berger Buildup Factors

For a narrow, perfectly collimated beam where any single interaction removes a photon from the detector, differential attenuation $dI = -\mu I\,dx$ integrates to exponential survival $I_{\text{uncoll}}(x) = I_0 e^{-\mu x}$ across optical depth $\mu x$ mean free paths (mfp), defining the **half-value layer** $\text{HVL} = \ln(2)/\mu$ and **tenth-value layer** $\text{TVL} = \ln(10)/\mu$. For an isotropic point source emitting $S$ photons/s inside an infinite medium, combining inverse-square geometric dilution with exponential survival gives the uncollided flux:

$$\phi_{\text{uncoll}}(r) = \frac{S}{4\pi r^2}\,e^{-\mu r}.$$

In realistic **broad-beam** bulk shields, however, Compton-scattered photons deflect at small forward angles and still reach the detector with degraded energy. Because $\phi_{\text{uncoll}}$ discards all scattered photons, it systematically underpredicts transmitted flux and energy deposition. Point-kernel shielding restores the scattered contribution through a dimensionless **buildup factor** $B(E_\gamma, \mu r) \equiv \phi_{\text{tot}} / \phi_{\text{uncoll}} \ge 1$:

$$\phi_{\text{tot}}(r) = \frac{S}{4\pi r^2}\,B(E_\gamma, \mu r)\,e^{-\mu r}, \qquad T_{\text{broad}}(x) = B(E_\gamma, \mu x)\,e^{-\mu x}.$$

Three standard analytical parametrizations represent buildup across optical thickness $\mu x$:
- **Linear buildup:** $B(\mu x) = 1 + \alpha_{\text{lin}} \mu x$ (simple low-$\mu x$ estimate).
- **Berger two-parameter form:** $B(\mu x) = 1 + a\,\mu x\,e^{b \mu x}$ (captures exponential multiple-scatter growth cleanly).
- **Taylor two-exponential form:** $B(\mu x) = A\,e^{-\alpha_1 \mu x} + (1 - A)\,e^{-\alpha_2 \mu x}$, guaranteeing $B(0) = 1$ identically while turning broad-beam integration over distributed volume sources into elementary sums of exponential integrals $E_n\!\left((1 + \alpha_k)\mu x\right)$!

Crucially, separate photon removal ($\mu/\rho$) from local kinetic energy deposition via the **mass energy-absorption coefficient** $\mu_{\text{en}}/\rho$: because Compton scattering carries away average scattered photon energy $\langle E'_\gamma \rangle$ and radiative bremsstrahlung escapes high-$Z$ targets, $\mu_{\text{en}}/\rho < \mu/\rho$ strictly in the Compton and pair-production regimes.

### 2.3 Fast-Neutron Removal Cross Section Shielding

Unlike photons, fast fission neutrons ($E \sim 1\text{–}10\text{ MeV}$) have very small capture cross sections and must lose energy via inelastic scattering in heavy nuclei plus elastic moderation in hydrogen before thermal absorption occurs. In a composite shield where a heavy layer of thickness $x$ is backed by sufficient hydrogenous thickness ($\gtrsim 40\text{–}60\text{ cm}$ water equivalent), any fast neutron experiencing a large-angle elastic or inelastic collision in the heavy layer is rapidly thermalized and captured inside the hydrogenous backing, acting effectively as "removed" from the penetrating fast beam. This defines the empirical **macroscopic removal cross section** $\Sigma_R$ ($\text{cm}^{-1}$):

$$\phi_{\text{fast}}(x) \approx \phi_{\text{fast},0}\,e^{-\Sigma_R x}, \qquad \Sigma_R \approx (0.60\text{–}0.75)\,\Sigma_{t,\text{fast}}, \qquad \frac{\Sigma_R}{\rho} \approx 0.206\,A^{-1/3} Z^{-0.294}\ \text{cm}^2/\text{g}\ \ (Z > 8).$$

Because thermal neutron capture in hydrogen ($2.22\text{ MeV}$ gamma) and iron ($\sim 7.6\text{ MeV}$ gamma) generates penetrating secondary photons, layered shielding pairs inner heavy inelastic/gamma attenuation with borated hydrogenous layers (${}^{10}\text{B}(n,\alpha){}^7\text{Li}$ emits only a soft $0.48\text{ MeV}$ gamma) and an outer high-$Z$ gamma layer.

## 3. Quantitative Scaling & Regime Comparison

| Radiation / Energy Regime | Dominant Interaction | Scaling with $Z$ and $E$ | Shielding Metric & Buildup Behavior |
| --- | --- | --- | --- |
| Low-$E$ photons ($< 0.1\text{ MeV}$) | Photoelectric absorption | $\tau_{\text{pe}}/\rho \propto Z^{3\text{–}4} E^{-3}$ | Very short HVL in high-$Z$ shields; $B \approx 1$ (little scatter) |
| Mid-$E$ photons ($0.2\text{–}3\text{ MeV}$) | Compton scattering | $\mu/\rho \propto Z/A \approx \text{const}$ | Mass thickness ($\text{g/cm}^2$) dominates; large buildup $B \gg 1$ |
| High-$E$ photons ($> 3\text{ MeV}$) | Pair production ($> 1.022\text{ MeV}$) | $\kappa_{\text{pp}}/\rho \propto Z \ln E$ | High-$Z$ regains advantage; $0.511\text{ MeV}$ annihilation gammas |
| Fast neutrons ($1\text{–}10\text{ MeV}$) | Inelastic (heavy) + elastic (H) | $\Sigma_R / \rho \propto A^{-1/3}$ | Heavy inelastic pre-shield + H moderator needed |
| Thermal neutrons ($< 0.5\text{ eV}$) | Radiative capture / $(n,\alpha)$ | Nuclide-specific (${}^{10}\text{B}$, ${}^6\text{Li}$, $\text{Cd}$) | Borated layers suppress $2.2\text{–}7.6\text{ MeV}$ capture gammas |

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
   - Broad-beam transmission ratio: $T_{\text{broad}} = B\,e^{-\mu x} = 6.000 \times 7.476 \times 10^{-3} = 0.04486$ (nearly $6\times$ larger than uncollided transmission).

## 5. Model Breakdown & Engineering Confounders

- **Multi-layer buildup non-commutativity:** Stacking a high-$Z$ slab and a low-$Z$ slab does not obey simple multiplicative buildup $B_1 B_2$; placing lead *after* water absorbs low-energy Compton-scattered photons from water cleanly, whereas reversing the order allows broad scatter buildup inside the outer water layer.
- **Radiation streaming ducts and penetrations:** Small straight air ducts or pipe chases bypass exponential slab attenuation completely, creating intense local streaming beams that require 3D Monte Carlo or line-of-sight albedo transport.
- **Finite-medium boundary loss and secondary bremsstrahlung:** Tabulated infinite-medium buildup factors slightly overpredict transmission for thin finite slabs lacking backscatter behind the detector, while high-energy electrons ($> 3\text{ MeV}$) in high-$Z$ shields generate secondary bremsstrahlung photons not captured by simple Compton buildup.
- **Polychromatic spectra and beam hardening:** Real fission-product gamma sources span multiple lines; as softer photons attenuate preferentially, the surviving beam hardens (effective $\mu$ decreases with depth), causing naive single-energy HVL extrapolations to underpredict deep-penetration flux.

All attenuation coefficients and Taylor parameters above are synthetic teaching inputs; human biological radiation dosimetry, medical radiotherapy, regulatory exposure limits, and licensed shield certification remain strictly excluded from this course.
