# Mechanics of Materials

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative mechanics of materials connecting axial stress and strain, generalized Hooke's law, thermal and statically indeterminate bars, circular and thin-walled shaft torsion, shear-moment diagrams and Euler-Bernoulli flexure, Jourawski transverse shear and shear flow, composite and asymmetric bending, thin-walled pressure vessels and combined loading, Mohr's circle of stress and strain rosettes, beam deflection and Castigliano energy methods, Euler and eccentric secant column buckling, Tresca/von Mises/fatigue failure envelopes, and multi-constraint structural screening across synthetic models.

## Prerequisites

Engineering Statics is a required planned prerequisite (`course_ids: ["statics"]`), and Materials Science for Engineers is recommended (`recommended_course_ids: ["materials-science"]`). These planned dependencies establish no university admission, professional engineering licensing, or course-equivalency rules.

## Authored outcomes

- Formulate internal stress, engineering strain, generalized Hooke's law, thermal expansion, and statically indeterminate axial load-sharing in uniform, stepped, and composite bars.
- Compute torsional shear stress, angle of twist, indeterminate shaft torques, and steady shaft power transmission in solid, hollow, and thin-walled closed tubes.
- Derive and evaluate shear/moment distributions, Euler-Bernoulli flexure, Jourawski transverse shear stress, shear flow in built-up beams, and composite or asymmetric cross-section bending.
- Analyze combined axial-torsion-bending loading, thin-walled cylindrical and spherical pressure vessels, stress/strain transformations via Mohr's circle, and rectangular or delta strain-rosette principal strains.
- Solve Euler-Bernoulli beam deflections, Castigliano energy deflections, statically indeterminate beams, Euler/secant column buckling, and ductile/fatigue failure envelopes while reconciling synthetic strain-rosette and buckling traces.
- Synthesize multi-constraint shaft-vessel-column screening models across stiffness, yield, buckling, and thin-wall margins while separating simplified algebraic models from engineering code certification or clinical claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts (120 items total), and retrieval card counts (80 cards total).

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Axial Stress, Engineering Strain, Poisson's Ratio & Generalized Hooke's Law](modules/01-axial-stress-strain-elasticity-poisson.md) | 8 | 5 |
| 2 | [Axial Deformation, Stepped Bars, Thermal Strain & Statically Indeterminate Assemblies](modules/02-axial-deformation-thermal-indeterminate-bars.md) | 8 | 5 |
| 3 | [Torsion of Circular Shafts, Indeterminate Torque Sharing, Thin-Walled Tubes & Power Transmission](modules/03-torsion-circular-shafts-power-transmission.md) | 7 | 5 |
| 4 | [Shear-Moment Diagrams, Pure Bending Kinematics & Elastic Flexure Stress](modules/04-shear-moment-diagrams-pure-bending-flexure.md) | 8 | 5 |
| 5 | [Transverse Shear Stress (Jourawski Formula), Shear Flow in Built-Up Beams & Thin-Walled Shear Center](modules/05-transverse-shear-jourawski-shear-flow.md) | 7 | 5 |
| 6 | [Composite Beams, Asymmetric Bending, Eccentric Axial Loading & Stress Concentrations](modules/06-composite-beams-asymmetric-bending-eccentric-axial.md) | 7 | 5 |
| 7 | [Thin-Walled Pressure Vessels & Combined Axial, Torsional, Flexural and Pressure Loading](modules/07-combined-loading-thin-walled-pressure-vessels.md) | 7 | 5 |
| 8 | [Plane-Stress Transformation, Principal Stresses, Absolute Maximum Shear & Mohr's Circle](modules/08-plane-stress-transformation-mohrs-circle.md) | 8 | 5 |
| 9 | [Plane-Strain Transformation, Mohr's Circle of Strain & Strain Rosettes](modules/09-plane-strain-transformation-rosettes.md) | 7 | 5 |
| 10 | [Beam Deflection: Euler-Bernoulli Integration, Boundary Conditions, Superposition & Singularity Functions](modules/10-beam-deflection-integration-superposition-singularity.md) | 8 | 5 |
| 11 | [Elastic Strain Energy, Castigliano's Second Theorem & Statically Indeterminate Beams](modules/11-strain-energy-castigliano-indeterminate-beams.md) | 7 | 5 |
| 12 | [Column Buckling: Euler Critical Load, Effective Length, Slenderness Ratio & Eccentric Secant Formula](modules/12-column-buckling-euler-eccentric-secant.md); [Virtual Lab: Synthetic Strain-Rosette, Combined-Stress & Column-Buckling Trace Reconciliation](labs/mechanics-rosette-buckling-lab.md) | 13 | 9 |
| 13 | [Ductile Yield (Tresca & von Mises), Brittle Fracture & High-Cycle Fatigue Criteria](modules/13-ductile-yield-brittle-fracture-fatigue-criteria.md); [Multi-Constraint Structural Shaft-Vessel-Column Audit Project Guide (Optional, Ungraded)](assignments/shaft-beam-pressure-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Stiffness, Yield, Buckling & Fatigue Margins](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Structural Tests](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and experimental-confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering plane-stress Mohr's circle / 3D absolute shear and multiaxial yield / brittle Coulomb-Mohr / Goodman-Miner fatigue, alongside 2 symbolic and 2 interactive graph items, 18 seeded `authored-variants-v1` variants preserved across baseline numeric items, and 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV strain-rosette and buckling virtual lab (`labs/mechanics-rosette-buckling-lab.md`), 1 optional structural shaft-vessel-column audit project guide (`assignments/shaft-beam-pressure-project-guide.md`) with rehearsal and candidate CSVs, and 6 zero-point self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All cross sections, material properties, rosette strain traces, buckling curves, and structural screening candidates are original synthetic teaching models. Engineering code certification or PE stamping (ASME Boiler and Pressure Vessel Code, AISC steel specifications, ACI concrete design, aircraft structural airworthiness), medical/implant regulatory clearance (FDA/EMA clearance, clinical studies, or biological biocompatibility protocols), and commercial product release are explicitly excluded. Workload is unmeasured (`null`) and qualified human subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.001, 2.002, 3.11, 1.050) and public technical references (Engineering LibreTexts Roylance, OpenStax University Physics Vol. 1 Ch. 12.3) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
