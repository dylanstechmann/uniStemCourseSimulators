# Electrical Circuits II

**Maturity: partial. Version: 0.1.0.**

First-principles quantitative AC and dynamic circuit analysis linking complex phasor impedance and network theorems, AC real/reactive/complex power and power-factor correction, balanced three-phase Y and $\Delta$ systems, mutual inductance and linear/ideal transformers, second-order $RLC$ time-domain transients, Laplace-domain circuits with nonzero initial conditions, transfer functions and BIBO/Routh stability, Bode magnitude and phase plots, series/parallel resonance and $Q$-factor, passive and active Butterworth/Sallen-Key filters, two-port $Z/Y/h/ABCD$ networks, and Fourier-series periodic steady-state response across synthetic models.

## Prerequisites

Electrical Circuits I is a required planned prerequisite (`course_ids: ["circuits-1"]`), and Signals and Systems is recommended (`recommended_course_ids: ["signals-and-systems"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Analyze sinusoidal steady-state linear networks using complex phasors, impedance/admittance matrices, AC Thevenin/Norton equivalents, and complex power conservation with shunt power-factor correction.
- Solve balanced three-phase Y/$\Delta$ networks, two-wattmeter power balances, magnetically coupled circuits with dot polarity, and ideal-transformer impedance-matching networks.
- Formulate second-order $RLC$ differential responses and unilateral Laplace-domain circuits with nonzero initial conditions to compute complete time waveforms, transfer functions, pole-zero maps, and BIBO/Routh stability.
- Construct Bode magnitude/phase responses, evaluate series/parallel resonance quality factor $Q$ and bandwidth, design passive/active Butterworth and Sallen-Key filters, and manipulate two-port $Z/Y/h/ABCD$ cascades.
- Compute periodic steady-state responses, Parseval harmonic power, Total Harmonic Distortion (THD), and true power factor via Fourier series, and reconcile synthetic multi-channel bench traces while preserving unrecorded channels and sweep provenance.
- Synthesize coupled three-phase, transformer, active-filter, and harmonic constraints and evaluate mathematical parameter identifiability without making operational utility-grid, licensing, or clinical safety claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Sinusoidal Phasors, Complex Impedance, Admittance & AC Network Theorems](modules/01-phasors-complex-impedance-network-theorems.md) | 6 | 4 |
| 2 | [AC Instantaneous, Average, Reactive & Complex Power and Power-Factor Correction](modules/02-ac-complex-power-power-factor-correction.md) | 6 | 4 |
| 3 | [Balanced Three-Phase Y- and Delta-Connected Systems & Three-Phase Power](modules/03-balanced-three-phase-y-delta-power.md) | 6 | 4 |
| 4 | [Magnetically Coupled Circuits, Mutual Inductance, Dot Convention & Stored Energy](modules/04-mutual-inductance-dot-convention-energy.md) | 6 | 4 |
| 5 | [Ideal Transformers, Impedance Reflection & Multi-Winding / Autotransformer Matching](modules/05-ideal-transformers-impedance-reflection.md) | 6 | 4 |
| 6 | [Second-Order RLC Transients: Natural, Step & Complete Time-Domain Response](modules/06-second-order-rlc-transients.md) | 6 | 4 |
| 7 | [Laplace-Domain Circuit Analysis with Nonzero Initial Conditions](modules/07-laplace-circuits-initial-conditions.md) | 6 | 4 |
| 8 | [Network Transfer Functions, Convolution, Pole-Zero Maps & BIBO Stability](modules/08-transfer-functions-poles-zeros-stability.md) | 6 | 4 |
| 9 | [Bode Magnitude and Phase Plots: Asymptotes, Corner Corrections & RHP Zeros](modules/09-bode-magnitude-phase-asymptotes.md) | 6 | 4 |
| 10 | [Series and Parallel Resonance, Quality Factor Q & Bandwidth Scaling](modules/10-series-parallel-resonance-q-factor.md) | 6 | 4 |
| 11 | [Passive and Active Butterworth & Sallen-Key Filters](modules/11-passive-active-butterworth-sallen-key-filters.md) | 6 | 4 |
| 12 | [Two-Port Networks: Z, Y, h, and ABCD Parameters, Reciprocity & Interconnections](modules/12-two-port-networks-z-y-h-abcd.md); [Virtual Lab: Synthetic Three-Phase Power, Series Resonance & Bode Trace Reconciliation](labs/circuits-2-bench-traces-lab.md) | 12 | 8 |
| 13 | [Fourier Series & Periodic Steady-State Circuit Response](modules/13-fourier-series-periodic-steady-state.md); [Coupled Three-Phase, Transformer & Active-Filter Network Design Project Guide (Optional, Ungraded)](assignments/filter-power-network-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled AC Power, Transformer, Filter & Harmonic Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Network Model Discrimination & Parameter Identifiability](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory: 17 modules/lessons, 102 public practice items (with 17 seeded `authored-variants-v1` variants across numeric items), 68 retrieval cards, 1 synthetic CSV AC/resonance/Bode virtual lab (`labs/circuits-2-bench-traces-lab.md`), 1 optional coupled power-transformer-filter project guide (`assignments/filter-power-network-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All circuits, three-phase buses, coupled coils, filter prototypes, bench traces, and harmonic spectra are original synthetic teaching models. Utility-grid protection relay coordination, NEC/IEEE electrical licensing, high-voltage switching procedures, clinical biomedical device regulatory approval (FDA/IEC 60601), patient-contact leakage current limits, human physiological stimulation/dosing, and commercial product distribution are explicitly excluded. Nonlinear semiconductor switching converters and distributed microwave transmission lines are out of scope. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.002, 6.003, 6.061, 6.071J) and open technical references (OpenStax University Physics Vol. 2 Ch. 14–15, Engineering LibreTexts Fiore AC Circuits and Operational Amplifiers) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
