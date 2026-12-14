# Cumulative Synthesis and Model-Identifiability Case Analysis

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant diagnostics, sensor-calibration recipes, or equipment-acceptance claims.

## 1. Coupled First-Law, Second-Law, and Exergy Synthesis Across Multi-Stage Systems

In full thermodynamic systems—such as coupled Brayton–Rankine combined cycles, regenerative vapor loops, or reacting-flow power units—individual component assumptions propagate nonlinearly across the entire flowsheet. Fixing one parameter (for example, raising turbine inlet pressure or shifting dead-state temperature $T_0$) simultaneously alters pump work, exhaust moisture quality, regenerator temperature pinch, entropy generation $\dot{S}_{\text{gen}}$, and Second-Law efficiency $\eta_{II}$.

A rigorous system audit tracks four invariant consistency checks simultaneously:
1. **Mass and species balance:** $\sum \dot{m}_{\text{in}} = \sum \dot{m}_{\text{out}}$ across every node, including extraction fractions $y$ and humidity/condensate streams.
2. **Global First-Law closure:** $\dot{W}_{\text{net}} = \dot{Q}_{\text{in}} - \dot{Q}_{\text{out}} = \sum \dot{W}_t - \sum \dot{W}_{c,p}$, ensuring zero unaccounted energy leakage.
3. **Component-by-component Second-Law admissibility:** Every device must satisfy $\dot{S}_{\text{gen},k} \ge 0$ (and $\dot{X}_{\text{dest},k} = T_0 \dot{S}_{\text{gen},k} \ge 0$) at its own boundary temperatures. A cycle that satisfies global $\eta_{\text{th}} < \eta_{\text{Carnot}}$ can *still* hide an unphysical internal component whose local $\dot{S}_{\text{gen},k} < 0$ (or a heat exchanger crossing pinch $T_{\text{cold,out}} > T_{\text{hot,in}}$)!
4. **Gouy–Stodola reconciliation:** Summed component exergy destruction plus effluent exergy losses must equal total fuel/thermal exergy supplied minus net useful shaft power.

## 2. Model Degeneracy and Experimental Identifiability

Even when a black-box measurement matches a global efficiency or power reading, single-output data frequently leave underlying physical parameters **non-identifiable** (confounded). Consider three classic thermodynamic degeneracies:
- **Heat leak vs. isentropic inefficiency in an adiabatic-assumed turbine:** Measuring only inlet $(h_1, s_1)$, exit temperature $T_2$, and shaft power $\dot{W}_t$ leaves aerodynamic blade friction ($\dot{S}_{\text{gen}} > 0$ at $\dot{Q} = 0$) confounded with unmeasured casing heat loss ($\dot{Q}_{\text{loss}} > 0$ at higher $\eta_T$). Both lower actual shaft work per kilogram; breaking the degeneracy requires measuring *both* exit enthalpy/quality and casing heat flux (or comparing $\dot{W}_t$ directly against $\dot{m}(h_1 - h_2)$!).
- **Combined-cycle efficiency trade-off:** Two different Brayton–Rankine configurations—one with high Brayton $r_p$ and low exhaust $T_4$, and another with moderate $r_p$, higher $T_4$, and a higher-efficiency Rankine bottoming loop—can deliver identical net plant efficiency $\eta_{\text{net}}$ while placing the dominant exergy destruction in completely different components (compressor vs. heat-recovery steam generator).
- **Real-gas $Z$ vs. variable $c_p(T)$:** At moderate pressure, matching measured outlet temperature alone cannot separate compressibility departures from temperature-dependent specific heats unless pressure and enthalpy/density are measured independently.

## 3. Worked Example: Identifiability Audit on a Synthetic Combined-Loop Node (`SynthAudit-15`)

Suppose two competing synthetic models (`Model M1` and `Model M2`) are proposed to explain a steady turbine test yielding $\dot{m} = 3.00\text{ kg/s}$, $h_1 = 3150.0\text{ kJ/kg}$, $s_1 = 6.750\text{ kJ/(kg}\cdot\text{K)}$, $h_{2s} = 2600.0\text{ kJ/kg}$, and measured shaft output $\dot{W}_a = 1320.0\text{ kW}$ at dead state $T_0 = 298.0\text{ K}$:
- **Model M1 (Purely adiabatic, $\dot{Q}_{\text{loss}} = 0$):** Requires $h_{2a} = h_1 - \dot{W}_a / \dot{m} = 3150.0 - 440.0 = 2710.0\text{ kJ/kg}$, corresponding to $\eta_T = 440.0 / 550.0 = 0.800$. If $s_{2a} = 6.990\text{ kJ/(kg}\cdot\text{K)}$, then $\dot{S}_{\text{gen}} = 3.00(6.990 - 6.750) = 0.720\text{ kW/K}$ and $\dot{X}_{\text{dest}} = 298.0(0.720) = 214.56\text{ kW}$.
- **Model M2 (Uninsulated casing heat loss $\dot{Q}_{\text{loss}} = 60.0\text{ kW}$ at $T_b = 420.0\text{ K}$):** To deliver the same $\dot{W}_a = 1320.0\text{ kW}$, fluid enthalpy drop must be $\dot{m}(h_1 - h_{2a}) = 1320.0 + 60.0 = 1380.0\text{ kW}$, giving $h_{2a} = 3150.0 - 460.0 = 2690.0\text{ kJ/kg}$ (higher aerodynamic expansion efficiency $460.0 / 550.0 = 0.8364$!). If exit entropy is $s_{2a} = 6.940\text{ kJ/(kg}\cdot\text{K)}$, then $\dot{S}_{\text{gen}} = 3.00(6.940 - 6.750) - (-60.0/420.0) = 0.570 + 0.1429 = 0.7129\text{ kW/K}$ and $\dot{X}_{\text{dest}} = 212.43\text{ kW}$.

Without an independent exit-enthalpy (or exit-temperature/quality) measurement at state $2$, shaft power $\dot{W}_a = 1320.0\text{ kW}$ alone cannot distinguish `M1` from `M2`! Furthermore, in a broader synthesis check, if an engineer attempted to compute Second-Law efficiency of an *overall* heat engine using $\eta_{\text{th}} / \eta_{\text{Carnot}}$ with variable-temperature combustion products instead of $\dot{W}_{\text{net}} / \dot{X}_{\text{fuel,in}}$, the Carnot ratio based solely on peak $T_{\max}$ would misstate true exergetic utilization.

## 4. Model Boundaries and Non-Operational Scope

All audit balances in this synthesis remain bounded to 0D steady-flow synthetic models under equilibrium state postulates and stipulated dead states $(T_0, P_0)$. Passing algebraic conservation and entropy-non-negativity checks confirms mathematical consistency only; it provides no physical plant commissioning, sensor-calibration procedure, ASME performance-test code compliance, or commercial power-purchase evaluation.
