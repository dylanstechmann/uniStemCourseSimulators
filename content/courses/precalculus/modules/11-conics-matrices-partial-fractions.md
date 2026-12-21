# Conic Sections, Eccentricity, Matrix Systems, and Partial-Fraction Decomposition

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. First-Principles Derivation: Focal-Directrix Conic Unification and Optical Reflection

All non-degenerate conic sections—parabolas, ellipses, and hyperbolas—emerge from a single geometric law: the locus of planar points $P$ whose distance to a fixed **focus** $F$ equals a constant nonnegative multiple $\varepsilon$ (**eccentricity**) of its perpendicular distance to a fixed **directrix** line $\ell$:

$$\frac{d(P, F)}{d(P, \ell)} = \varepsilon \qquad (\varepsilon \ge 0).$$

### 1.1 Unification in Polar and Canonical Cartesian Coordinates

Place focus $F$ at the pole $(0, 0)$ and vertical directrix $\ell$ at $x = +d$ ($d > 0$). For a point $P = (r\cos\theta, r\sin\theta)$ with $r > 0$ lying left of the directrix, $d(P, F) = r$ and $d(P, \ell) = d - r\cos\theta$. Substituting into $r = \varepsilon(d - r\cos\theta)$ and solving for $r$ yields the **unified polar conic equation**:

$$r(\theta) = \frac{\varepsilon d}{1 + \varepsilon\cos\theta} \qquad \text{(or } \frac{\varepsilon d}{1 \pm \varepsilon\cos\theta},\; \frac{\varepsilon d}{1 \pm \varepsilon\sin\theta} \text{ by rotation)}.$$

Equivalently, in Cartesian coordinates centered at the conic's symmetry center $(h, k)$ with horizontal focal axis, putting focus at $(c, 0)$ and directrix at $x = a/\varepsilon$ with $c = \varepsilon a$ ($\varepsilon \neq 1$) transforms $\sqrt{(x - c)^2 + y^2} = \varepsilon\left|x - \frac{a}{\varepsilon}\right|$ by squaring both sides:

$$(x - \varepsilon a)^2 + y^2 = (\varepsilon x - a)^2 \implies (1 - \varepsilon^2) x^2 + y^2 = a^2(1 - \varepsilon^2) \implies \frac{x^2}{a^2} + \frac{y^2}{a^2(1 - \varepsilon^2)} = 1.$$

This single derivation classifies every central conic cleanly by the sign of $1 - \varepsilon^2$:

- **Ellipse ($0 \le \varepsilon < 1$):** $1 - \varepsilon^2 > 0$. Setting $b^2 = a^2(1 - \varepsilon^2) = a^2 - c^2$ produces $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = 1$ ($a \ge b > 0$, circle when $\varepsilon = 0$) with constant focal distance sum $d(P, F_1) + d(P, F_2) = 2a$.
- **Hyperbola ($\varepsilon > 1$):** $1 - \varepsilon^2 < 0$. Setting $b^2 = a^2(\varepsilon^2 - 1) = c^2 - a^2$ produces $\frac{(x - h)^2}{a^2} - \frac{(y - k)^2}{b^2} = 1$ with constant focal difference $|d(P, F_1) - d(P, F_2)| = 2a$. Solving $y - k = \pm\frac{b}{a}\sqrt{(x - h)^2 - a^2}$ and factoring $|x - h|$ yields the exact **asymptotes** $y - k = \pm\frac{b}{a}(x - h)$ as $|x| \to \infty$.
- **Parabola ($\varepsilon = 1$):** Place vertex at $(h, k)$, focus at $(h, k + p)$, and directrix at $y = k - p$. Equating $(x - h)^2 + (y - k - p)^2 = (y - k + p)^2$ cancels $(y - k)^2$ and $p^2$, yielding

$$(x - h)^2 = 4p(y - k) \qquad \text{(vertical axis)} \qquad \text{or} \qquad (y - k)^2 = 4p(x - h) \qquad \text{(horizontal axis)}.$$

### 1.2 Algebraic Proof of the Parabolic Optical Reflection Property

