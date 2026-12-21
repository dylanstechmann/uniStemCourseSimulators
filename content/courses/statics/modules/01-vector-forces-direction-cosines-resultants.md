# 2D & 3D Force Vectors, Unit Direction Cosines, and Resultant Systems

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Cartesian Force Components and Direction Cosines

A force acting at a point in three-dimensional Euclidean space $\mathbb{R}^3$ is completely characterized by its magnitude, line of action, and sense. Expressing a force $\mathbf{F}$ in a right-handed orthonormal Cartesian basis $(\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}})$ separates scalar magnitude from spatial geometry:

$$\mathbf{F} = F_x\,\hat{\mathbf{i}} + F_y\,\hat{\mathbf{j}} + F_z\,\hat{\mathbf{k}}, \qquad |\mathbf{F}| = \sqrt{F_x^2 + F_y^2 + F_z^2}.$$

Dividing each scalar component by the Euclidean norm $|\mathbf{F}| > 0$ yields the dimensionless unit direction vector $\hat{\mathbf{u}}_F = \mathbf{F} / |\mathbf{F}|$ whose entries are the coordinate direction cosines:

$$\cos\alpha = \frac{F_x}{|\mathbf{F}|}, \qquad \cos\beta = \frac{F_y}{|\mathbf{F}|}, \qquad \cos\gamma = \frac{F_z}{|\mathbf{F}|},$$

where $\alpha, \beta, \gamma \in [0^\circ, 180^\circ]$ denote the angles measured from the positive $x, y, z$ coordinate axes to $\mathbf{F}$. Because $\hat{\mathbf{u}}_F$ lies on the unit sphere $S^2$, its three direction cosines cannot be chosen independently; they obey the normalization identity

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1.$$

This geometric constraint immediately detects infeasible angle specifications: two acute angles such as $\alpha = 40^\circ$ and $\beta = 40^\circ$ give $\cos^2(40^\circ) + \cos^2(40^\circ) = 1.174 > 1$, leaving $\cos^2\gamma < 0$ with no real vector in $\mathbb{R}^3$.

## 2. Forces Directed Along a Line and Concurrent Vector Addition

In spatial trusses, guyed masts, and rigging brackets, a cable or axial strut runs between two known coordinate endpoints $A(x_A, y_A, z_A)$ and $B(x_B, y_B, z_B)$. Forming the position displacement vector $\mathbf{r}_{AB} = \mathbf{r}_B - \mathbf{r}_A = (x_B - x_A)\hat{\mathbf{i}} + (y_B - y_A)\hat{\mathbf{j}} + (z_B - z_A)\hat{\mathbf{k}}$ and dividing by its Euclidean length $r_{AB} = |\mathbf{r}_{AB}|$ constructs the unit vector $\hat{\mathbf{u}}_{AB} = \mathbf{r}_{AB} / r_{AB}$. Any tensile force $T$ pulling from $A$ toward $B$ is written directly as $\mathbf{F} = T\,\hat{\mathbf{u}}_{AB}$, while a compressive strut pushing from $B$ toward $A$ carries the opposite sign.

When $n$ concurrent forces act through a single bracket or pin, Newton's parallelogram law of force superposition generalizes linearly to component-wise vector addition:

$$\mathbf{R} = \sum_{k=1}^{n} \mathbf{F}_k = \left(\sum_{k=1}^{n} F_{kx}\right)\hat{\mathbf{i}} + \left(\sum_{k=1}^{n} F_{ky}\right)\hat{\mathbf{j}} + \left(\sum_{k=1}^{n} F_{kz}\right)\hat{\mathbf{k}}.$$

## 3. First-Principles Derivation: Euclidean Vector Space, Orthogonal Projection, and Resultant Sensitivity

### 3.1 Inner-Product Metric, Direction Cosines, and Spherical Coordinates

Equip $\mathbb{R}^3$ with the standard Euclidean inner product $\mathbf{a}\cdot\mathbf{b} = a_x b_x + a_y b_y + a_z b_z$ on an orthonormal basis satisfying $\hat{\mathbf{e}}_p \cdot \hat{\mathbf{e}}_q = \delta_{pq}$ (the Kronecker delta, equal to $1$ for $p = q$ and $0$ for $p \neq q$). Expanding the squared norm of $\mathbf{F} = \sum_{p=1}^3 F_p\,\hat{\mathbf{e}}_p$ gives

$$|\mathbf{F}|^2 = \mathbf{F}\cdot\mathbf{F} = \sum_{p=1}^3 \sum_{q=1}^3 F_p F_q\,(\hat{\mathbf{e}}_p\cdot\hat{\mathbf{e}}_q) = F_x^2 + F_y^2 + F_z^2.$$

