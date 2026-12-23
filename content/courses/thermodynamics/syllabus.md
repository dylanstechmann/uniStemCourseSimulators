# Engineering Thermodynamics

**Maturity: partial. Version: 0.3.0.**

Quantitative Year 2 engineering thermodynamics connecting equilibrium $P\text{-}v\text{-}T$ property surfaces, real-gas compressibility and cubic equations of state, closed- and steady-flow First Law balances, Second Law entropy generation and Gouy–Stodola exergy destruction, vapor and gas power cycles, refrigeration cycles, Maxwell property relations, psychrometrics, reacting combustion exergy, and phase/chemical equilibrium across synthetic models.

## Prerequisites

Recommended sequence: General Chemistry II (`general-chemistry-2`) and Calculus II (`calculus-2`). These project-planned dependencies do not establish any university's admission, transfer credit, or course-equivalency rules.

## Authored outcomes

- Apply equilibrium state postulates, quality interpolation, real-gas compressibility factors, and cubic equations of state to evaluate thermodynamic properties across pure-substance and synthetic gas models.
- Formulate closed-system and steady-flow control-volume First Law energy balances for moving-boundary paths, nozzles, turbines, compressors, throttling valves, and heat exchangers.
- Quantify Second Law bounds, entropy generation rates, isentropic efficiencies, Gouy–Stodola exergy destruction, and Second-Law efficiencies across thermal devices and cycles.
- Analyze ideal and actual Rankine vapor power cycles, Otto/Diesel/Brayton gas power cycles, and vapor-compression/absorption refrigeration cycles using synthetic working-fluid data.
- Derive and apply Maxwell relations, Clapeyron/Clausius–Clapeyron phase slopes, Joule–Thomson coefficients, departure functions, gas-mixture laws, and moist-air psychrometrics.
- Evaluate reacting-mixture enthalpy of formation, adiabatic flame temperature, combustion exergy, and chemical-equilibrium $K_p(T)$ shifts, and reconcile multi-device synthetic cycle traces under explicit non-operational boundaries.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts (118 items total), and retrieval card counts (80 cards total).

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Thermodynamic Systems, Equilibrium, P-v-T Surfaces & Quality Interpolation](modules/01-systems-pvt-quality.md) | 7 | 5 |
| 2 | [Ideal Gas vs. Real-Gas Compressibility (Z), van der Waals & Cubic EOS Bounds](modules/02-real-gas-eos-compressibility.md) | 7 | 5 |
| 3 | [Closed-System First Law, Moving-Boundary Work, Polytropic Processes & Internal Energy](modules/03-closed-system-first-law.md) | 8 | 5 |
| 4 | [Steady-Flow Control-Volume First Law: Nozzles, Turbines, Compressors, Throttling & Heat Exchangers](modules/04-steady-flow-control-volumes.md) | 8 | 5 |
| 5 | [Second Law, Kelvin-Planck & Clausius Statements, Carnot Cycle & Clausius Inequality](modules/05-second-law-carnot-clausius.md) | 9 | 5 |
| 6 | [Entropy Balances, T ds Relations, Isentropic Efficiencies & Entropy Generation](modules/06-entropy-tds-isentropic-efficiency.md) | 7 | 5 |
| 7 | [Exergy (Availability), Reversible Work, Irreversibility & Gouy-Stodola Theorem](modules/07-exergy-availability-gouy-stodola.md) | 7 | 5 |
| 8 | [Vapor Power Cycles: Ideal/Actual Rankine, Superheat, Reheat & Regeneration](modules/08-vapor-power-rankine-cycles.md) | 7 | 5 |
| 9 | [Gas Power Cycles: Otto, Diesel & Brayton with Regeneration, Intercooling & Reheat](modules/09-gas-power-otto-diesel-brayton.md) | 7 | 5 |
| 10 | [Refrigeration & Heat Pump Cycles: Vapor-Compression COP, Cascade & Absorption Boundaries](modules/10-refrigeration-heat-pump-cycles.md) | 7 | 5 |
| 11 | [Thermodynamic Property Relations: Maxwell Relations, Clapeyron, Joule-Thomson & Departures](modules/11-property-relations-maxwell-departures.md) | 7 | 5 |
| 12 | [Non-Reacting Gas Mixtures & Psychrometrics: Dalton, Amagat & Adiabatic Saturation](modules/12-gas-mixtures-psychrometrics.md); [Virtual Lab: Multi-Device First-Law, Second-Law & Exergy Reconciliation](labs/thermodynamics-cycle-exergy-lab.md) | 13 | 9 |
| 13 | [Reacting Mixtures: Enthalpy of Formation, Adiabatic Flame Temperature & Combustion Exergy](modules/13-reacting-mixtures-combustion-exergy.md); [Integrative Thermodynamic Cycle Screening & Exergy Design Project Guide (Optional, Ungraded)](assignments/thermodynamic-cycle-project-guide.md) | 12 | 8 |
| 14 | [Phase & Chemical-Reaction Equilibrium: Chemical Potential, Fugacity & K_p(T) van 't Hoff](modules/14-phase-chemical-equilibrium.md); [Cumulative Synthesis & Model-Identifiability Case Analysis](modules/15-cumulative-synthesis-identifiability.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and engineering-confounder diagnostics), 118 public practice items (across `numeric`, `symbolic`, `graph`, `data_interpretation`, `single_choice`, `multiple_select`, and `structured` formats, with 17 seeded `authored-variants-v1` variants on key quantitative items), 80 retrieval cards, 1 synthetic CSV cycle/exergy virtual lab (`labs/thermodynamics-cycle-exergy-lab.md`), 1 optional integrative cycle screening project guide (`assignments/thermodynamic-cycle-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All working fluids, state tables, flow traces, and cycle candidates are original synthetic models. Physical boiler/turbine/compressor operating procedures, burner tuning, refrigerant charging, pressure-vessel code compliance (ASME/OSHA/NRC), clinical translation, human dosing, regulatory approval pathways (FDA/EMA), distribution, and commercialization are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 16.050, 5.60, 10.40, 3.020) and conceptual references (OpenStax University Physics Vol. 2 Ch. 3 and Ch. 4; NIST Chemistry WebBook Fluid Properties) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
