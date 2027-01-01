# Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces

**Maturity: partial. Version: 0.4.0.**

Quantitative computer architecture and embedded systems engineering connecting ISA encoding, single-cycle and pipelined datapaths, ILP/Roofline bounds, multi-level cache and virtual-memory hierarchies, peripheral bus framing and DMA offload, interrupt latency and WCET bounds, Rate Monotonic and EDF real-time schedulability, bare-metal MMIO concurrency, fixed-point/ADC/PWM signal interfaces, DVFS energy-delay budgeting, and hardware-in-the-loop fault containment across synthetic models.

## Prerequisites

Recommended sequence: Digital Logic and Computer Interfaces (`digital-electronics`), Embedded Systems (`embedded-systems`), and Programming & Numerical Methods (`programming`). These project-planned dependencies do not establish university equivalency, academic credit, or hardware safety certification.

## Authored outcomes

- Quantify ISA instruction encoding, single-cycle critical-path clock limits, 5-stage pipeline hazard stalls, branch prediction penalties, and Roofline/SIMD throughput ceilings using timing and CPI equations.
- Evaluate cache geometry (tag/index/offset bit splits), multi-level average memory access time (AMAT), write-back bandwidth, virtual-memory page tables, TLB reach, and DRAM row-buffer/refresh overhead.
- Model peripheral bus framing overhead (SPI, I2C, CAN, AXI), DMA burst offload, interrupt latency/jitter, and worst-case execution time (WCET) bounds in deterministic hardware-software interfaces.
- Verify real-time periodic task schedulability under Rate Monotonic (Liu-Layland and exact Response-Time Analysis) and Earliest Deadline First scheduling, including Priority Inheritance and Priority Ceiling blocking bounds, and reason about bare-metal MMIO memory ordering and lock-free ring buffers.
- Compute fixed-point Q-format scaling/overflow margins, ADC quantization SNR, hardware timer PWM resolution, dynamic/leakage energy-delay budgets, DVFS trade-offs, and fault-containment bounds (ECC syndromes, CRC detection, windowed watchdogs).
- Reconcile synthetic architecture/timing/cache/bus traces and multi-domain embedded controller feasibility constraints while preserving unrecorded blanks, correlated-scenario boundaries, and non-certification limits.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [ISA Encoding, Single-Cycle Critical Paths, CPU Performance & Amdahl's Law](modules/01-isa-encoding-timing-amdahl.md) | 9 | 5 |
| 2 | [Pipelined Datapaths, Hazards, Forwarding, Branch Penalties & CPI](modules/02-pipelined-datapaths-hazards-cpi.md) | 7 | 5 |
| 3 | [Instruction-Level Parallelism, Roofline Arithmetic Intensity & SIMD Throughput](modules/03-ilp-roofline-simd-throughput.md) | 7 | 5 |
| 4 | [Memory Hierarchy I: Direct-Mapped & Set-Associative Caches, AMAT & Write-Back](modules/04-memory-hierarchy-caches-amat.md) | 9 | 5 |
| 5 | [Memory Hierarchy II: Multi-Level AMAT, Virtual Memory, TLB Reach & DRAM Timing](modules/05-virtual-memory-tlb-dram-timing.md) | 7 | 5 |
| 6 | [Peripheral Buses (SPI, I2C, CAN, AXI), Framing Overhead & DMA Burst Offload](modules/06-peripheral-buses-dma-offload.md) | 7 | 5 |
| 7 | [Interrupt Architecture, Vector Latency, Jitter & Worst-Case Execution Time (WCET)](modules/07-interrupt-latency-jitter-wcet.md) | 7 | 5 |
| 8 | [Real-Time Scheduling I: Rate Monotonic Liu-Layland & Exact Response-Time Analysis](modules/08-realtime-scheduling-rm-rta.md) | 7 | 5 |
| 9 | [Real-Time Scheduling II: EDF, Priority Inversion, PIP & Priority Ceiling Protocols](modules/09-realtime-scheduling-edf-blocking.md) | 7 | 5 |
| 10 | [Bare-Metal Concurrency & MMIO Correctness: Volatile Ordering, Fences & Lock-Free SPSC](modules/10-baremetal-mmio-fences-spsc.md) | 7 | 5 |
| 11 | [Fixed-Point Q-Format Arithmetic, ADC Quantization SNR & Timer PWM Resolution](modules/11-fixed-point-adc-snr-pwm.md) | 7 | 5 |
| 12 | [Energy-Delay Budgeting, Dynamic Voltage-Frequency Scaling & Sleep Duty-Cycle Lifetime](modules/12-energy-delay-dvfs-sleep-budgets.md); [Virtual Lab: Cache AMAT, DMA Bus Utilization & Real-Time Schedulability Reconciliation](labs/embedded-timing-cache-lab.md) | 14 | 9 |
| 13 | [Hardware-in-the-Loop Fault Containment: Windowed Watchdogs, Hamming SEC-DED ECC & CRC](modules/13-fault-containment-ecc-crc-watchdog.md); [Real-Time Firmware Timing, Memory & Power Audit Project Guide (Optional, Ungraded)](assignments/realtime-firmware-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Synthesis & Deterministic-I/O / WCET Failure Case Analysis](modules/15-deterministic-io-wcet-case-synthesis.md) | 7 | 4 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 16 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and microarchitectural/real-time confounder diagnostics), 114 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, including 2 symbolic and 2 interactive graph items added in 0.3.0, preserving 22 seeded `authored-variants-v1` variants plus 12 derivation-level numeric items), 76 retrieval cards, 1 synthetic timing/cache/bus CSV virtual lab (`labs/embedded-timing-cache-lab.md`), 1 optional real-time firmware audit project guide (`assignments/realtime-firmware-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (expanded with quantitative Roofline memory-vs-compute identifiability, AMAT/TLB vs. CRPD WCET inflation separation, and DVFS-vs-race-to-sleep energy crossover checks). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All processor cores, cache traces, bus transactions, real-time task sets, and power profiles are original synthetic analytical models. Functional-safety certification claims (ISO 26262, DO-178C, IEC 61508, ASIL/DAL qualification), clinical or medical device claims, human dosing, hardware board layout/fabrication recipes, operational controller tuning targets, and commercialization are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.004, 6.823, 6.172, 6.033, 6.828, 16.36) and technical references (RISC-V Unprivileged ISA Specification, FreeRTOS Kernel Repository) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or data.
