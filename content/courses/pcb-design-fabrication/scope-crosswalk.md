# Scope Crosswalk

This crosswalk covers `pcb-design-fabrication` version `0.1.0` (14 proposed weeks, 14 modules/lessons including one optional project guide, 82 public formative practice items including 12 seeded `authored-variants-v1` alternates, 56 retrieval cards, 4 synthetic CSV tables, and 6 Case studio records).

## Included quantitative scope

- Design-contract statements, net naming, divider and Thevenin arithmetic, tolerance-corner bounds and component derating.
- Stackup selection, microstrip and stripline impedance estimates, effective dielectric constant, propagation delay and length budgets.
- Return-current continuity, differential impedance and coupling, length-matching skew, current-density sizing and resistive drop.
- Loop induction, ground bounce, skin depth, absorption-loss estimates and grounding architecture comparison.
- Target PDN impedance, capacitor self-resonance, charge and droop requirements, and placement and via strategy.
- Annular ring with drill and registration tolerance, solder mask web, spacing and fabricator capability review.
- Land-pattern geometry, paste aperture area ratio, paste volume and controlled library governance.
- Fabrication and assembly output sets, drill unit consistency, order-quantity arithmetic, panel count and per-board material cost.
- Reflow ramp rates, junction-temperature estimation, paste coverage and rework judgment.
- Bring-up sequencing, current limiting, cable droop, inrush energy, test-point coverage and evidence recording.
- Oscilloscope bandwidth and rise-time budgeting, probe loading, and TDR reflection interpretation.
- Connector current derating, enclosure thermal resistance, required airflow and mechanical-electrical coupling.
- Documentation completeness and provenance coverage, licence-family comparison and compliance awareness.
- A five-screen synthetic bring-up audit with separate per-screen reporting and explicit claim limits.

## Explicitly excluded or deferred scope

- Fabrication chemistry, plating process control, laminate qualification and controlled-etch process development.
- Electromagnetic-compatibility testing, technical files and declarations; electrical safety certification.
- Radio, medical, automotive and aerospace qualification regimes and their traceability systems.
- Mains-connected, battery-pack and high-energy hardware, and any work requiring an electrical safety program.
- Production process qualification, workmanship certification, reliability life testing and field returns analysis.
- High-frequency laminate characterisation, flexible and rigid-flex substrates, and metal-core boards.
- Full field-solver extraction, full-wave simulation and package-level co-design.
- Summative graded examinations, protected keys, university credit and formal human expert review.

## Module-by-module boundary

| Module | Included | Excluded or deferred |
|---|---|---|
| 1 | Design contract, net naming, divider and Thevenin arithmetic, tolerance corners, derating | Vendor qualification, obsolescence management, formal DFMEA |
| 2 | Microstrip and stripline estimates, effective permittivity, delay, copper weight | Field solving, glass-weave modelling, high-frequency laminate data |
| 3 | Return continuity, differential impedance, skew budgets, current density, drop | Full-wave crosstalk, connector modelling, impedance coupon design |
| 4 | Loop induction, ground bounce, skin depth, absorption loss, grounding architectures | Accredited EMC testing, filter design, enclosure shielding design |
| 5 | Target impedance, resonance, charge requirements, placement and vias | Regulator loop stability, die-level decoupling, PDN simulation |
| 6 | Annular ring, mask web, spacing, capability review, release decisions | Process development, creepage and clearance certification, yield modelling |
| 7 | Land-pattern geometry, area ratio, paste volume, library governance | Vendor library audits, micro-BGA and press-fit assembly |
| 8 | Output set, drill units, order arithmetic, panel count, BOM and centroid consistency | Panelisation design, stencil fabrication, supplier negotiation |
| 9 | Reflow rates, junction temperature, paste coverage, hand solder and rework | Moisture-sensitivity handling plans, workmanship certification, oven profiling |
| 10 | Power-up protocol, current limits, droop, inrush, test points, evidence | Safety programs for mains and battery systems, automated test development |
| 11 | Bandwidth and rise-time budgeting, probe loading, TDR interpretation | Calibrated metrology, de-embedding, VNA fixture design |
| 12 | Connector derating, enclosure resistance, airflow, mechanical coupling | Ingress protection testing, thermal simulation, safety enclosure design |
| 13 | Completeness and provenance metrics, licence families, compliance awareness | Legal advice, conformity assessment, technical file preparation |
| 14 | Five-screen audit, per-screen reporting, sensitivity, claim limits | Fabrication, assembly, powering, compliance testing, production release |

## Comparator access and read status

The comparator and reference URLs were selected on 2027-01-01 as link-only references and are recorded in `content/sources/registry.json`. They are not treated as imported content, equivalent syllabi or endorsements. This package does not claim that every linked page was read in full. No third-party prose, figures, problems or data were copied.

## Prerequisite alignment

Assumes circuit analysis and analog electronics from the two required courses, with instrumentation and materials fabrication recommended for measurement and manufacturing context. The course adds printed-circuit-specific geometry, manufacturing arithmetic, bring-up discipline and documentation honesty rather than re-teaching device physics or control theory.
