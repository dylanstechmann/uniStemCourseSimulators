# Engineering Dynamics

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative engineering dynamics linking Cartesian and intrinsic path ($n$-$t$) particle kinematics, polar/cylindrical ($r$-$\theta$-$z$) motion and constrained cable systems, Newton–Euler particle kinetics, conservative work–energy potentials and efficiency, linear/angular impulse–momentum and oblique impact, planar rigid-body velocity via instantaneous centers, rotating-frame Coriolis acceleration, composite mass moments of inertia, planar rigid-body kinetics, rigid-body work–energy and eccentric impact, 3D Euler/gyroscopic moment equations, and undamped/damped free (viscous and Coulomb) and harmonically forced SDOF mechanical vibrations across synthetic models.

## Prerequisites

Classical Mechanics (`physics-mechanics`) and Calculus I (`calculus-1`) are required planned prerequisites (`course_ids: ["physics-mechanics", "calculus-1"]`), with Engineering Statics (`statics`) listed as recommended (`recommended_course_ids: ["statics"]`). These planned relationships establish no university equivalency, accreditation, professional licensure, or academic credit.

## Authored outcomes

- Formulate rectilinear, curvilinear ($n$-$t$), polar/cylindrical ($r$-$\theta$-$z$), and constrained relative particle kinematics across inertial and moving coordinate systems.
- Apply Newton–Euler kinetics, conservative work–energy balances, and linear/angular impulse–momentum principles—including central and oblique impact—to single-particle and multi-particle systems.
- Determine planar rigid-body velocities and accelerations via instantaneous centers, relative kinematic chains, and rotating-frame Coriolis terms, and compute composite mass moments of inertia using the parallel-axis theorem.
- Solve planar and 3D rigid-body kinetic equations (translation, fixed-axis rotation, general plane motion, eccentric impact, and Euler/gyroscopic moment equations) via force–moment, work–energy, and angular impulse–momentum balances.
- Quantify undamped and viscously damped SDOF free/forced mechanical vibration responses (logarithmic decrement, resonance magnification, base/force transmissibility) and reconcile synthetic multi-channel motion traces while preserving unrecorded channels and non-independent sweep provenance.
- Synthesize coupled rigid-body kinematic, kinetic, impact, and vibration-isolation constraints across synthetic rotor–pendulum–isolator concepts and distinguish mathematical model identifiability from physical certification or safety qualification.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Rectilinear & Curvilinear Particle Kinematics in Cartesian & Path (n-t) Coordinates](modules/01-particle-kinematics-cartesian-path.md) | 8 | 5 |
| 2 | [Polar (r-theta), Cylindrical Coordinates & Relative Constrained Particle Motion](modules/02-polar-cylindrical-relative-particle-kinematics.md) | 7 | 5 |
| 3 | [Newton–Euler Particle Kinetics in Inertial, Path (n-t), and Polar (r-theta) Frames](modules/03-particle-kinetics-newton-euler.md) | 7 | 5 |
| 4 | [Particle Work–Energy, Conservative Potentials, Power & Efficiency](modules/04-particle-work-energy-conservative-potentials.md) | 7 | 5 |
| 5 | [Linear & Angular Impulse–Momentum, Central Impact & Oblique Collisions](modules/05-impulse-momentum-oblique-impact.md) | 7 | 5 |
| 6 | [Planar Rigid-Body Kinematics: Translation, Fixed-Axis Rotation & Instantaneous Centers](modules/06-planar-rigid-body-kinematics-ic.md) | 7 | 5 |
| 7 | [Planar Relative Acceleration, Rotating Frames & Coriolis Acceleration](modules/07-planar-relative-acceleration-coriolis.md) | 7 | 5 |
| 8 | [Mass Moments of Inertia, Parallel-Axis Theorem, Radius of Gyration & Composite Bodies](modules/08-mass-moments-of-inertia-parallel-axis.md) | 7 | 5 |
| 9 | [Planar Rigid-Body Kinetics: Newton–Euler Equations for Translation, Fixed-Axis & General Plane Motion](modules/09-planar-rigid-body-kinetics-newton-euler.md) | 7 | 5 |
| 10 | [Planar Rigid-Body Work–Energy, Rolling Resistance & Eccentric Impact / Angular Impulse–Momentum](modules/10-rigid-body-work-energy-angular-momentum.md) | 8 | 5 |
| 11 | [Three-Dimensional Rigid-Body Kinematics, Inertia Tensor, Principal Axes & Euler Gyroscopic Equations](modules/11-three-dimensional-kinematics-euler-gyroscopic.md) | 7 | 5 |
| 12 | [SDOF Undamped & Viscously Damped Free Mechanical Vibrations](modules/12-sdof-free-damped-vibrations.md); [Virtual Lab: Synthetic Inertial, Impact & Damped-Oscillation Trace Reconciliation](labs/dynamics-kinetics-vibration-lab.md) | 16 | 9 |
| 13 | [Harmonically Forced SDOF Vibrations, Resonance Magnification, Transmissibility & Coupled Trade-Offs](modules/13-forced-vibrations-transmissibility-tradeoffs.md); [Coupled Rotor–Pendulum–Vibration-Isolator Audit Project Guide (Optional, Ungraded)](assignments/rotor-isolator-audit-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Coupled Kinematics, Kinetics, Impact & Vibration Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Mechanical Systems](modules/15-model-identifiability-case-analysis.md) | 13 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (core modules 01–12 deepened in 0.2.0 with first-principles KaTeX derivations, quantitative regime-scaling tables, and experimental confounders), 120 public practice items (including 2 three-criterion structured analytic-rubric items added in 0.4.0; numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 34 seeded `authored-variants-v1` variants across the 34 baseline numeric items plus 12 derivation-level numeric items), 80 retrieval cards, 1 synthetic CSV motion/impact/vibration virtual lab (`labs/dynamics-kinetics-vibration-lab.md`), 1 optional coupled rotor–pendulum–isolator audit project guide (`assignments/rotor-isolator-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries (with deepened viscous-vs.-Coulomb, rolling-slip, and gyroscopic precession/nutation identifiability criteria in `dynamics:case`). All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All bodies, inertial tensors, coefficients of restitution, damping ratios, isolator stiffnesses, and motion traces are original synthetic teaching models. Hardware certification, industrial machine-safety qualification, vehicle crashworthiness compliance, autonomous-flight/robot safety approval, continuous-beam finite-element modal analysis, and biomedical or clinical biomechanics dosing/trial protocols are explicitly excluded. Multi-DOF modal vibration and full state-space feedback control synthesis are deferred to `signals-and-systems`, `feedback-control`, and `robotics-mechatronics`. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.003SC, 2.003J, 16.07) and public textbook references (OpenStax University Physics Vol. 1 Ch. 10, Ch. 11, and Ch. 15) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
