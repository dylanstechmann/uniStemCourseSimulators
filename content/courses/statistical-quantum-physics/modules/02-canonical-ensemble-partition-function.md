# Canonical Ensemble, Boltzmann Factor, Partition Function, and Schottky Anomaly

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. From Microcanonical Isolation to Thermal Reservoirs

Although the microcanonical ensemble establishes the foundational bridge between quantum state counting and entropy, real physical subsystems rarely remain strictly isolated at fixed energy $U$. Instead, a subsystem $S$ of fixed volume $V$ and particle number $N$ typically exchanges heat with a much larger thermal reservoir $R$ at fixed temperature $T$. Because the combined system $S \cup R$ is isolated at total energy $E_{\text{tot}} = E_s + E_R$, every single microstate $s$ of the subsystem fixes the reservoir energy to $E_R = E_{\text{tot}} - E_s$.

Under the fundamental postulate applied to the isolated composite $S \cup R$, the probability $P_s$ of finding subsystem $S$ in a single specific microstate $s$ of energy $E_s$ is strictly proportional to the number of reservoir microstates $\Omega_R(E_{\text{tot}} - E_s)$ compatible with that subsystem state. Expanding $\ln \Omega_R$ rather than $\Omega_R$ itself—because $\Omega_R$ varies exponentially with energy whereas $\ln\Omega_R = S_R / k_B$ varies smoothly—leads directly to the **canonical (Gibbs–Boltzmann) distribution**, whose normalization constant $Z(T, V, N)$ acts as the central generating function of equilibrium statistical mechanics.

## 2. First-Principles Derivation: Boltzmann Factor, Partition Generating Identities, Free Energy, and Schottky Peak

### 2.1 Reservoir Taylor Expansion and the Canonical Boltzmann Weight

Because the reservoir is macroscopically larger than the subsystem ($E_s \ll E_{\text{tot}}$), expand the reservoir entropy $S_R(E_{\text{tot}} - E_s) = k_B \ln \Omega_R(E_{\text{tot}} - E_s)$ in a Taylor series around $E_R = E_{\text{tot}}$:

$$\ln \Omega_R(E_{\text{tot}} - E_s) = \ln \Omega_R(E_{\text{tot}}) - \left.\frac{\partial \ln \Omega_R}{\partial E_R}\right|_{E_{\text{tot}}} E_s + \frac{1}{2}\left.\frac{\partial^2 \ln \Omega_R}{\partial E_R^2}\right|_{E_{\text{tot}}} E_s^2 - \cdots$$

From Module 1, the first derivative defines the reservoir inverse temperature $\beta \equiv (k_B T)^{-1} = \partial \ln \Omega_R / \partial E_R$. The second derivative evaluates to:

$$\frac{\partial^2 \ln \Omega_R}{\partial E_R^2} = \frac{\partial}{\partial E_R}\left(\frac{1}{k_B T_R}\right) = -\frac{1}{k_B T_R^2}\left(\frac{\partial T_R}{\partial E_R}\right)_{V,N} = -\frac{1}{k_B T_R^2 C_{V,R}}.$$

Because the reservoir heat capacity $C_{V,R}$ scales with reservoir size $N_R \to \infty$ while $E_s$ stays $\mathcal{O}(N_S)$, the quadratic correction $\frac{E_s^2}{2 k_B T^2 C_{V,R}} \sim \mathcal{O}(N_S / N_R) \to 0$ vanishes identically in the reservoir limit. Exponentiating the exact first-order expansion and normalizing across all microstates $s$ yields the **Boltzmann probability** and **canonical partition function** $Z$:

$$P_s = \frac{e^{-\beta E_s}}{Z}, \qquad Z(T, V, N) \equiv \sum_{\text{microstates } s} e^{-\beta E_s} = \sum_{\text{energy levels } i} g_i e^{-\beta E_i},$$

where $g_i$ counts the exact quantum degeneracy of energy level $E_i$.

### 2.2 Cumulant Generating Identities: Mean Energy and Fluctuation–Heat-Capacity Theorem

The logarithm $\ln Z(\beta)$ is the **cumulant generating function** of energy in the canonical ensemble. Differentiating $\ln Z = \ln \sum_s e^{-\beta E_s}$ once with respect to $\beta$ at fixed $(V, N)$ yields the exact expectation value of internal energy $U = \langle E \rangle$:

