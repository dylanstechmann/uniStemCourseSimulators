# 3D Space Trusses, Compound Trusses, and Spatial Determinacy Limits

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Space Truss Determinacy and Tetrahedral Construction

Three-dimensional **space trusses** model spatial transmission towers, lightweight aerospace booms, radar pedestals, and tripod rigs as pin-jointed networks of straight axial bars connected by frictionless **ball-and-socket** spherical joints, with all external loads applied strictly at the joints. Because every 3D pin joint provides three scalar force-equilibrium equations ($\sum F_x = 0, \sum F_y = 0, \sum F_z = 0$), a statically determinate 3D space truss with $m$ bars (also written $b$), $r$ independent external support reactions, and $j$ joints obeys Maxwell's 3D determinacy count:

$$m + r = 3j \qquad (\text{equivalently } b + r = 3j).$$

The minimal internally rigid 3D space truss is the **tetrahedron** ($j = 4$ non-coplanar vertices, $m = 6$ edges), which requires $r = 6$ properly arranged external reaction components ($6 + 6 = 3 \times 4$). Each additional rigid joint added to a spatial core requires **three** non-coplanar bars ($\Delta m = 3\,\Delta j$).

## 2. Solving Concurrent 3D Joints and Spatial Zero-Force Rules

At any spatial node $D$ connected by straight bars to neighboring nodes $A, B, C, \dots$, express each unknown bar force as $\mathbf{F}_{DA} = T_{DA}\,\hat{\mathbf{u}}_{DA}$, where $\hat{\mathbf{u}}_{DA} = (\mathbf{r}_A - \mathbf{r}_D)/|\mathbf{r}_A - \mathbf{r}_D|$ points away from $D$ (so $T_{DA} > 0$ denotes tension and $T_{DA} < 0$ denotes compression). Solving $\sum \mathbf{F}_D = \mathbf{0}$ yields a $3 \times 3$ linear system at any joint having three non-coplanar unknown bars.

Before solving large spatial networks, apply two spatial **zero-force member rules** at unloaded, unsupported joints:
- **Out-of-plane bar rule:** If all bars meeting at an unloaded 3D joint except one lie in a common plane, the single out-of-plane bar carries **zero** force.
- **Non-coplanar triad rule:** If only three non-coplanar bars meet at an unloaded, unsupported joint, all three carry zero force.

## 3. First-Principles Derivation: Tetrahedral Rigidity, Compound Decomposition, and Maxwell-Calladine Index Theorem

### 3.1 Spatial Equilibrium Matrix and Tetrahedral Minimal Rigidity Proof

Assemble the $3j$ scalar force equations across all $j$ joints of a 3D pin-jointed bar assembly into the global matrix equation

$$B\,\mathbf{f} + C\,\mathbf{r} = -\mathbf{p}_{\text{ext}}, \qquad B \in \mathbb{R}^{3j \times m}, \quad C \in \mathbb{R}^{3j \times r}.$$

A free rigid body in $\mathbb{R}^3$ has $6$ rigid-body motions (3 translations + 3 rotations), so the bar equilibrium matrix $B$ of an unsupported truss can have rank at most $3j - 6$. Thus internal minimal rigidity requires at least $m = 3j - 6$ bars. Check the smallest non-degenerate 3D simplex ($j = 4$ vertices $\mathbf{r}_1, \mathbf{r}_2, \mathbf{r}_3, \mathbf{r}_4$ with non-zero tetrahedral volume $V = \frac{1}{6}|(\mathbf{r}_2 - \mathbf{r}_1)\cdot((\mathbf{r}_3 - \mathbf{r}_1)\times(\mathbf{r}_4 - \mathbf{r}_1))| > 0$):
- The number of distinct vertex pairs is $\binom{4}{2} = 6$, matching $3(4) - 6 = 6$ exactly!
- At vertex $4$, the three incident bar unit vectors $\hat{\mathbf{u}}_{41}, \hat{\mathbf{u}}_{42}, \hat{\mathbf{u}}_{43}$ satisfy $|\det[\hat{\mathbf{u}}_{41}, \hat{\mathbf{u}}_{42}, \hat{\mathbf{u}}_{43}]| = \frac{6V}{L_{41}L_{42}L_{43}} > 0$, uniquely fixing vertex $4$ relative to base triangle $1\text{–}2\text{–}3$.

