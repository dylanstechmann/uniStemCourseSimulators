# Band Structure, Intrinsic & Extrinsic Carrier Statistics, and the Mass-Action Law

## Learning aims

Every silicon transistor, solar cell, photodiode, and integrated micromachined sensor rests on one remarkable quantum-mechanical fact: adding a few parts per million of substitutional Group III or Group V impurity atoms to crystalline silicon can change its electrical conductivity by six to ten orders of magnitude while selecting whether conduction proceeds mainly through negatively charged conduction-band electrons or positively charged valence-band holes. Unlike metals, where a dense sea of free electrons fixes conductivity within a narrow range, or insulators, where wide energy gaps freeze out nearly all mobile carriers at room temperature, semiconductors sit in an engineered middle ground where doping, temperature, electric fields, and light sculpt carrier populations over vast dynamic ranges. This opening lesson builds the equilibrium statistical foundation of semiconductor devices: periodic crystal energy bands, effective densities of states, Fermi-Dirac versus Boltzmann occupancy, intrinsic carrier concentration $n_i$, substitutional doping and charge neutrality, the mass-action law $n_0 p_0 = n_i^2$, and the boundaries where non-degenerate models fail.

## Energy bands, effective mass, and effective density of states

When isolated silicon atoms condense into a diamond-cubic crystal lattice with lattice constant $a = 0.543\ \mathrm{nm}$, overlapping $3s$ and $3p$ atomic orbitals split into quasi-continuous allowed energy bands separated by a forbidden bandgap $E_g$. At $T = 300\ \mathrm{K}$, crystalline silicon has an indirect bandgap $E_g = 1.12\ \mathrm{eV}$ separating the top of the valence band $E_v$ from the bottom of the conduction band $E_c$. Because the conduction-band minimum and valence-band maximum sit at different crystal momenta $\mathbf{k}$ in silicon's Brillouin zone, interband optical absorption or radiative recombination near the band edge requires simultaneous phonon momentum exchange, making silicon an excellent photodiode and solar absorber over micron thicknesses while making it an inefficient direct light-emitting diode compared with direct-bandgap III–V semiconductors such as $\mathrm{GaAs}$.

Near the band edges, the periodic crystal potential enters carrier dynamics cleanly through parabolic effective-mass dispersion relations, replacing the bare electron mass $m_0$ with density-of-states effective masses $m_n^*$ for electrons and $m_p^*$ for holes. Integrating the three-dimensional parabolic density of states $g_c(E)$ against the thermal occupancy probability produces an effective concentration of available states lumped at each band edge—the effective conduction-band density of states $N_c$ and valence-band density of states $N_v$:

$$
N_c = 2 \left(\frac{2\pi m_n^* k_B T}{h^2}\right)^{3/2}, \qquad N_v = 2 \left(\frac{2\pi m_p^* k_B T}{h^2}\right)^{3/2},
$$

where $h = 6.62607 \times 10^{-34}\ \mathrm{J\cdot s}$ is Planck's constant and $k_B = 1.38065 \times 10^{-23}\ \mathrm{J/K} = 8.61733 \times 10^{-5}\ \mathrm{eV/K}$ is the Boltzmann constant. At $T = 300\ \mathrm{K}$, synthetic silicon teaching values are $N_c \approx 2.80 \times 10^{19}\ \mathrm{cm}^{-3}$ and $N_v \approx 1.04 \times 10^{19}\ \mathrm{cm}^{-3}$, scaling smoothly as $T^{3/2}$ with absolute temperature. Notice how much smaller these effective band-edge state densities are than silicon's atomic lattice density ($5.0 \times 10^{22}\ \mathrm{cm}^{-3}$): only states within a few $k_B T$ of $E_c$ or $E_v$ participate in room-temperature thermal transport.

## Derivation: Fermi-Dirac occupancy, mass-action law, and charge neutrality

