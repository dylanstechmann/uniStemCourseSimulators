# Fail-Closed Safety Interlocks & Watchdog State Invariants

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Autonomous laboratory rigs run unattended sequences involving motorized gantries, pressurized fluid lines, and heated blocks. At the software-and-logic modeling level, safety engineering rests on **fail-closed design**: if a sensor disconnects, a heartbeat message expires, or an enclosure switch opens, the state machine must transition deterministically into a passive zero-motion `SAFE_HOLD` state rather than continuing blindly on stale state. These models analyze abstract timing invariants and fault-tree logic only; they provide no physical robot safety certification or hardware compliance approval.

## 1. Fail-Closed vs. Fail-Open Interlock Logic

Let Boolean interlock signals $I_k \in \{0, 1\}$ represent active healthy status ($1 = \text{OK}$, $0 = \text{fault or open circuit}$): enclosure latch closed ($I_{\text{door}}$), spill-tray dry ($I_{\text{spill}}$), Z-collar collision torque within bounds ($I_{\text{coll}}$), and watchdog heartbeat alive ($I_{\text{hb}}$). Under **fail-closed** active-high logic, motion enable $E_{\text{motion}}$ requires the logical conjunction:

$$E_{\text{motion}} = I_{\text{door}} \land I_{\text{spill}} \land I_{\text{coll}} \land I_{\text{hb}}$$

A broken wire, pulled connector, or power loss on any normally-closed sensor line pulls $I_k \to 0$ and immediately forces $E_{\text{motion}} = 0$. By contrast, a naive fail-open design that triggers only when a fault line rises to $+5\text{ V}$ silently ignores a severed sensor cable.

## 2. Reachability of Safe Halt & Non-Overridable E-Stop Invariant

In the workcell FSM, every state $s$ must satisfy two model invariants:
1. **Unconditional E-stop transition:** From any state $s \in S$, event `E_STOP` transitions immediately to `FAULT_LOCKED` with all actuators disabled; no software retry loop may auto-clear `FAULT_LOCKED` without explicit human inspection and manual reset.
2. **Spill-volume containment bound:** Before starting a run of total source reservoir volume $V_{\text{total}}$, containment tray capacity $V_{\text{tray}}$ must satisfy $V_{\text{tray}} \ge V_{\text{total}} + V_{\text{flush}}$ so a worst-case single-reservoir rupture stays confined.

## First-Principles Derivation

### Series/Parallel Reliability and $k$-out-of-$n$ Voting Failure-on-Demand Analysis

Model an interlock system using two orthogonal reliability quantities: (i) **operational reliability (availability)** $R_i$ that channel $i$ avoids spurious false trips during a healthy mission, and (ii) **unrevealed fail-danger probability on demand** $q_i = P_{\text{fd},i}$ that channel $i$ fails silently when a genuine hazard occurs.

For a **series safety-enable chain** of $m$ distinct independent interlocks ($E_{\text{motion}} = \bigwedge_{i=1}^m I_i$), every single interlock must remain healthy for motion to continue, so overall non-spurious operational reliability multiplies across the chain:

$$R_{\text{series}} = \prod_{i=1}^{m} R_i$$

Adding ten unreliable sensors in series without redundancy increases safety coverage against distinct hazards, yet erodes overnight run availability exponentially ($0.98^{10} = 0.817$, meaning $18.3\%$ of runs suffer a spurious halt).

Now protect a single critical hazard (such as solvent-tray overflow) using $n$ identical sensor channels arranged in a **$k$-out-of-$n$ ($k\text{oo}n$) voting barrier**, where motion halts safely whenever **at least $k$** of the $n$ sensors report a trip. Assume independent single-channel unrevealed fail-danger probability $q$. The barrier fails dangerously on demand if and only if **fewer than $k$** channels work—equivalently, when at least $r = n - k + 1$ channels fail dangerously simultaneously. Summing the exact binomial tail gives:

$$P_{\text{fail-danger,ind}}(k\text{oo}n) = \sum_{j = n - k + 1}^{n} \binom{n}{j}\, q^j (1 - q)^{n - j}$$

Evaluating the three canonical voting architectures exposes the exact safety-versus-availability trade-off:
1. **Single channel (1oo1, $n = 1, k = 1$):** $P_{\text{fd}} = q$; spurious trip probability $P_{\text{sp}} = q_{\text{sp}}$.
2. **Fail-closed parallel trip (1oo2, $n = 2, k = 1$):** Either sensor stops the workcell, so dangerous failure requires both to fail ($j = 2$):
   $$P_{\text{fd,1oo2}} = q^2 \quad (\text{or } P_A P_B \text{ for distinct channels}), \qquad P_{\text{sp,1oo2}} = 2 q_{\text{sp}} - q_{\text{sp}}^2 \approx 2 q_{\text{sp}}$$
   Safety improves quadratically ($q \to q^2$), while spurious nuisance trips roughly double.
