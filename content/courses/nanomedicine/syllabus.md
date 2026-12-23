# Nanomedicine & Targeted Drug Delivery

**Maturity: partial. Version: 0.3.0.**

This original Year 4 package is an **explicitly partial, unreviewed, and formative-only** quantitative introduction to nanomedicine physics, colloidal stability, nanocarrier architecture, polymer-brush stealth, protein corona exchange, intravascular and interstitial transport, multivalent binding, endosomal escape kinetics, stimulus-responsive release, and synthetic non-clinical compartmental mass balance. Version `0.2.0` upgrades all 14 core module readings to full KaTeX mathematics with explicit `First-Principles Derivation` sections and quantitative scaling trade-off tables, adds 14 derivation-based numeric practice items (116 total) and 14 retrieval cards (68 total), and deepens the zero-point Lot `NM-FAIL-09` audit rubric. Version `0.3.0` adds 2 symbolic rational-expression items and 2 interactive SVG coordinate-graph items (120 total) while preserving strict non-clinical, non-regulatory, and non-GMP exclusions. All readings, synthetic datasets, worked calculations, formative questions, retrieval cards, and self-assessment cases were developed with substantial AI assistance. No third-party instructional text, figure, dataset, or problem is imported.

## Strict non-scope guardrails

This package is strictly educational and non-operational. The following areas are **explicitly excluded**:
- **Clinical trial design and human dosing:** no human dose selection, phase I–III trial protocols, patient stratification, or therapeutic efficacy predictions.
- **Regulatory approval pathways:** no FDA, EMA, ICH, or other regulatory submission strategies, CMC dossier templates, or equivalence claims.
- **GMP manufacturing release, distribution, and commercialization:** no sterile fill-finish procedures, batch-release specifications, cold-chain logistics, or commercialization plans.
- **Wet-lab operating procedures:** synthetic metrology and candidate tables do not supply instrument calibration instructions, synthesis recipes, or biological handling protocols.

## Prerequisites

- **Required:** Biochemistry (`biochemistry`), Organic Chemistry I (`organic-chemistry`), and Thermodynamics & Transport (`transport`).
- **Recommended:** Biomaterials (`biomaterials`), Biophysics (`biophysics`), Human Physiology (`physiology`), and Biostatistics (`statistics`).

These dependency links are project-planned curriculum paths and establish no university credit, transfer eligibility, or credential equivalency.

## Course outcomes

1. Apply nanoscale surface thermodynamics, curvature scaling, and DLVO electrostatics to evaluate colloidal stability and carrier architecture stoichiometry.
2. Analyze polymer-brush steric regimes and competitive Vroman protein-corona kinetics governing surface masking in synthetic biological media.
3. Quantify intravascular margination, Péclet transport, interstitial Renkin–Pappenheimer hindrance, and multivalent receptor-avidity trade-offs across length scales.
4. Evaluate endosomal escape bottlenecks, stimulus-responsive release kinetics, and non-clinical two-compartment mass-balance models without extrapolating to human dosing.
5. Reconcile synthetic metrology records (DLS intensity vs number weighting, PDI, zeta potential, and encapsulation mass balance) while preserving missing or unvalidated fields.
6. Execute a constraints-first synthetic nanocarrier design screening and cumulative failure/evidence audit under strict non-clinical, non-regulatory, and non-operational boundaries.

## Proposed 14-week schedule

This 14-week calendar is an unmeasured instructional plan, not a verified workload or accredited semester. Core modules include 7–8 public formative items and 4 retrieval cards (paired with 6 items and 4 cards each in the virtual lab, project rehearsal, and integrative dossier, totaling 120 items and 68 cards) mapped to course outcomes.

