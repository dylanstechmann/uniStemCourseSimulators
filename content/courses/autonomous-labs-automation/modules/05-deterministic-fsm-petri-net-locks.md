# Deterministic Workcell Finite-State Machines, Resource Locks & Deadlock-Free Petri Nets

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Hardware stalls in self-driving laboratories frequently originate in concurrency bugs rather than fluid physics: two assays grabbing overlapping resources in opposite order stall the gripper mid-air while the liquid handler waits forever for the deck nest. Formalizing coordination via deterministic finite-state machines (FSMs), Petri-net place invariants, and Banker's checks prevents circular waits before execution.

## 1. Deterministic Finite-State Machine (FSM) Workcell Modeling

Each physical station (gantry, liquid handler, reader, incubator) is modeled as $(S, \Sigma, \delta, s_0, F)$ with finite states $S$, guarded events $\Sigma$, deterministic transitions $\delta: S \times \Sigma \to S$, safe initial state $s_0 = \text{IDLE}$, and terminal states $F$. Every transition $s' = \delta(s, e)$ must uphold three invariants: **guard determinism** (at most one outgoing transition enabled per event $e$), **safe-halt reachability** (bounded path back to `SAFE_HOLD` or `IDLE` from every reachable state), and an **explicit fault sink** (`FAULT_LOCKED` on timeouts rather than silent retries that double-dose wells).

## 2. Coffman Conditions & Resource-Allocation Graphs

Deadlock arises in a multi-plate workcell if and only if all four **Coffman conditions** hold simultaneously: (1) **mutual exclusion** (at most one plate per nest or lock), (2) **hold and wait** (holding one locked resource while awaiting another), (3) **no preemption** (plates cannot be forcibly dropped mid-transit), and (4) **circular wait** (a cycle $R_1 \to P_1 \to R_2 \to P_2 \to R_1$ in the wait-for graph). Breaking any single condition prevents deadlock—cleanest in automated labs via **strict total resource ordering** ($\text{Incubator} < \text{DeckNest} < \text{Reader} < \text{Gripper}$) or **atomic two-resource reservation**.

## First-Principles Derivation

### FSM Reachability Fixed Point and Deadlock-Freedom Verification

Define $s \xrightarrow{e} s'$ whenever $\delta(s, e) = s'$ is enabled. Reachable states $S_{\text{reach}} \subseteq S$ form the least fixed point from $S_0 = \{s_0\}$:

$$S_{k+1} = S_k \cup \{s' \in S \mid \exists\, s \in S_k,\, e \in \Sigma \text{ with } \delta(s, e) = s'\}, \qquad S_{\text{reach}} = \bigcup_{k=0}^{|S|} S_k$$

A state $s \in S_{\text{reach}} \setminus F$ is a **local deadlock** if $\operatorname{En}(s) = \emptyset$. For $r$ concurrent stations, product state space explodes as $\prod_{j=1}^r |S_j|$; Petri-net linear algebra bypasses enumeration by proving mutual exclusion directly from the incidence matrix.

### Petri-Net State Equation and $P$-Invariant Place-Conservation Proof

Represent a workcell as a Place/Transition Petri net $N = (P, T, C^-, C^+, \mathbf{M}_0)$ with $m = |P|$ places, $n = |T|$ transitions, pre-incidence $C^-$, post-incidence $C^+$, and net incidence matrix $C = C^+ - C^- \in \mathbb{Z}^{m \times n}$. Transition $t_j$ is enabled when $\mathbf{M} \ge C^-_{\cdot, j}$ componentwise and changes marking by column $C_{\cdot, j}$. Over any firing sequence with Parikh count vector $\boldsymbol{\sigma} \in \mathbb{Z}_{\ge 0}^n$, the marking obeys the **Petri-net state equation**:

$$\mathbf{M} = \mathbf{M}_0 + C\,\boldsymbol{\sigma}$$

Now let $\mathbf{y} \in \mathbb{Z}_{\ge 0}^m$ be any non-negative integer vector lying in the left nullspace of the incidence matrix:

$$\mathbf{y}^T C = \mathbf{0}^T$$

