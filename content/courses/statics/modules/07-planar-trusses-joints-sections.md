# Planar Trusses: Method of Joints, Zero-Force Members, and Method of Sections

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Ideal Planar Truss Assumptions and Static Determinacy

An **ideal planar truss** is a triangulated planar assembly of slender straight bars joined exclusively at their endpoints by **frictionless pins**, with all external forces and support reactions applied solely **at the pin joints** and member self-weight neglected (or lumped equally at endpoint nodes). Under these four axioms, every truss bar acts as an axial **two-force member** carrying pure internal **tension** ($T > 0$, pulling away from cut nodes) or pure internal **compression** ($C < 0$, pushing into cut nodes), with identically zero internal shear or bending moment.

For a planar truss containing $m$ bars (often denoted $b$), $r$ independent external support reactions, and $j$ pin joints, each pin supplies two scalar force-equilibrium equations ($\sum F_x = 0, \sum F_y = 0$), yielding Maxwell's 2D static determinacy criterion:

$$m + r = 2j \qquad (\text{equivalently } b + r = 2j).$$

When $m + r < 2j$, the truss is under-constrained and unstable; when $m + r > 2j$, the truss is statically indeterminate (requiring elastic bar-elongation compatibility in `mechanics-of-materials`). Crucially, $m + r = 2j$ is a **necessary** counting condition, never a sufficient guarantee of geometric stability.

## 2. Method of Joints and Method of Sections

The **method of joints** isolates one pin at a time as a concurrent 2D particle, stepping sequentially from joints having at most two unknown bar forces. While systematic for full-truss force tables, marching through dozens of nodes is inefficient and accumulates rounding error when only one interior bar is desired.

**Ritter's method of sections** slices completely through the truss along an imaginary cut intersecting **at most three** unknown bars, isolating either the left or right rigid free-body segment. Enforcing planar rigid-body equilibrium ($\sum F_x = 0, \sum F_y = 0, \sum M_P = 0$) on the cut segment directly extracts interior chord and web forces in one step without solving intermediate joints.

## 3. First-Principles Derivation: Maxwell Determinacy, Zero-Force Member Proofs, and Ritter Moment-Center Isolation

### 3.1 Nodal Equilibrium Matrix and Inductive Proof of Maxwell's Rule

Consider a planar truss with $j$ nodes, $m$ straight bars, and $r$ external reaction components. For each bar $e = (p, q)$ connecting node $p$ to node $q$, let $\hat{\mathbf{u}}_{pq} = (\mathbf{r}_q - \mathbf{r}_p)/L_e$ be the unit direction vector from $p$ toward $q$ and let $f_e$ be the signed axial bar force ($f_e > 0$ tension). Isolating every pin $p \in \{1, \dots, j\}$ yields $2j$ linear equilibrium equations assembled in matrix form:

$$B\,\mathbf{f} + C\,\mathbf{r} = -\mathbf{p}_{\text{ext}}, \qquad B \in \mathbb{R}^{2j \times m}, \quad C \in \mathbb{R}^{2j \times r},$$

where $\mathbf{f} \in \mathbb{R}^m$ holds all bar forces, $\mathbf{r} \in \mathbb{R}^r$ holds external support reactions, and $\mathbf{p}_{\text{ext}} \in \mathbb{R}^{2j}$ holds external nodal loads. The combined $2j \times (m + r)$ equilibrium matrix $[B \;\; C]$ is square if and only if $m + r = 2j$, and admits a unique solution for every nodal load vector if and only if $\det([B \;\; C]) \neq 0$.

For a **simple planar truss** built inductively from a minimal rigid triangle ($j_0 = 3$ non-collinear joints, $m_0 = 3$ bars), each newly added joint is triangulated by attaching $2$ non-collinear bars ($\Delta j = 1, \Delta m = 2$). After $k$ added joints,

$$j = 3 + k, \qquad m = 3 + 2k \implies m = 2j - 3.$$

Adding a statically determinate planar support set ($r = 3$, e.g., pin + non-collinear roller) recovers Maxwell's global identity $m + r = (2j - 3) + 3 = 2j$. Because every new node introduces a $2 \times 2$ block with non-collinear unit vectors ($\det[\hat{\mathbf{u}}_a, \hat{\mathbf{u}}_b] = \sin\Delta\theta \neq 0$), the nodal matrix is block-triangular and nonsingular by induction! Conversely, substituting a 4-bar rectangular bay ($m = 4, j = 4$) while placing two crossed diagonals in an adjacent bay preserves $m = 2j - 3$ globally yet creates a rank-deficient rectangular mechanism in one bay and an indeterminate self-stressed bay in the other.

