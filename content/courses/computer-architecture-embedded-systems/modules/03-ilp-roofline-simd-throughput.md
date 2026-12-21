# Instruction-Level Parallelism, Roofline Arithmetic Intensity, and SIMD Throughput

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Superscalar Issue Width and Dataflow Critical-Path Bounds

Scalar in-order pipelining caps instruction throughput at $\text{IPC} \le 1.0$. To exceed one instruction per cycle, superscalar processors fetch, decode, and dispatch up to $W$ instructions per cycle into parallel functional units. Yet architectural issue width $W$ rarely translates into $W\times$ speedup because three structural limits constrain Instruction-Level Parallelism (ILP):
1. **True data dependences (`RAW`):** A chain of $L$ dependent floating-point or integer operations with unit latency requires at least $L$ cycles regardless of $W$.
2. **Loop-carried dependences:** If iteration $i$ of a recurrence (such as an IIR filter $y[i] = a \cdot y[i-1] + b \cdot x[i]$) depends on iteration $i - d$ across a chain of latency $\Delta_{\text{rec}}$ cycles, the minimum Initiation Interval ($\text{II}_{\min}$) between successive loop iterations is bounded by:
   $$\text{II}_{\min} = \left\lceil \frac{\Delta_{\text{rec}}}{d} \right\rceil \quad \text{cycles/iteration},$$
   even on an infinitely wide machine without speculative value prediction.
3. **Control-flow and memory disambiguation limits:** Basic blocks average only 4–7 instructions between branches, forcing deep speculation or loop unrolling to expose independent work across basic-block boundaries.

## 2. SIMD Vector Lanes and Tail-Remainder Overhead

Data-Parallel Single-Instruction Multiple-Data (SIMD) extensions apply one decoded instruction to $N_{\text{lanes}}$ packed elements in parallel (for instance, four `32-bit` floats in a `128-bit` vector register). Using one instruction fetch/decode for $N_{\text{lanes}}$ arithmetic operations amortizes front-end power and boosts peak compute rate:

$$P_{\text{peak}} = N_{\text{cores}} \times f_{\text{clk}} \times N_{\text{pipes}} \times N_{\text{lanes}} \times \text{ops}_{\text{inst}},$$

where $\text{ops}_{\text{inst}} = 2$ when a fused multiply-add (FMA) unit performs one multiplication and one addition per lane per cycle.

When vectorizing a finite array of length $M$ elements over vector width $N_{\text{lanes}}$, the loop requires $\lfloor M / N_{\text{lanes}} \rfloor$ full vector iterations plus $M \bmod N_{\text{lanes}}$ scalar tail elements (or masked remainder lanes). Effective vector utilization is:

$$\eta_{\text{vec}} = \frac{M}{N_{\text{lanes}} \lceil M / N_{\text{lanes}} \rceil},$$

demonstrating why short embedded sensor vectors ($M = 10$ with $N_{\text{lanes}} = 8$, giving $\eta_{\text{vec}} = 10/16 = 0.625$) achieve far below nominal peak SIMD throughput.

## 3. The Roofline Model and Arithmetic Intensity

Achieving high peak FLOP/s on an arithmetic core is useless if external memory bandwidth starves the functional units. The Roofline model captures the minimum-bound interaction between compute ceiling $P_{\text{peak}}$ ($\text{GFLOP/s}$ or $\text{GOP/s}$) and sustained memory bandwidth $B_{\text{mem}}$ ($\text{GB/s}$) through **arithmetic intensity** $I$:

$$I = \frac{W_{\text{ops}}}{Q_{\text{bytes}}} \quad \left[\frac{\text{FLOP}}{\text{byte}}\right],$$

where $W_{\text{ops}}$ is total floating-point (or arithmetic) operations executed and $Q_{\text{bytes}}$ is total bytes transferred across the target memory boundary (typically DRAM or off-chip SRAM).

