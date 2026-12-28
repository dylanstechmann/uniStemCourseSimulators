# Graph Representations, Topological Sort, SCCs & Minimum Spanning Trees

## Learning aims

Graphs unify dependency scheduling in autonomous laboratories, metabolic reaction networks, finite-element meshes, and distributed build pipelines. Yet choosing a naive dense $V \times V$ adjacency matrix for a sparse $100{,}000$-node workflow graph instantly wastes gigabytes of RAM and turns an $O(V + E)$ traversal into an unworkable $O(V^2)$ scan. Equally dangerous, running topological scheduling on a workflow graph containing a hidden cyclic dependency without verifying acyclicity silently deadlocks or drops tasks!

This module analyzes **sparse versus dense graph storage** (adjacency matrices versus Compressed Sparse Row, CSR, arrays), derives **Kahn's in-degree queue and DFS topological sorting** plus longest-path DAG critical depth, proves **Tarjan's single-pass $O(V + E)$ strongly connected components (SCC) algorithm and DAG condensation**, and proves the **Cut Property** underpinning **Kruskal's and Prim's Minimum Spanning Tree (MST)** algorithms alongside **Disjoint-Set Union (Union-Find)** with path compression and union by rank.

## Graph representations: adjacency matrix versus Compressed Sparse Row (CSR)

Given a graph $G = (V, E)$ with $n = |V|$ vertices and $m = |E|$ edges:

- **Adjacency matrix ($n \times n$ dense array):** Answers edge-existence queries `(u, v) in E` in $O(1)$ time, yet stores $n^2$ entries regardless of edge count $m$ and requires $\Theta(n)$ time just to iterate over a single vertex's neighbors.
- **Adjacency lists / Compressed Sparse Row (CSR):** Stores every vertex's outgoing neighbors contiguously in two flat arrays: `row_ptr` of length $n + 1$ and `col_idx` of length $m$ (directed) or $2 m$ (undirected), consuming only $\Theta(n + m)$ space—for undirected CSR, roughly $n + 2 m$ integer entries—while streaming every neighbor sequentially through CPU cache lines!

Comparing matrix vs. undirected CSR entry counts immediately exposes the memory cliff on sparse scientific graphs:

$$
\text{Memory ratio} = \frac{n^2}{n + 2 m}.
$$

Whenever average degree $2 m / n \ll n$ (true for almost all planar roadmaps, molecular graphs, and laboratory DAGs), CSR saves two to four orders of magnitude in memory and bandwidth!

## Derivation: topological sorting, SCC DAG condensation, and MST Cut Property

### 1. Topological ordering and DAG longest-path critical layers

A directed graph $G = (V, E)$ admits a **topological ordering** (a linear ordering of vertices such that every directed edge $u \to v$ places $u$ strictly before $v$) **if and only if $G$ is a Directed Acyclic Graph (DAG)**.

- **Kahn's algorithm:** Computes every vertex's in-degree $\mathrm{indeg}(v)$, enqueues all zero-in-degree sources, repeatedly dequeues a vertex $u$, appends $u$ to the topological order, and decrements $\mathrm{indeg}(v)$ for each outgoing edge $(u, v)$, enqueuing $v$ the instant $\mathrm{indeg}(v)$ hits $0$. If $G$ contains a directed cycle, no vertex on that cycle ever reaches in-degree $0$, so Kahn's algorithm halts after emitting **strictly fewer than $V$ vertices**—providing a clean $O(V + E)$ cycle detector!
- **DAG critical path (longest weighted path):** Sweeping vertices in topological order computes exact earliest start/completion times via dynamic programming in $O(V + E)$ linear time:

$$
\mathrm{dist}(v) = \max_{(u, v) \in E}\bigl(\mathrm{dist}(u) + w(u, v)\bigr),
$$

identifying the workflow's minimum serial makespan (critical path).

### 2. Tarjan's single-pass SCC algorithm and DAG condensation

Two vertices $u, v$ in a directed graph belong to the same **Strongly Connected Component (SCC)** if and only if directed paths exist both from $u$ to $v$ and from $v$ to $u$. Both Kosaraju's two-pass DFS and **Tarjan's single-pass DFS** partition $V$ into maximal SCCs in $\Theta(V + E)$ time by inspecting each vertex and each directed edge once.

Tarjan's algorithm assigns each discovered vertex an integer discovery timestamp `disc[u]` and tracks `low[u]`, the smallest discovery timestamp reachable from $u$'s DFS subtree via tree edges and back/cross edges to vertices currently on the active recursion stack. Whenever `low[u] == disc[u]`, $u$ is the root of a complete SCC, and popping the active stack down to $u$ emits that exact component!

Contracting every SCC into a single super-vertex creates the **condensation graph** $G^{\mathrm{SCC}}$, which is **always a DAG**: if two distinct SCCs $C_1$ and $C_2$ had directed edges in both directions between them, every vertex in $C_1$ could reach every vertex in $C_2$ and vice versa, contradicting maximality so $C_1$ and $C_2$ would have merged into one SCC!

### 3. Minimum Spanning Trees (MST): the Cut Property and Union-Find

Given a connected, undirected, edge-weighted graph $G = (V, E, w)$, a **Minimum Spanning Tree** connects all $V$ vertices using exactly $V - 1$ acyclic edges of minimum total weight. Both Kruskal's and Prim's algorithms rest on the **Cut Property**:

> **Cut Property:** For any nontrivial partition (cut) $(S, V \setminus S)$ of $V$ and any edge $e^* = (u, v)$ of minimum weight among all edges crossing the cut ($u \in S, v \notin S$), there exists an MST containing $e^*$ (and if $e^*$ is the unique minimum-weight crossing edge, *every* MST must contain $e^*$).

