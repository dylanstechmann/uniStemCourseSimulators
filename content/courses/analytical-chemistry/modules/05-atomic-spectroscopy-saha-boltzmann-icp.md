# Atomic Spectroscopy (AAS, ICP-OES, ICP-MS): Boltzmann Excitation, Saha Ionization, and Spectral Interference

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Ground-State vs. Excited-State Populations: The Boltzmann Distribution

Elemental atomic spectroscopy quantifies trace metals and metalloids by atomizing samples into gas-phase atoms or ions in a chemical flame ($T \approx 2200\text{–}3100\text{ K}$), graphite furnace, or inductively coupled argon plasma ($T \approx 6000\text{–}8000\text{ K}$). The fundamental distinction between **atomic absorption spectroscopy (AAS)** and **atomic emission spectroscopy (AES / ICP-OES)** follows directly from the **Boltzmann population ratio** between an excited electronic state $j$ (energy $E_j$ above the ground state, statistical weight or degeneracy $g_j$) and the ground state $0$ (degeneracy $g_0$):

$$\frac{N_j}{N_0} = \frac{g_j}{g_0}\exp\!\left(-\frac{E_j}{k_B T}\right) = \frac{g_j}{g_0}\exp\!\left(-\frac{h c}{\lambda\,k_B T}\right),$$

where $k_B = 8.61733 \times 10^{-5}\text{ eV/K}$ (or $1.38065 \times 10^{-23}\text{ J/K}$) and $h c / \lambda$ is the transition photon energy ($1239.84\text{ eV}\cdot\text{nm} / \lambda_{\text{nm}}$).

At flame temperatures ($T \approx 2500\text{ K}$, $k_B T \approx 0.2154\text{ eV}$), an optical UV-Vis transition at $\lambda = 300\text{ nm}$ ($E_j = 4.133\text{ eV}$) gives $\exp(-4.133 / 0.2154) \approx 4.66 \times 10^{-9}$: more than $99.99999\%$ of neutral atoms reside in the ground state! Consequently:
- **AAS** probes the dominant ground-state population $N_0$, making its signal relatively insensitive to modest atomizer temperature fluctuations ($\Delta T$), though requiring element-specific narrow-line sources (hollow-cathode lamps) because gas-phase atomic absorption linewidths are only $\approx 0.002\text{–}0.005\text{ nm}$.
- **ICP-OES** measures spontaneous emission proportional to $N_j$, which climbs exponentially with $T$. Small temperature drifts trigger large fractional fluctuations in emission intensity, making internal standardization ($I_{\text{analyte}}/I_{\text{IS}}$) essential when high dissolved-salt matrices perturb plasma excitation temperature.

## 2. Ionization Equilibria, Saha Fractions, and Spectral Interferences

At ICP temperatures ($6000\text{–}8000\text{ K}$), energetic electron–atom collisions ionize neutral atoms: $\text{M} \rightleftharpoons \text{M}^+ + e^-$. Under local thermodynamic equilibrium (LTE), the **Saha equation** relates the singly ionized density $n_{\text{M}^+}$ and neutral density $n_{\text{M}}$ through the plasma electron number density $n_e$, first ionization energy $E_{\text{ion}}$, and electronic partition functions $Z^+$ and $Z^0$:

$$\frac{n_{\text{M}^+} n_e}{n_{\text{M}}} = S(T) = \frac{2 Z^+}{Z^0}\left(\frac{2\pi m_e k_B T}{h^2}\right)^{3/2}\exp\!\left(-\frac{E_{\text{ion}}}{k_B T}\right), \qquad \alpha_{\text{ion}} = \frac{n_{\text{M}^+}}{n_{\text{M}} + n_{\text{M}^+}} = \frac{S(T)}{S(T) + n_e}.$$

