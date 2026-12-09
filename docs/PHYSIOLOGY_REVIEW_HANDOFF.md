# Human Physiology for Engineers review handoff

This handoff targets Human Physiology for Engineers, package version 0.8.0. The [review snapshot](PHYSIOLOGY_REVIEW_SNAPSHOT.md) identifies the exact public files; the [0.7.0 snapshot](PHYSIOLOGY_REVIEW_SNAPSHOT-0.7.0.md) and earlier ones are archived. The package remains partial, unreviewed and formative-only; no reviewer or approval is recorded.

## Review scope

- Review the proposed schedule, prerequisites, objective/outcome associations and mathematical level.
- Compare the new cardiac pressure-volume treatment with MIT OCW HST.542J Spring 2004 undergraduate calendar topics on cardiovascular models and the heart as a pump.
- Independently recalculate the synthetic loop values: EDV 120 mL, ESV 50 mL gives SV 70 mL and 0.933 J/beat at 100 mmHg mean ejection pressure; the stipulated 120 mmHg, ESV 70 mL perturbation gives SV 50 mL and 0.800 J/beat. Verify the 1.33322×10⁻⁴ J per mmHg·mL conversion and the fixed-rate cardiac-output changes.
- Confirm that the rectangular estimate is clearly separated from a measured PV-loop integral and is not presented as a clinical estimate, universal afterload response or patient-specific prediction.
- Independently recalculate representative membrane, transport, pressure-flow, Fick-principle, renal-clearance, wound-closure lab and compensation/reserve examples.
- Check the week-4 passive membrane and cable reading: membrane time constant, input resistance, length constant and conduction-velocity scaling.
- Check the week-3 Hodgkin–Huxley reading: the membrane equation, the voltage-clamp argument, gating steady states and time constants, conductances from n⁴ and m³h, and whether the simulated threshold, spike-shape and refractory numbers are presented as model outputs rather than measurements. The classic parameter values were not checked against the scanned 1952 paper.
- Check the new ledger's units, reference-marker clearance, filtered-load and excretion arithmetic, net transport classifications, fractional excretion, and idealized glucose transport maximum.
- Confirm that all measurements are explicitly synthetic, assumptions are stated, and no clinical interpretation, test protocol or treatment advice is implied.
- Assess whether the paper-only ledger complements rather than duplicates the scratch-assay virtual lab and compensation/reserve case; check accessibility and likely workload.

- Compare the new patch-clamp lesson with MIT OCW 6.021J Fall 2004 Lectures 31–35 on patch-clamp configurations and gating; the page comparison is topic-level only, not lecture by lecture.
- Check all five configuration rows for the bath- or pipette-facing membrane face and for cytosol retention, and confirm the whole-cell and outside-out distinctions.
- Verify the signed I_m R_s convention, the 60 mV / 2.0 GΩ seal leak, and the clamp time constant, series-resistance error, actual V_m and second-current values.
- Confirm that gating currents require ionic block and capacitance subtraction before accepting the gating-charge arithmetic, the two-state and three-state occupancy solutions and the underdetermination argument, and that each item has a named misconception path.
- Treat every voltage, resistance, capacitance, current and rate as an invented teaching value, not a measured recording.

## Author-side evidence and its limits

For package version 0.4.6, the focused Physiology suite passed 8 tests, including independent recomputation of the renal-clearance ledger and package snapshot identity. No test suite was run for 0.4.7 at the user's direction. For version 0.4.9, a dedicated test recomputes every new Hodgkin–Huxley key by integrating the gating equations and re-runs the full model to check each stated spike, threshold and refractory number; run results are recorded in [VALIDATION_REPORT.md](VALIDATION_REPORT.md). The prior results do not apply to the new pressure-volume material and do not establish independent scientific review, clinical suitability, accessible learner usability, semester workload, student learning or university equivalency. The renal-clearance project remains an inactive draft, and no graded course assessments are present.

## Review record to complete only after review

After a review actually occurs, record reviewer name and qualifications, date, package version and archive digest, artifacts examined, concrete findings and disposition. Keep separate decisions for scientific and mathematical accuracy, instructional design, assessment, accessibility, workload and release. Do not infer approval from the package hash or test results.

