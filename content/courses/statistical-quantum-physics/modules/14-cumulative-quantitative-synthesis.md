# Cumulative Quantitative Synthesis: Quantum-Thermal Crossovers and Physical Limits

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Unifying Dimensionless Crossover Parameters Across 14 Weeks

Statistical mechanics and quantum physics connect through a compact set of dimensionless ratios comparing quantum energy or length scales against thermal scales $k_B T$ and macroscopic dimensions:

1. **Quantum degeneracy parameter ($n \lambda_{\text{th}}^3$):** When $n \lambda_{\text{th}}^3 \ll 1$, wavepackets rarely overlap and Sackur-Tetrode / Maxwell-Boltzmann statistics holds; when $n \lambda_{\text{th}}^3 \gtrsim 1$, Bose condensation ($T \le T_c$) or Fermi degeneracy ($T \ll T_F$) governs thermodynamics.
2. **Lattice-electronic thermal crossover ($T / \Theta_D$ vs. $T / T_F$):** At $T \ll \Theta_D, T_F$, metallic heat capacity combines Sommerfeld electrons ($\gamma_e T$) and Debye phonons ($\beta_{\text{ph}} T^3$). The phonon term equals the electronic term at a crossover temperature $T_\star = \sqrt{\gamma_e / \beta_{\text{ph}}}$, below which electronic excitations dominate and above which $T^3$ lattice phonons dominate before saturating at Dulong-Petit $3R$.
3. **Thermal vs. quantum tunneling escape ($k_B T$ vs. $E_1$, $\Phi_B$, and $\hbar/(L\sqrt{2m\Phi_B})$):** Across a potential barrier of height $\Phi_B$ and width $L$, classical thermionic Arrhenius escape $\propto e^{-\Phi_B / (k_B T)}$ competes against temperature-independent WKB quantum tunneling $\propto e^{-2\kappa L}$. Equating exponents defines a **tunneling crossover temperature**:
   $$T_{\text{cross}} = \frac{\hbar \sqrt{\Phi_B}}{2 k_B L \sqrt{2 m^*}},$$
   below which quantum tunneling dominates over thermal activation.
4. **Spin/orbital thermal distinguishability ($\Delta E / k_B T$):** Zeeman splittings $g\mu_B B$ or quantum-well subband gaps $\Delta E_{21}$ remain resolvable against thermal broadening only when $\Delta E / (k_B T) > 1$.

## 2. Conservation, Positivity, and Asymptotic Sanity Checks

Every multi-domain synthetic model must satisfy four structural invariants before accepting numerical outputs:
- **Probability & normalization:** $\sum_i P_i = 1$, $\operatorname{Tr}(\hat{\rho}) = 1$, $0 \le \operatorname{Tr}(\hat{\rho}^2) \le 1$, and barrier scattering satisfies $T + R = 1$.
- **Thermodynamic positivity & third-law bounds:** $C_V = k_B \beta^2 \sigma_E^2 \ge 0$, $S_{\text{vN}} \ge 0$, and true quantum heat capacities ($C_{V,\text{Debye}}, C_{V,\text{el}}, C_{V,\text{Schottky}}$) vanish as $T \to 0$, unlike the singular classical Sackur-Tetrode expression.
- **Mass-action invariance:** In non-degenerate semiconductors, $n p = n_i^2(T)$ depends only on $(E_g, N_c, N_v, T)$ and never on doping $N_d$ (assuming non-degenerate bands and no band-gap narrowing).
- **Dimensional scaling:** Checking $\hbar^2/(m L^2)$ gives energy, $n\lambda_{\text{th}}^3$ is dimensionless, and $a_{\text{rad}} T^4$ has units $\text{J/m}^3$ prevents factor-of-$h$ vs. $\hbar$ or unit-conversion errors.

## 3. Worked Example: End-to-End Synthetic Quantum-Thermal Audit

Evaluate a synthetic metallic-semiconductor cryogenic assembly with $\gamma_e = 1.80 \times 10^{-3}\text{ J/(mol}\cdot\text{K}^2)$, $\Theta_D = 240\text{ K}$, $T = 6.0\text{ K}$, effective tunnel barrier $\Phi_B = 2.50\text{ eV}$, $L = 0.45\text{ nm}$, $m^* = m_e$, and semiconductor band gap $E_g = 0.040\text{ eV}$ with $N_{\text{eff}} = 1.00 \times 10^{19}\text{ cm}^{-3}$:

1. **Debye coefficient $\beta_{\text{ph}}$ and phonon-electron crossover $T_\star$:**
   $$\beta_{\text{ph}} = \frac{12\pi^4 R}{5 \Theta_D^3} = \frac{1943.79}{240^3} = 1.4061 \times 10^{-4}\text{ J/(mol}\cdot\text{K}^4),$$
   $$T_\star = \sqrt{\frac{\gamma_e}{\beta_{\text{ph}}}} = \sqrt{\frac{1.80 \times 10^{-3}}{1.4061 \times 10^{-4}}} = 3.578\text{ K}.$$
   At $T = 6.0\text{ K} > T_\star$, the lattice term $\beta_{\text{ph}} T^3 = 0.03037\text{ J/(mol}\cdot\text{K)}$ already exceeds the electronic term $\gamma_e T = 0.01080\text{ J/(mol}\cdot\text{K)}$, totaling $0.04117\text{ J/(mol}\cdot\text{K)}$.
2. **Tunneling vs. thermionic crossover $T_{\text{cross}}$:**
   $$\kappa = \frac{\sqrt{2 m_e \Phi_B}}{\hbar} = 8.1003 \times 10^9\text{ m}^{-1}, \qquad 2\kappa L = 7.2903,$$
   $$T_{\text{cross}} = \frac{\Phi_B}{2\kappa L\,k_B} = \frac{2.50\text{ eV}}{7.2903 \times 8.61733 \times 10^{-5}\text{ eV/K}} = 3979\text{ K}.$$
   At $T = 6.0\text{ K} \ll T_{\text{cross}}$, thermal activation over the $2.50\text{ eV}$ barrier is utterly negligible compared with quantum tunneling.
3. **Intrinsic carrier density at $T = 6.0\text{ K}$ ($2 k_B T = 1.03408 \times 10^{-3}\text{ eV}$):**
   $$n_i = 1.00 \times 10^{19} \exp\!\left(-\frac{0.040}{1.03408 \times 10^{-3}}\right) = 1.00 \times 10^{19} e^{-38.6817} = 1.59 \times 10^2\text{ cm}^{-3}.$$

## 4. Model Assumptions and Scope Boundaries

Analytical crossover formulas isolate single dominant mechanisms at low temperature and low carrier density, neglecting anharmonic phonon softening, electron-phonon coupling renormalization, space-charge depletion fields, and multi-band semiconductor tunneling. All numerical scenarios are synthetic teaching models with no device qualification, cryostat engineering certification, or experimental measurement claims.