By the geometric definition of the inner product, $\mathbf{F}\cdot\hat{\mathbf{i}} = |\mathbf{F}|\,|\hat{\mathbf{i}}|\cos\alpha = |\mathbf{F}|\cos\alpha$, while direct expansion yields $\mathbf{F}\cdot\hat{\mathbf{i}} = F_x$. Repeating along $\hat{\mathbf{j}}$ and $\hat{\mathbf{k}}$ proves $F_x = |\mathbf{F}|\cos\alpha$, $F_y = |\mathbf{F}|\cos\beta$, and $F_z = |\mathbf{F}|\cos\gamma$. Dividing $|\mathbf{F}|^2 = F_x^2 + F_y^2 + F_z^2$ by $|\mathbf{F}|^2 > 0$ yields the unit-sphere identity:

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = \frac{F_x^2 + F_y^2 + F_z^2}{|\mathbf{F}|^2} = 1.$$

Thus any two direction angles $(\alpha, \beta)$ determine the third only up to sign whenever $\cos^2\alpha + \cos^2\beta \le 1$, via $\cos\gamma = \pm\sqrt{1 - \cos^2\alpha - \cos^2\beta}$; the quadrant or octant sign ($F_z > 0$ for acute $\gamma < 90^\circ$, $F_z < 0$ for obtuse $\gamma > 90^\circ$) must be supplied explicitly. Alternatively, two unconstrained spherical angles—the elevation angle $\phi \in [-90^\circ, 90^\circ]$ measured from the $xy$-plane and the azimuth angle $\theta \in [0^\circ, 360^\circ)$ measured from $+x$ toward $+y$—parametrize the unit sphere without over-constraint:

$$\hat{\mathbf{u}}_F = \cos\phi\cos\theta\,\hat{\mathbf{i}} + \cos\phi\sin\theta\,\hat{\mathbf{j}} + \sin\phi\,\hat{\mathbf{k}},$$

which automatically satisfies $\cos^2\phi(\cos^2\theta + \sin^2\theta) + \sin^2\phi = 1$.

### 3.2 Variational Proof of Orthogonal Projection onto an Arbitrary Axis

To find the best approximation to a force $\mathbf{F}$ along an arbitrary structural axis defined by unit vector $\hat{\mathbf{u}}_a$ ($|\hat{\mathbf{u}}_a| = 1$), minimize the squared residual norm $J(c) = |\mathbf{F} - c\,\hat{\mathbf{u}}_a|^2$ over all scalars $c \in \mathbb{R}$. Expanding via bilinearity of the inner product gives

$$J(c) = (\mathbf{F} - c\,\hat{\mathbf{u}}_a)\cdot(\mathbf{F} - c\,\hat{\mathbf{u}}_a) = |\mathbf{F}|^2 - 2c\,(\mathbf{F}\cdot\hat{\mathbf{u}}_a) + c^2.$$

Differentiating with respect to $c$ and checking the second derivative yields

$$\frac{dJ}{dc} = -2(\mathbf{F}\cdot\hat{\mathbf{u}}_a) + 2c = 0 \implies c^* = \mathbf{F}\cdot\hat{\mathbf{u}}_a, \qquad \frac{d^2 J}{dc^2} = 2 > 0.$$

Hence $c^* = F_{\parallel} = \mathbf{F}\cdot\hat{\mathbf{u}}_a$ is the unique global minimizer. Defining the parallel component $\mathbf{F}_{\parallel} = (\mathbf{F}\cdot\hat{\mathbf{u}}_a)\hat{\mathbf{u}}_a$ and the transverse residual $\mathbf{F}_{\perp} = \mathbf{F} - \mathbf{F}_{\parallel}$, their inner product vanishes identically:

$$\mathbf{F}_{\perp}\cdot\hat{\mathbf{u}}_a = \mathbf{F}\cdot\hat{\mathbf{u}}_a - (\mathbf{F}\cdot\hat{\mathbf{u}}_a)(\hat{\mathbf{u}}_a\cdot\hat{\mathbf{u}}_a) = 0.$$

Because $\mathbf{F}_{\parallel} \perp \mathbf{F}_{\perp}$, the Pythagorean theorem splits force magnitude quadratically:

$$|\mathbf{F}|^2 = |\mathbf{F}_{\parallel} + \mathbf{F}_{\perp}|^2 = F_{\parallel}^2 + |\mathbf{F}_{\perp}|^2 \implies |\mathbf{F}_{\perp}| = \sqrt{|\mathbf{F}|^2 - (\mathbf{F}\cdot\hat{\mathbf{u}}_a)^2}.$$

