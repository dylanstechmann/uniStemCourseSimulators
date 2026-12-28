# Shortest Paths (Dijkstra, Bellman–Ford, A* Admissible Heuristics) & Motion-Planning Graphs

## Learning aims

Autonomous robots navigating cluttered laboratories, bioinformatics pipelines scoring reaction chains, and packet routers minimizing communication latency all solve **single-source shortest-path (SSSP)** problems on weighted directed graphs. Yet every shortest-path algorithm rests on strict algebraic hypotheses that silently fail when violated! Running **Dijkstra's greedy algorithm** on a graph containing even a single negative edge weight locks in wrong distances because a closed node can later be improved via a negative detour. Blindly inflating an **A\* heuristic** to speed up robotic motion planning can silently break path optimality—unless you bound suboptimality explicitly through **Weighted A\***!

This module derives the **triangle-inequality optimality conditions** for shortest paths, proves why **Dijkstra's algorithm** requires nonnegative edge weights and runs in $O((V + E)\log V)$ with binary heaps, proves **Bellman–Ford's $(V - 1) E$ relaxation bound** and negative-cycle detection, explains **Johnson's potential-reweighting trick** for sparse all-pairs shortest paths, and rigorously separates **admissible** from **consistent (monotone)** heuristics in **A\*** and **Weighted A\*** motion-planning graphs.

## Optimal substructure, relaxation, and negative-weight regimes

In a directed weighted graph $G = (V, E, w)$ with source $s$, let $\delta(s, v)$ denote the minimum path weight from $s$ to $v$. Every finite shortest path satisfies **optimal substructure**: any subpath of a shortest path is itself a shortest path. Maintaining upper-bound estimates $d[v] \ge \delta(s, v)$ and repeatedly applying **edge relaxation**:

$$
\text{if } d[u] + w(u, v) < d[v]: \quad d[v] \leftarrow d[u] + w(u, v)
$$

converges to exact $\delta(s, v)$ whenever every shortest path's edges are relaxed in order—provided no reachable **negative-weight cycle** exists (which makes $\delta(s, v) = -\infty$).

Different weight structures require distinct algorithms:
1. **Nonnegative weights ($w(u, v) \ge 0$) — Dijkstra's algorithm:** Greedily pops the unsettled vertex $u$ minimizing $d[u]$ from a min-priority queue and settles it permanently. Nonnegativity guarantees that no detour through remaining unsettled vertices (all having $d[x] \ge d[u]$) can ever beat $d[u]$! With a binary heap, $V$ `extract-min` and at most $E$ `decrease-key` operations scale as $O((V + E)\log_2 V)$.
2. **Arbitrary real weights (including negatives) — Bellman–Ford:** Any simple shortest path contains at most $V - 1$ edges. Relaxing **every** edge across $V - 1$ full passes guarantees convergence in $(V - 1) E$ relaxations ($O(V E)$). Running one extra $V$-th pass detects a reachable negative-weight cycle if and only if any edge still relaxes!
3. **Sparse all-pairs with negative weights — Johnson's algorithm:** Runs Bellman–Ford once from a dummy super-source $q$ connected by zero-weight edges to all vertices to obtain node potentials $h(v) = \delta(q, v)$, then reweights every edge to:

$$
\hat{w}(u, v) = w(u, v) + h(u) - h(v) \ge 0.
$$

By telescoping along any $s \to t$ path, $\hat{w}(p) = w(p) + h(s) - h(t)$ shifts every path by the exact same constant $h(s) - h(t)$, preserving identical shortest paths while making all weights nonnegative so $V$ fast Dijkstra runs finish sparse APSP in $O(V E + V^2 \log V)$!

## Derivation: A* admissibility, consistency, and Weighted A* suboptimality bounds

On massive 2D/3D robotic motion-planning roadmaps (PRM / RRT* / lattice grids), Dijkstra wastes effort expanding circles uniformly in every direction away from the goal $t$. **A\* search** focuses expansion toward the goal by ordering the priority queue on estimated total cost:

$$
f(u) = g(u) + h(u),
$$

where $g(u)$ is the best known path cost from start $s$ to $u$ and $h(u) \ge 0$ is a heuristic estimate of the remaining true shortest-path distance $h^*(u) = \delta(u, t)$.

### 1. Admissibility vs. consistency (monotonicity)

- **Admissible heuristic:** Never overestimates true remaining cost:
  $$
  0 \le h(u) \le h^*(u) \quad \forall u \in V.
  $$
  For Euclidean 2D/3D motion planning, straight-line distance $h(u) = \|x_u - x_t\|_2$ is always admissible because no collision-free path can be shorter than a straight line. Admissibility guarantees that **the first time the goal $t$ is popped from the open priority queue**, its path cost $g(t) = C^*$ is globally optimal—because any unexpanded node $u$ on an optimal path satisfies $f(u) = g^*(u) + h(u) \le g^*(u) + h^*(u) = C^*$, preventing any suboptimal goal with $f(t) = g(t) > C^*$ from popping ahead of $u$!
