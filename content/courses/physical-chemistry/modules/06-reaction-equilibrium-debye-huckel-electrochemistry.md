# Chemical Reaction Equilibrium, van 't Hoff Shifts, and Debye–Huckel Electrochemistry

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Extent of Reaction, Equilibrium Constants, and Le Châtelier Shifts

For a general chemical reaction $0 = \sum_i \nu_i A_i$ (with $\nu_i < 0$ for reactants and $\nu_i > 0$ for products) advancing by infinitesimal **extent of reaction** $d\xi$ ($dn_i = \nu_i\,d\xi$), the reaction Gibbs energy $\Delta_r G = (\partial G / \partial \xi)_{T,P}$ governs spontaneity at constant temperature and pressure:

$$\Delta_r G = \sum_i \nu_i \mu_i = \Delta_r G^\circ(T) + R T \ln Q, \qquad Q = \prod_i a_i^{\nu_i}.$$

When $Q < K$, $\Delta_r G < 0$ drives forward reaction; at chemical equilibrium ($\Delta_r G = 0$), the reaction quotient equals the dimensionless **thermodynamic equilibrium constant** $K(T) = \exp\!\left(-\Delta_r G^\circ(T)/(R T)\right)$. Because $\Delta_r G^\circ(T)$ is evaluated at fixed standard pressure $P^\circ = 1\text{ bar}$, $K(T)$ depends exclusively on temperature. For a gas-phase reaction with $\Delta\nu = \sum_i \nu_i$, substituting real-gas activities $a_i = f_i / P^\circ = \phi_i x_i (P / P^\circ)$ separates pressure and nonideality effects:

$$K(T) = K_\phi\,K_x\left(\frac{P}{P^\circ}\right)^{\Delta\nu}, \qquad K_x = \prod_i x_i^{\nu_i}, \qquad K_\phi = \prod_i \phi_i^{\nu_i}.$$

Thus raising total pressure $P$ at fixed $T$ leaves $K(T)$ invariant while shifting equilibrium mole fractions $K_x$ toward the side with fewer gas moles whenever $\Delta\nu \neq 0$.

## 2. Electrolyte Activities and Galvanic Cell Thermodynamics

Long-range $r^{-1}$ Coulomb potentials cause aqueous ions to depart sharply from ideality even at millimolar concentrations. Because electroneutrality prevents adding cations without anions, individual single-ion activities cannot be measured thermodynamically; instead we define the **mean ionic activity coefficient** $\gamma_\pm = (\gamma_+^{\nu_+} \gamma_-^{\nu_-})^{1/\nu}$ (where $\nu = \nu_+ + \nu_-$ for electrolyte $M_{\nu_+} X_{\nu_-}$) and **ionic strength** $I = \frac{1}{2}\sum_i c_i z_i^2$. Simultaneously, reversible galvanic cells convert chemical Gibbs energy into measurable open-circuit electrical potential $E_{\text{cell}}$ ($\Delta_r G = -n F E_{\text{cell}}$), connecting potentiometry directly to $\Delta_r S^\circ = n F (\partial E^\circ/\partial T)_P$ and $\Delta_r H^\circ = -n F\left[E^\circ - T(\partial E^\circ/\partial T)_P\right]$.

## 3. First-Principles Derivation: Reaction Equilibrium, van 't Hoff Slope, Linearized Poisson–Boltzmann Debye–Hückel Law, and Activity-Corrected Nernst Equation

### 3.1 Reaction Gibbs Energy and the van 't Hoff Equilibrium Slope

Substituting $\mu_i(T, P, \{x_j\}) = \mu_i^\circ(T) + R T \ln a_i$ into the exact total differential $dG = \sum_i \mu_i\,dn_i = \left(\sum_i \nu_i \mu_i\right)d\xi$ at fixed $(T, P)$ gives:

$$\Delta_r G = \left(\frac{\partial G}{\partial \xi}\right)_{T,P} = \sum_i \nu_i \mu_i^\circ(T) + R T \sum_i \nu_i \ln a_i = \Delta_r G^\circ(T) + R T \ln\!\left(\prod_i a_i^{\nu_i}\right).$$

Equilibrium minimizes $G(\xi)$, requiring $\Delta_r G = 0 \implies \ln K(T) = -\Delta_r G^\circ(T)/(R T)$. Differentiating $\ln K(T)$ with respect to temperature and applying the Gibbs–Helmholtz identity $\left(\frac{\partial(\Delta_r G^\circ/T)}{\partial T}\right)_P = -\frac{\Delta_r H^\circ(T)}{T^2}$ proves the **van 't Hoff equation**:

$$\frac{d\ln K}{dT} = -\frac{1}{R}\left(\frac{\partial(\Delta_r G^\circ / T)}{\partial T}\right)_P = \frac{\Delta_r H^\circ(T)}{R T^2}, \qquad \frac{d\ln K}{d(1/T)} = -\frac{\Delta_r H^\circ(T)}{R}.$$

Integrating over constant $\Delta_r H^\circ$ produces $\ln\!\left(K(T_2)/K(T_1)\right) = -\frac{\Delta_r H^\circ}{R}(1/T_2 - 1/T_1)$. Differentiating a second time exposes the curvature of a van 't Hoff plot:

$$\frac{d^2 \ln K}{d(1/T)^2} = \frac{T^2\,\Delta_r C_P^\circ(T)}{R},$$

so linear $\ln K$ vs. $1/T$ plots hold strictly only when $\Delta_r C_P^\circ \approx 0$.

### 3.2 Debye–Hückel Limiting Law from the Linearized Poisson–Boltzmann Equation

Consider a central ion of charge $z_j e$ surrounded by mobile counterions and co-ions in a continuous solvent of relative permittivity $\varepsilon_r$. In spherical symmetry around the central ion, the mean electrostatic potential $\psi(r)$ obeys **Poisson's equation**:

$$\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{d\psi}{dr}\right) = -\frac{\rho(r)}{\varepsilon_r \varepsilon_0},$$

where local charge density $\rho(r)$ follows the Boltzmann distribution for ion number densities $n_i^0 = 1000\,N_A c_i$ (with $c_i$ in $\text{mol/L}$):

$$\rho(r) = \sum_i z_i e n_i^0\,\exp\!\left(-\frac{z_i e \psi(r)}{k_B T}\right).$$

In dilute solutions where thermal energy dominates electrostatic interaction ($|z_i e \psi| \ll k_B T$), expanding the exponential to first order and invoking bulk electroneutrality ($\sum_i z_i n_i^0 = 0$) linearizes the Poisson–Boltzmann equation:

$$\rho(r) \approx \sum_i z_i e n_i^0\left(1 - \frac{z_i e \psi(r)}{k_B T}\right) = -\frac{e^2}{k_B T}\left(\sum_i z_i^2 n_i^0\right)\psi(r) = -\varepsilon_r \varepsilon_0 \kappa^2\,\psi(r),$$

defining the inverse **Debye screening length** $\kappa$ (screening thickness $\lambda_D = \kappa^{-1}$):

$$\kappa^2 = \frac{e^2}{\varepsilon_r \varepsilon_0 k_B T}\sum_i z_i^2 n_i^0 = \frac{2000\,N_A e^2}{\varepsilon_r \varepsilon_0 k_B T}\,I, \qquad I = \frac{1}{2}\sum_i c_i z_i^2.$$

