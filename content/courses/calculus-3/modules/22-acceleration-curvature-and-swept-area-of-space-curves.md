# Space curves: acceleration, curvature and swept area

The [spatial-curves lesson](07-vectors-planes-and-spatial-curves.md) parametrized a curve $\mathbf{r}(t)$, found its velocity $\mathbf{r}'(t)$ and unit tangent $\mathbf{T}$, and measured traced length with $\int \|\mathbf{r}'(t)\|\,dt$. This lesson takes the next derivative. Acceleration says how velocity changes, and it has two independent parts: one that changes the speed and one that turns the direction. The turning part defines **curvature**, a measure of how sharply the path bends that does not depend on how fast the path is traversed. A final section uses the cross product to show when a position vector sweeps out equal areas in equal times. All curves, units and numbers here are synthetic.

[MIT OCW 18.02SC Multivariable Calculus (Fall 2010), Unit 1 Part C](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/1.-vectors-and-matrices/part-c-parametric-equations-for-curves/) has sessions on velocity and acceleration, velocity and arc length, and Kepler's second law. The [Harvard Math 21a (Summer 2003) lecture plan](https://abel.math.harvard.edu/~knill/teaching/summer2003/syllabus.html) gives consecutive lectures to "curves, velocity, acceleration" and "arclength, curvature". Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Differentiate a parametrized space curve twice and split the acceleration into tangential and normal components, $a_T = d\|\mathbf{v}\|/dt$ and $a_N = \sqrt{\|\mathbf{a}\|^2 - a_T^2}$.
2. Compute curvature from $\kappa = \|\mathbf{v} \times \mathbf{a}\| / \|\mathbf{v}\|^3$ and from $a_N / \|\mathbf{v}\|^2$, interpret its reciprocal as a radius of curvature, and evaluate arc length numerically when the speed has no antiderivative.
3. Show with $\mathbf{r} \times \mathbf{v}$ that a central acceleration sweeps equal areas in equal times, and state when the argument fails.

## Acceleration of a parametrized curve

Write $\mathbf{v}(t) = \mathbf{r}'(t)$ for velocity, $\mathbf{a}(t) = \mathbf{r}''(t)$ for acceleration, $v(t) = \|\mathbf{v}(t)\|$ for speed, and $\mathbf{T}(t) = \mathbf{v}(t)/\|\mathbf{v}(t)\|$ for the unit tangent wherever $\mathbf{v}(t) \ne \mathbf{0}$. Take the synthetic space curve $\mathbf{r}(t) = (2t,\, t^2,\, t^3/3)$ with $t$ in seconds and lengths in metres:

$$
\begin{aligned}
\mathbf{v}(t) &= \mathbf{r}'(t) = (2,\, 2t,\, t^2), \\
\|\mathbf{v}(t)\|^2 &= 4 + 4t^2 + t^4 = (t^2 + 2)^2 \implies \|\mathbf{v}(t)\| = t^2 + 2\;\mathrm{m/s}, \\
\mathbf{a}(t) &= \mathbf{r}''(t) = (0,\, 2,\, 2t)\;\mathrm{m/s}^2, \\
L &= \int_0^3 \|\mathbf{v}(t)\|\,dt = \int_0^3 (t^2 + 2)\,dt = \left[\frac{t^3}{3} + 2t\right]_0^3 = 9 + 6 = 15\;\mathrm{m}.
\end{aligned}
$$

Because $\|\mathbf{v}(t)\|^2$ is a perfect square, the speed simplifies cleanly to $t^2 + 2\;\mathrm{m/s}$ with no radical remaining. At $t = 1\;\mathrm{s}$, the velocity is $\mathbf{v}(1) = (2, 2, 1)$ with speed $3\;\mathrm{m/s}$, and the acceleration is $\mathbf{a}(1) = (0, 2, 2)$ with magnitude $\|\mathbf{a}(1)\| = 2\sqrt{2} \approx 2.83\;\mathrm{m/s}^2$. Acceleration is not parallel to velocity, and the speed increases at rate $d\|\mathbf{v}\|/dt = 2t = 2\;\mathrm{m/s}^2$ at $t = 1$.

## Tangential and normal parts

