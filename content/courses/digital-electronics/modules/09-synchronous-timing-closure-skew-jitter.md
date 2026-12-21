# Synchronous Timing Discipline: Critical Paths, Clock Skew, and Jitter

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Signed Clock Skew, Jitter, and the Setup Constraint

In a synchronous register-to-register path, launch flip-flop $R_1$ updates on clock edge $n$ at arrival time $t_{\text{launch}}$, propagates through combinational logic, and must arrive stably at capture flip-flop $R_2$ before clock edge $n + 1$ at $T_{\text{clk}} + t_{\text{capture}}$. Defining signed clock skew as capture-minus-launch arrival difference:

$$t_{\text{skew}} = t_{\text{capture}} - t_{\text{launch}},$$

positive skew ($t_{\text{skew}} > 0$) means the capture clock arrives *later* than the launch clock, relaxing the setup deadline, whereas negative skew ($t_{\text{skew}} < 0$) tightens it. Accounting for cycle-to-cycle peak-to-peak clock jitter $t_{\text{jitter}} \ge 0$ (which can shorten the effective launch-to-capture interval), the **setup constraint** requires:

$$T_{\text{clk}} + t_{\text{skew}} - t_{\text{jitter}} \ge t_{pcq} + t_{pd,\text{logic}} + t_{su} \implies T_{\text{clk},\min} = t_{pcq} + t_{pd,\text{logic}} + t_{su} + t_{\text{jitter}} - t_{\text{skew}},$$

giving maximum operating frequency $f_{\max} = 1 / T_{\text{clk},\min}$ and setup slack $\Delta t_{su} = T_{\text{clk}} - T_{\text{clk},\min}$. If clock-arrival uncertainty $\pm \sigma_{\text{skew}}$ is bounded symmetrically without a known direction, worst-case setup subtracts $|\sigma_{\text{skew}}|$ from the period.

## 2. The Hold Constraint and Clock-Frequency Independence

Hold violations occur on the *same* clock edge $n$ when fast data from $R_1$ races ahead and corrupts $R_2$ before $R_2$ finishes holding its previous bit. Using minimum contamination delays ($t_{ccq}, t_{cd,\text{logic}}$) and worst-case positive skew $t_{\text{skew}} = t_{\text{capture}} - t_{\text{launch}} > 0$ (which delays $R_2$'s clock relative to $R_1$'s launch):

$$t_{ccq} + t_{cd,\text{logic}} \ge t_h + t_{\text{skew}}, \qquad \Delta t_h = t_{ccq} + t_{cd,\text{logic}} - (t_h + t_{\text{skew}}).$$

Notice the critical engineering asymmetry: **the hold constraint is independent of clock period $T_{\text{clk}}$!** Lowering the clock frequency fixes setup violations, whereas a hold violation renders silicon non-functional at *every* clock speed (even $1\text{ Hz}$) and can only be repaired by inserting minimum delay buffers or reducing clock skew.

## 3. Pipelining, Retiming, and Clock-Gating Discipline

When a combinational critical path exceeds $T_{\text{clk}}$, **pipelining** inserts intermediate registers to split delay $t_{pd,\text{total}}$ across $K$ stages:
- Throughput rises roughly $K$-fold (one result per shorter cycle $T_{\text{pipe}} \ge t_{pcq} + t_{\text{stage,max}} + t_{su}$), while per-item latency increases slightly due to $K$ register overheads ($K \cdot T_{\text{pipe}}$).
- **Retiming** relocates registers across combinational clouds without changing I/O cycle count to balance stage delays toward $t_{pd,\text{total}}/K$.
- **Clock gating** saves dynamic power by ANDing `CLK` with an enable `EN` (`GCLK = CLK & EN_latched`), which *must* pass through an active-low latch so glitches on `EN` never chop a clock pulse.

## 4. First-Principles Derivation

### A. Exact Synchronous Setup Inequality with Signed Skew and Jitter

Anchor time $t = 0$ at nominal rising clock edge $n$ at the root PLL. Along the **data launch path**, the clock reaches launch register $R_1$ at $t_{\text{launch}} + \delta_{j,n}$ (where $\delta_{j,n}$ is the random phase jitter on edge $n$). In the worst-case slow corner, the new data transition exits $R_1$ after maximum clock-to-Q propagation delay $t_{c\text{-}q,\max} \equiv t_{pcq}$ and settles at the $D$ pin of capture register $R_2$ after maximum combinational propagation delay $t_{\text{comb},\max} \equiv t_{pd,\text{logic}}$, yielding the **latest data arrival time**:

