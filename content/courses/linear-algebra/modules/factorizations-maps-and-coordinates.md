# Factorizations, linear maps and coordinate geometry

Gaussian elimination, a change of basis for a linear operator, and a coordinate substitution in a quadratic form all take the shape of matrix products, yet they preserve fundamentally different mathematical objects. Row operations transform a linear system without altering its solution set. Similarity ($S^{-1}AS$) changes coordinates for a linear map. Congruence ($S^\top A S$) changes the matrix representing a symmetric quadratic form. This reading connects [elimination](01-linear-systems-elimination-and-rank.md), [basis coordinates](02-vector-spaces-bases-and-coordinate-transforms.md), and [symmetric forms](09-symmetric-matrices-spectral-theorem-and-quadratic-forms.md) using original exact matrices. Algorithm implementation and runtime performance belong to Programming; the focus here is algebraic structure, transformation rules, and exact verification.

## Factor a sequence of row operations

Consider the $3 \times 3$ matrix $A$ whose top-left entry is zero:

$$
A = \begin{bmatrix}0 & 2 & 1 \\ 2 & 1 & 1 \\ 4 & 3 & 3\end{bmatrix}.
$$

Because $a_{11} = 0$, a naive first-pivot division fails even though $A$ is invertible. Interchange the first two rows using the permutation matrix $P$ to bring pivot $2$ into the $(1, 1)$ position:

$$
PA = \begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}\begin{bmatrix}0 & 2 & 1 \\ 2 & 1 & 1 \\ 4 & 3 & 3\end{bmatrix} = \begin{bmatrix}2 & 1 & 1 \\ 0 & 2 & 1 \\ 4 & 3 & 3\end{bmatrix}.
$$

Eliminate the first entry of row $3$ using multiplier $\ell_{31} = 4/2 = 2$ ($R_3 \leftarrow R_3 - 2R_1$), leaving $(0, 1, 1)$. Next eliminate its second entry using multiplier $\ell_{32} = 1/2$ ($R_3 \leftarrow R_3 - \frac{1}{2}R_2$), leaving $(0, 0, 1/2)$. Collecting the multipliers into unit lower-triangular $L$ and the reduced rows into upper-triangular $U$ yields the exact matrix identity

$$
PA = LU,
\qquad
L = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 1/2 & 1\end{bmatrix},
\qquad
U = \begin{bmatrix}2 & 1 & 1 \\ 0 & 2 & 1 \\ 0 & 0 & 1/2\end{bmatrix}.
$$

Direct multiplication confirms $PA = LU$ entry by entry: it is an exact matrix identity, not merely agreement on one right-hand side. To solve $A\mathbf{x} = \mathbf{b}$, permute $\mathbf{b}$ first and solve two triangular systems sequentially:

$$
L\mathbf{y} = P\mathbf{b}, \qquad U\mathbf{x} = \mathbf{y}.
$$

Forgetting to apply $P$ to $\mathbf{b}$ produces the exact solution to the wrong system of equations. Taking determinants across $PA = LU$ gives $(\det P)(\det A) = (\det L)(\det U)$: here $\det U = 2 \cdot 2 \cdot \frac{1}{2} = 2$, $\det L = 1$, and $\det P = -1$ (one row swap), so $\det A = -2$. A zero entry on the initial diagonal never implies a zero determinant. In larger pivoted factorizations, row swaps occurring after earlier elimination steps must also permute the previously recorded subdiagonal multipliers in $L$. This small example isolates the exact algebra; it is not a full numerical pivoting implementation or a claim that every invertible matrix admits an unpermuted $LU$ factorization.

For rehearsal, take $A = \begin{bmatrix}0 & 1 & 2 \\ 1 & 1 & 0 \\ 2 & 3 & 1\end{bmatrix}$. Swapping rows $1$ and $2$ and eliminating with multipliers $\ell_{31} = 2$ and $\ell_{32} = 1$ gives

$$
P = \begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix},
\qquad
L = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 1 & 1\end{bmatrix},
\qquad
U = \begin{bmatrix}1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & -1\end{bmatrix}.
$$

Checking $PA = LU$ entry by entry verifies the factorization and gives $\det A = (-1)\det U = (-1)(-1) = 1$. Always treat a matrix factorization as a verifiable algebraic identity.

