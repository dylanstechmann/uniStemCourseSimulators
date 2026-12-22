# Geometry, parametric curves and radial amounts

## Learning objectives

1. Set up area, volume and arc-length integrals from geometry and parameter bounds.
2. Use annular area elements to calculate a radial total and area average.
3. Check multiplicity, units and model assumptions before interpreting an integral.

## Build the small element

Every geometric integral begins with an infinitesimal slice and a limiting Riemann sum. Between the upper curve $y = x$ and lower curve $y = x^2$ on $[0, 1]$, a vertical strip at $x$ of width $dx$ has height $x - x^2 \ge 0$ and area $dA = (x - x^2)\,dx$:

$$
A = \int_0^1 (x - x^2)\,dx
= \left[\frac{x^2}{2} - \frac{x^3}{3}\right]_0^1
= \frac{1}{2} - \frac{1}{3} = \frac{1}{6}.
$$

The top-minus-bottom order follows from $x \ge x^2$ on $[0, 1]$. Whenever two curves cross inside an interval, split the integral at the intersection points rather than allowing signed strips to cancel when geometric area is requested.

Rotating the curve $y = x^2$ ($0 \le x \le 1$) around the $x$-axis produces circular cross-sections (disks) of radius $r(x) = x^2$ and cross-sectional area $\pi r(x)^2 = \pi x^4$:

$$
V = \int_0^1 \pi \bigl(x^2\bigr)^2\,dx
= \pi \int_0^1 x^4\,dx
= \pi\left[\frac{x^5}{5}\right]_0^1 = \frac{\pi}{5}.
$$

Squaring the radius gives the disk area $\pi y^2$; writing $\pi x^2$ instead would rotate the different profile $y = x$. More generally, revolving a region bounded by outer and inner radii $R_{\text{out}}(x) \ge R_{\text{in}}(x) \ge 0$ uses **washers**, while slicing parallel to the axis of rotation uses **cylindrical shells** of circumference $2\pi r$, height $h$, and thickness $dr$:

$$
V_{\text{washer}} = \pi \int_a^b \Bigl(R_{\text{out}}(x)^2 - R_{\text{in}}(x)^2\Bigr)\,dx,
\qquad
V_{\text{shell}} = 2\pi \int_a^b r\,h(r)\,dr.
$$

Either method is valid when its bounds and geometric dimensions match the chosen slices.

These coordinates are dimensionless in the abstract examples. When $x$ and $y$ carry physical lengths, specify length units consistently before interpreting a numerical volume in cubic units. A one-dimensional integral produces a three-dimensional volume because the cross-sectional factor $\pi r^2$ already contributes two powers of length.

## Parametric motion and arc length

For a smooth planar curve $\mathbf{r}(t) = \bigl(x(t),\, y(t)\bigr)$ on $t \in [t_0, t_1]$, a short parameter increment $dt$ displaces the point by $dx = x'(t)\,dt$ and $dy = y'(t)\,dt$, giving the Pythagorean arc-length element $ds = \sqrt{(x'(t))^2 + (y'(t))^2}\,dt$:

$$
L = \int_{t_0}^{t_1} ds = \int_{t_0}^{t_1} \sqrt{\bigl(x'(t)\bigr)^2 + \bigl(y'(t)\bigr)^2}\,dt.
$$

The parameter $t$ need not represent physical time. When it does, $\sqrt{(x')^2 + (y')^2}$ is instantaneous speed and integrating it returns total distance traveled, which can exceed straight-line endpoint displacement.

For the line segment $x(t) = 3t$, $y(t) = 4t$ on $0 \le t \le 2$, the speed is constant, $\sqrt{3^2 + 4^2} = 5$, so

$$
L = \int_0^2 \sqrt{3^2 + 4^2}\,dt = \int_0^2 5\,dt = 10.
$$

Here endpoint displacement also equals $10$ because the segment is straight and traversed once without reversal. For the circle $x(t) = 2\cos t$, $y(t) = 2\sin t$, the speed is $\sqrt{(-2\sin t)^2 + (2\cos t)^2} = 2$:

$$
\begin{aligned}
0 \le t \le \pi: &\quad L = \int_0^\pi 2\,dt = 2\pi \quad (\text{semicircle}), \\
0 \le t \le 2\pi: &\quad L = \int_0^{2\pi} 2\,dt = 4\pi \quad (\text{one full circumference}), \\
0 \le t \le 4\pi: &\quad L = \int_0^{4\pi} 2\,dt = 8\pi \quad (\text{two full traversals}).
\end{aligned}
$$

Parametric area under a positively oriented curve $y(t) \ge 0$ with $x'(t) \ge 0$ transforms $y\,dx$ via $dx = x'(t)\,dt$:

$$
A = \int_{t_0}^{t_1} y(t)\,x'(t)\,dt.
$$

For $x(t) = t^2$, $y(t) = t$ on $0 \le t \le 1$, we have $x'(t) = 2t$, giving

$$
A = \int_0^1 t\,(2t)\,dt = \int_0^1 2t^2\,dt = \left[\frac{2t^3}{3}\right]_0^1 = \frac{2}{3},
$$