$$t_{\text{arr},\max} = t_{\text{launch}} + \delta_{j,n} + t_{c\text{-}q,\max} + t_{\text{comb},\max}.$$

Along the **capture clock path**, the next rising clock edge $n + 1$ arrives at $R_2$ at $T_{\text{clk}} + t_{\text{capture}} + \delta_{j,n+1}$. Because $R_2$ requires its $D$ input to settle at least $t_{\text{su}}$ prior to edge $n + 1$, the **required data arrival time** is:

$$t_{\text{req}} = T_{\text{clk}} + t_{\text{capture}} + \delta_{j,n+1} - t_{\text{su}}.$$

Imposing $t_{\text{arr},\max} \le t_{\text{req}}$ and bounding worst-case cycle-to-cycle period shortening by $t_{\text{jitter}} \equiv \max(\delta_{j,n} - \delta_{j,n+1}) \ge 0$ alongside signed spatial skew $t_{\text{skew}} = t_{\text{capture}} - t_{\text{launch}}$ yields the exact setup closure inequality:

$$T_{\text{clk}} \ge t_{c\text{-}q,\max} + t_{\text{comb},\max} + t_{\text{su}} + t_{\text{jitter}} - t_{\text{skew}}.$$

Positive skew ($t_{\text{skew}} > 0$, clock flowing in the same direction as data) subtracts from $T_{\text{clk},\min}$ and increases $f_{\max}$, whereas negative skew ($t_{\text{skew}} < 0$, clock flowing opposite to data) adds directly to $T_{\text{clk},\min}$.

### B. Frequency-Independent Hold Inequality Proof

Hold closure guarantees that the *new* data launched by $R_1$ on clock edge $n$ does not overtake and overwrite the *old* data being sampled by $R_2$ on that exact **same** clock edge $n$. In the worst-case fast corner, $R_1$'s output begins changing at the **earliest contamination arrival time**:

$$t_{\text{arr},\min} = t_{\text{launch}} + \delta_{j,n} + t_{c\text{-}q,\min} + t_{\text{comb},\min}.$$

Meanwhile, $R_2$ samples on edge $n$ at $t_{\text{capture}} + \delta_{j,n}$ (sharing the identical PLL edge $n$, so common-source cycle-to-cycle PLL jitter $\delta_{j,n}$ cancels identically on both sides—leaving only spatial clock-tree skew $t_{\text{skew}}$ plus differential clock-branch noise!) and requires its input to remain undisturbed through the end of its hold window:

$$t_{\text{hold,end}} = t_{\text{capture}} + \delta_{j,n} + t_h.$$

Imposing $t_{\text{arr},\min} \ge t_{\text{hold,end}}$ cancels $\delta_{j,n}$ and $T_{\text{clk}}$ completely, giving the exact frequency-independent hold inequality and maximum tolerable positive skew ceiling:

$$t_{c\text{-}q,\min} + t_{\text{comb},\min} \ge t_h + t_{\text{skew}} \implies t_{\text{skew},\max} = t_{c\text{-}q,\min} + t_{\text{comb},\min} - t_h.$$

Notice the fundamental opposite-sign duality: $t_{\text{skew}}$ enters setup with sign $-t_{\text{skew}}$ and hold with sign $+t_{\text{skew}}$. This opposite-sign pairing also provides the exact diagnostic lever for breaking setup-only parameter degeneracies between $(t_{\text{comb},\max}, t_{\text{skew}})$ in lab traces and silicon bring-up.

### C. Useful-Skew Cycle Borrowing Across Asymmetric Pipeline Stages