## Similarity represents the same map

Let the basis matrix $S = \begin{bmatrix}1 & 1 \\ 0 & 1\end{bmatrix}$ link physical standard coordinates $\mathbf{x}$ and basis coordinates $\mathbf{z}$ via $\mathbf{x} = S\mathbf{z}$, so $\mathbf{x} = (z_1 + z_2, z_2)^\top$ and $\mathbf{z} = S^{-1}\mathbf{x}$ with $S^{-1} = \begin{bmatrix}1 & -1 \\ 0 & 1\end{bmatrix}$. If a linear operator acts in standard coordinates as $A = \operatorname{diag}(2, 3) = \begin{bmatrix}2 & 0 \\ 0 & 3\end{bmatrix}$, mapping $\mathbf{z} \mapsto \mathbf{x} = S\mathbf{z} \mapsto A S\mathbf{z} \mapsto S^{-1}A S\mathbf{z}$ yields its $\mathbf{z}$-coordinate matrix representation:

$$
B = S^{-1}AS = \begin{bmatrix}1 & -1 \\ 0 & 1\end{bmatrix}\begin{bmatrix}2 & 0 \\ 0 & 3\end{bmatrix}\begin{bmatrix}1 & 1 \\ 0 & 1\end{bmatrix} = \begin{bmatrix}2 & -1 \\ 0 & 3\end{bmatrix}.
$$

Derive this product order by tracking input and output coordinate frames rather than memorizing a formula.

Because $B$ and $A$ are **similar**, they share the exact same eigenvalues ($2$ and $3$), trace ($5$), and determinant ($6$). Indeed, if $A\mathbf{x} = \lambda\mathbf{x}$, then $B(S^{-1}\mathbf{x}) = S^{-1}A\mathbf{x} = \lambda(S^{-1}\mathbf{x})$, so similarity carries eigenvectors directly between coordinate frames. More generally, multiplicative determinant invariance proves characteristic-polynomial invariance:

$$
\det(B - \lambda I) = \det\!\left(S^{-1}(A - \lambda I)S\right) = \det(S^{-1})\det(A - \lambda I)\det(S) = \det(A - \lambda I).
$$

The numerical coordinates of vectors change under $S$, while the underlying linear map and its spectrum do not.

## A nonorthogonal basis changes the coordinate metric

For $\mathbf{z} = (1, 2)^\top$, the physical vector is $\mathbf{x} = S\mathbf{z} = (3, 2)^\top$. Its true squared Euclidean length is $\|\mathbf{x}\|_2^2 = 3^2 + 2^2 = 13$, whereas the naive coordinate sum of squares is $\mathbf{z}^\top\mathbf{z} = 1^2 + 2^2 = 5$. Substituting $\mathbf{x} = S\mathbf{z}$ reveals the coordinate metric (Gram matrix) $G = S^\top S$:

$$
\|\mathbf{x}\|_2^2 = \mathbf{x}^\top\mathbf{x} = \mathbf{z}^\top (S^\top S)\mathbf{z} = \mathbf{z}^\top G\mathbf{z},
\qquad
G = S^\top S = \begin{bmatrix}1 & 1 \\ 1 & 2\end{bmatrix}.
$$

The basis $S$ is invertible but not orthonormal ($G \ne I$). Treating nonorthogonal coordinate entries as orthonormal physical components distorts lengths, angles, and orthogonal projections.

This metric also explains why $B = \begin{bmatrix}2 & -1 \\ 0 & 3\end{bmatrix}$ looks nonsymmetric even though $A = \operatorname{diag}(2, 3)$ is symmetric. The coordinate-invariant self-adjoint identity $\mathbf{x}_1^\top(A\mathbf{x}_2) = (A\mathbf{x}_1)^\top\mathbf{x}_2$ transforms into

$$
\mathbf{z}_1^\top (GB)\mathbf{z}_2 = \mathbf{z}_1^\top (B^\top G)\mathbf{z}_2 \iff B^\top G = GB,
$$

which holds identically for $B$ and $G$ above (both sides equal $\begin{bmatrix}2 & 2 \\ 2 & 5\end{bmatrix}$). Ordinary transpose symmetry ($B^\top = B$) holds automatically only in orthonormal coordinates where $G = I$. This bounded example does not introduce full tensor calculus, but it guards against the error of assuming every invertible basis change preserves matrix transpose symmetry.

