# Molecular Biology

**Maturity: partial. Version: 0.4.0.**

Quantitative molecular biology connecting nucleic acid hybridization thermodynamics and supercoiling, chromatin nucleosome occupancy, DNA replication and repair kinetics, statistical-mechanical transcription control, pre-mRNA splicing and mRNA decay, non-coding RNA RISC turnover, ribosome kinetic proofreading, gene regulatory networks, stochastic expression bursting, non-clinical CRISPR-Cas targeting energetics, and quantitative assay reconciliation across synthetic models.

## Prerequisites

Foundations of Cell and Molecular Biology (`cell-biology`) and Biochemistry I: Proteins, Enzymes & Metabolism (`biochemistry`) are required prerequisites. These planned relationships establish no university equivalency or academic credit.

## Authored outcomes

- Quantify nucleic acid duplex hybridization stability ($T_m$), DNA superhelical topology ($\text{Lk} = \text{Tw} + \text{Wr}$), and nucleosome site-exposure thermodynamics across synthetic genomic models.
- Evaluate DNA replication fork timing, polymerase/ribosome kinetic proofreading error floors, spontaneous DNA lesion balances, and NHEJ-versus-HR double-strand break pathway partitioning.
- Derive and apply statistical-mechanical Boltzmann promoter occupancy, cooperative Hill enhancer switching, splice-site information content, mRNA turnover, and Michaelis–Menten RISC silencing balances.
- Analyze deterministic toggle-switch bistability, feed-forward pulse dynamics, two-state telegraph Fano bursting, and non-clinical CRISPR-Cas R-loop mismatch specificity ratios.
- Reconcile synthetic CRISPRi thermodynamic predictions against efficiency-corrected Pfaffl qPCR and RNA-seq TPM ratios while preserving unrecorded channels and batch correlations.
- Audit multi-scale central-dogma budgets and distinguish direct causal perturbation mechanisms from associative, compositional, or post-transcriptional confounding without clinical or operational claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Nucleic Acid Structure, Nearest-Neighbor Thermodynamics & DNA Supercoiling](modules/01-nucleic-acid-thermodynamics-supercoiling.md) | 7 | 5 |
| 2 | [Chromatin Organization, Nucleosome Occupancy Models & Accessibility Thermodynamics](modules/02-chromatin-nucleosome-accessibility.md) | 7 | 5 |
| 3 | [DNA Replication Kinetics, Processivity, Okazaki Timing & Telomere Scaling](modules/03-dna-replication-kinetics-telomeres.md) | 7 | 5 |
| 4 | [DNA Damage Kinetics, Excision Repair, Proofreading & DSB Pathway Flux](modules/04-dna-damage-repair-flux.md) | 7 | 5 |
| 5 | [Transcription Biophysics: RNAP Initiation, Boltzmann TF Occupancy & Elongation Pauses](modules/05-transcription-biophysics-rnap-boltzmann.md) | 9 | 5 |
| 6 | [Eukaryotic Transcriptional Control: Enhancers, Mediator Cooperativity & Condensates](modules/06-eukaryotic-transcriptional-control.md) | 7 | 5 |
| 7 | [Pre-mRNA Splicing, Splice-Site Information Content, Isoform Ratios & mRNA Decay](modules/07-pre-mrna-splicing-mrna-decay.md) | 7 | 5 |
| 8 | [Non-Coding RNA, RISC Kinetic Turnover & Competitive Endogenous Sequestration](modules/08-ncrna-risc-silencing-cerna.md) | 7 | 5 |
| 9 | [Translation Initiation, Ribosome Kinetic Proofreading, Codon Dwell Times & Polysome Flux](modules/09-translation-proofreading-polysomes.md) | 7 | 5 |
| 10 | [Quantitative Gene Regulatory Networks: Lac/Lambda Switches, Bistability & Feed-Forward Dynamics](modules/10-gene-regulatory-networks-switches.md) | 7 | 5 |
| 11 | [Stochastic Gene Expression: Telegraph Models, Bursting, Fano Factor & Noise Decomposition](modules/11-stochastic-gene-expression-bursts.md) | 9 | 5 |
| 12 | [Genome Perturbation & CRISPR-Cas Targeting Thermodynamics (Non-Clinical Model)](modules/12-crispr-cas-targeting-thermodynamics.md); [Quantitative Molecular Assays: qPCR Efficiency Bounds, RNA-seq Normalization & ChIP-seq Enrichment](modules/13-quantitative-molecular-assays.md) | 13 | 9 |
| 13 | [Virtual Lab: Synthetic Transcriptional / CRISPRi Perturbation & qPCR / RNA-seq Reconciliation](labs/molecular-biology-perturbation-lab.md); [Integrative Gene-Circuit & Perturbation Audit Project Guide (Optional, Ungraded)](assignments/gene-circuit-audit-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Central-Dogma Control & Multi-Scale Budgets](modules/14-causal-perturbation-synthesis.md); [Case Analysis: Causal Mechanism vs. Associative Confounding in Molecular Perturbation Audits](modules/15-causal-associative-perturbation-audit.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (modules 01–12 deepened to MIT 7.28 / Phillips–Kondev–Theriot–Garcia first-principles KaTeX derivation depth with quantitative scaling tables and experimental confounders), 120 public practice items (numeric, AST-allowlisted symbolic, fixed-axis interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice items, including 12 derivation-level numeric items, 2 multi-criterion structured items, and 30 preserved seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic transcriptional/CRISPRi CSV virtual lab (`labs/molecular-biology-perturbation-lab.md`), 1 optional integrative gene-circuit audit project guide (`assignments/gene-circuit-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (including deepened quantitative identifiability checks in `molecular-biology:case`). All checks are ungraded practice (`formative-only`) with unlimited retries and no academic credit.

## Scope exclusions and limitations

All loci, thermodynamic energies, rate constants, sequencing counts, and screening thresholds are original synthetic models. Theoretical human dosing, clinical translation, clinical gene-therapy trials, diagnostic cutoffs, regulatory approval pathways (FDA/EMA), commercial distribution, and wet-lab bench protocols (cloning, PCR, transfection, or sequencing library recipes) are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed (`unreviewed`).

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 7.28x, 7.06x, 7.01SC, 7.03, 7.05) and conceptual references (OpenStax Biology 2e Chapters 14–17) are recorded in `source-map.json` and the course's registered source entries with zero imported prose, figures, problems, or data.