Under the Roofline ceiling, attainable performance $P_{\text{att}}(I)$ cannot exceed either peak compute or bandwidth-supplied rate:

$$P_{\text{att}}(I) = \min\!\left(P_{\text{peak}},\; I \cdot B_{\text{mem}}\right).$$

Setting $P_{\text{peak}} = I^* \cdot B_{\text{mem}}$ defines the architecture's **ridge point** (machine balance):

$$I^* = \frac{P_{\text{peak}}}{B_{\text{mem}}} \quad \left[\frac{\text{FLOP}}{\text{byte}}\right].$$

- If $I < I^*$, the kernel is **memory-bandwidth bound**: upgrading SIMD width or clock frequency yields zero speedup unless $I$ or $B_{\text{mem}}$ increases.
- If $I > I^*$, the kernel is **compute bound**: improving memory bandwidth alone leaves performance flat at $P_{\text{peak}}$.

Loop tiling (blocking) keeps reused matrix tiles or stencil windows inside L1/L2 cache or scratchpad SRAM, reducing $Q_{\text{bytes}}$ moved across off-chip memory and shifting $I$ rightward past $I^*$.

## 4. First-Principles Derivation

### A. Superscalar Issue Width vs. Dataflow Dependency-Graph ILP Ceiling

Represent a dynamic instruction window as a directed acyclic graph (DAG) $G = (V, E)$ where each node $v \in V$ represents an operation of execution latency $\ell(v)$ cycles and each directed edge $(u \to v) \in E$ represents a true RAW data dependence (after register renaming eliminates false WAR and WAW anti-/output dependences). Let total work be $W_{\mathrm{tot}} = |V|$ instructions and let the longest weighted path (critical-path span) be $L_{\mathrm{crit}} = \max_{\pi \in G} \sum_{v \in \pi} \ell(v)$ cycles. On a $W$-wide superscalar machine, total completion cycles $T_W$ must satisfy both the issue-width work bound $T_W \ge W_{\mathrm{tot}} / W$ and the sequential span bound $T_W \ge L_{\mathrm{crit}}$:

$$T_W \ge \max\!\left(\frac{W_{\mathrm{tot}}}{W},\; L_{\mathrm{crit}}\right) \implies \mathrm{IPC} = \frac{W_{\mathrm{tot}}}{T_W} \le \min\!\left(W,\; \frac{W_{\mathrm{tot}}}{L_{\mathrm{crit}}}\right).$$

The ratio $\mathrm{ILP}_{\mathrm{avg}} = W_{\mathrm{tot}} / L_{\mathrm{crit}}$ is the intrinsic parallelism ceiling of the dependence graph. Widening issue width $W$ beyond $\mathrm{ILP}_{\mathrm{avg}}$ adds quadratic wakeup/select CAM complexity ($\propto W^2$) without shortening $L_{\mathrm{crit}}$. Inside loops with recurrence cycle latency $\Delta_{\mathrm{rec}}$ spanning $d$ iterations, unrolling by $U$ cannot beat the recurrence initiation bound $\mathrm{II}_{\min} = \lceil \Delta_{\mathrm{rec}} / d \rceil$ unless algebraic associativity (e.g., splitting one scalar accumulator into $k$ independent partial sums) breaks the dependence cycle.

### B. Derivation of the Williams–Waterman–Patterson Roofline Bound

Consider a kernel performing $W_{\mathrm{ops}}$ arithmetic operations while transferring at least $Q_{\mathrm{bytes}}$ bytes across a target memory interface of peak sustained bandwidth $\mathrm{BW}$. The hardware cannot retire operations faster than peak compute time $t_{\mathrm{comp}} = W_{\mathrm{ops}} / P_{\mathrm{peak}}$, nor move required bytes faster than traffic time $t_{\mathrm{mem}} = Q_{\mathrm{bytes}} / \mathrm{BW}$. Under best-case full compute-memory overlap (perfect latency hiding), total runtime is bounded below by the larger of the two:

$$T_{\mathrm{exec}} \ge \max\!\left(t_{\mathrm{comp}},\; t_{\mathrm{mem}}\right) = \max\!\left(\frac{W_{\mathrm{ops}}}{P_{\mathrm{peak}}},\; \frac{Q_{\mathrm{bytes}}}{\mathrm{BW}}\right).$$

Dividing $W_{\mathrm{ops}}$ by $T_{\mathrm{exec}}$ and substituting operational (arithmetic) intensity $I = W_{\mathrm{ops}} / Q_{\mathrm{bytes}}$ yields the exact Roofline upper envelope:

$$P(I) = \frac{W_{\mathrm{ops}}}{T_{\mathrm{exec}}} \le \frac{W_{\mathrm{ops}}}{\max\!\left(\frac{W_{\mathrm{ops}}}{P_{\mathrm{peak}}},\; \frac{Q_{\mathrm{bytes}}}{\mathrm{BW}}\right)} = \min\!\left(P_{\mathrm{peak}},\; I \cdot \mathrm{BW}\right).$$

Setting the two branches equal determines the unique ridge-point operational intensity $I^*$:

$$P_{\mathrm{peak}} = I^* \cdot \mathrm{BW} \implies I^* = \frac{P_{\mathrm{peak}}}{\mathrm{BW}}.$$

For a blocked $N \times N$ matrix-matrix multiply tiled into $b \times b$ blocks resident in L1/SRAM ($3b^2 \cdot s_{\mathrm{el}} \le C_{\mathrm{L1}}$, element size $s_{\mathrm{el}}$ bytes), each tile performs $2b^3$ FLOPs while transferring $3b^2 s_{\mathrm{el}}$ bytes, giving $I_{\mathrm{tile}} = 2b / (3 s_{\mathrm{el}}) \propto \sqrt{C_{\mathrm{L1}} / s_{\mathrm{el}}}$—explaining why cache capacity sets the maximum attainable arithmetic intensity.

### C. SIMD Vector-Lane Tail-Efficiency Loss

Let a vector loop process $M = q N_{\mathrm{lanes}} + r$ elements ($q = \lfloor M / N_{\mathrm{lanes}} \rfloor$, remainder $r \in \{0, \dots, N_{\mathrm{lanes}} - 1\}$). Under predicated/masked SIMD execution, the remainder consumes one full vector issue slot with $N_{\mathrm{lanes}} - r$ idle lanes, yielding fractional lane efficiency:

$$\eta_{\mathrm{vec}}(M, N_{\mathrm{lanes}}) = \frac{M}{N_{\mathrm{lanes}} \lceil M / N_{\mathrm{lanes}} \rceil} = \frac{q N_{\mathrm{lanes}} + r}{(q + \mathbf{1}_{r > 0}) N_{\mathrm{lanes}}}.$$

Under an unmasked scalar cleanup loop (1 element/cycle instead of $N_{\mathrm{lanes}}$), the cleanup consumes $r$ cycles while the body takes $q$ cycles, giving effective SIMD speedup $S_{\mathrm{SIMD}} = M / (q + r)$—which collapses sharply for short embedded state vectors ($M \lesssim 2 N_{\mathrm{lanes}}$) because each remainder element costs $N_{\mathrm{lanes}}\times$ as many cycles as a vectorized element!

### D. Quantitative Scaling & Regime Comparison

