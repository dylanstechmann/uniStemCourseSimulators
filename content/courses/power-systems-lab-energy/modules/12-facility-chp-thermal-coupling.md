# Facility Thermal-Energy Recovery, CHP Cogeneration, and HVAC Coupling

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Coupled Facility Electrical and Thermal Energy Architecture

Research campuses, hospitals, and industrial laboratories require simultaneous electricity ($\dot{W}_e$) and continuous low-to-medium-temperature thermal energy ($\dot{Q}_h$) for space conditioning, domestic hot water, sterilization, or absorption cooling. Purchasing central-station thermal grid power ($\eta_{e,\text{ref}} \approx 35\text{–}45\%$ delivered after transmission losses) while firing standalone boilers ($\eta_{h,\text{ref}} \approx 80\text{–}90\%$) discards roughly $55\text{–}65\%$ of central-plant fuel enthalpy to ambient cooling towers. Combined Heat and Power (CHP) cogeneration places a prime mover (gas turbine, reciprocating engine, or high-temperature fuel cell) onsite so exhaust and jacket heat serve facility thermal loads directly.

## 2. First-Principles Derivation

### 2.1 First-Law Control-Volume Balance and Energy Utilization Factor (EUF)

Draw a steady-state, steady-flow First-Law control volume enclosing the CHP prime mover and heat-recovery heat exchanger (HRHX). Fuel chemical enthalpy enters at lower-heating-value rate $\dot{Q}_{\text{fuel}} = \dot{m}_f \cdot \text{LHV}$ and partitions into net shaft/electrical work $\dot{W}_e$, useful recovered heat $\dot{Q}_h$, and unrecovered stack/radiation losses $\dot{Q}_{\text{loss}}$:

$$\dot{Q}_{\text{fuel}} = \dot{W}_e + \dot{Q}_h + \dot{Q}_{\text{loss}}.$$

Normalizing each useful stream by fuel input defines electrical efficiency $\eta_e = \dot{W}_e / \dot{Q}_{\text{fuel}}$, thermal recovery efficiency $\eta_h = \dot{Q}_h / \dot{Q}_{\text{fuel}}$, the First-Law **Energy Utilization Factor (EUF)**, and the **power-to-heat ratio** $R_{\text{P/H}}$:

$$\eta_{\text{EUF}} = \frac{\dot{W}_e + \dot{Q}_h}{\dot{Q}_{\text{fuel}}} = \eta_e + \eta_h = 1 - \frac{\dot{Q}_{\text{loss}}}{\dot{Q}_{\text{fuel}}}, \qquad R_{\text{P/H}} = \frac{\dot{W}_e}{\dot{Q}_h} = \frac{\eta_e}{\eta_h}.$$

While $\eta_{\text{EUF}}$ routinely reaches $75\text{–}85\%$, First-Law accounting treats every kilowatt of electrical work and every kilowatt of $85^\circ\text{C}$ hot water identically, masking thermodynamic quality differences.

### 2.2 Fuel Energy Savings Ratio (FESR) and Thermal-Utilization Breakeven

To test rigorously whether a CHP plant conserves primary fuel compared with separate generation (reference grid electrical efficiency $\eta_{e,\text{ref}}$ and standalone boiler efficiency $\eta_{h,\text{ref}}$), compute the separate-generation fuel rate needed to supply identical outputs $(\dot{W}_e, \dot{Q}_h)$:

$$\dot{Q}_{\text{sep}} = \frac{\dot{W}_e}{\eta_{e,\text{ref}}} + \frac{\dot{Q}_h}{\eta_{h,\text{ref}}}.$$

Defining the **Fuel Energy Savings Ratio (FESR)** as the fractional primary-fuel reduction relative to separate generation:

$$\text{FESR} = \frac{\dot{Q}_{\text{sep}} - \dot{Q}_{\text{fuel}}}{\dot{Q}_{\text{sep}}} = 1 - \frac{\dot{Q}_{\text{fuel}}}{\dfrac{\dot{W}_e}{\eta_{e,\text{ref}}} + \dfrac{\dot{Q}_h}{\eta_{h,\text{ref}}}} = 1 - \frac{1}{\dfrac{\eta_e}{\eta_{e,\text{ref}}} + \dfrac{\eta_h}{\eta_{h,\text{ref}}}}.$$

