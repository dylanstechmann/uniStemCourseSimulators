# Systems Reliability and Safety Engineering

**Maturity: partial. Version: 0.1.0. Formative-only.**

This is a fourteen-lesson, dry-lab partial, formative-only, non-operational course on probabilistic reliability, availability, maintainability and safety analysis and evidence structuring. It covers hazard-rate and life-data concepts, reliability block diagrams, fault trees, common-cause failure, repairable-system availability, maintenance strategy, FMEA and FMECA critique, LOPA and SIL arithmetic awareness, human reliability, spares logistics, software and firmware assurance evidence, assurance cases and an integrated synthetic evidence audit. Every failure time, censoring pattern, repair, FMEA score, LOPA assumption, HEP value, spares demand, evidence item and candidate outcome is synthetic.

The package is unreviewed and was written with substantial AI assistance. It has not been reviewed by a reliability engineer, safety engineer, professional engineer or any certifying body. It confers no credit, PE seal, SIL determination, certification, accreditation or operational release authorization. It makes no claim of SIL assignment, IEC 61508, IEC 61511, ISO 26262, NIST compliance or any reliability or safety standard compliance, and it is not legal or actionable engineering-safety advice. Synthetic examples do not validate a real system.

## Prerequisites

Statistics and Engineering Design and Experimental Methods are required for the intended sequence. Feedback Control and Nuclear Engineering are recommended. This package establishes no university prerequisite equivalency.

## Authored outcomes

- Explain hazard-rate, life-distribution and censoring concepts and their assumptions in probabilistic reliability analysis.
- Compute and interpret system reliability models including block diagrams, fault trees and common-cause dependence.
- Apply repairable-system availability, maintenance, FMEA, LOPA, human-reliability and spares arithmetic to synthetic evidence.
- Evaluate lifecycle assurance evidence and construct goal-strategy-evidence assurance cases with counter-evidence auditing.
- Integrate coupled reliability, availability, safety and logistics evidence into bounded synthetic assurance audits.
- Communicate uncertainty, limitations and non-certification boundaries while distinguishing analysis from compliance findings or release authorization.

## Proposed schedule

This is an unmeasured fourteen-block route, not a reviewed semester calendar. Each block combines a reading and a public practice set; week 13 adds an open evidence-audit task and week 14 supports the optional project rehearsal.

| Week | Reading and activity |
| --- | --- |
| 1 | [Hazard rate, exponential vs Weibull and bathtub framing](modules/01-hazard-rate-exponential-weibull-and-bathtub-framing.md); constant-rate reliability and MTTF arithmetic |
| 2 | [Life-data estimation, right-censoring and small-sample uncertainty](modules/02-life-data-weibull-censoring-and-small-sample-uncertainty.md); Weibull reliability and hazard arithmetic |
| 3 | [Reliability block diagrams](modules/03-reliability-block-diagrams-series-parallel-and-redundancy.md); series, parallel, k-of-n and standby reasoning |
| 4 | [Fault-tree analysis](modules/04-fault-tree-analysis-cut-sets-and-importance.md); minimal cut sets, importance and single-point failures |
| 5 | [Common-cause failure](modules/05-common-cause-failure-beta-and-alpha-factors.md); beta and alpha arithmetic and dependence bounds |
| 6 | [Repairable systems](modules/06-repairable-systems-markov-availability.md); two-state availability and MTTR arithmetic |
| 7 | [Maintenance strategy](modules/07-maintenance-strategy-delay-time-and-condition-thresholds.md); delay-time and condition-threshold arithmetic |
| 8 | [FMEA and FMECA critique](modules/08-fmea-fmeca-critique-and-rpn-pathologies.md); scoring, criticality and RPN ordering pathologies |
| 9 | [LOPA and SIL arithmetic awareness](modules/09-lopa-sil-arithmetic-and-boundaries.md); independent protection layers, PFD_avg and risk-reduction factors |
| 10 | [Human reliability and procedures](modules/10-human-reliability-hep-recovery-and-dependency.md); nominal HEP, recovery credit and dependency limits |
| 11 | [Spares and logistics](modules/11-spares-logistics-poisson-and-ss-policies.md); Poisson demand, fill rate and (s, S) trade-off |
| 12 | [Software and firmware assurance evidence](modules/12-software-firmware-assurance-evidence-mapping.md); lifecycle evidence mapping and uncertainty |
| 13 | [Assurance cases](modules/13-assurance-case-goal-strategy-evidence-audit.md); goal-strategy-evidence structure and counter-evidence auditing; open evidence-audit practice |
| 14 | [Cumulative synthesis](modules/14-integrated-reliability-availability-safety-audit.md); coupled evidence audit and [project guide](assignments/systems-reliability-audit-project-guide.md) |

