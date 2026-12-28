# Analog Electronics

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative analog electronics linking semiconductor $p$-$n$ junction electrostatics and Shockley diode incremental resistance, rectifier ripple filtering and Zener regulation, BJT DC bias stabilization and hybrid-$\pi$ small-signal stages, MOSFET square-law saturation and cascode amplification, current mirrors and active loads, differential pairs with CMRR and offset analysis, transition frequency $f_T$ and Miller open-circuit time constants, Class A/B/AB output efficiency and thermal limits, negative feedback topologies and phase-margin compensation, op-amp GBW/slew/noise nonidealities, and multi-constraint sensor analog front-end design across synthetic models.

## Prerequisites

Electrical Circuits I is a required planned prerequisite (`course_ids: ["circuits-1"]`), and Calculus II is recommended (`recommended_course_ids: ["calculus-2"]`). These planned relationships establish no university equivalency, accreditation, or academic credit.

## Authored outcomes

- Quantify $p$-$n$ junction built-in potential, depletion capacitance, Shockley incremental diode conductance, capacitive rectifier ripple, and Zener line/load regulation across low-voltage synthetic circuits.
- Formulate BJT and MOSFET DC operating-point biasing, saturation/active region checks, hybrid-$\pi$ and square-law small-signal equivalents, and common-emitter/common-source/follower/cascode amplifier gains and impedances.
- Analyze current mirrors, active-loaded gain stages, differential-pair half-circuits, common-mode rejection ratio (CMRR), and mismatch-induced input offset voltage.
- Evaluate transistor high-frequency transition frequency $f_T$, Miller capacitance multiplication, open-circuit time constants (OCTC), Class A/B/AB output-stage efficiency, feedback loop gain, phase margin, and op-amp slew/thermal-noise limits.
- Reconcile synthetic amplifier bias, Miller bandwidth, and RMS output noise traces while preserving blank unrecorded channels and non-independent correlated sweep provenance.
- Synthesize coupled bandwidth, slew-rate, stability, noise, and power constraints across synthetic sensor analog front-end (AFE) candidates and distinguish mathematical model identifiability from silicon qualification or clinical device claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [PN Junction Electrostatics, Shockley Diode Law, and Small-Signal Conductance](modules/01-semiconductor-junctions-diode-models.md) | 8 | 5 |
| 2 | [Rectification, Capacitive Ripple Filtering, Zener Shunt Regulation, and Clamp Networks](modules/02-rectifiers-zener-regulation-clippers.md) | 7 | 5 |
| 3 | [Bipolar Junction Transistor Physics, Operating Regions, and Bias Stabilization](modules/03-bjt-physics-dc-biasing-stability.md) | 7 | 5 |
| 4 | [BJT Hybrid-Pi Small-Signal Modeling and Single-Stage Amplifiers](modules/04-bjt-small-signal-hybrid-pi-amplifiers.md) | 7 | 5 |
| 5 | [MOSFET Square-Law Physics, Channel-Length Modulation, and DC Biasing](modules/05-mosfet-physics-iv-biasing.md) | 7 | 5 |
| 6 | [MOSFET Small-Signal Amplifiers (CS, CD, CG) and Cascode Gain Stages](modules/06-mosfet-small-signal-amplifiers-cascode.md) | 8 | 5 |
| 7 | [Current Mirrors, Active Loads, and High-Compliance Mirror Topologies](modules/07-current-mirrors-active-loads.md) | 7 | 5 |
| 8 | [Differential Pairs, Half-Circuit Symmetry, CMRR, and Input Offset Voltage](modules/08-differential-pairs-cmrr-offset.md) | 7 | 5 |
| 9 | [High-Frequency Transistor Models, f_T, Miller Effect, and Open-Circuit Time Constants](modules/09-high-frequency-miller-poles-ft.md) | 7 | 5 |
| 10 | [Multistage Coupling, Class A/B/AB Output Stages, and Thermal Dissipation Limits](modules/10-multistage-amplifiers-output-stages.md) | 7 | 5 |
| 11 | [Feedback Topologies, Blackman Impedance Formula, and Phase Margin Compensation](modules/11-feedback-topologies-loop-gain-stability.md) | 8 | 5 |
| 12 | [Op-Amp Nonidealities: Finite GBW, Slew Rate, Offset/Bias Currents, and Electronic Noise](modules/12-op-amp-nonidealities-slew-noise.md); [Virtual Lab: Synthetic Amplifier Bias, Miller Bandwidth, and Output Noise Reconciliation](labs/amplifier-frequency-noise-lab.md) | 15 | 9 |
| 13 | [Coupled Analog Front-End Trade-Offs: Headroom, Gain-Bandwidth, Noise, and Stability](modules/13-coupled-afe-gain-noise-headroom-tradeoffs.md); [Low-Noise Sensor Analog Front-End Design Audit Project Guide (Optional, Ungraded)](assignments/sensor-afe-design-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Signal Chain Limits in a Synthetic Analog Front End](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Small-Signal, Bandwidth, and Noise Model Identifiability in Analog Circuits](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and hardware-confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, data interpretation, multi-criterion structured analytic-rubric, multiple-select, and single-choice, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering op-amp GBW/slew/noise budgeting and differential-pair CMRR / Miller phase-margin compensation audits, with 17 seeded `authored-variants-v1` variants across key quantitative items), 80 retrieval cards, 1 synthetic CSV amplifier bias/bandwidth/noise virtual lab (`labs/amplifier-frequency-noise-lab.md`), 1 optional sensor AFE design project guide (`assignments/sensor-afe-design-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All semiconductor device parameters, amplifier traces, Miller capacitances, noise floors, and sensor AFE candidates are original synthetic teaching models. High-voltage AC mains safety isolation, switching power-converter magnetics, RF/microwave IC tape-out fabrication recipes, clinical medical-device regulatory approval (FDA/EMA), human patient-contact isolation testing, and commercial product distribution are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.012, 6.301, 6.302, 6.071J) and public technical references (Engineering LibreTexts Semiconductor Devices & Op-Amps, OpenStax University Physics Vol. 3 Ch. 9) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
