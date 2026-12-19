# Exergy (Availability), Reversible Work, Irreversibility, and the Gouy-Stodola Theorem

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant audit, turbine maintenance, or industrial energy-pricing claims.

## 1. Dead State and Physical Exergy

Energy is conserved in every process, yet energy *quality*—maximum useful work extractable as a system equilibrates with its environment—degrades whenever irreversibilities occur. **Exergy** (availability) measures the maximum reversible useful work obtainable by bringing a system or flowing stream to equilibrium with a stipulated **dead state** $(T_0, P_0)$ at rest ($V = 0, z = 0$).

Closed-system expansion against ambient pressure $P_0$ performs useless displacement work $P_0(V_2 - V_1)$; subtracting it defines **useful work** $W_u = W - P_0(V_2 - V_1)$. Combining energy and entropy relative to $(T_0, P_0)$ defines specific **non-flow physical exergy** $\phi$ and **flow exergy** $\psi$:

$$\phi = (u - u_0) + P_0\,(v - v_0) - T_0\,(s - s_0) + \frac{V^2}{2} + g z,$$

$$\psi = (h - h_0) - T_0\,(s - s_0) + \frac{V^2}{2} + g z, \qquad \psi_1 - \psi_2 = (h_1 - h_2) - T_0\,(s_1 - s_2) + \frac{V_1^2 - V_2^2}{2} + g\,(z_1 - z_2).$$

Thermodynamic convexity guarantees $\phi \ge 0$ for every closed state (even cold or evacuated tanks can drive a reversible engine or vacuum motor). By contrast, *flow exergy* $\psi$ can briefly be negative for a sub-ambient-pressure stream ($P < P_0$) near $T_0$, because shaft work is needed to pump it back to $P_0$.

## 2. Second-Law Efficiency ($\eta_{II}$)

**Second-Law efficiency** $\eta_{II}$ benchmarks actual performance against the reversible thermodynamic limit under identical dead-state and boundary tasks:
- **Work-producing device (turbine or heat engine):** $\eta_{II} = \frac{\dot{W}_{u,\text{actual}}}{\dot{W}_{\text{rev}}} = \frac{\dot{W}_{u,\text{actual}}}{\dot{W}_{u,\text{actual}} + \dot{X}_{\text{dest}}} \le 1$, and $\eta_{II,\text{engine}} = \eta_{\text{th}} / \eta_{\text{th,rev}}$.
- **Work-consuming device (compressor or pump):** $\eta_{II} = \frac{\dot{W}_{\text{rev,in}}}{\dot{W}_{\text{actual,in}}} = \frac{\dot{m}(\psi_e - \psi_i)}{\dot{W}_{\text{actual,in}}} \le 1$.
- **Heat exchanger:** $\eta_{II} = \frac{\dot{m}_c(\psi_{c,\text{out}} - \psi_{c,\text{in}})}{\dot{m}_h(\psi_{h,\text{in}} - \psi_{h,\text{out}})} = 1 - \frac{\dot{X}_{\text{dest}}}{\dot{m}_h(\psi_{h,\text{in}} - \psi_{h,\text{out}})}$.

Thus adiabatic throttling valves or finite-$\Delta T$ exchangers achieve $\eta_I = 100\%$ while suffering $\eta_{II} \ll 1$.

## 3. First-Principles Derivation

### A. Closed-System Physical Exergy via Reversible Equilibration to $(T_0, P_0)$

Consider a closed system of mass $m$ evolving from $(U, V, S, KE, PE)$ to dead state $(U_0, V_0, S_0, 0, 0)$ while exchanging heat $Q_0$ solely with the ambient reservoir at $(T_0, P_0)$ and performing total work $W$. First and Second Laws give:

$$Q_0 - W = (U_0 - U) - KE - PE, \qquad S_{\text{gen}} = (S_0 - S) - \frac{Q_0}{T_0} \ge 0.$$

Eliminating $Q_0 = T_0(S_0 - S) - T_0 S_{\text{gen}}$ from the First Law yields:

$$W = (U - U_0) - T_0\,(S - S_0) + KE + PE - T_0 S_{\text{gen}}.$$

Subtracting ambient displacement work $W_{\text{surr}} = P_0(V_0 - V)$ isolates useful shaft work $W_u = W - P_0(V_0 - V)$:

$$W_u = (U - U_0) + P_0\,(V - V_0) - T_0\,(S - S_0) + KE + PE - T_0 S_{\text{gen}}.$$

Maximizing $W_u$ at $S_{\text{gen}} = 0$ and dividing by $m$ proves specific closed-system exergy:

$$\phi \equiv \frac{W_{u,\max}}{m} = (u - u_0) + P_0\,(v - v_0) - T_0\,(s - s_0) + \frac{V^2}{2} + g z.$$

### B. Open-System Flow Exergy and the Gouy–Stodola Theorem

