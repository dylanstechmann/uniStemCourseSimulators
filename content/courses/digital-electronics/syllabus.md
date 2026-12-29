# Digital Logic and Computer Interfaces

**Maturity: partial. Version: 0.4.0.**

Quantitative digital engineering linking positional and two's-complement number systems, Boolean algebra and Karnaugh-map minimization, CMOS static noise margins and RC propagation/Elmore delays, combinational multiplexers/decoders/carry-lookahead adders/multipliers, bistable latches and edge-triggered flip-flops, metastability resolution, synchronous timing closure ($f_{\max}$, skew, jitter), Moore/Mealy finite-state machines, synchronous counters/SRAM/FPGA LUTs, RTL datapath-controller partitioning, and clock-domain crossing (CDC) synchronizers across synthetic models. Original, unreviewed, and formative-only.

## Prerequisites

Electrical Circuits I (`circuits-1`) is a required planned prerequisite, and Programming and Numerical Methods (`programming`) is recommended (`course_ids: ["circuits-1"]`, `recommended_course_ids: ["programming"]`). These planned dependencies establish no university admission, accreditation, or course-equivalency rules.

## Authored outcomes

- Encode unsigned, signed two's-complement, fixed-point, and BCD quantities, detect overflow/carry boundaries, and minimize Boolean functions using axioms, canonical SOP/POS forms, and Karnaugh maps with don't-cares.
- Analyze CMOS inverter and complex gate networks for static noise margins, $V_{IL}/V_{IH}/V_{OL}/V_{OH}$ transfer limits, RC propagation/contamination delays, logical effort, and dynamic/leakage power.
- Design multi-level combinational functional blocks (multiplexers, decoders, priority encoders, comparators, ripple-carry vs. carry-lookahead adders, and array multipliers) while bounding static hazards and fan-out loading.
- Formulate sequential memory elements (SR/D latches, edge-triggered flip-flops), single-clock setup/hold timing closure ($f_{\max}$ with clock skew and jitter), and Moore/Mealy finite-state machine synthesis with state encoding and glitch-free outputs.
- Architect synchronous counters, shift/parallel registers, SRAM/ROM/LUT arrays, RTL datapath-controller (FSMD) partitions, and multi-clock CDC synchronizers (two-flop MTBF, Gray-coded pointers, handshake/FIFO depth).
- Reconcile synthetic timing/CDC oscilloscope traces and multi-constraint digital-interface candidate tables while preserving missing unrecorded channels, model-identifiability limits, and non-certification boundaries.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Positional Number Systems, Two's Complement Arithmetic & Overflow Bounds](modules/01-number-systems-twos-complement-overflow.md) | 7 | 5 |
| 2 | [Boolean Algebra, Canonical Minterms/Maxterms & Universal Gate Synthesis](modules/02-boolean-algebra-canonical-forms-universal-gates.md) | 7 | 5 |
| 3 | [Karnaugh-Map Minimization, Don't-Care Conditions & Prime Implicants](modules/03-karnaugh-maps-dont-cares-quine-mccluskey.md) | 7 | 5 |
| 4 | [Digital Abstraction, Static Voltage Transfer & CMOS Complementary Networks](modules/04-cmos-voltage-transfer-noise-margins.md) | 7 | 5 |
| 5 | [CMOS Dynamic Switching, RC Propagation Delay & Power Dissipation](modules/05-cmos-rc-delay-logical-effort-power.md) | 10 | 5 |
| 6 | [Combinational Building Blocks: Multiplexers, Decoders, Encoders & Shifters](modules/06-combinational-building-blocks-mux-decoders.md) | 7 | 5 |
| 7 | [Binary Adders, Carry-Lookahead Speedup, Multipliers & Combinational Hazards](modules/07-binary-adders-carry-lookahead-multipliers-hazards.md) | 7 | 5 |
| 8 | [Bistable Storage, SR/D Latches, Edge-Triggered Flip-Flops & Metastability](modules/08-latches-flip-flops-metastability.md) | 7 | 5 |
| 9 | [Synchronous Timing Discipline: Critical Paths, Clock Skew & Jitter](modules/09-synchronous-timing-closure-skew-jitter.md) | 9 | 5 |
| 10 | [Finite-State Machines: Moore vs. Mealy Synthesis, Encoding & Hazard-Free Outputs](modules/10-finite-state-machines-moore-mealy.md) | 7 | 5 |
| 11 | [Counters, Shift Registers, Memory Arrays (SRAM/ROM) & FPGA LUT Mapping](modules/11-counters-registers-sram-luts.md) | 7 | 5 |
| 12 | [RTL Design: Datapath-Controller (FSMD) Partitioning & Serial Interface Timing](modules/12-rtl-datapath-control-fsm-d.md); [Virtual Lab: Synthetic Timing Closure, Metastability & CDC Trace Reconciliation](labs/digital-timing-cdc-lab.md) | 13 | 9 |
| 13 | [Clock-Domain Crossing (CDC): Multi-Flop Synchronizers, Gray Pointers & Async FIFOs](modules/13-clock-domain-crossing-cdc-synchronizers.md); [Coupled Digital Interface & Timing-CDC Audit Project Guide (Optional, Ungraded)](assignments/digital-interface-audit-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled CMOS, Timing, Power & CDC Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Timing Degeneracy, Glitch Masking & Model Identifiability in Digital Interfaces](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and silicon/board confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering synchronous setup / hold / signed skew / pipelining closure and CDC metastability MTBF / Gray-pointer async FIFO sizing, alongside 2 symbolic and 2 interactive graph items, 17 seeded `authored-variants-v1` variants preserved across baseline numeric items, and 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV timing-closure and CDC virtual lab (`labs/digital-timing-cdc-lab.md`), 1 optional coupled digital-interface project guide (`assignments/digital-interface-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (expanded with setup-vs-hold signed skew separation, metastability MTBF exponent sensitivity, and Logical Effort / pipelining throughput-latency diagnostics). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All gate delays, threshold voltages, noise-margin bounds, flip-flop apertures, metastability constants, and bus traces are original synthetic teaching parameters. Foundry PDK sign-off, ASIC tape-out rules, vendor-specific FPGA bitstream generation, safety-critical avionics/industrial certification (DO-254, IEC 61508), clinical translation protocols, FDA/EMA regulatory approval, commercial medical-device distribution, and human dosing calculations are strictly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.004, 6.111, 6.374) and public electronics references (Engineering LibreTexts) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
