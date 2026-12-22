# Linear systems, elimination, and rank

A linear system asks for a vector of unknowns that satisfies several equations at once. In matrix form, write the coefficient matrix as $A \in \mathbb{R}^{m \times n}$, the unknown vector as $\mathbf{x} \in \mathbb{R}^n$, and the right-hand side as $\mathbf{b} \in \mathbb{R}^m$:

$$
A\mathbf{x} = \mathbf{b}, \qquad x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \cdots + x_n\mathbf{a}_n = \mathbf{b},
$$

where $\mathbf{a}_1, \dots, \mathbf{a}_n$ are the columns of $A$. Elimination converts this system to an upper-triangular one with the same solution set. The resulting pivot pattern tells us whether a solution exists, whether it is unique, or whether free variables remain.

## Learning objectives

By the end of this lesson, you should be able to:

1. Solve $A\mathbf{x} = \mathbf{b}$ with elimination.
2. Interpret pivots and rank as information about solutions.

## Row operations preserve the solutions

The augmented matrix $[A \mid \mathbf{b}]$ records the coefficients and the right-hand side together. Gaussian elimination uses three reversible row operations: interchange two rows, multiply a row by a nonzero constant, or add a multiple of one row to another. Each row operation corresponds to left-multiplying the system by an invertible elementary matrix $E$:

$$
A\mathbf{x} = \mathbf{b} \iff E A\mathbf{x} = E\mathbf{b}, \qquad \det(E) \ne 0.
$$

Because $E^{-1}$ exists, every solution of $E A\mathbf{x} = E\mathbf{b}$ also satisfies $A\mathbf{x} = \mathbf{b}$ and vice versa: each operation produces an equivalent system without changing which $\mathbf{x}$ satisfy the equations. The right-hand side must undergo the same operations as the coefficient columns.

Elimination produces row-echelon form $U$: each nonzero row begins at a pivot, pivots move right as you go down, and any zero rows are at the bottom. Collecting the row-elimination multipliers into a unit lower-triangular matrix $L$ and any row swaps into a permutation matrix $P$ encodes elimination as the exact matrix factorization

$$
PA = LU, \qquad L\mathbf{y} = P\mathbf{b}, \qquad U\mathbf{x} = \mathbf{y}.
$$

A pivot column identifies a variable that can be solved from the equations after any free variables have been assigned. Back-substitution on $U\mathbf{x} = \mathbf{y}$ then recovers the pivot variables. Reduced row-echelon form continues the process to make each pivot equal to $1$ and the only nonzero entry in its column, which can make the solution set easier to read.

## Worked example: solve a system with one solution

Consider

$$
x + y = 3, \qquad x - y = 1.
$$

Its augmented matrix is

$$
\left[\begin{array}{cc|c}
1 & 1 & 3 \\
1 & -1 & 1
\end{array}\right].
$$

Apply the elementary matrix $E_{21} = \begin{bmatrix}1 & 0 \\ -1 & 1\end{bmatrix}$, which replaces row 2 by row 2 minus row 1 ($R_2 \leftarrow R_2 - R_1$):

$$
E_{21}\left[\begin{array}{cc|c}
1 & 1 & 3 \\
1 & -1 & 1
\end{array}\right]
=
\left[\begin{array}{cc|c}
1 & 1 & 3 \\
0 & -2 & -2
\end{array}\right],
\qquad
A = E_{21}^{-1}U = \begin{bmatrix}1 & 0 \\ 1 & 1\end{bmatrix}\begin{bmatrix}1 & 1 \\ 0 & -2\end{bmatrix}.
$$

The second row gives $-2y = -2$, so $y = 1$; back-substituting into the first row gives $x = 3 - 1 = 2$. There is a pivot in both variable columns, so there are no free variables. The coefficient matrix has $\operatorname{rank}(A) = 2$, equal to the number of unknowns, and this consistent system has one solution. Substitution into the original equations is a quick check: $2 + 1 = 3$ and $2 - 1 = 1$.

## Pivots, rank, and the solution set

The rank of $A$, written $\operatorname{rank}(A)$, is the number of pivots in its coefficient columns. It counts the independent rows and also the independent columns. A row that becomes all zeros contributes no new independent equation; a pivot contributes one independent constraint. Counting pivots is more informative than counting the original rows, since some equations may repeat or be linear combinations of others.

There are $n$ variable columns when $\mathbf{x} \in \mathbb{R}^n$. Each pivot column corresponds to a pivot variable; every non-pivot column corresponds to a free variable. For a consistent system of rank $r$, the number of free variables is $n - r$. If $r = n$, every variable is a pivot variable and the solution is unique. If $r < n$, at least one free variable remains; when the system is consistent, different choices of that variable produce infinitely many solutions.

Consistency is checked in the augmented matrix. A row of the form

$$
\left[\begin{array}{cccc|c}
0 & 0 & \cdots & 0 & c
\end{array}\right], \qquad c \ne 0,
$$

would require $0 = c$, which is impossible. In that case, the system has no solution. Equivalently, $A\mathbf{x} = \mathbf{b}$ is consistent if and only if the Rouché–Capelli rank condition holds:

$$
\operatorname{rank}(A) = \operatorname{rank}\!\left([A \mid \mathbf{b}]\right).
$$

