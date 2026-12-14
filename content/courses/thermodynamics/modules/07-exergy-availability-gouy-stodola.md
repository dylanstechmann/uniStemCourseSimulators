# Exergy (Availability), Reversible Work, Irreversibility, and the Gouy-Stodola Theorem

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant audit, turbine maintenance, or industrial energy-pricing claims.

## 1. Dead State and Physical Exergy

Energy is conserved in every process, yet energy *quality*—the maximum useful work extractable as a system equilibrates with its environment—degrades whenever irreversibilities occur. **Exergy** (availability) measures the maximum reversible useful work obtainable by bringing a system or flowing stream into thermodynamic equilibrium with a specified **dead state** $(T_0, P_0)$, where $T_0$ and $P_0$ are the temperature and pressure of the surrounding environment. Once a system reaches $(T_0, P_0)$ at rest ($V = 0, z = 0$), its thermomechanical exergy is zero.

Notice that closed-system expansion against constant ambient pressure $P_0$ performs useless displacement work $P_0(V_2 - V_1)$ that cannot drive a shaft; subtracting this ambient displacement defines **useful work** $W_u = W - P_0(V_2 - V_1)$. Accounting for both energy and entropy balances relative to reservoir $T_0$ yields specific **non-flow (closed-system) physical exergy** $\phi$ and specific **flow (stream) exergy** $\psi$:

$$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \frac{V^2}{2} + g z,$$

$$\psi = (h - h_0) - T_0(s - s_0) + \frac{V^2}{2} + g z.$$

Because flow exergy already includes $(P - P_0)v$ through $h - h_0 = (u - u_0) + Pv - P_0 v_0$, steady-flow exergy changes between inlet $1$ and exit $2$ simplify directly to:

$$\psi_1 - \psi_2 = (h_1 - h_2) - T_0(s_1 - s_2) + \frac{V_1^2 - V_2^2}{2} + g(z_1 - z_2).$$

Wait—can exergy ever be negative? For a closed rigid vessel below ambient pressure or above/below ambient temperature, $\phi \ge 0$ always (any departure from $(T_0, P_0)$ can drive a reversible engine or vacuum motor to extract work!). By contrast, *flow exergy* $\psi$ can momentarily be negative if a flowing stream enters at sub-ambient pressure ($P < P_0$) and near-ambient temperature without kinetic energy, because work would be required to pump that stream back up to $P_0$.

## 2. Reversible Work, Irreversibility, and the Gouy-Stodola Theorem

For a steady-flow control volume exchanging heat rate $\dot{Q}_k$ across boundary temperature $T_{b,k}$ (in addition to heat exchange with the environment at $T_0$), combining the First and Second Laws eliminates $\dot{Q}_0$ and defines the **reversible useful power** $\dot{W}_{\text{rev}}$:

$$\dot{W}_{\text{rev}} = \sum_k \left(1 - \frac{T_0}{T_{b,k}}\right) \dot{Q}_k + \sum_{\text{in}} \dot{m}_i \psi_i - \sum_{\text{out}} \dot{m}_e \psi_e.$$

Each factor $\left(1 - \frac{T_0}{T_{b,k}}\right) \dot{Q}_k$ is the **thermal exergy transfer rate** (the Carnot work potential of heat $\dot{Q}_k$ at boundary temperature $T_{b,k}$). The difference between reversible work and actual useful work is **exergy destruction** $\dot{X}_{\text{dest}}$ (also called **irreversibility** $\dot{I}$). The **Gouy–Stodola theorem** proves that exergy destruction is directly proportional to entropy generation:

$$\dot{X}_{\text{dest}} = \dot{I} = \dot{W}_{\text{rev}} - \dot{W}_{u,\text{actual}} = T_0 \dot{S}_{\text{gen}} \ge 0.$$

In steady-flow devices, the **rate-form exergy balance** is therefore:

$$\sum_k \left(1 - \frac{T_0}{T_{b,k}}\right) \dot{Q}_k - \dot{W}_{u,\text{actual}} + \sum_{\text{in}} \dot{m}_i \psi_i - \sum_{\text{out}} \dot{m}_e \psi_e - \dot{X}_{\text{dest}} = 0.$$

## 3. Second-Law Efficiency ($\eta_{II}$)

First-Law thermal efficiency compares actual energy output against energy input, ignoring temperature level. **Second-Law efficiency** $\eta_{II}$ (exergetic efficiency) compares actual performance against the reversible thermodynamic ideal under the *same* dead state and boundary tasks:
- **Work-producing device (turbine or heat engine):**
  $$\eta_{II} = \frac{\dot{W}_{u,\text{actual}}}{\dot{W}_{\text{rev}}} = \frac{\dot{W}_{u,\text{actual}}}{\dot{W}_{u,\text{actual}} + \dot{X}_{\text{dest}}} \le 1.$$
