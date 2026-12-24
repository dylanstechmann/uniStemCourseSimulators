# Scope Crosswalk

## Included quantitative scope

- Supervised learning, population vs. empirical risk minimization, Bayes risk, and ordinary least-squares normal equations.
- Bias-variance decomposition, SVD spectral shrinkage, effective degrees of freedom, ridge regression, and LASSO soft-thresholding.
- Convexity, $L$-smoothness, $\mu$-strong convexity, gradient descent step-size conditioning ($\eta < 2/L$), quadratic contraction rates, and mini-batch SGD variance floors.
- Binary logistic regression, multiclass softmax classifiers, cross-entropy convexity, log-odds interpretation, and separability regularization.
- Confusion-matrix rates under severe class imbalance, precision-recall vs. ROC behavior, $F_\beta$ harmonic weighting, Bayes-optimal cost-sensitive thresholds, and prior-odds shift correction.
- Proper scoring rules (Brier score and Murphy decomposition, NLL), Expected Calibration Error (ECE), post-hoc temperature scaling, aleatoric vs. epistemic uncertainty, and split conformal coverage.
- Feedforward neural network forward/backward propagation, chain-rule adjoints, vanishing/exploding gradient conditioning, and Xavier/Glorot vs. He variance-preserving initialization.
- 2D convolutional feature-map geometry, parameter sharing, receptive-field recurrences, and microscopy semantic segmentation overlap metrics (IoU/Dice and soft Dice loss).
- Gaussian process regression priors, RBF and Matérn covariance kernels, exact conditional posterior mean and variance, positive-definiteness guards, and Type-II marginal likelihood.
- Bayesian optimization acquisition functions (UCB, Probability of Improvement, closed-form Expected Improvement) for Design-Build-Test-Learn (DBTL) autonomous assay loops.
- Permutation- and Euclidean-invariant molecular/materials representations, Morgan/ECFP Tanimoto kernels, message-passing graph neural networks, scaffold splitting, and Mahalanobis applicability domains.
- Pool-based batch active learning, rank-1 GP variance updates, Kriging Believer heuristics, BALD epistemic disagreement, and economic experimental stopping budgets ($\mathrm{BCR}_{\mathrm{stop}}$).
- Dataset leakage audits (preprocessing, group/scaffold, target, adaptive tuning), covariate/label/concept distribution shift, importance-weighted effective sample size, Population Stability Index (PSI), and spurious shortcut failure analysis.
- Synthetic DBTL/calibration/shift virtual lab, optional five-link capstone screening audit, coupled sensitivity synthesis, and GP kernel-noise-prior model-identifiability case analysis.

## Explicitly excluded or deferred scope

- Autonomous physical-actuator authorization, robotic liquid-handler or synthesis-platform firmware control, and physical wet-lab safety procedures.
- Clinical decision support, diagnostic triage, patient risk scoring, pharmaceutical efficacy/toxicity claims, and regulatory approval or compliance submissions.
- Distributed GPU cluster engineering, large-scale foundation-model pretraining, proprietary molecular docking pipelines, and real benchmark dataset redistribution.
- Summative graded examinations, protected assessment keys, academically accredited university credit, and formal human subject-matter review.

## Comparator read-status honesty

Link-only comparators and references (`mlas-mit-6-036`, `mlas-mit-6-867`, `mlas-mit-6-867-syllabus`, `mlas-mit-18-065`, `mlas-nist-ai-rmf`, `mlas-scikit-docs`) had their live URLs checked on 2026-12-24 (`read_status=url-checked-not-imported`) in `content/sources/registry.json`. Zero external prose, figures, problem statements, code, or datasets were copied, adapted, or treated as equivalent.

## Prerequisite alignment

Assumes Python programming (`programming`), matrix decompositions and positive definiteness (`linear-algebra`), probability distributions and inference (`statistics`), and multivariable gradients and Hessians (`calculus-3`), with `numerical-methods` and `autonomous-labs-automation` recommended for numerical linear algebra conditioning and laboratory automation context.
