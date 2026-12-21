# Pipelined Datapaths, Hazards, Forwarding, Branch Penalties, and CPI

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Five-Stage Pipelining and Clock-Period Scaling

A single-cycle core stalls all fast logic behind the sum of all datapath delays. Pipelining partitions the datapath into $k$ balanced stages separated by inter-stage pipeline registers (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB` for a classic $k=5$ scalar pipeline). Multiple instructions overlap in flight—one per stage—so peak throughput remains one instruction retired per clock cycle ($\text{CPI}_{\text{ideal}} = 1.0$) while the minimum clock period shrinks to the slowest stage plus pipeline register overhead:

$$T_{\text{pipe,min}} = \max_{j \in \{1,\dots,k\}}(t_{\text{stage}, j}) + t_{\text{reg}}, \qquad t_{\text{reg}} = t_{\text{pc-q}} + t_{\text{setup}}.$$

Notice two fundamental limits of pipelining:
1. **Stage imbalance:** If memory read takes $2.20\text{ ns}$ while ALU takes $1.10\text{ ns}$, the pipeline clock cannot run faster than $2.20\text{ ns} + t_{\text{reg}}$ unless memory access itself is split across extra stages.
2. **Pipeline register overhead:** Adding $t_{\text{reg}}$ at every stage boundary increases individual instruction latency ($k \cdot T_{\text{pipe,min}} > T_{\text{single-cycle}}$) and caps practical pipeline depth before register overhead dominates combinational work.

## 2. Structural, Data, and Control Hazards

Overlapping instructions violate sequential semantics whenever a younger instruction depends on an incomplete older instruction:
- **Structural hazards:** Two stages contend for the same physical hardware in one cycle (for example, a unified single-port memory serving both `IF` and `MEM`, or a single-port register file). Splitting instruction and data L1 caches (modified Harvard interface) and providing dual-read/single-write register ports eliminates structural stalls in a 5-stage core.
- **Data hazards:** An instruction reads or writes a register modified by an earlier in-flight instruction. In a canonical in-order 5-stage pipeline (reads in `ID`, writes in `WB` in the first half-cycle), only **Read-After-Write (RAW)** true data dependences can hazard; Write-After-Read (`WAR`) and Write-After-Write (`WAW`) cannot occur because reads precede writes strictly in program order.
- **Control hazards:** Conditional branches (`beq`, `bne`) and indirect jumps (`jalr`) change the PC, yet the next sequential instruction at `PC + 4` is fetched before the branch outcome and target are resolved.

## 3. Forwarding Paths vs. Load-Use Stall Bubbles

Rather than stalling a dependent ALU instruction until the producer reaches `WB`, bypass multiplexers route results directly from pipeline registers back to the `EX` ALU inputs:
- **`EX/MEM` to `EX` forwarding:** Supplies an ALU result computed in the immediately preceding cycle (`0` stall cycles).
- **`MEM/WB` to `EX` forwarding:** Supplies an ALU result from two cycles earlier or a loaded word after `MEM` completes (`0` stall cycles for two-cycle gap).

However, when a load instruction (`lw x5, 0(x6)`) is immediately followed by an instruction reading `x5` in `EX`, the loaded value only emerges at the end of `MEM`—too late for the dependent instruction's `EX` stage in the same cycle! Even with full forwarding hardware, this **load-use RAW hazard** forces a 1-cycle pipeline interlock (inserting one `NOP` bubble into `ID/EX` and freezing `PC` and `IF/ID`), unless an independent instruction can be scheduled into the load-delay slot.

If fraction $f_{\text{load}}$ of dynamic instructions are loads and fraction $p_{\text{use}}$ of those loads feed the immediately following instruction, the load-use stall contribution is $\Delta\text{CPI}_{\text{lu}} = f_{\text{load}} \cdot p_{\text{use}} \cdot 1$.

## 4. Branch Resolution Stage, Prediction, and Effective CPI

When a conditional branch executes, every cycle spent fetching wrong-path instructions before the branch resolves must be flushed if the prediction fails:
- Resolving branches at the end of `EX` flushes `IF` and `ID` on a misprediction, imposing a **2-cycle penalty** ($p_{\text{mispred}} = 2$).
- Moving branch comparison and target addition into `ID` reduces the misprediction penalty to **1 cycle** ($p_{\text{mispred}} = 1$), though doing so can tighten the `ID` stage critical path and requires extra `EX/MEM`-to-`ID` forwarding plus a 1-cycle stall when a branch compares an immediately preceding ALU result.

With a dynamic branch predictor of accuracy $p_{\text{hit}} \in [0, 1]$, mispredictions occur on fraction $(1 - p_{\text{hit}})$ of branches. Summing ideal CPI, load-use stalls, and control misprediction penalties gives effective CPI:

$$\text{CPI}_{\text{eff}} = \text{CPI}_{\text{base}} + f_{\text{lu}} \cdot s_{\text{lu}} + f_{\text{br}} (1 - p_{\text{hit}}) p_{\text{mispred}}.$$

## 5. First-Principles Derivation

### A. $K$-Stage Pipeline Speedup, Latch-Overhead Limit, and Optimal Depth

Consider an unpipelined datapath with total combinational logic delay $T_0$ and sequential register overhead $t_L = t_{\mathrm{pc\text{-}q}} + t_{\mathrm{setup}}$ (unpipelined cycle $T_{\mathrm{single}} = T_0 + t_L$). Dividing $T_0$ uniformly into $K$ balanced stages inserts $K$ inter-stage pipeline latches, setting pipeline cycle time $T_{\mathrm{pipe}}(K) = T_0 / K + t_L$. Executing $N$ independent instructions requires $(K - 1)$ fill cycles plus $N$ retirement cycles, yielding finite-stream speedup:

$$S(K, N) = \frac{N(T_0 + t_L)}{(N + K - 1)\left(\frac{T_0}{K} + t_L\right)} \xrightarrow{N \to \infty} S_{\infty}(K) = \frac{T_0 + t_L}{\frac{T_0}{K} + t_L}.$$

Even with zero hazards, taking $K \to \infty$ saturates strictly at the latch-overhead ceiling $S_{\max} = (T_0 + t_L) / t_L = 1 + T_0 / t_L$, while single-instruction latency grows linearly as $L_{\mathrm{inst}}(K) = K T_{\mathrm{pipe}}(K) = T_0 + K t_L$. When hazards scale with pipeline depth—specifically when a branch misprediction or RAW stall flushes $\gamma K$ stages at aggregate hazard rate $\beta$ per instruction so $\mathrm{CPI}(K) = 1 + \beta \gamma K$—execution time per instruction is $t_{\mathrm{inst}}(K) = (1 + \beta \gamma K)(T_0/K + t_L) = T_0/K + t_L + \beta\gamma T_0 + \beta\gamma t_L K$. Differentiating with respect to $K$ and setting $dt_{\mathrm{inst}}/dK = 0$ yields the Hartstein–Puzak optimal pipeline depth:

$$-\frac{T_0}{K^2} + \beta \gamma t_L = 0 \implies K^* = \sqrt{\frac{T_0}{\beta \gamma t_L}}.$$

Deepening a pipeline beyond $K^*$ simultaneously increases latch overhead and hazard flush penalty faster than it shrinks per-stage logic.

### B. Exact Hazard Stall-Cycle CPI Expansion

Over a dynamic trace of $\mathrm{IC}$ instructions, let the non-stalled retirement count be $\mathrm{IC}$ cycles and partition disjoint interlock and flush bubble events across load-use RAW hazards (occurring at fraction $f_{\mathrm{ld\text{-}use}} = f_{\mathrm{load}} p_{\mathrm{use}}$ with $S_{\mathrm{lu}}$ bubbles each) and branch mispredictions (fraction $f_{\mathrm{br}}$ branches, misprediction rate $m_{\mathrm{bp}} = 1 - p_{\mathrm{hit}}$, flushing $S_{\mathrm{br}}$ wrong-path cycles each). Summing total elapsed cycles and dividing by $\mathrm{IC}$ yields:

$$\mathrm{CPI} = \frac{\mathrm{IC} + \mathrm{IC}\cdot f_{\mathrm{ld\text{-}use}} S_{\mathrm{lu}} + \mathrm{IC}\cdot f_{\mathrm{br}} m_{\mathrm{bp}} S_{\mathrm{br}}}{\mathrm{IC}} = 1 + f_{\mathrm{ld\text{-}use}} S_{\mathrm{lu}} + f_{\mathrm{br}} m_{\mathrm{bp}} S_{\mathrm{br}}.$$

When two hazards overlap on the same dynamic boundary (e.g., a load immediately feeding a branch resolved in `ID`), stalls compose additively only for non-overlapping interlocks; overlapping bubbles take the maximum pipeline hold duration.

### C. Forwarding-Path MUX Critical-Path Trade-Off

Full `EX/MEM` and `MEM/WB` bypass forwarding adds a 3-to-1 (or 4-to-1) bypass multiplexer delay $\Delta t_{\mathrm{mux}}$ directly onto the `EX` stage critical path. Suppose omitting forwarding eliminates $\Delta t_{\mathrm{mux}}$ from the bottleneck cycle $T_p$ (reducing clock period to $T_p - \Delta t_{\mathrm{mux}}$) at the expense of adding $\Delta \mathrm{CPI}_{\mathrm{nofwd}}$ stall cycles per instruction for back-to-back ALU-to-ALU dependences. Comparing execution time per instruction, forwarding improves net performance if and only if:

$$\mathrm{CPI}_{\mathrm{fwd}} \cdot T_p < (\mathrm{CPI}_{\mathrm{fwd}} + \Delta\mathrm{CPI}_{\mathrm{nofwd}})(T_p - \Delta t_{\mathrm{mux}}) \iff \frac{\Delta t_{\mathrm{mux}}}{T_p} < \frac{\Delta\mathrm{CPI}_{\mathrm{nofwd}}}{\mathrm{CPI}_{\mathrm{fwd}} + \Delta\mathrm{CPI}_{\mathrm{nofwd}}}.$$

In typical integer firmware where back-to-back ALU dependences add $\Delta\mathrm{CPI}_{\mathrm{nofwd}} \approx 0.40\text{–}0.60$, forwarding wins easily unless bypass wiring pushes $T_p$ up by more than $\sim 25\text{–}35\%$.

### D. Quantitative Scaling & Regime Comparison

| Pipeline Regime | Cycle / CPI Formula | Dominant Penalty | Architectural Remedy |
| --- | --- | --- | --- |
| Balanced shallow ($K \approx 3\text{–}5$) | $T_{\mathrm{pipe}} = T_0/K + t_L$, low $S_{\mathrm{br}}$ | Stage imbalance (e.g., `MEM` delay) | Split slow stage or use zero-wait TCM |
| Deep superpipelined ($K > K^*$) | $t_{\mathrm{inst}} = (1 + \beta\gamma K)(T_0/K + t_L)$ | Latch overhead $t_L$ + deep branch flushes | Dynamic BTB/TAGE predictor, shorter loops |
| Full bypass forwarding | $\mathrm{CPI} = 1 + f_{\mathrm{ld\text{-}use}} S_{\mathrm{lu}} + f_{\mathrm{br}} m_{\mathrm{bp}} S_{\mathrm{br}}$ | 1-cycle load-use interlock + MUX delay $\Delta t_{\mathrm{mux}}$ | Compiler instruction scheduling into load slot |
| Stall-only (no forwarding) | $\Delta\mathrm{CPI}_{\mathrm{nofwd}} = 2 f_{\mathrm{RAW,1}} + f_{\mathrm{RAW,2}}$ | 1–2 cycle bubbles on every ALU RAW | Justifiable only on ultra-tiny area-limited cores |

## 6. Worked Example: Synthetic 5-Stage Core `SynthPipe-P2`

Consider `SynthPipe-P2` with stage combinational delays $t_{\text{IF}} = 1.60\text{ ns}$, $t_{\text{ID}} = 1.10\text{ ns}$, $t_{\text{EX}} = 1.45\text{ ns}$, $t_{\text{MEM}} = 1.75\text{ ns}$, $t_{\text{WB}} = 0.85\text{ ns}$, and pipeline register overhead $t_{\text{reg}} = 0.25\text{ ns}$ (counting clock-to-Q plus setup).

1. **Minimum pipeline clock period and frequency:**
   $$T_{\text{pipe,min}} = \max(1.60, 1.10, 1.45, 1.75, 0.85) + 0.25 = 1.75 + 0.25 = 2.00\text{ ns},$$
   giving $f_{\max} = 1 / (2.00 \times 10^{-9}\text{ s}) = 500.0\text{ MHz}$. Notice that an equivalent unpipelined sum ($6.75 + 0.25 = 7.00\text{ ns}$, $142.86\text{ MHz}$) runs $3.50\times$ slower in clock frequency, less than the ideal $5\times$ factor due to `MEM` imbalance and per-stage register overhead.
2. **Effective CPI calculation:** Suppose an embedded control benchmark has $\text{CPI}_{\text{base}} = 1.00$, $22\%$ load instructions of which $25\%$ suffer an unscheduled load-use dependency ($f_{\text{lu}} = 0.22 \times 0.25 = 0.055$, $1$ stall cycle), and $18\%$ conditional branches resolved in `EX` ($p_{\text{mispred}} = 2$) with predictor accuracy $p_{\text{hit}} = 0.85$:
   $$\text{CPI}_{\text{eff}} = 1.00 + 0.055(1) + 0.18(1 - 0.85)(2) = 1.00 + 0.055 + 0.054 = 1.109.$$
3. **Throughput gain over single-cycle:** Comparing execution times on equal $\text{IC}$:
   $$S_{\text{pipe vs single}} = \frac{7.00\text{ ns} \times 1.00}{2.00\text{ ns} \times 1.109} = 3.156\times.$$

## 7. Model Breakdown & Microarchitectural Confounders

This steady-state CPI model assumes idealized perfect L1 instruction/data hit rates ($\text{MR} = 0$), constant branch-mix probabilities, and zero multi-cycle exceptions or external flash wait states. In real embedded cores, variable-latency integer divide instructions, unaligned multi-beat memory transfers, precise exception flushes (which drain all younger in-flight stages), and clock-tree skew across deep pipeline latches confound simple additive CPI formulas. Moreover, moving branch evaluation into `ID` can silently create a new `EX`-to-`ID` critical path that slows $f_{\max}$ even while shrinking $S_{\mathrm{br}}$. No physical FPGA/ASIC synthesis recipe, timing signoff, or functional-safety certification claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
