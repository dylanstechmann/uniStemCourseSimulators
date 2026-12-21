# Radian Measure, Unit-Circle Trigonometry, Reference Angles, and Arc-Sector Kinematics

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Radian Geometry: Arc Length, Sector Area, Segment Area, and Angular Kinematics

One **radian** is the dimensionless central angle subtending an arc of length equal to the circle's radius $r$. Because a full circle of radius $r$ has circumference $2\pi r$ and total area $\pi r^2$, a complete revolution measures $2\pi\text{ rad} = 360^\circ$, establishing exact conversion factors $\frac{\pi}{180^\circ}$ (degrees to radians) and $\frac{180^\circ}{\pi}$ (radians to degrees).

Proportionality of a circular wedge spanning central angle $\theta$ (in radians) to a full circle $2\pi$ derives the fundamental arc-sector relations immediately:

$$\frac{s}{2\pi r} = \frac{\theta}{2\pi} \implies s = r\theta, \qquad \frac{A_{\text{sector}}}{\pi r^2} = \frac{\theta}{2\pi} \implies A_{\text{sector}} = \frac{1}{2} r^2 \theta.$$

Subtracting the enclosed isosceles triangle of side lengths $r, r$ and included angle $\theta$ (whose area is $\frac{1}{2} r^2 \sin\theta$) from the circular sector yields the exact **minor circular segment area** for $0 \le \theta \le \pi$:

$$A_{\text{seg}} = A_{\text{sector}} - A_{\triangle} = \frac{1}{2} r^2 (\theta - \sin\theta).$$

Dividing arc displacement $\Delta s = r\,\Delta\theta$ by elapsed time $\Delta t$ links constant angular speed $\omega = \frac{\Delta\theta}{\Delta t}$ (in $\text{rad/s}$) to tangential linear speed $v = r\omega$. Converting rotational speed from revolutions per minute ($\text{rpm}$) into $\text{rad/s}$ multiplies by $\frac{2\pi}{60} = \frac{\pi}{30}$.

## 2. First-Principles Derivations: Unit-Circle Ratios, Exact Special Angles, and Angle-Addition Proof

### 2.1 Unit-Circle Definitions, Parity, and Exact Special Triangles

For any directed real angle $\theta$ measured counterclockwise from the positive $x$-axis, let $P(\theta) = (x, y)$ be the unique intersection of the terminal ray with the unit circle $x^2 + y^2 = 1$. Defining $\cos\theta = x$ and $\sin\theta = y$ determines all six trigonometric functions wherever denominators are nonzero:

$$\tan\theta = \frac{\sin\theta}{\cos\theta} = \frac{y}{x}, \qquad \cot\theta = \frac{\cos\theta}{\sin\theta} = \frac{x}{y}, \qquad \sec\theta = \frac{1}{\cos\theta} = \frac{1}{x}, \qquad \csc\theta = \frac{1}{\sin\theta} = \frac{1}{y}.$$

Exact coordinates at special acute angles follow from elementary Euclidean triangles without approximation:
- **Angle $\pi/4$ ($45^\circ$):** A right isosceles triangle with legs $1, 1$ and hypotenuse $\sqrt{2}$ gives $\cos(\pi/4) = \sin(\pi/4) = \frac{\sqrt{2}}{2}$.
- **Angles $\pi/6$ ($30^\circ$) and $\pi/3$ ($60^\circ$):** Bisecting an equilateral triangle of side $2$ produces a $30^\circ\text{--}60^\circ\text{--}90^\circ$ triangle with legs $1, \sqrt{3}$ and hypotenuse $2$, yielding $\sin(\pi/6) = \cos(\pi/3) = \frac{1}{2}$ and $\cos(\pi/6) = \sin(\pi/3) = \frac{\sqrt{3}}{2}$.

Reflection across the $x$-axis maps $P(\theta) = (x, y)$ to $P(-\theta) = (x, -y)$, proving **even parity** of cosine and secant ($\cos(-\theta) = \cos\theta$) and **odd parity** of sine, tangent, cotangent, and cosecant ($\sin(-\theta) = -\sin\theta$, $\tan(-\theta) = -\tan\theta$). Reflection across the diagonal $y = x$ swaps $x \leftrightarrow y$ and maps $\theta$ to $\frac{\pi}{2} - \theta$, proving the **cofunction identities** $\cos(\frac{\pi}{2} - \theta) = \sin\theta$ and $\sin(\frac{\pi}{2} - \theta) = \cos\theta$. For any non-quadrantal angle $\theta$, the acute **reference angle** $\theta_{\text{ref}} \in (0, \pi/2)$ between the terminal ray and the nearest $x$-axis ray fixes every trigonometric magnitude, while quadrant signs follow directly from the signs of $(x, y)$.

### 2.2 Fundamental Pythagorean Identities

