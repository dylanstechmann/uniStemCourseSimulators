# CMOS Dynamic Switching, RC Propagation Delay, and Power Dissipation

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. RC Delay Modeling, Propagation Delay, and Contamination Delay

When a CMOS gate switches state, its pull-up or pull-down network charges or discharges the total output load capacitance $C_L = C_{\text{diff}} + C_{\text{wire}} + \sum C_{\text{gate,in}}$ through an effective channel resistance $R_{\text{eff}}$. Modeling the switching transistor as an equivalent linear resistor yields exponential transitions $V_{\text{out}}(t) = V_{DD}(1 - e^{-t/(R_{\text{eff}} C_L)})$ or $V_{DD} e^{-t/(R_{\text{eff}} C_L)}$. The $50\%$-to-$50\%$ propagation delay is therefore:

$$t_{pd} = \ln(2)\,R_{\text{eff}}\,C_L \approx 0.693\,R_{\text{eff}}\,C_L,$$

with asymmetric rising ($t_{pLH}$) and falling ($t_{pHL}$) delays averaged as $t_{pd} = \frac{1}{2}(t_{pLH} + t_{pHL})$. Crucially, timing closure distinguishes two bounds across input patterns and transistor stacking:
- **Propagation delay ($t_{pd}$):** Worst-case (slowest) time from any input crossing $50\%$ until the output reaches its final stable value (e.g., only *one* parallel PMOS branch pulling up against full $C_L$).
- **Contamination delay ($t_{cd}$):** Best-case (fastest) time from an input transition until the output *begins* to change from its prior level (e.g., *all* parallel pull-up transistors turning on simultaneously, cutting effective resistance by $1/k$).

For multi-node RC ladder interconnects or stacked series transistors, the **Elmore delay** approximates the dominant time constant as $\tau_D = \sum_{i} R_{ii}\,C_i$, summing each node capacitance $C_i$ multiplied by the shared path resistance $R_{ii}$ from source to node $i$.

## 2. Logical Effort and Multi-Stage Buffer Optimization

To compare topologies independently of process technology, **logical effort** expresses gate delay in normalized units of $\tau_0 = 3RC_{\text{unit}}$ (the delay of an unloaded minimum inverter):

$$d = f + p = g\,h + p, \qquad g = \frac{C_{\text{in,gate}}}{C_{\text{in,inv}}}, \qquad h = \frac{C_{\text{out}}}{C_{\text{in,gate}}},$$

where $g$ is intrinsic logical effort ($g_{\text{inv}} = 1$; for symmetric $2:1$ mobility ratio, $g_{\text{NAND2}} = 4/3$, $g_{\text{NOR2}} = 5/3$), $h$ is electrical fan-out effort, and $p$ is parasitic self-loading delay. Across an $N$-stage path with total branching effort $B = \prod b_i$, total path effort is $F = G B H$. Path delay is minimized when every stage carries equal stage effort $\hat{f} = F^{1/N}$, giving minimum normalized delay $D_{\min} = N F^{1/N} + \sum p_i$. Driving large capacitive loads ($H \gg 1$) therefore favors chains of stages with stage effort $\hat{f} \approx 3.5\text{–}4$ rather than one oversized inverter.

## 3. Dynamic, Short-Circuit, and Static Leakage Power

CMOS power dissipation separates into three physically distinct components:
1. **Dynamic switching power:** Charging $C_L$ from $0$ to $V_{DD}$ draws $C_L V_{DD}^2$ from the supply, storing $\frac{1}{2}C_L V_{DD}^2$ on $C_L$ and dissipating $\frac{1}{2}C_L V_{DD}^2$ in the PMOS network (the remaining $\frac{1}{2}C_L V_{DD}^2$ dissipates in the NMOS during discharge). With activity factor $\alpha \in [0, 1]$ (average full $0\to 1\to 0$ transitions per clock cycle at clock frequency $f$):
   $$P_{\text{dyn}} = \alpha\,C_L\,V_{DD}^2\,f.$$
2. **Short-circuit power:** During nonzero input rise/fall times, both PMOS and NMOS conduct briefly while $V_{Tn} < V_{\text{in}} < V_{DD} - |V_{Tp}|$.
3. **Static leakage power:** Subthreshold channel conduction, gate tunneling, and junction leakage persist even while idle: $P_{\text{stat}} = I_{\text{leak}}\,V_{DD}$.

Lowering $V_{DD}$ yields quadratic dynamic energy savings ($E_{\text{dyn}} \propto V_{DD}^2$) at the cost of increased gate delay ($t_{pd} \propto V_{DD}/(V_{DD}-V_T)^2$), defining an Energy-Delay Product ($\text{EDP} = E \cdot t_{pd}$) trade-off.

## 4. Worked Example: RC Delay, Logical Effort, and Dynamic Power Scaling

Evaluate a synthetic $V_{DD} = 1.20\text{ V}$ CMOS path driving $C_L = 80.0\text{ fF}$ ($8.0 \times 10^{-14}\text{ F}$) at clock frequency $f = 250\text{ MHz}$ and activity factor $\alpha = 0.20$:
1. **RC propagation delay:** If the final driver has effective pull-down resistance $R_{\text{eff}} = 1.50\text{ k}\Omega$, then $t_{pHL} = 0.693 \times 1500 \times 8.0 \times 10^{-14} = 8.316 \times 10^{-11}\text{ s} = 83.2\text{ ps}$.
2. **Dynamic power:** $P_{\text{dyn}} = 0.20 \times (8.0 \times 10^{-14}) \times 1.20^2 \times (250 \times 10^6) = 5.76 \times 10^{-6}\text{ W} = 5.76\text{ }\mu\text{W}$.
3. **Optimal 3-stage buffer chain:** A chain of three inverters ($G = 1, B = 1, \sum p_i = 3.0$) driving $H = C_{\text{load}}/C_{\text{in},1} = 64$ has path effort $F = 64$, optimal stage effort $\hat{f} = 64^{1/3} = 4.0$, and minimum normalized delay $D_{\min} = 3(4.0) + 3.0 = 15.0\,\tau_0$.

## 5. Model Assumptions and Scope Boundaries

First-order RC delay assumes step inputs and constant effective resistance; real slope-dependent delays and velocity-saturated transistor models alter $t_{pd}$ when input rise time exceeds output fall time. Thermal electromigration and foundry SPICE corners are outside this synthetic module.
