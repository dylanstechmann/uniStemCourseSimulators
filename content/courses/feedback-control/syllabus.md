# Feedback Control Systems

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative feedback control theory linking physical electromechanical and thermal plant modeling, Jacobian linearization, block-diagram reduction and Mason's gain formula, second-order transient response and RHP-zero undershoot proofs, steady-state error constants and disturbance rejection, Routh-Hurwitz stability and internal stability, root-locus synthesis, filtered PID control with back-calculation anti-windup and IMC tuning, lead/lag compensation, Bode gain and phase margins, Nyquist encirclements, sensitivity $S(s)/T(s)$ waterbed limits and pure time-delay bounds, state-space controllability/observability, Ackermann pole placement and Luenberger observers, Zero-Order Hold/Tustin discrete control, and multi-constraint compensator trade-offs across synthetic models.

## Prerequisites

Signals and Systems, Differential Equations, and Linear Algebra are required planned prerequisites (`course_ids: ["signals-and-systems", "differential-equations", "linear-algebra"]`), with Electrical Circuits I recommended (`recommended_course_ids: ["circuits-1"]`). These planned dependencies establish no university admission rule, licensing qualification, or academic credit.

## Authored outcomes

- Model linear time-invariant physical plants, reduce multi-loop block diagrams and signal-flow graphs via Mason's gain formula, and evaluate poles, zeros, and second-order transient performance metrics.
- Quantify closed-loop steady-state tracking errors ($K_p, K_v, K_a$), disturbance rejection, parameter sensitivity, and Routh-Hurwitz algebraic stability boundaries.
- Construct root-locus plots and synthesize classical PID controllers (with derivative filtering and anti-windup) as well as lead and lag compensators in the $s$-plane.
- Analyze open-loop frequency responses via Bode gain/phase margins and Nyquist encirclements, and bound closed-loop sensitivity $S(s)$, complementary sensitivity $T(s)$, and pure time-delay stability limits.
- Formulate state-space realizations, test Kalman controllability and observability, design full-state feedback pole placement and Luenberger observers, discretize loops via Zero-Order Hold and Tustin transformations, and reconcile synthetic step/frequency-sweep traces while preserving unrecorded channels and non-independent sweeps.
- Synthesize multi-constraint compensator trade-offs across damping, settling time, steady-state tracking, phase margin, and actuator effort, and distinguish mathematical model identifiability from physical hardware commissioning or regulatory claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Physical Plant Modeling, Block Diagrams, and Mason's Gain Formula](modules/01-physical-modeling-block-diagrams-masons-gain.md) | 8 | 5 |
| 2 | [First- and Second-Order Transient Response, Dominant Poles, and Extra Zeros](modules/02-first-second-order-transient-response-dominant-poles.md) | 8 | 5 |
| 3 | [Feedback Architecture, System Type, Steady-State Error Constants, and Disturbance Rejection](modules/03-steady-state-error-system-type-disturbance-rejection.md) | 8 | 5 |
| 4 | [BIBO vs. Internal Stability and the Routh-Hurwitz Criterion](modules/04-routh-hurwitz-stability-internal-stability.md) | 7 | 5 |
| 5 | [Root Locus Construction Rules, Asymptotes, Breakaway Points, and Gain Tuning](modules/05-root-locus-construction-parametric-tuning.md) | 8 | 5 |
| 6 | [PID Control Architectures, Derivative Filtering, and Integrator Anti-Windup](modules/06-pid-control-derivative-filtering-anti-windup.md) | 7 | 5 |
| 7 | [Lead, Lag, and Lead-Lag Compensator Design in the s-Plane](modules/07-lead-lag-compensation-s-plane-design.md) | 8 | 5 |
| 8 | [Frequency Response, Asymptotic Bode Plots, Gain Margin, and Phase Margin](modules/08-bode-analysis-gain-phase-margins.md) | 7 | 5 |
| 9 | [Cauchy Argument Principle and the Nyquist Stability Criterion](modules/09-nyquist-stability-criterion-encirclements.md) | 7 | 5 |
| 10 | [Sensitivity S(s), Complementary Sensitivity T(s), Waterbed Limits, and Time Delays](modules/10-sensitivity-robustness-waterbed-time-delay.md) | 8 | 5 |
| 11 | [State-Space Realizations, Matrix Exponential, Controllability, and Observability](modules/11-state-space-controllability-observability.md) | 7 | 5 |
| 12 | [Full-State Feedback Pole Placement and Luenberger Observers](modules/12-state-feedback-pole-placement-luenberger-observers.md); [Virtual Lab: Synthetic Step-Transient, Frequency-Sweep, and Delay-Margin Reconciliation](labs/loop-response-identification-lab.md) | 13 | 9 |
| 13 | [Discrete-Time Control: Sampling, Zero-Order Hold, Tustin Pre-Warping, and Jury Stability](modules/13-digital-control-z-plane-zoh-tustin.md); [Multi-Constraint Compensator Design Audit Project Guide (Optional, Ungraded)](assignments/compensator-design-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Classical and State-Space Loop Audits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination and Parameter Identifiability in Feedback Loops](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative scaling/regime tables, and physical-confounder diagnostics), 120 public practice items (with 17 seeded `authored-variants-v1` variants preserved across baseline numeric items, 12 derivation-level numeric items, 2 bounded rational-expression symbolic items, 2 interactive SVG graph items, and 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering lead-lag phase-margin budgeting and sensitivity peak $M_s$ / Bode waterbed diagnostics), 80 retrieval cards, 1 synthetic CSV loop-identification virtual lab (`labs/loop-response-identification-lab.md`), 1 optional multi-constraint compensator audit project guide (`assignments/compensator-design-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 zero-point Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All plants, frequency sweeps, step traces, time delays, state matrices, and compensator parameters are original synthetic teaching models. Physical hardware commissioning, industrial PLC or safety-interlock certification, aerospace flight-control qualification, closed-loop drug-delivery dosing, FDA/EMA regulatory clearance, and commercial controller deployment are explicitly out of scope. Workload remains unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and authored with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.004, 16.30, 6.302, and 2.171) and an open textbook reference (Engineering LibreTexts Introduction to Control Systems by K. Iqbal) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
