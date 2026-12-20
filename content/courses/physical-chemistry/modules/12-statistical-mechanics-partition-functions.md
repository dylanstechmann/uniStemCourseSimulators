# Statistical Mechanics: Boltzmann Distribution and Molecular Partition Functions

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. The Canonical Ensemble and Thermodynamic Bridges

Statistical mechanics derives macroscopic thermodynamic potentials ($U, S, A, P, \mu, K_{\text{eq}}$) directly from microscopic quantum energy eigenstates $\{E_j(N, V)\}$. Maximizing ensemble microstate multiplicity at fixed $(N, V, T)$ via Lagrange multipliers produces the **canonical Boltzmann distribution** and **canonical partition function** $Q(N, V, T)$:

$$P_j = \frac{e^{-E_j / (k_B T)}}{Q}, \qquad Q(N, V, T) = \sum_{\text{states } j} e^{-E_j / (k_B T)}.$$

All equilibrium thermodynamic functions follow as logarithmic derivatives of $Q$:

$$A = -k_B T \ln Q, \qquad U = k_B T^2\left(\frac{\partial \ln Q}{\partial T}\right)_{N,V}, \qquad S = k_B \ln Q + \frac{U}{T}, \qquad P = k_B T\left(\frac{\partial \ln Q}{\partial V}\right)_{N,T}.$$

For $N$ **indistinguishable**, non-interacting molecules in a dilute ideal gas (where the number of thermally accessible single-particle quantum states vastly exceeds $N$), correcting overcounting of identical particle permutations yields $Q(N, V, T) = q(V, T)^N / N!$, where $q(V, T) = \sum_i g_i e^{-\varepsilon_i/(k_B T)}$ is the single-molecule partition function.

## 2. Separating Molecular Degrees of Freedom

When translational, rotational, vibrational, and electronic energies separate additively ($\varepsilon = \varepsilon_{\text{trans}} + \varepsilon_{\text{rot}} + \varepsilon_{\text{vib}} + \varepsilon_{\text{elec}}$), the molecular sum factors cleanly into four mode-specific partition functions:

$$q(V, T) = q_{\text{trans}}(V, T)\,q_{\text{rot}}(T)\,q_{\text{vib}}(T)\,q_{\text{elec}}(T).$$

Each mode is governed by its characteristic quantum temperature ($\Theta_{\text{rot}} = h c B / k_B$, $\Theta_{\text{vib}} = h c \tilde{\nu} / k_B$): modes with $T \gg \Theta$ behave classically and contribute their full equipartition heat capacity, whereas modes with $T \ll \Theta$ freeze into their quantum ground states.

## 3. First-Principles Derivation: Canonical Factorization, Sackur–Tetrode Entropy, Statistical $K(T)$, and Vibrational Equipartition Breakdown

### 3.1 Canonical Factorization and the Ideal-Gas Equation of State

For $N$ independent molecules with single-particle levels $\{\varepsilon_i\}$ and total energy $E = \sum_{a=1}^N \varepsilon_{i_a}$, summing over all states while dividing by $N!$ for indistinguishability gives:

$$Q(N, V, T) = \frac{1}{N!}\sum_{i_1,\dots,i_N} \exp\!\left(-\frac{\varepsilon_{i_1} + \cdots + \varepsilon_{i_N}}{k_B T}\right) = \frac{1}{N!}\left(\sum_i e^{-\varepsilon_i/(k_B T)}\right)^N = \frac{q(V, T)^N}{N!}.$$

Applying Stirling's approximation $\ln(N!) \approx N\ln N - N$ gives $\ln Q = N\ln(q/N) + N$. Because only $q_{\text{trans}}$ depends on container volume $V$—and scales linearly with $V$ as derived next—differentiating immediately recovers the **ideal-gas law**:

$$P = k_B T\left(\frac{\partial \ln Q}{\partial V}\right)_{N,T} = N k_B T\left(\frac{\partial \ln q_{\text{trans}}}{\partial V}\right)_T = \frac{N k_B T}{V} = \frac{n R T}{V}.$$

### 3.2 Translational Partition Function and Sackur–Tetrode Entropy

For a molecule of mass $m$ in a 3D cubic box of volume $V = L^3$, $E_{n_x,n_y,n_z} = \frac{h^2}{8 m L^2}(n_x^2 + n_y^2 + n_z^2)$. Because translational level spacing ($\sim 10^{-18}\text{ K}$ in macroscopic vessels) is vastly smaller than $k_B T$, replacing each sum by a Gaussian integral gives:

$$q_{\text{trans}} = \left[\sum_{n=1}^\infty \exp\!\left(-\frac{h^2 n^2}{8 m L^2 k_B T}\right)\right]^3 \approx \left[\int_0^\infty \exp\!\left(-\frac{h^2 n^2}{8 m L^2 k_B T}\right)dn\right]^3 = \left(\frac{2\pi m k_B T}{h^2}\right)^{3/2} V = \frac{V}{\Lambda^3},$$

where $\Lambda = h / \sqrt{2\pi m k_B T}$ is the **thermal de Broglie wavelength**. Substituting $\ln Q_{\text{trans}} = N\ln\!\left(\frac{V e}{N \Lambda^3}\right)$ into $U_{\text{trans}} = k_B T^2 (\partial \ln Q_{\text{trans}}/\partial T)_{N,V} = \frac{3}{2} N k_B T$ and $S_{\text{trans}} = k_B \ln Q_{\text{trans}} + U_{\text{trans}}/T$ proves the **Sackur–Tetrode equation** for molar translational entropy:

$$S_{\text{trans},m} = R\left[\ln\!\left(\frac{V_m}{N_A \Lambda^3}\right) + \frac{5}{2}\right] = R\left[\ln\!\left(\frac{k_B T}{P \Lambda^3}\right) + \frac{5}{2}\right].$$

Crucially, the factor $1/N!$ places $V/N$ (an intensive ratio) inside the logarithm, ensuring $S$ is strictly extensive and resolving the **Gibbs mixing paradox** (mixing two chambers of identical gas yields $\Delta S = 0$).

For rotation of a linear rotor with symmetry number $\sigma$ ($\sigma = 1$ heteronuclear, $\sigma = 2$ homonuclear, preventing double-counting of indistinguishable $180^\circ$ orientations), replacing $\sum_{J=0}^\infty (2J+1)e^{-J(J+1)\Theta_{\text{rot}}/T}$ by an integral for $T \gg \Theta_{\text{rot}}$ yields:

$$q_{\text{rot}}(T) = \frac{1}{\sigma}\int_0^\infty (2J + 1)\,e^{-J(J+1)\Theta_{\text{rot}}/T}\,dJ = \frac{T}{\sigma\,\Theta_{\text{rot}}}, \qquad U_{\text{rot},m} = R T, \qquad C_{V,\text{rot},m} = R.$$

(Nonlinear polyatomic rotors with three principal rotational temperatures $\Theta_A, \Theta_B, \Theta_C$ satisfy $q_{\text{rot}} = \frac{\sqrt{\pi}}{\sigma}\sqrt{T^3/(\Theta_A \Theta_B \Theta_C)}$ and $C_{V,\text{rot},m} = \frac{3}{2} R$.)

### 3.3 Statistical Derivation of the Equilibrium Constant $K_P(T)$

Measure every species' molecular energy from a common dissociated-atom zero so that $q_i(V, T) = \tilde{q}_i(V, T)\,e^{-\varepsilon_{0,i}/(k_B T)}$, where $\tilde{q}_i$ is referenced to species $i$'s own quantum ground state ($v = 0, J = 0$). Differentiating $A = -k_B T \sum_i \left[N_i \ln(q_i / N_i) + N_i\right]$ with respect to molecule number $N_i$ at fixed $(T, V)$ obtains the exact statistical chemical potential:

$$\mu_i = \left(\frac{\partial A}{\partial N_i}\right)_{T,V,N_{j\neq i}} = -k_B T \ln\!\left(\frac{q_i(V, T)}{N_i}\right) = \varepsilon_{0,i} - k_B T \ln\!\left(\frac{\tilde{q}_i(V, T)}{N_i}\right).$$

For a gas-phase reaction $0 = \sum_i \nu_i A_i$, chemical equilibrium $\sum_i \nu_i \mu_i = 0$ immediately gives:

$$\sum_i \nu_i \ln\!\left(\frac{N_i}{\tilde{q}_i(V, T)}\right) = -\frac{\sum_i \nu_i \varepsilon_{0,i}}{k_B T} = -\frac{\Delta E_0}{R T} \implies \prod_i \left(\frac{N_i}{V}\right)^{\nu_i} = \prod_i \left(\frac{\tilde{q}_i}{V}\right)^{\nu_i} e^{-\Delta E_0 / (R T)},$$

