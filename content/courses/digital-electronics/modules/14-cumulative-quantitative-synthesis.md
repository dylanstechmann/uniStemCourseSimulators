# Cumulative Quantitative Synthesis: Coupled CMOS, Timing, Power, and CDC Limits

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. End-to-End Signal Path Coupling

Across Weeks 1 through 13, digital interface performance emerges from tightly coupled physical and architectural equations rather than isolated subsystems:
1. **Voltage & Static Integrity:** Supply voltage $V_{DD}$ sets both available static noise margin $NM_{\min} = \min(V_{OH}-V_{IH}, V_{IL}-V_{OL})$ and transistor overdrive $(V_{DD} - V_T)$.
2. **Gate Delay & Critical Path:** Lowering $V_{DD}$ increases effective transistor resistance $R_{\text{eff}} \propto V_{DD} / (V_{DD}-V_T)^2$, stretching $t_{pd} \approx 0.693 R_{\text{eff}} C_L$ across combinational blocks (muxes, CLA adders, FSM next-state logic).
3. **Synchronous Closure:** Total propagation delay $t_{pd,\text{logic}}$ plus flop overhead $(t_{pcq} + t_{su} + t_{\text{jitter}} - t_{\text{skew}})$ bounds $T_{\text{clk},\min}$ and $f_{\max}$, while contamination delay $(t_{ccq} + t_{cd,\text{logic}})$ must exceed $t_h + t_{\text{skew}}$ at *every* frequency.
4. **Power & CDC Coupling:** Increasing operating frequency $f_{\text{op}}$ raises dynamic power linearly ($\alpha C_{\text{eff}} V_{DD}^2 f_{\text{op}}$) while shrinking available CDC resolution time $t_r = 1/f_{\text{op}} - t_{su,\text{sync}}$, causing an exponential drop in $\text{MTBF} \propto \exp(t_r/\tau) / f_{\text{op}}$.

## 2. Asymptotic Sanity Checks and Dimensional Audits

Before trusting any coupled numerical synthesis, verify four physical limits:
- **Zero-skew, zero-jitter limit ($t_{\text{skew}}, t_{\text{jitter}} \to 0$):** Setup simplifies to $T_{\text{clk}} \ge t_{pcq} + t_{pd,\text{logic}} + t_{su}$ and hold simplifies to $t_{ccq} + t_{cd,\text{logic}} \ge t_h$.
- **Near-threshold limit ($V_{DD} \to V_T$):** Drive current collapses, gate propagation delay $t_{pd}$ and metastability time constant $\tau$ diverge, and noise margins shrink toward zero.
- **High-frequency CDC collapse ($T_{\text{clk}} \to t_{su,\text{sync}}$):** Resolution interval $t_r \to 0$, dropping $\exp(t_r/\tau) \to 1$ and collapsing MTBF to $1 / (T_0 f_c f_d)$ (microseconds to seconds), proving why high-speed links require $3$-flop synchronizers or lower-rate divided staging.
- **Unit consistency check:** Capacitance ($\text{pF} = 10^{-12}\text{ F}$) $\times$ $\text{V}^2$ $\times$ frequency ($\text{MHz} = 10^6\text{ s}^{-1}$) equals $\mu\text{W} = 10^{-3}\text{ mW}$, preventing $10^3$ or $10^6$ power-budget errors.

## 3. Worked Example: Coupled Supply-Scaling and CDC Audit

Consider a synthetic CMOS controller operating initially at $V_{DD,1} = 1.80\text{ V}$, $f_{\text{op},1} = 100\text{ MHz}$, $C_{\text{eff}} = 50.0\text{ pF}$, $\alpha = 0.30$, $P_{\text{leak},1} = 2.00\text{ mW}$, critical path $T_{\text{clk},\min,1} = 7.50\text{ ns}$ ($f_{\max,1} = 133.33\text{ MHz}$), and two-flop CDC parameters $T_0 = 0.10\text{ ns}$, $\tau = 0.20\text{ ns}$, $t_{su,\text{sync}} = 0.20\text{ ns}$, $f_d = 10.0\text{ MHz}$:
1. **Baseline power and MTBF:**
   $$P_{\text{dyn},1} = 0.30 \times 50.0 \times 1.80^2 \times 100 \times 10^{-3} = 4.860\text{ mW}, \qquad P_{\text{tot},1} = 6.860\text{ mW}.$$
   With $t_r = 10.00 - 0.20 = 9.80\text{ ns}$ ($t_r/\tau = 49.0$), $\text{MTBF}_1 = \frac{e^{49}}{(10^{-10})(10^8)(10^7)(3.1536\times 10^7)} = 6.048 \times 10^8\text{ yr}$.
2. **Voltage-downscaling trade-off:** Reducing supply to $V_{DD,2} = 1.20\text{ V}$ at $f_{\text{op},2} = 80.0\text{ MHz}$ (while $P_{\text{leak},2} = 1.20\text{ mW}$) cuts dynamic power by $(1.20/1.80)^2 \times (80/100) = 0.3556\times$:
   $$P_{\text{dyn},2} = 0.30 \times 50.0 \times 1.20^2 \times 80 \times 10^{-3} = 1.728\text{ mW}, \qquad P_{\text{tot},2} = 2.928\text{ mW},$$
   saving $57.3\%$ total power—provided that reduced overdrive keeps $f_{\max}(1.20\text{ V}) \ge 80.0\text{ MHz}$ and increased $\tau(1.20\text{ V})$ still satisfies the MTBF floor.

## 4. Model Assumptions and Scope Boundaries

Power and delay scaling laws treat $C_{\text{eff}}$ as voltage-independent and omit temperature inversion effects in sub-45 nm nodes. All parameters remain synthetic teaching values without hardware certification claims.
