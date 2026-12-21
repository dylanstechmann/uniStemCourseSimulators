# Moments About a Point, Vector Cross Products, Varignon's Theorem, and Axis Projections

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Vector Moment About a Point and Transmissibility

A force whose line of action misses a reference pivot generates a rotational tendency—a **moment** (or torque)—about that point. For a force $\mathbf{F}$ acting through point $P$ located by position vector $\mathbf{r} = \mathbf{r}_{OP}$ from reference point $O$, the moment vector about $O$ is defined by the vector cross product:

$$\mathbf{M}_O = \mathbf{r} \times \mathbf{F} = \begin{vmatrix} \hat{\mathbf{i}} & \hat{\mathbf{j}} & \hat{\mathbf{k}} \\ r_x & r_y & r_z \\ F_x & F_y & F_z \end{vmatrix} = (r_y F_z - r_z F_y)\,\hat{\mathbf{i}} + (r_z F_x - r_x F_z)\,\hat{\mathbf{j}} + (r_x F_y - r_y F_x)\,\hat{\mathbf{k}}.$$

Its Euclidean magnitude equals $|\mathbf{M}_O| = |\mathbf{r}|\,|\mathbf{F}|\sin\theta = F\,d_{\perp}$, where $d_{\perp} = |\mathbf{r}|\sin\theta$ is the perpendicular lever arm from $O$ to the line of action of $\mathbf{F}$, and its direction obeys the right-hand rule perpendicular to the plane spanned by $\mathbf{r}$ and $\mathbf{F}$. Two algebraic properties govern every 3D moment calculation:
1. **Anti-commutativity:** $\mathbf{r} \times \mathbf{F} = -(\mathbf{F} \times \mathbf{r})$, so reversing operand order flips the rotation sense.
2. **Principle of transmissibility:** Sliding $\mathbf{F}$ anywhere along its line of action leaves the external rigid-body moment $\mathbf{M}_O$ strictly unchanged.

## 2. Varignon's Theorem in Planar and Spatial Systems

Varignon's theorem states that the moment of a force resultant about any reference point $O$ equals the vector sum of the moments of its concurrent component forces about that same point:

$$\mathbf{r} \times (\mathbf{F}_1 + \mathbf{F}_2 + \cdots + \mathbf{F}_n) = \sum_{k=1}^{n} (\mathbf{r} \times \mathbf{F}_k).$$

In 2D planar structures lying in the $xy$-plane, resolving $\mathbf{F}$ at coordinates $(x, y)$ relative to $O$ into Cartesian components $(F_x, F_y)$ converts awkward oblique lever-arm geometry into a direct signed scalar sum: $M_{Oz} = x F_y - y F_x$ (counterclockwise positive).

## 3. First-Principles Derivation: Virtual-Work Origin, Varignon Distributivity, and Skew-Axis Invariance

### 3.1 Cross-Product Moment from Infinitesimal Virtual Rotation and Proof of Transmissibility

Why does rotational tendency take the exact cross-product form $\mathbf{r} \times \mathbf{F}$ rather than another bilinear combination? Consider a rigid body pinned at reference point $O$ undergoing an infinitesimal rigid rotation represented by vector $\delta\boldsymbol{\theta} = \delta\theta\,\hat{\mathbf{n}}$ about axis $\hat{\mathbf{n}}$ through $O$. By rigid-body kinematics, the point of force application $P$ at position $\mathbf{r}$ experiences an infinitesimal displacement $\delta\mathbf{r} = \delta\boldsymbol{\theta} \times \mathbf{r}$. The virtual work performed by external force $\mathbf{F}$ during this rotation is

$$\delta W = \mathbf{F} \cdot \delta\mathbf{r} = \mathbf{F} \cdot (\delta\boldsymbol{\theta} \times \mathbf{r}).$$

Applying the cyclic permutation identity of the scalar triple product, $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = \mathbf{b}\cdot(\mathbf{c}\times\mathbf{a})$, isolates the virtual rotation vector $\delta\boldsymbol{\theta}$:

