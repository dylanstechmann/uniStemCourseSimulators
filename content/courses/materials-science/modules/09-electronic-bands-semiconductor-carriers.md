# Electronic band structure and semiconductor carrier statistics

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All bandgaps, effective masses, mobilities, doping densities and carrier statistics below are synthetic fictional models. They are not semiconductor foundry recipes, device specifications or material approvals.

## 1. Energy bands, effective mass, and electrical class topology

When $N$ isolated atoms assemble into a periodic crystal lattice, overlapping atomic wavefunctions split discrete energy levels into quasi-continuous allowed energy bands separated by forbidden energy gaps. Near a parabolic band extremum, dispersion $E(k)$ defines the carrier **effective mass** $m^*$, which incorporates crystal-lattice periodic forces into semiclassical transport:

$$m^* = \hbar^2 \left(\frac{\mathrm{d}^2 E}{\mathrm{d}k^2}\right)^{-1}$$

At $T = 0\text{ K}$, the highest completely filled band in a non-metal is the **valence band** (top edge $E_v$) and the lowest empty band is the **conduction band** (bottom edge $E_c$), separated by the **bandgap** $E_g = E_c - E_v$. Band topology separates idealized low-temperature electrical classes:
- **Metals** possess a partially filled band or overlapping valence and conduction bands, supplying abundant unoccupied states immediately above the Fermi energy $E_F$.
- **Insulators** exhibit a filled valence band separated from an empty conduction band by a wide bandgap ($E_g \gtrsim 4\text{ eV}$), leaving negligible thermal carriers near $300\text{ K}$.
- **Semiconductors** have an intermediate bandgap ($E_g \approx 0.1\text{–}3.5\text{ eV}$), enabling thermal generation, optical excitation, and intentional impurity doping to span over ten orders of magnitude in conductivity.

Bandgap alone never certifies device suitability; carrier lifetime, surface recombination, trap states, grain boundaries, and contact resistance remain separate evidence channels.

## 2. First-principles derivations: Fermi–Dirac statistics, mass action, neutrality, and drift

### A. Fermi–Dirac occupancy and Boltzmann non-degenerate limit

Because electrons are indistinguishable fermions obeying the Pauli exclusion principle, maximizing statistical multiplicity at fixed particle count and energy yields the **Fermi–Dirac occupancy probability** $f(E)$ for an allowed quantum state at energy $E$:

$$f(E) = \frac{1}{1 + \exp\!\left(\frac{E - E_F}{k_B T}\right)}$$

where $k_B = 8.6173 \times 10^{-5}\text{ eV/K}$ ($k_B T \approx 0.02585\text{ eV}$ at $300\text{ K}$). By inspection, $f(E_F) = 1/2$ exactly at every $T > 0$, and $1 - f(E)$ gives the probability that a state is empty (occupied by a **hole**). For a fictional state at $E - E_F = 0.10\text{ eV}$ when $k_B T = 0.025\text{ eV}$, the ratio is $(E - E_F)/(k_B T) = 4.0$, giving exact occupancy:

$$f(E) = \frac{1}{1 + e^4} = \frac{1}{1 + 54.59815\dots} = \mathbf{0.0179862\dots}$$

Replacing $f(E)$ by the **Maxwell–Boltzmann tail** $\exp[-(E - E_F)/(k_B T)]$ yields $e^{-4} = 0.018316$, overestimating occupancy by $1.8\%$ even at $4 k_B T$ and failing severely when $E - E_F \lesssim 3 k_B T$ (degenerate regime).

### B. Band-edge integral derivation of $n$, $p$, $n_i$, and the law of mass action

In a three-dimensional parabolic conduction band ($E \ge E_c$), the density of allowed electronic states per unit volume is $g_c(E) = \frac{1}{2\pi^2}\left(\frac{2 m_e^*}{\hbar^2}\right)^{3/2}\sqrt{E - E_c}$. In the non-degenerate limit ($E_c - E_F \gg k_B T$), integrating $g_c(E) f(E)$ over the conduction band using $\int_0^\infty u^{1/2} e^{-u}\,\mathrm{d}u = \sqrt{\pi}/2$ yields the equilibrium electron density $n$, and an identical hole integration yields $p$:

