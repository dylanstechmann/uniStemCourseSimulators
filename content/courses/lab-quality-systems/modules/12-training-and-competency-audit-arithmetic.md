# Training and Competency Audit Arithmetic: Gaps, Completion, and Due Dates

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a personnel or quality-system standard and audits only synthetic records. No physical wet-lab execution is claimed.

An audit of training and competency records asks two separate questions. First, is the expected evidence present, current and complete? Second, does the evidence support a conclusion about competence? Arithmetic helps answer the first question through gap counts, completion percentages and overdue days. It cannot answer the second by itself. This lesson uses the synthetic matrix in `labs/competency-training-matrix-synthetic.csv` to practise the accounting and to state clearly what the numbers do not prove.

## Learning objectives

By the end of this lesson you should be able to:

1. Calculate training completion percentages, gaps and overdue intervals from synthetic matrices.
2. Explain what training and competency records cannot prove about bench performance.
3. Audit a synthetic training matrix and report gaps without inferring competence from completion.

## Gap analysis and arithmetic

A gap analysis compares required items for each role or person with the completed and verified evidence. It should separate documentation gaps from competency gaps: a missing signature is a documentation gap, while an unsuccessful observation is a competency finding. The comparison should also identify overdue items and items due soon so the report is actionable without becoming a compliance certification.

For a group of required items, the completion percentage is

$$
P_{\text{complete}} = \frac{N_{\text{completed}}}{N_{\text{required}}} \times 100\%,
$$

and the raw gap count is

$$
G = N_{\text{required}} - N_{\text{completed}}.
$$

For an overdue item, the overdue interval in days is

$$
D_{\text{overdue}} = D_{\text{audit}} - D_{\text{due}},
$$

when the audit date is after the due date. These formulas count items and time; they do not weight risk or judge whether a particular overdue item is critical.

## What records cannot prove

A completed training record cannot prove that a person actually performs the method correctly at the bench today. It can show that a training event was documented, that a due date exists and that a quiz was scored, but current competence depends on valid observation, appropriate samples, an independent assessor and continued performance. Records can become stale, methods can change, and a person can complete training without retaining the skill. An audit should therefore report completion and gaps as evidence status, and separately identify what observed competency evidence is missing or expired.

The same caution applies to aggregated numbers. A 95% completion rate can hide that the missing 5% are the only staff performing a critical method. A low completion rate can reflect a documentation backlog rather than incompetence. The matrix in this lesson deliberately includes missing scores, an overdue record and a non-independent assessor so that the learner practises reporting gaps without overclaiming.

## Fully worked example

A synthetic training matrix lists **50** required competencies and **42** completed. Completion is $42/50 \times 100 = 84\%$, leaving **8** gaps. In the smaller matrix audit, **24** required items with **20** completed gives $20/24 \times 100 = 83.33\%$, and **2** staff have overdue items. A competency due date of **2026-06-30** audited on **2026-07-14** is $14$ days overdue. A due date of 2026-06-30 with an audit on 2026-07-14 illustrates the same subtraction. The defensible audit conclusion reports the completion percentage, the overdue items and the missing evidence, then states that records alone cannot establish independent bench competence.

## Common mistakes

- Marking an item complete in the audit file without supporting evidence.
- Reporting a single completion percentage without listing overdue or critical gaps.
- Treating a quiz score as equivalent to observed performance.
- Ignoring that a missing assessor signature or independence statement changes the status.
- Deleting incomplete rows so the percentage looks better.
- Concluding that staff are competent because a documentation percentage is high.

## Limits

All staff identifiers, modules, dates, scores and completion figures are synthetic. This lesson teaches audit arithmetic and evidence limits; it does not audit a real laboratory, establish compliance with 42 CFR Part 493 or another framework, or make any personnel decision. Real audits require qualified reviewers and the laboratory's records.

## Sources

eCFR 42 CFR Part 493 and the CMS CLIA page (link-only awareness references), and the WHO Laboratory Quality Management System Handbook (link-only reference for personnel and assessment concepts). No source text, table, regulation or figure is reproduced.
