# Bioreactors course review handoff

This handoff targets Bioreactors & Tissue Culture Engineering, package version 0.7.1. The [current review snapshot](BIOREACTORS_REVIEW_SNAPSHOT.md) identifies the exact public files. The package remains partial, unreviewed and formative-only; no reviewer or approval is recorded. Version 0.7.1 adds link-only owner-repository cross-links for organoid-oxygen-lab, organoid-phenotyping and bioprinting-workbench; no profile, dataset or calibration claim is imported.

## Review scope

- Review the proposed sequence, prerequisites, outcome/objective associations and mathematical level.
- Independently recalculate representative growth, mass-balance, oxygen-transfer, mixing, shear, process-monitoring, synthetic log-reduction arithmetic and design-of-experiments keys.
- Verify the new deficit-variable sign, integrating-factor solution, monotonicity, quasi-steady capacity equality, transient threshold bracket and root approximation.
- Check the week-8 project guide and its rehearsal: the restated model and parameters against the draft, the worked example on a separate normalized model, the rehearsal's deficit, capacity and crossing keys, and the wording of the five milestone self-checks. Confirm that the guide and rehearsal do not reveal the project's own results, and that the kLa lab's dataset link now resolves to the package-pinned CSV.
- Confirm the paper draft remains distinct from the synthetic gassing-out lab, and that neither it nor the new sterile-boundary discussion is framed as real process or operating guidance.
- Replay the week-5 finite-stock oxygen ledger: opening stock plus transfer equals delivered amount plus closing stock, the 3.0 mg analysis-floor crossing is distinct from unmet demand, and removing gamma's minute-30 sparge raises total unmet demand from 0.1 to 0.5 mg without changing closing stocks. Check that the unvalidated probe flag changes evidence status rather than the balance arithmetic.
- Recalculate the four synthetic spheroid critical radii and review the accompanying prose: only s3 is below its critical radius, the closed-form zero-order estimate does not establish oxygenation or necrosis in a real spheroid, and no table is measured data or a real operating specification.
- Review notation, accessible alternatives, manual accessibility and likely weekly workload; the proposed project rubric is unweighted and cannot score prose.

## Author-side evidence and its limits

At version 0.4.6, the focused growth and project suite passed 7 tests, including a bisection recomputation of the transient crossing and a check against the quasi-steady threshold. No test suite was run for versions 0.4.7 or 0.4.8. For 0.5.0 a dedicated test recomputes every rehearsal key by integrating the oxygen balance with RK4 and bisecting for the crossing, rather than from the closed-form deficit used to author the keys, recomputes the guide's worked example, and checks that the guide and rehearsal do not state the project's results; content validation, objective/candidate reports and the package digest are recorded in the current validation report. These are author-side checks; they do not establish independent mathematical or bioprocess review, accessibility, student learning, semester workload or university equivalency. The new paper draft is inactive and ungraded. Graded homework, exams and a laboratory sequence remain absent.

## Review record to complete only after review

After a review actually occurs, record reviewer name and qualifications, date, package version and archive digest, artifacts examined, concrete findings and disposition. Keep separate decisions for mathematical correctness, instructional design, assessment, accessibility, workload and release. Do not infer approval from the package hash or test results.

## Historical 0.6.0 balance/observation/local-exposure target (2026-10-22)

The historical 0.6.0 target added three foundations, four reports, twenty checkpoints/cards and two synthetic CSVs. Check total-flow bleed/leakage accounting, gross versus net production, maintenance/death and optional dead-state boundaries; constant-consumption failure at depleted states; probe/process rate-swap symmetry and equal-rate limit; local versus weighted oxygen, exchange amounts and conditional thresholds; raw factorial coding, interactions/simple effects and constructed residual limits. No table is measured data or biological replication, and no input specifies a real culture operation. Code/report/proof scoring, validated process assumptions, experimental competence, workload and qualified review remain open. Earlier evidence above is historical; the current 0.7.0 snapshot and oxygen-ledger scope above pin the present target.
