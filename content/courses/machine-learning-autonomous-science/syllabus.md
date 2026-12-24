# Machine Learning, Optimization & Active Experimentation for Science & Labs

Version: 0.2.0.

## Course description

First-principles machine learning, convex optimization, probabilistic calibration, and active experimentation for scientific discovery and autonomous laboratory loops. Links empirical risk minimization, bias-variance decomposition and ridge/LASSO regularization, gradient descent step-size conditioning ($\eta < 2/L$) and SGD variance, logistic and softmax classifiers, precision-recall and cost-sensitive thresholding under severe class imbalance, probability calibration (Brier score, ECE) and conformal/epistemic uncertainty quantification, feedforward neural network backpropagation and initialization, convolutional feature maps and semantic segmentation metrics (IoU/Dice) for microscopy phenotyping, Gaussian process covariance kernels and posterior variance, Bayesian optimization acquisition functions (UCB, Expected Improvement) for Design-Build-Test-Learn (DBTL) loops, molecular/materials property surrogates, batch active learning and stopping budgets, dataset leakage and distribution-shift failure audits, a synthetic DBTL/calibration virtual lab, and an integrative surrogate-calibration-budget capstone audit and model-identifiability case analysis. Original, unreviewed, and formative-only.

## Status and scope

This is an original, AI-assisted, unreviewed, formative-only package. It is a partial course package (`maturity: partial`) and provides no university credit, degree, certificate, or semester equivalency. All datasets and numeric examples are `synthetic-original`; all third-party references and comparators are strictly link-only. It does not authorize autonomous physical-actuator control, robotic wet-lab execution, chemical synthesis safety clearance, clinical decision support, or regulatory approval.

## Prerequisites

Programming, Linear Algebra, Statistics, and Calculus 3; recommended Numerical Methods and Autonomous Labs & Automation.

## 14-week schedule

| Week | Topics | Lessons | Assessments |
|---|---|---|---|
| 1 | Supervised learning & empirical risk minimization | Supervised Learning & Empirical Risk Minimization | machine-learning-autonomous-science-1-practice |
| 2 | Bias-variance decomposition, ridge & LASSO regularization | Bias-Variance Decomposition, Ridge & LASSO Regularization | machine-learning-autonomous-science-2-practice |
| 3 | Convex optimization, gradient descent conditioning & SGD variance | Convex Optimization, Gradient Descent Conditioning & SGD Variance | machine-learning-autonomous-science-3-practice |
| 4 | Logistic & softmax probabilistic classifiers | Logistic & Softmax Probabilistic Classifiers | machine-learning-autonomous-science-4-practice |
| 5 | Precision-recall, F-scores & thresholding under severe class imbalance | Precision-Recall, F-Scores & Thresholding Under Severe Class Imbalance | machine-learning-autonomous-science-5-practice |
| 6 | Probability calibration (Brier score, ECE) & uncertainty quantification | Probability Calibration (Brier Score, ECE) & Uncertainty Quantification | machine-learning-autonomous-science-6-practice |
| 7 | Feedforward neural networks, backpropagation & gradient conditioning | Feedforward Neural Networks, Backpropagation Chain Rule & Gradient Conditioning | machine-learning-autonomous-science-7-practice |
| 8 | Convolutional feature maps & microscopy semantic segmentation (IoU/Dice) | Convolutional Feature Maps & Semantic Segmentation Metrics (IoU/Dice) for Microscopy | machine-learning-autonomous-science-8-practice |
| 9 | Gaussian process regression, covariance kernels & posterior variance | Gaussian Process Regression, Covariance Kernels & Posterior Variance | machine-learning-autonomous-science-9-practice |
| 10 | Bayesian optimization acquisition functions (UCB, EI) for DBTL loops | Bayesian Optimization Acquisition Functions (UCB, Expected Improvement) for DBTL Loops | machine-learning-autonomous-science-10-practice |
| 11 | Molecular & materials property surrogate modeling | Molecular & Materials Property Surrogate Modeling | machine-learning-autonomous-science-11-practice |
| 12 | Active learning batch selection, stopping budgets & leakage/shift failure audits | Active Learning Batch Selection & Experimental Stopping Budgets; Dataset Leakage, Distribution Shift & Spurious-Correlation Failure Audits | machine-learning-autonomous-science-12-practice, machine-learning-autonomous-science-13-practice |
| 13 | Synthetic DBTL & calibration virtual lab plus capstone audit guide | Virtual Lab: Synthetic DBTL Bayesian Optimization, Calibration & Stopping Audit; Capstone Project Guide: Synthetic DBTL Surrogate, Calibration & Stopping-Budget Audit | machine-learning-autonomous-science-14-lab, machine-learning-autonomous-science-project-rehearsal-practice |
| 14 | Cumulative surrogate-DBTL synthesis, kernel-noise identifiability & capstone case | Cumulative Synthesis: Coupled Surrogate-Calibration-Acquisition-Budget Chains; Case Analysis: Model Discrimination & Kernel-Noise-Prior Identifiability | machine-learning-autonomous-science-16-practice, machine-learning-autonomous-science-17-practice, machine-learning-autonomous-science-integrative-project, machine-learning-autonomous-science-case |

