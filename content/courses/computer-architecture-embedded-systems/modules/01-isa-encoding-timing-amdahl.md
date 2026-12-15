# ISA Encoding, Single-Cycle Critical Paths, CPU Performance, and Amdahl's Law

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Fixed-Width Instruction Set Encoding and Bit-Field Trade-Offs

An Instruction Set Architecture (ISA) defines the programmer-visible contract between firmware and hardware: register file width, memory addressing granularity, instruction formats, and architectural state transitions. In fixed-width 32-bit RISC architectures such as RV32I, every instruction occupies exactly 32 bits (`4 bytes`) aligned on 4-byte boundaries (or 2-byte boundaries when compressed extensions exist). Fixed-width decoding allows instruction fetch and register-address extraction (`rs1`, `rs2`, `rd`) to proceed in parallel without variable-length pre-decoding.

Consider how 32 bits are partitioned across instruction formats:
- **R-type (register-register):** `7-bit` opcode, `5-bit` `rd`, `3-bit` `funct3`, `5-bit` `rs1`, `5-bit` `rs2`, and `7-bit` `funct7` ($7+5+3+5+5+7=32$ bits). Because `rs1`, `rs2`, and `rd` are 5 bits each, the architectural integer register file holds $2^5 = 32$ registers (`x0`–`x31`).
- **I-type and S-type (immediate and store):** `12-bit` two's-complement signed immediate encoding integers from $-2^{11} = -2048$ to $+2^{11}-1 = +2047$ bytes relative to a base register.
- **B-type (conditional branch) and J-type (unconditional jump):** Because instructions are at least 2-byte aligned, the least-significant bit of a PC-relative target offset is implicitly zero. Encoding a 12-bit signed field shifted left by 1 bit gives a branch reach of $[-4096, +4094]$ bytes ($\pm 2^{12}$ bytes), while a 20-bit signed field shifted left by 1 bit gives a jump reach of $[-1048576, +1048574]$ bytes ($\pm 1\text{ MiB}$).

Every bit allocated to an opcode or register specifier shrinks the bits available for immediates. Doubling the register file from 32 to 64 registers requires 3 extra bits across a 3-operand R-type instruction (`18` bits instead of `15`), forcing fewer opcode/function bits or shorter immediate fields.

## 2. Single-Cycle Datapath Critical-Path Timing

In a single-cycle processor microarchitecture, every instruction—from instruction fetch (`IF`) to architectural state write-back (`WB`)—must complete within a single clock period $T_{\text{clk}}$. Register writes, PC updates, and memory writes occur on the rising clock edge, meaning the combinational delay along the slowest instruction path sets the minimum clock period $T_{\text{clk,min}}$ and maximum clock frequency $f_{\max} = 1 / T_{\text{clk,min}}$:

$$T_{\text{clk,min}} = t_{\text{pc-q}} + t_{\text{path,max}} + t_{\text{setup}},$$

where $t_{\text{pc-q}}$ is the program-counter flip-flop clock-to-Q propagation delay, $t_{\text{path,max}}$ is the longest combinational delay across all instruction classes, and $t_{\text{setup}}$ is the destination register setup time.

Compare the combinational path of major instruction classes in a classic Harvard-style single-cycle core:
- **Load (`lw`):** $\text{IMEM} \to \text{RF read} \to \text{ALU address add} \to \text{DMEM read} \to \text{WB mux}$.
- **Store (`sw`):** $\text{IMEM} \to \text{RF read} \to \text{ALU address add} \to \text{DMEM write setup}$ (no WB mux or RF write setup, though DMEM write still dominates).
- **R-type arithmetic:** $\text{IMEM} \to \text{RF read} \to \text{ALU} \to \text{WB mux}$ (bypasses data memory).
- **Branch (`beq`):** $\text{IMEM} \to \text{RF read} \to \text{ALU compare} \to \text{branch mux}$ (in parallel with PC+imm adder).

Because data memory access $t_{\text{dmem}}$ is usually comparable to or larger than $t_{\text{alu}}$, the load instruction almost always forms the critical path. Consequently, an arithmetic instruction that finishes in half the time must wait idle for the remainder of $T_{\text{clk}}$, leaving substantial timing slack unused.

## 3. The Iron Law of Processor Performance

Architectural performance on a fixed workload is governed by execution time $T_{\text{exec}}$, never by clock frequency alone:

$$T_{\text{exec}} = \text{IC} \times \text{CPI} \times T_{\text{clk}} = \frac{\text{IC} \times \text{CPI}}{f_{\text{clk}}},$$

where $\text{IC}$ is dynamic instruction count, $\text{CPI}$ is average cycles per instruction, and $T_{\text{clk}} = 1 / f_{\text{clk}}$. In a single-cycle core, $\text{CPI} = 1.0$ by construction, so $T_{\text{exec}} = \text{IC} / f_{\text{clk}}$.

