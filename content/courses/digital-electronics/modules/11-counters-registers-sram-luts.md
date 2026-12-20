# Counters, Shift Registers, Memory Arrays (SRAM/ROM), and FPGA LUT Mapping

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. First-Principles Derivation

### A. Counter Delay Scaling and Maximal-Length LFSR Algebra over $\text{GF}(2)$

Contrast four canonical $n$-bit state generators clocked at $f_{\text{clk}}$:
- **Asynchronous ripple counter:** Each bit clocks the next stage, so MSB settling time scales linearly as $T_{\text{ripple},\min} = n\,t_{pcq} + t_{su}$, forcing $f_{\max} \propto 1/n$ while creating $n$-bit staggered output glitches.
- **Synchronous binary / Gray counter:** All $n$ flops update simultaneously on `CLK` (skew bounded to $1\,t_{pcq}$), while the toggle-enable chain $T_i = \text{EN}\prod_{j=0}^{i-1} Q_j$ executes in $O(\log n)$ depth via a parallel-prefix AND tree (or $O(n)$ with a ripple AND chain). A **Johnson (twisted-ring) counter** feeds $\overline{Q_{n-1}}$ back to $D_0$, producing $2n$ unit-distance ($d_H = 1$) glitch-free states with zero combinational feedback logic.
- **Linear-Feedback Shift Register (LFSR) over $\text{GF}(2)$:** Represent the $n$-bit state vector $\mathbf{s}_k = [s_{k,0}, \dots, s_{k,n-1}]^T \in \text{GF}(2)^n$ updated via linear recurrence $s_{k+1,0} = \bigoplus_{i=1}^{n} c_i s_{k,i-1}$ and $s_{k+1,j} = s_{k,j-1}$ ($j \ge 1$). In matrix form over the binary finite field $\text{GF}(2)$:

$$\mathbf{s}_{k+1} = \mathbf{T}\,\mathbf{s}_k \pmod{2}, \qquad \det(\mathbf{T} - x\mathbf{I}) = p(x) = 1 + c_1 x + \dots + c_{n-1} x^{n-1} + x^n.$$

