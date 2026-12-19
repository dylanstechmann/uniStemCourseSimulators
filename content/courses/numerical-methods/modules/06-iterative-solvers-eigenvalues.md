# Iterative Linear Solvers and Eigenvalue Algorithms: Jacobi, Gauss-Seidel, CG, and QR Iteration

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Stationary Splittings: Jacobi, Gauss-Seidel, and SOR

For large sparse matrices arising from PDE discretizations ($n \sim 10^5$–$10^8$), dense $LU$ fill-in is prohibitive. Splitting $A = M - N$ with an easily invertible preconditioner $M$ yields the stationary iteration $x^{(k+1)} = M^{-1} N x^{(k)} + M^{-1} b$. Defining the iteration matrix $G = M^{-1} N$ and error $e^{(k)} = x^{(k)} - x^*$, we obtain $e^{(k)} = G^k e^{(0)}$, which converges for every initial guess $x^{(0)}$ if and only if the **spectral radius** satisfies:

$$\rho(G) = \max_i |\lambda_i(G)| < 1.$$

Decomposing $A = D - L - U$ (diagonal $D$, strictly lower $-L$, strictly upper $-U$):
- **Jacobi:** $M = D$, $G_J = D^{-1}(L + U)$.
- **Gauss-Seidel:** $M = D - L$, $G_{GS} = (D - L)^{-1} U$.
- **Successive Over-Relaxation (SOR):** $M = \frac{1}{\omega}D - L$, updating $x^{(k+1)} = (1 - \omega)x^{(k)} + \omega x_{\text{GS}}^{(k+1)}$, convergent only for $0 < \omega < 2$. For consistently ordered SPD matrices, optimal $\omega_{\text{opt}} = \frac{2}{1 + \sqrt{1 - \rho(G_J)^2}}$ dramatically accelerates convergence.

Strict diagonal dominance ($|a_{ii}| > \sum_{j \neq i} |a_{ij}|$) suffices for convergence of both Jacobi and Gauss-Seidel.

## 2. Conjugate Gradient (CG) and Energy-Norm Contraction

When $A$ is symmetric positive definite (SPD), minimizing $\phi(x) = \frac{1}{2} x^T A x - b^T x$ over Krylov subspaces $\mathcal{K}_k(A, r_0) = \operatorname{span}\{r_0, Ar_0, \dots, A^{k-1}r_0\}$ produces the **Conjugate Gradient (CG)** method. CG generates $A$-orthogonal search directions ($p_i^T A p_j = 0$) in $O(\text{nnz}(A))$ work per step and exact-arithmetic termination in at most $n$ steps. More importantly, after $k$ iterations, its $A$-norm error $\|e_k\|_A = \sqrt{e_k^T A e_k}$ obeys the minimax Chebyshev bound:

$$\|e_k\|_A \le 2 \left(\frac{\sqrt{\kappa_2(A)} - 1}{\sqrt{\kappa_2(A)} + 1}\right)^k \|e_0\|_A.$$

Because the factor depends on $\sqrt{\kappa_2(A)}$ rather than $\kappa_2(A)$, CG requires $O(\sqrt{\kappa})$ iterations to cut error by a fixed factor—compared to $O(\kappa)$ for steepest descent. Preconditioning $M^{-1} A$ with an SPD preconditioner $M \approx A$ lowers $\kappa(M^{-1}A)$ and accelerates convergence proportionally.

## 3. Power Method, Shifted Inverse Iteration, Rayleigh Quotients, and QR Eigenvalues

Finding eigenpairs $Ax = \lambda x$ relies on iterative subspaces because Abel's theorem forbids closed-form radical roots for degree $\ge 5$:
- **Power iteration:** Normalizing $v_{k+1} = A v_k / \|A v_k\|_2$ converges to the dominant eigenvector $q_1$ at linear rate $|\lambda_2 / \lambda_1|^k$.
- **Rayleigh quotient:** For any nonzero vector $v$, $\mu(v) = \frac{v^T A v}{v^T v}$. When $A$ is symmetric and $v$ is within angle $\theta$ of an eigenvector, $|\mu(v) - \lambda| = O(\theta^2)$—*squaring* the accuracy! Combining Rayleigh quotient updates with **shifted inverse iteration** $(A - \mu_k I)w = v_k$ achieves **cubic** convergence ($O(\epsilon^3)$) for symmetric matrices.
- **QR algorithm:** Reducing $A$ to upper Hessenberg (or symmetric tridiagonal) form and iterating shifted $A_k - \sigma_k I = Q_k R_k$, $A_{k+1} = R_k Q_k + \sigma_k I$ preserves eigenvalues via orthogonal similarity and computes the full spectrum in $O(n^3)$ FLOPs ($O(n^2)$ if symmetric tridiagonal).

## 4. Worked Example: Jacobi Spectral Radius, CG Bound, and Rayleigh Quotient Accuracy

1. **2×2 Jacobi vs. Gauss-Seidel:** Let $A = \begin{bmatrix} 4 & -1 \\ -1 & 4 \end{bmatrix}$. Then $G_J = \begin{bmatrix} 0 & 1/4 \\ 1/4 & 0 \end{bmatrix}$ has eigenvalues $\pm 0.25$, so $\rho(G_J) = 0.25$. For Gauss-Seidel, $G_{GS} = \begin{bmatrix} 4 & 0 \\ -1 & 4 \end{bmatrix}^{-1} \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 1/4 \\ 0 & 1/16 \end{bmatrix}$, giving $\rho(G_{GS}) = 1/16 = 0.0625 = \rho(G_J)^2$ (twice as fast per sweep).
2. **CG error bound:** For an SPD matrix with $\kappa_2(A) = 81$ after $k = 10$ CG steps:
   $$\frac{\sqrt{81} - 1}{\sqrt{81} + 1} = \frac{8}{10} = 0.80 \implies \frac{\|e_{10}\|_A}{\|e_0\|_A} \le 2\,(0.80)^{10} \approx 0.21475.$$
3. **Rayleigh quotient accuracy:** For $A = \operatorname{diag}(10, 2)$ and $v = [1, 0.1]^T$, $\|v\|_2^2 = 1.01$ and $v^T A v = 10(1)^2 + 2(0.1)^2 = 10.02$, so $\mu(v) = 10.02 / 1.01 = 9.920792$, an error of $0.0792$ even though the vector perturbation is $0.10$.

## 5. Model Assumptions and Scope Boundaries

Standard CG requires exact symmetry and positive definiteness; nonsymmetric systems require GMRES or BiCGSTAB. Stationary splitting convergence proofs apply to exact matrix-vector products; finite-precision CG can lose Krylov orthogonality after many steps, requiring periodic residual re-computation $r_k = b - A x_k$. All examples are synthetic numerical illustrations.
