# Determinants: volume scaling, row operations and invertibility

Earlier lessons used the determinant as a working tool: as a check on a $2 \times 2$ eigenvalue calculation, as the denominator in Cramer's rule for a calibration line, and as the product of eigenvalues of a symmetric matrix. This lesson explains where the determinant comes from and what it does and does not tell you. The determinant of a square matrix $A \in \mathbb{R}^{n \times n}$ measures how the linear map $\mathbf{x} \mapsto A\mathbf{x}$ scales signed area or volume. Three defining row-operation axioms make it computable by elimination, and those same rules prove why $\det A = 0$ if and only if $A$ is singular. All matrices are synthetic teaching examples.

The undergraduate [MIT OCW 18.06SC Linear Algebra (Fall 2011) Unit II](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/) gives determinants three sessions: properties, formulas and cofactors, and Cramer's rule, inverses and volume. They sit between Gram–Schmidt and eigenvalues. This lesson follows that placement and uses the course as a scope comparator only. It reproduces no MIT text, figure, or problem.

## Learning objectives

By the end of this lesson, you should be able to:

1. Interpret $\det A$ as the signed area or volume scale factor of $\mathbf{x} \mapsto A\mathbf{x}$, and use $\det A \ne 0$ as a test for invertibility linked to pivots, rank, and the null space.
2. Compute a determinant by elimination (product of pivots, with a sign change for each row exchange) and by cofactor expansion, and apply the rules for row operations, products, transposes, inverses, and scalar multiples.
3. Connect the determinant to eigenvalues through $\det(A - \lambda I) = 0$, and explain why a determinant's size does not measure how close a matrix is to singular.

## The determinant as a volume scale factor

Apply $A = \begin{bmatrix}3 & 1 \\ 1 & 2\end{bmatrix}$ to the unit square spanned by $\mathbf{e}_1$ and $\mathbf{e}_2$. Its edges map to the columns $(3, 1)^\top$ and $(1, 2)^\top$, forming a parallelogram whose signed area is

$$
\det\begin{bmatrix}a & b \\ c & d\end{bmatrix} = ad - bc,
\qquad
\det\begin{bmatrix}3 & 1 \\ 1 & 2\end{bmatrix} = 3(2) - 1(1) = \mathbf{5}.
$$

Any measurable region $\Omega \subset \mathbb{R}^n$ has its $n$-dimensional volume scaled by $|\det A|$ under $\mathbf{x} \mapsto A\mathbf{x}$, because $\Omega$ can be partitioned into small cubes and every cube scales by the same factor: $\operatorname{Vol}(A\Omega) = |\det A|\operatorname{Vol}(\Omega)$.

The sign records **orientation**. Exchanging the two columns of $A$ gives $\begin{bmatrix}1 & 3 \\ 2 & 1\end{bmatrix}$, whose determinant is $1 - 6 = -5$. The parallelogram has the same area $5$, but traversing $A\mathbf{e}_1$ then $A\mathbf{e}_2$ now turns clockwise rather than counterclockwise. In $\mathbb{R}^3$, $|\det A|$ is the volume of the parallelepiped spanned by the columns, and the sign separates right-handed from left-handed frames. A proper rotation has $\det Q = +1$ and a reflection has $\det Q = -1$, as the coordinate-transform lesson noted.

**Applied reading.** Suppose a synthetic image-registration map transforms coordinates from one microscope frame to another by $M = \begin{bmatrix}1.2 & 0.1 \\ 0 & 0.9\end{bmatrix}$. Then $\det M = 1.2(0.9) - 0 = 1.08$, so a cell outline of area $120\;\mu\text{m}^2$ in the first frame occupies $1.08 \times 120 = 129.6\;\mu\text{m}^2$ in the second. A linear map scales every region's area by the same factor regardless of position.

## Three rules make the determinant computable

The determinant $\det: \mathbb{R}^{n \times n} \to \mathbb{R}$ is the unique function of the rows of a square matrix satisfying three axioms:

1. **Normalization:** $\det(I_n) = 1$ (the unit $n$-cube has unit volume).
2. **Alternating sign:** exchanging two rows multiplies $\det$ by $-1$ (orientation reversal).
3. **Multilinearity in each row separately:** scaling a single row by $c$ multiplies $\det$ by $c$, and splitting one row as a sum splits $\det$ into the sum of two determinants while all other rows remain fixed.

Several essential consequences follow directly from these three axioms:

- **Two equal rows give $\det A = 0$.** Exchanging identical rows leaves $A$ unchanged yet flips the sign, forcing $\det A = -\det A \implies \det A = 0$.
- **Row addition leaves $\det A$ unchanged.** Replacing $R_i \leftarrow R_i + cR_j$ ($i \ne j$) adds $c$ times a matrix with two equal rows, contributing $0$.
- **A zero row gives $\det A = 0$** (by scaling that row by $c = 0$).
- **A triangular matrix has $\det$ equal to the product of its diagonal entries:** $\det U = \prod_{i=1}^n u_{ii}$.
- **Scalar scaling satisfies $\det(cA) = c^n \det A$** (written in plain text as det(cA) = cⁿ det A) for an $n \times n$ matrix, because each of the $n$ rows pulls out a factor of $c$—it is not $c\det A$.

## Computing by elimination

Gaussian elimination with $k$ row exchanges reduces $A$ to upper-triangular $U$ via $PA = LU$, where $\det P = (-1)^k$ and $\det L = 1$. Therefore:

$$
(\det P)(\det A) = (\det L)(\det U) \implies \det A = (-1)^k \prod_{i=1}^n u_{ii}.
$$

**Example without exchanges.** Take $A = \begin{bmatrix}2 & 1 & 3 \\ 4 & 5 & 7 \\ -2 & 4 & 1\end{bmatrix}$:

$$
A = \begin{bmatrix}2 & 1 & 3 \\ 4 & 5 & 7 \\ -2 & 4 & 1\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 + R_1}}
\begin{bmatrix}2 & 1 & 3 \\ 0 & 3 & 1 \\ 0 & 5 & 4\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 - \frac{5}{3}R_2}
\begin{bmatrix}2 & 1 & 3 \\ 0 & 3 & 1 \\ 0 & 0 & 7/3\end{bmatrix}.
$$

The pivots are $2$, $3$, and $7/3$ with $k = 0$ exchanges, so $\det A = 2 \cdot 3 \cdot \frac{7}{3} = \mathbf{14}$.

**Example with an exchange.** Take $B = \begin{bmatrix}0 & 2 & 1 \\ 1 & 1 & 0 \\ 3 & 1 & 2\end{bmatrix}$. The first pivot position is zero, so exchange $R_1 \leftrightarrow R_2$ ($k = 1$). Then $R_3 \leftarrow R_3 - 3R_1$ yields $(0, -2, 2)$, and $R_3 \leftarrow R_3 + R_2$ yields $(0, 0, 3)$. The pivots are $1$, $2$, and $3$ with one exchange, so $\det B = (-1)^1(1 \cdot 2 \cdot 3) = \mathbf{-6}$.

**A singular example.** Take $S = \begin{bmatrix}1 & 2 & 3 \\ 2 & 4 & 7 \\ 3 & 6 & 10\end{bmatrix}$. Applying $R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 - 3R_1$ produces identical rows $(0, 0, 1)$ and $(0, 0, 1)$; subtracting leaves a zero row and no pivot in column $2$. Thus $\det S = \mathbf{0}$, $\operatorname{rank}(S) = 2$, and $(-2, 1, 0)^\top \in N(S)$ satisfies $S(-2, 1, 0)^\top = \mathbf{0}$. The columns are linearly dependent, collapsing the unit cube onto a flat plane of zero volume.

## Invertibility, products and inverses

For any square matrix $A \in \mathbb{R}^{n \times n}$, the following five statements are equivalent views of the same elimination:

- $\det A \ne 0$;
- elimination produces $n$ nonzero pivots;
- $\operatorname{rank}(A) = n$ and $N(A) = \{\mathbf{0}\}$;
- the columns (and the rows) of $A$ are linearly independent;
- $A\mathbf{x} = \mathbf{b}$ has a unique solution for every $\mathbf{b} \in \mathbb{R}^n$.

