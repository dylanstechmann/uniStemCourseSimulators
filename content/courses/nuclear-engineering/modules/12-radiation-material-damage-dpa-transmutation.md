# Radiation-Material Damage Metrics: NRT-DPA Scaling, Fluence Thresholds, and Transmutation Gas Budgets

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Primary Knock-On Atoms and Displacements Per Atom (DPA)

Fast neutrons traversing structural alloys inside a reactor core or radiation shield transfer kinetic energy to lattice nuclei via elastic and inelastic scattering. When a struck lattice atom receives recoil kinetic energy $T$ exceeding the crystalline **threshold displacement energy** $E_d$ (typically $25\text{–}40\text{ eV}$ for engineering alloys), it breaks free of its lattice site as a **primary knock-on atom (PKA)** and initiates a localized ballistic collision cascade that generates vacancy–interstitial Frenkel pairs.

Because neutron energy spectra differ dramatically between thermal-spectrum pressure vessels, fast-spectrum cores, and high-energy $14\text{ MeV}$ fusion environments, raw neutron fluence $\Phi = \int \phi\,dt$ ($\text{neutrons/cm}^2$) cannot compare structural embrittlement or swelling across spectra. Instead, exposure is normalized by **displacements per atom (dpa)**—the spectrum-weighted average number of times each lattice atom is displaced from its crystalline site during irradiation.

## 2. First-Principles Derivations

### 2.1 Elastic PKA Recoil Kinematics and Displacement Threshold Energy

From the center-of-mass elastic collision derivation in Module 3, a neutron of energy $E_n$ scattering off a stationary target nucleus of mass number $A$ retains post-collision energy $E'_n = E_n\left[\frac{1 + \alpha}{2} + \frac{1 - \alpha}{2}\cos\theta_{\text{CM}}\right]$ with $\alpha = \left(\frac{A - 1}{A + 1}\right)^2$. By elastic energy conservation, the recoil kinetic energy transferred to the PKA is $T = E_n - E'_n$:

$$T(\theta_{\text{CM}}) = E_n - E'_n = \frac{1 - \alpha}{2}\,E_n\,(1 - \cos\theta_{\text{CM}}) = \frac{2 A}{(A + 1)^2}\,E_n\,(1 - \cos\theta_{\text{CM}}).$$

Setting $\theta_{\text{CM}} = \pi$ (head-on backscattering) yields the exact **maximum elastic PKA recoil energy** $T_{\max}$:

$$T_{\max} = (1 - \alpha)\,E_n = \frac{4 A}{(A + 1)^2}\,E_n.$$

For isotropic CM scattering ($\cos\theta_{\text{CM}}$ uniform on $[-1, 1]$), the PKA recoil probability density is uniform on $[0, T_{\max}]$: $p(T) = 1 / T_{\max}$, proving that the **average elastic PKA energy** is exactly half the maximum:

$$\bar{T} = \int_0^{T_{\max}} T\,\frac{dT}{T_{\max}} = \frac{1}{2}\,T_{\max} = \frac{2 A}{(A + 1)^2}\,E_n.$$

Inverting $T_{\max} \ge E_d$ identifies the minimum neutron energy $E_{n,\text{th}}$ capable of producing even one elastic displacement:

$$E_{n,\text{th}} = \frac{(A + 1)^2}{4 A}\,E_d.$$

For iron ($A = 56$, $E_d = 40\text{ eV}$), $4A / (A + 1)^2 = 0.06894$, giving $E_{n,\text{th}} \approx 580\text{ eV}$: a $2.0\text{ MeV}$ fast neutron transfers up to $138\text{ keV}$ (average $68.9\text{ keV}$), whereas a $0.0253\text{ eV}$ thermal neutron transfers at most $0.0017\text{ eV} \ll E_d$ via elastic scattering!

### 2.2 Norgett–Robinson–Torrens (NRT) Cascade Model and Annual DPA Rate

As a high-energy PKA slows inside the metal lattice, it loses energy simultaneously to inelastic electronic excitation (which heats electrons without displacing atoms) and elastic nuclear collisions (which knock out secondary atoms). The Robinson–Lindhard energy-partition model separates total recoil energy $T$ into nuclear **damage energy** $T_{\text{dam}} = f_d(T)\,T < T$, where electronic stopping fraction $1 - f_d(T)$ grows monotonically with PKA energy (leaving typically $f_d \approx 0.70\text{–}0.85$ for $10\text{–}100\text{ keV}$ iron PKAs).

In the classic Kinchin–Pease binary hard-sphere cascade model, a moving atom of energy $T_{\text{dam}}$ splits energy equally on average in each collision ($T_{\text{dam}}/2$ per struck partner) until energies fall below $2 E_d$, where further splitting cannot free both atoms, giving $\nu_{\text{KP}} = T_{\text{dam}} / (2 E_d)$. Accounting for realistic screened interatomic potentials and prompt ballistic recombination introduces the empirical efficiency factor $\kappa = 0.8$, yielding the international **Norgett–Robinson–Torrens (NRT)** piecewise displacement function:

$$\nu_{\text{NRT}}(T_{\text{dam}}) = \begin{cases} 0, & T_{\text{dam}} < E_d, \\ 1, & E_d \le T_{\text{dam}} < \dfrac{2 E_d}{0.8} = 2.5\,E_d, \\ \dfrac{0.8\,T_{\text{dam}}}{2\,E_d}, & T_{\text{dam}} \ge 2.5\,E_d. \end{cases}$$

Integrating $\nu_{\text{NRT}}$ over the differential recoil cross section $\frac{d\sigma(E, T)}{dT}$ defines the energy-dependent **displacement damage cross section** $\sigma_D(E)$ ($\text{cm}^2$ or $\text{b}$):

$$\sigma_D(E) = \int_{E_d}^{T_{\max}(E)} \nu_{\text{NRT}}\!\left(T_{\text{dam}}(T)\right)\frac{d\sigma(E, T)}{dT}\,dT.$$

Averaging $\sigma_D(E)$ across the local fast neutron flux spectrum $\phi(E)$ gives the spectrum-averaged damage cross section $\bar{\sigma}_D$ and closes the **cumulative dpa** and **annual dpa rate** ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$):

$$\bar{\sigma}_D = \frac{\int \sigma_D(E)\,\phi(E)\,dE}{\int \phi(E)\,dE}, \qquad \text{dpa} = \bar{\sigma}_D\,\Phi_{\text{fast}} = \bar{\sigma}_D\,\phi_{\text{fast}}\,t, \qquad \dot{D}_{\text{yr}} = \bar{\sigma}_D\,\phi_{\text{fast}}\,(3.1536 \times 10^7\text{ s/yr}).$$

### 2.3 Transmutation $(n, \alpha)$ Helium Production and $\text{appm He/dpa}$ Ratio

Beyond atomic displacements, threshold $(n, \alpha)$ and $(n, p)$ nuclear reactions transmute alloy atoms directly into insoluble **helium** and **hydrogen** gas inside the crystal bulk. For a direct single-step reaction with spectrum-averaged cross section $\sigma_{\text{He}}$ ($\text{cm}^2$) under fluence $\Phi$ in the dilute burnup limit ($\sigma_{\text{He}}\Phi \ll 1$), solving $dN_{\text{He}}/dt = \sigma_{\text{He}}\phi N_{\text{alloy}}$ yields the atomic-parts-per-million ($\text{appm}$) concentration:

$$C_{\text{He}}\ [\text{appm}] = 10^6\,\frac{N_{\text{He}}}{N_{\text{alloy}}} = 10^6\,\sigma_{\text{He}}\,\Phi.$$

Dividing $C_{\text{He}}$ by $\text{dpa} = \bar{\sigma}_D \Phi$ cancels fluence $\Phi$ directly, yielding the spectrum-diagnostic **helium-to-dpa ratio**:

$$\frac{C_{\text{He}}}{\text{dpa}} = 10^6\,\frac{\sigma_{\text{He}}}{\bar{\sigma}_D} \quad [\text{appm He/dpa}].$$

Because direct $(n, \alpha)$ reactions on structural metals typically have multi-MeV energy thresholds, fast fission spectra ($\bar{E} \sim 1\text{–}2\text{ MeV}$) produce only $\sim 0.1\text{–}1\text{ appm He/dpa}$, whereas $14.1\text{ MeV}$ D–T fusion neutrons sit well above $(n, \alpha)$ thresholds and drive $\sim 10\text{–}15\text{ appm He/dpa}$—sharply accelerating helium-stabilized void swelling and grain-boundary embrittlement! An important exception occurs in nickel-bearing stainless steels under thermal spectra via the two-step reaction ${}^{58}\text{Ni}(n, \gamma){}^{59}\text{Ni}(n, \alpha){}^{56}\text{Fe}$: integrating the two-step Bateman transmutation yields early-fluence quadratic growth $N_{\text{He}} \approx \frac{1}{2} N_{58}\,\sigma_{\gamma,58}\,\sigma_{\alpha,59}\,\Phi^2$, dramatically elevating helium levels even in thermal cores.

## 3. Quantitative Scaling & Regime Comparison

