# External Film Mass & Heat Transfer Around Catalyst Pellets, Mears Criterion & Damköhler Regime Maps

## Learning aims

Intrinsic surface microkinetics derived in Module 2 governs the reaction rate *only* if reactant concentrations and temperature at the catalyst exterior surface ($C_{As}, T_s$) match those measured in the flowing bulk fluid ($C_{Ab}, T_b$). Whenever a fast catalytic reaction consumes species $A$ or releases exothermic reaction enthalpy faster than convective boundary-layer transport across the external hydrodynamic film can replenish reactants or remove heat, external concentration and temperature gradients develop around every pellet. Left undetected, these film gradients severely disguise intrinsic rate constants, flatten apparent activation energies, and trigger local hot spots that accelerate sintering or runaway. This module derives convective mass and heat transfer coefficients around spherical catalyst pellets via the Frössling/Ranz–Marshall Sherwood correlation and Chilton–Colburn analogy, defines the external Damköhler number ($\mathrm{Da}_{\mathrm{ext}}$) and external effectiveness factor ($\eta_{\mathrm{ext}}$), links isothermal CSTR Damköhler conversion ($X = \mathrm{Da}/(1 + \mathrm{Da})$) to transport-reaction scaling, and applies the **Mears external mass- and heat-transfer criteria**—demonstrating quantitatively why external *heat-transfer* disguise typically violates kinetic-regime limits long before external *mass-transfer* resistance appears.

## Convective boundary-layer correlations and transport-reaction coupling

A fluid flowing at superficial velocity $u_s$ through a packed bed of spherical catalyst pellets (diameter $d_p = 2 R_p$, void fraction $\varepsilon$) forms hydrodynamic, concentration, and thermal boundary layers around each pellet. Mass transfer across the external film obeys $N_A = k_c (C_{Ab} - C_{As})$ ($\mathrm{mol/(m^2\cdot s)}$), while convective heat transfer obeys $q = h (T_s - T_b)$ ($\mathrm{W/m^2}$). Dimensionless transport groups connect fluid properties (density $\rho_f$, viscosity $\mu$, molecular diffusivity $D_{AB}$, thermal conductivity $k_f$, specific heat $c_p$) to the Sherwood ($\mathrm{Sh}$), Nusselt ($\mathrm{Nu}$), particle Reynolds ($Re_p$), Schmidt ($Sc$), and Prandtl ($Pr$) numbers:

$$
\mathrm{Sh} = \frac{k_c d_p}{D_{AB}}, \qquad \mathrm{Nu} = \frac{h d_p}{k_f}, \qquad Re_p = \frac{\rho_f u_s d_p}{\mu}, \qquad Sc = \frac{\mu}{\rho_f D_{AB}}, \qquad Pr = \frac{c_p \mu}{k_f}.
$$

For an isolated sphere in steady laminar-to-moderate flow, the **Frössling (Ranz–Marshall) correlation** superposes stagnant spherical diffusion ($\mathrm{Sh}_0 = 2$) with convective boundary-layer thinning:

$$
\mathrm{Sh} = 2 + 0.6\,Re_p^{1/2}\,Sc^{1/3}, \qquad \mathrm{Nu} = 2 + 0.6\,Re_p^{1/2}\,Pr^{1/3}.
$$

In dense packed beds across higher Reynolds numbers ($Re_p > 10$), multi-particle wake interactions enhance transfer rates, captured by the **Chilton–Colburn $j$-factor analogy** ($j_D = j_H$, where $j_D = (\mathrm{Sh}/(Re_p Sc^{1/3}))$ and $j_H = (\mathrm{Nu}/(Re_p Pr^{1/3}))$, e.g. Thoenes–Kramers or Wakao–Funazkri correlations). Crucially, both correlations show that increasing superficial fluid velocity $u_s$ raises $k_c$ and $h$ roughly as $u_s^{1/2}$ (shifting to $u_s^{0.6}$ in turbulent packed beds)—the physical basis of the classic experimental diagnostic where varying flow rate at constant space time $W/F_{A0}$ detects external film limitations directly!

## Derivation: external Damköhler map, CSTR conversion scaling, and Mears criteria

### 1. External Damköhler number and surface concentration depletion

