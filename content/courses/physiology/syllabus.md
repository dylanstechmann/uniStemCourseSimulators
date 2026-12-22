# Human Physiology for Engineers

**Maturity: partial. Version: 0.9.0.**

Quantitative homeostasis across excitable, cardiovascular, respiratory, renal, and endocrine systems, with emphasis on feedback and transport.

## Prerequisites

Cell biology; Physics: Mechanics; calculus recommended. Structured required, recommended, and concurrent relationships appear in the manifest and remain subject to author review. This package establishes no university prerequisite equivalency.

## Authored outcomes

- Use mass and energy balance to describe homeostasis.
- Interpret pressure-flow and resistance relationships.
- Connect membrane transport to organ-level function.
- Predict responses to controlled perturbations.

## Proposed 14-week schedule

This is a proposed scope, not a measured or reviewed semester. The original homeostasis and excitable-cell prototypes remain concise primers; the cardiovascular/respiratory and renal prototypes have longer explanations. Separate passive cable and Hodgkin–Huxley readings develop membrane dynamics. The new nephron, delayed-feedback and parallel gas-exchange foundations connect to four open coursework reports. Every lesson has formative items and retrieval cards. For 0.7.0, a [second-university scope crosswalk](scope-crosswalk.md) compares the package with the University of Arizona PSIO/BME 511 and University of Colorado Boulder MCEN 4117/5117 syllabi as well as the MIT HST.542J calendar, by topic titles only. Version 0.8.0 adds an expert-following week-3 reading after the Hodgkin–Huxley lesson on patch-clamp configurations, series-resistance artifacts, unitary and macroscopic current, small gating models, gating currents and the evidence needed to separate channel topologies. Version 0.9.0 upgrades all 22 core reading modules in `modules/*.md` to multi-line display and inline KaTeX derivations while preserving every objective, synthetic worked example, practice item, retrieval card, lab dataset, and scope limitation. The package still omits baroreflex and organ-blood-flow regulation, the endocrine axes, neurophysiology beyond the membrane and gastrointestinal physiology.

