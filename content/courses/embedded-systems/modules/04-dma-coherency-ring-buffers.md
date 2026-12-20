# DMA Transfers, Bus Contention, Cache Coherency, and Lock-Free Ring Buffers

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Direct Memory Access (DMA) and CPU Interrupt Offload

Serving high-rate peripherals (such as a $2\text{ MSPS}$ ADC or $20\text{ Mbps}$ SPI link) with one CPU interrupt per sample quickly saturates a microcontroller. If each ISR invocation takes $t_{\text{isr}}$ seconds (stacking, register reads, buffer pointer increment, unstacking) at byte/sample rate $R_s$, per-sample CPU utilization is $U_{\text{irq}} = R_s \cdot t_{\text{isr}}$. Once $U_{\text{irq}} \ge 1$, the CPU misses samples permanently.

A **DMA controller** offloads peripheral-to-SRAM transfers onto dedicated bus hardware, firing an interrupt only once per block of $B$ items (or twice per double-buffered ping-pong cycle via Half-Transfer `HT` and Transfer-Complete `TC` flags):

$$U_{\text{dma}} = \frac{R_s}{B} \cdot t_{\text{block\_isr}}, \qquad \text{Offload Speedup} = \frac{U_{\text{irq}}}{U_{\text{dma}}} = B \cdot \frac{t_{\text{isr}}}{t_{\text{block\_isr}}}.$$

Even if $t_{\text{block\_isr}} \approx 2\,t_{\text{isr}}$ due to buffer swap bookkeeping, a block size $B = 256$ cuts CPU interrupt overhead by $128\times$.

## 2. Bus Matrix Contention and Double-Buffer Deadlines

DMA is not free of interference: when CPU and DMA target the same SRAM bank simultaneously, the AHB bus arbiter interleaves or stalls one master. If a DMA channel writes $W_{\text{dma}}$ bytes/s across a $W_{\text{bus}}$-byte/s SRAM port, it consumes bus bandwidth fraction $\rho_{\text{bus}} = W_{\text{dma}} / W_{\text{bus}}$. Separating DMA buffers into a dedicated SRAM2 bank while keeping CPU stack/hot code in SRAM1 or TCM eliminates single-port contention.

In **circular ping-pong (double) buffering** of total capacity $2B$ items, the DMA fills half `A` ($B$ items) while the CPU processes half `B`. To prevent overrun, the CPU processing time $t_{\text{proc}}$ (including worst-case scheduling delay) must satisfy $t_{\text{proc}} < B / R_s$.

## 3. Cache Coherency and Lock-Free Single-Producer Single-Consumer (SPSC) Ring Buffers

On MCUs with D-caches (e.g., Cortex-M7) or out-of-order memory bridges, DMA accesses SRAM directly, bypassing the CPU data cache. Two coherency bugs result if software omits maintenance:
- **DMA-to-Memory (RX):** CPU reads stale cached SRAM lines unless software **invalidates** the D-cache (`SCB_InvalidateDCache_by_Addr`) over cache-line-aligned (`32`-byte) buffer boundaries before reading.
- **Memory-to-DMA (TX):** DMA reads stale SRAM unless software **cleans/flushes** dirty D-cache lines (`SCB_CleanDCache_by_Addr`) before triggering DMA.

For streaming variable-size records between one ISR/DMA producer and one main-loop consumer without disabling interrupts, a **lock-free SPSC ring buffer** of power-of-2 capacity $N = 2^k$ maintains two monotonically wrapped indices: `head` (written *only* by producer) and `tail` (written *only* by consumer). Occupancy is `used = (head - tail) & (N - 1)` when storing up to $N - 1$ elements (reserving one slot to distinguish empty `head == tail` from full `(head + 1) & (N - 1) == tail`), or full $N$ elements when `head` and `tail` wrap modulo $2^{32}$ without masking until array indexing (`buf[idx & (N - 1)]`). Crucially, the producer must execute a store-release memory barrier (`__DMB()`) *after* writing payload bytes and *before* publishing the updated `head`, preventing the CPU or compiler from letting the consumer observe the new `head` before payload writes reach SRAM.