matching the Cartesian check $\int_0^1 \sqrt{x}\,dx = \frac{2}{3}$. Omitting the Jacobian factor $x'(t)$ confuses parameter increments $dt$ with horizontal widths $dx$.

## Polar sectors and annuli

A thin polar sector of radius $r$ and central angle $d\theta$ approximates a circular wedge of area $dA = \frac{1}{2}r^2\,d\theta$. A region swept once by a nonnegative polar curve $r = r(\theta)$ over $\theta_1 \le \theta \le \theta_2$ therefore has area

$$
A = \frac{1}{2}\int_{\theta_1}^{\theta_2} r(\theta)^2\,d\theta.
$$

For constant radius $r = 2$ over $0 \le \theta \le \frac{\pi}{2}$, the quarter-disk area is $\frac{1}{2}\int_0^{\pi/2} 2^2\,d\theta = \pi$. Extending the angular range changes the swept sector or introduces double counting; bounds are part of the geometry.

For a radially symmetric density $c(r)$ on a disk of radius $R$, a thin concentric annulus at radius $r$ of thickness $dr$ has circumference $2\pi r$ and area $dA = 2\pi r\,dr$. Outer radii carry greater weight because they occupy larger circumferences. When $c(r)$ is an amount per cross-sectional area, the total amount across the disk and its area-weighted average are

$$
Q = \int_0^R c(r)\,2\pi r\,dr,
\qquad
\bar{c} = \frac{Q}{\pi R^2} = \frac{1}{\pi R^2}\int_0^R c(r)\,2\pi r\,dr.
$$

If $c(r)$ instead denotes a volumetric concentration (amount per volume), this cross-sectional integral gives amount per unit cylinder length, and multiplying by cylinder length is needed for a total amount.

The preserved course case uses the parabolic profile $c(r) = c_0\!\left(1 - \frac{r^2}{R^2}\right)$ for $0 \le r \le R$, which equals $c_0$ at the center and vanishes at the boundary $r = R$:

$$
\begin{aligned}
Q &= \int_0^R c_0\left(1 - \frac{r^2}{R^2}\right) 2\pi r\,dr
= 2\pi c_0 \left[\frac{r^2}{2} - \frac{r^4}{4R^2}\right]_0^R
= \frac{\pi c_0 R^2}{2}, \\
\bar{c} &= \frac{Q}{\pi R^2} = \frac{c_0}{2}.
\end{aligned}
$$

The uniform center-value shortcut $Q_{\text{center}} = c_0\,\pi R^2$ equals $2Q$: it overestimates by $100\%$ relative to the true total $Q$, whereas the true total $Q$ is $50\%$ of that shortcut. Those two percentages divide by different denominators and must be distinguished.

## Worked example

Use the synthetic parameters $R = 2\,\mathrm{cm}$ and $c_0 = 6$ arbitrary amount units per $\mathrm{cm}^2$:

$$
\begin{aligned}
Q &= \int_0^2 6\left(1 - \frac{r^2}{4}\right) 2\pi r\,dr
= 12\pi \int_0^2 \left(r - \frac{r^3}{4}\right)dr \\
&= 12\pi \left[\frac{r^2}{2} - \frac{r^4}{16}\right]_0^2
= 12\pi (2 - 1) = 12\pi \approx 37.699112\;\text{amount units}.
\end{aligned}
$$

Dividing by the disk area $\pi R^2 = 4\pi\,\mathrm{cm}^2$ gives the area-weighted average density $\bar{c} = \frac{12\pi}{4\pi} = 3$ amount units per $\mathrm{cm}^2$. By contrast, the center-density shortcut predicts $6 \times 4\pi = 24\pi$ amount units, doubling the true total. An unweighted radial average $\frac{1}{R}\int_0^R c(r)\,dr = \frac{2}{3}c_0 = 4$ answers a different question because it weights every radius equally despite unequal annular areas.

An independent substitution $s = \frac{r^2}{R^2}$ (so $2r\,dr = R^2\,ds$ and $s \in [0, 1]$) checks the same integral cleanly:

$$
Q = \pi c_0 R^2 \int_0^1 (1 - s)\,ds = \pi c_0 R^2 \left[s - \frac{s^2}{2}\right]_0^1 = \frac{1}{2}\pi c_0 R^2.
$$

This nondimensionalization isolates the geometry factor $\pi R^2$ from the dimensionless shape factor $\frac{1}{2}$ and confirms the annular Jacobian without repeating the polynomial evaluation.

## Common mistakes and checks

Do not integrate $\int_0^R c(r)\,dr$ and call it a disk total: its units and geometric weighting are wrong. Do not insert an extra cylinder length unless the concentration units and requested quantity demand it. Verify how many times a parametric or polar curve traverses its trace over the stated bounds. For any nonnegative density satisfying $0 \le c(r) \le c_0$, the exact total must satisfy $0 \le Q \le c_0\,\pi R^2$, giving an immediate scale check.

## Limits of this lesson

The radial profile, geometries and numerical values are synthetic. They do not establish a tissue distribution, experimental sampling protocol or biological transport mechanism. More general surfaces and multivariable Jacobians belong to Calculus III. The case remains a public self-assessment checklist; practice does not grade written reasoning or certify mastery. Original content was developed with substantial AI assistance. The package remains partial, unreviewed and formative-only.
