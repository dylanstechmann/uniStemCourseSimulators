# Bare-Metal Concurrency & MMIO Correctness: Volatile Ordering, Fences, and Lock-Free SPSC

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 5. First-Principles Derivation

### A. Store-Buffer Weak Ordering and Acquire-Release Fence Proofs

Under Sequential Consistency (SC), every memory access appears in a single total global order consistent with each thread's program order ($\xrightarrow{\mathrm{po}}$). Real cores violate SC by buffering writes in per-core FIFO **store buffers** so loads can bypass older buffered stores to different addresses. Consider two canonical axiomatic litmus tests (initial state `x = 0`, `y = 0`):

1. **Store Buffering (`SB`):** Core 0 executes `W(x)=1; R(y)->r1` while Core 1 executes `W(y)=1; R(x)->r2`. Because `W(x)=1` sits locally in Core 0's store buffer while `R(y)` reads shared cache (and symmetrically on Core 1), both cores can observe `r1 == 0 && r2 == 0`—an outcome forbidden by SC! Only a full store-load fence (`DMB SY` / `fence rw,rw`) drains the local store buffer before the load executes, enforcing $\mathrm{W}(x) \xrightarrow{\mathrm{ppo}} \mathrm{R}(y)$.
2. **Message Passing (`MP`) with Acquire-Release:** Core 0 publishes payload then flag: $\mathrm{W}(\text{data}) \xrightarrow{\mathrm{rel}} \mathrm{W}(\text{flag}=1)$. Core 1 observes flag then payload: $\mathrm{R}(\text{flag}=1) \xrightarrow{\mathrm{acq}} \mathrm{R}(\text{data})$. Define the global happens-before relation $\xrightarrow{\mathrm{hb}}$ as the transitive closure of sequenced-before release/acquire barriers and synchronizes-with edges ($\xrightarrow{\mathrm{sw}}$):

$$\mathrm{W}(\text{data}) \xrightarrow{\mathrm{po+rel}} \mathrm{W}(\text{flag}=1) \xrightarrow{\mathrm{rf\;(sw)}} \mathrm{R}(\text{flag}=1) \xrightarrow{\mathrm{po+acq}} \mathrm{R}(\text{data}) \implies \mathrm{W}(\text{data}) \xrightarrow{\mathrm{hb}} \mathrm{R}(\text{data}).$$

On weakly ordered architectures (ARMv8, RISC-V RVWMO), omitting *either* the producer's `store-release` (`fence rw,w` / `STLR`) or the consumer's `load-acquire` (`fence r,rw` / `LDAR`) breaks the transitive chain, allowing `R(data)` to return stale memory even after observing `flag == 1`.

### B. Lock-Free SPSC Ring-Buffer Wrap-Around Modulo Arithmetic Proof

Let a power-of-two ring buffer of capacity $N = 2^k$ slots maintain two unsigned $w$-bit monotonic counters $H, T \in \{0, 1, \dots, 2^w - 1\}$ ($N \le 2^{w-1}$) incremented modulo $2^w$: the producer writes only $H$ (`H_next = (H + 1) mod 2^w`) and the consumer writes only $T$ (`T_next = (T + 1) mod 2^w`), indexing physical storage by $H \bmod N = H \mathbin{\&} (N - 1)$. Define occupancy in unsigned modular arithmetic:

$$\Delta = (H - T) \bmod 2^w.$$

**Invariant proof:** Initially $H = T = 0 \implies \Delta = 0 \in [0, N]$. Whenever the producer checks $\Delta < N$ before pushing, the new count is $\Delta' = (H + 1 - T) \bmod 2^w = \Delta + 1 \in [1, N]$, even if $H$ wraps across $2^w - 1 \to 0$! Because $N < 2^w$, adding $1 \pmod{2^w}$ preserves the exact integer difference whenever $0 \le \Delta \le N$: if $H < T$ after wrap-around, then $(H - T) \bmod 2^w = 2^w + H - T$, which equals the exact number of unconsumed items wrapped past $2^w$. Symmetrically, the consumer checks $\Delta > 0$ before popping, keeping $\Delta' = \Delta - 1 \in [0, N - 1]$. Consequently, all $N$ slots remain usable with zero sentinel waste and zero ambiguity between empty ($\Delta = 0$) and full ($\Delta = N$). By contrast, storing pre-masked indices $h = H \bmod N$ and $t = T \bmod N$ gives only $N$ distinct differences $(h - t) \bmod N \in \{0, \dots, N - 1\}$ to encode $N + 1$ occupancy states $\{0, \dots, N\}$, forcing 1 sentinel slot by the pigeonhole principle ($N_{\mathrm{usable}} = N - 1$).

