# Fixed-Bed Adsorption Dynamics: Equilibrium Isotherms, Mass-Transfer Zone & Bohart–Adams Breakthrough

## Learning aims

Separating dilute solutes, polishing trace catalyst poisons ahead of guard beds, or recovering benign volatile solvents from inert carrier streams cannot be done economically by distillation when relative volatilities are close to unity or concentrations sit in the parts-per-million to low-percent range. Instead, chemical engineers pass the stream through a packed column of porous solid adsorbent (activated carbon, silica gel, polymeric resin, or benign zeolite molecular sieves), creating a transient moving concentration wave—the **Mass-Transfer Zone (MTZ)**—that travels gradually from inlet to outlet until solute **breaks through** into the effluent. This module models fixed-bed adsorption dynamics from first principles: comparing favorable versus unfavorable **Langmuir** and **Freundlich** adsorption equilibria, deriving the exact stoichiometric breakthrough time $t_{\mathrm{st}}$ and **Length of Unused Bed ($\mathrm{LUB}$)** scaling law, solving the **Bohart–Adams / Thomas** logistic breakthrough equation across Bed Volumes ($\mathrm{BV}$), and distinguishing constant-pattern shock waves from spreading proportionate-pattern fronts.

## Equilibrium isotherm curvature and concentration-wave physics

Inside an isothermal fixed bed of length $L$, bulk solid density $\rho_b$, bed voidage $\varepsilon$, and superficial fluid velocity $u_s$ receiving constant feed concentration $C_0$, local solute conservation equates fluid accumulation plus solid uptake to axial convection (neglecting axial dispersion in the sharp-front ideal limit):

$$
\varepsilon \frac{\partial C}{\partial t} + \rho_b \frac{\partial q}{\partial t} + u_s \frac{\partial C}{\partial z} = 0.
$$

Under local equilibrium $q = q^*(C)$, the chain rule $\partial q / \partial t = (dq^*/dC)(\partial C/\partial t)$ immediately gives the **local propagation speed $v_C(C)$** of concentration level $C$ down the column:

$$
v_C(C) = \left(\frac{\partial z}{\partial t}\right)_C = \frac{u_s}{\varepsilon + \rho_b\,(dq^*/dC)}.
$$

Inspect how the equilibrium isotherm slope $dq^*/dC$ governs front shape!
1. **Favorable isotherm ($d^2 q^*/dC^2 < 0$, concave downward):** High concentrations experience a *smaller* slope $dq^*/dC$ than low concentrations, so high-$C$ fluid overtakes low-$C$ fluid—**self-sharpening** the concentration wave into a steep **constant-pattern shock front** whose MTZ width stays fixed regardless of how long the column grows! Both the **Langmuir isotherm** ($q^* = \frac{q_m K_L C}{1 + K_L C}$) and the **Freundlich isotherm** ($q^* = K_F C^{1/n}$ with $1/n < 1$) are favorable.
2. **Unfavorable isotherm ($d^2 q^*/dC^2 > 0$, e.g. Freundlich $1/n > 1$):** High concentrations move more *slowly* than low concentrations, causing the concentration front to stretch continuously in proportion to bed length (**proportionate-pattern spreading**)—which happens automatically during *desorption/regeneration* of a favorable adsorbent unless thermal swing (TSA) or pressure swing (PSA) alters the equilibrium constant!

## Derivation: stoichiometric breakthrough, LUB scaling, and Bohart–Adams logistic curve

### 1. Stoichiometric capacity and Length of Unused Bed (LUB)

Consider an idealized step shock front moving at uniform stoichiometric speed $v_{\mathrm{st}}$ from $z = 0$ to $z = L$ until the entire bed reaches equilibrium solid loading $q_0 = q^*(C_0)$. Integrating the global solute balance up to **stoichiometric breakthrough time $t_{\mathrm{st}}$** (when total entering solute equals total column holdup):

$$
u_s C_0\,t_{\mathrm{st}} = L\left(\varepsilon C_0 + \rho_b q_0\right) \implies t_{\mathrm{st}} = \frac{(\varepsilon C_0 + \rho_b q_0)\,L}{u_s C_0} \approx \frac{\rho_b\,q_0\,L}{u_s\,C_0} \quad (\rho_b q_0 \gg \varepsilon C_0).
$$

Expressing throughput in dimensionless **Bed Volumes** ($\mathrm{BV} = Q t / V_{\mathrm{bed}} = u_s t / L$) removes column dimensions completely: the stoichiometric breakthrough capacity is simply the dimensionless partition capacity ratio $\mathrm{BV}_{\mathrm{st}} = \rho_b q_0 / C_0$!