Such a vector $\mathbf{y}$ is called a **$P$-invariant** (or place semiflow). Left-multiplying the state equation by $\mathbf{y}^T$ immediately eliminates $\boldsymbol{\sigma}$ for **every** firing sequence of arbitrary length:

$$\mathbf{y}^T \mathbf{M} = \mathbf{y}^T \mathbf{M}_0 + (\mathbf{y}^T C)\,\boldsymbol{\sigma} = \mathbf{y}^T \mathbf{M}_0 \qquad \forall\,\mathbf{M} \in R(N, \mathbf{M}_0)$$

To see this proof act on a concrete shared deck zone, order five places as $\mathbf{p} = [p_{\text{idle},A},\, p_{\text{run},A},\, p_{\text{idle},B},\, p_{\text{run},B},\, p_{\text{lock}}]^T$ and four transitions as $\mathbf{t} = [t_{\text{acq},A},\, t_{\text{rel},A},\, t_{\text{acq},B},\, t_{\text{rel},B}]$. Acquiring the shared deck zone consumes one token from $p_{\text{idle}}$ and one from $p_{\text{lock}}$, depositing one token in $p_{\text{run}}$; releasing reverses those arcs. The $5 \times 4$ incidence matrix is:

$$C = \begin{bmatrix} -1 & +1 & 0 & 0 \\ +1 & -1 & 0 & 0 \\ 0 & 0 & -1 & +1 \\ 0 & 0 & +1 & -1 \\ -1 & +1 & -1 & +1 \end{bmatrix}$$

Three linearly independent basis $P$-invariants satisfy $\mathbf{y}^T C = \mathbf{0}^T$:
1. Pipeline $A$ conservation: $\mathbf{y}_A^T = [1,\, 1,\, 0,\, 0,\, 0] \implies M(p_{\text{idle},A}) + M(p_{\text{run},A}) = M_0(p_{\text{idle},A})$.
2. Pipeline $B$ conservation: $\mathbf{y}_B^T = [0,\, 0,\, 1,\, 1,\, 0] \implies M(p_{\text{idle},B}) + M(p_{\text{run},B}) = M_0(p_{\text{idle},B})$.
3. **Shared deck-zone mutual exclusion:** $\mathbf{y}_{\text{mutex}}^T = [0,\, 1,\, 0,\, 1,\, 1]$ yields:
   $$\mathbf{y}_{\text{mutex}}^T C = [1 - 1,\ -1 + 1,\ 1 - 1,\ -1 + 1] = [0,\, 0,\, 0,\, 0]$$
   With single-plate initial lock marking $M_0(p_{\text{lock}}) = 1$ and $M_0(p_{\text{run},A}) = M_0(p_{\text{run},B}) = 0$, conservation proves:
   $$M(p_{\text{lock}}) + M(p_{\text{run},A}) + M(p_{\text{run},B}) = 1$$

Because every place count is a non-negative integer ($M(p) \in \mathbb{Z}_{\ge 0}$), $M(p_{\text{run},A}) + M(p_{\text{run},B}) \le 1$ is algebraically guaranteed across every reachable marking—proving mutual exclusion without simulating a single trace. More generally, when a multi-slot resource (such as a balanced centrifuge rotor) requires $w_k$ slots for task $k$, weighted conservation $M(p_{\text{free}}) + \sum_k w_k M(p_{\text{active},k}) = K_{\text{inv}}$ guarantees exact slot-capacity bounds.

### Siphon Drainage and Circular-Wait Deadlock Prevention

Mutual exclusion alone does not prevent circular deadlock when two pipelines grab *two* locks ($p_{\text{arm}}, p_{\text{nest}}$) in opposite order. A place subset $S \subseteq P$ is a **siphon** if every transition outputting into $S$ also draws from $S$ ($\bullet S \subseteq S \bullet$). Once a siphon drains ($M(S) = 0$), it remains permanently empty, freezing every transition in $S\bullet$. In an opposite-order two-resource net, an unmarked minimal siphon forms whenever Pipeline $A$ grabs $p_{\text{arm}}$ while Pipeline $B$ grabs $p_{\text{nest}}$. Strict acquisition rank ordering or a monitor place whose $P$-invariant bounds combined occupancy below $2$ ensures no minimal siphon can empty, guaranteeing deadlock freedom.

