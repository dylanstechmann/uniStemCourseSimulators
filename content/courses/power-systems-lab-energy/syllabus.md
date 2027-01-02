# Electrical Power, Microgrids & Facility Energy Systems

**Maturity: partial. Version: 0.4.0.**

Quantitative electrical power, power-electronics, microgrid dispatch, protection coordination, unbalanced sequence-network load flow with neutral shift, grid-forming and grid-following inverter control with LCL damping and fault-ride-through screening, and facility thermal-energy recovery modeling across synthetic networks.

## Prerequisites

Recommended sequence: Electrical Circuits II; Electricity and Magnetism; Engineering Thermodynamics. These project-planned dependencies do not establish electrical licensing, utility interconnection approval, or course equivalency.

## Authored outcomes

- Analyze single-phase and balanced three-phase AC power, per-unit transformer equivalents, $\Pi$-line transmission $ABCD$ matrices, and AC/DC power-flow equations under linear and thermal limits.
- Model synchronous machine steady-state power-angle curves, equal-area transient stability margins, DC-DC switching converter ripple, and three-phase PWM inverter $dq0$/droop control.
- Quantify solar PV single-diode maximum-power scaling, Thévenin battery discharge efficiency, $N-1$ microgrid autonomy budgets, and islanded load-shedding ledgers.
- Compute symmetrical fault currents, inverse-time overcurrent relay coordination margins, total harmonic distortion true power factor, and grounding fault-loop bounds.
- Reconcile synthetic three-phase feeder, inverter efficiency, and outage-reserve ledger traces while preserving unrecorded channels and diagnosing calibration mismatches.
- Evaluate coupled microgrid energy-budget, CHP thermal-recovery, and fault-margin architectures while separating algebraic model identifiability from licensing or energized operations.
- Analyze unbalanced three-phase networks with symmetric components and neutral-shift bounds, and evaluate grid-forming versus grid-following inverter control, LCL resonance damping, and fault-ride-through screening evidence without compliance claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Single-Phase and Balanced Three-Phase AC Power](modules/01-single-and-three-phase-ac-power.md) | 7 | 5 |
| 2 | [Per-Unit Normalization and Power Transformers](modules/02-per-unit-and-transformers.md) | 7 | 5 |
| 3 | [Transmission Lines and Distribution Feeder Models](modules/03-transmission-feeder-models.md) | 8 | 5 |
| 4 | [Bus Admittance and Power-Flow Analysis](modules/04-power-flow-analysis.md) | 7 | 5 |
| 5 | [Synchronous Machines and Transient Rotor-Angle Stability](modules/05-synchronous-machines-stability.md) | 7 | 5 |
| 6 | [Power Electronics I: Non-Isolated DC–DC Converters](modules/06-power-electronics-dcdc-converters.md) | 7 | 5 |
| 7 | [Power Electronics II: Three-Phase PWM Inverters, dq0 Decoupling, and Droop Control](modules/07-inverters-dq0-droop-control.md) | 8 | 5 |
| 8 | [Solar Photovoltaic and Electrochemical Storage Systems](modules/08-solar-pv-and-battery-storage.md) | 8 | 5 |
| 9 | [Microgrid Dispatch, N-1 Autonomy, and Load-Shedding Ledgers](modules/09-microgrid-dispatch-and-autonomy.md) | 8 | 5 |
| 10 | [Symmetrical Faults, Sequence Networks, and Overcurrent Coordination](modules/10-faults-and-protection-coordination.md) | 7 | 5 |
| 11 | [Power Quality, Harmonics, Grounding, and Fault-Loop Protection](modules/11-power-quality-harmonics-grounding.md) | 7 | 5 |
| 12 | [Virtual Lab: Three-Phase Feeder, Inverter Efficiency, and Outage-Reserve Reconciliation](labs/power-microgrid-dispatch-lab.md) | 6 | 4 |
| 13 | [Facility Thermal-Energy Recovery, CHP Cogeneration, and HVAC Coupling](modules/12-facility-chp-thermal-coupling.md); [Microgrid & Facility Energy-Budget Reconciliation Project Guide (Optional, Ungraded)](assignments/microgrid-energy-budget-project-guide.md) | 13 | 9 |
| 14 | [Coupled Microgrid Sizing and Energy-Loss Trade-Off Synthesis](modules/13-coupled-microgrid-sizing-tradeoffs.md); [Case Analysis: Fault-Margin, Power-Quality, and Energy-Adequacy Identifiability](modules/14-fault-margin-energy-adequacy-case.md); [Unbalanced Three-Phase Systems and Sequence-Network Load Flow with Neutral Shift](modules/15-unbalanced-three-phase-sequence-load-flow.md); [Grid-Forming vs Grid-Following Inverters, LCL Resonance Damping, and Fault-Ride-Through Screening](modules/16-grid-forming-inverters-lcl-fault-ride-through.md) | 36 | 16 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 18 modules/lessons (including 12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and engineering confounders; modules 17–18 added for unbalanced sequence-network load flow with neutral shift and grid-forming/grid-following inverter control, LCL damping, and fault-ride-through screening), 136 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, single-choice, and structured; 24 seeded authored-variants-v1 items and 6 structured analytic-rubric items), 84 retrieval cards, 1 synthetic microgrid dispatch CSV lab (`labs/power-microgrid-dispatch-lab.md`), 1 optional energy-budget project guide (`assignments/microgrid-energy-budget-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit, grid-code compliance, or interconnection approval claim.

## Scope exclusions and limitations

All feeders, transformers, converters, fault impedances, PV/storage traces, and CHP ratings are original synthetic models. Electrical licensing or PE stamps, utility interconnection approval, NEC/IEEE/UL compliance certification, energized switching or commissioning SOPs, commercial utility tariff or power-market trading advice, and clinical/regulatory/dosing claims are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.061, 6.334, 2.60J, 6.002) and technical references (OpenStax University Physics Vol. 2, PVEducation PVCDROM, NIST Technical Note 1297) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or data.