$$n = \int_{E_c}^{\infty} g_c(E) f(E)\,\mathrm{d}E = N_c \exp\!\left(-\frac{E_c - E_F}{k_B T}\right), \qquad p = N_v \exp\!\left(-\frac{E_F - E_v}{k_B T}\right)$$

where the effective band-edge densities of states scale as $T^{3/2}$:

$$N_c = 2\left(\frac{2\pi m_e^* k_B T}{h^2}\right)^{3/2}, \qquad N_v = 2\left(\frac{2\pi m_h^* k_B T}{h^2}\right)^{3/2}$$

Multiplying $n$ and $p$ cancels $E_F$ identically, proving the **law of mass action** for any non-degenerate semiconductor in thermal equilibrium:

$$n p = N_c N_v \exp\!\left(-\frac{E_c - E_v}{k_B T}\right) = N_c N_v \exp\!\left(-\frac{E_g}{k_B T}\right) \equiv n_i^2 \implies n_i = \sqrt{N_c N_v}\exp\!\left(-\frac{E_g}{2 k_B T}\right)$$

Setting $n = p = n_i$ in an undoped crystal locates the **intrinsic Fermi level** $E_{Fi}$ near mid-gap with a small effective-mass offset:

$$E_{Fi} = \frac{E_c + E_v}{2} + \frac{3}{4} k_B T \ln\!\left(\frac{m_h^*}{m_e^*}\right)$$

Expressing $n$ and $p$ relative to $E_{Fi}$ yields the compact relation $n = n_i \exp[(E_F - E_{Fi})/(k_B T)]$, which inverts directly to the **extrinsic Fermi-level shift**:

$$E_F - E_{Fi} = k_B T \ln\!\left(\frac{n}{n_i}\right)$$

### C. Charge neutrality, extrinsic doping, and drift-Hall transport

With ionized substitutional donors $N_d^+$ and acceptors $N_a^-$, bulk **charge neutrality** requires $n + N_a^- = p + N_d^+$. Substituting $p = n_i^2 / n$ under full ionization ($N_d^+ = N_d$, $N_a^- = N_a$) produces a quadratic equation whose exact physical positive root (for net n-type $N_d > N_a$) is:

$$n = \frac{N_d - N_a}{2} + \sqrt{\left(\frac{N_d - N_a}{2}\right)^2 + n_i^2}, \qquad p = \frac{n_i^2}{n}$$

When $N_d - N_a \gg n_i$ (and $N_a = 0$), this simplifies cleanly to $n \approx N_d$ and $p = n_i^2 / N_d$. Consider three linked fictional calculations:
1. **Minority carrier suppression:** With $n_i = 1.5 \times 10^{16}\text{ m}^{-3}$ and fully ionized $N_d = 3.0 \times 10^{22}\text{ m}^{-3}$:
   $$p = \frac{(1.5 \times 10^{16})^2}{3.0 \times 10^{22}} = \frac{2.25 \times 10^{32}}{3.0 \times 10^{22}} = \mathbf{7.5 \times 10^{9}\text{ m}^{-3}}$$
2. **Extrinsic Fermi shift:** With $k_B T = 0.025\text{ eV}$, $n_i = 1.0 \times 10^{16}\text{ m}^{-3}$, and $N_d = 1.0 \times 10^{22}\text{ m}^{-3}$ ($N_d / n_i = 10^6$):
   $$E_F - E_{Fi} = 0.025 \ln(10^6) = 0.025 \times 6\ln(10) \approx \mathbf{0.3454\text{ eV}}$$