where $\Delta E_0 = N_A \sum_i \nu_i \varepsilon_{0,i}$ is the molar zero-point energy change between products and reactants. Converting number densities to partial pressures $P_i / P^\circ = (N_i / V)(k_B T / P^\circ)$ and evaluating each standard partition function $\tilde{q}_i^\circ = \tilde{q}_i(V^\circ, T)$ at $V^\circ = N_A k_B T / P^\circ$ proves the exact **statistical equilibrium constant**:

$$K_P(T) = \prod_i \left(\frac{\tilde{q}_i^\circ}{N_A}\right)^{\nu_i}\,e^{-\Delta E_0 / (R T)}, \qquad \frac{\tilde{q}_i^\circ}{N_A} = \left(\frac{k_B T}{P^\circ \Lambda_i^3}\right) q_{\text{rot},i}\,q_{\text{vib},i}\,q_{\text{elec},i}.$$

Differentiating $\ln K_P(T)$ with respect to $T$ recovers $\frac{d\ln K_P}{dT} = \frac{\Delta_r U^\circ(T) + \Delta\nu\,R T}{R T^2} = \frac{\Delta_r H^\circ(T)}{R T^2}$, demonstrating exact microscopic consistency with the macroscopic van 't Hoff equation!

### 3.4 Vibrational Partition Function and Breakdown of Classical Equipartition Below $\Theta_{\text{vib}}$

Measuring harmonic vibrational levels relative to $v = 0$ ($\varepsilon_v = v h c \tilde{\nu} = v k_B \Theta_v$), the geometric series sums exactly for every temperature:

$$q_{\text{vib}}(T) = \sum_{v=0}^\infty e^{-v \Theta_v / T} = \frac{1}{1 - e^{-\Theta_v / T}}, \qquad x \equiv \frac{\Theta_v}{T}.$$

Differentiating $\ln q_{\text{vib}} = -\ln(1 - e^{-x})$ with respect to $T$ yields exact molar vibrational energy and Einstein heat capacity:

$$U_{\text{vib},m}(T) = R T^2 \frac{d\ln q_{\text{vib}}}{dT} = R\,\frac{\Theta_v}{e^x - 1}, \qquad C_{V,\text{vib},m}(T) = \left(\frac{\partial U_{\text{vib},m}}{\partial T}\right)_V = R\,x^2\,\frac{e^x}{(e^x - 1)^2}.$$

Inspecting the two asymptotic limits demonstrates the **quantum breakdown of classical equipartition**:
- **High-temperature classical limit ($T \gg \Theta_v$, $x \ll 1$):** Expanding $e^x - 1 = x + \frac{1}{2}x^2 + \frac{1}{6}x^3 + \cdots$ gives $C_{V,\text{vib},m} = R\left(1 - \frac{x^2}{12} + \mathcal{O}(x^4)\right) \to R$ (two quadratic degrees of freedom: $\frac{1}{2}R$ kinetic + $\frac{1}{2}R$ potential).
- **Low-temperature quantum freeze-out ($T \ll \Theta_v$, $x \gg 1$):** $e^x - 1 \approx e^x$ collapses heat capacity exponentially, $C_{V,\text{vib},m} \approx R x^2 e^{-x} \to 0$. At $T = \Theta_v$ ($x = 1$), $C_{V,\text{vib},m} = 0.9207\,R$; by $T = 0.2\,\Theta_v$ ($x = 5$), the mode freezes to $0.1707\,R$, explaining why room-temperature $\text{N}_2$ ($\Theta_v \approx 3374\text{ K}$) exhibits $C_{V,m} \approx \frac{5}{2} R$ rather than the classical $\frac{7}{2} R$.

## 4. Quantitative Scaling and Regime Comparison

