# Robotics & Mechatronics scope crosswalk

This crosswalk covers version 0.9.1. It records the local boundary of the humanoid-operations extension and does not claim equivalence to MIT 2.12, any commercial humanoid platform, any construction standard or any safety certification. It is an agent-run metadata note, not robotics, human-factors or owner review.

## What 0.9.1 changed

Version 0.9.1 is a metadata correction: the Week 1 practice assessment now declares 3 points, matching its three unmodified one-point question items (previously 9). No question, objective, lesson, dataset or limitation changed.

## What 0.9.0 changed

Version 0.9.0 (Wave 12) upgrades all 18 core reading modules (`modules/*.md`) to university-grade multi-line display (`185` blocks) and inline (`1,046` expressions) KaTeX derivations and sets `accessibility.math_format` to `latex-with-text-alternative`. No topic scope, learning objective, synthetic numerical value, practice item, retrieval card, dataset, or limitation changed.

## Humanoid operations extension (0.8.1)

| Topic | Local status | Boundary |
| --- | --- | --- |
| Humanoid, wheeled and tracked form-factor tradeoffs | **Present as concepts** in the [humanoid operations lesson](modules/22-humanoid-robot-operations-and-shared-workspace-safety.md) | Reach and tool presentation are compared with floor, step, turning, stability, payload and maintenance tradeoffs. No platform is benchmarked. |
| Confined-space inspection carry, tool handoff and valve operation | **Present as task categories** | The lesson names what each task would require. It does not model grasp, slip, torque, contact or operator workload. |
| Shared-workspace scheduling with humans | **Present as a synthetic scheduling exercise** in the [shared-workspace audit lab](labs/humanoid-workspace.md) | Eight invented tasks, four zones and declared checks. Conflict, overlap, idle time and naive utilization are arithmetic, not measured collaboration. |
| Access zones and clearance | **Present as declared rules** | Clearance is a synthetic check field, not a measured swept-volume or stopping-distance calculation. |
| E-stop and supervisory control | **Present as concepts** | The lesson distinguishes a declared record from a validated protective function. No e-stop design, category, reset, bypass or test procedure is supplied. |
| Handoff evidence | **Present as a completeness gate** | The lab blocks incomplete records. It does not validate a real transfer or audit chain. |
| Simulation-only autonomy | **Present as a boundary case** | A simulated supervised-autonomy run is narrow design evidence, not safety certification or construction authorization. |

## Sources and ownership boundary

The [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) robot-interface register is link-only: 22 concept rows (RI-001 through RI-022; work packages BW-001 through BW-022), role and autonomy classes, all evidence concept or not yet determined, and BG-001 through BG-015 unresolved. The [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) Pocket Pal is a digital humanoid concept with a torso, two-link arms and five-digit hands; it has no hardware, no walking-balance model and no manufacturing release. The [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) shared-bus exercise is linked only as a conceptual analogy for priority and shedding. No owner-repository code, CAD, register row, profile, parameter or approval is imported.

## Remaining gaps

- Real humanoid hardware, walking and balance, contact and grasp dynamics, actuator and sensor characterization, and measured stopping distance.
- Protective-function design and validation, commissioning, construction authorization, and measured human-robot workload or human factors.
- Any claim of safety certification, productivity, availability or construction readiness.