Genuine primary-fuel conservation ($\text{FESR} > 0$) requires the dimensionless efficiency-weighted sum to exceed unity:

$$\frac{\eta_e}{\eta_{e,\text{ref}}} + \frac{\eta_h}{\eta_{h,\text{ref}}} > 1.$$

Crucially, if seasonal cooling or mild weather reduces facility heat demand so part of recoverable exhaust heat must be dumped to ambient, only the *actually utilized* thermal stream $\dot{Q}_{h,\text{used}}$ counts in $\dot{Q}_{\text{sep}}$. Setting $\text{FESR} = 0$ solves directly for the **minimum breakeven utilized thermal load** below which running the CHP plant wastes more primary fuel than separate generation:

$$\frac{\dot{W}_e}{\eta_{e,\text{ref}}} + \frac{\dot{Q}_{h,\text{min}}}{\eta_{h,\text{ref}}} = \dot{Q}_{\text{fuel}} \implies \dot{Q}_{h,\text{min}} = \eta_{h,\text{ref}}\left(\dot{Q}_{\text{fuel}} - \frac{\dot{W}_e}{\eta_{e,\text{ref}}}\right).$$

Notice that as the external grid decarbonizes or transitions to high-efficiency combined-cycle plants ($\eta_{e,\text{ref}}$ rises toward $0.50\text{–}0.55$), $\dot{Q}_{h,\text{min}}$ rises sharply, making thermal-dumping avoidance essential.

### 2.3 Second-Law Carnot Exergy Weighting and Trigeneration Coupling

The Second Law of Thermodynamics measures maximum theoretical reversible work (**exergy** $\dot{E}_x$) extractable relative to an ambient dead-state reservoir at absolute temperature $T_0$ ($\text{K}$). Electrical work is pure ordered energy ($100\%$ exergy), whereas heat $\dot{Q}_h$ delivered across an isothermal boundary at $T_h > T_0$ carries reversible Carnot work potential $(1 - T_0/T_h)$:

$$\dot{E}_{x,\text{useful}} = \dot{W}_e + \dot{Q}_h\left(1 - \frac{T_0}{T_h}\right), \qquad \eta_{\text{II}} = \frac{\dot{E}_{x,\text{useful}}}{\dot{E}_{x,\text{fuel}}}.$$

When recovered heat transfers via a sensible hot-water or thermal-oil loop cooled at constant heat capacity rate $\dot{m} c_p$ from supply temperature $T_{\text{sup}}$ down to return temperature $T_{\text{ret}}$ ($\dot{Q}_h = \dot{m} c_p (T_{\text{sup}} - T_{\text{ret}})$), integrating the differential Carnot factor $d\dot{E}_x = (1 - T_0/T)\,\dot{m} c_p\, dT$ from $T_{\text{ret}}$ to $T_{\text{sup}}$ proves the exact **log-mean thermodynamic average temperature** $T_{\text{lm}}$:

$$\dot{E}_{x,\text{stream}} = \dot{m} c_p\left[(T_{\text{sup}} - T_{\text{ret}}) - T_0\ln\!\left(\frac{T_{\text{sup}}}{T_{\text{ret}}}\right)\right] = \dot{Q}_h\left(1 - \frac{T_0}{T_{\text{lm}}}\right), \qquad T_{\text{lm}} = \frac{T_{\text{sup}} - T_{\text{ret}}}{\ln(T_{\text{sup}}/T_{\text{ret}})}.$$

Because $1 - T_0/T_h$ is only $0.17\text{–}0.25$ for $85\text{–}125^\circ\text{C}$ hot water, second-law efficiency $\eta_{\text{II}}$ stays far closer to $\eta_e$ than to $\eta_{\text{EUF}}$—explaining thermodynamically why sacrificing electrical efficiency merely to chase low-grade heat destroys exergy.

