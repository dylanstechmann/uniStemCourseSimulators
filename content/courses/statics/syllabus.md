# Engineering Statics

**Maturity: partial. Version: 0.3.0.**

First-principles quantitative engineering statics connecting 2D and 3D force vector algebra and projection sensitivity, concurrent particle equilibrium with cables, shallow-sag geometric nonlinearity, and linear springs, moments about points and skew axes via Varignon's theorem and scalar triple products, force-couple and Poinsot wrench reductions, distributed load integrals, 2D and 3D rigid-body constraint Jacobians and support reactions, planar and space trusses (Maxwell–Calladine index theorem and Ritter sections), multi-force frames and virtual-work machine advantage, internal shear-force and bending-moment differential relations, Coulomb dry friction/slipping-tipping/self-locking screws and wedges/Euler–Eytelwein capstan belts, centroids, submerged planar/curved hydrostatics, Pappus–Guldinus theorems, area moments of inertia, virtual work stability, and coupled synthetic rigging screening.

## Prerequisites

Classical Mechanics and Calculus I are required planned prerequisites (`course_ids: ["physics-mechanics", "calculus-1"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Resolve 2D and 3D force vectors, direction cosines, concurrent particle equilibrium systems, and linear spring-cable balances from free-body diagrams.
- Compute vector moments about points and arbitrary axes, apply Varignon's theorem, reduce force-couple systems and wrenches, and locate distributed-load resultants.
- Formulate and solve 2D and 3D rigid-body equilibrium equations, classify support constraints and determinacy, and evaluate planar trusses, space trusses, and multi-force frames and machines.
- Construct internal shear-force and bending-moment diagrams via differential load relations, evaluate Coulomb friction slipping/tipping/wedge/belt limits, and compute centroids, moments of inertia, and virtual-work stability.
- Reconcile synthetic truss-force, beam-reaction, and capstan-friction traces while preserving blank unrecorded channels and non-independent correlated sweep provenance.
- Synthesize coupled reaction, truss-axial, bending-moment, friction-slip, and overturning-stability constraints across synthetic rigging models while separating algebraic equilibrium from PE certification or construction approval.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [2D & 3D Force Vectors, Unit Direction Cosines & Resultant Systems](modules/01-vector-forces-direction-cosines-resultants.md) | 7 | 5 |
| 2 | [Particle Equilibrium in 2D & 3D, Cables, Linear Springs & Free-Body Diagrams](modules/02-particle-equilibrium-cables-springs-fbds.md) | 7 | 5 |
| 3 | [Moments About a Point, Vector Cross Products, Varignon's Theorem & Axis Projections](modules/03-moments-cross-products-varignon-axis.md) | 7 | 5 |
| 4 | [Force-Couple Systems, Wrench Reduction & Equivalent Distributed Loads](modules/04-force-couples-wrenches-distributed-loads.md) | 7 | 5 |
| 5 | [2D Rigid-Body Equilibrium, Ideal Support Reactions & Static Determinacy](modules/05-2d-rigid-body-equilibrium-supports-determinacy.md) | 9 | 5 |
| 6 | [3D Rigid-Body Equilibrium, Bearing Reactions & Proper Constraint Checks](modules/06-3d-rigid-body-equilibrium-bearings-constraints.md) | 7 | 5 |
| 7 | [Planar Trusses: Method of Joints, Zero-Force Members & Method of Sections](modules/07-planar-trusses-joints-sections.md) | 7 | 5 |
| 8 | [3D Space Trusses, Compound Trusses & Spatial Determinacy Limits](modules/08-space-trusses-compound-determinacy.md) | 7 | 5 |
| 9 | [Frames & Machines: Multi-Force Members, Internal Pin Reactions & Mechanical Advantage](modules/09-frames-machines-multiforce-members.md) | 7 | 5 |
| 10 | [Internal Forces, Shear-Force & Bending-Moment Diagrams & Differential Load Relations](modules/10-internal-forces-shear-bending-diagrams.md) | 8 | 5 |
| 11 | [Coulomb Dry Friction, Tipping vs. Slipping, Self-Locking Wedges & Capstan Belt Friction](modules/11-coulomb-friction-tipping-wedges-belts.md) | 8 | 5 |
| 12 | [Centroids, Composite Areas, Hydrostatic Pressure Prisms & Pappus-Guldinus Theorems](modules/12-centroids-composite-areas-hydrostatics-pappus.md); [Virtual Lab: Synthetic Truss Force, Beam Reaction & Capstan-Friction Trace Reconciliation](labs/statics-equilibrium-friction-lab.md) | 13 | 9 |
| 13 | [Area Moments of Inertia, Parallel-Axis Theorem & Virtual Work Stability](modules/13-area-moments-inertia-parallel-axis-virtual-work.md); [Coupled Gantry-Truss & Friction-Brake Rig Screening Project Guide (Optional, Ungraded)](assignments/truss-frame-rig-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Rigid-Body Reactions, Internal Moments & Stability](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Support-Reaction Indeterminacy, Friction Bounds & Model Identifiability](modules/15-indeterminacy-friction-identifiability-case.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version `0.3.0`): 17 modules/lessons (with Wave 6K first-principles KaTeX derivations, scaling tables, and physical confounders across core modules 01–12), 118 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, including 2 symbolic and 2 interactive graph items added in 0.3.0, plus 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV truss/beam/capstan virtual lab (`labs/statics-equilibrium-friction-lab.md`), 1 optional gantry-truss & friction-brake rig screening project guide (`assignments/truss-frame-rig-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (including deepened identifiability, improper-constraint, slip-tip, and wedge/capstan friction-sensitivity checks in `statics:case`). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All trusses, beams, frames, capstan friction traces, and gantry rigging candidates are original synthetic rigid-body teaching models. Equilibrium equations and synthetic screening thresholds provide no Professional Engineer (PE) structural certification, municipal building-code compliance (IBC/ASCE/AISC/ACI), construction approval, commercial crane/rigging fabrication release, or clinical biomechanical guidance. Deformable-body stress analysis, elastic beam deflections, buckling, and statically indeterminate compatibility are deferred to `mechanics-of-materials`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 1.050 and 2.001, Engineering LibreTexts Baker & Haynes and Moore et al.) and public physics references (OpenStax University Physics Vol. 1 Sections 6.2, 10.5, and Ch. 12) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
