# Humanoid robot operations and shared-workspace safety

**Status:** Original formative instruction with substantial AI assistance. Every task, duration, zone, check and operator class below is synthetic. This lesson supplies no hardware design, no operating procedure and no safety certification. It is a bounded evidence and scheduling exercise, not construction authorization.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compare humanoid, wheeled and tracked form factors for confined-space inspection carry, tool handoff and valve operation.
2. Schedule shared human-robot work with access zones, clearance and e-stop gates, and compute time conflicts and idle intervals.
3. Evaluate handoff evidence and explain why simulation-only autonomy is not safety certification or permission for physical work.

## The form factor is a trade, not a ranking

A humanoid concept places a torso, two articulated arms, and multi-digit hands in a shape that resembles a person. That shape can reach shelves, rails, and valves laid out for human workers, and it can present tools to a person at a familiar height. The owner's [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) repository is a personal hobby and learning project that includes a digital Pocket Pal humanoid concept: a torso, two-link arms, and five-digit hands. It has no hardware, no walking-balance model, and no manufacturing release. It is linked only as a concept reference; no CAD, code, parameter, or claim is imported here.

The humanoid advantage is not automatically safety or productivity. A tall, narrow machine can enter an aisle designed for people, but its arms sweep a larger volume than its footprint suggests. A wheeled base is often simpler to stabilize, easier to tether, and more energy-efficient on a flat floor, yet it may not climb a step, cross a cable tray, or fit a tight turning radius. A tracked base can handle rougher ground and higher traction, but it may damage finishes, struggle with precise positioning, and require more maintenance. None of these statements establishes a real machine's capability. They are design questions to test against a named task, floor, payload, and evidence set.

For confined-space work, separate at least three task types. **Inspection carry** asks whether the platform can hold a sensor at a stable pose while moving through a narrow route. **Tool handoff** asks whether a person and a machine can transfer an object with an unambiguous grip, release, and receipt. **Valve operation** asks whether the end effector can reach the valve, apply the required direction of torque, and observe the result without trapping a hand or hose. A humanoid arm may make the reach look natural, but reach is not strength, compliance, slip resistance, or verified contact behaviour.

## Shared workspace is a scheduling problem with safety gates

A shared workspace is not made safe by drawing a zone on a plan. The schedule must state who or what occupies each zone $z_k$, when, for how long, and under which supervision. Represent each task $k \in \{1, \dots, N\}$ by its start minute $s_k$, duration $d_k > 0$, and half-open interval $I_k = [s_k, e_k)$ with $e_k = s_k + d_k$:

$$
\begin{aligned}
I_k &= [s_k,\, s_k + d_k) = [s_k,\, e_k), \\
\Delta_{ij} &=
\begin{cases}
\max\!\bigl(0,\; \min(e_i, e_j) - \max(s_i, s_j)\bigr), & z_i = z_j, \\
0, & z_i \neq z_j,
\end{cases} \qquad (1 \le i < j \le N).
\end{aligned}
$$

Using half-open intervals eliminates endpoint ambiguity: a task starting at $s_1 = 45\,\mathrm{min}$ with duration $d_1 = 60\,\mathrm{min}$ occupies $I_1 = [45, 105)$ (minutes 45 through 104), and a task that starts at 105 does not overlap it because

$$
\min(105, e_2) - \max(45, 105) = 105 - 105 = 0 \implies \Delta_{12} = 0.
$$

Two tasks form a **same-zone conflict pair** if and only if $z_i = z_j$ and $\Delta_{ij} > 0$. The same time overlap in different zones ($z_i \neq z_j$) is not a zone conflict, although it may still matter for shared doors, power buses, or operator attention.

The synthetic register [humanoid-workspace.csv](../labs/humanoid-workspace.csv) contains eight invented tasks across four zones ($\text{A}, \text{B}, \text{C}, \text{D}$). Each row names an operator class, a task type, a clearance check, an e-stop check, and an evidence status. The operator classes are `human` and `humanoid-concept`; the latter is a paper concept, not a commissioned machine. The checks are declarations in the exercise, not measurements. A `PASS` entry means the synthetic record says the check was completed; it does not prove that a real clearance or protective function exists.

The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repository publishes a concept-only robot-interface register with 22 rows (RI-001 through RI-022; work packages BW-001 through BW-022), role classes that include human, wheeled-concept, tracked-concept, and humanoid-concept, and autonomy classes that include manual, teleop-concept, and supervised-sim-concept. Every evidence field in that register is concept or not yet determined, and its BG-001 through BG-015 gates remain unresolved. It is linked only as a personal hobby and learning project; no row, code, CAD, parameter, or approval is imported. The local CSV is a separate invented teaching fixture.

## Access zones, clearance and supervisory control

