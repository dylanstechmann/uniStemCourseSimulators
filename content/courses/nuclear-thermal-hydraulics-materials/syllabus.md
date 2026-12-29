# Nuclear Thermal-Hydraulics, Shielding & Fuel Materials

**Maturity: partial. Version: 0.5.1.**

Quantitative upper-division nuclear engineering linking single- and two-phase coolant hydraulics, drift-flux void closure, two-phase pressure drop, subcooled and saturated flow boiling, boiling-crisis DNBR margins, subchannel mixing, natural-circulation decay-heat loops, multi-layer removal-diffusion shielding and capture gammas, neutron activation kinetics, point-defect rate theory, void swelling and embrittlement, zirconium cladding oxidation/hydriding, and oxide fuel thermal conductivity integrals and fission-gas release across synthetic models.

## Prerequisites

Nuclear Engineering: Neutron Transport & Reactor Physics, Fluid Mechanics, Heat and Mass Transfer, and Materials Science are required planned prerequisites (`course_ids: ["nuclear-engineering", "fluid-mechanics", "heat-mass-transfer", "materials-science"]`). These planned dependencies establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Formulate single- and two-phase coolant conservation equations, equilibrium/flow quality, slip-ratio vs. drift-flux void-fraction closure models, and homogeneous/Lockhart–Martinelli two-phase pressure-drop components.
- Analyze convective and nucleate boiling heat transfer (Dittus–Boelter, Thom, Chen superposition), departure from nucleate boiling (DNBR), dryout limits, subchannel enthalpy mixing, and buoyancy-driven natural-circulation decay-heat loops.
- Quantify coupled multi-layer neutron/gamma shielding attenuation, removal-diffusion neutron transport, secondary capture-gamma source generation, and neutron-induced structural activation decay trajectories.
- Model radiation-damage defect kinetics (arc-dpa cascade efficiency, point-defect recombination, sink strength), void swelling, irradiation creep, and ductile-to-brittle transition shifts ($\Delta\text{DBTT}$) in structural alloys.
- Evaluate zirconium-alloy cladding oxidation/hydriding budgets and oxide fuel-pellet thermal conductivity integrals, radial restructuring zones, and fission-gas release balances; reconcile synthetic multi-channel traces while preserving missing channels and correlated-sweep provenance.
- Synthesize coupled thermal-hydraulic, shielding, and fuel-cladding-materials feasibility margins and parameter identifiability across synthetic concepts while keeping operational reactor licensing, NRC regulatory approval, enrichment/proliferation, scram/control-rod recipes, and human dosing strictly out of scope.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Single-Phase Core Hydraulics, Friction Losses, and Rod-Bundle Hydraulic Diameter](modules/01-single-phase-rod-bundle-hydraulics.md) | 7 | 5 |
| 2 | [Two-Phase Flow Kinematics: Quality, Void Fraction, Slip Ratio, and Drift-Flux Closure](modules/02-two-phase-flow-kinematics-drift-flux.md) | 8 | 5 |
| 3 | [Two-Phase Pressure Drop: Homogeneous Equilibrium, Separated Flow, and Lockhart–Martinelli](modules/03-two-phase-pressure-drop-lockhart-martinelli.md) | 7 | 5 |
| 4 | [Subcooled and Saturated Flow Boiling: Onset of Nucleate Boiling, Thom, and Chen Superposition](modules/04-flow-boiling-regimes-chen-thom.md) | 7 | 5 |
| 5 | [Boiling Crisis: Departure from Nucleate Boiling (DNB), Dryout, and DNBR Thermal Margins](modules/05-boiling-crisis-chf-dnbr-margins.md) | 9 | 5 |
| 6 | [Subchannel Enthalpy Mixing and Natural-Circulation Decay-Heat Loops](modules/06-subchannel-mixing-natural-circulation.md) | 8 | 5 |
| 7 | [Coupled Multi-Layer Shielding: Removal-Diffusion Neutrons and Secondary Capture Gammas](modules/07-coupled-multilayer-shielding-capture-gammas.md) | 7 | 5 |
| 8 | [Neutron Activation Kinetics, Burnup Correction, and Shutdown Decay Inventory](modules/08-neutron-activation-kinetics-shutdown-inventory.md) | 7 | 5 |
| 9 | [Radiation Damage Microstructure: Cascade Efficiency, Point-Defect Rate Theory, and Sink Strength](modules/09-radiation-damage-kinetics-rate-theory.md) | 7 | 5 |
| 10 | [Irradiation Swelling, Irradiation Creep, and Embrittlement in Structural Alloys](modules/10-irradiation-swelling-creep-embrittlement.md) | 9 | 5 |
| 11 | [Cladding Corrosion, Oxidation Kinetics, and Hydrogen Pickup Embrittlement](modules/11-cladding-oxidation-hydriding-embrittlement.md) | 7 | 5 |
| 12 | [Oxide Fuel Thermal Performance: Conductivity Integral, Restructuring, and Fission-Gas Release](modules/12-oxide-fuel-conductivity-restructuring-fgr.md); [Virtual Lab: Synthetic Two-Phase Loop, DNBR, and Fuel-Cladding Trace Reconciliation](labs/thermal-hydraulics-materials-lab.md) | 13 | 9 |
| 13 | [Coupled Thermal-Hydraulic, Shielding, and Fuel-Materials Design Margins](modules/14-coupled-thermal-hydraulics-shielding-materials.md); [Coupled Thermal-Hydraulic & Fuel-Materials Screening Project Guide (Optional, Ungraded)](assignments/th-materials-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Multi-Physics Physical Limits](modules/15-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination and Parameter Identifiability](modules/16-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.5.1, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and engineering-confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice items, including 2 multi-criterion structured analytic-rubric items added in 0.5.0 covering cosine-channel DNBR / CHF thermal margins and cladding hoop-stress / dpa-swelling materials budgets, with 17 seeded `authored-variants-v1` variants preserved), 80 retrieval cards, 1 synthetic CSV thermal-hydraulics and materials virtual lab (`labs/thermal-hydraulics-materials-lab.md`), 1 optional coupled thermal-hydraulics & fuel-materials screening project guide (`assignments/th-materials-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All channel geometries, drift-flux parameters, CHF correlations, shield attenuation constants, defect diffusivities, oxidation rates, and fuel conductivity curves are original synthetic teaching models. Operational reactor licensing, NRC/international regulatory approval, operational startup/scram/control-rod pull recipes, isotopic enrichment or weapons-proliferation design, human biological radiation dosimetry or clinical radiotherapy, and commercial facility distribution are strictly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 22.312, 22.313J, 22.14) and public technical references (DOE Fundamentals Handbooks DOE-HDBK-1012/2-92, DOE-HDBK-1012/3-92, DOE-HDBK-1017/1-93, DOE-HDBK-1017/2-93, and NIST XCOM) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
