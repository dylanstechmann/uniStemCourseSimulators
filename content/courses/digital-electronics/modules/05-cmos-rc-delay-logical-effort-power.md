# CMOS Dynamic Switching, RC Propagation Delay, and Power Dissipation

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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
2. **Short-circuit power:** During nonzero input rise/fall times, both PMOS and NMOS conduct briefly while $V_{tn} < V_{\text{in}} < V_{DD} - |V_{tp}|$.
3. **Static leakage power:** Subthreshold channel conduction, gate tunneling, and junction leakage persist even while idle: $P_{\text{stat}} = I_{\text{leak}}\,V_{DD}$.

Lowering $V_{DD}$ yields quadratic dynamic energy savings ($E_{\text{dyn}} \propto V_{DD}^2$) at the cost of increased gate delay ($t_{pd} \propto V_{DD}/(V_{DD}-V_t)^2$), defining an Energy-Delay Product ($\text{EDP} = E \cdot t_{pd}$) trade-off.

## 4. First-Principles Derivation

### A. Elmore Distributed RC Delay Theorem and Quadratic Wire Scaling

Consider a rooted RC tree driven by a step voltage $V_{DD}\,u(t)$ at node $0$, with grounded node capacitances $C_1, \dots, C_M$ and branch resistances $R_k$. Let $P_i$ denote the unique resistive path from the root to node $i$, and define the **shared path resistance** $R_{i,j} = \sum_{r \in P_i \cap P_j} r$ common to the paths from the root to nodes $i$ and $j$. By KCL, the current charging capacitor $C_k$ is $i_k(t) = C_k \frac{dv_k}{dt}$, and by linear superposition of voltage drops along path $P_{\text{out}}$, the deficit between the supply rail and the output node voltage is:

$$V_{DD} - v_{\text{out}}(t) = \sum_{k=1}^{M} R_{k,\text{out}}\,C_k\,\frac{dv_k(t)}{dt}.$$

Elmore defined the first moment of the impulse response $h(t) = \frac{1}{V_{DD}}\frac{dv_{\text{out}}}{dt}$ as the dominant delay time constant $\tau_D = \int_0^\infty t\,h(t)\,dt$. Integrating by parts with $v_{\text{out}}(0) = 0$ and $v_{\text{out}}(\infty) = V_{DD}$ converts this moment directly into the area above the normalized step response:

$$\tau_D = \int_0^\infty \left(1 - \frac{v_{\text{out}}(t)}{V_{DD}}\right)dt = \frac{1}{V_{DD}}\sum_{k=1}^{M} R_{k,\text{out}}\,C_k \int_0^\infty \frac{dv_k}{dt}\,dt = \sum_{k=1}^{M} R_{k,\text{out}}\,C_k.$$

For a uniform on-chip wire of length $L$, total resistance $R_w = r_0 L$, and total capacitance $C_w = c_0 L$ partitioned into $M$ equal RC ladder segments ($R_k = R_w / M$, $C_k = C_w / M$), the shared resistance to node $k$ along the unbranched chain is $R_{k,\text{out}} = k (R_w / M)$, giving:

$$\tau_{\text{wire}} = \sum_{k=1}^{M} \left(\frac{k R_w}{M}\right)\!\left(\frac{C_w}{M}\right) = \frac{R_w C_w}{M^2}\,\frac{M(M+1)}{2} = \frac{R_w C_w}{2}\!\left(1 + \frac{1}{M}\right) \xrightarrow{M \to \infty} \frac{1}{2}\,r_0 c_0\,L^2.$$

Because distributed RC delay grows **quadratically** with wire length $L^2$, inserting $K$ evenly spaced inverter repeaters breaks a long wire into segments of length $L/K$, transforming total wire delay from $O(L^2)$ down to $K \cdot \bigl(t_{\text{inv}} + \frac{1}{2} r_0 c_0 (L/K)^2\bigr) = O(L)$ at optimal spacing $L_{\text{seg}}^* = \sqrt{2 t_{\text{inv}} / (r_0 c_0)}$.

### B. Sutherland–Sproull Logical Effort Minimization ($D = N F^{1/N} + P$)

Consider an $N$-stage combinational path with stage logical efforts $g_i$, electrical efforts $h_i = C_{\text{out},i}/C_{\text{in},i}$, branching efforts $b_i = (C_{\text{on-path},i} + C_{\text{off-path},i})/C_{\text{on-path},i}$, and parasitic delays $p_i$. Defining stage effort $f_i = g_i h_i$, the product of all $N$ stage efforts telescopes across intermediate gate capacitances:

$$\prod_{i=1}^{N} f_i = \left(\prod_{i=1}^{N} g_i\right)\!\left(\prod_{i=1}^{N} b_i\right)\!\frac{C_{\text{load}}}{C_{\text{in},1}} = G\,B\,H \equiv F.$$

