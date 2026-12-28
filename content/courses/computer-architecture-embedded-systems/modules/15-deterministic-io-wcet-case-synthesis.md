# Cumulative Synthesis and Deterministic-I/O / WCET Failure Case Analysis

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Cross-Layer Coupling Across Architecture, I/O, and Scheduling

Earlier modules isolated pipeline CPI, cache AMAT, DMA bus utilization, interrupt jitter, real-time scheduling, memory barriers, and DVFS energy budgets. In real embedded controllers, these layers couple strongly—and violating a single interface invariant breaks assumptions across multiple layers simultaneously:
1. **Cache & bus contention $\to$ WCET inflation:** A task's execution time $C_i$ scales inversely with effective clock frequency $f_{\text{clk}}$ and linearly with $\text{CPI}_{\text{eff}}$ (including memory stalls $\Delta\text{CPI}_{\text{mem}}$ and DMA bus cycle-stealing). A modest L2 miss-rate jump or unthrottled DMA burst stretches $C_i$ across all tasks, pushing an otherwise safe Rate Monotonic schedule past a critical preemption boundary.
2. **Missing memory fences $\to$ silent I/O corruption:** Even when every deadline passes ($R_i \le D_i$) and bus utilization is low ($U_{\text{bus}} < 50\%$), marking a DMA buffer pointer `volatile` without a cache clean + hardware memory fence (`DSB` / `fence w,o`) allows stale payload reads in weakly ordered cores.
3. **DVFS scaling $\to$ nonlinear deadline coupling:** Lowering $(V_{DD}, f_{\text{clk}})$ cuts dynamic energy quadratically, yet multiplies pure CPU compute segments of $C_i$ by $f_{\text{nom}} / f_{\text{low}}$, shrinking available RTA slack and raising sensitivity to mutex blocking $B_i$.

## 2. Case Anatomy: Synthetic Telemetry-Control Node `FaultNode-X15`

Consider synthetic embedded node `FaultNode-X15` executing three periodic Rate Monotonic tasks on a single core nominally clocked at $f_{\text{nom}} = 100.0\text{ MHz}$:
- $\tau_1$ (fast sensor DMA consumer, $T_1 = D_1 = 4.00\text{ ms}$): nominal $C_{1,\text{nom}} = 0.80\text{ ms}$.
- $\tau_2$ (mid-rate control filter, $T_2 = D_2 = 10.00\text{ ms}$): nominal $C_{2,\text{nom}} = 2.00\text{ ms}$.
- $\tau_3$ (telemetry aggregator sharing SPI bus mutex $M_{\text{spi}}$, $T_3 = D_3 = 20.00\text{ ms}$): nominal $C_{3,\text{nom}} = 4.40\text{ ms}$, with Priority Ceiling Protocol blocking bound $B_3 = 0.0\text{ ms}$ (lowest priority; $\tau_1$ has $B_1 = 0.60\text{ ms}$ and $\tau_2$ has $B_2 = 0.60\text{ ms}$ when $\tau_3$ holds $M_{\text{spi}}$).

Under nominal conditions:
$$U_{\text{nom}} = \frac{0.80}{4.00} + \frac{2.00}{10.00} + \frac{4.40}{20.00} = 0.200 + 0.200 + 0.220 = 0.620 < U_{\text{LL}}(3) = 0.7798.$$
Because $U_{\text{nom}} = 0.620$ lies below the Liu-Layland bound, all three tasks are schedulable. The exact response time of $\tau_3$ is the smallest fixed point of the response-time recurrence, found by iterating upward from $R_3^{(0)} = 4.40\text{ ms}$:
- $R_3^{(1)} = 4.40 + \lceil 4.40/4 \rceil(0.80) + \lceil 4.40/10 \rceil(2.00) = 4.40 + 2(0.80) + 1(2.00) = 8.00\text{ ms}$
- $R_3^{(2)} = 4.40 + \lceil 8.00/4 \rceil(0.80) + \lceil 8.00/10 \rceil(2.00) = 4.40 + 2(0.80) + 1(2.00) = 8.00\text{ ms}$

so $R_3 = 8.00\text{ ms} \le 20.0\text{ ms}$. The value $8.80\text{ ms}$ also satisfies the equation, because the ceiling $\lceil 8.80/4 \rceil = 3$ admits a third $\tau_1$ job, but $\tau_3$ has already finished at $8.00\text{ ms}$. Starting the iteration from too large a guess would report that later, overly pessimistic solution.

Now trace three interacting failures observed when `FaultNode-X15` enters a high-traffic burst mode:

### Failure Mode A: Cache-Miss WCET Inflation + DVFS Stretch
Suppose an unblocked background DMA stream triggers cache thrashing that inflates every task's average CPI from $\text{CPI}_0 = 1.25$ to $\text{CPI}_{\text{thrash}} = 1.75$ (a $1.40\times$ slowdown at $100\text{ MHz}$):
- $C_1' = 0.80 \times 1.40 = 1.12\text{ ms}$
- $C_2' = 2.00 \times 1.40 = 2.80\text{ ms}$
- $C_3' = 4.40 \times 1.40 = 6.16\text{ ms}$.
Check exact RTA for $\tau_3$:
- $R_3^{(0)} = 6.16\text{ ms}$
- $R_3^{(1)} = 6.16 + \lceil 6.16/4 \rceil(1.12) + \lceil 6.16/10 \rceil(2.80) = 6.16 + 2(1.12) + 1(2.80) = 11.20\text{ ms}$
- $R_3^{(2)} = 6.16 + \lceil 11.20/4 \rceil(1.12) + \lceil 11.20/10 \rceil(2.80) = 6.16 + 3(1.12) + 2(2.80) = 15.12\text{ ms}$
- $R_3^{(3)} = 6.16 + \lceil 15.12/4 \rceil(1.12) + \lceil 15.12/10 \rceil(2.80) = 6.16 + 4(1.12) + 2(2.80) = 16.24\text{ ms}$
- $R_3^{(4)} = 6.16 + \lceil 16.24/4 \rceil(1.12) + \lceil 16.24/10 \rceil(2.80) = 6.16 + 5(1.12) + 2(2.80) = 17.36\text{ ms}$
- $R_3^{(5)} = 6.16 + \lceil 17.36/4 \rceil(1.12) + \lceil 17.36/10 \rceil(2.80) = 6.16 + 5(1.12) + 2(2.80) = 17.36\text{ ms}$ (still passes at $100\text{ MHz}$, though $U' = 0.62 \times 1.40 = 0.868 > U_{\text{LL}}(3)$!).
Now suppose firmware engages a $60\text{ MHz}$ DVFS step while thrashing persists: every $C_i'$ scales by $100 / 60 = 1.667\times$, driving utilization to $U'' = 0.868 \times (100/60) = 1.447 > 1.00$, which guarantees a deadline failure. Keeping $U'' \le 1.00$ requires $f_{\min} \ge 0.868 \times 100.0 = 86.8\text{ MHz}$. The deadline $R_3 \le 20.0\text{ ms}$ sets the same floor: at $86.8\text{ MHz}$ the response time is $17.36 \times (100/86.8) = 20.0\text{ ms}$. The two limits coincide only because $T_1$ and $T_2$ both divide $T_3$.

### Failure Mode B: Unbounded Priority Inversion Without PCP
Before enabling Priority Ceiling Protocol on $M_{\text{spi}}$, $\tau_3$ acquired $M_{\text{spi}}$ and was preempted by $\tau_2$ ($C_2 = 2.00\text{ ms}$). Even though $\tau_2$ never touched $M_{\text{spi}}$, $\tau_1$ blocked waiting for $\tau_3$ to release $M_{\text{spi}}$ until $\tau_2$ finished, inflating $\tau_1$'s response from $0.80 + 0.60 = 1.40\text{ ms}$ to $0.80 + 0.60 + 2.00 = 3.40\text{ ms}$ (and even higher if multiple $\tau_2$ jobs intervened). Enabling PCP clamps blocking to the single critical section $B_1 = 0.60\text{ ms}$.

### Failure Mode C: DMA-to-CPU Stale Read Under `volatile`-Only Code
In $\tau_1$, the producer DMA engine writes a fresh 64-byte sensor block into cacheable SRAM and updates a `volatile uint32_t dma_done` status flag. Because firmware lacked a D-cache invalidation + hardware `DMB` / `fence r,r` barrier after polling `dma_done == 1`, $\tau_1$ occasionally read pre-DMA stale lines from L1 D-cache even when `dma_done` read `1`. Placing DMA buffers in non-cacheable TCM or issuing cache-invalidate + `DMB`/`fence` eliminates the race.

## 3. Worked Quantitative Check: DVFS Power & Minimum Safe Clock

For `FaultNode-X15` executing $N_{\text{cyc}} = 2.40 \times 10^{6}$ cycles per $20.0\text{ ms}$ frame at $C_{\text{dyn}} = 0.200\text{ nF}$, $V_{DD} = 1.50\text{ V}$, and $f_{\text{clk}} = 100.0\text{ MHz}$ (neglecting leakage over the active burst):
$$E_{\text{dyn}} = C_{\text{dyn}} V_{DD}^2 N_{\text{cyc}} = (2.00 \times 10^{-10}) \times (1.50)^2 \times (2.40 \times 10^{6}) = 1.080 \times 10^{-3}\text{ J} = 1080\,\mu\text{J}.$$
And to sustain RM schedulability under the $1.40\times$ CPI thrashing case where $C_1' = 1.12\text{ ms}$ at $100\text{ MHz}$, the utilization limit $U \le 1.00$ imposes $f_{\text{clk}} \ge 86.8\text{ MHz}$. Exact response-time analysis gives the same floor here because every shorter period divides $T_3 = 20.0\text{ ms}$; with periods that do not divide the longest one, it generally demands a faster clock than utilization alone.

## 4. Scope Exclusions and Non-Certification Boundaries

This cumulative failure synthesis models coupled timing, memory-ordering, and power bottlenecks in synthetic embedded architectures. It does **not** constitute an automotive, avionics, or industrial safety case (no ISO 26262, DO-178C, or IEC 61508 compliance claim), clinical device validation, or vendor hardware recipe.
