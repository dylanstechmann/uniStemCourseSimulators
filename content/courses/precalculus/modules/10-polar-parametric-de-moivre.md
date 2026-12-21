# Polar Coordinates, Parametric Equations, Complex Polar Form, and De Moivre's Theorem

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Polar-Cartesian Coordinate Geometry and Curve Families

A planar point $P$ is represented in **polar coordinates** $(r, \theta)$ by a signed radial coordinate $r \in \mathbb{R}$ and directed polar angle $\theta$ measured counterclockwise from the positive $x$-axis (polar axis). Right-triangle geometry relates polar and Cartesian coordinates via

$$x = r\cos\theta, \qquad y = r\sin\theta, \qquad r^2 = x^2 + y^2, \qquad \tan\theta = \frac{y}{x} \quad (x \neq 0).$$

Unlike Cartesian pairs, polar coordinates are infinitely non-unique: $(r, \theta)$, $(r, \theta + 2\pi k)$, and $(-r, \theta + (2k + 1)\pi)$ ($k \in \mathbb{Z}$) all represent the identical geometric point, and the pole $(0, \theta)$ is independent of $\theta$.

### 1.1 First-Principles Derivation of Polar Circles, Limaçons, and Rose Petal Parity

- **Off-origin circles:** Multiplying $r = 2a\cos\theta + 2b\sin\theta$ through by $r$ yields $r^2 = 2a(r\cos\theta) + 2b(r\sin\theta) \iff x^2 + y^2 - 2ax - 2by = 0$. Completing the square proves the exact circle $(x - a)^2 + (y - b)^2 = a^2 + b^2$ centered at $(a, b)$ passing through the origin.
- **Limaçons $r = a \pm b\cos\theta$ ($a, b > 0$):** Setting $r = 0$ solves $\cos\theta = \mp a/b$. Real solutions exist iff $a/b \le 1$: when $a/b < 1$, $r$ changes sign twice per revolution, tracing an **inner loop**; at $a/b = 1$, $r$ touches zero once at a sharp cusp (**cardioid**); for $1 < a/b < 2$, the curve is dimpled; for $a/b \ge 2$, the curve is strictly convex.
- **Polar rose petal count ($r = a\cos(n\theta)$ or $a\sin(n\theta)$, integer $n \ge 1$):** Each half-wave lobe of $\cos(n\theta)$ between adjacent zeros spans angular width $\pi/n$, producing $2n$ lobes over $\theta \in [0, 2\pi)$. Testing the half-turn reflection identity $(r(\theta + \pi), \theta + \pi) = (-r(\theta + \pi), \theta)$ yields

$$r(\theta + \pi) = a\cos(n\theta + n\pi) = (-1)^n a\cos(n\theta) = (-1)^n r(\theta).$$

When $n$ is **odd**, $r(\theta + \pi) = -r(\theta)$, so $\theta \in [\pi, 2\pi)$ retraces the exact same $n$ petals drawn on $[0, \pi)$ (**$n$ distinct petals**). When $n$ is **even**, $r(\theta + \pi) = +r(\theta)$, placing the second half-revolution on distinct rays opposite the first (**$2n$ distinct petals**).

## 2. First-Principles Derivation: Parametric Trajectories and Parameter Elimination

A parametric curve $\bigl(x(t), y(t)\bigr)$ ($t \in I$) specifies both spatial path and traversal timing/orientation. Eliminating $t$ recovers the Cartesian locus while strictly preserving the $t$-induced range restrictions on $x$ and $y$.

Consider an idealized planar projectile launched from $(0, 0)$ at speed $v_0 > 0$ and elevation angle $\alpha \in (0, \pi/2)$, with constant horizontal velocity $v_{0x} = v_0\cos\alpha$ and vertical launch velocity $v_{0y} = v_0\sin\alpha$ under uniform gravity $g > 0$:

$$x(t) = (v_0\cos\alpha)\,t, \qquad y(t) = (v_0\sin\alpha)\,t - \frac{1}{2} g t^2 \qquad (t \ge 0).$$

