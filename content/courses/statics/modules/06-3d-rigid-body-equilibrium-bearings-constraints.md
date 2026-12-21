# 3D Rigid-Body Equilibrium, Bearing Reactions, and Proper Constraint Checks

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Six Scalar Equations and 3D Support Models

A free rigid body in three-dimensional Euclidean space possesses six kinematic degrees of freedom—three translations $(u_x, u_y, u_z)$ and three rotations $(\theta_x, \theta_y, \theta_z)$—and is governed by the vector equilibrium pair:

$$\sum \mathbf{F} = \mathbf{0}, \qquad \sum \mathbf{M}_O = \sum_{i} (\mathbf{r}_i \times \mathbf{F}_i) + \sum_{j} \mathbf{C}_j = \mathbf{0},$$

which expands into six independent scalar equations: $\sum F_x = 0$, $\sum F_y = 0$, $\sum F_z = 0$ and $\sum M_x = 0$, $\sum M_y = 0$, $\sum M_z = 0$. Standard 3D idealized supports supply distinct reaction counts depending on which translations and rotations they restrain:
- **Smooth surface, roller, or cable/link:** Restrains 1 translation normal to contact (or along link), supplying **1** force unknown.
- **Ball-and-socket joint:** Restrains all 3 translations while allowing free 3D rotation, supplying **3** orthogonal force unknowns $(R_x, R_y, R_z)$ and zero reaction couples.
- **Single aligned radial journal bearing:** Restrains radial motion perpendicular to a shaft axis; when paired along a properly aligned shaft, each radial journal bearing supplies **2** transverse radial force unknowns and zero axial thrust or bending couple.
- **Single thrust-and-radial bearing:** Adds axial restraint along the shaft, supplying **3** force unknowns $(R_x, R_y, R_z)$ when properly aligned with a companion radial bearing.
- **Single unaligned hinge or cantilevered journal bearing:** An isolated single hinge or long sleeve bearing must resist both translation and transverse tilting, supplying up to **5** unknowns (3 forces and 2 bending couples, leaving only axial rotation free). However, whenever **two or more collinear hinges or bearings** are aligned along a shaft axis at separation $d$, opposite radial force couples ($\pm R_{\perp}$ over lever arm $d$) resist pitch and yaw bending moments directly, so local bending couples at each bearing are omitted in statically determinate modeling.
- **Fixed 3D wall or welded clamp:** Restrains all 6 degrees of freedom, supplying **6** unknowns (3 forces and 3 moment couples).

## 2. Strategic Axis-Moment Elimination

In 3D equilibrium, direct $6 \times 6$ simultaneous solution is rarely needed if moment axes are chosen strategically. Summing moments about any axis $\mathcal{L}$ intersected by four or five unknown reaction lines immediately eliminates all of those unknowns in one scalar equation $\hat{\mathbf{u}}_{\mathcal{L}}\cdot\sum\mathbf{M}_A = 0$. For a hatch plate hinged along the $x$-axis and held by a single oblique 3D cable, summing moments about the $x$-axis ($\sum M_x = 0$) solves the cable tension cleanly before any hinge force is touched.

## 3. First-Principles Derivation: 6-DOF Plücker Equilibrium Matrix, Bearing Constraint Counting, and Axis-Concurrency Degeneracy

### 3.1 Wrench Formulation and the $6 \times m$ Plücker Equilibrium Matrix

Stack the net external force $\mathbf{F}_{\text{ext}} \in \mathbb{R}^3$ and external moment about origin $O$, $\mathbf{M}_{\text{ext},O} \in \mathbb{R}^3$, into a single 6-component **external load wrench** $\mathbf{w}_{\text{ext}} = (\mathbf{F}_{\text{ext}};\; \mathbf{M}_{\text{ext},O}) \in \mathbb{R}^6$. Represent each scalar reaction unknown $r_k$ ($k = 1, \dots, m$) by its normalized **Plücker wrench column** $\mathbf{g}_k \in \mathbb{R}^6$:
- For a point-force reaction along unit vector $\hat{\mathbf{u}}_k$ passing through support point $\mathbf{p}_k$:
  $$\mathbf{g}_k = \begin{bmatrix} \hat{\mathbf{u}}_k \\ \mathbf{p}_k \times \hat{\mathbf{u}}_k \end{bmatrix}.$$
- For a pure reaction couple (e.g., at a fixed wall or unaligned hinge) directed along unit axis $\hat{\mathbf{m}}_k$:
  $$\mathbf{g}_k = \begin{bmatrix} \mathbf{0} \\ \hat{\mathbf{m}}_k \end{bmatrix}.$$

