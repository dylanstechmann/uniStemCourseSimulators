# Oblique Triangles (Laws of Sines and Cosines), 2D Vectors, Dot Products, and Orthogonal Projections

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Laws of Sines and Cosines and Heron's Area Formula

For an oblique triangle with sides $a, b, c$ opposite interior angles $A, B, C$:
- **Law of Sines:** $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$. In the side-side-angle (SSA) configuration where $A$ is acute and $a, b$ are given, the perpendicular altitude is $h = b\sin A$. Zero triangles exist if $a < b\sin A$; one right triangle exists if $a = b\sin A$; two distinct triangles exist if $b\sin A < a < b$ (**ambiguous case**); and one triangle exists if $a \ge b$.
- **Law of Cosines:** $c^2 = a^2 + b^2 - 2ab\cos C$, uniquely resolving SAS and SSS triangles without quadrant ambiguity because $\arccos$ maps $[-1, 1]$ bijectively onto $[0, \pi]$.
- **Heron's Area Formula:** With semiperimeter $s = \frac{a + b + c}{2}$, the triangle area is $K = \sqrt{s(s - a)(s - b)(s - c)}$.

## 2. Two-Dimensional Vectors in Component and Polar Form

A 2D vector $\mathbf{u} = \langle u_x, u_y \rangle$ encodes magnitude $\|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2}$ and direction angle $\theta$ satisfying $u_x = \|\mathbf{u}\|\cos\theta$ and $u_y = \|\mathbf{u}\|\sin\theta$. Scaling by a scalar $c$ gives $c\mathbf{u} = \langle c u_x, c u_y \rangle$ with magnitude $|c|\,\|\mathbf{u}\|$, and dividing any nonzero vector by its norm produces the unit direction vector $\hat{\mathbf{u}} = \frac{\mathbf{u}}{\|\mathbf{u}\|}$. Vector addition $\mathbf{u} + \mathbf{v} = \langle u_x + v_x, u_y + v_y \rangle$ decomposes resultant forces and velocities orthogonally along coordinate axes.

## 3. Dot Product, Angle Between Vectors, and Orthogonal Projections

The Euclidean **dot product** of $\mathbf{u} = \langle u_x, u_y \rangle$ and $\mathbf{v} = \langle v_x, v_y \rangle$ satisfies both algebraic and geometric forms:

$$\mathbf{u}\cdot\mathbf{v} = u_x v_x + u_y v_y = \|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta,$$

where $\theta \in [0, \pi]$ is the interior angle between $\mathbf{u}$ and $\mathbf{v}$. Vectors are orthogonal if and only if $\mathbf{u}\cdot\mathbf{v} = 0$. Projecting $\mathbf{u}$ onto a nonzero vector $\mathbf{v}$ yields the **scalar component** and **vector projection**:

$$\operatorname{comp}_{\mathbf{v}}\mathbf{u} = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|}, \qquad \operatorname{proj}_{\mathbf{v}}\mathbf{u} = \left(\frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\right)\mathbf{v},$$

and decomposes $\mathbf{u} = \operatorname{proj}_{\mathbf{v}}\mathbf{u} + (\mathbf{u} - \operatorname{proj}_{\mathbf{v}}\mathbf{u})$ into parallel and perpendicular components. In mechanics, constant force $\mathbf{F}$ acting over displacement $\mathbf{d}$ performs work $W = \mathbf{F}\cdot\mathbf{d}$.

## 4. Worked Example: Law of Cosines, Heron Area, and Vector Projection

Given triangle sides $a = 10\text{ m}, b = 12\text{ m}$ with included angle $C = \frac{\pi}{3}\text{ rad}$, and vectors $\mathbf{u} = \langle 14, -2 \rangle\text{ N}$, $\mathbf{v} = \langle 3, 4 \rangle$:

1. **Law of Cosines:** $c = \sqrt{10^2 + 12^2 - 2(10)(12)\cos(\pi/3)} = \sqrt{100 + 144 - 120} = \sqrt{124} \approx 11.1355\text{ m}$.
2. **Heron area check:** Using $K = \frac{1}{2}ab\sin C = \frac{1}{2}(10)(12)\frac{\sqrt{3}}{2} = 30\sqrt{3} \approx 51.9615\text{ m}^2$.
3. **Scalar and vector projection:** $\|\mathbf{v}\| = \sqrt{3^2 + 4^2} = 5$ and $\mathbf{u}\cdot\mathbf{v} = 14(3) + (-2)(4) = 34$, so $\operatorname{comp}_{\mathbf{v}}\mathbf{u} = \frac{34}{5} = 6.80\text{ N}$ and $\operatorname{proj}_{\mathbf{v}}\mathbf{u} = \frac{34}{25}\langle 3, 4 \rangle = \langle 4.08, 5.44 \rangle\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Oblique triangle laws assume planar Euclidean geometry; spherical triangles require spherical trigonometry. Two-dimensional vector dot products extend naturally to cross products and 3D vector fields in `calculus-3` and `linear-algebra`.
