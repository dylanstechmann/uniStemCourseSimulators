# Operating Systems, Real-Time Firmware & Distributed Lab Computing

Version: 0.2.0.

## Course description

Upper-division and graduate operating systems, real-time firmware engineering, and distributed autonomous-laboratory computing. Topics span hardware privilege rings, trap-frame saves, KPTI/PCID syscall overhead, and direct/indirect context-switch budgets; hierarchical multi-level virtual memory, cold hardware page walks, 2 MiB huge pages, and Copy-on-Write bursts; TLB Effective Access Time, Belady/LRU/CLOCK/FIFO page replacement, Working-Set thrashing, and POSIX `mlockall` with startup stack prefaulting; processes versus POSIX threads, static call-stack budgets, guard pages, and cooperative versus preemptive scheduling; spinlocks versus sleep mutexes, Mesa condition variables, and cache-line-padded acquire-release lock-free SPSC ring buffers; deadlock Coffman conditions, Resource-Allocation Graphs, Banker's safe states, global lock hierarchies, and livelock backoff; fixed-priority Rate-Monotonic Scheduling (Liu-Layland bound, hyperbolic bound, and Joseph-Pandya exact WCRT); dynamic EDF scheduling, Demand Bound Function, Constant Bandwidth Servers, and overload cascades; priority inversion, Priority Inheritance, Immediate Priority Ceiling Protocol, and blocking-aware RTA; interrupt latency decomposition, double-buffered DMA offload, WCET jitter bounds, and telemetry CSV reconciliation; crash-consistent journaling, Write-Ahead Logging, group-commit `fsync` amortization, and SSD write endurance; zero-copy shared-memory IPC, TCP Nagle traps, and CAN-FD dual-rate arbitration; IEEE 1588 PTP/NTP clock offset, path asymmetry, `CLOCK_MONOTONIC`, and Lamport/Vector logical clocks; crash versus Byzantine quorums and Raft leader/log safety; windowed hardware watchdogs, monotonic fencing tokens, and 2oo3 TMR voting; and an integrative five-stage autonomous-lab operating system timing audit. Original, unreviewed, and formative-only.

## Status and scope

This package is part of a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is an original, unreviewed, formative-only partial course package (maturity: partial) and provides no university credit, academic equivalency, or HR credentialing. All timing budgets, benchmark sweeps, and CSV datasets in `labs/` are strictly `synthetic-original`; all third-party sources are link-only references. The material is strictly non-operational and non-safety-critical: it provides NO DO-178C airborne software assurance, NO IEC 62304 medical-device software lifecycle compliance, NO ISO 26262 automotive functional safety, NO IEC 61508 SIL certification, and NO authorization for clinical, life-support, hazardous laboratory, industrial PLC/SCADA, or production control deployment.

## Prerequisites

Programming & Numerical Methods for Bioengineering (`programming`), Algorithms, Data Structures, Concurrency & Scientific Software Engineering (`algorithms-data-structures-scientific-software`), Computer Architecture & Embedded Systems (`computer-architecture-embedded-systems`), and Embedded Systems (`embedded-systems`); recommended Digital Electronics (`digital-electronics`), Signals and Systems (`signals-and-systems`), Feedback Control (`feedback-control`), and Autonomous Labs & Automation (`autonomous-labs-automation`).

## 14-week schedule

| Week | Topics | Lessons | Assessments |
|---|---|---|---|
| 1 | Kernel isolation, privilege rings, traps, syscall overhead & context-switch budgets | Kernel Isolation, Privilege Rings, Traps, Syscall Overhead & Context-Switch Budgets | osrd-1-practice |
| 2 | Virtual memory, multi-level page tables, address-space layout & translation costs | Virtual Memory, Multi-Level Page Tables, Address-Space Layout & Translation Costs | osrd-2-practice |
| 3 | TLB Effective Access Time, page replacement, thrashing & mlockall memory pinning | TLB Effective Access Time, Page Replacement, Thrashing & Memory-Locking (`mlock`) for Control Loops | osrd-3-practice |
| 4 | Processes, POSIX threads, static stack sizing & cooperative vs preemptive concurrency | Processes, POSIX Threads, Stack Sizing & Cooperative vs Preemptive Concurrency | osrd-4-practice |
| 5 | Mutexes, Mesa condition variables, spinlocks & lock-free acquire-release SPSC rings | Mutual Exclusion, Condition Variables, Spinlocks & Lock-Free Single-Producer/Single-Consumer Ring Buffers | osrd-5-practice |
| 6 | Deadlock Coffman conditions, Resource-Allocation Graphs, lock ordering & livelock triage | Deadlock Coffman Conditions, Resource-Allocation Graphs, Lock Ordering & Livelock Triage | osrd-6-practice |
| 7 | Fixed-priority real-time scheduling: Rate-Monotonic, Liu-Layland & exact RTA | Real-Time Fixed-Priority Scheduling: Rate-Monotonic Analysis (Liu–Layland Bound & Exact Response-Time Recurrence) | osrd-7-practice |
| 8 | Dynamic scheduling (EDF), Demand Bound Function, CBS servers & overload cascades | Dynamic Scheduling (EDF), Sporadic Servers & Overload Degradation Modes | osrd-8-practice |
| 9 | Priority inversion, Priority Inheritance, Priority Ceiling Protocol & blocking budgets | Priority Inversion, Priority Inheritance, Priority Ceiling Protocol & Blocking-Time Budgets | osrd-9-practice |
| 10 | Interrupt latency, DMA offload, WCET jitter decomposition & telemetry CSV lab | Interrupt Latency, DMA Offload, Worst-Case Execution Time (WCET) & Jitter Decomposition | osrd-10-practice |
| 11 | Crash-consistent WAL/fsync telemetry storage, zero-copy SHM IPC & CAN-FD bus framing | Deterministic Telemetry Storage: Journaling, Write-Ahead Logging, `fsync` Latency & Crash Consistency; Inter-Process Communication, Zero-Copy Shared Memory, Sockets & CAN-FD / Industrial Bus Framing | osrd-11-practice, osrd-12-practice |
| 12 | Physical clock synchronization (NTP/PTP), CLOCK_MONOTONIC & Lamport/Vector clocks | Clock Synchronization (NTP/PTP), Logical Clocks (Lamport/Vector) & Sensor Timestamp Alignment | osrd-13-practice |
| 13 | Distributed quorums, Raft leader/log safety, windowed watchdogs & fencing tokens | Distributed Fault Tolerance: Quorums, Replicated State Machines & Raft Leader/Log Safety; Watchdog Timers, Safe-State Interlock Supervisors & Split-Brain Prevention in Autonomous Lab Fleets | osrd-14-practice, osrd-15-practice |
| 14 | Integrative autonomous-lab OS timing audit, Case Studio milestones & non-safety scope | Integrative Autonomous Lab Operating System & Real-Time Timing Budget Audit | osrd-16-practice, osrd-integrative-project, osrd-case |