Consider an isothermal first-order heterogeneous reaction occurring on the exterior of a non-porous (or lumped-pellet) catalyst with surface-area-based rate constant $k_s$ ($\mathrm{m/s}$), so surface reaction flux is $r_s = k_s C_{As}$. At steady state, molar delivery across the external film must equal surface consumption:

$$
k_c\,(C_{Ab} - C_{As}) = k_s\,C_{As}.
$$

Solving explicitly for the unknown surface concentration $C_{As}$ introduces the **external Damköhler number** $\mathrm{Da}_{\mathrm{ext}} = k_s / k_c$ (the dimensionless ratio of intrinsic reaction capacity to external mass-transfer capacity):

$$
C_{As} = \frac{C_{Ab}}{1 + k_s / k_c} = \frac{C_{Ab}}{1 + \mathrm{Da}_{\mathrm{ext}}}.
$$

Consequently, the observed surface reaction flux equals the ideal film-free rate $k_s C_{Ab}$ attenuated by the **external effectiveness factor** $\eta_{\mathrm{ext}}$:

$$
r_{\mathrm{obs}} = k_s C_{As} = \frac{k_s C_{Ab}}{1 + \mathrm{Da}_{\mathrm{ext}}} = \eta_{\mathrm{ext}}\,k_s C_{Ab}, \qquad \eta_{\mathrm{ext}} = \frac{1}{1 + \mathrm{Da}_{\mathrm{ext}}} = \left(1 + \frac{k_s}{k_c}\right)^{-1}.
$$

Notice the exact structural parallel with an isothermal steady-state first-order continuous stirred-tank reactor (CSTR) of space time $\tau = V / Q$ and reaction rate constant $k$, where molar balance $Q(C_{A0} - C_A) = V k C_A$ defines reactor Damköhler number $\mathrm{Da} = k\tau$ and yields fractional conversion:

$$
X_{\mathrm{CSTR}} = \frac{C_{A0} - C_A}{C_{A0}} = \frac{\mathrm{Da}}{1 + \mathrm{Da}}, \qquad \frac{C_A}{C_{A0}} = \frac{1}{1 + \mathrm{Da}}.
$$

Both systems represent competing first-order transport and reaction rates in series! On a **Damköhler regime map**:
- When $\mathrm{Da}_{\mathrm{ext}} \ll 1$ ($k_s \ll k_c$), $C_{As} \approx C_{Ab}$, $\eta_{\mathrm{ext}} \to 1$, and kinetics control ($r_{\mathrm{obs}} \approx k_s C_{Ab}$, strongly temperature-sensitive with full Arrhenius $E_a$ and independent of fluid velocity $u_s$).
- When $\mathrm{Da}_{\mathrm{ext}} \gg 1$ ($k_s \gg k_c$), $C_{As} \to 0$ and $r_{\mathrm{obs}} \approx k_c C_{Ab}$ becomes **external mass-transfer limited**—completely insensitive to catalyst loading, strongly sensitive to fluid velocity ($\propto u_s^{1/2}$), and weakly sensitive to temperature ($E_{\mathrm{app}} \approx 4$ to $12\ \mathrm{kJ/mol}$, reflecting only fluid diffusivity and viscosity!).

### 2. Observable Mears criterion for external mass transfer

Because intrinsic $k_s$ is unknown during an initial kinetic experiment, Mears (1971) eliminated $k_s$ in favor of the directly measured observed rate $(-r_{\mathrm{obs}})$ ($\mathrm{mol/(kg_{cat}\cdot s)}$) for an $n$-th order reaction. Requiring that the external concentration drop $(C_{Ab} - C_{As})/C_{Ab}$ alters the observed reaction rate by less than $5\%$ gives $n(C_{Ab} - C_{As})/C_{Ab} < 0.05$. For a spherical pellet of radius $R_p$ and particle density $\rho_p$ (external area per pellet volume $a_p = 3/R_p$), film flux balance is $k_c (C_{Ab} - C_{As}) = (R_p/3)\,\rho_p\,(-r_{\mathrm{obs}})$. Substituting into the $5\%$ bound gives $\frac{(-r_{\mathrm{obs}})\rho_p R_p n}{3 k_c C_{Ab}} < 0.05$, or multiplying both sides by $3$ (and noting textbooks often write $\rho_b = (1-\varepsilon)\rho_p$ on a bed-density basis—let us use the explicit standard form $\rho_b$ clearly defined in each step!):

