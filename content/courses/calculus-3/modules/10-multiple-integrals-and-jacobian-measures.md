# Multiple integrals and Jacobian measures

## Learning objectives

1. Set bounds from a geometric region and evaluate selected double and triple integrals.
2. Transform area and volume elements using the absolute Jacobian determinant.
3. Interpret density totals and coordinate domains without counting a region twice.

## A region determines its bounds

A double integral accumulates small area-weighted contributions over a planar region $D$, and its iterated bounds must encode the exact geometry of $D$. For the right triangle $D = \{(x, y) : x \ge 0,\; y \ge 0,\; x + y \le 1\}$, vertical slices run from $y = 0$ to $y = 1 - x$ over $0 \le x \le 1$, whereas horizontal slices run from $x = 0$ to $x = 1 - y$ over $0 \le y \le 1$.

Integrating the constant $1$ yields the triangle's area, and integrating the synthetic density $\rho(x, y) = x + y$ gives the same total in both slice orders:

$$
\begin{aligned}
\operatorname{Area}(D) &= \int_0^1 \int_0^{1 - x} 1\,dy\,dx
= \int_0^1 (1 - x)\,dx = \frac{1}{2}, \\[4pt]
\iint_D (x + y)\,dA &= \int_0^1 \int_0^{1 - x} (x + y)\,dy\,dx
= \int_0^1 \left[xy + \frac{y^2}{2}\right]_{y=0}^{y=1-x} dx \\
&= \int_0^1 \frac{1 - x^2}{2}\,dx
= \frac{1}{2}\left[x - \frac{x^3}{3}\right]_0^1 = \frac{1}{3}.
\end{aligned}
$$

Reversing the order of integration produces the identical result:

$$
\int_0^1 \int_0^{1 - y} (x + y)\,dx\,dy
= \int_0^1 \frac{1 - y^2}{2}\,dy = \frac{1}{3}.
$$

The inner upper limit depends on the outer coordinate because the hypotenuse $x + y = 1$ tilts across the square. Replacing $1 - x$ with $1$ would integrate over the unit square $[0, 1]^2$ and answer a different question. For a physical density total, the integrand and area element together supply amount units; integrating density without area does not.

Fubini's theorem justifies exchanging iterated integrals under integrability hypotheses — for example, any continuous function on the compact regions used here (or more generally whenever $\iint_D |f|\,dA < \infty$). Singular or conditionally integrable functions require explicit verification. Reversing integration order reconstructs the slices of the same region; it never keeps old variable limits while merely swapping $dx$ and $dy$.

## Polar area

Under the polar coordinate transformation $x = r\cos\theta$, $y = r\sin\theta$ with $r \ge 0$, the area element carries the absolute Jacobian determinant $r$:

$$
\left|\frac{\partial(x, y)}{\partial(r, \theta)}\right|
= \left|\det\begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}\right| = r,
\qquad dA = r\,dr\,d\theta.
$$

This factor records how an equal $(\Delta r, \Delta\theta)$ coordinate cell widens linearly with radius $r$. Over the annulus $A = \{1 \le r \le 2,\; 0 \le \theta \le 2\pi\}$ with synthetic density $\rho(x, y) = x^2 + y^2 = r^2$, the total amount, area and area-weighted average density are

$$
\begin{aligned}
M &= \iint_A r^2\,dA
= \int_0^{2\pi} \int_1^2 r^2 \cdot r\,dr\,d\theta
= 2\pi \left[\frac{r^4}{4}\right]_1^2
= 2\pi \left(\frac{16 - 1}{4}\right)
= \frac{15\pi}{2} \approx 23.561945, \\[4pt]
\operatorname{Area}(A) &= \int_0^{2\pi} \int_1^2 r\,dr\,d\theta
= 2\pi \left[\frac{r^2}{2}\right]_1^2 = 3\pi, \qquad
\bar{\rho} = \frac{M}{\operatorname{Area}(A)} = \frac{15\pi / 2}{3\pi} = 2.5.
\end{aligned}
$$

The average density $2.5$ lies strictly between the minimum density $\rho(1) = 1$ and the maximum density $\rho(2) = 4$. By contrast, the unweighted one-dimensional radial average $\int_1^2 r^2\,dr = 7/3 \approx 2.333$ is smaller because it treats all radii equally instead of weighting each circular ring by its area element $2\pi r\,dr$.

Angles covering a full rotation should traverse the region exactly once. Allowing both negative $r$ and a full $2\pi$ angular sweep counts points multiple times unless multiplicity is tracked explicitly. At $r = 0$, polar coordinates fail to be one-to-one, but that single point has zero two-dimensional area, so standard integrals over a disk remain valid on $r \ge 0$, $0 \le \theta \le 2\pi$.

## Linear coordinate transformations

The elliptical disk $E = \left\{(x, y) : \frac{x^2}{4} + \frac{y^2}{9} \le 1\right\}$ maps smoothly and bijectively onto the unit disk $U = \{u^2 + v^2 \le 1\}$ under the linear scaling $x = 2u$, $y = 3v$:

$$
\left|\frac{\partial(x, y)}{\partial(u, v)}\right|
= \left|\det\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}\right| = 6, \qquad
\operatorname{Area}(E) = \iint_U 6\,du\,dv = 6\pi.
$$

