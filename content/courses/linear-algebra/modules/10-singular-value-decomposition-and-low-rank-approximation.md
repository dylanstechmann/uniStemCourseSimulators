# The singular value decomposition and low-rank approximation

Every real matrix—square or rectangular, symmetric or non-symmetric—can be factored into an orthogonal input basis, a rectangular diagonal scaling, and an orthogonal output basis. This is the singular value decomposition (SVD), and it is a central tool in applied linear algebra: it reveals the exact rank, all four fundamental subspaces, the optimal low-rank approximation, the $2$-norm condition number, and the principal axes of a centered data matrix. A large data matrix of samples by genes, or pixels by frames, is often well approximated by a few leading singular terms, though smaller components may carry important subtle signals as well as noise. This lesson develops the decomposition, computes it by hand for a small matrix, quantifies rank-one approximation error, and evaluates storage savings. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the singular values of a small matrix from the eigenvalues of $A^\top A$.
2. Compute the energy captured by a rank-$k$ approximation and the error of the approximation.
3. Count the storage saved by a low-rank approximation and evaluate when it is useful.

## The decomposition

Any matrix $A \in \mathbb{R}^{m \times n}$ of rank $r \le \min(m, n)$ admits the **singular value decomposition**

$$
A = U\Sigma V^\top = \sum_{i=1}^r \sigma_i \mathbf{u}_i \mathbf{v}_i^\top,
$$

where $U \in \mathbb{R}^{m \times m}$ and $V \in \mathbb{R}^{n \times n}$ are orthogonal matrices ($U^\top U = I_m$, $V^\top V = I_n$), and $\Sigma \in \mathbb{R}^{m \times n}$ is a rectangular diagonal matrix with nonnegative diagonal entries $\sigma_1 \ge \sigma_2 \ge \cdots \ge \sigma_r > 0$ (and zeros beyond index $r$), called the **singular values**.

Forming the symmetric positive semidefinite Gram matrices links the SVD directly to the spectral theorem:

$$
A^\top A = V(\Sigma^\top \Sigma)V^\top, \qquad AA^\top = U(\Sigma \Sigma^\top)U^\top, \qquad \mathbf{u}_i = \frac{1}{\sigma_i}A\mathbf{v}_i \quad (1 \le i \le r).
$$

Thus the squared singular values $\sigma_i^2$ are the positive eigenvalues shared by $A^\top A$ and $AA^\top$; their zero eigenvalue multiplicities can differ when $m \ne n$ (because $A^\top A$ is $n \times n$ while $AA^\top$ is $m \times m$). The columns $\mathbf{v}_1, \dots, \mathbf{v}_n$ of $V$ are orthonormal eigenvectors of $A^\top A$ (right singular vectors), and the count of nonzero singular values equals $\operatorname{rank}(A)$. Equivalently, $A = \sigma_1\mathbf{u}_1\mathbf{v}_1^\top + \sigma_2\mathbf{u}_2\mathbf{v}_2^\top + \cdots + \sigma_r\mathbf{u}_r\mathbf{v}_r^\top$ expresses $A$ as a sum of orthogonal rank-one matrices in descending singular-value order. Orthogonal factors $U$ and $V$ may include reflections ($\det = -1$) as well as rotations. Singular values measure algebraic energy, not biological or scientific importance.

**Synthetic data matrix** ($3$ samples by $2$ variables): let $A = \begin{bmatrix}3 & 1 \\ 2 & 2 \\ 1 & 3\end{bmatrix}$. Computing the $2 \times 2$ Gram matrix gives

$$
A^\top A = \begin{bmatrix}14 & 10 \\ 10 & 14\end{bmatrix}, \qquad \operatorname{tr}(A^\top A) = 28, \qquad \det(A^\top A) = 14^2 - 10^2 = 96.
$$

Its eigenvalues are $\lambda_{1,2} = 14 \pm 10 = 24$ and $4$, so the singular values are $\sigma_1 = \sqrt{24} \approx \mathbf{4.8990}$ and $\sigma_2 = \sqrt{4} = \mathbf{2.0}$. The orthonormal eigenvectors of $A^\top A$ and corresponding left singular vectors $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ are

$$
\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix}1 \\ 1\end{bmatrix},
\quad
\mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix}1 \\ -1\end{bmatrix},
\qquad
\mathbf{u}_1 = \frac{1}{\sqrt{3}}\begin{bmatrix}1 \\ 1 \\ 1\end{bmatrix},
\quad
\mathbf{u}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix}1 \\ 0 \\ -1\end{bmatrix}.
$$

## Energy and the best low-rank approximation

Because orthogonal matrices preserve the Frobenius norm ($\|A\|_F^2 = \sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^\top A)$), the total squared matrix energy equals the sum of squared singular values:

$$
\|A\|_F^2 = \sum_{i=1}^r \sigma_i^2.
$$

For the example above, $\|A\|_F^2 = 24 + 4 = 28$, so $\|A\|_F = \sqrt{28} \approx \mathbf{5.2915}$. The **Eckart–Young theorem** states that among all matrices $B$ of rank at most $k$, the truncated SVD $A_k = \sum_{i=1}^k \sigma_i \mathbf{u}_i \mathbf{v}_i^\top$ uniquely minimizes the Frobenius error $\|A - B\|_F$ (when $\sigma_k > \sigma_{k+1}$), with exact approximation error and captured energy fraction:

$$
\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2},
\qquad
\text{Energy fraction} = \frac{\sum_{i=1}^k \sigma_i^2}{\sum_{i=1}^r \sigma_i^2} = \frac{\|A_k\|_F^2}{\|A\|_F^2}.
$$

Here the rank-one approximation and its residual error matrix are