- **Consistent (monotone) heuristic:** Satisfies the triangle inequality on every directed edge $(u, v)$ (with $h(t) = 0$):
  $$
  h(u) \le w(u, v) + h(v) \quad \forall (u, v) \in E.
  $$
  Consistency implies admissibility (by induction along shortest paths), AND makes A\* algebraically equivalent to **running Dijkstra on Johnson-reweighted nonnegative edges** $\hat{w}(u, v) = w(u, v) + h(v) - h(u) \ge 0$! Consequently, $f$-values along any expanded path are non-decreasing, so **every settled node is popped at most once** without ever needing re-expansion! (An admissible but *inconsistent* heuristic still finds an optimal goal, yet can force exponential re-expansions in graph search unless nodes are re-opened.)

### 2. Bounded-suboptimal Weighted A*

In high-DOF robotic manipulation, proving exact optimality expands too many nearly tied corridor nodes. **Weighted A\*** inflates an admissible heuristic by factor $w \ge 1$:

$$
f_w(u) = g(u) + w\,h(u).
$$

Let $u$ be the earliest node on a true optimal path $s \leadsto t$ (total cost $C^*$) still sitting in the open queue when goal $t$ is popped. Because $h$ is admissible ($h(u) \le h^*(u)$) and $g(u) = g^*(u)$:

$$
g(t) = f_w(t) \le f_w(u) = g^*(u) + w\,h(u) \le w\bigl(g^*(u) + h^*(u)\bigr) = w\,C^*.
$$

Weighted A\* therefore trades exact optimality for dramatic speedups while guaranteeing an airtight **$w$-suboptimality ceiling**: the returned path cost never exceeds $w C^*$!

## Fully worked example

Evaluate five benchmark shortest-path and motion-planning calculations matching our Module 7 practice bank:

1. **Dijkstra binary-heap operation metric $(V + E)\log_2 V$ ($V = 1024$, $E = 4096$):**
   With $\log_2(1024) = 10$:
   $$
   (V + E)\log_2 V = (1024 + 4096) \times 10 = 5120 \times 10 = 51{,}200.
   $$
   (On a smaller roadmap with $V = 512$ [$\log_2 V = 9$] and $E = 2560$, $(512 + 2560) \times 9 = 3072 \times 9 = 27{,}648$.)

2. **Bellman–Ford worst-case relaxation count ($V = 41$, $E = 150$):**
   $$
   (V - 1) E = (41 - 1)(150) = 40 \times 150 = 6000.0\text{ relaxations}.
   $$

3. **2D motion-planning A\* $f$-score ($u = (3.0, 4.0)\ \mathrm{m}$, goal $t = (6.0, 8.0)\ \mathrm{m}$, $g(u) = 6.50\ \mathrm{m}$):**
   Admissible Euclidean heuristic $h(u) = \sqrt{(6.0 - 3.0)^2 + (8.0 - 4.0)^2} = \sqrt{9 + 16} = 5.00\ \mathrm{m}$, giving:
   $$
   f(u) = g(u) + h(u) = 6.50 + 5.00 = 11.50\ \mathrm{m}.
   $$

4. **Weighted A\* suboptimality guarantee ($w = 1.25$, true optimal path $C^* = 16.0\ \mathrm{m}$):**
   $$
   g_{\mathrm{returned}} \le w\,C^* = 1.25 \times 16.0 = 20.0\ \mathrm{m}.
   $$

5. **Dijkstra negative-edge failure audit (`S->A: 4.0`, `S->B: 5.0`, `B->A: -3.0`):**
   From `S`, Dijkstra inserts `A` at $4.0$ and `B` at $5.0$, pops `A` first and permanently settles $d[A] = 4.0$, missing the true shortest path `S -> B -> A` of cost $5.0 + (-3.0) = 2.0$. Dijkstra's optimality error magnitude is:
   $$
   |4.0 - 2.0| = 2.00.
   $$

## Regimes and model breakdown

Real autonomous-lab and robotic motion-planning graphs push beyond static scalar shortest paths in three ways:

- **Kinematic & dynamic feasibility:** Roadmaps encode discrete geometric waypoints; straight-line edges can still violate nonholonomic curvature limits or actuator torque bounds unless validated by local kinodynamic steering and collision checks (Module 5 BVH).
- **Dynamic replanning (D* Lite / LPA*):** When a lab operator moves a beaker mid-trajectory, recomputing A\* from scratch wastes prior search effort; incremental heuristics (D* Lite) repair only affected cost-to-go values backward from the goal.
- **Floating-point tie-breaking & heuristic precision:** Rounding errors in Euclidean `sqrt` can cause an "admissible" heuristic to overestimate $h^*(u)$ by $1\ \mathrm{ULP}$ unless conservative rounding or exact integer/fixed-point arithmetic is used on lattice grids.

All shortest-path bounds, synthetic roadmap metrics, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
