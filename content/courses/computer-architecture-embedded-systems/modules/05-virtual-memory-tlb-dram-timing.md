# Memory Hierarchy II: Multi-Level AMAT, Virtual Memory, TLB Reach, and DRAM Timing

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Multi-Level Cache AMAT: Local vs. Global Miss Rates

Modern embedded application processors interpose a larger unified L2 cache between small fast L1 caches and off-chip DRAM. Let $\text{MR}_{\text{L1}}$ be the L1 miss rate, and distinguish carefully between two L2 metrics:
- **Local L2 miss rate ($\text{MR}_{\text{L2,local}}$):** Fraction of accesses *reaching L2* (i.e., L1 misses) that also miss in L2.
- **Global L2 miss rate ($\text{MR}_{\text{L2,global}}$):** Fraction of *all processor memory accesses* that miss in both L1 and L2:
  $$\text{MR}_{\text{L2,global}} = \text{MR}_{\text{L1}} \cdot \text{MR}_{\text{L2,local}}.$$

Applying AMAT recursively gives the two-level average memory access time:

$$\text{AMAT}_{2} = t_{\text{L1}} + \text{MR}_{\text{L1}} \left(t_{\text{L2}} + \text{MR}_{\text{L2,local}} \cdot t_{\text{mem}}\right) = t_{\text{L1}} + \text{MR}_{\text{L1}} \cdot t_{\text{L2}} + \text{MR}_{\text{L2,global}} \cdot t_{\text{mem}},$$

where $t_{\text{L1}}$ is the L1 hit time, $t_{\text{L2}}$ is the L2 hit latency, and $t_{\text{mem}}$ is the main-memory miss penalty. Because L1 filters out the most frequent temporal hits, $\text{MR}_{\text{L2,local}}$ appears numerically higher ($20\text{–}45\%$) than $\text{MR}_{\text{L1}}$ ($2\text{–}8\%$), yet $\text{MR}_{\text{L2,global}}$ remains small ($0.5\text{–}3\%$).

## 2. Virtual Memory, Radix Page Tables, and VIPT Indexing

Virtual memory isolates firmware tasks and drivers into private virtual address spaces mapped onto physical memory frames of page size $P = 2^p$ bytes (commonly $4\text{ KiB} = 4096\text{ B}$, $p = 12$ bits). A virtual address splits into a Virtual Page Number ($\text{VPN}$) and an invariant page offset ($p$ bits); address translation maps $\text{VPN} \to \text{PPN}$ (Physical Page Number).

A flat single-level page table for a 32-bit address space ($4\text{ KiB}$ pages, $4\text{-byte}$ PTEs) requires $2^{20} \times 4\text{ B} = 4\text{ MiB}$ *per process*, which is prohibitive on resource-constrained systems and impossible for 64-bit spaces. Multi-level radix page tables (such as RISC-V `Sv32`, splitting the 20-bit VPN into two 10-bit indices, or `Sv39`, using three 9-bit indices over 39 virtual bits with `8-byte` PTEs) allocate leaf tables on demand. However, a $k$-level hardware page-table walk requires up to $k$ dependent memory reads on every translation miss!

To accelerate L1 indexing without waiting for translation, caches often use **Virtually Indexed, Physically Tagged (VIPT)** addressing: the cache index and block offset together stay within the page offset ($s + b \le p$, meaning $C / W \le P$). Because page-offset bits do not change under $\text{VPN} \to \text{PPN}$ translation, L1 set lookup proceeds in parallel with TLB lookup, avoiding virtual-aliasing conflicts.

## 3. TLB Reach and Translation Overhead

A Translation Lookaside Buffer (TLB) caches recent $(\text{VPN} \to \text{PPN}, \text{permissions})$ pairs in a fast associative structure of $N_{\text{TLB}}$ entries. The contiguous working-set memory span mappable without a TLB miss is the **TLB reach**:

$$R_{\text{TLB}} = N_{\text{TLB}} \cdot P.$$

For $N_{\text{TLB}} = 64$ entries and $P = 4\text{ KiB}$ pages, $R_{\text{TLB}} = 256\text{ KiB}$—smaller than many DSP frame buffers or neural-network weight tensors! Superpages (such as $2\text{ MiB}$ `Sv39` megapages) expand $R_{\text{TLB}}$ by $512\times$ without adding SRAM entries, suppressing TLB thrashing.