$$\delta W = \delta\boldsymbol{\theta} \cdot (\mathbf{r} \times \mathbf{F}) = \delta\boldsymbol{\theta} \cdot \mathbf{M}_O.$$

Thus $\mathbf{M}_O \equiv \mathbf{r} \times \mathbf{F}$ emerges directly as the generalized force conjugate to infinitesimal 3D rotation about $O$. In index notation using the totally antisymmetric Levi-Civita symbol $\varepsilon_{ijk}$, $M_{Oi} = \varepsilon_{ijk} r_j F_k$.

Now suppose $\mathbf{F}$ slides along its line of action from $P$ to any other point $P'$ described by $\mathbf{r}' = \mathbf{r} + \lambda \mathbf{F}$ for arbitrary scalar $\lambda \in \mathbb{R}$. Computing the new moment about $O$ yields

$$\mathbf{M}_O' = \mathbf{r}' \times \mathbf{F} = (\mathbf{r} + \lambda \mathbf{F}) \times \mathbf{F} = \mathbf{r} \times \mathbf{F} + \lambda (\mathbf{F} \times \mathbf{F}) = \mathbf{r} \times \mathbf{F} = \mathbf{M}_O,$$

because $\mathbf{F} \times \mathbf{F} = \mathbf{0}$ identically. This proves the **principle of transmissibility** for external rigid-body moments: any convenient point along the line of action (such as an $x$- or $y$-axis intercept where one coordinate vanishes) yields the exact same moment vector $\mathbf{M}_O$.

### 3.2 Proof of Varignon's Theorem via Cross-Product Distributivity

Let $n$ concurrent forces $\mathbf{F}_1, \dots, \mathbf{F}_n$ act at a common point $P$ (position $\mathbf{r}$ from $O$) with resultant $\mathbf{R} = \sum_{k=1}^n \mathbf{F}_k$. Expressing the $i$-th component of $\mathbf{r} \times \mathbf{R}$ in Levi-Civita notation and applying linearity of finite summation gives

$$(\mathbf{r} \times \mathbf{R})_i = \varepsilon_{ijk} r_j R_k = \varepsilon_{ijk} r_j \left(\sum_{m=1}^{n} F_{mk}\right) = \sum_{m=1}^{n} \varepsilon_{ijk} r_j F_{mk} = \left(\sum_{m=1}^{n} \mathbf{r} \times \mathbf{F}_m\right)_i.$$

Because this holds for every Cartesian component $i \in \{1, 2, 3\}$, $\mathbf{r} \times \mathbf{R} = \sum_{m=1}^n (\mathbf{r} \times \mathbf{F}_m)$ holds in full 3D space. Selecting the component decomposition $\mathbf{F} = F_x\,\hat{\mathbf{i}} + F_y\,\hat{\mathbf{j}} + F_z\,\hat{\mathbf{k}}$ immediately recovers the planar Varignon formula $M_{Oz} = x F_y - y F_x$, and equating $|\mathbf{r} \times \mathbf{F}| = |\mathbf{F}|\,d_{\perp}$ proves the exact perpendicular distance from $O$ to the force line:

$$d_{\perp} = \frac{|\mathbf{r} \times \mathbf{F}|}{|\mathbf{F}|}.$$

### 3.3 Scalar Triple Product Moment About an Arbitrary Unit Axis and Double Invariance Proof

When a gate, lever arm, or boom is constrained to pivot about an arbitrary directed line axis $a$ defined by unit vector $\hat{\mathbf{u}}_a$ passing through point $A$, only the component of moment aligned with $\hat{\mathbf{u}}_a$ drives rotation about that hinge. Evaluating the virtual work for a rotation $\delta\boldsymbol{\theta} = \delta\theta_a\,\hat{\mathbf{u}}_a$ gives $\delta W = \delta\theta_a\,M_a$, where the **scalar moment about axis $a$** is the scalar triple product:

$$M_a = \hat{\mathbf{u}}_a \cdot (\mathbf{r}_{AP} \times \mathbf{F}) = \begin{vmatrix} u_{ax} & u_{ay} & u_{az} \\ r_{APx} & r_{APy} & r_{APz} \\ F_x & F_y & F_z \end{vmatrix}, \qquad \mathbf{M}_a = M_a\,\hat{\mathbf{u}}_a.$$

