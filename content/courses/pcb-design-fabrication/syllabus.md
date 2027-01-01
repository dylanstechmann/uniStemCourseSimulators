# PCB Design, Fabrication and Hardware Bring-Up

**Maturity: partial. Version: 0.1.0.**

An original, unreviewed, formative-only course on the quantitative practice of turning a circuit intent into a manufacturable, testable printed circuit board assembly. The sequence moves from schematic intent and component selection, through controlled-impedance stackups and routing discipline, to reference-plane and power integrity, design-for-manufacture arithmetic, land patterns and library governance, fabrication and assembly outputs, bring-up and debug evidence, signal-integrity measurement, enclosure and thermal integration, and finally honest open-hardware documentation with explicit compliance limits.

## Prerequisites

Electrical Circuits I (`circuits-1`) and Analog Electronics (`analog-electronics`) are the required planned prerequisites. Instrumentation and Sensors (`instrumentation-and-sensors`) and Materials Engineering for Fabrication (`materials-engineering-fabrication`) are recommended for measurement and manufacturing context. These project-planned relationships establish no university equivalency, accreditation, or academic credit.

## Authored outcomes

- Audit a schematic and component set against a written design contract using rating, tolerance and derating arithmetic.
- Select a stackup and controlled-impedance geometry, and derive delay, skew and current-density budgets from it.
- Design reference, power and shielding geometry that keeps return currents continuous and coupling loops small.
- Prepare a manufacturable, assemblable release including design rules, land patterns, fabrication outputs and a BOM.
- Plan and interpret bring-up and signal-integrity measurements against calculated expectations and instrument limits.
- Document an open-hardware release with provenance, licence awareness and explicit, honest scope limits.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its reading, its formative item count and its retrieval card count. Workload is unmeasured (`null`).

| Week | Reading | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Schematics, Component Selection & Design Intent](modules/01-schematics-component-selection-and-design-intent.md) | 6 | 4 |
| 2 | [Stackup, Dielectrics, Copper Weight & Controlled Impedance](modules/02-stackup-dielectric-copper-and-impedance.md) | 6 | 4 |
| 3 | [Layout and Routing: Differential Pairs, Length Matching & Return Paths](modules/03-layout-routing-differential-pairs-and-return-paths.md) | 6 | 4 |
| 4 | [Reference Planes, Grounding and EMI/EMC Fundamentals](modules/04-reference-planes-grounding-and-emi-emc.md) | 6 | 4 |
| 5 | [Power Integrity: PDN Impedance, Decoupling & Plane Capacitance](modules/05-power-integrity-pdn-decoupling-and-planes.md) | 7 | 4 |
| 6 | [Design Rules, DFM/DRC and Fabricator Capability](modules/06-design-rules-dfm-drc-and-capability.md) | 6 | 4 |
| 7 | [Footprints and Library Management](modules/07-footprints-and-library-management.md) | 5 | 4 |
| 8 | [Fabrication Outputs: Gerber, ODB++, Drill, BOM & Pick-and-Place](modules/08-fabrication-outputs-gerber-odb-bom-and-placement.md) | 5 | 4 |
| 9 | [Assembly, Reflow and Hand Soldering](modules/09-assembly-reflow-and-hand-soldering.md) | 6 | 4 |
| 10 | [Bring-Up and Debug: Test Points, Power Sequencing & Evidence](modules/10-bring-up-debug-test-points-and-power-sequencing.md) | 6 | 4 |
| 11 | [Signal Integrity Measurements: Rise Time, Probing & TDR](modules/11-signal-integrity-measurements-rise-time-probing-tdr.md) | 7 | 4 |
| 12 | [Enclosure, Connectors and Thermal Integration](modules/12-enclosure-connectors-and-thermal-integration.md) | 5 | 4 |
| 13 | [Open-Hardware Documentation, Licensing & Compliance Awareness](modules/13-open-hardware-documentation-licensing-and-compliance.md) | 5 | 4 |
| 14 | [PCB Bring-Up Audit Project Guide (Optional, Ungraded)](assignments/pcb-bring-up-audit-project-guide.md) | 6 | 4 |

## Comparator alignment

The closest MIT OpenCourseWare comparator is **6.002 Circuits and Electronics, Spring 2007** ([course home](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/), [syllabus](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/syllabus/)), which supplies the circuit-analysis language this course assumes rather than teaches. **6.071J Introduction to Electronics, Signals and Measurement, Spring 2006** ([course home](https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/)) is the nearer laboratory comparator for measurement and instrumentation practice, and **6.111 Introductory Digital Systems Laboratory, Spring 2006** ([course home](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/)) is the comparator for bring-up and debug discipline. None of them is a printed-circuit-board design or fabrication course, and none is treated as an equivalent syllabus.

| Topic | MIT 6.002 / 6.071J / 6.111 coverage | This course |
| --- | --- | --- |
| Circuit analysis and device models | Covered in depth by 6.002 | Prerequisite; not re-taught |
| Measurement and instrumentation laboratory | Covered by 6.071J | Shallow: probe loading, bandwidth budgeting, TDR interpretation |
| Digital systems laboratory and debug | Covered by 6.111 | Shallow: bring-up sequencing and evidence records |
| Printed-circuit stackup and controlled impedance | Absent | Covered: closed-form impedance, delay, tolerance |
| Routing, return paths and differential pairs | Absent | Covered: loop geometry, coupling, skew budgets |
| Power integrity and decoupling | Shallow or absent | Covered: target impedance, resonance, droop |
| Design for manufacture and land patterns | Absent | Covered: ring, mask web, area ratio, capability review |
| Fabrication and assembly data | Absent | Covered: output set, drill units, BOM and centroid consistency |
| Enclosure, connector and thermal integration | Absent | Covered: derating, enclosure resistance, airflow |
| Open-hardware licensing and compliance | Absent | Shallow: licence families and regimes; no conformity evidence |
| Electromagnetic compliance testing | Absent | Deferred to an accredited laboratory; out of scope |
| Fabrication chemistry and process control | Absent | Deferred; out of scope |

## Assessment and study policy

Current formative inventory (version 0.1.0, formative-only): 14 modules/lessons including one optional project guide, 82 public practice items (numeric, single-choice, multiple-select, data interpretation, graph, symbolic, and two structured analytic-rubric items, with 12 seeded `authored-variants-v1` alternates), 56 retrieval cards, 4 synthetic CSV fixtures (two virtual-lab tables, a project rehearsal table and a project candidate table), and 6 zero-point Case studio entries, one of which is the five-milestone project route. All checks are ungraded with unlimited retries and no academic credit.

## Scope exclusions and limitations

All boards, components, stackups, candidate records and measurements are original synthetic teaching values. Nothing here has been fabricated, assembled, powered, thermally tested or electromagnetically tested. Electromagnetic-compatibility compliance, electrical safety certification, production release approval and manufacturing qualification are strictly excluded. Workload remains unmeasured (`null`) and qualified subject-matter review has not been performed. This course is unreviewed and formative-only.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only comparators (MIT OCW 6.002, 6.071J and 6.111) and public technical references (IPC standards body pages, Ucamco Gerber format resources, KiCad documentation, the Open Source Hardware Association, the CERN Open Hardware Licence, the NIST/SEMATECH e-Handbook and the eCFR text of FCC Part 15) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems or datasets.