Substituting $u(r) = r\,\psi(r)$ transforms $\frac{1}{r^2}\frac{d}{dr}(r^2 \psi') = \kappa^2 \psi$ into $u'' = \kappa^2 u$. Requiring $\psi(\infty) = 0$ selects the decaying Yukawa solution $\psi(r) = C e^{-\kappa r} / r$. Applying Gauss's law at the distance of closest approach $r = a$ (where electric field matches bare charge $z_j e / (4\pi\varepsilon_r\varepsilon_0 a^2)$) fixes $C = \frac{z_j e\,e^{\kappa a}}{4\pi\varepsilon_r\varepsilon_0(1 + \kappa a)}$:

$$\psi(r) = \frac{z_j e}{4\pi\varepsilon_r\varepsilon_0 r}\,\frac{e^{-\kappa(r - a)}}{1 + \kappa a} \xrightarrow{a \to 0} \frac{z_j e}{4\pi\varepsilon_r\varepsilon_0 r}\,e^{-\kappa r}.$$

Subtracting the ion's bare Coulomb self-potential $\psi_{\text{bare}}(r) = \frac{z_j e}{4\pi\varepsilon_r\varepsilon_0 r}$ isolates the **ionic-atmosphere potential** at the ion surface $r = a$:

$$\psi_{\text{atm}}(a) = \psi(a) - \psi_{\text{bare}}(a) = -\frac{z_j e \kappa}{4\pi\varepsilon_r\varepsilon_0\,(1 + \kappa a)}.$$

By Güntelberg's charging process, the electrostatic excess chemical potential $k_B T \ln\gamma_j$ equals the reversible work to charge the central ion from $0$ to $z_j e$ inside its fixed atmosphere:

$$k_B T \ln\gamma_j = \int_0^{z_j e} \left(-\frac{q\,\kappa}{4\pi\varepsilon_r\varepsilon_0(1 + \kappa a)}\right)dq = -\frac{z_j^2 e^2 \kappa}{8\pi\varepsilon_r\varepsilon_0\,(1 + \kappa a)}.$$

Forming the stoichiometric mean $\ln\gamma_\pm = \frac{\nu_+ \ln\gamma_+ + \nu_- \ln\gamma_-}{\nu_+ + \nu_-}$ and applying electroneutrality ($\nu_+ z_+ + \nu_- z_- = 0 \implies \frac{\nu_+ z_+^2 + \nu_- z_-^2}{\nu_+ + \nu_-} = |z_+ z_-|$) proves both the extended law and the $a \to 0$ **Debye–Hückel limiting law**:

$$\ln\gamma_\pm = -A_{\ln}\,|z_+ z_-|\,\sqrt{I} \qquad \Longleftrightarrow \qquad \log_{10}\gamma_\pm = -A\,|z_+ z_-|\,\sqrt{I},$$

where $A_{\ln} = \frac{e^3\sqrt{2000 N_A}}{8\pi(\varepsilon_r \varepsilon_0 k_B T)^{3/2}} = 1.172\text{ M}^{-1/2}$ and $A = A_{\ln}/\ln 10 = 0.509\text{ M}^{-1/2}$ in water ($\varepsilon_r = 78.4$) at $298.15\text{ K}$.

### 3.3 Nernst Equation with Activity Corrections

Equating electrical work $\Delta_r G = -n F E_{\text{cell}}$ to $\Delta_r G^\circ + R T \ln Q_a$ yields the exact **activity-corrected Nernst equation**:

$$E_{\text{cell}} = E_{\text{cell}}^\circ - \frac{R T}{n F}\ln Q_a = E_{\text{cell}}^\circ - \frac{R T}{n F}\ln Q_c - \frac{R T}{n F}\ln Q_\gamma,$$

where $Q_c = \prod_i (c_i / c^\circ)^{\nu_i}$ is the concentration quotient and $Q_\gamma = \prod_i \gamma_i^{\nu_i}$ is the activity-coefficient quotient. For a cell forming an aqueous electrolyte $M_{\nu_+} X_{\nu_-}$ (such as $\text{M}(s) + \text{X}_2(g, 1\text{ bar}) \rightleftharpoons \text{M}^{2+}(aq) + 2\text{X}^-(aq)$ with $n = 2$, $\nu = 3$), $Q_a = c_+ c_-^2 \gamma_\pm^3$, so replacing activities by concentrations introduces a systematic Debye–Hückel voltage bias:

$$\Delta E_{\text{DH}} = E_{\text{cell}} - E_{\text{ideal}} = -\frac{R T}{n F}\ln(\gamma_\pm^\nu) = +\frac{\nu R T}{n F}\,A_{\ln}\,|z_+ z_-|\,\sqrt{I}.$$

Rearranging to $E_{\text{cell}} + \frac{R T}{n F}\ln Q_c = E_{\text{cell}}^\circ + \frac{\nu R T}{n F} A_{\ln}|z_+ z_-|\sqrt{I}$ demonstrates how experimentalists extrapolate measured potentials linearly against $\sqrt{I} \to 0$ to recover true standard cell potentials $E_{\text{cell}}^\circ$ free of nonideal electrolyte bias.

## 4. Quantitative Scaling and Regime Comparison

| Electrolyte / equilibrium regime | Ionic strength $I$ or $P$ scale | Debye length $\lambda_D$ (water, $298\text{ K}$) | Governing activity model | Quantitative bias if ignored |
| --- | --- | --- | --- | --- |
| Ultra-dilute Debye limiting | $I \le 0.005\text{ M}$ (1:1); $\le 0.001\text{ M}$ (2:2) | $\ge 4.3\text{ nm}$ | $\log_{10}\gamma_\pm = -A|z_+ z_-|\sqrt{I}$ | $5\text{–}15\%$ in $\gamma_\pm$; $2\text{–}8\text{ mV}$ in Nernst $E$ |
| Extended Debye–Hückel | $0.005 < I \lesssim 0.1\text{ M}$ | $1.0\text{–}4.3\text{ nm}$ | $-\frac{A|z_+ z_-|\sqrt{I}}{1 + B a \sqrt{I}}$ ($B \approx 3.29\text{ nm}^{-1}\text{M}^{-1/2}$) | Limiting law underestimates $\gamma_\pm$ by $10\text{–}40\%$ |
| Davies empirical bridge | $0.1 < I \lesssim 0.5\text{ M}$ | $0.43\text{–}1.0\text{ nm}$ | $-A|z_+ z_-|\left(\frac{\sqrt{I}}{1+\sqrt{I}} - 0.3 I\right)$ | Captures short-range salting-out upturn in $\gamma_\pm$ |
| Concentrated brine (Pitzer) | $I > 0.5\text{ M}$ | $< 0.43\text{ nm}$ ($\sim$ ion diameter) | Virial ion-interaction / specific-ion Pitzer terms | $\gamma_\pm$ can rebound above $1.0$; continuum electrostatics fails |
| High-$P$ gas equilibrium | $P \gtrsim 10\text{ bar}$, $\Delta\nu \neq 0$ | N/A (gas phase) | $K_x = K(T)/(K_\phi (P/P^\circ)^{\Delta\nu})$ | Omitting $K_\phi$ biases yield by $10\text{–}30\%$ at $50\text{ bar}$ |

## 5. Worked Example: Debye–Hückel Activity and Cell Temperature Coefficient

1. **Debye–Hückel $\gamma_\pm$:** For a synthetic $0.0040\text{ M}$ $\text{M}^{2+}\text{X}_2^-$ salt ($z_+ = +2$, $z_- = -1$) in $298.15\text{ K}$ water ($A = 0.509\text{ M}^{-1/2}$):
   $$I = \frac{1}{2}\left[0.0040(2)^2 + 0.0080(-1)^2\right] = 0.0120\text{ M},$$
   $$\log_{10}\gamma_\pm = -0.509(2)\sqrt{0.0120} = -0.11152 \implies \gamma_\pm = 10^{-0.11152} = 0.7735.$$
2. **Cell thermodynamics:** Suppose a synthetic two-electron cell ($n = 2$) has $E^\circ = +0.850\text{ V}$ at $298.15\text{ K}$ and $(\partial E^\circ / \partial T)_P = -4.20 \times 10^{-4}\text{ V/K}$:
   $$\Delta_r G^\circ = -2(96{,}485.33)(0.850)/1000 = -164.025\text{ kJ/mol},$$
   $$\Delta_r S^\circ = 2(96{,}485.33)(-4.20 \times 10^{-4}) = -81.05\text{ J/(mol}\cdot\text{K)},$$
   $$\Delta_r H^\circ = -164.025 + 298.15(-0.08105) = -188.19\text{ kJ/mol}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Linearization failure for multivalent ions (Bjerrum ion pairing):** The Poisson–Boltzmann linearization $|z_i e \psi| \ll k_B T$ breaks down whenever the Bjerrum length $l_B = e^2/(4\pi\varepsilon_r\varepsilon_0 k_B T) \approx 0.71\text{ nm}$ (water, $298\text{ K}$) multiplied by $|z_+ z_-|$ exceeds the ion separation; for 2:2 or 3:3 salts, contact ion pairs form even below $I = 10^{-3}\text{ M}$, depressing apparent $I$ and conductivity.
2. **Liquid-junction potentials in galvanic cells:** Measuring $E_{\text{cell}}$ across a salt bridge introduces an irreversible diffusion potential $E_j$ (typically $1\text{–}30\text{ mV}$) driven by unequal cation/anion mobilities; eliminating $E_j$ requires cells without transference or calibrated KCl bridges.
3. **Ohmic drop and kinetic overpotential:** The Nernst equation strictly describes zero-current reversible equilibrium ($i \to 0$). Drawing finite current adds $i R_{\text{ohm}}$ loss and Butler–Volmer activation overpotentials that violate $\Delta_r G = -n F E$.
4. **Confounding $\Delta_r H^\circ$ and ionic-strength shifts in van 't Hoff fits:** Because water's permittivity $\varepsilon_r(T)$ drops with temperature, $A(T)$ increases with $T$; extracting $\Delta_r H^\circ$ from unextrapolated concentration quotients $K_c(T)$ at nonzero $I$ conflates reaction enthalpy with temperature-varying Debye–Hückel activity shifts.

### 6.2 Scope Boundaries

All electrolyte concentrations, reaction equilibria, and cell potentials above are synthetic teaching models. No industrial electrochemical reactor design, battery manufacturing, clinical biosensor cutoff, or regulatory/human-dosing claims are represented.
