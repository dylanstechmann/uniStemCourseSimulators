# Priority Queues, Binary/d-ary Heaps, Order Statistics & Linear-Time Selection

## Learning aims

Autonomous-laboratory event schedulers, Dijkstra shortest-path planners, and streaming outlier filters constantly ask two order-based questions: **what is the smallest (or highest-priority) pending item right now**, and **what is the exact $k$-th order statistic (such as the median or 95th percentile) of an unsorted batch of sensor readings**? Sorting the entire dataset on every update wastes $\Theta(n \log n)$ work when only the minimum or median is needed. Yet even among heap implementations, subtle structural parameters matter enormously: switching a dense-graph Dijkstra priority queue from a binary heap ($d = 2$) to a cache-friendly $d$-ary heap tuned to edge density $d \approx E / V$ slashes `decrease-key` pointer chasing and cuts L1 cache misses dramatically.

This module derives the array-layout indexing and exact operation counts of **binary and $d$-ary heaps**, proves **Floyd's $\Theta(n)$ bottom-up `build-heap` bound**, optimizes $d$-ary branching factor for Dijkstra workloads, contrasts **expected-linear randomized Quickselect** against the **Blum–Floyd–Pratt–Rivest–Tarjan (BFPRT) worst-case $\Theta(n)$ median-of-medians algorithm**, and proves algebraically why grouping into blocks of size $5$ achieves linear time whereas grouping into blocks of size $3$ collapses to $\Theta(n \log n)$.

## Binary and $d$-ary heap invariants in contiguous memory

A **$d$-ary min-heap** ($d \ge 2$) is a nearly complete rooted tree stored **without pointers** in a single contiguous zero-indexed array `H[0..n-1]`, satisfying the heap-order invariant that every child is at least as large as its parent:

$$
H[\mathrm{parent}(i)] \le H[i], \qquad \mathrm{parent}(i) = \left\lfloor \frac{i - 1}{d} \right\rfloor, \qquad \mathrm{child}_j(i) = d\,i + j \quad (1 \le j \le d).
$$