## 4. First-Principles Derivation

### A. SPSC Lock-Free Ring-Buffer Memory-Ordering Invariant

Let a ring buffer hold $N = 2^k$ slots `buf[0..N-1]` with unsigned $w$-bit counters $h$ (`head`, producer-owned) and $t$ (`tail`, consumer-owned), where $2^w \gg N$ (typically $w = 32$). Define modular occupancy $q = (h - t) \bmod 2^w$. Because only the producer increments $h$ (by $+1$ when $q < N$) and only the consumer increments $t$ (by $+1$ when $q > 0$), single-writer ownership eliminates all read-modify-write races on both index variables.

To prove **data-race freedom** on every slot `buf[i]`, establish two symmetric happens-before ($\prec_{\text{hb}}$) chains via acquire-release barriers:

1. **Producer-to-Consumer Visibility (Write-before-Publish):**
   $$\text{Write } \texttt{buf}[h \mathbin{\&} (N-1)] \;\prec_{\text{prog}}\; \text{Store}_{\text{rel}}(h \leftarrow h + 1) \;\prec_{\text{sync}}\; \text{Load}_{\text{acq}}(h) \;\prec_{\text{prog}}\; \text{Read } \texttt{buf}[t \mathbin{\&} (N-1)].$$
   Because $\text{Store}_{\text{rel}}$ (implemented via `DMB` before storing `head`) pairs with $\text{Load}_{\text{acq}}$ (`DMB` after reading `head` on weakly ordered cores), the consumer is guaranteed to see the completed payload in SRAM whenever $t < h$.
2. **Consumer-to-Producer Reclamation (Read-before-Reuse):**
   $$\text{Read } \texttt{buf}[t \mathbin{\&} (N-1)] \;\prec_{\text{prog}}\; \text{Store}_{\text{rel}}(t \leftarrow t + 1) \;\prec_{\text{sync}}\; \text{Load}_{\text{acq}}(t) \;\prec_{\text{prog}}\; \text{Overwrite } \texttt{buf}[h \mathbin{\&} (N-1)].$$
   This prevents the producer from overwriting a recycled slot before the consumer finishes reading it. Furthermore, when the consumer reads a slightly stale (smaller) value of $h$, it sees a conservative lower bound on available items ($q_{\text{obs}} \le q_{\text{true}}$), never reading uninitialized data; symmetrically, a slightly stale $t$ gives the producer a conservative upper bound on occupancy ($q_{\text{obs}} \ge q_{\text{true}}$), never overflowing the ring. Thus the safety invariant $0 \le (h - t) \bmod 2^w \le N$ holds without ever disabling interrupts.

### B. DMA Bus-Bandwidth Contention and Ping-Pong Half-Buffer Sizing

Consider a continuous stream arriving at rate $R_{\text{in}}$ items/s (each item $b_{\text{item}}$ bytes wide, so DMA bandwidth is $W_{\text{dma}} = R_{\text{in}} b_{\text{item}}$ bytes/s) into a circular double buffer of two halves of $B$ items each. Suppose both the DMA engine and CPU access a single-port SRAM bank of peak throughput $W_{\text{bus}}$ bytes/s under fair round-robin arbitration. Define the DMA bus-occupancy fraction $\rho_{\text{bus}} = W_{\text{dma}} / W_{\text{bus}} < 1$. Because DMA steals a fraction $\rho_{\text{bus}}$ of SRAM cycles, the effective bus bandwidth remaining for CPU memory-bound processing drops to $(1 - \rho_{\text{bus}}) W_{\text{bus}}$, stretching an uncontended memory-bound processing time $t_{\text{cpu,0}}$ to:

$$t_{\text{cpu,eff}} = \frac{t_{\text{cpu,0}}}{1 - \rho_{\text{bus}}}.$$