## Learning outcomes

- **machine-learning-autonomous-science-outcome-1** (analyze): Formulate supervised learning problems as empirical risk minimization, decompose generalization error into bias, variance, and irreducible noise, and apply convex optimization conditioning ($\eta < 2/L$) and regularization (ridge/LASSO) to scientific datasets.
- **machine-learning-autonomous-science-outcome-2** (apply): Build and evaluate probabilistic classifiers (logistic/softmax), precision-recall trade-offs under severe class imbalance, and probability calibration metrics (Brier score, expected calibration error) alongside uncertainty quantification.
- **machine-learning-autonomous-science-outcome-3** (analyze): Derive and analyze feedforward neural-network backpropagation, gradient conditioning, convolutional feature-map geometry, and semantic segmentation overlap metrics (IoU/Dice) for synthetic microscopy phenotyping.
- **machine-learning-autonomous-science-outcome-4** (apply): Construct Gaussian process regression posteriors, kernel covariance models, Bayesian optimization acquisition functions (UCB, Expected Improvement), molecular/materials property surrogates, and batch active-learning stopping budgets for Design-Build-Test-Learn (DBTL) loops.
- **machine-learning-autonomous-science-outcome-5** (evaluate): Audit synthetic scientific ML pipelines for dataset leakage, covariate/plate distribution shift, spurious correlations, and calibration drift while preserving missing observations and invalid rows without silent imputation.
- **machine-learning-autonomous-science-outcome-6** (create): Design and audit a coupled synthetic DBTL surrogate, calibration, acquisition, and experimental-budget pipeline, separating algebraic screening and model identifiability from autonomous physical-actuator authorization or clinical decision support.

## Assessment and grading

All 19 assessments are formative or self-assessment (15 practice sets, 2 data-analysis practice sets covering the synthetic DBTL/calibration virtual lab and capstone rehearsal, 1 optional ungraded project self-check, and 1 ungraded case self-check). Public practice solutions appear after an attempt for self-study. There are no grades, deadlines, late penalties, or protected examination keys.

## Readings and synthetic resources

Each of the 17 lessons includes a substantial Markdown reading with full multi-line LaTeX derivations and worked examples, 6 to 9 public practice items (118 items total across numeric, deterministic seeded variants, AST-allowlisted symbolic rational-expression checks, fixed-axis interactive coordinate graphs, data-interpretation, structured, single-choice, and multiple-select formats), and 4 or 5 retrieval cards (80 total). Three synthetic CSV tables support the virtual lab (`labs/dbtl-bo-campaigns-synthetic.csv`, `labs/calibration-reliability-synthetic.csv`, `labs/shift-leakage-audit-synthetic.csv`), and two synthetic CSV tables plus a separate worked example support the optional capstone (`assignments/capstone-rehearsal.csv`, `assessment-specs/dbtl-audit-candidates.csv`, `assignments/capstone-worked-example.md`). Every CSV record is labeled `synthetic-original`.

## Library and accessibility notes

Equations are authored in LaTeX with plain-text interpretations. No third-party figures or datasets are imported. Accessibility review and assistive-technology verification of LaTeX equations and CSV tables are pending (`unreviewed`). Learners may inspect all CSV tables using any text editor, spreadsheet, or local Python environment.

## Sources and comparator access

All six comparator and reference entries are strictly link-only and registered in `content/sources/registry.json`: `mlas-mit-6-036`, `mlas-mit-6-867`, `mlas-mit-6-867-syllabus`, `mlas-mit-18-065`, `mlas-nist-ai-rmf`, and `mlas-scikit-docs`. URLs were checked live on 2026-12-24 (`read_status=url-checked-not-imported`). Link-only citations do not claim endorsement, sponsorship, licensing, or course equivalence, and zero external prose, figures, problems, or datasets were imported.
