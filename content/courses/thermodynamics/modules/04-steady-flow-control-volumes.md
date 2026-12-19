# Steady-Flow Control-Volume First Law: Nozzles, Turbines, Compressors, Throttling, and Heat Exchangers

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical turbomachinery, valve, or process-plant operating claims.

## 1. Conservation of Mass and Energy for Open Control Volumes

Most steady-operating engineering components—turbines, compressors, nozzles, diffusers, heat exchangers, and throttling valves—are modeled as **control volumes** through which fluid streams continuously cross inlet ($i$) and exit ($e$) ports. **Conservation of mass** states that the net rate of mass accumulation equals inflow minus outflow:

$$\frac{\text{d}m_{\text{CV}}}{\text{d}t} = \sum_{\text{in}} \dot{m}_i - \sum_{\text{out}} \dot{m}_e, \qquad \dot{m} = \rho A V = \frac{A V}{v},$$

where $A$ is cross-sectional area, $V$ is average velocity, and $v = 1/\rho$ is specific volume. Under **steady-flow** operation, intensive and extensive properties inside the control volume remain constant in time ($\text{d}m_{\text{CV}}/\text{d}t = 0$, $\text{d}E_{\text{CV}}/\text{d}t = 0$).

Unlike closed systems, flowing streams require **flow work** $P v$ per unit mass to push fluid across the control surface against local pressure. Combining internal energy $u$ and flow work $P v$ yields specific **enthalpy** $h = u + P v$, so total carried energy per unit mass is $h + \frac{1}{2}V^2 + g z$. The **steady-flow energy equation (SFEE)** is therefore:

$$\dot{Q}_{\text{CV}} - \dot{W}_{\text{CV}} = \sum_{\text{out}} \dot{m}_e \left(h_e + \frac{V_e^2}{2} + g z_e\right) - \sum_{\text{in}} \dot{m}_i \left(h_i + \frac{V_i^2}{2} + g z_i\right),$$

where $\dot{Q}_{\text{CV}}$ is net heat rate into the control volume and $\dot{W}_{\text{CV}}$ is net shaft/electrical power delivered **by** the control volume (excluding flow work, which is already absorbed into $h$). Be attentive to unit consistency: when $h$ is in $\text{kJ/kg}$, divide $\frac{1}{2}V^2$ (in $\text{m}^2/\text{s}^2 = \text{J/kg}$) by $1000$ before adding!

## 2. Canonical Steady-Flow Engineering Devices

Each idealized steady-flow component simplifies the SFEE through dominant-term scaling:
1. **Nozzles and Diffusers:** Passive ducts ($\dot{W}_{\text{CV}} = 0$, typically $\dot{Q}_{\text{CV}} \approx 0$ and $\Delta z \approx 0$) that trade enthalpy for kinetic energy. In a nozzle, pressure drops and fluid accelerates ($V_e > V_i$):
   $$h_i + \frac{V_i^2}{2} = h_e + \frac{V_e^2}{2} \implies V_e = \sqrt{V_i^2 + 2(h_i - h_e)}.$$
   In a diffuser, velocity decreases ($V_e < V_i$) to recover pressure ($h_e > h_i$). Note that $V_e = \sqrt{2(h_i - h_e)}$ fails if $V_i$ is non-negligible compared with $V_e$.
2. **Turbines, Compressors, and Pumps:** Work-producing or work-consuming rotating devices where kinetic and potential changes are usually small compared with $\Delta h$ ($\Delta ke \approx \Delta pe \approx 0$). For a single-stream adiabatic turbine ($\dot{Q} \approx 0$):
   $$\dot{W}_t = \dot{m}(h_1 - h_2) > 0.$$
   For an adiabatic compressor or pump, work enters the fluid ($\dot{W}_{\text{in}} = -\dot{W}_{\text{CV}} = \dot{m}(h_2 - h_1) > 0$). For an incompressible liquid pump ($\Delta u \approx 0$ isothermally/adiabatically reversibly), $h_2 - h_1 \approx v(P_2 - P_1)$.
