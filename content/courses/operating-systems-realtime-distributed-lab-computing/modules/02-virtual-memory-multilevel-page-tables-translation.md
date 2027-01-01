# Virtual Memory, Multi-Level Page Tables, Address-Space Layout & Translation Costs

## Learning aims

Virtual memory gives every laboratory process the illusion of a clean, contiguous, private address space—separating immutable executable code, writable heap allocations, memory-mapped device buffers, and thread stacks—even when dozens of processes share limited physical DRAM. Under the hood, however, every virtual address dereferenced by the CPU must be translated to a physical frame number (PFN) by the Memory Management Unit (MMU) before a DRAM cache line can be fetched. Understanding how page tables are structured, how much RAM they consume, and what happens when a TLB miss triggers a multi-level hardware page walk is essential for predicting worst-case execution times in robotics and laboratory computing.

In this module you will decompose 39-bit (RISC-V Sv39) and 48-bit (x86-64) virtual addresses into hierarchical page-table level indices and page offsets, compute the memory footprint of sparse multi-level page tables versus infeasible flat arrays, quantify hardware page-table walk latency, evaluate **2 MiB huge-page** TLB-reach versus internal-fragmentation trade-offs, and calculate **Copy-on-Write (CoW)** page-fault bursts induced by POSIX `fork()`.

## Address-space layout and hierarchical paging

A classic single-level (flat) page table maps every Virtual Page Number (VPN) directly to an 8-byte Page Table Entry (PTE) containing the physical frame number plus permission/status bits (`Valid`, `Read`, `Write`, `Execute`, `User`, `Accessed`, `Dirty`). On a 48-bit virtual address space with $4096$-byte ($2^{12}$) pages, there are $2^{48 - 12} = 2^{36}$ virtual pages. Storing an 8-byte PTE for every page would require $2^{36} \times 8 = 2^{39}$ bytes—**512 GiB per process**—even for a 1 MiB sensor daemon!

Real operating systems eliminate this waste using a **sparse radix tree (multi-level page table)**. Because each page-table node fits inside one $4\ \mathrm{KiB}$ physical page and each 64-bit PTE consumes $8$ bytes, one page-table node holds:

$$
E_{\mathrm{node}} = \frac{4096\ \mathrm{bytes}}{8\ \mathrm{bytes/PTE}} = 512 = 2^9\ \mathrm{entries}.
$$

Consequently, each level of the radix tree consumes $9$ bits of the virtual address, while the lowest $b_{\mathrm{off}} = \log_2(P_{\mathrm{size}})$ bits index the byte within the page. For a $V$-bit virtual address space with page size $2^{b_{\mathrm{off}}}$ and $b_{\mathrm{lvl}} = 9$ bits per level, the number of radix levels $L$ is:

$$
L = \frac{V - b_{\mathrm{off}}}{b_{\mathrm{lvl}}}.
$$

Unmapped subtrees simply store a zero (`Valid = 0`) entry in their parent table and allocate **zero child page-table pages**. Thus, a sparse process with code near the bottom of memory, heap in the middle, and stack near the top allocates only the small handful of page-table pages along the active paths from the root (`CR3` / `satp`) to its populated leaves.

## Derivation: sparse footprints, hardware walk latency, huge pages, and CoW bursts

### 1. Multi-level page-table footprint for sparse processes

Each leaf (Level-1) page table covers $512 \times 4\ \mathrm{KiB} = 2\ \mathrm{MiB}$ of contiguous virtual address space. Suppose a process maps $N_{\mathrm{L1}}$ distinct leaf tables distributed across $N_{\mathrm{L2}}$ Level-2 directories, $N_{\mathrm{L3}}$ Level-3 directories, and $1$ Level-4 root table. Total resident memory devoted solely to page-table metadata (at $4\ \mathrm{KiB}$ per table page) is:

$$
M_{\mathrm{PT}} = \bigl(1 + N_{\mathrm{L3}} + N_{\mathrm{L2}} + N_{\mathrm{L1}}\bigr) \times 4\ \mathrm{KiB}.
$$

Notice that a 3 MiB process split across code, heap, and stack needs only tens of kilobytes of page tables—a reduction of more than seven orders of magnitude compared to a flat 48-bit table.

### 2. Multi-level TLB-miss translation latency

The trade-off for saving memory with an $L$-level radix tree is **pointer-chasing latency** whenever a virtual address misses in the hardware TLB. Because each level depends on the physical frame address loaded from the previous level, the hardware page-table walker executes $L$ sequential memory lookups before performing the actual data access:

$$
t_{\mathrm{miss}} = t_{\mathrm{TLB}} + (L + 1)\,t_m,
$$

where $t_{\mathrm{TLB}}$ is the initial TLB probe time and $t_m$ is the DRAM access latency (assuming page-table entries also miss in CPU data caches). Under 4-level paging ($L = 4$), a cold TLB miss costs $5\,t_m$—a fivefold latency amplification—which rises further to 24 memory accesses under uncached 2D nested virtualization (guest 4-level inside host 4-level)!

### 3. Huge pages and TLB reach

