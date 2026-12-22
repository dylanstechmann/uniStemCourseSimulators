# Numerical eigenproblems: direction convergence and residual evidence

**Status:** original instruction and public practice developed with substantial AI assistance. This week-11 reading uses exact small matrices and local calculations. It builds on Linear Algebra's eigenvector definitions and the numerical conditioning/solver readings. No learner implementation is executed or automatically certified.

## State the mathematical target

An eigenpair $(\lambda, \mathbf{v})$ of a square matrix $\mathbf{A} \in \mathbb{R}^{n \times n}$ satisfies $\mathbf{A}\mathbf{v} = \lambda \mathbf{v}$ with $\mathbf{v} \ne \mathbf{0}$. Multiplying $\mathbf{v}$ by any nonzero scalar $\alpha \ne 0$ describes the same eigenvector direction, so comparing raw vector components without a normalization convention can be misleading. Numerical routines typically return normalized vectors ($\|\mathbf{v}\| = 1$), and even then an overall sign ($\pm 1$) or complex phase ($e^{i\phi}$) can differ.

For the symmetric matrix

$$
\mathbf{A} = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}, \qquad \mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}\;(\lambda_1 = 4), \qquad \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}\;(\lambda_2 = 2),
$$

$\mathbf{v}_1$ gives the same-sign mode and $\mathbf{v}_2$ gives the opposing-sign mode. These facts can be verified by direct multiplication without forming a characteristic polynomial. In a continuous-time decay model $\mathbf{x}' = -\mathbf{A}\mathbf{x}$, they correspond to exponential decay rates $4$ and $2$ ($e^{-4t}$ and $e^{-2t}$); a dominant eigenvalue of $\mathbf{A}$ is not necessarily the slowest decay rate of $-\mathbf{A}$.

## Derive power iteration from the mode decomposition

Suppose $\mathbf{A}$ is diagonalizable with eigenbasis $\{\mathbf{v}_1, \dots, \mathbf{v}_n\}$ ordered by magnitude $|\lambda_1| > |\lambda_2| \ge \dots \ge |\lambda_n|$. Expanding any starting vector $\mathbf{x}^{(0)} = \sum_{j=1}^n c_j \mathbf{v}_j$ with $c_1 \ne 0$ gives, after $k$ unnormalized multiplications,

$$
\mathbf{A}^k \mathbf{x}^{(0)} = \sum_{j=1}^{n} c_j \lambda_j^k \mathbf{v}_j = \lambda_1^k \left[c_1 \mathbf{v}_1 + \sum_{j=2}^{n} c_j \left(\frac{\lambda_j}{\lambda_1}\right)^k \mathbf{v}_j\right].
$$

Every subdominant modal coefficient decays geometrically at rate $|\lambda_j / \lambda_1|^k$, so convergence to the dominant direction $\operatorname{span}\{\mathbf{v}_1\}$ is governed by the spectral ratio $|\lambda_2 / \lambda_1| < 1$. For our symmetric $\mathbf{A}$ and $\mathbf{x}^{(0)} = [1, 0]^\top = 0.5[1, 1]^\top + 0.5[1, -1]^\top$, we obtain $\mathbf{A}^k \mathbf{x}^{(0)} = 0.5 \cdot 4^k [1, 1]^\top + 0.5 \cdot 2^k [1, -1]^\top$, so the unwanted mode shrinks by $(2/4)^k = 2^{-k}$.

Repeatedly multiplying without normalization can overflow or underflow when $|\lambda_1|^k$ grows or shrinks. **Normalized power iteration** rescales at every step using a declared norm (such as $\|\cdot\|_\infty$ or $\|\cdot\|_2$):

$$
\mathbf{w}^{(k+1)} = \mathbf{A}\mathbf{q}^{(k)}, \qquad \mathbf{q}^{(k+1)} = \frac{\mathbf{w}^{(k+1)}}{\|\mathbf{w}^{(k+1)}\|}.
$$

With infinity normalization starting from $\mathbf{q}^{(0)} = [1, 0]^\top$, the first product $[3, 1]^\top$ normalizes to $[1, 1/3]^\top$ and the second $[10/3, 2]^\top$ normalizes to $[1, 3/5]^\top$. The first component stays fixed at $1$ by convention; the direction converges toward $[1, 1]^\top$.

