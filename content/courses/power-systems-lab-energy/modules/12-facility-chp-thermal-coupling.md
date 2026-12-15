# Facility Thermal-Energy Recovery, CHP Cogeneration, and HVAC Coupling

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. First-Law Energy Utilization Factor vs. Second-Law Exergy Efficiency

Facilities requiring simultaneous electricity ($W_e$) and low-to-medium-temperature process or space heat ($Q_h$) waste roughly $60\text{–}68\%$ of primary fuel enthalpy as rejected condenser or exhaust heat when buying grid electricity from central thermal plants and firing separate onsite boilers. Combined Heat and Power (CHP) cogeneration recovers prime-mover exhaust and jacket heat for facility thermal loads.

By the **First Law of Thermodynamics**, total useful energy recovery relative to fuel lower heating value input $Q_{\text{fuel}}$ defines the **Energy Utilization Factor (EUF)**:

$$\eta_{\text{EUF}} = \frac{W_e + Q_h}{Q_{\text{fuel}}}, \qquad R_{\text{P/H}} = \frac{W_e}{Q_h},$$

where $R_{\text{P/H}}$ is the power-to-heat ratio. While $\eta_{\text{EUF}}$ commonly reaches $75\text{–}85\%$, adding electrical work $W_e$ and low-temperature heat $Q_h$ directly treats all joules as thermodynamically equivalent.

The **Second Law of Thermodynamics** distinguishes high-grade electrical work (100% convertible) from finite-temperature heat $Q_h$ delivered at boundary temperature $T_h > T_0$ (ambient dead-state $T_0$ in kelvin) via the Carnot exergy factor $(1 - T_0/T_h)$:

$$\dot{E}_{\text{useful}} = W_e + Q_h \left(1 - \frac{T_0}{T_h}\right), \qquad \eta_{\text{II}} = \frac{\dot{E}_{\text{useful}}}{\dot{E}_{\text{fuel}}}.$$

Notice that recovering $Q_h$ at $360\text{ K}$ ($87^\circ\text{C}$) against $T_0 = 298\text{ K}$ carries only $1 - 298/360 = 17.2\%$ thermodynamic availability per unit of heat, explaining why second-law CHP efficiency $\eta_{\text{II}}$ remains far below $\eta_{\text{EUF}}$.

## 2. Fuel Energy Savings Ratio (FESR) and Chiller/HVAC Coupling

To test whether cogeneration actually saves primary fuel compared with separate generation—say grid central-station electrical efficiency $\eta_{e,\text{ref}}$ and standalone boiler thermal efficiency $\eta_{h,\text{ref}}$—compute the **Fuel Energy Savings Ratio (FESR)**:

$$\text{FESR} = 1 - \frac{Q_{\text{fuel}}}{\dfrac{W_e}{\eta_{e,\text{ref}}} + \dfrac{Q_h}{\eta_{h,\text{ref}}}}.$$

Positive $\text{FESR} > 0$ confirms genuine primary-fuel conservation relative to the stated reference efficiencies.

In laboratory facilities with year-round cooling loads (cleanrooms, server racks, bioreactor jackets), recovered CHP heat $Q_h$ can drive a thermally activated **absorption chiller** with cooling coefficient of performance $\text{COP}_{\text{abs}} = Q_{\text{cool}} / Q_h$ (typically $0.70\text{–}1.20$), displacing an electric vapor-compression chiller with $\text{COP}_e = Q_{\text{cool}} / W_{\text{chiller}}$ (typically $3.5\text{–}5.5$). The net electrical load offset on the microgrid bus is:

$$W_{\text{saved}} = \frac{Q_{\text{cool}}}{\text{COP}_e} = Q_h \left(\frac{\text{COP}_{\text{abs}}}{\text{COP}_e}\right).$$

Comparing $W_{\text{saved}}$ against electrical parasitic pumping power determines whether trigeneration shrinks or enlarges peak electric microgrid demand.

## 3. Worked Example: Cogeneration and Trigeneration Balance (`SynthCHP-12`)

Consider synthetic facility CHP unit `SynthCHP-12` consuming $Q_{\text{fuel}} = 1000\text{ kW}$ to deliver $W_e = 360.0\text{ kW}$ electricity and $Q_h = 440.0\text{ kW}$ hot-water heat at $T_h = 373.0\text{ K}$ ($T_0 = 298.0\text{ K}$). Reference separate generation has $\eta_{e,\text{ref}} = 0.400$ and $\eta_{h,\text{ref}} = 0.850$.

1. **First-law EUF and power-to-heat ratio:**
   $$\eta_{\text{EUF}} = \frac{360.0 + 440.0}{1000} = 0.800 \quad (80.0\%), \qquad R_{\text{P/H}} = \frac{360.0}{440.0} = 0.8182.$$
2. **Second-law useful exergy rate:**
   $$\dot{E}_{\text{useful}} = 360.0 + 440.0\left(1 - \frac{298.0}{373.0}\right) = 360.0 + 88.47 = 448.47\text{ kW}.$$
3. **Fuel Energy Savings Ratio:** Separate fuel required would be $360.0/0.400 + 440.0/0.850 = 900.0 + 517.65 = 1417.65\text{ kW}$, so:
   $$\text{FESR} = 1 - \frac{1000}{1417.65} = 0.2946 \quad (29.46\%\text{ primary fuel savings}).$$
4. **Absorption cooling offset ($\text{COP}_{\text{abs}} = 0.80$, $\text{COP}_e = 4.00$):** Routing $Q_h = 440.0\text{ kW}$ to an absorption chiller yields $Q_{\text{cool}} = 352.0\text{ kW}$, offsetting $W_{\text{saved}} = 352.0 / 4.00 = 88.0\text{ kW}$ of electric chiller demand.

## 4. Modeling Assumptions and Non-Operational Boundaries

Steady-state CHP balances assume continuous coincident thermal and electrical demand (ignoring seasonal thermal dumping when cooling/heating profiles misalign), constant part-load efficiencies, and fuel exergy approximated by LHV. All facility thermal capacities are synthetic teaching models with no boiler code certification, commercial tariff comparison, or plant setpoint recipe.