Hardware page tables allow terminating a walk early at Level 2 (mapping a single $2\ \mathrm{MiB} = 2048\ \mathrm{KiB}$ **huge page** directly instead of pointing to a 512-entry Level-1 table). For an $N_{\mathrm{TLB}}$-entry data TLB, **TLB reach** equals $N_{\mathrm{TLB}} \times P_{\mathrm{size}}$. Upgrading from $4\ \mathrm{KiB}$ base pages to $2\ \mathrm{MiB}$ huge pages increases TLB reach by a factor of:

$$
\frac{2048\ \mathrm{KiB}}{4\ \mathrm{KiB}} = 512\text{-fold},
$$

and simultaneously eliminates Level-1 page-table walks. However, huge pages incur **internal fragmentation** when small allocations cannot fill $2\ \mathrm{MiB}$, and zero-filling or copying a huge page on a Copy-on-Write fault blocks the faulting thread $512\times$ longer than a $4\ \mathrm{KiB}$ page fault.

### 4. Copy-on-Write (`fork`) fault storms

POSIX `fork()` avoids immediately duplicating all physical memory of a parent process by copying only the page-table structure, marking writable shared pages read-only in both parent and child, and deferring physical copies until either process writes to a shared page. If a process exposes $N_{\mathrm{pages}}$ writable pages and fraction $f_w$ are written after `fork()`, each write triggers a hardware protection fault, physical page allocation, 4 KiB `memcpy`, and TLB shootdown costing $t_{\mathrm{CoW}}$:

$$
T_{\mathrm{CoW}} = f_w\,N_{\mathrm{pages}}\,t_{\mathrm{CoW}}.
$$

In a real-time robotics process, an unexpected `fork()` (for example, invoking a helper shell script from a control daemon) triggers thousands of microsecond-scale CoW stalls and cross-core TLB shootdowns. Deterministic services therefore use `posix_spawn()` or pre-forked helper pools established strictly at startup.

## Fully worked example

Verify five virtual-memory engineering calculations matching Module 2 practice items:

1. **Page-table level count (RISC-V Sv39 vs. x86-64):**
   With $4096$-byte pages ($b_{\mathrm{off}} = 12$ bits) and $9$-bit per-level indices ($512$ eight-byte PTEs per table):
   $$
   L_{\mathrm{Sv39}} = \frac{39 - 12}{9} = \frac{27}{9} = 3.0\ \text{levels}, \qquad L_{\mathrm{x86\text{-}64}} = \frac{48 - 12}{9} = \frac{36}{9} = 4.0\ \text{levels}.
   $$

2. **Sparse 4-level page-table memory footprint:**
   A process maps 1 MiB code (`256` pages, 1 L1 table), 1 MiB heap (1 L1 table), and 1 MiB stack (1 L1 table) across 2 L2 and 2 L3 directories plus 1 L4 root (`1 + 2 + 2 + 3 = 8` page-table pages):
   $$
   M_{\mathrm{PT}} = 8 \times 4\ \mathrm{KiB} = 32.0\ \mathrm{KiB}.
   $$

3. **Cold 4-level TLB-miss latency:**
   With $t_{\mathrm{TLB}} = 0.002\ \mu\mathrm{s}$ and DRAM access time $t_m = 0.080\ \mu\mathrm{s}$ across $L = 4$ levels plus 1 data access ($5$ memory accesses):
   $$
   t_{\mathrm{miss}} = 0.002 + 5 \times 0.080 = 0.002 + 0.400 = 0.402\ \mu\mathrm{s}.
   $$

4. **Huge-page TLB reach expansion:**
   Replacing $4\ \mathrm{KiB}$ pages with $2\ \mathrm{MiB}$ ($2048\ \mathrm{KiB}$) huge pages in a 64-entry TLB expands reach from $256\ \mathrm{KiB}$ to $131{,}072\ \mathrm{KiB}$:
   $$
   \frac{131{,}072}{256} = \frac{2048}{4} = 512.0\text{-fold}.
   $$

5. **Copy-on-Write (`fork`) latency burst:**
   A vision worker with $N_{\mathrm{pages}} = 1600$ writable 4 KiB pages modifies $f_w = 25.0\%$ ($400$ pages) after `fork()`, with each CoW fault taking $t_{\mathrm{CoW}} = 6.00\ \mu\mathrm{s}$:
   $$
   T_{\mathrm{CoW}} = 400 \times 6.00\ \mu\mathrm{s} = 2400\ \mu\mathrm{s} = 2.40\ \mathrm{ms}.
   $$

## Regimes, failure modes, and model limitations

- **TLB shootdown IPI storms:** Whenever one thread calls `munmap()` or changes page permissions (`mprotect()`), the OS must send Inter-Processor Interrupts (IPIs) to every other CPU core sharing that address space so they flush stale TLB entries. On multi-core real-time nodes, background memory allocators calling `munmap()` can induce unpredictable microsecond-scale IPI jitter on isolated control cores unless arenas are pre-allocated and pinned.
- **Transparent Huge Pages (THP) compaction stalls:** While statically pre-allocated `hugetlbfs` pools reduce TLB misses deterministically, kernel-managed Transparent Huge Page defragmentation can pause threads for milliseconds while migrating physical frames—and is typically disabled on hard real-time Linux kernels.
- **Cached page walks:** Real CPUs include dedicated Page-Walk Caches (PWCs) that cache upper-level L4/L3/L2 entries; the $(L+1) t_m$ formula represents the conservative cold-walk worst-case bound used in WCET budgeting.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
