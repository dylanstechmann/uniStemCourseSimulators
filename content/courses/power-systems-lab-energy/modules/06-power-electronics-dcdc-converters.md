# Power Electronics I: Non-Isolated DC–DC Converters

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Inductor Volt-Second Balance and Capacitor Charge Balance

Switching DC–DC converters interface PV arrays, battery racks, and DC microgrid buses at high efficiency by toggling power semiconductors at switching frequency $f_s = 1/T_s$ with duty ratio $D \in (0, 1)$, rather than dissipating excess voltage across linear series pass elements.

In periodic steady state over switching period $T_s$, inductor current $i_L(t)$ and capacitor voltage $v_C(t)$ must return to their initial values: $i_L(T_s) = i_L(0)$ and $v_C(T_s) = v_C(0)$. Integrating $v_L = L\,di_L/dt$ and $i_C = C\,dv_C/dt$ over one period yields the two fundamental steady-state conservation laws:

$$\langle v_L \rangle = \frac{1}{T_s}\int_0^{T_s} v_L(t)\,dt = 0 \quad (\text{volt-second balance}),$$
$$\langle i_C \rangle = \frac{1}{T_s}\int_0^{T_s} i_C(t)\,dt = 0 \quad (\text{capacitor charge balance}).$$

Applying the small-ripple approximation (assuming output capacitor voltage ripple $\Delta v_C \ll V_{\text{out}}$) immediately gives the ideal continuous conduction mode (CCM) conversion ratios $M(D) = V_{\text{out}}/V_{\text{in}}$ for the three canonical non-isolated topologies:
- **Buck (step-down):** $V_L = V_{\text{in}} - V_{\text{out}}$ for $DT_s$, and $-V_{\text{out}}$ for $(1-D)T_s \implies M(D) = D$.
- **Boost (step-up):** $V_L = V_{\text{in}}$ for $DT_s$, and $V_{\text{in}} - V_{\text{out}}$ for $(1-D)T_s \implies M(D) = \frac{1}{1 - D}$.
- **Buck–boost (inverting):** $V_L = V_{\text{in}}$ for $DT_s$, and $-V_{\text{out}}$ for $(1-D)T_s \implies M(D) = -\frac{D}{1 - D}$ (magnitude $D/(1-D)$).

Notice that because average input power equals output power in an ideal lossless stage, average currents satisfy $I_{\text{in}} / I_{\text{out}} = M(D)$. In a boost converter, average inductor current equals input current: $I_L = I_{\text{out}} / (1 - D)$, which grows rapidly as $D \to 1$, causing parasitic $I_L^2 R_L$ winding losses to cap practical boost gain around $4\times\text{–}6\times$.

## 2. Ripple Sizing and the CCM/DCM Boundary

During the switch-on interval $DT_s$, inductor current ramps linearly, giving peak-to-peak inductor current ripple $\Delta i_L$:

$$\Delta i_{L,\text{buck}} = \frac{(V_{\text{in}} - V_{\text{out}})D}{f_s L}, \qquad \Delta i_{L,\text{boost}} = \frac{V_{\text{in}} D}{f_s L}.$$

If the diode/synchronous rectifier blocks reverse current, the converter transitions from Continuous Conduction Mode (CCM) to Discontinuous Conduction Mode (DCM) whenever average inductor current falls below half the peak-to-peak ripple: $I_L < \Delta i_L / 2$. Setting $I_L = \Delta i_L / 2$ with resistive load $R = V_{\text{out}} / I_{\text{out}}$ defines the critical boundary inductance $L_{\text{crit}}$:

$$L_{\text{crit,buck}} = \frac{(1 - D)R}{2 f_s}, \qquad L_{\text{crit,boost}} = \frac{D(1 - D)^2 R}{2 f_s}.$$

For output voltage ripple $\Delta v_C$ in CCM:
- In a **buck** converter, the inductor feeds the output node continuously, so the triangle current ripple $\pm \Delta i_L / 2$ integrates into charge $\Delta Q = \frac{1}{2}(T_s/2)(\Delta i_L/2) = \Delta i_L / (8 f_s)$, giving $\Delta v_{C,\text{buck}} = \frac{\Delta i_L}{8 f_s C}$.
- In a **boost** converter, the output diode is off during the entire $DT_s$ interval while the capacitor supplies load current $I_{\text{out}}$ alone, giving larger output ripple $\Delta v_{C,\text{boost}} = \frac{I_{\text{out}} D}{f_s C}$.

## 3. Worked Example: Buck Ripple and Boost Boundary (`SynthDC-6`)

Consider synthetic DC bus converter `SynthDC-6` operating at $f_s = 100.0\text{ kHz}$:

1. **Buck stage ($V_{\text{in}} = 48.0\text{ V} \to V_{\text{out}} = 12.0\text{ V}$, $L = 36.0\ \mu\text{H}$, $C = 50.0\ \mu\text{F}$):**
   Duty ratio is $D = 12.0 / 48.0 = 0.250$. Peak-to-peak inductor ripple is:
   $$\Delta i_L = \frac{(48.0 - 12.0) \times 0.250}{100\times 10^3 \times 36.0\times 10^{-6}} = 2.500\text{ A}.$$
   Capacitor voltage ripple (ideal zero ESR) is $\Delta v_C = \frac{2.500}{8 \times 100\times 10^3 \times 50.0\times 10^{-6}} = 0.0625\text{ V}$ ($62.5\text{ mV}$).
2. **Boost boundary check ($V_{\text{in}} = 24.0\text{ V} \to V_{\text{out}} = 72.0\text{ V}$, $R = 36.0\ \Omega$, $f_s = 60.0\text{ kHz}$):**
   Duty ratio satisfies $1 - D = 24.0/72.0 = 1/3$, so $D = 2/3$. Critical inductance is:
   $$L_{\text{crit}} = \frac{(2/3)(1/3)^2 (36.0)}{2 \times 60{,}000} = 22.22\ \mu\text{H}.$$

## 4. Modeling Assumptions and Non-Operational Boundaries

Idealized volt-second and charge balances omit switch $R_{\text{DS(on)}}$, diode forward drops, capacitor equivalent series resistance ($\Delta v_{\text{ESR}} = \Delta i_L R_{\text{ESR}}$, which often dominates real buck output ripple), core saturation, and switching dead-time. All converter parameters are synthetic teaching values with no PCB layout, gate-drive recipe, or thermal qualification claim.
