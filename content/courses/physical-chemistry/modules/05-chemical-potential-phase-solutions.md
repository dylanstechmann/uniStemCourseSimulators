# Chemical Potential, Phase Stability, Clapeyron Slope, and Binary Solutions

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Chemical Potential and Phase Equilibrium

For a multicomponent or open phase, Gibbs energy depends on $(T, P, n_1, n_2, \dots)$, defining the **chemical potential** $\mu_i = (\partial G / \partial n_i)_{T,P,n_{j\neq i}}$, which equals the molar Gibbs energy $G_m$ for a pure substance. Transferring $dn_i$ moles from phase $\alpha$ to phase $\beta$ at fixed $(T, P)$ shifts total free energy by $dG = (\mu_i^\beta - \mu_i^\alpha)\,dn_i$; spontaneous mass transfer therefore flows from higher to lower chemical potential, reaching phase equilibrium precisely when $\mu_i^\alpha = \mu_i^\beta$ for every mobile species. Because $(\partial \mu / \partial T)_P = -S_m < 0$ and $(\partial \mu / \partial P)_T = V_m > 0$, the highest-entropy phase (gas $>$ liquid $>$ solid) drops fastest on a $\mu$–$T$ curve and dominates at elevated temperature, while increasing pressure destabilizes high-volume phases and raises the melting point of normal solids ($\Delta_{\text{fus}} V_m > 0$) while lowering that of ice ($\Delta_{\text{fus}} V_m < 0$).

## 2. Raoult's Law, Henry's Law, and Excess Solution Thermodynamics

In an **ideal liquid solution**, like and unlike intermolecular interactions are energetically identical, so every component obeys **Raoult's law** $P_i = x_i P_i^*$ across $0 \le x_i \le 1$, giving $\Delta_{\text{mix}} G^{\text{id}} = n_{\text{tot}} R T \sum_i x_i \ln x_i < 0$, $\Delta_{\text{mix}} H^{\text{id}} = 0$, and $\Delta_{\text{mix}} V^{\text{id}} = 0$. Real solutions depart from ideality through **activity** $a_i = \gamma_i x_i$ in the Raoult (symmetric) convention ($\gamma_i \to 1$ as $x_i \to 1$), where $\mu_i = \mu_i^* + R T \ln(\gamma_i x_i)$. In the dilute-solute limit ($x_2 \to 0$), each solute molecule sits entirely inside a solvent cage, obeying **Henry's law** $P_2 = x_2 K_{H,2}$ with Henry's constant $K_{H,2} \neq P_2^*$. Thermodynamic nonideality is quantified by the **excess molar Gibbs energy** $G_m^E = G_m - G_m^{\text{id}} = R T \sum_i x_i \ln \gamma_i$.

## 3. First-Principles Derivation: Gibbs–Duhem, Clausius–Clapeyron, Regular Solutions, and Colligative Laws

### 3.1 Euler Homogeneity and the Gibbs–Duhem Equation

At fixed intensive $(T, P)$, Gibbs energy is extensive—homogeneous of degree $1$ in the mole numbers: $G(T, P, \lambda n_1, \dots, \lambda n_k) = \lambda G(T, P, n_1, \dots, n_k)$. Differentiating both sides with respect to $\lambda$ and setting $\lambda = 1$ proves Euler's identity:

$$G = \sum_i n_i \left(\frac{\partial G}{\partial n_i}\right)_{T,P,n_{j\neq i}} = \sum_i n_i \mu_i.$$

Taking the total differential $dG = \sum_i n_i\,d\mu_i + \sum_i \mu_i\,dn_i$ and subtracting the fundamental thermodynamic relation $dG = -S\,dT + V\,dP + \sum_i \mu_i\,dn_i$ yields the **Gibbs–Duhem equation**:

$$-S\,dT + V\,dP - \sum_i n_i\,d\mu_i = 0 \implies \sum_i n_i\,d\mu_i = 0 \quad (\text{constant } T, P).$$

Dividing by $n_{\text{tot}}$ and substituting $d\mu_i = R T\,d\ln(\gamma_i x_i)$ with $\sum_i x_i\,d\ln x_i = \sum_i dx_i = 0$ produces the activity-coefficient consistency constraint $\sum_i x_i\,d\ln\gamma_i = 0$. For a binary mixture ($x_1 + x_2 = 1$), this couples both components rigorously:

$$x_1\left(\frac{\partial \ln\gamma_1}{\partial x_1}\right)_{T,P} = x_2\left(\frac{\partial \ln\gamma_2}{\partial x_2}\right)_{T,P}.$$

As an immediate corollary, whenever a dilute solute obeys Henry's law ($P_2 = x_2 K_{H,2} \implies d\ln\gamma_2/dx_2 = 0$ as $x_2 \to 0$), Gibbs–Duhem enforces $d\ln\gamma_1/dx_1 = 0$ as $x_1 \to 1$, proving that Henry's law for the solute mandates Raoult's law for the solvent.

### 3.2 Exact Clapeyron and Clausius–Clapeyron Phase Boundaries

Along a two-phase coexistence boundary $P(T)$ of a pure substance, equilibrium holds at both $(T, P)$ and $(T + dT, P + dP)$, requiring $d\mu^\alpha = d\mu^\beta$:

$$-S_m^\alpha\,dT + V_m^\alpha\,dP = -S_m^\beta\,dT + V_m^\beta\,dP \implies \frac{dP}{dT} = \frac{S_m^\beta - S_m^\alpha}{V_m^\beta - V_m^\alpha} = \frac{\Delta_{\text{trs}} H_m}{T\,\Delta_{\text{trs}} V_m}.$$

This exact **Clapeyron equation** applies to solid–liquid, solid–solid, and fluid transitions alike. For vaporization or sublimation well below $T_c$, neglecting condensed volume ($V_{m,l} \ll V_{m,g}$) and treating the vapor as ideal ($V_{m,g} = R T / P$) yields the **Clausius–Clapeyron differential equation**:

$$\frac{d\ln P}{dT} = \frac{\Delta_{\text{vap}} H_m(T)}{R T^2}.$$

When $\Delta_{\text{vap}} H_m$ is constant, integration from $(T_1, P_1)$ to $(T_2, P_2)$ gives $\ln(P_2/P_1) = -\frac{\Delta_{\text{vap}} H_m}{R}(1/T_2 - 1/T_1)$. Retaining a constant heat-capacity jump $\Delta_{\text{vap}} C_{P,m}$ adds a curvature correction $(\Delta_{\text{vap}} C_{P,m}/R)\ln(T_2/T_1)$ to $\ln(P_2/P_1)$.

### 3.3 Regular Solution Excess Gibbs Energy and Liquid–Liquid Demixing

A symmetric **regular solution** retains ideal combinatorial entropy ($S_m^E = 0$) while modeling unlike-pair interaction enthalpy through a quadratic Bragg–Williams / one-parameter Margules form $G_m^E = H_m^E = \beta x_1 x_2$ (often written $A x_1 x_2$). Differentiating $G^E = (n_1 + n_2) G_m^E = \beta n_1 n_2 / (n_1 + n_2)$ with respect to $n_1$ at fixed $(T, P, n_2)$ directly yields the partial molar excess potentials:

$$R T \ln\gamma_1 = \left(\frac{\partial G^E}{\partial n_1}\right)_{T,P,n_2} = \beta\left(\frac{n_2}{n_1 + n_2}\right)^2 = \beta x_2^2, \qquad R T \ln\gamma_2 = \beta x_1^2.$$

One verifies immediately that $x_1 d\ln\gamma_1 + x_2 d\ln\gamma_2 = \frac{2\beta}{RT}(x_1 x_2\,dx_2 + x_2 x_1\,dx_1) = 0$, identically satisfying Gibbs–Duhem. The total molar mixing Gibbs energy is $G_m^{\text{mix}}(x_1) = R T\left[x_1 \ln x_1 + (1 - x_1)\ln(1 - x_1)\right] + \beta x_1(1 - x_1)$. Thermodynamic stability against spontaneous phase separation requires convexity, $(\partial^2 G_m^{\text{mix}} / \partial x_1^2)_{T,P} > 0$:

$$\left(\frac{\partial^2 G_m^{\text{mix}}}{\partial x_1^2}\right)_{T,P} = \frac{R T}{x_1(1 - x_1)} - 2\beta = 0 \implies T_{\text{spin}}(x_1) = \frac{2\beta}{R}\,x_1(1 - x_1).$$

When $\beta > 0$ (unfavorable unlike interactions), the spinodal dome peaks at $x_1 = 1/2$, defining the **upper critical solution temperature (UCST)** $T_c = \beta / (2 R)$ (equivalently $\beta / (R T_c) = 2$). Below $T_c$, a single homogeneous solution splits into two coexisting liquid phases satisfying $\mu_i^\alpha = \mu_i^\beta$.

### 3.4 Colligative Freezing-Point Depression, Boiling-Point Elevation, and Osmotic Pressure

Consider a pure solid solvent ($1$) in equilibrium with an ideal liquid solution containing nonvolatile solute mole fraction $x_2 = 1 - x_1$ at freezing temperature $T_f$. Equating solid and solution chemical potentials gives:

$$\mu_1^*(s, T_f) = \mu_1^*(l, T_f) + R T_f \ln x_1 \implies \ln x_1 = -\frac{\Delta_{\text{fus}} G_{m,1}^\circ(T_f)}{R T_f}.$$

Differentiating with respect to $T$ via the Gibbs–Helmholtz equation produces $\frac{d\ln x_1}{dT} = \frac{\Delta_{\text{fus}} H_{m,1}}{R T^2}$. Integrating from pure solvent ($x_1 = 1, T_f^*$) to solution ($x_1, T_f$) at constant $\Delta_{\text{fus}} H_{m,1}$ yields the exact ideal solubility / cryoscopic equation:

$$\ln(1 - x_2) = -\frac{\Delta_{\text{fus}} H_{m,1}}{R}\left(\frac{1}{T_f} - \frac{1}{T_f^*}\right) = -\frac{\Delta_{\text{fus}} H_{m,1}\,\Delta T_f}{R T_f T_f^*},$$

where $\Delta T_f = T_f^* - T_f > 0$. In the dilute limit ($x_2 \ll 1$), expanding $\ln(1 - x_2) \approx -x_2 \approx -m M_1$ (solvent molar mass $M_1$ in $\text{kg/mol}$, solute molality $m$ in $\text{mol/kg}$) and $T_f T_f^* \approx (T_f^*)^2$ gives **freezing-point depression**—and repeating with liquid–vapor equilibrium gives **boiling-point elevation**:

$$\Delta T_f = \left(\frac{R (T_f^*)^2 M_1}{\Delta_{\text{fus}} H_{m,1}}\right) m \equiv K_f m, \qquad \Delta T_b = \left(\frac{R (T_b^*)^2 M_1}{\Delta_{\text{vap}} H_{m,1}}\right) m \equiv K_b m.$$

Similarly, balancing osmotic pressure $\Pi$ across a solvent-permeable membrane sets $\mu_1^*(P) = \mu_1^*(P + \Pi) + R T \ln x_1 = \mu_1^*(P) + \int_P^{P+\Pi} V_{m,1}^*\,dP' + R T \ln(1 - x_2)$, giving van 't Hoff's law $\Pi V_{m,1}^* \approx R T x_2 \implies \Pi = c_2 R T$ for incompressible dilute solutions.

## 4. Quantitative Scaling and Regime Comparison

