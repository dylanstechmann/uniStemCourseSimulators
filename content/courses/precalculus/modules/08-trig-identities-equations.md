# Analytic Trigonometric Identities, Sum-Difference/Double-Angle Proofs, and General Trigonometric Equations

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. First-Principles Deductive Chain of Analytic Trigonometric Identities

Every core analytic trigonometric identity flows algebraically from the single geometric identity $\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$ established in Module 6, together with the Pythagorean relation $\sin^2 u + \cos^2 u = 1$. Treating the identities as one deductive hierarchy eliminates rote memorization and clarifies every domain restriction.

### 1.1 Sum, Difference, and Tangent Addition Identities

From $\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$ and $\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$, dividing $\sin(\alpha \pm \beta)$ by $\cos(\alpha \pm \beta)$ and then dividing numerator and denominator by $\cos\alpha\cos\beta \neq 0$ derives the **tangent sum and difference formulas**:

$$\tan(\alpha \pm \beta) = \frac{\sin\alpha\cos\beta \pm \cos\alpha\sin\beta}{\cos\alpha\cos\beta \mp \sin\alpha\sin\beta} = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta},$$

valid wherever $\cos\alpha \neq 0$, $\cos\beta \neq 0$, and $1 \mp \tan\alpha\tan\beta \neq 0$.

### 1.2 Double-Angle, Power-Reduction, and Half-Angle Identities

Setting $\beta = \alpha$ in the addition formulas derives all three **double-angle identities** directly:

$$\sin(2\alpha) = 2\sin\alpha\cos\alpha, \qquad \cos(2\alpha) = \cos^2\alpha - \sin^2\alpha = 1 - 2\sin^2\alpha = 2\cos^2\alpha - 1, \qquad \tan(2\alpha) = \frac{2\tan\alpha}{1 - \tan^2\alpha}.$$

Solving $\cos(2\alpha) = 1 - 2\sin^2\alpha$ and $\cos(2\alpha) = 2\cos^2\alpha - 1$ for the squared functions produces the **power-reduction identities**:

$$\sin^2\alpha = \frac{1 - \cos(2\alpha)}{2}, \qquad \cos^2\alpha = \frac{1 + \cos(2\alpha)}{2}.$$

Substituting $\alpha = u/2$ and extracting square roots gives the **half-angle formulas**:

$$\sin\!\left(\frac{u}{2}\right) = \pm\sqrt{\frac{1 - \cos u}{2}}, \qquad \cos\!\left(\frac{u}{2}\right) = \pm\sqrt{\frac{1 + \cos u}{2}},$$

where the algebraic sign $\pm$ is dictated strictly by the quadrant of $u/2$ (not of $u$). For the half-angle tangent, multiplying numerator and denominator of $\frac{\sin(u/2)}{\cos(u/2)}$ by $2\sin(u/2)$ or $2\cos(u/2)$ eliminates the $\pm$ ambiguity altogether:

$$\tan\!\left(\frac{u}{2}\right) = \frac{2\sin^2(u/2)}{2\sin(u/2)\cos(u/2)} = \frac{1 - \cos u}{\sin u} = \frac{\sin u}{1 + \cos u}.$$

### 1.3 Product-to-Sum, Sum-to-Product, and Beat-Envelope Superposition

Adding and subtracting the sum and difference identities decouples products into sums of pure frequencies:

$$\sin\alpha\cos\beta = \frac{1}{2}\bigl[\sin(\alpha + \beta) + \sin(\alpha - \beta)\bigr], \qquad \cos\alpha\cos\beta = \frac{1}{2}\bigl[\cos(\alpha - \beta) + \cos(\alpha + \beta)\bigr],$$

$$\sin\alpha\sin\beta = \frac{1}{2}\bigl[\cos(\alpha - \beta) - \cos(\alpha + \beta)\bigr].$$

Inverting via $\alpha = \frac{A + B}{2}$ and $\beta = \frac{A - B}{2}$ derives the **sum-to-product identities**. For two equal-amplitude waves at nearby angular frequencies $\omega_1$ and $\omega_2$,

$$\cos(\omega_1 t) + \cos(\omega_2 t) = 2\cos\!\left(\frac{\omega_1 - \omega_2}{2}\,t\right)\cos\!\left(\frac{\omega_1 + \omega_2}{2}\,t\right).$$

This factorization predicts **acoustic and optical beating** quantitatively: a rapid carrier oscillation at the mean angular frequency $\omega_{\text{avg}} = \frac{\omega_1 + \omega_2}{2}$ is amplitude-modulated by a slow envelope oscillating at $|\omega_1 - \omega_2|/2$, producing audible intensity peaks (beats) at the beat frequency $f_{\text{beat}} = |f_1 - f_2|$ (twice per envelope cycle because $|\cos|$ peaks twice per period).

