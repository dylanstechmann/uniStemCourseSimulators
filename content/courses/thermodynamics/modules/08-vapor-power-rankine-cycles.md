# Vapor Power Cycles: Ideal and Actual Rankine, Superheat, Reheat, and Regeneration

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no boiler firing, turbine startup, or commercial power-plant operating claims.

## 1. Why Vapor Cycles Replace the Carnot Vapor Cycle

Although a **Carnot cycle** operating entirely inside the liquid–vapor saturation dome between $T_H$ and $T_L$ achieves $\eta_{\text{th,rev}} = 1 - T_L/T_H$, it suffers severe practical obstacles: isothermal condensation stops at a wet mixture ($x_4 > 0$) that causes two-phase compression problems in the pump (cavitation and droplet impact), and heat addition cannot exceed the critical temperature without shifting into variable-temperature supercritical heating. The **ideal Rankine cycle** modifies the Carnot loop into four internally reversible steady-flow processes:
- **1 → 2 (Isentropic pump):** Saturated liquid at condenser pressure $P_1$ is compressed to boiler pressure $P_2$. Because liquid specific volume $v_1 = v_f(P_1)$ is tiny, pump work $w_p = h_2 - h_1 \approx v_1(P_2 - P_1)$ is typically less than $1\text{–}3\%$ of turbine work (**low back-work ratio** $\text{BWR} = w_p / w_t \ll 1$).
- **2 → 3 (Isobaric boiler/superheater heat addition):** Compressed liquid heats, vaporizes, and superheats at $P_2$ to turbine inlet state $3$, receiving $q_{\text{in}} = h_3 - h_2$.
- **3 → 4 (Isentropic turbine):** Vapor expands to condenser pressure $P_4 = P_1$, producing $w_t = h_3 - h_4$.
- **4 → 1 (Isobaric condenser heat rejection):** Wet or saturated vapor condenses completely to saturated liquid at $P_1$, rejecting $q_{\text{out}} = h_4 - h_1$.

Net specific work and thermal efficiency are:

$$w_{\text{net}} = w_t - w_p = q_{\text{in}} - q_{\text{out}}, \qquad \eta_{\text{th}} = \frac{w_{\text{net}}}{q_{\text{in}}} = 1 - \frac{h_4 - h_1}{h_3 - h_2}.$$

## 2. Actual Rankine Irreversibilities, Superheating, and Reheat

In an **actual vapor cycle**, turbine and pump irreversibilities degrade net work via isentropic efficiencies $\eta_T = (h_3 - h_{4a})/(h_3 - h_{4s}) < 1$ and $\eta_P = (h_{2s} - h_1)/(h_{2a} - h_1) < 1$. Additionally, finite-$\Delta T$ heat transfer across boiler and condenser walls dominates global exergy destruction, while pipe pressure drops lower turbine inlet pressure below pump discharge pressure.

Raising the **average temperature of heat addition** $T_{\text{avg,in}}$ without increasing condenser pressure improves thermal efficiency:
1. **Lowering condenser pressure $P_{\text{cond}}$:** lowers $T_{\text{sat}}(P_{\text{cond}})$, boosting $\eta_{\text{th}}$ and $w_{\text{net}}$, but lowers turbine exit quality $x_4$, increasing wet-droplet erosion risk in low-pressure stages (typical synthetic modeling bound $x_4 \ge 0.88\text{–}0.90$).
2. **Superheating ($T_3 > T_{\text{sat}}(P_{\text{boiler}})$):** raises both $T_{\text{avg,in}}$ and turbine exit quality $x_4$ simultaneously, constrained only by metallurgical temperature ceilings $T_{\text{max}}$.
3. **Raising boiler pressure $P_{\text{boiler}}$:** raises $T_{\text{avg,in}}$, but at fixed $T_3$, shifts state $4$ leftward toward lower quality $x_4$.
4. **Reheat Rankine cycle:** expands high-pressure steam partially to intermediate pressure $P_{\text{int}}$ (state $4$), returns it to the boiler for isobaric reheating to $T_5$ ($q_{\text{in}} = (h_3 - h_2) + (h_5 - h_4)$), and expands it through a low-pressure turbine to $P_{\text{cond}}$ (state $6$). Reheat sharply raises final exit quality $x_6$ while permitting higher boiler pressures!

## 3. Regeneration with Open and Closed Feedwater Heaters

