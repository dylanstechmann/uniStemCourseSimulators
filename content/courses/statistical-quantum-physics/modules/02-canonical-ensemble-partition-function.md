# Canonical Ensemble, Boltzmann Factor, Partition Function, and Schottky Anomaly

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. System-Reservoir Coupling and the Boltzmann Weight

Isolated microcanonical models require enumerating states on a thin constant-energy shell, which is algebraically awkward for interacting or continuous systems. Instead, consider a small system $S$ in thermal contact with a vast heat reservoir $R$ at fixed temperature $T$, with fixed total energy $E_{\text{tot}} = E_s + E_R$. Because the reservoir has overwhelmingly more degrees of freedom ($E_s \ll E_{\text{tot}}$), expanding the reservoir entropy $\ln \Omega_R(E_{\text{tot}} - E_s)$ to first order gives:

$$\ln \Omega_R(E_{\text{tot}} - E_s) \approx \ln \Omega_R(E_{\text{tot}}) - \frac{\partial \ln \Omega_R}{\partial E_R} E_s = \text{const} - \beta E_s, \qquad \beta \equiv \frac{1}{k_B T}.$$

Exponentiating yields the canonical probability of occupying a single non-degenerate microstate $s$ of energy $E_s$:

$$P_s = \frac{e^{-\beta E_s}}{Z}, \qquad Z(T, V, N) \equiv \sum_{s} e^{-\beta E_s} = \sum_{\text{levels } i} g_i e^{-\beta E_i},$$

where $Z$ is the **canonical partition function** and $g_i$ is the degeneracy of energy level $E_i$. Notice the physical distinction between a microstate (counted once) and a degenerate energy level (weighted by $g_i$).

## 2. Thermodynamic Potentials and Energy Fluctuations from $Z$

Every equilibrium thermodynamic property in the canonical ensemble follows from derivatives of $\ln Z$:

1. **Helmholtz free energy:** $F = U - TS = -k_B T \ln Z$.
2. **Average internal energy:** $\langle E \rangle = U = -\frac{\partial \ln Z}{\partial \beta} = k_B T^2 \frac{\partial \ln Z}{\partial T}$.
3. **Canonical entropy:** $S = -\left(\frac{\partial F}{\partial T}\right)_{V,N} = k_B \ln Z + \frac{U}{T} = -k_B \sum_s P_s \ln P_s$.
4. **Energy variance and heat capacity:** Differentiating $\langle E \rangle$ with respect to $\beta$ relates thermal energy fluctuations directly to constant-volume heat capacity $C_V$:
   $$\sigma_E^2 = \langle E^2 \rangle - \langle E \rangle^2 = \frac{\partial^2 \ln Z}{\partial \beta^2} = k_B T^2 C_V.$$

Because $\sigma_E^2 \ge 0$, canonical stability guarantees $C_V \ge 0$, and for $N$ independent subsystems the relative fluctuation $\sigma_E / U \propto 1/\sqrt{N}$ vanishes in the thermodynamic limit, uniting canonical and microcanonical predictions.

## 3. Two-Level Quantum System and the Schottky Heat-Capacity Peak

Consider $N$ non-interacting, distinguishable two-level centers with ground state $E_0 = 0$ ($g_0 = 1$) and excited state $E_1 = \varepsilon > 0$ ($g_1 = g$). The single-site partition function is $z_1 = 1 + g e^{-\beta\varepsilon}$, and for $N$ distinguishable sites $Z_N = z_1^N$. Defining $\theta \equiv \varepsilon / k_B$, the average excitation energy and molar or $N$-site heat capacity are:

$$U = N\varepsilon \frac{g e^{-\theta/T}}{1 + g e^{-\theta/T}}, \qquad C_V = N k_B \left(\frac{\theta}{T}\right)^2 \frac{g e^{-\theta/T}}{\left(1 + g e^{-\theta/T}\right)^2}.$$

At ultra-low temperature ($T \ll \theta$), thermal excitations are exponentially frozen out ($C_V \propto T^{-2} e^{-\theta/T}$). At high temperature ($T \gg \theta$), both levels saturate at probabilities $1/(1+g)$ and $g/(1+g)$, so $U$ approaches a finite ceiling $N\varepsilon g/(1+g)$ and $C_V \propto (\theta/T)^2 \to 0$. Between these limits, $C_V(T)$ displays a characteristic **Schottky anomaly** peak near $k_B T \approx 0.417\varepsilon$ (for $g = 1$).

## 4. Worked Example: Three-Level Synthetic Defect Center

Suppose $N = 1.00\text{ mol}$ ($N = N_A$) of distinguishable synthetic impurity centers has a non-degenerate ground state $E_0 = 0$, a doubly degenerate ($g_1 = 2$) excited state at $\varepsilon_1 = 1.380649 \times 10^{-21}\text{ J}$ ($\varepsilon_1 / k_B = 100\text{ K}$), and a non-degenerate ($g_2 = 1$) state at $\varepsilon_2 = 2.761298 \times 10^{-21}\text{ J}$ ($\varepsilon_2 / k_B = 200\text{ K}$), held at $T = 100\text{ K}$:

1. **Dimensionless Boltzmann factors:** $\beta\varepsilon_1 = 100/100 = 1.00$ and $\beta\varepsilon_2 = 200/100 = 2.00$.
2. **Single-site partition function:**
   $$z_1 = 1 + 2 e^{-1} + 1 e^{-2} = 1 + 2(0.367879) + 0.135335 = 1.871094.$$
3. **Level occupancy probabilities:** $P_0 = 1/1.871094 = 0.53445$, $P_{\text{level }1} = 2e^{-1}/1.871094 = 0.39322$, and $P_2 = e^{-2}/1.871094 = 0.07233$.
4. **Molar Helmholtz free energy and internal energy:**
   $$F = -R T \ln z_1 = -8.31446 \times 100 \times \ln(1.871094) = -520.92\text{ J/mol},$$
   $$U = N_A \frac{2\varepsilon_1 e^{-1} + \varepsilon_2 e^{-2}}{z_1} = R(100) \frac{0.735759 + 0.270671}{1.871094} = 447.20\text{ J/mol}.$$

## 5. Model Assumptions and Scope Boundaries

The canonical distribution assumes weak system-reservoir coupling (negligible interface interaction energy compared with bulk $E_s$) and strict thermal equilibrium at constant $(T, V, N)$. Distinguishable-site factorization $Z_N = z_1^N$ holds for localized lattice defects or nuclei, whereas identical delocalized particles require quantum exchange symmetry or the $1/N!$ classical indistinguishability correction covered in Week 4. All energy spacings and impurity counts above are synthetic teaching parameters rather than experimental spectroscopic data.