Because every terminal point $(x, y) = (\cos\theta, \sin\theta)$ satisfies $x^2 + y^2 = 1$, dividing successively by $\cos^2\theta \neq 0$ and $\sin^2\theta \neq 0$ derives the complete Pythagorean trio:

$$\sin^2\theta + \cos^2\theta = 1, \qquad 1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \csc^2\theta.$$

Given one exact ratio and the quadrant of $\theta$, these identities recover all five remaining ratios exactly, avoiding decimal rounding from inverse trigonometric buttons.

### 2.3 Geometric First-Principles Proof of the Cosine and Sine Angle-Addition Identities

Unit-circle rotational invariance derives the exact angle-difference formula for $\cos(\alpha - \beta)$ in four algebraic lines. Place points $A = (\cos\alpha, \sin\alpha)$ and $B = (\cos\beta, \sin\beta)$ on the unit circle, enclosing central angle $\alpha - \beta$. Rotating both points clockwise by $\beta$ carries $B$ to $B' = (1, 0)$ and $A$ to $A' = (\cos(\alpha - \beta), \sin(\alpha - \beta))$ without altering Euclidean chord length $\|AB\| = \|A'B'\|$. Equating squared chord lengths gives

$$(\cos\alpha - \cos\beta)^2 + (\sin\alpha - \sin\beta)^2 = \bigl(\cos(\alpha - \beta) - 1\bigr)^2 + \sin^2(\alpha - \beta).$$

Expanding both sides and applying $\cos^2 u + \sin^2 u = 1$ three times simplifies the left side to $2 - 2(\cos\alpha\cos\beta + \sin\alpha\sin\beta)$ and the right side to $2 - 2\cos(\alpha - \beta)$. Canceling $2$ and dividing by $-2$ proves

$$\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta.$$

Replacing $\beta$ by $-\beta$ and applying even/odd parity yields $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$. Finally, substituting $\frac{\pi}{2} - \alpha$ for $\alpha$ via the cofunction identities derives both sine addition formulas immediately:

$$\sin(\alpha \pm \beta) = \cos\!\left(\left(\frac{\pi}{2} - \alpha\right) \mp \beta\right) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta.$$

### 2.4 Unit-Circle Squeeze Inequality $|\sin\theta| < |\theta| < |\tan\theta|$

For any acute angle $0 < \theta < \frac{\pi}{2}$ in radians, compare the areas of three nested regions on the unit circle: the inscribed triangle with vertices $(0,0), (1,0), (\cos\theta, \sin\theta)$ of area $\frac{1}{2}\sin\theta$; the circular sector of area $\frac{1}{2}\theta$; and the circumscribed right triangle with vertices $(0,0), (1,0), (1, \tan\theta)$ of area $\frac{1}{2}\tan\theta$. Strict area containment yields

$$\frac{1}{2}\sin\theta < \frac{1}{2}\theta < \frac{1}{2}\tan\theta \implies \sin\theta < \theta < \tan\theta \implies \cos\theta < \frac{\sin\theta}{\theta} < 1.$$

By even symmetry of $\cos\theta$ and $\frac{\sin\theta}{\theta}$, this sandwich bound holds for all $0 < |\theta| < \frac{\pi}{2}$. It quantifies the **small-angle regime** rigorously: the fractional error between $\sin\theta$ and $\theta$ is strictly bounded by $1 - \cos\theta = 2\sin^2(\theta/2) < \theta^2 / 2$, setting the geometric foundation for the calculus limit $\lim_{\theta \to 0}\frac{\sin\theta}{\theta} = 1$.

## 3. Quantitative Scaling and Regime Comparison

