# Fail-Closed Safety Interlocks & Watchdog State Invariants

Autonomous laboratory rigs run unattended sequences involving motorized gantries, pressurized fluid lines, and heated blocks. At the software-and-logic modeling level, safety engineering rests on **fail-closed design**: if a sensor disconnects, a heartbeat message expires, or an enclosure switch opens, the state machine must transition deterministically into a passive zero-motion `SAFE_HOLD` state rather than continuing blindly on stale state. These models analyze abstract timing invariants and fault-tree logic only; they provide no physical robot safety certification or hardware compliance approval.

## 1. Fail-Closed vs. Fail-Open Interlock Logic

Let Boolean interlock signals $I_k \in \{0, 1\}$ represent active healthy status ($1 = \text{OK}$, $0 = \text{fault or open circuit}$): enclosure latch closed ($I_{\text{door}}$), spill-tray dry ($I_{\text{spill}}$), Z-collar collision torque within bounds ($I_{\text{coll}}$), and watchdog heartbeat alive ($I_{\text{hb}}$). Under **fail-closed** active-high logic, motion enable $E_{\text{motion}}$ requires the logical conjunction:

$$E_{\text{motion}} = I_{\text{door}} \land I_{\text{spill}} \land I_{\text{coll}} \land I_{\text{hb}}$$

A broken wire, pulled connector, or power loss on any normally-closed sensor line pulls $I_k \to 0$ and immediately forces $E_{\text{motion}} = 0$. By contrast, a naive fail-open design that triggers only when a fault line rises to $+5\text{ V}$ silently ignores a severed sensor cable!

## 2. Watchdog Heartbeat Latency Margin

A supervisory watchdog timer with timeout ceiling $T_{\text{wd}}$ monitors periodic heartbeat frames from the motion controller. Suppose the supervisor polls sensor/heartbeat health every period $t_{\text{poll}}$ and the hardware relay/brake actuation takes worst-case stop delay $t_{\text{actuate}}$ after fault detection. In the worst-case phasing (a fault occurs immediately after a poll check), total clearing latency is $t_{\text{poll}} + t_{\text{actuate}}$. The **watchdog latency margin** is:

$$\Delta t_{\text{margin}} = T_{\text{wd}} - (t_{\text{poll}} + t_{\text{actuate}})$$

Wait-state invariants require $\Delta t_{\text{margin}} > 0$ (and above an engineering safety margin, e.g. $\ge 0.250\text{ s}$ in our synthetic workcell design checks) so a missed heartbeat is guaranteed to de-energize motion before the timeout budget $T_{\text{wd}}$ expires. Note the complementary jitter risk: setting $T_{\text{wd}}$ shorter than the nominal heartbeat interval plus OS scheduling jitter triggers spurious nuisance aborts.

## 3. Redundant-Channel Fault-Tree Probability & Common-Cause Bounds

Suppose an overflow containment model uses two **independent** level detectors $A$ and $B$ in a 1-out-of-2 fail-closed voting scheme (either detector tripping halts aspiration), with single-channel unrevealed dangerous failure probabilities $P_A$ and $P_B$ per demand. Assuming strict independence, the probability that **both** channels fail silently on the same demand is:

$$P_{\text{AND}} = P_A \cdot P_B$$

However, real hardware shares common-cause failures (shared power rail, shared firmware bug, identical reagent foam fouling both probes). Adding a $\beta$-factor common-cause term $\beta_{\text{CCF}}$ yields:

$$P_{\text{sys}} = (1 - \beta_{\text{CCF}})^2 P_A P_B + \beta_{\text{CCF}} \min(P_A, P_B)$$

Ignoring $\beta_{\text{CCF}}$ dramatically overstates multi-channel reliability: even $\beta_{\text{CCF}} = 0.05$ with $P_A = P_B = 1.0 \times 10^{-2}$ raises total failure probability from $1.0 \times 10^{-4}$ (pure independence) to $5.90 \times 10^{-4}$—nearly sixfold worse!

## 4. Reachability of Safe Halt & Non-Overridable E-Stop Invariant

In the workcell FSM, every state $s$ must satisfy two model invariants:
1. **Unconditional E-stop transition:** From any state $s \in S$, event `E_STOP` transitions immediately to `FAULT_LOCKED` with all actuators disabled; no software retry loop may auto-clear `FAULT_LOCKED` without explicit human inspection and manual reset.
2. **Spill-volume containment bound:** Before starting a run of total source reservoir volume $V_{\text{total}}$, containment tray capacity $V_{\text{tray}}$ must satisfy $V_{\text{tray}} \ge V_{\text{total}} + V_{\text{flush}}$ so a worst-case single-reservoir rupture stays confined.

## 5. Worked Numerical Example: Synthetic Interlock & Fault-Tree Audit `SynthSafe-10`

Consider synthetic controller `SynthSafe-10` with watchdog ceiling $T_{\text{wd}} = 0.650\text{ s}$, worst-case polling interval $t_{\text{poll}} = 0.150\text{ s}$, and actuator/brake clearing time $t_{\text{actuate}} = 0.120\text{ s}$.

1. **Watchdog latency margin:**
   $$\Delta t_{\text{margin}} = 0.650 - (0.150 + 0.120) = 0.380\text{ s}$$
   This exceeds a $0.250\text{ s}$ synthetic design floor.
2. **Redundant spill-detector failure probability:** Each optical spill probe has $P_A = P_B = 0.020$. Under pure independence, $P_{\text{AND}} = (0.020)(0.020) = 0.00040$ ($4.0 \times 10^{-4}$). With common-cause coupling $\beta_{\text{CCF}} = 0.050$:
   $$P_{\text{sys}} = (0.950)^2 (0.00040) + 0.050(0.020) = 0.000361 + 0.00100 = 0.001361$$
   Common-cause coupling contributes $73.5\%$ of total system failure risk.

## 6. Model Boundaries

This module models discrete FSM invariants, timing margins, and Boolean fault trees strictly for instructional analysis. Physical workcell commissioning requires formal hardware hazard analysis and electrical/mechanical standards outside this course's scope.
