# Pipelined Datapaths, Hazards, Forwarding, Branch Penalties, and CPI

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 5. Worked Example: Synthetic 5-Stage Core `SynthPipe-P2`

Consider `SynthPipe-P2` with stage combinational delays $t_{\text{IF}} = 1.60\text{ ns}$, $t_{\text{ID}} = 1.10\text{ ns}$, $t_{\text{EX}} = 1.45\text{ ns}$, $t_{\text{MEM}} = 1.75\text{ ns}$, $t_{\text{WB}} = 0.85\text{ ns}$, and pipeline register overhead $t_{\text{reg}} = 0.25\text{ ns}$ (counting clock-to-Q plus setup).

1. **Minimum pipeline clock period and frequency:**
   $$T_{\text{pipe,min}} = \max(1.60, 1.10, 1.45, 1.75, 0.85) + 0.25 = 1.75 + 0.25 = 2.00\text{ ns},$$
   giving $f_{\max} = 1 / (2.00 \times 10^{-9}\text{ s}) = 500.0\text{ MHz}$. Notice that an equivalent unpipelined sum ($6.75 + 0.25 = 7.00\text{ ns}$, $142.86\text{ MHz}$) runs $3.50\times$ slower in clock frequency, less than the ideal $5\times$ factor due to `MEM` imbalance and per-stage register overhead.
2. **Effective CPI calculation:** Suppose an embedded control benchmark has $\text{CPI}_{\text{base}} = 1.00$, $22\%$ load instructions of which $25\%$ suffer an unscheduled load-use dependency ($f_{\text{lu}} = 0.22 \times 0.25 = 0.055$, $1$ stall cycle), and $18\%$ conditional branches resolved in `EX` ($p_{\text{mispred}} = 2$) with predictor accuracy $p_{\text{hit}} = 0.85$:
   $$\text{CPI}_{\text{eff}} = 1.00 + 0.055(1) + 0.18(1 - 0.85)(2) = 1.00 + 0.055 + 0.054 = 1.109.$$
3. **Throughput gain over single-cycle:** Comparing execution times on equal $\text{IC}$:
   $$S_{\text{pipe vs single}} = \frac{7.00\text{ ns} \times 1.00}{2.00\text{ ns} \times 1.109} = 3.156\times.$$

## 6. Model Assumptions and Non-Operational Boundaries

This steady-state CPI model assumes idealized perfect L1 instruction/data hit rates ($\text{MR} = 0$), constant branch-mix probabilities, and zero multi-cycle exceptions or external wait states. In real embedded cores, cache misses and interrupt traps add multiplicative stall cycles modeled in later modules. No physical FPGA/ASIC synthesis recipe or timing signoff is implied.
