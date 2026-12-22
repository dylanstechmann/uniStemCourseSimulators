# Vectors, planes and spatial curves

## Learning objectives

1. Compute vector lengths, dot products and cross products in a stated Cartesian frame.
2. Obtain unit tangents, speeds and traced lengths from parameterized curves.
3. Interpret normal directions, point-to-plane distances and coordinate units.

## Coordinates and geometric objects

A point identifies a location; a displacement vector identifies a change between locations. In an orthonormal Cartesian frame, $\mathbf{v} = (v_1, v_2, v_3)$ has Euclidean norm (length) and, whenever $\mathbf{v} \ne \mathbf{0}$, unit direction vector

$$
\|\mathbf{v}\| = \sqrt{v_1^2 + v_2^2 + v_3^2}, \qquad
\hat{\mathbf{v}} = \frac{\mathbf{v}}{\|\mathbf{v}\|} \quad (\mathbf{v} \ne \mathbf{0}).
$$

The same physical vector can have different components in a rotated frame. Components require their frame and scale, while length remains invariant under an orthogonal change of frame ($Q^\top Q = I \implies \|Q\mathbf{v}\| = \|\mathbf{v}\|$). These formulas do not apply unchanged to arbitrary nonorthogonal coordinates, whose metric tensor must also be supplied.

For the synthetic displacement $\mathbf{v} = (1, 2, 2)\;\mathrm{m}$,

$$
\|\mathbf{v}\| = \sqrt{1^2 + 2^2 + 2^2} = \sqrt{9} = 3\;\mathrm{m}, \qquad
\hat{\mathbf{v}} = \left(\frac{1}{3},\, \frac{2}{3},\, \frac{2}{3}\right),
$$

which is dimensionless. Normalization separates magnitude from direction. The zero vector $\mathbf{0} = (0, 0, 0)$ has zero length and cannot be normalized. A direction-only instruction therefore needs a nonzero reference vector; silently dividing by zero is not a geometric convention.

The dot product measures projection and angle between two vectors $\mathbf{a}, \mathbf{b} \in \mathbb{R}^3$:

$$
\mathbf{a} \cdot \mathbf{b} = \sum_{i=1}^3 a_i b_i = \|\mathbf{a}\|\,\|\mathbf{b}\|\,\cos\theta, \qquad
\operatorname{comp}_{\mathbf{u}}\mathbf{v} = \mathbf{v} \cdot \mathbf{u} \quad (\|\mathbf{u}\| = 1).
$$

For a unit vector $\mathbf{u}$, $\mathbf{v} \cdot \mathbf{u}$ is the signed scalar component of $\mathbf{v}$ along $\mathbf{u}$. If a two-dimensional gradient is $\nabla f = (3, 4)$ output units per metre, its directional derivative along the direction of $(3, 4)$ requires first dividing that vector by its norm $5$ to obtain $\mathbf{u} = (3/5, 4/5)$:

$$
D_{\mathbf{u}} f = (3, 4) \cdot \left(\frac{3}{5},\, \frac{4}{5}\right) = \frac{9 + 16}{5} = 5\;\text{output units/m},
$$

the maximum possible unit-direction slope. Using the unnormalized vector $(3, 4)$ would instead compute a derivative per parameter whose speed is $5$, yielding $25$ — a different quantity.

## Cross products and orientation

In a right-handed three-dimensional Cartesian frame, the cross product $\mathbf{a} \times \mathbf{b}$ is orthogonal to both $\mathbf{a}$ and $\mathbf{b}$, has magnitude equal to the area of their spanned parallelogram, and follows the right-hand rule:

$$
\mathbf{a} \times \mathbf{b}
= \det\begin{bmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{bmatrix}
= (a_2 b_3 - a_3 b_2,\; a_3 b_1 - a_1 b_3,\; a_1 b_2 - a_2 b_1), \qquad
\|\mathbf{a} \times \mathbf{b}\| = \|\mathbf{a}\|\,\|\mathbf{b}\|\,\sin\theta.
$$

Swapping the order reverses the sign: $\mathbf{b} \times \mathbf{a} = -(\mathbf{a} \times \mathbf{b})$. For $\mathbf{a} = (1, 0, 0)\;\mathrm{m}$ and $\mathbf{b} = (0, 2, 0)\;\mathrm{m}$,

$$
\mathbf{a} \times \mathbf{b} = (0, 0, 2)\;\mathrm{m}^2, \qquad
\operatorname{Area}(\text{parallelogram}) = 2\;\mathrm{m}^2, \qquad
\operatorname{Area}(\text{triangle}) = \frac{1}{2}\|\mathbf{a} \times \mathbf{b}\| = 1\;\mathrm{m}^2.
$$

The $z$-component is $2$, and the triangle formed by $\mathbf{a}$ and $\mathbf{b}$ has half the parallelogram area, or $1\;\mathrm{m}^2$.

Parallel vectors have $\sin\theta = 0$ and therefore zero cross product, so they cannot define a plane normal by this construction. A normal vector can be scaled by any positive factor without changing its orientation, whereas a negative factor reverses it. Flux formulas later require either a unit normal $\mathbf{n}$ with the scalar area element $dA$ or an oriented area vector $d\mathbf{A} = \mathbf{n}\,dA$ that already includes the area factor. Confusing those conventions can multiply the area twice.

A plane with nonzero normal $\mathbf{n} = (n_1, n_2, n_3)$ satisfies $\mathbf{n} \cdot \mathbf{x} = d$, and the unsigned distance from any point $\mathbf{x}_0$ to the plane is

$$
\operatorname{dist}(\mathbf{x}_0, \Pi) = \frac{|\mathbf{n} \cdot \mathbf{x}_0 - d|}{\|\mathbf{n}\|}.
$$

The equation $2x - y + 2z = 6$ defines a plane when coordinates are expressed numerically in metres and the coefficients are interpreted consistently. Its normal is $\mathbf{n} = (2, -1, 2)$ with length $\|\mathbf{n}\| = \sqrt{4 + 1 + 4} = 3$, so the unsigned distance from the origin $\mathbf{x}_0 = (0, 0, 0)$ is

$$
\operatorname{dist}(\mathbf{0}, \Pi) = \frac{|0 - 6|}{\sqrt{2^2 + (-1)^2 + 2^2}} = \frac{6}{3} = 2\;\mathrm{m}.
$$

A signed distance additionally depends on which normal orientation ($\mathbf{n}$ or $-\mathbf{n}$) is chosen. Scaling the whole equation (e.g., $4x - 2y + 4z = 12$) leaves both the geometric plane and the normalized distance formula unchanged.

## Curves and parameters

A smooth spatial curve $\mathbf{r}(t) = (x(t), y(t), z(t))$ has tangent vector $\mathbf{r}'(t)$. Wherever $\mathbf{r}'(t) \ne \mathbf{0}$, its unit tangent vector and traced arc length over $t \in [a, b]$ are

$$
\mathbf{T}(t) = \frac{\mathbf{r}'(t)}{\|\mathbf{r}'(t)\|}, \qquad
L = \int_a^b \|\mathbf{r}'(t)\|\,dt = \int_a^b \sqrt{x'(t)^2 + y'(t)^2 + z'(t)^2}\,dt.
$$

If $t$ is physical time, $\|\mathbf{r}'(t)\|$ is speed; if $t$ is a dimensionless curve parameter, $\|\mathbf{r}'(t)\|$ is arc length per parameter unit. Traced length counts repeated traversal and differs from straight-line endpoint displacement $\|\mathbf{r}(b) - \mathbf{r}(a)\|$ whenever the path bends or reverses.

Consider the synthetic circular helix $\mathbf{r}(t) = (3\cos t,\, 3\sin t,\, 4t)$ with coordinates in metres and $t$ a dimensionless parameter:

$$
\begin{aligned}
\mathbf{r}'(t) &= (-3\sin t,\, 3\cos t,\, 4), \\
\|\mathbf{r}'(t)\| &= \sqrt{(-3\sin t)^2 + (3\cos t)^2 + 4^2}
= \sqrt{9\left(\sin^2 t + \cos^2 t\right) + 16}
= \sqrt{25} = 5\;\text{m/unit } t, \\
L &= \int_0^2 \|\mathbf{r}'(t)\|\,dt = \int_0^2 5\,dt = 10\;\mathrm{m}, \\
\mathbf{T}(t) &= \frac{\mathbf{r}'(t)}{5} = \left(-\frac{3}{5}\sin t,\, \frac{3}{5}\cos t,\, \frac{4}{5}\right).
\end{aligned}
$$

The unit tangent's $z$-component is $4/5 = 0.8$ at every $t$. At $t = 0$, the unit tangent is $\mathbf{T}(0) = (0, 3/5, 4/5)$, whereas the derivative itself is $\mathbf{r}'(0) = (0, 3, 4)\;\mathrm{m}$. Both point in the same direction but carry different magnitudes and units.

Reparameterizing by setting $t = 2s$ over $0 \le s \le 1$ transforms both the derivative and the parameter interval:

$$
\tilde{\mathbf{r}}(s) = \mathbf{r}(2s), \qquad
\|\tilde{\mathbf{r}}'(s)\| = 2\|\mathbf{r}'(2s)\| = 10, \qquad
L = \int_0^1 10\,ds = 10\;\mathrm{m}.
$$

A valid change of parameter leaves geometric arc length invariant because the chain-rule speed factor cancels the rescaled interval width. Reversing a traversal negates the tangent orientation and oriented line integrals, while unsigned traced length stays the same for a single reverse traversal.

## Worked example

For the helix $\mathbf{r}(t) = (3\cos t, 3\sin t, 4t)$, differentiate all three coordinates rather than treating $z$ as constant. The horizontal contribution to squared speed is $9(\sin^2 t + \cos^2 t) = 9$, and the vertical contribution is $16$, so speed is constantly $5$ and arc length over $[0, 2]$ is $10\;\mathrm{m}$. Dividing $\mathbf{r}'(t)$ by $5$ yields the unit tangent $\mathbf{T}(t)$ with constant vertical component $4/5 = 0.8$.

For the plane $2x - y + 2z = 6$, read off the normal $\mathbf{n} = (2, -1, 2)$, compute $\|\mathbf{n}\| = 3$, and divide the residual $|2(0) - 0 + 2(0) - 6| = 6$ by $3$ to obtain an origin-to-plane distance of $2\;\mathrm{m}$. The same normalization principle supports both calculations, even though a curve tangent and a plane normal are distinct geometric objects.

## Common mistakes and checks

Do not call vector components invariant under rotation; the vector magnitude and dot product are invariant, while components transform with the frame. Do not use a non-unit direction in a directional derivative claimed to be per unit distance. Do not equate traced length $\int_a^b \|\mathbf{r}'(t)\|\,dt$ with the norm of endpoint displacement $\|\mathbf{r}(b) - \mathbf{r}(a)\|$. Check cross-product order against the chosen right-hand orientation, and verify that $\mathbf{a} \cdot (\mathbf{a} \times \mathbf{b}) = 0$ and $\mathbf{b} \cdot (\mathbf{a} \times \mathbf{b}) = 0$ within numerical precision.

Lengths, areas and normalized directions carry different physical dimensions. A cross product of two length vectors has area units ($\mathrm{m}^2$), whereas a unit tangent $\mathbf{T}$ is dimensionless. Coordinate differences must share a common length scale before the Euclidean norm is meaningful. These checks are especially useful when combining spatial geometry with a rate or flux field.

## Limits of this lesson

All displacements and curves are synthetic teaching constructions. The lesson assumes an orthonormal Cartesian frame and develops selected curve geometry, not a full treatment of curvature, torsion or non-Euclidean metrics. Practice checks numbers and orientation choices rather than a written geometric argument. Original material was developed with substantial AI assistance, using existing scope references without copying third-party text. The package remains partial, unreviewed and formative-only.
