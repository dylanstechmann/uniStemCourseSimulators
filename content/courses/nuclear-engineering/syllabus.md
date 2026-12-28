# Nuclear Engineering: Neutron Transport & Reactor Physics

**Maturity: partial. Version: 0.5.0.**

First-principles quantitative nuclear engineering linking nuclear binding and reaction $Q$-values, Bateman decay chains, microscopic/macroscopic neutron cross sections, elastic moderation, Fick's-law diffusion, bare and reflected criticality balances, point reactor kinetics, reactivity feedback, xenon/samarium poisoning, Way–Wigner decay heat, gamma/neutron shielding with buildup, introductory 1D fuel-pin thermal margins, NRT displacement damage, and coupled core–shielding trade-offs across synthetic models.

## Prerequisites

Calculus III, Differential Equations, Physics: Electricity & Magnetism, Engineering Thermodynamics, and Materials Science are required planned prerequisites (`course_ids: ["calculus-3", "differential-equations", "physics-em", "thermodynamics", "materials-science"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Quantify nuclear binding energies, reaction $Q$-values, kinematic thresholds, radioactive decay chains (Bateman equations), and macroscopic neutron reaction rates across thermal and fast spectra.
- Formulate neutron elastic-scattering moderation kinematics, slowing-down density, Fick's-law neutron diffusion, extrapolation boundaries, and bare or reflected multi-group criticality balances.
- Analyze point-reactor kinetics with delayed neutrons, inhour reactivity-period relations, prompt-jump transients, temperature/void feedback, and xenon-135 / samarium-149 fission-product poisoning.
- Compute decay heat power trajectories, burnup fuel-depletion balances, photon/neutron attenuation with point-kernel buildup factors, introductory 1D fuel-pin thermal margins, and displacement-damage / gas-production metrics.
- Reconcile synthetic criticality, inhour/xenon transient, and gamma-shielding traces while preserving blank unrecorded channels and non-independent correlated records.
- Synthesize coupled neutronic, thermal, shielding, and radiation-damage constraints across synthetic reactor-shielding concepts and distinguish mathematical model identifiability from operational or regulatory claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Nuclear Binding Energy, Mass Defect, Reaction Q-Values, Thresholds & Bateman Decay Chains](modules/01-binding-energy-q-values-decay-chains.md) | 7 | 5 |
| 2 | [Neutron Interactions, Cross Sections, Mean Free Path & 1/v Reaction Rates](modules/02-neutron-cross-sections-flux-reaction-rates.md) | 8 | 5 |
| 3 | [Neutron Moderation, Elastic Scattering Kinematics, Logarithmic Decrement & Slowing-Down Density](modules/03-neutron-moderation-slowing-down.md) | 7 | 5 |
| 4 | [One-Speed Neutron Transport vs. Fick's-Law Diffusion, Extrapolation Distance & Diffusion Length](modules/04-neutron-transport-ficks-diffusion.md) | 7 | 5 |
| 5 | [Reactor Criticality I: Four-Factor & Six-Factor Formulas and One-Group Bare Core Buckling](modules/05-reactor-criticality-four-six-factor-bare-cores.md) | 9 | 5 |
| 6 | [Reactor Criticality II: Reflected Cores, Reflector Savings & Two-Group Neutron Balance](modules/06-reflected-cores-two-group-balance.md) | 7 | 5 |
| 7 | [Point Reactor Kinetics: Delayed Neutrons, Inhour Equation, Prompt-Jump Approximation & Reactivity Units](modules/07-point-reactor-kinetics-inhour-prompt-jump.md) | 8 | 5 |
| 8 | [Reactivity Feedback & Xenon-135 / Samarium-149 Fission-Product Poisoning](modules/08-reactivity-feedback-xenon-samarium-poisoning.md) | 8 | 5 |
| 9 | [Decay Heat Generation, Shutdown Cooling Energy Budgets & Fuel Burnup Depletion Balances](modules/09-decay-heat-shutdown-cooling-burnup.md) | 7 | 5 |
| 10 | [Photon & Neutron Radiation Attenuation, Mass Attenuation Coefficients & Point-Kernel Buildup Factors](modules/10-photon-neutron-attenuation-buildup.md) | 7 | 5 |
| 11 | [Core Thermal Limits: Axial Cosine Heat Flux, 1D Fuel-Pin Conduction & Coolant Enthalpy Rise](modules/11-core-thermal-limits-pin-conduction.md) | 7 | 5 |
| 12 | [Radiation-Material Damage Metrics: NRT-DPA Scaling & Transmutation Gas Budgets](modules/12-radiation-material-damage-dpa-transmutation.md); [Virtual Lab: Synthetic Criticality, Inhour Kinetics & Gamma-Shielding Reconciliation](labs/nuclear-kinetics-shielding-lab.md) | 13 | 9 |
| 13 | [Coupled Neutronic, Thermal & Shielding Multi-Constraint Trade-Offs](modules/13-coupled-neutronic-thermal-shielding-tradeoffs.md); [Coupled Core–Shielding Multi-Constraint Audit Project Guide (Optional, Ungraded)](assignments/core-shielding-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Multi-Physics Physical Limits in a Synthetic Core–Shield System](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Nuclear Systems](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.5.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and model-breakdown/engineering-confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice items, including 2 multi-criterion structured analytic-rubric items added in 0.5.0 covering six-factor $k_\text{eff}$ / reactivity margins and coupled point-kinetics / decay-heat cooling budgets, with 17 seeded `authored-variants-v1` variants preserved), 80 retrieval cards, 1 synthetic CSV criticality/kinetics/shielding virtual lab (`labs/nuclear-kinetics-shielding-lab.md`), 1 optional core–shielding audit project guide (`assignments/core-shielding-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All cores, cross sections, flux traces, thermal resistances, buildup coefficients, and damage parameters are original synthetic teaching models. Reactor operating authorization or licensing, NRC/international regulatory compliance, operational startup/scram/control-rod recipes, isotopic enrichment or weapons-proliferation design, human biological radiation dosing or clinical radiotherapy, and commercial facility distribution are explicitly excluded. Full two-phase boiling thermal-hydraulics and subchannel CHF correlations are deferred to `nuclear-thermal-hydraulics-materials`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 22.01, 22.02, 22.05, 22.06) and public technical references (NIST XCOM, BNL NNDC NuDat 3, OpenStax University Physics Vol. 3 Ch. 10) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
