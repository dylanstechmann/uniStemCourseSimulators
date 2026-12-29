# Flow Cytometry, FACS, Single-Cell & Spatial Multi-Omics

Version: 0.2.0.

## Course description

First-principles quantitative flow cytometry, fluorescence-activated cell sorting (FACS), single-cell transcriptomics, multimodal single-cell assays, and spatial multi-omics spanning hydrodynamic sheath-core laminar fluidics (Hagen–Poiseuille velocity profiles, Reynolds number, exact coaxial core radius, optical transit-time pulse width, and nozzle wall shear stress), forward/side scatter Mie optics, elliptical Gaussian laser irradiance, Stokes thermal energy dissipation, objective solid-angle capture, and serial dichroic/bandpass filter cascades, PMT/APD photodetection gain, photoelectron shot noise, excess noise factors, and Stain Index optimization, spectral overlap linear algebra, exact $K \times K$ spillover inversion, post-compensation spreading variance, and Spillover Spreading Matrix (SSM) metrology, hierarchical sequential gating, FSC-A/FSC-H pulse-geometry doublet exclusion, viability dyes, Fluorescence-Minus-One (FMO) quantile boundaries, and rare-event Poisson counting precision, electrostatic jet-in-air FACS droplet sorting (Rayleigh–Plateau breakup, drop-delay timing, Purity vs. Yield Poisson coincidence aborts, sort-purity algebra, and deflection plate kinematics), full-spectrum flow cytometry and heteroscedastic Weighted Least Squares (WLS) unmixing conditioning (cosine similarity, exact VIF, matrix condition number $\kappa_2$, and autofluorescence residual audits), microfluidic droplet encapsulation (Poisson loading $\lambda$, conditional occupied-droplet multiplet rates, close-packed deformable hydrogel beads vs. dual-Poisson bottlenecks, and barnyard homotypic doublet inversion), cell-barcode Hamming correction, UMI collision occupancy compression, Lander–Waterman sequencing saturation, marginal read yield, and 1-bp phantom-UMI error rates, single-cell count normalization, compositional size-factor bias, Negative Binomial (Gamma–Poisson) zero-count statistics, variance-stabilizing Pearson residuals, and Highly Variable Gene (HVG) selection, dimensionality reduction (PCA, Marchenko–Pastur random-matrix noise ceilings, SNN Jaccard graphs, Leiden vs. Louvain modularity, Silhouette over-clustering diagnostics, and double-dipping caveats), multi-donor differential expression (Kish intraclass-correlation design effect, pseudobulk count aggregation vs. cell-level pseudoreplication, $\log_2$ fold changes, and Benjamini–Hochberg FDR $q$-values), trajectory inference, pseudotime directional unidentifiability, coupled spliced/unspliced RNA velocity ODEs, and multi-rate kinetics (MURK) arrow-reversal failure modes, multimodal single-cell integration (CITE-seq CLR and empty-droplet DSB denoising, scATAC-seq TF-IDF/FRiP/TSS enrichment, and WNN adaptive softmax weighting), spatial transcriptomics (hexagonal spot fill fraction, spot cell occupancy, lateral permeabilization diffusion blur, cell-segmentation bleed-through, spot deconvolution, and global Moran's $I$ autocorrelation), and an integrative synthetic aging-tissue cytometry and single-cell QC audit. Original, unreviewed, and formative-only.

## Status and scope

This package is part of a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is an original, unreviewed, formative-only partial course package (maturity: partial) and provides no university credit, academic equivalency, clinical certification, or HR credentialing. All datasets, optical benches, spillover matrices, droplet counts, single-cell QC profiles, and CSV tables are strictly `synthetic-original` computational teaching models; all third-party sources are link-only comparators or references. The material is strictly **computational, synthetic, non-clinical, non-diagnostic, and non-therapeutic**: it includes zero clinical hematology or leukemia/lymphoma minimal residual disease (MRD) diagnostics, zero human GMP cell-sorting or CAR-T manufacturing protocols, zero clinical histopathology or biopsy reporting guidance, zero wet-lab BSL-2/3 aerosol containment or Class 3B/4 laser alignment SOPs, and zero CLIA, CAP, FDA, IVD, or IRB regulatory claims.

## Prerequisites

Cell Biology (`cell-biology`), Immunology (`immunology`), Optics, Photonics & Microscopy (`optics-photonics-microscopy`), Epigenetics, Multi-Omics & Aging Biomarkers (`epigenetics-multiomics-aging-biomarkers`), and Statistics (`statistics`); recommended Linear Algebra (`linear-algebra`), Microfluidics & Lab-on-a-Chip (`microfluidics-lab-on-a-chip`), and Geroscience (`geroscience`).

## 14-week schedule

| Week | Topics | Lessons | Assessments |
|---|---|---|---|
| 1 | Hydrodynamic focusing, sheath-core laminar geometry & transit-time width | Hydrodynamic Focusing, Sheath-Core Laminar Geometry & Transit-Time Width | fcso-1-practice |
| 2 | Forward/side scatter optics, laser excitation & bandpass/dichroic filter stacks | Forward/Side Scatter Optics, Laser Excitation & Bandpass/Dichroic Filter Stacks | fcso-2-practice |
| 3 | PMT/APD gain, shot noise, dynamic range & Stain Index optimization | PMT/APD Gain, Shot Noise, Dynamic Range & Stain Index Optimization | fcso-3-practice |
| 4 | Spectral overlap, spillover matrix algebra & compensation spreading error | Spectral Overlap, Spillover Matrix Algebra & Compensation Spreading Error | fcso-4-practice |
| 5 | Hierarchical gating, doublet discrimination (FSC-A/FSC-H), viability & FMO controls | Hierarchical Gating, Doublet Discrimination (FSC-A/FSC-H), Viability & FMO Controls | fcso-5-practice |
| 6 | Electrostatic droplet sorting (FACS): drop delay, purity vs yield & coincidence aborts | Electrostatic Droplet Sorting (FACS): Drop Delay, Purity vs Yield & Coincidence Abort Rates | fcso-6-practice |
| 7 | Spectral flow cytometry & weighted least-squares unmixing conditioning | Spectral Flow Cytometry & Weighted Least-Squares Unmixing Conditioning | fcso-7-practice |
| 8 | Microfluidic droplet encapsulation: Poisson loading, singlet capture & multiplets | Microfluidic Droplet Encapsulation: Poisson Loading (λ), Singlet Capture & Multiplet Trade-offs | fcso-8-practice |
| 9 | Barcoding, UMI collision statistics & library saturation / sequencing depth planning | Barcoding, UMI Collision Statistics & Library Saturation / Sequencing Depth Planning | fcso-9-practice |
| 10 | Single-cell count normalization, variance stabilization & highly variable gene selection | Single-Cell Count Normalization, Variance Stabilization & Highly Variable Gene Selection | fcso-10-practice |
| 11 | Dimensionality reduction (PCA, k-NN graphs, Leiden/Louvain) & over-clustering diagnostics | Dimensionality Reduction (PCA, k-NN Graphs, Leiden/Louvain Clustering) & Over-Clustering Diagnostics | fcso-11-practice |
| 12 | Differential expression in single-cell experiments: pseudobulk vs pseudoreplication & FDR | Differential Expression in Single-Cell Experiments: Pseudobulk vs Cell-Level Pseudoreplication & FDR | fcso-12-practice |
| 13 | Trajectory inference, RNA velocity limitations & multimodal CITE-seq / scATAC-seq integration | Trajectory Inference, Pseudotime & Spliced/Unspliced RNA Velocity Limitations; Multimodal Single-Cell Assays (CITE-seq, scATAC-seq) & Cross-Modality Alignment | fcso-13-practice, fcso-14-practice |
| 14 | Spatial transcriptomics resolution/bleed-through & integrative aging-tissue QC audit | Spatial Transcriptomics: Capture Spot Resolution, Cell Segmentation Bleed-Through & Tissue Autocorrelation; Integrative Single-Cell & Cytometry QC Audit (Synthetic Aging Tissue Perturbation Dataset) | fcso-15-practice, fcso-16-qc-audit, fcso-case-studio-project, fcso-case-studio-audit |

## Learning outcomes

- **fcso-outcome-1** (analyze): Formulate flow-cytometry fluidics, scatter optics, bandpass/dichroic photon budgets, PMT/APD shot-noise gain, and Stain Index resolution from first principles.
- **fcso-outcome-2** (analyze): Solve fluorescence spillover linear algebra, compensation spreading error, spectral unmixing conditioning, hierarchical doublet/FMO gating, and electrostatic FACS droplet-sorting purity–yield trade-offs.
- **fcso-outcome-3** (apply): Quantify microfluidic droplet Poisson loading, multiplet capture trade-offs, UMI collision statistics, sequencing saturation planning, count normalization, variance stabilization, and HVG selection.
- **fcso-outcome-4** (analyze): Evaluate single-cell dimensionality reduction (PCA, k-NN graphs, Leiden/Louvain modularity), pseudobulk vs. cell-level pseudoreplication differential expression, FDR control, and trajectory/RNA-velocity identifiability limits.
- **fcso-outcome-5** (apply): Integrate multimodal single-cell assays (CITE-seq ADT/RNA, scATAC-seq fragment sparsity) and spatial transcriptomics resolution, segmentation bleed-through, and Moran's I tissue autocorrelation models.
- **fcso-outcome-6** (evaluate): Conduct an end-to-end synthetic aging-tissue cytometry and single-cell QC audit using CSV verification, confounding diagnostics, and strict non-clinical, non-diagnostic computational scope boundaries.

## Assessment and grading

All 18 assessments are formative or self-assessment (15 topical practice sets, 1 integrative QC data-analysis practice set, and 2 ungraded Case Studio self-assessment sets covering 6 zero-point Case Studio prompts). Public practice solutions are released after an attempt for self-study. There are no summative grades, deadlines, late penalties, or protected exam keys.

## Readings and synthetic resources

Each of the 16 lessons includes a substantial original Markdown reading (exceeding 1,100 words) with multi-line KaTeX derivations, fully worked numerical examples, and explicit regime-breakdown analyses, seven to nine public practice items (120 total across numeric, AST-allowlisted symbolic, fixed-axis coordinate-graph, CSV file-upload, data-interpretation, four-criterion structured, single-choice, and multiple-select formats, including 18 deterministic seeded `authored-variants-v1` variant sets), and 5 retrieval cards per lesson (80 total with plain-text fronts). Two synthetic CSV datasets (`data/facs-gating-qc-synthetic.csv` and `data/aging-tissue-scrna-qc-synthetic.csv`) support the reproducible CSV upload checks and QC audits. Every CSV row is explicitly tagged `synthetic-original`.

## Library and accessibility notes

Equations are authored in LaTeX with plain-text interpretations. No third-party figures or diagrams are imported. Formal accessibility review and assistive-technology verification of LaTeX and tabular CSV summaries remain pending (`unreviewed`). Learners can inspect the synthetic CSV datasets in any plain-text editor, spreadsheet, or Python script.

## Sources and comparator access

All three third-party comparator and reference sources are strictly link-only and registered in `content/sources/registry.json`: `fcso-mit-20-320` (MIT OCW 20.320: Analysis of Biomolecular and Cellular Systems, Fall 2012), `fcso-ncbi-cell-tools` (NCBI Bookshelf: The Cell — Tools of Cell Biology, NBK9941), and `fcso-nist-bbd` (NIST Biosystems and Biomaterials Division — Flow Cytometry & Single-Cell Metrology). Access status logged on 2026-12-29: `url-checked-not-imported`. Link-only URLs do not imply endorsement, licensing, or course equivalence; zero third-party prose, figures, problems, or clinical/patient datasets were imported.
