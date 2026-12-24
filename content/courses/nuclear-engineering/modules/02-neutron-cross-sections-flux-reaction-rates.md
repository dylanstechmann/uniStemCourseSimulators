# Neutron Interactions, Microscopic and Macroscopic Cross Sections, Mean Free Path, and Flux Reaction Rates

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Microscopic Cross Sections and Reaction Channels

Because neutrons carry zero net electric charge, they penetrate orbital electron clouds without Coulomb repulsion and interact directly with atomic nuclei via the short-range strong force. The effective target area presented by a single nucleus for reaction channel $x$ at incident neutron energy $E$ is the microscopic cross section $\sigma_x(E)$, conventionally measured in barns ($1\text{ b} = 10^{-24}\text{ cm}^2 = 10^{-28}\text{ m}^2$).

Neutron–nucleus interactions partition into mutually exclusive channels whose probabilities sum to the total microscopic cross section $\sigma_t$:

$$\sigma_t(E) = \sigma_s(E) + \sigma_a(E) = \left[\sigma_e(E) + \sigma_i(E)\right] + \left[\sigma_\gamma(E) + \sigma_f(E) + \sigma_{p}(E) + \sigma_{\alpha}(E) + \cdots\right],$$

where $\sigma_s$ sums elastic scattering ($\sigma_e$, conserving total kinetic energy) and inelastic scattering ($\sigma_i$, leaving the target nucleus in an excited state above a threshold energy), while absorption $\sigma_a$ sums radiative capture ($\sigma_\gamma$, $(n,\gamma)$), fission ($\sigma_f$), and charged-particle emission channels. In fissile nuclides, the capture-to-fission ratio $\alpha(E) = \sigma_\gamma(E) / \sigma_f(E)$ governs how many neutrons lost to fuel absorption induce fission rather than parasitic capture. Defining $\nu(E)$ as the average prompt-plus-delayed neutrons emitted per fission, the fuel reproduction factor per neutron absorbed in fuel is:

$$\eta(E) = \nu(E)\,\frac{\sigma_f(E)}{\sigma_a(E)} = \frac{\nu(E)}{1 + \alpha(E)}.$$

## 2. First-Principles Derivations

### 2.1 Microscopic-to-Macroscopic Closure and Mean Free Path

Consider a monoenergetic collimated beam of neutron intensity $I(x)$ ($\text{neutrons}/(\text{cm}^2\cdot\text{s})$) impinging normally on a thin homogeneous slab of thickness $dx$ containing target atom number density $N = \rho N_A / M$ ($\text{atoms/cm}^3$). Within unit transverse area, the slab holds $N\,dx$ nuclei; in the dilute non-overlapping target limit ($N \sigma_t dx \ll 1$), the fractional area blocked by channel-$x$ interactions is $N\sigma_x\,dx$. Defining the macroscopic cross section $\Sigma_x = N\sigma_x$ ($\text{cm}^{-1}$), or $\Sigma_x = \sum_i N_i \sigma_{x,i}$ for a homogeneous mixture with $N_i = w_i \rho_{\text{mix}} N_A / M_i$, the attenuation of the uncollided beam satisfies:

$$dI = -I(x)\,\Sigma_t\,dx \quad \Longrightarrow \quad I(x) = I_0\,e^{-\Sigma_t x}.$$

Because $e^{-\Sigma_t x}$ is the survival probability over distance $x$ and $\Sigma_t\,dx$ is the conditional collision probability in $[x, x + dx]$, the probability density for first collision at distance $x$ is $p(x) = \Sigma_t e^{-\Sigma_t x}$. Integrating by parts gives the neutron mean free path $\lambda$:

$$\lambda = \langle x \rangle = \int_0^\infty x\,\Sigma_t\,e^{-\Sigma_t x}\,dx = \frac{1}{\Sigma_t} \quad [\text{cm}].$$

Extending from a collimated beam to an arbitrary isotropic or anisotropic distribution of neutrons with speed $v(E)$ and energy-differential number density $n(\mathbf{r}, E)$, each neutron sweeps path length $v\,dt$ in time $dt$. Thus the scalar neutron flux $\phi(\mathbf{r}, E) = v(E)\,n(\mathbf{r}, E)$ represents total track length per unit volume per unit time, closing the volumetric reaction rate density $R_x$ and thermal fission power $P_{\text{th}}$ ($E_R \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$):

$$R_x(\mathbf{r}) = \int_0^\infty \Sigma_x(E)\,\phi(\mathbf{r}, E)\,dE, \qquad P_{\text{th}} = E_R \int_V \Sigma_f\,\phi\,dV.$$

### 2.2 Maxwellian Thermal Flux Averaging of a $1/v$ Absorber

