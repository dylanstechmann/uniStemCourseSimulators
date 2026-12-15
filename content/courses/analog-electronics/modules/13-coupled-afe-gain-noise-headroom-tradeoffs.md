# Coupled Analog Front-End Trade-Offs: Headroom, Gain-Bandwidth, Noise, and Stability

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; coupled analog front-end inequalities represent algebraic design scoping without clinical or commercial release claims.

## 1. Coupled Parameter Dependencies in Two-Stage Analog Front Ends

In a two-stage Miller-compensated sensor analog front end (AFE) configured in non-inverting closed-loop gain $G_{CL} = 1 + R_f / R_1 = 1 / \beta$, adjusting any single bias or passive component ripples simultaneously across bandwidth, slewing, phase margin, noise, and power dissipation:

1. **Gain-Bandwidth vs. Closed-Loop Speed:** Increasing feedback resistor ratio $R_f/R_1$ raises signal gain $G_{CL}$ while compressing closed-loop bandwidth $f_{CL} = \frac{g_{m1}}{2\pi C_c G_{CL}}$.
2. **Compensation Capacitance $C_c$ Coupling:** Increasing $C_c$ separates the dominant pole from the non-dominant output pole $f_{p2} = \frac{g_{m2}}{2\pi C_L}$, raising phase margin $\text{PM} = 90^\circ - \arctan(f_{CL}/f_{p2})$ and lowering total integrated white noise $v_{n,\text{in,rms}} = e_{n,\text{in}}\sqrt{\frac{\pi}{2}f_{CL}}$—yet simultaneously degrades both $f_{CL}$ and slew rate $\text{SR} = I_{\text{tail}} / C_c$.
3. **Bias Current $I_{\text{tail}}$ vs. Power and Headroom:** Increasing $I_{\text{tail}}$ boosts $\text{SR}$ and input transconductance $g_{m1}$ (reducing thermal noise $e_{n,\text{in}} \propto g_{m1}^{-1/2}$), but raises quiescent power $P_Q = V_{DD} I_{Q,\text{total}}$ and increases overdrive $V_{ov}$, shrinking output swing headroom.

## 2. Multi-Constraint Feasibility and Decoupled vs. Tightly Coupled Levers

Because constraints compete, a candidate design can satisfy four metrics while failing a fifth boundary—most commonly losing phase margin under heavy capacitive loading $C_L$ or violating full-power slew margin $f_{\text{FP}} = \text{SR}/(2\pi V_{\text{out,p}})$ at large output swing. Separating decoupled levers from coupled levers prevents trial-and-error redesign:

- **Decoupled output-stage lever ($g_{m2}$):** Raising second-stage transconductance $g_{m2}$ pushes $f_{p2} = g_{m2}/(2\pi C_L)$ upward and directly restores phase margin without altering $f_{CL}$, $\text{SR}$, or input-stage noise $v_{n,\text{in,rms}}$ (at the cost of higher output-branch quiescent current).
- **Tightly coupled compensation lever ($C_c$):** Halving $C_c$ doubles both $f_{CL}$ and $\text{SR}$, increases $v_{n,\text{in,rms}}$ by $\sqrt{2}$, and lowers $\text{PM}$ because $f_{CL}/f_{p2}$ doubles.
- **Feedback attenuation lever ($G_{CL}$):** Lowering $R_f/R_1$ raises $f_{CL}$ proportionally, which simultaneously lowers $\text{PM}$ and raises $v_{n,\text{in,rms}}$ without changing $\text{SR}$.

## 3. Worked Example: Multi-Constraint Scaling on a Synthetic Two-Stage AFE

Consider a synthetic AFE operating from $V_{DD} = 3.30\text{ V}$ with $I_{\text{tail}} = 60.0\text{ }\mu\text{A}$, $g_{m1} = 0.360\text{ mS}$, $C_c = 30.0\text{ pF}$, $C_L = 120\text{ pF}$, $g_{m2} = 1.20\text{ mS}$, $R_1 = 10.0\text{ k}\Omega$, $R_f = 90.0\text{ k}\Omega$ ($G_{CL} = 10.0$), peak swing $V_{\text{out,p}} = 1.50\text{ V}$, $e_{n,\text{in}} = 9.00\text{ nV}/\sqrt{\text{Hz}}$, and $I_{Q,\text{total}} = 2.40\text{ mA}$:

1. **Closed-loop bandwidth and slew limit:** $\text{GBW} = \frac{0.360\text{ mS}}{2\pi(30.0\text{ pF})} = 1.910\text{ MHz}$, so $f_{CL} = 191.0\text{ kHz}$; $\text{SR} = \frac{60.0\text{ }\mu\text{A}}{30.0\text{ pF}} = 2.00\text{ V}/\mu\text{s}$, giving $f_{\text{FP}} = \frac{2.00\times 10^6}{2\pi(1.50)} = 212.2\text{ kHz}$.
2. **Phase margin:** $f_{p2} = \frac{1.20\text{ mS}}{2\pi(120\text{ pF})} = 1.592\text{ MHz}$, so $\text{PM} = 90^\circ - \arctan(191.0 / 1592) = 83.16^\circ$.
3. **Input-referred noise and power:** $v_{n,\text{in,rms}} = 9.00\times 10^{-9}\sqrt{\frac{\pi}{2}(191.0\times 10^3)} = 4.930\text{ }\mu\text{V}$, and $P_Q = 3.30 \times 2.40 = 7.92\text{ mW}$.

## 4. Model Assumptions and Scope Boundaries

These trade-off equations assume ideal Miller zero nulling ($R_z = 1/g_{m2}$), white input-referred noise dominance above $f_{CL}$, and constant small-signal $g_m$ across the peak output swing. Non-linear large-signal settling, supply rejection (PSRR) coupling, and layout mismatch are excluded from this algebraic scoping model.
