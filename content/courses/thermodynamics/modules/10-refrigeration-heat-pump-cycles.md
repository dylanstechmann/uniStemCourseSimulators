# Refrigeration and Heat Pump Cycles: Vapor-Compression COP, Cascade, and Absorption Boundaries

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no refrigerant-charging, chiller commissioning, or HVAC installation claims.

## 1. Reversed Carnot vs. Practical Vapor-Compression Refrigeration

Reversing a wet-dome Carnot cycle achieves $\text{COP}_{R,\text{rev}} = T_L / (T_H - T_L)$ yet fails mechanically: wet two-phase compression damages valves, and expanding mostly liquid in a tiny turbine recovers negligible shaft work. The **ideal vapor-compression refrigeration cycle (VCRC)** resolves both via four steady-flow steps:
- **1 → 2 (Isentropic compression):** Compresses saturated vapor ($x_1 = 1$, $h_1 = h_g(P_{\text{evap}})$) to superheated vapor at $P_{\text{cond}}$.
- **2 → 3 (Isobaric condensation):** Desuperheats and condenses to saturated liquid ($h_3 = h_f(P_{\text{cond}})$), rejecting $\dot{Q}_H = \dot{m}(h_2 - h_3)$.
- **3 → 4 (Isenthalpic throttling):** Flashes liquid through an expansion valve ($h_4 = h_3$, irreversible $s_4 > s_3$) into a cold two-phase mixture at $P_{\text{evap}}$.
- **4 → 1 (Isobaric evaporation):** Absorbs $\dot{Q}_L = \dot{m}(h_1 - h_4)$ from the refrigerated space.

$$\dot{W}_{\text{in}} = \dot{m}\,(h_2 - h_1), \qquad \text{COP}_R = \frac{h_1 - h_4}{h_2 - h_1}, \qquad \text{COP}_{HP} = \frac{h_2 - h_3}{h_2 - h_1} = \text{COP}_R + 1.$$

In **actual VCRC**, $\eta_C = (h_{2s} - h_1)/(h_{2a} - h_1) < 1$ raises power and $T_{2a}$; slight suction superheat prevents liquid slugging; and condenser subcooling raises $h_1 - h_4$.

## 2. Multi-Stage, Gas-Cycle, and Absorption Architectures

Wide **temperature lift** $(T_{\text{cond}} - T_{\text{evap}})$ drives high pressure ratios ($P_{\text{cond}}/P_{\text{evap}} \gg 8$), excessive discharge $T_{2a}$, and heavy flash losses. Three architectures extend performance:
1. **Two-stage cascade VCRC:** Couples two separate refrigerant loops via an intermediate heat exchanger so each fluid matches its own pressure–temperature range.
2. **Flash-chamber multi-stage VCRC:** Uses one fluid; flashed vapor at $P_{\text{int}}$ bypasses the low-stage compressor and mixes with low-stage discharge before high-stage compression.
3. **Reversed Brayton (gas) refrigeration:** Keeps an ideal gas single-phase (compression → cooling → turbine expansion → heat absorption); lower COP than VCRC at moderate lifts, but lightweight for aircraft and cryogenics.

## 3. First-Principles Derivation

### A. VCRC vs. Carnot Limit and Throttling Expansion Irreversibility

Compare an ideal VCRC (isenthalpic valve $h_4 = h_3$) against a cycle using an isentropic liquid expander ($s_{4s} = s_3$, recovering $w_{\text{exp}} = h_3 - h_{4s} > 0$). Because throttling extracts zero work, $h_4 = h_3 > h_{4s}$ increases evaporator inlet enthalpy by $\Delta h_{\text{flash}} = w_{\text{exp}}$, fixing flash quality and Gouy–Stodola valve exergy destruction:

$$x_4 = \frac{h_3 - h_f(P_{\text{evap}})}{h_{fg}(P_{\text{evap}})}, \qquad s_4 = s_f(P_{\text{evap}}) + x_4\,s_{fg}(P_{\text{evap}}) > s_3, \qquad \dot{X}_{\text{dest,valve}} = T_0\,\dot{m}\,(s_4 - s_3) > 0.$$

Throttling imposes a **double COP penalty**: evaporator cooling falls by $w_{\text{exp}}$ *and* net shaft work rises by $w_{\text{exp}}$ (lost expander assistance):

$$\text{COP}_{R,\text{throttle}} = \frac{q_{L,\text{exp}} - w_{\text{exp}}}{w_c} < \frac{q_{L,\text{exp}}}{w_c - w_{\text{exp}}} = \text{COP}_{R,\text{exp}}.$$

Combining valve loss, compressor irreversibility, and superheat-horn desuperheating gives global cycle entropy generation $\dot{S}_{\text{gen,cycle}} = \dot{Q}_H/T_H - \dot{Q}_L/T_L$, linking COP directly to Second-Law efficiency:

$$\text{COP}_R = \frac{\text{COP}_{R,\text{rev}}}{1 + T_H \dot{S}_{\text{gen,cycle}} / \dot{Q}_L}, \qquad \eta_{II} = \frac{\text{COP}_R}{\text{COP}_{R,\text{rev}}} = \frac{1}{1 + T_H \dot{S}_{\text{gen,cycle}} / \dot{Q}_L}.$$

### B. Two-Stage Cascade Mass-Flow Coupling and Optimal Staging

In a two-stage cascade cycle, lower loop $B$ (mass flow $\dot{m}_B$, evaporating at $P_1 = P_{\text{evap}}$ and rejecting condenser enthalpy drop $h_2 - h_3$ at intermediate temperature) transfers heat into upper loop $A$ (mass flow $\dot{m}_A$, evaporating from $h_8$ to $h_5$ at intermediate pressure and rejecting heat at $P_{\text{cond}}$) across an insulated counterflow cascade heat exchanger ($\dot{W} = 0, \dot{Q}_{\text{ext}} = 0$). Steady-flow First-Law closure directly couples the two mass flows and gives overall cascade COP:

$$\dot{m}_A\,(h_5 - h_8) = \dot{m}_B\,(h_2 - h_3) \implies \frac{\dot{m}_A}{\dot{m}_B} = \frac{h_2 - h_3}{h_5 - h_8}, \qquad \text{COP}_{R,\text{cascade}} = \frac{h_1 - h_4}{(h_2 - h_1) + \frac{h_2 - h_3}{h_5 - h_8}\,(h_6 - h_5)}.$$

Notice that $\dot{m}_A$ strictly exceeds $\dot{m}_B$ whenever loop $B$'s condenser enthalpy drop $(h_2 - h_3)$ exceeds loop $A$'s evaporator latent pickup $(h_5 - h_8)$, because upper loop $A$ must reject *both* the cold-space load $\dot{Q}_L$ and the lower compressor shaft power $\dot{W}_B$. For two ideal-gas or staged vapor stages spanning $P_{\text{evap}}$ to $P_{\text{cond}}$ (or temperatures $T_E$ to $T_0$), minimizing total two-stage compression power equalizes stage pressure ratios (or stage temperature ratios), yielding the geometric-mean staging rule $P_{\text{int}} \approx \sqrt{P_{\text{evap}} P_{\text{cond}}}$ and $T_{\text{int}} \approx \sqrt{T_E T_0}$. Even though the intermediate cascade heat exchanger introduces a finite temperature pinch $\Delta T_{\text{casc}} > 0$ (adding local entropy generation), cutting individual stage pressure ratios and reducing low-temperature flash losses yields substantial net COP gains across deep lifts.

### C. Heat-Driven Absorption Chiller Reversible COP Derivation

An **absorption chiller** replaces mechanical vapor compression with a thermal compressor loop: refrigerant vapor leaving the evaporator dissolves exothermically into a liquid absorbent, is pumped as a dense liquid to high pressure (tiny pump work $\dot{W}_p \approx \dot{m}_{\text{sol}} v_f \Delta P \ll \dot{Q}_G$), and is thermally desorbed in a **generator** supplied with heat $\dot{Q}_G$ at temperature $T_G$, while rejecting combined condenser-plus-absorber heat $\dot{Q}_0$ to ambient $T_0$ and extracting cooling load $\dot{Q}_E$ from $T_E$. Writing steady global First and Second Laws around the entire chiller envelope (neglecting $\dot{W}_p$):

$$\dot{Q}_G + \dot{Q}_E - \dot{Q}_0 = 0 \implies \dot{Q}_0 = \dot{Q}_G + \dot{Q}_E, \qquad \dot{S}_{\text{gen}} = \frac{\dot{Q}_0}{T_0} - \frac{\dot{Q}_G}{T_G} - \frac{\dot{Q}_E}{T_E} \ge 0.$$

Eliminating $\dot{Q}_0 = \dot{Q}_G + \dot{Q}_E$ from the entropy balance and separating $\dot{Q}_E$ and $\dot{Q}_G$ yields:

$$\dot{Q}_E\left(\frac{1}{T_E} - \frac{1}{T_0}\right) \le \dot{Q}_G\left(\frac{1}{T_0} - \frac{1}{T_G}\right) - \dot{S}_{\text{gen}} \implies \dot{Q}_E\left(\frac{T_0 - T_E}{T_E T_0}\right) \le \dot{Q}_G\left(\frac{T_G - T_0}{T_G T_0}\right).$$

Multiplying by $T_0$ and dividing by $\dot{Q}_G$ proves the exact **reversible absorption COP upper bound**:

$$\text{COP}_{\text{abs}} = \frac{\dot{Q}_E}{\dot{Q}_G} \le \left(1 - \frac{T_0}{T_G}\right)\,\left(\frac{T_E}{T_0 - T_E}\right) = \eta_{\text{Carnot}}(T_G, T_0) \times \text{COP}_{R,\text{rev}}(T_E, T_0).$$

