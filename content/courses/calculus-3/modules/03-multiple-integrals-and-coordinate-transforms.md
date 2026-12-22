# Multiple integrals and coordinate transforms

A multiple integral accumulates a scalar density over a region. The region and its bounds are part of the model: sketch them first, identify the coordinate convention, then choose bounds that cover every point exactly once apart from boundaries of zero area. If a density varies over space, integrating it matters; multiplying one concentration by volume is valid only when that concentration is uniform.

## The Jacobian measures a transformed cell

Suppose a smooth coordinate map $T(u, v) = (x(u, v), y(u, v))$ sends a parameter region $S$ in the $uv$-plane onto a physical region $R$ in the $xy$-plane. A small coordinate rectangle of sides $\Delta u$ and $\Delta v$ maps approximately to a parallelogram spanned by the tangent vectors $\mathbf{T}_u\,\Delta u = (x_u, y_u)\,\Delta u$ and $\mathbf{T}_v\,\Delta v = (x_v, y_v)\,\Delta v$. Its signed local area scale is the Jacobian determinant

$$
J = \frac{\partial(x, y)}{\partial(u, v)} = \det\begin{bmatrix} x_u & x_v \\ y_u & y_v \end{bmatrix} = x_u y_v - x_v y_u.
$$

For scalar area or mass accumulation, use the absolute value $|J|$ so the area element $dA = |J|\,du\,dv$ stays nonnegative; orientation is handled separately in oriented line and surface integrals. The two-dimensional change-of-variables rule is

$$
\iint_R f(x, y)\,dA = \iint_S f\bigl(x(u, v),\, y(u, v)\bigr)\,|J|\,du\,dv.
$$

The transformation must be smooth ($C^1$) and one-to-one over the chosen interior of $S$, or the region must be split to avoid counting points more than once. A zero determinant marks a locally collapsed coordinate direction, where this formula needs special treatment.

## Polar coordinates

For polar coordinates $x = r\cos\theta$ and $y = r\sin\theta$ with $r \ge 0$, the Jacobian determinant evaluates directly to $r$:

$$
\begin{aligned}
J &= \det\begin{bmatrix} \dfrac{\partial x}{\partial r} & \dfrac{\partial x}{\partial \theta} \\[6pt] \dfrac{\partial y}{\partial r} & \dfrac{\partial y}{\partial \theta} \end{bmatrix}
= \det\begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix} \\
&= r\cos^2\theta - (-r\sin^2\theta) = r\left(\cos^2\theta + \sin^2\theta\right) = r.
\end{aligned}
$$

Thus $dA = r\,dr\,d\theta$ for $r \ge 0$. For a disk of radius $R$, use $0 \le r \le R$ and one full angular turn, for example $0 \le \theta \le 2\pi$. Omitting the factor $r$ treats every radial strip as having the same area even though strips farther from the origin are wider (an arc of width $d\theta$ at radius $r$ has length $r\,d\theta$).

For $R = 3$, the disk area evaluates cleanly in polar coordinates and matches the Cartesian iterated integral:

$$
\begin{aligned}
A &= \int_0^{2\pi} \int_0^3 r\,dr\,d\theta
= 2\pi \left[\frac{r^2}{2}\right]_0^3
= 9\pi \approx 28.274, \\
A &= \int_{-3}^{3} \int_{-\sqrt{9 - x^2}}^{\sqrt{9 - x^2}} 1\,dy\,dx
= 2 \int_{-3}^{3} \sqrt{9 - x^2}\,dx
= 18 \int_{-\pi/2}^{\pi/2} \cos^2\theta\,d\theta = 9\pi.
\end{aligned}
$$

Both setups describe the same disk, but polar bounds are simpler because the boundary $r = 3$ is constant. Similarly, a linear map such as $(u, v) \mapsto (2u, v)$ stretches the unit disk into an ellipse with constant Jacobian $|J| = \left|\det\operatorname{diag}(2, 1)\right| = 2$ and area $2\pi$.

As a variable-density example, let a constructed surface density be $c(r) = 2 + r\;\mathrm{mg/cm^2}$ on a disk of radius $2\;\mathrm{cm}$. Its total amount and area-mean density are

$$
\begin{aligned}
M &= \iint_R c(r)\,dA
= \int_0^{2\pi} \int_0^2 (2 + r)\,r\,dr\,d\theta
= 2\pi \int_0^2 \left(2r + r^2\right) dr \\
&= 2\pi \left[r^2 + \frac{r^3}{3}\right]_0^2
= 2\pi \left(4 + \frac{8}{3}\right)
= \frac{40\pi}{3}\;\mathrm{mg}, \\[4pt]
\bar{c} &= \frac{M}{A} = \frac{40\pi/3}{4\pi} = \frac{10}{3}\;\mathrm{mg/cm^2}.
\end{aligned}
$$

The disk area is $4\pi\;\mathrm{cm^2}$, so the area-mean density is $10/3\;\mathrm{mg/cm^2}$, lying between the minimum $c(0) = 2\;\mathrm{mg/cm^2}$ and maximum $c(2) = 4\;\mathrm{mg/cm^2}$. Multiplying the center value by the area would give $2 \times 4\pi = 8\pi\;\mathrm{mg}$ and undercount the total; a nonuniform field cannot be represented by one arbitrary point value.

## Other coordinates and checks

In three dimensions, the change-of-variables volume element uses the absolute $3 \times 3$ Jacobian determinant $dV = \left|\det\frac{\partial(x, y, z)}{\partial(u, v, w)}\right|\,du\,dv\,dw$. For cylindrical coordinates $(r, \theta, z)$ and spherical coordinates $(\rho, \phi, \theta)$ (with polar angle $\phi \in [0, \pi]$ measured down from the positive $z$-axis and azimuth $\theta \in [0, 2\pi]$):

$$
\begin{aligned}
\text{Cylindrical:}\quad
(x, y, z) &= (r\cos\theta,\, r\sin\theta,\, z), &
dV &= \left|\det\begin{bmatrix} \cos\theta & -r\sin\theta & 0 \\ \sin\theta & r\cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}\right| dr\,d\theta\,dz
= r\,dr\,d\theta\,dz, \\[6pt]
\text{Spherical:}\quad
(x, y, z) &= (\rho\sin\phi\cos\theta,\, \rho\sin\phi\sin\theta,\, \rho\cos\phi), &
dV &= \left|\frac{\partial(x, y, z)}{\partial(\rho, \phi, \theta)}\right| d\rho\,d\phi\,d\theta
= \rho^2 \sin\phi\,d\rho\,d\phi\,d\theta.
\end{aligned}
$$

State angle ranges explicitly, since a different convention (for instance measuring latitude from the $xy$-plane) changes both the bounds and the trigonometric Jacobian factor even when adjusted consistently.

Before accepting an integral, check that the transformed bounds cover the intended region once, the Jacobian is the absolute local scale for scalar accumulation, and the integrand retains its units after the measure is included. For an area density, concentration times area gives amount; for a volume density, concentration times volume does. Later lessons use Jacobian measures in more complex regions and connect accumulation to vector-field flux. These synthetic examples specify no biological concentration or tissue geometry.
