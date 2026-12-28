# Network Flows, Max-Flow / Min-Cut, Bipartite Matching & Resource Allocation

## Learning aims

Autonomous laboratory orchestration routinely faces constrained resource-allocation puzzles: assigning $k$ pending cell-culture plates to compatible liquid-handling decks, routing chemical reagents through capacity-limited microfluidic manifolds, or partitioning image-segmentation pixels cleanly between foreground and background. Greedy first-fit matching often gets trapped in suboptimal assignments that leave half the instruments idle because it lacks a mechanism to **undo and reroute** an earlier assignment.

**Maximum network flow** solves all of these combinatorial allocation problems globally and in polynomial time through one remarkably unifying construct: the **residual graph**, whose backward edges give augmenting-path algorithms the exact mathematical power to revise earlier choices! This module proves the **Max-Flow Min-Cut Theorem**, diagnoses **Ford–Fulkerson's pseudopolynomial worst-case trap**, derives **Edmonds–Karp's strongly polynomial $O(V E^2)$ shortest-augmenting-path bound**, analyzes **Dinic's blocking-flow $O(E \sqrt{V})$ bound** on unit-capacity bipartite matching networks, and proves the **Integrality Theorem** and **König's duality** linking maximum bipartite matching, minimum vertex cover, and maximum independent sets.

## Flow networks, residual graphs, and Max-Flow / Min-Cut duality

A **flow network** $G = (V, E, c, s, t)$ is a directed graph with source $s$, sink $t$, and nonnegative edge capacities $c(u, v) \ge 0$. A feasible flow $f : V \times V \to \mathbb{R}_{\ge 0}$ satisfies two linear constraints:
1. **Capacity constraint:** $0 \le f(u, v) \le c(u, v)$ for all $(u, v) \in E$.
2. **Flow conservation:** For every intermediate node $v \in V \setminus \{s, t\}$, total inflow equals total outflow: $\sum_u f(u, v) = \sum_w f(v, w)$.

The **value** of flow $f$ is the net outflow leaving the source, $|f| = \sum_v f(s, v) - \sum_v f(v, s)$. Given a current flow $f$, define the **residual capacity** $c_f(u, v)$:

$$
c_f(u, v) = \begin{cases} c(u, v) - f(u, v) & \text{if } (u, v) \in E \text{ (forward unused headroom)}, \\ f(v, u) & \text{if } (v, u) \in E \text{ (backward flow cancellation)}, \\ 0 & \text{otherwise}. \end{cases}
$$

The **residual network** $G_f = (V, E_f)$ retains all edges with $c_f(u, v) > 0$. Pushing $\Delta$ units along a backward residual edge $(v, u)$ cancels $\Delta$ units of existing flow on $(u, v)$, redirecting that capacity to a more productive route!

An **$s$-$t$ cut** $(S, T)$ partitions $V$ with $s \in S$ and $t \in T$; its **capacity** sums only edges directed **from $S$ into $T$**:

$$
c(S, T) = \sum_{u \in S,\; v \in T} c(u, v).
$$

## Derivation: Max-Flow Min-Cut Theorem, Edmonds–Karp, Dinic, and König's Theorem

### 1. Proof of the Max-Flow Min-Cut Theorem

For *any* feasible flow $f$ and *any* $s$-$t$ cut $(S, T)$, summing flow conservation over all $u \in S$ proves weak duality immediately:

$$
|f| = f(S, T) - f(T, S) \le f(S, T) \le c(S, T).
$$

Now suppose $f^*$ has **no augmenting path** from $s$ to $t$ in its residual network $G_{f^*}$. Define $S^* = \{v \in V : v \text{ is reachable from } s \text{ in } G_{f^*}\}$ and $T^* = V \setminus S^*$. Clearly $s \in S^*$ and $t \in T^*$. Every forward edge $(u, v)$ crossing from $S^*$ to $T^*$ must be saturated ($f^*(u, v) = c(u, v)$, else $c_{f^*}(u, v) > 0$ would put $v \in S^*$), and every backward edge $(v, u)$ from $T^*$ to $S^*$ must carry zero flow ($f^*(v, u) = 0$, else backward residual edge $(u, v)$ would put $v \in S^*$). Hence:

$$
|f^*| = f^*(S^*, T^*) - f^*(T^*, S^*) = c(S^*, T^*) - 0 = c(S^*, T^*).
$$

Because $|f| \le c(S, T)$ for all flows and cuts while $|f^*| = c(S^*, T^*)$ achieves equality, **$f^*$ is a global maximum flow AND $(S^*, T^*)$ is a global minimum cut!**

### 2. Why arbitrary Ford–Fulkerson fails while Edmonds–Karp and Dinic are strongly polynomial

- **Ford–Fulkerson pseudopolynomial trap:** Picking arbitrary augmenting paths runs in $O(E |f^*|)$ for integer capacities. On the famous 4-node diamond with capacities $10^6$ on outer edges and $1$ on a cross-bridge `A -> B`, alternating `S->A->B->T` and `S->B->A->T` pushes just $1$ unit per iteration and takes $2 \times 10^6$ augmentations—exponential in the bit-length $\log_2 C$ of the capacities!
- **Edmonds–Karp (shortest augmenting path via BFS):** Always augments along a residual $s$-$t$ path with the **fewest edges**. One can prove that shortest-path distances $\delta_f(s, v)$ in $G_f$ never decrease across augmentations, and each time an edge $(u, v)$ becomes a bottleneck (critical), its reverse edge must appear on a later shortest path before $(u, v)$ can become critical again—increasing $\delta_f(s, u)$ by at least $2$. Since $\delta_f(s, u) < V$, each of the $E$ edges is critical at most $V / 2$ times, bounding total augmentations by **$V E / 2$** and total runtime by **$O(V E^2)$**—completely independent of capacity magnitudes!
- **Dinic's blocking-flow algorithm:** Builds a BFS **level graph** $G_L$ and pushes a maximal **blocking flow** via DFS with dead-end pruning in $O(V E)$ per phase across at most $V - 1$ phases ($O(V^2 E)$ generally). Crucially, on **unit-capacity networks** (including all bipartite matching reductions), after $\sqrt{V}$ phases the distance from $s$ to $t$ exceeds $\sqrt{V}$, capping remaining disjoint augmenting paths at $\sqrt{V}$ and collapsing Dinic's complexity to **$O(E \sqrt{V})$**!

