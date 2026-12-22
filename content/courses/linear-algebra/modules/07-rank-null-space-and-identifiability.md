# Rank, null space and identifiability: counting the independent information in an experiment

Before asking how well an experiment determines a set of unknowns, ask whether it can determine them at all. Three fluorophores with overlapping spectra, two sensors that read nearly the same signal, or a regression with an intercept and a complete set of group indicators: in each case, some combinations of the unknowns may leave every measurement unchanged, and then no amount of repeated data separates them. Linear algebra counts this structurally. The rank of the measurement matrix is the number of independent pieces of information, and the null space is the set of changes in the unknowns that the measurements cannot see. This lesson defines both, computes all four fundamental subspaces for a rectangular matrix, describes all solutions of a consistent system, and derives the minimum-norm solution. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the rank and nullity of a matrix by elimination and relate them through the rank–nullity theorem.
2. Decide whether a system $A\mathbf{x} = \mathbf{b}$ is consistent and describe all of its solutions.
3. Identify unknowns that cannot be identified, and compute the minimum-norm solution.

## Rank, column space and null space

For an $m \times n$ matrix $A$, the **column space** $C(A) = \{A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n\} \subseteq \mathbb{R}^m$ is the set of all linear combinations of its columns—equivalently, all $\mathbf{b}$ for which $A\mathbf{x} = \mathbf{b}$ has a solution. Its dimension is the **rank**, $r = \operatorname{rank}(A) = \dim C(A)$. The **null space** $N(A) = \{\mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0}\} \subseteq \mathbb{R}^n$ is the set of input perturbations invisible to the measurement map, and its dimension is the **nullity**, $\dim N(A)$. The **rank–nullity theorem** connects the two counts to the number of unknowns $n$:

$$
\operatorname{rank}(A) + \dim N(A) = n.
$$

Elimination reveals $r$ directly as the number of nonzero pivot rows in an echelon form $U$, while the $n - r$ non-pivot (free) columns index a basis for $N(A)$.

**Synthetic mixing matrix:** three channels measure linear combinations of three unknown amounts,

$$
A = \begin{bmatrix}
1 & 2 & 3 \\
2 & 4 & 6 \\
1 & 1 & 2
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - R_1}}
\begin{bmatrix}
1 & 2 & 3 \\
0 & 0 & 0 \\
0 & -1 & -1
\end{bmatrix}.
$$

The second row is twice the first, and the third column is the sum of the first two ($\mathbf{a}_3 = \mathbf{a}_1 + \mathbf{a}_2$). Elimination leaves two nonzero pivot rows, so $\operatorname{rank}(A) = \mathbf{2}$ and, with $n = 3$, the nullity is $3 - 2 = \mathbf{1}$. Setting the free variable $x_3 = -1$ gives $x_2 = 1$ and $x_1 = 1$, so a basis for $N(A)$ is $\mathbf{n} = (1, 1, -1)^\top$, verified by $A\mathbf{n} = (1 + 2 - 3, 2 + 4 - 6, 1 + 1 - 2)^\top = \mathbf{0}$.

## Consistency and all solutions

The system $A\mathbf{x} = \mathbf{b}$ has a solution if and only if $\mathbf{b} \in C(A)$. Here every column of $A$ has its second entry equal to twice its first, so every linear combination satisfies $b_2 = 2b_1$. For $\mathbf{b} = (6, 12, 4)^\top$, $12 = 2 \times 6$, and $\mathbf{x}_0 = (1, 1, 1)^\top$ satisfies $A\mathbf{x}_0 = (6, 12, 4)^\top$. For $\mathbf{b} = (6, 11, 4)^\top$, $11 \ne 2 \times 6 = 12$, so **no solution exists** and the equations contradict one another.

When a particular solution $\mathbf{x}_0$ exists and $\dim N(A) > 0$, there are infinitely many solutions forming an affine subspace $\mathbf{x}_0 + N(A)$. With $\mathbf{x}_0 = (1, 1, 1)^\top$ and $\mathbf{n} = (1, 1, -1)^\top$, every solution takes the form

