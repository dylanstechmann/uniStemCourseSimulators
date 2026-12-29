# Distributed Fault Tolerance: Quorums, Replicated State Machines & Raft Leader/Log Safety

## Learning aims

Autonomous laboratory fleets coordinate shared experiment queues, reagent inventories, and equipment locks across multiple compute nodes. If a single central coordinator crashes—or a switch port disconnects half the rack—naive primary-backup replication either halts completely or suffers **split-brain**, where two nodes simultaneously believe they are the sole leader and dispatch contradictory robot commands.

In this module you will prove **quorum intersection invariants**, derive **crash-fault ($N = 2 f + 1$)** versus **Byzantine ($N = 3 f + 1$)** cluster sizing bounds, explain why even-sized clusters (such as 4 nodes) degrade availability compared to odd clusters, trace **Raft** leader election, log matching, and the **current-term commit safety rule**, verify timing separation (`broadcastTime << electionTimeout << MTBF`), and map **CAP** and **FLP** impossibility constraints onto laboratory control architectures.

## Quorums, fault models, and Replicated State Machines

A **Replicated State Machine (RSM)** keeps $N$ deterministic server replicas synchronized by feeding every replica the exact same ordered log of state-machine commands. Under **crash-stop (fail-stop) faults** where up to $f$ replicas may crash or become partitioned yet never forge corrupt messages, every decision requires approval from a majority **quorum** $Q$:

$$
Q = \left\lfloor \frac{N}{2} \right\rfloor + 1.
$$

Because any two majorities share at least one overlapping node ($2 Q > N$), a newly elected leader is guaranteed to intersect the quorum that committed the most recent write. Sustaining availability despite $f$ simultaneous crashes requires at least $N - f \ge Q$, yielding the minimal crash-fault-tolerant cluster size:

$$
N_{\mathrm{crash}}(f) = 2 f + 1.
$$

More generally, in a flexible read/write quorum system with $N$ replicas, write quorum $W$, and read quorum $R$, strict linearizable overlap between every read and every committed write requires:

$$
R + W > N \quad \text{and} \quad W > \frac{N}{2} \implies R_{\min} = N - W + 1.
$$

By contrast, tolerating $f$ **Byzantine (arbitrary/malicious)** faults—where faulty nodes can send conflicting signed/unsigned lies to different peers—requires $N_{\mathrm{BFT}}(f) = 3 f + 1$ nodes so that even when $f$ nodes do not respond, the intersection of two $(2 f + 1)$-node quorums contains at least $f + 1$ nodes (guaranteeing at least one honest node!).

Notice the classic **even-cluster sizing pitfall**: a 4-node Raft cluster requires quorum $Q = 3$, so it tolerates only $f = 4 - 3 = 1$ crash—the exact same $f = 1$ fault tolerance as a 3-node cluster—while introducing a 2–2 network split in which **neither** side can achieve quorum! Odd cluster sizes ($3, 5, 7$) strictly dominate their even neighbors ($4, 6, 8$).

## Derivation: Raft safety invariants, election timing, CAP, and FLP

### 1. Raft leader election and the Election Restriction

Raft decomposes consensus into **Leader Election**, **Log Replication**, and **Safety**, advancing through monotonically increasing integer **terms**. Each node votes for at most one candidate per term, ensuring at most one leader per term. Crucially, to guarantee every committed log entry survives into all future leaders, Raft enforces the **Election Restriction**: a voter denies `RequestVote` unless the candidate's log is *at least as up-to-date* as the voter's own log (comparing last entry's term first, then log length).

### 2. The current-term commit rule

A subtle bug in naive consensus protocols arises when a new leader immediately declares a log entry from a *previous* term committed simply because it sits on a majority of servers—such an old-term entry can still be overwritten by a future leader with a higher-term entry! Raft closes this loophole cleanly: **a leader may only commit entries from its own *current* term by counting majority replication**; once a current-term entry is committed, all earlier entries in its log are committed indirectly via the **Log Matching Property**.

### 3. Timing separation for liveness and FLP / CAP limits

The **FLP impossibility theorem** (Fischer, Lynch, Paterson) proves that no deterministic consensus protocol can guarantee termination in a *purely asynchronous* network with even one unannounced crash fault. Raft preserves **safety** unconditionally under arbitrary delays and achieves **liveness** probabilistically via randomized election timeouts whenever physical timing satisfies:

$$
t_{\mathrm{broadcast}} \ll T_{\mathrm{election}} \ll \mathrm{MTBF}, \qquad \frac{T_{\mathrm{election}}}{t_{\mathrm{broadcast}}} \ge 10\text{ to }100.
$$

Under a network partition (**CAP theorem**), Raft strictly selects **Consistency over Availability (CP)**: if a 5-node cluster splits into a 3-node majority and a 2-node minority containing the stale old leader, the majority elects a new leader and commits new entries, while the minority leader **refuses writes and linearizable reads** because it cannot gather $Q = 3$ acknowledgments—preventing split-brain divergence.

## Fully worked example

Verify four distributed fault-tolerance calculations matching Module 14 practice items:

1. **Crash-fault cluster sizing:**
   Tolerating $f = 2$ simultaneous node crashes requires:
   $$
   N_{\mathrm{crash}}(2) = 2(2) + 1 = 5.0\ \mathrm{nodes}, \qquad Q = \left\lfloor \frac{5}{2} \right\rfloor + 1 = 3.0\ \mathrm{nodes}.
   $$
   (Tolerating $f = 3$ simultaneous crashes requires $N_{\mathrm{crash}}(3) = 2(3) + 1 = 7.0\ \mathrm{nodes}$ with quorum $4$.)

2. **Read/write quorum intersection:**
   On an $N = 7$ replica cluster with write quorum $W = 5$, minimum read quorum guaranteeing strict overlap is:
   $$
   R_{\min} = N - W + 1 = 7 - 5 + 1 = 3.0\ \mathrm{replicas},
   $$
   since $3 + 5 = 8 > 7$.

3. **Raft election-timeout safety ratio:**
   With `broadcastTime` $= 2.50\ \mathrm{ms}$ and minimum randomized election timeout $T_{\mathrm{election}} = 150.0\ \mathrm{ms}$:
   $$
   \frac{T_{\mathrm{election}}}{t_{\mathrm{broadcast}}} = \frac{150.0}{2.50} = 60.0\text{-fold}.
   $$

4. **Partition split-brain audit:**
   In a 5-node cluster partitioned into 3 nodes versus 2 nodes, required commit quorum is $Q = 3.0$ nodes; the 2-node minority containing the old leader cannot reach 3 acknowledgments and stalls safely rather than causing split-brain state divergence.

## Regimes, failure modes, and model limitations

- **Stale leader reads without ReadIndex / quorum heartbeats:** If a client queries an old partitioned leader using local-only reads without a fresh quorum heartbeat (`ReadIndex`), it can observe stale state even though Raft prevents stale *writes* from committing.
- **Consensus does NOT belong inside hard real-time microsecond control loops:** Raft election failovers take $100$–$500\ \mathrm{ms}$—orders of magnitude slower than a $1\ \mathrm{ms}$ servo loop. Autonomous labs therefore use Raft for fleet scheduling, recipe state, and leadership metadata, while executing closed-loop feedback locally on deterministic real-time controllers.
- **Correlated power/rack failures break independent-crash assumptions:** Placing all 5 Raft nodes on one shared power strip or network switch creates a single point of failure regardless of $f = 2$ math.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