$$-\left(\frac{\partial \ln Z}{\partial \beta}\right)_{V,N} = -\frac{1}{Z}\sum_s (-E_s)e^{-\beta E_s} = \sum_s E_s P_s = \langle E \rangle = U.$$

Using the chain rule $\frac{\partial}{\partial \beta} = -k_B T^2 \frac{\partial}{\partial T}$, this equivalently reads $U = k_B T^2 (\partial \ln Z / \partial T)_{V,N}$. Differentiating a second time with respect to $\beta$ produces the exact **energy variance**:

$$\left(\frac{\partial^2 \ln Z}{\partial \beta^2}\right)_{V,N} = -\frac{\partial}{\partial \beta}\left(\frac{\sum_s E_s e^{-\beta E_s}}{Z}\right) = \frac{\sum_s E_s^2 e^{-\beta E_s}}{Z} - \left(\frac{\sum_s E_s e^{-\beta E_s}}{Z}\right)^2 = \langle E^2 \rangle - \langle E \rangle^2 = \sigma_E^2.$$

On the other hand, since $-\partial \ln Z / \partial \beta = U$, the same second derivative equals $-\left(\frac{\partial U}{\partial \beta}\right)_{V,N} = k_B T^2 \left(\frac{\partial U}{\partial T}\right)_{V,N} = k_B T^2 C_V$. Equating the two expressions proves the **canonical fluctuation–dissipation (heat-capacity) theorem**:

$$\sigma_E^2 = \langle E^2 \rangle - \langle E \rangle^2 = k_B T^2 C_V.$$

Two fundamental physical consequences follow immediately: (i) because $\sigma_E^2 \ge 0$, every canonical equilibrium system satisfies thermodynamic stability $C_V \ge 0$; and (ii) for $N$ independent or short-range coupled degrees of freedom where $U \propto N$ and $C_V \propto N$, the **relative RMS energy fluctuation** collapses as:

$$\frac{\sigma_E}{U} = \frac{\sqrt{k_B T^2 C_V}}{U} \propto \frac{1}{\sqrt{N}}.$$

Thus canonical energy fluctuations become macroscopically negligible ($10^{-12}$ for a mole), proving thermodynamic equivalence between canonical and microcanonical predictions away from phase transitions.

### 2.3 Bridge to Helmholtz Free Energy and Gibbs Entropy

To connect $Z$ directly to thermodynamic potentials, compute the **Gibbs–Shannon canonical entropy** $S \equiv -k_B \sum_s P_s \ln P_s$ by substituting $\ln P_s = -\beta E_s - \ln Z$:

$$S = -k_B \sum_s P_s (-\beta E_s - \ln Z) = k_B \beta \sum_s P_s E_s + k_B \ln Z \sum_s P_s = \frac{U}{T} + k_B \ln Z.$$

Rearranging immediately identifies the **Helmholtz free energy** $F \equiv U - TS$:

$$F(T, V, N) = U - T S = -k_B T \ln Z(T, V, N).$$

Verifying the thermodynamic differential $dF = -S\,dT - P\,dV + \mu\,dN$ confirms complete consistency:

$$-\left(\frac{\partial F}{\partial T}\right)_{V,N} = k_B \ln Z + k_B T \left(\frac{\partial \ln Z}{\partial T}\right)_{V,N} = k_B \ln Z + \frac{U}{T} = S, \qquad P = -\left(\frac{\partial F}{\partial V}\right)_{T,N} = k_B T \left(\frac{\partial \ln Z}{\partial V}\right)_{T,N}.$$

Moreover, if $N$ distinguishable non-interacting subsystems have identical single-site partition function $z_1$, then $E_s = \sum_{j=1}^N \varepsilon_{s_j}$ factorizes the total sum into $Z_N = z_1^N$, automatically making $F = -N k_B T \ln z_1$, $U$, $S$, and $C_V$ strictly extensive.

### 2.4 Exact Two-Level Schottky Heat-Capacity Peak

Consider $N$ distinguishable, non-interacting two-level centers (such as localized spin doublets or crystal-field defect levels) with ground state $E_0 = 0$ ($g_0 = 1$) and excited state $E_1 = \varepsilon > 0$ ($g_1 = g$). Defining characteristic gap temperature $\theta \equiv \varepsilon / k_B$ and dimensionless inverse temperature $x \equiv \beta\varepsilon = \theta / T$:

$$z_1 = 1 + g e^{-x}, \qquad Z_N = \left(1 + g e^{-x}\right)^N.$$

Applying the generating identities directly:

$$U = -N\frac{\partial \ln z_1}{\partial \beta} = N\varepsilon \frac{g e^{-x}}{1 + g e^{-x}}, \qquad \sigma_E^2 = N\varepsilon^2 \frac{g e^{-x}}{\left(1 + g e^{-x}\right)^2},$$

$$C_V(T) = \frac{\sigma_E^2}{k_B T^2} = N k_B x^2 \frac{g e^{-x}}{\left(1 + g e^{-x}\right)^2}.$$

Setting $\frac{d}{dx}\!\left(\frac{x^2 g e^{-x}}{(1 + g e^{-x})^2}\right) = 0$ locates the **Schottky anomaly peak** through the transcendental equation:

$$e^{x^*} = g\,\frac{x^* + 2}{x^* - 2}.$$

For non-degenerate levels ($g = 1$), this simplifies to $\tanh(x^*/2) = 2/x^*$, whose unique positive root is $x^* \approx 2.39936$ ($k_B T_{\text{peak}} \approx 0.4168\,\varepsilon$), where $C_{V,\max} \approx 0.4392\,N k_B$. At $T \ll \theta$, $C_V$ vanishes exponentially as $g x^2 e^{-x}$ due to gap freeze-out; at $T \gg \theta$, both states saturate toward infinite-temperature populations $1/(1+g)$ and $g/(1+g)$, so $U \to \frac{g}{1+g} N\varepsilon$ and $C_V \approx \frac{g}{(1+g)^2} N k_B (\theta/T)^2 \to 0$. Notice also that for $g = 1$ with excitation probability $p = e^{-x}/(1 + e^{-x})$, the relative energy fluctuation takes the compact closed form:

$$\frac{\sigma_E}{U} = \frac{\sqrt{N \varepsilon^2 p(1 - p)}}{N \varepsilon p} = \frac{1}{\sqrt{N}}\sqrt{\frac{1 - p}{p}} = \frac{e^{\beta\varepsilon / 2}}{\sqrt{N}}.$$

## 3. Quantitative Scaling & Regime Comparison Table

| Regime / System | Partition Function $Z$ | Energy & Heat Capacity Scaling | Relative Fluctuation $\sigma_E / U$ | Physical Signature / Limit |
| --- | --- | --- | --- | --- |
| General canonical system | $Z = \sum_i g_i e^{-\beta E_i}$ | $U = -\partial_\beta \ln Z$, $C_V = \sigma_E^2/(k_B T^2)$ | $\frac{\sqrt{k_B T^2 C_V}}{U} \sim N^{-1/2}$ | Guarantees $C_V \ge 0$; ensemble equivalence as $N \to \infty$ |
| Low-$T$ gapped two-level ($T \ll \theta$) | $z_1 \approx 1 + g e^{-\theta/T}$ | $C_V \approx g N k_B (\theta/T)^2 e^{-\theta/T}$ | $\frac{e^{\theta/(2T)}}{\sqrt{N g}}$ (diverges as $U \to 0$) | Exponential freeze-out; rare thermal excitations |
| Schottky peak ($g = 1$, $T \approx 0.417\theta$) | $z_1 \approx 1.091$ | $C_{V,\max} \approx 0.439\,N k_B$ at $x^* = 2.399$ | $3.32\,N^{-1/2}$ | Maximum variance in level occupancy ($p \approx 0.083$) |
| High-$T$ bounded spectrum ($T \gg \theta$) | $z_1 \approx (1 + g) - g\theta/T$ | $U \to \frac{g}{1+g} N\varepsilon$, $C_V \propto (\theta/T)^2$ | $\frac{1}{\sqrt{N g}}$ (finite plateau) | Saturation ceiling; differs from unbounded $C_V \to \text{const}$ |
| Harmonic oscillator ladder ($T \gg \Theta_E$) | $z_1 = \frac{e^{-\beta\hbar\omega/2}}{1 - e^{-\beta\hbar\omega}}$ | $U \to N k_B T$, $C_V \to N k_B$ | $N^{-1/2}$ | Unbounded spectrum avoids high-$T$ heat-capacity decay |

## 4. Worked Example: Three-Level Defect Center and Finite-Cluster Energy Fluctuations