Because electrons are spin-$1/2$ fermions obeying the Pauli exclusion principle, the equilibrium probability $f(E)$ that an allowed quantum state at energy $E$ is occupied at temperature $T$ follows the Fermi-Dirac distribution centered on the Fermi level (electrochemical potential) $E_F$:

$$
f(E) = \frac{1}{1 + \exp\!\left(\dfrac{E - E_F}{k_B T}\right)}, \qquad 1 - f(E) = \frac{1}{1 + \exp\!\left(\dfrac{E_F - E}{k_B T}\right)},
$$

where $1 - f(E)$ gives the probability that a valence-band state is unoccupied—that is, occupied by a hole. At $E = E_F$, $f(E_F) = 1/2$ exactly at any finite temperature. At $T = 300\ \mathrm{K}$, the thermal energy scale is $k_B T = 0.025852\ \mathrm{eV}$ ($25.85\ \mathrm{meV}$). Whenever the Fermi level lies inside the bandgap at least $3 k_B T$ ($\approx 0.078\ \mathrm{eV}$) below $E_c$ and at least $3 k_B T$ above $E_v$—the **non-degenerate** semiconductor regime—the exponential term dominates unity in the denominator, reducing Fermi-Dirac occupancy to the classical Boltzmann tail:

$$
f(E) \approx \exp\!\left(-\frac{E - E_F}{k_B T}\right) \quad (E - E_F \ge 3 k_B T), \qquad 1 - f(E) \approx \exp\!\left(-\frac{E_F - E}{k_B T}\right) \quad (E_F - E \ge 3 k_B T).
$$

Evaluating the error at the $3 k_B T$ boundary clarifies the approximation's precision: exact Fermi-Dirac occupancy is $1 / (1 + e^3) = 4.743\%$, whereas Boltzmann gives $e^{-3} = 4.979\%$—an overestimate of roughly $5\%$ that shrinks below $0.7\%$ at $5 k_B T$.

Integrating the parabolic band density of states weighted by the Boltzmann tail yields closed-form equilibrium electron ($n_0$) and hole ($p_0$) concentrations:

$$
n_0 = N_c \exp\!\left(-\frac{E_c - E_F}{k_B T}\right), \qquad p_0 = N_v \exp\!\left(-\frac{E_F - E_v}{k_B T}\right).
$$

Now multiply $n_0$ and $p_0$ together. The Fermi level $E_F$ cancels identically out of the exponent, leaving only the bandgap $E_g = E_c - E_v$:

$$
n_0 p_0 = N_c N_v \exp\!\left(-\frac{E_c - E_v}{k_B T}\right) = N_c N_v \exp\!\left(-\frac{E_g}{k_B T}\right) \equiv n_i^2.
$$

This identity is the **mass-action law**. In ultra-pure (intrinsic) silicon with zero dopants, charge neutrality demands $n_0 = p_0 = n_i$, defining both the intrinsic carrier concentration $n_i$ and the intrinsic Fermi level $E_i$:

$$
n_i = \sqrt{N_c N_v}\,\exp\!\left(-\frac{E_g}{2 k_B T}\right), \qquad E_i = \frac{E_c + E_v}{2} + \frac{k_B T}{2}\ln\!\left(\frac{N_v}{N_c}\right).
$$

Because $\ln(N_v / N_c)$ is small, $E_i$ sits within $\sim 13\ \mathrm{meV}$ of exact midgap at $300\ \mathrm{K}$. In this course we adopt the standard synthetic $300\ \mathrm{K}$ silicon baseline $n_i = 1.00 \times 10^{10}\ \mathrm{cm}^{-3}$ so calculations stay transparent and uniform across modules. Rewriting $n_0$ and $p_0$ relative to $n_i$ and $E_i$ provides an elegant logarithmic link between carrier concentration and Fermi-level shift:

$$
n_0 = n_i \exp\!\left(\frac{E_F - E_i}{k_B T}\right), \qquad p_0 = n_i \exp\!\left(\frac{E_i - E_F}{k_B T}\right), \qquad E_F - E_i = k_B T \ln\!\left(\frac{n_0}{n_i}\right).
$$

At $300\ \mathrm{K}$, $k_B T \ln(10) = 0.05953\ \mathrm{eV}$, so every factor-of-ten increase in majority electron concentration shifts $E_F$ upward by $59.53\ \mathrm{meV}$ toward the conduction band.

To solve for carrier concentrations in doped or compensated silicon containing both substitutional donors (such as phosphorus or arsenic, concentration $N_d$, ionized density $N_d^+$) and acceptors (such as boron, concentration $N_a$, ionized density $N_a^-$), invoke macroscopic **space-charge neutrality** in any uniform bulk region:

$$
p_0 + N_d^+ = n_0 + N_a^-.
$$

At $300\ \mathrm{K}$, shallow Group III and V dopants in silicon have binding energies near $45\ \mathrm{meV}$, small enough that nearly $100\%$ of dopants ionize ($N_d^+ \approx N_d$, $N_a^- \approx N_a$)—the **extrinsic complete-ionization regime**. Substituting $p_0 = n_i^2 / n_0$ into charge neutrality yields a quadratic equation in $n_0$ whose exact non-degenerate solution for net n-type material ($N_d > N_a$) is:

$$
n_0 = \frac{N_d - N_a}{2} + \sqrt{\left(\frac{N_d - N_a}{2}\right)^2 + n_i^2}, \qquad p_0 = \frac{n_i^2}{n_0}.
$$

Whenever net doping vastly exceeds the intrinsic density ($N_d - N_a \gg n_i$), the square root collapses cleanly to $n_0 \approx N_d - N_a$ and $p_0 \approx n_i^2 / (N_d - N_a)$. Conversely, in net p-type material ($N_a - N_d \gg n_i$), $p_0 \approx N_a - N_d$ and $n_0 \approx n_i^2 / (N_a - N_d)$. Notice the dramatic leverage of mass action: doping silicon n-type to $10^{16}\ \mathrm{cm}^{-3}$ raises electrons six decades above $n_i$ while simultaneously suppressing minority holes six decades below $n_i$—twelve orders of magnitude separating majority and minority densities!

## Fully worked example

Consider a synthetic crystalline silicon bar at $T = 300\ \mathrm{K}$ ($k_B T = 0.025852\ \mathrm{eV}$, $n_i = 1.00 \times 10^{10}\ \mathrm{cm}^{-3}$). We evaluate four canonical carrier-statistics calculations that anchor later PN-junction and MOS models.

1. **Uncompensated n-type wafer ($N_d = 2.50 \times 10^{16}\ \mathrm{cm}^{-3}$, $N_a = 0$):** Because $N_d \gg n_i$, complete ionization sets $n_0 \approx 2.50 \times 10^{16}\ \mathrm{cm}^{-3}$. By the mass-action law, the equilibrium minority hole concentration is:
   $$
   p_0 = \frac{n_i^2}{n_0} = \frac{(1.00 \times 10^{10})^2}{2.50 \times 10^{16}} = \frac{1.00 \times 10^{20}}{2.50 \times 10^{16}} = 4000\ \mathrm{cm}^{-3}.
   $$
   If a lightly doped sensor region instead uses $N_d = 5.00 \times 10^{15}\ \mathrm{cm}^{-3}$, minority holes rise five-fold to $p_0 = 20{,}000\ \mathrm{cm}^{-3}$, directly increasing minority-carrier diffusion leakage in reverse-biased junctions.