### 3. Integrality Theorem, bipartite matching, and König's duality

**Integrality Theorem:** Whenever every edge capacity $c(u, v) \in \mathbb{Z}_{\ge 0}$ is an integer, augmenting paths always push integer bottleneck increments $\Delta \in \mathbb{Z}_{>0}$, guaranteeing an **integer optimal maximum flow**—no fractional $0.5$-instrument assignments!

To solve **maximum bipartite matching** on $G = (L \cup R, E)$ (assigning assays $L$ to compatible instruments $R$): connect super-source $s$ to every $u \in L$ with capacity $1$, direct every $(u, v) \in E$ from $L$ to $R$ with capacity $1$, and connect every $v \in R$ to super-sink $t$ with capacity $1$. Every integer $s$-$t$ flow corresponds bijectively to a valid matching of identical cardinality! Applying Max-Flow Min-Cut yields **König's Theorem**: in any bipartite graph, the size of a **maximum matching** $M^*$ equals the size of a **minimum vertex cover** $C^*$, and since the complement of a minimum vertex cover is a **maximum independent set** $I^*$:

$$
|M^*| = |C^*|, \qquad |I^*| = |V| - |C^*| = |V| - |M^*|.
$$

## Fully worked example

Evaluate five benchmark network-flow and matching calculations matching our Module 9 practice bank:

1. **Max-flow / min-cut audit (`S->A:10, S->B:8, A->B:3, A->T:6, B->T:11`):**
   Check all four $s$-$t$ cuts:
   - $c(\{S\}, \{A, B, T\}) = 10 + 8 = 18$
   - $c(\{S, A\}, \{B, T\}) = c(S, B) + c(A, B) + c(A, T) = 8 + 3 + 6 = 17.0$
   - $c(\{S, B\}, \{A, T\}) = c(S, A) + c(B, T) = 10 + 11 = 21$ (note `A->B` enters $S$, so it is NOT counted!)
   - $c(\{S, A, B\}, \{T\}) = 6 + 11 = 17.0$
   Routing $6$ along `S->A->T`, $3$ along `S->A->B->T`, and $8$ along `S->B->T` achieves exact flow:
   $$
   |f^*| = 6 + 3 + 8 = 17.0 = c_{\min}.
   $$
   (In the alternate network `S->A:12, S->B:7, A->B:2, A->T:6, B->T:10`, cut $\{S, A\}$ has capacity $7 + 2 + 6 = 15.0$, matching flow $6 + 2 + 7 = 15.0$.)

2. **Edmonds–Karp worst-case augmentation bound ($V = 20$, $E = 45$):**
   $$
   N_{\mathrm{aug,max}} = \frac{V E}{2} = \frac{20 \times 45}{2} = 450.0\text{ augmentations}.
   $$

3. **König bipartite maximum independent set ($|V| = 30$, maximum matching $|M^*| = 14$):**
   Minimum vertex cover $|C^*| = |M^*| = 14$, yielding maximum independent set size:
   $$
   |I^*| = 30 - 14 = 16.0\text{ vertices}.
   $$

4. **Dinic unit-capacity bipartite matching bound $E \sqrt{V}$ ($V = 625$, $E = 2000$):**
   With $\sqrt{625} = 25$:
   $$
   E \sqrt{V} = 2000 \times 25 = 50{,}000\text{ work units}.
   $$

5. **Backward residual cancellation capacity ($c(u, v) = 12.0$, current flow $f(u, v) = 7.0$, $c(v, u) = 0$):**
   Forward remaining headroom is $12.0 - 7.0 = 5.0$, while **backward residual cancellation capacity** is:
   $$
   c_f(v, u) = f(u, v) = 7.00.
   $$

## Regimes and model breakdown

Real scientific allocation networks extend basic unit-cost max-flow in three key directions:

- **Minimum-cost max-flow (Min-Cost Flow):** When each instrument assignment also carries a dollar cost or reagent-loss penalty $a(u, v)$, Bellman–Ford or Johnson-reweighted successive shortest paths (Module 7) find the minimum-cost routing among all maximum flows—used heavily in autonomous-lab plate scheduling.
- **Non-bipartite matching & integer linear programming:** König's theorem fails on odd cycles (a triangle has $|M^*| = 1$ yet $|C^*| = 2$); general non-bipartite maximum matching requires Edmonds's Blossom algorithm, while multi-commodity flow with integer constraints becomes NP-hard and requires ILP solvers.
- **Irrational capacities:** Ford–Fulkerson without BFS/scaling can fail even to terminate (converging to a suboptimal limit!) on carefully crafted irrational capacities—another decisive reason never to omit Edmonds–Karp BFS or Dinic level graphs.

All network-flow capacities, synthetic lab-routing models, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
