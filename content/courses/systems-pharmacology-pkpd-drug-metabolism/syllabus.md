# Systems Pharmacology, PK/PD Modeling & ADME/Tox

Version: 0.2.0.

## Course description

First-principles quantitative systems pharmacology, pharmacokinetic/pharmacodynamic (PK/PD) modeling, and ADME/Tox analysis spanning linear one-compartment IV bolus mass balance ($CL$, $V_d$, $k_e$, $t_{1/2}$, $\mathrm{AUC}$), constant-rate IV infusions, loading versus maintenance scaling, and linear accumulation ratios ($R_{ac}$), first-order oral Bateman absorption, absolute bioavailability ($F = f_a F_G F_H$), and flip-flop kinetics, two-compartment bi-exponential distribution ($\alpha$, $\beta$, $V_{ss}$, $Q_{12}$, $V_\beta$), model-independent non-compartmental analysis (linear/log-linear trapezoidal $\mathrm{AUC}$, $\mathrm{AUMC}$, $\mathrm{MRT}$, $CL$, $V_{ss}$), saturable Michaelis–Menten elimination ($V_{\max}$, $K_m$) and dose-disproportionality, well-stirred versus parallel-tube hepatic extraction ($E_H$, $Q_H$, $f_u$, $CL_{\mathrm{int}}$), renal filtration, active tubular secretion, and pH-dependent reabsorption, plasma protein binding ($f_u$), tissue partitioning ($K_p$, $K_{p,uu}$), and unbound exposure invariants, multi-organ PBPK mass balance (perfusion versus permeability limits), CYP/UGT enzyme kinetics and reversible/mechanism-based drug–drug interactions ($[I]_u/K_i$, $k_{\mathrm{inact}}/K_I$), direct-effect Hill $E_{\max}$, operational receptor reserve, and Schild antagonism, indirect-response and effect-compartment hysteresis ($k_{e0}$, $k_{\mathrm{in}}$, $k_{\mathrm{out}}$), synthetic preclinical allometric scaling and Fisher identifiability analysis, quantitative microsomal/hepatocyte IVIVE, and an integrative multi-gate synthetic ADME/Tox design audit. Original, unreviewed, and formative-only.

## Status and scope

This package is part of a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is an original, unreviewed, formative-only partial course package (maturity: partial) and provides no university credit, academic equivalency, clinical certification, or HR credentialing. Every compound identifier (`Compound X-14`, `Probe L-08`, `Analogue K-22`, `Substrate S-05`, `Inhibitor M-19`, `Candidate D-40`, `Analogue Z-99`), parameter set, and CSV dataset is strictly `synthetic-original` computational teaching material; all third-party sources are link-only references or comparators. The course is strictly **computational, synthetic, non-clinical, and non-regulatory**: it contains zero human clinical dosing schedules, zero medical or prescribing advice, zero therapeutic drug monitoring protocols, zero FDA/EMA regulatory approval pathways, and zero commercialization claims.

## Prerequisites

Pharmacology (`pharmacology`), Biochemistry (`biochemistry`), Differential Equations (`differential-equations`), and Medicinal Chemistry (`medicinal-chemistry`); recommended Statistics (`statistics`), Physiology (`physiology`), and Organic Chemistry (`organic-chemistry`).

## 14-week schedule

| Week | Topics | Lessons | Assessments |
|---|---|---|---|
| 1 | Mass-balance compartmental kinetics & one-compartment IV bolus | Mass-Balance Compartmental Kinetics & One-Compartment IV Bolus | sppk-1-practice |
| 2 | Constant-rate IV infusion, loading vs maintenance & accumulation ratio | Constant-Rate IV Infusion, Loading vs Maintenance Scaling & Accumulation Ratio | sppk-2-practice |
| 3 | First-order oral absorption, Bateman equation, bioavailability & flip-flop | First-Order Oral Absorption, Bateman Equation, Bioavailability & Flip-Flop Kinetics | sppk-3-practice |
| 4 | Two-compartment distribution, bi-exponential decay, V_ss & Q_12 | Two-Compartment Distribution: Bi-Exponential Decay, V_ss & Q_12 | sppk-4-practice |
| 5 | Non-compartmental analysis: trapezoidal AUC, AUMC, MRT & replicate CSVs | Non-Compartmental Analysis: Trapezoidal AUC, AUMC, MRT & CL | sppk-5-practice |
| 6 | Saturable Michaelis–Menten elimination & dose-disproportionality | Saturable Michaelis–Menten Elimination & Dose-Disproportionality | sppk-6-practice |
| 7 | Hepatic well-stirred & parallel-tube extraction models | Hepatic Well-Stirred & Parallel-Tube Extraction Models | sppk-7-practice |
| 8 | Renal filtration, active secretion & pH-dependent tubular reabsorption | Renal Filtration, Active Secretion & pH-Dependent Tubular Reabsorption | sppk-8-practice |
| 9 | Plasma protein binding, tissue partitioning & unbound exposure invariants | Plasma Protein Binding, Tissue Partitioning & Unbound Exposure Invariants | sppk-9-practice |
| 10 | Physiologically based pharmacokinetic (PBPK) multi-organ mass balance | Physiologically Based Pharmacokinetic (PBPK) Multi-Organ Mass Balance | sppk-10-practice |
| 11 | CYP/UGT enzyme kinetics, reversible & mechanism-based DDIs | CYP/UGT Enzyme Kinetics, Reversible & Mechanism-Based DDIs | sppk-11-practice |
| 12 | Direct-effect pharmacodynamics: Hill E_max, receptor reserve & Schild | Direct-Effect Pharmacodynamics: Receptor Occupancy, Hill E_max & Schild Analysis | sppk-12-practice |
| 13 | Indirect-response hysteresis, allometric scaling & identifiability | Indirect-Response & Effect-Compartment Hysteresis (k_e0, k_in, k_out); Allometric Scaling, Sensitivity & Parameter Identifiability Analysis | sppk-13-practice, sppk-14-practice |
| 14 | Quantitative IVIVE, synthetic ADME/Tox triage & integrative design audit | Quantitative IVIVE & Synthetic ADME/Tox Margin Triage; Integrative Systems Pharmacology Design Audit (Synthetic Dossier) | sppk-15-practice, sppk-16-practice, sppk-project, sppk-case |