$$
A_1 = \sigma_1\mathbf{u}_1\mathbf{v}_1^\top = \begin{bmatrix}2 & 2 \\ 2 & 2 \\ 2 & 2\end{bmatrix},
\qquad
A - A_1 = \sigma_2\mathbf{u}_2\mathbf{v}_2^\top = \begin{bmatrix}1 & -1 \\ 0 & 0 \\ -1 & 1\end{bmatrix},
$$

so each entry of $A_1$ equals the overall matrix mean $2$, and $\|A - A_1\|_F = \sqrt{4} = \mathbf{2.0} = \sigma_2$. The fraction of squared Frobenius energy captured by the first singular value is $\sigma_1^2 / \|A\|_F^2 = 24/28 \approx \mathbf{0.8571}$, and the relative Frobenius error is $\sigma_2 / \|A\|_F = 2/\sqrt{28} \approx 0.3780$. The singular-value ratio $\kappa_2(A) = \sigma_1 / \sigma_2 = \sqrt{6} \approx 2.4495$ is the $2$-norm condition number of $A$.

## Why it saves storage

An $m \times n$ dense matrix stores $mn$ entries. A rank-$k$ truncated SVD stores $k$ columns of $U$ ($km$ numbers), $k$ columns of $V$ ($kn$ numbers), and $k$ singular values ($k$ numbers), totaling $k(m + n + 1)$ scalars. For a $1000 \times 50$ matrix ($1000$ samples, $50$ variables) with $k = 3$, the approximation stores $3(1000 + 50 + 1) = \mathbf{3{,}153}$ numbers instead of $50{,}000$, a compression factor of $50{,}000 / 3{,}153 \approx \mathbf{15.86}$. Storage decreases only when $k(m + n + 1) < mn$, and the approximation is useful only when the resulting error $\|A - A_k\|_F$ is acceptable for the downstream task. Rapid singular-value decay helps accuracy, but alone does not guarantee fewer stored numbers; noise also need not have a rapidly decaying spectrum. For the tiny $3 \times 2$ example above, rank-one storage requires $1(3 + 2 + 1) = 6$ numbers, equal to the six original entries—a reminder that low-rank storage pays off for large matrices with a few dominant directions.

## Singular values as a diagnostic

A very small trailing singular value signals near rank deficiency: the matrix maps a unit input direction $\mathbf{v}_n$ almost to $\mathbf{0}$ ($\|A\mathbf{v}_n\|_2 = \sigma_n \ll \sigma_1$). For $T = \begin{bmatrix}2 & 2 \\ 1 & 1 \\ 3 & 3.1\end{bmatrix}$, the singular values are $\sigma_1 \approx 5.3487$ and $\sigma_2 \approx \mathbf{0.0418}$, giving a ratio $\sigma_1 / \sigma_2 \approx 128$: the two columns are almost identical, so a regression using both has an unstable difference between its coefficients. The next lesson turns this singular-value ratio into quantitative perturbation bounds.

## Common mistakes

- Taking the singular values of $A$ to be the eigenvalues of $A$ itself (they are the square roots of the eigenvalues of $A^\top A$; non-square matrices do not even have eigenvalues).
- Forgetting the square root: $\sigma_i = \sqrt{\lambda_i(A^\top A)}$.
- Reporting the rank-$k$ Frobenius approximation error as $\sum_{i=k+1}^r \sigma_i^2$ without taking the square root.
- Calling a matrix exactly low rank merely because a few singular values are large while trailing singular values are small but nonzero.
- Truncating a matrix whose singular values decay slowly without checking the residual error.
- Centering data columns before SVD in one analysis and not in another, then comparing singular vectors as if they answered the same question.

## Worked example

**Problem.** For $A = \begin{bmatrix}1 & 1 \\ 1 & -1 \\ 2 & 0\end{bmatrix}$, find the singular values, the fraction of Frobenius energy in the first singular value, and the Frobenius error of the rank-one approximation.

**Step 1: $A^\top A$ and singular values.** Compute

$$
A^\top A = \begin{bmatrix}1 & 1 & 2 \\ 1 & -1 & 0\end{bmatrix}\begin{bmatrix}1 & 1 \\ 1 & -1 \\ 2 & 0\end{bmatrix} = \begin{bmatrix}6 & 0 \\ 0 & 2\end{bmatrix}.
$$

Its eigenvalues are $6$ and $2$, so $\sigma_1 = \mathbf{\sqrt{6} \approx 2.4495}$ and $\sigma_2 = \sqrt{2} \approx 1.4142$.

**Step 2: energy.** The squared Frobenius norm is $\|A\|_F^2 = 1 + 1 + 1 + 1 + 4 + 0 = 8$, so the first singular value captures $\sigma_1^2 / \|A\|_F^2 = 6/8 = \mathbf{0.75}$ of the total energy.

**Step 3: error.** Because $\mathbf{v}_1 = (1, 0)^\top$ and $\mathbf{v}_2 = (0, 1)^\top$, the rank-one approximation keeps the first column and drops the second:

$$
A_1 = \begin{bmatrix}1 & 0 \\ 1 & 0 \\ 2 & 0\end{bmatrix},
\qquad
A - A_1 = \begin{bmatrix}0 & 1 \\ 0 & -1 \\ 0 & 0\end{bmatrix},
\qquad
\|A - A_1\|_F = \sqrt{2} \approx \mathbf{1.4142} = \sigma_2.
$$

## Limits of this lesson

All numbers are synthetic. The lesson computes singular values via $A^\top A$ for small hand examples, which squares the condition number and is not how numerical software works; production libraries compute the SVD directly on $A$ via bidiagonalization and orthogonal transformations, and choosing a truncation rank $k$ in real problems requires domain and validation criteria beyond an arbitrary energy threshold.