Apply the same elimination to a steady-flow control volume exchanging ambient heat $\dot{Q}_0$ at $T_0$, auxiliary boundary heat $\dot{Q}_k$ at $T_{b,k}$, and useful shaft power $\dot{W}_{u,\text{actual}}$ across streams $\dot{m}_i$ and $\dot{m}_e$:

$$\dot{Q}_0 + \sum_k \dot{Q}_k - \dot{W}_{u,\text{actual}} = \sum_{\text{out}} \dot{m}_e \left(h_e + \frac{V_e^2}{2} + g z_e\right) - \sum_{\text{in}} \dot{m}_i \left(h_i + \frac{V_i^2}{2} + g z_i\right),$$

$$\dot{S}_{\text{gen}} = \sum_{\text{out}} \dot{m}_e s_e - \sum_{\text{in}} \dot{m}_i s_i - \frac{\dot{Q}_0}{T_0} - \sum_k \frac{\dot{Q}_k}{T_{b,k}} \ge 0.$$

Multiplying the entropy balance by $T_0$ and subtracting from the SFEE eliminates $\dot{Q}_0$:

$$\dot{W}_{u,\text{actual}} = \sum_k \left(1 - \frac{T_0}{T_{b,k}}\right)\,\dot{Q}_k + \sum_{\text{in}} \dot{m}_i \left(h_i - T_0 s_i + \frac{V_i^2}{2} + g z_i\right) - \sum_{\text{out}} \dot{m}_e \left(h_e - T_0 s_e + \frac{V_e^2}{2} + g z_e\right) - T_0 \dot{S}_{\text{gen}}.$$

Inserting dead-state reference $(h_0 - T_0 s_0)$ (which cancels by steady mass conservation $\sum \dot{m}_i = \sum \dot{m}_e$) identifies flow exergy $\psi = (h - h_0) - T_0(s - s_0) + V^2/2 + gz$ and **reversible useful power** $\dot{W}_{\text{rev}}$ (at $\dot{S}_{\text{gen}} = 0$):

$$\dot{W}_{\text{rev}} = \sum_k \left(1 - \frac{T_0}{T_{b,k}}\right)\,\dot{Q}_k + \sum_{\text{in}} \dot{m}_i \psi_i - \sum_{\text{out}} \dot{m}_e \psi_e.$$

Subtracting actual power proves the **Gouy–Stodola theorem** and the steady-flow **exergy balance**:

$$\dot{X}_{\text{dest}} \equiv \dot{I} = \dot{W}_{\text{rev}} - \dot{W}_{u,\text{actual}} = T_0\,\dot{S}_{\text{gen}} \ge 0,$$

$$\sum_k \left(1 - \frac{T_0}{T_{b,k}}\right)\,\dot{Q}_k - \dot{W}_{u,\text{actual}} + \sum_{\text{in}} \dot{m}_i \psi_i - \sum_{\text{out}} \dot{m}_e \psi_e - \dot{X}_{\text{dest}} = 0.$$

### C. Physical Interpretation of Flow vs. Non-Flow Exergy, Thermal Carnot Weights, and Ideal-Gas Closed Exergy

Subtracting $\phi$ from $\psi$ yields the exact geometric bridge $\psi - \phi = (h - h_0) - (u - u_0) - P_0(v - v_0) = (P - P_0)\,v$: flow exergy exceeds non-flow exergy by precisely the net reversible flow work $(P - P_0)v$ required to push a flowing stream across a control surface against ambient pressure $P_0$. Each boundary heat rate $\dot{Q}_k$ enters the exergy balance scaled by the dimensionless **Carnot exergy factor** $(1 - T_0 / T_{b,k})$ because an ideal Carnot engine bridging $T_{b,k}$ and $T_0$ converts exactly that fraction of thermal energy into shaft work. When $T_{b,k} > T_0$, heat entering the system carries positive exergy; when $T_{b,k} < T_0$ (sub-ambient refrigeration), $(1 - T_0 / T_{b,k}) < 0$, meaning heat leaking *into* a cold enclosure carries negative exergy (destroying work potential), whereas removing heat *from* the cold space adds exergy.

For a constant-specific-heat ideal gas confined inside a rigid closed vessel at $(T_1, P_1)$ relative to dead state $(T_0, P_0)$, substituting $u - u_0 = c_v(T_1 - T_0)$, $v = R_{\text{spec}} T / P$, and $s - s_0 = c_v \ln(T_1/T_0) + R_{\text{spec}}\ln(v_1/v_0)$ gives an explicit closed-form test of all three non-flow terms:

$$\phi_{\text{ideal}} = c_v\,(T_1 - T_0) + P_0\,(v_1 - v_0) - T_0\left\{c_v \ln\!\left(\frac{T_1}{T_0}\right) + R_{\text{spec}}\ln\!\left(\frac{v_1}{v_0}\right)\right\} \ge 0.$$