## Learning outcomes

- **sppk-outcome-1** (analyze): Formulate linear compartmental mass-balance pharmacokinetics across IV bolus, constant-rate infusion, multiple-dose accumulation, first-order oral Bateman absorption (including flip-flop regimes), and two-compartment bi-exponential distribution.
- **sppk-outcome-2** (apply): Compute model-independent non-compartmental exposure metrics (linear and log-linear trapezoidal AUC, AUMC, MRT, CL, V_ss) and analyze nonlinear Michaelis–Menten saturable elimination and dose-disproportionality.
- **sppk-outcome-3** (analyze): Quantify organ-level clearance mechanisms across well-stirred and parallel-tube hepatic extraction, renal filtration/secretion/pH-dependent reabsorption, plasma protein binding (f_u) and tissue partitioning (K_p, K_p,uu), and multi-organ PBPK perfusion- versus permeability-limited mass balance.
- **sppk-outcome-4** (analyze): Evaluate reversible ([I]_u/K_i) and mechanism-based (k_inact/K_I) CYP/UGT enzyme inhibition interactions and couple unbound exposure to direct Hill E_max / Schild receptor pharmacodynamics as well as indirect-response and effect-compartment hysteresis.
- **sppk-outcome-5** (evaluate): Perform synthetic preclinical allometric scaling, local sensitivity and Fisher identifiability diagnostics, quantitative microsomal/hepatocyte IVIVE, and synthetic ADME/Tox exposure-margin triage.
- **sppk-outcome-6** (create): Synthesize multi-organ PK, enzyme-inhibition fragility, PK/PD hysteresis, IVIVE scaling, and synthetic exposure-margin constraints into an integrative systems pharmacology design audit while strictly separating computational teaching models from human clinical dosing, medical advice, regulatory submissions, and academic credentialing.

## Assessment and grading

All 18 assessments are formative or self-assessment (13 practice sets, 3 data-analysis practice sets integrating synthetic CSV datasets and dossier audits, 1 optional ungraded Case Studio dossier milestone sequence, and 1 ungraded Case Studio identifiability/hysteresis self-check). Public practice solutions are released after an attempt for self-study. There are no summative grades, deadlines, late penalties, or protected exam keys.

## Readings and synthetic resources

Each of the 16 lessons provides a substantial original Markdown reading (exceeding 1,100 words) with multi-line KaTeX derivations, fully worked numerical examples, failure modes, and explicit teaching-model limitations, alongside 121 public practice items (spanning numeric, 18 deterministic seeded variant sets, 2 AST-allowlisted SymPy symbolic items, 2 fixed-axis coordinate-graph items, 2 CSV file-upload items, 16 data-interpretation items, 5 four-criterion structured items, 16 single-choice items, and 16 multiple-select items) and 80 retrieval cards (5 per lesson). Three synthetic CSV datasets live under `data/` (`data/nca-plasma-replicates-synthetic.csv`, `data/cyp-inhibition-replicates-synthetic.csv`, and `data/adme-tox-dossier-synthetic.csv`), with every row explicitly tagged `synthetic-original`.

## Library and accessibility notes

Equations are authored in LaTeX with plain-text interpretations. No third-party figures or diagrams are imported. Formal accessibility review and assistive-technology verification of LaTeX and tabular CSV summaries remain pending (`unreviewed`). Learners can inspect the synthetic CSV files in any plain-text editor, spreadsheet, or Python script.

## Sources and comparator access

All three third-party reference and comparator sources are strictly link-only and registered in `content/sources/registry.json`: `sppk-mit-20-320` (MIT OCW 20.320: Analysis of Biomolecular and Cellular Systems, Fall 2012), `sppk-mit-20-430j` (MIT OCW 20.430J: Fields, Forces, and Flows in Biological Systems, Fall 2015), and `sppk-nist-bbd` (NIST Biosystems and Biomaterials Division). Live URLs checked on 2026-12-29; reuse mode is `link-only-reference` with zero third-party prose, figures, problems, or patient datasets imported.