## Learning outcomes

- **osrd-outcome-1** (analyze): Analyze hardware privilege rings, kernel trap and syscall overhead, multi-level virtual memory translation, TLB Effective Access Time, page replacement policies, Working-Set thrashing, and POSIX memory locking (mlockall) with stack prefaulting for real-time control loops.
- **osrd-outcome-2** (apply): Design and verify concurrent process and POSIX thread architectures, static stack budgets with guard pages, sleep-mutex versus spinlock trade-offs, Mesa condition variables, lock-free acquire-release SPSC ring buffers, and deadlock/livelock prevention hierarchies.
- **osrd-outcome-3** (analyze): Analyze real-time fixed-priority (Rate-Monotonic, Liu-Layland, hyperbolic, and Joseph-Pandya exact WCRT) and dynamic-priority (EDF, Demand Bound Function, Constant Bandwidth Server) schedulers, priority-inversion protocols (PIP and IPCP), interrupt latency, DMA offload, and WCET jitter decomposition.
- **osrd-outcome-4** (apply): Engineer crash-consistent telemetry storage (journaling, Write-Ahead Logging, group-commit fsync amortization, write amplification, and SSD endurance) alongside zero-copy shared-memory IPC, socket latency controls, and deterministic CAN-FD bus framing.
- **osrd-outcome-5** (evaluate): Evaluate distributed laboratory clock synchronization (NTP/PTP offset, path asymmetry, oscillator holdover, Lamport and Vector clocks), crash versus Byzantine quorums, Raft leader and log safety, windowed hardware watchdogs, monotonic fencing tokens, and 2oo3 voting reliability.
- **osrd-outcome-6** (create): Integrate memory pinning, lock-free SPSC decoupling, IPCP/RTA response-time bounds, DMA/ISR jitter, crash-consistent WAL logging, CAN-FD framing, PTP alignment, Raft quorums, and autonomous watchdog interlocks in an end-to-end synthetic autonomous-lab OS timing audit while strictly disclaiming DO-178C, IEC 62304, ISO 26262, IEC 61508 certification, production deployment, and academic credit.

## Assessment and grading

All 18 assessments are formative or self-assessment (14 practice sets, 2 data-analysis sets incorporating CSV file-upload telemetry reconciliation, 1 optional ungraded Case Studio five-milestone audit project, and 1 ungraded Case Studio incident triage case in `rubrics/case-studio.json`). Public practice solutions are released after an attempt for self-study. There are no summative grades, deadlines, late penalties, or protected exam keys.

## Readings and synthetic resources

Each of the 16 lessons includes an original university-grade Markdown reading with multi-line KaTeX derivations and worked numerical examples, seven or eight public practice items (120 total across numeric, SymPy symbolic, fixed-axis coordinate-graph, data-interpretation, four-criterion structured, CSV file-upload, single-choice, and multiple-select formats, including 18 deterministic `authored-variants-v1` sets), and 5 retrieval cards (80 total). Two synthetic CSV datasets (`labs/rtos-jitter-telemetry-synthetic.csv` and `labs/wal-fsync-quorum-telemetry-synthetic.csv`, every row tagged `synthetic-original`) support the deterministic CSV summary upload items in Modules 10 and 11.

## Library and accessibility notes

Equations are authored in LaTeX with plain-text interpretations (`math_format: latex-with-text-alternative`). No third-party figures or diagrams are imported. Formal accessibility review and assistive-technology verification of LaTeX and CSV tables remain pending (`unreviewed`). Learners can inspect the CSV files in any plain-text editor, spreadsheet, or Python script.

## Sources and comparator access

All three third-party reference sources are strictly link-only and registered in `content/sources/registry.json`: `osrd-mit-6-828` (MIT OCW 6.828: Operating System Engineering, Fall 2012), `osrd-nist-dads` (NIST Dictionary of Algorithms and Data Structures), and `osrd-nist-isd` (NIST Intelligent Systems Division — Real-Time Robotic & Lab Control Systems). Access status checked on 2026-12-29: `link-only-reference`. Link-only URLs do not imply endorsement, licensing, or course equivalence; zero third-party prose, figures, problems, or datasets were imported.
