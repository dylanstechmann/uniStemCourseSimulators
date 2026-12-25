# Scope Crosswalk

## Included quantitative scope

- Biological part abstraction: promoter polymerase flux ($\mathrm{PoPS}$), ribosome translation flux ($\mathrm{RIPS}$), two-stage steady-state protein scaling, serial terminator efficiency and insulation ratios, and junction/context breakdown diagnostics.
- Thermodynamic Boltzmann promoter occupancy, activating and repressing Hill transfer functions with basal leakiness, dynamic range ($\mathrm{DR} = y_{\max}/y_{\min}$), ultrasensitivity spans ($81^{1/n}$), and input-output impedance matching in transcriptional cascades.
- Negative autoregulation linearized speedup ($\gamma_{\mathrm{eff}}$) and logarithmic sensitivity buffering versus positive autoregulation critical slowing down, saddle-node thresholds, and hysteretic latching.
- Mutual-repression genetic toggle-switch nullclines, closed-form $n = 2$ asymmetric attractors, Jacobian bistability condition $(n - 1)(u^*)^n > 1$, and separatrix-crossing switching pulse budgets.
- Three-gene repressilator ODEs, ring-Jacobian Hopf bifurcation conditions (Hill threshold and mRNA-to-protein timescale ratios), and delayed negative-feedback oscillator critical phase-lag stability.
- Coherent (C1-FFL) sign-sensitive persistence filtering under AND/OR logic, analytical Type-1 incoherent feed-forward loop (I1-FFL) pulse trajectories and peak timing, exact adaptation, and Weber-law fold-change detection (FCD).
- Host ribosomal/metabolic burden growth-rate feedback ($g(c) = g_0 / (1 + b c)$), proteome partitioning, volumetric productivity optimum ($b c = 1$), indirect resource-competition crosstalk, and growth-feedback bistability.
- Binomial plasmid random-partitioning loss ($2^{1 - 2 N_p}$), logistic selection takeover trajectories, evolutionary circuit half-life ($T_{50}$), and mutation-selection equilibrium fractions.
- Computational CRISPRi/dCas9 competitive binding kinetics, shared-pool titration crosstalk, and mismatch-penalized specificity ratios strictly on benign abstract synthetic reporter loci.
- Computational base-editing window efficiency distributions, desired-to-bystander purity ratios, sequencing depth limits of detection (LOD), upper confidence bounds, and Benjamini-Hochberg off-target statistical auditing strictly on benign synthetic loci.
- Batch cell-free TX-TL kinetics under exponential energy/resource depletion, Michaelis-Menten resource saturation, and downstream operator retroactivity loading factors.
- Defensive biosafety probability mathematics: independent multi-layer biocontainment decades, Poisson escape-event risk ($1 - \exp(-N p_{\mathrm{eff}})$), common-mode failure floors, and zero-escaper validation sample-size bounds.
- Quantitative bio-metrology (RPU and MEFL calibration), first-order Taylor variance propagation (RSS uncertainty budgets), Type A versus Type B uncertainty separation, and guard-band margins.
- Three-table synthetic virtual lab, five-link synthetic circuit audit capstone, multi-scale circuit-host elasticity synthesis, and structural/practical circuit model-identifiability case analysis.

## Explicitly excluded or deferred scope

- Actionable wet-lab molecular biology protocols, DNA cloning/assembly instructions, oligonucleotide primer design recipes, transformation procedures, or laboratory reagent handling.
- Any pathogen, toxin, virulence factor, select agent, viral vector engineering, or dual-use biological agent design or modeling.
- Clinical gene therapy, human somatic or germline genome editing, clinical biomarker diagnostics, or therapeutic decision support.
- Good Manufacturing Practice (GMP) biomanufacturing qualification, institutional biosafety committee (IBC) certification, or regulatory environmental-release approval.
- Whole-cell spatial stochastic PDE solvers, automated DNA sequence compilers, summative graded exams, protected answer keys, academic credit, and formal human subject-matter review.

## Comparator access honesty

All seven link-only comparators and references in `content/sources/registry.json` (`sbgc-mit-20-109`, `sbgc-mit-20-109-syllabus`, `sbgc-mit-20-180`, `sbgc-mit-20-320`, `sbgc-mit-7-91j`, `sbgc-ncbi-synbio`, `sbgc-nist-bio`) were live URL-checked on 2026-12-24 (`read_status=url-checked-not-imported`). Zero third-party prose, figures, homework problems, code, or datasets were copied, adapted, or imported.

## Prerequisite alignment

Builds directly on `molecular-biology` (transcription, translation, operon control), `genetics` (mutation, selection, genetic loci), and `differential-equations` (linearization, phase planes, eigenvalues, stability), with recommended support from `computational-biology-bioinformatics`, `biochemistry`, and `bioreactors`.