Remarkably, $M_a$ is simultaneously invariant to the choice of **reference point $A$ along axis $a$** AND the choice of **application point $P$ along the line of action of $\mathbf{F}$**. To prove double invariance, replace $A$ by any other axis point $A'$ ($\mathbf{r}_{A'A} = \mu\,\hat{\mathbf{u}}_a$) and $P$ by any other force-line point $P'$ ($\mathbf{r}_{PP'} = \lambda\,\mathbf{F}$), so $\mathbf{r}_{A'P'} = \mathbf{r}_{AP} + \mu\,\hat{\mathbf{u}}_a + \lambda\,\mathbf{F}$. Expanding the scalar triple product gives

$$\hat{\mathbf{u}}_a \cdot (\mathbf{r}_{A'P'} \times \mathbf{F}) = \hat{\mathbf{u}}_a \cdot (\mathbf{r}_{AP} \times \mathbf{F}) + \mu\,\hat{\mathbf{u}}_a \cdot (\hat{\mathbf{u}}_a \times \mathbf{F}) + \lambda\,\hat{\mathbf{u}}_a \cdot (\mathbf{F} \times \mathbf{F}).$$

The second term vanishes because $\hat{\mathbf{u}}_a \times \mathbf{F}$ is orthogonal to $\hat{\mathbf{u}}_a$, and the third term vanishes because $\mathbf{F} \times \mathbf{F} = \mathbf{0}$. Hence $M_a$ depends solely on the two infinite geometric lines!

Furthermore, decomposing $\mathbf{r}_{AP} = \mathbf{r}_{\text{skew}} + s_1\,\hat{\mathbf{u}}_a + s_2\,\hat{\mathbf{u}}_F$, where $\mathbf{r}_{\text{skew}}$ is the unique shortest mutual perpendicular connecting skew axis $a$ and the force line (of length $d_{\text{skew}}$, parallel to $\hat{\mathbf{u}}_a \times \mathbf{F}$), gives

$$|M_a| = |\mathbf{r}_{\text{skew}} \cdot (\mathbf{F} \times \hat{\mathbf{u}}_a)| = d_{\text{skew}}\,|\hat{\mathbf{u}}_a \times \mathbf{F}| = d_{\text{skew}}\,|\mathbf{F}|\sin\psi,$$

where $\psi$ is the angle between $\mathbf{F}$ and $\hat{\mathbf{u}}_a$. Rearranging yields the exact skew-line lever distance $d_{\text{skew}} = |M_a| / |\hat{\mathbf{u}}_a \times \mathbf{F}|$ (whenever $\hat{\mathbf{u}}_a \times \mathbf{F} \neq \mathbf{0}$). Consequently, $M_a = 0$ if and only if (i) $\mathbf{F}$ is parallel to axis $a$ ($\sin\psi = 0$), or (ii) the line of action of $\mathbf{F}$ intersects axis $a$ ($d_{\text{skew}} = 0$)—meaning the two lines are coplanar.

## 4. Quantitative Scaling and Regime Comparison

| Force-Axis Geometry | Angle $\psi$ to Axis | Skew Separation $d_{\text{skew}}$ | Axis Moment $|M_a|$ | Normalized Torque Efficiency $|M_a| / (|\mathbf{r}||\mathbf{F}|)$ |
| --- | --- | --- | --- | --- |
| Ideal wrench (orthogonal & perpendicular) | $90^\circ$ | $d_{\text{skew}} = |\mathbf{r}|$ | $|\mathbf{r}|\,|\mathbf{F}|$ | $1.000$ (maximum torque per unit force) |
| Oblique planar lever ($\theta = 30^\circ$) | $90^\circ$ (in normal plane) | $|\mathbf{r}|\sin 30^\circ$ | $0.500\,|\mathbf{r}|\,|\mathbf{F}|$ | $0.500$ (half of force wasted radially) |
| General 3D skew force ($\psi = 45^\circ$, $d = 0.6|\mathbf{r}|$) | $45^\circ$ | $0.60\,|\mathbf{r}|$ | $0.424\,|\mathbf{r}|\,|\mathbf{F}|$ | $0.424$ (generates hinge bending + torque) |
| Intersecting force (coplanar with axis) | Any $\psi \neq 0^\circ$ | $0$ | $0$ | $0.000$ (pure hinge reaction; zero twist) |
| Parallel force (offset by $d_{\text{skew}} > 0$) | $0^\circ$ or $180^\circ$ | $d_{\text{skew}} > 0$ | $0$ | $0.000$ (pure axial thrust + bending on axis) |