| Molecular degree of freedom | Characteristic temperature $\Theta$ | Partition function $q$ ($T \gg \Theta$) | Classical $C_{V,m}$ | Quantum freeze-out behavior ($T < \Theta$) |
| --- | --- | --- | --- | --- |
| 3D Translation | $\sim 10^{-18}\text{ K}$ (macroscopic box) | $V / \Lambda^3 \propto T^{3/2} m^{3/2}$ | $\frac{3}{2} R$ | Bose–Einstein / Fermi–Dirac degeneracy only near $\Lambda^3 N/V \sim 1$ |
| Linear rotation | $0.05\text{–}85\text{ K}$ ($\text{H}_2 \approx 85\text{ K}$) | $T / (\sigma \Theta_{\text{rot}})$ | $R$ | Discrete sum needed for $T \lesssim 5\,\Theta_{\text{rot}}$; ortho/para coupling |
| Nonlinear rotation | $0.1\text{–}40\text{ K}$ | $\frac{\sqrt{\pi}}{\sigma}\sqrt{T^3 / (\Theta_A\Theta_B\Theta_C)}$ | $\frac{3}{2} R$ | Euler–Maclaurin corrections for light hydrides ($\text{H}_2\text{O}, \text{CH}_4$) |
| Harmonic vibration (per mode) | $200\text{–}6000\text{ K}$ | $(1 - e^{-\Theta_v/T})^{-1} \approx T/\Theta_v$ | $R$ | Exponential freeze-out $C_{V,\text{vib},m} \approx R(\Theta_v/T)^2 e^{-\Theta_v/T}$ |
| Electronic states | $10^4\text{–}10^5\text{ K}$ (most closed shells) | $g_0 + g_1 e^{-\Delta\varepsilon_1/(k_B T)} + \cdots$ | $0$ (normally) | Low-lying spin–orbit states (e.g., NO, F, Cl) add Schottky $C_V$ peak |

## 5. Worked Example: Synthetic Diatomic Partition Functions at $500.0\text{ K}$

Consider a synthetic homonuclear diatomic ($\sigma = 2$) with $B = 1.60\text{ cm}^{-1}$ and $\tilde{\nu} = 1000.0\text{ cm}^{-1}$ at $T = 500.0\text{ K}$:

1. **Characteristic temperatures:**
   $$\Theta_{\text{rot}} = \frac{h c B}{k_B} = 1.43878 \times 1.60 = 2.302\text{ K}, \qquad \Theta_v = \frac{h c \tilde{\nu}}{k_B} = 1.43878 \times 1000.0 = 1438.78\text{ K}.$$
2. **Rotational and vibrational partition functions:**
   $$q_{\text{rot}} = \frac{500.0}{2 \times 2.302} = 108.60, \qquad q_{\text{vib}} = \frac{1}{1 - e^{-1438.78 / 500.0}} = \frac{1}{1 - 0.05627} = 1.0596.$$
3. **Vibrational heat capacity:** With $x = \Theta_v / T = 2.8776$,
   $$C_{V,\text{vib},m} = 8.31446 \times (2.8776)^2 \frac{e^{2.8776}}{(e^{2.8776} - 1)^2} = 8.31446 \times 8.2804 \times 0.06307 = 4.342\text{ J/(mol}\cdot\text{K)}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Nuclear-spin symmetry coupling in light rotors ($\text{H}_2$, $\text{D}_2$):** Below $\sim 200\text{ K}$, Pauli symmetry couples nuclear spin states of homonuclear $\text{H}_2$ exclusively to odd $J$ (ortho, weight $3$) or even $J$ (para, weight $1$); replacing the discrete sum by $T/(2\Theta_{\text{rot}})$ fails dramatically and misses the celebrated $C_{V,\text{rot}}$ bump of equilibrium $\text{H}_2$.
2. **Anharmonicity and hindered internal rotation:** Treating low-frequency torsional modes (e.g., ethane C–C twist, barrier $V_0 \approx 12\text{ kJ/mol}$) as harmonic oscillators overestimates $S_m^\circ$ at low $T$ and misses the free-rotor crossover at high $T$; similarly, high-$T$ combustion equilibria require explicit anharmonic Morse state sums rather than $(1 - e^{-\Theta_v/T})^{-1}$.
3. **Van 't Hoff vs. statistical $K_P(T)$ mismatches:** When empirical van 't Hoff $\Delta_r S^\circ$ disagrees with ideal-gas partition-function entropy, check for omitted electronic ground-state degeneracy ($g_0 > 1$), incorrect symmetry number $\sigma$, conformational isomer multiplicity, or real-gas fugacity departure ($K_\phi \neq 1$).
4. **Breakdown of Boltzmann dilution ($\Lambda^3 N/V \gtrsim 0.01$):** At cryogenic temperatures or extreme densities (liquid $^4\text{He}$, conduction electrons in metals), wavefunctions overlap and $Q = q^N/N!$ fails (predicting negative Sackur–Tetrode entropy as $T \to 0$), requiring exact Bose–Einstein or Fermi–Dirac statistics.

### 6.2 Scope Boundaries

All molecular partition functions, spectroscopic constants, and thermodynamic bridges above are synthetic ideal-gas teaching models with no process-simulation licensing, cryogenic engineering, or clinical claims.
