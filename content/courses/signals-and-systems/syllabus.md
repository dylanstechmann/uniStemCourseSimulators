# Signals and Systems

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative continuous- and discrete-time signals and linear time-invariant systems linking signal energy/power and transformations, linearity/time-invariance/causality and impulse sifting, continuous-time convolution and BIBO stability, discrete-time convolution and difference equations, CTFS/CTFT/DTFS/DTFT Fourier representations and Parseval's theorem, DFT/FFT complexity and spectral windowing, Nyquist sampling and aliasing with zero-order hold reconstruction, bilateral/unilateral Laplace and Z-transforms (ROC and pole–zero stability), continuous/discrete filter frequency response and group delay, and coupled signal-chain trade-offs across synthetic models.

## Prerequisites

Differential Equations and Linear Algebra are required planned prerequisites (`course_ids: ["differential-equations", "linear-algebra"]`), with Electrical Circuits I recommended (`recommended_course_ids: ["circuits-1"]`). These planned relationships establish no university equivalency, licensing, or academic credit.

## Authored outcomes

- Classify continuous- and discrete-time signals and systems by symmetry, energy/power, linearity, time-invariance, causality, and invertibility, and evaluate impulse sifting and LTI eigenfunction responses.
- Compute continuous- and discrete-time LTI convolution integrals/sums, solve linear constant-coefficient difference equations via zero-input/zero-state decomposition, and verify BIBO stability via $L_1$/$\ell_1$ impulse norms.
- Formulate CTFS, CTFT, DTFS, DTFT, and DFT/FFT representations, apply Parseval's theorem and time–frequency duality, and quantify spectral leakage and windowing trade-offs.
- Analyze uniform impulse-train sampling, Nyquist bounds, frequency folding/aliasing, zero-order-hold distortion, bilateral/unilateral Laplace and Z-transform ROCs, and pole–zero stability criteria.
- Reconcile synthetic aliasing, FFT bin-spacing, and Butterworth attenuation traces while preserving blank unrecorded channels and correlated sweep provenance.
- Synthesize coupled passband droop, anti-aliasing image rejection, analog/ZOH/FIR group delay, and pole-radius constraints across synthetic signal chains and distinguish mathematical model identifiability from hardware or regulatory claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Continuous- and Discrete-Time Signals: Symmetry, Energy/Power, and Transformations](modules/01-ct-dt-signals-energy-power-transformations.md) | 7 | 5 |
| 2 | [System Properties and Impulse Representation: Linearity, Time-Invariance, Causality, and Eigenfunctions](modules/02-system-properties-linearity-time-invariance.md) | 7 | 5 |
| 3 | [Continuous-Time LTI Convolution Integral, Impulse Response, and BIBO Stability](modules/03-ct-lti-convolution-bibo-stability.md) | 7 | 5 |
| 4 | [Discrete-Time LTI Convolution Sum, Difference Equations, and Impulse/Step Response](modules/04-dt-lti-convolution-difference-equations.md) | 9 | 5 |
| 5 | [Continuous-Time Fourier Series (CTFS): Harmonics, Dirichlet Conditions, Parseval, and Gibbs Phenomenon](modules/05-ct-fourier-series-parseval-gibbs.md) | 7 | 5 |
| 6 | [Continuous-Time Fourier Transform (CTFT): Properties, Duality, and Energy Spectral Density](modules/06-ct-fourier-transform-properties-duality.md) | 7 | 5 |
| 7 | [Discrete-Time Fourier Series (DTFS) and Discrete-Time Fourier Transform (DTFT): Periodicity and Parseval](modules/07-dtfs-dtft-periodicity-parseval.md) | 7 | 5 |
| 8 | [Discrete Fourier Transform (DFT), Cooley–Tukey FFT Complexity, Spectral Leakage, and Windowing](modules/08-dft-fft-spectral-leakage-windowing.md) | 7 | 5 |
| 9 | [Sampling Theorem, Nyquist Rate, Aliasing, and Zero-Order-Hold Reconstruction](modules/09-nyquist-sampling-aliasing-reconstruction.md) | 8 | 5 |
| 10 | [Bilateral and Unilateral Laplace Transforms: Region of Convergence, Poles/Zeros, and Causal Stability](modules/10-laplace-transform-roc-pole-zero-stability.md) | 7 | 5 |
| 11 | [Z-Transform: Region of Convergence, Unit-Circle Stability, Partial Fractions, and Transfer Functions](modules/11-z-transform-roc-unit-circle-stability.md) | 7 | 5 |
| 12 | [Continuous- and Discrete-Time Filters: Magnitude Scaling, Phase, and Group Delay](modules/12-ct-dt-filters-frequency-response-group-delay.md); [Virtual Lab: Synthetic Impulse-Response, Spectral Windowing, and Aliasing Trace Reconciliation](labs/signals-spectral-aliasing-lab.md) | 15 | 9 |
| 13 | [Coupled Sampling, Anti-Aliasing Attenuation, Group Delay, and Digital Filter Trade-Offs](modules/13-coupled-sampling-filter-budget-tradeoffs.md); [Multi-Constraint Signal-Chain Design & Spectral Audit Project Guide (Optional, Ungraded)](assignments/signal-chain-audit-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Time–Frequency–Transform Duality in a Synthetic Signal Chain](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Pole–Zero Degeneracy, Aliasing Ambiguity, and Model Identifiability in Synthetic LTI Systems](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and practical signal-chain confounder diagnostics), 120 public practice items (numeric, symbolic, interactive graph, structured analytic-rubric, data interpretation, multiple-select, and single-choice, including 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering Nyquist sampling / aliasing / ZOH reconstruction and coupled anti-aliasing / latency / FFT budgets, alongside 2 symbolic and 2 interactive graph items, 17 seeded `authored-variants-v1` variants preserved across baseline numeric items, and 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV spectral/aliasing virtual lab (`labs/signals-spectral-aliasing-lab.md`), 1 optional signal-chain audit project guide (`assignments/signal-chain-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All signals, impulse responses, filter cutoffs, sample traces, and pole locations are original synthetic teaching models. RF spectrum licensing or FCC regulatory certification, clinical diagnostic monitoring (such as ECG/EEG clinical cutoffs or patient dosing), military radar/jamming engineering, and hardware PCB layout or silicon fabrication tolerances are explicitly excluded. Feedback-loop root-locus/Nyquist stability margins are developed in `feedback-control`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 6.003, RES.6-007, RES.6-008) and open-access references (Engineering LibreTexts Baraniuk et al.) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
