# Memory Hierarchy, Cache-Oblivious Blocked Matrix Kernels, Roofline Bounds & SIMD Vectorization

## Learning aims

Two C++ or Rust implementations of the exact same $\Theta(n^3)$ dense matrix multiplication—executing the identical $2 n^3$ floating-point operations—can differ in wall-clock runtime by **$40\times$ to $100\times$** on the exact same workstation CPU! Asymptotic Word-RAM operation counts alone cannot explain that gap because modern CPUs compute far faster than DRAM can feed them: an L1 cache hit takes $\sim 4$ clock cycles ($\sim 1\ \mathrm{ns}$), whereas a DRAM cache miss stalls the core for $\sim 200$–$300$ cycles while hundreds of floating-point execution units sit idle.

This module bridges asymptotic algorithms and physical silicon performance engineering. You will derive **Average Memory Access Time (AMAT)** and invert it for cache hit rate $h$, analyze **cache-aware and cache-oblivious tiled matrix kernels** under the ideal tall-cache model, construct the **Williams–Waterman–Patterson Roofline model** ($P_{\mathrm{att}}(I) = \min(B_{\max} I, P_{\max})$ and ridge point $I^* = P_{\max}/B_{\max}$), calculate **SIMD vector lane peak throughput** (AVX2/AVX-512 FMA), and quantify why **Structure-of-Arrays (SoA)** data layouts maximize 64-byte cache-line spatial locality over **Array-of-Structures (AoS)**.

## Memory hierarchy, AMAT, and spatial data layouts (AoS vs. SoA)

Modern scientific compute nodes organize memory into a strict speed-versus-capacity pyramid: SIMD registers ($\sim 1\ \mathrm{KB}$, 1 cycle), L1 data cache ($\sim 32$–$64\ \mathrm{KB}$, $\sim 1$–$4$ cycles), L2 cache ($\sim 256\ \mathrm{KB}$–$1\ \mathrm{MB}$), shared L3 cache ($\sim 16$–$64\ \mathrm{MB}$), and main DRAM ($\sim 32$–$256\ \mathrm{GB}$, $\sim 200$ cycles). Data moves between levels in fixed **64-byte cache lines**.

For a single-level cache model with hit latency $t_1$, miss penalty $t_m$, and hit probability $h \in [0, 1]$ (miss rate $1 - h$), **Average Memory Access Time (AMAT)** is:

$$
\mathrm{AMAT} = t_1 + (1 - h)\,t_m \implies h = 1 - \frac{\mathrm{AMAT} - t_1}{t_m}.
$$

Because $t_m \gg t_1$, even a $3\%$ miss rate more than doubles effective memory latency!

Data layout directly controls compulsory spatial cache misses during scientific sweeps:
- **Array-of-Structures (AoS):** Stores structs contiguously (`[x0, y0, z0, m0, x1, y1, z1, m1, ...]`). A loop updating only `x` coordinates loads $75\%$ unused fields into every 64-byte cache line and forces expensive SIMD gather/scatter instructions.
- **Structure-of-Arrays (SoA):** Packs each field into its own contiguous array (`x[0..N-1], y[0..N-1], ...`). A sequential sweep over 4-byte `float32` elements packs $64 / 4 = 16$ consecutive operands into a single 64-byte cache line: element $0$ incurs $1$ compulsory cache miss while elements $1$ through $15$ hit directly in L1, delivering a **$15 / 16 = 93.75\%$** spatial hit rate and contiguous unit-stride SIMD vector loads!

## Derivation: blocked matrix intensity, cache-oblivious recursion, Roofline bounds, and SIMD throughput

### 1. Arithmetic intensity of cache-blocked matrix multiplication

Define **arithmetic intensity** $I$ as the ratio of useful floating-point operations executed to total bytes transferred between DRAM and fast cache:

$$
I = \frac{\text{FLOPs}}{\text{Bytes transferred}}.
$$

