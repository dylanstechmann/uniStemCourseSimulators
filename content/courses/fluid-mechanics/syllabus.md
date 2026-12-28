# Fluid Mechanics

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative fluid mechanics spanning fluid continuum properties, Newtonian/non-Newtonian rheology, surface tension, hydrostatics and metacentric stability, Eulerian kinematics and stream functions, Reynolds Transport Theorem integral mass/momentum/angular-momentum balances, Bernoulli and EGL/HGL diagnostics, exact Navier–Stokes laminar solutions, Buckingham Pi similitude, Moody/Colebrook pipe networks, external boundary layers, drag and circulation lift, open-channel specific energy and hydraulic jumps, and 1D isentropic/normal-shock compressible gas dynamics across synthetic models.

## Prerequisites

Classical Mechanics (`physics-mechanics`) and Calculus II (`calculus-2`) are required planned prerequisites; Engineering Thermodynamics (`thermodynamics`) is recommended (`course_ids: ["physics-mechanics", "calculus-2"]`, `recommended_course_ids: ["thermodynamics"]`). These project-planned relationships establish no university admission, transfer credit, or course-equivalency rules.

## Authored outcomes

- Quantify fluid continuum properties, Newtonian/non-Newtonian rheology, hydrostatic pressure distributions, submerged-surface forces, and buoyant metacentric stability.
- Formulate Eulerian/Lagrangian fluid kinematics, streamlines, vorticity, stream functions, and integral Reynolds Transport Theorem (RTT) balances for mass, linear momentum, and angular momentum.
- Apply Bernoulli energy bounds, Energy Grade Line (EGL) / Hydraulic Grade Line (HGL) diagnostics, differential Navier–Stokes equations, and exact unidirectional laminar solutions (Couette, Poiseuille, annulus).
- Perform Buckingham Pi dimensional analysis, model similitude scaling, Moody/Colebrook viscous pipe-network friction and minor-loss calculations, and pump-system operating-point matching.
- Analyze external boundary layers (Blasius, momentum integral, transition), drag/lift aerodynamics, open-channel specific energy & hydraulic jumps, and 1D isentropic/normal-shock compressible gas dynamics.
- Reconcile synthetic multi-station pipe-flow, open-channel, and wind-tunnel traces while isolating coupled hydraulic-system feasibility limits and parameter identifiability boundaries.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts (120 items total), and retrieval card counts (80 cards total).

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Fluid Continuum Properties, Viscosity, Rheology & Surface Tension](modules/01-fluid-properties-viscosity-capillarity.md) | 7 | 5 |
| 2 | [Hydrostatics, Manometry, Submerged-Surface Forces & Metacentric Stability](modules/02-hydrostatics-buoyancy-stability.md) | 7 | 5 |
| 3 | [Fluid Kinematics, Streamlines, Vorticity, Circulation & Stream Functions](modules/03-fluid-kinematics-vorticity-stream-functions.md) | 7 | 5 |
| 4 | [Reynolds Transport Theorem & Integral Mass and Linear Momentum Balances](modules/04-rtt-integral-mass-momentum.md) | 7 | 5 |
| 5 | [Integral Angular Momentum, Turbomachinery Euler Equation & Bernoulli/EGL/HGL](modules/05-angular-momentum-bernoulli-egl-hgl.md) | 8 | 5 |
| 6 | [Differential Continuity, Navier-Stokes Equations & Exact Unidirectional Solutions](modules/06-navier-stokes-exact-laminar-solutions.md) | 8 | 5 |
| 7 | [Dimensional Analysis, Buckingham Pi Theorem & Dynamic Similitude](modules/07-dimensional-analysis-buckingham-pi-similitude.md) | 7 | 5 |
| 8 | [Internal Pipe Flow: Moody Chart, Colebrook-White Friction, Minor Losses & Pipe Networks](modules/08-internal-pipe-flow-moody-minor-losses.md) | 9 | 5 |
| 9 | [External Boundary Layers: Blasius Laminar Solution, Von Karman Momentum Integral & Separation](modules/09-external-boundary-layers-separation.md) | 8 | 5 |
| 10 | [Flow Around Immersed Bodies: Pressure/Friction Drag, Terminal Velocity & Lift Circulation](modules/10-drag-lift-immersed-bodies.md) | 7 | 5 |
| 11 | [Open-Channel Flow: Specific Energy, Froude Criticality, Manning Uniform Flow & Hydraulic Jump](modules/11-open-channel-flow-hydraulic-jump.md) | 7 | 5 |
| 12 | [Compressible Flow: Acoustic Speed, Isentropic Area-Mach Relations & Normal Shocks](modules/12-compressible-isentropic-normal-shocks.md); [Virtual Lab: Synthetic Pipe-Friction, Open-Channel Jump & Normal-Shock Trace Reconciliation](labs/fluid-flow-diagnostics-lab.md) | 13 | 9 |
| 13 | [Coupled Pump-Piping-Cavitation & Multi-Constraint Hydraulic Trade-Offs](modules/13-coupled-pump-piping-cavitation-tradeoffs.md); [Coupled Pump-Loop Hydraulic Feasibility Audit Project Guide (Optional, Ungraded)](assignments/pump-loop-audit-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Multi-Regime Fluid Conservation Audit](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Fluid Systems](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and experimental-confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice items, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering boundary-layer Reynolds / drag-regime classification and Darcy–Weisbach pumping-head / NPSH cavitation margins, alongside 2 symbolic and 2 interactive graph items and 34 seeded `authored-variants-v1` variants preserved across baseline numeric items plus 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV fluid-diagnostics virtual lab (`labs/fluid-flow-diagnostics-lab.md`), 1 optional coupled pump-loop feasibility project guide (`assignments/pump-loop-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All fluid properties, channels, pipe loops, wind-tunnel models, pump curves, and shock traces are original synthetic teaching models. Professional-engineer (PE) structural/hydraulic stamping, ASME/API pipeline code certification, spillway/dam safety licensing, aircraft airworthiness qualification, clinical hemodynamic or arterial-flow diagnosis, human/patient dosing, regulatory approval (FDA/EMA), and commercial equipment distribution are explicitly excluded. Convective heat and mass transfer are deferred to `heat-mass-transfer`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.06, 1.060, 2.25, 2.016, 16.100) and public open-access references (OpenStax University Physics Vol. 1 Ch. 14, Engineering LibreTexts Fluid Mechanics, NIST Chemistry WebBook Fluid Properties) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