Inductively appending any new node $k$ via three non-coplanar bars to an existing rigid spatial truss adds $3$ equations and $3$ unknowns with nonsingular local direction-cosine determinant $\det(U_k) = \hat{\mathbf{u}}_1\cdot(\hat{\mathbf{u}}_2\times\hat{\mathbf{u}}_3) \neq 0$, preserving $m = 3j - 6$ and full rank $3j - 6$. Similarly, for the out-of-plane zero-force rule, let $\hat{\mathbf{n}}$ be the unit normal to the plane containing $n - 1$ coplanar bars at an unloaded joint. Taking the dot product of $\sum \mathbf{F} = \mathbf{0}$ with $\hat{\mathbf{n}}$ annihilates every coplanar bar ($\hat{\mathbf{n}}\cdot\hat{\mathbf{u}}_i = 0$) and leaves

$$F_{\text{out}}\,(\hat{\mathbf{n}}\cdot\hat{\mathbf{u}}_{\text{out}}) = 0 \implies F_{\text{out}} = 0,$$

because $\hat{\mathbf{n}}\cdot\hat{\mathbf{u}}_{\text{out}} = \sin\phi_{\text{out}} \neq 0$ for any bar strictly out of the plane.

### 3.2 Compound Truss Load-Path Decomposition

A **compound truss** connects two or more internally rigid simple trusses into a single statically determinate structure without adding redundant internal triangulation. To remove all relative rigid-body degrees of freedom between two independent rigid sub-trusses $S_1$ and $S_2$:
- In **2D**, $S_2$ has $3$ relative DOFs, so connecting $S_1$ and $S_2$ requires **3** non-parallel, non-concurrent link bars (or one shared frictionless pin plus $1$ non-concurrent link bar).
- In **3D**, $S_2$ has $6$ relative DOFs, so connecting $S_1$ and $S_2$ requires **6** link bars whose Plücker lines have full rank $6$ (or one shared ball-and-socket pin plus $3$ properly oriented bars).

Analyzing a compound truss begins by solving global external reactions first, then cutting solely through the connecting links (a compound section cut) to determine the inter-truss transfer forces directly before descending into each simple sub-truss by Method of Joints.

### 3.3 Static-vs-Kinematic Instability Classification: Maxwell-Calladine Index Theorem

Why does Maxwell's arithmetic rule $m + r = 3j$ fail to catch collapsible 3D geometries? Let $H = [B \;\; C] \in \mathbb{R}^{3j \times (m+r)}$ be the full spatial equilibrium matrix, whose transpose $H^T \in \mathbb{R}^{(m+r)\times 3j}$ is the **compatibility matrix** mapping nodal displacements $\mathbf{d} \in \mathbb{R}^{3j}$ to bar elongations and support displacements $\mathbf{e} = H^T \mathbf{d}$. Define two fundamental integers:
- $s \equiv \dim\ker(H)$: number of independent **states of self-stress** (nonzero internal bar forces in equilibrium with zero external load, i.e., degree of static indeterminacy);
- $k \equiv \dim\ker(H^T)$: number of independent **inextensional kinematic mechanisms** (nonzero nodal displacements producing zero first-order bar stretch, i.e., structural instability modes).

Applying the rank-nullity theorem simultaneously to $H$ and $H^T$ yields $\operatorname{rank}(H) = (m + r) - s$ and $\operatorname{rank}(H^T) = 3j - k$. Since $\operatorname{rank}(H) = \operatorname{rank}(H^T)$, eliminating the rank proves the **Maxwell–Calladine index theorem** (Calladine, 1978):

$$(m + r) - 3j = s - k.$$

This exact identity classifies every possible 3D space truss cleanly into four regimes:
1. **Statically & kinematically determinate ($s = 0, k = 0$):** Requires $m + r = 3j$ AND $\operatorname{rank}(H) = 3j$; unique equilibrium forces, zero collapse modes.
2. **Statically indeterminate, kinematically rigid ($s > 0, k = 0$):** Over-braced ($m + r > 3j$); safe against mechanisms, requires elastic stiffness matrix $K = B \operatorname{diag}(EA/L) B^T$ to distribute forces.
3. **Statically determinate, kinematically unstable ($s = 0, k > 0$):** Under-braced ($m + r < 3j$); collapses freely under generic loads.
4. **Simultaneously self-stressed and unstable ($s > 0, k > 0$):** Occurs even when $m + r = 3j$ (so $s = k \ge 1$)! Classic examples include moving one bar from an unbraced bay to double-brace a neighboring bay, placing a 4-vertex tripod apex **coplanar** with its three base anchors ($h = 0 \implies \det U = 0$, giving $s = 1$ in-plane self-stress and $k = 1$ vertical infinitesimal mechanism!), or supporting a rigid space truss with $6$ reactions intersecting a single axis.

