# Scope Crosswalk

## Included quantitative scope

- Linear compartmental pharmacokinetics and bioavailability (Modules 1–4): one-compartment IV bolus mass balance ($CL$, $V_d$, $k_e$, $t_{1/2}$, $\mathrm{AUC}_{0\to\infty}$), constant-rate IV infusions, loading versus maintenance dose scaling, multiple-dose accumulation ratios ($R_{ac}$), first-order oral Bateman absorption ($t_{\max}$, $C_{\max}$), absolute bioavailability factorization ($F = f_a F_G F_H$), flip-flop absorption-limited kinetics, and two-compartment bi-exponential distribution ($\alpha$, $\beta$, $V_{ss}$, $Q_{12}$, $V_\beta$).
- Model-independent NCA and nonlinear elimination (Modules 5–6): linear versus log-linear trapezoidal integration ($\mathrm{AUC}$, $\mathrm{AUMC}$, $\mathrm{MRT}$, $CL$, $V_{ss}$), terminal tail extrapolation, replicate plasma concentration CSV reconciliation (`labs/nca-plasma-replicates-synthetic.csv`), saturable Michaelis–Menten clearance ($V_{\max}$, $K_m$), steady-state supra-proportionality, and runaway accumulation bounds.
- Organ clearance, binding invariants, PBPK, and enzyme-inhibition DDIs (Modules 7–11): well-stirred versus parallel-tube hepatic extraction ($Q_H$, $f_u$, $CL_{\mathrm{int}}$, $E_H$, $F_H$), renal glomerular filtration, active tubular secretion, and Henderson–Hasselbalch pH-dependent reabsorption, plasma protein binding ($f_u$), Gillette volume-of-distribution scaling, tissue partitioning ($K_p$, $K_{p,uu}$), unbound exposure invariants under binding displacement, multi-organ PBPK perfusion- versus permeability-limited mass balance, CYP/UGT enzyme kinetics, reversible competitive inhibition ($[I]_u/K_i$, $f_m$ ceiling), mechanism-based inactivation ($k_{\mathrm{inact}}$, $K_I$, $k_{\mathrm{deg}}$), and replicate microsomal inhibition CSV reconciliation (`labs/cyp-inhibition-replicates-synthetic.csv`).
- Quantitative pharmacodynamics, scaling, identifiability, IVIVE, and integrative dossier audit (Modules 12–16): direct Hill $E_{\max}$ sigmoidicity, operational receptor reserve, competitive Schild analysis ($pA_2$, $K_B$), effect-compartment ($k_{e0}$) and indirect-response ($k_{\mathrm{in}}$, $k_{\mathrm{out}}$) hysteresis loops, synthetic preclinical allometric scaling ($a W^b$), local elasticity sensitivity, Fisher information collinearity and structural non-identifiability, microsomal/hepatocyte IVIVE with incubation binding ($f_{u,\mathrm{inc}}$), unbound off-target safety margins, and four-gate integrative synthetic ADME/Tox screening (`labs/adme-tox-dossier-synthetic.csv`).

## Non-overlap with sibling courses

- **Pharmacology (`pharmacology`):** Introduces receptor classes, neurotransmitter/autonomic drug mechanisms, and foundational single-compartment dose–response concepts. This course extends into full quantitative multi-compartment ODEs, model-independent NCA, hepatic/renal/PBPK organ mass balance, mechanism-based DDI dynamics, hysteresis, Fisher identifiability, and quantitative IVIVE.
- **Biochemistry (`biochemistry`) and Medicinal Chemistry (`medicinal-chemistry`):** Establish enzyme catalytic mechanisms, metabolic pathways, ionization ($pK_a$), lipophilicity, and structural soft spots. This course couples those molecular properties into whole-organ extraction models, unbound distribution invariants, CYP/UGT $f_m$-weighted drug–drug interaction ceilings, and synthetic multi-gate exposure–margin triage.
- **Differential Equations (`differential-equations`) and Nanomedicine (`nanomedicine`):** Differential Equations provides general linear/nonlinear ODE and eigenvalue machinery; Nanomedicine focuses on nanoscale carrier physics (DLVO, PEG brush, EPR, endosomal escape). This course specializes coupled ODEs, trapezoidal numerical quadrature, and parameter identifiability to small-molecule and probe PK/PD and ADME/Tox systems modeling.

## Scope comparison against link-only comparators

| Comparator (link-only) | Covered in this package | Shallow or bounded here | Explicitly out of scope |
| --- | --- | --- | --- |
| MIT OCW 20.320 (`sppk-mit-20-320`) | Equilibrium receptor–ligand binding, Hill cooperativity, competitive antagonism, enzyme inhibition, coupled ODE kinetic balances, sensitivity analysis | Single-receptor operational and minimal indirect-response motifs rather than full multi-pathway signaling networks | Clinical pathway interventions, wet-lab cell-signaling assay SOPs, proprietary experimental datasets |
| MIT OCW 20.430J (`sppk-mit-20-430j`) | Macroscopic organ mass-balance conservation, perfusion- versus permeability-limited exchange, capillary/tissue partitioning, clearance scaling | Lumped well-stirred, parallel-tube, and minimal multi-organ PBPK ODEs rather than 3D continuum PDE organ dispersion | Spatial CFD microvascular flow solvers, clinical perfusion imaging, human surgical/infusion protocols |
| NIST BBD (`sppk-nist-bbd`) | Quantitative assay-data verification, replicate CSV mean reconciliation, non-identifiability diagnostics, dimensional and unit discipline | Synthetic-original bench CSV tables with fixed replicate counts rather than full metrological uncertainty budgets | Accredited bioanalytical LC-MS/MS method validation, clinical reference-material certification, GLP/CLIA audits |

## Explicitly excluded or deferred scope

- Human clinical dosing schedules, patient-specific pharmacokinetic consultations, therapeutic drug monitoring (TDM) clinical targets, and medical or prescribing advice.
- Regulatory approval pathways, GLP toxicology submission checklists, FDA/EMA IND/NDA/BLA filing guidance, and pharmaceutical commercialization claims.
- Wet-lab animal dosing, human-subject clinical pharmacology trials, radioactive mass-balance handling, bioanalytical LC-MS/MS laboratory SOPs, and biological tissue preparation procedures.
- Full stochastic nonlinear mixed-effects population PK (PopPK) estimation, whole-body 3D PDE organ dispersion solvers, and proprietary QSP software licenses.
- Summative graded examinations, protected assessment keys, university academic credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All three link-only references and comparators in `content/sources/registry.json` (`sppk-mit-20-320`, `sppk-mit-20-430j`, and `sppk-nist-bbd`) were URL-checked on 2026-12-29 (`link-only-reference`). No external prose, syllabus excerpts, problem sets, figures, or clinical/patient datasets were imported or treated as course-equivalent.

## Prerequisite alignment

Builds directly on Pharmacology (`pharmacology`), Biochemistry (`biochemistry`), Differential Equations (`differential-equations`), and Medicinal Chemistry (`medicinal-chemistry`), with Statistics (`statistics`), Human Physiology for Engineers (`physiology`), and Organic Chemistry (`organic-chemistry`) recommended for complementary statistical estimation, organ physiology, and chemical-reactivity context. This package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all materials remain strictly computational, `synthetic-original`, unreviewed, formative-only, non-clinical, and non-regulatory with zero human clinical dosing schedules.
