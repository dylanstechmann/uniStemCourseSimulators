# Reacting Mixtures: Enthalpy of Formation, Adiabatic Flame Temperature, and Combustion Exergy

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no burner-tuning, furnace-firing, or hazardous fuel-handling claims.

## 1. Stoichiometry, Equivalence Ratio, and Enthalpy of Formation

When chemical bonds break and form during reaction, internal energy and enthalpy references can no longer be chosen independently per species. Thermodynamics establishes a common chemical datum: every stable element in its reference phase at standard state ($T_{\text{ref}} = 298.15\text{ K}$, $P_{\text{ref}} = 1\text{ atm} = 101.325\text{ kPa}$) is assigned **enthalpy of formation** $\bar{h}_f^\circ = 0$. The molar enthalpy of any compound at $(T, P)$ on this unified datum is:

$$\bar{h}(T, P) = \bar{h}_f^\circ + \left[\bar{h}(T, P) - \bar{h}(298.15\text{ K}, 1\text{ atm})\right] = \bar{h}_f^\circ + \Delta \bar{h}_{\text{sensible}},$$

where $\Delta \bar{h}_{\text{sensible}} \approx \bar{c}_p(T - 298.15\text{ K})$ under constant-specific-heat ideal-gas approximations.

For hydrocarbon or synthetic fuel oxidation with air (modeled as $21\%\ \text{O}_2$ + $79\%\ \text{N}_2$, i.e., $3.76\text{ mol N}_2$ per $\text{mol O}_2$), the **stoichiometric (theoretical) air** balance supplies just enough $\text{O}_2$ to convert all C to $\text{CO}_2$ and all H to $\text{H}_2\text{O}$. The **air–fuel ratio** ($\text{AF} = m_{\text{air}}/m_{\text{fuel}}$) and **equivalence ratio** ($\Phi = \text{AF}_{\text{stoich}} / \text{AF}_{\text{actual}}$) classify mixtures: $\Phi < 1$ is fuel-lean (excess air), $\Phi = 1$ is stoichiometric, and $\Phi > 1$ is fuel-rich (incomplete combustion).

## 2. Steady-Flow Reacting First Law and Enthalpy of Combustion

Applying the steady-flow energy balance ($\dot{W}_{\text{CV}} = 0$, negligible $\Delta ke, \Delta pe$) across a control volume receiving reactants $(R)$ and exhausting products $(P)$ gives heat transfer per mole of fuel:

$$\bar{q} = \frac{\dot{Q}_{\text{CV}}}{\dot{N}_{\text{fuel}}} = \sum_P n_e \left(\bar{h}_f^\circ + \Delta \bar{h}\right)_e - \sum_R n_i \left(\bar{h}_f^\circ + \Delta \bar{h}\right)_i,$$

where $n_i, n_e$ are stoichiometric coefficients per mole of fuel. When reactants enter and products leave at $298.15\text{ K}$, $\Delta \bar{h} = 0$ and $\bar{q} = \Delta \bar{H}_R^\circ$ is the **enthalpy of combustion** $\bar{h}_c^\circ < 0$ (exothermic heat release). Heating value is its positive magnitude ($\text{HV} = -\bar{h}_c^\circ / M_{\text{fuel}}$): **Higher Heating Value (HHV)** assumes product $\text{H}_2\text{O}$ condenses to liquid ($\bar{h}_{f,\text{H}_2\text{O}(l)}^\circ = -285830\text{ kJ/kmol}$), whereas **Lower Heating Value (LHV)** keeps product $\text{H}_2\text{O}$ as vapor ($\bar{h}_{f,\text{H}_2\text{O}(g)}^\circ = -241820\text{ kJ/kmol}$), differing by $n_{\text{H}_2\text{O}} \bar{h}_{fg,\text{H}_2\text{O}}$.

## 3. Adiabatic Flame Temperature and Second-Law Combustion Exergy

Setting $\dot{Q}_{\text{CV}} = 0$ and $\dot{W}_{\text{CV}} = 0$ in an idealized reactor yields $H_{\text{products}}(T_{\text{ad}}) = H_{\text{reactants}}(T_R)$, defining the **adiabatic flame temperature** $T_{\text{ad}}$—the upper thermodynamic temperature ceiling for complete combustion without heat loss or dissociation. Under constant product molar heat capacities $\bar{c}_{p,e}$:

$$\sum_P n_e \bar{h}_{f,e}^\circ + \left(\sum_P n_e \bar{c}_{p,e}\right)(T_{\text{ad}} - T_{\text{ref}}) = H_{\text{reactants}}(T_R) \implies T_{\text{ad}} = T_{\text{ref}} + \frac{-\Delta H_{\text{comb}}(T_R \to T_{\text{ref}})}{\sum_P n_e \bar{c}_{p,e}}.$$