### C. MMIO `volatile` vs. Hardware Barrier and Cache-Clean Separation

Compiler preservation and hardware visibility operate in orthogonal architectural planes. For a CPU-to-DMA submission (`data[]` in Normal Write-Back RAM, `DMA_GO` in Device MMIO), total completion requires three ordered stages:

$$\text{RAM writes (compiler barrier)} \;\prec\; \text{D-cache clean (`DC CVAC`)} \;\prec\; \text{Drain fence (`DSB` / `fence w,o`)} \;\prec\; \text{MMIO store (`volatile` `DMA_GO`)}.$$

Because `volatile` acts solely on the compiler's instruction-emission pass, it guarantees zero store-buffer drain and zero cache-line write-back; skipping either cache clean or `DSB`/`fence w,o` exposes an exact visibility race window equal to the store-buffer plus dirty-eviction latency $t_{\mathrm{drain}}$.

### D. Quantitative Scaling & Regime Comparison

| Synchronization Primitive | Ordering / Safety Guarantee | Usable Capacity / Cost | Failure Mode if Misused |
| --- | --- | --- | --- |
| `volatile` only | Preserves MMIO instruction emission | $0$ fence cycles | Reorders past normal RAM & misses cache clean |
| Acquire-release pair | $\mathrm{W}(\text{data}) \xrightarrow{\mathrm{hb}} \mathrm{R}(\text{data})$ across cores | 1 release + 1 acquire barrier | Fails for non-coherent DMA without cache clean |
| SPSC masked ring ($h, t \in [0, N-1]$) | Wait-free single writer per index | $N - 1$ usable slots (1 sentinel) | Empty/full aliasing if sentinel check omitted |
| SPSC unsigned counter ($H, T \bmod 2^w$) | Exact $\Delta = (H - T) \bmod 2^w \in [0, N]$ | All $N$ slots usable ($N = 2^k$) | Breaks if $N$ is not a power of two at $2^w$ wrap |

## 6. Worked Example: Synthetic ISR-to-Task SPSC Ring `RingNode-C10`

Evaluate a bare-metal SPSC telemetry ring buffer using the **1-sentinel-slot masked convention** with $N = 64$ total slots and slot payload $W_{\text{slot}} = 16\text{ bytes}$.

1. **Usable capacity:** Only $N - 1 = 63$ slots hold valid payload simultaneously, giving $63 \times 16 = 1008\text{ bytes}$ usable capacity.
2. **Burst tolerance:** Suppose an ISR produces packets at $1200\text{ packets/s}$ ($R_{\text{prod}} = 1200 \times 16 = 19200\text{ B/s} = 19.2\text{ kB/s}$), while a preempted consumer task drains at only $800\text{ packets/s}$ ($R_{\text{cons}} = 12800\text{ B/s} = 12.8\text{ kB/s}$). Net fill rate is $19200 - 12800 = 6400\text{ B/s}$ ($400\text{ packets/s}$), so overflow occurs after:
   $$t_{\text{overflow}} = \frac{1008\text{ B}}{6400\text{ B/s}} = 0.1575\text{ s} = 157.5\text{ ms}.$$
3. **CAS contention latency:** Separately, a shared lock-free fault-log counter using `LR`/`SC` has uncontended cost $C_{\text{base}} = 12\text{ cycles}$ and retry penalty $C_{\text{retry}} = 18\text{ cycles}$. With $k = 4$ concurrent cores contending on the same cache line, the 4th-finishing core incurs $12 + 3 \times 18 = 66\text{ cycles}$.

## 7. Model Breakdown & Microarchitectural Confounders

Idealized SPSC and CAS latency models degrade sharply under **false sharing**: placing producer `head` and consumer `tail` inside the same 64-byte cache line forces continuous MESI cache-line ping-pong invalidations between cores, multiplying effective atomic latency by an order of magnitude unless each index is cache-line padded (`alignas(64)`). Similarly, **LL/SC (`LR`/`SC`) livelock** occurs when two cores repeatedly invalidate each other's reservation granule without backoff, while **DMA cache-line tearing** corrupts adjacent CPU variables whenever a non-cache-line-aligned DMA buffer shares a dirty cache line with unrelated heap/stack variables during cache invalidation. SPSC correctness assumes strict single-writer ownership per index and proper coherency maintenance; no vendor microcontroller header file, RTOS kernel source code, or functional-safety certification claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