## Open project route (2026-10-22)

The current guide, separate worked example, rehearsal and five private milestone self-checks make the existing project usable as ungraded practice. [The route regression tests](../tests/content/test_remaining_course_project_routes.py) independently recalculate every new numeric field and exercise the backend grader, including exact counts and continuous-quantity precision. Review the written explanation, evidence limits and proposed workload independently; automated arithmetic is not subject review. Historical snapshot evidence remains preserved.

## Organ-system and feedback target (2026-10-22)

Version 0.6.0 added three foundations, four connected reports and twenty checkpoints/cards. Check delivered-fraction serial amount/water ledgers and unit conversions; qualitative segment transport and medullary-gradient/permeability distinction; scaled two-state feedback signs, initial derivatives, eigenmodes, target clipping and separate bias; nonlinear oxygen-content mixing, resistance boundary conditions, delivery versus uptake and equivalent-fraction nonidentifiability. Check the corrected right-hand n^4 slope at nonzero n0. New parameters are invented, not calibrated physiological estimates. Solver/report evaluation, broader organ depth, experimental competence, workload and qualified review remain open. Existing evidence above is historical; the current snapshot pins the new target.

## Second-comparator target (2026-10-30)

The 0.7.0 target adds a [scope crosswalk](../content/courses/physiology/scope-crosswalk.md) that sets MIT HST.542J, the University of Arizona PSIO/BME 511 syllabus and the University of Colorado Boulder MCEN 4117/5117 syllabus beside the package by lecture and unit titles, and two original readings with eight objectives, 24 practice items and nine cards. The acid–base reading (week 7) and the cardiac-cycle and ECG reading (week 5) cover topics both second comparators teach and the package lacked. Check the Henderson–Hasselbalch constants (pK′ 6.1, solubility 0.03 mmol/L per mmHg) and the anion-gap reference as round textbook values; the loop-gain reading of compensation as a one-number summary; the daily acid ledger, which uses invented excretion rates and one extracellular volume and ignores other buffers; the systole-timing relation, single filling time constant, conduction velocities and pacemaker slope as stipulated models; valve logic as ideal switches; and the equilateral limb-lead dipole as a frontal-plane projection only. Baroreflex and organ-blood-flow regulation, the endocrine axes, neurophysiology beyond the membrane, gastrointestinal and reproductive physiology, arrhythmias and clinical ECG interpretation, the chloride shift and diffusion-limited gas transfer remain recorded gaps. The comparison used titles only and has not been reviewed by the owner or an instructor. Solver/report evaluation, workload and qualified review remain open. Existing evidence above is historical; the current snapshot pins the new target.

## Patch-clamp and channel-state target (2026-12-08)

Current target 0.8.0 adds one week-3 reading after lesson 16, `modules/26-patch-clamp-evidence-and-multistate-gating.md`, with 12 practice items and five cards. Check the configuration table's face and cytosol statements; the seal leak (60 mV / 2.0 GΩ = 30.0 pA); the clamp example (R_s 12 MΩ, C_m 40 pF, I_m −800 pA gives τ 0.480 ms, the signed I_m R_s drop −9.60 mV and V_m −90.4 mV, a +9.60 mV deviation, with −1.92 mV and −98.1 mV at I_m −160 pA); the unitary and population currents (1.40 pA; −1.40 × 10² pA); the two-state and occupancy solutions (0.400, 1.00 ms, 1:2:6, 0.667); and the claim that occupancy alone does not identify topology. R_s is lumped rather than a distributed cable, gating currents require ionic block and capacitance subtraction, and all inputs are invented. The readings, problem-set assignments, calculation-resource tools page and five DOI papers are link-only; no trace, figure or dataset is imported. Trace data, pipette recipe, hardware circuit, noise analysis, junction calculation, dwell fitting, Bayesian selection, channel subtypes, project and graded release remain open. The 6.021J pages were compared at page/topic level, not lecture by lecture, and the papers were not re-read line by line for this lesson.