If the augmented column creates an additional pivot, the two ranks differ ($\operatorname{rank}([A \mid \mathbf{b}]) = \operatorname{rank}(A) + 1$) and the system is inconsistent. This is why rank alone does not tell us whether a particular right-hand side is reachable: we must inspect the augmented matrix too.

## Repeated equations and contradictory equations

The system $x + y = 3,\; 2x + 2y = 6$ has one independent equation repeated at a different scale. Subtracting $2R_1$ from $R_2$ reduces its augmented matrix to

$$
\left[\begin{array}{cc|c}
1 & 1 & 3 \\
0 & 0 & 0
\end{array}\right].
$$

The coefficient rank is $r = 1$ and there are $n = 2$ unknowns, so $y = t$ is free and $x = 3 - t$, giving the one-parameter solution line

$$
\mathbf{x} = \begin{bmatrix}3 \\ 0\end{bmatrix} + t\begin{bmatrix}-1 \\ 1\end{bmatrix}, \qquad t \in \mathbb{R}.
$$

Every real value of $t$ gives a solution. By contrast, change the second equation to $2x + 2y = 7$. Elimination then gives a row $0 = 1$ in the reduced augmented matrix $\left[\begin{array}{cc|c}1 & 1 & 3 \\ 0 & 0 & 1\end{array}\right]$, so $\operatorname{rank}(A) = 1 < 2 = \operatorname{rank}([A \mid \mathbf{b}])$ and no solution exists. Both systems have a rank-deficient coefficient matrix; only the augmented system distinguishes the consistent case from the inconsistent one.

## Rank also describes the matrix map

Each column $\mathbf{a}_j$ of $A$ is the output produced by one standard coordinate direction of $\mathbf{x}$. The set of all possible outputs $A\mathbf{x}$ is the column space $C(A)$ of $A$, whose dimension is $r = \operatorname{rank}(A)$. A right-hand side $\mathbf{b}$ can be reached exactly when $\mathbf{b} \in C(A)$, which is the geometric version of the consistency test. If columns are dependent, different input vectors may produce the same output; the difference between any two solutions lies in the null space $N(A) = \{\mathbf{z} \in \mathbb{R}^n : A\mathbf{z} = \mathbf{0}\}$.

This connects the three solution cases through the rank–nullity decomposition:

$$
\operatorname{rank}(A) + \dim N(A) = n, \qquad \mathbf{x} = \mathbf{x}_p + \mathbf{z} \quad (\mathbf{z} \in N(A)).
$$

If $\mathbf{b} \notin C(A)$, there is no solution. If $\mathbf{b} \in C(A)$ and $N(A) = \{\mathbf{0}\}$ ($r = n$), there is one unique solution $\mathbf{x}_p$. If $\mathbf{b} \in C(A)$ and $N(A)$ contains nonzero vectors ($r < n$), adding any null-space vector $\mathbf{z}$ to one particular solution $\mathbf{x}_p$ produces another solution because $A(\mathbf{x}_p + \mathbf{z}) = A\mathbf{x}_p + A\mathbf{z} = \mathbf{b} + \mathbf{0} = \mathbf{b}$. In a consistent system, the null-space dimension is $n - r$, the same count as the free variables.

## Exact rank and numerical computation

For exact arithmetic, a pivot is either zero or nonzero. With measured or rounded data, small values can be affected by floating-point error, and a computed matrix may behave as though it were nearly rank-deficient even when its exact rank is full. Numerical algorithms use partial pivoting ($PA = LU$) and tolerances to reduce avoidable error. Rescaling a row or a variable may improve the computation, but it does not create new information in the underlying measurements. The later lessons on conditioning and regularization examine how small perturbations can change an answer even when elimination returns a solution.

Do not confuse singularity with ill-conditioning. A singular square matrix has no inverse and has rank below its dimension ($\operatorname{rank}(A) < n$). An ill-conditioned matrix may be invertible, but small changes in its entries or right-hand side can produce large changes in the computed solution. The first is an exact structural property; the second concerns sensitivity. In applications, report the model assumptions, units, scaling, and validation checks alongside fitted values.

## Common reasoning errors

- Counting original equations instead of independent pivots.
- Checking only $A$ and ignoring the augmented column when testing consistency.
- Calling every rank-deficient system inconsistent, even though it may have infinitely many solutions.
- Calling a pivot in every row a unique solution when there are more variables than pivots ($r = m < n$).
- Treating a numerical tolerance as a mathematical definition of exact rank.
- Assuming a small residual or an algebraic solution validates the model that produced $A$ and $\mathbf{b}$.

## Further study

MIT OpenCourseWare 18.06SC, *Linear Algebra*, Massachusetts Institute of Technology, offers independent study materials for [Elimination with Matrices](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/elimination-with-matrices-1/) and [Solving $A\mathbf{x}=\mathbf{0}$: Pivot Variables, Special Solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/ax-b-and-the-four-subspaces/solving-ax-0-pivot-variables-special-solutions/). These are linked for further study; no source text or problem has been reused in this reading.

## Limits of this lesson

The examples use exact arithmetic and constructed numbers. They teach how elimination and rank classify solution sets; they do not establish that a real model is well specified, identifiable from measurements, or numerically stable. Those questions require assumptions and validation beyond counting pivots.
