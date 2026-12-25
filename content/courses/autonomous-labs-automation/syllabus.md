# Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation

**Maturity: partial. Version: 0.3.0.**

Quantitative engineering foundations for self-driving benchtop laboratories connecting gantry kinematics, air-displacement and viscous fluid physics, gravimetric and optical metrology, deadlock-free finite-state coordination, queueing throughput theory, Gaussian-process Bayesian optimization, inline statistical anomaly detection, model-level fail-closed interlocks, data provenance, and open-source hardware cost modeling across synthetic systems.

## Prerequisites

Robotics and Mechatronics, Instrumentation and Sensors, Programming and Numerical Methods, Probability, Biostatistics & Experimental Design, and Laboratory Measurement and Solution Preparation are required prerequisites. These planned dependencies establish no university equivalency, academic credit, or physical safety certification.

## Authored outcomes

- Model planar/Cartesian deck affine transforms, tip-to-well positioning error budgets, air-displacement Boyle compressibility, hydrostatic head deficits, Hagen-Poiseuille viscous pressure drops, and capillary/blowout retention errors.
- Reconcile load-cell buoyancy-corrected gravimetric mass, settling dynamics, Beer-Lambert plate-reader pathlength calibration, pipette pressure-waveform signatures, and EWMA/CUSUM statistical control boundaries.
- Formulate deadlock-free Petri-net resource locks, finite-state machine transitions, Little's Law and Gantt makespan bottlenecks, and model-level watchdog latency margins without claiming physical safety certification.
- Compute Gaussian-process posterior mean and variance updates, UCB and Expected Improvement acquisitions, sequential stopping/diversity trade-offs, barcode-plate schema checks, and missing-channel preservation.
- Reconcile coupled synthetic air-displacement compressibility, viscous pressure drops, gravimetric buoyancy mass, optical absorbance, and Little's Law throughput across multi-channel traces while preserving blank unknowns.
- Evaluate coupled throughput-accuracy-safety frontiers, stepper/lead-screw open-hardware calibration cost models, and model-identifiability / provenance failures across synthetic assay candidates.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Workcell Kinematics, Deck Calibration, Affine Fiducials & Tip-to-Well Error Budgets](modules/01-workcell-kinematics-deck-calibration.md) | 7 | 5 |
| 2 | [Liquid-Handling Physics I: Air-Displacement Compressibility, Hydrostatic Head & Evaporation Drift](modules/02-liquid-handling-physics-air-displacement.md) | 8 | 5 |
| 3 | [Liquid-Handling Physics II: Viscous Hagen-Poiseuille Flow, Capillary Retention & Blowout Residual Error](modules/03-liquid-handling-physics-viscous-capillary.md) | 7 | 5 |
| 4 | [Inline Gravimetric & Optical Metrology: Load-Cell Buoyancy, Settling & Beer-Lambert Plate Readers](modules/04-gravimetric-optical-inline-metrology.md) | 8 | 5 |
| 5 | [Deterministic Workcell Finite-State Machines, Resource Locks & Deadlock-Free Petri Nets](modules/05-deterministic-fsm-petri-net-locks.md) | 7 | 5 |
| 6 | [High-Throughput Scheduling & Throughput Theory: Little's Law, Gantt Makespan & Bottlenecks](modules/06-high-throughput-scheduling-littles-law.md) | 9 | 5 |
| 7 | [Closed-Loop Experimental Design I: Gaussian-Process Surrogates & Acquisition Functions (UCB / EI)](modules/07-closed-loop-gp-bayesian-optimization.md) | 7 | 5 |
| 8 | [Closed-Loop Experimental Design II: Stopping Rules, Batch Diversity & Model-Mismatch Safeguards](modules/08-sequential-stopping-batch-diversity.md) | 7 | 5 |
| 9 | [Inline Anomaly Detection: Pipette Pressure Waveforms, EWMA/CUSUM Control & Optical Outlier Gating](modules/09-inline-anomaly-ewma-cusum.md) | 7 | 5 |
| 10 | [Fail-Closed Safety Interlocks & Watchdog State Invariants](modules/10-fail-closed-interlocks-watchdogs.md) | 7 | 5 |
| 11 | [Automated Data Provenance, Schema Validation, Barcode Binding & Missing-Channel Preservation](modules/11-data-provenance-schema-plate-binding.md) | 7 | 5 |
| 12 | [Virtual Lab: Synthetic Air-Displacement Compressibility, Gravimetric Calibration & Schedule Makespan Reconciliation](labs/autonomous-liquid-handling-lab.md); [Coupled Throughput-Accuracy-Safety Multi-Objective Trade-Offs in Self-Driving Labs](modules/12-coupled-throughput-accuracy-safety-tradeoffs.md) | 13 | 9 |
| 13 | [Open-Source Hardware BOM & Calibration Cost-Reduction Modeling](modules/13-open-source-hardware-bom-modeling.md); [Closed-Loop Liquid-Handling & Assay Workcell Audit Project Guide (Optional, Ungraded)](assignments/closed-loop-assay-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Error Propagation Across an Autonomous Workcell](modules/14-cumulative-workcell-synthesis.md); [Case Analysis: Closed-Loop Failure, Provenance Audit & Model Identifiability](modules/15-closed-loop-failure-provenance-case.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and hardware-confounder diagnostics), 118 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, single-choice, and structured; 17 seeded variants), 80 retrieval cards, 1 synthetic liquid-handling CSV lab (`labs/autonomous-liquid-handling-lab.md`), 1 optional closed-loop workcell audit project guide (`assignments/closed-loop-assay-project-guide.md`) with rehearsal and candidate CSVs, and 6 zero-point self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All workcell configurations, fluid parameters, pressure waveforms, gravimetric readings, and throughput schedules are original synthetic models. Physical robot safety certification, regulatory compliance (FDA, GLP, GMP, 21 CFR Part 11), clinical diagnostic validation, human dosing protocols, live vendor hardware procurement, and commercialization are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.12, 2.017J, 16.410, 16.842, 20.109, 5.310, 2.25, 15.053, 6.867) and technical references (NIST TN 1297, NIST/SEMATECH Engineering Statistics Handbook, OpenStax University Physics Vol. 1, scikit-learn Gaussian Processes documentation) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or data.
