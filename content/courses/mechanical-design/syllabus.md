# Mechanical Design

**Maturity: partial. Version: 0.3.0.**

First-principles quantitative mechanical design linking 3D load paths and principal stresses, static failure criteria (von Mises, Tresca, Coulomb–Mohr), LEFM and Paris crack growth, Marin/Goodman/Miner fatigue, DE-Goodman shafts and Rayleigh critical speeds, power screws and bolted joints, fillet welds, helical springs, rolling and hydrodynamic bearings, AGMA gear bending/contact stress, clutches and brakes, tolerance stack-ups, and coupled drivetrain trade-offs across synthetic models.

## Prerequisites

Engineering Statics and Mechanics of Materials are required planned prerequisites (`course_ids: ["statics", "mechanics-of-materials"]`), while Materials Science and Materials Engineering for Fabrication are recommended planned links (`recommended_course_ids: ["materials-science", "materials-engineering-fabrication"]`). These planned relationships establish no university equivalency, PE licensure, or academic credit.

## Authored outcomes

- Evaluate 2D/3D combined stress states, stress concentrations, static failure criteria (von Mises, Tresca, Coulomb-Mohr), and linear-elastic fracture mechanics with Paris crack growth.
- Formulate high-cycle fatigue endurance limits using Marin modifying factors, notch sensitivity, Goodman/Gerber mean-stress criteria, Langer yield checks, and Palmgren-Miner damage.
- Size power-transmission shafts under combined bending and torsion via DE-Goodman and Rayleigh critical-speed bounds, and design power screws, preloaded/eccentric bolted joints, welds, and helical springs.
- Compute rolling-element bearing $L_{10}$ reliability lives, Petroff/Sommerfeld journal bearing parameters, AGMA gear bending and pitting contact stresses, clutch/brake thermal margins, and 1D worst-case/RSS tolerance stacks.
- Reconcile synthetic fatigue, bolted-joint preload, and bearing-life trace records while preserving blank unrecorded channels and non-independent correlated sweep provenance.
- Synthesize coupled drivetrain multi-constraint trade-offs across gears, shafts, bearings, fasteners, and clutches, and distinguish mathematical model identifiability from PE licensure or safety certification.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Load Paths, Combined Stress States, Principal Stresses & Stress Concentration](modules/01-load-paths-combined-stress-principal-stresses.md) | 7 | 5 |
| 2 | [Static Failure Theories: Distortion Energy (von Mises), Maximum Shear (Tresca) & Brittle Coulomb-Mohr](modules/02-static-failure-theories-von-mises-tresca-coulomb-mohr.md) | 8 | 5 |
| 3 | [Linear Elastic Fracture Mechanics (LEFM) & Paris Law Crack Growth](modules/03-fracture-mechanics-lefm-paris-crack-growth.md) | 7 | 5 |
| 4 | [High-Cycle Fatigue I: S-N Basquin Curves, Marin Modifying Factors & Notch Sensitivity](modules/04-fatigue-marin-factors-notch-sensitivity.md) | 7 | 5 |
| 5 | [High-Cycle Fatigue II: Mean Stress Criteria (Goodman, Gerber, Soderberg) & Palmgren-Miner Damage](modules/05-mean-stress-goodman-miner-cumulative-damage.md) | 7 | 5 |
| 6 | [Power Transmission Shafts: DE-Goodman Sizing, Keyway Concentration & Rayleigh-Ritz Critical Speed](modules/06-shaft-design-de-goodman-critical-speed.md) | 7 | 5 |
| 7 | [Power Screws, Threaded Fasteners, Joint Stiffness & Preload Separation](modules/07-power-screws-bolted-joints-preload-stiffness.md) | 8 | 5 |
| 8 | [Eccentric Bolted Shear Groups & Welded Joint Throat Sizing](modules/08-eccentric-bolted-shear-and-welded-joints.md) | 7 | 5 |
| 9 | [Helical Compression & Extension Springs: Curvature Correction, Buckling & Fatigue](modules/09-helical-springs-wahl-buckling-fatigue.md) | 7 | 5 |
| 10 | [Rolling-Element Bearings (L10 Life, Equivalent Load) & Hydrodynamic Journal Bearings](modules/10-rolling-and-journal-bearings-l10-petroff.md) | 7 | 5 |
| 11 | [Spur & Helical Gears: Involute Kinematics, AGMA Bending Stress & Pitting Contact Stress](modules/11-agma-gear-bending-and-contact-stress.md) | 9 | 5 |
| 12 | [Clutches, Brakes & Precision Tolerance Stack-Ups (Worst-Case & RSS)](modules/12-clutches-brakes-and-tolerance-stack-ups.md); [Virtual Lab: Synthetic Fatigue S-N, Bolted Joint Stiffness & Bearing Life Reconciliation](labs/mechanical-reliability-lab.md) | 13 | 9 |
| 13 | [Coupled Multi-Constraint Drivetrain Sizing: Shaft, Gear, Bearing & Fastener Trade-Offs](modules/13-coupled-drivetrain-sizing-tradeoffs.md); [Coupled Drivetrain Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/drivetrain-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Mechanical Load-to-Life Conservation & Margin Audit](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Mechanical Assemblies](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and field/tribology confounder diagnostics), 118 public practice items worth 191 practice points (numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants preserved across baseline numeric items plus 12 derivation-level numeric items, 2 symbolic rational-expression checks, and 2 interactive SVG coordinate-graph checks added in version 0.3.0), 80 retrieval cards, 1 synthetic CSV reliability virtual lab (`labs/mechanical-reliability-lab.md`), 1 optional coupled drivetrain audit project guide (`assignments/drivetrain-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All shafts, fasteners, springs, gearsets, bearings, and failure traces are original synthetic teaching models. Professional Engineer (PE) stamping, statutory engineering licensure, ASME/ISO/AGMA/SAE code qualification, production or safety certification, operational CNC/welding/heat-treatment recipes, and clinical/medical implant dosing or FDA/EMA regulatory approval are explicitly excluded. Manufacturing readiness gates and SPC release workflows are deferred to `materials-engineering-fabrication`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.72, 2.008, 2.75, 2.002, 3.032, 3.37; Engineering LibreTexts Mechanical Engineering Bookshelf) and public technical references (NIST/SEMATECH Assessing Product Reliability) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
