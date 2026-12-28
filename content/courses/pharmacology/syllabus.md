# Pharmacology

**Maturity: partial. Version: 0.4.1.**

First-principles quantitative pharmacology linking equilibrium receptor-ligand mass action and ligand depletion, Gaddum competitive antagonism and Schild $pA_2$ regression, Black-Leff operational agonism and receptor reserve, ternary allosteric modulation, Hill/$E_{\max}$ sigmoidal pharmacodynamics and Bliss/Loewe interaction indices, pH-partitioning ion trapping, abstract one-compartment and two-compartment mass-balance ODEs ($CL$, $V_d$, $\text{AUC}$, hybrid eigenvalues), intermittent superposition, saturable Michaelis-Menten elimination and free-fraction scaling, reversible and mechanism-based enzyme inhibition DDI ratios, indirect-response turnover PD ($k_{\text{in}}/k_{\text{out}}$) and receptor desensitization, Sheiner effect-compartment coupling, and structural model identifiability across synthetic models.

## Prerequisites

Human Physiology and Biochemistry I are required planned prerequisites, with Probability and Statistics recommended (`course_ids: ["physiology", "biochemistry"]`, `recommended_course_ids: ["statistics"]`). These planned dependencies establish no university equivalency, prescribing authority, or academic credit.

## Authored outcomes

- Derive and evaluate equilibrium receptor-ligand occupancy, Schild competitive antagonism, and ligand-depletion mass balances in synthetic receptor preparations.
- Formulate Black-Leff operational agonism, ternary allosteric modulation, and sigmoidal Hill/Emax pharmacodynamic relationships with explicit reserve and cooperativity limits.
- Solve linear one-compartment and two-compartment mass-balance ODEs (CL, Vd, AUC, half-life, superposition, and micro-rate eigenvalue decomposition) for abstract synthetic compartments.
- Quantify pH-partitioning ion trapping, plasma-protein free-fraction scaling, Michaelis-Menten saturable elimination, and reversible/mechanism-based enzyme inhibition DDI ratios.
- Reconcile indirect-response turnover PD, receptor desensitization kinetics, and synthetic multi-channel receptor/compartment CSV traces while preserving unrecorded channels and non-independent sweeps.
- Integrate coupled PK/PD parameter constraints across synthetic receptor-compartment screening candidates and evaluate structural model identifiability versus degeneracy.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Receptor-Ligand Occupancy, Mass Action & Ligand Depletion](modules/01-receptor-ligand-occupancy-langmuir.md) | 8 | 5 |
| 2 | [Competitive Antagonism, Gaddum Balance & Schild pA2 Regression](modules/02-competitive-antagonism-schild-regression.md) | 8 | 5 |
| 3 | [Black-Leff Operational Agonism, Partial Agonism & Receptor Reserve](modules/03-operational-agonism-receptor-reserve.md) | 7 | 5 |
| 4 | [Allosteric Modulation & the Ternary Complex Model](modules/04-allosteric-modulation-ternary-complex.md) | 7 | 5 |
| 5 | [Hill/Emax Sigmoidal Pharmacodynamics & Joint Effect Models](modules/05-hill-emax-sigmoidal-pharmacodynamics.md) | 7 | 5 |
| 6 | [pH-Partitioning, Henderson-Hasselbalch Ionization & Ion Trapping](modules/06-ph-partitioning-membrane-ion-trapping.md) | 7 | 5 |
| 7 | [Abstract One-Compartment Mass-Balance ODEs: Clearance, Volume & AUC](modules/07-abstract-one-compartment-pk-odes.md) | 8 | 5 |
| 8 | [Intermittent Superposition, Accumulation Ratio & First-Order Absorption](modules/08-repeated-input-accumulation-bioavailability.md) | 7 | 5 |
| 9 | [Two-Compartment Synthetic Mass-Balance ODEs & Bi-Exponential Eigenvalues](modules/09-two-compartment-distribution-eigenvalues.md) | 7 | 5 |
| 10 | [Saturable Michaelis-Menten Elimination & Unbound Free-Fraction Scaling](modules/10-michaelis-menten-nonlinear-clearance.md) | 8 | 5 |
| 11 | [Reversible & Mechanism-Based Enzyme Inhibition Interaction Ratios](modules/11-enzyme-inhibition-ddi-ratios.md) | 7 | 5 |
| 12 | [Indirect-Response Turnover PD (k_in/k_out) & Receptor Desensitization Kinetics](modules/12-indirect-response-desensitization-pd.md); [Virtual Lab: Synthetic Receptor Occupancy, Schild Shift & Two-Compartment Trace Reconciliation](labs/receptor-compartment-trace-lab.md) | 14 | 9 |
| 13 | [Coupled Effect-Compartment (k_e0) & Multi-Constraint Screening Trade-Offs](modules/13-coupled-pkpd-link-model-tradeoffs.md); [Coupled Synthetic PK/PD Screening & Identifiability Project Guide (Optional, Ungraded)](assignments/pkpd-identifiability-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Receptor, Clearance & Turnover Conservation](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Structural Flip-Flop, Operational Degeneracy & Parameter Identifiability](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.1, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime comparison tables, and model-breakdown/confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants across key numeric items), 80 retrieval cards, 1 synthetic CSV receptor/compartment virtual lab (`labs/receptor-compartment-trace-lab.md`), 1 optional coupled PK/PD screening and identifiability project guide (`assignments/pkpd-identifiability-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (including an expanded quantitative identifiability and hysteresis diagnostic case). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All receptor preparations, chambers, rate constants, binding constants, and candidate parameters are original synthetic teaching models. Theoretical or practical human dosing calculations, clinical prescribing, therapeutic regimens, clinical trial execution, FDA/EMA regulatory approval pathways, GMP manufacturing, and commercial drug distribution are strictly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW HST.151, 20.320, HST.542J) and public technical references (IUPHAR/BPS Guide to PHARMACOLOGY, OpenStax Biology 2e & Chemistry 2e, Chemistry LibreTexts) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
