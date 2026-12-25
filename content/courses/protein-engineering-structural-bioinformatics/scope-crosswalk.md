# Scope Crosswalk

## Included quantitative scope

- Polypeptide backbone stereochemistry: partial double-bond peptide planarity, torsional strain $E(\omega) = \frac{V_2}{2}(1 - \cos 2\omega)$, Boltzmann cis/trans equilibria for non-proline versus proline bonds, $\alpha$-helix and $\beta$-strand axial lengths and hydrogen-bond stoichiometry, and Ramachandran conformational entropy penalties.
- Two-state protein folding thermodynamics: Boltzmann folded fractions $f_N(T)$, modified Gibbs-Helmholtz stability curves $\Delta G_u(T)$ with $\Delta C_p > 0$, temperature of maximal stability $T_S$, cold denaturation, Pace linear chemical denaturation ($C_m, m$-values), and van 't Hoff versus calorimetric cooperativity ($\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}}$).
- Mutational stability $\Delta\Delta G$, Becktel-Schellman linear $\Delta T_m$ shifts, exponential unfolded-population scaling, thermodynamic double-mutant cycles ($\Delta\Delta G_{\mathrm{int}} = \Delta G_{\mathrm{wt}} + \Delta G_{ab} - \Delta G_a - \Delta G_b$), and magnitude versus reciprocal sign epistasis.
- Enzyme catalytic efficiency ($k_{\mathrm{cat}}/K_M$), diffusion ceilings, Eyring transition-state stabilization ($\Delta\Delta G^\ddagger_{\mathrm{cat}}$ and $\Delta\Delta G^\ddagger_{\mathrm{mut}}$), competing-substrate selectivity ratios, and uniform ground-state binding traps.
- Receptor-binder affinity thermodynamics ($K_D = k_{\mathrm{off}}/k_{\mathrm{on}}$, $\Delta G^\circ_{\mathrm{bind}} = R T \ln(K_D / C^\circ)$), two-state fractional binding occupancy ($\theta = [L] / (K_D + [L])$), SPR 1:1 Langmuir association/dissociation kinetics ($k_{\mathrm{obs}}, \tau_{\mathrm{res}}, t_{1/2}$), tight-binding ligand depletion, and mass-transport limitation diagnostics.
- Directed-evolution combinatorial sequence spaces ($\binom{L}{k} 19^k$), degenerate codon schemes (`NNN`, `NNK`, `NDT`, `22c-trick`), stop-codon attrition, Patrick-Firth Poisson screening coverage ($1 - \exp(-N/M)$), and rare-variant codon-skew oversampling.
- Multiple sequence alignment reweighting ($N_{\mathrm{eff}}$), Shannon entropy and sequence-logo information content, pseudocount-regularized PSSM log-odds matrices, pairwise Mutual Information with Average Product Correction (APC), and global Potts / Direct Coupling Analysis (DCA) models.
- Class I molecular mechanics force fields: harmonic bond/angle stiffness, periodic dihedrals, Lennard-Jones 12–6 well depths and Lorentz-Berthelot combining rules, buried Coulomb versus aqueous Debye-Hückel screened electrostatics, and fixed-charge polarizability/reactivity limits.
- Continuum Born ion solvation, hydrophobic SASA burial ($\Delta G_{\mathrm{np}} = \gamma\,\Delta\mathrm{SASA}$), buried salt-bridge desolvation balance, and MM-PBSA/GBSA end-state binding energy decomposition pitfalls (large-number cancellation, omitted receptor reorganization, entropy noise, and missing bridging waters).
- Empirical rigid/flexible docking scoring functions, Ligand Efficiency ($\mathrm{LE}$), virtual-screening early enrichment ($\mathrm{EF}_{1\%}$ and prevalence ceilings), trapezoidal $\mathrm{ROC\text{-}AUC}$, and property-mismatch / analog-bias decoy audits.
- Structure-prediction confidence auditing: global $\mathrm{RMSD}$ outlier sensitivity, length-normalized $\mathrm{TM\text{-}score}$, local $\mathrm{lDDT}$/$\mathrm{pLDDT}$, and $\mathrm{PAE}$ matrix diagnostics for inter-domain hinge traps.
- Benign open-source laboratory reagent enzyme engineering (`SynPol-A`, `SynLig-B`): first-order thermal inactivation kinetics, kinetic stabilization barrier shifts, soluble active yield partitioning ($Y_{\mathrm{sol}}$), ambient-shipping cost-reduction scaling, and stability–activity–solubility trade-offs.
- Multi-objective Pareto dominance, constraint-first screening against composite-score masking, GUM first-order Taylor RSS uncertainty budgets for $K_D$ and $\Delta G^\circ_{\mathrm{bind}}$, Type A versus Type B floors, and $k = 2$ guard-band margins.
- Three-table synthetic virtual lab (`labs/*.csv`), five-link synthetic binder/enzyme audit capstone (`assignments/capstone-*.csv`), coupled stability-affinity-solubility elasticity synthesis, and structural model identifiability and non-clinical/biosafety scope audit.

## Explicitly excluded or deferred scope

- Clinical drug development, human clinical trials, patient dosing regimens, pharmacokinetics/ADMET prediction, therapeutic efficacy claims, or FDA/EMA regulatory submissions.
- Actionable wet-lab molecular biology protocols, DNA cloning, mutagenesis PCR primers, bacterial/mammalian protein expression, chromatography purification, lyophilization, or laboratory reagent-handling instructions.
- Any pathogen, toxin, venom, virulence factor, immune-evasion, viral-entry, or gain-of-function protein engineering, design, or optimization.
- Good Manufacturing Practice (GMP) biopharmaceutical manufacturing qualification, clinical diagnostic certification, summative graded examinations, protected answer keys, academic credit, and formal human subject-matter review.

## Comparator access honesty

All seven link-only comparators and references in `content/sources/registry.json` (`pesb-mit-20-320`, `pesb-mit-20-320-syllabus`, `pesb-mit-7-88j`, `pesb-mit-7-88j-syllabus`, `pesb-rcsb-pdb`, `pesb-rcsb-101`, `pesb-ncbi-structure`) were live URL-checked on 2026-12-25 (`read_status=url-checked-not-imported`). Zero third-party prose, figures, homework problems, coordinate files, code, or datasets were copied, adapted, or imported.

## Prerequisite alignment

Builds directly on `biochemistry` (amino acids, protein structure, enzyme kinetics), `molecular-biology` (genetic code, codons, gene expression), and `physical-chemistry` (Gibbs free energy, Boltzmann statistics, chemical kinetics, electrostatics), with recommended support from `biophysics`, `computational-biology-bioinformatics`, and `synthetic-biology-genetic-circuits`.
