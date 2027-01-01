# Documentation Systems: Review, Retention, Versioning, and Attribution

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a records regulation or quality-system standard. No physical wet-lab execution is claimed.

A laboratory does not keep records only for the person who wrote them. Records are reviewed, retained, versioned and retrieved later by auditors, supervisors, collaborators or the original author. A documentation system is the set of practices and controls that makes those activities predictable. It includes notebook and report review, a retention schedule tied to record types, version history for controlled documents and records, and access controls that preserve attribution.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain notebook and report review, retention schedules, and version control for synthetic records.
2. Describe electronic-record access and attribution limits, including shared-login and checksum limitations.
3. Calculate retention and review intervals and evaluate a synthetic documentation system.

## Review, retention and versioning

Notebook review is a comparison exercise. A reviewer checks the raw data, controls, calculations, corrections and deviations against dated entries and records questions before signing. A review that only signs a summary table cannot detect a missing raw file or an unexplained edit. Review comments should be attributable and dated, and the original entries remain visible.

Retention schedules link record types to a minimum retention period and a disposition route. A schedule might state that a synthetic study record created in a given year is retained for seven years from creation. Retention is not the same as indefinite accumulation: at the end of the period, disposition follows the stated policy, with legal holds or investigation needs considered. The date arithmetic is simple but must be applied to the right event.

Version control distinguishes draft, reviewed, approved and superseded states. A version history records what changed, who approved the change and when it became effective. The current version must be identifiable, and earlier versions should remain retrievable as history rather than lingering in active use. Copying an old file into a new name without a change record breaks this chain.

## Electronic access and attribution

Electronic systems add access management, time stamps, audit logs and backups. Unique user accounts allow actions to be attributed. A shared login erases that attribution even when the people involved acted honestly. Role-based access limits who can edit or approve records. Backups must be tested, because an untested backup is only an assumption.

A hash or checksum can show whether a file changed after it was hashed, but it cannot prove that the original measurement was accurate or that the scientific conclusion is valid. Version history shows that a document evolved; it does not prove the final content is correct. Integrity comes from controlled access, contemporaneous capture, review and preserved history together. The synthetic log in `labs/record-integrity-log-synthetic.csv` includes a shared-login-style attribution gap and an edit after signature for discussion and audit practice.

## Interval arithmetic

Retention through a later calendar year adds the retention period to the creation year:

$$
Y_{\text{retain}} = Y_{\text{created}} + N_{\text{years}}.
$$

Elapsed review time between two dates is the difference in calendar days:

$$
D = D_{\text{review}} - D_{\text{effective}}.
$$

Both values are administrative checks. They tell a reviewer whether a schedule was followed; they do not establish that the record's content is scientifically sound.

## Fully worked example

A synthetic document history lists version **1.0** effective **2026-01-15**, version **1.1** effective **2026-04-01** and version **2.0** effective **2026-07-15**. There are three controlled versions, and the elapsed time from version 1.0 to version 2.0 is $181$ calendar days. Version 2.0 is current, while versions 1.0 and 1.1 should remain in the archive marked superseded rather than being used alongside the current version. If the same history shows that a single shared login was used by two analysts, attribution is weak regardless of how many versions exist. If a review package contains only the summary table and no raw instrument file, the review should be held until the raw data are supplied or the gap is explicitly documented.

## Common mistakes

- Treating a signed summary as a substitute for raw data.
- Keeping older versions in active distribution after a new version becomes effective.
- Storing records without a retention period or disposition rule.
- Using shared logins and assuming the audit log is enough.
- Confusing a checksum with evidence of scientific accuracy.
- Reviewing a notebook without recording review comments, dates or unresolved questions.

## Limits

All records, dates, versions and review outcomes in this lesson are synthetic. This lesson teaches documentation-system concepts and basic interval arithmetic; it does not establish compliance with 21 CFR Part 11, GLP, CLIA or any other framework and offers no legal advice. Real retention periods, review cycles and access controls depend on the governing institution and record type.

## Sources

ASCP BOC MB credential page (link-only scope comparator), eCFR 21 CFR Part 11 (link-only awareness reference), and the WHO Laboratory Quality Management System Handbook (link-only reference for documentation and records concepts). No source text, table, regulation or figure is reproduced.
