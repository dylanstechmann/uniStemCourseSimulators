# Probability, Biostatistics & Experimental Design review handoff

This handoff targets Statistics package version 0.9.1. The [current review snapshot](STATISTICS_REVIEW_SNAPSHOT.md) identifies the exact public files. The course remains partial, unreviewed and formative-only; no reviewer or approval is recorded.

## Current 0.9.1 correlated-record practice scope (2026-11-29)

- Review the two new lesson-9 items: `statistics-9:reused-records` (single choice) and `statistics-9:pooled-reporting` (multiple select). Confirm that reused scenario templates and shared random draws are treated as correlated records, not independent replicates, and that pooled standard errors and Wilson intervals are rejected as precision summaries.
- Confirm lesson 9 and its practice assessment now list nine items (assessment 11 points) and that no numeric answer key, tolerance or existing item changed. This is same-agent authoring verification, not independent statistical review.


## Previous 0.9.0 binary-outcome and evaluation scope (2026-11-28)

- Review lessons 28 and 29 in their scheduled weeks 9 and 13: logistic binary-outcome likelihood, score/Hessian and one Newton update; complete separation; empirical ROC vertices and tie handling; pair-credit AUC; threshold-specific TPR/FPR/PPV; calibration versus discrimination; held-out, grouped-unit and scenario-transfer limits.
- Independently recompute the six-row logistic example, including the initial log-likelihood −4.159, score and information, updated coefficients, increased log-likelihood −3.880 and one-step odds ratio 1.725. Check that no finite maximizer is claimed for the separated example.
- Recompute the eight-row ROC example from raw scores and labels: 11.5 pair credits over 16 pairs, AUC 23/32 = 0.71875, reversed AUC 9/32, and the 0.8-threshold TPR 0.5, FPR 0.25 and PPV 2/3. The focused test also exercises the real grader for every new numeric and reordered single-choice key and rejects incorrect alternatives; this remains same-agent arithmetic and grading verification, not independent statistical review.
- Confirm all 24 items and eight cards remain public formative practice, the observations are synthetic, and held-out discrimination does not establish calibration, clinical validity, transportability or a universally optimal threshold. Model fitting workflows, broader validation designs, prose/code/report scoring, measured workload and qualified review remain open.

The sections below retain earlier review evidence and targets as historical material; the current 0.9.1 snapshot and scope above govern this handoff.

## Historical review scope through 0.7.0

- Review the 14-week proposal, objective and outcome mappings, prerequisites, and the placement of finite- and continuous-prior updating in week 13.
- Independently recalculate the Beta(2,2) to Beta(10,4) update, the posterior mean and mode, the uniform-prior sensitivity comparison, and the Beta–Binomial probability for two successes in three future trials.
- Check that the future-count calculation integrates parameter uncertainty, and examine the common-rate, conditional-independence and prior assumptions against likely biological and engineering examples.
- Recalculate representative confidence interval, hypothesis-testing, power, regression, resampling, time-to-event and nested-design examples.
- Review the synthetic pilot and inactive protocol project for ethical boundaries, feasible workload, accessible alternatives and separation of a plan from an observed result.

## Historical author-side evidence and its limits

At that historical snapshot, the repository content validator passed for 25 packages, 421 lessons, 2,618 questions, 1,449 cards and 25 cases with zero errors or explicit depth warnings. The Beta–Binomial arithmetic was independently recalculated: the posterior is Beta(10,4), its mean is 5/7, the exact two-of-three predictive probability is 11/28, and a uniform-prior comparison gives Beta(9,3) with mean 0.75. The package digest matched that historical snapshot. No test suite was run for 0.4.7. These checks do not establish independent statistical review, research-ethics approval, learner understanding, accessible usability, measured workload or course equivalence. The project is unscheduled, ungraded and collects no data.

## Review record to complete only after review

After an actual review, record reviewer qualifications, date, exact package version and archive digest, artifacts examined, specific findings and disposition. Keep separate judgments for statistical correctness, study-design quality, assessment, ethics, accessibility, workload and release. Do not treat a passing validator or matching hash as approval.

## Historical open project route (2026-10-22)

The guide, separate worked example, rehearsal and five private milestone self-checks made the existing project usable as ungraded practice. [The route regression tests](../tests/content/test_remaining_course_project_routes.py) independently recalculate every new numeric field and exercise the backend grader, including exact counts and continuous-quantity precision. Review the written explanation, evidence limits and proposed workload independently; automated arithmetic is not subject review. Historical snapshot evidence remains preserved.

## Historical 0.6.0 joint-law/likelihood/regression target (2026-10-22)

The historical 0.6.0 target added four foundations,four reports and twenty-four checkpoints/cards. Check triangular support/marginals/conditional moments,total variance and zero-covariance dependence; event/censored exposure,score,curvature and open-domain supremum; known-variance normal completion of the square and shared future covariance; full-rank regression,residualization,reduced slope,residual degrees of freedom and mean-versus-new prediction. Verify exact binomial coverage,all-failure resampling,central-tail conventions and inclusive sharp-null allocation counts. All inputs are synthetic; independent-unit/design assumptions remain explicit. Code/proofs/reports,broader theory,empirical validity,workload and qualified review remain open. The current 0.9.0 snapshot and scope above supersede this historical target.

## Historical 0.7.0 second-comparator target (2026-10-31)

The historical 0.7.0 target added two readings after a comparison with the University of South Carolina STAT 205 (Fall 2011) schedule: categorical outcomes in week 5 and one-way ANOVA in week 6, with 20 items and eight cards. Recalculate the 2 × 2 measures (RR 0.50, OR 0.286 with interval 0.113–0.721), χ² = 7.27, the Fisher probabilities (0.0196 point, 0.0406 two-sided), the Simpson's-paradox strata and the Mantel–Haenszel odds ratio 1.45, and the ANOVA table (SS_B 300, SS_W 104, F 21.6, η² 0.743) with the Bonferroni-adjusted comparisons. The [package test](../tests/content/test_statistics_categorical_and_anova_lessons.py) recomputes these; it is a same-AI check, not review. Logistic regression and ROC curves were absent at that 0.7.0 snapshot; current 0.9.0 lessons 28 and 29 now supply the bounded instruction described above.