| Week | Readings and activities | Practice items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Homeostasis and feedback](modules/01-homeostasis-and-feedback.md) | 3 | 2 |
| 2 | [Homeostasis as balance: mass balance, energy balance and the gain of negative feedback](modules/08-homeostasis-balance-and-feedback-gain.md) | 7 | 4 |
| 3 | [Excitable cells and electrophysiology](modules/02-excitable-cells-and-electrophysiology.md); [Voltage-gated conductances and the action potential: the Hodgkin–Huxley model](modules/16-voltage-gated-conductances-and-the-hodgkin-huxley-action-potential.md); [Patch clamp and channel-state models](modules/26-patch-clamp-evidence-and-multistate-gating.md) | 27 | 11 |
| 4 | [Membrane potential: the Nernst potential, the Goldman–Hodgkin–Katz equation and why extracellular potassium matters](modules/09-membrane-potential-nernst-and-ghk.md); [Passive membrane and cable properties: time constant, length constant and conduction](modules/15-passive-membrane-and-cable-properties.md); [Assignment 1: membrane and gating verification](assignments/coursework-01-membrane-and-gating.md) | 19 | 10 |
| 5 | [Cardiovascular and respiratory transport](modules/03-cardiovascular-and-respiratory-transport.md); [The cardiac cycle and the ECG: valve logic, filling time, conduction and the cardiac dipole](modules/cardiac-cycle-conduction-and-the-ecg.md) | 15 | 6 |
| 6 | [Hemodynamics: pressure, flow, resistance and compliance](modules/10-hemodynamics-pressure-flow-resistance-compliance.md) | 13 | 8 |
| 7 | [Respiratory mechanics and gas exchange: ventilation, dead space, compliance and the alveolar gas equation](modules/11-respiratory-mechanics-and-gas-exchange.md); [Acid–base balance: the bicarbonate buffer, ventilation and the kidney](modules/acid-base-balance-bicarbonate-buffer-and-compensation.md) | 19 | 9 |
| 8 | [Oxygen delivery: arterial content, the Fick principle and extraction](modules/05-oxygen-delivery-and-the-fick-principle.md); [Parallel gas exchange and nonlinear content mixing](modules/parallel-gas-exchange-and-content-mixing.md) | 10 | 8 |
| 9 | [Fluid exchange across capillaries: Starling forces, filtration, absorption and why edema forms](modules/07-capillary-starling-forces-and-edema.md) | 6 | 4 |
| 10 | [Skeletal muscle mechanics: sarcomere length, force–velocity and power](modules/12-skeletal-muscle-mechanics-and-power.md); [Assignment 2: gas-flow and evidence report](assignments/coursework-02-gas-flow-and-evidence.md) | 9 | 6 |
| 11 | [Renal, endocrine, and integrated regulation](modules/04-renal-endocrine-and-integrated-regulation.md); [Renal clearance: measuring filtration, plasma flow and tubular handling](modules/06-renal-clearance-and-tubular-handling.md); [Renal-clearance ledger project guide (optional, ungraded)](assignments/renal-clearance-project-guide.md); [Nephron segments and regulated transport](modules/nephron-segments-and-regulated-transport.md); [Delayed feedback and a scaled water-balance model](modules/delayed-feedback-and-water-balance.md) | 21 | 19 |
| 12 | [Tissue repair: the phases of wound healing, scar versus regeneration and the kinetics of closure](modules/13-tissue-repair-phases-and-closure-kinetics.md); [Assignment 3: nephron ledger and perturbations](assignments/coursework-03-nephron-ledger.md) | 10 | 6 |
| 13 | [Virtual lab 1: closure kinetics in a synthetic scratch assay](labs/01-scratch-assay-closure-kinetics.md) | 7 | 4 |
| 14 | [Compensation and reserve: how a regulated value can hide impaired capacity](modules/14-compensation-and-reserve.md); [Assignment 4: delayed feedback and reserve](assignments/coursework-04-feedback-and-reserve.md) | 9 | 6 |

## Assessment and study policy

Current practice inventory: 28 lessons, 175 public practice items, 103 retrieval cards and 6 Case studio prompts, including five project milestones. Counts do not measure semester depth or independently reviewed quality.

Every lesson has public formative items (numeric, single-choice, multiple-select, data-interpretation, structured-response and CSV-upload) mapped to its objectives, plus retrieval cards for the review queue; each practice assessment also lists the course outcomes its items assess. Week 13 is a synthetic-data virtual lab and week 14 pairs a compensation-and-reserve lesson with the course case and its self-assessment checklist. These are practice activities with unlimited retries and no institutional grade, university credit or transferable credit. An [inactive, ungraded renal-clearance ledger draft](assessment-specs/renal-clearance-ledger-project-draft.md) is provided for instructor review and is not activated in the course platform. Workload has not been measured.

## Connected coursework (open, ungraded)

Four original reports require passive/gated membrane and cable checks (week 4), parallel resistance/content/delivery and mechanism evidence (week 10), a serial nephron amount/water ledger with separate perturbations (week 12), and delayed feedback, bounded control and sensor bias (week 14). Submit selected numeric/interpretation checkpoints in the browser; retain solver code, derivations, plots, convergence evidence and reports locally. The software does not grade those artifacts. The existing synthetic scratch-assay lab and renal-clearance project remain available.

## Optional renal-clearance ledger project (ungraded)

The [renal-clearance ledger project guide](assignments/renal-clearance-project-guide.md) makes the planned project usable as open practice. Week 11 includes the guide, a separate worked example and five rehearsal items; Five Case studio milestones save private self-check responses without submission or grading. The inactive review draft below remains separate.

## Current limitations