Equivalently, using the vector triple product identity $\hat{\mathbf{u}}_a \times (\mathbf{F} \times \hat{\mathbf{u}}_a) = \mathbf{F}(\hat{\mathbf{u}}_a\cdot\hat{\mathbf{u}}_a) - \hat{\mathbf{u}}_a(\hat{\mathbf{u}}_a\cdot\mathbf{F}) = \mathbf{F}_{\perp}$, we obtain $|\mathbf{F}_{\perp}| = |\mathbf{F} \times \hat{\mathbf{u}}_a| = |\mathbf{F}|\sin\theta$. Notice that $\mathbf{F}\cdot\hat{\mathbf{u}}_a = 0$ for nonzero $\mathbf{F}$ holds if and only if $\mathbf{F}$ lies entirely in the plane normal to $\hat{\mathbf{u}}_a$.

### 3.3 Resultant Magnitude and Azimuth Sensitivity to Vector Perturbations

In structural assemblies where several large cables or actuators pull in nearly opposing directions, small measurement or load perturbations $\delta\mathbf{R}$ can shift the resultant magnitude and direction dramatically. Differentiating the squared resultant norm $|\mathbf{R}|^2 = \mathbf{R}\cdot\mathbf{R}$ produces

$$2|\mathbf{R}|\,\delta|\mathbf{R}| = 2\,\mathbf{R}\cdot\delta\mathbf{R} \implies \delta|\mathbf{R}| = \hat{\mathbf{u}}_R \cdot \delta\mathbf{R},$$

showing that to first order, only the perturbation component *parallel* to the baseline resultant $\hat{\mathbf{u}}_R = \mathbf{R}/|\mathbf{R}|$ alters its magnitude. To quantify directional rotation, differentiate $\hat{\mathbf{u}}_R = \mathbf{R}/|\mathbf{R}|$:

$$\delta\hat{\mathbf{u}}_R = \frac{\delta\mathbf{R}}{|\mathbf{R}|} - \frac{\mathbf{R}\,(\hat{\mathbf{u}}_R\cdot\delta\mathbf{R})}{|\mathbf{R}|^2} = \frac{\delta\mathbf{R} - (\hat{\mathbf{u}}_R\cdot\delta\mathbf{R})\hat{\mathbf{u}}_R}{|\mathbf{R}|} = \frac{\delta\mathbf{R}_{\perp}}{|\mathbf{R}|}.$$

For small perturbations, the angular swing $\delta\psi$ (in radians) of the resultant direction equals $|\delta\hat{\mathbf{u}}_R| = |\delta\mathbf{R}_{\perp}|/|\mathbf{R}| = |\mathbf{R}\times\delta\mathbf{R}|/|\mathbf{R}|^2$. In 2D polar form $\tan\theta_R = R_y / R_x$, differentiating directly yields the azimuth sensitivity

$$\delta\theta_R = \frac{R_x\,\delta R_y - R_y\,\delta R_x}{R_x^2 + R_y^2} = \frac{\delta R_{\perp}}{|\mathbf{R}|}.$$

Crucially, the relative directional sensitivity scales inversely with $|\mathbf{R}|$: when two opposing cable tensions $|\mathbf{F}_1| \approx |\mathbf{F}_2| \gg |\mathbf{R}|$ nearly cancel (subtractive cancellation), a $1\%$ tension error in one cable can rotate the net bracket load vector by tens of degrees, reversing which bolt or gusset face carries shear.

## 4. Quantitative Scaling and Regime Comparison

| Force-Vector Regime | Governing Relation | Parallel Fraction $F_{\parallel}/|\mathbf{F}|$ | Transverse Fraction $|\mathbf{F}_{\perp}|/|\mathbf{F}|$ | Sensitivity / Conditioning Behavior |
| --- | --- | --- | --- | --- |
| Axis-aligned ($\theta = 0^\circ$) | $\mathbf{F} \parallel \hat{\mathbf{u}}_a$ | $1.000$ | $0.000$ | First-order magnitude shift equals $\delta F_{\parallel}$; $|\mathbf{F}_{\perp}|$ grows linearly with tilt $\delta\theta$ |
| Moderate skew ($\theta = 30^\circ$) | $F_{\parallel} = |\mathbf{F}|\cos 30^\circ$ | $0.866$ | $0.500$ | Both axial and transverse projections are $O(|\mathbf{F}|)$; well-conditioned decomposition |
| Equal split ($\theta = 45^\circ$) | $F_{\parallel} = |\mathbf{F}_{\perp}|$ | $0.707$ | $0.707$ | Equal sensitivity to axial and transverse load changes |
| Orthogonal ($\theta = 90^\circ$) | $\mathbf{F}\cdot\hat{\mathbf{u}}_a = 0$ | $0.000$ | $1.000$ | Pure transverse loading; small misalignment $\delta\theta$ creates first-order axial force $|\mathbf{F}|\delta\theta$ |
| Near-canceling pair ($|\mathbf{R}| = 0.05|\mathbf{F}_1|$) | $\delta\psi = |\delta\mathbf{R}_{\perp}|/|\mathbf{R}|$ | Depends on $\delta\mathbf{R}$ | Amplified by $20\times$ in angle | Ill-conditioned resultant azimuth: $1\%$ change in $\mathbf{F}_1$ swings $\hat{\mathbf{u}}_R$ by up to $0.20\text{ rad}$ ($11.5^\circ$) |