3. **Throttling Valves and Capillary Restrictions:** Devices producing a sharp pressure drop without shaft work ($\dot{W}_{\text{CV}} = 0$), with negligible heat loss ($\dot{Q} \approx 0$) across a short length, and small net $\Delta ke$:
   $$h_2 = h_1 \quad \text{(isenthalpic expansion)}.$$
   Because $h = h(T)$ for an ideal gas, throttling an ideal gas leaves temperature unchanged ($T_2 = T_1$), whereas throttling a saturated liquid or real gas can drop temperature sharply (Joule–Thomson cooling and two-phase flashing).
4. **Heat Exchangers and Mixing Chambers:** Zero shaft work ($\dot{W}_{\text{CV}} = 0$), negligible $\Delta ke$ and $\Delta pe$. In a well-insulated shell-and-tube heat exchanger where streams do not mix, overall energy conservation equates hot-stream enthalpy drop to cold-stream enthalpy rise:
   $$\dot{m}_{\text{hot}}(h_{h,\text{in}} - h_{h,\text{out}}) = \dot{m}_{\text{cold}}(h_{c,\text{out}} - h_{c,\text{in}}).$$
   In an open direct-contact mixing chamber (such as a feedwater heater), both mass and energy balances sum across all inlets: $\dot{m}_3 = \dot{m}_1 + \dot{m}_2$ and $\dot{m}_3 h_3 = \dot{m}_1 h_1 + \dot{m}_2 h_2$.

## 3. Worked Example: Coupled Synthetic Nozzle and Mixing Chamber

A synthetic vapor stream `SynthStream-4` enters a steady adiabatic nozzle at $P_1 = 800.0\text{ kPa}$, $h_1 = 3020.0\text{ kJ/kg}$, and $V_1 = 40.0\text{ m/s}$ with mass flow $\dot{m} = 2.50\text{ kg/s}$. At the nozzle exit, $P_2 = 300.0\text{ kPa}$ and $h_2 = 2780.0\text{ kJ/kg}$ ($v_2 = 0.650\text{ m}^3/\text{kg}$).

1. **Nozzle exit velocity:** Convert kinetic energy terms to $\text{kJ/kg}$ by dividing by $1000$:
   $$\frac{V_1^2}{2000} = \frac{40.0^2}{2000} = 0.800\text{ kJ/kg}.$$
   Then:
   $$\frac{V_2^2}{2000} = (h_1 - h_2) + \frac{V_1^2}{2000} = (3020.0 - 2780.0) + 0.800 = 240.80\text{ kJ/kg},$$
   giving $V_2 = \sqrt{2000 \times 240.80} = 694.0\text{ m/s}$.
2. **Required exit cross-sectional area:**
   $$A_2 = \frac{\dot{m} v_2}{V_2} = \frac{2.50 \times 0.650}{694.0} = 2.3415 \times 10^{-3}\text{ m}^2 = 23.42\text{ cm}^2.$$
3. **Separate Mixing Chamber Check:** Suppose an insulated mixing chamber combines $\dot{m}_A = 1.80\text{ kg/s}$ at $h_A = 2850.0\text{ kJ/kg}$ with $\dot{m}_B = 1.20\text{ kg/s}$ at $h_B = 420.0\text{ kJ/kg}$ at constant pressure $P = 300.0\text{ kPa}$. Total exit mass flow is $\dot{m}_C = 3.00\text{ kg/s}$, and exit enthalpy is:
   $$h_C = \frac{1.80(2850.0) + 1.20(420.0)}{3.00} = \frac{5130.0 + 504.0}{3.00} = 1878.0\text{ kJ/kg}.$$

## 4. Model Boundaries and Non-Operational Scope

Steady-flow control-volume equations assume time-invariant inlet/exit conditions, uniform 1D stream profiles across ports, negligible transient startup/shutdown storage, and negligible stray casing heat losses unless modeled explicitly. Notice that the First Law alone places **no directional restriction** on energy conversion—a nozzle or throttling valve could run backward in energy-balance accounting without violating energy conservation! The Second Law closes that gap. All fluids and flows above are synthetic teaching inputs with no turbomachinery or plant operating instructions.
