# 2D & 3D Force Vectors, Unit Direction Cosines, and Resultant Systems

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Cartesian Force Components and Direction Cosines

A force acting at a point in three-dimensional space is completely characterized by its magnitude, direction, and sense. Expressing a force $\mathbf{F}$ in an orthogonal Cartesian frame $(\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}})$ separates magnitude from geometry:

$$\mathbf{F} = F_x\,\hat{\mathbf{i}} + F_y\,\hat{\mathbf{j}} + F_z\,\hat{\mathbf{k}}, \qquad |\mathbf{F}| = \sqrt{F_x^2 + F_y^2 + F_z^2}.$$

Dividing each scalar component by the Euclidean magnitude $|\mathbf{F}|$ yields the dimensionless unit vector $\hat{\mathbf{u}}_F = \mathbf{F} / |\mathbf{F}|$ whose components are the coordinate direction cosines:

$$\cos\alpha = \frac{F_x}{|\mathbf{F}|}, \qquad \cos\beta = \frac{F_y}{|\mathbf{F}|}, \qquad \cos\gamma = \frac{F_z}{|\mathbf{F}|},$$

where $\alpha, \beta, \gamma \in [0^\circ, 180^\circ]$ are the angles measured from the positive $x, y, z$ axes to the vector $\mathbf{F}$. Because $\hat{\mathbf{u}}_F$ has unit length, the direction cosines satisfy a strict geometric constraint:

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1.$$

This identity prevents physically impossible angle specifications: two acute angles such as $\alpha = 40^\circ$ and $\beta = 40^\circ$ give $\cos^2(40^\circ) + \cos^2(40^\circ) = 1.174 > 1$, leaving no real solution for $\gamma$.

## 2. Forces Directed Along a Line and Vector Addition

In spatial trusses, guyed masts, and rigging brackets, a cable or strut runs between two known coordinate endpoints $A(x_A, y_A, z_A)$ and $B(x_B, y_B, z_B)$. Forming the position displacement vector $\mathbf{r}_{AB} = \mathbf{r}_B - \mathbf{r}_A$ and normalizing by its length $r_{AB} = |\mathbf{r}_{AB}|$ gives the unit direction vector $\hat{\mathbf{u}}_{AB} = \mathbf{r}_{AB} / r_{AB}$. Any tensile force $T$ pulling from $A$ toward $B$ is written directly as $\mathbf{F} = T\,\hat{\mathbf{u}}_{AB}$.

When $n$ concurrent forces act at a single bracket or pin, the resultant force vector equals the component-wise sum $\mathbf{R} = \sum_{i=1}^n \mathbf{F}_i$, with $R_x = \sum F_{ix}$, $R_y = \sum F_{iy}$, and $R_z = \sum F_{iz}$.

## 3. Dot-Product Projections onto Structural Axes

To evaluate the force component transmitted along an arbitrary axis defined by unit vector $\hat{\mathbf{u}}_a$, apply the Euclidean inner (dot) product:

$$F_{\parallel} = \mathbf{F} \cdot \hat{\mathbf{u}}_a = F_x u_{ax} + F_y u_{ay} + F_z u_{az} = |\mathbf{F}|\cos\theta.$$

The vector projection parallel to the axis is $\mathbf{F}_{\parallel} = F_{\parallel}\,\hat{\mathbf{u}}_a$, while the orthogonal transverse component is $\mathbf{F}_{\perp} = \mathbf{F} - \mathbf{F}_{\parallel}$, whose magnitude satisfies $|\mathbf{F}_{\perp}| = \sqrt{|\mathbf{F}|^2 - F_{\parallel}^2}$. When $\mathbf{F} \cdot \hat{\mathbf{u}}_a = 0$ for nonzero vectors, the force is strictly perpendicular to axis $a$.

## 4. Worked Example: Synthetic Guy-Cable Resultant and Axis Projection

Consider a synthetic bracket anchored at the origin where a guy cable runs along $\mathbf{r} = (6.00\,\hat{\mathbf{i}} - 2.00\,\hat{\mathbf{j}} + 3.00\,\hat{\mathbf{k}})\text{ m}$ carrying tension $T_1 = 700\text{ N}$, alongside a second force $\mathbf{F}_2 = (-200\,\hat{\mathbf{i}} + 200\,\hat{\mathbf{j}})\text{ N}$:

1. **Cable length and direction cosines:** $r = \sqrt{6^2 + (-2)^2 + 3^2} = \sqrt{49} = 7.00\text{ m}$, giving $\hat{\mathbf{u}}_1 = (6/7, -2/7, 3/7) \approx (0.857, -0.286, 0.429)$. Check: $(6/7)^2 + (-2/7)^2 + (3/7)^2 = (36 + 4 + 9)/49 = 1$.
2. **Cartesian cable force and resultant:** $\mathbf{F}_1 = 700\,\hat{\mathbf{u}}_1 = (600\,\hat{\mathbf{i}} - 200\,\hat{\mathbf{j}} + 300\,\hat{\mathbf{k}})\text{ N}$. Adding $\mathbf{F}_2$ yields $\mathbf{R} = (400\,\hat{\mathbf{i}} + 0\,\hat{\mathbf{j}} + 300\,\hat{\mathbf{k}})\text{ N}$ with resultant magnitude $|\mathbf{R}| = \sqrt{400^2 + 300^2} = 500.0\text{ N}$.
3. **Scalar projection onto strut axis $\hat{\mathbf{u}}_c = (3/5, 0, 4/5)$:** $R_c = \mathbf{R} \cdot \hat{\mathbf{u}}_c = 400(0.60) + 0 + 300(0.80) = 480.0\text{ N}$, leaving orthogonal transverse component $|\mathbf{R}_{\perp}| = \sqrt{500^2 - 480^2} = 140.0\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Vector addition at a point assumes rigid geometry with negligible member elongation before load application. All coordinates and tensions are synthetic educational examples and do not constitute Professional Engineer (PE) structural design, municipal building-code approval, or field rigging qualification.
