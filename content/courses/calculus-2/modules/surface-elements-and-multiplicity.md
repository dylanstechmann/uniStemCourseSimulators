# Surface elements, rotation and multiplicity

The geometry reading develops disks, shells, parametric length and weighted radial amounts. Surface area needs a different small element: a slanted strip, not a disk or a vertical rectangle. This original extension derives a surface-of-revolution integral and checks what happens when its parameter map covers a surface more than once. Coordinates below are normalized to a common length scale; restore its square for area and cube for volume. No geometric example describes a real tissue or device.

## Derive the lateral element from a frustum

Approximate a smooth nonnegative graph $y = f(x)$ on $[a, b]$ by short secant segments. Revolving one segment with end radii $r_1, r_2 \ge 0$ and slant length $\Delta s$ around the $x$-axis generates a conical frustum whose exact lateral area is the average circumference multiplied by the slant length:

$$
\Delta S_{\text{frustum}} = 2\pi\left(\frac{r_1 + r_2}{2}\right)\Delta s = \pi(r_1 + r_2)\,\Delta s.
$$

As the partition mesh tends to zero, both $r_1$ and $r_2$ approach the local radius $y(x)$ while $\Delta s \to ds = \sqrt{1 + \bigl(y'(x)\bigr)^2}\,dx$. Summing and taking the Riemann limit yields the Cartesian lateral surface-of-revolution integral:

$$
S_{\text{lateral}} = 2\pi \int_a^b y(x)\sqrt{1 + \bigl(y'(x)\bigr)^2}\,dx.
$$

The radius $y(x)$ supplies one power of length and the arc element $ds$ supplies a second, so $S_{\text{lateral}}$ carries area dimensions ($L^2$). By contrast, the disk-volume integrand $\pi y(x)^2\,dx$ carries volume dimensions ($L^3$) and answers a different geometric question. Replacing $ds$ by $dx$ ignores the slope $y'(x)$ and systematically underestimates lateral area whenever $y'(x) \ne 0$.

For a smooth parametric generating curve $\bigl(x(t),\, y(t)\bigr)$ on $t \in [t_0, t_1]$, substituting the parametric arc element $ds = \sqrt{(x'(t))^2 + (y'(t))^2}\,dt$ and using the nonnegative perpendicular distance to the axis gives

$$
\begin{aligned}
\text{Rotation about the } x\text{-axis:}\quad &
S_{\text{lateral}} = 2\pi \int_{t_0}^{t_1} \bigl|y(t)\bigr|\sqrt{\bigl(x'(t)\bigr)^2 + \bigl(y'(t)\bigr)^2}\,dt, \\
\text{Rotation about the } y\text{-axis:}\quad &
S_{\text{lateral}} = 2\pi \int_{t_0}^{t_1} \bigl|x(t)\bigr|\sqrt{\bigl(x'(t)\bigr)^2 + \bigl(y'(t)\bigr)^2}\,dt.
\end{aligned}
$$

These integrals measure the surface area swept by the parameter map **counted with multiplicity**. To interpret the value as distinct geometric surface area, verify that the intended surface is covered once apart from negligible seams or endpoint degeneracies.

## Lateral area, end caps and volume

Consider the worked straight-line generator $y = 1 + x$ on $0 \le x \le 1$, revolved around the $x$-axis. Its derivative is $y'(x) = 1$, so $ds = \sqrt{1 + 1^2}\,dx = \sqrt{2}\,dx$ and its slant length is $L = \sqrt{2}$:

$$
\begin{aligned}
S_{\text{lateral}} &= 2\pi \int_0^1 (1 + x)\sqrt{2}\,dx
= 2\pi\sqrt{2}\left[x + \frac{x^2}{2}\right]_0^1 = 3\pi\sqrt{2}, \\
S_{\text{caps}} &= \pi(1^2 + 2^2) = 5\pi, \qquad
S_{\text{closed}} = S_{\text{lateral}} + S_{\text{caps}} = 3\pi\sqrt{2} + 5\pi, \\
V &= \pi \int_0^1 (1 + x)^2\,dx
= \pi\left[\frac{(1 + x)^3}{3}\right]_0^1 = \frac{7\pi}{3}.
\end{aligned}
$$

An independent frustum check with end radii $r_1 = 1$, $r_2 = 2$ and slant length $L = \sqrt{2}$ gives $\pi(1 + 2)\sqrt{2} = 3\pi\sqrt{2}$, confirming the lateral integral without evaluating the antiderivative. If a problem requests **lateral area only**, the circular end caps ($5\pi$) do not belong in the answer. Three distinct quantities ($S_{\text{lateral}}$, $S_{\text{closed}}$, $V$) describe the same revolved outline yet use different elements and boundaries.

Now evaluate the distinct rehearsal generator $y = 2 + x$ on $0 \le x \le 2$ (end radii $r_1 = 2$ and $r_2 = 4$, slant length $L = 2\sqrt{2}$):

$$
\begin{aligned}
S_{\text{lateral}} &= 2\pi\sqrt{2} \int_0^2 (2 + x)\,dx
= 2\pi\sqrt{2}\bigl[2x + \tfrac{1}{2}x^2\bigr]_0^2 = 12\pi\sqrt{2}, \\
S_{\text{caps}} &= \pi(2^2 + 4^2) = 20\pi, \qquad
S_{\text{closed}} = 12\pi\sqrt{2} + 20\pi, \\
V &= \pi \int_0^2 (2 + x)^2\,dx
= \pi\left[\frac{(2 + x)^3}{3}\right]_0^2 = \frac{64\pi - 8\pi}{3} = \frac{56\pi}{3}.
\end{aligned}
$$

Always sketch the boundaries and verify dimensions before computing decimals; a plausible-looking number can easily answer the wrong geometric question.

## A curve can be traced once while its rotated surface is covered twice

Parameterize the unit circle by $x(t) = \cos t$, $y(t) = \sin t$, which has constant unit speed $\sqrt{(-\sin t)^2 + (\cos t)^2} = 1$. Revolving the upper semicircle $0 \le t \le \pi$ around the $x$-axis covers the unit sphere exactly once:

$$
S_{\text{upper}} = 2\pi \int_0^\pi \sin t\,dt = 2\pi\bigl[-\cos t\bigr]_0^\pi = 4\pi.
$$

Revolving the full circle $0 \le t \le 2\pi$ using the nonnegative distance $|y(t)| = |\sin t|$ produces twice that value, while dropping the absolute value produces spurious cancellation:

$$
\begin{aligned}
S_{\text{full}} &= 2\pi \int_0^{2\pi} |\sin t|\,dt = 2\pi(2 + 2) = 8\pi = 2\,S_{\text{upper}}, \\
2\pi \int_0^{2\pi} \sin t\,dt &= 2\pi\bigl[-\cos t\bigr]_0^{2\pi} = 0 \quad (\text{signed cancellation, not area}).
\end{aligned}
$$

Although the planar circle is traversed only once over $[0, 2\pi]$, its upper semicircle ($0 \le t \le \pi$) and lower semicircle ($\pi \le t \le 2\pi$) each sweep out the exact same unit sphere when revolved around the $x$-axis. The surface map therefore has multiplicity $2$: $8\pi$ is the multiplicity-weighted swept area, not twice as much distinct spherical surface. The correct repair is to restrict the generating parameter range so the intended surface is covered once (or explicitly divide by the verified multiplicity). Inserting $|y(t)|$ fixes sign cancellation, not double coverage.

## Numerical and limiting checks

Compare surface integrals of straight generators against the exact frustum formula $\pi(r_1 + r_2)L$, refine piecewise-linear approximations, and always separate lateral area from circular end caps. For a parametric curve, retain both derivatives in $\sqrt{(x')^2 + (y')^2}$ and inspect stationary points or repeated folds. No numerical quadrature routine can infer the intended geometric multiplicity from an interval $[t_0, t_1]$.

Whenever radius and speed are nonnegative and the generating curve of total arc length $L$ stays bounded between $r_{\min} \le r \le r_{\max}$, monotonicity of the integral supplies an immediate scale bracket under the same coverage interpretation:

$$
2\pi r_{\min} L \le S_{\text{lateral}} \le 2\pi r_{\max} L.
$$

For the straight rehearsal $y = 2 + x$ on $[0, 2]$ ($r_{\min} = 2$, $r_{\max} = 4$, $L = 2\sqrt{2}$), this gives

$$
8\pi\sqrt{2} \le 12\pi\sqrt{2} \le 16\pi\sqrt{2},
$$

which the exact answer satisfies cleanly. Such bounds catch factor-of-$2$ or radius mistakes quickly, though they neither certify the exact area nor detect a double-covered parameter map.

## Connection and scope

Several distinct geometric integrals contain the circumference factor $2\pi r$, so identify what multiplies it before writing the integral:

$$
\begin{aligned}
\text{Annular radial amount:}\quad & \int_0^R c(r)\,2\pi r\,dr && (\text{radial width } dr), \\
\text{Cylindrical shell volume:}\quad & \int_a^b 2\pi r\,h(r)\,dr && (\text{axial height } h(r)\text{ and thickness } dr), \\
\text{Surface of revolution area:}\quad & \int_a^b 2\pi r\,ds && (\text{slanted arc element } ds).
\end{aligned}
$$

The radial-density reading uses annular area $2\pi r\,dr$ to weight a disk amount and should never be replaced by a surface-of-revolution element merely because both contain $2\pi r$. The next geometry report combines these distinctions without conflating their units.

[MIT OCW 18.01SC Fall 2010 Unit 4 Part B](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-4-techniques-of-integration/part-b-partial-fractions-integration-by-parts-arc-length-and-surface-area/) lists arc length and surface area after integration techniques. This is a link-only scope comparator. All examples and explanations here are original and AI-assisted; no source problem or figure is imported. General multivariable surface Jacobians belong to Calculus III. Qualified review, broader coursework and measured workload remain open; the paired Calculus I/II packages divide one comparator and do not establish two-course equivalence.
