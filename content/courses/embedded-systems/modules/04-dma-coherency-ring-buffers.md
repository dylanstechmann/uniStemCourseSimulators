# DMA Transfers, Bus Contention, Cache Coherency, and Lock-Free Ring Buffers

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic ADC-to-DMA Offload and Ping-Pong Deadline

A synthetic $1.00\text{ MSPS}$ 16-bit ADC streams into SRAM. Without DMA, each per-sample ISR takes $0.85\text{ }\mu\text{s}$ (`85%` CPU load!). Firmware configures circular ping-pong DMA with total buffer $2B = 512$ samples (`256` samples per half-buffer, `1024` bytes total), where each half-transfer ISR takes $1.70\text{ }\mu\text{s}$.

1. **Block Interrupt Rate and CPU Load:** Interrupt rate drops from $1.00\text{ MHz}$ to $1.00\times 10^6 / 256 = 3906.25\text{ Hz}$. New ISR CPU fraction is $U_{\text{dma}} = 3906.25 \times 1.70 \times 10^{-6} = 0.006641$ (`0.664%`), a $128\times$ reduction.
2. **Half-Buffer Processing Deadline:** Time between `HT` and `TC` events is $T_{\text{half}} = 256 / (1.00 \times 10^6) = 256.0\text{ }\mu\text{s}$, so CPU consumer processing plus worst-case preemption delay must stay strictly below $256.0\text{ }\mu\text{s}$.
3. **Ring Buffer Alignment:** On a 32-byte D-cache line architecture, `256` 16-bit samples equal `512` bytes (`16` exact 32-byte cache lines), avoiding false sharing between half-buffers.

## 5. Model Assumptions and Scope Boundaries

The SPSC lock-free invariant holds strictly for **one** producer and **one** consumer; multiple producers or consumers require atomic compare-and-swap or critical-section locks. Bus contention bounds assume uniform single-beat SRAM access without burst-wrap burst penalties.
