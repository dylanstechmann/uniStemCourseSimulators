# Embedded Systems

**Maturity: partial. Version: 0.4.1.**

First-principles quantitative embedded systems engineering connecting memory-mapped I/O (`volatile` semantics, alignment, atomic `BSRR`), clock-tree PLL synthesis and timer/PWM resolution, NVIC interrupt preemption latency and critical-section jitter, DMA bus offload and lock-free SPSC ring buffers, UART baud-rate drift, SPI setup/hold and I2C open-drain pull-up sizing, CAN bit timing and bit-stuffing arbitration, SAR ADC quantization/aperture-jitter/settling, fixed-point Q-format scaling and control delay, RTOS Rate Monotonic (RMS/RTA) and EDF/IPCP schedulability, windowed watchdogs/CRC/SECDED fault containment, low-power duty cycling, and end-to-end WCET/power audit trade-offs across synthetic models.

## Prerequisites

Digital Logic and Computer Interfaces, Programming and Numerical Methods, and Electrical Circuits II are required planned prerequisites (`course_ids: ["digital-electronics", "programming", "circuits-2"]`). These planned relationships establish no university equivalency, safety certification, or academic credit.

## Authored outcomes

- Analyze microcontroller memory maps, natural alignment, `volatile` compiler barriers, atomic bit manipulation, PLL clock trees, and hardware timer/PWM resolution trade-offs.
- Quantify NVIC interrupt preemption latency, critical-section release jitter, DMA block offload efficiency, cache coherency maintenance, and lock-free SPSC ring-buffer invariants.
- Derive physical-layer and framing timing margins across UART asynchronous drift, SPI round-trip setup limits, I2C open-drain RC pull-up bounds, and CAN bit-timing/arbitration schedules.
- Evaluate SAR ADC quantization SNR, aperture-jitter ceilings, sample-and-hold RC settling, fixed-point Q-format scaling/guard bits, and sampled control-loop phase-margin erosion.
- Verify periodic RTOS task sets using Liu–Layland utilization, exact Response-Time Analysis, EDF demand bounds, Priority Inheritance/Ceiling blocking, fault-containment margins (WWDG, CRC, SECDED), and duty-cycled battery lifetimes.
- Reconcile synthetic firmware timing/bus/ADC traces and multi-constraint node feasibility models while preserving unrecorded blank channels, correlated-sweep provenance, and explicit non-certification boundaries.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Microcontroller Memory Maps, MMIO Registers, `volatile` Semantics & Bitwise Control](modules/01-mmio-volatile-bitfields.md) | 7 | 5 |
| 2 | [Clock Trees, PLL Multiplication, Prescalers & Hardware Timer/PWM Resolution](modules/02-clock-trees-timers-pwm.md) | 9 | 5 |
| 3 | [Interrupt Controllers (NVIC), Preemption Latency, Tail-Chaining & Critical Sections](modules/03-nvic-interrupt-latency-critical-sections.md) | 7 | 5 |
| 4 | [DMA Transfers, Bus Contention, Cache Coherency & Lock-Free Ring Buffers](modules/04-dma-coherency-ring-buffers.md) | 8 | 5 |
| 5 | [Asynchronous Serial Communication: UART Framing, Baud-Rate Tolerance & Clock Drift](modules/05-uart-framing-baud-drift.md) | 8 | 5 |
| 6 | [Synchronous & Wired-AND Buses: SPI Timing Margins and I2C Open-Drain Pull-Ups](modules/06-spi-timing-i2c-pullups.md) | 7 | 5 |
| 7 | [Real-Time Field Buses: CAN Bit Timing, Bit-Stuffing Overhead & Non-Destructive Arbitration](modules/07-can-bit-timing-arbitration.md) | 7 | 5 |
| 8 | [Mixed-Signal Front Ends: SAR ADC Quantization, Aperture Jitter, ENOB & DAC Reconstruction](modules/08-adc-quantization-aperture-jitter.md) | 8 | 5 |
| 9 | [Fixed-Point Arithmetic, Q-Format Scaling, Saturation & Digital Control Loop Timing](modules/09-fixed-point-q-format-control.md) | 7 | 5 |
| 10 | [Real-Time Scheduling I: Cyclic Executives, Rate Monotonic (RMS) & Response-Time Analysis](modules/10-rtos-rms-response-time.md) | 7 | 5 |
| 11 | [Real-Time Scheduling II: EDF Schedulability, Sporadic Servers & Priority Inheritance/Ceiling](modules/11-rtos-edf-priority-inheritance.md) | 7 | 5 |
| 12 | [Fault Containment: Windowed Watchdogs, CRC Error Detection & Memory Parity/ECC](modules/12-watchdogs-crc-fault-containment.md); [Virtual Lab: Synthetic Firmware Timing, Bus Framing & ADC Trace Reconciliation](labs/embedded-firmware-traces-lab.md) | 14 | 9 |
| 13 | [Low-Power Duty Cycling, Sleep State Transitions & Battery Lifetime Budgets](modules/13-low-power-duty-cycling-energy.md); [Coupled Embedded Node Timing, Power & Reliability Audit Project Guide (Optional, Ungraded)](assignments/embedded-node-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End WCET, Jitter & Energy Budgeting](modules/14-cumulative-wcet-jitter-synthesis.md); [Case Analysis: Timing Degeneracy, Missing-Channel Risks & Model Identifiability](modules/15-timing-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.1, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and hardware/timing confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, data interpretation, multi-criterion structured analytic-rubric, multiple-select, and single-choice, including 2 symbolic and 2 interactive graph items added in 0.3.0 and 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering ADC Nyquist/DMA/ISR jitter budgeting and windowed watchdog fail-safe timing margins, with 17 seeded `authored-variants-v1` variants preserved across baseline numeric items plus 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV firmware timing/bus/ADC virtual lab (`labs/embedded-firmware-traces-lab.md`), 1 optional coupled embedded-node audit project guide (`assignments/embedded-node-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (expanded with quantitative RMS-vs-EDF, priority-inversion vs. DMA/cache jitter, and ADC/fixed-point noise-budget identifiability checks). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All peripheral maps, timing traces, I2C/SPI/CAN bus parameters, ADC jitter models, and battery budgets are original synthetic teaching models. Functional-safety certification (ISO 26262 ASIL, DO-178C, IEC 61508, IEC 62304), clinical or medical device FDA/EMA approval and human patient dosing/stimulation, live mains or high-voltage switching instructions, EMC compliance testing, and commercial product deployment are explicitly excluded. Advanced microarchitectural pipelines, multi-level caches, and virtual memory are addressed in `computer-architecture-embedded-systems`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.004, 6.033, 6.172, 2.737) and public technical references (FreeRTOS Kernel Docs, RISC-V Unprivileged ISA Spec, Texas Instruments I2C/CAN application notes, Analog Devices University Ch. 20, and Engineering LibreTexts) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