3. **Triple modular voting (2oo3, $n = 3, k = 2$):** Halts when at least 2 of 3 channels trip, so dangerous failure requires $j \ge 2$ silent failures:
   $$P_{\text{fd,2oo3}} = 3 q^2 (1 - q) + q^3 \approx 3 q^2, \qquad P_{\text{sp,2oo3}} = 3 q_{\text{sp}}^2 (1 - q_{\text{sp}}) + q_{\text{sp}}^3 \approx 3 q_{\text{sp}}^2$$
   Triple voting keeps quadratic dangerous-failure suppression ($\sim 3q^2$) while simultaneously suppressing single-sensor false alarms quadratically ($\sim 3q_{\text{sp}}^2$)!

However, real hardware channels are never strictly independent: shared power rails, shared firmware libraries, or identical solvent vapor fogging all probes create **common-cause failures (CCF)**. Under the standard $\beta$-factor model, fraction $\beta_{\text{CCF}} \in [0, 1]$ of each channel's failure probability arises from shared root causes while $q_{\text{ind}} = (1 - \beta_{\text{CCF}}) q$ fails independently. For a general two-channel 1oo2 system (with distinct $P_A, P_B$) and a symmetric 2oo3 system, total fail-danger probabilities are:

$$P_{\text{sys,1oo2}} = (1 - \beta_{\text{CCF}})^2 P_A P_B + \beta_{\text{CCF}} \min(P_A, P_B)$$

$$P_{\text{fd,2oo3}} = 3 q_{\text{ind}}^2 (1 - q_{\text{ind}}) + q_{\text{ind}}^3 + \beta_{\text{CCF}}\, q, \qquad q_{\text{ind}} = (1 - \beta_{\text{CCF}})\, q$$

Because the common-cause term $\beta_{\text{CCF}} q$ is **linear** in $q$ while independent voting terms are **quadratic** ($O(q^2)$), common-cause coupling dominates whenever $\beta_{\text{CCF}} \gtrsim 3q$: adding a third identical sensor on the same power supply yields minimal safety gain until diverse physical sensing principles (e.g., optical liquid sensor paired with conductive float switch) lower $\beta_{\text{CCF}}$.

### Watchdog Timer Two-Sided Real-Time Deadline Budget

A supervisory watchdog timer with timeout ceiling $T_{\text{wd}}$ monitors periodic heartbeat frames emitted by the motion controller every scan period $T_{\text{scan}}$ subject to worst-case OS/bus scheduling jitter $T_{\text{jitter}}$. Separately, suppose the supervisor polls interlocks at worst-case period $t_{\text{poll}}$, actuator/brake de-energization requires worst-case stopping delay $t_{\text{actuate}}$, and the physical system has a finite **hazard onset window** $T_{\text{hazard}}$ (for instance, gantry collision clearance $d_{\text{clear}} / v_{\max}$ or reservoir overfill time $V_{\text{headspace}} / Q_{\max}$).

Exact real-time feasibility requires satisfying two opposing inequalities simultaneously:
1. **Lower bound (zero spurious trips during healthy operation):** Even when two consecutive heartbeats experience maximum opposite-sign jitter, the next heartbeat must arrive strictly before $T_{\text{wd}}$ expires:
   $$T_{\text{wd}} > T_{\text{scan}} + T_{\text{jitter}}$$
2. **Upper bound (bounded clearing prior to hazard onset):** If a fault or freeze occurs immediately after a healthy heartbeat, the watchdog waits up to $T_{\text{wd}}$ to fire and actuators need $t_{\text{actuate}}$ to reach zero-energy safe state, requiring:
   $$T_{\text{wd}} + t_{\text{actuate}} \le T_{\text{hazard}} \implies T_{\text{scan}} + T_{\text{jitter}} < T_{\text{wd}} \le T_{\text{hazard}} - t_{\text{actuate}}$$

Within a fixed watchdog specification $T_{\text{wd}}$, the **watchdog clearing latency margin** comparing polling plus actuation against timeout budget is:

$$\Delta t_{\text{margin}} = T_{\text{wd}} - (t_{\text{poll}} + t_{\text{actuate}})$$