In a non-absorbing thermal moderator at temperature $T$, thermalized neutrons follow the Maxwell–Boltzmann speed distribution $n(v)\,dv = n_{\text{th}}\,\frac{4}{\sqrt{\pi}}\left(\frac{m_n}{2 k_B T}\right)^{3/2} v^2 \exp\!\left(-\frac{m_n v^2}{2 k_B T}\right)dv$. Substituting kinetic energy $E = \frac{1}{2} m_n v^2$ converts the scalar flux spectrum $\phi_M(E) = v\,n(E)$ into:

$$\phi_M(E)\,dE = \phi_{\text{th}}\,\frac{E}{(k_B T)^2}\,e^{-E/(k_B T)}\,dE,$$

where total thermal flux $\phi_{\text{th}} = \int_0^\infty \phi_M(E)\,dE = n_{\text{th}}\,\bar{v}(T)$ is determined by the Maxwellian mean speed $\bar{v}(T)$. Integrating $v\,n(v)$ using $\int_0^\infty u^3 e^{-u^2}\,du = 1/2$ relates $\bar{v}(T)$ to the most probable speed $v_p(T) = \sqrt{2 k_B T / m_n}$ (at $T_0 = 293.6\text{ K}$, $v_0 = v_p(T_0) = 2200\text{ m/s}$ and $E_0 = k_B T_0 = 0.0253\text{ eV}$):

$$\bar{v}(T) = \frac{2}{\sqrt{\pi}}\,v_p(T) = \frac{2}{\sqrt{\pi}}\,v_0\sqrt{\frac{T}{T_0}}.$$

Now evaluate the absorption reaction rate for a pure $1/v$ absorber, whose cross section satisfies $\sigma_a(v) = \sigma_a(v_0)\,(v_0 / v) = \sigma_a(E_0)\sqrt{E_0 / E}$:

$$R_a = \int_0^\infty N\,\sigma_a(v)\,v\,n(v)\,dv = N\,\sigma_a(v_0)\,v_0 \int_0^\infty n(v)\,dv = N\,\sigma_a(v_0)\,v_0\,n_{\text{th}}.$$

Notice the remarkable cancellation: $v$ drops out identically, so $R_a$ depends solely on thermal neutron density $n_{\text{th}}$ and is **strictly independent of neutron temperature $T$**! However, defining the flux-averaged effective thermal cross section $\bar{\sigma}_a(T)$ via $R_a = N\,\bar{\sigma}_a(T)\,\phi_{\text{th}} = N\,\bar{\sigma}_a(T)\,\bar{v}(T)\,n_{\text{th}}$ divides by $\bar{v}(T)$:

$$\bar{\sigma}_a(T) = \sigma_a(E_0)\,\frac{v_0}{\bar{v}(T)} = \frac{\sqrt{\pi}}{2}\sqrt{\frac{T_0}{T}}\,\sigma_a(E_0)\,g_a(T),$$

where $g_a(T)$ is the non-$1/v$ Westcott factor ($g_a = 1$ for an exact $1/v$ absorber, and $g_a \neq 1$ when low-lying resonances distort the thermal wing). Equivalently, verifying directly in energy coordinates with $x = E/(k_B T)$ gives $\int_0^\infty x^{1/2} e^{-x}\,dx = \Gamma(3/2) = \sqrt{\pi}/2$.

### 2.3 Single-Level Breit–Wigner Resonance and Doppler Broadening

Near an isolated compound-nucleus energy level $E_r$ with neutron scattering width $\Gamma_n$, radiative capture width $\Gamma_\gamma$, and total level width $\Gamma = \Gamma_n + \Gamma_\gamma + \cdots$, the zero-temperature ($T = 0$) single-level Breit–Wigner radiative capture cross section is:

$$\sigma_\gamma(E) = \sigma_0\,\frac{\Gamma_\gamma}{\Gamma}\sqrt{\frac{E_r}{E}}\,\frac{1}{1 + y^2}, \qquad y = \frac{2(E - E_r)}{\Gamma},$$

where $\sigma_0$ is the peak total resonance cross section at $E = E_r$. Because $\Gamma \ll E_r$ for sharp epithermal resonances in heavy nuclei, $\sqrt{E_r / E} \approx 1$ across the peak, so integrating over all energies gives a closed Lorentzian resonance area:

$$\int_{-\infty}^{\infty} \sigma_\gamma(E)\,dE \approx \sigma_0\,\frac{\Gamma_\gamma}{\Gamma}\cdot\frac{\Gamma}{2}\int_{-\infty}^{\infty}\frac{dy}{1 + y^2} = \frac{\pi}{2}\,\sigma_0\,\Gamma_\gamma.$$

At finite fuel temperature $T > 0$, target nuclei of mass $A\,m_n$ vibrate with Maxwellian velocity distribution along the neutron beam direction. Averaging the relative-speed reaction rate over the target velocity distribution convolves the Lorentzian lineshape with a Gaussian kernel of characteristic **Doppler width** $\Delta$:

$$\Delta = \sqrt{\frac{4 E_r k_B T}{A}}, \qquad \bar{\sigma}_\gamma(E, T) = \sigma_0\,\frac{\Gamma_\gamma}{\Gamma}\,\psi(\xi_D, x), \qquad \xi_D = \frac{\Gamma}{\Delta}, \quad x = \frac{2(E - E_r)}{\Gamma},$$

where the Voigt–Doppler broadening function $\psi(\xi_D, x) = \frac{\xi_D}{2\sqrt{\pi}}\int_{-\infty}^{\infty} \frac{\exp[-\xi_D^2(x - y)^2 / 4]}{1 + y^2}\,dy$ satisfies the exact normalization identity $\int_{-\infty}^{\infty} \psi(\xi_D, x)\,dx = \pi$ for every temperature $T$. Consequently, raising fuel temperature lowers the peak height (scaling as $\psi(\xi_D, 0) \to \frac{\sqrt{\pi}}{2}\frac{\Gamma}{\Delta} \propto T^{-1/2}$ when $\Delta \gg \Gamma$) and widens the wings while **strictly conserving the infinitely dilute area $\int \bar{\sigma}_\gamma\,dE$**. Because strong resonances depress the interior neutron flux $\phi(E) \propto 1/\Sigma_t(E)$ at the peak (energy self-shielding), spreading cross-section area into the unshielded wings increases net resonance absorption—the microscopic origin of prompt negative Doppler reactivity feedback.

## 3. Quantitative Scaling & Regime Comparison

| Neutron Energy Regime | Governing Cross-Section Physics | Typical Scale / Dimensionless Group | Modeling Behavior & Limitations |
| --- | --- | --- | --- |
| Cold / sub-Bragg ($E \lesssim 5\text{ meV}$) | Coherent crystal diffraction & phonon scattering | $\lambda_{\text{de Broglie}} \sim a_{\text{lattice}}$ | Dilute-gas $\Sigma = N\sigma$ fails; Bragg edges appear |
| Thermal ($0.005\text{–}0.5\text{ eV}$) | $1/v$ s-wave capture + molecular thermalization | $\bar{\sigma}_a \propto T^{-1/2}$, $\sqrt{\pi}/2 = 0.8862$ | $R_a$ is $T$-invariant for $g_a = 1$; chemical binding modifies $\sigma_s$ |
| Resolved resonances ($1\text{ eV}\text{–}10\text{ keV}$) | Isolated Breit–Wigner peaks + Doppler Voigt | $\xi_D = \Gamma/\Delta = \Gamma / \sqrt{4 E_r k_B T / A}$ | Conserved area $\frac{\pi}{2}\sigma_0\Gamma_\gamma$; flux dip self-shields peaks |
| Unresolved resonances ($10\text{–}200\text{ keV}$) | Overlapping compound levels ($\bar{D} \lesssim \Delta$) | Statistical level-spacing ratio $\Gamma / \bar{D}$ | Modeled via probability tables or Hauser–Feshbach averages |
| Fast ($0.2\text{–}10\text{ MeV}$) | Potential scattering, inelastic thresholds, $(n,p)/(n,\alpha)$ | $k R_{\text{nuc}} \gtrsim 1$, $\sigma_t \to 2\pi(R_{\text{nuc}} + \hbar / p)^2$ | Smooth energy variation; elastic anisotropy grows forward |

## 4. Worked Example: Synthetic Mixture Cross Section and $1/v$ Thermal Averaging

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

## 5. Model Breakdown & Engineering Confounders

- **Energy and spatial self-shielding:** Homogeneous volume averaging $\Sigma_x = \sum_i N_i \sigma_{x,i}$ breaks down inside lumped fuel pins whenever resonance mean free paths become smaller than pin diameter ($2 R_f \Sigma_t(E_r) \gg 1$), depressing the interior flux and requiring Dancoff–Bell equivalence or multi-group subgroup methods.
- **Spectrum hardening:** Real thermal cores absorb preferentially at low energies ($\sigma_a \propto 1/v$), depleting the low-energy tail of the Maxwellian and shifting the effective neutron temperature $T_n$ above the physical moderator temperature $T_m$.
- **Crystal binding and free-gas breakdown:** Below $\sim 0.5\text{ eV}$ and in solid ceramic lattices, target nuclei obey phonon vibrational spectra rather than an ideal monatomic gas; accurate Doppler broadening replaces physical temperature $T$ with an effective Lamb solid-state temperature $T_{\text{eff}} > T$.
- **Interference scattering:** Near strong resonances, potential scattering interferes coherently with resonant scattering, creating an asymmetric dip just below $E_r$ not captured by the pure symmetric $\psi$ function.

All compositions and cross sections above are synthetic pedagogical models; physical fuel fabrication, enrichment, and licensing evaluations remain strictly excluded.
