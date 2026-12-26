# Tissue-Engineered Systems for Drug Discovery

**Maturity: partial. Version: 0.3.0.**

Quantitative Year 4 biomedical engineering connecting 2D vs. 3D media-to-cell dilution and receptor depletion, organ-on-a-chip allometric and residence-time scaling, 3D hydrogel Damkohler and Thiele oxygen diffusion limits, microfluidic Poiseuille wall shear stress and Peclet transport, TEER and Randles barrier impedance, apparent permeability $P_{\text{app}}$ and efflux polarity, PDMS hydrophobic sorption free-fraction corrections, well-stirred vs. parallel-tube hepatic clearance models, Hill concentration–response selectivity, HTS $Z'$-factor and SSMD assay quality control, multi-organ recirculating loop coupling, conceptual IVIVE scaling bounds, synthetic MPS trace reconciliation, and parameter identifiability case analysis. Original, unreviewed, and formative-only.

## Prerequisites

Biomaterials & Tissue Engineering, Foundations of Cell and Molecular Biology, Bioreactors & Tissue Culture Engineering, and Probability and Statistics are required planned prerequisites (`course_ids: ["biomaterials", "cell-biology", "bioreactors", "statistics"]`), with Human Physiology recommended (`recommended_course_ids: ["physiology"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Quantify microphysiological system (MPS) compartment residence times, allometric functional-mass scaling exponents, microfluidic Poiseuille wall shear stress, Peclet advection–diffusion ratios, and 3D hydrogel Thiele/Damkohler oxygen transport limits.
- Formulate endothelial/epithelial barrier apparent permeability ($P_{\text{app}}$), series insert–monolayer resistance, and transepithelial/transendothelial electrical resistance (TEER) models with explicit paracellular vs. transcellular leakage diagnostics.
- Compute free-fraction corrections for PDMS hydrophobic sorption, albumin protein binding ($f_u$), and well-stirred versus parallel-tube hepatic intrinsic clearance ($CL_{\text{int}}$) and extraction ratio ($E$) models.
- Evaluate high-throughput screening (HTS) assay quality ($Z'$-factor, S/B, S/N, SSMD), mechanistic concentration–response Hill parameters, and multi-organ MPS-to-human IVIVE conceptual scaling bounds.
- Reconcile multi-channel synthetic MPS experimental traces (`labs/mps-assay-traces.csv`) across microfluidic shear, TEER/permeability, PDMS sorption recovery, and assay $Z'$-factor while preserving unrecorded channels and correlated batch provenance.
- Audit multi-constraint MPS assay-qualification candidates, cumulative coupled models, and parameter non-identifiability under strict exclusions of clinical trials, human dosing, regulatory approval, and commercialization.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [2D Monolayer vs. 3D Tissue-Engineered Assay Architectures and Microphysiological Relevance](modules/01-2d-vs-3d-tissue-assay-architectures.md) | 7 | 5 |
| 2 | [Organ-on-a-Chip Allometric Scaling and Compartment Residence Time Matching](modules/02-allometric-residence-time-scaling.md) | 7 | 5 |
| 3 | [3D Hydrogel and Spheroid Transport: Damkohler Number, Thiele Modulus, and Oxygen Limits](modules/03-hydrogel-damkohler-thiele-diffusion.md) | 7 | 5 |
| 4 | [Microfluidic Channel Flow, Poiseuille Wall Shear Stress, and Peclet Transport](modules/04-microfluidic-shear-peclet-transport.md) | 9 | 5 |
| 5 | [TEER and Barrier Impedance: Series Resistance Modeling and Paracellular Integrity](modules/05-teer-barrier-impedance-modeling.md) | 7 | 5 |
| 6 | [Transwell and MPS Barrier Transport: Apparent Permeability, Mass Balance, and Efflux Polarity](modules/06-barrier-permeability-efflux-mass-balance.md) | 7 | 5 |
| 7 | [PDMS Hydrophobic Sorption, Free-Fraction Shifts, and Alternative Chip Polymers](modules/07-pdms-sorption-free-fraction-corrections.md) | 9 | 5 |
| 8 | [Hepatic Clearance Models: Well-Stirred vs. Parallel-Tube and Intrinsic Clearance Scaling](modules/08-hepatic-clearance-well-stirred-parallel-tube.md) | 7 | 5 |
| 9 | [Concentration-Response Curves, Hill Kinetics, and Functional Selectivity Windows](modules/09-concentration-response-hill-selectivity.md) | 7 | 5 |
| 10 | [High-Throughput Screening Assay Quality: Z'-Factor, Signal-to-Background, and SSMD](modules/10-hts-assay-quality-z-prime-qc.md) | 7 | 5 |
| 11 | [Multi-Organ MPS Coupling and Recirculating Compartment Mass Balances](modules/11-multi-organ-mps-recirculating-coupling.md) | 7 | 5 |
| 12 | [In Vitro-In Vivo Extrapolation (IVIVE) Scaling and Conceptual Extrapolation Limits](modules/12-ivive-scaling-extrapolation-limits.md); [Virtual Lab: Synthetic MPS Shear, Permeability, PDMS Sorption, and Z'-Factor Reconciliation](labs/mps-assay-trace-lab.md) | 13 | 9 |
| 13 | [Coupled Multi-Constraint MPS Design Trade-Offs: Oxygen, Shear, Sorption, and Throughput](modules/13-coupled-mps-design-tradeoffs.md); [MPS Assay-Qualification Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/mps-qualification-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Transport, Sorption, Clearance, and Assay Quality](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Parameter Identifiability and Artifact Diagnostics in Synthetic MPS Models](modules/15-mps-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime comparison tables, and model-breakdown/confounder diagnostics), 118 public practice items (numeric, AST-allowlisted symbolic, fixed-axis interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV MPS-trace virtual lab (`labs/mps-assay-trace-lab.md`), 1 optional MPS assay-qualification project guide (`assignments/mps-qualification-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (including an expanded quantitative identifiability and IVIVE log-variance diagnostic case). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All chip geometries, partition coefficients, clearance constants, TEER readings, and HTS plate statistics are original synthetic teaching models. Clinical translation protocols, clinical trial execution, theoretical or practical human/patient dosing calculations, regulatory approval pathways (FDA, EMA, IND, NDA), and drug distribution or commercialization are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.787J, 20.320, 20.430J, 20.441J) and public technical references (NIH NCATS Tissue Chip, NIH/NCATS Assay Guidance Manual, NIH NIBIB) are recorded in `source-map.json` and `fragments/tissue-engineered-drug-discovery.json` (integration into `content/sources/registry.json`) with zero imported prose, figures, problems, or datasets.