Finally, in facilities with year-round cooling loads (cleanrooms, server rooms, bioreactor jackets), routing $\dot{Q}_h$ to a thermally activated **absorption chiller** ($\text{COP}_{\text{abs}} = \dot{Q}_{\text{cool}}/\dot{Q}_h \approx 0.70\text{–}1.20$) displaces an electric vapor-compression chiller ($\text{COP}_e = \dot{Q}_{\text{cool}}/\dot{W}_{\text{chiller}} \approx 3.5\text{–}5.5$), offsetting electrical microgrid demand by:

$$\dot{W}_{\text{saved}} = \frac{\dot{Q}_{\text{cool}}}{\text{COP}_e} = \dot{Q}_h\left(\frac{\text{COP}_{\text{abs}}}{\text{COP}_e}\right).$$

From a Second-Law perspective, removing heat $\dot{Q}_{\text{cool}}$ from a chilled-water loop at cold temperature $T_c < T_0$ (e.g., $T_c = 280\text{ K}$) adds cooling exergy $\dot{E}_{x,\text{cool}} = \dot{Q}_{\text{cool}}(T_0/T_c - 1)$ to the building, while conserving primary fuel against a separate grid-driven electric chiller requires $\dot{Q}_{\text{fuel}} < (\dot{W}_e + \dot{W}_{\text{saved}})/\eta_{e,\text{ref}}$, or equivalently $\eta_e + \eta_h (\text{COP}_{\text{abs}}/\text{COP}_e) > \eta_{e,\text{ref}}$. Thus thermally driven absorption cooling only saves primary fuel over a high-COP electric chiller when $\dot{Q}_h$ is genuinely recovered waste heat rather than direct fuel firing!

## 3. Quantitative Scaling & Regime Comparison

| CHP Prime Mover / Coupling Mode | Electrical $\eta_e$ | Total $\eta_{\text{EUF}}$ | Power-to-Heat $R_{\text{P/H}}$ | Recovered Heat Temp $T_h$ | Carnot Factor $(1 - T_0/T_h)$ at $298\text{ K}$ |
| --- | --- | --- | --- | --- | --- |
| Reciprocating gas engine | $35\text{–}44\%$ | $75\text{–}85\%$ | $0.7\text{–}1.1$ | $358\text{–}383\text{ K}$ (jacket/HW) | $0.17\text{–}0.22$ (low-grade exergy) |
| Simple-cycle gas turbine + HRSG | $25\text{–}36\%$ | $70\text{–}82\%$ | $0.5\text{–}0.8$ | $450\text{–}550\text{ K}$ (MP steam) | $0.34\text{–}0.46$ (medium-grade exergy) |
| High-temp fuel cell (SOFC/MCFC) | $45\text{–}60\%$ | $75\text{–}85\%$ | $1.5\text{–}2.5$ | $450\text{–}650\text{ K}$ | $0.34\text{–}0.54$ (high $\eta_{\text{II}}$) |
| Microturbine (regenerated) | $25\text{–}32\%$ | $65\text{–}78\%$ | $0.5\text{–}0.7$ | $350\text{–}400\text{ K}$ | $0.15\text{–}0.26$ (compact, lower $\eta_e$) |
| Trigeneration (single-effect abs.) | Same $\eta_e$ | Uses $\dot{Q}_h$ in summer | Shifts $P$ down by $\dot{W}_{\text{saved}}$ | $360\text{–}380\text{ K}$ ($\text{COP}_{\text{abs}} \approx 0.7$) | Avoids thermal dump; offsets electric peak |

## 4. Worked Example: Cogeneration and Trigeneration Balance (`SynthCHP-12`)

Consider synthetic facility CHP unit `SynthCHP-12` consuming $\dot{Q}_{\text{fuel}} = 1000\text{ kW}$ to deliver $\dot{W}_e = 360.0\text{ kW}$ electricity and $\dot{Q}_h = 440.0\text{ kW}$ hot-water heat at $T_h = 373.0\text{ K}$ ($T_0 = 298.0\text{ K}$). Reference separate generation has $\eta_{e,\text{ref}} = 0.400$ and $\eta_{h,\text{ref}} = 0.850$.

