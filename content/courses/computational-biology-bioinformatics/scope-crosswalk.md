# Scope Crosswalk

## Included quantitative scope

- Biological sequence alphabets, reverse complements, Shannon entropy, information content, and PAM/BLOSUM log-odds substitution scoring.
- Global (Needleman-Wunsch), local (Smith-Waterman), Gotoh three-state affine-gap dynamic programming, and Hirschberg linear-space alignment.
- BLAST word/neighborhood seeding, disjoint-block sensitivity bounds, and Karlin-Altschul ungapped $E$-value, bit-score, and $p$-value statistics.
- Discrete Hidden Markov Models (HMMs): geometric dwell time, Viterbi optimal path, Forward marginal likelihood, Backward posterior decoding, and log-sum-exp numerical stability.
- Base quality (Phred $Q$), mapping quality ($\mathrm{MAPQ}$), Lander-Waterman Poisson coverage statistics, and expected contig counts.
- RNA-seq normalization (CPM, RPKM, TPM), compositional bias, $\log_2\mathrm{FC}$, and negative-binomial (gamma-Poisson) overdispersion.
- Multiple-testing error control: Family-Wise Error Rate (Bonferroni, Šidák), False Discovery Rate (Benjamini-Hochberg step-up, adjusted $q$-values, Benjamini-Yekutieli), and $p$-value calibration checks.
- Single-cell UMI count normalization, PCA via SVD, proportion of variance explained, graph modularity clustering, pseudobulk replication, and rank-deficient batch confounding.
- Stoichiometric matrices ($S v = 0$), conserved moieties, linear-programming Flux Balance Analysis (FBA), oxygen-limited vs. carbon-limited vertices, infeasible maintenance regimes, and Flux Variability Analysis (FVA).
- Cooperative Hill transcriptional activation and repression, negative-autoregulation response speedup, and Jacobian bistability analysis of the mutual-repression toggle switch.
- Chemical Master Equation (CME), constitutive Poisson statistics, two-stage translational bursting Fano inflation, dual-reporter intrinsic/extrinsic noise decomposition, and Gillespie direct-method SSA.
- Jukes-Cantor and Kimura 2-parameter evolutionary distances, UPGMA vs. Neighbor-Joining ($Q$-matrix), Fitch maximum parsimony, and Bayesian diploid variant-calling likelihoods with allele-balance and strand-bias QC.
- High-dimensional penalized regression (Ridge/LASSO/Elastic Net), effective degrees of freedom, regression-to-the-mean clock residual bias, strict nested cross-validation, and data-leakage / batch-shift audits on strictly synthetic age-proxy datasets.
- Synthetic virtual lab reconciling RNA-seq/FDR, FBA, and clock CV tables; synthetic multi-omics capstone screening; multi-scale sequence-to-flux sensitivity coupling; and structural/practical model-identifiability case analysis.

## Explicitly excluded or deferred scope

- Clinical bioinformatics, clinical germline/somatic variant pathogenicity interpretation (ACMG/AMP), diagnostic sequencing pipelines, or patient Protected Health Information (PHI).
- Clinical biomarker validation, biological-age diagnostic testing, lifespan prediction, personalized health advice, or anti-aging/therapeutic intervention claims.
- Production wet-lab sequencing protocols, biosafety-reviewed genetic circuit construction, or biomanufacturing strain qualification.
- Deep-learning protein structure prediction architectures, large-scale distributed genome assembly engines, population-scale GWAS biobank pipelines, and spatial reaction-diffusion PDE solvers.
- Summative graded exams, protected assessment keys, academic credit, institutional equivalency, and formal human subject-matter expert review.

## Comparator access honesty

All six link-only comparators/references in `content/sources/registry.json` (`cbb-mit-7-91j`, `cbb-mit-7-91j-syllabus`, `cbb-mit-6-047`, `cbb-mit-20-320`, `cbb-ncbi-blast`, `cbb-ncbi-handbook`) were URL-checked on 2026-12-24 (`read_status=url-checked-not-imported`). No third-party prose, figures, homework problems, code, or datasets were copied, adapted, or imported.

## Prerequisite alignment

Builds directly on `programming` (algorithmic complexity, arrays, dynamic programming), `statistics` (probability distributions, hypothesis testing, regression, cross-validation), and `genetics` (nucleic acids, inheritance, mutation, population variation), with recommended support from `molecular-biology`, `linear-algebra`, and `differential-equations`.