Consider two consecutive pipeline stages $R_1 \xrightarrow{t_{pd,1}} R_2 \xrightarrow{t_{pd,2}} R_3$ sharing identical flip-flops ($t_{pcq}, t_{ccq}, t_{su}, t_h, t_{\text{jitter}}$) where Stage 1 is slower than Stage 2 ($t_{pd,1} > t_{pd,2}$). With zero clock skew ($t_{\text{clk}}(R_1) = t_{\text{clk}}(R_2) = t_{\text{clk}}(R_3) = 0$), Stage 1 bottlenecks the entire chip at $T_{\text{clk},0} = t_{pcq} + t_{pd,1} + t_{su} + t_{\text{jitter}}$, leaving slack $t_{pd,1} - t_{pd,2}$ wasted in Stage 2.

Now intentionally delay the clock arrival at intermediate register $R_2$ by **useful skew** $t_{\text{clk}}(R_2) = +\delta > 0$ while keeping $t_{\text{clk}}(R_1) = t_{\text{clk}}(R_3) = 0$. Stage 1 sees positive capture-minus-launch skew $t_{\text{skew},1} = +\delta$, whereas Stage 2 sees negative skew $t_{\text{skew},2} = 0 - \delta = -\delta$. Writing both setup bounds and both hold bounds simultaneously gives:

$$\begin{aligned}
T_{\text{clk}} &\ge t_{pcq} + t_{pd,1} + t_{su} + t_{\text{jitter}} - \delta \qquad &&\text{(Stage 1 setup)}, \\
T_{\text{clk}} &\ge t_{pcq} + t_{pd,2} + t_{su} + t_{\text{jitter}} + \delta \qquad &&\text{(Stage 2 setup)}, \\
\delta &\le t_{ccq} + t_{cd,1} - t_h \qquad &&\text{(Stage 1 hold ceiling)}.
\end{aligned}$$

(Stage 2 hold becomes *easier* because $t_{\text{skew},2} = -\delta < 0$!) Minimizing $\max(t_{pd,1} - \delta,\; t_{pd,2} + \delta)$ balances both stages at $\delta_{\text{bal}} = \frac{t_{pd,1} - t_{pd,2}}{2}$, subject strictly to Stage 1's hold ceiling:

$$\delta^* = \min\!\left(\frac{t_{pd,1} - t_{pd,2}}{2},\; t_{ccq} + t_{cd,1} - t_h\right), \qquad T_{\text{clk},\min}(\delta^*) = t_{pcq} + t_{pd,1} + t_{su} + t_{\text{jitter}} - \delta^*.$$

Whenever Stage 1 possesses adequate contamination delay ($t_{ccq} + t_{cd,1} - t_h \ge \frac{t_{pd,1} - t_{pd,2}}{2}$), useful skew borrows half the imbalance cleanly without touching logic gates; when Stage 1 has a fast short path, the hold ceiling caps $\delta^*$ strictly below $\delta_{\text{bal}}$ unless delay buffers pad $t_{cd,1}$.

## 5. Quantitative Scaling & Regime Comparison

| Timing Closure Regime / Technique | Controlling Inequality | Sign of $+t_{\text{skew}}$ | Frequency ($T_{\text{clk}}$) Sensitivity | Worst PVT Corner | Primary Engineering Fix |
| --- | --- | --- | --- | --- | --- |
| Setup closure (long path) | $T_{\text{clk}} \ge t_{pcq} + t_{pd} + t_{su} + t_{\text{jit}} - t_{\text{skew}}$ | Helps ($-t_{\text{skew}}$) | Linear: lowering $f_{\text{clk}}$ restores slack | Slow-Slow, low $V_{DD}$, high $T$ | Pipeline, retime, upsize gates, useful skew |
| Hold closure (short path) | $t_{ccq} + t_{cd} \ge t_h + t_{\text{skew}}$ | Hurts ($+t_{\text{skew}}$) | Zero: fails at every frequency down to DC | Fast-Fast, high $V_{DD}$, low $T$ | Insert hold-delay buffers; cut positive skew |
| Zero-skew H-tree clock network | $t_{\text{skew}} \approx 0$ (bounded by $\pm \sigma_{\text{ocv}}$) | Neutral | Balanced globally | Both SS (setup) and FF (hold) | Symmetric geometric clock routing + spines |
| Useful-skew time borrowing | $\delta^* = \min((t_{pd,1}-t_{pd,2})/2,\; \Delta t_{h,1,\text{raw}})$ | Helps Stage 1, hurts Stage 2 & Stage 1 hold | Increases $f_{\max}$ up to average-stage limit | Must close across SS and FF jointly | Local clock-buffer delay tuning + hold margin |
| $K$-stage balanced pipelining | $T_{\text{pipe}} = t_{pd}/K + t_{\text{reg}}$ | Per-stage local skew | Throughput $\propto K$; latency $+K t_{\text{reg}}$ | SS setup; inter-stage FF hold | Insert registers at equal-delay cuts |
| Latch-guarded clock gating | `GCLK = CLK & EN_latched` | Adds ICG cell insertion delay | Saves $\alpha_{\text{clk}} C_{\text{clk}} V_{DD}^2 f$ | Setup on `EN` before falling `CLK` | Standard Integrated Clock Gating (ICG) cell |

