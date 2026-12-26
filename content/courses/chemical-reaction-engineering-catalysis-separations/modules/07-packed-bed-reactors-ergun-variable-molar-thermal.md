# Packed-Bed Reactors: Ergun Pressure Drop, Variable-Molar Flow & Radial/Axial Temperature Profiles

## Learning aims

Ideal plug-flow reactor models introduced in introductory chemical engineering assume constant pressure, constant volumetric flow rate, and uniform radial temperature. Inside a real catalytic **packed-bed reactor (PBR)** filled with millimeter-scale porous pellets, however, viscous and inertial drag through narrow interstitial voids creates significant axial pressure drop $\Delta P$, gas-phase reactions with changing molar stoichiometry ($\delta \neq 0$) expand or contract volumetric velocity continuously down the bed, and exothermic or endothermic reaction heat generates both axial hot spots and radial wall-to-centerline temperature gradients. Because gas-phase reactant concentration $C_A = C_{A0}\frac{1 - X}{1 + \varepsilon_{\mathrm{exp}} X}\frac{P}{P_0}\frac{T_0}{T}$ depends directly on local pressure and molar expansion, neglecting pressure drop systematically overpredicts conversion! This module derives the **Ergun packed-bed pressure-drop equation**, integrates the analytical constant-molar isothermal pressure ratio $P/P_0 = \sqrt{1 - \alpha W}$, couples variable-molar stoichiometry ($\varepsilon_{\mathrm{exp}} = y_{A0}\delta$) with pressure and thermal expansion, and analyzes adiabatic versus cooled pseudohomogeneous 1D/2D radial heat-transfer profiles via the wall Biot number $\mathrm{Bi}_w$.

## Hydrodynamics of packed beds: viscous vs. inertial drag

Gas or liquid flowing through a fixed bed of catalyst pellets (diameter $d_p$, bed void fraction $\varepsilon$, cross-sectional area $A_c$, length $L$, superficial velocity $u_s = Q / A_c$, interstitial velocity $u_i = u_s / \varepsilon$) experiences two additive momentum-loss mechanisms per unit bed length:

1. **Viscous laminar skin friction (Blake–Kozeny limit, $Re_p' < 10$):** Derived by modeling interstitial voids as a bundle of tortuous hydraulic capillaries of hydraulic diameter $d_h = \frac{2}{3}\frac{\varepsilon}{1 - \varepsilon} d_p$. Pressure gradient scales linearly with superficial velocity $u_s$ and inversely with the *square* of pellet diameter ($d_p^{-2}$).
2. **Inertial kinetic-energy eddy dissipation (Burke–Plummer limit, $Re_p' > 1000$):** Form drag and repeated expansion–contraction losses around pellets make pressure gradient scale quadratically with $u_s^2$ and inversely with the first power of pellet diameter ($d_p^{-1}$).

Sabri Ergun (1952) unified both regimes across all modified particle Reynolds numbers $Re_p' = \frac{\rho_f u_s d_p}{\mu (1 - \varepsilon)}$ into the **Ergun equation**:

$$
-\frac{dP}{dz} = \frac{150\,\mu\,(1 - \varepsilon)^2}{\varepsilon^3\,d_p^2}\,u_s + \frac{1.75\,\rho_f\,(1 - \varepsilon)}{\varepsilon^3\,d_p}\,u_s^2.
$$

Look closely at the two dramatic design sensitivities hidden inside Ergun's equation:
- **Bed voidage ($\varepsilon$):** Because $\varepsilon^3$ sits in the denominator while $(1 - \varepsilon)^2$ sits in the viscous numerator, packing compaction from $\varepsilon = 0.42$ to $0.36$ multiplies viscous pressure drop by $(0.64/0.58)^2 (0.42/0.36)^3 = 1.93\times$!
- **Pellet diameter ($d_p$):** Halving pellet diameter to improve intraparticle effectiveness $\eta$ (Module 4) quadruples viscous drag ($4\times$) and doubles inertial drag ($2\times$) simultaneously—creating the fundamental catalyst-pellet sizing trade-off between **pore-diffusion effectiveness** and **compression/pumping pressure drop**!

## Derivation: analytical compressible Ergun integration, variable-molar stoichiometry, and thermal profiles

### 1. Variable-molar ideal-gas flow and compressible mass flux

Consider a steady gas-phase reaction $aA + bB \to cC + dD$ with stoichiometric molar change per mole of limiting reactant $A$ reacted given by $\delta = (c + d - a - b)/a$. With inlet mole fraction $y_{A0}$ of limiting reactant $A$, define the **molar expansion factor**:

$$
\varepsilon_{\mathrm{exp}} = y_{A0}\,\delta.
$$

Total molar flow rate evolves linearly with conversion $X$ as $F_T = F_{T0}(1 + \varepsilon_{\mathrm{exp}} X)$. By the ideal-gas law, local volumetric flow rate $v$ (and hence superficial velocity $u_s = v / A_c$) depends simultaneously on conversion, pressure drop, and temperature:

$$
\frac{v}{v_0} = \frac{u_s}{u_{s0}} = (1 + \varepsilon_{\mathrm{exp}} X)\,\frac{P_0}{P}\,\frac{T}{T_0}.
$$

Because total mass flow rate $\dot{m} = \rho_f u_s A_c = G A_c$ is strictly conserved down the steady packed bed (where superficial mass velocity $G = \rho_f u_s = \rho_0 u_{s0}$ is constant!), local gas density varies inversely with volumetric flow: $\rho_f = \rho_0 (v_0 / v)$. Rewriting the Ergun equation in terms of constant mass velocity $G$ replaces $\rho_f u_s^2 = G^2 / \rho_f$ and $u_s = G / \rho_f$, exposing how density drop accelerates the gas and steepens $-dP/dz$ nonlinearly toward the reactor outlet:

$$
-\frac{dP}{dz} = \beta_0\,\frac{P_0}{P}\,\frac{T}{T_0}\,(1 + \varepsilon_{\mathrm{exp}} X), \qquad \beta_0 = \frac{G\,(1 - \varepsilon)}{\rho_0\,d_p\,\varepsilon^3}\left[\frac{150\,(1 - \varepsilon)\,\mu}{d_p} + 1.75\,G\right].
$$

Notice $\beta_0$ is simply the **inlet Ergun pressure gradient** $\left.(-dP/dz)\right|_{z=0}$ evaluated at inlet conditions $(\rho_0, u_{s0})$!

### 2. Analytical isothermal constant-molar pressure profile $y = P/P_0$

Converting bed coordinate $z$ to cumulative catalyst weight $W = A_c \rho_b z$ (where $\rho_b = (1 - \varepsilon)\rho_p$ is bulk bed density) and defining dimensionless pressure ratio $y = P / P_0$ and pressure-drop parameter $\alpha = \frac{2\beta_0}{A_c \rho_b P_0}$ ($\mathrm{kg^{-1}}$) yields the standard coupled PBR momentum ODE:

$$
\frac{dy}{dW} = -\frac{\alpha}{2\,y}\,\frac{T}{T_0}\,(1 + \varepsilon_{\mathrm{exp}} X), \qquad y(0) = 1.
$$

In the isothermal constant-molar special case ($T = T_0$, $\varepsilon_{\mathrm{exp}} = 0$), variables separate cleanly: $2y\,dy = -\alpha\,dW$. Integrating from $W = 0$ ($y = 1$) gives the exact analytical pressure profile:

$$
y(W) = \frac{P(W)}{P_0} = \sqrt{1 - \alpha\,W}.
$$

Notice the hard physical choke limit as $\alpha W \to 1$: pressure plunges steeply with an infinite vertical tangent! For a first-order isothermal reaction ($-r_A' = k' C_{A0} (1 - X) y$), integrating $F_{A0} dX/dW = k' C_{A0} (1 - X)\sqrt{1 - \alpha W}$ proves that pressure drop replaces catalyst mass $W$ by a smaller effective weight $W_{\mathrm{eff}} = \frac{2}{3\alpha}\left[1 - (1 - \alpha W)^{3/2}\right] < W$, cutting conversion whenever $\alpha W$ becomes sizable!

### 3. Axial adiabatic temperature rise and radial conduction Biot number

Performing a steady 1D energy balance across a differential slice of packed bed with wall heat exchange $U_w a_w (T_a - T)$ (where $a_w = 4 / D_t$ for a cylindrical reactor tube of inner diameter $D_t$ and coolant temperature $T_a$) yields:

$$
\left(\sum_i F_i C_{pi}\right)\frac{dT}{dz} = A_c \rho_b\,(-r_A')\,(-\Delta H_{\mathrm{rxn}}) - \pi D_t\,U_w\,(T - T_a).
$$

In an **adiabatic** bed ($U_w = 0$) with constant mixture molar heat capacity $\bar{C}_{p,\mathrm{mix}} = \sum y_{i0} C_{pi}$, temperature is strictly linear in conversion $X$, governed by the **adiabatic temperature rise** $\Delta T_{\mathrm{ad}}$:

$$
T(X) = T_0 + \Delta T_{\mathrm{ad}}\,X, \qquad \Delta T_{\mathrm{ad}} = \frac{(-\Delta H_{\mathrm{rxn}})\,y_{A0}}{\bar{C}_{p,\mathrm{mix}}}.
$$

For strongly exothermic cooled reactors, however, 1D pseudohomogeneous profiles miss radial hot cores whenever tube diameter $D_t$ is too wide relative to effective radial bed thermal conductivity $\lambda_{er}$. The dimensionless **wall Biot number** $\mathrm{Bi}_w = h_w R_t / \lambda_{er}$ (with tube radius $R_t = D_t/2$ and wall film coefficient $h_w$) distinguishes flat radial temperature profiles ($\mathrm{Bi}_w \ll 1$, wall-film controlled) from parabolic radial core peaking ($\mathrm{Bi}_w \gg 1$, internal radial-conduction limited, dictating narrow $20$–$40\ \mathrm{mm}$ multi-tubular reactor bundles!).

## Fully worked example

Evaluate packed-bed hydraulics, compressible expansion, and adiabatic thermal rise for a synthetic benign inert-carrier gas catalytic reactor ($L = 2.00\ \mathrm{m}$, bed voidage $\varepsilon = 0.400$, spherical pellets $d_p = 4.00\ \mathrm{mm} = 0.00400\ \mathrm{m}$, gas viscosity $\mu = 2.50 \times 10^{-5}\ \mathrm{Pa\cdot s}$, inlet gas density $\rho_g = 1.20\ \mathrm{kg/m^3}$, superficial velocity $u_s = 0.400\ \mathrm{m/s}$).

1. **Full Ergun pressure drop ($\Delta P$ at constant inlet density approximation):**
   - Viscous (Blake–Kozeny) gradient:
     $$
     \left(-\frac{dP}{dz}\right)_{\mathrm{visc}} = \frac{150 \times (2.50 \times 10^{-5}) \times (0.600)^2 \times 0.400}{(0.400)^3 \times (0.00400)^2} = \frac{5.400 \times 10^{-4}}{1.024 \times 10^{-6}} = 527.34\ \mathrm{Pa/m}.
     $$
   - Inertial (Burke–Plummer) gradient:
     $$
     \left(-\frac{dP}{dz}\right)_{\mathrm{inert}} = \frac{1.75 \times 1.20 \times 0.600 \times (0.400)^2}{(0.400)^3 \times 0.00400} = \frac{0.2016}{2.560 \times 10^{-4}} = 787.50\ \mathrm{Pa/m}.
     $$
   - Total pressure gradient and $2.00\ \mathrm{m}$ bed drop:
     $$
     -\frac{dP}{dz} = 527.34 + 787.50 = 1314.84\ \mathrm{Pa/m}, \qquad \Delta P = 2.00 \times 1314.84 = 2629.7\ \mathrm{Pa}.
     $$
   - Notice that raising superficial velocity $50\%$ to $u_s = 0.600\ \mathrm{m/s}$ scales viscous drag $1.5\times$ ($791.0\ \mathrm{Pa/m}$) and inertial drag $2.25\times$ ($1771.9\ \mathrm{Pa/m}$), pushing $\Delta P$ up $94.9\%$ to $5125.8\ \mathrm{Pa}$!

2. **Pellet-crushing pressure penalty ($d_p: 4.00\ \mathrm{mm} \to 2.00\ \mathrm{mm}$ at fixed $u_s = 0.400\ \mathrm{m/s}$):**
   Halving pellet diameter quadruples the viscous term ($527.34 \times 4 = 2109.38\ \mathrm{Pa/m}$) and doubles the inertial term ($787.50 \times 2 = 1575.00\ \mathrm{Pa/m}$), surging total $2.00\ \mathrm{m}$ pressure drop from $2629.7\ \mathrm{Pa}$ to
   $$
   \Delta P_{2\mathrm{mm}} = 2.00 \times (2109.38 + 1575.00) = 7368.8\ \mathrm{Pa}\ (2.80\times\text{ jump!}).
   $$

3. **Analytical isothermal pressure ratio and variable-molar volumetric expansion:**
   - For a constant-molar bed with $\alpha = 0.00600\ \mathrm{kg^{-1}}$ and catalyst mass $W = 60.0\ \mathrm{kg}$:
     $$
     y = \frac{P}{P_0} = \sqrt{1 - 0.00600 \times 60.0} = \sqrt{0.640} = 0.8000.
     $$
   - If a benign gas-phase dissociation $A \to 3B$ ($\delta = +2$) enters at $y_{A0} = 0.500$ ($\varepsilon_{\mathrm{exp}} = 0.500 \times 2 = 1.000$) and reaches conversion $X = 0.600$ at isothermal $P/P_0 = 0.800$, local volumetric flow expands by
     $$
     \frac{v}{v_0} = (1 + 1.000 \times 0.600)\,\frac{1}{0.800} = \frac{1.600}{0.800} = 2.000.
     $$
     Doubled volumetric velocity cuts local space time in half and accelerates downstream pressure drop!

4. **Dilute-carrier adiabatic temperature rise:**
   For a benign dilute catalytic reaction with $(-\Delta H_{\mathrm{rxn}}) = 50.0\ \mathrm{kJ/mol}$, inlet mole fraction $y_{A0} = 0.0800$ (92% inert $\mathrm{N_2}$ carrier), and mixture heat capacity $\bar{C}_{p,\mathrm{mix}} = 40.0\ \mathrm{J/(mol\cdot K)}$:
   $$
   \Delta T_{\mathrm{ad}} = \frac{50{,}000 \times 0.0800}{40.0} = 100.0\ \mathrm{K}.
   $$

## Regimes, assumptions, and non-operational scope boundaries

Ergun's equation applies to uniform random packings of near-spherical particles with tube-to-particle diameter ratio $D_t / d_p \ge 10$; in narrower screening tubes ($D_t / d_p < 8$), higher wall voidage induces bypass wall channeling that lowers bulk pressure drop while distorting plug flow (evaluated via RTD diagnostics in Module 10). Furthermore, Ergun assumes rigid non-crushing solids and neglects radial velocity profiles, non-ideal compressibility factors ($Z \neq 1$), and two-phase liquid holdup. Multi-tubular industrial-style heat-exchange reactors also require detailed 2D finite-element thermal modeling, mechanical tube-sheet stress analysis, and pressure-code compliance far outside this 1D algebraic model. All packed-bed parameters in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no pressure-vessel design approval, ASME code stamp, industrial plant clearance, hazardous chemical procedure, PE stamp, academic credit, or HR credentialing**.