Eliminating explicit child pointers packs up to $8$ contiguous 8-byte keys inside a single 64-byte CPU cache line (making $d = 4$ or $d = 8$ dramatically faster than pointer-heavy Fibonacci heaps on modern hardware despite Fibonacci heaps' superior theoretical amortized `decrease-key`!).

A $d$-ary heap holding $n$ elements has height $h = \lfloor \log_d((d - 1)n) \rfloor \approx \log_d n$. Comparing its two core priority-queue updates reveals a clean architectural trade-off:
- **`decrease-key` (or `insert` — sift-up):** Compares the promoted node only with its single parent at each level up to the root, executing at most $\log_d n$ comparisons. Larger $d$ makes the tree shallower and **speeds up `decrease-key`**.
- **`extract-min` (sift-down):** Replaces the root with the last leaf and pushes it downward; at each level, finding the smallest of the node's $d$ children costs $d$ comparisons, totaling at most $d \log_d n$ comparisons. Larger $d$ **slows down `extract-min`** (since $d / \ln d$ grows for $d \ge 3$).

## Derivation: Floyd linear build-heap, optimal $d$-ary Dijkstra, and BFPRT selection

### 1. Proof of Floyd's $\Theta(n)$ bottom-up `build-heap`

Inserting $n$ elements sequentially into an empty binary heap takes $\Theta(n \log n)$ worst-case work because the bottom half of the elements travel all the way up from depth $\log_2 n$. Floyd's bottom-up algorithm reverses the direction: it treats leaves (half the array) as trivial 1-node heaps and calls `sift-down` backwards from index $\lfloor n / 2 \rfloor - 1$ down to $0$.

In a binary heap ($d = 2$) of $n$ elements, at most $\lceil n / 2^{h+1} \rceil$ nodes sit at height $h$ above the leaves, and sifting a node at height $h$ down requires at most $2 h$ key comparisons (comparing the two children plus comparing the smaller child with the parent). Summing across all heights and applying the standard infinite series $\sum_{h=0}^\infty h x^h = x / (1 - x)^2$ at $x = 1/2$:

$$
C_{\mathrm{build}}(n) \le \sum_{h=0}^{\lfloor \log_2 n \rfloor} \frac{n}{2^{h+1}} \cdot (2 h) = n \sum_{h=0}^\infty \frac{h}{2^h} = n \cdot \frac{1/2}{(1 - 1/2)^2} = 2 n = \Theta(n).
$$

Bottom-up heap construction therefore uses at most $2 n$ comparisons—strictly linear time!

### 2. Balancing $d$-ary heap branching factor for Dijkstra's algorithm

Running Dijkstra's shortest-path algorithm on a connected graph with $V$ vertices and $E$ edges executes $V$ `extract-min` calls and up to $E$ `decrease-key` calls. With a $d$-ary heap, total comparison work scales as:

$$
W_{\mathrm{Dijkstra}}(d) = \Theta\!\left(V d \log_d V + E \log_d V\right) = \Theta\!\left(\frac{(V d + E)\,\ln V}{\ln d}\right).
$$

Matching the two numerator terms balances `extract-min` and `decrease-key` work when $V d \approx E$, selecting the natural graph-density branching factor:

$$
d^* \approx \max\!\left(2,\; \frac{E}{V}\right).
$$

On dense graphs ($E = \Theta(V^2)$), $d = E / V$ collapses Dijkstra's complexity to $O(E \log_{E/V} V) = O(E)$, beating binary heaps' $O(E \log V)$ without any Fibonacci-heap pointer overhead!

### 3. Linear-time order statistics: Quickselect vs. Median-of-Medians (BFPRT)

To find the $k$-th smallest element in an unsorted array of $n$ distinct keys:
- **Randomized Quickselect:** Picks a uniformly random pivot, partitions the array in $\Theta(n)$ time, and recurses **only on the single side** containing rank $k$. Expected work solves $E[T(n)] \le E[T(3n/4)] + \Theta(n) = \Theta(n)$ with small constant factors, though an unlucky worst-case pivot sequence still hits $\Theta(n^2)$.
- **BFPRT Median-of-Medians (worst-case $\Theta(n)$):** Guarantees a balanced pivot deterministically:
  1. Partition the $n$ keys into $\lceil n / 5 \rceil$ groups of $5$ elements and sort each 5-element group in $O(1)$ time to find its median.
  2. Recursively compute the exact median $p^*$ of those $\lceil n / 5 \rceil$ group medians.
  3. Partition all $n$ elements around $p^*$ and recurse on the side containing rank $k$.

How many elements are guaranteed to be $\le p^*$ (or $\ge p^*$)? At least half of the $\lceil n / 5 \rceil$ groups have medians $\le p^*$, and each such group contributes at least $3$ elements $\le p^*$ (its median plus its $2$ smaller elements). Ignoring small boundary terms, at least $\frac{3}{10} n$ ($30\%$) of all elements lie strictly on each side of $p^*$, capping the remaining recursive subproblem at **$70\%$** ($7 n / 10$):

$$
T_5(n) \le T_5\!\left(\frac{n}{5}\right) + T_5\!\left(\frac{7 n}{10}\right) + c n.
$$

Check the Akra–Bazzi sum at $p = 1$: $\frac{1}{5} + \frac{7}{10} = \frac{9}{10} < 1$! Because the total subproblem fraction is strictly below $1$, geometric decay gives $T_5(n) \le 10 c n = \Theta(n)$ worst-case time.

Now test **group size $3$**! Half the $n/3$ groups contribute $2$ elements on one side, eliminating only $\frac{1}{3} n$ elements and leaving a worst-case subproblem of $\frac{2}{3} n$:

$$
T_3(n) \le T_3\!\left(\frac{n}{3}\right) + T_3\!\left(\frac{2 n}{3}\right) + c n.
$$

Here the Akra–Bazzi sum at $p = 1$ equals $\frac{1}{3} + \frac{2}{3} = 1.00$ exactly! Work stays constant at every level of the recursion tree, yielding $T_3(n) = \Theta(n \log n)$—proving why group size $5$ is the smallest odd group size achieving deterministic linear selection.

## Fully worked example

Evaluate five benchmark heap and selection calculations matching our Module 3 practice bank:

1. **$d$-ary heap height ($d = 4$, $n = 1024$ keys):**
   $$
   h = \log_4(1024) = \frac{\log_2(1024)}{\log_2 4} = \frac{10}{2} = 5.00\text{ levels}.
   $$
   (In an $8$-ary heap with $n = 4096$ keys, $h = \log_8(4096) = 12 / 3 = 4.00$ levels.)

2. **Floyd bottom-up `build-heap` upper bound ($n = 2500$ elements):**
   $$
   C_{\mathrm{build}}(2500) \le 2(2500) = 5000.0\text{ key comparisons}.
   $$

3. **BFPRT median-of-medians maximum surviving subproblem percentage (group size $5$):**
   Eliminating at least $30.0\%$ leaves at most:
   $$
   100\% - 30.0\% = 70.0\%\text{ of the input in the second recursive call}.
   $$

4. **Worst-case `extract-min` comparisons in a $4$-ary heap ($n = 4096$ keys):**
   With $\log_4(4096) = 6$ levels and $d = 4$ child comparisons per level:
   $$
   C_{\mathrm{extract}} = d \log_d n = 4 \times 6 = 24.0\text{ comparisons}.
   $$

5. **Optimal $d$-ary heap branching factor for a synthetic sensor roadmap ($V = 500$, $E = 8000$):**
   $$
   d^* = \frac{E}{V} = \frac{8000}{500} = 16.0.
   $$

## Regimes and model breakdown

Practical scientific libraries combine asymptotic insights with hardware profiling:

- **Introselect hybrid defense:** Because BFPRT's constant factor ($10 c$) is noticeably slower than randomized Quickselect on typical floating-point arrays, production implementations (such as C++ `std::nth_element`) run Quickselect by default and switch to median-of-medians (or heapselect) only if recursion depth exceeds $2 \log_2 n$, achieving both fast average speed and guaranteed worst-case $O(n)$ protection!
- **Duplicate keys and 3-way partitioning:** Standard 2-way Lomuto partitioning degrades to $\Theta(n^2)$ on arrays with many identical sensor values; Dutch-National-Flag 3-way partitioning (`< pivot`, `== pivot`, `> pivot`) eliminates duplicate-key degeneration immediately.
- **Fibonacci vs. $d$-ary heaps:** Despite Fibonacci heaps' $O(1)$ amortized `decrease-key`, their dynamic node allocations, pointer chasing, and poor cache locality routinely lose by $3\times$–$5\times$ to contiguous 4-ary or 8-ary heaps on real robotics roadmaps.

All priority-queue bounds, synthetic graph dimensions, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
