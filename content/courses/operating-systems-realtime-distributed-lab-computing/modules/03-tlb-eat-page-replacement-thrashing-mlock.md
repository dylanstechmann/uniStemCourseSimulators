# TLB Effective Access Time, Page Replacement, Thrashing & Memory-Locking (`mlock`) for Control Loops

## Learning aims

Virtual memory solves isolation and sparse addressing, yet it introduces two severe latency hazards for real-time scientific and laboratory software: **TLB translation misses** (tens to hundreds of nanoseconds) and **demand-paged disk/NVMe page faults** (tens of microseconds to milliseconds). Even a single major page fault during a 1 kHz closed-loop actuator update causes an immediate deadline miss.

In this module you will derive closed-form **TLB Effective Access Time (EAT)** for both single-level and multi-level page tables, analyze how a $0.1\%$ major page-fault probability destroys memory throughput, trace classic page replacement policies (**OPT**, **LRU**, **CLOCK**, and **FIFO** including **Belady's anomaly**), compute **Working-Set thrashing** memory deficits, and engineer zero-fault real-time address spaces using POSIX `mlockall(MCL_CURRENT | MCL_FUTURE)` paired with startup stack prefaulting.

## TLB effective access time and page-fault latency cliffs

The Translation Lookaside Buffer (TLB) is a tiny, ultra-fast hardware associative cache mapping recent VPNs to PFNs in $t_t$ time (typically $1$–$2\ \mathrm{ns}$). On a TLB hit (probability $h$), memory access pays $t_t + t_m$. On a TLB miss (probability $1 - h$) in an $L$-level page table, the hardware walker performs $L$ page-table lookups plus the data fetch, paying $t_t + (L + 1) t_m$:

$$
\mathrm{EAT}_{\mathrm{TLB}}(L) = h\,(t_t + t_m) + (1 - h)\,\bigl(t_t + (L + 1)\,t_m\bigr) = t_t + \bigl(1 + L(1 - h)\bigr)\,t_m.
$$

In the canonical single-level case ($L = 1$), this simplifies directly to:

$$
\mathrm{EAT}_{\mathrm{TLB}}(1) = h\,(t_t + t_m) + (1 - h)\,(t_t + 2\,t_m) = t_t + (2 - h)\,t_m.
$$

Notice that when a virtual page is evicted from physical DRAM to NVMe swap space, accessing it triggers a **major page fault** taking $t_{\mathrm{pf}}$ (hundreds of microseconds to milliseconds—three to five orders of magnitude slower than DRAM $t_m$). With major page-fault probability $p$:

$$
\mathrm{EAT}_{\mathrm{pf}} = (1 - p)\,t_m + p\,t_{\mathrm{pf}}.
$$

Because $t_{\mathrm{pf}} / t_m \approx 10^3$ to $10^5$, keeping effective latency within $2\times$ of DRAM demands $p < 10^{-3}$ to $10^{-5}$, and meeting hard real-time deadlines demands **$p = 0$ strictly**.

## Derivation: page replacement policies, Belady's anomaly, thrashing, and `mlock`

### 1. Stack algorithms versus FIFO and Belady's anomaly

When physical RAM is full and a missing page must be loaded, the OS chooses a victim frame via a **page replacement algorithm**:

- **Belady's Optimal (OPT):** Evicts the page whose next use lies farthest in the future. Non-causal (requires future knowledge), yet serves as the exact theoretical lower bound on page faults.
- **Least Recently Used (LRU):** Approximates OPT via temporal locality, evicting the page unused for the longest time. Both OPT and LRU satisfy the **inclusion (stack) property**: for any reference stream, the set of pages held in $k$ frames is always a subset of the pages held in $k + 1$ frames, guaranteeing that adding physical RAM can never increase page faults.
- **CLOCK (Second-Chance):** Practical $O(1)$ hardware-assisted approximation of LRU using each PTE's `Accessed` (`R`) bit arranged in a circular hand. If `R = 1`, the hand clears `R` and advances; if `R = 0`, that frame is evicted.
- **First-In, First-Out (FIFO):** Evicts the oldest resident frame regardless of recent reuse. FIFO violates the stack property and exhibits **Belady's anomaly**: on the classic 12-reference stream `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`, FIFO suffers **9 faults with 3 frames** yet **10 faults with 4 frames**!

### 2. Denning's Working-Set model and thrashing

Each process $i$ requires a minimum resident set of actively referenced pages $W_i(\Delta)$ over a recent window $\Delta$, called its **working set**. On a host with $M_{\mathrm{avail}}$ usable physical memory, the total memory demand across $K$ active processes is $D = \sum_{i=1}^K W_i(\Delta)$. Whenever $D > M_{\mathrm{avail}}$, the fractional memory shortfall is:

$$
\delta_{\mathrm{mem}} = \frac{D - M_{\mathrm{avail}}}{D}.
$$

In this overcommitted regime, every process steals frames from its neighbors' active working sets, triggering continuous swap-out/swap-in cycles known as **thrashing**. CPU utilization plummets because runnable threads spend nearly all their time blocked on storage I/O. Ironically, a naive OS that tries to raise low CPU utilization by admitting even more processes makes $D$ larger and worsens thrashing; the correct remedy is **admission control** (suspending or swapping out entire non-critical processes) until $\sum W_i \le M_{\mathrm{avail}}$.

### 3. Deterministic memory pinning (`mlockall`) and stack prefaulting

Real-time laboratory control loops cannot tolerate either major NVMe swap-in faults or **minor demand-zero faults** (which happen lazily the first time a process touches a newly allocated heap or deep stack page). Hard real-time Linux/POSIX firmware follows a strict two-step initialization ritual before entering its periodic control loop:

1. Call `mlockall(MCL_CURRENT | MCL_FUTURE)` to lock all currently mapped pages into physical DRAM and instruct the kernel to pin future mappings so the page-reclaim daemon can never swap them out.
2. **Prefault the thread stack and heap arenas** at startup (for example, allocating and touching a fixed worst-case stack buffer with `memset` and pre-allocating memory pools), forcing all demand-zero minor page faults to complete during initialization rather than inside the real-time loop.

## Fully worked example

Verify five memory-hierarchy and pinning calculations matching Module 3 practice items:

1. **4-level TLB Effective Access Time:**
   With $L = 4$ levels, $t_t = 0.002\ \mu\mathrm{s}$, $t_m = 0.060\ \mu\mathrm{s}$, and hit rate $h = 0.980$:
   $$
   \mathrm{EAT} = 0.002 + \bigl(1 + 4 \times 0.020\bigr) \times 0.060 = 0.002 + 1.080 \times 0.060 = 0.0668\ \mu\mathrm{s}.
   $$
   (At lower hit rate $h = 0.950$, $\mathrm{EAT} = 0.002 + (1 + 4 \times 0.050) \times 0.060 = 0.0740\ \mu\mathrm{s}$.)

2. **Major page-fault latency cliff:**
   With DRAM time $t_m = 0.100\ \mu\mathrm{s}$, NVMe major page-fault service time $t_{\mathrm{pf}} = 200.0\ \mu\mathrm{s}$, and fault probability $p = 0.00200$:
   $$
   \mathrm{EAT}_{\mathrm{pf}} = 0.998 \times 0.100 + 0.00200 \times 200.0 = 0.0998 + 0.400 = 0.4998\ \mu\mathrm{s},
   $$
   nearly a $5\times$ slowdown from just two faults per thousand accesses.

3. **Working-set thrashing shortfall:**
   Four services demand working sets of $180, 220, 160$, and $240\ \mathrm{MiB}$ ($D = 800\ \mathrm{MiB}$) on a host with $M_{\mathrm{avail}} = 640\ \mathrm{MiB}$:
   $$
   \delta_{\mathrm{mem}} = \frac{800 - 640}{800} \times 100\% = \frac{160}{800} \times 100\% = 20.0\%.
   $$

4. **Belady's anomaly on FIFO replacement:**
   Tracing `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5` with **4 frames** produces misses on `1, 2, 3, 4` (4 faults), hits on `1, 2`, then misses on `5, 1, 2, 3, 4, 5` (6 more faults) = **$10.0$ total faults**—strictly worse than the 9 faults incurred with only 3 frames!

5. **Control-loop deadline breach from an unpinned page fault:**
   A $1000\ \mu\mathrm{s}$ (1 kHz) control loop with $320\ \mu\mathrm{s}$ compute time suffers one $920\ \mu\mathrm{s}$ major swap-in fault:
   $$
   T_{\mathrm{total}} = 320 + 920 = 1240\ \mu\mathrm{s} > 1000\ \mu\mathrm{s},
   $$
   breaching the real-time period until `mlockall` and startup stack prefaulting are enforced.

## Regimes, failure modes, and model limitations

- **`mlockall` permissions and OOM exhaustion:** Pinning excessive memory via `mlockall` consumes non-swappable physical frames; if a memory-leaking background service is also pinned, the host hits the Out-Of-Memory (OOM) killer abruptly instead of degrading gracefully. Real-time processes therefore bound heap growth (`mallopt(M_MMAP_MAX, 0)` and fixed pools) and run under strict `RLIMIT_MEMLOCK` caps.
- **File-backed memory maps (`mmap`):** Even with `mlockall`, writing to a shared file-backed `mmap` region can still trigger synchronous dirty-page writeback throttling inside the kernel page cache unless telemetry files are isolated to a dedicated non-real-time logger thread.
- **Hardware prefetching and NUMA locality:** Simple EAT formulas assume uniform DRAM latency $t_m$; on dual-socket workstations, remote NUMA hops add $1.5\times$–$2\times$ latency unless threads and memory allocations are pinned to the same NUMA node (`numactl` / `mbind`).

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