Collecting all $m$ reaction columns into the $6 \times m$ **3D equilibrium constraint matrix** $G = [\mathbf{g}_1 \;\; \mathbf{g}_2 \;\; \cdots \;\; \mathbf{g}_m]$ expresses 3D static equilibrium compactly as

$$G\,\mathbf{r} = -\mathbf{w}_{\text{ext}}.$$

By the fundamental theorem of linear algebra, a 3D rigid body is **statically determinate and properly constrained** if and only if $m = 6$ and $\operatorname{rank}(G) = 6$ (equivalently $\det(G) \neq 0$). When $m > 6$ with $\operatorname{rank}(G) = 6$, the body is statically indeterminate of degree $m - 6$; when $\operatorname{rank}(G) < 6$ (even if $m \ge 6$), the body is **improperly constrained**, and every nonzero vector $\boldsymbol{\xi} = (\delta\mathbf{u};\; \delta\boldsymbol{\theta}) \in \ker(G^T)$ represents an unrestrained infinitesimal rigid-body twist (free translation or rotation) against which the supports supply zero virtual work:

$$\mathbf{g}_k^T \boldsymbol{\xi} = \hat{\mathbf{u}}_k\cdot\delta\mathbf{u} + (\mathbf{p}_k \times \hat{\mathbf{u}}_k)\cdot\delta\boldsymbol{\theta} = 0 \qquad \forall k = 1, \dots, m.$$

### 3.2 Proof of Bearing Alignment Constraint Counting

Consider a horizontal rigid shaft aligned along the $y$-axis supported by two bearings at $A(0, 0, 0)$ and $B(0, L, 0)$. If $A$ is a combined radial-and-thrust bearing ($A_x, A_y, A_z$) and $B$ is a radial journal bearing ($B_x, B_z$), plus a drive torque coupling $M_{Ay}$ resists shaft spin about $y$, the six Plücker columns are:

$$G = \begin{bmatrix} 1 & 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & L & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & -L & 0 & 0 \end{bmatrix} \implies |\det(G)| = L^2 > 0.$$

Notice why including bending moments $(M_{Ax}, M_{Az}, M_{Bx}, M_{Bz})$ at aligned bearings would raise $m$ from $6$ to $10$ (degree $4$ statically indeterminate) without adding any new constrained degree of freedom: the bearing span $L$ already furnishes full rank via columns $4$ and $5$ with $|\det(G)| = L^2$. Notice also that radial reaction sensitivity scales inversely with bearing spacing $L$ ($B_x, B_z \propto 1/L$), so shrinking the bearing span amplifies radial bearing loads rapidly.

### 3.3 Proof of Singular Axis-Concurrency and Parallel-Line Degeneracies

Suppose a 3D body has $m = 6$ force reactions, yet **all six reaction lines intersect a single common straight axis $\mathcal{L}$**. Without loss of generality, choose the coordinate origin $O$ on $\mathcal{L}$ and align the $x$-axis ($\hat{\mathbf{i}}$) along $\mathcal{L}$. For every support $k \in \{1, \dots, 6\}$, we may slide its force along its line of action to its intersection point $\mathbf{p}_k = x_k\,\hat{\mathbf{i}}$ on $\mathcal{L}$. Computing the $x$-moment component (row $4$ of $G$) gives

$$(\mathbf{p}_k \times \hat{\mathbf{u}}_k)_x = \hat{\mathbf{i}} \cdot \big((x_k\,\hat{\mathbf{i}}) \times \hat{\mathbf{u}}_k\big) = 0 \qquad \forall k = 1, \dots, 6.$$

Row $4$ of $G$ is **identically zero**! Therefore $\det(G) = 0$, $\operatorname{rank}(G) \le 5$, and the pure axial rotation twist $\boldsymbol{\xi} = (0, 0, 0;\; 1, 0, 0)^T$ lies in $\ker(G^T)$: the entire rigid body can spin freely about axis $\mathcal{L}$ under any nonzero external torque $M_{\text{ext},x} \neq 0$.

Two analogous rank-drop proofs identify the remaining 3D improper constraints:
- **All reaction lines parallel to one direction $\hat{\mathbf{e}}$ (say $\hat{\mathbf{k}}$):** Rows $1$ and $2$ ($x$- and $y$-forces) and row $6$ ($z$-moment) vanish identically, dropping $\operatorname{rank}(G) \le 3$ and leaving free $x$-translation, $y$-translation, and $z$-rotation (e.g., six vertical cables supporting a platform).
- **All reaction lines coplanar in a single plane (say $z = 0$):** Row $3$ ($z$-force) and rows $4, 5$ ($x$- and $y$-moments) vanish identically, dropping $\operatorname{rank}(G) \le 3$ and leaving out-of-plane heave, roll, and pitch completely unrestrained.