1. **First-law EUF and power-to-heat ratio:**
   $$\eta_{\text{EUF}} = \frac{360.0 + 440.0}{1000} = 0.800 \quad (80.0\%), \qquad R_{\text{P/H}} = \frac{360.0}{440.0} = 0.8182.$$
2. **Second-law useful exergy rate (isothermal vs. sensible stream):**
   $$\dot{E}_{x,\text{useful}} = 360.0 + 440.0\left(1 - \frac{298.0}{373.0}\right) = 360.0 + 88.47 = 448.47\text{ kW}.$$
   If instead the $440.0\text{ kW}$ thermal output cools a pressurized hot-water loop sensibly from $T_{\text{sup}} = 373.0\text{ K}$ ($100^\circ\text{C}$) down to $T_{\text{ret}} = 343.0\text{ K}$ ($70^\circ\text{C}$), the log-mean temperature is $T_{\text{lm}} = (373.0 - 343.0)/\ln(373.0/343.0) = 357.79\text{ K}$, reducing thermal exergy from $88.47\text{ kW}$ to $440.0(1 - 298.0/357.79) = 73.53\text{ kW}$ ($\dot{E}_{x,\text{stream,total}} = 433.53\text{ kW}$).
3. **Fuel Energy Savings Ratio and breakeven heat threshold:** Separate fuel required would be $360.0/0.400 + 440.0/0.850 = 900.0 + 517.65 = 1417.65\text{ kW}$, giving:
   $$\text{FESR} = 1 - \frac{1000}{1417.65} = 0.2946 \quad (29.46\%\text{ primary fuel savings}).$$
   Setting $\text{FESR} = 0$ yields $\dot{Q}_{h,\text{min}} = 0.850(1000 - 900.0) = 85.0\text{ kW}$: as long as at least $85.0\text{ kW}$ of recovered heat is utilized, the unit conserves primary fuel against this baseline.
4. **Absorption cooling offset ($\text{COP}_{\text{abs}} = 0.80$, $\text{COP}_e = 4.00$):** Routing $\dot{Q}_h = 440.0\text{ kW}$ to an absorption chiller yields $\dot{Q}_{\text{cool}} = 352.0\text{ kW}$, offsetting $\dot{W}_{\text{saved}} = 352.0 / 4.00 = 88.0\text{ kW}$ of electric chiller demand.

## 5. Model Breakdown & Engineering Confounders

- **Electric-following vs. thermal-following temporal mismatch:** Diurnal and seasonal swings misalign electricity and heat profiles; running electric-following mode without thermal storage dumps heat ($\dot{Q}_{h,\text{used}} < \dot{Q}_{h,\text{min}}$), collapsing FESR and turning CHP into an inefficient standalone generator.
- **Part-load electrical efficiency degradation:** Gas turbines lose electrical efficiency sharply below $60\%$ rated load (roughly $5\text{–}10$ percentage points), while reciprocating engines retain flatter part-load $\eta_e$ but require more maintenance intervals.
- **Absorption chiller parasitic cooling-tower load:** Because single-effect absorption chillers reject $\dot{Q}_{\text{cool}} + \dot{Q}_h \approx 2.4\,\dot{Q}_{\text{cool}}$ to cooling towers (roughly twice a vapor-compression chiller's heat rejection), extra condenser-water pump and fan power partially erodes gross $\dot{W}_{\text{saved}}$.
- **LHV vs. HHV fuel exergy and ambient derating:** Fuel chemical exergy slightly exceeds lower heating value ($\dot{E}_{x,\text{fuel}} \approx 1.04\,\dot{Q}_{\text{LHV}}$ for natural gas), and hot high-altitude ambient air lowers gas-turbine mass flow and shaft output.

All facility thermal capacities are synthetic teaching models with no boiler code certification, electrical licensing, commercial tariff comparison, or plant setpoint recipe.
