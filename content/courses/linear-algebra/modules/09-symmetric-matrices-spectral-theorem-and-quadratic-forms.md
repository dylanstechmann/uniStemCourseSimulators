# Symmetric matrices, the spectral theorem and quadratic forms

Covariance matrices, stiffness matrices, the Gram matrices $A^\top A$ of least squares, and the Hessians of smooth optimization problems are all real symmetric ($A^\top = A$). Symmetric matrices have an exceptionally clean eigenstructure: every eigenvalue is real, and there always exists an orthonormal basis of eigenvectors. That fact—the spectral theorem—turns a symmetric matrix into independent stretches along perpendicular principal axes, and it is the algebraic foundation of principal component analysis. This lesson states and motivates the theorem, computes it for a $2 \times 2$ example, connects it to the quadratic form $\mathbf{x}^\top A\mathbf{x}$, and applies it to the variance of data along a direction. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the eigenvalues and orthonormal eigenvectors of a $2 \times 2$ symmetric matrix and check the trace and determinant.
2. Evaluate a quadratic form and determine from the eigenvalues whether a symmetric matrix is positive definite.
3. Interpret the largest eigenvalue and its eigenvector as the direction of greatest variance of a covariance matrix.

## The spectral theorem

Every real symmetric matrix $A = A^\top \in \mathbb{R}^{n \times n}$ has $n$ real eigenvalues $\lambda_1, \dots, \lambda_n$ (counted with multiplicity) and an orthonormal basis of real eigenvectors $\mathbf{q}_1, \dots, \mathbf{q}_n$. Why are eigenvectors for distinct eigenvalues automatically perpendicular? If $A\mathbf{q}_1 = \lambda_1\mathbf{q}_1$ and $A\mathbf{q}_2 = \lambda_2\mathbf{q}_2$ with $\lambda_1 \ne \lambda_2$, symmetry gives

$$
\lambda_1(\mathbf{q}_1^\top\mathbf{q}_2) = (A\mathbf{q}_1)^\top\mathbf{q}_2 = \mathbf{q}_1^\top A^\top\mathbf{q}_2 = \mathbf{q}_1^\top A\mathbf{q}_2 = \lambda_2(\mathbf{q}_1^\top\mathbf{q}_2) \implies (\lambda_1 - \lambda_2)(\mathbf{q}_1^\top\mathbf{q}_2) = 0,
$$

forcing $\mathbf{q}_1^\top\mathbf{q}_2 = 0$. Collecting the orthonormal eigenvectors into the orthogonal matrix $Q = \begin{bmatrix}\mathbf{q}_1 & \cdots & \mathbf{q}_n\end{bmatrix}$ ($Q^\top Q = I$, so $Q^{-1} = Q^\top$) and the eigenvalues into $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ gives the spectral factorization and rank-one expansion:

$$
A = Q\Lambda Q^\top = \sum_{i=1}^n \lambda_i \mathbf{q}_i \mathbf{q}_i^\top, \qquad \operatorname{tr}(A) = \sum_{i=1}^n \lambda_i, \qquad \det(A) = \prod_{i=1}^n \lambda_i.
$$

In the orthonormal eigenbasis $Q$, the matrix is purely diagonal: $A$ stretches by $\lambda_i$ along each perpendicular principal axis $\mathbf{q}_i$.

**Synthetic matrix:** take $A = \begin{bmatrix}4 & 1 \\ 1 & 3\end{bmatrix}$. Its trace is $\operatorname{tr}(A) = 4 + 3 = 7$ and its determinant is $\det(A) = 4 \cdot 3 - 1^2 = \mathbf{11}$. Its characteristic equation is

$$
\det(A - \lambda I) = \lambda^2 - 7\lambda + 11 = 0 \implies \lambda_{1,2} = \frac{7 \pm \sqrt{49 - 44}}{2} = \frac{7 \pm \sqrt{5}}{2},
$$

giving $\lambda_1 \approx \mathbf{4.6180}$ and $\lambda_2 \approx \mathbf{2.3820}$; they add to $7$ and multiply to $11$. For any $2 \times 2$ real symmetric matrix $\begin{bmatrix}a_{11} & a_{12} \\ a_{12} & a_{22}\end{bmatrix}$ with distinct eigenvalues, the dominant eigenvector $\mathbf{q}_1 = (\cos\theta, \sin\theta)^\top$ makes an angle $\theta$ with the first coordinate axis given by the quadrant-aware formula