| Irradiation Spectrum / Regime | Characteristic Neutron Energy | Typical $\bar{\sigma}_D$ & Annual Rate | Typical $\text{appm He/dpa}$ | Dominant Microstructural Effect |
| --- | --- | --- | --- | --- |
| Thermal vessel wall ($E > 1\text{ MeV}$ tail) | Fission tail attenuated by coolant | $\sim 0.001\text{–}0.05\text{ dpa/yr}$ | $\sim 0.1\text{–}0.5$ | Hardening & ductile-to-brittle shift ($\Delta T_{\text{DBTT}}$) |
| Thermal core internals (Ni-bearing steel) | Mixed thermal + fast | $\sim 2\text{–}10\text{ dpa/yr}$ | $5\text{–}20$ (via ${}^{59}\text{Ni}$ two-step) | Irradiation-assisted stress corrosion & swelling |
| Fast-spectrum core cladding | $\bar{E} \sim 0.2\text{–}1\text{ MeV}$ | $\sim 20\text{–}50\text{ dpa/yr}$ | $\sim 0.2\text{–}0.6$ | High-dose void swelling ($0.3\text{–}0.5\,T_m$) & creep |
| High-energy $14\text{ MeV}$ neutron first wall | $E_n = 14.1\text{ MeV}$ | $\sim 10\text{–}20\text{ dpa/yr}$ | $\sim 10\text{–}15$ | Severe helium bubble growth & intergranular embrittlement |
| Thermal $(n, \gamma)$ recoil only | $E_n \approx 0.025\text{ eV}$ | Elastic $T_{\max} \ll E_d$ | Negligible (except B/Ni) | Capture-gamma recoil ($T_\gamma = E_\gamma^2 / (2 M c^2) \sim 300\text{ eV}$) |

## 4. Worked Example: Synthetic Alloy Cascade, DPA Rate, and Helium Budget

Consider a synthetic structural alloy of mass number $A = 56$ with threshold displacement energy $E_d = 40.0\text{ eV}$, irradiated in a fast neutron flux $\phi_{\text{fast}} = 2.50 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$ having spectrum-averaged damage cross section $\bar{\sigma}_D = 9.00 \times 10^{-22}\text{ cm}^2$ ($900\text{ b}$) and effective helium-production cross section $\sigma_{\text{He}} = 4.50 \times 10^{-28}\text{ cm}^2$ ($0.450\text{ mb}$):

1. **Maximum elastic PKA energy from a $1.50\text{ MeV}$ neutron:**
   $$T_{\max} = \frac{4(56)}{(57)^2}(1.50\text{ MeV}) = 0.06894 \times 1.50 \times 10^6\text{ eV} = 103.4\text{ keV}.$$
2. **NRT displacements for a single PKA with damage energy $T_{\text{dam}} = 40.0\text{ keV}$:**
   $$\nu_{\text{NRT}} = \frac{0.8 \times 40{,}000}{2 \times 40.0} = 400\text{ displacements}.$$
3. **Annual dpa rate ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$):**
   - Annual fast fluence: $\Phi_{\text{yr}} = 2.50 \times 10^{14} \times 3.1536 \times 10^7 = 7.884 \times 10^{21}\text{ cm}^{-2}$.
   - Annual damage: $\text{dpa/yr} = 9.00 \times 10^{-22} \times 7.884 \times 10^{21} = 7.096\text{ dpa/yr}$.
4. **Helium accumulation in one year and $\text{appm He/dpa}$ ratio:**
   $$C_{\text{He}} = 10^6 \times (4.50 \times 10^{-28}) \times (7.884 \times 10^{21}) = 3.548\text{ appm}, \qquad \frac{C_{\text{He}}}{\text{dpa}} = \frac{3.548}{7.096} = 0.500\text{ appm He/dpa}.$$

## 5. Model Breakdown & Engineering Confounders

- **In-cascade thermal-spike recombination (arc-dpa vs. NRT-dpa):** Molecular dynamics simulations reveal that high-energy cascades melt locally for picoseconds, allowing $60\text{–}70\%$ of NRT Frenkel pairs to recombine athermally; the modern **athermal recombination-corrected (arc-dpa)** standard scales down surviving primary defects by an energy-dependent efficiency factor $\xi_{\text{arc}}(T_{\text{dam}}) \approx 0.25\text{–}0.35$ at high $T_{\text{dam}}$.
- **Temperature window and dose-rate effects:** Identical dpa produces vastly different engineering outcomes across homologous temperature $T / T_m$: low temperatures ($T < 0.3\,T_m$) cause immobile defect hardening, intermediate temperatures ($0.3\text{–}0.5\,T_m$) drive peak void swelling, and high temperatures ($T > 0.5\,T_m$) anneal vacancies while mobilizing helium to grain boundaries.
- **Crystal orientation anisotropy of $E_d$:** The threshold displacement energy $E_d$ varies by $2\text{–}3\times$ across crystallographic directions ($\langle 100 \rangle$, $\langle 110 \rangle$, $\langle 111 \rangle$); NRT uses a single isotropic effective average.
- **Inelastic and charged-particle recoils:** Above $\sim 1\text{ MeV}$, inelastic scattering, $(n, 2n)$, and $(n, \alpha)$ alpha-recoil kicks add non-elastic PKA energy spectra omitted from pure elastic $T_{\max} = \frac{4A}{(A+1)^2} E_n$ estimates.

All cross sections and fluxes above are synthetic teaching inputs; structural vessel surveillance licensing and commercial material certification remain strictly excluded.