## 4. Quantitative Scaling and Regime Comparison

| Spatial Truss Topology / Aspect Ratio | $j$ | $m$ | $r$ | $(s, k)$ Index | Axial Compression Amplification $|F| / (P/3)$ | Stability Classification |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| Tall symmetric tripod ($h/R = 2.00$) | $4$ | $3$ (legs) | $9$ (3 pins) | $(0, 0)$ (apex) | $\sqrt{1 + 0.5^2} = 1.118$ | Well-conditioned spatial truss |
| Standard 3–4–5 tripod ($h/R = 4/3$) | $4$ | $3$ (legs) | $9$ (3 pins) | $(0, 0)$ (apex) | $\sqrt{1 + 0.75^2} = 1.250$ | Balanced vertical/radial load split |
| Shallow dome tripod ($h/R = 0.25$) | $4$ | $3$ (legs) | $9$ (3 pins) | $(0, 0)$ (apex) | $\sqrt{1 + 4.0^2} = 4.123$ | High radial thrust; snap-through risk |
| Flat coplanar tripod ($h/R = 0$) | $4$ | $3$ (legs) | $9$ (3 pins) | $(1, 1)$ | $\to \infty$ (vertical load) | Infinitesimal mechanism + self-stress |
| Free rigid tetrahedron + 6 proper links | $4$ | $6$ | $6$ | $(0, 0)$ | Finite, unique | Minimal determinate 3D space truss |
| Swapped-bar compound tower ($m+r=3j$) | $8$ | $18$ | $6$ | $(1, 1)$ | Singular in unbraced bay | Hidden mechanism despite $m + r = 3j$ |

## 5. Worked Example: Symmetric Tetrahedral Space Tripod

Consider a 3D tripod with apex $D(0, 0, 4.00)\text{ m}$ supported by three $5.00\text{ m}$ struts anchored to ball-and-socket pins $A(3.00, 0, 0)$, $B(-1.50, 2.598, 0)$, and $C(-1.50, -2.598, 0)\text{ m}$, carrying a pure downward vertical load $\mathbf{P} = -1500\,\hat{\mathbf{k}}\text{ N}$ at $D$:

1. **Non-coplanarity check and unit direction vectors:** Each strut has vertical component $u_z = -4.00/5.00 = -0.800$, while horizontal projections point symmetrically at $0^\circ, 120^\circ, 240^\circ$ with radial magnitude $3.00/5.00 = 0.600$. The determinant is $|\det(U)| = \frac{3\sqrt{3}}{2}(0.600)^2(0.800) = 0.748 > 0$, confirming full rank ($s = k = 0$ at apex $D$).
2. **Horizontal equilibrium ($\sum F_x = 0, \sum F_y = 0$):** Azimuthal $120^\circ$ symmetry forces equal strut forces $T_A = T_B = T_C = T$ so horizontal vector projections sum identically to zero.
3. **Vertical equilibrium ($\sum F_z = 0$):** $-1500 + 3\,T\,(-0.800) = 0 \implies T = -625.0\text{ N}$, meaning each strut carries $625.0\text{ N}$ in axial compression and transfers $+500.0\text{ N}$ upward vertical reaction plus $375.0\text{ N}$ outward horizontal thrust to each base anchor.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Shallow-dome snap-through nonlinearity:** Near the flat coplanar limit ($h/R \ll 1$), elastic bar shortening reduces apex height $h$ dynamically under load, triggering sudden nonlinear snap-through buckling even though small-displacement statics predicts $(s, k) = (0, 0)$.
- **Welded tubular space-frame rigidity:** Real aerospace and architectural space frames often weld hollow tubes directly at nodal spheres rather than using frictionless ball-and-socket pins, creating frame bending moments alongside axial truss loads.
- **Self-stress from fabrication tolerance ($s > 0$):** Whenever a space truss is statically indeterminate ($s \ge 1$), forcing a bar that is $1\text{ mm}$ too short into its socket locks in large permanent preload stresses even with zero external load.
- **Compression-leg buckling and foundation slip:** High outward radial thrusts in shallow tripods can cause base pads to slide or slender compression legs to buckle well below yield (`mechanics-of-materials`).

### 6.2 Scope Boundaries

All 3D space-truss matrices, Maxwell–Calladine classifications, and tripod calculations above are synthetic rigid-body educational exercises. Finite-element stiffness assembly, buckling curves, and welded node sizing belong to `mechanics-of-materials`; nothing here certifies tower construction, crane booms, or PE approval.