## 5. Worked Example: Synthetic Guy-Cable Resultant and Axis Projection

Consider a synthetic bracket anchored at the origin where a guy cable runs along $\mathbf{r} = (6.00\,\hat{\mathbf{i}} - 2.00\,\hat{\mathbf{j}} + 3.00\,\hat{\mathbf{k}})\text{ m}$ carrying tension $T_1 = 700\text{ N}$, alongside a second force $\mathbf{F}_2 = (-200\,\hat{\mathbf{i}} + 200\,\hat{\mathbf{j}})\text{ N}$:

1. **Cable length and direction cosines:** $r = \sqrt{6^2 + (-2)^2 + 3^2} = \sqrt{49} = 7.00\text{ m}$, giving $\hat{\mathbf{u}}_1 = (6/7, -2/7, 3/7) \approx (0.857, -0.286, 0.429)$. Check normalization: $(6/7)^2 + (-2/7)^2 + (3/7)^2 = (36 + 4 + 9)/49 = 1$.
2. **Cartesian cable force and resultant:** $\mathbf{F}_1 = 700\,\hat{\mathbf{u}}_1 = (600\,\hat{\mathbf{i}} - 200\,\hat{\mathbf{j}} + 300\,\hat{\mathbf{k}})\text{ N}$. Adding $\mathbf{F}_2$ yields $\mathbf{R} = (400\,\hat{\mathbf{i}} + 0\,\hat{\mathbf{j}} + 300\,\hat{\mathbf{k}})\text{ N}$ with resultant magnitude $|\mathbf{R}| = \sqrt{400^2 + 300^2} = 500.0\text{ N}$.
3. **Scalar and transverse projection onto strut axis $\hat{\mathbf{u}}_c = (3/5, 0, 4/5)$:** $R_c = \mathbf{R} \cdot \hat{\mathbf{u}}_c = 400(0.60) + 0 + 300(0.80) = 480.0\text{ N}$, leaving orthogonal transverse magnitude $|\mathbf{R}_{\perp}| = \sqrt{500^2 - 480^2} = 140.0\text{ N}$.
4. **Sensitivity audit:** If an instrumentation perturbation $\delta\mathbf{R} = (0\,\hat{\mathbf{i}} + 25\,\hat{\mathbf{j}} + 0\,\hat{\mathbf{k}})\text{ N}$ acts strictly perpendicular to $\mathbf{R}$, the first-order magnitude change is $\delta|\mathbf{R}| = \hat{\mathbf{u}}_R\cdot\delta\mathbf{R} = 0$, while the resultant rotates by $\delta\psi \approx 25 / 500 = 0.050\text{ rad}$ ($2.86^\circ$).

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Finite geometric deformation:** Computing $\hat{\mathbf{u}}_{AB}$ from unloaded coordinates assumes rigid geometry; elastic cable stretch or mast sway under high tension alters the true direction cosines and requires updated-geometry equilibrium.
- **Anchor-pad non-concurrency:** Real multi-bolt gusset plates have finite bolt spacing, so cable lines of action rarely intersect at an exact mathematical point; residual eccentricities generate parasitic moments neglected in pure concurrent vector addition.
- **Coordinate datum and angular drift:** When direction cosines are inferred from field clinometers or surveyed anchor coordinates, small errors in nearly horizontal or nearly cancelling force pairs propagate nonlinearly into transverse projections.
- **Cable self-weight curvature:** Long guy wires sag under gravity into catenary curves, meaning the tangent direction vector at the upper collar is steeper than the straight-line chord vector $\hat{\mathbf{u}}_{AB}$.

### 6.2 Scope Boundaries

All coordinates, tensions, and projections above are synthetic rigid-body educational examples designed for formative statics practice. They do not constitute Professional Engineer (PE) structural design, municipal building-code compliance, construction approval, or commercial rigging qualification; elastic elongation and member stresses are deferred to `mechanics-of-materials`.
