# Humanoid robot operations and shared-workspace safety

**Status:** Original formative instruction with substantial AI assistance. Every task, duration, zone, check and operator class below is synthetic. This lesson supplies no hardware design, no operating procedure and no safety certification. It is a bounded evidence and scheduling exercise, not construction authorization.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compare humanoid, wheeled and tracked form factors for confined-space inspection carry, tool handoff and valve operation.
2. Schedule shared human-robot work with access zones, clearance and e-stop gates, and compute time conflicts and idle intervals.
3. Evaluate handoff evidence and explain why simulation-only autonomy is not safety certification or permission for physical work.

## The form factor is a trade, not a ranking

A humanoid concept places a torso, two articulated arms and multi-digit hands in a shape that resembles a person. That shape can reach shelves, rails and valves laid out for human workers, and it can present tools to a person at a familiar height. The owner's [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) repository is a personal hobby and learning project that includes a digital Pocket Pal humanoid concept: a torso, two-link arms and five-digit hands. It has no hardware, no walking-balance model and no manufacturing release. It is linked only as a concept reference; no CAD, code, parameter or claim is imported here.

The humanoid advantage is not automatically safety or productivity. A tall, narrow machine can enter an aisle designed for people, but its arms sweep a larger volume than its footprint suggests. A wheeled base is often simpler to stabilize, easier to tether and more energy-efficient on a flat floor, yet it may not climb a step, cross a cable tray or fit a turning radius. A tracked base can handle rougher ground and higher traction, but it may damage finishes, struggle with precise positioning and require more maintenance. None of these statements establishes a real machine's capability. They are design questions to test against a named task, floor, payload and evidence set.

For confined-space work, separate at least three task types. **Inspection carry** asks whether the platform can hold a sensor at a stable pose while moving through a narrow route. **Tool handoff** asks whether a person and a machine can transfer an object with an unambiguous grip, release and receipt. **Valve operation** asks whether the end effector can reach the valve, apply the required direction of torque and observe the result without trapping a hand or hose. A humanoid arm may make the reach look natural, but reach is not strength, compliance, slip resistance or verified contact behaviour.

## Shared workspace is a scheduling problem with safety gates

A shared workspace is not made safe by drawing a zone on a plan. The schedule must state who or what occupies each zone, when, for how long and under which supervision. Use half-open intervals: a task that starts at minute 45 and lasts 60 minutes occupies minutes 45 through 104, and a task that starts at 105 does not overlap it. Two tasks conflict when their intervals overlap and their zones match. The same overlap in different zones is not a zone conflict, although it may still matter for shared doors, power or operator attention.

The synthetic register [humanoid-workspace.csv](../labs/humanoid-workspace.csv) contains eight invented tasks across four zones. Each row names an operator class, a task type, a clearance check, an e-stop check and an evidence status. The operator classes are `human` and `humanoid-concept`; the latter is a paper concept, not a commissioned machine. The checks are declarations in the exercise, not measurements. A `PASS` entry means the synthetic record says the check was completed; it does not prove that a real clearance or protective function exists.

The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repository publishes a concept-only robot-interface register with 22 rows (RI-001 through RI-022; work packages BW-001 through BW-022), role classes that include human, wheeled-concept, tracked-concept and humanoid-concept, and autonomy classes that include manual, teleop-concept and supervised-sim-concept. Every evidence field in that register is concept or not yet determined, and its BG-001 through BG-015 gates remain unresolved. It is linked only as a personal hobby and learning project; no row, code, CAD, parameter or approval is imported. The local CSV is a separate invented teaching fixture.

## Access zones, clearance and supervisory control

An access zone is a bounded region with an entry rule. The rule should say whether a person may enter while a machine is active, whether the machine must stop before entry, and what evidence shows that the stop occurred. Clearance is the separation that remains after the machine's reach, payload, swing, cable and expected error are considered. A clearance check that only records the machine's footprint is incomplete because an arm can extend beyond the base.

