# Documentation and Notebooks: ALCOA, Raw Data, and Audit Trails

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with 21 CFR Part 11, 21 CFR Part 58, 42 CFR Part 493 or any quality-system standard. No physical wet-lab execution is claimed.

A laboratory result becomes useful evidence only when another person can reconstruct what was done, by whom, when, with which materials and instrument, and what was observed. Documentation turns actions into that evidence chain. A paper notebook, a spreadsheet, an electronic notebook or a laboratory information system can each serve the purpose, but software alone does not create integrity. The record must be attributable, legible, contemporaneous, original and accurate, and every later change must remain traceable to the person and reason behind it.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain the ALCOA principles and why each matters for a synthetic laboratory record.
2. Describe raw-data capture, contemporaneous entries, corrections and audit-trail expectations, with 21 CFR Part 11 awareness only.
3. Calculate elapsed record times and completeness, and judge whether a synthetic record is trustworthy.

## ALCOA in practice

ALCOA stands for attributable, legible, contemporaneous, original and accurate. Attributable means the record identifies the person and the action. Legible means a reader can interpret it now and later. Contemporaneous means the entry was made at or near the time of the activity. Original means it is the first recording or a verified copy, including the raw instrument file rather than a typed summary. Accurate means the record reflects what actually happened, including failed runs, corrections and deviations.

Satisfying the acronym is necessary but not sufficient. A contemporaneous note that omits an instrument identifier may be unusable for reconstruction. A legible scan of an illegible original does not improve the original. An accurate summary that silently drops a failed control misleads the reader. Integrity is a property of the whole record chain: raw data, metadata, corrections, review and audit trail together.

## Raw data, corrections and audit trails

Raw data are the first recorded observations, such as instrument files, plate reads, weighed values or gel images. A summary table is an interpretation of raw data, not a replacement. When a transcription error is found, the correction preserves the original entry as a single struck-through line, adds the correct value, and records initials, date and reason. Erasing, overwriting or rewriting from memory removes the history that makes a correction credible.

An audit trail records who changed what and when. A missing event, a timestamp that precedes the action it describes, or an overwritten value with no reason is a warning signal. Access controls, unique accounts, time synchronisation and backup retention belong to the system. The synthetic table in `labs/record-integrity-log-synthetic.csv` contains entries with normal corrections, a late backfill, an overwrite without a reason and an impossible signature order; it is teaching data only.

21 CFR Part 11 is mentioned here only as an awareness reference for electronic records and electronic signatures. This lesson neither interprets the regulation nor determines whether any system would comply with it.

## Time and completeness arithmetic

For two clock times expressed as hours and minutes, the elapsed interval in minutes is

$$
t_{\text{elapsed}} = (h_2 \times 60 + m_2) - (h_1 \times 60 + m_1),
$$

and record completeness is the number of completed required fields divided by the total required fields, expressed as a percentage:

$$
C = \frac{N_{\text{completed}}}{N_{\text{required}}} \times 100\%.
$$

These calculations test internal consistency. They do not make a record accurate, and a high completeness value cannot outweigh an unexplained change in the audit trail.

## Fully worked example

A synthetic record was created at **09:10**, edited at **09:35** and signed at **10:00**. The elapsed time from creation to signature is $(10 \times 60 + 0) - (9 \times 60 + 10) = 600 - 550 = 50$ minutes. If **18** of **20** required fields are completed, completeness is $(18/20) \times 100 = 90\%$. Suppose the audit trail also shows that a result was edited after the approval signature and the edit removed a failed control without a reason. The record is then not trustworthy for release even though completeness is 90%. The correct response is to preserve the original, investigate the edit, document the finding and decide whether the affected result must be repeated or rejected.

## Common mistakes

- Recording only a summary table and discarding the raw instrument file.
- Backfilling a notebook entry and presenting it as contemporaneous.
- Overwriting a value without keeping the original value and the reason.
- Sharing one login so an action cannot be attributed to a person.
- Treating a checksum or electronic signature as proof that the science is correct.
- Omitting failed runs, excluded samples or deviations from the record.

## Limits

The timestamps, completeness figures, records and audit-trail events in this lesson are synthetic teaching data. The lesson introduces record-integrity concepts at awareness level; it does not establish compliance with 21 CFR Part 11, GLP, CLIA or any other framework and gives no legal or regulatory advice. Real laboratories follow their own validated systems, retention policies and quality procedures. Lessons 2, 9 and 14 reuse these ideas in review, investigation and integrated-audit exercises.

## Sources

ASCP BOC MB credential page (link-only scope comparator), eCFR 21 CFR Part 11 and 42 CFR Part 493 (link-only awareness references), and the WHO Laboratory Quality Management System Handbook (link-only reference). No source text, table, regulation or figure is reproduced.
