# Scope Crosswalk: Systems Reliability and Safety Engineering

**Status:** Original, unreviewed, formative-only scope analysis. It compares this partial package with probabilistic reliability, availability, maintainability and safety analysis topics and with link-only NIST/SEMATECH and MIT OpenCourseWare references. It establishes no equivalence, endorsement, certification, SIL assignment, compliance determination or operational authorization.

The package is a dry-lab treatment. It teaches reasoning, bounded calculations and evidence interpretation for engineering system assurance, but it does not evaluate or authorize a real system and supplies no actionable test plan, safety-instrumented-system design or certification evidence. All failure times, repairs, FMEA scores, LOPA assumptions, HEP values, spares demands, assurance evidence and candidate outcomes are synthetic.

## Covered

| Topic | Where it appears | What is actually taught |
| --- | --- | --- |
| Hazard rate and life distributions | Lessons 1–2 | Hazard, survival, exponential versus Weibull assumptions, bathtub framing limits, MTTF |
| Life-data estimation | Lesson 2 | Weibull MLE and probability-plot reasoning conceptually, right-censoring, small-sample uncertainty |
| Reliability block diagrams | Lesson 3 | Series, parallel, k-of-n, active versus standby redundancy and independence assumptions |
| Fault-tree analysis | Lesson 4 | Gates, minimal cut sets, simple gate arithmetic, structural and Birnbaum importance awareness, single-point failures |
| Common-cause failure | Lesson 5 | Beta-factor and alpha-factor arithmetic, dependence bounds and independence warnings |
| Repairable systems | Lesson 6 | Two-state Markov availability, MTBF and MTTR, steady-state A = mu/(lambda + mu) |
| Maintenance strategy | Lesson 7 | Preventive versus corrective and condition-based maintenance, delay-time and threshold arithmetic |
| FMEA and FMECA critique | Lesson 8 | Severity, occurrence and detection scoring, criticality numbers, RPN ordering pathologies |
| LOPA and SIL arithmetic | Lesson 9 | Independent protection layers, PFD_avg, risk-reduction factor and explicit no-finding boundary |
| Human reliability | Lesson 10 | Nominal HEP, combined HEP, recovery credit and dependency limits |
| Spares and logistics | Lesson 11 | Poisson demand, fill-rate and (s, S) inventory arithmetic and assumptions |
| Software and firmware assurance evidence | Lesson 12 | Lifecycle-evidence mapping, traceability gaps and uncertainty at awareness level |
| Assurance cases | Lesson 13 | Goal-strategy-evidence structure, linkage completeness and counter-evidence auditing |
| Integrated evidence audit | Lesson 14 and project guide | Coupled evidence synthesis, completeness arithmetic, unresolved gaps and disclaimers |

## Shallow

| Topic | Limitation |
| --- | --- |
| Weibull MLE and probability plots | Conceptual and arithmetic illustration only; no software fit, confidence interval or model-selection procedure |
| Fault-tree importance | Structural and Birnbaum concepts only; no large-tree reduction or exact minimal-cut-set computation |
| LOPA and SIL | Bounded arithmetic awareness only; no SIL determination, layer verification or compliance finding |
| Human reliability | Nominal HEP arithmetic and dependency caution only; no validated HEP database or simulator |
| Software assurance | Lifecycle-evidence mapping awareness only; no standards certification, tool qualification or code verification |
| Assurance cases | Structure and counter-evidence checklist only; no formal argument logic or independent assessment |
| Spares logistics | Poisson and (s, S) arithmetic only; no multi-echelon optimization or contractual availability modeling |

## Absent

- Physical testing, field-data collection, plant operation, maintenance execution and operational release.
- Actionable test plans, safety-instrumented-system design, SIL verification packages and certification dossiers.
- PE sealing, regulatory compliance findings and certified safety or reliability assessment.
- Real asset failure data, plant records, FMEA workshops, LOPA studies, HEP databases and spares ledgers.
- Commercial reliability software, validated assurance-case databases and live telemetry.

## Deferred

- Detailed quantitative risk assessment, fault-tree cut-set software, Bayesian reliability updating and advanced Weibull regression.
- Safety-instrumented-system lifecycle management, proof-test design, SIL verification and standards conformity assessment.
- Human-reliability quantification with a validated database, simulator or dependency model.
- Software assurance standards certification, tool qualification and firmware verification beyond evidence mapping.
- Multi-echelon spares optimization, availability contracts and operational logistics policy.

## Comparator note

The NIST/SEMATECH Engineering Statistics Handbook chapters and MIT OpenCourseWare 16.842 and 18.05 pages are used only as link-only references or comparators for reliability concepts, systems engineering trade-offs and probability foundations. This package is not a substitute for a reliability engineering standard, a safety-instrumented-system standards assessment, supervised engineering practice, PE review or a certified assurance case. All references are link-only; no third-party prose, table, figure, dataset or assessment is reproduced, and no certification, compliance or operational release is implied. This package does not validate a real system.
