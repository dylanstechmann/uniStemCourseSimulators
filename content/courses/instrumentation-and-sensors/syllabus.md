# Instrumentation and Sensors

**Maturity: partial. Version: 0.3.0.**

First-principles quantitative engineering of physical and chemical measurement chains linking static calibration curves and GUM Type A/B uncertainty propagation, first- and second-order sensor dynamics, resistive Wheatstone bridges, RTDs, NTC thermistors, Seebeck thermocouples, differential capacitive and piezoelectric charge transducers, photodiode transimpedance amplifiers, Nernst potentiometric and amperometric electrochemical probes, three-op-amp instrumentation amplifiers, thermal/shot/$1/f$ noise budgets, lock-in modulation and anti-aliasing filters, ADC ENOB and aperture jitter, weighted least-squares (WLS) calibration, and end-to-end sensor-DAQ identifiability across synthetic models. Original, unreviewed, and formative-only.

## Prerequisites

Electrical Circuits I (`course_ids: ["circuits-1"]`) is the required planned prerequisite, with Analog Electronics and Probability and Statistics (`recommended_course_ids: ["analog-electronics", "statistics"]`) recommended. These project-planned relationships establish no university equivalency, accreditation, or academic credit.

## Authored outcomes

- Quantify static sensor transfer functions, calibration nonlinearity, GUM Type A/B combined standard uncertainty, and first- and second-order dynamic sensor response margins.
- Formulate and evaluate physical transducer models across resistive Wheatstone bridges, thermal sensors (RTDs, thermistors, thermocouples), capacitive/LVDT/piezoelectric transducers, optical photodiodes, and Nernst/amperometric electrochemical probes.
- Design and analyze analog front-end conditioning circuits—including three-op-amp instrumentation amplifiers, CMRR and bias return paths, thermal/shot/$1/f$ noise budgets, synchronous lock-in modulation, anti-aliasing filters, and ADC ENOB/jitter limits.
- Reconcile multi-channel synthetic bridge, RTD, noise-floor, and ADC trace records while preserving blank unrecorded channels and non-independent parameter sweeps.
- Compute heteroscedastic weighted least-squares (WLS) sensor calibrations, chi-square goodness-of-fit diagnostics, and coupled transducer-to-ADC trade-offs across synthetic design constraints.
- Synthesize end-to-end sensor-DAQ architectures and distinguish mathematical model identifiability from clinical diagnosis, medical-device regulatory approval, commercialization, or human dosing claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Metrology Fundamentals, Static Calibration & GUM Uncertainty Propagation](modules/01-metrology-static-calibration-gum-uncertainty.md) | 7 | 5 |
| 2 | [First-Order Dynamic Sensor Response: Thermal & Fluid Probes](modules/02-first-order-sensor-dynamics.md) | 7 | 5 |
| 3 | [Second-Order Dynamic Sensor Response: Seismic & MEMS Accelerometers](modules/03-second-order-sensor-dynamics.md) | 7 | 5 |
| 4 | [Resistive Transducers, Strain Gauges & Wheatstone Bridges](modules/04-resistive-strain-wheatstone-bridges.md) | 9 | 5 |
| 5 | [Temperature Sensors: RTDs, NTC Thermistors & Seebeck Thermocouples](modules/05-temperature-sensors-rtd-thermistor-thermocouple.md) | 7 | 5 |
| 6 | [Capacitive, Inductive (LVDT), Hall-Effect & Piezoelectric Transducers](modules/06-capacitive-lvdt-hall-piezo-transducers.md) | 7 | 5 |
| 7 | [Optical Sensors, Photodiodes & Transimpedance Amplifiers](modules/07-optical-sensors-photodiodes-tia.md) | 7 | 5 |
| 8 | [Electrochemical Transducers: Nernst Potentiometry & Amperometric Probes](modules/08-electrochemical-nernst-amperometric-sensors.md) | 7 | 5 |
| 9 | [Instrumentation Amplifiers, CMRR, Bias Return Paths & Ground Loops](modules/09-instrumentation-amplifiers-cmrr-ground-loops.md) | 7 | 5 |
| 10 | [Sensor Noise Budgets: Thermal, Shot, 1/f Flicker & SNR Floors](modules/10-sensor-noise-budgets-snr.md) | 8 | 5 |
| 11 | [Synchronous Lock-In Detection, Anti-Aliasing Filters & Nyquist Margins](modules/11-lock-in-detection-anti-aliasing.md) | 7 | 5 |
| 12 | [Analog-to-Digital Conversion: Quantization, ENOB, Aperture Jitter & Settling](modules/12-adc-quantization-enob-aperture-jitter.md); [Virtual Lab: Synthetic Multi-Channel Bridge, RTD & ADC Trace Reconciliation](labs/sensor-channel-trace-lab.md) | 14 | 9 |
| 13 | [Coupled Transducer-to-ADC Chain Trade-Offs](modules/13-coupled-sensor-chain-tradeoffs.md); [Multi-Constraint Sensor-DAQ Audit Project Guide (Optional, Ungraded)](assignments/sensor-daq-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Weighted Least-Squares Calibration & Uncertainty](modules/14-cumulative-wls-calibration-synthesis.md); [Case Analysis: Sensor Model Identifiability & Orthogonal Diagnostic Probes](modules/15-sensor-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and model-breakdown/hardware-confounder diagnostics), 118 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV multi-channel trace virtual lab (`labs/sensor-channel-trace-lab.md`), 1 optional sensor-DAQ audit project guide (`assignments/sensor-daq-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 zero-point Case studio entries. All checks are ungraded formative practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All transducers, bridge tolerances, amplifier parameters, trace tables, and candidate configurations are original synthetic teaching models. Clinical diagnosis, medical-device regulatory approval or clearance (FDA 510(k)/PMA, EMA, CE MDR), commercial manufacturing or distribution, and human or patient dosing protocols are strictly excluded. Workload remains unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 20.309, 6.071J, 6.101) and public technical references (NIST TN 1297, NIST/SEMATECH Engineering Statistics Handbook, Engineering LibreTexts, Chemistry LibreTexts, Analog Devices University Chapter 20) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