In reality, finite external film and intraparticle pore diffusion spread the shock front into a finite **Mass-Transfer Zone** of length $L_{\mathrm{MTZ}}$. Operation must halt at the earlier **breakthrough time $t_b$** when effluent concentration reaches a small specification limit (e.g., $C / C_0 = 0.05$). At $t = t_b$, the trailing section of the column behind the MTZ is fully saturated at $q_0$, while the MTZ itself sits only partly loaded (roughly $50\%$ saturated for a symmetric front). Defining the **Length of Unused Bed ($\mathrm{LUB}$)** as the equivalent totally unloaded column length left unused at breakthrough:

$$
\mathrm{LUB} = L\left(1 - \frac{t_b}{t_{\mathrm{st}}}\right) = \frac{L_{\mathrm{MTZ}}}{2}\ (\text{symmetric MTZ}), \qquad f_{\mathrm{util}} = \frac{t_b}{t_{\mathrm{st}}} = 1 - \frac{\mathrm{LUB}}{L}.
$$

Because a favorable constant-pattern MTZ preserves a fixed width $\mathrm{LUB}$ independent of total bed length $L$ (once $L > L_{\mathrm{MTZ}}$), **LUB scale-up** allows engineers to measure $\mathrm{LUB}$ on a short laboratory column and predict breakthrough on a taller bed linearly: $t_b(L) = (\rho_b q_0 / (u_s C_0))(L - \mathrm{LUB})$!

### 2. Bohart–Adams / Thomas analytical logistic breakthrough model

When irreversible or strongly favorable adsorption kinetics follow second-order surface-capacity rate law $\frac{\partial q}{\partial t} = k_{\mathrm{BA}} C (q_0 - q)$ inside a plug-flow fixed bed (neglecting axial dispersion and fluid holdup $\varepsilon C \ll \rho_b q$), solving the coupled hyperbolic PDE pair analytically yields the classic **Bohart–Adams (equivalently Thomas) logistic S-curve**:

$$
\frac{C(t)}{C_0} = \frac{1}{1 + \exp\!\left[\dfrac{k_{\mathrm{BA}}\,\rho_b\,q_0\,L}{u_s} - k_{\mathrm{BA}}\,C_0\,t\right]} = \frac{1}{1 + \exp\!\left[k_{\mathrm{BA}}\,C_0\,(t_{\mathrm{st}} - t)\right]}.
$$

Notice three clean properties directly from this closed-form equation:
1. At $t = t_{\mathrm{st}}$, the exponent vanishes identically and $C(t_{\mathrm{st}}) / C_0 = 0.500$ (exact inflection midpoint!).
2. Rewriting in Bed Volumes with steepness parameter $\beta = k_{\mathrm{BA}} C_0 L / u_s$ ($\mathrm{BV}^{-1}$) yields $C/C_0 = [1 + \exp(\beta(\mathrm{BV}_{50} - \mathrm{BV}))]^{-1}$, symmetric around $\mathrm{BV}_{50}$.
3. Linearizing $\ln\!\left(\frac{C_0}{C} - 1\right) = k_{\mathrm{BA}} C_0 t_{\mathrm{st}} - (k_{\mathrm{BA}} C_0)\,t$ lets engineers extract both kinetic transfer constant $k_{\mathrm{BA}}$ (from slope) and equilibrium capacity $q_0$ (from intercept) cleanly from breakthrough data!

## Fully worked example

Design and evaluate a synthetic benign aqueous-polishing fixed-bed activated-carbon adsorber ($\rho_b = 500.0\ \mathrm{kg/m^3} = 500.0\ \mathrm{g/L}$, bed length $L = 1.20\ \mathrm{m}$, superficial velocity $u_s = 0.00200\ \mathrm{m/s} = 7.20\ \mathrm{m/h}$) removing a benign organic trace solute at feed concentration $C_0 = 50.0\ \mathrm{mg/L}$ ($50.0\ \mathrm{g/m^3}$).

