# Conic Sections, Eccentricity, Matrix Systems, and Partial-Fraction Decomposition

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Standard and Translated Conic Sections and Eccentricity

Non-degenerate conic sections arise from quadratic loci in $(x, y)$ and share a unified focal-directrix ratio **eccentricity** $\varepsilon \ge 0$:
- **Parabola ($\varepsilon = 1$):** $(x - h)^2 = 4p(y - k)$ (vertical axis) or $(y - k)^2 = 4p(x - h)$ (horizontal axis), with focus $|p|$ units from vertex $(h, k)$.
- **Ellipse ($0 \le \varepsilon < 1$):** $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = 1$ ($a > b > 0$ for horizontal major axis), where focal distance $c = \sqrt{a^2 - b^2}$ and $\varepsilon = c/a$.
- **Hyperbola ($\varepsilon > 1$):** $\frac{(x - h)^2}{a^2} - \frac{(y - k)^2}{b^2} = 1$, where $c = \sqrt{a^2 + b^2}$, $\varepsilon = c/a$, and asymptotes $y - k = \pm\frac{b}{a}(x - h)$.

Completing the square on $Ax^2 + Cy^2 + Dx + Ey + F = 0$ classifies the conic from the signs of $A$ and $C$ whenever no cross-product $Bxy$ term appears.

## 2. Linear Systems, Determinants, and Matrix Inverses

An $n \times n$ system $A\mathbf{x} = \mathbf{b}$ has a unique solution if and only if $\det(A) \neq 0$. For a $2 \times 2$ matrix $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $\det(A) = ad - bc$ and when $\det(A) \neq 0$, $A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$. Larger systems are reduced systematically via row echelon operations (Gaussian elimination) to detect consistent unique, infinitely many, or inconsistent equations.

## 3. Partial-Fraction Decomposition of Rational Expressions

Any proper rational function $\frac{P(x)}{Q(x)}$ ($\deg P < \deg Q$; if improper, apply polynomial long division first) decomposes uniquely into simpler terms dictated by the real factorization of $Q(x)$:
- Distinct linear factor $(x - r)$ contributes $\frac{A}{x - r}$.
- Repeated linear factor $(x - r)^k$ contributes $\sum_{j=1}^k \frac{A_j}{(x - r)^j}$.
- Irreducible quadratic factor $(ax^2 + bx + c)^m$ ($b^2 - 4ac < 0$) contributes $\sum_{j=1}^m \frac{B_j x + C_j}{(ax^2 + bx + c)^j}$.

Equating numerators and substituting roots (Heaviside cover-up) or matching polynomial coefficients determines every unknown constant algebraically.

## 4. Worked Example: Ellipse Eccentricity, Determinant, and Partial Fractions

Examine $16x^2 + 25y^2 - 64x + 150y - 111 = 0$ and the rational expression $\frac{5x + 13}{(x - 1)(x + 3)}$.

1. **Completed-square ellipse:** Grouping terms gives $16(x^2 - 4x) + 25(y^2 + 6y) = 111 \implies 16(x - 2)^2 + 25(y + 3)^2 = 111 + 64 + 225 = 400$. Dividing by $400$ yields $\frac{(x - 2)^2}{25} + \frac{(y + 3)^2}{16} = 1$, so $a = 5, b = 4, c = \sqrt{25 - 16} = 3$, and eccentricity $\varepsilon = 3/5 = 0.60$.
2. **Partial fractions:** Writing $\frac{5x + 13}{(x - 1)(x + 3)} = \frac{A}{x - 1} + \frac{B}{x + 3}$ gives $5x + 13 = A(x + 3) + B(x - 1)$. Setting $x = 1$ yields $18 = 4A \implies A = 4.50$; setting $x = -3$ yields $-2 = -4B \implies B = 0.50$.

## 5. Model Assumptions and Scope Boundaries

Conics here omit rotated cross-terms $Bxy$ ($\cot(2\theta) = (A - C)/B$); general quadratic forms, eigenvalues, and $n \times n$ matrix decompositions are treated systematically in `linear-algebra`, while rational integration via partial fractions belongs to `calculus-2`.