Total normalized path delay is $D = \sum_{i=1}^{N} f_i + P$, where $P = \sum_{i=1}^{N} p_i$ is fixed by gate topology. Minimizing $D$ subject to the product constraint $\prod_{i=1}^{N} f_i = F$ by the AM–GM inequality (or Lagrange multiplier $\mathcal{L} = \sum f_i - \lambda(\sum \ln f_i - \ln F)$ giving $1 - \lambda / f_i = 0$) proves that delay reaches its unique global minimum when every stage bears identical effort:

$$f_1 = f_2 = \dots = f_N = f^* = F^{1/N} \implies D_{\min}(N) = N\,F^{1/N} + P.$$

Once $f^*$ is fixed, working backward from the load fixes every intermediate gate capacitance uniquely via $C_{\text{in},i} = \frac{g_i C_{\text{out},i}}{f^*}$. To optimize the number of stages $N$ (adding $N - n_0$ unit inverters with $g_{\text{inv}} = 1, p_{\text{inv}} \approx 1$), treat $N$ as continuous and differentiate $D_{\min}(N) = N F^{1/N} + (N - n_0) p_{\text{inv}} + P_0$ with respect to $N$, letting $\rho = F^{1/N}$:

$$\frac{dD_{\min}}{dN} = F^{1/N} - \frac{1}{N} F^{1/N} \ln F + p_{\text{inv}} = \rho(1 - \ln \rho) + p_{\text{inv}} = 0.$$

For ideal zero parasitics ($p_{\text{inv}} = 0$), $\ln \rho = 1 \implies \rho^* = e \approx 2.718$; for standard CMOS parasitics ($p_{\text{inv}} = 1$), solving $\rho(\ln \rho - 1) = 1$ yields $\rho^* \approx 3.59$ (often rounded to the engineering rule-of-thumb $f^* \approx 4$, since the delay curve is flat within $15\%$ across $\rho \in [2.4, 6.0]$).

### C. CMOS Dynamic, Short-Circuit, and Subthreshold Leakage Power

During a $0 \to V_{DD}$ charging transition of load $C_L$ through any monotonic PMOS pull-up resistance $R_p(v)$, total energy drawn from the power supply depends strictly on $C_L$ and $V_{DD}$—never on transistor sizing:

$$E_{DD} = \int_0^\infty V_{DD}\,i_{DD}(t)\,dt = V_{DD} \int_0^{V_{DD}} C_L\,dv_{\text{out}} = C_L V_{DD}^2.$$

Because the capacitor stores $\frac{1}{2} C_L V_{DD}^2$ and the subsequent $V_{DD} \to 0$ discharge dissipates that stored energy in the NMOS pull-down, every full switching cycle dissipates exactly $C_L V_{DD}^2$ across the two transistors, yielding $P_{\text{dyn}} = \alpha C_L V_{DD}^2 f$. When the input signal has finite linear rise/fall time $\tau_{\text{rf}}$, both transistors conduct simultaneously across $V_t < V_{\text{in}} < V_{DD} - V_t$; integrating the resulting triangular crowbar current for a matched unloaded inverter ($k_n = k_p = \beta$, $V_{tn} = |V_{tp}| = V_t$) yields Veendrick's short-circuit power formula:

$$P_{\text{sc}} = \frac{\beta}{12}\,(V_{DD} - 2V_t)^3\,\tau_{\text{rf}}\,f.$$

Finally, even when $V_{GS} = 0 < V_t$, thermally excited minority carriers diffuse across the channel barrier, producing exponential **subthreshold leakage** with ideality factor $n \approx 1.3\text{–}1.5$ and thermal voltage $V_T = k_B T / q \approx 25.85\text{ mV}$ at $300\text{ K}$:

$$P_{\text{tot}} = \alpha\,C_L\,V_{DD}^2\,f + P_{\text{sc}} + I_{\text{leak}}\,V_{DD}, \qquad I_{\text{leak}} \approx I_0\left(\frac{W}{L}\right) \exp\!\left(-\frac{V_t}{n V_T}\right).$$

Lowering $V_t$ to preserve switching speed at scaled $V_{DD}$ therefore increases static leakage exponentially (roughly $10\times$ for every $85\text{–}100\text{ mV}$ reduction in $V_t$, the subthreshold swing $S = n V_T \ln 10$).

## 5. Quantitative Scaling & Regime Comparison