For an unblocked naive $n \times n$ matrix multiply $C \leftarrow C + A B$ where $n$ exceeds L3 cache, every inner-loop dot product streams an entire column of $B$ from DRAM, achieving $I \approx 2 / (8 \text{ or } 16) \le 0.25\ \mathrm{FLOP/byte}$—deeply memory-starved!

Now partition $A, B, C$ into **$b \times b$ square tiles** sized so all three tiles fit simultaneously in fast cache ($3 b^2 w \le M$, where $w = 8$ bytes for FP64). Multiplying one $b \times b$ tile pair executes $2 b^3$ FLOPs ($b^3$ multiplies + $b^3$ adds) while loading $3 b^2$ elements ($3 b^2 w$ bytes) into cache:

$$
I_{\mathrm{blocked}}(b) = \frac{2 b^3}{3 b^2\,w} = \frac{2 b}{3 w}.
$$

For double precision ($w = 8$ bytes/element), $I_{\mathrm{blocked}}(b) = \frac{2 b}{24} = \frac{b}{12}$ FLOP/byte! Growing tile size $b$ lifts arithmetic intensity **linearly with $b$**, slashing DRAM traffic by $\Theta(b) = \Theta(\sqrt{M})$ down to the Hong–Kung I/O lower bound $\Theta(n^3 / (B \sqrt{M}))$ cache misses!

Even better, **cache-oblivious recursive divide-and-conquer matrix multiplication** (splitting the largest matrix dimension in half down to a small base case) achieves the **exact same optimal $\Theta(n^3 / (B \sqrt{M}))$ cache-miss bound simultaneously across L1, L2, L3, and SSD**—without ever hard-coding machine-specific cache sizes $M$ or line widths $B$—provided the hardware satisfies the **tall-cache assumption** $M = \Omega(B^2)$ (cache holds at least $\Omega(B)$ cache lines so a $B \times B$ tile fits!).

### 2. The Roofline performance bound and ridge point $I^*$

A processor's sustained throughput $P_{\mathrm{att}}$ (in GFLOP/s) is simultaneously bounded above by its **peak vector compute ceiling** $P_{\max}$ (GFLOP/s) and by the product of **sustained memory bandwidth** $B_{\max}$ (GB/s) times the kernel's **arithmetic intensity** $I$ (FLOP/byte):

$$
P_{\mathrm{att}}(I) = \min\bigl(B_{\max}\,I,\; P_{\max}\bigr), \qquad I^* = \frac{P_{\max}}{B_{\max}}.
$$

The crossover intensity $I^*$ is the **Roofline ridge point**:
- **Memory-bound regime ($I < I^*$):** Performance climbs linearly along $B_{\max} I$. Buying a faster CPU clock or adding AVX-512 vector lanes delivers **zero speedup** unless you first raise $I$ via cache blocking or operator fusion!
- **Compute-bound regime ($I \ge I^*$):** Performance saturates at $P_{\max}$. Now SIMD vectorization, FMA utilization, and instruction-level parallelism govern runtime.

### 3. Single-core SIMD vector peak throughput

A modern CPU core executes **Single Instruction, Multiple Data (SIMD)** fused multiply-add (FMA) instructions operating on $L_{\mathrm{lanes}} = W_{\mathrm{reg}} / W_{\mathrm{elem}}$ parallel floating-point lanes per cycle across $N_{\mathrm{ports}}$ vector FMA pipelines at frequency $f_{\mathrm{GHz}}$:

$$
P_{\mathrm{core}} = L_{\mathrm{lanes}} \times 2\;\text{(FMA ops/inst)} \times N_{\mathrm{ports}} \times f_{\mathrm{GHz}}.
$$

For 256-bit AVX2 registers holding FP64 (`64`-bit) numbers, $L_{\mathrm{lanes}} = 256 / 64 = 4$ lanes; switching to FP32 doubles lane count to $8$ lanes!

## Fully worked example