Power iteration targets a uniquely dominant eigenvalue in magnitude when the initial vector has a nonzero component along its eigenvector ($c_1 \ne 0$) and the relevant decomposition behaves appropriately. Starting exactly from $[1, -1]^\top$ ($c_1 = 0$) stays in the eigenvalue-$2$ direction. Roundoff might perturb that special start, but it is not a sound convergence guarantee. An algorithm's assumptions belong in the explanation.

## Estimate an eigenvalue with a Rayleigh quotient

For a nonzero real vector $\mathbf{v}$, the **Rayleigh quotient** is the least-squares scalar minimizing $\|\mathbf{A}\mathbf{v} - \rho\mathbf{v}\|_2$:

$$
\rho(\mathbf{v}) = \frac{\mathbf{v}^\top \mathbf{A} \mathbf{v}}{\mathbf{v}^\top \mathbf{v}}, \qquad \rho(\alpha \mathbf{v}) = \rho(\mathbf{v}) \quad (\forall\,\alpha \ne 0).
$$

At $\mathbf{v} = [1, 0]^\top$, $\rho(\mathbf{v}) = 3$. At the first unnormalized product $[3, 1]^\top$, $\rho = 36/10 = 3.6$. At the second product $[10, 6]^\top$, $\rho = 528/136 = 66/17 \approx 3.88235294$. Scaling $\mathbf{v}$ does not change the quotient.

For a real symmetric matrix $\mathbf{A} = \mathbf{A}^\top$, the Rayleigh quotient is stationary at every eigenvector ($\nabla \rho(\mathbf{v}_i) = \mathbf{0}$), so a small angle $\theta$ between $\mathbf{v}$ and $\mathbf{v}_i$ yields a **quadratic** eigenvalue error $|\rho(\mathbf{v}) - \lambda_i| = O(\theta^2)$. This helps explain why eigenvalue estimates can appear converged to many digits while the eigenvector direction still changes at $O(\theta)$. Do not treat a stable quotient alone as proof that a mode shape is accurate.

## Check the defining equation

Given a nonzero vector $\mathbf{v}$ and an eigenvalue estimate $\hat{\lambda}$, form the eigenpair residual $\mathbf{r} = \mathbf{A}\mathbf{v} - \hat{\lambda}\mathbf{v}$ and its scale-aware relative residual (assuming $\|\mathbf{A}\|\,\|\mathbf{v}\| > 0$):

$$
\mathbf{r} = \mathbf{A}\mathbf{v} - \hat{\lambda}\mathbf{v}, \qquad \eta_{\text{eig}} = \frac{\|\mathbf{r}\|}{\|\mathbf{A}\|\,\|\mathbf{v}\|}.
$$

State the norm; changing norms changes the reported number. For $\mathbf{v} = [1, 0.5]^\top$ and $\hat{\lambda} = 3.8$, $\mathbf{A}\mathbf{v} = [3.5, 2.5]^\top$, so $\mathbf{r} = [-0.3, 0.6]^\top$. With infinity norms, $\|\mathbf{A}\|_\infty = 4$, $\|\mathbf{v}\|_\infty = 1$, $\|\mathbf{r}\|_\infty = 0.6$, and the relative residual is $\eta_{\text{eig}} = 0.6 / 4 = 0.15$. The pair does not nearly satisfy the equation on this scale. Reporting only the approximate eigenvalue $3.8$ conceals that evidence.

For real symmetric $\mathbf{A}$, an orthonormal eigendecomposition implies the **Krylov–Bogoliubov eigenvalue proximity bound**:

$$
\min_{1 \le j \le n} |\lambda_j - \rho(\mathbf{v})| \le \frac{\|\mathbf{A}\mathbf{v} - \rho(\mathbf{v})\mathbf{v}\|_2}{\|\mathbf{v}\|_2} = \frac{\|\mathbf{r}\|_2}{\|\mathbf{v}\|_2}.
$$

This statement guarantees that *some* eigenvalue lies near $\rho(\mathbf{v})$; it does not uniquely identify an individual eigenvector. If eigenvalues are clustered, an approximate invariant subspace can be meaningful even when an individual direction is sensitive. Nonsymmetric and defective matrices need a more careful conditioning analysis (such as eigenvector condition numbers and pseudospectra); this symmetric bound must not be applied indiscriminately.

## What happens without a unique dominant magnitude?

