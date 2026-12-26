# Scope Crosswalk

## Included quantitative scope

- Mass-to-charge ion physics and isotopic envelopes: neutral-to-ion $m/z$ conversions across multiply charged envelopes, electron-mass corrections, monoisotopic versus average mass regimes, binomial $^{13}\mathrm{C}$ $M+1/M$ ratios, Kendrick mass defects, relative $\mathrm{ppm}$ mass accuracy, and isobar resolving power $R = m/\Delta m$.
- Atmospheric-pressure and desorption ionization: electrospray ionization (ESI) Rayleigh droplet fission charge limits, Taylor-cone onset voltages, nano-ESI droplet volume scaling, charge-residue versus ion-evaporation mechanisms, MALDI matrix-to-analyte molar ratios, and quantitative matrix-factor ion suppression.
- Quadrupole mass filters: Mathieu $(a, q)$ stability equations, RF amplitude $V$ and DC scan-line voltage $U$ at the first stability apex $(a = 0.237, q = 0.706)$, RF-only ion-guide low-mass cutoff ($q_{\max} = 0.908$), RF-cycle transit counts, hyperbolic versus cylindrical rod field aberrations, and resolution-versus-transmission trade-offs.
- Time-of-flight (TOF) analyzers: field-free flight time $t = L\sqrt{m/(2zeV)}$ and exact quadratic mass calibration $m/q = 2Vt^2/L^2$, temporal FWHM resolving power $R = t/(2\Delta t)$, reflectron turnaround depth and first-order energy focusing ($L_{\mathrm{tot}} = 4d_p$), delayed extraction, orthogonal acceleration, and thermal flight-tube drift.
- Orbitrap and FT-ICR Fourier-transform mass analyzers: axial harmonic frequency scaling ($R \propto m^{-1/2}$) versus superconducting cyclotron frequency scaling ($R \propto m^{-1}$), transient acquisition durations, apodization trade-offs, Coulomb space-charge calibration shifts, peak coalescence, and AGC injection control.
- Coupled LC-MS/MS separations and duty cycles: van Deemter plate height ($H = A + B/u + Cu$), optimum linear velocity and sub-2-$\mu\mathrm{m}$ particle scaling, reversed-phase gradient peak capacity ($n_c = 1 + t_G/w_b$), MS1/MS2 cycle-time peak sampling density, and quadrupole precursor isolation window purity (PIF).
- Tandem mass spectrometry fragmentation: center-of-mass collision energy ($E_{\mathrm{cm}}$) in beam-type HCD/CID, monoisotopic peptide $b$-ion and $y$-ion ladders, complementary $b_i + y_{n-i}$ precursor sum identities, spectral-library cosine scoring, neutral-loss PTM shifts, mobile-proton proline effects, and non-ergodic radical ETD $c/z^{\bullet}$ cleavage.
- Bottom-up proteomics statistics: concatenated target-decoy FDR, monotonic $q$-values, marginal local Posterior Error Probability (PEP), PSM-to-protein error inflation, parsimonious Occam's-razor protein grouping, and DDA stochastic sampling versus DIA multiplexed-window cycle budgets.
- Targeted quantitative isotope-dilution LC-MS/MS: stable-isotope-labeled internal standard ($^{13}\mathrm{C}/^{15}\mathrm{N}$ SIL-IS) response-ratio normalization, matrix-suppression cancellation, blank-noise $\mathrm{LOD}$ and $\mathrm{LOQ}$, $1/x^2$ heteroscedastic weighted regression, triple-quadrupole SRM dwell scheduling, Orbitrap/TOF PRM specificity, and qualifier/quantifier transition-ratio monitoring.
- Untargeted metabolomics annotation: ESI adduct deconvolution ($[\mathrm{M}+\mathrm{H}]^+$, $[\mathrm{M}+\mathrm{Na}]^+$, $[\mathrm{M}+\mathrm{NH}_4]^+$), ultra-high-resolution isotopic fine structure ($^{34}\mathrm{S}$ vs $^{13}\mathrm{C}_2$ and $^{37}\mathrm{Cl}$ $M+2$ signatures), linear retention-time indexing, feature-table degeneracy collapse, in-source fragmentation diagnostics, and MSI confidence levels.
- High-dimensional flow cytometry and spectral unmixing: linear spillover matrices, exact $2 \times 2$ compensation inversion, OLS spectral unmixing for overdetermined detector arrays, collinearity variance inflation ($\mathrm{VIF} = 1/(1 - \cos^2\theta)$), Poisson photon-counting spillover spreading error (SSE), biexponential scaling, and tandem-dye stability controls.
- Ion detectors, noise physics, and dynamic range: discrete-dynode electron multiplier gain ($G = \delta^n$), Poisson ion-counting shot-noise SNR ($\sqrt{N}$), non-paralyzable TDC/MCP dead-time count loss and isotope-ratio bias, high-$m/z$ velocity-conversion falloff, image-current Fourier preamplifiers, and linear dynamic range in decades.
- Three-table synthetic virtual lab (`labs/*.csv`), open-hardware benchtop ion optics, vacuum foreline conductance ($S_{\mathrm{eff}} = S_p C / (S_p + C)$) and modular bioanalytical BOM economics, five-link synthetic assay audit capstone (`assignments/capstone-*.csv`), cumulative sensitivity–resolution–speed–specificity synthesis, and matrix-suppression / isobaric-interference / carryover case analysis.

