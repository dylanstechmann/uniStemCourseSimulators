# Spatial Data Structures: KD-Trees, Quadtrees & Bounding Volume Hierarchies (Robotics & Geometry)

## Learning aims

Balanced 1D search trees organize scalar timestamps and keys cleanly, yet autonomous laboratories, molecular dynamics engines, and 3D robotics manipulators live in **multi-dimensional Euclidean space** $\mathbb{R}^d$. Asking "which obstacle triangles intersect a 6-DOF robot arm swept along a candidate trajectory?" or "which 50 nearest lidar points surround a pipette tip?" by brute-force scanning every $N = 100{,}000$ triangle on every control tick scales as $\Theta(N)$ per query and wrecks real-time frame budgets. Worse still, picking the wrong spatial index—such as running exact KD-tree nearest-neighbor queries on 64-dimensional spectral embeddings or splitting a sparse robotics mesh at median triangle counts instead of minimizing bounding-box surface area—quietly destroys spatial pruning!

This module derives and compares the three canonical geometric partitioning families used across robotics and scientific computing: **object-independent space partitions** (**KD-trees** and **quadtrees/octrees**) and **object-tight bounding volume hierarchies (BVH)** optimized with the **Surface Area Heuristic (SAH)**. You will derive the exact $O(n^{1 - 1/d} + k)$ KD-tree orthogonal range complexity, quantify high-dimensional pruning collapse ($n^{-1/d} \to 1$), compute spread-dependent quadtree depth, evaluate SAH split costs, and analyze logarithmic BVH collision pruning on 3D obstacle meshes.

## Space partitioning versus object-tight bounding hierarchies

Spatial trees accelerate geometric queries by discarding entire regions of $\mathbb{R}^d$ whenever a single bounding test fails. Two contrasting philosophies govern how splits are placed:

- **Space-partitioning trees (KD-trees and quadtrees/octrees):** Partition ambient space $\mathbb{R}^d$ into disjoint hyperrectangles using axis-aligned hyperplanes.
  - A **KD-tree** cycles through coordinate axes $0, 1, \dots, d - 1$ (or splits along the widest bounding dimension) at the median point, guaranteeing balanced tree height $\lceil \log_2 n \rceil$ regardless of point clustering!
  - A **quadtree** (2D) or **octree** (3D) recursively subdivides each square or cube into $2^d$ equal geometric quadrants/octants until each leaf holds at most $1$ (or $k$) points. Tree depth depends on geometric **spread** $\Delta = \text{domain} / \delta_{\min}$ rather than solely on $n$, meaning closely clustered particles can produce arbitrarily deep branches unless compressed into a compressed quadtree.
- **Object-partitioning trees (Bounding Volume Hierarchies, BVH):** Partition the *set of geometric primitives* (triangles, capsules, robot links) into disjoint subsets and wrap each subset in a tight Axis-Aligned Bounding Box (AABB), Oriented Bounding Box (OBB), or sphere. Sibling bounding boxes may overlap in space, yet every primitive lives in **exactly one leaf** (zero primitive duplication across split planes, unlike octrees on long thin triangles!).

## Derivation: KD-tree range bounds, quadtree depth, and the Surface Area Heuristic (SAH)

### 1. Exact KD-tree orthogonal range complexity and the curse of dimensionality

Consider a balanced $d$-dimensional KD-tree constructed over $n$ points by cycling split axes every $d$ levels. How many subtrees can an axis-aligned query hyperplane (one face of a $d$-dimensional orthogonal range box) intersect? At level $0$ (axis $x_1$), a hyperplane perpendicular to $x_1$ crosses only one child; across the remaining $d - 1$ levels before axis $x_1$ repeats, the hyperplane can intersect **both** children at each of those $d - 1$ levels! Stepping $d$ levels down splits each subproblem into $n / 2^d$ points while spawning $2^{d - 1}$ intersected subtrees:

$$
Q(n) = 2^{d - 1}\,Q\!\left(\frac{n}{2^d}\right) + O(1).
$$

Applying Master Theorem Case 1 with $a = 2^{d - 1}$ and $b = 2^d$ gives critical exponent:

$$
\log_b a = \log_{2^d}\bigl(2^{d - 1}\bigr) = \frac{d - 1}{d} = 1 - \frac{1}{d} \implies Q_{\mathrm{range}}(n, k) = O\!\left(n^{1 - 1 / d} + k\right),
$$

where $k$ is the number of reported points inside the box. In 2D ($d = 2$), range queries touch $O(\sqrt{n} + k)$ nodes; in 3D ($d = 3$), $O(n^{2/3} + k)$ nodes. Now examine the fraction of all $n$ points visited by a range boundary as dimension $d$ grows:

$$
\frac{n^{1 - 1 / d}}{n} = n^{-1 / d}.
$$

At $d = 10$ and $n = 1024 = 2^{10}$, $n^{-1/10} = 2^{-1} = 0.50$ ($50\%$ of the tree is visited!); by $d = 20$ on $n = 10^6$ points, $n^{-1/20} \approx 0.50$ and hypersphere nearest-neighbor queries intersect nearly every hyperbox corner! That algebraic scaling is the **curse of dimensionality**, motivating approximate nearest-neighbor structures (LSH in Module 10 or HNSW graphs) whenever $d \gtrsim 16$.

### 2. Quadtree depth from workspace spread

For a square 2D workspace of side length $L$ containing points separated by minimum pairwise Euclidean distance $\delta_{\min}$, each quadtree subdivision halves cell width ($L / 2^h$). Separating two points at distance $\delta_{\min}$ into distinct leaf cells (requiring cell diagonal $\sqrt{2}\,L / 2^h < \delta_{\min}$, or cell width $L / 2^h \le \delta_{\min}$) requires tree depth:

$$
h_{\mathrm{quad}} \approx \left\lceil \log_2\!\left(\frac{L}{\delta_{\min}}\right) \right\rceil.
$$

### 3. BVH Surface Area Heuristic (SAH) and pruning rejection rate

In 3D ray tracing and robotic collision checking, what is the probability that a random uniform query ray or swept segment hitting parent bounding box $P$ (surface area $S_P$) also hits child box $L \subseteq P$ (surface area $S_L$)? By **Crofton's theorem** in integral geometry, the conditional geometric hit probability equals the exact **surface-area ratio** $P(\text{hit } L \mid \text{hit } P) = S_L / S_P$!

Partitioning $N_P$ primitives inside parent box $P$ into left subset ($N_L$ primitives, bounding surface area $S_L$) and right subset ($N_R$ primitives, surface area $S_R$) therefore has expected query traversal cost:

$$
C_{\mathrm{SAH}} = C_{\mathrm{trav}} + \frac{S_L}{S_P}\,N_L\,C_{\mathrm{int}} + \frac{S_R}{S_P}\,N_R\,C_{\mathrm{int}},
$$

where $C_{\mathrm{trav}}$ is the cost of testing child AABBs and descending, and $C_{\mathrm{int}}$ is the cost of one exact primitive intersection test. Minimizing $C_{\mathrm{SAH}}$ over binned split candidates along $(x, y, z)$ deliberately creates **asymmetric splits** whenever a tiny dense robot gripper sits next to a huge empty laboratory table—carving off vast empty volume early so queries reject almost every triangle!

If a balanced BVH collision query against $N$ obstacle triangles visits $N_{\mathrm{vis}}$ leaf triangles and skips $N - N_{\mathrm{vis}}$, the **pruning rejection percentage** is:

$$
\eta_{\mathrm{prune}} = 100\,\frac{N - N_{\mathrm{vis}}}{N}\%,
$$

and average visited internal/leaf nodes over uniform random queries scale logarithmically as $a \log_2(N) + b$.

## Fully worked example

Verify six concrete spatial-indexing calculations matching our Module 5 practice bank (including our fixed-axis BVH scaling graph):

1. **KD-tree orthogonal range term $n^{1 - 1/d}$ ($d = 3$, $n = 64{,}000$ points):**
   Since $64{,}000 = 40^3$:
   $$
   n^{1 - 1/3} = 64{,}000^{2/3} = 40^2 = 1600.0\text{ subtrees}.
   $$
   (In 2D with $d = 2$ and $n = 160{,}000$ points, $n^{1 - 1/2} = \sqrt{160{,}000} = 400.0$ subtrees.)

2. **BVH Surface Area Heuristic (SAH) split cost ($C_{\mathrm{trav}} = 1.00$, $C_{\mathrm{int}} = 2.00$, $S_L / S_P = 0.400$, $N_L = 10$, $S_R / S_P = 0.500$, $N_R = 6$):**
   $$
   C_{\mathrm{SAH}} = 1.00 + (0.400)(10)(2.00) + (0.500)(6)(2.00) = 1.00 + 8.00 + 6.00 = 15.00.
   $$

3. **2D quadtree depth ($L = 10.24\ \mathrm{m}$ workspace, minimum separation $\delta_{\min} = 0.0100\ \mathrm{m}$):**
   $$
   h_{\mathrm{quad}} = \log_2\!\left(\frac{10.24}{0.0100}\right) = \log_2(1024) = 10.0\text{ levels}.
   $$

4. **BVH collision pruning rejection rate ($N = 10{,}000$ obstacle triangles, $N_{\mathrm{vis}} = 320$ visited):**
   $$
   \eta_{\mathrm{prune}} = 100\,\frac{10{,}000 - 320}{10{,}000} = 96.80\%\text{ pruned}.
   $$
   (Notice the unpruned complement is $3.20\%$; numerical grading uses a tight complement-scaled tolerance so $100\%$ is strictly rejected!)

5. **High-dimensional KD-tree pruning collapse ($d = 10$, $n = 1024 = 2^{10}$):**
   $$
   100\,n^{-1/10} = 100 \times 2^{-1} = 50.0\%\text{ of the tree visited by a single range boundary}.
   $$

6. **Logarithmic BVH node-visit scaling across point-cloud scales ($\log_2 N \in \{10, 14, 18\}$):**
   Under $C(\log_2 N) = 3.0 \log_2 N + 6.0$, mean node visits scale cleanly from $36.0$ ($\log_2 N = 10$) to $48.0$ ($\log_2 N = 14$) to $60.0$ ($\log_2 N = 18$), confirming $O(\log N)$ balanced hierarchy depth.

## Regimes and model breakdown

Three physical and geometric regimes challenge static spatial trees in scientific robotics:

- **Dynamic moving obstacles:** Rebuilding an SAH BVH from scratch every 1 ms control tick is costly; real-time motion planners either refit AABB bounds bottom-up in $O(N)$ time while topology stays intact or maintain a two-level TLAS/BLAS hierarchy separating static lab benches from moving manipulator links.
- **Extreme aspect ratios & degenerate coplanar meshes:** Diagonal slender tubes fill huge Axis-Aligned Bounding Boxes with mostly empty air; switching to Oriented Bounding Boxes (OBBs) or splitting primitives across spatial boundaries (SBVH) restores tight culling at slightly higher box-test cost.
- **High-dimensional embeddings ($d > 16$):** Exact KD-tree and ball-tree backtracking collapses toward brute-force $O(N)$ scanning; switch to randomized LSH (Module 10) or navigable small-world proximity graphs for high-dimensional retrieval.

All geometric pruning models, SAH weights, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