| Week | Module / Activity | Reading & Resources | Items | Cards |
| --- | --- | --- | ---: | ---: |
| 1 | Module 1: Nanoscale Scaling Laws | [Surface-to-volume, Kelvin solubility & Laplace pressure](modules/01-nanoscale-scaling-kelvin-laplace.md) | 8 | 4 |
| 2 | Module 2: Colloidal Stability & Surface Charge | [DLVO potential, Debye screening & zeta potential](modules/02-colloidal-stability-dlvo-zeta.md) | 8 | 4 |
| 3 | Module 3: Nanocarrier Architectures | [Liposomes, micelles, LNPs, encapsulation & D/L ratio](modules/03-nanocarrier-architectures-encapsulation.md) | 7 | 4 |
| 4 | Module 4: Polymer-Brush Stealth & PEGylation | [Flory radius & mushroom-to-brush transitions](modules/04-polymer-brush-pegylation-flory.md) | 7 | 4 |
| 5 | Module 5: Protein Corona & Vroman Exchange | [Competitive Langmuir/kinetic adsorption & masking](modules/05-protein-corona-vroman-kinetics.md) | 8 | 4 |
| 6 | Module 6: Intravascular Transport & Margination | [Stokes drag, Péclet number, margination & MPS clearance](modules/06-intravascular-transport-margination-mps.md) | 7 | 4 |
| 7 | Module 7: Tissue Penetration & ECM Hindrance | [Renkin–Pappenheimer hindrance, Darcy flow & EPR heterogeneity](modules/07-tissue-penetration-renkin-darcy-epr.md) | 7 | 4 |
| 8 | Module 8: Receptor Binding & Multivalent Avidity | [Multivalent cooperativity vs off-target density trade-offs](modules/08-receptor-binding-multivalent-avidity.md) | 7 | 4 |
| 9 | Module 9: Endosomal Uptake & Escape Bottlenecks | [pH-triggered release & endosomal escape kinetic yield](modules/09-endosomal-uptake-escape-bottleneck.md) | 7 | 4 |
| 10 | Module 10: Stimulus-Responsive Release Kinetics | [Diffusion, matrix erosion, pH/redox triggers & burst audit](modules/10-stimulus-responsive-release-kinetics.md) | 7 | 4 |
| 11 | Module 11: Preclinical Compartmental Kinetics | [Synthetic two-compartment AUC, clearance & targeting ratio](modules/11-compartmental-delivery-mass-balance.md) | 8 | 4 |
| 12 | Module 12 & Virtual Lab 1 | [Colloidal metrology foundations](modules/12-characterization-metrology-and-pdi-statistics.md); [Virtual lab 1: DLS, zeta & mass-balance metrology](labs/nanomedicine-metrology-lab.md) and [CSV](labs/nanoparticle-metrology.csv) | 13 | 8 |
| 13 | Module 13 & Optional Carrier Project | [Multi-constraint carrier trade-offs](modules/13-multiconstraint-carrier-tradeoffs.md); [Optional carrier design project guide](assignments/nanocarrier-design-project-guide.md) and [CSV](assignments/nanocarrier-candidates.csv) | 13 | 8 |
| 14 | Module 14 & Integrative Dossier | [Cumulative failure & evidence audit](modules/14-cumulative-failure-and-evidence-audit.md); [Assignment 1: failure & evidence dossier](assignments/coursework-01-failure-and-evidence-dossier.md) | 13 | 8 |

## Assessment, case studio, and honest limits

All practice sets (120 items across `numeric`, `symbolic`, `graph`, `single_choice`, `multiple_select`, `data_interpretation`, `file_upload`, and `structured` formats, paired with 68 retrieval cards) are public, ungraded formative checks with unlimited retries. Week 12 provides a synthetic-data metrology lab with CSV upload verification and missing-record handling. Week 13 pairs an open rehearsal practice set on synthetic candidates (`NR-01`, `NR-02`) with a zero-point optional project (`type: "project"`, `mode: "self-assessment"`) and five private Case studio self-check milestones (`:project-m1-*` through `:project-m5-*`) on separate candidates (`NP-A`, `NP-B`, `NP-C`). Week 14 concludes with an integrative failure-audit dossier and one deepened zero-point integrative case (`nanomedicine:case`).

Workload has not been measured (`estimated_total_hours: null`, `estimated_hours_per_week: null`), and qualified domain review has not yet occurred (`review.status: "unreviewed"`).

## Sources and licensing

All course materials are original CC BY 4.0 works. Official public curriculum comparators are **link-only** (`imported_assets: []`): [MIT OCW 20.380J Biological Engineering Design](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/), [MIT OCW 3.052 Nanomechanics of Materials and Biomaterials](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/), [MIT OCW 3.051J Materials for Biomedical Applications](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/pages/syllabus/), [MIT OCW 20.441J Biomaterials-Tissue Interactions](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/), and [MIT OCW 2.674 Micro/Nano Engineering Laboratory](https://ocw.mit.edu/courses/2-674-micro-nano-engineering-laboratory-spring-2016/). See [scope-crosswalk.md](scope-crosswalk.md) and [source-map.json](source-map.json).