| Solution / phase regime | Dimensionless control parameter | Activity & enthalpy behavior | Observable signature | Primary validity boundary |
| --- | --- | --- | --- | --- |
| Ideal Raoult solution | $\beta / (R T) = 0$ | $\gamma_1 = \gamma_2 = 1$, $H_m^E = 0$ | Linear $P_{\text{tot}}(x_1)$ | Structurally similar nonpolar pairs (e.g., benzene/toluene) |
| Positive-deviation regular | $0 < \beta/(RT) < 2$ | $\gamma_i > 1$, $H_m^E > 0$ (endothermic mixing) | $P_{\text{tot}} > P^{\text{id}}$; possible minimum-boiling azeotrope | Symmetric excess curve; single miscible liquid phase |
| Liquid–liquid demixing | $\beta/(RT) > 2$ ($T < T_c$) | Two-phase binodal; spinodal at $x_1(1-x_1) = RT/(2\beta)$ | Miscibility gap with horizontal tie lines | Regular model misses lower critical solution temperatures (LCST) |
| Negative-deviation mixture | $\beta/(RT) < 0$ | $\gamma_i < 1$, $H_m^E < 0$ (strong A–B attraction) | $P_{\text{tot}} < P^{\text{id}}$; possible maximum-boiling azeotrope | Strong H-bonding/complexation requires asymmetric Margules or NRTL |
| Dilute colligative regime | $x_2 \ll 0.02$, $\Delta T \ll T^*$ | Solvent $\gamma_1 \approx 1$; $\ln(1 - x_2) \approx -m M_1$ | Linear $\Delta T_f = K_f m$, $\Pi = c R T$ | Fails when solid solutions form, solutes dissociate, or $x_2 > 0.05$ |

## 5. Worked Example: Clausius–Clapeyron and Symmetric Margules Mixture

Suppose a synthetic liquid has vapor pressure $P_1 = 40.0\text{ kPa}$ at $T_1 = 330.0\text{ K}$ with $\Delta_{\text{vap}} H_m = 36.0\text{ kJ/mol}$:

1. **Vapor pressure at $T_2 = 360.0\text{ K}$:**
   $$\ln\!\left(\frac{P_2}{40.0}\right) = -\frac{36{,}000}{8.31446}\left(\frac{1}{360.0} - \frac{1}{330.0}\right) = +1.09338 \implies P_2 = 40.0\,e^{1.09338} = 119.37\text{ kPa}.$$

Now consider an equimolar ($x_1 = 0.500$, $x_2 = 0.500$) synthetic binary mixture at $300.0\text{ K}$ with Margules parameter $\beta = A = +3.20\text{ kJ/mol}$, $P_1^* = 80.0\text{ kPa}$, and $P_2^* = 50.0\text{ kPa}$:
2. **Activity coefficients, total vapor pressure, and UCST check:**
   $$\ln\gamma_1 = \frac{3200}{8.31446 \times 300.0}(0.500)^2 = 0.32073 \implies \gamma_1 = \gamma_2 = 1.3781,$$
   $$P_{\text{tot}} = 0.500(1.3781)(80.0) + 0.500(1.3781)(50.0) = 55.13 + 34.45 = 89.58\text{ kPa},$$
   substantially higher than the Raoult ideal sum $65.00\text{ kPa}$, while $T_c = \beta/(2R) = 192.4\text{ K} < 300.0\text{ K}$ confirms single-phase liquid miscibility.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Excess entropy and lower critical solution temperatures:** Regular solution theory sets $S_m^E = 0$, predicting only UCST demixing; hydrogen-bonded aqueous–organic mixtures exhibit negative $S_m^E$ from hydrophobic structuring, causing phase separation upon *heating* (LCST) that requires temperature-dependent $\beta(T)$ or lattice-fluid models.
2. **Vapor-phase nonideality and Poynting correction:** Above $\sim 2\text{ bar}$, relating liquid activity to measured vapor composition requires replacing $P_i = x_i \gamma_i P_i^*$ with $\phi_i y_i P = x_i \gamma_i \phi_i^{\text{sat}} P_i^* \exp\!\left(V_{m,i}^l(P - P_i^*)/(RT)\right)$.
3. **Solid-solution contamination in cryoscopy:** The freezing-point depression law assumes that only *pure* solid solvent crystallizes; if solute partitions into the crystal lattice ($x_1^s < 1$), apparent $\Delta T_f$ shrinks and can even turn negative (freezing-point elevation).
4. **Electrolyte dissociation and solute association:** Electrolytes split into $\nu$ ions (multiplying ideal colligative responses by van 't Hoff factor $i \le \nu$ lowered by ionic nonideality), whereas carboxylic acids dimerize in nonpolar solvents ($i \to 0.5$), biasing molecular-weight determinations unless extrapolated to $m \to 0$.

### 6.2 Scope Boundaries

All liquid mixtures and phase parameters above are synthetic instructional models. No industrial distillation column engineering, solvent-extraction plant licensing, or clinical formulation claims are represented.
