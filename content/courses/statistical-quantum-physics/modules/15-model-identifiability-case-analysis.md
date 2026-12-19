# Case Analysis: Model Discrimination and Parameter Identifiability in Quantum-Thermal Systems

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Scalar Observation Degeneracy and Identifiability Failure

Matching a single scalar measurement at one operating point rarely determines the physical parameters of a quantum-statistical model uniquely. Three pervasive degeneracies arise across statistical mechanics and quantum physics:

1. **Heat-capacity degeneracy at fixed temperature:** A single total molar heat capacity $C_V(T_0) = \gamma_e T_0 + \beta_{\text{ph}} T_0^3$ at one temperature $T_0$ constrains only a straight line in $(\gamma_e, \beta_{\text{ph}})$ (or $(\gamma_e, \Theta_D)$) space. An infinite family of models with larger Sommerfeld $\gamma_e$ and stiffer Debye $\Theta_D$ reproduces the exact same $C_V(T_0)$.
2. **Barrier height-width degeneracy in tunneling:** At fixed electron energy $E$, the thick-barrier WKB exponent $2\kappa L = \frac{2L}{\hbar}\sqrt{2m^*(V_0 - E)}$ depends on the product $L\sqrt{V_0 - E}$. Two barriers with different $(V_0, L)$ pairs can yield identical transmission $T(E_0)$ at a single energy $E_0$.
3. **Intrinsic carrier prefactor-gap degeneracy:** A single measurement of $n_i(T_0) = N_{\text{eff}} e^{-E_g / (2 k_B T_0)}$ cannot separate the effective density-of-states prefactor $N_{\text{eff}} = \sqrt{N_c N_v}$ from the band gap $E_g$: increasing $E_g$ while scaling up $N_{\text{eff}}$ leaves $n_i(T_0)$ unchanged.

## 2. Orthogonal Perturbations that Break Degeneracy

Breaking parameter non-identifiability requires varying an external control variable that enters the two parameters asymmetrically:

- **Sommerfeld-Debye linearized plot ($C_V/T$ vs. $T^2$):** Dividing $C_V(T) = \gamma_e T + \beta_{\text{ph}} T^3$ by $T$ transforms the curve into a straight line $C_V/T = \gamma_e + \beta_{\text{ph}} T^2$: the $T^2 \to 0$ intercept uniquely isolates $\gamma_e$ (electronic density of states at $E_F$), while the slope $\beta_{\text{ph}} = \frac{12\pi^4 R}{5\Theta_D^3}$ uniquely isolates $\Theta_D$.
- **Multi-energy tunneling spectroscopy ($E$ sweep):** Differentiating $\ln T(E)$ with respect to energy $E$ gives $\frac{d}{dE}\ln T \approx \frac{L\sqrt{2m^*}}{\hbar\sqrt{V_0 - E}}$ (plus prefactor variation), separating barrier width $L$ from barrier height $V_0$ once $E$ spans a measurable fraction of $V_0$.
- **Arrhenius sweep ($\ln n_i$ vs. $1/T$):** Ignoring weak $T^{3/2}$ variation in $N_{\text{eff}}$ over a narrow cryogenic range (or plotting $\ln(n_i / T^{3/2})$ vs. $1/T$), the slope equals $-E_g / (2 k_B)$, uniquely extracting $E_g$ independently of the intercept $\ln N_{\text{eff}}$.

## 3. Worked Example: Resolving Degenerate Heat-Capacity Models $M_1$ and $M_2$

Suppose two competing synthetic models predict identical molar heat capacity at $T_0 = 10.0\text{ K}$:
- **Model $M_1$:** $\gamma_{e,1} = 1.50 \times 10^{-3}\text{ J/(mol}\cdot\text{K}^2)$ and $\beta_{\text{ph},1} = 1.00 \times 10^{-4}\text{ J/(mol}\cdot\text{K}^4)$ ($\Theta_{D,1} = 268.9\text{ K}$).
- **Model $M_2$:** $\gamma_{e,2} = 3.50 \times 10^{-3}\text{ J/(mol}\cdot\text{K}^2)$ and $\beta_{\text{ph},2} = 0.80 \times 10^{-4}\text{ J/(mol}\cdot\text{K}^4)$ ($\Theta_{D,2} = 289.6\text{ K}$).

At $T_0 = 10.0\text{ K}$:
$$C_{V,1}(10.0) = 1.50\times 10^{-2} + 0.1000 = 0.1150\text{ J/(mol}\cdot\text{K)}, \qquad C_{V,2}(10.0) = 3.50\times 10^{-2} + 0.0800 = 0.1150\text{ J/(mol}\cdot\text{K)}.$$
At $T_0 = 10.0\text{ K}$ they are strictly indistinguishable. However, probing at $T_1 = 4.0\text{ K}$ breaks the degeneracy cleanly:
$$C_{V,1}(4.0) = 1.50\times 10^{-3}(4.0) + 1.00\times 10^{-4}(64.0) = 0.00600 + 0.00640 = 0.01240\text{ J/(mol}\cdot\text{K)},$$
$$C_{V,2}(4.0) = 3.50\times 10^{-3}(4.0) + 0.80\times 10^{-4}(64.0) = 0.01400 + 0.00512 = 0.01912\text{ J/(mol}\cdot\text{K)},$$
producing a $+54.2\%$ separation ($C_{V,1}/T = 3.10\text{ mJ/(mol}\cdot\text{K}^2)$ vs. $C_{V,2}/T = 4.78\text{ mJ/(mol}\cdot\text{K}^2)$).

## 4. Model Assumptions and Scope Boundaries

Linearized $C_V/T$ vs. $T^2$ separation assumes $T \ll \Theta_D$, absence of magnetic Schottky anomalies or superconducting transitions, and negligible electron-phonon mass enhancement variation with $T$. Arrhenius extraction of $E_g$ assumes non-degenerate carrier statistics ($E_g \gg 2 k_B T$) and temperature-independent band gap over the fitting window. All models and examples are strictly synthetic mathematical exercises without laboratory metrology or material certification claims.
