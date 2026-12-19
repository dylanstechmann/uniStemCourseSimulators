# Bare-Metal Concurrency & MMIO Correctness: Volatile Ordering, Fences, and Lock-Free SPSC

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Why `volatile` Is Necessary for MMIO—and Insufficient for Concurrency

Memory-Mapped I/O (MMIO) registers expose hardware control, status, and FIFO ports at fixed physical addresses. Because reading a status register can change on its own (hardware side effect) or pop a FIFO entry, C/C++ compilers must never cache MMIO loads in CPU registers, merge consecutive writes, or eliminate "dead" stores. Marking MMIO pointers `volatile` enforces **compiler preservation**: every abstract-machine `volatile` access emits a corresponding load/store instruction in source-level program order relative to other `volatile` accesses.

However, `volatile` carries **two critical non-guarantees** in modern architectures (ARMv7/v8, RISC-V RVWMO):
1. **Compiler reordering with non-`volatile` RAM:** Compilers are free to hoist or sink ordinary RAM buffer writes across `volatile` MMIO writes unless prevented by a compiler barrier or atomic release operation. Writing a DMA descriptor in normal RAM followed by a `volatile` doorbell write can result in the compiler issuing the doorbell store *before* populating the descriptor!
2. **Hardware store-buffer and interconnect reordering:** Even when instructions emit in order, weakly ordered CPU microarchitectures buffer normal stores and reorder loads past older stores. Only explicit **hardware memory fences** (`DMB`/`DSB` on ARM, `fence rw,rw` / `fence w,o` on RISC-V) and proper MMIO memory-type attributes (`Device` non-cacheable, non-reordered vs `Normal` write-back) guarantee that peripheral hardware or another core observes RAM payloads before a status flag or doorbell.

## 2. Acquire-Release Synchronization and DMA Descriptor Visibility

Consider a producer writing a sensor packet into shared RAM (`data[slot] = sample`) and then updating a flag or index (`ready = 1`), while a consumer reads `ready` and then `data[slot]`:
- **Producer uses `store-release` (`atomic_store_explicit(..., memory_order_release)`):** Guarantees all prior memory writes (`data[slot]`) become globally visible *before* the `ready` write becomes visible.
- **Consumer uses `load-acquire` (`atomic_load_explicit(..., memory_order_acquire)`):** Guarantees no subsequent reads (`data[slot]`) execute speculatively *before* observing `ready == 1`.

When the consumer is an external **DMA engine** rather than a coherent CPU core, `memory_order_release` alone is insufficient if `data[]` sits in a write-back CPU D-cache: the CPU must execute a **cache clean** (flush dirty lines to SRAM/DRAM) *followed by* a **Data Synchronization Barrier (`DSB` / `fence w,o`)** *before* writing the MMIO DMA-start register!

## 3. Lock-Free Single-Producer Single-Consumer (SPSC) Ring Buffers

Between an ISR producer and a main-loop consumer (or vice versa), a **Single-Producer Single-Consumer (SPSC) ring buffer** achieves wait-free, mutex-free communication using two monotonic or power-of-two masked indices (`head` written only by producer, `tail` written only by consumer):
- **Masked-index convention (1 sentinel slot reserved):** With power-of-two capacity $N = 2^k$ slots of $W_{\text{slot}}$ bytes each, full condition `(head + 1) & (N - 1) == tail` distinguishes full from empty (`head == tail`), leaving **$N - 1$ usable slots** (usable capacity $(N - 1) W_{\text{slot}}$ bytes).
- **Free-running unsigned counter convention (all $N$ slots usable):** Using `uint32_t` counters `wr_cnt` and `rd_cnt` incremented monotonically without masking on storage (`slot = cnt & (N - 1)`), occupancy is `(uint32_t)(wr_cnt - rd_cnt) <= N`, giving **$N$ usable slots** while remaining immune to 32-bit wraparound provided $N \le 2^{31}$.

If a producer bursts at peak rate $R_{\text{prod}}$ while the consumer drains at average rate $R_{\text{cons}} < R_{\text{prod}}$ (or stalls during preemption), a ring holding $N_{\text{usable}}$ slots of $W_{\text{slot}}$ bytes absorbs a burst mismatch for at most:

$$t_{\text{overflow}} = \frac{N_{\text{usable}} \cdot W_{\text{slot}}}{R_{\text{prod}} - R_{\text{cons}}}.$$

## 4. Multi-Producer Atomic CAS and the ABA Hazard

When multiple threads/ISRs share a queue, lock-free updates rely on hardware **Compare-And-Swap (`CAS`)** or **Load-Reserved / Store-Conditional (`LR`/`SC`)**. Under contention from $k$ concurrent writers retrying around a critical CAS loop of base latency $C_{\text{base}}$ and per-retry stall $C_{\text{retry}}$, worst-case completion cycles scale as $C_{\text{base}} + (k - 1) C_{\text{retry}}$.

Lock-free pointer-based stacks/queues using `CAS` face the **ABA hazard**: Thread 1 reads `head == A` (with `A->next == B`), gets preempted, Thread 2 pops `A` and `B`, frees or reuses `A`, pushes `A` back as the new `head`, and Thread 1 resumes `CAS(head, A, B)`—succeeding falsely because the pointer bits `A` match even though `B` is freed! Mitigations pair a monotonic **version counter tag** with the pointer (double-width CAS `(ptr, tag)`) or avoid dynamic node reuse via pre-allocated indexed pools.

## 5. Worked Example: Synthetic ISR-to-Task SPSC Ring `RingNode-C10`

Evaluate a bare-metal SPSC telemetry ring buffer using the **1-sentinel-slot masked convention** with $N = 64$ total slots and slot payload $W_{\text{slot}} = 16\text{ bytes}$.

1. **Usable capacity:** Only $N - 1 = 63$ slots hold valid payload simultaneously, giving $63 \times 16 = 1008\text{ bytes}$ usable capacity.
2. **Burst tolerance:** Suppose an ISR produces packets at $1200\text{ packets/s}$ ($R_{\text{prod}} = 1200 \times 16 = 19200\text{ B/s} = 19.2\text{ kB/s}$), while a preempted consumer task drains at only $800\text{ packets/s}$ ($R_{\text{cons}} = 12800\text{ B/s} = 12.8\text{ kB/s}$). Net fill rate is $19200 - 12800 = 6400\text{ B/s}$ ($400\text{ packets/s}$), so overflow occurs after:
   $$t_{\text{overflow}} = \frac{1008\text{ B}}{6400\text{ B/s}} = 0.1575\text{ s} = 157.5\text{ ms}.$$
3. **CAS contention latency:** Separately, a shared lock-free fault-log counter using `LR`/`SC` has uncontended cost $C_{\text{base}} = 12\text{ cycles}$ and retry penalty $C_{\text{retry}} = 18\text{ cycles}$. With $k = 4$ concurrent cores contending on the same cache line, the 4th-finishing core incurs $12 + 3 \times 18 = 66\text{ cycles}$.

## 6. Model Assumptions and Non-Operational Boundaries

SPSC correctness assumes strict single-writer ownership per index (`head` by producer, `tail` by consumer) and hardware-coherent cacheable SRAM (or explicit cache clean/invalidate barriers for non-coherent DMA). No vendor microcontroller header file or RTOS kernel source code is provided.