$$
C_M = \frac{(-r_{\mathrm{obs}})\,\rho_b\,R_p\,n}{k_c\,C_{Ab}} < 0.15 \quad (\text{external mass-transfer-free bound}).
$$

Whenever $C_M < 0.15$, external concentration gradients change the observed rate by under $5\%$ and can be neglected safely.

### 3. External film temperature rise and Mears heat-transfer criterion

Now perform the identical steady-state energy balance across the external thermal boundary layer of a spherical pellet (external area $4\pi R_p^2$, mass $\frac{4}{3}\pi R_p^3 \rho_p$) releasing exothermic enthalpy $(-\Delta H_{\mathrm{rxn}}) > 0$:

$$
4\pi R_p^2\,h\,(T_s - T_b) = \frac{4}{3}\pi R_p^3\,\rho_p\,(-r_{\mathrm{obs}})\,(-\Delta H_{\mathrm{rxn}}) \implies \Delta T_{\mathrm{ext}} = T_s - T_b = \frac{(-\Delta H_{\mathrm{rxn}})\,(-r_{\mathrm{obs}})\,\rho_p\,R_p}{3\,h}.
$$

Expanding the Arrhenius rate factor around bulk temperature $T_b$ shows $\frac{k(T_s) - k(T_b)}{k(T_b)} \approx \frac{E_a}{R_g T_b^2}\Delta T_{\mathrm{ext}}$. Requiring that external film heating distorts the observed rate by less than $5\%$ yields the **Mears external heat-transfer criterion** (written equivalently using $\Delta T_{\mathrm{ext}}$ with the $1/3$ spherical geometry factor, requiring $\frac{E_a \Delta T_{\mathrm{ext}}}{R_g T_b^2} < 0.05$, or $3\times$ that group $< 0.15$):

$$
\chi_H = \left|\frac{(-\Delta H_{\mathrm{rxn}})\,(-r_{\mathrm{obs}})\,\rho_p\,R_p\,E_a}{3\,h\,R_g\,T_b^2}\right| < 0.05 \quad \left(\text{strict }5\%\text{ rate bound; } 3\chi_H < 0.15\right).
$$

Why does heat-transfer disguise strike so much earlier than mass-transfer disguise in gas-phase catalysis? Because for gases, thermal and mass diffusivities are comparable ($\mathrm{Le} = Sc/Pr \approx 1$), so $h / k_c \approx \rho_f c_p$, yet typical catalytic reactions have large adiabatic temperature rises and steep Arrhenius sensitivity ($E_a / (R_g T_b) \approx 15$ to $30$). Even a modest $5$ to $10\ \mathrm{K}$ external film temperature rise accelerates the surface rate by $15\%$ to $40\%$ while external concentration depletion remains below $2\%$!

## Fully worked example

Audit external mass and heat transport around synthetic spherical catalyst pellets ($d_p = 4.00\ \mathrm{mm}$, radius $R_p = 0.00200\ \mathrm{m}$, pellet density $\rho_p = 1500\ \mathrm{kg/m^3}$, bulk bed density $\rho_b = 850\ \mathrm{kg/m^3}$) catalyzing a benign first-order gas-phase reaction ($n = 1.0$, $(-\Delta H_{\mathrm{rxn}}) = 60.0\ \mathrm{kJ/mol}$, $E_a = 80.0\ \mathrm{kJ/mol}$) at bulk temperature $T_b = 500.0\ \mathrm{K}$ and bulk concentration $C_{Ab} = 10.0\ \mathrm{mol/m^3}$. Measured steady observed rate is $(-r_{\mathrm{obs}}) = 0.0120\ \mathrm{mol/(kg_{cat}\cdot s)}$. Fluid properties give $Re_p = 64.0$, $Sc = 1.00$, $D_{AB} = 2.00 \times 10^{-5}\ \mathrm{m^2/s}$, and convective heat-transfer coefficient $h = 120.0\ \mathrm{W/(m^2\cdot K)}$.