An access zone is a bounded region with an entry rule stating whether a person may enter while a machine is active, whether the machine must stop before entry, and what evidence verifies that the stop occurred. Conceptually, remaining workspace separation must account for full articulated sweep rather than the base footprint alone:

$$
c_{\mathrm{rem}} = d_{\mathrm{sep}} - \bigl(r_{\mathrm{reach}} + r_{\mathrm{payload}} + \delta_{\mathrm{swing}} + \delta_{\mathrm{err}}\bigr),
$$

where $r_{\mathrm{reach}}$ is the arm envelope beyond the torso, $r_{\mathrm{payload}}$ is tool/payload extent, $\delta_{\mathrm{swing}}$ accounts for cable or link sweep, and $\delta_{\mathrm{err}}$ accounts for localization and stopping allowances (this accounting formula illustrates why footprint-only clearance is incomplete; no physical stopping distance is measured here).

Supervisory control means a person assigns a task, monitors progress, and can intervene, while the machine executes part of the work. Teleoperation places more continuous human control on the motion. A simulated supervised-autonomy concept can rehearse task sequencing, but it cannot demonstrate real stopping distance, sensor coverage, communication latency, recovery from a dropped tool, or behaviour around an unexpected person. Those are physical and organizational questions.

An emergency stop is a protective-function concept, not a button icon. A real e-stop design needs a validated stop category, affected energy sources, reset behaviour, bypass control, wiring integrity, testing, and operator training. This lesson does not design or validate any of them. It treats `estop_check` as a declared record that must be complete before a task is released, and it treats an incomplete record as a block rather than a pass.

## Handoff evidence is a chain, not a claim

A tool handoff requires auditable evidence for at least four moments: tool identity, holder before transfer, the transfer event itself, and holder after transfer. In the synthetic register, release requires every declared gate to hold simultaneously via logical conjunction:

$$
\begin{aligned}
R_k &= \mathbf{1}\bigl\{\text{clearance}_k = \texttt{PASS}\bigr\}
  \;\wedge\; \mathbf{1}\bigl\{\text{estop}_k = \texttt{PASS}\bigr\}
  \;\wedge\; \mathbf{1}\bigl\{\text{evidence}_k = \texttt{complete}\bigr\}, \\
\mathcal{G}_{\mathrm{released}} &= \{k : R_k = 1\}, \qquad
\mathcal{G}_{\mathrm{blocked}} = \{k : R_k = 0\}.
\end{aligned}
$$

If any single gate fails or is incomplete, $R_k = 0$ and the task cannot be released in this exercise. A verbal statement that a handoff "went well" is not a substitute for an auditable record.

The same discipline applies to autonomy. A simulation can show that a planner produces a sequence, that a controller tracks a path, or that a scheduler avoids a modeled conflict. It cannot show that a real humanoid will stop before a real person, that a real gripper will not drop a real tool, or that a real valve will turn without a trapped hand. Simulation-only autonomy is therefore not safety certification, not a protective-function validation, and not construction authorization. It is one kind of design evidence with a narrow scope.

## Shift occupancy, idle time and utilization ledger

Over a declared shift $S = [0, T_{\mathrm{shift}})$ (here $T_{\mathrm{shift}} = 480\,\mathrm{min}$), define the occupied minute set, idle duration, total pair-overlap duration, and naive robot utilization as

$$
\begin{aligned}
\mathcal{O} &= \bigcup_{k=1}^{N} I_k \subseteq [0, T_{\mathrm{shift}}), \qquad
T_{\mathrm{occ}} = |\mathcal{O}|, \qquad
T_{\mathrm{idle}} = T_{\mathrm{shift}} - T_{\mathrm{occ}}, \\
N_{\mathrm{conf}} &= \sum_{1 \le i < j \le N} \mathbf{1}\{\Delta_{ij} > 0\}, \qquad
T_{\mathrm{overlap}} = \sum_{1 \le i < j \le N} \Delta_{ij}, \\
U_{\mathrm{naive}} &= \frac{1}{T_{\mathrm{shift}}}\sum_{k \in \mathcal{R}} d_k \times 100\%,
\end{aligned}
$$

where $\mathcal{R}$ is the index set of `humanoid-concept` rows. Notice that $U_{\mathrm{naive}}$ sums raw robot task minutes without subtracting same-zone conflict minutes, so reporting $U_{\mathrm{naive}}$ alongside the disjoint partition $T_{\mathrm{occ}} = T_{\mathrm{human\text{-}only}} + T_{\mathrm{robot\text{-}only}} + T_{\mathrm{overlap}}$ keeps conflict exposure explicit.

## Worked example: four overlaps, sixty idle minutes

Evaluating same-zone conflicts across the eight rows of [humanoid-workspace.csv](../labs/humanoid-workspace.csv) gives:

$$
\begin{aligned}
\text{Zone A } (\text{T01, T02}): &\quad [0, 60) \cap [45, 105) = [45, 60) \implies \Delta_{1,2} = 15\,\mathrm{min}, \\
\text{Zone B } (\text{T03, T04}): &\quad [120, 180) \cap [165, 225) = [165, 180) \implies \Delta_{3,4} = 15\,\mathrm{min}, \\
\text{Zone C } (\text{T05, T06}): &\quad [240, 300) \cap [285, 345) = [285, 300) \implies \Delta_{5,6} = 15\,\mathrm{min}, \\
\text{Zone D } (\text{T07, T08}): &\quad [360, 420) \cap [405, 465) = [405, 420) \implies \Delta_{7,8} = 15\,\mathrm{min}, \\
N_{\mathrm{conf}} &= 4, \qquad T_{\mathrm{overlap}} = 15 + 15 + 15 + 15 = 60\,\mathrm{min}.
\end{aligned}
$$

The fixture therefore has **4 conflict pairs** (four conflict pairs) and **60 total overlap minutes** (60 minutes). These overlaps are deliberate teaching cases, not independent safety events.

Each of the eight tasks lasts $d_k = 60\,\mathrm{min}$, and each zone pair covers a $105\,\mathrm{min}$ block followed by a $15\,\mathrm{min}$ idle buffer ($[105, 120)$, $[225, 240)$, $[345, 360)$, $[465, 480)$). Evaluating shift occupancy, idle time, naive utilization, and disjoint occupancy minutes gives:

$$
\begin{aligned}
T_{\mathrm{occ}} &= 4 \times 105\,\mathrm{min} = 420\,\mathrm{min}, \qquad
T_{\mathrm{idle}} = 480 - 420 = 60\,\mathrm{min} = 4 \times 15\,\mathrm{min}, \\
T_{\mathrm{robot}} &= 4 \times 60 = 240\,\mathrm{min}, \qquad
U_{\mathrm{naive}} = \frac{240}{480} \times 100\% = 50\%, \\
T_{\mathrm{occ}} &= T_{\mathrm{human\text{-}only}} + T_{\mathrm{robot\text{-}only}} + T_{\mathrm{overlap}}
= 180 + 180 + 60 = 420\,\mathrm{min}.
\end{aligned}
$$

This leaves **60 idle minutes** and **50%** naive robot utilization, while $60$ of the $240$ robot-concept minutes overlap a human task in the same zone.

Applying the release-gate conjunction $R_k$ partitions the eight rows cleanly:

$$
\mathcal{G}_{\mathrm{released}} = \{\text{T01},\, \text{T03},\, \text{T06},\, \text{T07},\, \text{T08}\} \quad (|\mathcal{G}_{\mathrm{released}}| = 5), \qquad
\mathcal{G}_{\mathrm{blocked}} = \{\text{T02},\, \text{T04},\, \text{T05}\} \quad (|\mathcal{G}_{\mathrm{blocked}}| = 3).
$$

Five rows have a passing clearance check, a passing e-stop check, and complete evidence: T01, T03, T06, T07, and T08. T02 has incomplete evidence, T04 has a failed clearance check, and T05 has a failed e-stop check and incomplete evidence. Those three rows are blocked in the audit even though their arithmetic durations are valid. A blocked row is never deleted from the schedule; it remains visible so the reviewer can see why the plan cannot be released.

## Common mistakes

Treating a humanoid shape as evidence of balance, treating a zone drawing as a clearance proof, counting a simultaneous task in a different zone as a conflict, or double-counting an overlap pair ($i, j$ and $j, i$) all distort the audit. Another mistake is treating a `PASS` cell as a measured protective function or treating a simulated autonomous run as a safety certificate. Idle time is not automatically waste: it may represent the buffer that keeps people clear of a machine's reach. The exercise asks for declared arithmetic, not an optimization claim.

## Scope and sources

This lesson is concept-only. It does not model humanoid balance, walking, contact dynamics, grasp mechanics, actuator limits, sensing latency, communication loss, or emergency stopping. It does not authorize construction, commissioning, occupancy, or physical robot operation. The [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) register is link-only and all of its gates remain unresolved. The [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) Pocket Pal concept is digital only, with no hardware and no manufacturing release. The owner's [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) shared-bus exercise is a separate synthetic resource-scheduling study, linked only as a conceptual analogy for priority and shedding; no code, profile, or result is imported. The local CSV, schedule, and arithmetic are original CC BY 4.0 content developed with substantial AI assistance.

Continue with the [shared-workspace audit lab](../labs/humanoid-workspace.md), which turns these definitions into a per-row and per-summary calculation.