When a TLB miss occurs at rate $\text{MR}_{\text{TLB}}$ and incurs a hardware/software page-walk penalty $t_{\text{walk}}$ before the physical address is known, effective access time adds the translation penalty term:

$$\text{AMAT}_{\text{eff}} = t_{\text{TLB,hit}} + \text{MR}_{\text{TLB}} \cdot t_{\text{walk}} + \text{AMAT}_{\text{cache}},$$

where $t_{\text{TLB,hit}} = 0$ if TLB lookup overlaps completely with VIPT L1 set access.

## 4. DRAM Row Buffers, Bank Timing, and Refresh Overhead

Main memory (SDRAM / LPDDR) stores each bit as charge on a trench/stacked capacitor accessed through a 2D bank array of rows and columns:
- **Row-buffer hit (open-page policy):** When the requested row is already latched in the bank's sense amplifiers, only column decode and burst transfer occur, taking $t_{\text{CAS}}$ (plus burst cycles).
- **Row-buffer miss (empty bank):** Requires Row-Address-to-Column delay ($t_{\text{RCD}}$) followed by $t_{\text{CAS}}$.
- **Row-buffer conflict (different row open in the same bank):** Must first **precharge** (`PRE`) the sense amplifiers to write back the currently open row ($t_{\text{RP}}$), then **activate** (`ACT`) the new row ($t_{\text{RCD}}$), then issue column read (`CAS`, $t_{\text{CAS}}$):
  $$t_{\text{conflict}} = t_{\text{RP}} + t_{\text{RCD}} + t_{\text{CAS}}.$$

Because DRAM cell charge leaks over tens of milliseconds, memory controllers issue periodic **auto-refresh** commands (`REF`) at average interval $t_{\text{REFI}}$ (commonly $7.8\,\mu\text{s} = 7800\text{ ns}$ for 8192 rows per $64\text{ ms}$ retention window), blocking bank accesses for refresh cycle time $t_{\text{RFC}}$. The unavoidable refresh availability loss fraction is:

$$f_{\text{refresh}} = \frac{t_{\text{RFC}}}{t_{\text{REFI}}},$$

making available DRAM duty cycle $(1 - f_{\text{refresh}})$ and introducing deterministic-looking stall spikes when a periodic refresh collides with a critical real-time memory fetch.

## 5. First-Principles Derivation

### A. Multi-Level Radix Page-Table Size vs. Flat-Table Savings

Consider a $V$-bit virtual address space with page size $P = 2^p$ bytes and page-table entry (PTE) width $e$ bytes. Each page-table page holds $E = P / e = 2^{p - \log_2 e}$ entries, indexing $b_{\mathrm{lvl}} = \log_2 E$ virtual page number (VPN) bits per level. A flat single-level page table must pre-allocate entries for all $2^{V - p}$ virtual pages regardless of occupancy:

$$M_{\mathrm{flat}} = 2^{V - p} \cdot e.$$

In a balanced two-level radix tree ($V - p = b_1 + b_2$, with $b_2 = \log_2 E$ and $b_1 = V - p - b_2$), the root directory always occupies $2^{b_1} e$ bytes (one page when $b_1 = b_2$), while second-level leaf tables are allocated *only* for the $N_{\mathrm{L2}}$ active virtual regions containing mapped pages:

$$M_{\mathrm{2\text{-}lvl}} = \left(1 + N_{\mathrm{L2}}\right) P, \qquad \text{Savings ratio} = 1 - \frac{M_{\mathrm{2\text{-}lvl}}}{M_{\mathrm{flat}}}.$$

For a sparse embedded process mapping $N_{\mathrm{L2}} = 4$ contiguous segments (text, data, stack, MMIO) in a 32-bit `Sv32` space ($P = 4\text{ KiB}$, $e = 4\text{ B}$, $M_{\mathrm{flat}} = 4096\text{ KiB}$), $M_{\mathrm{2\text{-}lvl}} = 5 \times 4\text{ KiB} = 20\text{ KiB}$—a **$99.51\%$ memory reduction**! Only when a process touches nearly every virtual region ($N_{\mathrm{L2}} \to 2^{b_1}$) does the root page add a slight $1 / 2^{b_1}$ overhead relative to a flat table.

### B. TLB Hit/Miss Effective Access Time and VIPT Aliasing Proof