$$
\theta = \frac{1}{2}\operatorname{atan2}\!\left(2a_{12},\, a_{11} - a_{22}\right) = \frac{1}{2}\operatorname{atan2}(2, 1) \approx \mathbf{31.72^\circ},
$$

yielding $\mathbf{q}_1 \approx (0.8507, 0.5257)^\top$ and the orthogonal eigenvector $\mathbf{q}_2 = (-\sin\theta, \cos\theta)^\top \approx (-0.5257, 0.8507)^\top$, with $\mathbf{q}_1^\top\mathbf{q}_2 = 0$.

Using only $\tan(2\theta) = 2a_{12}/(a_{11} - a_{22})$ loses quadrant information and can select the smaller eigenvalue's axis. For $\begin{bmatrix}1 & 0 \\ 0 & 3\end{bmatrix}$, $a_{11} - a_{22} = -2 < 0$, so $\frac{1}{2}\operatorname{atan2}(0, -2) = 90^\circ$: the dominant axis is the second coordinate axis, at 90°. When $a_{11} = a_{22}$ and $a_{12} = 0$, the eigenvalues repeat and any orthonormal pair of axes works. Note also that $\mathbf{q}_i$ and $-\mathbf{q}_i$ define the same undirected principal axis.

## Quadratic forms and definiteness

The **quadratic form** associated with a symmetric matrix $A$ is the scalar polynomial $q(\mathbf{x}) = \mathbf{x}^\top A\mathbf{x}$. For a $2 \times 2$ symmetric matrix, $\mathbf{x}^\top A\mathbf{x} = a_{11}x_1^2 + 2a_{12}x_1 x_2 + a_{22}x_2^2$. Substituting $A = Q\Lambda Q^\top$ and eigenbasis coordinates $\mathbf{y} = Q^\top\mathbf{x}$ (with $\|\mathbf{y}\|_2 = \|\mathbf{x}\|_2$) eliminates all cross terms and yields the Rayleigh quotient bounds:

$$
\mathbf{x}^\top A\mathbf{x} = \mathbf{y}^\top \Lambda \mathbf{y} = \sum_{i=1}^n \lambda_i y_i^2,
\qquad
\lambda_{\min} \le \frac{\mathbf{x}^\top A\mathbf{x}}{\mathbf{x}^\top\mathbf{x}} \le \lambda_{\max} \quad (\mathbf{x} \ne \mathbf{0}).
$$

The minimum $\lambda_{\min}$ and maximum $\lambda_{\max}$ of the **Rayleigh quotient** are attained along the corresponding eigenvectors. For $A = \begin{bmatrix}4 & 1 \\ 1 & 3\end{bmatrix}$, $\mathbf{x}^\top A\mathbf{x} = 4x_1^2 + 2x_1 x_2 + 3x_2^2$. Along the unit vector $\mathbf{w} = (1, 1)^\top/\sqrt{2}$ it equals $(4 + 2 + 3)/2 = \mathbf{4.5}$, strictly between $\lambda_2 \approx 2.3820$ and $\lambda_1 \approx 4.6180$, while along $\mathbf{q}_1$ it equals $\lambda_1$.

A symmetric matrix $A$ is **positive definite** ($A \succ 0$) if $\mathbf{x}^\top A\mathbf{x} > 0$ for every $\mathbf{x} \ne \mathbf{0}$. From $\mathbf{x}^\top A\mathbf{x} = \sum_i \lambda_i y_i^2$, positive definiteness holds if and only if every eigenvalue is strictly positive ($\lambda_i > 0$ for all $i$). By contrast, $B = \begin{bmatrix}1 & 2 \\ 2 & 1\end{bmatrix}$ has eigenvalues $\lambda_1 = 3$ and $\lambda_2 = \mathbf{-1}$, so $B$ is indefinite (not positive definite): along $\mathbf{x} = (1, -1)^\top$ the quadratic form evaluates to $1 - 4 + 1 = \mathbf{-2} < 0$.

## Variance along a direction