Adding worst-case interrupt/scheduling response latency $t_{\text{lat,max}}$ (including higher-priority ISRs and critical sections) yields the total worst-case time $t_{\text{ISR,max}} = t_{\text{lat,max}} + t_{\text{cpu,eff}}$ required to drain one half-buffer before the DMA wraps back onto that half. Overrun is prevented if and only if the fill duration $T_{\text{half}} = B / R_{\text{in}}$ meets or exceeds $t_{\text{ISR,max}}$:

$$T_{\text{half}} = \frac{B}{R_{\text{in}}} \ge t_{\text{ISR,max}} \quad \Longrightarrow \quad B \ge R_{\text{in}} \cdot t_{\text{ISR,max}} = R_{\text{in}} \left(t_{\text{lat,max}} + \frac{t_{\text{cpu,0}}}{1 - \rho_{\text{bus}}}\right).$$

Notice the nonlinear blow-up as $\rho_{\text{bus}} \to 1$: when DMA consumes $80\%$ of a shared SRAM port, $t_{\text{cpu,eff}}$ stretches $5\times$, forcing a $5\times$ larger half-buffer $B$ and adding $5\times$ end-to-end algorithmic latency. Relocating the ping-pong buffer to an independent SRAM2 port drives $\rho_{\text{bus}} \to 0$ on SRAM1, breaking the contention feedback loop.

### C. Cache-Line Coherency Flush/Invalidate Line Bounds and False-Sharing Proof

On a CPU with write-back data cache of line size $L_c$ bytes (typically $L_c = 32\text{ B}$ on Cortex-M7 or $64\text{ B}$ on Cortex-A/R), cache maintenance operates exclusively on aligned $L_c$-byte granules $[k L_c,\, (k+1)L_c - 1]$. For a DMA buffer starting at byte address $A$ with length $S$ bytes, the first and last cache-line indices are $k_{\text{first}} = \lfloor A / L_c \rfloor$ and $k_{\text{last}} = \lfloor (A + S - 1) / L_c \rfloor$, so the exact number of cache lines touched is:

$$N_{\text{lines}} = \left\lfloor \frac{A + S - 1}{L_c} \right\rfloor - \left\lfloor \frac{A}{L_c} \right\rfloor + 1.$$

If $A \bmod L_c = 0$ and $S \bmod L_c = 0$, then $N_{\text{lines}} = S / L_c$ exactly, and no external variables share any line with the DMA buffer. If instead $A \bmod L_c \ne 0$ or $S \bmod L_c \ne 0$, an adjacent non-DMA variable $v$ residing in line $k_{\text{first}}$ or $k_{\text{last}}$ suffers **DMA false sharing**:
- Calling `InvalidateDCache` on RX discards dirty CPU writes to $v$ that happened to share the same 32-byte line, silently reverting $v$ to stale SRAM!
- Conversely, if the CPU dirties $v$ while DMA writes to the RX buffer, subsequent cache eviction writes back the *entire* 32-byte line—overwriting fresh DMA samples in SRAM with stale cached bytes!

Bounding maintenance latency directly follows: if cleaning or invalidating one line takes $t_{\text{line}}$ cycles (up to SRAM write-back burst time for dirty lines), total maintenance cost is $t_{\text{maint}} = N_{\text{lines}} \cdot t_{\text{line}}$, which must be added to $t_{\text{ISR,max}}$ when computing $B_{\min}$. Aligning every half-buffer with `__attribute__((aligned(32)))` and sizing $B \cdot b_{\text{item}}$ as an integer multiple of $L_c$ eliminates false sharing and minimizes $N_{\text{lines}}$.

## 5. Quantitative Scaling & Regime Comparison