*Proof by exchange argument:* Suppose an MST $T$ omits $e^* = (u, v)$. Adding $e^*$ to $T$ creates a unique cycle connecting $u \in S$ to $v \notin S$; because the cycle returns from $V \setminus S$ back to $S$, it must contain at least one other crossing edge $e' \neq e^*$ with $w(e') \ge w(e^*)$. Replacing $e'$ with $e^*$ yields a new spanning tree $T' = (T \setminus \{e'\}) \cup \{e^*\}$ with total weight $w(T') = w(T) - w(e') + w(e^*) \le w(T)$, proving optimality!

- **Kruskal's algorithm** sorts edges by ascending weight ($O(E \log E)$) and adds an edge $(u, v)$ whenever `find(u) != find(v)` in a **Disjoint-Set Union (Union-Find)** forest. Combining **union by rank/size** with **path compression** reduces $m$ union/find operations on $n$ vertices to $O(m\,\alpha(n))$ amortized time, where $\alpha(n)$ is the inverse Ackermann function ($\alpha(n) \le 4$ for every physically conceivable input up to $n = 2^{65536}$!).
- **Prim's algorithm** grows a single tree from a source vertex using a binary or $d$-ary min-heap in $O((V + E)\log V)$ time—preferable on dense graphs or when edges are generated lazily on the fly.

## Fully worked example

Evaluate five benchmark graph representation, DAG, SCC, and MST calculations matching our Module 6 practice bank:

1. **Adjacency matrix vs. undirected CSR memory ratio ($n = 1000$ vertices, $m = 4500$ edges):**
   Dense matrix entries $= n^2 = 1{,}000{,}000$; undirected CSR entries $= n + 2 m = 1000 + 9000 = 10{,}000$:
   $$
   \text{Ratio} = \frac{1{,}000{,}000}{10{,}000} = 100.0\text{-fold memory reduction}.
   $$
   (For $n = 500$ vertices and $m = 2250$ edges, $250{,}000 / 5000 = 50.0$-fold memory reduction.)

2. **Kruskal MST weight ($V = 6$ nodes, edges `A-B:2, B-C:3, C-D:4, A-C:5, B-D:6, D-E:1, E-F:2, C-F:7`):**
   Sorting edges in ascending weight order:
   - Add `D-E (1)` — components `{D,E}`
   - Add `A-B (2)` — components `{A,B}, {D,E}`
   - Add `E-F (2)` — components `{A,B}, {D,E,F}`
   - Add `B-C (3)` — components `{A,B,C}, {D,E,F}`
   - Add `C-D (4)` — merges all $6$ vertices with $V - 1 = 5$ edges! (Skip `A-C:5`, `B-D:6`, `C-F:7` as cycles.)
   Total unique MST weight:
   $$
   W_{\mathrm{MST}} = 1 + 2 + 2 + 3 + 4 = 12.0.
   $$

3. **Tarjan single-pass SCC inspection count ($V = 120$ vertices, $E = 380$ directed edges):**
   Each vertex and each edge is visited once during Tarjan DFS:
   $$
   V + E = 120 + 380 = 500.0\text{ primitive visits}.
   $$

4. **MST composition across a unique light cut edge ($w_{\mathrm{cut}} = 4.50$, left subtree MST $= 6.20$, right subtree MST $= 5.30$):**
   By the Cut Property, the unique minimum crossing edge bridges the two component MSTs with total weight:
   $$
   W_{\mathrm{total}} = 4.50 + 6.20 + 5.30 = 16.00.
   $$

5. **DAG critical-path latency (6-node workflow with edges `1->2:2 ms, 1->3:5 ms, 2->4:4 ms, 3->4:3 ms, 4->5:6 ms, 3->6:7 ms, 5->6:2 ms`):**
   Sweeping in topological order `1, 2, 3, 4, 5, 6`:
   - $\mathrm{dist}(1) = 0$, $\mathrm{dist}(2) = 2$, $\mathrm{dist}(3) = 5$
   - $\mathrm{dist}(4) = \max(2 + 4,\; 5 + 3) = \max(6, 8) = 8\ \mathrm{ms}$
   - $\mathrm{dist}(5) = 8 + 6 = 14\ \mathrm{ms}$
   - $\mathrm{dist}(6) = \max(5 + 7,\; 14 + 2) = \max(12, 16) = 16.0\ \mathrm{ms}$ (critical path `1 -> 3 -> 4 -> 5 -> 6`).

## Regimes and model breakdown

Three engineering traps arise when deploying textbook graph algorithms on large scientific workflows:

- **Recursion stack overflow in deep DFS:** Tarjan's recursive DFS overflows default OS call stacks (typically 8 MB) on million-node chain-like genomic assembly graphs; scientific implementations translate Tarjan's algorithm into an explicit heap-allocated iterative stack.
- **Dynamic edge insertions/deletions:** CSR arrays are read-only and immutable after construction; dynamic graphs requiring frequent edge mutations use adjacency hash maps, chunked edge arrays, or Packed Memory Arrays (PMAs) instead.
- **MST vs. Shortest-Path Tree confusion:** A Minimum Spanning Tree minimizes the *sum of all selected edges* across the network, NOT the shortest path from a given root to every node! Always verify whether an assay-routing problem optimizes total wiring/piping cost (MST) or source-to-target latency (Shortest Paths, Module 7).

All graph costs, synthetic workflow weights, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