Consider $N = 1.00\text{ mol}$ ($N = N_A$) of distinguishable, non-interacting synthetic impurity centers with non-degenerate ground state $E_0 = 0$ ($g_0 = 1$), doubly degenerate first excited state $E_1 / k_B = 100\text{ K}$ ($g_1 = 2$), and non-degenerate upper state $E_2 / k_B = 200\text{ K}$ ($g_2 = 1$), held at $T = 100\text{ K}$:

1. **Dimensionless exponents and single-site partition function:**
   With $\beta E_1 = 1.00$ and $\beta E_2 = 2.00$:
   $$z_1 = 1 + 2 e^{-1} + e^{-2} = 1 + 2(0.367879) + 0.135335 = 1.871094.$$
   Notice that $z_1 = (1 + e^{-1})^2$ factorizes identically because a three-level system with degeneracies $(1, 2, 1)$ at equally spaced energies $(0, \varepsilon, 2\varepsilon)$ is algebraically equivalent to two independent $g = 1$ two-level centers per site!
2. **Level occupancy probabilities:**
   $$P_0 = \frac{1}{1.871094} = 0.53445, \qquad P_{\text{level }1} = \frac{2e^{-1}}{1.871094} = 0.39322, \qquad P_2 = \frac{e^{-2}}{1.871094} = 0.07233.$$
3. **Molar Helmholtz free energy, internal energy, and entropy:**
   $$F = -R T \ln z_1 = -(8.31446)(100)\ln(1.871094) = -520.92\text{ J/mol},$$
   $$U = R(100)\frac{2(1)e^{-1} + 1(2)e^{-2}}{1.871094} = 831.446 \times \frac{0.735759 + 0.270671}{1.871094} = 447.22\text{ J/mol},$$
   $$S = \frac{U - F}{T} = \frac{447.22 - (-520.92)}{100} = 9.6814\text{ J/(mol}\cdot\text{K)}.$$
4. **Canonical fluctuation–heat-capacity check on a finite $N = 400$ two-level cluster:**
   For $N = 400$ distinguishable non-degenerate ($g = 1$) centers with $\theta = 200\text{ K}$ at $T = 100\text{ K}$ ($x = \beta\varepsilon = 2.00$), $p = e^{-2}/(1 + e^{-2}) = 0.11920$ and the relative RMS energy fluctuation is:
   $$\frac{\sigma_E}{\langle E \rangle} = \frac{e^{x/2}}{\sqrt{N}} = \frac{e^{1.00}}{20} = 0.13591 \quad (13.6\%).$$
   For a $400$-site nanoscale cluster, energy fluctuates by $13.6\%$ around its mean, illustrating why canonical and microcanonical descriptions diverge measurably in mesoscopic systems before converging at macroscopic $N$.

## 5. Model Breakdown & Experimental Confounders

1. **Breakdown of distinguishability ($Z_N \neq z_1^N$):** Localized lattice impurities or crystal-field ions sit at addressable spatial coordinates, justifying $Z_N = z_1^N$. For delocalized gas atoms or conduction electrons, omitting the $1/N!$ indistinguishability factor or full quantum exchange symmetrization produces the non-extensive Gibbs paradox (resolved in Module 4).
2. **Strong system-reservoir coupling and finite bath effects:** If the interaction Hamiltonian $H_{\text{int}}$ between a nanostructure and its substrate is comparable to $E_s$, the bare subsystem Boltzmann weight fails and must be replaced by a reduced density matrix tracing out entangled bath modes (**Hamiltonian of mean force**).
3. **Schottky-anomaly confounders in real cryogenic calorimetry:** In real paramagnetic salts or dilute alloys, crystal-field level broadening from local lattice strain smears and lowers the ideal two-level Schottky peak, while nuclear quadrupole splittings at millikelvin temperatures or dipolar spin-spin interactions introduce low-$T$ magnetic ordering peaks that mimic or overlap two-level Schottky bumps.
4. **Non-equilibrium glassy arrest:** Systems cooled rapidly through a kinetic barrier (such as spin glasses or two-level tunneling defects in amorphous oxides) can drop out of thermal equilibrium with the reservoir so measured heat capacity depends on cooling rate and measurement timescale rather than equilibrium $Z$.

*Scope boundary:* All level degeneracies, defect densities, and characteristic temperatures above are synthetic theoretical teaching models with no experimental cryostat calorimetry, materials qualification, or clinical imaging claims.
