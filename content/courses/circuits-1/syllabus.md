# Electrical Circuits I

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative electrical circuit analysis covering the lumped-matter abstraction and Maxwell-to-circuit asymptotics, passive sign convention, KCL/KVL and graph-theoretic Tellegen power conservation, resistive reduction, divider output impedance, and Kennelly $\Delta$–Y transformations, systematic SPD nodal analysis with supernodes and asymmetric linear dependent sources, Euler planar mesh analysis and topological duality, operator linearity, superposition, Thévenin/Norton port equivalents, maximum power transfer calculus and Wheatstone bridge linearization, ideal and finite-gain operational amplifiers with feedback impedance and CMRR scaling, capacitor/inductor energy storage, continuity, and charge-sharing loss, integrating-factor first-order $RC$/$RL$ ZIR/ZSR transients, second-order $RLC$ damping regimes and critical-damping optimality, Euler-exponential phasors and complex impedance, AC double-frequency instantaneous power, complex power, conjugate matching, and power-factor correction, coupled multi-constraint trade-offs, and black-box identifiability.

## Prerequisites

Physics: Electricity & Magnetism (`physics-em`) is a required planned prerequisite, and Calculus I (`calculus-1`) is recommended (`course_ids: ["physics-em"]`, `recommended_course_ids: ["calculus-1"]`). These planned relationships establish no university equivalency, accreditation, or academic credit.

## Authored outcomes

- Apply the lumped-circuit abstraction, passive sign convention, Kirchhoff's current and voltage laws, resistive reduction, and Delta–Wye transformations to solve DC networks and verify Tellegen power conservation.
- Formulate systematic nodal (with supernodes) and planar mesh (with supermeshes) equations for networks containing independent and linear dependent sources, and derive Thévenin/Norton equivalents, superposition decompositions, and maximum power transfer bounds.
- Analyze ideal operational amplifier topologies under negative-feedback virtual-short assumptions and quantify closed-loop gain error caused by finite open-loop gain.
- Derive and solve first-order $RC$/$RL$ ZIR/ZSR switching transients and second-order series/parallel $RLC$ natural and step responses across overdamped, critically damped, and underdamped regimes.
- Transform sinusoidal steady-state circuits into complex phasor/impedance networks, compute real, reactive, apparent power and power-factor correction capacitance, and reconcile synthetic multi-channel lab traces while preserving unrecorded blank channels and correlated sweep provenance.
- Synthesize coupled DC loading, settling-time, damping, and AC power-factor constraints across synthetic power-interface concepts and distinguish mathematical port identifiability from physical hardware certification or safety claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Lumped-Circuit Abstraction, Reference Directions, KCL, KVL, and Power Conservation](modules/01-lumped-abstraction-kcl-kvl-power.md) | 7 | 5 |
| 2 | [Resistive Reduction, Loaded Voltage/Current Dividers, and Delta-Wye Transformations](modules/02-series-parallel-divider-delta-wye.md) | 9 | 5 |
| 3 | [Systematic Nodal Analysis, Supernodes, and Linear Dependent Sources](modules/03-nodal-analysis-supernodes-dependent-sources.md) | 7 | 5 |
| 4 | [Planar Mesh Analysis, Supermeshes, Source Transformation, and Duality](modules/04-mesh-analysis-supermeshes-duality.md) | 7 | 5 |
| 5 | [Linearity, Superposition, and Thevenin/Norton Equivalents with Dependent Sources](modules/05-linearity-superposition-thevenin-norton.md) | 8 | 5 |
| 6 | [Maximum Power Transfer, Efficiency Trade-Offs, and Wheatstone Bridge Diagnostics](modules/06-maximum-power-transfer-bridge-port-efficiency.md) | 7 | 5 |
| 7 | [Operational Amplifiers: Virtual Short, Standard Topologies, and Finite-Gain Error](modules/07-operational-amplifiers-ideal-finite-gain.md) | 7 | 5 |
| 8 | [Energy-Storage Elements: Capacitors, Inductors, Continuity, and Stored Energy](modules/08-capacitors-inductors-continuity-stored-energy.md) | 7 | 5 |
| 9 | [First-Order RC and RL Transients: ZIR/ZSR Decomposition, Time Constants, and Step Switching](modules/09-first-order-rc-rl-transients-forced-response.md) | 8 | 5 |
| 10 | [Second-Order RLC Natural and Step Transients: Overdamped, Critically Damped, and Underdamped Regimes](modules/10-second-order-rlc-natural-step-transients.md) | 7 | 5 |
| 11 | [Sinusoidal Steady State, Phasors, Complex Impedance, and AC Network Analysis](modules/11-phasors-complex-impedance-ac-steady-state.md) | 7 | 5 |
| 12 | [AC Instantaneous Power, Complex Power, Power Factor Correction, and Maximum AC Transfer](modules/12-ac-instantaneous-complex-power-pf-correction.md); [Virtual Lab: Synthetic DC Thevenin, RC Transient, and AC Phasor Power Reconciliation](labs/circuits-transient-phasor-lab.md) | 14 | 9 |
| 13 | [Coupled Multi-Constraint Circuit Trade-Offs: Finite Gain, Settling, Power Factor, and Dissipation](modules/13-coupled-multiport-opamp-ac-tradeoffs.md); [Coupled Power-Interface Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/power-interface-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Energy, Time-Constant, and Efficiency Accounting](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Black-Box Identifiability, Parasitic Degeneracy, and Orthogonal Probing](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (core modules 01–12 deepened in 0.2.0 with first-principles KaTeX derivations, quantitative regime-scaling tables, and bench confounders), 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV multi-domain circuits virtual lab (`labs/circuits-transient-phasor-lab.md`), 1 optional power-interface audit project guide (`assignments/power-interface-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All circuits, parameters, transient traces, and power-interface candidates are original synthetic teaching models. Hardware prototyping authorization, UL/IEC safety compliance, mains power wiring procedures, PCB layout/EMI certification, clinical medical-device instrumentation or human patient dosing, and commercial manufacturing are explicitly excluded. Semiconductor device physics, Laplace/Bode frequency-response design, and three-phase power systems are deferred to `circuits-2` and `analog-electronics`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.002 and 6.007) and public open textbook references (OpenStax University Physics Vol. 2 Ch. 10 & Ch. 15; Engineering LibreTexts DC, AC, and Op-Amp texts by Fiore) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
