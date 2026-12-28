# Heat and Mass Transfer

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative heat and mass transfer connecting steady 1D/radial conduction and thermal resistance networks, internal heat generation and extended-surface fins, transient lumped-capacitance and semi-infinite/Heisler conduction, 2D finite-difference numerical discretization and FTCS stability, external and internal forced convection boundary layers, buoyancy-driven natural convection and boiling/condensation phase change, LMTD and $\varepsilon$–NTU heat exchangers, thermal radiation view factors and gray diffuse radiosity enclosures, steady/unsteady Fickian diffusion, convective mass transfer and the Chilton–Colburn analogy, coupled evaporative cooling, and multi-constraint thermal–diffusive trade-offs across synthetic models.

## Prerequisites

Differential Equations, Engineering Thermodynamics, and Fluid Mechanics are required planned prerequisites (`course_ids: ["differential-equations", "thermodynamics", "fluid-mechanics"]`, `recommended_course_ids: []`). These planned relationships establish no university equivalency, engineering licensure, or academic credit.

## Authored outcomes

- Formulate steady 1D planar, cylindrical, and spherical conduction resistance networks, internal heat generation profiles, and extended-surface fin efficiencies and effectiveness bounds.
- Analyze transient lumped-capacitance cooling ($Bi < 0.1$), semi-infinite and eigenmode Heisler conduction, and 2D steady/explicit transient finite-difference schemes with mesh Fourier stability limits.
- Apply external flat-plate/bluff-body forced convection, internal laminar/turbulent tube correlations, natural convection ($Gr, Ra$), pool boiling CHF, and Nusselt laminar film condensation models.
- Size and rate heat exchangers with fouling resistances via LMTD and $\varepsilon$–NTU methods, and evaluate blackbody radiation, view factors, shields, and gray diffuse enclosure radiosities.
- Solve steady equimolar/Stefan Fickian diffusion, reaction–diffusion Thiele problems, unsteady $\operatorname{erf}$ diffusion, convective mass transfer ($Sh, Sc, Le$), and coupled evaporative cooling via the Chilton–Colburn analogy.
- Reconcile synthetic convection, exchanger, and mass-flux traces while preserving blank unrecorded channels and non-independent correlated sweeps, screen coupled thermal–diffusive candidates, and diagnose parameter identifiability limits.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Steady One-Dimensional Conduction and Thermal Resistance Networks](modules/01-steady-1d-conduction-resistance-networks.md) | 9 | 5 |
| 2 | [Internal Heat Generation and Extended-Surface Fin Analysis](modules/02-internal-generation-and-extended-surface-fins.md) | 7 | 5 |
| 3 | [Transient Conduction: Lumped Capacitance, Spatial Eigenmodes, and Semi-Infinite Media](modules/03-transient-conduction-lumped-heisler-semi-infinite.md) | 9 | 5 |
| 4 | [Two-Dimensional Conduction, Shape Factors, and Finite-Difference Methods](modules/04-two-dimensional-finite-difference-conduction.md) | 7 | 5 |
| 5 | [External Forced Convection and Boundary-Layer Scaling](modules/05-external-forced-convection-boundary-layers.md) | 7 | 5 |
| 6 | [Internal Forced Convection in Tubes and Noncircular Ducts](modules/06-internal-forced-convection-tubes-ducts.md) | 7 | 5 |
| 7 | [Natural Convection and Phase-Change Heat Transfer](modules/07-natural-convection-and-phase-change.md) | 7 | 5 |
| 8 | [Heat Exchangers: Overall Coefficient, LMTD, and Effectiveness–NTU Analysis](modules/08-heat-exchangers-lmtd-and-effectiveness-ntu.md) | 9 | 5 |
| 9 | [Thermal Radiation, View Factors, and Gray Diffuse Enclosure Networks](modules/09-thermal-radiation-and-surface-enclosures.md) | 7 | 5 |
| 10 | [Steady and Unsteady Fickian Mass Diffusion](modules/10-steady-and-unsteady-fickian-mass-diffusion.md) | 7 | 5 |
| 11 | [Convective Mass Transfer and the Heat–Mass Analogy](modules/11-convective-mass-transfer-and-heat-mass-analogy.md) | 7 | 5 |
| 12 | [Coupled Evaporative Heat and Mass Transfer](modules/12-coupled-evaporative-heat-mass-transfer.md); [Virtual Lab: Convective Heat Transfer, Counterflow Exchanger & Chilton–Colburn Trace Reconciliation](labs/convection-exchanger-diffusion-lab.md) | 13 | 9 |
| 13 | [Coupled Thermal–Diffusive Multi-Constraint System Trade-Offs](modules/13-coupled-thermal-diffusive-tradeoffs.md); [Coupled Thermal–Diffusive Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/thermal-mass-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Multi-Mode Transport Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination and Parameter Identifiability in Heat and Mass Transfer](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (modules 01–12 deepened to MIT 2.51 / 10.302 / Lienhard / Incropera–DeWitt / Bird–Stewart–Lightfoot first-principles KaTeX derivation rigor with quantitative scaling tables and model-breakdown confounders), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice items, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering Biot / lumped-capacitance vs. Heisler conduction transients and NTU–effectiveness / fouling thermal-resistance budgets, alongside 2 bounded rational-expression symbolic items, 2 interactive SVG graph items, and 34 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV convection/exchanger/mass-transfer virtual lab (`labs/convection-exchanger-diffusion-lab.md`), 1 optional thermal–diffusive audit project guide (`assignments/thermal-mass-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded formative-only practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All geometries, conductivities, convection coefficients, emissivities, diffusivities, and trace records are original synthetic teaching models. Clinical thermal-ablation or hyperthermia dosing, medical-device FDA/EMA regulatory approval, pharmaceutical formulation or commercialization, industrial ASME pressure-vessel or boiler safety certification, and operational plant commissioning recipes are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.51, MIT OCW 10.302) and open technical references (Lienhard *A Heat Transfer Textbook*, OpenStax University Physics Vol. 2 Ch. 1, NIST WebBook Thermophysical Properties) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
