# Analytic Trigonometric Identities, Sum-Difference/Double-Angle Proofs, and General Trigonometric Equations

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Angle-Sum, Difference, Double-Angle, and Half-Angle Identities

From the geometric distance derivation of $\cos(\alpha - \beta)$, all angle-addition and reduction identities follow algebraically:

$$\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta, \qquad \sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta.$$

Setting $\beta = \alpha$ yields the **double-angle identities**:
$$\sin(2\alpha) = 2\sin\alpha\cos\alpha, \qquad \cos(2\alpha) = \cos^2\alpha - \sin^2\alpha = 1 - 2\sin^2\alpha = 2\cos^2\alpha - 1.$$
Solving the cosine double-angle identities for $\sin^2\alpha$ and $\cos^2\alpha$ yields the power-reduction formulas $\sin^2\alpha = \frac{1 - \cos(2\alpha)}{2}$ and $\cos^2\alpha = \frac{1 + \cos(2\alpha)}{2}$, which upon substituting $\alpha = u/2$ yield the **half-angle formulas** whose $\pm$ sign is determined strictly by the quadrant of $u/2$.

## 2. Proving Identities and Product-to-Sum Transformations

Proving a trigonometric identity transforms one side into the other through reversible algebraic steps (never assuming equality of both sides beforehand). Common strategies convert all terms to $\sin$ and $\cos$, combine fractions over common denominators, or multiply numerator and denominator by Pythagorean conjugates such as $1 \pm \sin\theta$. Adding and subtracting the sum/difference identities produces **product-to-sum** formulas such as $\sin\alpha\cos\beta = \frac{1}{2}[\sin(\alpha+\beta) + \sin(\alpha-\beta)]$, essential for analyzing beat frequencies and wave interference.

## 3. General Solutions and Auxiliary-Angle Linear Combinations

To solve multiple-angle equations such as $\sin(k x) = c$ on $[0, 2\pi)$ for integer $k \ge 1$, first find all general real solutions $kx = \theta_0 + 2\pi n$ and $kx = (\pi - \theta_0) + 2\pi n$, divide by $k$, and enumerate every integer $n$ keeping $x \in [0, 2\pi)$—typically yielding $2k$ solutions for $|c| < 1$. Never divide both sides of a trigonometric equation by a variable factor like $\sin x$ or $\cos x$, which silently discards solutions where that factor vanishes; factor instead.

A linear combination $a\sin x + b\cos x$ collapses into a single shifted wave via the **auxiliary-angle reduction**:

$$a\sin x + b\cos x = R\sin(x + \phi), \qquad R = \sqrt{a^2 + b^2}, \quad \cos\phi = \frac{a}{R}, \quad \sin\phi = \frac{b}{R}.$$

## 4. Worked Example: Exact Sum Angle, Double/Half Angle, and Auxiliary Amplitude

Let $\sin\alpha = \frac{4}{5}$ with $\alpha \in (\pi/2, \pi)$ and $\cos\beta = \frac{12}{13}$ with $\beta \in (3\pi/2, 2\pi)$.

1. **Quadrant cosines/sines:** $\cos\alpha = -\frac{3}{5}$ and $\sin\beta = -\frac{5}{13}$.
2. **Exact $\sin(\alpha + \beta)$:** $\sin(\alpha+\beta) = \frac{4}{5}\cdot\frac{12}{13} + \left(-\frac{3}{5}\right)\left(-\frac{5}{13}\right) = \frac{48 + 15}{65} = \frac{63}{65}$.
3. **Double and half angles of $\alpha$:** $\sin(2\alpha) = 2\left(\frac{4}{5}\right)\left(-\frac{3}{5}\right) = -\frac{24}{25}$, and since $\alpha/2 \in (\pi/4, \pi/2)$, $\cos(\alpha/2) = +\sqrt{\frac{1 - 3/5}{2}} = \frac{1}{\sqrt{5}}$.
4. **Auxiliary amplitude:** $8\sin x - 15\cos x$ has amplitude $R = \sqrt{8^2 + (-15)^2} = 17$.

## 5. Model Assumptions and Scope Boundaries

All trigonometric identities hold only on domains where every denominator (such as $\cos\alpha$ in $\tan\alpha$ or $1 - \tan\alpha\tan\beta$ in $\tan(\alpha+\beta)$) is nonzero. Squaring both sides of a trigonometric equation can introduce extraneous roots that must be checked against the original equation.
