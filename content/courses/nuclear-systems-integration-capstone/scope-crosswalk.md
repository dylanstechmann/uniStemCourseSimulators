# Scope Crosswalk

This crosswalk covers `nuclear-systems-integration-capstone` version `0.4.0` (8 proposed weeks, 10 modules/lessons, 76 public formative practice items including 50 seeded `authored-variants-v1` alternates across 25 of the 29 numeric items, 48 retrieval cards, 4 synthetic CSV tables, and 7 Case studio records). Version 0.4.0 (2027-01-01) adds bounded point-kinetics/inhour load-following arithmetic (`nuclear-systems-integration-capstone-9`, module 9) and control-rod worth, stuck-rod N-1 shutdown-margin and defense-in-depth evidence mapping (`nuclear-systems-integration-capstone-10`, module 10), with 24 new practice items and 8 new retrieval cards.

## Included quantitative scope

- Explicit system boundary, interfaces, conserved quantities, time states and exclusion statements.
- Mission heat load, coolant mass flow and enthalpy-rise screening.
- Six-factor multiplication, reactivity conversions, burnup and a declared depletion proxy.
- Average surface heat flux, single-phase channel temperature rise, finite-irradiation Way-Wigner decay heat and cooling-energy budgets.
- Steady one-dimensional fuel-pin radial conduction through film, gap, cladding and fuel, plus a displacement-per-atom proxy.
- Two-layer photon transmission with declared buildup factors, detector activity inference and a paired-time Currie detection limit.
- Binary feed/product/tails mass balance, feed factor, closure residual, burnup energy, cooled activity and decay-heat proxy.
- Measurement-chain uncertainty propagation, sensitivity, parameter degeneracy, screening margins and bounded design-review claims.
- One-group point-kinetics prompt jump, effective delayed-neutron fraction, stable period/inhour relation, feedback sign and bounded gross maneuver accounting.
- Sinusoidal differential/integral control-rod worth arithmetic, equal-worth stuck-rod N-1 shutdown margin and calculated/declared/assumed/unidentified evidence-class tables.

## Explicitly excluded or deferred scope

- Enrichment cascade design, separative-work optimization, reprocessing recipes and safeguards procedures.
- Weapons-grade material, weapons design, human dosimetry, dose compliance and radiological emergency response.
- Waste classification, repository performance, packaging certification and regulatory compliance.
- Reactor licensing, safety-case preparation, operational procedures, rod-movement instructions, release claims, setpoint selection and facility deployment.
- Real calibration certificates, metrology traceability, source handling, shield construction and hardware qualification.
- Detailed depletion chains, lattice physics, computational fluid dynamics, finite-element fuel performance and Monte Carlo transport.
- Summative graded exams, protected keys, university credit and formal human expert review.

## Module-by-module boundary

| Module | Included | Excluded or deferred |
|---|---|---|
| 1 | Boundary statement, interface ledger, mission energy, flow and heat flux | Facility siting, economics and procurement |
| 2 | Six-factor screen, reactivity units, burnup, feedback and depletion proxy | Lattice codes and detailed depletion. Closed in 0.4.0 as screening arithmetic: point kinetics/inhour in module 9 and control-rod worth/N-1 shutdown margin in module 10. Remaining deferred: operational procedures and licensing. |
| 3 | Heat flux, channel rise, decay-heat fraction, cooling energy and margin proxy | CHF correlation validation, two-phase instability and pump design |
| 4 | Series radial resistance, gap sensitivity, dpa proxy and failure-mode naming | Fuel-performance codes, oxidation, creep rupture and PCI licensing limits |
| 5 | Product-form transmission, activity inversion, Currie MDA and source-term proxy | Spectrometry unfolding, dose assessment, source handling and shield construction |
| 6 | Binary mass balance, feed factor, burnup energy and activity/decay-heat proxy | Cascade design, separative work, reprocessing, safeguards and waste classification |
| 7 | Integrated screens, uncertainty propagation, sensitivity and identifiability | Real calibration, operational acceptance and safety qualification |
| 8 | Evidence classes, decision memo, limitations and claims discipline | Licensing, safety determination, traceability certification and deployment approval |
| 9 | Prompt-jump ratio, one-group inhour period/reactivity, feedback sign and bounded maneuver ledger | Real transient analysis, spatial kinetics, rod-movement procedures, setpoint selection and licensing |
| 10 | Differential/integral sinusoidal rod worth, equal-worth N-1 shutdown margin and defense-in-depth evidence table | In-core rod-worth measurements, shadowing/interaction validation, independent-system qualification, operational rod procedures and release claims |

## Comparator access and read status

The eight comparator/reference URLs were selected on 2026-12-23 as link-only references and are recorded in `content/sources/registry.json`. They are not treated as imported content, equivalent syllabi or endorsements. Access status is recorded per source; this package does not claim that every linked page or PDF was read in full. No third-party prose, figures, problems or data were copied.

## Prerequisite alignment

Assumes reactor physics, thermal-hydraulics, materials and radiation-measurement fundamentals from the three prerequisite courses. The capstone adds integration, uncertainty and evidence discipline rather than new specialized reactor design, fuel-cycle facility design or radiation-protection practice.