3. **Drift conductivity:** Under a weak uniform electric field $\mathcal{E}$, carriers drift with mean velocities $v_d = \mu \mathcal{E}$, summing to conductivity $\sigma = q(n\mu_n + p\mu_p)$ ($q = 1.602 \times 10^{-19}\text{ C}$, resistivity $\rho = 1/\sigma$). With fictional $n = 2.0 \times 10^{22}\text{ m}^{-3}$, $\mu_n = 0.12\text{ m}^2/(\text{V}\cdot\text{s})$, $p = 5.0 \times 10^{9}\text{ m}^{-3}$, and $\mu_p = 0.04\text{ m}^2/(\text{V}\cdot\text{s})$:
   $$\sigma = 1.602 \times 10^{-19}\left(2.0 \times 10^{22} \times 0.12 + 5.0 \times 10^{9} \times 0.04\right) \approx \mathbf{384.48\text{ S/m}}$$

Because carrier scattering from thermal lattice vibrations ($\mu_L \propto T^{-3/2}$) and ionized impurities ($\mu_I \propto T^{+3/2} / N_{\text{ion}}$) acts in series, net mobility follows **Matthiessen's rule** $1/\mu = 1/\mu_L + 1/\mu_I$. Meanwhile, carrier diffusion coefficient and mobility obey the **Einstein relation** $D_n / \mu_n = k_B T / q$, and a transverse magnetic field produces a **Hall coefficient** $R_H \approx -1/(n q)$ (for n-type), decoupling carrier concentration $n$ from mobility $\mu_n = |R_H|\sigma$.

## 3. Quantitative temperature and doping regime comparison

| Temperature / doping regime | Carrier density behavior | Dominant scattering & $\mu(T)$ | Conductivity $\sigma(T)$ slope | Key diagnostic assumption |
| --- | --- | --- | --- | --- |
| Freeze-out (low $T$) | $n \ll N_d$, rises steeply as donors ionize | Ionized-impurity scattering ($\mu \propto T^{+3/2}$) | $\mathrm{d}\sigma/\mathrm{d}T > 0$ (strong rise) | Requires donor ionization energy $E_d$ |
| Extrinsic saturation (mid $T$) | $n \approx N_d - N_a \approx \text{const}$ | Phonon scattering ($\mu \propto T^{-3/2}$) | $\mathrm{d}\sigma/\mathrm{d}T < 0$ (mild dip) | Full ionization and $N_d \gg n_i(T)$ |
| Intrinsic (high $T$) | $n \approx p \approx n_i \propto T^{3/2} e^{-E_g/(2 k_B T)}$ | Phonon scattering ($\mu \propto T^{-3/2}$) | $\mathrm{d}\sigma/\mathrm{d}T \gg 0$ (exponential surge) | Doping control lost once $n_i \gtrsim N_d$ |
| Degenerate ($N_d \gtrsim N_c$) | $E_F$ enters conduction band | Heavy impurity & screening | Metallic-like weak $T$ dependence | Boltzmann tail and $np = n_i^2$ break down |

## 4. Failure modes, confounders, and model-boundary limits

1. **Degenerate-doping failure of mass action:** When heavy doping pushes $E_F$ within $\sim 3 k_B T$ of $E_c$ (or into the band), Fermi–Dirac integrals replace exponentials, bandgap narrowing shrinks $E_g$, and $np = n_i^2$ fails quantitatively.
2. **Conflating carrier density with mobility:** A single bulk conductivity $\sigma$ cannot distinguish a lightly doped high-mobility crystal from a heavily doped defective crystal, nor separate intentional dopants from electrically active vacancies or grain-boundary traps. Independent Hall-effect and temperature-sweep evidence is required; missing mobility or ionization records remain unknown.
3. **High-field and non-equilibrium breakdown:** Linear drift $\sigma = q(n\mu_n + p\mu_p)$ breaks down at high electric fields (carrier velocity saturation and impact ionization) and under optical injection or junction bias where quasi-Fermi levels split ($np \ne n_i^2$).
4. **Non-operational boundary:** No foundry doping recipe, lithography step, p–n junction reliability model, standard-specific compliance, or device approval is supplied here.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) serve as link-only scope comparators; Bloch-wave DFT calculations and transistor device physics remain deferred.