| Timing / Power Regime | Dominant Delay Law | Dominant Power Term | Voltage / Width Scaling | Physical Optimization Lever |
| --- | --- | --- | --- | --- |
| Single oversized driver ($H \gg 1$) | $d = H + p$ (linear explosion in $H$) | Dynamic + large self-capacitance | Poor: large input load stalls prior stage | Replace with multi-stage taper |
| Equal-effort CMOS chain ($\hat{f} \approx 4$) | $D_{\min} = N F^{1/N} + P = O(\ln F)$ | Balanced dynamic + moderate area | $C_{\text{in},i} = g_i C_{\text{out},i} / f^*$ | Keep $N \approx \log_4 F$ stages |
| Unbuffered long metal wire | $\tau_{\text{wire}} = \frac{1}{2} r_0 c_0 L^2 = O(L^2)$ | Wire capacitance $c_0 L V_{DD}^2 f$ | Degrades quadratically with length | Insert repeaters every $L_{\text{seg}}^*$ |
| Repeater-inserted interconnect | $t_{\text{rep}} = O(L)$ (linear in length) | Wire + repeater gate/leakage power | Trades area/power for linear speed | Upper metal layers (lower $r_0$) |
| Dynamic voltage-frequency scaling | $t_{pd} \propto V_{DD} / (V_{DD} - V_t)^\alpha$ | $P_{\text{dyn}} \propto V_{DD}^2 f$ drops cubically | Huge energy win until $V_{DD} \to 1.5 V_t$ | Minimize EDP $= E \cdot t_{pd}$ |
| Near-threshold / hot silicon | $t_{pd}$ climbs sharply; $\sigma_{V_t}$ grows | $I_{\text{leak}} \propto e^{-V_t / (n V_T)}$ surges | Leakage exceeds dynamic at low $\alpha$ | Power gating (sleep transistors) |

## 6. Worked Example: RC Delay, Logical Effort, and Dynamic Power Scaling

Evaluate a synthetic $V_{DD} = 1.20\text{ V}$ CMOS path driving $C_L = 80.0\text{ fF}$ ($8.0 \times 10^{-14}\text{ F}$) at clock frequency $f = 250\text{ MHz}$ and activity factor $\alpha = 0.20$:
1. **RC propagation delay:** If the final driver has effective pull-down resistance $R_{\text{eff}} = 1.50\text{ k}\Omega$, then $t_{pHL} = 0.693 \times 1500 \times 8.0 \times 10^{-14} = 8.316 \times 10^{-11}\text{ s} = 83.2\text{ ps}$.
2. **Dynamic power:** $P_{\text{dyn}} = 0.20 \times (8.0 \times 10^{-14}) \times 1.20^2 \times (250 \times 10^6) = 5.76 \times 10^{-6}\text{ W} = 5.76\text{ }\mu\text{W}$.
3. **Optimal 3-stage buffer chain:** A chain of three inverters ($G = 1, B = 1, \sum p_i = 3.0$) driving $H = C_{\text{load}}/C_{\text{in},1} = 64$ has path effort $F = 64$, optimal stage effort $\hat{f} = 64^{1/3} = 4.0$, and minimum normalized delay $D_{\min} = 3(4.0) + 3.0 = 15.0\,\tau_0$.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Input-Slope Slew Degradation and Short-Circuit Coupling:** The step-input RC formula $t_{pd} = 0.693 R_{\text{eff}} C_L$ breaks down when an upstream slow gate drives a fast downstream gate ($\tau_{\text{in}} > \tau_{\text{out}}$): the slow ramp both delays the downstream switching threshold crossing and widens the Veendrick short-circuit window, forcing standard-cell libraries to tabulate 2D nonlinear delay models indexed by `(input_slew, C_load)`.
2. **Miller Capacitive Crosstalk on Parallel Bus Wires:** When two adjacent metal tracks with coupling capacitance $C_c$ switch in opposite directions simultaneously, the differential voltage swing doubles to $2 V_{DD}$, creating an effective worst-case Miller load $2 C_c$ that inflates $t_{pd}$ while same-direction switching collapses effective load to $0$ (shrinking $t_{cd}$ and threatening hold timing).
3. **Interconnect Dominance Breaking Pure Gate-Only Logical Effort:** Logical effort assumes branching capacitance scales proportionally with gate sizes; fixed metal wire capacitance $C_{\text{wire}}$ sitting between stages does not shrink when downstream gates are downsized, invalidating closed-form $f^* = F^{1/N}$ and requiring iterative wire-aware sizing.
4. **Electro-Thermal Leakage Positive Feedback:** Subthreshold leakage rises exponentially with junction temperature $T_j$ (both via $V_T = k_B T/q$ and negative temperature coefficient $dV_t/dT < 0$). Higher leakage dissipates more power, further heating the silicon and potentially triggering thermal runaway if package cooling cannot hold steady-state junction temperature bounded.

First-order RC delay assumes step inputs and constant effective resistance; real slope-dependent delays and velocity-saturated transistor models alter $t_{pd}$ when input rise time exceeds output fall time. Thermal electromigration, foundry SPICE corners, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside this synthetic module.
