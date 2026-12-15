# Polar Coordinates, Parametric Equations, Complex Polar Form, and De Moivre's Theorem

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Polar-Cartesian Coordinate Transformations

A point $P$ in the plane has polar coordinates $(r, \theta)$, where $r$ is signed radial distance from the pole (origin) and $\theta$ is the directed angle from the polar axis (positive $x$-axis). Converting between polar and Cartesian coordinates uses

$$x = r\cos\theta, \qquad y = r\sin\theta, \qquad r^2 = x^2 + y^2, \qquad \tan\theta = \frac{y}{x}\quad(x \neq 0).$$

Unlike Cartesian coordinates, polar representations are non-unique: $(r, \theta)$, $(r, \theta + 2\pi k)$, and $(-r, \theta + \pi)$ denote the same geometric point. Polar curves such as $r = a\cos\theta$ (circles), $r = a \pm b\cos\theta$ (lima\c{c}ons), $r = a\cos(n\theta)$ (roses with $n$ petals if $n$ is odd and $2n$ petals if $n$ is even), and $r^2 = a^2\cos(2\theta)$ (lemniscates) reveal radial symmetry directly.

## 2. Parametric Curves and Projectile Parameter Elimination

A parametric curve $(x(t), y(t))$ tracks position as an explicit function of parameter $t$ (often time or angle), encoding direction and traversal speed in addition to geometric locus. Eliminating $t$—by solving $t$ from a linear coordinate or applying a Pythagorean identity $\cos^2 t + \sin^2 t = 1$—recovers the Cartesian equation while preserving the parameter-restricted domain segment. For idealized planar projectile motion $x(t) = v_{0x} t$ and $y(t) = v_{0y} t - \frac{1}{2} g t^2$ starting at $(0, 0)$, setting $y(t_{\text{land}}) = 0$ ($t_{\text{land}} > 0$) yields flight duration $t_{\text{land}} = \frac{2 v_{0y}}{g}$ and horizontal range $x(t_{\text{land}})$.

## 3. Complex Polar Form and De Moivre's Theorem

Every complex number $z = a + bi$ corresponds to modulus $r = |z| = \sqrt{a^2 + b^2}$ and argument $\theta = \arg(z)$ satisfying $z = r(\cos\theta + i\sin\theta) = r\,\operatorname{cis}\theta$. Multiplying two polar complex numbers multiplies moduli and adds arguments; dividing divides moduli and subtracts arguments. Raising $z$ to any integer power $n$ obeys **De Moivre's Theorem**:

$$z^n = r^n\bigl(\cos(n\theta) + i\sin(n\theta)\bigr).$$

Conversely, every nonzero complex number $z = r\,\operatorname{cis}\theta$ possesses exactly $n$ distinct complex $n$th roots arranged symmetrically on the circle of radius $r^{1/n}$:

$$w_k = r^{1/n}\left[\cos\!\left(\frac{\theta + 2\pi k}{n}\right) + i\sin\!\left(\frac{\theta + 2\pi k}{n}\right)\right], \qquad k = 0, 1, \dots, n - 1.$$

## 4. Worked Example: Polar Circle, Projectile Range, and De Moivre Power

Consider the polar equation $r^2 - 6r\cos\theta + 5 = 0$, projectile path $x(t) = 20 t$, $y(t) = 19.6 t - 4.9 t^2$ ($t \ge 0$), and complex number $z = 1 - \sqrt{3}\,i$.

1. **Polar circle center and radius:** Substituting $r^2 = x^2 + y^2$ and $r\cos\theta = x$ gives $x^2 - 6x + y^2 = -5$. Completing the square yields $(x - 3)^2 + y^2 = 4$, a circle centered at $(3, 0)$ of radius $R = 2$.
2. **Projectile range:** Setting $y(t) = t(19.6 - 4.9 t) = 0$ gives landing time $t_{\text{land}} = 4.00\text{ s}$ and range $x(4.00) = 80.0\text{ m}$.
3. **De Moivre power:** For $z = 1 - \sqrt{3}\,i$, $r = \sqrt{1 + 3} = 2$ and $\theta = -\pi/3$. Thus $z^6 = 2^6(\cos(-2\pi) + i\sin(-2\pi)) = 64$.

## 5. Model Assumptions and Scope Boundaries

Idealized projectile parameterizations neglect aerodynamic drag and curvature; arc-length integrals and parametric tangent vectors $dy/dx = (dy/dt)/(dx/dt)$ belong to `calculus-2`. Complex exponential notation $r e^{i\theta}$ is formally linked to power series in `calculus-2` and `differential-equations`.