Three multiplicative and transpose identities hold for all square matrices of the same size:

$$
\det(AB) = (\det A)(\det B),
\qquad
\det(A^{-1}) = \frac{1}{\det A},
\qquad
\det(A^\top) = \det A.
$$

Volume scaling composes: with $A$ and $B$ above, $\det(AB) = 14 \times (-6) = -84$. Because $\det(A^\top) = \det A$, every row-operation property applies identically to columns. By contrast, there is no additive rule: in general, $\det(A + B) \ne \det A + \det B$.

## Cofactor expansion, Cramer's rule and their cost

Expanding along any row $i$ (or column $j$) expresses $\det A$ recursively in terms of $(n-1) \times (n-1)$ minors $M_{ij}$ obtained by deleting row $i$ and column $j$:

$$
\det A = \sum_{j=1}^n a_{ij} C_{ij}, \qquad C_{ij} = (-1)^{i+j} M_{ij}.
$$

For the first $3 \times 3$ matrix $A$ above, expanding along row $1$ gives

$$
\det A = 2(5 \cdot 1 - 7 \cdot 4) - 1(4 \cdot 1 - 7(-2)) + 3(4 \cdot 4 - 5(-2)) = 2(-23) - 18 + 3(26) = \mathbf{14},
$$

matching the pivot product. Cofactor expansion is handy when a row or column contains many zeros, but its recursive cost grows factorially as $n!$: a $10 \times 10$ expansion requires $10! = 3{,}628{,}800$ terms, whereas elimination needs on the order of $n^3/3 \approx 333$ multiply–subtract operations. Numerical libraries therefore compute determinants from $PA = LU$, never by naive cofactors.

Cofactors also yield exact closed-form formulas for the matrix inverse and linear solutions:

$$
A^{-1} = \frac{1}{\det A} C^\top,
\qquad
x_i = \frac{\det B_i}{\det A} \quad (\text{Cramer's rule}),
$$

where $C^\top$ is the adjugate (transpose of the cofactor matrix) and $B_i$ is formed by replacing column $i$ of $A$ with $\mathbf{b}$. For a $2 \times 2$ matrix, this recovers $\begin{bmatrix}a & b \\ c & d\end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix}d & -b \\ -c & a\end{bmatrix}$. The calibration-line lesson applied Cramer's rule to a $2 \times 2$ normal-equation system. These formulas are invaluable for symbolic differentiation and $2 \times 2$ or $3 \times 3$ reasoning; for larger numerical systems, elimination or $QR$ is vastly cheaper and more stable.

## Determinants and eigenvalues

A scalar $\lambda$ is an eigenvalue of $A$ if and only if $(A - \lambda I)\mathbf{x} = \mathbf{0}$ has a nonzero solution—that is, $A - \lambda I$ is singular. By the invertibility equivalence, that occurs precisely when the **characteristic equation** holds:

$$
\det(A - \lambda I) = 0.
$$

For $A = \begin{bmatrix}3 & 1 \\ 1 & 2\end{bmatrix}$, $\det(A - \lambda I) = (3 - \lambda)(2 - \lambda) - 1 = \lambda^2 - 5\lambda + 5 = 0$, with roots $\lambda_{1,2} = \frac{5 \pm \sqrt{5}}{2} \approx 3.618$ and $1.382$. Their product equals $5 = \det A$ and their sum equals $5 = \operatorname{tr}(A)$. In general, over $\mathbb{C}$, $\det A = \prod_{i=1}^n \lambda_i$ (counted with algebraic multiplicity), so a zero eigenvalue and a zero determinant are identical statements.

## Size is not closeness to singularity

A determinant can be tiny for a perfectly conditioned matrix. The $10 \times 10$ scaled identity matrix $0.1\,I_{10}$ has

$$
\det(0.1\,I_{10}) = (0.1)^{10} = 10^{-10}, \qquad \kappa_2(0.1\,I_{10}) = \frac{0.1}{0.1} = 1,
$$

yet it scales every direction isotropically and loses zero accuracy when inverted. Because $\det(cA) = c^n \det A$, simply changing units by a factor of $10$ multiplies an $n \times n$ determinant by $10^n$ without altering the geometry or conditioning.

The two-sensor matrix from the conditioning and case lessons illustrates the opposite failure: $P = \begin{bmatrix}1 & 0.99 \\ 0.99 & 1\end{bmatrix}$ has $\det P = 1 - 0.9801 = 0.0199$, eigenvalues $1.99$ and $0.01$, and $\kappa_2(P) = 199$. Rescaling to $10P$ raises the determinant by $10^2 = 100$ to $\det(10P) = 1.99$, yet $\kappa_2(10P) = 199$ and the near-collinearity of its columns is completely unchanged. Always diagnose closeness to singularity with singular values and $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$, never with the raw magnitude of $\det A$.

## Common mistakes

- Writing $\det(cA) = c\det A$ instead of $\det(cA) = c^n\det A$.
- Forgetting the sign flip $(-1)^k$ for each row exchange performed during elimination.
- Assuming $\det(A + B) = \det A + \det B$.
- Treating a small $|\det A|$ as evidence of ill-conditioning, or a large $|\det A|$ as evidence of well-conditioning.
- Concluding that a matrix is invertible merely because all its entries are nonzero ($S$ above has all nonzero entries yet $\det S = 0$).
- Using recursive cofactor expansion on large matrices, where operation count explodes as $n!$.
- Dropping the checkerboard sign factor $(-1)^{i+j}$ when assembling cofactors.

## Worked example

**Problem.** For $C = \begin{bmatrix}1 & 2 & 0 \\ 3 & 4 & 1 \\ 0 & 2 & 5\end{bmatrix}$, compute $\det C$ by elimination, confirm it by cofactor expansion, decide whether $C$ is invertible, and find $\det(2C)$ and $\det(C^{-1})$.

**Step 1: elimination.** Subtract $3R_1$ from $R_2$ to obtain $(0, -2, 1)$, then add the new $R_2$ to $R_3$ to obtain $(0, 0, 6)$:

$$
C = \begin{bmatrix}1 & 2 & 0 \\ 3 & 4 & 1 \\ 0 & 2 & 5\end{bmatrix}
\xrightarrow{R_2 \leftarrow R_2 - 3R_1}
\begin{bmatrix}1 & 2 & 0 \\ 0 & -2 & 1 \\ 0 & 2 & 5\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 + R_2}
\begin{bmatrix}1 & 2 & 0 \\ 0 & -2 & 1 \\ 0 & 0 & 6\end{bmatrix}.
$$

The pivots are $1$, $-2$, and $6$ with $0$ row exchanges, so $\det C = 1(-2)(6) = \mathbf{-12}$.

**Step 2: cofactor check.** Expanding along row $1$: $\det C = 1(4 \cdot 5 - 1 \cdot 2) - 2(3 \cdot 5 - 1 \cdot 0) + 0 = 18 - 30 = \mathbf{-12}$.

**Step 3: invertibility.** All three pivots are nonzero ($\det C \ne 0$), so $C$ is invertible, its columns are linearly independent, and $C\mathbf{x} = \mathbf{b}$ has a unique solution for every $\mathbf{b} \in \mathbb{R}^3$. The negative sign means the map reverses orientation; it does not impede invertibility.

**Step 4: rules.** Using $n = 3$, $\det(2C) = 2^3 \det C = 8(-12) = \mathbf{-96}$, and $\det(C^{-1}) = 1 / (-12) \approx \mathbf{-0.0833}$.

## Limits of this lesson

All matrices are small synthetic examples in exact arithmetic. The lesson builds determinants from the three row-operation axioms rather than from the full $n!$-term permutation formula, and it treats real square matrices only. In floating-point computation on large matrices, $\det A$ readily overflows or underflows; numerical software therefore computes $\ln|\det A|$ from pivoted $LU$ or Cholesky factors and assesses conditioning via singular values.