1. **Langmuir vs. Freundlich equilibrium solid loading:**
   - Given Langmuir constants $q_m = 120.0\ \mathrm{mg/g}$ and $K_L = 0.0400\ \mathrm{L/mg}$ at $C_0 = 50.0\ \mathrm{mg/L}$ ($K_L C_0 = 2.00$):
     $$
     q_0 = \frac{120.0 \times 0.0400 \times 50.0}{1 + 0.0400 \times 50.0} = \frac{240.0}{3.00} = 80.0\ \mathrm{mg/g}.
     $$
     (Raising feed concentration to $C_0 = 75.0\ \mathrm{mg/L}$ gives $K_L C_0 = 3.00$ and $q_0 = 120.0(3.00)/4.00 = 90.0\ \mathrm{mg/g}$.)
   - On a comparison Freundlich sorbent ($K_F = 12.0\ (\mathrm{mg/g})(\mathrm{L/mg})^{0.50}$, favorable exponent $1/n = 0.50$) at $C_0 = 64.0\ \mathrm{mg/L}$:
     $$
     q_{\mathrm{Fr}}^* = 12.0 \times (64.0)^{0.50} = 12.0 \times 8.00 = 96.0\ \mathrm{mg/g}.
     $$

2. **Stoichiometric breakthrough time $t_{\mathrm{st}}$ and Bed Volumes $\mathrm{BV}_{\mathrm{st}}$:**
   Check capacity ratio $\rho_b q_0 / C_0 = (500.0\ \mathrm{g/L} \times 80.0\ \mathrm{mg/g}) / (50.0\ \mathrm{mg/L}) = 800.0\ \mathrm{BV}$ (exceeding $\varepsilon \approx 0.40$ by $2000\times$, so void holdup is completely negligible!). With empty-bed contact time $\mathrm{EBCT} = L / u_s = 1.20 / 7.20 = 0.1667\ \mathrm{h}$ ($10.0\ \mathrm{min}$):
   $$
   t_{\mathrm{st}} = \frac{\rho_b\,q_0\,L}{u_s\,C_0} = \frac{500.0 \times 80.0 \times 1.20}{7.20 \times 50.0} = \frac{48{,}000}{360.0} = 133.33\ \mathrm{h}.
   $$

3. **Mass-transfer zone utilization and breakthrough time $t_b$:**
   Suppose the symmetric MTZ width is $L_{\mathrm{MTZ}} = 0.300\ \mathrm{m}$, so $\mathrm{LUB} = 0.150\ \mathrm{m}$ and fractional bed utilization is $f_{\mathrm{util}} = 1 - 0.150/1.20 = 0.8750$ ($87.5\%$). Breakthrough occurs at
   $$
   t_b = 0.8750 \times 133.333 = 116.67\ \mathrm{h}.
   $$

4. **Bohart–Adams effluent concentration fraction at $t = 120.0\ \mathrm{h}$:**
   With rate group $k_{\mathrm{BA}} C_0 = 0.150\ \mathrm{h^{-1}}$ and $t_{\mathrm{st}} = 133.333\ \mathrm{h}$:
   $$
   \frac{C(120.0\ \mathrm{h})}{C_0} = \frac{1}{1 + \exp\,[0.150\,(133.333 - 120.0)]} = \frac{1}{1 + e^{2.000}} = \frac{1}{8.3891} = 0.1192\ (11.92\%).
   $$
   Equivalently, on a smaller bench column with $\mathrm{BV}_{50} = 60.0$ and $\beta = 0.110\ \mathrm{BV}^{-1}$, evaluating $C/C_0$ at $\mathrm{BV} = 40.0, 60.0, 80.0$ yields $0.100$, $0.500$, and $0.900$—tracing the classic symmetric logistic S-curve!

## Regimes, assumptions, and non-operational scope boundaries

LUB scale-up and the Bohart–Adams equation strictly require isothermal plug flow with a **single** favorable adsorbing solute and constant superficial velocity ($u_s$ matched between pilot and scaled beds so film/pore mass-transfer coefficients remain unchanged!). Three phenomena break single-component LUB predictions: (i) **multicomponent competitive displacement ("roll-up")**, where a more strongly adsorbing heavy solute displaces a pre-adsorbed lighter solute off the solid, driving the lighter solute's outlet concentration temporarily *above* its feed concentration ($C/C_0 > 1$!); (ii) **heat of adsorption thermal waves** in concentrated gas-phase PSA/TSA beds, where exothermic adsorption warms the bed, flattens the isotherm, and broadens the MTZ; and (iii) **wall channeling or bed cracking** (diagnosed in Virtual Lab row `AB5`), which causes premature breakthrough independent of intrinsic mass-transfer kinetics. All adsorption curves and parameters in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no industrial adsorber vessel sizing approval, toxic gas filtration certification, PE stamp, academic credit, or HR credentialing**.