- **Work-consuming device (compressor or pump):**
  $$\eta_{II} = \frac{\dot{W}_{\text{rev,in}}}{\dot{W}_{\text{actual,in}}} = \frac{\dot{m}(\psi_e - \psi_i)}{\dot{W}_{\text{actual,in}}} \le 1.$$
- **Heat exchanger (hot stream transferring exergy to cold stream):**
  $$\eta_{II} = \frac{\dot{m}_c (\psi_{c,\text{out}} - \psi_{c,\text{in}})}{\dot{m}_h (\psi_{h,\text{in}} - \psi_{h,\text{out}})} = 1 - \frac{\dot{X}_{\text{dest}}}{\dot{m}_h (\psi_{h,\text{in}} - \psi_{h,\text{out}})}.$$

Notice why Second-Law efficiency reveals hidden losses: an adiabatic throttling valve or an uninsulated finite-$\Delta T$ heat exchanger can have $100\%$ First-Law efficiency (zero heat lost to surroundings!) yet destroy massive exergy ($\eta_{II} \ll 1$) because energy degrades across large pressure or temperature drops.

## 4. Worked Example: Synthetic Non-Adiabatic Turbine Exergy Balance

A synthetic steam-like vapor stream `SynthVapor-7` enters a steady turbine at $\dot{m} = 4.00\text{ kg/s}$, $h_1 = 3200.0\text{ kJ/kg}$, $s_1 = 6.900\text{ kJ/(kg}\cdot\text{K)}$ and exits at $h_2 = 2650.0\text{ kJ/kg}$, $s_2 = 7.120\text{ kJ/(kg}\cdot\text{K)}$ (negligible $\Delta ke, \Delta pe$). The turbine delivers shaft power $\dot{W}_a = 2120.0\text{ kW}$ while losing heat $\dot{Q}_{\text{loss}} = 80.0\text{ kW}$ ($\dot{Q}_{\text{CV}} = -80.0\text{ kW}$) across an outer casing boundary at $T_b = 400.0\text{ K}$ into a dead state at $T_0 = 298.0\text{ K}$.

1. **First-Law check:** $\dot{m}(h_1 - h_2) - \dot{Q}_{\text{loss}} = 4.00(3200.0 - 2650.0) - 80.0 = 2200.0 - 80.0 = 2120.0\text{ kW} = \dot{W}_a$ (balanced!).
2. **Entropy generation rate:** Since $\dot{Q}_{\text{CV}} = -80.0\text{ kW}$ leaves at $T_b = 400.0\text{ K}$:
   $$\dot{S}_{\text{gen}} = \dot{m}(s_2 - s_1) - \frac{\dot{Q}_{\text{CV}}}{T_b} = 4.00(7.120 - 6.900) - \frac{-80.0}{400.0} = 0.880 + 0.200 = 1.080\text{ kW/K}.$$
3. **Exergy destruction (Gouy–Stodola):**
   $$\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}} = 298.0 \times 1.080 = 321.84\text{ kW}.$$
4. **Stream exergy drop and Second-Law efficiency:**
   $$\Delta \dot{\Psi} = \dot{m}[(h_1 - h_2) - T_0(s_1 - s_2)] = 4.00[550.0 - 298.0(-0.220)] = 4.00(550.0 + 65.56) = 2462.24\text{ kW}.$$
   Notice the exact reconciliation: $\Delta \dot{\Psi} = \dot{W}_a + \dot{X}_{\text{loss},Q} + \dot{X}_{\text{dest}}$, where thermal exergy carried away by casing heat loss is $(1 - 298.0/400.0)(80.0) = 20.40\text{ kW}$, and $2120.0 + 20.40 + 321.84 = 2462.24\text{ kW}$! Using stream exergy consumed as the reversible potential ($\dot{W}_{\text{rev,stream}} = \Delta \dot{\Psi} = 2462.24\text{ kW}$), $\eta_{II} = 2120.0 / 2462.24 = 0.8610$ ($86.10\%$).

## 5. Model Boundaries and Non-Operational Scope

Exergy values depend strictly on the chosen dead state $(T_0, P_0)$; changing $T_0$ shifts both $\Delta \psi$ and $\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$. Physical exergy omits chemical composition differences unless chemical exergy is added for reacting or mixing streams. All parameters above are synthetic teaching inputs with no turbine design, insulation specification, or industrial audit procedure.