### 3.2 Vector-Projection Proofs of Zero-Force Member Theorems

Inspecting unloaded, unsupported pins before solving avoids wasted algebra and immediately reveals redundant load paths under a given load case:
1. **Unloaded two-bar joint theorem:** Suppose exactly two non-collinear bars with unit vectors $\hat{\mathbf{u}}_1, \hat{\mathbf{u}}_2$ (angle $\theta \notin \{0^\circ, 180^\circ\}$) meet at a pin carrying zero external force and zero support reaction. Equilibrium requires $F_1 \hat{\mathbf{u}}_1 + F_2 \hat{\mathbf{u}}_2 = \mathbf{0}$. Taking the 2D scalar cross product with $\hat{\mathbf{u}}_1$ eliminates $F_1$:
   $$F_2\,(\hat{\mathbf{u}}_1 \times \hat{\mathbf{u}}_2)_z = F_2 \sin\theta = 0 \implies F_2 = 0 \implies F_1 = 0.$$
2. **Unloaded three-bar collinear theorem:** Suppose three bars meet at an unloaded, unsupported pin such that bars $1$ and $2$ are collinear ($\hat{\mathbf{u}}_2 = -\hat{\mathbf{u}}_1$) while bar $3$ enters at angle $\alpha \notin \{0^\circ, 180^\circ\}$. Choose unit normal $\hat{\mathbf{n}} \perp \hat{\mathbf{u}}_1$ and project $\sum \mathbf{F} = \mathbf{0}$ onto $\hat{\mathbf{n}}$:
   $$\hat{\mathbf{n}} \cdot (F_1 \hat{\mathbf{u}}_1 - F_2 \hat{\mathbf{u}}_1 + F_3 \hat{\mathbf{u}}_3) = F_3\,(\hat{\mathbf{n}} \cdot \hat{\mathbf{u}}_3) = F_3 \sin\alpha = 0 \implies F_3 = 0.$$
   Projecting subsequently along $\hat{\mathbf{u}}_1$ gives $F_1 - F_2 = 0 \implies F_1 = F_2$. Although $F_3 = 0$ under that static load case, removing bar $3$ physically would turn the collinear chord into an unstable knee joint susceptible to lateral buckling or alternate live loads.

### 3.3 Ritter's Method of Sections: Moment-Center Isolation and Panel-Shear Equations

Cut a planar truss completely into two parts across three bars $\{1, 2, 3\}$ whose lines of action are neither all parallel nor all concurrent. Isolate the left segment carrying known external reactions and loads (resultant moment $M_{\text{ext}, P}$ about any point $P$). To isolate bar force $F_3$ in a **single decoupled scalar equation**, locate the **Ritter moment center** $P_{12}$ at the exact geometric intersection of the extended lines of action of bars $1$ and $2$ (note that $P_{12}$ need not lie physically on the cut segment!). Because the perpendicular lever arms of $F_1$ and $F_2$ about $P_{12}$ vanish identically, summing moments about $P_{12}$ gives

$$\sum M_{P_{12}} = F_3\,d_{3,\perp}(P_{12}) + M_{\text{ext}, P_{12}} = 0 \implies F_3 = -\frac{M_{\text{ext}, P_{12}}}{d_{3,\perp}(P_{12})},$$

where $d_{3,\perp}(P_{12}) = (\mathbf{r}_{P_{12}Q_3} \times \hat{\mathbf{u}}_3)_z$ is the signed lever arm of bar $3$ about $P_{12}$. Even on a **tapered roof truss** with pitched top chords and horizontal bottom chords, extending the cut top and bottom chords back to their shared support apex $A$ isolates the interior web diagonal cleanly in one moment equation!

In the special case of a **parallel-chord bridge truss** of constant depth $h$ (top chord horizontal, bottom chord horizontal, diagonal inclined at angle $\theta$ to horizontal), the intersection $P_{12}$ of the two chords lies at infinity. Instead of a moment sum, resolving forces perpendicular to the parallel chords yields the **panel-shear equation**:

$$\sum F_y = V_{\text{panel}} \pm F_{\text{diag}}\sin\theta = 0 \implies |F_{\text{diag}}| = \frac{|V_{\text{panel}}|}{\sin\theta},$$

while taking moments about the opposite chord pin gives $|F_{\text{chord}}| = |M_{\text{node}}| / h$. Notice the deep connection to beams (Module 10): chords resist global bending moment $M/h$ while diagonals resist global panel shear $V/\sin\theta$.