Adding a high concentration of an **easily ionizable element (EIE)** such as $\text{Na}$ or $\text{Cs}$ increases $n_e$ and drives $\text{M}^+ + e^- \to \text{M}$ backward—boosting neutral AAS signals while suppressing $\alpha_{\text{ion}}$ and adding space-charge ion-beam defocusing in ICP-MS.

Across optical and mass spectrometers, interferences separate into three canonical classes:
- **Optical line overlap (ICP-OES):** Dense emission lines from transition metals and lanthanides require high optical resolving power $R_\lambda = \lambda / \Delta\lambda$ (echelle gratings) to isolate analyte peaks from adjacent wings.
- **Isobaric elemental overlap (ICP-MS):** Two elements share an identical nominal mass number (e.g., $^{58}\text{Fe}^+$ and $^{58}\text{Ni}^+$). Monitoring an interference-free isotope and subtracting via natural abundance ratios ($I_{\text{corr}} = I_{\text{total}} - f_{\text{int}}\,I_{\text{monitor}}$) corrects the overlap algebraically.
- **Polyatomic (molecular) interference (ICP-MS):** Plasma argon, oxygen, and matrix acids combine at analyte $m/z$ (e.g., $^{40}\text{Ar}^{16}\text{O}^+$ at $55.9568\text{ Da}$ overlapping $^{56}\text{Fe}^+$ at $55.9344\text{ Da}$, requiring $R_m = m/\Delta m \approx 2500$, or $^{40}\text{Ar}^{35}\text{Cl}^+$ overlapping monoisotopic $^{75}\text{As}^+$, requiring $R_m \approx 7770$), motivating sector-field HRMS or collision/reaction cells.

## 3. First-Principles Derivation: Thermal Sensitivity, Saha Mass Action, Doppler Broadening, and Isobaric Variance

### 3.1 Boltzmann Thermal-Sensitivity Factor: Why ICP-OES Drifts Faster Than AAS

Let total neutral atom density be $N_{\text{tot}} = N_0 + N_j \approx N_0$ (since $N_j / N_0 \ll 1$ for optical UV transitions). Taking the natural logarithm of $N_j \approx N_{\text{tot}}(g_j/g_0)\exp(-E_j / (k_B T))$ and differentiating with respect to temperature $T$ yields:

$$\ln N_j = \ln\!\left(N_{\text{tot}}\frac{g_j}{g_0}\right) - \frac{E_j}{k_B T} \implies \frac{dN_j}{N_j} = \left(\frac{E_j}{k_B T}\right)\frac{dT}{T}.$$

The dimensionless ratio $\chi_T = E_j / (k_B T)$ acts as a **thermal amplification factor** on emission intensity $I_{\text{em}} \propto N_j$. For a UV line at $300\text{ nm}$ ($E_j = 4.13\text{ eV}$) in a $6500\text{ K}$ plasma ($k_B T = 0.560\text{ eV}$), $\chi_T = 7.38$: even a modest $1.0\%$ drift in plasma temperature ($\Delta T = 65\text{ K}$) causes a $+7.4\%$ jump in ICP-OES emission!

By contrast, differentiating $N_0 = N_{\text{tot}} / \left(1 + (g_j/g_0)e^{-E_j/(k_B T)}\right)$ gives:

$$\frac{dN_0}{N_0} = -\left(\frac{N_j}{N_0 + N_j}\right)\left(\frac{E_j}{k_B T}\right)\frac{dT}{T}.$$

Because the excited fraction $N_j/(N_0 + N_j)$ is typically $10^{-8}\text{–}10^{-3}$, direct Boltzmann depopulation shifts $N_0$ by less than $0.02\%$ for the same $1\%$ temperature drift—explaining why flame AAS is thermally robust at the Boltzmann level (leaving atomization efficiency and ionization shifts as its primary thermal sensitivities).

### 3.2 Statistical-Mechanical Derivation of the Saha Equation and EIE Suppression Sensitivity