In a simple Rankine cycle, cold liquid leaving the pump enters the boiler well below $T_{\text{sat}}(P_{\text{boiler}})$, creating large low-temperature heat-addition irreversibility. **Regeneration** extracts a mass fraction $y = \dot{m}_{\text{extract}} / \dot{m}_{\text{total}}$ from an intermediate turbine stage at $P_{\text{extract}}$ to preheat feedwater before the boiler:
- **Open feedwater heater (OFWH):** A direct-contact mixing chamber at $P_{\text{extract}}$ combining extracted vapor (state $6$) and subcooled feedwater (state $2$) into saturated liquid (state $3$, $h_3 = h_f(P_{\text{extract}})$). An energy balance gives the extraction fraction:
  $$y h_6 + (1 - y) h_2 = h_3 \implies y = \frac{h_3 - h_2}{h_6 - h_2}.$$
  Because mixing occurs at one pressure, an OFWH requires a second pump downstream of state $3$ to lift total flow $\dot{m}_{\text{total}}$ to boiler pressure.
- **Closed feedwater heater (CFWH):** A non-mixing shell-and-tube exchanger where feedwater stays at boiler pressure while extracted vapor condenses on the shell side and is either trapped back to a lower-pressure heater or pumped forward.

Note carefully how turbine work and boiler heat change per kilogram of boiler flow: high-pressure turbine stages carry $1\text{ kg/kg}$, while low-pressure stages downstream of extraction carry $(1 - y)\text{ kg/kg}$, so $w_t = (h_5 - h_6) + (1 - y)(h_6 - h_7)$. Regeneration raises $\eta_{\text{th}}$ by elevating $T_{\text{avg,in}}$, though net work *per kilogram of boiler steam* decreases slightly.

## 4. Worked Example: Synthetic Ideal Regenerative Rankine Cycle (`SynthRankine-8`)

Consider an ideal Rankine cycle with one open feedwater heater operating on synthetic vapor properties:
- Boiler pressure $P_4 = 8.00\text{ MPa}$, turbine inlet $h_5 = 3400.0\text{ kJ/kg}$.
- Extraction at $P_6 = 0.800\text{ MPa}$: $h_6 = 2850.0\text{ kJ/kg}$; saturated liquid leaving OFWH at $0.800\text{ MPa}$ has $h_3 = 720.0\text{ kJ/kg}$ and $v_3 = 0.00112\text{ m}^3/\text{kg}$.
- Condenser at $P_1 = 10.0\text{ kPa}$: $h_1 = 192.0\text{ kJ/kg}$, $v_1 = 0.00101\text{ m}^3/\text{kg}$, turbine exhaust $h_7 = 2160.0\text{ kJ/kg}$.

1. **Pump 1 ($1 \to 2$, carrying $1 - y$):**
   $$w_{p1,\text{spec}} = v_1(P_6 - P_1) = 0.00101(800.0 - 10.0) = 0.798\text{ kJ/kg} \implies h_2 = 192.80\text{ kJ/kg}.$$
2. **OFWH extraction fraction $y$:**
   $$y = \frac{h_3 - h_2}{h_6 - h_2} = \frac{720.0 - 192.80}{2850.0 - 192.80} = \frac{527.20}{2657.20} = 0.19840.$$
3. **Pump 2 ($3 \to 4$, carrying full boiler flow $1$):**
   $$w_{p2,\text{spec}} = v_3(P_4 - P_6) = 0.00112(8000.0 - 800.0) = 8.064\text{ kJ/kg} \implies h_4 = 728.06\text{ kJ/kg}.$$
4. **Total turbine work, pump work, boiler heat, and thermal efficiency (per kg boiler steam):**
   $$w_t = (3400.0 - 2850.0) + (1 - 0.19840)(2850.0 - 2160.0) = 550.0 + 553.10 = 1103.10\text{ kJ/kg}.$$
   $$w_{p,\text{total}} = (1 - 0.19840)(0.798) + 8.064 = 0.640 + 8.064 = 8.704\text{ kJ/kg}.$$
   $$w_{\text{net}} = 1103.10 - 8.704 = 1094.40\text{ kJ/kg}, \qquad q_{\text{in}} = h_5 - h_4 = 3400.0 - 728.06 = 2671.94\text{ kJ/kg}.$$
   $$\eta_{\text{th}} = \frac{1094.40}{2671.94} = 0.4096 \text{ (40.96\%)}.$$
   (Without regeneration, the same turbine/condenser states give $q_{\text{in}} = 3400.0 - 200.1 = 3199.9\text{ kJ/kg}$ and $w_{\text{net}} = 1231.9\text{ kJ/kg}$, yielding $\eta_{\text{th}} = 38.50\%$—confirming $+2.46$ percentage-point regeneration gain!)

## 5. Model Boundaries and Non-Operational Scope

Ideal Rankine calculations neglect pipe friction losses, steam-trap subcooling, gland-seal leakage, and finite pinch-point temperature differences in boilers and heaters. All fluid properties above are synthetic teaching inputs; this lesson provides no boiler operation, turbine overspeed protection, or water-chemistry treatment procedures.
