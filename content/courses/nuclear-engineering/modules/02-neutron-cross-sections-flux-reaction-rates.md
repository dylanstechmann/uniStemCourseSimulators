# Neutron Interactions, Microscopic and Macroscopic Cross Sections, Mean Free Path, and Flux Reaction Rates

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Microscopic Cross Sections and Reaction Channels

Because neutrons carry zero net electric charge, they penetrate orbital electron clouds without Coulomb repulsion and interact directly with atomic nuclei via the short-range strong force. The effective target area presented by a single nucleus for reaction channel $x$ at incident neutron energy $E$ is the microscopic cross section $\sigma_x(E)$, conventionally measured in barns ($1\text{ b} = 10^{-24}\text{ cm}^2 = 10^{-28}\text{ m}^2$).

Neutron–nucleus interactions partition into mutually exclusive channels whose probabilities sum to the total microscopic cross section $\sigma_t$:

$$\sigma_t(E) = \sigma_s(E) + \sigma_a(E) = \left[\sigma_e(E) + \sigma_i(E)\right] + \left[\sigma_\gamma(E) + \sigma_f(E) + \sigma_{p}(E) + \sigma_{\alpha}(E) + \cdots\right],$$

where $\sigma_s$ sums elastic scattering ($\sigma_e$, conserving total kinetic energy) and inelastic scattering ($\sigma_i$, leaving the target nucleus in an excited state above a threshold energy), while absorption $\sigma_a$ sums radiative capture ($\sigma_\gamma$, $(n,\gamma)$), fission ($\sigma_f$), and charged-particle emission channels. In fissile nuclides, the capture-to-fission ratio $\alpha(E) = \sigma_\gamma(E) / \sigma_f(E)$ governs how many neutrons lost to fuel absorption actually induce fission rather than parasitic capture. Defining $\nu(E)$ as the average prompt-plus-delayed neutrons emitted per fission, the reproduction factor per neutron absorbed in fuel is:

$$\eta(E) = \nu(E)\,\frac{\sigma_f(E)}{\sigma_a(E)} = \frac{\nu(E)}{1 + \alpha(E)}.$$

## 2. Atom Number Density, Macroscopic Cross Section, and Mean Free Path

To bridge single-nucleus probability $\sigma_x$ to bulk matter, multiply by the target nuclide atom number density $N$ ($\text{atoms/cm}^3$):

$$N = \frac{\rho\,N_A}{M},$$

where $\rho$ is mass density ($\text{g/cm}^3$), $N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$ is Avogadro's constant, and $M$ is molar mass ($\text{g/mol}$). For a homogeneous mixture or compound of species $i$ with number densities $N_i$ (or weight fractions $w_i$ with $\rho_{\text{mix}}$ giving $N_i = w_i \rho_{\text{mix}} N_A / M_i$), macroscopic cross sections add linearly:

$$\Sigma_x(E) = \sum_i N_i\,\sigma_{x,i}(E) \quad [\text{cm}^{-1}].$$

Macroscopic cross section $\Sigma_x$ represents the interaction probability per unit neutron path length. Consequently, for a monoenergetic collimated beam of intensity $I_0$ passing through an absorber slab of thickness $x$ (neglecting scattered neutrons returning into the detector), the uncollided beam attenuates exponentially as $I(x) = I_0 e^{-\Sigma_t x}$, and the mean free path between collisions is:

$$\lambda = \frac{1}{\Sigma_t} \quad [\text{cm}].$$

In multi-channel media, the probability that a collision results in channel $x$ is the branching fraction $\Sigma_x / \Sigma_t$, while the probability that a neutron survives distance $x$ without interaction is $e^{-\Sigma_t x}$.

## 3. Neutron Flux, Current, and Volumetric Reaction Rates

In a medium where neutrons move at speed $v(E)$ with energy-dependent scalar number density $n(\mathbf{r}, E)$ ($\text{neutrons}/(\text{cm}^3\cdot\text{eV})$), the scalar neutron flux is defined as $\phi(\mathbf{r}, E) = v(E)\,n(\mathbf{r}, E)$ ($\text{neutrons}/(\text{cm}^2\cdot\text{s}\cdot\text{eV})$). Crucially, scalar flux is *not* a vector flow rate across a fixed plane; rather, $\phi\,dE$ equals the total neutron track length swept out per unit volume per unit time by neutrons in energy interval $dE$.

Multiplying track-length density $\phi$ by interaction probability per unit path length $\Sigma_x$ gives the volumetric reaction rate density $R_x$ ($\text{reactions}/(\text{cm}^3\cdot\text{s})$):

$$R_x(\mathbf{r}) = \int_0^\infty \Sigma_x(E)\,\phi(\mathbf{r}, E)\,dE.$$

For fission power estimates in a uniform reactor core of volume $V$ with recoverable energy $E_R \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$ per fission, thermal power scales directly with the volume-integrated fission rate:

$$P_{\text{th}} = E_R \int_V \Sigma_f\,\phi\,dV \quad [\text{W}].$$

## 4. Energy Dependence: $1/v$ Absorbers, Thermal Maxwellian Averaging, and Resonances

At low kinetic energies far below nuclear resonances, s-wave neutron capture and fission cross sections typically follow the $1/v$ law: $\sigma_a(E) = \sigma_a(E_0)\sqrt{E_0 / E}$, where $E_0 = 0.0253\text{ eV}$ corresponds to $v_0 = 2200\text{ m/s}$ ($T_0 = 293.6\text{ K}$).

Consider a pure $1/v$ absorber in a thermal Maxwellian flux spectrum $\phi_M(E) \propto E\,e^{-E/(k_B T)}$. Because $\Sigma_a(E)\phi_M(E) = \Sigma_a(E_0) v_0\,n(E)$, the speed cancels identically inside the reaction-rate integral! Therefore, the reaction rate of any pure $1/v$ absorber depends only on total thermal neutron density $n_{\text{th}}$ and *not* on neutron temperature $T$. However, because conventionally tabulated Maxwellian-averaged flux uses mean speed $\bar{v}(T) = \frac{2}{\sqrt{\pi}} v_0 \sqrt{T / T_0}$, the effective thermal cross section $\bar{\sigma}_a$ defined by $R_a = N\,\bar{\sigma}_a\,\phi_{\text{th}}$ becomes:

$$\bar{\sigma}_a(T) = \frac{\sqrt{\pi}}{2}\sqrt{\frac{T_0}{T}}\,\sigma_a(E_0)\,g_a(T),$$

where $g_a(T)$ is the non-$1/v$ Westcott factor ($g_a = 1$ for an exact $1/v$ absorber, and $g_a \neq 1$ when near-thermal resonances distort the cross section). At intermediate energies ($1\text{ eV}$–$100\text{ keV}$), compound-nucleus resonances produce sharp peaks described by the single-level Breit–Wigner formula; Doppler broadening of these resonances with increasing fuel temperature lowers peak height while preserving the area under $\sigma(E)$, increasing effective self-shielded resonance capture.

## 5. Worked Example: Synthetic Mixture Cross Section and $1/v$ Thermal Averaging

Suppose a fictional homogeneous ceramic medium has bulk density $\rho = 5.00\text{ g/cm}^3$ composed by weight of $80.0\%$ species $A$ ($M_A = 200.0\text{ g/mol}$, $\sigma_{a,A}(E_0) = 12.0\text{ b}$, $\sigma_{s,A} = 10.0\text{ b}$) and $20.0\%$ species $B$ ($M_B = 16.0\text{ g/mol}$, $\sigma_{a,B}(E_0) = 0.050\text{ b}$, $\sigma_{s,B} = 4.00\text{ b}$):

1. **Number densities:**
   $$N_A = \frac{0.800 \times 5.00 \times 6.02214 \times 10^{23}}{200.0} = 1.2044 \times 10^{22}\text{ cm}^{-3},$$
   $$N_B = \frac{0.200 \times 5.00 \times 6.02214 \times 10^{23}}{16.0} = 3.7638 \times 10^{22}\text{ cm}^{-3}.$$
2. **Macroscopic cross sections at $E_0$ ($1\text{ b} = 10^{-24}\text{ cm}^2$):**
   $$\Sigma_a = 1.2044 \times 10^{22}(12.0 \times 10^{-24}) + 3.7638 \times 10^{22}(0.050 \times 10^{-24}) = 0.1445 + 0.00188 = 0.1464\text{ cm}^{-1},$$
   $$\Sigma_s = 1.2044 \times 10^{22}(10.0 \times 10^{-24}) + 3.7638 \times 10^{22}(4.00 \times 10^{-24}) = 0.1204 + 0.1506 = 0.2710\text{ cm}^{-1}.$$
3. **Total cross section and mean free path:** $\Sigma_t = 0.1464 + 0.2710 = 0.4174\text{ cm}^{-1}$, giving $\lambda = 1 / 0.4174 = 2.396\text{ cm}$.
4. **Maxwellian absorption at $T = 600.0\text{ K}$ ($g_a = 1$):**
   $$\bar{\Sigma}_a(600\text{ K}) = 0.1464 \times \frac{\sqrt{\pi}}{2} \sqrt{\frac{293.6}{600.0}} = 0.1464 \times 0.8862 \times 0.6995 = 0.09076\text{ cm}^{-1}.$$

## 6. Model Assumptions and Scope Boundaries

Macroscopic cross sections assume spatially uncorrelated nuclear positions (dilute-gas collision model) and neglect coherent crystal Bragg diffraction below the Bragg cutoff energy. Self-shielding in heterogeneous fuel pins depresses interior flux relative to coolant flux, invalidating simple homogeneous volume averaging near strong resonances. All compositions above are synthetic pedagogical models; physical fuel fabrication, enrichment, and licensing evaluations are excluded.
