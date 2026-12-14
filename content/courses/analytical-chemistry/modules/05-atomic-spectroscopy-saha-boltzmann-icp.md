# Atomic Spectroscopy (AAS, ICP-OES, ICP-MS): Boltzmann Excitation, Saha Ionization, and Spectral Interference

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Ground-State vs. Excited-State Populations: The Boltzmann Distribution

Elemental atomic spectroscopy quantifies trace metals and metalloids by atomizing samples into gas-phase atoms or ions in a flame ($T \approx 2200\text{–}3100\text{ K}$), graphite furnace, or inductively coupled argon plasma ($T \approx 6000\text{–}8000\text{ K}$). The fundamental distinction between **atomic absorption spectroscopy (AAS)** and **atomic emission spectroscopy (AES / ICP-OES)** follows directly from the **Boltzmann population ratio** between an excited state $j$ (energy $E_j$ above the ground state, statistical weight or degeneracy $g_j$) and the ground state $0$ (degeneracy $g_0$):

$$\frac{N_j}{N_0} = \frac{g_j}{g_0}\exp\!\left(-\frac{E_j}{k_B T}\right) = \frac{g_j}{g_0}\exp\!\left(-\frac{h c}{\lambda\,k_B T}\right),$$

where $k_B = 8.61733 \times 10^{-5}\text{ eV/K}$ (or $1.38065 \times 10^{-23}\text{ J/K}$) and $h c / \lambda$ is the transition photon energy ($1239.84\text{ eV}\cdot\text{nm} / \lambda_{\text{nm}}$).

At flame temperatures ($T \approx 2500\text{ K}$, $k_B T \approx 0.215\text{ eV}$), an optical UV-Vis transition at $\lambda = 300\text{ nm}$ ($E_j = 4.13\text{ eV}$) gives $\exp(-4.13 / 0.215) \approx 4.6 \times 10^{-9}$: more than $99.99999\%$ of atoms reside in the ground state! Consequently:
- **AAS** probes the dominant ground-state population $N_0$, making its signal relatively insensitive to small plasma/flame temperature fluctuations ($\Delta T$), though requiring element-specific narrow-line sources (hollow-cathode lamps) because atomic absorption linewidths are only $\approx 0.002\text{–}0.005\text{ nm}$ (Doppler plus collisional broadening).
- **ICP-OES** measures spontaneous emission proportional to $N_j$, which grows exponentially with $T$. Small temperature drifts cause large relative fluctuations in emission intensity, making internal standardization ($I_{\text{analyte}}/I_{\text{IS}}$) essential when matrix salt loading shifts plasma excitation temperature.

## 2. Ionization Equilibria and the Saha Equation

At ICP temperatures ($6000\text{–}8000\text{ K}$), thermal collisions also ionize neutral atoms: $\text{M} \rightleftharpoons \text{M}^+ + e^-$. Under local thermodynamic equilibrium (LTE), the **Saha equation** relates the singly ionized density $n_{\text{M}^+}$ and neutral density $n_{\text{M}}$ through the electron number density $n_e$, first ionization energy $E_{\text{ion}}$, and electronic partition functions $Z^+$ and $Z^0$:

$$\frac{n_{\text{M}^+} n_e}{n_{\text{M}}} = \frac{2 Z^+}{Z^0}\left(\frac{2\pi m_e k_B T}{h^2}\right)^{3/2}\exp\!\left(-\frac{E_{\text{ion}}}{k_B T}\right).$$

Defining the Saha constant $S(T) = \frac{n_{\text{M}^+} n_e}{n_{\text{M}}}$, the ionized fraction $\alpha_{\text{ion}} = \frac{n_{\text{M}^+}}{n_{\text{M}} + n_{\text{M}^+}}$ equals:

$$\alpha_{\text{ion}} = \frac{S(T)}{S(T) + n_e}.$$

This equation explains **easily ionizable element (EIE) matrix effects** in both flame AAS and ICP-MS: adding a high concentration of an alkali metal (low $E_{\text{ion}}$, such as $\text{Na}$ or $\text{Cs}$) raises $n_e$ in the gas phase, pushing the equilibrium $\text{M}^+ + e^- \to \text{M}$ backward. In AAS (which detects neutral $N_0$), adding an ionization suppressant boosts neutral signal; in ICP-MS (which counts $\text{M}^+$ ions), excess EIE increases space-charge repulsion in the ion optics and suppresses $\alpha_{\text{ion}}$ for high-$E_{\text{ion}}$ analytes.