| Streaming / Coherency Architecture | CPU Interrupt Load | End-to-End Block Latency | Cache / Ordering Requirement | Dominant Failure Mechanism |
| --- | --- | --- | --- | --- |
| Per-sample IRQ (no DMA) | $U_{\text{irq}} = R_s t_{\text{isr}}$ | $1 / R_s$ (minimum) | None (CPU reads peripheral) | CPU saturation ($U_{\text{irq}} \ge 1$) above $\sim 100\text{–}500\text{ kSPS}$ |
| Ping-pong DMA in shared SRAM1 | $U_{\text{dma}} = (R_s / B) t_{\text{block\_isr}}$ | $B / R_s$ per half-buffer | Clean TX / Invalidate RX (`32 B` align) | Bus contention stretches $t_{\text{cpu}}$ by $1/(1 - \rho_{\text{bus}})$ |
| Ping-pong DMA in isolated SRAM2 / non-cacheable MPU region | $U_{\text{dma}} = (R_s / B) t_{\text{block\_isr}}$ | $B / R_s$ per half-buffer | `DMB` ordering; zero cache maintenance | Half-buffer overrun if $t_{\text{ISR,max}} > B / R_s$ |
| Lock-free SPSC ring (power-of-2 $N$) | Zero critical sections | Variable ($1$ to $N$ items) | Store-release on `head`/`tail` (`DMB`) | Breaks silently if a second producer or consumer is added |

## 6. Worked Example: Synthetic ADC-to-DMA Offload and Ping-Pong Deadline

A synthetic $1.00\text{ MSPS}$ 16-bit ADC streams into SRAM. Without DMA, each per-sample ISR takes $0.85\text{ }\mu\text{s}$ (`85%` CPU load!). Firmware configures circular ping-pong DMA with total buffer $2B = 512$ samples (`256` samples per half-buffer, `1024` bytes total), where each half-transfer ISR takes $1.70\text{ }\mu\text{s}$.

1. **Block Interrupt Rate and CPU Load:** Interrupt rate drops from $1.00\text{ MHz}$ to $1.00\times 10^6 / 256 = 3906.25\text{ Hz}$. New ISR CPU fraction is $U_{\text{dma}} = 3906.25 \times 1.70 \times 10^{-6} = 0.006641$ (`0.664%`), a $128\times$ reduction.
2. **Half-Buffer Processing Deadline:** Time between `HT` and `TC` events is $T_{\text{half}} = 256 / (1.00 \times 10^6) = 256.0\text{ }\mu\text{s}$, so CPU consumer processing plus worst-case preemption delay must stay strictly below $256.0\text{ }\mu\text{s}$.
3. **Ring Buffer Alignment:** On a 32-byte D-cache line architecture, `256` 16-bit samples equal `512` bytes (`16` exact 32-byte cache lines), avoiding false sharing between half-buffers.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Speculative Prefetching into RX DMA Buffers:** Even if software invalidates the D-cache *before* starting a DMA RX transfer, an aggressive Cortex-M7 branch predictor or speculative load can pull a cache line from the RX buffer back into D-cache *while* DMA is running. Firmware must therefore always invalidate the RX region **after** DMA completes (and immediately before CPU reads), or place the DMA buffer in an MPU non-cacheable region.
2. **Unaligned Stack Buffers Passed to DMA:** Allocating a DMA TX/RX array as a local stack variable risks placing stack return addresses and saved registers inside the same 32-byte cache line; invalidating that line wipes the active stack frame and causes an immediate `HardFault` on function return.
3. **DMA Burst-Length and FIFO-Threshold Misalignment:** Configuring a 4-beat 32-bit DMA burst (`16` bytes) across an unaligned address or an incompatible peripheral FIFO threshold triggers a hardware DMA transfer-error (`TEIF`) stall and silently halts acquisition.
4. **Multi-Producer Misuse of SPSC Rings:** Adding a second ISR (e.g., an error logger alongside a data ISR) to push into an SPSC ring breaks single-writer ownership of `head`, creating an immediate read-modify-write slot collision that requires either dedicated per-producer queues or atomic compare-and-swap / `BASEPRI` locks.

The SPSC lock-free invariant holds strictly for **one** producer and **one** consumer; all DMA rates, cache-line counts, and bus-contention bounds above are synthetic instructional models with no silicon qualification or safety-certification claims.
