# Scope Crosswalk

## Included quantitative scope

- Nucleosome positioning energetics: worm-like chain (WLC) DNA bending strain around the $147\ \mathrm{bp}$ histone octamer, rotational $10.4\ \mathrm{bp}$ dinucleotide phasing, Polach–Widom Boltzmann site-exposure breathing, histone-tail lysine acetylation electrostatic shifts, and Hill cooperative chromatin domain opening.
- Histone modification writer–reader–eraser ODEs: quadratic positive feedback versus basal writing and enzymatic plus replication-dilution erasure, saddle-node bistability threshold ($k_f / k_e > 4$), unstable separatrix basins, and Kramers noise-driven domain dwell-time scaling with nucleosome count $N$.
- DNA methylation CpG maintenance fidelity and stochastic epimutation drift: discrete mitotic Markov recurrence combining DNMT1 maintenance ($E_m$) and DNMT3A/3B de novo methylation ($E_d$), equilibrium convergence ($m^*$), relaxation half-life in cell divisions, site Shannon methylation entropy, and passive dilution versus active TET oxidation.
- Bisulfite sequencing and methylation array statistics: offset-stabilized $\beta$-values and heteroscedasticity-mitigating logit $M$-values, binomial read-depth standard error and minimum sequencing depth, incomplete bisulfite conversion bias correction from unmethylated spike-in controls, and 5mC versus 5hmC indistinguishability under standard bisulfite treatment.
- ATAC-seq and ChIP-seq chromatin accessibility modeling: dimeric Tn5 insertion offsets ($+4/-5\ \mathrm{bp}$), nucleosome-free versus mononucleosomal fragment-length periodicity, TSS enrichment and FRiP QC metrics, local Poisson background peak-calling $z$-scores, Benjamini–Hochberg FDR $q$-values, and mitochondrial/blacklist filtering.
- Single-cell multi-omics (RNA + ATAC) joint latent factorization: Poisson sparsity dropout probabilities, TF-IDF normalization for sparse binary peak matrices, Weighted Nearest Neighbor (WNN) modality weights, joint NMF variance explained, asynchronous chromatin-priming lag, and over-correction alignment pitfalls.
- Spatial transcriptomics and tissue-niche autocorrelation: global Moran's $I$ and exact null expectation $-1/(N - 1)$, reaction–diffusion paracrine decay length ($\lambda_s = \sqrt{D_{\mathrm{eff}}/k_{\mathrm{up}}}$), distance-weighted ligand–receptor proximity scores, multicellular spot-capture area ratios, spatial Nyquist sampling limits, and segmentation spillover errors.
- Bulk tissue cell-type composition deconvolution and Simpson's-paradox clock confounding: exact two-cell-type and orthogonal three-cell-type simplex inversion, constrained NNLS regression residuals, collinearity noise amplification, and separating composition-driven bulk shifts from cell-intrinsic epigenetic aging.
- Epigenetic clocks: cumulative age-acceleration level residuals versus longitudinal pace-of-aging slopes, technical-noise Intraclass Correlation Coefficient ($\mathrm{ICC}$) attenuation, two-point longitudinal slope noise ($\sqrt{2}\,\sigma_{\mathrm{tech}}/\Delta t$), closed-form orthogonal elastic-net shrinkage, PC-clock denoising, and Zhang's chronological-age paradox.
- Longitudinal survival modeling: Gompertz–Makeham mortality hazard ($h(t) = c + h_0 e^{\alpha t}$), mortality-rate doubling time ($\mathrm{MRDT} = \ln 2 / \alpha$), conditional multi-year survival integration, Cox proportional-hazards ratios, equivalent chronological-age hazard shifts, Harrell's C-index discrimination versus calibration, and proportional-hazards violations.
- Cellular senescence kinetics and SASP secretome dynamics: saturating immune-clearance ODEs ($dX/dt = \eta + \gamma X - \beta X / (\kappa + X)$), hyperbolic runaway near $\eta \to \beta$, paracrine bystander-senescence saddle-node tipping thresholds ($\eta_{\mathrm{crit}} = (\sqrt{\beta} - \sqrt{\gamma\kappa})^2$), critical slowing down, and physiological tumor-suppressive/wound-healing senescence caveats.
- Quantitative partial-reprogramming trade-offs: two-timescale epigenetic reset versus somatic cell-identity attractor erosion, kinetic selectivity ratio ($S = k_a / k_I$), Pareto reset ceiling bounded by the somatic separatrix, binomial/Poisson escape risk across $N_{\mathrm{cells}}$, and clonal bottleneck drift.
- Three-table synthetic virtual lab (`labs/*.csv`), low-cost targeted amplicon methylation assay and open-source QC BOM cost-reduction economics, five-link synthetic epigenetic biomarker audit capstone (`assignments/capstone-*.csv`), coupled deconvolution–ICC–survival variance synthesis, and surrogate clock identifiability and non-clinical scope audit.

## Non-overlap boundary above existing repository courses

This Year-4 package is explicitly scoped **above** `geroscience` (`v0.13.0`, snapshot-pinned, which focuses on hallmark evidence grading, study-design appraisal, qualitative aging-clock critiques, and virtual-cell foundation-model governance), **above** `computational-biology-bioinformatics` (`v0.2.0`, specifically M6 bulk RNA-seq CPM/TPM, M8 basic scRNA PCA/clustering, and M13 introductory aging-clock regression leakage), and **above** `stem-cell-biology` (`v0.2.0`, specifically M4 introductory chromatin memory, M6 iPSC reprogramming roadblocks, and M11 scRNA velocity). Every module here supplies deeper mechanistic ODEs, statistical-physics chromatin energetics, multi-omics factorization algebra, constrained deconvolution, longitudinal survival calibration, and formal identifiability mathematics without duplicating prerequisite readings or exercises.

## Explicitly excluded or deferred scope

- Clinical diagnostics, laboratory-developed test (LDT) or CLIA/CAP validation, personalized biological-age medical advice, patient risk counseling, or actuarial/insurance underwriting models.
- Human dosing, therapeutic longevity claims, senolytic or partial-reprogramming intervention regimens, clinical trial protocols, or FDA/EMA regulatory submissions.
- Actionable wet-lab molecular biology protocols, bisulfite conversion bench recipes, Tn5 tagmentation or library-prep instructions, primer design, lentiviral/mRNA reprogramming vector delivery, or any biohazard/pathogen workflows.
- Summative graded examinations, protected answer keys, academic credit, and formal human subject-matter review.

## Comparator access honesty

All seven link-only comparators and references in `content/sources/registry.json` (`emab-mit-7-91j`, `emab-mit-7-91j-cal`, `emab-mit-2-787j`, `emab-nhgri-epigenomics`, `emab-nia-biology`, `emab-ncbi-epigenetics`, `emab-ncbi-chromatin`) were live URL-checked on 2026-12-25 (`read_status=url-checked-not-imported`). Zero third-party prose, figures, homework problems, code, or datasets were copied, adapted, or imported.

## Prerequisite alignment

Builds directly on `molecular-biology` (chromatin structure, transcription, DNA replication), `genetics` (gene regulation, somatic variation), and `statistics` (probability distributions, multiple testing/FDR, regression, survival concepts), with recommended support from `computational-biology-bioinformatics`, `geroscience`, and `stem-cell-biology`.