The schedule above is proposed, not measured, and has not been reviewed by a qualified instructor. Nephron removal fractions, scaled feedback parameters and the nonlinear oxygen-binding curve are invented teaching models rather than measured human estimates. Equivalent bypass fractions do not identify an anatomical mechanism; negative controller states denote deviations below a reference. The existing virtual lab does not establish experimental laboratory competence. There are no graded homework sets, midterm, final or active graded project; the renal-clearance ledger is an inactive authoring draft. The cardiac pressure-volume example is a rectangular approximation using invented values and is not a clinical estimate. The acid–base and cardiac-cycle readings use round textbook constants and stipulated timing, filling, conduction and ledger models, omit non-bicarbonate buffers, atrial contraction and three-dimensional ECG geometry, and are not a basis for reading any recording or sample from a person. The Hodgkin–Huxley reading links the 1952 paper; its classic parameters were not checked against the scanned original. The patch-clamp reading uses invented values, a lumped series resistance and fixed-voltage rates; gating current needs ionic block and capacitance subtraction, and occupancy alone does not identify a mechanism. No trace data, pipette recipe, hardware circuit, noise analysis, junction calculation, dwell fitting or Bayesian topology selection is included. Other readings teach standard relations with synthetic inputs, and statements about average changes with age remain general textbook-level statements without cited sources. All scenarios and people are synthetic; no lesson gives medical advice, and nothing here says anything about any person's health. Qualified human review is required before this course could meet the complete-course standard.

## Sources and licensing

MIT OCW [HST.542J Quantitative Physiology: Organ Transport Systems, Spring 2004 calendar](https://ocw.mit.edu/courses/hst-542j-quantitative-physiology-organ-transport-systems-spring-2004/pages/calendar/) is the organ-system scope comparator for cardiovascular models and the heart as a pump. The local pressure-volume examples are original and synthetic, and do not reconstruct MIT materials. Read source-map.json for module provenance and content/SOURCES_AND_LICENSES.md for the software/content license boundary. Listed source courses are public curriculum comparators; no affiliation or equivalency is implied.

The 0.6.0 organ-system comparison uses [HST.542J Spring 2004 syllabus](https://ocw.mit.edu/courses/hst-542j-quantitative-physiology-organ-transport-systems-spring-2004/pages/syllabus/) and calendar: cardiovascular/control lectures 2–9, respiratory 15–19, renal 20–23 and integration 24–25. The source course has ten homework sets and six experimental labs; four local open reports and one synthetic lab do not reproduce that course. [6.021J Fall 2004 calendar](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/calendar/) supplies selected membrane/cable/gating scope. OpenStax Anatomy and Physiology 2e sections [25.6](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-6-tubular-reabsorption), [25.8](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-8-endocrine-regulation-of-kidney-function) and [22.4](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange) support the segment/control/gas concepts. All new explanations, toy parameters and problems are original and AI-assisted; no source assets were imported. Broader organ physiology, experimental evidence, coursework depth, workload and qualified review remain open.

The 0.8.0 patch-clamp reading adds link-only [6.021J Fall 2004 readings](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/readings/), problem-set [assignments](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/assignments/) and a calculation-resource [tools](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/tools/) page, plus DOI-resolved method and review papers; recording evidence comes from the readings and cited papers, all remain link-only and no assets are imported.

The 0.7.0 second-comparator crosswalk adds link-only references to the [University of Arizona PSIO/BME 511 Spring 2023 syllabus](https://www.physiology.arizona.edu/sites/default/files/2023-09/BME_PSIO%20511%20Syllabus%202023.pdf) and the [University of Colorado Boulder MCEN 4117/5117 syllabus](https://www.colorado.edu/lab/tan/sites/default/files/attached-files/mcen4171.pdf), both read 2026-10-30; the HST.542J calendar was re-read for its electrocardiography lectures. They set topic scope only; no text, problem or figure is imported, and no equivalence, credit or endorsement is implied.