Solving $t = \frac{x}{v_0\cos\alpha}$ from the horizontal equation and substituting into $y(t)$ eliminates $t$ cleanly into an exact downward-opening parabola:

$$y(x) = x\tan\alpha - \frac{g}{2 v_0^2 \cos^2\alpha}\,x^2.$$

Setting $y(t_{\text{land}}) = t_{\text{land}}\!\left(v_{0y} - \frac{1}{2}g t_{\text{land}}\right) = 0$ ($t_{\text{land}} > 0$) yields flight time, horizontal range (using $2\sin\alpha\cos\alpha = \sin(2\alpha)$), and parabolic apex height:

$$t_{\text{land}} = \frac{2 v_{0y}}{g} = \frac{2 v_0\sin\alpha}{g}, \qquad R_{\text{range}} = x(t_{\text{land}}) = \frac{2 v_{0x} v_{0y}}{g} = \frac{v_0^2\sin(2\alpha)}{g}, \qquad H_{\max} = \frac{v_{0y}^2}{2g} = \frac{v_0^2\sin^2\alpha}{2g}.$$

Because $\sin(2\alpha) \le 1$ attains its unique maximum at $2\alpha = \pi/2$, level-ground range is maximized at $\alpha = \pi/4$ ($45^\circ$), and complementary launch angles $\alpha$ and $\frac{\pi}{2} - \alpha$ achieve identical horizontal ranges because $\sin(2(\frac{\pi}{2} - \alpha)) = \sin(\pi - 2\alpha) = \sin(2\alpha)$.

## 3. First-Principles Derivation: Complex Polar Form, De Moivre's Theorem, and $n$-th Roots

Every complex number $z = a + bi \in \mathbb{C}$ identifies with the planar vector $(a, b)$ of **modulus** $r = |z| = \sqrt{a^2 + b^2} \ge 0$ and **argument** $\theta = \arg(z)$ satisfying $a = r\cos\theta$, $b = r\sin\theta$:

$$z = r(\cos\theta + i\sin\theta) \equiv r\,\operatorname{cis}\theta.$$

### 3.1 Polar Multiplication, Division, and Inductive Proof of De Moivre's Theorem

Multiply $z_1 = r_1(\cos\theta_1 + i\sin\theta_1)$ by $z_2 = r_2(\cos\theta_2 + i\sin\theta_2)$ using $i^2 = -1$ and the angle-sum identities from Module 6:

$$z_1 z_2 = r_1 r_2\bigl[(\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2) + i(\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2)\bigr] = r_1 r_2\,\operatorname{cis}(\theta_1 + \theta_2).$$

Thus complex multiplication **multiplies moduli and adds arguments** (a rotation-dilation in $\mathbb{R}^2$). Setting $z_2 = r^{-1}\operatorname{cis}(-\theta)$ gives $z \cdot z_2 = 1\,\operatorname{cis}(0) = 1$, proving $z^{-1} = r^{-1}\operatorname{cis}(-\theta)$ and $z_1 / z_2 = (r_1/r_2)\operatorname{cis}(\theta_1 - \theta_2)$ for $z_2 \neq 0$.

**Proof of De Moivre's Theorem ($z^n = r^n\operatorname{cis}(n\theta)$ for all $n \in \mathbb{Z}$).**
- *Base case ($n = 0, 1$):* $z^0 = 1 = r^0\operatorname{cis}(0)$ and $z^1 = r\operatorname{cis}(\theta)$.
- *Inductive step ($n \ge 1$):* Assume $z^m = r^m\operatorname{cis}(m\theta)$. Multiplying by $z = r\operatorname{cis}\theta$ via the polar product rule gives $z^{m+1} = z^m z = r^{m+1}\operatorname{cis}(m\theta + \theta) = r^{m+1}\operatorname{cis}((m + 1)\theta)$.
- *Negative integers ($n = -k < 0$):* For $z \neq 0$, $z^{-k} = (z^{-1})^k = \bigl(r^{-1}\operatorname{cis}(-\theta)\bigr)^k = r^{-k}\operatorname{cis}(-k\theta)$. $\blacksquare$