1. **Frössling Sherwood number and external mass-transfer coefficient $k_c$:**
   $$
   \mathrm{Sh} = 2 + 0.6\,(64.0)^{1/2}\,(1.00)^{1/3} = 2 + 0.6(8.00)(1.00) = 6.80,
   $$
   $$
   k_c = \frac{\mathrm{Sh}\,D_{AB}}{d_p} = \frac{6.80 \times 2.00 \times 10^{-5}\ \mathrm{m^2/s}}{0.00400\ \mathrm{m}} = 0.0340\ \mathrm{m/s}.
   $$
   (Raising velocity to $Re_p = 100.0$ lifts $\mathrm{Sh}$ to $2 + 0.6(10) = 8.00$ and $k_c$ to $0.0400\ \mathrm{m/s}$.)

2. **External Damköhler surface concentration on a high-activity test pellet:**
   If a more active test formulation had intrinsic surface rate constant $k_s = 0.0680\ \mathrm{m/s}$ at $k_c = 0.0340\ \mathrm{m/s}$, then $\mathrm{Da}_{\mathrm{ext}} = 0.0680 / 0.0340 = 2.00$, yielding external effectiveness $\eta_{\mathrm{ext}} = 1/(1 + 2.00) = 0.3333$ and depleted surface concentration
   $$
   C_{As} = \frac{10.0}{1 + 2.00} = 3.333\ \mathrm{mol/m^3}.
   $$

3. **Mears external mass-transfer criterion on the measured run:**
   $$
   C_M = \frac{(-r_{\mathrm{obs}})\,\rho_b\,R_p\,n}{k_c\,C_{Ab}} = \frac{0.0120 \times 850 \times 0.00200 \times 1.0}{0.0340 \times 10.0} = \frac{0.02040}{0.3400} = 0.0600 < 0.15.
   $$
   External mass-transfer resistance is safely negligible ($< 2\%$ rate error)!

4. **External film temperature rise and Mears heat-transfer audit:**
   $$
   \Delta T_{\mathrm{ext}} = \frac{(-\Delta H_{\mathrm{rxn}})\,(-r_{\mathrm{obs}})\,\rho_p\,R_p}{3\,h} = \frac{60{,}000 \times 0.0120 \times 1500 \times 0.00200}{3 \times 120.0} = \frac{2160}{360} = 6.00\ \mathrm{K}.
   $$
   Now compute the dimensionless Arrhenius-weighted film heating index $\chi_H = \frac{E_a \Delta T_{\mathrm{ext}}}{R_g T_b^2}$:
   $$
   \chi_H = \frac{80{,}000 \times 6.00}{8.3145 \times (500.0)^2} = \frac{480{,}000}{2{,}078{,}625} = 0.2309 > 0.15\ (\text{and vastly above }0.05!).
   $$
   Notice the dramatic engineering contrast: although external mass transfer passes the Mears criterion cleanly ($C_M = 0.0600 < 0.15$), a $6.00\ \mathrm{K}$ gas-film temperature jump boosts the Arrhenius rate constant by $\exp(0.2309) - 1 = +26.0\%$! Measuring intrinsic kinetics here requires either diluting the catalyst bed with inert high-conductivity grains (silicon carbide), lowering feed reactant concentration $C_{Ab}$, or increasing recycle mass velocity to raise $h$.

## Regimes, assumptions, and non-operational scope boundaries

The Frössling correlation describes isolated spheres and provides a conservative lower bound for dense packed beds, where interstitial acceleration elevates $k_c$ and $h$ by roughly $1.5\times$ to $2.5\times$ at moderate $Re_p$—yet at very low packed-bed Reynolds numbers ($Re_p < 5$), axial backmixing and channeling can reduce apparent Sherwood numbers *below* the isolated-sphere limit of $2.0$ if dispersion is neglected! Furthermore, the Mears heat criterion assumes radiant transfer between pellets is negligible (valid below roughly $700\ \mathrm{K}$ for millimeter pellets) and neglects steep internal pellet temperature gradients (evaluated separately in Module 5 via the Prater number). All transport correlations and synthetic runs in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) and confer **no industrial reactor design certification, pressure-vessel approval, hazardous chemical procedure, PE stamp, academic credit, or HR credentialing**.