## Assessment and study policy

Eighty-four public formative items (264 practice points) include numeric, single-choice, multiple-select, data-interpretation, structured analytic-rubric, symbolic-expression and fixed-axis graph items, plus fourteen seeded items with two authored variants each (twenty-eight variants). Fifty-six retrieval cards and six zero-point self-assessment cases accompany them. The optional project is ungraded, uses only synthetic tables and is assessed against five zero-point milestones. Nothing is graded; there is no credit and no protected examination key.

## Comparator and scope

The package uses link-only references and comparators: the NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter at https://www.itl.nist.gov/div898/handbook/apr/apr.htm, its basic reliability terms section at https://www.itl.nist.gov/div898/handbook/apr/section1/apr12.htm, the Process or Product Monitoring and Control chapter at https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm, the MIT OCW 16.842 Fundamentals of Systems Engineering syllabus at https://ocw.mit.edu/courses/16-842-fundamentals-of-systems-engineering-fall-2015/pages/syllabus/, and MIT OCW 18.05 Introduction to Probability and Statistics at https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/. All are link-only references; no equivalence, endorsement, certification, compliance or shared assessment is claimed.

| Topic | Status in this package |
| --- | --- |
| Hazard rate and life distributions | Covered as concepts, assumptions and exponential/Weibull arithmetic |
| Life-data estimation and censoring | Covered conceptually and arithmetically; no software fit or validation claim |
| Reliability block diagrams | Covered for series, parallel, k-of-n and standby reasoning; synthetic only |
| Fault trees and importance | Covered for minimal cut sets, simple gate arithmetic, importance concepts and single-point failures |
| Common-cause failure | Covered through beta-factor and alpha-factor arithmetic and dependence caution |
| Repairable systems and availability | Covered through two-state model arithmetic; no maintainability program |
| Maintenance strategy | Covered as strategy contrast, delay-time and threshold arithmetic |
| FMEA and FMECA | Covered as scoring, criticality and critique; no facilitated FMEA or action authorization |
| LOPA and SIL arithmetic | Bounded awareness only; no SIL determination or compliance finding |
| Human reliability | Covered as nominal HEP, recovery credit and dependency limits; no human-factors certification |
| Spares and logistics | Covered as Poisson and (s, S) arithmetic and assumptions |
| Software and firmware assurance evidence | Awareness and mapping only; no standards certification claim |
| Assurance cases | Covered as goal-strategy-evidence structure and counter-evidence audit |
| Integrated evidence audit | Covered as bounded synthetic synthesis with unresolved gaps and disclaimers |
| Certification, PE sealing and operational release | Absent by design; cannot be supplied by a dry-lab package |

## Current limitations

No real-system test, plant operation, maintenance authorization, SIL assignment, PE review, certification, regulatory compliance finding or operational release is provided. The package does not establish that any real asset is reliable or safe. The acceptance windows, synthetic records, candidate outcomes and scoring choices are teaching choices, not engineering or regulatory criteria. References are link-only and non-actionable. Unresolved gaps remain unresolved rather than being converted into certification or release claims.

## Sources and licensing

The readings, examples, items, cards, CSV tables, project guide and zero-point cases are original and licensed CC BY 4.0. All external sources are link-only references or comparators; no source text, table, figure, dataset, standard or assessment is reproduced.