$$
\mathbf{x}(t) = \mathbf{x}_0 + t\mathbf{n} = \begin{bmatrix}1 + t \\ 1 + t \\ 1 - t\end{bmatrix}, \qquad t \in \mathbb{R}.
$$

Setting the third component to zero requires $t = 1$, giving $\mathbf{x} = (2, 2, 0)^\top$. Every member of this family satisfies $A\mathbf{x}(t) = \mathbf{b}$ identically, so the data cannot distinguish which $t$ is true. The individual unknowns are **not identifiable**, although linear functionals orthogonal to $\mathbf{n}$—such as $x_1 - x_2 = 0$ and $x_1 + x_3 = 2$—are invariant across all $t$ and therefore identifiable.

## The minimum-norm solution

If a single representative answer is required, one canonical convention is the solution of minimum Euclidean length, which minimizes $f(t) = \|\mathbf{x}_0 + t\mathbf{n}\|_2^2 = \|\mathbf{x}_0\|_2^2 + 2t(\mathbf{x}_0^\top\mathbf{n}) + t^2\|\mathbf{n}\|_2^2$. Setting $f'(t) = 0$ forces $(\mathbf{x}_0 + t^*\mathbf{n})^\top\mathbf{n} = 0$, meaning the minimum-norm solution $\mathbf{x}_{\min}$ is the unique solution orthogonal to $N(A)$ (equivalently, lying in the row space $C(A^\top)$):

$$
t^* = -\frac{\mathbf{x}_0^\top\mathbf{n}}{\mathbf{n}^\top\mathbf{n}} = -\frac{1 + 1 - 1}{1 + 1 + 1} = -\frac{1}{3},
\qquad
\mathbf{x}_{\min} = \mathbf{x}_0 - \frac{1}{3}\mathbf{n} = \begin{bmatrix}2/3 \\ 2/3 \\ 4/3\end{bmatrix} \approx \begin{bmatrix}0.6667 \\ 0.6667 \\ 1.3333\end{bmatrix}.
$$

Whereas $\mathbf{x}_0 = (1, 1, 1)^\top$ has length $\|\mathbf{x}_0\|_2 = \sqrt{3} \approx 1.7321$, subtracting its null-space projection gives $\mathbf{x} = \mathbf{(0.6667, 0.6667, 1.3333)}$ with length $\|\mathbf{x}_{\min}\|_2 = \sqrt{4/9 + 4/9 + 16/9} = \sqrt{8/3} \approx \mathbf{1.6330}$. This minimum-norm selection is an algebraic convention, not a new measurement: it shrinks the unmeasured component toward zero, and reporting it as the true physical amounts is wrong unless the convention is stated explicitly.

## All four fundamental subspaces of a rectangular matrix

The examples above use $C(A)$ and $N(A)$ to classify solutions. A rectangular matrix reveals the full symmetric geometry of all four fundamental subspaces: column space $C(B)$, left null space $N(B^\top)$, row space $C(B^\top)$, and null space $N(B)$. Consider the synthetic $3 \times 4$ measurement matrix

$$
B = \begin{bmatrix}
1 & 1 & 0 & 0 \\
0 & 1 & 1 & 0 \\
1 & 2 & 1 & 0
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 - R_1 - R_2}
\begin{bmatrix}
1 & 1 & 0 & 0 \\
0 & 1 & 1 & 0 \\
0 & 0 & 0 & 0
\end{bmatrix}.
$$

Its third row equals the sum of its first two rows ($R_3 = R_1 + R_2$), so $r = \operatorname{rank}(B) = 2$. Reading pivot columns from the original matrix $B$ and nonzero rows from the echelon form produces bases for all four subspaces:

$$
\begin{aligned}
C(B) &= \operatorname{span}\left\{\begin{bmatrix}1 \\ 0 \\ 1\end{bmatrix}, \begin{bmatrix}1 \\ 1 \\ 2\end{bmatrix}\right\} \subset \mathbb{R}^3,
&
N(B^\top) &= \operatorname{span}\left\{\begin{bmatrix}-1 \\ -1 \\ 1\end{bmatrix}\right\} \subset \mathbb{R}^3, \\
C(B^\top) &= \operatorname{span}\left\{\begin{bmatrix}1 \\ 1 \\ 0 \\ 0\end{bmatrix}, \begin{bmatrix}0 \\ 1 \\ 1 \\ 0\end{bmatrix}\right\} \subset \mathbb{R}^4,
&
N(B) &= \operatorname{span}\left\{\begin{bmatrix}-1 \\ 1 \\ -1 \\ 0\end{bmatrix}, \begin{bmatrix}0 \\ 0 \\ 0 \\ 1\end{bmatrix}\right\} \subset \mathbb{R}^4.
\end{aligned}
$$

Here $N(B)$ follows from setting free variables $(x_3, x_4)$ to $(-1, 0)$ and $(0, 1)$ in $x_1 + x_2 = 0,\; x_2 + x_3 = 0$, while $N(B^\top)$ follows directly from the row dependence $-R_1 - R_2 + R_3 = \mathbf{0}^\top$.

These four subspaces split the domain $\mathbb{R}^n = \mathbb{R}^4$ and codomain $\mathbb{R}^m = \mathbb{R}^3$ into orthogonal-complement pairs governed by the Fundamental Theorem of Linear Algebra:

$$
\begin{aligned}
C(B^\top) \perp N(B) \text{ in } \mathbb{R}^4 &: \quad \operatorname{rank}(B) + \dim N(B) = 2 + 2 = 4 = n, \\
C(B) \perp N(B^\top) \text{ in } \mathbb{R}^3 &: \quad \operatorname{rank}(B) + \dim N(B^\top) = 2 + 1 = 3 = m.
\end{aligned}
$$

This is why pivot columns of the original matrix $B$ form a basis for $C(B)$ (row operations alter the column space), whereas nonzero rows of an echelon form remain a valid basis for $C(B^\top)$ (row operations preserve the row space).

The left null space $N(B^\top)$ supplies a compact consistency certificate:

$$
\mathbf{b} \in C(B) \iff \mathbf{y}^\top\mathbf{b} = 0 \quad \text{for every } \mathbf{y} \in N(B^\top).
$$

Here that test is $-b_1 - b_2 + b_3 = 0$. For $\mathbf{b} = (2, 1, 4)^\top$, $(-1, -1, 1)\cdot(2, 1, 4) = 1 \ne 0$, proving immediately that $B\mathbf{x} = \mathbf{b}$ is inconsistent. In least squares, $\mathbf{b}$ splits orthogonally into its projection $B\hat{\mathbf{x}} \in C(B)$ and residual $\mathbf{r} = \mathbf{b} - B\hat{\mathbf{x}} \in N(B^\top)$. One least-squares fit is $\hat{\mathbf{x}} = (1, 4/3, 0, 0)^\top$, yielding

$$
B\hat{\mathbf{x}} = \begin{bmatrix}7/3 \\ 4/3 \\ 11/3\end{bmatrix} \in C(B),
\qquad
\mathbf{r} = \mathbf{b} - B\hat{\mathbf{x}} = \begin{bmatrix}-1/3 \\ -1/3 \\ 1/3\end{bmatrix} \in N(B^\top),
\qquad
B^\top\mathbf{r} = \mathbf{0},
$$

confirming that the residual is perpendicular to every column of $B$. Because $N(B)$ has dimension $2$, adding any vector in $N(B)$ to $\hat{\mathbf{x}}$ leaves the fitted vector $B\hat{\mathbf{x}}$ unchanged.

## Design matrices