2. **Fermi-level position for $N_d = 1.00 \times 10^{16}\ \mathrm{cm}^{-3}$:** The ratio $n_0 / n_i = 10^6$ shifts the Fermi level above intrinsic midgap by:
   $$
   E_F - E_i = k_B T \ln(10^6) = (0.025852)(13.8155) = 0.3572\ \mathrm{eV}.
   $$
   Because half the silicon bandgap is $E_g / 2 = 0.560\ \mathrm{eV}$, $E_c - E_F \approx 0.203\ \mathrm{eV} \approx 7.8\,k_B T$, confirming comfortably non-degenerate Boltzmann behavior.

3. **Exact Fermi-Dirac occupancy near $E_F$:** For a quantum state located exactly $2\,k_B T = 0.05170\ \mathrm{eV}$ above $E_F$, exact occupancy is:
   $$
   f(E) = \frac{1}{1 + e^2} = \frac{1}{1 + 7.3891} = 0.11920 = 11.92\%.
   $$
   At $3\,k_B T$ above $E_F$, exact occupancy drops to $1 / (1 + e^3) = 4.743\%$, compared with Boltzmann's $4.979\%$.

4. **Compensated silicon bar ($N_d = 8.00 \times 10^{16}\ \mathrm{cm}^{-3}$, $N_a = 3.00 \times 10^{16}\ \mathrm{cm}^{-3}$):** Counter-doping leaves net ionized donor excess $N_d - N_a = 5.00 \times 10^{16}\ \mathrm{cm}^{-3} \gg n_i$, giving majority $n_0 = 5.00 \times 10^{16}\ \mathrm{cm}^{-3}$ and equilibrium minority holes:
   $$
   p_0 = \frac{1.00 \times 10^{20}}{5.00 \times 10^{16}} = 2000\ \mathrm{cm}^{-3}.
   $$
   Even though compensated silicon has the same $n_0$ and $p_0$ as uncompensated silicon doped at $5.00 \times 10^{16}\ \mathrm{cm}^{-3}$, it contains $1.10 \times 10^{17}\ \mathrm{cm}^{-3}$ total ionized impurity centers ($N_d^+ + N_a^-$), which depresses carrier mobility as analyzed in Module 2.

## Regimes and model breakdown

Three physical boundaries mark where the simple complete-ionization Boltzmann model $n_0 \approx N_d - N_a$, $p_0 = n_i^2 / n_0$ fails:

- **Cryogenic carrier freeze-out ($T \lesssim 100\ \mathrm{K}$):** When thermal energy $k_B T$ drops below dopant ionization energy ($\sim 45\ \mathrm{meV}$ in Si), electrons recapture onto donor ions so $N_d^+ < N_d$, and bulk carrier density falls exponentially with cooling.
- **High-temperature intrinsic runaway ($n_i(T) \gtrsim |N_d - N_a|$):** Because $n_i \propto \exp(-E_g / (2 k_B T))$, heating a lightly doped silicon sensor ($N_d = 10^{14}\ \mathrm{cm}^{-3}$) above $\sim 450\text{–}500\ \mathrm{K}$ raises $n_i$ above $N_d$; thermally generated electron-hole pairs overwhelm the dopants, $E_F$ collapses back toward midgap, and PN junctions lose rectification. Wide-bandgap semiconductors such as $\mathrm{SiC}$ ($3.26\ \mathrm{eV}$) and $\mathrm{GaN}$ ($3.4\ \mathrm{eV}$) push this thermal ceiling far higher.
- **Heavy degenerate doping ($N_d \gtrsim 10^{19}\ \mathrm{cm}^{-3}$):** In heavily doped MOSFET source/drain regions and emitter contacts, $E_F$ enters the conduction or valence band, violating Boltzmann statistics (requiring Fermi-Dirac integrals $F_{1/2}$), while many-body carrier-carrier and carrier-impurity interactions induce **bandgap narrowing** $\Delta E_g$ that elevates the effective $n_i^2$.

All device models and numerical examples in this course are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, providing zero cleanroom chemical/HF-handling safety authorization, foundry tape-out sign-off, electrical/laser safety certification, or academic credentialing.