## 3. Spectral Resolution, Isobaric Interferences, and ICP-MS Mass Bias

In **ICP-OES**, dense emission spectra from transition metals and lanthanides require high optical resolving power $R_\lambda = \lambda / \Delta \lambda$ to separate adjacent analyte and interferent lines. In **ICP-MS**, quadrupole mass filters achieve unit mass resolution ($\Delta m \approx 0.7\text{–}1\text{ Da}$), leaving them vulnerable to two distinct interferences at the same nominal integer $m/z$:
- **Isobaric elemental overlap:** Two different elements share the same nominal mass number (e.g., $^{58}\text{Fe}^+$ and $^{58}\text{Ni}^+$). Monitoring an alternative non-interfered isotope and applying natural isotopic abundance ratios ($I_{\text{corr}} = I_{\text{total}} - f_{\text{int}}\,I_{\text{monitor}}$) corrects the overlap mathematically.
- **Polyatomic (molecular) interference:** Plasma gas, water, and acid anions combine into polyatomic ions at analyte $m/z$ (e.g., $^{40}\text{Ar}^{16}\text{O}^+$ at $m/z = 56$ overlapping $^{56}\text{Fe}^+$, or $^{40}\text{Ar}^{35}\text{Cl}^+$ at $m/z = 75$ overlapping monoisotopic $^{75}\text{As}^+$). Separating $^{56}\text{Fe}^+$ ($55.9349\text{ Da}$) from $^{40}\text{Ar}^{16}\text{O}^+$ ($55.9573\text{ Da}$) requires mass resolving power $R_m = m / \Delta m = 55.95 / 0.0224 \approx 2500$, exceeding standard quadrupoles and motivating sector-field instruments or collision/reaction cells.

## 4. Worked Example: Boltzmann Ratio, Saha Ionization, and Isobaric Subtraction

1. **Boltzmann excited-state fraction:** Consider a synthetic atomic resonance line at $\lambda = 310.0\text{ nm}$ ($E_j = 1239.84 / 310.0 = 3.9995\text{ eV}$) with degeneracy ratio $g_j / g_0 = 3.0$. At flame temperature $T = 2500\text{ K}$ ($k_B T = 0.21543\text{ eV}$):
   $$\frac{N_j}{N_0} = 3.0 \exp\!\left(-\frac{3.9995}{0.21543}\right) = 3.0 \exp(-18.565) = 2.59 \times 10^{-8}.$$
   Raising plasma temperature to $T = 6500\text{ K}$ ($k_B T = 0.56013\text{ eV}$) increases $N_j / N_0$ to $3.0 \exp(-7.1403) = 2.38 \times 10^{-3}$—a factor of $9.2 \times 10^{4}$ increase in excited-state occupancy!
2. **Saha ionization fraction:** If a synthetic element has $S(T) = 4.50 \times 10^{15}\text{ cm}^{-3}$ in a plasma with electron density $n_e = 1.50 \times 10^{15}\text{ cm}^{-3}$, its ionized fraction is:
   $$\alpha_{\text{ion}} = \frac{4.50 \times 10^{15}}{4.50 \times 10^{15} + 1.50 \times 10^{15}} = 0.750\ (75.0\%).$$
3. **Isobaric mathematical correction:** Suppose synthetic analyte isotope $A_1$ (nominal mass $M_1$) suffers overlap from interferent element $B$ whose isotope at $M_1$ has abundance ratio $B_{M_1} / B_{M_2} = 0.120$ relative to a clean monitor isotope $B_{M_2}$. If raw signals are $I(M_1) = 48{,}500\text{ cps}$ and $I(M_2) = 25{,}000\text{ cps}$, the corrected analyte signal is $48{,}500 - 0.120(25{,}000) = 45{,}500\text{ cps}$.

## 5. Model Boundaries and Non-Operational Scope

Local thermodynamic equilibrium (LTE) is an idealization; plasmas exhibit spatial gradients in excitation temperature and kinetic vs. ionization temperatures. This reading provides no plasma torch gas flow settings, acid-digestion recipes, or regulatory trace-metal compliance procedures.