Even when $T_1 = T_0$, the mechanical pressure term $P_0(v_1 - v_0) - R_{\text{spec}} T_0 \ln(v_1/v_0) = R_{\text{spec}} T_0 \left\{v_1/v_0 - 1 - \ln(v_1/v_0)\right\}$ remains strictly positive for every $v_1 \neq v_0$ by elementary convexity of $\ln(x) \le x - 1$, proving why both pressurized tanks ($P_1 > P_0$) and vacuum vessels ($P_1 < P_0$) store positive useful work potential.

## Quantitative Scaling & Regime Comparison

| Component / Process | Exergy Supplied | $\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$ | $\eta_I$ | $\eta_{II}$ |
| --- | --- | --- | --- | --- |
| Adiabatic turbine | $\dot{m}(\psi_1 - \psi_2)$ | $T_0 \dot{m}(s_2 - s_1)$ | $\eta_T$ | $\dot{W}_a / \dot{m}(\psi_1 - \psi_2) > \eta_T$ |
| Adiabatic compressor | $\dot{W}_{\text{in}}$ | $T_0 \dot{m}(s_2 - s_1)$ | $\eta_C$ | $\dot{m}(\psi_2 - \psi_1) / \dot{W}_{\text{in}} > \eta_C$ |
| Throttling valve | $\dot{m}\psi_1$ | $T_0 \dot{m}(s_2 - s_1)$ | $100\%$ | $\psi_2 / \psi_1$ (no work produced) |
| Electric heater ($T_b > T_0$) | $\dot{W}_{\text{elec}}$ | $\dot{W}_{\text{elec}}(T_0 / T_b)$ | $\approx 100\%$ | $1 - T_0 / T_b$ (often $< 10\%$) |
| Insulated heat exchanger | $\dot{m}_h |\Delta \psi_h|$ | $T_0\{\dot{m}_h \Delta s_h + \dot{m}_c \Delta s_c\}$ | $\approx 100\%$ | $\dot{m}_c \Delta \psi_c / (\dot{m}_h |\Delta \psi_h|)$ |

## 4. Worked Example: Synthetic Non-Adiabatic Turbine Exergy Balance

Synthetic vapor `SynthVapor-7` enters a steady turbine at $\dot{m} = 4.00\text{ kg/s}$, $h_1 = 3200.0\text{ kJ/kg}$, $s_1 = 6.900\text{ kJ/(kg}\cdot\text{K)}$ and exits at $h_2 = 2650.0\text{ kJ/kg}$, $s_2 = 7.120\text{ kJ/(kg}\cdot\text{K)}$. The turbine delivers $\dot{W}_a = 2120.0\text{ kW}$ while losing $\dot{Q}_{\text{loss}} = 80.0\text{ kW}$ ($\dot{Q}_{\text{CV}} = -80.0\text{ kW}$) at $T_b = 400.0\text{ K}$ into dead state $T_0 = 298.0\text{ K}$.

1. **First-Law check:** $4.00(3200.0 - 2650.0) - 80.0 = 2120.0\text{ kW} = \dot{W}_a$.
2. **Entropy generation and Gouy–Stodola exergy destruction:**
   $$\dot{S}_{\text{gen}} = 4.00(7.120 - 6.900) - \frac{-80.0}{400.0} = 1.080\text{ kW/K}, \qquad \dot{X}_{\text{dest}} = 298.0 \times 1.080 = 321.84\text{ kW}.$$
3. **Stream exergy drop, thermal exergy loss, and $\eta_{II}$:**
   $$\Delta \dot{\Psi} = 4.00\left\{550.0 - 298.0(-0.220)\right\} = 2462.24\text{ kW}, \qquad \dot{X}_{\text{loss},Q} = \left(1 - \frac{298.0}{400.0}\right)(80.0) = 20.40\text{ kW}.$$
   Exact closure holds: $2120.0 + 20.40 + 321.84 = 2462.24\text{ kW}$, giving $\eta_{II} = 2120.0 / 2462.24 = 0.8610$ ($86.10\%$).

## 5. Model Breakdown & Engineering Confounders

Exergy balances misdiagnose systems under four confounders:
1. **Dead-state sensitivity:** Seasonal $T_0$ shifts alter both $\Delta \psi$ and $\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$; always stipulate $(T_0, P_0)$.
2. **Control-surface placement around heat leaks:** Moving the boundary from casing $T_b = 400\text{ K}$ to ambient air $T_0$ converts the $20.40\text{ kW}$ external thermal exergy loss into internal $\dot{X}_{\text{dest}}$ without changing $\dot{W}_a$; audit comparisons must match boundary conventions.
3. **Omitted chemical exergy:** Physical $(\phi, \psi)$ ignores composition differences relative to reference environmental species (required for fuels and exhaust gases).
4. **Inconsistent $\eta_{II}$ conventions:** Transiting exergy ratios ($\dot{X}_{\text{out}}/\dot{X}_{\text{in}}$) versus product/fuel ratios ($\Delta \dot{\Psi}_c / \Delta \dot{\Psi}_h$) yield different numbers for heat exchangers.

All parameters above are synthetic teaching inputs with no turbine design, insulation specification, or industrial audit procedure.
