# Memory Hierarchy I: Direct-Mapped and Set-Associative Caches, AMAT, and Write-Back

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Principle of Locality and Cache Geometry Decomposition

Processor speeds outpace bulk DRAM access latency by one to two orders of magnitude. Memory hierarchies bridge this gap by keeping recently accessed instructions and data in small, fast SRAM caches exploiting **temporal locality** (reusing an address soon) and **spatial locality** (accessing neighboring words within a contiguous cache block).

Consider a byte-addressed physical address space of width $A$ bits and a cache of total data capacity $C$ bytes, block (line) size $B$ bytes, and $W$-way set associativity (where $C, B, W$ are powers of two):
- **Number of cache blocks (lines):** $N_{\text{blocks}} = C / B$.
- **Number of sets:** $S = C / (B \cdot W)$.
- **Block offset bits:** $b = \log_2(B)$ (selects the byte within a $B$-byte line).
- **Set index bits:** $s = \log_2(S)$ (selects one of the $S$ sets; $s = 0$ for a fully associative cache).
- **Tag bits:** $t = A - s - b$ (stored in the tag SRAM array to disambiguate which memory block resides in a way).

In a direct-mapped cache ($W = 1$), each physical block maps to exactly one set (`index = (addr >> b) & (S - 1)`). In a $W$-way set-associative cache, $W$ parallel tag comparators check all $W$ ways in the indexed set simultaneously. Notice that doubling associativity $W$ at constant capacity $C$ and block size $B$ halves the number of sets $S$, reducing index bits by 1 and **increasing tag width $t$ by 1 bit**.

Total SRAM storage required by the cache exceeds its nominal data capacity $C$ because each block also carries a valid bit ($1$), a dirty bit ($1$ if write-back), optional replacement metadata, and $t$ tag bits:

$$\text{Total bits} = N_{\text{blocks}} \cdot \left(8 B + t + 1 + b_{\text{dirty}}\right).$$

## 2. The Three-C Miss Taxonomy

Cache misses arise from three distinct architectural mechanisms:
1. **Compulsory (cold) misses:** The very first reference to a cache block cannot hit. Larger block sizes $B$ exploit spatial locality to lower compulsory miss counts for sequential streams, up to the point where pollution and miss-penalty transfer time outweigh spatial gain.
2. **Capacity misses:** The active working set exceeds total cache capacity $C$; blocks are evicted and later re-fetched even under full associativity.
3. **Conflict (collision) misses:** Multiple active addresses map to the same set index in a direct-mapped or low-associativity cache even though total cache capacity is not exhausted. Increasing associativity $W$ eliminates conflict misses (turning a stride-$S \cdot B$ ping-pong loop into hits) at the cost of extra tag comparators and hit-mux delay.

## 3. Single-Level AMAT and Memory-Stall CPI

Cache performance is quantified by **Average Memory Access Time (AMAT)**:

$$\text{AMAT} = t_{\text{hit}} + \text{MR} \cdot t_{\text{miss}},$$

where $t_{\text{hit}}$ is the hit access latency, $\text{MR} \in [0, 1]$ is the miss rate, and $t_{\text{miss}}$ is the miss penalty to fetch the missing block from the lower level.

To connect cache misses to processor execution time, multiply the fraction of instructions performing memory references ($r_{\text{mem}}$, counting `1.0` instruction fetch per instruction plus `f_data` loads/stores) by miss rate and miss penalty in clock cycles:

$$\text{CPI}_{\text{eff}} = \text{CPI}_{\text{core}} + r_{\text{IF}} \cdot \text{MR}_{\text{I}} \cdot C_{\text{miss,I}} + f_{\text{data}} \cdot \text{MR}_{\text{D}} \cdot C_{\text{miss,D}}.$$

Even a $4\%$ data miss rate on a core where $30\%$ of instructions access data and miss penalty is $100\text{ cycles}$ adds $0.30 \times 0.04 \times 100 = 1.20\text{ CPI}$—more than doubling total execution time relative to $\text{CPI}_{\text{core}} = 1.0$.

## 4. Write Policies and Write-Back Bus Bandwidth

Reads and writes diverge on how stores propagate downward:
- **Write-through (WT) with no-write-allocate:** Every store writes a word directly down to the next memory level (buffered in a small FIFO write buffer so the CPU stalls only when the buffer fills). Simple parity/ECC recovery, but generates continuous write traffic equal to $f_{\text{store}} \cdot w_{\text{store}}$ bytes per instruction.
- **Write-back (WB) with write-allocate:** Stores modify only the cached line and set its **dirty bit**. Modified words stay in L1 across repeated writes (coalescing traffic) and are written back as an entire $B$-byte block **only when a dirty line is evicted** on a later miss.

If fraction $f_{\text{dirty}} \in [0, 1]$ of evicted lines are dirty, each miss triggers $B$ bytes for the incoming line refill plus $f_{\text{dirty}} \cdot B$ bytes for the outgoing dirty eviction, giving total memory traffic per access:

$$\text{Bytes per access} = \text{MR} \cdot B \cdot (1 + f_{\text{dirty}}).$$

In real-time embedded systems, write-back caches also complicate DMA coherency: if a CPU writes a buffer in a write-back D-cache and triggers DMA without flushing (cleaning) the dirty cache lines, the DMA engine reads stale RAM!

## 5. First-Principles Derivation

### A. Set-Associative Cache Address Partitioning and Tag-SRAM Scaling

Let physical memory be byte-addressed with $A$-bit addresses spanning $2^A$ bytes, partitioned into disjoint cache lines of $B = 2^b$ consecutive bytes. Because every cache line starts on a $B$-byte boundary, the lowest $b = \log_2 B$ address bits uniquely index the byte within the line without ambiguity. The remaining $A - b$ bits form the **physical block number** $\mathrm{PBN} = \lfloor \mathrm{addr} / B \rfloor$. Organizing $N_{\mathrm{blocks}} = C / B$ lines into $S = C / (B \cdot W) = 2^s$ congruence sets of $W$ ways maps each $\mathrm{PBN}$ deterministically to set index $\mathrm{idx} = \mathrm{PBN} \bmod S$, consuming the next $s = \log_2 S = \log_2 C - \log_2 B - \log_2 W$ bits. Because two distinct blocks mapped to the same set share identical index bits, their remaining upper bits—the tag $\mathrm{tag} = \lfloor \mathrm{PBN} / S \rfloor$—must differ; therefore, the minimum tag width required for lossless block identification is:

$$t = A - s - b = A - \log_2\!\left(\frac{C}{W}\right).$$

Observe that $t$ depends on the ratio $C / W$ (bytes per way) and is completely invariant to block size $B$ at fixed capacity $C$ and associativity $W$: doubling $B$ shifts 1 bit from $s$ to $b$ while keeping $s + b = \log_2(C/W)$ fixed, which cuts the number of tag entries $N_{\mathrm{blocks}} = C/B$ in half and shrinks tag SRAM overhead proportionally.

### B. Recursive Multi-Level AMAT via Total Expectation

Let the latency of a memory access $L$ be a random variable conditioned on hit/miss outcomes across a two-level hierarchy (`L1` backed by `L2` and main memory `mem`). On an `L1` hit (probability $1 - m_{L1}$), access completes in $t_{L1}$. On an `L1` miss (probability $m_{L1}$), the request probes `L2` in $t_{L2}$; if `L2` misses conditionally with local miss probability $m_{L2} = P(\text{L2 miss} \mid \text{L1 miss})$, an additional main-memory penalty $t_{\mathrm{mem}}$ accrues. Applying the law of total expectation yields:

$$\mathrm{AMAT} = \mathbb{E}[L] = (1 - m_{L1}) t_{L1} + m_{L1} \left\{ t_{L1} + (1 - m_{L2}) t_{L2} + m_{L2} (t_{L2} + t_{\mathrm{mem}}) \right\} = t_{L1} + m_{L1} \left(t_{L2} + m_{L2} t_{\mathrm{mem}}\right).$$

Expanding the inner term isolates the three additive latency budgets—L1 lookup ($t_{L1}$), L2 lookup ($m_{L1} t_{L2}$), and off-chip memory stall ($m_{L1} m_{L2} t_{\mathrm{mem}}$)—showing why lowering $m_{L1}$ reduces both L2 and DRAM contributions simultaneously, whereas shrinking $t_{\mathrm{mem}}$ only scales the global miss term $m_{L1} m_{L2}$.

### C. Write-Back vs. Write-Through Memory-Traffic Bandwidth Ratio

Compare average downstream bytes moved per CPU memory access under write-through without write-allocate (`WT-NWA`) versus write-back with write-allocate (`WB-WA`). Let $f_{\mathrm{st}}$ be the fraction of memory accesses that are stores of word width $w_{\mathrm{st}}$ bytes, $\mathrm{MR}$ be the overall cache miss rate (for reads under `WT-NWA` with read fraction $1 - f_{\mathrm{st}}$, and for all accesses under `WB-WA`), $B$ be the cache line size, and $f_{\mathrm{dirty}}$ be the fraction of evicted lines that are dirty:

$$Q_{\mathrm{WT}} = (1 - f_{\mathrm{st}})\,\mathrm{MR}_{\mathrm{rd}} B + f_{\mathrm{st}} w_{\mathrm{st}}, \qquad Q_{\mathrm{WB}} = \mathrm{MR}\, B (1 + f_{\mathrm{dirty}}).$$

Taking the downstream traffic ratio $\mathcal{R}_{\mathrm{WB/WT}} = Q_{\mathrm{WB}} / Q_{\mathrm{WT}}$ reveals the exact write-policy crossover condition. When read and write miss rates are comparable ($\mathrm{MR}_{\mathrm{rd}} \approx \mathrm{MR}$), write-back moves strictly less memory traffic than write-through ($\mathcal{R}_{\mathrm{WB/WT}} < 1$) if and only if:

$$\mathrm{MR}\, B (f_{\mathrm{st}} + f_{\mathrm{dirty}}) < f_{\mathrm{st}} w_{\mathrm{st}} \iff \mathrm{MR} < \frac{f_{\mathrm{st}} w_{\mathrm{st}}}{B (f_{\mathrm{st}} + f_{\mathrm{dirty}})}.$$

With strong write locality (small $\mathrm{MR}$), repeated writes coalesce in L1 so $\mathcal{R}_{\mathrm{WB/WT}} \ll 1$; conversely, streaming write-once buffers with high miss rates ($\mathrm{MR}$ large) make `WB-WA` fetch entire $B$-byte lines before overwriting them, inverting the ratio unless non-temporal streaming stores bypass the cache.

### D. Quantitative Scaling & Regime Comparison

| Cache Regime / Design Knob | Exact Mathematical Relationship | Primary Benefit | Secondary Cost / Trade-Off |
| --- | --- | --- | --- |
| Higher associativity ($W \uparrow$, fixed $C, B$) | $s \downarrow 1$, $t \uparrow 1$ per $2\times W$ | Suppresses conflict misses | $W$ parallel tag comparators + hit-mux delay |
| Larger block size ($B \uparrow$, fixed $C, W$) | $b \uparrow 1$, $s \downarrow 1$, $t$ unchanged | Lowers compulsory misses & tag SRAM | Higher refill penalty & false sharing / pollution |
| Write-back vs. write-through | $\mathcal{R}_{\mathrm{WB/WT}} = \frac{\mathrm{MR}\,B(1+f_{\mathrm{dirty}})}{(1-f_{\mathrm{st}})\mathrm{MR}_{\mathrm{rd}}B + f_{\mathrm{st}}w_{\mathrm{st}}}$ | Coalesces repeated store bursts | Dirty evictions & explicit DMA cache-clean ops |
| Two-level hierarchy (`L1+L2`) | $\mathrm{AMAT} = t_{L1} + m_{L1}(t_{L2} + m_{L2} t_{\mathrm{mem}})$ | Shields core from high $t_{\mathrm{mem}}$ | Extra area, inclusion/coherence complexity |

## 6. Worked Example: Synthetic Cache `CacheSys-L1`

Evaluate an L1 data cache with $A = 32\text{-bit}$ physical addresses, capacity $C = 32\text{ KiB} = 32768\text{ B}$, block size $B = 64\text{ B}$, and $W = 4$-way set associativity using write-back (1 valid + 1 dirty bit per line, ignoring LRU bits).

1. **Address bit split:**
   - Offset bits: $b = \log_2(64) = 6\text{ bits}$.
   - Number of sets: $S = 32768 / (64 \times 4) = 128\text{ sets} \implies s = \log_2(128) = 7\text{ bits}$.
   - Tag bits: $t = 32 - 7 - 6 = 19\text{ bits}$.
2. **Total SRAM overhead:** Across $N_{\text{blocks}} = 32768 / 64 = 512$ lines, metadata is $512 \times (19 + 1 + 1) = 10752\text{ bits} = 1344\text{ bytes}$, plus $32768\text{ bytes}$ of data = $34112\text{ bytes}$ total SRAM.
3. **AMAT:** With $t_{\text{hit}} = 1.0\text{ ns}$, $\text{MR} = 0.050$ ($5.0\%$), and $t_{\text{miss}} = 40.0\text{ ns}$:
   $$\text{AMAT} = 1.0 + 0.050 \times 40.0 = 3.00\text{ ns}.$$
4. **Write-back traffic:** At $2.00 \times 10^{8}\text{ accesses/s}$ and dirty-eviction fraction $f_{\text{dirty}} = 0.40$:
   $$\text{Bandwidth} = (2.00 \times 10^{8}) \times 0.050 \times 64\text{ B} \times (1 + 0.40) = 8.96 \times 10^{8}\text{ B/s} = 896.0\text{ MB/s}.$$

## 7. Model Breakdown & Microarchitectural Confounders

Simple blocking AMAT treats misses as serialized, isolated events, ignoring non-blocking Miss Status Holding Registers (MSHRs), critical-word-first refill, and stride hardware prefetchers that overlap memory-level parallelism (MLP) in out-of-order cores. Conversely, in real-time embedded systems, **cache thrashing** on power-of-two array strides (aliasing onto one set), pseudo-LRU replacement pathologies, and write-buffer stall cascades during bursty write-through stores cause tail latencies orders of magnitude worse than average AMAT—explaining why deterministic firmware prefers locked ways or Tightly Coupled Memory (TCM). All cache configurations above are synthetic analytical models with no SRAM layout, silicon signoff, or functional-safety certification claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim).
