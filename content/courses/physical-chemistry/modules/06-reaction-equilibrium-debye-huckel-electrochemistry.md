# Chemical Reaction Equilibrium, van 't Hoff Shifts, and Debye–Huckel Electrochemistry

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Extent of Reaction, Equilibrium Constant, and van 't Hoff Relation

For a general reaction $0 = \sum_i \nu_i A_i$ parameterized by extent $\xi$ ($dn_i = \nu_i\,d\xi$), the reaction Gibbs energy $\Delta_r G = (\partial G / \partial \xi)_{T,P}$ equals:

$$\Delta_r G = \sum_i \nu_i \mu_i = \Delta_r G^\circ(T) + R T \ln Q, \qquad Q = \prod_i a_i^{\nu_i}.$$

At chemical equilibrium ($\Delta_r G = 0$), $Q$ equals the dimensionless thermodynamic equilibrium constant $K(T) = \exp[-\Delta_r G^\circ(T) / (R T)]$. Notice that $K$ depends exclusively on temperature (via the chosen standard pressure $P^\circ = 1\text{ bar}$), whereas changing total pressure shifts equilibrium mole fractions $x_i$ whenever $\Delta\nu_{\text{gas}} = \sum \nu_i \neq 0$ because $K_P = K_x (P/P^\circ)^{\Delta\nu}$.

Differentiating $\ln K = -\Delta_r G^\circ / (RT)$ using the Gibbs–Helmholtz relation yields the **van 't Hoff equation**:

$$\frac{d\ln K}{dT} = \frac{\Delta_r H^\circ(T)}{R T^2}, \qquad \ln\left(\frac{K(T_2)}{K(T_1)}\right) = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \quad (\text{constant } \Delta_r H^\circ).$$

Endothermic reactions ($\Delta_r H^\circ > 0$) shift toward products upon heating; exothermic reactions ($\Delta_r H^\circ < 0$) shift toward reactants.

## 2. Electrolyte Activities and Debye–Huckel Theory

Long-range $1/r$ Coulomb interactions make ionic solutions strongly nonideal even at millimolar concentrations. Because single-ion activities cannot be measured independently, we define the **mean ionic activity coefficient** $\gamma_\pm = (\gamma_+^{\nu_+} \gamma_-^{\nu_-})^{1/(\nu_+ + \nu_-)}$ for electrolyte $M_{\nu_+} X_{\nu_-}$ and **ionic strength** $I = \frac{1}{2}\sum_i c_i z_i^2$. In dilute aqueous solutions at $298.15\text{ K}$ ($A = 0.509\text{ M}^{-1/2}$), solving the linearized Poisson–Boltzmann screened-potential equation yields the **Debye–Huckel limiting law**:

$$\log_{10} \gamma_\pm = -A\,|z_+ z_-|\,\sqrt{I}.$$

At slightly higher ionic strengths ($I \lesssim 0.1\text{ M}$), the extended Debye–Huckel law divides by $(1 + B a \sqrt{I}) \approx (1 + \sqrt{I})$ to account for finite hydrated ion radius.

## 3. Equilibrium Electrochemistry and Cell Thermodynamics

A reversible galvanic cell transferring $n$ moles of electrons couples chemical free energy directly to electrical potential $E_{\text{cell}}$:

$$\Delta_r G = -n F E_{\text{cell}}, \qquad E_{\text{cell}} = E_{\text{cell}}^\circ - \frac{R T}{n F}\ln Q.$$

Measuring $E_{\text{cell}}^\circ(T)$ versus temperature reveals both reaction entropy and enthalpy without calorimetry:

$$\Delta_r S^\circ = n F \left(\frac{\partial E_{\text{cell}}^\circ}{\partial T}\right)_P, \qquad \Delta_r H^\circ = -n F\left[E_{\text{cell}}^\circ - T\left(\frac{\partial E_{\text{cell}}^\circ}{\partial T}\right)_P\right].$$

## 4. Worked Example: Debye–Huckel Activity and Cell Temperature Coefficient

1. **Debye–Huckel $\gamma_\pm$:** For a synthetic $0.0040\text{ M}$ $\text{M}^{2+}\text{X}_2^-$ salt ($z_+ = +2$, $z_- = -1$) in $298.15\text{ K}$ water ($A = 0.509$):
   $$I = \frac{1}{2}\left[0.0040(2)^2 + 0.0080(-1)^2\right] = 0.0120\text{ M},$$
   $$\log_{10}\gamma_\pm = -0.509(2)\sqrt{0.0120} = -0.11152 \implies \gamma_\pm = 10^{-0.11152} = 0.7735.$$
2. **Cell thermodynamics:** Suppose a synthetic two-electron cell ($n = 2$) has $E^\circ = +0.850\text{ V}$ at $298.15\text{ K}$ and $(\partial E^\circ / \partial T)_P = -4.20 \times 10^{-4}\text{ V/K}$:
   $$\Delta_r G^\circ = -2(96{,}485.33)(0.850)/1000 = -164.025\text{ kJ/mol},$$
   $$\Delta_r S^\circ = 2(96{,}485.33)(-4.20 \times 10^{-4}) = -81.05\text{ J/(mol}\cdot\text{K)},$$
   $$\Delta_r H^\circ = -164.025 + 298.15(-0.08105) = -188.19\text{ kJ/mol}.$$

## 5. Model Assumptions and Scope Boundaries

The Debye–Huckel limiting law assumes point-like ions in a uniform dielectric continuum and breaks down above $I \approx 0.01\text{ M}$ where ion pairing and solvation-shell exclusion dominate. Nernst potentials represent zero-current thermodynamic equilibrium and exclude overpotential, ohmic drop, or clinical biosensor/diagnostic cutoffs.
