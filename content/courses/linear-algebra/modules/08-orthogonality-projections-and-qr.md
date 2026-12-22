# Orthogonality, projections and QR: the geometry behind least squares

Least squares has a geometric meaning that makes it transparent to interpret, verify, and compute stably. The fitted vector is the closest point to the data in the subspace the model can reach, the residual is perpendicular to that subspace, and an orthonormal basis turns projection into reading off inner products. This lesson derives orthogonal projection onto a line and onto a subspace, builds an orthonormal basis by Gram–Schmidt, writes the result as the $QR$ factorization, and solves a small line-fitting problem without forming the normal equations. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the orthogonal projection of a vector onto another and verify that the residual is orthogonal to it.
2. Build an orthonormal basis for two vectors by Gram–Schmidt and write the $QR$ factorization.
3. Solve a least-squares problem by back-substitution with $R$ and compute the residual norm.

## Projection onto a vector and onto a subspace

To find the closest scalar multiple $\mathbf{p} = \hat{x}\mathbf{a}$ of a nonzero vector $\mathbf{a}$ to $\mathbf{b}$, require the residual $\mathbf{r} = \mathbf{b} - \hat{x}\mathbf{a}$ to be orthogonal to $\mathbf{a}$ ($\mathbf{a}^\top(\mathbf{b} - \hat{x}\mathbf{a}) = 0$). Solving for $\hat{x}$ gives the orthogonal projection onto the line spanned by $\mathbf{a}$:

$$
\hat{x} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}},
\qquad
\mathbf{p} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}}\mathbf{a} = P_{\mathbf{a}}\mathbf{b},
\qquad
P_{\mathbf{a}} = \frac{\mathbf{a}\mathbf{a}^\top}{\mathbf{a}^\top\mathbf{a}}.
$$

The rank-1 projection matrix $P_{\mathbf{a}}$ is symmetric ($P_{\mathbf{a}}^\top = P_{\mathbf{a}}$) and idempotent ($P_{\mathbf{a}}^2 = P_{\mathbf{a}}$). More generally, for any matrix $A \in \mathbb{R}^{m \times n}$ with full column rank, the orthogonal projection matrix onto $C(A)$ is

$$
P = A(A^\top A)^{-1}A^\top, \qquad P^\top = P, \qquad P^2 = P, \qquad \mathbf{r} = (I - P)\mathbf{b} \perp C(A).
$$

**Synthetic vectors:** let $\mathbf{a} = (1, 2, 2)^\top$ and $\mathbf{b} = (4, 1, 2)^\top$. Then $\mathbf{a}^\top\mathbf{b} = 4 + 2 + 4 = 10$ and $\mathbf{a}^\top\mathbf{a} = 1 + 4 + 4 = 9$, so the projection coefficient is $10/9 \approx \mathbf{1.1111}$ and $\mathbf{p} = (1.1111, 2.2222, 2.2222)^\top$. The residual is $\mathbf{r} = \mathbf{b} - \mathbf{p} = (2.8889, -1.2222, -0.2222)^\top$ with Euclidean norm $\|\mathbf{r}\|_2 = \sqrt{89/9} \approx \mathbf{3.1447}$, and $\mathbf{a}^\top\mathbf{r} = 0$, confirming orthogonality. Because $\mathbf{p} \perp \mathbf{r}$, the Pythagorean theorem holds identically: $\|\mathbf{b}\|_2^2 = \|\mathbf{p}\|_2^2 + \|\mathbf{r}\|_2^2$.

## Orthonormal bases and Gram–Schmidt

Vectors $\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_n$ are **orthonormal** if $\mathbf{q}_i^\top\mathbf{q}_j = \delta_{ij}$ (each has unit length $\|\mathbf{q}_i\|_2 = 1$ and distinct vectors are orthogonal). Collecting them as the columns of $Q \in \mathbb{R}^{m \times n}$ gives $Q^\top Q = I_n$, so the projection matrix onto $C(Q)$ simplifies to $P = Q(Q^\top Q)^{-1}Q^\top = QQ^\top$ and each coordinate of $\mathbf{b}$ along $\mathbf{q}_i$ is simply $\mathbf{q}_i^\top\mathbf{b}$, with no linear system to invert.

Classical Gram–Schmidt converts linearly independent columns $\mathbf{a}_1, \mathbf{a}_2$ into an orthonormal pair spanning the same column space:

$$
\mathbf{q}_1 = \frac{\mathbf{a}_1}{\|\mathbf{a}_1\|_2},
\qquad
\mathbf{v}_2 = \mathbf{a}_2 - (\mathbf{q}_1^\top\mathbf{a}_2)\mathbf{q}_1,
\qquad
\mathbf{q}_2 = \frac{\mathbf{v}_2}{\|\mathbf{v}_2\|_2}.
$$

**Synthetic line-fitting problem:** fit $y = \beta_0 + \beta_1 x$ to the points $(1, 1)$, $(2, 2)$, $(3, 2)$. The design matrix $A$ has columns $\mathbf{a}_1 = (1, 1, 1)^\top$ and $\mathbf{a}_2 = (1, 2, 3)^\top$, with $\mathbf{b} = (1, 2, 2)^\top$. Here $\|\mathbf{a}_1\|_2 = \sqrt{3} \approx 1.7321$, so $\mathbf{q}_1 = \frac{1}{\sqrt{3}}(1, 1, 1)^\top$. The component of $\mathbf{a}_2$ along $\mathbf{q}_1$ is $\mathbf{q}_1^\top\mathbf{a}_2 = 6/\sqrt{3} = 2\sqrt{3} \approx 3.4641$, leaving

$$
\mathbf{v}_2 = \mathbf{a}_2 - (\mathbf{q}_1^\top\mathbf{a}_2)\mathbf{q}_1 = \begin{bmatrix}1 \\ 2 \\ 3\end{bmatrix} - 2\begin{bmatrix}1 \\ 1 \\ 1\end{bmatrix} = \begin{bmatrix}-1 \\ 0 \\ 1\end{bmatrix},
\qquad
\|\mathbf{v}_2\|_2 = \sqrt{2} \approx 1.4142,
\qquad
\mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix}-1 \\ 0 \\ 1\end{bmatrix}.
$$

## The QR factorization

Collecting the norms and Gram–Schmidt projections into an upper-triangular factor $R \in \mathbb{R}^{n \times n}$ expresses $A$ as the thin $QR$ factorization $A = QR$ with $Q^\top Q = I_n$:

$$
A = QR,
\qquad
Q = \begin{bmatrix}
1/\sqrt{3} & -1/\sqrt{2} \\
1/\sqrt{3} & 0 \\
1/\sqrt{3} & 1/\sqrt{2}
\end{bmatrix},
\qquad
R = \begin{bmatrix}
\|\mathbf{a}_1\|_2 & \mathbf{q}_1^\top\mathbf{a}_2 \\
0 & \|\mathbf{v}_2\|_2
\end{bmatrix}
=
\begin{bmatrix}
\sqrt{3} & 2\sqrt{3} \\
0 & \sqrt{2}
\end{bmatrix}
\approx
\begin{bmatrix}
1.7321 & 3.4641 \\
0 & 1.4142
\end{bmatrix}.
$$

Substituting $A = QR$ and $Q^\top Q = I_n$ into the normal equations $A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}$ cancels $R^\top$ (since $R$ is invertible when $A$ has full column rank):

$$
R^\top (Q^\top Q) R\hat{\mathbf{x}} = R^\top Q^\top\mathbf{b} \implies R\hat{\mathbf{x}} = Q^\top\mathbf{b}.
$$

Equivalently, $Q^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$ sets the component of the residual inside $C(A)$ to zero. For the line-fitting data, $Q^\top\mathbf{b} = (\mathbf{q}_1^\top\mathbf{b}, \mathbf{q}_2^\top\mathbf{b})^\top = (5/\sqrt{3}, 1/\sqrt{2})^\top \approx (2.8868, 0.7071)^\top$. Back-substitution on $R\hat{\mathbf{x}} = Q^\top\mathbf{b}$ yields

$$
\hat{\beta}_1 = \frac{1/\sqrt{2}}{\sqrt{2}} = \frac{0.7071}{1.4142} = \mathbf{0.5000},
\qquad
\hat{\beta}_0 = \frac{5/\sqrt{3} - (2\sqrt{3})(0.5000)}{\sqrt{3}} = \frac{2.8868 - 3.4641 \times 0.5000}{1.7321} = \mathbf{0.6667},
$$

giving the fitted line $\hat{y} = 0.6667 + 0.5x$. Because $\hat{\mathbf{b}} = QQ^\top\mathbf{b}$ has $\|\hat{\mathbf{b}}\|_2^2 = \|Q^\top\mathbf{b}\|_2^2$, the Pythagorean theorem gives the residual norm without forming $\hat{\mathbf{b}}$ explicitly:

$$
\|\mathbf{r}\|_2^2 = \|\mathbf{b}\|_2^2 - \|Q^\top\mathbf{b}\|_2^2 = 9 - \left(\frac{25}{3} + \frac{1}{2}\right) = 9 - (8.3333 + 0.5000) = 0.1667 \implies \|\mathbf{r}\|_2 = \mathbf{0.4082}.
$$

## Why use QR

For full column rank, explicitly forming the Gram matrix $A^\top A$ squares the $2$-norm condition number relative to $A$ ($\kappa_2(A^\top A) = \kappa_2(A)^2$, derived in a later lesson), so a fit that is only mildly delicate can lose significant digits in finite precision. Solving $R\hat{\mathbf{x}} = Q^\top\mathbf{b}$ avoids forming $A^\top A$ and is the standard numerical route for dense least-squares problems. Orthogonal projection by $Q^\top$ preserves Euclidean norms ($\|Q\mathbf{z}\|_2 = \|\mathbf{z}\|_2$), and $R$ retains the exact same singular values and conditioning as $A$ ($\kappa_2(R) = \kappa_2(A)$), so QR avoids added numerical sensitivity from forming $A^\top A$ while leaving measurement sensitivity unchanged.

## Common mistakes

- Dividing by $\mathbf{a}^\top\mathbf{b}$ instead of $\mathbf{a}^\top\mathbf{a}$ in the projection coefficient.
- Normalizing $\mathbf{q}_2$ before subtracting its component along $\mathbf{q}_1$, or forgetting to normalize $\mathbf{v}_2$ afterward.
- Calling a set orthonormal when its vectors are orthogonal but do not have unit length.
- Applying Gram–Schmidt to linearly dependent columns: encountering $\mathbf{v}_2 = \mathbf{0}$ signals linear dependence.
- Reading the residual norm from the fitted parameters $\hat{\mathbf{x}}$ instead of from $\sqrt{\|\mathbf{b}\|_2^2 - \|Q^\top\mathbf{b}\|_2^2}$.
- Forgetting that $R$ is upper triangular and attempting forward substitution from the top row instead of back-substitution from the bottom row.

## Worked example

**Problem.** Project $\mathbf{b} = (1, 4, 1)^\top$ onto $\mathbf{a} = (2, 1, 2)^\top$, and then solve $R\mathbf{x} = Q^\top\mathbf{b}$ for the $2 \times 2$ problem $A = \begin{bmatrix}3 & 1 \\ 0 & 2\end{bmatrix}$, $\mathbf{b} = (6, 4)^\top$.

**Step 1: projection.** Compute $\mathbf{a}^\top\mathbf{b} = 2(1) + 1(4) + 2(1) = 8$ and $\mathbf{a}^\top\mathbf{a} = 4 + 1 + 4 = 9$, so the projection coefficient is $8/9 \approx \mathbf{0.8889}$:

$$
\mathbf{p} = \frac{8}{9}\begin{bmatrix}2 \\ 1 \\ 2\end{bmatrix} \approx \begin{bmatrix}1.7778 \\ 0.8889 \\ 1.7778\end{bmatrix},
\qquad
\mathbf{r} = \mathbf{b} - \mathbf{p} \approx \begin{bmatrix}-0.7778 \\ 3.1111 \\ -0.7778\end{bmatrix},
\qquad
\|\mathbf{r}\|_2 \approx 3.2998.
$$

**Step 2: QR.** Here $\mathbf{a}_1 = (3, 0)^\top$ has $\|\mathbf{a}_1\|_2 = 3$, giving $\mathbf{q}_1 = (1, 0)^\top$; then $\mathbf{q}_1^\top\mathbf{a}_2 = 1$, $\mathbf{v}_2 = (1, 2)^\top - (1, 0)^\top = (0, 2)^\top$, and $\mathbf{q}_2 = (0, 1)^\top$. Thus $Q = I_2$, $R = \begin{bmatrix}3 & 1 \\ 0 & 2\end{bmatrix}$, and $Q^\top\mathbf{b} = (6, 4)^\top$.

**Step 3: back-substitution.** Solving $R\mathbf{x} = Q^\top\mathbf{b}$ from bottom to top yields $x_2 = 4/2 = 2$ and $x_1 = (6 - 1 \cdot 2)/3 = 4/3 \approx \mathbf{1.3333}$.

## Limits of this lesson

All numbers are synthetic. The lesson treats real vectors and small examples in exact arithmetic; classical Gram–Schmidt loses orthogonality in floating-point arithmetic for nearly dependent columns, so numerical libraries compute $Q$ and $R$ using modified Gram–Schmidt, Givens rotations, or Householder reflections.
