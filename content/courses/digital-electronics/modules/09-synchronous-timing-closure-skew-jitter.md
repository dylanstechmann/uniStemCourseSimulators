# Synchronous Timing Discipline: Critical Paths, Clock Skew, and Jitter

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. Worked Example: Setup $f_{\max}$, Hold Check, and Skew Budget

Analyze a synthetic pipeline stage with $t_{pcq} = 0.45\text{ ns}$, $t_{ccq} = 0.25\text{ ns}$, $t_{pd,\text{logic}} = 5.40\text{ ns}$, $t_{cd,\text{logic}} = 0.55\text{ ns}$, $t_{su} = 0.35\text{ ns}$, $t_h = 0.30\text{ ns}$, jitter $t_{\text{jitter}} = 0.20\text{ ns}$, and signed skew $t_{\text{skew}} = +0.25\text{ ns}$ (capture arrives $0.25\text{ ns}$ after launch):
1. **Minimum clock period and $f_{\max}$:**
   $$T_{\text{clk},\min} = 0.45 + 5.40 + 0.35 + 0.20 - 0.25 = 6.15\text{ ns}, \qquad f_{\max} = \frac{1000}{6.15} = 162.60\text{ MHz}.$$
2. **Hold slack check:**
   $$\Delta t_h = 0.25 + 0.55 - (0.30 + 0.25) = 0.80 - 0.55 = +0.25\text{ ns} \ge 0.$$
3. **Maximum tolerable positive skew:** Before hold fails ($\Delta t_h = 0$), skew cannot exceed $t_{\text{skew,max}} = t_{ccq} + t_{cd,\text{logic}} - t_h = 0.80 - 0.30 = 0.50\text{ ns}$. Meanwhile, splitting the $5.40\text{ ns}$ logic evenly into two $2.70\text{ ns}$ pipeline stages lowers $T_{\text{clk},\min}$ to $0.45 + 2.70 + 0.35 + 0.20 - 0.25 = 3.45\text{ ns}$ ($289.86\text{ MHz}$).

## 5. Model Assumptions and Scope Boundaries

Static timing inequalities assume deterministic corner bounds without spatial on-chip variation (OCV) derating or crosstalk coupling. Level-sensitive latch time borrowing and multi-cycle false-path exceptions are omitted from this baseline single-cycle model.
