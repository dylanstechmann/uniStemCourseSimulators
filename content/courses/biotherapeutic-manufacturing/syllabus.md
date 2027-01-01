# Biotherapeutic Manufacturing

**Maturity: partial. Version: 0.4.0.**

Quantitative bioprocess engineering linking recombinant expression kinetics ($q_p$, IVCD), fed-batch and perfusion cell-retention balances, gas–liquid $k_La$/OTR and Kolmogorov shear scaling, disc-stack $\Sigma$-factor centrifugation, depth filtration $V_{\max}$ sizing, UF/DF tangential-flow concentration polarization and diafiltration washout, Langmuir and Van Deemter chromatography, dynamic binding capacity breakthrough and Kozeny–Carman pressure drop, conceptual LRV clearance mass balances, CQA yield/ppm accounting, buffer and single-use resource scaling, QbD $C_{pk}$ capability boundaries, and coupled purification-train trade-offs across synthetic models.

## Prerequisites

Biochemistry I: Proteins, Enzymes & Metabolism, Foundations of Cell and Molecular Biology, and Bioreactors & Tissue Culture Engineering are required planned prerequisites (`course_ids: ["biochemistry", "cell-biology", "bioreactors"]`), with Probability and Statistics recommended (`recommended_course_ids: ["statistics"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Formulate upstream expression kinetics, fed-batch and perfusion cell-retention mass balances, and gas-liquid kLa/OTR/hydrodynamic shear scale-up equations.
- Size primary harvest clarification (disc-stack centrifugation Sigma-factor, depth filtration V_max cake models) and ultrafiltration/diafiltration (TFF concentration polarization and diavolume washout) unit operations.
- Model bioprocess chromatography thermodynamics and transport using Langmuir adsorption isotherms, Van Deemter plate efficiency, Thomas/LUB breakthrough, and dynamic binding capacity scaling.
- Quantify conceptual multi-step pathogen/impurity log reduction values (LRV), step-yield and CQA impurity mass accounting, buffer/single-use resource budgets, and multivariate QbD design spaces with C_pk capability metrics.
- Reconcile synthetic downstream purification-train traces across centrifugation, affinity capture, and TFF diafiltration while preserving blank unrecorded channels and non-independent correlated sweep provenance.
- Synthesize coupled upstream-downstream bottleneck trade-offs, mathematical model identifiability, and strict non-clinical/non-regulatory analytical boundaries across synthetic biomanufacturing concepts.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Expression Kinetics, Specific Productivity (q_p) & Integrated Viable Cell Density (IVCD)](modules/01-expression-kinetics-ivcd-qp.md) | 7 | 5 |
| 2 | [Fed-Batch Mass Balances, Dilution Accounting & Perfusion Cell-Retention Limits](modules/02-fed-batch-perfusion-balances.md) | 7 | 5 |
| 3 | [Gas-Liquid Mass Transfer (k_La), Oxygen Transfer Rate (OTR) & Hydrodynamic Shear Scaling](modules/03-kla-otr-shear-scaling.md) | 7 | 5 |
| 4 | [Primary Harvest I: Disc-Stack Centrifugation & Sigma-Factor Clarification Scaling](modules/04-centrifugation-sigma-scaling.md) | 7 | 5 |
| 5 | [Primary Harvest II: Depth Filtration, Cake Resistance & V_max Capacity Sizing](modules/05-depth-filtration-vmax-sizing.md) | 7 | 5 |
| 6 | [Ultrafiltration / Diafiltration (UF/DF) TFF & Concentration Polarization](modules/06-tff-ufdf-concentration-polarization.md) | 9 | 5 |
| 7 | [Chromatography Thermodynamics & Plate Theory: Langmuir Isotherms & Van Deemter Dispersion](modules/07-chromatography-langmuir-van-deemter.md) | 7 | 5 |
| 8 | [Column Breakthrough, Dynamic Binding Capacity (DBC) & Mass-Transfer Zone Scaling](modules/08-column-breakthrough-dbc-scaling.md) | 7 | 5 |
| 9 | [Conceptual Impurity & Pathogen Clearance Mass Balances & Log Reduction Values (LRV)](modules/09-clearance-lrv-mass-balances.md) | 7 | 5 |
| 10 | [CQA Mass Accounting, Step-Yield Coupling & Impurity Partitioning](modules/10-cqa-yield-impurity-accounting.md) | 9 | 5 |
| 11 | [Buffer Volume Budgets, Single-Use Bag Sizing & Plant-Scale Resource Scaling](modules/11-buffer-single-use-resource-scaling.md) | 7 | 5 |
| 12 | [QbD Design Space, Multivariate Interactions & Process Capability (C_pk)](modules/12-qbd-design-space-cpk.md); [Virtual Lab: Synthetic Downstream Purification-Train Trace Reconciliation](labs/downstream-train-lab.md) | 14 | 9 |
| 13 | [Coupled Upstream-Downstream Bottleneck Trade-Offs & Multi-Constraint Sizing](modules/13-coupled-upstream-downstream-tradeoffs.md); [Conceptual Bioprocess Purification-Train Audit Project Guide (Optional, Ungraded)](assignments/purification-train-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Bioprocess Mass, Buffer & Quality Conservation](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Identifiability, Scaling Ambiguity & Non-Operational Boundaries](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (modules 01–12 deepened to university first-principles bioprocess KaTeX derivation rigor with quantitative scaling tables and process-confounder analyses), 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV downstream purification-train virtual lab (`labs/downstream-train-lab.md`), 1 optional purification-train audit project guide (`assignments/purification-train-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded formative-only practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All titers, centrifuge capacities, resin capacities, LRV challenge models, and process capability numbers are original synthetic teaching models. Clinical translation, clinical trials, FDA/EMA CMC/BLA/IND/NDA regulatory approval pathways, commercial lot release or distribution, human/patient dosing calculations, and wet-lab inoculation recipes are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 10.442, 20.320, 10.37, 10.302) and public technical references (Chemistry LibreTexts, Engineering LibreTexts, NIST/SEMATECH e-Handbook) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