Verify six concrete memory-hierarchy, Roofline, and SIMD calculations matching our Module 11 practice bank (including our fixed-axis Roofline graph):

1. **Roofline ridge point ($P_{\max} = 320.0\ \mathrm{GFLOP/s}$, $B_{\max} = 40.0\ \mathrm{GB/s}$):**
   $$
   I^* = \frac{320.0}{40.0} = 8.00\ \mathrm{FLOP/byte}.
   $$
   (For a faster vector unit with $P_{\max} = 480.0\ \mathrm{GFLOP/s}$ and $B_{\max} = 40.0\ \mathrm{GB/s}$, the ridge point shifts rightward to $I^* = 12.00\ \mathrm{FLOP/byte}$, demanding larger tiles to stay compute-bound!)

2. **Cache-blocked FP64 matrix multiply arithmetic intensity ($b = 96$, $w = 8$ bytes):**
   $$
   I_{\mathrm{blocked}} = \frac{96}{12} = 8.00\ \mathrm{FLOP/byte},
   $$
   landing right on the $I^* = 8.00$ ridge point!

3. **Inverting AMAT for L1 cache hit rate ($t_1 = 1.0\ \mathrm{cycle}$, $t_m = 40.0\ \mathrm{cycles}$, $\mathrm{AMAT} = 2.25\ \mathrm{cycles}$):**
   $$
   1 - h = \frac{2.25 - 1.00}{40.0} = \frac{1.25}{40.0} = 0.03125 \implies h = 100(1 - 0.03125) = 96.875\%.
   $$
   (Note the tight complement-scaled tolerance of $0.30\%$ ensures $100\%$ is strictly rejected!)

4. **AVX2 FP64 single-core peak throughput ($256$-bit registers = $4$ FP64 lanes, FMA = $2$ ops, $2$ FMA ports, $f = 2.50\ \mathrm{GHz}$):**
   $$
   P_{\mathrm{core}} = 4 \times 2 \times 2 \times 2.50 = 40.0\ \mathrm{GFLOP/s}.
   $$

5. **SoA contiguous `float32` spatial cache-line hit rate (4-byte elements, 64-byte line = 16 elements/line):**
   One compulsory miss followed by 15 hits yields:
   $$
   h_{\mathrm{spatial}} = 100 \times \frac{15}{16} = 93.75\%.
   $$

6. **Synthetic Roofline profile ($B_{\max} = 32\ \mathrm{GB/s}$, $P_{\max} = 256\ \mathrm{GFLOP/s}$, ridge $I^* = 8.0$):**
   Attained throughput rises linearly across the memory-bound ramp at $I = 1.0 \to 32.0\ \mathrm{GFLOP/s}$ and $I = 4.0 \to 128.0\ \mathrm{GFLOP/s}$, then saturates flat on the compute ceiling at $I = 12.0 \to 256.0\ \mathrm{GFLOP/s}$.

## Regimes and model breakdown

Four microarchitectural effects degrade attained throughput below the idealized Roofline ceiling:

- **Power-of-two cache-set conflict thrashing:** Set-associative caches map addresses separated by exact powers of two (e.g., row strides of $4096$ bytes) into the *same* cache sets, causing catastrophic thrashing even when total tile size fits well inside L1 (seen in Virtual Lab row `R6`, Module 13)! Padding leading matrix dimensions by one cache line cures conflict misses immediately.
- **TLB misses & NUMA remote memory hops:** Large strided arrays thrash the Translation Lookaside Buffer (TLB) and pull memory across inter-socket interconnects at half local DRAM bandwidth; hugepages and first-touch NUMA allocation restore full bandwidth.
- **SIMD frequency throttling & branch divergence:** Heavy AVX-512 instructions can lower CPU boost frequency, and unpredicated `if` branches inside inner loops prevent auto-vectorization unless rewritten with branchless masks.

All Roofline bounds, synthetic cycle penalties, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