## 4. Quantitative Scaling and Regime Comparison

| Truss Configuration / Aspect Ratio | Depth-to-Span $h/L$ | Midspan Chord Force $|F_{\text{chord}}| / P$ | End-Diagonal Force $|F_{\text{diag}}| / P$ | Determinacy / Structural Scaling Note |
| --- | ---: | ---: | ---: | --- |
| Deep symmetric 2-bay truss ($\theta = 53.1^\circ$) | $0.667$ | $0.375$ | $0.625$ | Low bar forces; long compression web bars |
| Classic 3–4–5 2-bay truss ($\theta = 36.9^\circ$) | $0.375$ | $0.667$ | $0.833$ | Balanced chord and diagonal force demands |
| Shallow 2-bay roof truss ($\theta = 18.4^\circ$) | $0.167$ | $1.500$ | $1.581$ | Chord force scales as $L/(4h)$; diagonal as $1/(2\sin\theta)$ |
| Very shallow truss ($\theta = 8.5^\circ$) | $0.075$ | $3.333$ | $3.371$ | Severe axial force amplification; high buckling risk |
| Rectangular unbraced bay ($m + r = 2j$ globally) | Any | Undefined | Undefined | Rank-deficient internal mechanism ($\det = 0$) |
| Cross-braced X-panel ($m + r = 2j + 1$) | Any | Indeterminate | Indeterminate | Degree-1 indeterminate; requires axial stiffness $EA/L$ |

## 5. Worked Example: Synthetic Two-Bay Truss Joint and Section Check

Consider a symmetric $10.0\text{ m}$ planar truss with bottom nodes $A(0,0)$, $C(5.00, 0)$, $B(10.0, 0)\text{ m}$ and top apex $D(5.00, 3.75)\text{ m}$ ($j = 4, m = 5, r = 3 \implies m + r = 8 = 2j$, creating $3\text{–}4\text{–}5$ triangles with diagonal length $6.25\text{ m}$, $\sin\theta = 0.600$, $\cos\theta = 0.800$), supported by a pin at $A$ and roller at $B$, carrying $80.0\text{ kN}$ downward at bottom node $C$:

1. **Global support reactions:** By symmetry, $A_y = B_y = 40.0\text{ kN}$ and $A_x = 0$.
2. **Joint $A$ equilibrium:** Assume $F_{AD}$ in compression (pushing down-left toward $A$) and $F_{AC}$ in tension (pulling right). Vertical balance $\sum F_y = 40.0 - F_{AD}(0.600) = 0 \implies F_{AD} = 66.67\text{ kN}$ (compression). Horizontal balance $\sum F_x = F_{AC} - 66.67(0.800) = 0 \implies F_{AC} = 53.33\text{ kN}$ (tension).
3. **Section / Joint $C$ cross-check:** Cutting bars $AD$ and $AC$ and taking moments about apex $D(5.00, 3.75)$ isolates bottom chord $AC$ directly: $F_{AC}(3.75) - 40.0(5.00) = 0 \implies F_{AC} = 200.0 / 3.75 = 53.33\text{ kN}$ tension, matching Joint $A$. Vertical tie $CD$ balances the $80.0\text{ kN}$ load directly ($F_{CD} = 80.0\text{ kN}$ tension), while $F_{CB} = 53.33\text{ kN}$ tension.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Gusset-plate joint rigidity (secondary bending):** Real steel and timber trusses use bolted or welded gusset plates rather than frictionless pins; joint rotational stiffness introduces secondary bending moments neglected by pure two-force truss theory.
- **Off-node distributed loads:** Roof purlins, deck slabs, or heavy bar self-weight resting between pin joints generate local transverse shear and bending inside chord bars, turning them into multi-force frame members.
- **Euler buckling of compression chords:** Statics evaluates axial compression magnitude $|C|$, yet slender compression bars typically fail by elastic lateral buckling ($P_{\text{cr}} = \pi^2 EI / L_{\text{eff}}^2$) far below material yield strength (`mechanics-of-materials`).
- **Hidden geometric mechanisms:** Counting $m + r = 2j$ alone never catches collinear joints or parallel-link panels; only verifying full rank of $[B \;\; C]$ or inductive triangulation certifies geometric rigidity.

### 6.2 Scope Boundaries

All truss bar forces, Ritter cuts, and zero-force checks above are synthetic rigid-body educational models. Truss deflections, indeterminate member sharing, bolted gusset design, and column buckling belong to `mechanics-of-materials`; nothing here certifies bridge, crane, or roof-truss construction or provides PE approval.