For unsigned scalar measure, always take the *absolute value* $|J|$ of the Jacobian determinant: an orientation-reversing linear map (such as a reflection with $J = -6$) does not make geometric area negative. Oriented surface normals and boundary circulation conventions are separate concepts tracked explicitly in vector calculus.

A valid change of variables requires a smooth map that is one-to-one on the interior of the parameter domain (up to negligible boundary sets of measure zero). The Jacobian factor $|J|$ alone does not repair a map that wraps over the physical region more than once; always verify the transformed region, $|J|$, and global coverage multiplicity together. When coordinates carry length units, the map coefficients also restore the physical area units.

## Cylindrical and spherical volume

In cylindrical coordinates $(r, \theta, z)$ with $x = r\cos\theta$, $y = r\sin\theta$, $z = z$ ($r \ge 0$), the volume element is $dV = r\,dr\,d\theta\,dz$. A right circular cylinder of radius $1$ and height $2$ has volume

$$
V_{\text{cyl}} = \int_0^2 \int_0^{2\pi} \int_0^1 r\,dr\,d\theta\,dz
= (2)(2\pi)\left[\frac{r^2}{2}\right]_0^1 = 2\pi.
$$

The height limits on $z$ are independent of the horizontal radial factor $r$. A spatial density may vary with both $r$ and $z$; radial symmetry in horizontal slices does not imply uniformity along the cylinder axis.

In spherical coordinates $(\rho, \phi, \theta)$, adopt the standard convention: radial distance $\rho \ge 0$, polar (colatitude) angle $\phi \in [0, \pi]$ measured down from the positive $z$-axis, and azimuthal angle $\theta \in [0, 2\pi]$ in the $xy$-plane. The transformation and volume element are

$$
\begin{aligned}
x &= \rho\sin\phi\cos\theta, \qquad y = \rho\sin\phi\sin\theta, \qquad z = \rho\cos\phi, \\
dV &= \left|\frac{\partial(x, y, z)}{\partial(\rho, \phi, \theta)}\right| d\rho\,d\phi\,d\theta
= \rho^2 \sin\phi\,d\rho\,d\phi\,d\theta.
\end{aligned}
$$

Naming the angle convention explicitly prevents attaching the sine factor to the wrong angle. Over the solid ball $B = \{\rho \le 2\}$, the volume, total of the synthetic density $\rho^2$, and volume-average squared radius are

$$
\begin{aligned}
V(B) &= \int_0^{2\pi} \int_0^\pi \int_0^2 \rho^2 \sin\phi\,d\rho\,d\phi\,d\theta
= (2\pi)(2)\left[\frac{\rho^3}{3}\right]_0^2
= \frac{32\pi}{3}, \\[4pt]
\iiint_B \rho^2\,dV &= \int_0^{2\pi} \int_0^\pi \int_0^2 \rho^2 \cdot \rho^2 \sin\phi\,d\rho\,d\phi\,d\theta
= 4\pi \int_0^2 \rho^4\,d\rho
= 4\pi \left[\frac{\rho^5}{5}\right]_0^2
= \frac{128\pi}{5} \approx 80.424772, \\[4pt]
\overline{\rho^2} &= \frac{128\pi / 5}{32\pi / 3} = \frac{12}{5} = 2.4 \in [0, 4].
\end{aligned}
$$

## Worked example

For the elliptical region $x^2/4 + y^2/9 \le 1$, substitute $x = 2u$, $y = 3v$, compute the Jacobian determinant $|J| = 6$, and verify that the boundary transforms into $u^2 + v^2 \le 1$. Integrating $6$ over the unit disk yields area $6\pi$.

For the ball of radius $2$, factor out the common spherical angular integral first:

$$
\int_0^{2\pi} d\theta \int_0^\pi \sin\phi\,d\phi = (2\pi)\bigl[-\cos\phi\bigr]_0^\pi = 4\pi.
$$

Multiplying $4\pi$ by the radial integral $\int_0^2 \rho^2\,d\rho = 8/3$ gives the volume $32\pi/3$, while multiplying $4\pi$ by $\int_0^2 \rho^4\,d\rho = 32/5$ gives the density total $128\pi/5$. The angular factor $4\pi$ is identical, while the different radial powers answer different physical questions.

## Common mistakes and checks

Do not omit $r$ in polar or cylindrical coordinates, or $\rho^2 \sin\phi$ in spherical coordinates. Do not keep old triangular bounds when reversing the order of integration without reconstructing the geometric slices. Check that any computed density average lies between the known minimum and maximum of the integrand on the region. Distinguish the absolute Jacobian $|J|$ for unsigned scalar measure from the oriented area vector used for flux. Confirm that the total's units multiply density units by all integrated spatial dimensions.

## Limits of this lesson

Regions and densities are synthetic. The lesson develops selected regular coordinate changes rather than a full measure-theoretic treatment or arbitrary singular transformations. No measured tissue density or spatial sampling protocol is established. Practice checks selected totals and domain choices, not a written geometric derivation. Original content was developed with substantial AI assistance. The package remains partial, unreviewed and formative-only.
