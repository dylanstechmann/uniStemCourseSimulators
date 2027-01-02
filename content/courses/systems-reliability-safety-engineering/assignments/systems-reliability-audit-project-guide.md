# Project Guide: Synthetic Reliability, Availability and Safety Evidence Audit

**Status:** Optional, ungraded, self-assessment project guide. It uses only synthetic records, synthetic calculations and arithmetic. It does not require, authorize or simulate physical asset operation, does not establish certification, SIL assignment, PE review or regulatory compliance, and confers no operational release authorization.

This guide supports a zero-point project in which you audit a synthetic engineering system assurance package across reliability, availability, maintenance, FMEA, LOPA awareness, human reliability, spares and software evidence. The project is dry-lab: you receive tables, not an operating plant. You will build an evidence inventory, calculate completeness and screening results, identify unresolved gaps and write a bounded evidence-only conclusion.

## Project deliverables

1. A calculation workbook or notebook that shows every formula, substitution and unit.
2. A completed evidence inventory for `labs/failure-repair-log-synthetic.csv`, `labs/fmea-worksheet-synthetic.csv`, `labs/spares-demand-history-synthetic.csv` and `labs/assurance-evidence-register-synthetic.csv`.
3. A completed rehearsal table for the two rehearsal candidates in `assignments/reliability-audit-rehearsal.csv`.
4. A completed screening table for the four project candidates in `assignments/reliability-audit-candidates.csv`.
5. A short evidence-only audit memo that states decisions, gaps, uncertainty and what the audit cannot establish.

The project is self-assessed against the five milestones below. Each milestone has zero points and is not a grade. Use the rubric criteria as a checklist, not as a substitute for qualified engineering review.

## Milestone M1: Build the evidence inventory

Load the four synthetic tables and compute the quantities asked in the lessons: observed and censored failure counts, total operating hours, repair and downtime totals, FMEA risk priority numbers, spares demand totals and stockout periods, and assurance evidence status counts. Preserve missing values; do not silently impute them. Record the formula, unit and rounding rule for each quantity.

The inventory should produce one row per evidence item with a status of present, gap or indeterminate. A missing value produces an indeterminate status rather than a pass. An item with an unresolved reliability or safety concern should be listed before a documentation gap.

## Milestone M2: Reconcile the rehearsal candidates

Use `assignments/reliability-audit-rehearsal.csv` and the worked example in this guide to reproduce the decisions for R1 and R2. Compare your arithmetic with the worked example and explain any difference. Report each screen separately; do not collapse the result into a single score.

The rehearsal is designed to show that a candidate can have moderate evidence completeness while failing reliability, maintenance or software evidence screens. The worked example is a check on your pipeline, not an answer key to be copied.

## Milestone M3: Screen the project candidates

Use `assignments/reliability-audit-candidates.csv` to evaluate P1 through P4 against the acceptance windows below. For each candidate, state the first screen that fails and whether the failure is critical (reliability, safety, or open defeater) or non-critical (an evidence completeness target).

| Screen | Synthetic acceptance window |
| --- | --- |
| Evidence completeness | at least 85% |
| Reliability screen pass | yes |
| Safety screen pass | yes |
| Maintenance screen pass | yes |
| Spares screen pass | yes |
| Software evidence pass | yes |
| Open defeater | none |

These windows are teaching choices. They are not SIL, IEC 61508, IEC 61511, ISO 26262, PE or local safety-case acceptance criteria.

## Milestone M4: Sensitivity and uncertainty

Vary evidence items present, censoring assumptions, FMEA scores and spares demand means within plausible ranges. Identify which candidate decisions flip and at what threshold. Explain which measures are correlated and which are independent. A candidate that passes only at the edge of a window should be reported as marginal, with the dominant uncertainty named.

For independent relative uncertainty terms, combine them in quadrature:

$$
u_c = \sqrt{u_1^2 + u_2^2 + \cdots + u_n^2}.
$$

If evidence completeness has 5% relative uncertainty and a reliability estimate has 10% relative uncertainty, the combined relative uncertainty for independent terms is the quadrature form, and you should state whether the screening decision changes when uncertainty is included.

## Milestone M5: Write the bounded audit memo

Write a memo of roughly 600 to 900 words. For each candidate, state the screening outcome, the evidence, the failed screen if any, the uncertainty and the record items that must be preserved. End with a paragraph on what the audit cannot establish: it cannot prove that a real asset was tested, that a real system is reliable or safe, that any certification or SIL finding applies, or that operational release is authorized.

## Fully worked example

Rehearsal R1 has 15 of 16 evidence items present, giving $15/16 \times 100 = 93.75\%$, and passes all five screens with no open defeater. Rehearsal R2 has 12 of 16 present, giving $12/16 \times 100 = 75\%$, fails reliability, maintenance and software evidence, has an open defeater and fails the completeness window.

Candidate P1 has 18 of 20 present, giving $18/20 \times 100 = 90\%$, and passes every screen. Candidate P2 has 20 of 20 present, giving 100%, but fails the safety screen and has an open defeater. Candidate P3 has 16 of 20 present, giving $16/20 \times 100 = 80\%$, is below the 85% window and fails maintenance. Candidate P4 has 20 of 20 present, giving 100%, but fails the reliability screen. These outcomes are synthetic teaching data.

## Limits

This guide is a synthetic, dry-lab self-assessment. It does not establish physical asset competency, reliability prediction validity, safety certification, SIL assignment, regulatory compliance or legal advice, does not authorize operation or maintenance, and does not validate any real system, component, procedure or assurance case. The acceptance windows are teaching choices, not engineering or regulatory criteria.

## Project self-assessment milestones

The case studio contains five zero-point milestones (`:project-m1` through `:project-m5`) and one zero-point case self-check. They are formative checklists only. Completing them does not create a grade, a credential, a PE seal, a certification or an operational authorization.