For $\operatorname{diag}(2, -2)$ and start $[1, 1]^\top$, successive normalized products alternate between $[1, -1]^\top$ and $[1, 1]^\top$. Magnitudes do not separate ($|\lambda_2 / \lambda_1| = 1$), and ordinary power iteration does not converge to a single direction. A negative uniquely dominant eigenvalue also flips the vector sign each step, although its direction up to sign converges. A convergence test should account for this sign ambiguity (comparing $\min(\|\mathbf{q}^{(k+1)} - \mathbf{q}^{(k)}\|, \|\mathbf{q}^{(k+1)} + \mathbf{q}^{(k)}\|)$ or monitoring $\|\mathbf{r}\|$) instead of interpreting a sign flip as a physical mode reversal.

Complex conjugate dominant pairs can produce rotating real iterates. Multiple or nearly equal dominant magnitudes slow or defeat the simplest iteration. A maximum iteration count and a residual-based status are therefore part of an implementation, not optional decoration.

## Inverse iteration is a solve at each step

To target the eigenvalue closest to a chosen shift $\sigma \in \mathbb{R}$, **shifted inverse iteration** repeatedly solves a linear system and normalizes:

$$
(\mathbf{A} - \sigma \mathbf{I})\mathbf{w}^{(k+1)} = \mathbf{q}^{(k)}, \qquad \mathbf{q}^{(k+1)} = \frac{\mathbf{w}^{(k+1)}}{\|\mathbf{w}^{(k+1)}\|}.
$$

Because $(\mathbf{A} - \sigma \mathbf{I})^{-1} \mathbf{v}_j = (\lambda_j - \sigma)^{-1} \mathbf{v}_j$, the eigenvalue closest to $\sigma$ becomes the dominant eigenvalue of the shifted inverse operator. Do not form $(\mathbf{A} - \sigma \mathbf{I})^{-1}$ explicitly; compute one LU factorization of $\mathbf{A} - \sigma\mathbf{I}$ and reuse triangular solves when $\sigma$ is fixed.

For $\mathbf{A} = \operatorname{diag}(2, 5)$, $\sigma = 1$ and start $\mathbf{q}^{(0)} = [1, 1]^\top$, one solve gives $\mathbf{w}^{(1)} = [(2-1)^{-1}, (5-1)^{-1}]^\top = [1, 0.25]^\top$. Infinity normalization leaves those values unchanged, and the direction moves rapidly toward the eigenvalue-$2$ mode (contraction factor $1/4$ per step). Choosing $\sigma$ exactly equal to an eigenvalue makes $\mathbf{A} - \sigma\mathbf{I}$ singular, so the displayed solve is not defined. Choosing a very close shift can also make the solve ill-conditioned. A useful mathematical transformation can create a demanding numerical subproblem.

## A local verification workflow

Implement a matrix-vector product and normalization separately. Check dimensions, finite values, a nonzero initial vector and a nonzero product norm before division. Each iteration should retain enough information to report the quotient, residual and convergence status. Test on a diagonal matrix with known eigenpairs, the symmetric coupled example above, a deliberately unfavorable start and equal dominant magnitudes.

An invariant test is stronger than matching one library's sign convention. Verify $\mathbf{A}\mathbf{v} \approx \lambda\mathbf{v}$ and normalize consistently. Compare small problems with an independent direct calculation. A production library's output is useful evidence, but it is not a substitute for checking that the matrix represents the intended physical operator, boundary conditions and units.

## Practice and interpretation

Use $\mathbf{A} = \begin{bmatrix} 4 & 1 \\ 1 & 4 \end{bmatrix}$ and start $[1, 0]^\top$ as a separate rehearsal. Identify both eigenpairs, carry out two products and compute the second Rayleigh quotient. Derive the modal convergence factor $|\lambda_2 / \lambda_1|$ from the eigenvalues rather than guessing it from one rounded iterate. For a proposed pair $\mathbf{v} = [1, 0]^\top$, $\hat{\lambda} = 4$, compute the residual norm and its infinity-norm scale.

If this $\mathbf{A}$ enters $\mathbf{x}' = -\mathbf{A}\mathbf{x}$, state which mode decays more slowly and why power iteration on $\mathbf{A}$ emphasizes a different rate. Distinguish numerical mode evidence, time-scale interpretation and validation of the model that produced $\mathbf{A}$. A correct eigenvalue computation cannot establish that the model includes all relevant mechanisms.

## Scope and attribution

The official [MIT OCW 2.086 Fall 2014 calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/) includes numerical eigenproblems with ODEs. The local reading covers power/inverse iteration and residual checks, not a full QR algorithm, large-scale Krylov methods or arbitrary nonsymmetric sensitivity. Its examples, explanations and practice are original CC BY 4.0 material authored with AI assistance. No comparator problems, code or instructional text were imported; qualified review and measured workload remain open.