At local thermodynamic equilibrium, ionization $\text{M} \rightleftharpoons \text{M}^+ + e^-$ satisfies chemical-potential equality $\mu_{\text{M}} = \mu_{\text{M}^+} + \mu_{e^-}$. For ideal monatomic gases of number density $n_i$, internal partition function $Z_i$, and thermal de Broglie wavelength $\Lambda_i = h / \sqrt{2\pi m_i k_B T}$, the chemical potential is $\mu_i = k_B T \ln(n_i \Lambda_i^3 / Z_i) + E_{0,i}$. Because the nuclear masses of $\text{M}$ and $\text{M}^+$ cancel ($\Lambda_{\text{M}^+} \approx \Lambda_{\text{M}}$) and the free electron has spin degeneracy $g_e = 2$ and ground-state energy offset $+E_{\text{ion}}$ relative to bound $\text{M}$:

$$\ln\!\left(\frac{n_{\text{M}^+}\,n_e}{n_{\text{M}}}\right) = \ln\!\left(\frac{2 Z^+}{Z^0\,\Lambda_e^3}\right) - \frac{E_{\text{ion}}}{k_B T} \implies S(T) = \frac{2 Z^+}{Z^0}\left(\frac{2\pi m_e k_B T}{h^2}\right)^{3/2}\exp\!\left(-\frac{E_{\text{ion}}}{k_B T}\right).$$

Differentiating $\alpha_{\text{ion}} = S(T)/(S(T) + n_e)$ with respect to electron density $n_e$ quantifies the exact fractional suppression caused by an EIE surge $\Delta n_e$:

$$\frac{\partial \alpha_{\text{ion}} / \alpha_{\text{ion}}}{\partial n_e / n_e} = -\frac{n_e}{S(T) + n_e} = -(1 - \alpha_{\text{ion}}).$$

Notice the clear physical consequence: elements with low ionization energy ($E_{\text{ion}} < 7\text{ eV}$, so $S(T) \gg n_e$ and $\alpha_{\text{ion}} \approx 0.99$) resist Saha electron-density shifts in ICP-MS, whereas partially ionized elements with high $E_{\text{ion}}$ ($9\text{–}11\text{ eV}$, such as $\text{As}, \text{Se}, \text{Zn}$, where $1 - \alpha_{\text{ion}}$ is substantial) suffer pronounced fractional ion-fraction suppression when matrix EIEs elevate $n_e$.

### 3.3 Doppler Atomic Linewidth and Isobaric-Correction Uncertainty Inflation

In a hot gas at temperature $T$, atoms of mass $M_{\text{atom}}$ move along the optical viewing axis with a 1D Maxwell–Boltzmann velocity distribution $P(v_x) \propto \exp\!\left(-\frac{M_{\text{atom}} v_x^2}{2 k_B T}\right)$. Relativistic first-order Doppler shift $\Delta\lambda / \lambda_0 = v_x / c$ transforms this Gaussian velocity spread into a Gaussian absorption/emission line profile $I(\Delta\lambda) \propto \exp\!\left(-\frac{M_{\text{atom}} c^2 (\Delta\lambda)^2}{2 k_B T \lambda_0^2}\right)$. Setting the exponent equal to $-\ln 2$ at half-maximum ($\Delta\lambda = \pm \Delta\lambda_D / 2$) yields the **Doppler FWHM**:

$$\Delta\lambda_D = \frac{\lambda_0}{c}\sqrt{\frac{8 k_B T \ln 2}{M_{\text{atom}}}}.$$

At typical flame/ICP temperatures, $\Delta\lambda_D$ is only $0.001\text{–}0.005\text{ nm}$ (combined with Lorentzian collisional/pressure broadening into a Voigt profile). Because a standard grating monochromator passes $\Delta\lambda_{\text{slit}} \approx 0.2\text{–}1.0\text{ nm}$—more than $100\times$ wider than the atomic line—using a broadband continuum lamp in AAS causes severe polychromatic stray-light collapse, which is why element-matched hollow-cathode lamps (emitting narrower lines than the hot flame absorbs!) are required for Beer–Lambert linearity.

