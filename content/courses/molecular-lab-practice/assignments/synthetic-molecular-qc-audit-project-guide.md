# Project Guide: Synthetic Molecular Workflow Audit

**Status:** Optional, ungraded, self-assessment project guide. It uses only synthetic samples, synthetic measurements and arithmetic. It does not require, authorize or simulate physical wet-lab execution, it does not establish laboratory competency, and it confers no certification or accreditation.

This guide supports a zero-point project in which you audit a synthetic molecular workflow from sample to recorded result. The project is deliberately dry-lab: you receive tables of measurements, not a bench. You will calculate the quantities that a laboratory would record, apply explicit acceptance windows, identify the limiting observation and write a bounded release decision. The point is to rehearse the evidence chain that connects extraction, quantitation, amplification, library preparation, sequencing and records.

## Project deliverables

1. A calculation workbook or notebook that shows every formula, substitution and unit.
2. A completed rehearsal table for the two rehearsal candidates.
3. A completed screening table for the four project candidates.
4. A short audit memo that states the decision for each candidate, the evidence for it and the remaining uncertainty.
5. A records check that lists the raw data, metadata and deviations you would require in a real laboratory.

The project is self-assessed against the five milestones below. Each milestone has zero points and is not a grade. Use the rubric criteria as a checklist, not as a substitute for subject-matter review.

## Milestone M1: Build the audit pipeline

Load the four synthetic tables and compute, for each sample, the ultraviolet concentration, total yield, $A_{260}/A_{280}$, $A_{260}/A_{230}$, the fluorometric agreement and the qPCR efficiency. Preserve missing values; do not silently impute them. Record the formula, unit and rounding rule for each quantity.

The audit pipeline should produce one row per sample with a status for each screen. A missing value should produce an "indeterminate" status, not a pass. A sample with a failed identity or control check should be stopped before the analytical screens.

## Milestone M2: Reconcile the rehearsal candidates

Use `assignments/molecular-audit-rehearsal.csv` and the separate worked example to reproduce the decisions for R1 and R2. Compare your arithmetic with the worked example and explain any difference. Report each screen separately; do not collapse the result into a single score.

The rehearsal is designed to show that a candidate can pass yield and purity while failing a control or coverage screen. The worked example is a check on your pipeline, not an answer key to be copied.

## Milestone M3: Screen the project candidates

Use `assignments/molecular-audit-candidates.csv` to evaluate P1–P4 against the acceptance windows in the table below. For each candidate, state the first screen that fails and whether the failure is critical (identity, control or contamination) or non-critical (a measurement outside a target window).

| Screen | Synthetic acceptance window |
| --- | --- |
| UV concentration | 150–400 ng/µL |
| Total yield | at least 5 µg |
| $A_{260}/A_{280}$ | 1.75–1.95 |
| $A_{260}/A_{230}$ | at least 1.8 |
| qPCR efficiency | 90–110% |
| No-template control | no amplification |
| Library molarity | at least 20 nM |
| Planned coverage | at least 1.0× |

These windows are teaching choices. They are not CLSI, CAP, CLIA, ISO or manufacturer acceptance criteria.

## Milestone M4: Sensitivity and uncertainty

Vary the UV concentration, the dilution factor, the qPCR efficiency and the library molarity within plausible ranges. Identify which candidate decisions flip and at what threshold. Explain which measurements are correlated and which are independent. A candidate that passes only at the edge of a window should be reported as marginal, with the dominant uncertainty named.

For independent uncertainty terms, combine them in quadrature:

$$
u_c = \sqrt{u_1^2 + u_2^2 + \cdots + u_n^2}.
$$

Propagate at least one uncertainty into the final decision. If the concentration has a 5% relative uncertainty and the library molarity has a 10% relative uncertainty, the combined uncertainty is not the simple sum; use the quadrature form for independent terms, $u_c = \sqrt{u_1^2 + u_2^2 + \cdots}$. State whether the decision changes when the uncertainty is included.

## Milestone M5: Write the bounded audit memo

Write a memo of roughly 600–900 words. For each candidate, state the decision (release, restrict, rework or reject), the evidence, the failed screen if any, the uncertainty and the record items that must be preserved. End with a short paragraph on what the audit cannot establish: it cannot prove that a physical assay was performed, that a real sample was handled correctly or that a clinical result is valid.

## Fully worked example

The worked example file `assignments/molecular-audit-worked-example.md` reproduces the rehearsal arithmetic and the candidate screens. It is a separate check, not a substitute for your own calculations. If your result differs, find the first divergent line before changing the conclusion.

## Limits

This guide is a synthetic, dry-lab self-assessment. It does not establish physical laboratory competency, does not authorize wet-lab work, and does not validate any instrument, reagent, method or clinical result. The acceptance windows are teaching choices, not regulatory criteria.

## Project self-assessment milestones

The case studio contains five zero-point milestones (`:project-m1` through `:project-m5`) and one zero-point case self-check. They are formative checklists only. Completing them does not create a grade, a credential or a record of laboratory competence.