### 1.4 Auxiliary-Angle Linear Combination (Sine and Cosine Phasor Forms)

Any single-frequency linear combination $a\sin(\omega t) + b\cos(\omega t)$ ($a^2 + b^2 > 0$) collapses into a single shifted wave with resultant amplitude $R = \sqrt{a^2 + b^2}$:

$$a\sin(\omega t) + b\cos(\omega t) = R\sin(\omega t + \psi) \quad \left(\cos\psi = \frac{a}{R},\; \sin\psi = \frac{b}{R}\right),$$

or equivalently in cosine phasor form $A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \phi)$ with $\cos\phi = \frac{A}{R}$ and $\sin\phi = \frac{B}{R}$. Both forms fix global extrema immediately at $\pm R$ and convert transcendental sums like $a\sin x + b\cos x = c$ into elementary equations $\sin(x + \psi) = c / R$, solvable if and only if $|c| \le \sqrt{a^2 + b^2}$.

## 2. Rigorous Identity Proofs and General Multiple-Angle Equation Solving

Proving a trigonometric identity $L(x) = R(x)$ requires transforming **one side independently** into the other through a sequence of reversible equivalences—never operating across the equals sign as though the identity were already known. Three canonical proof tactics cover almost all precalculus identities: (i) express every function in $\sin$ and $\cos$; (ii) combine rational terms over a common denominator; and (iii) multiply numerator and denominator by Pythagorean conjugates such as $1 \pm \sin\theta$ or $\sec\theta \pm \tan\theta$.

To solve a **multiple-angle equation** $\sin(kx) = c$ (with integer $k \ge 1$ and $|c| < 1$) on the canonical interval $[0, 2\pi)$:

1. Solve for the general real argument $u = kx$ first: $u = \theta_0 + 2\pi n$ or $u = (\pi - \theta_0) + 2\pi n$ for all $n \in \mathbb{Z}$, where $\theta_0 = \arcsin c$.
2. Divide the **entire** general solution—including the $2\pi n$ period term—by $k$:

$$x = \frac{\theta_0}{k} + \frac{2\pi n}{k} \qquad \text{or} \qquad x = \frac{\pi - \theta_0}{k} + \frac{2\pi n}{k}.$$

3. Enumerate every integer $n$ keeping $x \in [0, 2\pi)$. Because each of the two branches advances by step $2\pi/k$, exactly $k$ values of $n$ fit inside $[0, 2\pi)$ per branch, proving that $\sin(kx) = c$ ($|c| < 1$) yields **exactly $2k$ distinct roots** on $[0, 2\pi)$ (dropping to $k$ roots at the tangent extrema $c = \pm 1$).

For mixed equations such as $2\sin x \cos x = \sin x$, always move all terms to one side and **factor**: $\sin x (2\cos x - 1) = 0 \implies \sin x = 0$ or $\cos x = 1/2$, preserving all four solutions $\{0, \pi/3, \pi, 5\pi/3\}$ on $[0, 2\pi)$.

## 3. Quantitative Scaling and Regime Comparison

