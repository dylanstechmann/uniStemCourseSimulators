# Memory Hierarchy I: Direct-Mapped and Set-Associative Caches, AMAT, and Write-Back

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 5. Worked Example: Synthetic Cache `CacheSys-L1`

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

## 6. Model Assumptions and Non-Operational Boundaries

AMAT treats misses as non-overlapping blocking events, neglecting non-blocking Miss Status Holding Registers (MSHRs) and hardware prefetching that hide partial miss latency in out-of-order cores. Conversely, worst-case execution time analysis in real-time cores cannot rely on average miss rates and must bound conflict/capacity misses deterministically or lock critical lines/use tightly coupled scratchpad memory. All cache configurations above are synthetic analytical models with no SRAM layout or silicon signoff instructions.