On every virtual memory reference passing through a serial (non-overlapped) TLB backed by a $k$-level uncached hardware page walk, a TLB hit (probability $1 - m_{\mathrm{TLB}}$) incurs TLB lookup $t_{\mathrm{TLB}}$ followed by one physical memory access $t_{\mathrm{mem}}$. A TLB miss (probability $m_{\mathrm{TLB}}$) incurs $t_{\mathrm{TLB}}$, then $k$ sequential dependent memory reads to traverse levels $1 \dots k$ of the radix tree ($k\,t_{\mathrm{mem}}$), and finally the target data fetch $t_{\mathrm{mem}}$:

$$t_{\mathrm{eff}} = (1 - m_{\mathrm{TLB}})\left(t_{\mathrm{TLB}} + t_{\mathrm{mem}}\right) + m_{\mathrm{TLB}}\left(t_{\mathrm{TLB}} + (k + 1) t_{\mathrm{mem}}\right) = t_{\mathrm{TLB}} + t_{\mathrm{mem}} + m_{\mathrm{TLB}} k\, t_{\mathrm{mem}}.$$

To hide $t_{\mathrm{TLB}}$ behind L1 set indexing via a VIPT cache without synonym aliasing (two virtual addresses mapping to the same physical frame landing in different L1 sets), every set-index bit must come exclusively from the untranslated page-offset field:

$$s + b \le p \iff \log_2\!\left(\frac{C}{B \cdot W}\right) + \log_2 B \le \log_2 P \iff \frac{C}{W} \le P.$$

Thus a $4\text{ KiB}$ page size caps an alias-free VIPT L1 cache at $4\text{ KiB}$ per way (e.g., $32\text{ KiB}$ requires at least $W = 8$ ways).

### C. DRAM Row-Buffer Hit vs. Conflict Latency and Policy Crossover

In a single DRAM bank with open-page row management, let $p_{\mathrm{hit}}$ be the probability that an arriving request targets the currently latched row, and $1 - p_{\mathrm{hit}}$ be the row-conflict probability. Under an **open-page policy**, a hit takes only column access $t_{\mathrm{CL}}$ (identical to $t_{\mathrm{CAS}}$), whereas a conflict must precharge, activate, and read ($t_{\mathrm{RP}} + t_{\mathrm{RCD}} + t_{\mathrm{CL}}$):

$$t_{\mathrm{open}} = p_{\mathrm{hit}}\, t_{\mathrm{CL}} + (1 - p_{\mathrm{hit}})\left(t_{\mathrm{RP}} + t_{\mathrm{RCD}} + t_{\mathrm{CL}}\right) = t_{\mathrm{CL}} + (1 - p_{\mathrm{hit}})\left(t_{\mathrm{RP}} + t_{\mathrm{RCD}}\right).$$

Under a **closed-page policy**, the controller precharges immediately after every burst (hiding $t_{\mathrm{RP}}$ in idle background time when utilization is low), so every request pays $t_{\mathrm{closed}} = t_{\mathrm{RCD}} + t_{\mathrm{CL}}$. Setting $t_{\mathrm{open}} = t_{\mathrm{closed}}$ yields the break-even row-buffer hit probability:

$$t_{\mathrm{CL}} + (1 - p_{\mathrm{hit}}^*)\left(t_{\mathrm{RP}} + t_{\mathrm{RCD}}\right) = t_{\mathrm{RCD}} + t_{\mathrm{CL}} \implies p_{\mathrm{hit}}^* = \frac{t_{\mathrm{RP}}}{t_{\mathrm{RP}} + t_{\mathrm{RCD}}}.$$

When $t_{\mathrm{RP}} = t_{\mathrm{RCD}}$, open-page beats closed-page whenever spatial locality keeps $p_{\mathrm{hit}} > 50\%$, whereas highly multiplexed multi-tasking or random scatter accesses drop $p_{\mathrm{hit}}$ below $p_{\mathrm{hit}}^*$ and favor closed-page management.

### D. Quantitative Scaling & Regime Comparison