| Identity / Equation Class | Canonical Formula | Valid Domain / Existence Bound | Number of Solutions on $[0, 2\pi)$ | Primary Modeling Role |
| --- | --- | --- | --- | --- |
| Sum / difference ($\sin, \cos$) | $\cos(\alpha\pm\beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$ | All real $\alpha, \beta$ | Exact identity on $\mathbb{R}^2$ | Phase shifts, rotation matrices, exact non-special angles |
| Tangent addition | $\tan(\alpha\pm\beta) = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$ | $\cos\alpha, \cos\beta \neq 0$, $\tan\alpha\tan\beta \neq \pm 1$ | Punctured identity | Angle between intersecting lines |
| Power reduction | $\sin^2 u = \frac{1 - \cos(2u)}{2}$, $\cos^2 u = \frac{1 + \cos(2u)}{2}$ | All real $u$ | Exact identity on $\mathbb{R}$ | Eliminating quadratic powers; doubling frequency |
| Half-angle ($\tan$) | $\tan(u/2) = \frac{1 - \cos u}{\sin u} = \frac{\sin u}{1 + \cos u}$ | $\sin u \neq 0$ (first) or $\cos u \neq -1$ (second) | Sign-free identity | Exact half-angles without quadrant sign ambiguity |
| Auxiliary-angle equation | $A\cos x + B\sin x = c$ | Solvable iff $|c| \le \sqrt{A^2 + B^2}$ | $2$ ($|c| < R$), $1$ ($|c| = R$), $0$ ($|c| > R$) | Single-wave superposition and peak amplitude bounds |
| Multiple-angle equation | $\sin(kx) = c$ or $\cos(kx) = c$ ($k \in \mathbb{Z}^+$) | Solvable iff $|c| \le 1$ | $2k$ ($|c| < 1$), $k$ ($|c| = 1$), $0$ ($|c| > 1$) | Harmonic resonance modes and root counting |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Dividing by a variable trigonometric factor:** Dividing $2\sin x\cos x = \sin x$ by $\sin x$ discards the entire solution set $\sin x = 0$ ($x = 0, \pi$). Factoring over zero instead never drops roots.
2. **Extraneous roots introduced by squaring:** Solving $\sin x + \cos x = 1$ by squaring gives $1 + \sin(2x) = 1 \implies \sin(2x) = 0$, producing candidates $\{0, \pi/2, \pi, 3\pi/2\}$; substituting back reveals that $\pi$ and $3\pi/2$ satisfy $\sin x + \cos x = -1 \neq +1$ and must be rejected.
3. **Dividing the principal angle without dividing $2\pi n$:** Solving $\cos(3x) = 1/2$ by taking $x = \pi/3, 5\pi/3$ and then dividing only those two angles by $3$ finds just $2$ roots instead of all $6$ roots spaced by $2\pi/3$ on $[0, 2\pi)$.
4. **Wrong quadrant in half-angle square roots:** If $u$ lies in Quadrant III ($\pi < u < 3\pi/2$), then $u/2$ lies in Quadrant II ($\pi/2 < u/2 < 3\pi/4$), where $\sin(u/2) > 0$ and $\cos(u/2) < 0$. Always divide the full inequality bounds for $u$ by $2$ before choosing $\pm$.
5. **Circular identity proofs:** Squaring or cross-multiplying both sides of an unproved equation $L(x) \stackrel{?}{=} R(x)$ until reaching $1 = 1$ is logically invalid because false statements like $-1 = 1$ also yield $1 = 1$ upon squaring.
6. **Tangent-sum pole singularities:** Computing $\tan(\alpha + \beta)$ when $\alpha + \beta = \pi/2$ produces $1 - \tan\alpha\tan\beta = 0$ in the denominator, reflecting the true vertical asymptote of tangent rather than an algebraic failure.

## 5. Worked Example: Exact Sum Angle, Double/Half Angle, and Auxiliary Superposition

Let $\sin\alpha = \frac{4}{5}$ with $\alpha \in (\pi/2, \pi)$ (Quadrant II) and $\cos\beta = \frac{12}{13}$ with $\beta \in (3\pi/2, 2\pi)$ (Quadrant IV).

1. **Quadrant-resolved companion ratios:** In Quadrant II, $\cos\alpha = -\sqrt{1 - 16/25} = -\frac{3}{5}$. In Quadrant IV, $\sin\beta = -\sqrt{1 - 144/169} = -\frac{5}{13}$.
2. **Exact $\sin(\alpha + \beta)$:** Applying the sum identity gives

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta = \frac{4}{5}\cdot\frac{12}{13} + \left(-\frac{3}{5}\right)\left(-\frac{5}{13}\right) = \frac{48 + 15}{65} = \frac{63}{65}.$$

3. **Double and half angles of $\alpha$:** $\sin(2\alpha) = 2\left(\frac{4}{5}\right)\left(-\frac{3}{5}\right) = -\frac{24}{25}$. Since $\alpha \in (\pi/2, \pi)$, dividing by $2$ places $\alpha/2 \in (\pi/4, \pi/2)$ (Quadrant I, where $\cos(\alpha/2) > 0$), giving

$$\cos\!\left(\frac{\alpha}{2}\right) = +\sqrt{\frac{1 + (-3/5)}{2}} = \sqrt{\frac{1}{5}} = \frac{1}{\sqrt{5}} \approx 0.44721.$$

4. **Auxiliary amplitude and quadrant-resolved phase:** For $8\sin x - 15\cos x$, the peak amplitude is $R = \sqrt{8^2 + (-15)^2} = 17$. In cosine phasor form $-15\cos x + 8\sin x = 17\cos(x - \phi)$, we have $\cos\phi = -15/17 < 0$ and $\sin\phi = 8/17 > 0$, placing $\phi$ uniquely in Quadrant II at $\phi = \pi - \arctan(8/15) \approx 2.6516\text{ rad}$.

## 6. Model Assumptions and Scope Boundaries

All trigonometric identities hold strictly on real domains where every denominator is nonzero. Squaring steps in equation solving require mandatory substitution checks against the original equation. Infinite Fourier series superpositions of multiple harmonics and integration via trigonometric substitution belong to `calculus-2` and `differential-equations`.