Whenever the two-sided interval $(T_{\text{scan}} + T_{\text{jitter}},\ T_{\text{hazard}} - t_{\text{actuate}}]$ collapses to empty, no software timer tuning can make the loop safe: the designer must reduce scan jitter (move supervision onto a deterministic hardware microcontroller), accelerate polling, or lower physical actuator velocity $v_{\max}$ to widen $T_{\text{hazard}}$.

## Quantitative Scaling & Regime Comparison

| Interlock / Voting Architecture | Fail-Danger $P_{\text{fd}}$ (at $q = 0.020$) | Spurious Trip $P_{\text{sp}}$ (at $q_{\text{sp}} = 0.010$) | Channel Count | Primary Engineering Bottleneck |
| --- | ---: | ---: | ---: | --- |
| 1oo1 single fail-closed sensor | $0.0200$ | $0.0100$ | $1$ | Single-point silent dangerous failure |
| 1oo2 independent fail-closed | $0.00040$ | $0.0199$ | $2$ | Doubled spurious false-halt rate |
| 1oo2 with $\beta_{\text{CCF}} = 0.050$ | $0.00136$ | $\approx 0.0199$ | $2$ | Common-cause term contributes $73.5\%$ of risk |
| 2oo2 series trip (availability-biased) | $0.0396$ | $0.00010$ | $2$ | Doubles dangerous-failure probability; unsafe |
| 2oo3 triple modular voting ($\beta = 0$) | $0.00118$ | $0.00030$ | $3$ | High hardware/wiring cost; needs diversity |

## 3. Worked Numerical Example: Synthetic Interlock & Fault-Tree Audit `SynthSafe-10`

Consider synthetic controller `SynthSafe-10` with watchdog ceiling $T_{\text{wd}} = 0.650\text{ s}$, worst-case polling interval $t_{\text{poll}} = 0.150\text{ s}$, and actuator/brake clearing time $t_{\text{actuate}} = 0.120\text{ s}$.

1. **Watchdog latency margin:**
   $$\Delta t_{\text{margin}} = 0.650 - (0.150 + 0.120) = 0.380\text{ s}$$
   This exceeds a $0.250\text{ s}$ synthetic design floor, and provided $T_{\text{scan}} + T_{\text{jitter}} < 0.650\text{ s}$ and $T_{\text{hazard}} \ge 0.770\text{ s}$, the two-sided deadline window remains open.
2. **Redundant spill-detector failure probability:** Each optical spill probe has $P_A = P_B = 0.020$. Under pure independence, $P_{\text{AND}} = (0.020)(0.020) = 0.00040$ ($4.0 \times 10^{-4}$). With common-cause coupling $\beta_{\text{CCF}} = 0.050$:
   $$P_{\text{sys}} = (0.950)^2 (0.00040) + 0.050(0.020) = 0.000361 + 0.00100 = 0.001361$$
   Common-cause coupling contributes $73.5\%$ of total system failure risk.

## Model Breakdown & Hardware Confounders

Abstract Boolean fault trees and discrete timer margins omit physical failure modes that dominate real hardware commissioning:
- **Welded mechanical relay contacts:** De-energizing a software coil fails to cut actuator power if an inductive surge welded the relay contacts closed; physical safety circuits require mechanically linked force-guided dual contactors with readback diagnostics.
- **Unrevealed latent fault accumulation over proof-test intervals:** A silent failure in a rarely triggered spill probe remains undetected until a real spill occurs; over proof-test period $T_{\text{proof}}$ with dangerous-undetected failure rate $\lambda_{\text{DU}}$, average failure-on-demand grows linearly as $\text{PFD}_{\text{avg}} \approx \lambda_{\text{DU}} T_{\text{proof}} / 2$.
- **Hidden shared transport buses ($\beta_{\text{CCF}} \to 1$):** Connecting two "redundant" USB or Ethernet sensors through one shared hub or single host thread collapses logical 1oo2 redundancy back to 1oo1 when the shared bus hangs.
- **Non-RTOS priority inversion and garbage-collection pauses:** Running supervisory heartbeats on general-purpose desktop operating systems introduces unbounded multi-second $T_{\text{jitter}}$ spikes, violating $T_{\text{scan}} + T_{\text{jitter}} < T_{\text{wd}}$.

This module models discrete FSM invariants, timing margins, and Boolean fault trees strictly for unreviewed, formative instructional analysis; it provides no physical robot safety certification (ISO 10218 / IEC 61508), electrical E-stop wiring design, or operational hardware authorization.
