# Project Guide: Synthetic Quality-System Audit

**Status:** Optional, ungraded, self-assessment project guide. It uses only synthetic records, synthetic calculations and arithmetic. It does not require, authorize or simulate physical wet-lab execution, does not establish regulatory compliance or laboratory competency, and confers no certification, accreditation or legal advice.

This guide supports a zero-point project in which you audit a synthetic laboratory quality system across records, SOPs, equipment, QC, deviations, CAPA and competency evidence. The project is deliberately dry-lab: you receive tables, not a bench. You will build an evidence inventory, calculate completeness and screening results, identify unresolved gaps and write a bounded evidence-only audit conclusion. Companion study notes accompany this guide in the package file `modules/14-integrated-quality-system-audit.md` (Module 14: Integrated Quality-System Audit).

## Project deliverables

1. A calculation workbook or notebook that shows every formula, substitution and unit.
2. A completed evidence inventory for the synthetic sources in `labs/record-integrity-log-synthetic.csv`, `labs/equipment-calibration-log-synthetic.csv`, `labs/qc-run-results-synthetic.csv` and `labs/competency-training-matrix-synthetic.csv`.
3. A completed rehearsal table for the two rehearsal candidates in `assignments/quality-audit-rehearsal.csv`.
4. A completed screening table for the four project candidates in `assignments/quality-audit-candidates.csv`.
5. A short evidence-only audit memo that states decisions, gaps, uncertainty and what the audit cannot establish.

The project is self-assessed against the five milestones below. Each milestone has zero points and is not a grade. Use the rubric criteria as a checklist, not as a substitute for qualified review.

## Milestone M1: Build the evidence inventory

Load the four synthetic tables and compute, for each record, the quantities asked in the lessons: record elapsed time and completeness, calibration due dates and overdue days, QC mean, standard deviation and z-scores, and competency weighted scores and file completeness. Preserve missing values; do not silently impute them. Record the formula, unit and rounding rule for each quantity.

The inventory should produce one row per evidence item with a status of present, gap or indeterminate. A missing value produces an indeterminate status rather than a pass. An item with an unresolved result-affecting issue should be listed before a documentation gap.

## Milestone M2: Reconcile the rehearsal candidates

Use `assignments/quality-audit-rehearsal.csv` and the separate worked example to reproduce the decisions for R1 and R2. Compare your arithmetic with the worked example and explain any difference. Report each screen separately; do not collapse the result into a single score.

The rehearsal is designed to show that a candidate can have high evidence completeness while failing controls, open deviations, CAPA or evidence thresholds. The worked example is a check on your pipeline, not an answer key to be copied.

## Milestone M3: Screen the project candidates

Use `assignments/quality-audit-candidates.csv` to evaluate P1 through P4 against the acceptance windows below. For each candidate, state the first screen that fails and whether the failure is critical (equipment, open major deviation, control or competency) or non-critical (a documentation completeness target).

| Screen | Synthetic acceptance window |
| --- | --- |
| Record completeness | at least 90% |
| SOP effective and current | yes |
| Equipment calibrated | yes |
| QC batch accepted | yes |
| Open major deviation | none |
| CAPA effectiveness verified | yes |
| Competency current | yes |
| Evidence completeness | at least 90% |

These windows are teaching choices. They are not CLIA, CAPA, GLP, ISO 15189 or local quality-system acceptance criteria.

## Milestone M4: Sensitivity and uncertainty

Vary the record completeness, evidence items present, calibration overlap and competency scores within plausible ranges. Identify which candidate decisions flip and at what threshold. Explain which measures are correlated and which are independent. A candidate that passes only at the edge of a window should be reported as marginal, with the dominant uncertainty named.

For independent uncertainty terms, combine them in quadrature:

$$
u_c = \sqrt{u_1^2 + u_2^2 + \cdots + u_n^2}.
$$

If record completeness has a 5% relative uncertainty and evidence completeness has a 10% relative uncertainty, the combined relative uncertainty for independent terms is the quadrature form, $u_c = \sqrt{u_1^2 + u_2^2}$, and you should state whether the decision changes when uncertainty is included.

## Milestone M5: Write the bounded audit memo

Write a memo of roughly 600 to 900 words. For each candidate, state the decision (release, restrict, hold or rework), the evidence, the failed screen if any, the uncertainty and the record items that must be preserved. End with a paragraph on what the audit cannot establish: it cannot prove that a physical assay was performed, that a real sample was handled correctly, that a laboratory complies with CLIA or GLP, or that a clinical result is valid.

## Fully worked example

The file `assignments/quality-audit-worked-example.md` reproduces the rehearsal arithmetic and the candidate screens. It is a separate check, not a substitute for your own calculations. If your result differs, find the first divergent line before changing the conclusion.

## Limits

This guide is a synthetic, dry-lab self-assessment. It does not establish physical laboratory competency, regulatory compliance, accreditation or legal advice, does not authorize wet-lab or clinical work, and does not validate any instrument, reagent, SOP, method or result. The acceptance windows are teaching choices, not regulatory criteria.

## Project self-assessment milestones

The case studio contains five zero-point milestones (`:project-m1` through `:project-m5`) and one zero-point case self-check. They are formative checklists only. Completing them does not create a grade, a credential or a record of laboratory competence.