Similarly, in ICP-MS isobaric mathematical subtraction $I_{\text{corr}} = I_{\text{total}} - f_{\text{int}}\,I_{\text{monitor}}$, applying first-order GUM variance propagation (with independent counting noises and abundance-ratio uncertainty $\sigma_f$) yields:

$$\sigma_{I_{\text{corr}}}^2 = \sigma_{I_{\text{total}}}^2 + f_{\text{int}}^2\,\sigma_{I_{\text{monitor}}}^2 + I_{\text{monitor}}^2\,\sigma_f^2.$$

Whenever the interfering signal $f_{\text{int}} I_{\text{monitor}}$ greatly exceeds true analyte signal $I_{\text{corr}}$, subtracting two large noisy numbers inflates relative uncertainty $\sigma_{I_{\text{corr}}}/I_{\text{corr}}$ drastically and amplifies tiny mass-bias errors $\sigma_f$ in the assumed natural isotopic ratio!

## 4. Quantitative Scaling and Regime Comparison

| Atomic Platform | Operating Temp. | Probed State | Thermal Drift ($\Delta T/T = 1\%$) | EIE Matrix Effect | Interference Control & Typical LDR |
| --- | --- | --- | --- | --- | --- |
| Flame AAS | $2200\text{–}3100\text{ K}$ | Ground neutral $N_0$ | Minimal Boltzmann ($< 0.02\%$) | Boosts neutral $N_0$ (ionization buffer used) | Zeeman / $\text{D}_2$ background; LDR $\sim 10^2\text{–}10^3$ |
| Graphite Furnace AAS | $2000\text{–}3000\text{ K}$ | Ground neutral $N_0$ | Controlled ramp; matrix charring | Lower ionization; chemical modifiers | Zeeman background; sub-ppb trace LOD |
| ICP-OES | $6000\text{–}8000\text{ K}$ | Excited neutral/ion $N_j, N_j^+$ | Strong: $\frac{\Delta I}{I} \approx \frac{E_j}{k_B T}\frac{\Delta T}{T}$ ($6\text{–}10\%$) | Shifts $T_{\text{exc}}$ and $n_e$ | High-$R_\lambda$ echelle optics + IS; LDR $\sim 10^5\text{–}10^6$ |
| Quadrupole ICP-MS | $6000\text{–}8000\text{ K}$ | Ground ions $\text{M}^+$ | Moderate via Saha $\alpha_{\text{ion}}(T)$ | Suppresses $\alpha_{\text{ion}}$ & space-charge defocusing | Collision/reaction cell (KED); LDR $\sim 10^8\text{–}10^9$ |
| Sector-Field HR-ICP-MS | $6000\text{–}8000\text{ K}$ | Ground ions $\text{M}^+$ | Same plasma; high $R_m$ up to $10^4$ | Same ion-optics space-charge bias | Direct mass resolution of polyatomics ($R_m \ge 3000$) |

## 5. Worked Example: Boltzmann Ratio, Thermal Sensitivity, Saha Ionization, and Doppler Linewidth

1. **Boltzmann excited-state fraction and thermal sensitivity:** Consider a synthetic atomic resonance line at $\lambda = 310.0\text{ nm}$ ($E_j = 1239.84 / 310.0 = 3.9995\text{ eV}$) with degeneracy ratio $g_j / g_0 = 3.0$. At flame temperature $T = 2500\text{ K}$ ($k_B T = 0.21543\text{ eV}$):
   $$\frac{N_j}{N_0} = 3.0 \exp\!\left(-\frac{3.9995}{0.21543}\right) = 3.0 \exp(-18.565) = 2.60 \times 10^{-8}.$$
   Raising plasma temperature to $T = 6500\text{ K}$ ($k_B T = 0.56013\text{ eV}$) increases $N_j / N_0$ to $3.0 \exp(-7.1403) = 2.38 \times 10^{-3}$—a factor of $9.15 \times 10^{4}$ increase in excited-state occupancy! At $6500\text{ K}$, the dimensionless thermal sensitivity factor is $\chi_T = 3.9995 / 0.56013 = 7.14$, so a $+1.00\%$ temperature fluctuation shifts emission intensity by $+7.14\%$.