Consider the parabola $y = \frac{x^2}{4p}$ ($p > 0$) with focus $F = (0, p)$ and point $P = (x_0, y_0)$ ($x_0 > 0, y_0 = \frac{x_0^2}{4p}$). Requiring tangent line $y = m(x - x_0) + y_0$ to meet $y = \frac{x^2}{4p}$ at double root $x = x_0$ fixes $4pm = 2x_0$, so tangent slope is $m = \frac{x_0}{2p}$ (purely algebraic, zero calculus) with $y$-intercept $Q = (0, -y_0)$. Comparing distances from $F = (0, p)$ yields

$$d(F, Q) = p + y_0, \qquad d(F, P) = \sqrt{x_0^2 + (y_0 - p)^2} = \sqrt{4p y_0 + (y_0 - p)^2} = p + y_0.$$

Thus triangle $FQP$ is isosceles ($\angle FPQ = \angle FQP$), so every incoming vertical ray and its focal segment $PF$ form identical angles with the tangent and reflect directly into $F$.

## 2. First-Principles Derivation: Linear Systems, Determinant Area Scaling, and Conditioning

### 2.1 $2\times 2$ Inversion, Cramer's Rule, and $3\times 3$ Elimination

Consider the $2\times 2$ linear system $A\mathbf{x} = \mathbf{b}$ with $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ and $\mathbf{x} = \begin{pmatrix} x \\ y \end{pmatrix}$. Eliminating $y$ by forming $d(ax + by) - b(cx + dy) = d b_1 - b b_2$ and symmetrically eliminating $x$ yields

$$(ad - bc)\,x = d b_1 - b b_2, \qquad (ad - bc)\,y = -c b_1 + a b_2.$$

Thus a unique solution exists for every $\mathbf{b} \in \mathbb{R}^2$ if and only if the **determinant** $\det(A) = ad - bc \neq 0$, giving the explicit inverse and Cramer's ratios:

$$A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}, \qquad \mathbf{x} = A^{-1}\mathbf{b}.$$

Geometrically, the two columns $\mathbf{a}_1 = \langle a, c \rangle$ and $\mathbf{a}_2 = \langle b, d \rangle$ span a parallelogram whose exact area equals $\|\mathbf{a}_1\|\,\|\mathbf{a}_2\|\sin\theta$:

$$\text{Area}^2 = \|\mathbf{a}_1\|^2\|\mathbf{a}_2\|^2 - (\mathbf{a}_1\cdot\mathbf{a}_2)^2 = (a^2 + c^2)(b^2 + d^2) - (ab + cd)^2 = (ad - bc)^2 \implies \text{Area} = |\det(A)|.$$

Hence $|\det(A)|$ is the exact **area scaling factor** of the linear map $\mathbf{x} \mapsto A\mathbf{x}$; $\det(A) = 0$ happens precisely when the columns collapse onto a single line (area zero, singular matrix). For a $3\times 3$ matrix $M$, cofactor expansion along row $1$ reduces $\det(M)$ recursively to three $2\times 2$ signed minors (measuring 3D parallelepiped volume scaling), while systematic Gaussian row reduction transforms the augmented matrix $[M \mid \mathbf{b}]$ to row-echelon form to classify unique, infinitely many (free-variable), or inconsistent ($0 = c \neq 0$) systems.

### 2.2 Perturbation Sensitivity and Condition-Number Bounds

When two lines in a $2\times 2$ system are nearly parallel, $|\det(A)|$ is tiny compared to the entry scale of $A$, causing entries of $A^{-1} = \frac{1}{\det A}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ to explode. Perturbing the right-hand side $\mathbf{b} \to \mathbf{b} + \Delta\mathbf{b}$ shifts the solution by $\Delta\mathbf{x} = A^{-1}\Delta\mathbf{b}$, governed by the **condition number** $\kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$:

$$\frac{\|\Delta\mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(A)\,\frac{\|\Delta\mathbf{b}\|}{\|\mathbf{b}\|}.$$

For example, in $5x + 4y = b_1$ and $5x + 4.05 y = b_2$, $\det(A) = 0.25$ and $(A^{-1})_{22} = 20$, so $\Delta b_2 = +0.10$ shifts $y$ by $+2.00$ and $x$ by $-1.60$—a $20\times$ amplification.

## 3. First-Principles Derivation: Partial-Fraction Decomposition

Every proper rational function $\frac{P(x)}{Q(x)}$ ($\deg P < \deg Q$; if $\deg P \ge \deg Q$, perform Euclidean polynomial division first to extract polynomial quotient $S(x)$ plus proper remainder) decomposes uniquely over $\mathbb{R}$ according to the complete real factorization of $Q(x)$:

- Each distinct linear factor $(x - r)$ contributes $\frac{A}{x - r}$.
- Each repeated linear factor $(x - r)^k$ contributes $\sum_{j=1}^k \frac{A_j}{(x - r)^j}$.
- Each irreducible quadratic factor $(ax^2 + bx + c)^m$ ($b^2 - 4ac < 0$) contributes $\sum_{j=1}^m \frac{B_j x + C_j}{(ax^2 + bx + c)^j}$.

**Heaviside Cover-Up Derivation for Simple Poles.** Suppose $Q(x) = (x - r_1)\tilde{Q}(x)$ with $\tilde{Q}(r_1) \neq 0$. Multiplying the decomposition $\frac{P(x)}{(x - r_1)\tilde{Q}(x)} = \frac{A_1}{x - r_1} + \frac{R(x)}{\tilde{Q}(x)}$ by $(x - r_1)$ yields

$$\frac{P(x)}{\tilde{Q}(x)} = A_1 + (x - r_1)\,\frac{R(x)}{\tilde{Q}(x)}.$$

Evaluating at $x = r_1$ annihilates the second term cleanly, proving the exact **Heaviside residue formula** $A_1 = \frac{P(r_1)}{\tilde{Q}(r_1)}$. Repeated factors and irreducible quadratics are resolved by clearing denominators and equating coefficients of matching powers of $x$ (which yields an invertible linear system of the form studied in Section 2).

## 4. Quantitative Scaling and Regime Comparison

| Mathematical Structure | Classification Criterion | Defining Algebraic Form | Key Invariant / Sensitivity | Degenerate / Boundary Case |
| --- | --- | --- | --- | --- |
| Circle / Ellipse | $0 \le \varepsilon < 1$, $A, C$ same sign | $\frac{(x-h)^2}{a^2} + \frac{(y-k)^2}{b^2} = 1$ | $c = \sqrt{a^2 - b^2}$, $\varepsilon = c/a \in [0, 1)$ | Single point or $\emptyset$ if RHS $\le 0$ |
| Parabola | $\varepsilon = 1$, $A = 0$ or $C = 0$ | $(x - h)^2 = 4p(y - k)$ | Focal distance $|p|$; latus rectum width $4|p|$ | Collapses to line pair if $p = 0$ |
| Hyperbola | $\varepsilon > 1$, $A, C$ opposite signs | $\frac{(x-h)^2}{a^2} - \frac{(y-k)^2}{b^2} = 1$ | $c = \sqrt{a^2 + b^2}$, asymptotes $\pm\frac{b}{a}(x - h)$ | Intersecting asymptote lines if RHS $= 0$ |
| Well-conditioned $A\mathbf{x} = \mathbf{b}$ | $|\det A|$ large relative to $\|A\|^2$ | $\mathbf{x} = A^{-1}\mathbf{b}$ | Small $\kappa(A) \sim 1$; low noise amplification | Orthogonal columns achieve optimal $\kappa = 1$ |
| Near-singular / singular $A$ | $\det(A) \approx 0$ or $\det(A) = 0$ | Nearly parallel or coincident rows | $\kappa(A) \gg 1$; $\Delta\mathbf{x} \propto \Delta\mathbf{b}/\det A$ | $\det = 0$: $\infty$ solutions or inconsistent |
| Partial fractions | $\deg P < \deg Q$ after division | Linear $(x-r)^j$ & quadratic $(ax^2+bx+c)^j$ | Unique weight vector via Heaviside / linear system | Must divide first whenever $\deg P \ge \deg Q$ |

## 5. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Swapping ellipse and hyperbola focal identities:** Using $c^2 = a^2 - b^2$ for a hyperbola produces imaginary foci, while using $c^2 = a^2 + b^2$ for an ellipse places foci outside the vertices ($\varepsilon > 1$). Remember: for an ellipse, $a$ is the largest length ($c < a$); for a hyperbola, $c$ is the largest length ($c > a$).
2. **Misreading major axis orientation:** In $\frac{x^2}{9} + \frac{y^2}{25} = 1$, the larger denominator $25$ sits beneath $y^2$, so the major axis is vertical with $a = 5, b = 3, c = 4$, not horizontal with $a = 3$.
3. **Mistaking small determinant alone for ill-conditioning:** Scaling $I_2$ to $0.001\,I_2$ shrinks $\det = 10^{-6}$ yet keeps $\kappa = 1$ perfectly conditioned. True ill-conditioning occurs when $|\det(A)|$ is tiny *relative to the product of row norms* (nearly collinear rows).
4. **Skipping polynomial long division in improper partial fractions:** Attempting to write $\frac{x^2 + 1}{(x - 1)(x + 2)} = \frac{A}{x - 1} + \frac{B}{x + 2}$ yields an inconsistent system because the right side decays to $0$ as $|x| \to \infty$ while the left side approaches $1$. Always divide first to get $1 + \frac{A}{x - 1} + \frac{B}{x + 2}$.
5. **Omitting intermediate powers for repeated factors:** Writing $\frac{A}{(x - 2)^3}$ alone instead of $\frac{A_1}{x - 2} + \frac{A_2}{(x - 2)^2} + \frac{A_3}{(x - 2)^3}$ drops degrees of freedom and fails to match general quadratic numerators.

## 6. Worked Example: Ellipse Eccentricity, Matrix Conditioning, and Partial Fractions

Examine $16x^2 + 25y^2 - 64x + 150y - 111 = 0$, the matrix $M = \begin{pmatrix} 5 & 4 \\ 5 & 4.05 \end{pmatrix}$, and $\frac{5x + 13}{(x - 1)(x + 3)}$.

1. **Completed-square ellipse:** Grouping terms yields $16(x^2 - 4x + 4) + 25(y^2 + 6y + 9) = 111 + 64 + 225 = 400$. Dividing by $400$ produces

$$\frac{(x - 2)^2}{25} + \frac{(y + 3)^2}{16} = 1,$$

fixing center $(2, -3)$, $a = 5$, $b = 4$, $c = \sqrt{25 - 16} = 3$, foci $(-1, -3)$ and $(5, -3)$, and eccentricity $\varepsilon = 3/5 = 0.60$.

2. **Determinant and inverse amplification:** $\det(M) = 5(4.05) - 4(5) = 0.25$, so $M^{-1} = \frac{1}{0.25}\begin{pmatrix} 4.05 & -4 \\ -5 & 5 \end{pmatrix} = \begin{pmatrix} 16.2 & -16 \\ -20 & 20 \end{pmatrix}$. Area shrinks by $4\times$ under $M$, and right-hand-side perturbations in $b_2$ amplify $20\times$ into $y$.

3. **Heaviside partial fractions:** Setting $\frac{5x + 13}{(x - 1)(x + 3)} = \frac{A}{x - 1} + \frac{B}{x + 3}$ gives $A = \frac{5(1) + 13}{1 + 3} = \frac{18}{4} = 4.50$ and $B = \frac{5(-3) + 13}{-3 - 1} = \frac{-2}{-4} = 0.50$. Check: $4.5(x + 3) + 0.5(x - 1) = 5x + 13$.

## 7. Model Assumptions and Scope Boundaries

Conic equations here omit rotated cross-product $Bxy$ terms ($\cot(2\theta) = (A - C)/B$); principal-axis rotation, general $n\times n$ eigenvalues, singular value decomposition, and condition numbers in matrix norms are treated systematically in `linear-algebra`, while integrating partial fractions belongs to `calculus-2`.
