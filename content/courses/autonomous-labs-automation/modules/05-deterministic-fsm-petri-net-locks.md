# Deterministic Workcell Finite-State Machines, Resource Locks & Deadlock-Free Petri Nets

Hardware failures in self-driving laboratories frequently originate not in fluid physics or robotics kinematics, but in concurrency bugs: two scheduled assays grabbing overlapping resources in opposite order, leaving the robotic gripper stalled mid-air holding an open plate while the liquid handler waits forever for the deck nest to clear. Formalizing workcell coordination via deterministic finite-state machines (FSMs), Petri-net place invariants, and Banker's deadlock-avoidance checks eliminates circular waits before execution begins.

## 1. Deterministic Finite-State Machine (FSM) Workcell Modeling

A deterministic workcell controller models each physical station (gantry arm, liquid handler, plate reader, incubator) as a tuple $(S, \Sigma, \delta, s_0, F)$ with finite states $S$, guarded event alphabet $\Sigma$, deterministic transition function $\delta: S \times \Sigma \to S$, initial safe state $s_0 = \text{IDLE}$, and terminal states $F$.

Key structural invariants for every transition $s' = \delta(s, e)$ include:
- **Guard determinism:** No state $s$ may have two outgoing transitions enabled simultaneously by the same sensor/command event $e$.
- **Reachability of safe halt:** From every reachable operational state $s \in S_{\text{reach}}$, a bounded-step transition path back to `SAFE_HOLD` or `IDLE` must exist.
- **Explicit fault sink:** Unhandled exceptions or sensor timeouts transition strictly into `FAULT_LOCKED` rather than silently retrying an already-dispensed step (which would double-dose a well).

## 2. Coffman Conditions & Resource-Allocation Graphs

Deadlock arises in a multi-plate workcell if and only if all four **Coffman conditions** hold simultaneously:
1. **Mutual exclusion:** A station or deck nest holds at most one plate or exclusive lock at a time.
2. **Hold and wait:** A module holds one resource (e.g., gripper holding Plate A) while requesting a second locked resource (e.g., Deck Nest 1 occupied by Plate B).
3. **No preemption:** Plates cannot be forcibly dropped mid-transit without aborting the run.
4. **Circular wait:** A closed cycle $R_1 \to P_1 \to R_2 \to P_2 \to R_1$ exists in the wait-for graph.

Breaking **any single Coffman condition** mathematically prevents deadlock. In automated lab scheduling, the cleanest structural fix breaks circular wait via **strict total resource ordering** ($\text{order}(\text{Incubator}) < \text{order}(\text{DeckNest}) < \text{order}(\text{Reader}) < \text{order}(\text{Gripper})$) or **atomic two-resource reservation** before launching a move.

## 3. Petri-Net Place Invariants & Mutual Exclusion

A Petri net $(P, T, F_{\text{arc}}, M_0)$ tracks discrete tokens $M(p) \in \mathbb{Z}_{\ge 0}$ across places $P$ (resource availability and process stages) connected by transitions $T$. Firing transition $t$ consumes one token from each input place and deposits one token into each output place.

Suppose resource lock place $p_{\text{lock}}$ starts with $M_0(p_{\text{lock}}) = 1$ token, and active station places $p_{\text{run},A}$ and $p_{\text{run},B}$ start with $0$ tokens. If both transitions acquire $p_{\text{lock}}$ on entry and return it to $p_{\text{lock}}$ on release, the structural **P-invariant** is:

$$M(p_{\text{lock}}) + M(p_{\text{run},A}) + M(p_{\text{run},B}) = 1$$

Because tokens are non-negative integers, $M(p_{\text{run},A}) + M(p_{\text{run},B}) \le 1$ is algebraically guaranteed for every reachable marking—proving mutual exclusion without exhaustive trace simulation. Conversely, if two pipelines each need both `Gripper` and `DeckNest` in opposite acquisition orders without a global lock invariant, the net reaches a dead marking where zero transitions are enabled.

## 4. Banker's Safety Algorithm for Multi-Slot Buffers

When $m$ pooled incubator slots or transfer nests are shared across $n$ concurrent assay campaigns, deadlock avoidance checks whether at least one **safe completion sequence** $\langle P_{i_1}, P_{i_2}, \dots, P_{i_n} \rangle$ exists given current allocations $A$, maximum remaining needs $N = \text{Max} - A$, and available free slots $W$:

$$N_i \le W \implies \text{complete } P_i, \quad W \leftarrow W + A_i$$

If every process can finish in some sequence, the state is **safe**; if no remaining process satisfies $N_i \le W$, granting the next allocation risks an unrecoverable buffer stall.

## 5. Worked Numerical Example: Synthetic Workcell Lock & Banker Check

Consider a synthetic workcell sharing $W_{\text{total}} = 6$ pooled incubator/buffer slots among three assay batches with current allocations and remaining needs:
- Batch 1: allocated $A_1 = 2$, max $= 4$ ($N_1 = 2$)
- Batch 2: allocated $A_2 = 2$, max $= 5$ ($N_2 = 3$)
- Batch 3: allocated $A_3 = 1$, max $= 3$ ($N_3 = 2$)

1. **Free slots:** $W = 6 - (2 + 2 + 1) = 1$ slot remaining.
2. **Safety evaluation:** Compare remaining needs $N_i = (2, 3, 2)$ against available $W = 1$. None of the three batches satisfies $N_i \le 1$!
3. **Diagnosis:** Even though $1$ slot is still free, the state is **unsafe**; if every batch requests its remaining slots before releasing, all three deadlock waiting for a second free slot. Reserving at least one dedicated swap buffer (reducing max concurrent batches or raising $W_{\text{total}}$ to $7$, giving $W = 2$) restores the safe sequence $\langle \text{Batch 1}, \text{Batch 3}, \text{Batch 2} \rangle$: $W=2 \ge N_1=2 \to W=4 \ge N_3=2 \to W=5 \ge N_2=3$.

## 6. Model Boundaries

Petri-net and Banker safety guarantees verify logical state-machine topology only; they do not verify electrical E-stop hardware, pinch-point mechanics, or physical robot safety certification.
