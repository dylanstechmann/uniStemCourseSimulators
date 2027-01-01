# Reproducible Documentation, Electronic Notebooks and Data Integrity

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a records regulation or a quality system. No physical wet-lab execution is claimed.

A result that cannot be reconstructed is not a result. Documentation turns a sequence of actions into evidence: what was done, by whom, when, with which materials and instruments, and what was observed. An electronic laboratory notebook (ELN) can make this easier, but software alone does not create integrity. The record must be attributable, legible, contemporaneous, original and accurate, and changes must be traceable.

## Learning objectives

By the end of this lesson you should be able to:

1. Apply the ALCOA principles to a synthetic laboratory record.
2. Identify the metadata needed to reconstruct a molecular assay.
3. Interpret an audit trail and detect a gap, a backdated entry or an overwritten value.
4. Calculate a record-completeness percentage and an elapsed-time interval.
5. Evaluate whether a synthetic electronic record is trustworthy enough to support a conclusion.

## ALCOA and its practical meaning

ALCOA stands for attributable, legible, contemporaneous, original and accurate. Attributable means the record identifies the person and the action. Legible means it can be read now and later. Contemporaneous means it was recorded when the work happened. Original means it is the first recording or a verified copy. Accurate means it reflects what actually occurred, including deviations.

A record can satisfy the acronym and still be weak. A contemporaneous note that omits the instrument serial number may be unusable. A legible scan of an illegible original is not an improvement. An accurate summary that hides a failed replicate is misleading. Integrity is a property of the whole record, not of the presence of a signature.

## Metadata for a molecular assay

A reconstructable molecular record typically includes:

- sample identifiers, source, collection time, consent or approval reference and chain of custody;
- extraction method, kit lot, reagent lots, elution volume and storage;
- instrument identifiers, calibration status and run dates;
- primer and probe sequences or catalogue identifiers, concentrations and lots;
- thermal programme, fluorescence settings, baseline and threshold method;
- raw data files, including failed and excluded runs;
- controls, acceptance criteria and the disposition of each sample;
- analysis software, version, parameters and the person who performed the analysis;
- deviations, corrective actions and approvals.

A summary table is useful, but it does not replace the raw data. A spreadsheet with manually typed values and no source file is a weak original.

## Audit trails and data integrity

An audit trail records who changed what and when. A gap in the trail, a timestamp that precedes the action it describes, or an overwritten value without a reason is a red flag. Access controls, electronic signatures, time synchronisation, backup and retention policies are part of the system, not optional features.

A hash or checksum can detect whether a file changed, but it does not prove that the original was correct. A version history can show that a document evolved, but it does not prove that the final version is accurate. Integrity comes from the combination of controlled access, contemporaneous capture and review.

## Time and completeness arithmetic

For two clock times expressed as hours and minutes, the elapsed interval is

$$
t_{\text{elapsed}} = (h_2 \times 60 + m_2) - (h_1 \times 60 + m_1),
$$

and record completeness is the number of completed required fields divided by the total required fields, multiplied by 100. These calculations check a record's internal consistency; they do not make the record accurate.

## Fully worked example

A record is created at **09:15**, edited at **09:42** and signed at **10:05**. The elapsed time from creation to signature is $(10 \times 60 + 5) - (9 \times 60 + 15) = 605 - 555 = 50$ minutes. If the record has **17** of **20** required fields completed, its completeness is $(17/20) \times 100 = 85\%$. A missing field might be acceptable if it is marked not applicable and justified; a blank field with no explanation is a gap.

If the audit trail shows that the sample result was edited after the approval signature and the edit removed a failed control, the record is not trustworthy even if every remaining field is complete. The correct response is to investigate, preserve the original, document the correction and determine whether the affected result must be repeated or reported as invalid.

## Common mistakes

- Recording a summary without the raw data or the instrument file.
- Backfilling a notebook entry and presenting it as contemporaneous.
- Overwriting a value without preserving the original and the reason.
- Using a shared login, so the action cannot be attributed.
- Treating a checksum as proof of scientific correctness.
- Omitting failed runs, excluded samples or deviations from the summary.

## Limits

The timestamps, completeness values and audit-trail scenarios are synthetic. This lesson introduces record-integrity concepts; it does not establish compliance with 21 CFR Part 11, GLP, CLIA or any other regulatory framework. Real records follow the laboratory's validated system, retention policy and quality procedures. Lesson 11 uses these records in failure analysis, and Lesson 13 integrates them into the capstone audit.

## Sources

The eCFR text of 21 CFR Part 11 is a link-only reference for electronic-record and electronic-signature concepts. MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for electronic laboratory notebooks. NIST Technical Note 1297 is a link-only reference for the uncertainty language used when a result is reported. No source text, table or regulation is reproduced as legal advice.
