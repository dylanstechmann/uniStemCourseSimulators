# Counters, Shift Registers, Memory Arrays (SRAM/ROM), and FPGA LUT Mapping

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Synchronous Counters, Ripple Skew, and Linear-Feedback Shift Registers

A $k$-bit binary counter cycles modulo $2^k$ states. In an **asynchronous ripple counter**, flip-flop $i$ toggles on the clock-derived output edge of stage $i - 1$, accumulating cumulative delay $k \cdot t_{pcq}$ before the MSB settles—which corrupts parallel comparisons and limits $f_{\max}$ to $1/(k\,t_{pcq} + t_{\text{comb}})$. A **synchronous counter** clocks every flip-flop from a single common `CLK` and gates toggle inputs via $T_i = \text{EN} \cdot \prod_{j=0}^{i-1} Q_j$, bounding clock-to-output settling to one $t_{pcq}$ regardless of width.

Shift registers serialize parallel buses (PISO) or deserialize bitstreams (SIPO). Adding an XOR feedback tap across selected stages converts an $n$-bit shift register into a **Linear-Feedback Shift Register (LFSR)**; choosing a primitive polynomial modulo $2$ cycles through all $2^n - 1$ non-zero states (excluding the all-zeros lockup state) with minimal XOR gate overhead, supporting pseudo-random pattern generation and cyclic redundancy check (CRC) framing.

## 2. Static RAM (6T SRAM), ROM Decoders, and Bit-Line Capacitance

High-density storage arrays replace discrete flip-flops with compact $2^A$-row by $W$-column matrices addressed by $A$ bits ($C = 2^A \cdot W$ bits total). A standard **6-transistor (6T) SRAM** cell stores one bit on cross-coupled inverters ($M_1\text{–}M_4$) isolated from bit lines $\text{BL}, \overline{\text{BL}}$ by two NMOS access transistors ($M_5, M_6$) gated by word line $\text{WL}$:
- **Read stability:** During a read, precharged $\text{BL} = V_{DD}$ must not pull the stored `0` node above the opposite inverter's trip threshold, requiring the pull-down NMOS to be stronger than the access transistor (cell ratio $CR = (W/L)_{\text{pd}} / (W/L)_{\text{acc}} > 1$).
- **Write ability:** During a write, driving $\text{BL} = 0$ through the access NMOS must overpower the PMOS pull-up of the stored `1` node, requiring the access transistor to exceed the pull-up PMOS (pull-up ratio $PR = (W/L)_{\text{pu}} / (W/L)_{\text{acc}} < 1$).

Organizing $M_{\text{bits}}$ into a square-ish $2^R \times 2^C$ array (using a row decoder and column multiplexer) minimizes word-line plus bit-line RC wire length and reduces dynamic power compared to an unpartitioned $M_{\text{bits}} \times 1$ tall column.

## 3. FPGA Lookup Tables (K-LUTs) and Programmable Interconnect

Field-Programmable Gate Arrays (FPGAs) implement arbitrary combinational functions without custom masks using **$K$-input Lookup Tables ($K$-LUTs)**. A $K$-LUT stores the $2^K$-bit truth table of any $K$-variable Boolean function in small SRAM cells and selects one bit via a $2^K$-to-$1$ multiplexer tree controlled by the $K$ logic inputs. Consequently, any $K$-variable function—whether a simple AND or a $K$-input parity XOR—consumes identical area ($2^K$ configuration bits) and identical combinational LUT delay $t_{\text{LUT}}$. Functions exceeding $K$ inputs decompose via Shannon expansion across multiple LUTs, making programmable routing delay between LUTs the dominant critical-path term.

## 4. Worked Example: 4-Bit Synchronous vs. Ripple Counter, 6T SRAM Array, and 6-LUTs

Analyze three synthetic storage and FPGA blocks:
1. **8-bit ripple vs. synchronous counter ($t_{pcq} = 0.35\text{ ns}$, $t_{su} = 0.25\text{ ns}$, AND carry-chain per bit $= 0.15\text{ ns}$):** In a ripple counter, worst-case output settling reaches $8 \times 0.35 = 2.80\text{ ns}$ ($T_{\text{clk},\min} = 2.80 + 0.25 = 3.05\text{ ns} \implies 327.9\text{ MHz}$); in a synchronous counter with an $8$-input ripple-enable chain ($7$ two-input ANDs $= 1.05\text{ ns}$), $T_{\text{clk},\min} = 0.35 + 1.05 + 0.25 = 1.65\text{ ns}$ ($606.1\text{ MHz}$), nearly doubling clock speed while eliminating multi-bit output skew.
2. **SRAM sizing and capacity:** A $64\text{ KiB}$ ($524{,}288\text{-bit}$) SRAM organized as $1024\text{ rows} \times 512\text{ columns}$ uses a $10$-to-$1024$ row decoder ($10$ row address bits), a $512$-bit row buffer, and a $6$-to-$1$ column mux ($6$ column bits) to read $8$-bit bytes ($16$-bit byte address $= 2^{16}$ bytes). Total 6T transistors equal $524{,}288 \times 6 = 3{,}145{,}728$ core cell transistors.
3. **FPGA LUT packing:** Implementing a $4$-bit equality comparator ($8$ inputs: $A_{3..0}, B_{3..0}$) on $4$-LUTs ($16$ SRAM bits each) pairs one bit slice $(A_i, B_i)$ per $2$-input XNOR inside four $4$-LUTs (or two slices per $4$-LUT $= 2$ LUTs for bitwise equality), then combines all four results in one $4$-LUT AND gate—consuming $3$ four-LUTs ($48$ config bits) across $2$ LUT levels.

## 5. Model Assumptions and Scope Boundaries

Array capacity calculations omit sense-amplifier offset margins, ECC parity columns, and word-line boost circuits. DRAM refresh and virtual-memory caches are covered downstream in `computer-architecture-embedded-systems`.