Notice how ISA design couples these three factors: a richer CISC addressing mode or fused multiply-accumulate instruction may lower $\text{IC}$, yet if it lengthens the combinational critical path (raising $T_{\text{clk}}$) or increases micro-op count (raising $\text{CPI}$), overall execution time can worsen. Performance comparisons require evaluating the full product $\text{IC} \times \text{CPI} \times T_{\text{clk}}$.

## 4. Amdahl's Law and Speedup Ceilings

When an optimization accelerates only a fraction $f_{\text{enh}} \in [0, 1]$ of original execution time by a local speedup factor $S_{\text{enh}} > 0$, the unenhanced fraction $(1 - f_{\text{enh}})$ remains unchanged. Total execution time becomes:

$$T_{\text{new}} = T_{\text{old}} \left[(1 - f_{\text{enh}}) + \frac{f_{\text{enh}}}{S_{\text{enh}}}\right],$$

yielding Amdahl's overall speedup:

$$S_{\text{total}} = \frac{T_{\text{old}}}{T_{\text{new}}} = \frac{1}{(1 - f_{\text{enh}}) + \frac{f_{\text{enh}}}{S_{\text{enh}}}}.$$

Even if the enhanced component is accelerated infinitely ($S_{\text{enh}} \to \infty$), total speedup hits an inescapable ceiling set by the serial or unaccelerated portion:

$$S_{\max} = \lim_{S_{\text{enh}} \to \infty} S_{\text{total}} = \frac{1}{1 - f_{\text{enh}}}.$$

In embedded firmware, this ceiling explains why adding a hardware DSP block that speeds up a $25\%$ filter kernel by $10\times$ improves total task latency by at most $1 / (0.75 + 0.025) = 1.290\times$, whereas reducing SPI polling or interrupt overhead occupying $60\%$ of the loop dominates whole-system latency.

## 5. Worked Example: Synthetic Core `SynthCore-S1`

Consider synthetic 32-bit single-cycle core `SynthCore-S1` with element delays $t_{\text{pc-q}} = 0.20\text{ ns}$, $t_{\text{imem}} = 1.80\text{ ns}$, $t_{\text{rf-read}} = 0.90\text{ ns}$, $t_{\text{alu}} = 1.50\text{ ns}$, $t_{\text{dmem}} = 2.10\text{ ns}$, $t_{\text{mux}} = 0.30\text{ ns}$, and register setup $t_{\text{setup}} = 0.20\text{ ns}$ (register file and control decode complete within $t_{\text{rf-read}}$).

1. **Load critical path:**
   $$T_{\text{clk,min}} = 0.20 + 1.80 + 0.90 + 1.50 + 2.10 + 0.30 + 0.20 = 7.00\text{ ns}.$$
   The maximum clock frequency is $f_{\max} = 1 / (7.00 \times 10^{-9}\text{ s}) = 142.86\text{ MHz}$.
2. **Arithmetic instruction slack:** An R-type instruction skips $t_{\text{dmem}}$, finishing in $7.00 - 2.10 = 4.90\text{ ns}$—wasting $2.10\text{ ns}$ ($30\%$) of every arithmetic cycle.
3. **Workload execution time:** Running $\text{IC} = 2.80 \times 10^{6}$ instructions at $\text{CPI} = 1.0$ and $f_{\text{clk}} = 140.0\text{ MHz}$ takes:
   $$T_{\text{exec}} = \frac{2.80 \times 10^{6} \times 1.0}{1.40 \times 10^{8}\text{ s}^{-1}} = 0.0200\text{ s} = 20.0\text{ ms}.$$
4. **Amdahl bound:** Suppose $40\%$ of $T_{\text{exec}}$ is spent in fixed-point filtering and a custom ALU accelerates that kernel by $4.0\times$ without altering $f_{\text{clk}}$. Then:
   $$S_{\text{total}} = \frac{1}{(1 - 0.40) + 0.40 / 4.0} = \frac{1}{0.70} = 1.429\times, \qquad T_{\text{new}} = \frac{20.0}{1.429} = 14.0\text{ ms}.$$
   Even an infinitely fast filter unit could never exceed $1 / 0.60 = 1.667\times$ speedup on this workload.

## 6. Model Assumptions and Non-Operational Boundaries

Single-cycle timing equations assume zero clock skew, negligible wire capacitance dispersion, and static worst-case temperature/voltage corners rather than dynamic thermal throttling. Amdahl's Law assumes the unenhanced fraction remains independent of the optimization (neglecting cache-pressure side effects or added synchronization). All parameters here are synthetic analytical teaching inputs; this module provides no RTL synthesis flow, silicon timing signoff, or hardware certification claim.