## 6. Worked Example: Setup $f_{\max}$, Hold Check, and Skew Budget

Analyze a synthetic pipeline stage with $t_{pcq} = 0.45\text{ ns}$, $t_{ccq} = 0.25\text{ ns}$, $t_{pd,\text{logic}} = 5.40\text{ ns}$, $t_{cd,\text{logic}} = 0.55\text{ ns}$, $t_{su} = 0.35\text{ ns}$, $t_h = 0.30\text{ ns}$, jitter $t_{\text{jitter}} = 0.20\text{ ns}$, and signed skew $t_{\text{skew}} = +0.25\text{ ns}$ (capture arrives $0.25\text{ ns}$ after launch):
1. **Minimum clock period and $f_{\max}$:**
   $$T_{\text{clk},\min} = 0.45 + 5.40 + 0.35 + 0.20 - 0.25 = 6.15\text{ ns}, \qquad f_{\max} = \frac{1000}{6.15} = 162.60\text{ MHz}.$$
2. **Hold slack check:**
   $$\Delta t_h = 0.25 + 0.55 - (0.30 + 0.25) = 0.80 - 0.55 = +0.25\text{ ns} \ge 0.$$
3. **Maximum tolerable positive skew:** Before hold fails ($\Delta t_h = 0$), skew cannot exceed $t_{\text{skew,max}} = t_{ccq} + t_{cd,\text{logic}} - t_h = 0.80 - 0.30 = 0.50\text{ ns}$. Meanwhile, splitting the $5.40\text{ ns}$ logic evenly into two $2.70\text{ ns}$ pipeline stages lowers $T_{\text{clk},\min}$ to $0.45 + 2.70 + 0.35 + 0.20 - 0.25 = 3.45\text{ ns}$ ($289.86\text{ MHz}$).

## 7. Model Breakdown & Silicon/Board Confounders

1. **PVT Corner Inversion Between Setup and Hold:** A single nominal delay set masks opposing worst cases: setup fails at the Slow-Slow, minimum-$V_{DD}$, maximum-temperature corner (or low-$T$ temperature inversion in sub-$28\text{ nm}$ FinFETs), whereas hold fails at the Fast-Fast, maximum-$V_{DD}$, minimum-temperature corner—requiring multi-corner static timing closure simultaneously.
2. **Spatial On-Chip Variation (OCV) and Common-Path Pessimism Removal (CPPR):** Two identical clock buffers on opposite sides of a die experience slightly different local transistor lengths and $V_{DD}$ droop, adding random differential skew even on an identical-length H-tree. Applying global OCV derating blindly across the *shared* trunk of launch and capture clocks double-counts variation unless CPPR removes pessimism along common clock buffers.
3. **Power-Supply-Induced Clock Jitter (PSIJ):** Transient $L\,dI/dt$ voltage droops on the clock-tree power grid modulate clock-buffer propagation delay directly, injecting deterministic high-frequency edge jitter between launch edge $n$ and capture edge $n + 1$ that exceeds the bare PLL datasheet phase noise.
4. **Unguarded Combinational Clock Gating Producing Runt Pulses:** Driving `GCLK = CLK & EN` directly without an active-low enable latch allows glitches or late-arriving transitions on `EN` while `CLK = 1` to chop `GCLK` into sub-nanosecond runt pulses that violate flip-flop minimum pulse-width limits and trigger metastability across the gated register bank.

Static timing inequalities assume deterministic corner bounds without spatial on-chip variation derating or crosstalk coupling. Level-sensitive latch time borrowing, multi-cycle false-path exceptions, foundry STA sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are omitted from this baseline synthetic model.