Because $\mathbf{T}\mathbf{0} = \mathbf{0}$, the all-zeros vector is a permanent lockup fixed point, leaving at most $2^n - 1$ non-zero states. Identifying $\mathbf{s}_k$ with polynomial $S_k(x) \in \text{GF}(2)[x] / (p(x))$, each clock cycle multiplies by $x \pmod{p(x)}$: $S_k(x) \equiv x^k S_0(x) \pmod{p(x)}$. The multiplicative group of the finite field $\text{GF}(2^n)^\times$ is cyclic of order $2^n - 1$; therefore the LFSR achieves **maximal period $L_{\max} = 2^n - 1$** if and only if $p(x)$ is a **primitive polynomial** over $\text{GF}(2)$ (irreducible and generating all non-zero field elements, with exactly $\varphi(2^n - 1) / n$ distinct primitive polynomials of degree $n$, where $\varphi$ is Euler's totient). Because only $2\text{–}4$ XOR taps feed $D_0$, an LFSR achieves $O(1)$ combinational feedback depth independent of $n$.

### B. 6T SRAM Static Noise Margin (SNM), Read-Disturb Voltage, and Write Sizing

Consider a 6T SRAM cell holding `0` at node $Q$ ($V_Q = 0$) and `1` at node $\overline{Q}$ ($V_{\overline{Q}} = V_{DD}$). During a **read access**, bit lines $\text{BL}$ and $\overline{\text{BL}}$ are precharged to $V_{DD}$ and word line $\text{WL}$ rises to $V_{DD}$. On the `0` side, access NMOS $M_5$ (in saturation: $V_{GS5} = V_{DD} - \Delta V_{\text{read}}$, $V_{DS5} = V_{DD} - \Delta V_{\text{read}}$) injects current onto node $Q$ while pull-down NMOS $M_1$ (in triode: $V_{GS1} = V_{DD}$, $V_{DS1} = \Delta V_{\text{read}}$) sinks it to ground. Equating $I_{D5,\text{sat}} = I_{D1,\text{tri}}$ in the square-law model with Cell Ratio $CR \equiv (W/L)_{\text{pd}} / (W/L)_{\text{acc}} = k_1 / k_5$ gives:

$$\frac{k_5}{2}(V_{DD} - \Delta V_{\text{read}} - V_{tn})^2 = k_1\!\left[(V_{DD} - V_{tn})\,\Delta V_{\text{read}} - \frac{1}{2}\Delta V_{\text{read}}^2\right].$$

Letting $U \equiv V_{DD} - V_{tn}$ and observing the exact algebraic identity $2 U \Delta V_{\text{read}} - \Delta V_{\text{read}}^2 = U^2 - (U - \Delta V_{\text{read}})^2$ converts the current balance immediately into:

$$(U - \Delta V_{\text{read}})^2 = CR\,\bigl[U^2 - (U - \Delta V_{\text{read}})^2\bigr] \implies (1 + CR)(U - \Delta V_{\text{read}})^2 = CR\,U^2.$$

Solving for the positive root yields the exact **peak read-disturb voltage bump**:

$$\Delta V_{\text{read}} = (V_{DD} - V_{tn})\!\left(1 - \sqrt{\frac{CR}{CR + 1}}\right).$$

To prevent destructive read upset (flipping the opposite inverter), $\Delta V_{\text{read}}$ must stay safely below $V_{tn}$ (preserving positive Read Static Noise Margin, the largest square inscribable inside the cross-coupled butterfly VTC curve), which demands $CR > 1$ (typically $CR \approx 1.5\text{–}2.0$).

During a **write access** (overwriting stored `1` at $\overline{Q}$ by pulling $\overline{\text{BL}} = 0$ with $\text{WL} = V_{DD}$), access NMOS $M_6$ (in triode) must pull node $\overline{Q}$ down below $V_{tn}$ against pull-up PMOS $M_4$ (in saturation). Defining Pull-Up Ratio $PR \equiv (W/L)_{\text{pu}} / (W/L)_{\text{acc}}$ and mobility ratio $\mu_r = \mu_p / \mu_n$, equating $I_{D6,\text{tri}} = I_{D4,\text{sat}}$ yields the steady node voltage during write contention:

$$V_{\text{write}} = (V_{DD} - V_{tn}) - \sqrt{(V_{DD} - V_{tn})^2 - \mu_r\,PR\,(V_{DD} - |V_{tp}|)^2} < V_{tn}.$$

Because lowering $V_{\text{write}}$ requires a *small* $PR < 1$ (strong access NMOS vs. weak PMOS) while lowering $\Delta V_{\text{read}}$ requires a *large* $CR > 1$ (strong pull-down NMOS vs. weak access NMOS), 6T SRAM sizing faces an inherent physical tug-of-war centered on $(W/L)_{\text{acc}}$.

### C. $K$-Input FPGA LUT Truth-Table Capacity and Shannon Decomposition Bounds

A single $K$-input Lookup Table ($K$-LUT) stores the complete canonical truth table of any $K$-variable Boolean function in $2^K$ configuration SRAM cells routed through a $2^K$-to-$1$ multiplexer tree, thus realizing all $2^{2^K}$ possible $K$-variable functions at fixed delay $t_{\text{LUT}}(K) \approx O(K)$ and area $A_{\text{LUT}}(K) = O(2^K)$. Implementing an arbitrary $n$-variable function ($n > K$) by applying Shannon's expansion recursively across $n - K$ control variables partitions the truth table into $2^{n-K}$ residual $K$-variable cofactors (each mapped onto one $K$-LUT) combined by a selection mux tree of $2^{n-K} - 1$ two-to-one muxes (or packed into extra $K$-LUTs):

$$N_{\text{LUT}}(n, K) \le 2^{n-K} + \left\lceil \frac{2^{n-K} - 1}{K - 1} \right\rceil \quad\text{(worst-case universal upper bound)}, \qquad B_{\text{cfg}} = N_{\text{LUT}} \cdot 2^K.$$

Larger $K$ shrinks logic depth (reducing slow programmable inter-LUT routing hops), yet doubles configuration SRAM and mux area per LUT for every $+1$ increase in $K$. Minimizing total FPGA area-delay product balances these opposing exponential ($2^K$) and logarithmic ($1/\log_2 K$) costs right around $K = 4\text{–}6$, matching commercial $6$-LUT fracturable FPGA slices (which split into two $5$-LUTs sharing inputs).

## 5. Quantitative Scaling & Regime Comparison

| Storage / Sequence Block | States / Bits | Critical-Path Scaling | Core Area / Transistor Scaling | Glitch / Stability Hazard | Primary Design Role |
| --- | --- | --- | --- | --- | --- |
| Asynchronous ripple counter ($n$-bit) | $2^n$ | $O(n)$ ($n\,t_{pcq}$) | $n$ flops (minimal logic) | Severe staggered multi-bit skew | Low-speed clock-frequency dividers only |
| Synchronous binary counter ($n$-bit) | $2^n$ | $O(\log n)$ (prefix enable) | $n$ flops + enable tree | Clean synchronous output edge | Address generators, timers, DMA counters |
| Johnson twisted-ring counter ($n$-bit) | $2n$ | $O(1)$ ($1$ inverter) | $n$ flops | Glitch-free $d_H = 1$ decoding | Phase generators, one-hot ring sequencers |
| Maximal-length LFSR ($n$-bit) | $2^n - 1$ | $O(1)$ ($2\text{–}4$ XOR taps) | $n$ flops + few XORs | All-zeros lockup without preset | PRNGs, BIST, CRC encoders, scramblers |
| 6T SRAM array ($M$ bits, $2^R \times 2^C$) | $M$ | $O(\sqrt{M})$ wire RC + sense amp | $6M$ core transistors + periphery | $CR > 1$ read vs. $PR < 1$ write conflict | On-chip caches, scratchpads, FIFOs |
| FPGA $K$-LUT fabric | $2^K$ cfg bits/LUT | $t_{\text{LUT}} + t_{\text{route}}$ | $O(2^K)$ SRAM + mux per LUT | Inter-LUT routing dominates delay | Reconfigurable combinational logic |

## 6. Worked Example: 4-Bit Synchronous vs. Ripple Counter, 6T SRAM Array, and 6-LUTs

Analyze three synthetic storage and FPGA blocks:
1. **8-bit ripple vs. synchronous counter ($t_{pcq} = 0.35\text{ ns}$, $t_{su} = 0.25\text{ ns}$, AND carry-chain per bit $= 0.15\text{ ns}$):** In a ripple counter, worst-case output settling reaches $8 \times 0.35 = 2.80\text{ ns}$ ($T_{\text{clk},\min} = 2.80 + 0.25 = 3.05\text{ ns} \implies 327.9\text{ MHz}$); in a synchronous counter with an $8$-input ripple-enable chain ($7$ two-input ANDs $= 1.05\text{ ns}$), $T_{\text{clk},\min} = 0.35 + 1.05 + 0.25 = 1.65\text{ ns}$ ($606.1\text{ MHz}$), nearly doubling clock speed while eliminating multi-bit output skew.
2. **SRAM sizing and capacity:** A $64\text{ KiB}$ ($524{,}288\text{-bit}$) SRAM organized as $1024\text{ rows} \times 512\text{ columns}$ uses a $10$-to-$1024$ row decoder ($10$ row address bits), a $512$-bit row buffer, and a $6$-to-$1$ column mux ($6$ column bits) to read $8$-bit bytes ($16$-bit byte address $= 2^{16}$ bytes). Total 6T transistors equal $524{,}288 \times 6 = 3{,}145{,}728$ core cell transistors.
3. **FPGA LUT packing:** Implementing a $4$-bit equality comparator ($8$ inputs: $A_{3..0}, B_{3..0}$) on $4$-LUTs ($16$ SRAM bits each) pairs one bit slice $(A_i, B_i)$ per $2$-input XNOR inside four $4$-LUTs (or two slices per $4$-LUT $= 2$ LUTs for bitwise equality), then combines all four results in one $4$-LUT AND gate—consuming $3$ four-LUTs ($48$ config bits) across $2$ LUT levels.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Random Dopant Fluctuation (RDF) Collapsing 6T SRAM SNM:** At scaled process nodes, statistical variations of individual dopant atoms across millions of minimum-size 6T cells cause random $V_t$ mismatches between matched pull-down and access transistors—driving tail cells below zero read or write SNM even when nominal $CR$ and $PR$ look safe, motivating decoupled $8\text{T}$ SRAM cells (separate read port) and word-line underdrive/negative-bitline write-assist circuits.
2. **Half-Selected Column Read-Disturb During Masked Writes:** When an SRAM row asserts $\text{WL} = V_{DD}$ to write only one byte via column multiplexing, every *other* unselected column on that active word line experiences a full dummy read disturb ($\Delta V_{\text{read}}$) while its bit lines stay precharged—forcing cells to satisfy strict read stability even during write cycles.
3. **LFSR All-Zeros Power-On Lockup:** An XOR-feedback LFSR initialized to `00...0` at power-up (or struck into `00...0` by a soft-error upset) remains frozen at zero forever unless asynchronous reset forces a non-zero seed (e.g., `0x01`) or a zero-detection NOR term injects a `1` automatically.
4. **FPGA Routing Delay Dominating Intrinsic LUT Delay:** Counting LUT levels alone dramatically underestimates FPGA critical-path delay because programmable switch-box pass transistors and long metal routing tracks typically contribute $60\text{–}80\%$ of total path delay, making placement locality and fan-out replication just as critical as minimizing LUT depth.

Array capacity calculations omit sense-amplifier offset margins, ECC parity columns, and word-line boost circuits. DRAM refresh and virtual-memory caches are covered downstream in `computer-architecture-embedded-systems`. Foundry SRAM characterization, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside this synthetic module.
