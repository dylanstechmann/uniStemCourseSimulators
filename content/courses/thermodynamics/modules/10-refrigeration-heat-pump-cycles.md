# Refrigeration and Heat Pump Cycles: Vapor-Compression COP, Cascade, and Absorption Boundaries

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no refrigerant-charging, chiller commissioning, or HVAC installation claims.

## 1. Reversed Carnot vs. Practical Vapor-Compression Refrigeration

Running a Carnot vapor cycle in reverse—isothermal evaporation (4→1), isentropic compression of wet vapor to saturated vapor (1→2), isothermal condensation (2→3), and isentropic turbine expansion (3→4)—maximizes $\text{COP}_{R,\text{rev}} = T_L / (T_H - T_L)$, yet fails mechanically: compressing a two-phase liquid–vapor mixture damages compressor valves, and expanding mostly liquid in a tiny turbine recovers too little work to justify hardware complexity.

The **ideal vapor-compression refrigeration cycle (VCRC)** resolves both obstacles through four steady-flow processes:
- **1 → 2 (Isentropic compression):** Saturated vapor at evaporator pressure $P_{\text{evap}}$ ($x_1 = 1$, $h_1 = h_g(P_{\text{evap}})$) is compressed to condenser pressure $P_{\text{cond}}$, entering the superheated vapor region ($T_2 > T_{\text{sat}}(P_{\text{cond}})$).
- **2 → 3 (Isobaric condensation):** Superheated vapor desuperheats and condenses at $P_{\text{cond}}$ to saturated liquid ($x_3 = 0$, $h_3 = h_f(P_{\text{cond}})$), rejecting $\dot{Q}_H = \dot{m}(h_2 - h_3)$.
- **3 → 4 (Isenthalpic throttling):** Saturated liquid passes through an expansion valve/capillary tube ($h_4 = h_3$), flashing into a cold two-phase mixture at $P_{\text{evap}}$. Note that throttling is inherently **irreversible** ($s_4 > s_3$), destroying exergy and sacrificing work that a turbine would have recovered!
- **4 → 1 (Isobaric evaporation):** Two-phase mixture absorbs $\dot{Q}_L = \dot{m}(h_1 - h_4)$ from the refrigerated space.

For any VCRC (ideal or actual), performance metrics are:

$$\dot{W}_{\text{in}} = \dot{m}(h_2 - h_1), \qquad \text{COP}_R = \frac{\dot{Q}_L}{\dot{W}_{\text{in}}} = \frac{h_1 - h_4}{h_2 - h_1}, \qquad \text{COP}_{HP} = \frac{\dot{Q}_H}{\dot{W}_{\text{in}}} = \frac{h_2 - h_3}{h_2 - h_1} = \text{COP}_R + 1.$$

For **actual vapor-compression cycles**, compressor inefficiency ($\eta_C = (h_{2s} - h_1)/(h_{2a} - h_1) < 1$) increases required work and raises discharge temperature $T_{2a}$; slight evaporator superheat ($T_1 > T_{\text{sat}}(P_{\text{evap}})$) protects against liquid ingestion; and condenser subcooling ($T_3 < T_{\text{sat}}(P_{\text{cond}})$) boosts refrigerating effect $h_1 - h_4$.

## 2. Temperature Lift, Cascade Cycles, and Flash-Chamber Multi-Stage Compression

Because $\text{COP}_R$ falls steeply as **temperature lift** $(T_{\text{cond}} - T_{\text{evap}})$ widens, single-stage compression across very large pressure ratios ($P_{\text{cond}} / P_{\text{evap}} \gg 8$) causes high compressor discharge temperatures, poor volumetric efficiency, and large throttling losses. Two architectural solutions mitigate large lifts:
1. **Cascade refrigeration cycle:** Two separate vapor-compression loops coupled through a counterflow cascade heat exchanger at intermediate pressure/temperature. An energy balance on the adiabatic cascade exchanger links the lower-cycle mass flow $\dot{m}_B$ and upper-cycle mass flow $\dot{m}_A$:
   $$\dot{m}_A (h_{5} - h_{8}) = \dot{m}_B (h_{2} - h_{3}) \implies \frac{\dot{m}_A}{\dot{m}_B} = \frac{h_2 - h_3}{h_5 - h_8},$$
   allowing each loop to use a working fluid matched to its own temperature range, reducing compressor work and throttling exergy loss.
2. **Multi-stage compression with flash chamber:** Uses a single working fluid; saturated vapor flashed at intermediate pressure $P_{\text{int}}$ bypasses the low-pressure stage and mixes with low-stage discharge before high-stage compression.