## 3. Banker's Safety Algorithm for Multi-Slot Buffers

When $m$ pooled incubator slots or transfer nests are shared across $n$ concurrent assay campaigns, deadlock avoidance checks whether at least one **safe completion sequence** $\langle P_{i_1}, P_{i_2}, \dots, P_{i_n} \rangle$ exists given current allocations $A$, maximum remaining needs $N = \text{Max} - A$, and available free slots $W$:

$$N_i \le W \implies \text{complete } P_i, \quad W \leftarrow W + A_i$$

If every process can finish in some sequence, the state is **safe**; if no remaining process satisfies $N_i \le W$, granting the next allocation risks an unrecoverable buffer stall.

## Quantitative Scaling & Regime Comparison

| Coordination Strategy | Deadlock Guarantee | Max Resource Utilization | Computational Verification Cost | Primary Engineering Trade-Off |
| --- | --- | --- | --- | --- |
| Strict global lock ordering | Structural (breaks circular wait) | Moderate (some idle holding) | $O(|E|)$ static DAG check | Simple and zero runtime overhead; may block fast jobs |
| Atomic all-or-nothing reservation | Structural (breaks hold-and-wait) | Lower for long moves | $O(r)$ per move request | Starvation risk for large multi-slot campaigns |
| Petri-net $P$-invariant supervisor | Algebraic ($\mathbf{y}^T C = \mathbf{0}^T$) | High (minimal monitor slack) | Matrix nullspace offline | Handles weighted multi-slot & mutex invariants cleanly |
| Banker's safety-sequence check | Dynamic avoidance | High for pooled buffers | $O(m n^2)$ per allocation | Requires exact a priori max-slot declarations |
| Watchdog timeout + abort recovery | Reactive detection only | High before fault | $O(1)$ timer poll | Risks discarding biological plates mid-assay |

## 4. Worked Numerical Example: Synthetic Workcell Lock & Banker Check

Consider a synthetic workcell sharing $W_{\text{total}} = 6$ pooled incubator/buffer slots among three assay batches with current allocations and remaining needs:
- Batch 1: allocated $A_1 = 2$, max $= 4$ ($N_1 = 2$)
- Batch 2: allocated $A_2 = 2$, max $= 5$ ($N_2 = 3$)
- Batch 3: allocated $A_3 = 1$, max $= 3$ ($N_3 = 2$)

1. **Free slots:** $W = 6 - (2 + 2 + 1) = 1$ slot remaining.
2. **Safety evaluation:** Compare remaining needs $N_i = (2, 3, 2)$ against available $W = 1$. None of the three batches satisfies $N_i \le 1$.
3. **Diagnosis:** Even though $1$ slot is still free, the state is **unsafe**; if every batch requests its remaining slots before releasing, all three deadlock waiting for a second free slot. Reserving at least one dedicated swap buffer (reducing max concurrent batches or raising $W_{\text{total}}$ to $7$, giving $W = 2$) restores the safe sequence $\langle \text{Batch 1}, \text{Batch 3}, \text{Batch 2} \rangle$: $W=2 \ge N_1=2 \to W=4 \ge N_3=2 \to W=5 \ge N_2=3$.

## Model Breakdown & Hardware Confounders

FSM reachability and Petri-net $P$-invariants verify logical *software topology* only; physical hardware breaks discrete token assumptions in four ways:
- **State–reality divergence:** If a gripper drops a plate while firmware fires $t_{\text{place}}$, the software token enters $p_{\text{nest}}$ despite an empty nest—requiring optical presence guards on every transfer.
- **Non-atomic RPC timeouts:** Dropping a dispense ACK packet leaves execution state ambiguous; silent retries double-dose wells, making `FAULT_LOCKED` mandatory.
- **Sensor contact bounce:** Limit-switch chatter ($1\text{–}10\text{ ms}$) across unsynchronized threads breaks guard determinism unless hardware debouncing runs.
- **Manual door intervention:** Removing a plate by hand bypasses the transition alphabet, invalidating $P$-invariant conservation until full deck re-inventory executes.

All state machines, Petri nets, and Banker examples above verify abstract logical topology only; they establish no electrical E-stop hardware design, physical robot actuation procedure, or safety certification.