### 3.2 Complete Characterization of Complex $n$-th Roots

To solve $w^n = z = r\operatorname{cis}\theta$ ($r > 0$, integer $n \ge 1$) for $w = \rho\operatorname{cis}\phi$ ($\rho > 0$), apply De Moivre's Theorem:

$$\rho^n \operatorname{cis}(n\phi) = r\operatorname{cis}\theta \iff \rho^n = r \quad \text{and} \quad n\phi = \theta + 2\pi k \;\; (k \in \mathbb{Z}).$$

Taking the unique positive real $n$-th root $\rho = r^{1/n}$ and dividing the angle congruence by $n$ yields **exactly $n$ distinct roots** (for $k = 0, 1, \dots, n - 1$, since $k = n$ shifts $\phi$ by $2\pi$ and repeats $w_0$):

$$w_k = r^{1/n}\left[\cos\!\left(\frac{\theta + 2\pi k}{n}\right) + i\sin\!\left(\frac{\theta + 2\pi k}{n}\right)\right], \qquad k = 0, 1, \dots, n - 1.$$

Geometrically, the $n$ roots form the vertices of a **regular $n$-gon** inscribed in the circle of radius $r^{1/n}$ with uniform angular spacing $\frac{2\pi}{n}$. Furthermore, writing $w_k = w_0 \zeta^k$ where $\zeta = \operatorname{cis}(2\pi/n) \neq 1$ ($n \ge 2$) proves that all $n$ roots sum identically to zero by the geometric sum identity:

$$\sum_{k=0}^{n-1} w_k = w_0 \sum_{k=0}^{n-1} \zeta^k = w_0\,\frac{1 - \zeta^n}{1 - \zeta} = w_0\,\frac{1 - 1}{1 - \zeta} = 0.$$

## 4. Quantitative Scaling and Regime Comparison

| Representation / Polar Family | Governing Equation | Key Geometric Invariant | Computational Advantage | Limitations / Degeneracies |
| --- | --- | --- | --- | --- |
| Polar circle | $r = 2a\cos\theta + 2b\sin\theta$ | Center $(a, b)$, radius $\sqrt{a^2+b^2}$ | Traced once over $\theta \in [0, \pi)$ | Passes through pole; non-unique pole angle |
| Limaçon | $r = a \pm b\cos\theta$ ($a, b > 0$) | Ratio $a/b$: loop ($<1$), cardioid ($=1$), dimpled ($<2$), convex ($\ge 2$) | Simple radial modulation | Inner loop traced with $r < 0$ |
| Polar rose | $r = a\cos(n\theta)$ ($n \in \mathbb{Z}^+$) | $n$ petals ($n$ odd) vs. $2n$ petals ($n$ even) | Reveals $n$-fold rotational symmetry | Overlapping pole visits at every $\cos(n\theta) = 0$ |
| Parametric trajectory | $(x(t), y(t))$, $t \in [t_0, t_1]$ | Direction of traversal + restricted segment | Tracks velocity and time explicitly | Eliminating $t$ can discard domain bounds |
| Complex Cartesian $a + bi$ | Rectangular $(a, b)$ | Linear real/imaginary components | Instant addition and subtraction | Slow high-degree powers $(a + bi)^n$ and roots |
| Complex polar $r\operatorname{cis}\theta$ | Modulus $r$, argument $\theta$ | Rotation-dilation group action | Instant $z^n$, $z_1/z_2$, and all $n$ roots | Addition requires converting back to $a + bi$ |

