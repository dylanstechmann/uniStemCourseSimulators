# Integrated Quality-System Audit: Evidence-Only Synthesis and Unresolved Gaps

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with CLIA, GLP, ISO 15189 or any quality-system standard. No physical wet-lab execution is claimed.

The earlier lessons built separate evidence streams: documentation and audit trails, SOP control, change control, equipment qualification and calibration, quality-control rules, deviations, CAPA, competency and test-system category awareness. An integrated audit combines those streams without collapsing them into a single score. The goal is a bounded, evidence-only conclusion that states what is present, what is missing and what the audit cannot establish. This companion reading supports the optional project guide in `assignments/quality-system-audit-project-guide.md`.

## Learning objectives

By the end of this lesson you should be able to:

1. Combine synthetic records, SOPs, equipment, QC, deviations, CAPA and competency evidence into an evidence-only audit.
2. Identify unresolved gaps and classify the next bounded review step without authorizing regulated activity.
3. Write a bounded audit conclusion with completeness arithmetic and explicit non-compliance disclaimers.

## Combining evidence without collapsing it

An integrated evidence table lists each expected evidence item, whether it is present, its source, its status and any unresolved question. Evidence might include a record-integrity log, SOP version history, calibration log, QC run table, deviation record, CAPA closure evidence, competency records and category-awareness notes. Each stream has its own logic: an equipment gap is not cured by a complete training file, and a high QC pass rate does not resolve an open major deviation.

The audit should preserve missing values as gaps rather than filling them by assumption. If a competency record lacks a blind-sample score, the status is incomplete; if a calibration log shows an overdue instrument, the status is out of tolerance or out of service pending review. A useful report identifies result-affecting gaps first, then documentation gaps, then questions that need specialist review. It should also state limits: this is synthetic evidence, it does not prove a real assay was performed, and it makes no compliance determination.

## Completeness arithmetic and unresolved gaps

Evidence completeness is

$$
C_{\text{evidence}} = \frac{N_{\text{present}}}{N_{\text{required}}} \times 100\%,
$$

and open gaps are

$$
G_{\text{open}} = G_{\text{total}} - G_{\text{closed}}.
$$

A completeness percentage is a summary of the inventory. It must never be presented as a compliance percentage or a competence score. Two audits with the same 75% completeness can have very different risk if one is missing an overdue calibration affecting reported results and the other is missing an old training acknowledgement.

## Category and disclaimer boundaries

The integrated audit may note test-system category questions, but it does not resolve them as legal advice. The report should explicitly say that no CLIA, GLP, 21 CFR Part 58, 42 CFR Part 493, ISO 15189, accreditation or clinical compliance is established. It should also avoid recommending operational actions that would require qualified approval in a real laboratory. Permitted next steps are bounded: gather missing evidence, investigate an open deviation, review an overdue calibration, confirm assessor independence or route a category question to regulatory expertise.

## Fully worked example

A synthetic integrated audit has **32** required evidence items and **26** present, giving $26/32 \times 100 = 81.25\%$ completeness and **6** unresolved gaps. A smaller evidence table with **18** present of **24** required gives **75%** and **6** open gaps. If an audit identifies **9** total gaps and **5** have documented closure evidence, then $9 - 5 = 4$ remain open. Suppose the evidence also shows mostly complete records, one open major deviation, an overdue calibration and a competency record without blind-sample evidence. The report prioritizes the calibration and deviation gaps because they can affect results, states the unresolved competency and documentation gaps, and ends with the disclaimer that no compliance, accreditation or clinical validity is established. The rehearsal and candidate tables in `assignments/quality-audit-rehearsal.csv` and `assignments/quality-audit-candidates.csv` exercise the same evidence-only reasoning.

## Common mistakes

- Turning a completeness percentage into a compliance percentage.
- Averaging unrelated evidence streams into one score.
- Ignoring an open major deviation because records look complete.
- Filling missing values with assumptions instead of reporting gaps.
- Giving legal or regulatory advice about test-system categories.
- Ending without a disclaimer or without naming unresolved gaps.

## Limits

All evidence, counts, gaps and conclusions are synthetic teaching material. This lesson and companion do not provide an operational quality-system audit, regulatory determination, accreditation or compliance advice. Real audits require qualified personnel, validated systems and the laboratory's governing procedures.

## Sources

ASCP BOC MB credential page (link-only scope comparator), eCFR 21 CFR Part 58 and 42 CFR Part 493, the CMS CLIA page (link-only awareness references), and the WHO Laboratory Quality Management System Handbook (link-only reference). No source text, table, regulation or figure is reproduced.