## 5. Worked Example: 3D Cross Product and Shaft Torque Projection

Suppose force $\mathbf{F} = (120\,\hat{\mathbf{i}} - 160\,\hat{\mathbf{j}} + 240\,\hat{\mathbf{k}})\text{ N}$ acts on a bracket at position $\mathbf{r} = (1.50\,\hat{\mathbf{i}} + 2.00\,\hat{\mathbf{j}} + 0.00\,\hat{\mathbf{k}})\text{ m}$ relative to origin $O$, and a hinge shaft runs through $O$ along unit vector $\hat{\mathbf{u}}_a = (2/3)\,\hat{\mathbf{i}} + (2/3)\,\hat{\mathbf{j}} - (1/3)\,\hat{\mathbf{k}}$:

1. **Moment about origin $O$:**
   $$M_{Ox} = (2.00)(240) - (0)(-160) = +480\text{ N}\cdot\text{m},$$
   $$M_{Oy} = (0)(120) - (1.50)(240) = -360\text{ N}\cdot\text{m},$$
   $$M_{Oz} = (1.50)(-160) - (2.00)(120) = -480\text{ N}\cdot\text{m}.$$
   Its Euclidean magnitude is $|\mathbf{M}_O| = \sqrt{480^2 + (-360)^2 + (-480)^2} = 768.4\text{ N}\cdot\text{m}$, giving perpendicular distance from origin $O$ to the force line $d_{\perp} = 768.4 / \sqrt{120^2 + 160^2 + 240^2} = 768.4 / 312.4 = 2.460\text{ m}$.
2. **Scalar torque about shaft axis $a$:**
   $$M_a = \hat{\mathbf{u}}_a \cdot \mathbf{M}_O = \frac{2(480) + 2(-360) - 1(-480)}{3} = \frac{960 - 720 + 480}{3} = +240.0\text{ N}\cdot\text{m}.$$
   The remaining orthogonal moment $|\mathbf{M}_{\perp a}| = \sqrt{768.4^2 - 240.0^2} = 729.9\text{ N}\cdot\text{m}$ bends the hinge bearings rather than rotating the shaft.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Internal failure of transmissibility:** Sliding $\mathbf{F}$ along its line of action preserves *external* support reactions on a rigid body, yet dramatically changes *internal* shear, bending, and local bearing crushing inside a deformable part (pulling the front bumper of a beam puts it in tension; pushing the rear bumper with the same line of action puts it in compression).
- **Non-ideal hinge friction and binding:** Real shafts experience bearing friction torques proportional to the transverse moment $|\mathbf{M}_{\perp a}|$, so large off-axis bending moments can bind a hinge even when $M_a > 0$.
- **Finite bolt-group footprint:** Replacing a multi-bolt flange or weldment with a single point $O$ ignores internal fastener load distribution and prying action.
- **Coordinate sign and ordering errors:** Reversing $\mathbf{r} \times \mathbf{F}$ into $\mathbf{F} \times \mathbf{r}$, or drawing $\mathbf{r}$ from force point $P$ *to* pivot $O$ instead of from $O$ *to* $P$, negates the entire moment vector.

### 6.2 Scope Boundaries

Moment transmissibility and cross-product torque decompositions apply strictly to external rigid-body statics. Local contact stress, shaft torsional shear stress, and bolt-group sizing belong to `mechanics-of-materials` and `mechanical-design`; all examples above are synthetic educational models without PE design or construction-approval authority.