The exact same rank count applies to regression design matrices. A design with an intercept column and one indicator column for each of two groups,

$$
X = \begin{bmatrix}
1 & 1 & 0 \\
1 & 1 & 0 \\
1 & 0 & 1 \\
1 & 0 & 1
\end{bmatrix},
$$

has $n = 3$ columns but $\operatorname{rank}(X) = 2$, because the first column equals the sum of the second and third ($\mathbf{x}_1 = \mathbf{x}_2 + \mathbf{x}_3$), placing $(1, -1, -1)^\top \in N(X)$. The regression coefficients are not identifiable: adding $c$ to the intercept and subtracting $c$ from both group coefficients leaves $X\boldsymbol{\beta}$ unchanged. The remedy is to drop one redundant column or impose a linear identifiability constraint. A continuous version of the same issue occurs when two sensors measure nearly the same linear combination: the matrix then has full rank algebraically but is nearly rank-deficient, which later lessons on SVD and conditioning quantify.

## Common mistakes

- Counting the rank from the total number of rows or columns instead of the number of independent pivots.
- Concluding that a system has no solution because it has infinitely many, or the reverse.
- Reporting one member of an affine solution family $\mathbf{x}_0 + N(A)$ as if it were uniquely measured.
- Forgetting that rank–nullity counts columns ($n$, unknowns), not rows ($m$, equations).
- Mixing ambient spaces: $C(A^\top)$ and $N(A)$ live in $\mathbb{R}^n$, while $C(A)$ and $N(A^\top)$ live in $\mathbb{R}^m$.
- Using pivot columns of the row-reduced matrix as a basis for $C(A)$; column-space bases must come from the pivot columns of the original matrix $A$.
- Treating a nonzero least-squares residual as a failure of orthogonality; $\mathbf{r} = \mathbf{b} - B\hat{\mathbf{x}}$ lies in $N(B^\top)$.
- Including a full set of dummy indicator columns together with an intercept column.
- Treating a nearly dependent column as well-identified solely because numerical software did not report exact singularity.

## Worked example

**Problem.** For $A = \begin{bmatrix}1 & 2 & 1 \\ 2 & 4 & 2 \\ 3 & 6 & 3\end{bmatrix}$, find the rank and nullity, decide whether $\mathbf{b} = (2, 4, 6)^\top$ lies in $C(A)$, and describe the complete solution set.

**Step 1: rank.** Rows 2 and 3 are $2$ and $3$ times row 1, so elimination leaves a single pivot row $(1, 2, 1)$: $\operatorname{rank}(A) = \mathbf{1}$ and the nullity is $3 - 1 = \mathbf{2}$.

**Step 2: consistency.** Every column of $A$ is a scalar multiple of $(1, 2, 3)^\top$, so $C(A) = \operatorname{span}\{(1, 2, 3)^\top\}$. Because $\mathbf{b} = (2, 4, 6)^\top = 2(1, 2, 3)^\top \in C(A)$, the system is consistent, with particular solution $\mathbf{x}_0 = (2, 0, 0)^\top$.

**Step 3: all solutions.** The pivot equation $x_1 + 2x_2 + x_3 = 0$ leaves free variables $x_2 = s$ and $x_3 = t$, so $N(A) = \operatorname{span}\{(-2, 1, 0)^\top, (-1, 0, 1)^\top\}$ (for example, $A(-2, 1, 0)^\top = \mathbf{0}$). The complete solution plane is

$$
\mathbf{x}(s, t) = \begin{bmatrix}2 \\ 0 \\ 0\end{bmatrix} + s\begin{bmatrix}-2 \\ 1 \\ 0\end{bmatrix} + t\begin{bmatrix}-1 \\ 0 \\ 1\end{bmatrix}, \qquad s, t \in \mathbb{R}.
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats exact arithmetic on small matrices; with measured data, a matrix is rarely exactly rank-deficient, and the practical question is how close it is to rank deficiency, which the lessons on singular values and conditioning address.