## 4. Quantitative Scaling and Regime Comparison

| 3D Support Configuration | Unknowns $m$ | Active $\operatorname{rank}(G)$ | Unconstrained Twist Mode | Classification |
| --- | ---: | ---: | --- | --- |
| Fixed 3D welded cantilever | $6$ | $6$ | None ($\ker G^T = \{\mathbf{0}\}$) | Determinate & stable |
| Ball-and-socket + 3 non-concurrent links | $6$ | $6$ | None | Determinate & stable |
| Aligned radial+thrust ($A$) + radial ($B$) + drive torque | $6$ | $6$ | None ($|\det G| = L^2$) | Determinate shaft ($R_{\perp} \propto 1/L$) |
| Two aligned hinges along $x$ (no cable) | $5$ (4 radial + 1 axial) | $5$ | Free rotation about $x$-axis | Mechanism (requires 1 cable/stop) |
| Six reactions all intersecting $x$-axis | $6$ | $\le 5$ | Infinitesimal spin about $x$-axis | Improperly constrained (axis singular) |
| Four vertical cables holding horizontal plate | $4$ | $3$ | Lateral $x, y$ sway + $z$-yaw | Under-constrained & parallel singular |
| Dual thrust bearings on heated shaft | $7$ (with drive torque) | $6$ | None (1 self-stress axial state) | Statically indeterminate (thermal lock) |

## 5. Worked Example: Transverse Bearing Reactions on a Synthetic Shaft

Consider a rigid $3.00\text{ m}$ horizontal shaft lying along the $y$-axis, supported by ideal aligned radial journal bearings at $A(0, 0, 0)$ and $B(0, 3.00, 0)\text{ m}$ (supplying $(A_x, A_z)$ and $(B_x, B_z)$). The shaft carries a vertical load $F_z = -900\text{ N}$ at $(0, 1.00, 0)\text{ m}$ and a lateral load $F_x = +600\text{ N}$ at $(0, 2.00, 0)\text{ m}$:

1. **Active subsystem check:** Because all applied loads are strictly transverse to the $y$-axis and intersect the shaft centerline, $\sum F_y = 0$ and $\sum M_y = 0$ are identically satisfied, leaving a full-rank $4 \times 4$ system ($\det = L^2 = 9.00\text{ m}^2$) for the four radial reactions.
2. **Vertical plane ($yz$) moments about $A$ ($\sum M_x = 0$):**
   $$B_z(3.00) - 900(1.00) = 0 \implies B_z = +300\text{ N}, \qquad \sum F_z = A_z + 300 - 900 = 0 \implies A_z = +600\text{ N}.$$
3. **Horizontal plane ($xy$) moments about $A$ ($\sum M_z = 0$):**
   $$-B_x(3.00) - 600(2.00) = 0 \implies B_x = -400\text{ N}, \qquad \sum F_x = A_x - 400 + 600 = 0 \implies A_x = -200\text{ N}.$$
4. **Resultant radial bearing loads:** $|\mathbf{R}_A| = \sqrt{(-200)^2 + 600^2} = 632.5\text{ N}$ and $|\mathbf{R}_B| = \sqrt{(-400)^2 + 300^2} = 500.0\text{ N}$. Notice that shifting bearing $B$ inward to $y = 1.50\text{ m}$ would double $B_z$ to $600\text{ N}$ and drive $B_x$ to $-800\text{ N}$.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Shaft elastic deflection and bearing edge-loading:** Dropping local bending couples at aligned journal bearings assumes perfect alignment and rigid shafts; real flexible shafts tilt inside sleeve bearings, generating concentrated edge-contact couples that accelerate wear.
- **Axial thermal lockup in paired thrust bearings:** Installing two thrust bearings instead of one locating (thrust) plus one floating (radial) bearing makes axial equilibrium indeterminate, generating massive compressive preload under modest temperature rises.
- **Bearing clearance and dry friction torque:** Radial play allows small rigid-body tilting before contact engages, while dry bushing friction introduces nonzero resisting torque $M_y$ proportional to $|\mathbf{R}_{\perp}|$.
- **Unmodeled dynamic imbalance:** Rotating shafts with eccentric center-of-mass offsets generate centrifugal bearing forces $m e \omega^2$ outside static equilibrium (`dynamics`).

### 6.2 Scope Boundaries

All 3D shaft, hinge, and bearing calculations above are synthetic rigid-body equilibrium teaching exercises. Bearing $L_{10}$ fatigue life, shaft torsional/bending stresses, and deflection limits belong to `mechanics-of-materials` and `mechanical-design`; nothing here provides machinery qualification or PE structural certification.
