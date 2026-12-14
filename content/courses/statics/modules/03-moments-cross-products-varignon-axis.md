# Moments About a Point, Vector Cross Products, Varignon's Theorem, and Axis Projections

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Vector Moment About a Point and Transmissibility

A force applied away from a pivot point creates a tendency to rotate the rigid body about that point. For a force $\mathbf{F}$ acting through point $P$ located by position vector $\mathbf{r}$ from reference point $O$, the moment vector about $O$ is defined by the vector cross product:

$$\mathbf{M}_O = \mathbf{r} \times \mathbf{F} = \begin{vmatrix} \hat{\mathbf{i}} & \hat{\mathbf{j}} & \hat{\mathbf{k}} \\ r_x & r_y & r_z \\ F_x & F_y & F_z \end{vmatrix} = (r_y F_z - r_z F_y)\,\hat{\mathbf{i}} + (r_z F_x - r_x F_z)\,\hat{\mathbf{j}} + (r_x F_y - r_y F_x)\,\hat{\mathbf{k}}.$$

Notice two essential algebraic properties. First, cross products are **anti-commutative**: $\mathbf{r} \times \mathbf{F} = -(\mathbf{F} \times \mathbf{r})$, so reversing operand order flips the right-hand-rule rotation sense. Second, by the **principle of transmissibility**, sliding $\mathbf{F}$ along its own line of action replaces $\mathbf{r}$ with $\mathbf{r} + \lambda\mathbf{F}$, and because $\mathbf{F} \times \mathbf{F} = \mathbf{0}$, the external moment $\mathbf{M}_O$ remains strictly invariant.

## 2. Varignon's Theorem in Planar Systems

Varignon's theorem states that the moment of a resultant force about any point equals the sum of the moments of its component forces about that same point:

$$\mathbf{r} \times (\mathbf{F}_1 + \mathbf{F}_2) = \mathbf{r} \times \mathbf{F}_1 + \mathbf{r} \times \mathbf{F}_2.$$

In 2D planar problems in the $xy$-plane, decomposing a force at $(x, y)$ into $(F_x, F_y)$ converts awkward perpendicular lever-arm trigonometry into simple orthogonal products: $M_{O,z} = x F_y - y F_x$ (counterclockwise positive).

## 3. Scalar Moment About an Arbitrary Axis

When a door, shaft, or boom is constrained to rotate about a specific line axis $a$ directed along unit vector $\hat{\mathbf{u}}_a$, only the component of $\mathbf{M}_O$ aligned with $\hat{\mathbf{u}}_a$ drives rotation about that hinge axis. Evaluating the scalar triple product extracts that projection:

$$M_a = \hat{\mathbf{u}}_a \cdot (\mathbf{r} \times \mathbf{F}) = \begin{vmatrix} u_{ax} & u_{ay} & u_{az} \\ r_x & r_y & r_z \\ F_x & F_y & F_z \end{vmatrix},$$

where $\mathbf{r}$ extends from *any* point on axis $a$ to *any* point on the line of action of $\mathbf{F}$. The scalar moment $M_a$ vanishes identically whenever $\mathbf{F}$ is parallel to axis $a$ or its line of action intersects axis $a$. The vector moment along the axis is $\mathbf{M}_a = M_a\,\hat{\mathbf{u}}_a$.

## 4. Worked Example: 3D Cross Product and Shaft Torque Projection

Suppose force $\mathbf{F} = (120\,\hat{\mathbf{i}} - 160\,\hat{\mathbf{j}} + 240\,\hat{\mathbf{k}})\text{ N}$ acts on a bracket at position $\mathbf{r} = (1.50\,\hat{\mathbf{i}} + 2.00\,\hat{\mathbf{j}} + 0.00\,\hat{\mathbf{k}})\text{ m}$ relative to origin $O$, and a hinge shaft runs through $O$ along unit vector $\hat{\mathbf{u}}_a = (2/3)\,\hat{\mathbf{i}} + (2/3)\,\hat{\mathbf{j}} - (1/3)\,\hat{\mathbf{k}}$:

1. **Moment about origin $O$:**
   $$M_{Ox} = (2.00)(240) - (0)(-160) = +480\text{ N}\cdot\text{m},$$
   $$M_{Oy} = (0)(120) - (1.50)(240) = -360\text{ N}\cdot\text{m},$$
   $$M_{Oz} = (1.50)(-160) - (2.00)(120) = -480\text{ N}\cdot\text{m}.$$
   Its Euclidean magnitude is $|\mathbf{M}_O| = \sqrt{480^2 + (-360)^2 + (-480)^2} = 768.4\text{ N}\cdot\text{m}$.
2. **Scalar torque about shaft axis $a$:**
   $$M_a = \hat{\mathbf{u}}_a \cdot \mathbf{M}_O = \frac{2(480) + 2(-360) - 1(-480)}{3} = \frac{960 - 720 + 480}{3} = +240.0\text{ N}\cdot\text{m}.$$

## 5. Model Assumptions and Scope Boundaries

Moment transmissibility holds strictly for external rigid-body equilibrium; internal local stresses depend on the actual point of force application and belong to `mechanics-of-materials`. All values above are synthetic educational models without PE design or construction-approval authority.