## 5. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Missing polar intersections at the pole or negative $r$:** Setting $r_1(\theta) = r_2(\theta)$ locates only intersections occurring at the *same* $(r, \theta)$ pair. Two curves can cross at the origin at *different* angles ($\theta_1 \neq \theta_2$) or cross at a point where one curve uses $(r, \theta)$ and the other uses $(-r, \theta + \pi)$; always test the pole $r = 0$ and negated-radius equations separately.
2. **Quadrant error in $\arg(z)$ via raw $\arctan(b/a)$:** For $z = -1 + \sqrt{3}\,i$ (Quadrant II), $\arctan(-\sqrt{3}) = -\pi/3$ lies in Quadrant IV ($180^\circ$ wrong!). Always add $\pi$ whenever $a < 0$ (or use quadrant signs of both $a = r\cos\theta$ and $b = r\sin\theta$).
3. **Discarding parameter-domain restrictions upon eliminating $t$:** For $x(t) = \cos^2 t$ and $y(t) = 2\cos^2 t + 1$, eliminating $\cos^2 t$ produces the line $y = 2x + 1$, yet the parametric curve traces only the bounded segment $0 \le x \le 1$, oscillating back and forth forever.
4. **Reporting only the principal complex root ($k = 0$):** Solving $w^4 = 16$ over $\mathbb{C}$ by taking $16^{1/4} = 2$ omits $-2, +2i, -2i$; every nonzero complex number has $n$ distinct $n$-th roots spaced by $2\pi/n$.
5. **Argument branch-cut jump across the negative real axis:** Using principal argument $\operatorname{Arg}(z) \in (-\pi, \pi]$ jumps discontinuously by $2\pi$ as $z$ crosses the negative real axis; tracking continuous angle sweeps requires unwrapping $\theta \pmod{2\pi}$.

## 6. Worked Example: Polar Circle, Projectile Range, and De Moivre Power & Roots

Consider the polar curve $r^2 - 6r\cos\theta + 5 = 0$, projectile path $x(t) = 20 t$, $y(t) = 19.6 t - 4.9 t^2$ ($t \ge 0$), and complex number $z = 1 - \sqrt{3}\,i$.

1. **Polar circle center and radius:** Substituting $r^2 = x^2 + y^2$ and $r\cos\theta = x$ yields $x^2 - 6x + y^2 = -5$. Completing the square adds $9$ to both sides: $(x - 3)^2 + y^2 = 4$, identifying a circle centered at $(3, 0)$ with radius $R = 2$.
2. **Projectile flight time and horizontal range:** Setting $y(t) = t(19.6 - 4.9 t) = 0$ gives launch $t = 0$ and landing $t_{\text{land}} = 19.6 / 4.9 = 4.00\text{ s}$, yielding horizontal range $x(4.00) = 20(4.00) = 80.0\text{ m}$ and Cartesian parabola $y = 0.98 x - 0.01225 x^2$ on $x \in [0, 80.0]$.
3. **De Moivre power and cube roots:** For $z = 1 - \sqrt{3}\,i$ (Quadrant IV), modulus $r = \sqrt{1 + 3} = 2$ and argument $\theta = -\pi/3$ (or $5\pi/3$). By De Moivre's Theorem, $z^6 = 2^6\operatorname{cis}(-2\pi) = 64(1 + 0i) = 64$. Meanwhile, the three cube roots of $w = -8 = 8\operatorname{cis}(\pi)$ sit on radius $8^{1/3} = 2$ at angles $\pi/3, \pi, 5\pi/3$, namely $1 + \sqrt{3}\,i$, $-2$, and $1 - \sqrt{3}\,i$, whose sum is $(1 - 2 + 1) + (\sqrt{3} - \sqrt{3})i = 0$.

## 7. Model Assumptions and Scope Boundaries

Idealized projectile parameterizations neglect aerodynamic drag, wind shear, and planetary curvature. Polar area integrals $\frac{1}{2}\int r^2\,d\theta$, parametric slopes $dy/dx = (dy/dt)/(dx/dt)$, arc-length integrals, and Euler's exponential power-series identity $e^{i\theta} = \cos\theta + i\sin\theta$ belong to `calculus-2` and `differential-equations`.