| Angle / Kinematic Regime | Radian Value $\theta$ | Exact $(\cos\theta, \sin\theta, \tan\theta)$ | Small-Angle Approximation $\sin\theta \approx \theta$ Relative Error | Geometric / Domain Note |
| --- | --- | --- | --- | --- |
| Zero angle | $0$ | $(1,\; 0,\; 0)$ | Exact ($0\%$) | $\cot 0, \csc 0$ undefined |
| Small acute angle | $0.10\text{ rad}$ ($5.73^\circ$) | $(0.9950,\; 0.09983,\; 0.10033)$ | $0.17\%$ ($< \theta^2/2 = 0.50\%$) | Segment area $A_{\text{seg}} \approx \frac{1}{12} r^2 \theta^3$ |
| Special angle $30^\circ$ | $\pi/6 \approx 0.5236$ | $(\frac{\sqrt{3}}{2},\; \frac{1}{2},\; \frac{\sqrt{3}}{3})$ | $4.72\%$ | Exact from bisected equilateral triangle |
| Special angle $45^\circ$ | $\pi/4 \approx 0.7854$ | $(\frac{\sqrt{2}}{2},\; \frac{\sqrt{2}}{2},\; 1)$ | $11.07\%$ | Isosceles right triangle; $\sin\theta = \cos\theta$ |
| Special angle $60^\circ$ | $\pi/3 \approx 1.0472$ | $(\frac{1}{2},\; \frac{\sqrt{3}}{2},\; \sqrt{3})$ | $20.92\%$ | Cofunction twin of $\pi/6$ |
| Quadrantal right angle | $\pi/2 \approx 1.5708$ | $(0,\; 1,\; \text{undef.})$ | $57.08\%$ (small-angle invalid) | Vertical asymptote of $\tan\theta$ and $\sec\theta$ |
| Quadrants II, III, IV | $(\pi/2, 2\pi)$ | Magnitudes from $\theta_{\text{ref}}$; signs $(-,+), (-,-), (+,-)$ | Non-monotonic outside $(-\pi/2, \pi/2)$ | Full revolution $2\pi$-periodic ($\pi$-periodic for $\tan, \cot$) |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Degree-versus-radian scale catastrophe:** Substituting degrees directly into $s = r\theta$, $A = \frac{1}{2} r^2 \theta$, or $v = r\omega$ inflates every answer by a factor of $\frac{180}{\pi} \approx 57.2958$. Likewise, evaluating calculator `sin(30)` in radian mode returns $-0.9880$ instead of $+0.50$.
2. **Sign loss in Pythagorean square roots:** Writing $\sin\theta = \sqrt{1 - \cos^2\theta}$ implicitly assumes $\theta$ lies in Quadrant I or II. In Quadrants III and IV, $\sin\theta = -\sqrt{1 - \cos^2\theta}$; always fix the algebraic sign from the stated quadrant before taking the root.
3. **Undefined quadrantal poles:** Dividing by $\cos\theta = 0$ at $\theta = \frac{\pi}{2} + k\pi$ makes $\tan\theta$ and $\sec\theta$ diverge, while $\sin\theta = 0$ at $\theta = k\pi$ makes $\cot\theta$ and $\csc\theta$ diverge.
4. **Catastrophic cancellation in $1 - \cos\theta$ for tiny angles:** When $|\theta| \ll 1$, $\cos\theta$ lies within $\theta^2/2$ of $1$, so direct floating-point subtraction $1 - \cos\theta$ loses significant digits. Rewriting via the exact half-angle identity $1 - \cos\theta = 2\sin^2(\theta/2)$ retains full numerical accuracy.
5. **RPM-to-frequency confusion:** Treating $\text{rpm}$ directly as $\text{rad/s}$ omits the factor $2\pi/60$, whereas dividing by $60$ alone yields cycles per second ($\text{Hz}$), still missing the factor of $2\pi$.

## 5. Worked Example: Linear Speed, Sector & Segment Area, and Quadrant III Ratios

Consider a pulley of radius $r = 0.50\text{ m}$ spinning at $120\text{ rpm}$, a circular sector of radius $10.0\text{ cm}$ spanning central angle $\frac{2\pi}{3}\text{ rad}$, and an angle $\theta$ in Quadrant III with $\cos\theta = -\frac{8}{17}$.

1. **Angular and linear speed:** Converting $120\text{ rpm}$ to radians per second gives $\omega = 120 \times \frac{2\pi}{60} = 4\pi\text{ rad/s}$, yielding tangential speed $v = r\omega = 0.50 \times 4\pi = 2\pi \approx 6.2832\text{ m/s}$.
2. **Sector area and circular segment area:** The full sector area is $A_{\text{sector}} = \frac{1}{2}(10.0)^2 \left(\frac{2\pi}{3}\right) = \frac{100\pi}{3} \approx 104.72\text{ cm}^2$. Subtracting the chord triangle area $\frac{1}{2}(10.0)^2\sin(2\pi/3) = 25\sqrt{3} \approx 43.30\text{ cm}^2$ gives minor circular segment area $A_{\text{seg}} = 50\left(\frac{2\pi}{3} - \frac{\sqrt{3}}{2}\right) \approx 61.42\text{ cm}^2$.
3. **Quadrant III exact ratios:** In Quadrant III both $\cos\theta < 0$ and $\sin\theta < 0$. From $\sin^2\theta = 1 - (-8/17)^2 = 225/289$, selecting the negative branch gives $\sin\theta = -\frac{15}{17}$, whence $\tan\theta = \frac{-15/17}{-8/17} = \frac{15}{8}$, $\sec\theta = -\frac{17}{8}$, and $\csc\theta = -\frac{17}{15}$.

## 6. Model Assumptions and Scope Boundaries

All arc, sector, segment, and rigid-wheel kinematics above assume constant angular speed and rigid planar circular geometry measured strictly in radians. Formal proofs of trigonometric limit derivatives ($\frac{d}{dx}\sin x = \cos x$), Taylor polynomial expansions, and non-uniform angular acceleration belong to `calculus-1` and `calculus-2`.