Thus a reversible absorption chiller is thermodynamically identical to a Carnot heat engine bridging $(T_G, T_0)$ whose shaft output drives a Carnot refrigerator bridging $(T_E, T_0)$; actual single-effect units reach $\text{COP}_{\text{abs}} \approx 0.6\text{–}0.8$, becoming competitive wherever low-grade waste heat or solar thermal energy replaces expensive shaft electricity.

## Quantitative Scaling & Regime Comparison

| Architecture | Primary Input | Pressure-Ratio Envelope | Dominant Irreversibility | Reversible Ceiling |
| --- | --- | --- | --- | --- |
| Single-stage VCRC | Shaft work $\dot{W}_{\text{in}}$ | $P_c/P_e \lesssim 8$ | Compressor $\eta_C$ + throttling | $T_E / (T_0 - T_E)$ |
| Cascade VCRC | Two shafts $\dot{W}_A + \dot{W}_B$ | Very low $T_E$ ($< 230\text{ K}$) | Cascade HX $\Delta T$ + 2 valves | $T_E / (T_0 - T_E)$ |
| Flash multi-stage | Staged compression | Large lift, single fluid | Vapor mixing + stages | $T_E / (T_0 - T_E)$ |
| Reversed Brayton | Net shaft $\dot{W}_c - \dot{W}_t$ | Wide $\Delta T$, single phase | High gas BWR + $\eta_C, \eta_T$ | $T_E / (T_0 - T_E)$ |
| Absorption chiller | Generator heat $\dot{Q}_G$ | Waste-heat / solar | Mixing + finite $\Delta T$ | $(1 - T_0/T_G)\{T_E/(T_0 - T_E)\}$ |

## 4. Worked Example: Actual Synthetic VCRC and Absorption Bound (`SynthRefrig-10`)

Synthetic refrigerant `SynthRefrig-10` runs in an actual single-stage VCRC at $\dot{m} = 0.0800\text{ kg/s}$ between $P_{\text{evap}} = 0.200\text{ MPa}$ ($263.0\text{ K}$) and $P_{\text{cond}} = 1.00\text{ MPa}$ ($313.0\text{ K}$) with $h_1 = 244.0$, $h_{2s} = 276.0$, $h_3 = h_4 = 106.0\text{ kJ/kg}$, and $\eta_C = 0.800$.

1. **Actual exit enthalpy and compressor power:**
   $$h_{2a} = 244.0 + \frac{276.0 - 244.0}{0.800} = 284.0\text{ kJ/kg}, \qquad \dot{W}_{\text{in}} = 0.0800(284.0 - 244.0) = 3.200\text{ kW}.$$
2. **Cooling capacity, heat rejection, and actual COP:**
   $$\dot{Q}_L = 0.0800(244.0 - 106.0) = 11.04\text{ kW}, \qquad \dot{Q}_H = 0.0800(284.0 - 106.0) = 14.24\text{ kW},$$
   $$\text{COP}_R = \frac{11.04}{3.200} = 3.450, \qquad \text{COP}_{HP} = 4.450 = \text{COP}_R + 1.$$
3. **Carnot ceiling and absorption check:**
   $$\text{COP}_{R,\text{rev}} = \frac{263.0}{313.0 - 263.0} = 5.260, \qquad \eta_{II} = \frac{3.450}{5.260} = 0.6559.$$
   For an ideal absorption chiller with $T_G = 390.0\text{ K}$, $T_0 = 313.0\text{ K}$, $T_E = 263.0\text{ K}$: $\text{COP}_{\text{abs,rev}} = (1 - 313.0/390.0)(5.260) = 1.0385$.

## 5. Model Breakdown & Engineering Confounders

VCRC and absorption models diverge from physical hardware under four confounders:
1. **Finite heat-exchanger pinch:** Internal saturation temperatures sit $5\text{–}15\text{ K}$ wider than space/ambient reservoirs ($T_{\text{evap}} < T_E$, $T_{\text{cond}} > T_0$), cutting actual COP sharply below external Carnot ceilings.
2. **Suction pressure drop and motor heating:** Suction losses lower inlet density $\rho_1$ (cutting $\dot{m}$), while hermetic motor heat superheats suction vapor.
3. **Transcritical gas cooling:** Low-$T_c$ fluids (e.g., $\text{CO}_2$, $T_c \approx 304\text{ K}$) reject heat above $P_c$ without isothermal condensation, requiring optimal high-side pressure tuning.
4. **Frost, lubricant oil, and crystallization:** Evaporator frost adds thermal resistance, circulating oil shifts boiling enthalpy, and salt–water absorption loops face crystallization ceilings.

All working fluid data and capacities above are synthetic teaching inputs; this lesson provides no refrigerant handling, leak-testing, or HVAC equipment installation instructions.
