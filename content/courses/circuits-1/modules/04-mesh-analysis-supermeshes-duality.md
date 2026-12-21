# Planar Mesh Analysis, Supermeshes, Source Transformation, and Duality

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Planar Meshes and Window Currents

While nodal analysis uses KCL to solve for unknown node potentials, **mesh analysis** uses KVL to solve for circulating loop currents around the interior "windows" (meshes) of a **planar** circuit graph. A graph is planar if and only if it can be drawn in a two-dimensional plane with zero crossing branches. Non-planar graphs—characterized by Kuratowski's theorem as any graph containing a subdivision of the complete graph $K_5$ or the complete bipartite utility graph $K_{3,3}$—have no well-defined interior window basis and must instead be solved by nodal analysis or general fundamental loop matrices built from a spanning tree.

Assigning clockwise mesh currents $i_1, i_2, \dots, i_m$ to every interior window automatically satisfies KCL at every node because each interior branch shared by meshes $j$ and $k$ carries the exact difference $i_{jk} = i_j - i_k$ (entering one mesh's boundary and leaving the other). Writing KVL around each mesh produces a linear system $\mathbf{R}\mathbf{i}_m = \mathbf{v}_s$. For purely resistive planar circuits with independent voltage sources, the mesh resistance matrix $\mathbf{R}$ is symmetric: diagonal entry $R_{kk}$ sums all resistances around mesh $k$'s perimeter, while off-diagonal entry $R_{jk}$ equals the negative sum of resistances shared between meshes $j$ and $k$.

## 2. Current Sources and Supermeshes

An ideal current source enforces a branch current constraint without specifying its own terminal voltage $v_{\text{src}}$. Two cases occur:
- **Outer-perimeter current source:** If a current source belongs exclusively to one mesh $k$, it pins $i_k = \pm I_{\text{src}}$ directly (matching orientation), removing $i_k$ as an unknown and skipping KVL around mesh $k$.
- **Shared interior current source:** If an independent or dependent current source lies on the boundary shared by two meshes $j$ and $k$, enclosing both windows removes the shared branch from the contour to form a **supermesh**:
  1. Write one KVL equation around the outer perimeter of the combined supermesh (excluding the unknown voltage across the shared current-source branch).
  2. Append the exact current constraint relating the two mesh currents across the shared branch, e.g., $i_j - i_k = I_{\text{src}}$.

## 3. Source Transformation

At any two-terminal port, an independent voltage source $V_s$ in series with finite resistance $R_s > 0$ obeys $v = V_s - R_s i$, which rearranges identically to $i = (V_s / R_s) - v / R_s$—the exact port equation of an independent current source $I_s = V_s / R_s$ in parallel with the same resistance $R_s$. Replacing one form with the other leaves all external node voltages and branch currents unchanged. Source transformation applies identically to linear dependent sources *provided* the controlling voltage or current lies strictly outside the transformed branch so it is not destroyed by the substitution.

## 4. First-Principles Derivation: Euler's Planar Formula, Mesh Matrix $\mathbf{R} = \mathbf{M}\mathbf{R}_b\mathbf{M}^T$, Supermesh Elimination, and Planar Duality

### 4.1 Proof of Euler's Formula and Exact Mesh Count $m = b - n + 1$

Consider any connected planar graph embedded in the plane without edge crossings, having $n$ nodes (vertices), $b$ branches (edges), and $f$ faces (regions separated by edges, counting $m$ bounded interior meshes plus $1$ unbounded exterior face, so $f = m + 1$). Construct the graph inductively starting from a **spanning tree** $\mathcal{T}$:

1. **Base spanning tree:** Any tree on $n$ vertices is connected and acyclic, containing $b_{\text{tree}} = n - 1$ edges and enclosing zero interior windows, so there is only the single exterior face ($f_{\text{tree}} = 1$). Evaluating Euler's invariant yields:
   $$n - b_{\text{tree}} + f_{\text{tree}} = n - (n - 1) + 1 = 2.$$
2. **Chord addition step:** Restore the remaining $b - (n - 1)$ non-tree branches (chords) one at a time in the planar embedding. Because the graph is already connected, inserting a single chord connects two existing vertices without crossings and splits exactly one existing face into two faces. Thus each chord increases $b$ by $+1$ and $f$ by $+1$, leaving $n - b + f$ strictly invariant:
   $$n - b + f = 2.$$

Substituting $f = m + 1$ immediately proves **Euler's planar mesh formula**:

$$b = n + m - 1 \qquad \Longleftrightarrow \qquad m = b - (n - 1).$$

Recall from Module 1 that the nullspace of the reduced incidence matrix $\ker(\mathbf{A})$ has dimension $b - (n - 1)$. Therefore, for every connected planar network, the $m$ interior window currents match $\dim(\ker(\mathbf{A}))$ identically and—because every interior branch appears in at most two adjacent meshes with opposite orientations—form a linearly independent basis spanning all admissible KCL current distributions!

### 4.2 Matrix Derivation of $\mathbf{R}\mathbf{i}_m = \mathbf{v}_s$ and Supermesh Elimination

Define the **mesh-branch incidence matrix** $\mathbf{M} \in \{-1, 0, +1\}^{m \times b}$, where entry $(k, \beta)$ is $+1$ if branch $\beta$ aligns with clockwise mesh $k$, $-1$ if it opposes clockwise mesh $k$, and $0$ if it does not border mesh $k$. Every branch current is generated by the $m$ mesh currents via $\mathbf{i} = \mathbf{M}^T \mathbf{i}_m$. Because every mesh boundary forms a closed cycle, each node incident to mesh $k$ has one entering and one leaving mesh edge, guaranteeing exact topological orthogonality $\mathbf{A}\mathbf{M}^T = \mathbf{0}$ (so KCL $\mathbf{A}\mathbf{i} = \mathbf{A}\mathbf{M}^T \mathbf{i}_m = \mathbf{0}$ holds automatically).

Now combine KVL around every mesh ($\mathbf{M}\mathbf{v} = \mathbf{0}$) with the linear resistive branch law $\mathbf{v} = \mathbf{R}_b \mathbf{i} - \mathbf{v}_{s,b}$, where $\mathbf{R}_b = \operatorname{diag}(R_1, \dots, R_b)$ has strictly positive entries and $\mathbf{v}_{s,b}$ collects branch voltage rises:

$$\mathbf{M}\left(\mathbf{R}_b \mathbf{M}^T \mathbf{i}_m - \mathbf{v}_{s,b}\right) = \mathbf{0} \implies \underbrace{\left(\mathbf{M}\mathbf{R}_b \mathbf{M}^T\right)}_{\mathbf{R}}\mathbf{i}_m = \underbrace{\mathbf{M}\mathbf{v}_{s,b}}_{\mathbf{v}_s}.$$

Just as $\mathbf{G} = \mathbf{A}\mathbf{G}_b \mathbf{A}^T$ is symmetric positive definite (SPD), $\mathbf{R} = \mathbf{M}\mathbf{R}_b \mathbf{M}^T$ is strictly SPD for connected passive planar networks because $\mathbf{i}_m^T \mathbf{R}\mathbf{i}_m = \mathbf{i}^T \mathbf{R}_b \mathbf{i} = \sum_{\beta=1}^b R_\beta i_\beta^2 > 0$ for all $\mathbf{i}_m \neq \mathbf{0}$. When a dependent voltage source (such as a CCVS $v_d = r_m i_1$ in mesh 2) enters KVL, moving $-r_m i_1$ to the left-hand side shifts off-diagonal entry $R_{21}$ without altering $R_{12}$, rendering $\mathbf{R}$ asymmetric ($R_{12} \neq R_{21}$).

When a shared branch between clockwise meshes $j$ and $k$ contains an ideal current source $I_{\text{src}}$ with unknown terminal drop $v_{\text{src}}$ (positive along mesh $j$, opposing mesh $k$), the two raw mesh KVL rows read:

$$\sum_{\ell=1}^m R_{j\ell} i_\ell + v_{\text{src}} = v_{s,j}, \qquad \sum_{\ell=1}^m R_{k\ell} i_\ell - v_{\text{src}} = v_{s,k}.$$

Adding rows $j$ and $k$ cancels $v_{\text{src}}$ identically to yield the **supermesh KVL row** $\sum_\ell (R_{j\ell} + R_{k\ell}) i_\ell = v_{s,j} + v_{s,k}$, while the second row is replaced by the shared-branch constraint $i_j - i_k = \pm I_{\text{src}}$. Notice how supermesh elimination is the exact algebraic transpose of supernode elimination!

### 4.3 Rigorous Planar Network Duality

Every connected planar graph $\mathcal{G}$ with $n$ nodes, $b$ branches, and $m$ interior meshes possesses a unique **geometric dual graph** $\mathcal{G}^*$ constructed by placing:
1. One non-reference dual node $k^*$ inside each interior mesh $k \in \{1, \dots, m\}$, plus the dual datum node $0^*$ in the exterior face (giving $n^* = m + 1$ nodes).
2. One dual branch $\beta^*$ crossing each primal branch $\beta$ between the two faces adjacent to $\beta$ (giving $b^* = b$ branches and $m^* = b^* - n^* + 1 = n - 1$ dual meshes).

Under this geometric bijection, the primal mesh incidence matrix equals the dual reduced node incidence matrix identically: $\mathbf{M}(\mathcal{G}) = \mathbf{A}(\mathcal{G}^*)$! Consequently, mapping every primal resistance $R_\beta$ to numerical dual conductance $G_\beta^* = R_\beta$ (in S), primal inductance $L_\beta$ to dual capacitance $C_\beta^* = L_\beta$ (in F), primal voltage source $v_{s,\beta}$ to dual current source $i_{s,\beta}^* = v_{s,\beta}$, and primal mesh currents $\mathbf{i}_m$ to dual node potentials $\mathbf{e}^*$ transforms the primal mesh equation $\mathbf{M}\mathbf{R}_b \mathbf{M}^T \mathbf{i}_m = \mathbf{M}\mathbf{v}_{s,b}$ verbatim into the dual nodal equation $\mathbf{A}^*\mathbf{G}_b^* (\mathbf{A}^*)^T \mathbf{e}^* = \mathbf{A}^*\mathbf{i}_{s,b}^*$. Non-planar graphs lack a geometric dual, explaining why duality is an intrinsically planar symmetry.

## 5. Quantitative Scaling and Regime Comparison

| Analysis Method / Network Class | Equation Count | Matrix Form & Symmetry | Ideal Source Handling | Optimal Use Criterion |
| --- | --- | --- | --- | --- |
| Nodal analysis (any graph) | $n - 1$ (minus grounded $V_s$) | $\mathbf{G} = \mathbf{A}\mathbf{G}_b\mathbf{A}^T$ (SPD if passive) | Supernode for floating $V_s$ | Always works; minimal size when $n - 1 < m$ or non-planar |
| Planar mesh analysis | $m = b - n + 1$ (minus outer $I_s$) | $\mathbf{R} = \mathbf{M}\mathbf{R}_b\mathbf{M}^T$ (SPD if passive) | Supermesh for shared $I_s$ | Planar networks where $m < n - 1$ and mostly voltage sources |
| Active mesh (CCVS / VCVS) | $m$ | Asymmetric $\mathbf{R}$ ($R_{jk} \neq R_{kj}$) | Express $v_x, i_x$ in $\mathbf{i}_m$ | Planar active loops; check $\det(\mathbf{R}) \neq 0$ |
| Source transformation ($V_s$–$R_s \leftrightarrow I_s \parallel R_s$) | Reduces $n$ or $m$ by $1$ per step | Preserves external port $v$–$i$ | Invalid for ideal $R_s = 0$ or $R_s \to \infty$ | Fast reduction when no controlling variable lies inside branch |
| Dual-graph mapping ($\mathcal{G} \to \mathcal{G}^*$) | Maps $m \leftrightarrow n^* - 1$ | $\mathbf{M} = \mathbf{A}^*$ verbatim | Series $V_s \leftrightarrow$ parallel $I_s^*$ | Converts series $RLC$ proofs immediately to parallel $RLC$ |

## 6. Worked Example: Two-Mesh Supermesh with Series Branch Resistance

Consider two adjacent clockwise meshes 1 and 2 ($n = 4$, $b = 5$, confirming $m = 5 - 4 + 1 = 2$): mesh 1 contains a $V_1 = 30.0\text{ V}$ source (raising potential clockwise) in series with $R_1 = 5.00\ \Omega$ on the left leg; the shared middle branch holds an upward current source $I_0 = 2.00\text{ A}$ in series with $R_m = 3.00\ \Omega$ (note that $R_m$ in series with an ideal current source fixes the branch current at $2.00\text{ A}$ while still developing a $6.00\text{ V}$ drop across itself); mesh 2 contains $R_2 = 10.0\ \Omega$ on the right leg and a $V_2 = 10.0\text{ V}$ source opposing clockwise current on the bottom leg.

1. **Current constraint across shared upward source $I_0$:**
   Upward net current is mesh 2 upward ($+i_2$) minus mesh 1 downward ($-i_1$):
   $$i_2 - i_1 = 2.00\text{ A} \implies i_2 = i_1 + 2.00.$$
2. **Supermesh KVL around the combined outer perimeter** (traversing mesh 1 left leg, across top to mesh 2 right leg, then bottom back to mesh 1):
   $$-30.0 + 5.00\,i_1 + 10.0\,i_2 + 10.0 = 0 \implies 5.00\,i_1 + 10.0\,i_2 = 20.0.$$
3. **Solve the $2 \times 2$ system:**
   $$5.00\,i_1 + 10.0(i_1 + 2.00) = 20.0 \implies 15.0\,i_1 = 0.00 \implies i_1 = 0.00\text{ A}, \qquad i_2 = 2.00\text{ A}.$$
4. **Recover terminal voltage across the ideal current source and audit Tellegen balance:** Taking the bottom rail as $0\text{ V}$, the node above the shared branch sits at $e_{\text{top}} = 30.0 - 5.00(0.00) = 30.0\text{ V}$ (confirmed from mesh 2: $10.0 + 10.0(2.00) = 30.0\text{ V}$). Because $2.00\text{ A}$ flows upward through $R_m = 3.00\ \Omega$, it incurs a $6.00\text{ V}$ voltage drop along the upward direction, so the ideal current source must supply a voltage rise of $v_{I_0} = 30.0 + 3.00(2.00) = 36.0\text{ V}$ from bottom to top. Auditing PSC powers confirms exact Tellegen conservation: $I_0$ delivers $p_{I_0} = -(36.0)(2.00) = -72.0\text{ W}$, balancing $p_{R_m} = +12.0\text{ W}$, $p_{R_2} = +40.0\text{ W}$, $p_{V_2} = +(10.0)(2.00) = +20.0\text{ W}$, and $p_{V_1} = p_{R_1} = 0\text{ W}$ ($\sum p_b = 0.00\text{ W}$).

## 7. Model Breakdown, Bench Confounders, and Scope Boundaries

### 7.1 Model Breakdown and Bench Confounders

1. **Non-planar interconnect topology:** Multilayer printed circuit boards routinely contain crossing traces forming $K_{3,3}$ or $K_5$ minors; applying naive window-mesh analysis to a non-planar graph misses cross-bridge couplings and violates KCL or KVL. General circuit simulators therefore standardize on MNA rather than mesh analysis.
2. **Internal power distortion under source transformation:** Transforming a $12\text{ V}$ source in series with $R_s = 6\ \Omega$ into a $2\text{ A}$ source in parallel with $6\ \Omega$ leaves external port $v$–$i$ curves identical, yet under open-circuit conditions the voltage-source circuit dissipates $0\text{ W}$ internally while the transformed current-source circuit dissipates $2^2 \times 6 = 24\text{ W}$ internally.
3. **Current-source compliance limits:** Real benchtop current sources cannot sustain arbitrary terminal voltage; if an open-circuited mesh forces required $v_{\text{src}}$ above the supply compliance rail, the current source collapses into a voltage-limited rail and the supermesh constraint $i_j - i_k = I_{\text{src}}$ breaks down.
4. **Mutual magnetic coupling between adjacent meshes:** Physically adjacent current loops share mutual inductance $M_{jk}$, injecting off-diagonal $j\omega M_{jk}$ terms during transients and AC operation that do not appear in DC resistive mesh matrices.

### 7.2 Scope Boundaries

Mesh analysis, supermesh elimination, and duality above apply strictly to ideal lumped planar networks. Non-planar fundamental loop matrices, coupled magnetic transformers, multilayer PCB crosstalk, and hardware safety certifications are out of scope.
