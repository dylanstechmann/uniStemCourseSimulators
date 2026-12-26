# Robotics and Mechatronics

**Maturity: partial. Version: 0.4.0.**

First-principles quantitative robotics and mechatronics linking 3D rigid-body rotations ($SO(3)$) and unit quaternions, $SE(3)$ homogeneous transforms and screw twists, Denavit–Hartenberg and Product of Exponentials (PoE) forward kinematics, geometric Jacobians and Yoshikawa manipulability, static force-torque duality and damped least-squares (DLS) inverse kinematics, Euler–Lagrange manipulator dynamics, reflected actuator-gearhead inertia and motor thermal/voltage envelopes, quadrature encoders and zero-order-hold lag, cubic/quintic/trapezoidal trajectories, PD+gravity and computed-torque control, impedance and hybrid force-position interaction, and differential-drive EKF localization across synthetic benchmarks.

## Prerequisites

Calculus III, Linear Algebra, Engineering Dynamics, Embedded Systems, and Feedback Control Systems are required planned prerequisites (`course_ids: ["calculus-3", "linear-algebra", "dynamics", "embedded-systems", "feedback-control"]`), with Mechanical Design recommended (`recommended_course_ids: ["mechanical-design"]`). These planned relationships establish no university equivalency, safety certification, or academic credit.

## Authored outcomes

- Formulate 3D rigid-body orientation and pose kinematics using $SO(3)$ rotation matrices, Euler angles, unit quaternions, and $SE(3)$ exponential screw transforms.
- Derive serial manipulator forward and inverse kinematics using Denavit–Hartenberg conventions, Product of Exponentials (PoE), analytical solution branches, and damped least-squares (DLS) iteration.
- Compute manipulator geometric Jacobians, kinematic manipulability ellipsoids, singular configurations, static wrench-torque duality, and redundant null-space projections.
- Formulate Euler–Lagrange manipulator dynamics, reflected motor-gearhead inertia, electric actuator envelopes, cubic/quintic trajectories, and computed-torque or impedance/force controllers.
- Reconcile synthetic actuator-encoder-IMU-EKF telemetry traces across gear-ratio and covariance sweeps while preserving blank unrecorded channels and non-independent correlated records.
- Synthesize coupled kinematic, dynamic, actuator-thermal, trajectory-torque, and EKF localization constraints across synthetic mechatronic architectures while separating model identifiability from physical robot safety certification or regulatory approval.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [3D Rotations (SO(3)), Euler Angles, Gimbal Lock & Unit Quaternions](modules/01-so3-rotations-quaternions.md) | 7 | 5 |
| 2 | [Homogeneous Transforms (SE(3)), Screw Twists & Exponential Coordinates](modules/02-se3-transforms-screw-twists.md) | 7 | 5 |
| 3 | [Serial Manipulator Forward Kinematics: Standard DH & Product of Exponentials (PoE)](modules/03-forward-kinematics-dh-poe.md) | 7 | 5 |
| 4 | [Differential Kinematics: Geometric Jacobians, Manipulability & Singularities](modules/04-jacobians-manipulability-singularities.md) | 7 | 5 |
| 5 | [Static Force-Torque Duality, Null-Space Redundancy & Damped Least-Squares (DLS) IK](modules/05-statics-redundancy-dls-ik.md) | 7 | 5 |
| 6 | [Euler-Lagrange Manipulator Dynamics: Inertia Matrix, Coriolis & Gravity Terms](modules/06-euler-lagrange-dynamics.md) | 7 | 5 |
| 7 | [Electromechanical Actuation: DC/BLDC Motors, Reflected Inertia & Thermal Limits](modules/07-actuation-reflected-inertia-motors.md) | 10 | 5 |
| 8 | [Mechatronic Sensors & Sampled-Data Loops: Encoders, IMUs, Aliasing & ZOH Lag](modules/08-sensors-encoders-imu-sampled-data.md) | 7 | 5 |
| 9 | [Joint-Space & Task-Space Trajectory Generation: Cubic, Quintic & Trapezoidal Profiles](modules/09-cubic-quintic-trajectories.md) | 8 | 5 |
| 10 | [Model-Based Motion Control: PD+Gravity & Computed-Torque Feedback Linearization](modules/10-computed-torque-motion-control.md) | 7 | 5 |
| 11 | [Physical Interaction Control: Impedance, Admittance & Hybrid Force-Position Regulation](modules/11-impedance-hybrid-force-control.md) | 8 | 5 |
| 12 | [Mobile-Robot Kinematics & EKF Localization: Differential Drive & Covariance Updates](modules/12-mobile-kinematics-ekf-localization.md); [Virtual Lab: Synthetic Actuator, Reflected-Inertia & EKF Telemetry Reconciliation](labs/mechatronic-telemetry-ekf-lab.md) | 13 | 9 |
| 13 | [Coupled Kinematic, Dynamic, Actuator-Thermal & Control-Bandwidth Trade-Offs](modules/13-coupled-mechatronic-tradeoffs.md); [Coupled 2-DOF Manipulator & Mechatronic Drive Audit Project Guide (Optional, Ungraded)](assignments/mechatronic-drive-audit-project-guide.md) | 13 | 8 |
| 14 | [Cumulative Quantitative Synthesis: End-to-End Kinematics, Dynamics & Control Budgets](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Model Discrimination, Parameter Identifiability & EKF Consistency](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.4.0, formative-only): 17 modules/lessons (12 deepened core readings with first-principles KaTeX derivations, quantitative regime tables, and hardware-confounder diagnostics), 120 public practice items (including 2 bounded rational-expression symbolic items, 2 interactive SVG graph items, 2 multi-criterion structured analytic-rubric items added in 0.4.0 covering impedance/damping passivity stability and manipulability vs. drive saturation trade-offs, and 17 seeded `authored-variants-v1` variants), 80 retrieval cards, 1 synthetic CSV actuator/EKF telemetry virtual lab (`labs/mechatronic-telemetry-ekf-lab.md`), 1 optional coupled 2-DOF manipulator and drive audit project guide (`assignments/mechatronic-drive-audit-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All manipulators, gearheads, motor constants, encoder streams, and EKF covariance matrices are original synthetic teaching models. Physical robot safety certification, regulatory approval (ISO 10218, ISO/TS 15066, ANSI/RIA R15.06, UL 1740, CE Machinery Regulation, IEC 61508 SIL / ISO 13849 PL), collaborative force-limit qualification, clinical surgical device clearance, and autonomous vehicle road deployment are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.12, 6.832, 16.410) and public technical references (Northwestern Modern Robotics, Engineering LibreTexts Mechanical Engineering) are recorded in `source-map.json` and the source registry with zero imported prose, figures, problems, or datasets.
