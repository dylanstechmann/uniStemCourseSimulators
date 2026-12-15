# Radian Measure, Unit-Circle Trigonometry, Reference Angles, and Arc-Sector Kinematics

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Radian Measure, Arc Length, Sector Area, and Angular Speed

One radian is the central angle subtending an arc equal in length to the circle's radius $r$. Because a full revolution has circumference $2\pi r$, $2\pi\text{ rad} = 360^\circ$, giving conversion factors $\frac{\pi}{180^\circ}$ (degrees to radians) and $\frac{180^\circ}{\pi}$ (radians to degrees). Whenever $\theta$ is expressed in radians:

$$s = r\theta, \qquad A_{\text{sector}} = \frac{1}{2} r^2 \theta, \qquad v = r\omega,$$

where $s$ is arc length, $A_{\text{sector}}$ is sector area, $\omega = \frac{\Delta \theta}{\Delta t}$ is angular speed in $\text{rad/s}$, and $v$ is tangential linear speed. Converting revolutions per minute ($\text{rpm}$) to $\text{rad/s}$ multiplies by $\frac{2\pi}{60}$.

## 2. Unit-Circle Definitions, Parity, and Reference Angles

For any real angle $\theta$ measured counterclockwise from the positive $x$-axis, let $(x, y)$ be the terminal point on the unit circle $x^2 + y^2 = 1$. Then $\cos\theta = x$, $\sin\theta = y$, and whenever denominators are nonzero:

$$\tan\theta = \frac{y}{x}, \qquad \cot\theta = \frac{x}{y}, \qquad \sec\theta = \frac{1}{x}, \qquad \csc\theta = \frac{1}{y}.$$

Symmetry across the coordinate axes yields even/odd parity ($\cos(-\theta) = \cos\theta$, $\sin(-\theta) = -\sin\theta$) and $2\pi$-periodicity for sine, cosine, secant, and cosecant ($\pi$-periodicity for tangent and cotangent). Any non-quadrantal angle $\theta$ has a unique acute **reference angle** $\theta_{\text{ref}} \in (0, \pi/2)$ between its terminal ray and the nearest $x$-axis ray; the magnitude of each trigonometric ratio equals its value at $\theta_{\text{ref}}$, while the sign is fixed by the quadrant of $(x, y)$.

## 3. Fundamental Pythagorean Identities and Right Triangles

Because $x^2 + y^2 = 1$ on the unit circle, three Pythagorean identities hold across all domain angles:
$$\sin^2\theta + \cos^2\theta = 1, \qquad 1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \csc^2\theta.$$
Given one trigonometric value and the quadrant of $\theta$, these identities determine the remaining five exact values without approximate inverse-trigonometric rounding. For acute angles $0 < \theta < \pi/2$, unit-circle ratios coincide with right-triangle ratios (opposite/hypotenuse, adjacent/hypotenuse, opposite/adjacent).

## 4. Worked Example: Linear Speed, Sector Area, and Quadrant Ratios

Consider a pulley of radius $r = 0.50\text{ m}$ spinning at $120\text{ rpm}$, a circular sector of radius $10.0\text{ cm}$ with central angle $\frac{2\pi}{3}\text{ rad}$, and an angle $\theta$ in Quadrant III with $\cos\theta = -\frac{8}{17}$.

1. **Angular and linear speed:** $\omega = 120 \times \frac{2\pi}{60} = 4\pi\text{ rad/s}$, so $v = 0.50 \times 4\pi = 2\pi \approx 6.2832\text{ m/s}$.
2. **Sector area:** $A = \frac{1}{2}(10.0)^2 \left(\frac{2\pi}{3}\right) = \frac{100\pi}{3} \approx 104.72\text{ cm}^2$.
3. **Quadrant III evaluation:** Since $\sin\theta < 0$ in Quadrant III, $\sin\theta = -\sqrt{1 - (-8/17)^2} = -\frac{15}{17}$, giving $\tan\theta = \frac{-15/17}{-8/17} = \frac{15}{8}$ and $\csc\theta = -\frac{17}{15}$.

## 5. Model Assumptions and Scope Boundaries

All arc, sector, and rigid-wheel formulas above assume constant angular speed and rigid circular geometry in radians; degree inputs inserted directly into $s = r\theta$ produce erroneous results by a factor of $180/\pi$. Trigonometric limits and derivatives belong to `calculus-1`.