## Non-overlap boundary above existing repository courses

This Year-4 package is explicitly scoped **above** `analytical-chemistry` (`v0.3.0`, specifically M7 introductory MS resolving power/binomials and M8–M9 introductory chromatographic plate height), **above** `organic-chemistry-2` (`v0.3.0`, specifically M5 introductory qualitative EI-MS structural elucidation), **above** `biochemistry` (`v0.9.0`, specifically amino-acid structure and protein purification without tandem MS sequencing or target-decoy FDR), and **above** `physics-em` (`v0.9.0`, specifically foundational electrostatics and magnetostatics without Mathieu RF/DC ion stability, reflectron focusing, FT-ICR cyclotron transients, or vacuum conductance). Every module here develops specialized upper-division mass spectrometry physics, proteomics/metabolomics statistical inference, fluorescence spectral unmixing, and bioanalytical error budgeting without duplicating prerequisite readings or exercises.

## Explicitly excluded or deferred scope

- Clinical diagnostics, laboratory-developed test (LDT) or CLIA/CAP/IVD assay qualification, newborn screening, therapeutic drug monitoring, or personalized patient medical interpretation.
- Forensic toxicology, controlled-substance identification, legal chain-of-custody workflows, or anti-doping / evidentiary reporting.
- Regulated bioanalytical method validation under FDA, EMA, ICH M10, or GLP/GMP compliance frameworks.
- Actionable wet-lab sample extraction recipes, clinical specimen handling, biohazard/pathogen workflows, high-voltage power-supply construction instructions, or pressurized vacuum-vessel fabrication procedures.
- Summative graded examinations, protected answer keys, academic credit, and formal human subject-matter review.

## Comparator access honesty

All seven link-only comparators and references in `content/sources/registry.json` (`mspb-mit-5-310`, `mspb-mit-5-310-syl`, `mspb-mit-5-36`, `mspb-mit-7-91j`, `mspb-nist-msdc`, `mspb-nist-webbook`, `mspb-ncbi-proteins`) were live URL-checked on 2026-12-26 (`read_status=url-checked-not-imported`). Zero third-party prose, figures, homework problems, code, or datasets were copied, adapted, or imported.

## Prerequisite alignment

Builds directly on `analytical-chemistry` (calibration, detection limits, foundational separations), `biochemistry` (amino-acid residues, peptide bonds, biomolecular structure), `organic-chemistry-2` (molecular formulas, gas-phase organic reactivity, spectroscopy), and `physics-em` (electric/magnetic forces, RF fields, capacitance, and signal impedance), with recommended support from `statistics`, `instrumentation-and-sensors`, and `computational-biology-bioinformatics`.