## Congruence represents the same scalar form

Now consider the physical quadratic form $q(\mathbf{x}) = \mathbf{x}^\top A\mathbf{x}$. Substituting $\mathbf{x} = S\mathbf{z}$ transforms the matrix of coefficients by **congruence**, not similarity:

$$
\mathbf{x}^\top A\mathbf{x} = (S\mathbf{z})^\top A(S\mathbf{z}) = \mathbf{z}^\top C\mathbf{z},
\qquad
C = S^\top A S = \begin{bmatrix}1 & 0 \\ 1 & 1\end{bmatrix}\begin{bmatrix}2 & 0 \\ 0 & 3\end{bmatrix}\begin{bmatrix}1 & 1 \\ 0 & 1\end{bmatrix} = \begin{bmatrix}2 & 2 \\ 2 & 5\end{bmatrix}.
$$

In the ordinary $\mathbf{z}$-coordinate Euclidean metric, $C$ has trace $7$, determinant $6$, and eigenvalues $6$ and $1$—completely different from the operator eigenvalues $2$ and $3$ of $A$. The scalar value $q(\mathbf{x}) = \mathbf{z}^\top C\mathbf{z}$ is invariant at every point, even though the matrix eigenvalues of $C$ change under nonorthogonal congruence.

What congruence does preserve is **definiteness** (and, by Sylvester's law of inertia, the counts of positive, negative, and zero eigenvalues): if $A$ is positive definite and $S$ is invertible, then every $\mathbf{z} \ne \mathbf{0}$ maps to $S\mathbf{z} \ne \mathbf{0}$, so

$$
\mathbf{z}^\top C\mathbf{z} = (S\mathbf{z})^\top A(S\mathbf{z}) > 0 \qquad (\mathbf{z} \ne \mathbf{0}).
$$

This proves positive definiteness directly without falsely claiming eigenvalue invariance. Always state which geometric object and invariant you are preserving before choosing between similarity $S^{-1}AS$ and congruence $S^\top AS$.

## Linear functionals transform differently from vectors

Consider a linear scalar functional $\varphi(\mathbf{x}) = \mathbf{d}^\top\mathbf{x}$ with standard-coordinate coefficients $\mathbf{d} = (1, 2)^\top$. Substituting $\mathbf{x} = S\mathbf{z}$ gives

$$
\mathbf{d}^\top\mathbf{x} = \mathbf{d}^\top (S\mathbf{z}) = (S^\top\mathbf{d})^\top\mathbf{z},
\qquad
S^\top\mathbf{d} = \begin{bmatrix}1 & 0 \\ 1 & 1\end{bmatrix}\begin{bmatrix}1 \\ 2\end{bmatrix} = \begin{bmatrix}1 \\ 3\end{bmatrix} \ne S^{-1}\mathbf{d} = \begin{bmatrix}-1 \\ 2\end{bmatrix}.
$$

For $\mathbf{z} = (1, 2)^\top$ and $\mathbf{x} = (3, 2)^\top$, both coordinate pairings evaluate to the exact same scalar: $\mathbf{d}^\top\mathbf{x} = 1(3) + 2(2) = 7$ and $(S^\top\mathbf{d})^\top\mathbf{z} = 1(1) + 3(2) = 7$. Vector coordinates transform contravariantly via $S^{-1}$, whereas linear-functional coefficients transform covariantly via $S^\top$. In orthonormal bases ($S^{-1} = S^\top$), the Euclidean inner product hides this distinction; a nonorthogonal basis makes the role of the Gram matrix explicit.

The [subspace/map assignment](../assignments/coursework-01-subspaces-and-maps.md) asks for proofs and consistency checks using distinct rectangular data. Keep linear systems, maps, metric forms, and functionals separate in every ledger. MIT OCW [18.06 Linear Algebra Spring 2010 syllabus](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/calendar/) are link-only scope comparators. All explanations, proofs, matrices, and problems here are original and developed with substantial AI assistance; no source exercise or figure was imported. General numerical factorization, abstract dual-space theory, and qualified proof/workload review remain outside this selected treatment. The course is partial and unreviewed.