2. **Saha ionization fraction:** If a synthetic element has $S(T) = 4.50 \times 10^{15}\text{ cm}^{-3}$ in a plasma with electron density $n_e = 1.50 \times 10^{15}\text{ cm}^{-3}$, its ionized fraction is:
   $$\alpha_{\text{ion}} = \frac{4.50 \times 10^{15}}{4.50 \times 10^{15} + 1.50 \times 10^{15}} = 0.750\ (75.0\%).$$
3. **Isobaric mathematical correction:** Suppose synthetic analyte isotope $A_1$ (nominal mass $M_1$) suffers overlap from interferent element $B$ whose isotope at $M_1$ has abundance ratio $B_{M_1} / B_{M_2} = 0.120$ relative to a clean monitor isotope $B_{M_2}$. If raw signals are $I(M_1) = 48{,}500\text{ cps}$ and $I(M_2) = 25{,}000\text{ cps}$, the corrected analyte signal is $48{,}500 - 0.120(25{,}000) = 45{,}500\text{ cps}$.
4. **Doppler linewidth check:** For an iron atom ($M_{\text{atom}} = 9.273 \times 10^{-26}\text{ kg}$) emitting at $\lambda_0 = 310.0\text{ nm}$ in a $6500\text{ K}$ plasma, $\Delta\lambda_D = \frac{310.0\text{ nm}}{2.998 \times 10^8\text{ m/s}}\sqrt{\frac{8(1.38065 \times 10^{-23})(6500)\ln 2}{9.273 \times 10^{-26}}} = 0.00240\text{ nm}$, confirming why broadband continuum slits cannot isolate atomic absorption lines cleanly.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Departure from local thermodynamic equilibrium (non-LTE):** Real argon ICP discharges exhibit distinct spatial temperatures ($T_{\text{gas}} < T_{\text{exc}} < T_{\text{ion}} \lesssim T_e$) that vary radially and axially with viewing height and nebulizer carrier-gas velocity, so single-$T$ Boltzmann/Saha predictions represent effective local averages.
2. **Self-absorption and self-reversal:** At high analyte concentrations in axial-view ICP-OES or over-driven hollow-cathode lamps, cooler ground-state atoms on the outer fringe re-absorb the center of the emitted resonance line, causing downward calibration rollover and line-center dip (self-reversal).
3. **ICP-MS space-charge mass bias:** Behind the skimmer cone, mutual electrostatic repulsion of the positive ion beam preferentially deflects light ions out of the axis when heavy matrix ions ($\text{U}^+, \text{Pb}^+, \text{Ba}^+$) dominate total beam current, producing mass-dependent sensitivity suppression that requires mass-matched internal standards ($\text{Sc}, \text{Ge}, \text{In}, \text{Bi}$).
4. **Oxide ($\text{MO}^+$), doubly charged ($\text{M}^{2+}$), and aerosol-viscosity biases:** Refractory oxides (e.g., $\text{CeO}^+$) and doubly charged ions ($\text{Ba}^{2+}$ at $m/z = 68.5\text{–}69$) create non-obvious spectral overlaps, while high acid or salt viscosity lowers nebulizer droplet transport efficiency uniformly across all elements.

### 6.2 Scope Boundaries

All plasma populations, ionization fractions, linewidths, and overlap subtractions above represent idealized synthetic LTE teaching models. This reading provides no plasma torch RF power settings, nebulizer gas-flow recipes, acid-digestion procedures, or regulatory trace-metal compliance protocols.