Supervisory control means a person assigns a task, monitors progress and can intervene, while the machine executes part of the work. Teleoperation places more continuous human control on the motion. A simulated supervised-autonomy concept can rehearse task sequencing, but it cannot demonstrate real stopping distance, sensor coverage, communication latency, recovery from a dropped tool or behaviour around an unexpected person. Those are physical and organizational questions.

An emergency stop is a protective-function concept, not a button icon. A real e-stop design needs a validated stop category, affected energy sources, reset behaviour, bypass control, wiring integrity, testing and operator training. This lesson does not design or validate any of them. It treats `estop_check` as a declared record that must be complete before a task is released, and it treats an incomplete record as a block rather than as a pass.

## Handoff evidence is a chain, not a claim

A tool handoff needs evidence for at least four moments: the tool identity, the holder before transfer, the transfer itself and the holder after transfer. A useful synthetic record names the task, the zone, the operator class, the planned interval and the checks that were completed. If any required check or evidence field is missing, the task is not releasable in this exercise. A verbal statement that a handoff "went well" is not a substitute for a record that another person can audit.

The same discipline applies to autonomy. A simulation can show that a planner produces a sequence, that a controller tracks a path or that a scheduler avoids a modeled conflict. It cannot show that a real humanoid will stop before a real person, that a real gripper will not drop a real tool, or that a real valve will turn without a trapped hand. Simulation-only autonomy is therefore not safety certification, not a protective-function validation and not construction authorization. It is one kind of design evidence with a narrow scope.

## Worked example: four overlaps, sixty idle minutes

In the synthetic CSV, T01 and T02 overlap in zone A from minute 45 to minute 60, a 15-minute conflict. T03 and T04 overlap in zone B from 165 to 180, T05 and T06 overlap in zone C from 285 to 300, and T07 and T08 overlap in zone D from 405 to 420. The fixture therefore has **4 conflict pairs** and **60 total overlap minutes**. The overlaps are deliberate teaching cases, not independent safety events.

The eight tasks occupy 60 minutes each. Their union covers 420 of the 480 minutes in the declared shift, leaving **60 idle minutes** in four 15-minute gaps. Robot-concept tasks account for 240 task-minutes, so the naive robot utilization is 240/480 = **50%**, but 60 of those minutes overlap a human task in the same zone. The schedule has 180 minutes of human-only work, 180 minutes of robot-only work and 60 minutes of same-zone overlap.

Five rows have a passing clearance check, a passing e-stop check and complete evidence: T01, T03, T06, T07 and T08. T02 has incomplete evidence, T04 has a failed clearance check, and T05 has a failed e-stop check and incomplete evidence. Those three rows are blocked in the audit even though their arithmetic durations are valid. A blocked row is not deleted from the schedule; it remains visible so the reviewer can see why the plan cannot be released.

## Common mistakes

Treating a humanoid shape as evidence of balance, treating a zone drawing as a clearance proof, counting a same-time task in a different zone as a conflict, or counting an overlap twice all distort the audit. Another mistake is treating a `PASS` cell as a measured protective function or treating a simulated autonomous run as a safety certificate. Idle time is not automatically waste: it may be the buffer that keeps people out of a machine's reach. The exercise asks for declared arithmetic, not an optimization claim.

## Scope and sources

This lesson is concept-only. It does not model humanoid balance, walking, contact dynamics, grasp mechanics, actuator limits, sensing latency, communication loss or emergency stopping. It does not authorize construction, commissioning, occupancy or physical robot operation. The [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) register is link-only and all of its gates remain unresolved. The [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) Pocket Pal concept is digital only, with no hardware and no manufacturing release. The owner's [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) shared-bus exercise is a separate synthetic resource-scheduling study, linked only as a conceptual analogy for priority and shedding; no code, profile or result is imported. The local CSV, schedule and arithmetic are original CC BY 4.0 content developed with substantial AI assistance.

Continue with the [shared-workspace audit lab](../labs/humanoid-workspace.md), which turns these definitions into a per-row and per-summary calculation.