## 3. Gas-Cycle Refrigeration and Absorption Refrigeration Boundaries

In **reversed Brayton (gas) refrigeration**, an ideal gas remains single-phase throughout (1→2 compression, 2→3 cooling to $T_3$, 3→4 turbine expansion down to low $T_4 < T_{\text{cold}}$, 4→1 heat absorption up to $T_1$). Because specific heats of gases are low and no latent heat is used, gas cycles exhibit lower $\text{COP}_R$ for a given temperature span than VCRC, though they offer light weight and wide temperature reach.

An **absorption refrigeration cycle** replaces most mechanical compressor work with a heat-driven thermal compressor: refrigerant vapor leaving the evaporator is absorbed exothermically into a liquid absorbent, pumped as an incompressible liquid (requiring tiny work $w_p \approx v \Delta P$) to high pressure, and separated thermally in a **generator** heated by a source at $T_{\text{gen}}$ before entering the condenser. Treating the absorption unit as a reversible Carnot heat engine ($T_{\text{gen}} \to T_0$) driving a reversible Carnot refrigerator ($T_L \to T_0$) yields the thermodynamic **reversible absorption COP upper bound** (neglecting tiny pump work):

$$\text{COP}_{\text{abs,rev}} = \left(1 - \frac{T_0}{T_{\text{gen}}}\right)\left(\frac{T_L}{T_0 - T_L}\right) = \frac{T_L (T_{\text{gen}} - T_0)}{T_{\text{gen}}(T_0 - T_L)}.$$

## 4. Worked Example: Actual Synthetic VCRC and Absorption Bound (`SynthRefrig-10`)

A synthetic refrigerant `SynthRefrig-10` operates in an actual single-stage VCRC at $\dot{m} = 0.0800\text{ kg/s}$ between $P_{\text{evap}} = 0.200\text{ MPa}$ ($T_{\text{evap}} = 263.0\text{ K}$) and $P_{\text{cond}} = 1.00\text{ MPa}$ ($T_{\text{cond}} = 313.0\text{ K}$). State enthalpies are: $h_1 = 244.0\text{ kJ/kg}$ (saturated vapor at $P_{\text{evap}}$), $h_{2s} = 276.0\text{ kJ/kg}$ (isentropic compression to $P_{\text{cond}}$), compressor efficiency $\eta_C = 0.800$, and $h_3 = h_4 = 106.0\text{ kJ/kg}$ (saturated liquid at $P_{\text{cond}}$ throttled to $P_{\text{evap}}$).

1. **Actual compressor exit enthalpy and power input:**
   $$h_{2a} = h_1 + \frac{h_{2s} - h_1}{\eta_C} = 244.0 + \frac{276.0 - 244.0}{0.800} = 244.0 + 40.0 = 284.0\text{ kJ/kg}.$$
   $$\dot{W}_{\text{in}} = 0.0800(284.0 - 244.0) = 3.200\text{ kW}.$$
2. **Cooling capacity, heat rejection, and actual COP:**
   $$\dot{Q}_L = 0.0800(244.0 - 106.0) = 11.04\text{ kW}, \qquad \dot{Q}_H = 0.0800(284.0 - 106.0) = 14.24\text{ kW}.$$
   $$\text{COP}_R = \frac{11.04}{3.200} = 3.450, \qquad \text{COP}_{HP} = \frac{14.24}{3.200} = 4.450 = \text{COP}_R + 1.$$
3. **Carnot ceiling between $263.0\text{ K}$ and $313.0\text{ K}$:**
   $$\text{COP}_{R,\text{rev}} = \frac{263.0}{313.0 - 263.0} = 5.260, \qquad \eta_{II} = \frac{3.450}{5.260} = 0.6559.$$
4. **Absorption bound check:** If an ideal absorption unit instead used a generator at $T_{\text{gen}} = 390.0\text{ K}$ with $T_0 = 313.0\text{ K}$ and $T_L = 263.0\text{ K}$, its maximum possible thermal COP would be $\left(1 - \frac{313.0}{390.0}\right)(5.260) = 0.19744 \times 5.260 = 1.0385$.

## 5. Model Boundaries and Non-Operational Scope

Idealized VCRC models neglect suction/discharge line pressure drops, motor-winding heat transfer into suction gas, oil-miscibility shifts, and finite heat-exchanger pinch differences. All working fluid data and capacities above are synthetic teaching inputs; this lesson provides no refrigerant handling, charging, leak-testing, or HVAC equipment installation instructions.
