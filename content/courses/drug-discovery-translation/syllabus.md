# Drug Discovery and Translational Science

**Maturity: partial. Version: 0.4.0.**

Quantitative preclinical drug discovery and translational assay modeling linking functional CRISPR/RNAi target perturbation and Benjamini–Hochberg FDR control, high-throughput screening $Z'$-factor and SSMD quality metrics, PAINS and colloidal-aggregation triage, surface plasmon resonance (SPR) binding kinetics and mass-transport bounds, isothermal titration calorimetry (ITC) thermodynamics, Cheng–Prusoff and Morrison tight-binding potency corrections, lipophilic ligand efficiency ($\text{LLE}$) and multi-parameter optimization (MPO), in-vitro Caco-2 permeability and mass-balance closure, hepatocyte unbound intrinsic clearance ($CL_{\text{int,u}}$), target-occupancy kinetics, biomarker analytical validation and surrogate-mediation pitfalls, experimental-unit design vs. pseudoreplication, Winner's curse shrinkage, and QSP model identifiability across synthetic non-clinical models.

## Prerequisites

Medicinal Chemistry, Pharmacology, Probability and Statistics, and Engineering Design and Experimental Methods are required planned prerequisites (`course_ids: ["medicinal-chemistry", "pharmacology", "statistics", "engineering-design-experimental-methods"]`), with Biotherapeutic Manufacturing recommended (`recommended_course_ids: ["biotherapeutic-manufacturing"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Evaluate functional target perturbation screens using $\log_2$ fold change, strictly standardized mean difference ($\text{SSMD}$), Benjamini–Hochberg false discovery rate (FDR) step-up control, and Bayesian positive predictive value ($\text{PPV}$).
- Quantify primary high-throughput screening quality ($Z'$-factor, $Z$-factor, $\text{SSMD}$, plate $B$-score) and isolate colloidal aggregation or redox PAINS artifacts via Hill-slope, detergent-shift, and counter-screen ratios.
- Model biophysical and biochemical target engagement using 1:1 SPR association/dissociation kinetics, Damköhler mass-transport ratios, ITC thermodynamic partitioning, Cheng–Prusoff substrate corrections, Morrison tight-binding mass balances, and MPO efficiency indices ($\text{LE}$, $\text{LLE}$).
- Compute in-vitro Caco-2 apparent permeability ($P_{\text{app}}$), efflux ratios ($ER$), Transwell mass-balance recovery, unbound hepatocyte intrinsic clearance ($CL_{\text{int,u}}$), isolated perfusion extraction ratios ($E_H$), and free-drug kinetic target occupancy.
- Reconcile synthetic HTS, SPR kinetic, and hepatocyte clearance traces while preserving blank unrecorded channels and non-independent correlated chemical-series records, and audit biomarker precision, surrogate mediation, pseudoreplication $\text{ICC}$, and Winner's curse bias.
- Synthesize coupled potency, efficiency, permeability, efflux, and metabolic-stability constraints across synthetic preclinical candidates and separate mathematical QSP identifiability from clinical trial, regulatory, or dosing claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Target Perturbation, Functional Genetic Screens, and Multiple-Testing Control](modules/01-target-perturbation-crispr-fdr.md) | 7 | 5 |
| 2 | [High-Throughput Screening (HTS) Assay Quality: Z'-Factor, SSMD, and Plate Normalization](modules/02-hts-assay-quality-zprime-ssmd.md) | 8 | 5 |
| 3 | [Hit Triage, PAINS, Colloidal Aggregation, and Orthogonal Counter-Screens](modules/03-hit-triage-pains-aggregation-counterscreens.md) | 7 | 5 |
| 4 | [Biophysical Target Engagement: SPR Kinetics, Residence Time, and Mass-Transport Limits](modules/04-spr-kinetics-residence-time-mass-transport.md) | 7 | 5 |
| 5 | [Isothermal Titration Calorimetry (ITC) and Enthalpy–Entropy Thermodynamics](modules/05-itc-thermodynamics-enthalpy-entropy.md) | 7 | 5 |
| 6 | [Potency, Cheng–Prusoff Relationships, and Tight-Binding Morrison Kinetics](modules/06-potency-cheng-prusoff-morrison-tight-binding.md) | 8 | 5 |
| 7 | [Multi-Parameter Optimization (MPO): Ligand Efficiency, Lipophilic Efficiency, and Desirability](modules/07-mpo-ligand-efficiency-lle-mmp.md) | 7 | 5 |
| 8 | [In-Vitro Permeability, Efflux Ratios, and Transwell Mass-Balance Closure](modules/08-in-vitro-permeability-efflux-mass-balance.md) | 8 | 5 |
| 9 | [In-Vitro Hepatocyte Intrinsic Clearance (CL_int) and Hepatic Extraction Models](modules/09-hepatocyte-clearance-clint-well-stirred.md) | 7 | 5 |
| 10 | [Mechanistic Target Occupancy, Non-Specific Binding, and Kinetic Decoupling](modules/10-target-occupancy-nonspecific-binding-coupling.md) | 7 | 5 |
| 11 | [Biomarker Analytical Validation and Surrogate-Correlation Pitfalls](modules/11-biomarker-analytical-validation-surrogates.md) | 7 | 5 |
| 12 | [Preclinical Experimental Units, Pseudoreplication, and Winner's Curse Attrition](modules/12-experimental-units-pseudoreplication-winners-curse.md); [Virtual Lab: Synthetic HTS, SPR Kinetics, and Hepatocyte CL_int Trace Reconciliation](labs/assay-trace-reconciliation-lab.md) | 15 | 9 |
| 13 | [Coupled Preclinical Potency, Permeability, Clearance, and Selectivity Trade-Offs](modules/13-coupled-preclinical-lead-tradeoffs.md); [Preclinical Discovery-Triage Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/discovery-triage-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Assay Conservation and QSP Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: QSP Model Identifiability, Assay Degeneracies, and Orthogonal Probes](modules/15-qsp-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons, 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV HTS/SPR/hepatocyte trace virtual lab (`labs/assay-trace-reconciliation-lab.md`), 1 optional preclinical discovery-triage audit project guide (`assignments/discovery-triage-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All assay signals, kinetic rates, binding isotherms, permeability fluxes, clearance values, and candidate parameters are original synthetic teaching models. Human clinical trial design or execution (Phase I–III), FDA/EMA regulatory approval pathways (IND, NDA, BLA), prescribing or medical advice, drug distribution or commercialization, and theoretical or practical human dosing calculations are strictly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators and public technical references (NIH/NCATS Assay Guidance Manual chapters on NCBI Bookshelf, MIT OCW 20.320 and 18.650, EMBL-EBI ChEMBL, and NIH PubChem) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