| Memory Subsystem Regime | Governing Equation | Sensitivity / Break-Even | Architectural Remedy |
| --- | --- | --- | --- |
| Sparse vs. dense page table | $M_{\mathrm{2\text{-}lvl}} = (1 + N_{\mathrm{L2}}) P$ vs. $2^{V-p} e$ | $> 99\%$ savings for sparse tasks | Multi-level radix tree (`Sv32`/`Sv39`) |
| TLB walk amplification | $t_{\mathrm{eff}} = t_{\mathrm{TLB}} + t_{\mathrm{mem}} + m_{\mathrm{TLB}} k\, t_{\mathrm{mem}}$ | Linear in walk depth $k$ (2–4 levels) | Superpages (`2 MiB`) + page-walk caches |
| VIPT L1 alias boundary | $C / W \le P$ | Exceeding $P$ allows virtual synonyms | Increase ways $W$ or enforce OS page coloring |
| DRAM row policy crossover | $p_{\mathrm{hit}}^* = t_{\mathrm{RP}} / (t_{\mathrm{RP}} + t_{\mathrm{RCD}})$ | Conflict adds $t_{\mathrm{RP}} + t_{\mathrm{RCD}}$ ($3\times$ hit) | Bank interleaving + open/closed adaptive policy |

## 6. Worked Example: Synthetic Subsystem `MemSys-V5`

Consider embedded processor `MemSys-V5` with $t_{\text{L1}} = 1.0\text{ ns}$, $\text{MR}_{\text{L1}} = 0.040$, $t_{\text{L2}} = 6.0\text{ ns}$, $\text{MR}_{\text{L2,local}} = 0.250$, and $t_{\text{mem}} = 80.0\text{ ns}$. Its VIPT L1 cache overlaps a $64$-entry TLB ($4\text{ KiB}$ pages) with set indexing ($t_{\text{TLB,hit}} = 0$), while TLB misses occur at $\text{MR}_{\text{TLB}} = 0.0050$ with page-walk penalty $t_{\text{walk}} = 120.0\text{ ns}$. Its LPDDR rank has $t_{\text{RP}} = 15\text{ ns}$, $t_{\text{RCD}} = 15\text{ ns}$, $t_{\text{CAS}} = 15\text{ ns}$, $t_{\text{RFC}} = 260\text{ ns}$, and $t_{\text{REFI}} = 7800\text{ ns}$.

1. **Global L2 miss rate and cache AMAT:**
   $$\text{MR}_{\text{L2,global}} = 0.040 \times 0.250 = 0.0100\;(1.00\%),$$
   $$\text{AMAT}_{\text{cache}} = 1.0 + 0.040 \times (6.0 + 0.250 \times 80.0) = 1.0 + 0.040 \times 26.0 = 2.040\text{ ns}.$$
2. **TLB reach and translation-adjusted AMAT:**
   $$R_{\text{TLB}} = 64 \times 4\text{ KiB} = 256\text{ KiB},$$
   $$\text{AMAT}_{\text{eff}} = 0 + 0.0050 \times 120.0 + 2.040 = 0.600 + 2.040 = 2.640\text{ ns}.$$
3. **DRAM conflict vs. hit and refresh overhead:** A row hit takes $t_{\text{CAS}} = 15.0\text{ ns}$ vs. a row conflict at $15 + 15 + 15 = 45.0\text{ ns}$ ($3.0\times$ slower). Refresh consumes $f_{\text{refresh}} = 260 / 7800 = 0.03333$ ($3.33\%$) of rank time.

## 7. Model Breakdown & Microarchitectural Confounders

Analytical AMAT and $t_{\mathrm{eff}}$ formulas treat page-table walk accesses as uniform $t_{\mathrm{mem}}$ latencies, whereas real MMUs cache intermediate radix entries inside dedicated Page-Walk Caches and L1/L2 caches—yet under nested virtualization (two-dimensional guest-to-host page walks), a single TLB miss can explode from $k$ accesses to $(k + 1)^2 - 1$ memory reads! In DRAM subsystems, shared bank-group timing constraints (`tFAW`, `tWTR`, read-to-write bus turnaround), temperature-doubled refresh rates above $85\,^\circ\mathrm{C}$ (halving $t_{\mathrm{REFI}}$), and out-of-order FR-FCFS memory-controller reordering create correlated tail spikes invisible to mean-latency formulas. Real DDR PHY calibration, electrical signal integrity, OS kernel memory-allocator source code, and functional-safety certification claims (no ISO 26262, DO-178C, IEC 61508, or clinical claim) lie outside this analytical model.