| Execution Regime | Governing Bound | Effect of Doubling SIMD Width $N_{\mathrm{lanes}}$ | Effect of Doubling Memory $\mathrm{BW}$ |
| --- | --- | --- | --- |
| Memory-bound ($I < I^*$) | $P = I \cdot \mathrm{BW}$ | $1.0\times$ (zero speedup; $I^*$ doubles) | $2.0\times$ (until $I \ge I^*_{\mathrm{new}}$) |
| Compute-bound ($I > I^*$) | $P = P_{\mathrm{peak}}$ | Up to $2.0\times$ (if $I$ stays $\ge 2 I^*$) | $1.0\times$ (bandwidth already slack) |
| Dependence-bound loop | $\mathrm{IPC} \le W_{\mathrm{tot}}/L_{\mathrm{crit}}$, $\mathrm{II} \ge \lceil\Delta_{\mathrm{rec}}/d\rceil$ | Zero without recurrence breaking | Zero (ALU latency chain dominates) |
| Short-vector SIMD ($M \approx N_{\mathrm{lanes}} + 1$) | $\eta_{\mathrm{vec}} = M / (N_{\mathrm{lanes}}\lceil M/N_{\mathrm{lanes}}\rceil)$ | Can drop $\eta_{\mathrm{vec}}$ toward $0.50$ | Minimal unless streaming-bound |

## 5. Worked Example: Synthetic DSP Accelerator `VecCore-R3`

Consider embedded vector processor `VecCore-R3` clocked at $f_{\text{clk}} = 400.0\text{ MHz}$ ($0.400\text{ GHz}$) with $1$ core, $1$ SIMD FMA pipeline ($\text{ops}_{\text{inst}} = 2$), and $N_{\text{lanes}} = 4$ single-precision float lanes (`128-bit` SIMD), connected to off-chip memory delivering sustained bandwidth $B_{\text{mem}} = 3.20\text{ GB/s}$.

1. **Peak compute ceiling:**
   $$P_{\text{peak}} = 0.400\text{ GHz} \times 1 \times 4 \times 2 = 3.20\text{ GFLOP/s}.$$
2. **Roofline ridge point:**
   $$I^* = \frac{3.20\text{ GFLOP/s}}{3.20\text{ GB/s}} = 1.00\text{ FLOP/byte}.$$
3. **Kernel A (vector dot-product `dot`, no cache reuse across streams):** Each iteration reads two `4-byte` floats ($8\text{ bytes}$) and performs $2$ FLOPs (1 multiply + 1 add). Thus $I_A = 2 / 8 = 0.250\text{ FLOP/byte} < I^*$. Attainable performance is memory-bound:
   $$P_{\text{att}}(I_A) = \min(3.20,\; 0.250 \times 3.20) = 0.800\text{ GFLOP/s},$$
   reaching only $25\%$ of peak compute.
4. **Kernel B (tiled $8\times 8$ matrix-vector or FIR block filter with $I_B = 2.00\text{ FLOP/byte}$):** Because $I_B > I^*$, the kernel moves onto the flat compute roof:
   $$P_{\text{att}}(I_B) = \min(3.20,\; 2.00 \times 3.20) = 3.20\text{ GFLOP/s}.$$
   If a non-FMA scalar baseline reached $0.40\text{ GFLOP/s}$, tiled SIMD achieves an $8.0\times$ speedup on Kernel B, whereas Kernel A remains capped at $2.0\times$ unless data types shrink (`fp16` doubles $I_A$ to $0.50\text{ FLOP/byte}$, doubling $P_{\text{att}}$ to $1.60\text{ GFLOP/s}$).

## 6. Model Breakdown & Microarchitectural Confounders

The naive Roofline model assumes zero cache conflict misses beyond compulsory traffic, perfect compute/memory overlap (no serialization between load misses and FMA issue), and uniform unit-stride SIMD loads without lane divergence. In practice, non-contiguous gather/scatter strides fetch whole cache lines while consuming single elements (multiplying real $Q_{\mathrm{bytes}}$ and depressing effective $I$ below algorithmic $I$), write-allocate caches add hidden read-for-ownership traffic on streaming stores (requiring $1.5\times$ the expected DRAM bytes on `AXPY`-style loops), and floating-point non-associativity prevents compilers from auto-splitting reduction chains without explicit reassociation. All hardware specifications above are synthetic analytical models; no compiler flag recipe, commercial processor benchmark, or functional-safety certification claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
