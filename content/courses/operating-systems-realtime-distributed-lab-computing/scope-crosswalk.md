# Scope Crosswalk

## Included quantitative scope

- Kernel protection & virtual memory (Modules 1–3): hardware privilege rings, trap-frame transfer budgets, Meltdown KPTI versus hardware PCID, direct and indirect context-switch overhead, syscall batching speedups, Sv39 and x86-64 4-level page-table decomposition, sparse radix memory footprints, cold hardware page-walk latency, 2 MiB huge-page TLB reach vs. internal fragmentation, Copy-on-Write `fork()` bursts, single- and multi-level TLB Effective Access Time ($t_t + (2 - h) t_m$), Belady/LRU/CLOCK/FIFO replacement (including Belady's anomaly), Working-Set thrashing shortfalls, and `mlockall` with startup stack prefaulting.
- Concurrency, synchronization & deadlocks (Modules 4–6): processes vs. POSIX threads, static call-chain plus ISR stack sizing, MMU/MPU guard pages and clash probing, cooperative coroutine wait bounds, multi-core spinlock vs. sleep-mutex crossover, Mesa condition-variable `while` loops, wait-free power-of-two SPSC ring buffers, acquire-release memory ordering, 64-byte cache-line false-sharing padding, Coffman deadlock conditions, single- vs. multi-instance Resource-Allocation Graphs, Banker's safe-state releases, global lock-ordering hierarchies, and randomized backoff livelock triage.
- Real-time scheduling, blocking & hardware determinism (Modules 7–10): fixed-priority Rate-Monotonic Scheduling, Liu-Layland and hyperbolic utilization bounds, Joseph-Pandya exact WCRT fixed-point iteration, Deadline-Monotonic Scheduling, uniprocessor EDF $U \le 100\%$ and Demand Bound Function $\mathrm{dbf}(t)$, Constant Bandwidth Server temporal isolation, RMS shedding vs. EDF domino overload cascades, unbounded priority inversion, Priority Inheritance vs. Immediate Priority Ceiling Protocol single-blocking and deadlock immunity, blocking-aware RTA, four-stage interrupt latency budgets, double-buffered DMA offload and D-cache coherency, peak-to-peak jitter, static vs. measured WCET margins, and synthetic telemetry CSV reconciliation (`labs/rtos-jitter-telemetry-synthetic.csv`).
- Storage, IPC, fieldbuses, distributed coordination & integrative audit (Modules 11–16): ordered vs. full data journaling, Write-Ahead Logging crash recovery, group-commit `fsync()` amortization, Write Amplification Factor, industrial SSD endurance, synthetic durability CSV reconciliation (`labs/wal-fsync-quorum-telemetry-synthetic.csv`), zero-copy `shm_open`/`mmap` IPC, TCP Nagle + delayed-ACK inflation, CAN-FD dual-rate airtime, bus utilization, non-destructive bitwise arbitration, propagation-limited cable length, IEEE 1588 PTP four-timestamp offset $((t_2 - t_1) - (t_4 - t_3))/2$, path-asymmetry bias, quartz holdover drift, `CLOCK_MONOTONIC`, Lamport and Vector clocks, crash ($2f + 1$) vs. Byzantine ($3f + 1$) quorums, Raft Election Restriction and current-term commit safety, CAP/FLP decoupling, standard and windowed hardware watchdogs, monotonic downstream fencing tokens, idealized 2oo3 TMR voting vs. common-cause failures, and five-stage end-to-end autonomous-lab timing budget audits.

## Non-overlap boundary with sibling courses

- **Above `programming` and `algorithms-data-structures-scientific-software`:** Moves beyond general-purpose data structures, Roofline kernels, and DAG parallelism into OS kernel protection boundaries, MMU paging/TLB physics, POSIX thread stacks, hard real-time fixed/dynamic schedulers (RMS/EDF/IPCP), DMA/ISR timing budgets, crash-consistent WAL persistence, CAN-FD arbitration, PTP clock sync, Raft consensus, and hardware watchdog supervisors.
- **Complementary to `computer-architecture-embedded-systems`, `embedded-systems`, and `autonomous-labs-automation`:** Bridges bare-metal hardware architecture and peripheral drivers into multi-tasking OS kernels, RTOS timing guarantees, and fault-tolerant distributed laboratory fleets.

## Explicitly excluded or deferred scope

- Safety-critical software assurance standards: NO DO-178C airborne avionics assurance, NO IEC 62304 medical-device software lifecycle validation, NO ISO 26262 automotive functional safety, and NO IEC 61508 SIL certification.
- Live kernel module compilation, hardware-in-the-loop PLC/SCADA wiring, cryptographic TLS/attestation audits, summative graded examinations, academic university credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All three link-only references in `content/sources/registry.json` (`osrd-mit-6-828`, `osrd-nist-dads`, and `osrd-nist-isd`) were URL-checked on 2026-12-29 (`link-only-reference`). No external prose, syllabus excerpts, problem sets, figures, or datasets were imported.

## Prerequisite alignment

Builds directly on `programming`, `algorithms-data-structures-scientific-software`, `computer-architecture-embedded-systems`, and `embedded-systems`, with `digital-electronics`, `signals-and-systems`, `feedback-control`, and `autonomous-labs-automation` recommended. This package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all materials remain strictly original, unreviewed, formative-only, non-safety-critical, and strictly non-operational.