Because $\mathbf{v} = \|\mathbf{v}\|\,\mathbf{T}$, applying the product rule gives

$$
\mathbf{a} = \frac{d\mathbf{v}}{dt} = \frac{d\|\mathbf{v}\|}{dt}\,\mathbf{T} + \|\mathbf{v}\|\,\frac{d\mathbf{T}}{dt}.
$$

Since $\mathbf{T} \cdot \mathbf{T} = 1$, differentiating both sides gives $2\mathbf{T} \cdot \mathbf{T}' = 0$, so $\mathbf{T}'$ is orthogonal to $\mathbf{T}$. Define **curvature** $\kappa$ as the magnitude of the rate of turning of the unit tangent per unit arc length $s$ (using $ds = \|\mathbf{v}\|\,dt$):

$$
\kappa = \left\|\frac{d\mathbf{T}}{ds}\right\| = \frac{\|\mathbf{T}'(t)\|}{\|\mathbf{v}(t)\|}.
$$

Wherever $\mathbf{T}' \ne \mathbf{0}$, let $\mathbf{N} = \mathbf{T}' / \|\mathbf{T}'\|$ denote the principal unit normal pointing toward the inside of the bend. Substituting $\mathbf{T}' = \kappa \|\mathbf{v}\|\,\mathbf{N}$ produces the tangential–normal decomposition of acceleration:

$$
\mathbf{a} = a_T\,\mathbf{T} + a_N\,\mathbf{N}, \qquad
a_T = \frac{d\|\mathbf{v}\|}{dt} = \frac{\mathbf{a} \cdot \mathbf{v}}{\|\mathbf{v}\|}, \qquad
a_N = \kappa\,\|\mathbf{v}\|^2 = \sqrt{\|\mathbf{a}\|^2 - a_T^2} \ge 0.
$$

The tangential component $a_T$ changes speed, whereas the normal component $a_N$ turns the velocity direction. Because $\mathbf{T} \perp \mathbf{N}$, the Pythagorean relation $\|\mathbf{a}\|^2 = a_T^2 + a_N^2$ yields $a_N$ without computing $\mathbf{N}$ explicitly.

For $\mathbf{r}(t) = (2t, t^2, t^3/3)$ at $t = 1$:

$$
\begin{aligned}
a_T &= \frac{\mathbf{a}(1) \cdot \mathbf{v}(1)}{\|\mathbf{v}(1)\|}
= \frac{0(2) + 2(2) + 2(1)}{3} = 2\;\mathrm{m/s}^2, \\
a_N &= \sqrt{\|\mathbf{a}(1)\|^2 - a_T^2}
= \sqrt{8 - 4} = 2\;\mathrm{m/s}^2.
\end{aligned}
$$

A particle moving at constant speed has $a_T = 0$, so its acceleration is purely normal ($\mathbf{a} \perp \mathbf{v}$). For the helix $\mathbf{r}(t) = (3\cos t, 3\sin t, 4t)$ from the previous lesson, speed is constantly $\|\mathbf{v}\| = 5\;\mathrm{m/s}$ and $\mathbf{a}(t) = (-3\cos t, -3\sin t, 0)$ has constant magnitude $a_N = \|\mathbf{a}\| = 3\;\mathrm{m/s}^2$, giving

$$
\kappa = \frac{a_N}{\|\mathbf{v}\|^2} = \frac{3}{25} = 0.12\;\mathrm{m}^{-1}.
$$

Constant speed implies zero tangential acceleration, not zero acceleration.

## Curvature two ways

From $\mathbf{v} = \|\mathbf{v}\|\,\mathbf{T}$ and $\mathbf{a} = a_T\,\mathbf{T} + a_N\,\mathbf{N}$ (with $\mathbf{T} \times \mathbf{T} = \mathbf{0}$ and $\|\mathbf{T} \times \mathbf{N}\| = 1$), taking the cross product isolates the normal part:

$$
\mathbf{v} \times \mathbf{a} = \|\mathbf{v}\|\,a_N\,(\mathbf{T} \times \mathbf{N})
\implies \|\mathbf{v} \times \mathbf{a}\| = \|\mathbf{v}\|\,a_N = \kappa\,\|\mathbf{v}\|^3
\implies \kappa = \frac{\|\mathbf{v} \times \mathbf{a}\|}{\|\mathbf{v}\|^3}.
$$

At $t = 1$ on $\mathbf{r}(t) = (2t, t^2, t^3/3)$, both formulas agree:

$$
\begin{aligned}
\mathbf{v}(1) \times \mathbf{a}(1) &= (2, 2, 1) \times (0, 2, 2) = (2, -4, 4), \qquad
\|\mathbf{v}(1) \times \mathbf{a}(1)\| = \sqrt{4 + 16 + 16} = 6, \\
\kappa &= \frac{6}{3^3} = \frac{6}{27} = \frac{2}{9} \approx 0.222\;\mathrm{m}^{-1}, \qquad
\rho = \frac{1}{\kappa} = \frac{9}{2} = 4.5\;\mathrm{m}.
\end{aligned}
$$

The reciprocal $\rho = 1/\kappa = 4.5\;\mathrm{m}$ is the **radius of curvature**, the radius of the osculating circle that best matches the curve at that point.

Two geometric properties follow immediately. First, curvature is intrinsic to the geometric path: traversing the same curve twice as fast doubles $\|\mathbf{v}\|$, quadruples $a_N$, and leaves $\kappa = \|d\mathbf{T}/ds\|$ unchanged. Second, a circle of radius $R$ has constant curvature $\kappa = 1/R$, so $a_N = \|\mathbf{v}\|^2 / R$, recovering the centripetal acceleration from the [vector-kinematics lesson](../../physics-mechanics/modules/07-vector-kinematics-frames-and-constraints.md) in the Mechanics course. For a synthetic ring-shaped channel of radius $R = 0.5\;\mathrm{m}$ carrying fluid at $\|\mathbf{v}\| = 2\;\mathrm{m/s}$, $a_N = 4 / 0.5 = 8\;\mathrm{m/s}^2$ directed toward the center. A straight line has $\kappa = 0$.

## When arc length has no closed form

Traced length $s = \int \|\mathbf{v}(t)\|\,dt$ exists for every smooth curve, yet $\|\mathbf{v}(t)\|$ often lacks an elementary antiderivative. For the planar ellipse $\mathbf{r}(t) = (4\cos t,\, 3\sin t,\, 0)$ (semi-axes $a = 4\;\mathrm{m}$ and $b = 3\;\mathrm{m}$), the speed is $\|\mathbf{v}(t)\| = \sqrt{16\sin^2 t + 9\cos^2 t}$, and its perimeter is a complete elliptic integral of the second kind:

$$
P = 4 \int_0^{\pi/2} \sqrt{16\sin^2 t + 9\cos^2 t}\,dt \approx \mathbf{22.10\;\mathrm{m}}
$$

(computed by composite Simpson's rule with $4000$ panels). Two independent checks bound and confirm this value:
- Inscribed and circumscribed circles ($r = 3$ and $r = 4$) give $2\pi(3) \approx 18.85\;\mathrm{m} < P < 2\pi(4) \approx 25.13\;\mathrm{m}$.
- Ramanujan's closed approximation $\pi\bigl(3(a + b) - \sqrt{(3a + b)(a + 3b)}\bigr)$ with $a = 4, b = 3$ also gives $22.10\;\mathrm{m}$.

For curvature on the same ellipse, $\mathbf{v}(t) = (-4\sin t,\, 3\cos t,\, 0)$ and $\mathbf{a}(t) = (-4\cos t,\, -3\sin t,\, 0)$ give $(\mathbf{v} \times \mathbf{a})_z = 12\sin^2 t + 12\cos^2 t = 12$ identically, so

$$
\kappa(t) = \frac{12}{\left(16\sin^2 t + 9\cos^2 t\right)^{3/2}}.
$$

Evaluating at the endpoints of the long and short axes:

$$
\begin{aligned}
\text{Long axis } (4, 0)\; (t = 0): &\quad \kappa(0) = \frac{12}{27} = \frac{4}{9} \approx 0.444\;\mathrm{m}^{-1}, \qquad \rho(0) = 2.25\;\mathrm{m}, \\
\text{Short axis } (0, 3)\; (t = \pi/2): &\quad \kappa(\pi/2) = \frac{12}{64} = \frac{3}{16} = 0.1875\;\mathrm{m}^{-1}, \qquad \rho(\pi/2) \approx 5.33\;\mathrm{m}.
\end{aligned}
$$

The ellipse bends most sharply at the ends of its major axis.

## Central acceleration and swept area

Differentiating the cross product $\mathbf{r} \times \mathbf{v}$ by the product rule eliminates $\mathbf{v} \times \mathbf{v} = \mathbf{0}$:

$$
\frac{d}{dt}\bigl(\mathbf{r} \times \mathbf{v}\bigr) = \mathbf{v} \times \mathbf{v} + \mathbf{r} \times \mathbf{a} = \mathbf{r} \times \mathbf{a}.
$$

If the acceleration is **central** (always parallel to $\mathbf{r}$), then $\mathbf{r} \times \mathbf{a} = \mathbf{0}$, so $\mathbf{r} \times \mathbf{v}$ is a constant vector. In an infinitesimal interval $dt$, the position vector sweeps out a thin triangle spanned by $\mathbf{r}$ and $\mathbf{v}\,dt$ of area $dA = \tfrac{1}{2}\|\mathbf{r} \times \mathbf{v}\|\,dt$, giving a constant **areal speed** (Kepler's second law):

$$
\frac{dA}{dt} = \frac{1}{2}\|\mathbf{r} \times \mathbf{v}\| = \text{constant}.
$$

Take the harmonic elliptical orbit $\mathbf{r}(t) = (4\cos 2t,\, 3\sin 2t,\, 0)$, which satisfies $\mathbf{a}(t) = -4\,\mathbf{r}(t)$ (strictly central):

$$
\begin{aligned}
\mathbf{v}(t) &= (-8\sin 2t,\, 6\cos 2t,\, 0), \\
\mathbf{r}(t) \times \mathbf{v}(t) &= \bigl(0,\; 0,\; 24\cos^2(2t) + 24\sin^2(2t)\bigr) = (0, 0, 24), \\
\frac{dA}{dt} &= \frac{1}{2}\|(0, 0, 24)\| = 12\;\mathrm{m}^2/\mathrm{s}.
\end{aligned}
$$

As an independent check, the ellipse has total area $\pi a b = \pi(4)(3) = 12\pi\;\mathrm{m}^2$ and is traversed once in period $T = \pi\;\mathrm{s}$, giving average areal speed $12\pi / \pi = 12\;\mathrm{m}^2/\mathrm{s}$.

The proof requires $\mathbf{a}$ to be parallel to $\mathbf{r}$ measured from the *same* origin. It makes no restriction on the magnitude of $\mathbf{a}$, but any transverse acceleration component perpendicular to $\mathbf{r}$ gives $\mathbf{r} \times \mathbf{a} \ne \mathbf{0}$ and changes the areal speed.

## Common mistakes

- Treating constant speed ($a_T = 0$) as zero acceleration ($\mathbf{a} = \mathbf{0}$).
- Equating the entire acceleration magnitude $\|\mathbf{a}\|$ with the centripetal/normal component $a_N$ instead of computing $a_N = \sqrt{\|\mathbf{a}\|^2 - a_T^2}$.
- Dividing $\|\mathbf{v} \times \mathbf{a}\|$ by $\|\mathbf{v}\|$ or $\|\mathbf{v}\|^2$ instead of $\|\mathbf{v}\|^3$, which produces incorrect units for $\kappa$.
- Assuming a faster traversal of the same geometric curve increases its curvature $\kappa$.
- Applying $a_N = \|\mathbf{v}\|^2 / R$ on a curve with varying curvature without using the local radius of curvature $\rho = 1/\kappa$ at that point.
- Applying Kepler's swept-area theorem about a reference point that is not the center of acceleration.

## Worked example

**Problem.** A point on the rim of a synthetic wheel of radius $R = 0.3\;\mathrm{m}$, rolling without slipping at $1\;\mathrm{rad/s}$, traces the cycloid $\mathbf{r}(t) = R(t - \sin t,\, 1 - \cos t,\, 0)$ with $t$ in seconds. Find the length of one arch ($0 \le t \le 2\pi$), then find the speed, $a_T$, $a_N$, curvature $\kappa$ and radius of curvature $\rho$ at $t = \pi/2$ and at the top of the arch $t = \pi$.

**Step 1 (velocity and speed).** Differentiating componentwise and applying the half-angle identity $1 - \cos t = 2\sin^2(t/2)$:

$$
\begin{aligned}
\mathbf{v}(t) &= R(1 - \cos t,\, \sin t,\, 0), \\
\|\mathbf{v}(t)\|^2 &= R^2\bigl((1 - \cos t)^2 + \sin^2 t\bigr) = R^2(2 - 2\cos t) = 4R^2 \sin^2\!\left(\frac{t}{2}\right), \\
\|\mathbf{v}(t)\| &= 2R\sin\!\left(\frac{t}{2}\right) \qquad (0 \le t \le 2\pi).
\end{aligned}
$$

**Step 2 (arch length).** Integrating the speed over one revolution:

$$
L = \int_0^{2\pi} 2R\sin\!\left(\frac{t}{2}\right) dt
= \left[-4R\cos\!\left(\frac{t}{2}\right)\right]_0^{2\pi}
= 8R = 2.4\;\mathrm{m}.
$$

**Step 3 (acceleration).** Differentiating $\mathbf{v}(t)$ gives $\mathbf{a}(t) = R(\sin t,\, \cos t,\, 0)$, so $\|\mathbf{a}(t)\| = R = 0.3\;\mathrm{m/s}^2$ at every instant.

**Step 4 (evaluation at $t = \pi/2$).** Using $R = 0.3\;\mathrm{m}$:

$$
\begin{aligned}
\|\mathbf{v}(\pi/2)\| &= 2R\sin\!\left(\frac{\pi}{4}\right) \approx 0.424\;\mathrm{m/s}, \\
a_T &= \frac{d\|\mathbf{v}\|}{dt} = R\cos\!\left(\frac{t}{2}\right) \approx 0.212\;\mathrm{m/s}^2, \\
a_N &= \sqrt{R^2 - a_T^2} = R\sin\!\left(\frac{t}{2}\right) \approx 0.212\;\mathrm{m/s}^2, \\
\kappa &= \frac{a_N}{\|\mathbf{v}\|^2} = \frac{0.2121}{0.18} \approx 1.18\;\mathrm{m}^{-1}, \qquad
\rho = \frac{1}{\kappa} \approx 0.849\;\mathrm{m}.
\end{aligned}
$$

**Step 5 (top of the arch, $t = \pi$).** Here speed reaches its maximum $2R = 0.6\;\mathrm{m/s}$ (twice the hub speed), so $a_T = 0$:

$$
a_N = \|\mathbf{a}\| = 0.3\;\mathrm{m/s}^2, \qquad
\kappa = \frac{0.3}{0.36} \approx 0.833\;\mathrm{m}^{-1}, \qquad
\rho = \frac{1}{\kappa} = 4R = 1.2\;\mathrm{m}.
$$

**Step 6 (general formula check).** Across $0 < t < 2\pi$, $\rho(t) = \|\mathbf{v}\|^3 / \|\mathbf{v} \times \mathbf{a}\| = 4R\sin(t/2)$, confirming $0.849\;\mathrm{m}$ at $t = \pi/2$ and $1.2\;\mathrm{m}$ at $t = \pi$. As $t \to 0^+$ or $t \to 2\pi^-$ (where the rim meets the ground), both $\|\mathbf{v}\|$ and $\rho$ tend to zero: the curve has a cusp where $\mathbf{T}$ is undefined because $\mathbf{v} = \mathbf{0}$.

## Limits of this lesson

All curves, wheels, channels and orbits are synthetic mathematical models. The results assume smooth regular curves with $\mathbf{v} \ne \mathbf{0}$, so curvature is not defined at a cusp. Torsion and the full Frenet–Serret moving frame are not developed, and the swept-area result is a statement about $\mathbf{r} \times \mathbf{a} = \mathbf{0}$, not about any particular force law, orbit or vehicle. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
