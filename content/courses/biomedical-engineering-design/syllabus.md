# Biomedical Engineering Design

**Maturity: partial. Version: 0.4.0.**

Quantitative upper-division biomedical engineering design linking functional specification Jacobians, correlated variance propagation, HTM Abbe offsets, and V-model traceability, exact-constraint kinematic couplings and Hertzian contact stiffness/actuator sizing, Krogh cylinder radial-axial oxygen transport, Michaels countercurrent hollow-fiber membrane separators and ultrafiltration sieving, Basquin–Goodman–Miner cyclic fatigue and Paris-law crack-growth life, Bigelow thermal sterilization lethality and Arrhenius/radiation polymer compatibility, bioinstrumentation isolation barriers, electrode-imbalance CMRR, and DRL feedback, low-noise analog front-end white/flicker spectral integration and oversampled ADC quantization budgets, conceptual energy-tissue SAR/Pennes/Arrhenius thermal integrals, Fault Tree minimal cut sets, Weibull hazard scaling, and quantitative FMEA reliability, crossed ANOVA Gage R&R, statistical tolerance intervals, and $C_{pk}$ sampling uncertainty, Bender-shifted tolerance stacks and binomial OC-curve verification sampling, and multi-subsystem design verification across synthetic models.

## Prerequisites

Instrumentation and Sensors, Materials Science for Engineers, Thermodynamics and Transport, and Probability and Statistics are required planned prerequisites (`course_ids: ["instrumentation-and-sensors", "materials-science", "transport", "statistics"]`). Cellular Biomechanics & Mechanobiology and Engineering Design and Experimental Methods are recommended planned preparations (`recommended_course_ids: ["cellular-biomechanics", "engineering-design-experimental-methods"]`). These planned relationships establish no university equivalency, accreditation, or academic credit.

## Authored outcomes

- Formulate quantitative engineering specifications, sensitivity Jacobians, worst-case versus root-sum-square error budgets, V-model verification traceability, kinematic couplings, and precision actuator sizing.
- Analyze Krogh cylinder oxygen transport reaction-diffusion limits and size countercurrent hollow-fiber membrane separators using overall mass-transfer effectiveness and Hagen-Poiseuille hydraulics.
- Evaluate cyclic biomaterial fatigue lifetimes using Basquin-Goodman-Miner models and assess sterilization compatibility across thermal, hydrolytic, and radiation chain-scission bounds.
- Design bioinstrumentation isolation barriers, common-mode rejection bridges, low-noise analog front-end bandwidth/ADC budgets, and conceptual steady-state energy-tissue bioheat and Arrhenius bounds.
- Quantify system reliability via Fault Tree minimal cut sets and FMEA allocations, compute normal tolerance intervals, process capability, ANOVA Gage R&R, tolerance stacks, and reconcile synthetic verification traces.
- Synthesize coupled multi-subsystem biomedical instrument constraints, conduct an ungraded conceptual candidate verification review, and distinguish mathematical parameter identifiability from clinical or regulatory claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Quantitative Functional Specifications, Error Budgeting & V-Model Traceability](modules/01-functional-specs-error-budgeting-v-model.md) | 7 | 5 |
| 2 | [Kinematic Coupling, Exact Constraint & Precision Actuator Sizing](modules/02-kinematic-coupling-exact-constraint-sizing.md) | 7 | 5 |
| 3 | [Krogh Cylinder Oxygen Transport & Tissue Diffusion-Reaction Bounds](modules/03-krogh-cylinder-oxygen-transport.md) | 7 | 5 |
| 4 | [Membrane Separators, Countercurrent Dialyzer KoA & Hollow-Fiber Sizing](modules/04-membrane-separators-dialyzer-sizing.md) | 8 | 5 |
| 5 | [Biomaterial Cyclic Fatigue, Basquin-Goodman Life & Miner Damage Accumulation](modules/05-cyclic-fatigue-goodman-miner-damage.md) | 8 | 5 |
| 6 | [Sterilization Physics, Polymer Thermal-Hydrolytic Margins & Shelf-Life Scaling](modules/06-sterilization-compatibility-thermal-hydrolytic.md) | 7 | 5 |
| 7 | [Bioinstrumentation Isolation Barriers, Leakage Budgets & Common-Mode Rejection](modules/07-bioinstrumentation-isolation-leakage-cmrr.md) | 8 | 5 |
| 8 | [Low-Noise Analog Front-Ends, Noise Spectral Integration & ADC Quantization Budgets](modules/08-low-noise-afe-spectral-adc-budgets.md) | 7 | 5 |
| 9 | [Energy-Tissue Coupling: SAR, Pennes Bioheat Steady-State & Thermal Damage Integrals](modules/09-energy-tissue-sar-bioheat-integrals.md) | 8 | 5 |
| 10 | [Reliability Architecture, Fault Tree Cut Sets & Quantitative FMEA Budgets](modules/10-reliability-fta-fmea-budgets.md) | 7 | 5 |
| 11 | [Statistical Tolerance Intervals, Process Capability & Gage R&R Metrology](modules/11-statistical-tolerance-intervals-gage-rr.md) | 7 | 5 |
| 12 | [Mechanical Tolerance Stacks, Clearance Margins & Design-Verification Sample Sizing](modules/12-tolerance-stacks-verification-sampling.md); [Virtual Lab: Synthetic Verification-Trace, Gage R&R & Isolation-Thermal Reconciliation](labs/verification-trace-lab.md) | 14 | 9 |
| 13 | [Coupled Multi-Subsystem Biomedical Instrument Design Trade-Offs](modules/13-coupled-biomedical-instrument-tradeoffs.md); [Coupled Biomedical Instrument Verification Audit Project Guide (Optional, Ungraded)](assignments/biomedical-instrument-review-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Conservation & Design Margin Chains](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Biomedical Design Models](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version `0.4.0`): 17 modules/lessons (with Wave 6H first-principles KaTeX derivations, scaling/regime tables, and engineering-confounder sections across core modules 01–12), 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, including 2 symbolic and 2 interactive graph items added in 0.3.0, 12 derivation-level numeric items added in 0.2.0, and 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV verification-trace virtual lab (`labs/verification-trace-lab.md`), 1 optional coupled biomedical instrument verification audit project guide (`assignments/biomedical-instrument-review-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All geometries, transport parameters, fatigue coefficients, bioinstrumentation specs, SAR values, and verification traces are original synthetic teaching models. Clinical translation, clinical trial execution, FDA 510(k)/PMA/De Novo or EMA regulatory approval pathways, IEC 60601 electrical-safety certifications, ISO 13485 quality-system audits, medical device commercialization/distribution, and human patient dosing or clinical treatment protocols are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.75, 2.782J, 20.309, 6.071J, 2.72, 10.302) and public technical references (NIST/SEMATECH e-Handbook of Statistical Methods, Engineering LibreTexts Mechanics of Materials) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
