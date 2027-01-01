# Engineering Design and Experimental Methods

**Maturity: partial. Version: 0.4.0.**

Quantitative engineering design methodology and experimental verification linking stakeholder needs framing, QFD weighting, Suh's Axiomatic Independence, Pugh controlled convergence, Pareto trade-offs, Buckingham $\Pi$ similitude scaling, GUM Type A/B uncertainty and correlated RSS propagation, Monte Carlo nonlinear error budgets, crossed Gage R&R measurement system analysis, $2^k$ full and $2^{k-p}$ fractional factorial DOE with aliasing/foldover, Response Surface Methodology (CCD and canonical stationary points), Taguchi robust parameter design and $S/N$ ratios, Shewhart SPC ($\bar{X}$–$R$, ARL, $C_p/C_{pk}$), Weibull reliability and Arrhenius accelerated testing, and multi-constraint prototype V&V audits across synthetic models.

## Prerequisites

Probability, Biostatistics & Experimental Design (`statistics`) and Programming and Numerical Methods (`programming`) are required planned prerequisites (`course_ids: ["statistics", "programming"]`), with Classical Mechanics (`physics-mechanics`) recommended (`recommended_course_ids: ["physics-mechanics"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Frame engineering needs using functional decomposition, QFD technical weighting, Suh's Axiomatic Independence/Information content, Pugh convergence, weighted Pareto trade-offs, and Buckingham $\Pi$ dimensional similitude.
- Propagate measurement and tolerance uncertainty using GUM Type A/B distributions, correlated RSS sensitivity coefficients, Welch–Satterthwaite degrees of freedom, second-order nonlinear bias, and Monte Carlo precision bounds.
- Evaluate measurement system adequacy using crossed Gage R&R variance decomposition ($\%GRR$, $\% \text{Tol}$, and distinct categories $ndc$) and monitor process stability and capability ($\bar{X}$–$R$, ARL, $C_p$, $C_{pk}$).
- Design and analyze two-level full factorials ($2^k$), fractional factorials ($2^{k-p}$) with defining relations and foldover de-aliasing, Central Composite Response Surfaces, and Taguchi robust parameter $S/N$ arrays alongside Weibull reliability and Arrhenius testing.
- Reconcile synthetic Gage R&R, $2^k$ factorial contrast, and Weibull survival traces while preserving blank unrecorded channels and non-independent calibration block provenance.
- Synthesize coupled design-utility, metrology, capability, and reliability constraints across synthetic prototype V&V candidates and separate experimental identifiability from clinical, regulatory, or commercial claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Engineering Needs Framing, Functional Decomposition, Axiomatic Independence, and QFD Weighting](modules/01-needs-framing-functional-decomposition.md) | 7 | 5 |
| 2 | [Concept Generation, Pugh Controlled Convergence, Weighted Decision Matrices, and Pareto Trade-Offs](modules/02-concept-selection-pugh-tradeoffs.md) | 7 | 5 |
| 3 | [Dimensional Analysis, Buckingham Pi-Theorem, Similitude Scaling, and Prototype Distortion](modules/03-dimensional-scaling-similitude-prototyping.md) | 7 | 5 |
| 4 | [GUM Measurement Uncertainty: Type A/B Components, Sensitivity Coefficients, and Correlated RSS Propagation](modules/04-measurement-uncertainty-gum-rss.md) | 7 | 5 |
| 5 | [Monte Carlo Uncertainty Propagation, Nonlinear Bias, and First-Order vs. Second-Order Error Budgets](modules/05-monte-carlo-tolerance-uncertainty-propagation.md) | 8 | 5 |
| 6 | [Measurement System Analysis (MSA): Crossed Gage R&R, Precision-to-Tolerance, and Discrimination Ratio](modules/06-measurement-system-analysis-gage-rr.md) | 8 | 5 |
| 7 | [Two-Level Full Factorial Designs (2^k): Yates Contrasts, Main Effects, Interactions, and ANOVA](modules/07-two-level-full-factorial-doe.md) | 7 | 5 |
| 8 | [Fractional Factorial Designs (2^{k-p}): Defining Relations, Generators, Aliasing, and Resolution](modules/08-fractional-factorials-confounding-aliasing.md) | 7 | 5 |
| 9 | [Response Surface Methodology (RSM): Steepest Ascent, Central Composite Designs, and Canonical Optimization](modules/09-response-surface-ccd-steepest-ascent.md) | 7 | 5 |
| 10 | [Taguchi Robust Parameter Design: Quality Loss Functions, Orthogonal Arrays, and Signal-to-Noise Ratios](modules/10-taguchi-robust-design-sn-ratios.md) | 8 | 5 |
| 11 | [Statistical Process Control (SPC): Shewhart Xbar-R/s Charts, ARL, and Process Capability (Cp, Cpk)](modules/11-statistical-process-control-capability.md) | 8 | 5 |
| 12 | [Reliability Engineering: Weibull Hazard Scaling, Redundancy, FMEA RPN, and Accelerated Life Testing](modules/12-reliability-weibull-fmea-testing.md); [Virtual Lab: Synthetic 2^3 Factorial, Gage R&R, and Weibull-Test Trace Reconciliation](labs/experimental-doe-msa-lab.md) | 14 | 9 |
| 13 | [Coupled Design-Metrology-Reliability Multi-Constraint Trade-Offs and Experimental Protocol Rigor](modules/13-coupled-design-metrology-reliability-tradeoffs.md); [Prototype Verification & Validation (V&V) Audit Project Guide (Optional, Ungraded)](assignments/prototype-vv-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Design, DOE, Uncertainty, and Reliability Audit](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Experimental Confounding, Aliasing, and Variance-Component Identifiability](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version `0.4.0`): 17 modules/lessons, 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, including 2 symbolic and 2 interactive graph items added in 0.3.0, 12 derivation-level v0.2.0 numeric items, and 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV factorial/Gage R&R/Weibull virtual lab (`labs/experimental-doe-msa-lab.md`), 1 optional prototype V&V audit project guide (`assignments/prototype-vv-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit or professional-engineering (PE) certification.

## Scope exclusions and limitations

All prototypes, QFD weights, variance components, factorial responses, capability indices, and Weibull parameters are original synthetic teaching models. Clinical trials or human-subject protocols, FDA/EMA/medical-device regulatory approval pathways, human dosing calculations, and commercial product launch or pricing decisions are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.007, 2.008, 2.830J, 16.881, ESD.33, 16.842) and public technical references (NIST TN 1297, NIST/SEMATECH e-Handbook of Statistical Methods sections MPC, PRI, PMC, APR, and Engineering LibreTexts) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