If $C \in \mathbb{R}^{2 \times 2}$ is the covariance matrix of two centered variables, then projecting observations onto any unit direction $\mathbf{w}$ ($\|\mathbf{w}\|_2 = 1$) produces scalar scores with variance

$$
\operatorname{Var}(\mathbf{w}^\top\mathbf{X}) = \mathbf{w}^\top C\mathbf{w}.
$$

Take $C = A = \begin{bmatrix}4 & 1 \\ 1 & 3\end{bmatrix}$: the variance along $\mathbf{e}_1$ is $c_{11} = 4$, along $\mathbf{e}_2$ is $c_{22} = 3$, and along the diagonal $\mathbf{w} = (1, 1)^\top/\sqrt{2}$ is $4.5$. By the Rayleigh quotient theorem, the largest variance over all unit directions is $\lambda_1 \approx 4.618$, achieved along $\mathbf{q}_1$ at $31.7^\circ$ from the first axis, and the smallest is $\lambda_2 \approx 2.382$, along $\mathbf{q}_2$. The total variance is invariant under orthogonal rotations and equals the trace, $\operatorname{tr}(C) = \lambda_1 + \lambda_2 = 7$, so the fraction captured by the dominant principal axis is

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{4.6180}{7} \approx 0.660.
$$

The orthonormal eigenvectors $\mathbf{q}_1$ and $\mathbf{q}_2$ are the principal axes, and computing them is the core step of principal component analysis.

## Common mistakes

- Using eigenvectors that are not orthogonal for a symmetric matrix; eigenvectors for distinct eigenvalues are orthogonal automatically, and within a repeated-eigenvalue eigenspace an orthonormal basis must be chosen explicitly.
- Forgetting to normalize eigenvectors to unit length ($\|\mathbf{q}_i\|_2 = 1$), so that $Q^\top Q \ne I$.
- Treating a symmetric matrix with a zero or negative eigenvalue as positive definite merely because its diagonal entries are positive (as in $B = \begin{bmatrix}1 & 2 \\ 2 & 1\end{bmatrix}$).
- Evaluating $\mathbf{x}^\top A\mathbf{x}$ on a non-unit vector $\mathbf{x}$ and comparing it directly with eigenvalues without dividing by $\mathbf{x}^\top\mathbf{x}$.
- Forgetting to halve the angle $2\theta$ obtained from $\operatorname{atan2}(2a_{12}, a_{11} - a_{22})$.
- Applying the real spectral theorem $A = Q\Lambda Q^\top$ to a non-symmetric matrix, whose eigenvalues may be complex or whose eigenvectors may not be orthogonal.

## Worked example

**Problem.** For $C = \begin{bmatrix}5 & 2 \\ 2 & 2\end{bmatrix}$, find the eigenvalues, the angle of the dominant eigenvector, the variance along the second coordinate axis, and the fraction of total variance along the dominant direction.

**Step 1: eigenvalues.** Here $\operatorname{tr}(C) = 5 + 2 = 7$ and $\det(C) = 5(2) - 2^2 = 6$, so $\lambda^2 - 7\lambda + 6 = 0$:

$$
\lambda_{1,2} = \frac{7 \pm \sqrt{49 - 24}}{2} = \frac{7 \pm 5}{2} \implies \lambda_1 = \mathbf{6.0000}, \quad \lambda_2 = 1.0000.
$$

**Step 2: angle.** Apply the quadrant-aware formula:

$$
\theta = \frac{1}{2}\operatorname{atan2}(2 \times 2,\, 5 - 2) = \frac{1}{2}\operatorname{atan2}(4, 3) \approx \mathbf{26.57^\circ}.
$$

**Step 3: variance and fraction.** Along the second coordinate axis $\mathbf{e}_2 = (0, 1)^\top$, the variance is $\mathbf{e}_2^\top C\mathbf{e}_2 = c_{22} = 2$. The dominant direction carries $\lambda_1 / \operatorname{tr}(C) = 6.0000 / 7 \approx \mathbf{0.857}$ of the total variance.

## Limits of this lesson

All numbers are synthetic. The lesson treats $2 \times 2$ real symmetric matrices in exact arithmetic; larger symmetric matrices are diagonalized numerically by iterative orthogonal methods, and repeated eigenvalues leave eigenvectors non-unique within their shared eigenspace.