Adiabatic combustion conserves energy but does **not** conserve exergy. Even with zero heat loss to surroundings ($\dot{Q} = 0$), unconstrained chemical reaction across an irreversible finite affinity generates massive entropy ($\dot{S}_{\text{gen}} > 0$) and destroys exergy ($\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$), typically consuming $20\text{–}35\%$ of fuel chemical exergy before any heat enters a turbine! Evaluating absolute entropy $S_P - S_R$ using third-law molar entropies $\bar{s}^\circ(T) - R_u \ln(y_k P / P_0)$ quantifies reversible work potential $\bar{w}_{\text{rev}} = -\Delta G = -\Delta H + T_0 \Delta S$ and combustion irreversibility $\bar{x}_{\text{dest}} = T_0 \bar{s}_{\text{gen}}$.

## 4. Worked Example: Synthetic Fuel `SynthFuel-13` Adiabatic Flame and Entropy Generation

Consider complete steady-flow combustion of $1.00\text{ kmol}$ of synthetic ideal gas `SynthFuel-13` ($\text{CH}_4$-like stoichiometry: $\text{Fuel} + 2\,\text{O}_2 + 7.52\,\text{N}_2 \to \text{CO}_2 + 2\,\text{H}_2\text{O}(g) + 7.52\,\text{N}_2$) entering at $T_R = T_0 = 298.15\text{ K}$, $P = 101.325\text{ kPa}$. Synthetic property values:
- Enthalpies of formation ($\text{kJ/kmol}$): $\bar{h}_{f,\text{fuel}}^\circ = -75000$, $\bar{h}_{f,\text{CO}_2}^\circ = -393520$, $\bar{h}_{f,\text{H}_2\text{O}(g)}^\circ = -241820$, and $\bar{h}_{f,\text{O}_2}^\circ = \bar{h}_{f,\text{N}_2}^\circ = 0$.
- Effective constant product molar heat capacities ($\text{kJ/(kmol}\cdot\text{K)}$): $\bar{c}_{p,\text{CO}_2} = 54.0$, $\bar{c}_{p,\text{H}_2\text{O}(g)} = 41.0$, $\bar{c}_{p,\text{N}_2} = 33.0$.

1. **Enthalpy of combustion at $298.15\text{ K}$ ($\Delta \bar{H}_R^\circ$):**
   $$H_R = 1(-75000) + 0 = -75000\text{ kJ/kmol fuel},$$
   $$H_P(298.15\text{ K}) = 1(-393520) + 2(-241820) + 0 = -877160\text{ kJ/kmol fuel},$$
   $$\Delta \bar{H}_R^\circ = -877160 - (-75000) = -802160\text{ kJ/kmol fuel} \quad (\text{LHV} = 802160\text{ kJ/kmol fuel}).$$
2. **Product heat capacity sum and adiabatic flame temperature:**
   $$C_{P,\text{total}} = 1(54.0) + 2(41.0) + 7.52(33.0) = 54.0 + 82.0 + 248.16 = 384.16\text{ kJ/(kmol fuel}\cdot\text{K)}.$$
   Setting $H_P(T_{\text{ad}}) = H_R$:
   $$T_{\text{ad}} = 298.15 + \frac{802160}{384.16} = 298.15 + 2088.09 = 2386.2\text{ K}.$$
3. **Second-Law check:** Suppose under these synthetic conditions total molar entropy of adiabatic products at $2386.2\text{ K}$ is $S_P = 2785.0\text{ kJ/(kmol fuel}\cdot\text{K)}$ while reactant entropy at $298.15\text{ K}$ is $S_R = 2050.0\text{ kJ/(kmol fuel}\cdot\text{K)}$. Since the combustor is adiabatic ($\dot{Q} = 0$), entropy generation is $\bar{s}_{\text{gen}} = 2785.0 - 2050.0 = 735.0\text{ kJ/(kmol fuel}\cdot\text{K)}$, destroying exergy $\bar{x}_{\text{dest}} = 298.15 \times 735.0 = 219140\text{ kJ/kmol fuel}$ ($27.3\%$ of LHV!).

## 5. Model Boundaries and Non-Operational Scope

Complete-combustion $T_{\text{ad}}$ calculations neglect high-temperature endothermic dissociation ($\text{CO}_2 \rightleftharpoons \text{CO} + \tfrac{1}{2}\text{O}_2$), which typically lowers peak temperatures by $100\text{–}200\text{ K}$ above $2000\text{ K}$, and assume constant effective $\bar{c}_p$. All thermochemical parameters above are synthetic teaching inputs; no burner design, ignition control, or fuel-handling protocol is supplied.
