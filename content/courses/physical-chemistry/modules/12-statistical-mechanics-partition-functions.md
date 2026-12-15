# Statistical Mechanics: Boltzmann Distribution and Molecular Partition Functions

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Canonical Ensemble and the Boltzmann Factor

Statistical mechanics bridges microscopic quantum energy levels $\{\varepsilon_j\}$ to macroscopic thermodynamic observables ($U, S, A, G, K_{\text{eq}}$). Maximizing microstate multiplicity $\Omega$ at fixed $(N, V, T)$ gives the **Boltzmann distribution** for state probabilities:

$$p_j = \frac{g_j e^{-\varepsilon_j / (k_B T)}}{q}, \qquad q(V, T) = \sum_j g_j e^{-\varepsilon_j / (k_B T)},$$

where $g_j$ is state degeneracy and $q$ is the **molecular partition function**, measuring the effective number of thermally accessible quantum states at temperature $T$. For $N$ indistinguishable, non-interacting molecules in an ideal gas, the canonical partition function is $Q(N, V, T) = q^N / N!$, from which Helmholtz energy is $A = -k_B T \ln Q$ and internal energy is $U = k_B T^2 (\partial \ln Q / \partial T)_{N,V}$.

## 2. Factorizing $q = q_{\text{trans}} q_{\text{rot}} q_{\text{vib}} q_{\text{elec}}$

When molecular degrees of freedom separate additively ($\varepsilon = \varepsilon_{\text{trans}} + \varepsilon_{\text{rot}} + \varepsilon_{\text{vib}} + \varepsilon_{\text{elec}}$), $q$ factors into four analytical contributions:

1. **Translation (3D box, de Broglie thermal wavelength $\Lambda$):**
   $$q_{\text{trans}} = \frac{V}{\Lambda^3} = \left(\frac{2\pi m k_B T}{h^2}\right)^{3/2} V,$$
   contributing $\frac{3}{2} R T$ to molar $U$ and leading (via Stirling's approximation) to the **Sackur–Tetrode** monatomic entropy.
2. **Rotation (linear rotor with symmetry number $\sigma$, $\Theta_{\text{rot}} = h c B / k_B$):** For $T \gg \Theta_{\text{rot}}$, integral approximation yields $q_{\text{rot}} = \frac{T}{\sigma \Theta_{\text{rot}}}$ ($\sigma = 1$ heteronuclear, $\sigma = 2$ homonuclear; nonlinear polyatomics follow $\frac{\sqrt{\pi}}{\sigma}\sqrt{T^3/(\Theta_A\Theta_B\Theta_C)}$), contributing $R T$ (linear) or $\frac{3}{2} R T$ (nonlinear) to molar $U$.
3. **Vibration (harmonic mode $\Theta_v = h c \tilde{\nu} / k_B$ relative to $v = 0$ zero-point reference):** Summing the geometric series gives:
   $$q_{\text{vib}} = \frac{1}{1 - e^{-\Theta_v / T}}, \qquad U_{\text{vib},m} = R \frac{\Theta_v}{e^{\Theta_v / T} - 1}, \qquad C_{V,\text{vib},m} = R\left(\frac{\Theta_v}{T}\right)^2 \frac{e^{\Theta_v / T}}{(e^{\Theta_v / T} - 1)^2}.$$
   Only modes with $T \gtrsim \Theta_v$ approach the classical equipartition heat capacity $R$; stiff bonds ($\Theta_v \gg T$) remain frozen in $v = 0$.
4. **Electronic:** $q_{\text{elec}} = \sum_k g_k e^{-\varepsilon_k/(k_B T)} \approx g_0$ whenever excited electronic states lie far above $k_B T$.

## 3. Equilibrium Constants from Partition Functions

For gas-phase reaction $A + B \rightleftharpoons C$ with zero-point energy difference $\Delta E_0 = E_{0,C} - E_{0,A} - E_{0,B}$, equating chemical potentials $\mu_i = -R T \ln(q_i^\circ / N_A)$ yields:

$$K_p(T) = \frac{(q_C^\circ / N_A)}{(q_A^\circ / N_A)(q_B^\circ / N_A)}\,e^{-\Delta E_0 / (R T)},$$

where $q_i^\circ$ uses standard volume $V^\circ = N_A k_B T / P^\circ$.

## 4. Worked Example: Synthetic Diatomic Partition Functions at $500.0\text{ K}$

Consider a synthetic homonuclear diatomic ($\sigma = 2$) with $B = 1.60\text{ cm}^{-1}$ and $\tilde{\nu} = 1000.0\text{ cm}^{-1}$ at $T = 500.0\text{ K}$:

1. **Characteristic temperatures:**
   $$\Theta_{\text{rot}} = \frac{h c B}{k_B} = 1.43878 \times 1.60 = 2.302\text{ K}, \qquad \Theta_v = \frac{h c \tilde{\nu}}{k_B} = 1.43878 \times 1000.0 = 1438.78\text{ K}.$$
2. **Rotational and vibrational partition functions:**
   $$q_{\text{rot}} = \frac{500.0}{2 \times 2.302} = 108.60, \qquad q_{\text{vib}} = \frac{1}{1 - e^{-1438.78 / 500.0}} = \frac{1}{1 - 0.05627} = 1.0596.$$
3. **Vibrational heat capacity:** With $x = \Theta_v / T = 2.8776$,
   $$C_{V,\text{vib},m} = 8.31446 \times (2.8776)^2 \frac{e^{2.8776}}{(e^{2.8776} - 1)^2} = 8.31446 \times 8.2804 \times 0.06307 = 4.342\text{ J/(mol}\cdot\text{K)}.$$

## 5. Model Assumptions and Scope Boundaries

The high-$T$ rotational integral requires $T \gg \Theta_{\text{rot}}$ (failing for $\text{H}_2$ below $100\text{ K}$ where ortho/para nuclear spin coupling also matters). Ideal-gas canonical factorization neglects intermolecular virial couplings and internal hindered-rotor potentials.
