# Electrical Circuits II

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative AC and dynamic circuit analysis linking complex phasor nodal/mesh matrices, AC Thévenin/Norton port theorems and orthogonal multi-frequency RMS superposition, Boucherot complex power conservation and constrained vs. conjugate maximum power transfer, balanced three-phase Y/$\Delta$ networks and two-wattmeter power proofs, Faraday coupled-coil flux linkages and positive-definite magnetic energy bounds, ideal/Steinmetz practical transformers and autotransformer VA rating boost, second-order $RLC$ transients and logarithmic decrement, unilateral Laplace-domain circuits with Heaviside residue inversion and IVT/FVT proofs, rational transfer functions with pole-zero vector geometry and Hurwitz stability, Bode magnitude/phase asymptotes with exact quadratic peaking and maximum phase slope, series/parallel resonance with loaded vs. unloaded tank $Q_L$, passive $LC$ vs. active Sallen-Key Butterworth filters with gain sensitivity and finite-GBW distortion, two-port $Z/Y/h/ABCD$ matrices with Tellegen reciprocity and image impedance, and Fourier-series periodic steady-state response across synthetic models.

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
| 1 | [Sinusoidal Phasors, Complex Impedance, Admittance & AC Network Theorems](modules/01-phasors-complex-impedance-network-theorems.md) | 7 | 5 |
| 2 | [AC Instantaneous, Average, Reactive & Complex Power and Power-Factor Correction](modules/02-ac-complex-power-power-factor-correction.md) | 8 | 5 |
| 3 | [Balanced Three-Phase Y- and Delta-Connected Systems & Three-Phase Power](modules/03-balanced-three-phase-y-delta-power.md) | 7 | 5 |
| 4 | [Magnetically Coupled Circuits, Mutual Inductance, Dot Convention & Stored Energy](modules/04-mutual-inductance-dot-convention-energy.md) | 7 | 5 |
| 5 | [Ideal Transformers, Impedance Reflection & Multi-Winding / Autotransformer Matching](modules/05-ideal-transformers-impedance-reflection.md) | 7 | 5 |
| 6 | [Second-Order RLC Transients: Natural, Step & Complete Time-Domain Response](modules/06-second-order-rlc-transients.md) | 7 | 5 |
| 7 | [Laplace-Domain Circuit Analysis with Nonzero Initial Conditions](modules/07-laplace-circuits-initial-conditions.md) | 7 | 5 |
| 8 | [Network Transfer Functions, Convolution, Pole-Zero Maps & BIBO Stability](modules/08-transfer-functions-poles-zeros-stability.md) | 7 | 5 |
| 9 | [Bode Magnitude and Phase Plots: Asymptotes, Corner Corrections & RHP Zeros](modules/09-bode-magnitude-phase-asymptotes.md) | 7 | 5 |
| 10 | [Series and Parallel Resonance, Quality Factor Q & Bandwidth Scaling](modules/10-series-parallel-resonance-q-factor.md) | 10 | 5 |
| 11 | [Passive and Active Butterworth & Sallen-Key Filters](modules/11-passive-active-butterworth-sallen-key-filters.md) | 7 | 5 |
| 12 | [Two-Port Networks: Z, Y, h, and ABCD Parameters, Reciprocity & Interconnections](modules/12-two-port-networks-z-y-h-abcd.md); [Virtual Lab: Synthetic Three-Phase Power, Series Resonance & Bode Trace Reconciliation](labs/circuits-2-bench-traces-lab.md) | 14 | 9 |
| 13 | [Fourier Series & Periodic Steady-State Circuit Response](modules/13-fourier-series-periodic-steady-state.md); [Coupled Three-Phase, Transformer & Active-Filter Network Design Project Guide (Optional, Ungraded)](assignments/filter-power-network-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled AC Power, Transformer, Filter & Harmonic Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Network Model Discrimination & Parameter Identifiability](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (with first-principles derivations, scaling tables, and bench confounders across Modules 01–12), 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, including 12 derivation-level numeric items added in 0.2.0 and 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV AC/resonance/Bode virtual lab (`labs/circuits-2-bench-traces-lab.md`), 1 optional coupled power-transformer-filter project guide (`assignments/filter-power-network-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded, formative-only practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All circuits, three-phase buses, coupled coils, filter prototypes, bench traces, and harmonic spectra are original synthetic teaching models. Utility-grid protection relay coordination, NEC/IEEE electrical licensing, high-voltage switching procedures, clinical biomedical device regulatory approval (FDA/IEC 60601), patient-contact leakage current limits, human physiological stimulation/dosing, and commercial product distribution are explicitly excluded. Nonlinear semiconductor switching converters and distributed microwave transmission lines are out of scope. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.002, 6.003, 6.061, 6.071J) and open technical references (OpenStax University Physics Vol. 2 Ch. 14–15, Engineering LibreTexts Fiore AC Circuits and Operational Amplifiers) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
