# Iterative Linear Solvers and Eigenvalue Algorithms: Jacobi, Gauss-Seidel, CG, and QR Iteration

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Stationary Splittings: Jacobi, Gauss–Seidel, and SOR

For large sparse matrices arising from PDE discretizations ($n \sim 10^5\text{–}10^8$), dense $LU$ fill-in is prohibitive. Splitting $A = M - N$ with an easily invertible preconditioner $M$ yields the stationary iteration $x^{(k+1)} = M^{-1} N x^{(k)} + M^{-1} b$. Defining the iteration matrix $G = M^{-1} N = I - M^{-1}A$ and error $e^{(k)} = x^{(k)} - x^*$, we obtain $e^{(k)} = G^k e^{(0)}$, which converges for every initial guess $x^{(0)}$ if and only if the **spectral radius** satisfies $\rho(G) = \max_i |\lambda_i(G)| < 1$.

Decomposing $A = D - L - U$ (diagonal $D$, strictly lower $-L$, strictly upper $-U$):
- **Jacobi:** $M = D$, $G_J = D^{-1}(L + U)$.
- **Gauss–Seidel:** $M = D - L$, $G_{GS} = (D - L)^{-1} U$.
- **Successive Over-Relaxation (SOR):** $M = \frac{1}{\omega} D - L$, updating $x^{(k+1)} = (1 - \omega)x^{(k)} + \omega x_{\mathrm{GS}}^{(k+1)}$, convergent only for $0 < \omega < 2$. For consistently ordered SPD matrices, optimal $\omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \rho(G_J)^2}}$ accelerates convergence dramatically.

Strict diagonal dominance ($|a_{ii}| > \sum_{j \neq i} |a_{ij}|$) guarantees convergence of both Jacobi and Gauss–Seidel.

## 2. Conjugate Gradient (CG) and Krylov Energy-Norm Contraction

When $A$ is symmetric positive definite (SPD), minimizing the quadratic energy $\phi(x) = \frac{1}{2} x^T A x - b^T x$ over the Krylov subspace $\mathcal{K}_k(A, r_0) = \operatorname{span}\{r_0, Ar_0, \dots, A^{k-1}r_0\}$ produces the **Conjugate Gradient (CG)** method. CG generates $A$-orthogonal search directions ($p_i^T A p_j = 0$) in $O(\operatorname{nnz}(A))$ work per step and terminates in at most $n$ steps in exact arithmetic. After $k$ iterations, its $A$-norm error $\|e_k\|_A = \sqrt{e_k^T A e_k}$ obeys the minimax Chebyshev bound:

$$\|e_k\|_A \le 2 \left(\frac{\sqrt{\kappa_2(A)} - 1}{\sqrt{\kappa_2(A)} + 1}\right)^k \|e_0\|_A.$$

Because the contraction factor depends on $\sqrt{\kappa_2(A)}$ rather than $\kappa_2(A)$, CG requires $O(\sqrt{\kappa})$ iterations to cut error by a fixed factor—compared to $O(\kappa)$ for steepest descent. Preconditioning $M^{-1} A$ with an SPD preconditioner $M \approx A$ lowers $\kappa(M^{-1}A)$ and accelerates convergence proportionally.

## 3. Power Method, Shifted Inverse Iteration, Rayleigh Quotients, and QR Eigenvalues

Computing eigenpairs $Ax = \lambda x$ relies on iterative subspaces because Abel–Ruffini forbids closed-form radical formulas for degree $\ge 5$:
- **Power iteration:** Normalizing $v_{k+1} = A v_k / \|A v_k\|_2$ converges to the dominant eigenvector $q_1$ at linear rate $|\lambda_2 / \lambda_1|^k$.
- **Rayleigh quotient and shifted inverse iteration:** For any nonzero $v$, $\mu(v) = \frac{v^T A v}{v^T v}$. When $A = A^T$ and $v$ lies within angle $\theta$ of an eigenvector, $|\mu(v) - \lambda| = O(\theta^2)$. Updating the shift $\sigma_k = \mu(v_k)$ inside $(A - \sigma_k I) w = v_k$ yields **cubic** convergence ($O(\varepsilon^3)$).
- **QR algorithm:** Reducing $A$ to upper Hessenberg (or symmetric tridiagonal) form and iterating shifted $A_k - \sigma_k I = Q_k R_k$, $A_{k+1} = R_k Q_k + \sigma_k I$ preserves the spectrum via orthogonal similarity and extracts all eigenvalues in $O(n^3)$ FLOPs ($O(n^2)$ for symmetric tridiagonal matrices).

## 4. First-Principles Derivation

### A. Splitting-Matrix Convergence Theorem ($\lim_{k\to\infty} G^k = 0 \iff \rho(G) < 1$)

Since $Ax^* = b \iff M x^* = N x^* + b$, subtracting this identity from $M x^{(k+1)} = N x^{(k)} + b$ gives $e^{(k+1)} = M^{-1} N e^{(k)} = G e^{(k)} = G^k e^{(0)}$. Convergence $e^{(k)} \to 0$ for every $e^{(0)} \in \mathbb{R}^n$ is therefore equivalent to $G^k \to 0$.

- **Necessity ($\Rightarrow$):** Suppose $G^k \to 0$, and let $G v = \lambda v$ ($v \neq 0$). Then $G^k v = \lambda^k v \to 0$, forcing $|\lambda| < 1$ for every eigenvalue, so $\rho(G) < 1$.
- **Sufficiency ($\Leftarrow$):** Factor $G = S J S^{-1}$ into Jordan canonical form, where each $m \times m$ Jordan block $J_r = \lambda_r I + N_r$ has nilpotent superdiagonal $N_r^m = 0$. Expanding $J_r^k$ via the binomial theorem for $k \ge m$ gives:
  $$J_r^k = \sum_{j=0}^{m-1} \binom{k}{j} \lambda_r^{k - j} N_r^j.$$
  Because $\binom{k}{j} \le k^j$ grows polynomially in $k$ while $|\lambda_r|^{k - j}$ decays exponentially whenever $|\lambda_r| \le \rho(G) < 1$, every entry of $J_r^k$ vanishes as $k \to \infty$, proving $G^k = S J^k S^{-1} \to 0$.

For any $2 \times 2$ symmetric matrix $A = \begin{bmatrix} d & -a \\ -a & d \end{bmatrix}$ ($d > |a| > 0$), $G_J = \begin{bmatrix} 0 & a/d \\ a/d & 0 \end{bmatrix}$ has $\rho(G_J) = |a|/d$, while $G_{GS} = (D - L)^{-1} U = \begin{bmatrix} 0 & a/d \\ 0 & (a/d)^2 \end{bmatrix}$ has eigenvalues $\{0, (a/d)^2\}$, proving $\rho(G_{GS}) = \rho(G_J)^2$ (the Stein–Rosenberg factor-of-two speedup). Under SOR, $\det(G_{\mathrm{SOR}}(\omega)) = \det\big((D - \omega L)^{-1}((1 - \omega)D + \omega U)\big) = (1 - \omega)^n$; since the product of eigenvalues equals the determinant, $\rho(G_{\mathrm{SOR}}) \ge |1 - \omega|$, proving Kahan's necessary condition $0 < \omega < 2$. For consistently ordered 2-cyclic matrices, Young's relation $(\lambda + \omega - 1)^2 = \lambda \omega^2 \rho(G_J)^2$ achieves minimal spectral radius $\rho(G_{\mathrm{SOR}}(\omega_{\mathrm{opt}})) = \omega_{\mathrm{opt}} - 1$ at $\omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \rho(G_J)^2}}$.

### B. Conjugate Gradient Krylov Optimality and Chebyshev Energy Bound

Every CG iterate satisfies $x_k \in x_0 + \mathcal{K}_k(A, r_0)$, so $e_k = x_k - x^* = p_k(A) e_0$ for some polynomial $p_k \in \mathcal{P}_k^0 = \{p \in \mathbb{P}_k : p(0) = 1\}$. Expanding the $A$-energy functional yields $\phi(x) = \phi(x^*) + \frac{1}{2}\|x - x^*\|_A^2$, so minimizing $\phi$ over $x_0 + \mathcal{K}_k(A, r_0)$ identically minimizes $\|p(A) e_0\|_A$ over all $p \in \mathcal{P}_k^0$. Expanding $e_0 = \sum_{i=1}^n \alpha_i q_i$ in orthonormal eigenvectors of SPD $A$ ($A q_i = \lambda_i q_i$ with $0 < \lambda_{\min} \le \lambda_i \le \lambda_{\max}$):

$$\|e_k\|_A^2 = \min_{p \in \mathcal{P}_k^0} \sum_{i=1}^n \lambda_i \alpha_i^2\,|p(\lambda_i)|^2 \le \left(\min_{p \in \mathcal{P}_k^0} \max_{\lambda \in [\lambda_{\min}, \lambda_{\max}]} |p(\lambda)|^2\right) \|e_0\|_A^2.$$

Map $[\lambda_{\min}, \lambda_{\max}]$ onto $[-1, 1]$ via $t(\lambda) = \frac{\lambda_{\max} + \lambda_{\min} - 2\lambda}{\lambda_{\max} - \lambda_{\min}}$ and insert the normalized degree-$k$ Chebyshev polynomial $p^*(\lambda) = T_k(t(\lambda)) / T_k(t(0))$, where $t(0) = \frac{\lambda_{\max} + \lambda_{\min}}{\lambda_{\max} - \lambda_{\min}} = \frac{\kappa + 1}{\kappa - 1} > 1$. Because $|T_k(t)| \le 1$ on $[-1, 1]$ and $T_k(z) = \frac{1}{2}\big((z + \sqrt{z^2 - 1})^k + (z - \sqrt{z^2 - 1})^k\big) \ge \frac{1}{2}(z + \sqrt{z^2 - 1})^k$ for $z > 1$, computing $z + \sqrt{z^2 - 1}$ with $z = \frac{\kappa + 1}{\kappa - 1}$ gives:

$$z + \sqrt{z^2 - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{(\sqrt{\kappa} + 1)^2}{(\sqrt{\kappa} - 1)(\sqrt{\kappa} + 1)} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1}.$$

Inverting $T_k(t(0))$ immediately proves the celebrated CG Chebyshev contraction theorem:

$$\frac{\|e_k\|_A}{\|e_0\|_A} \le \frac{1}{T_k\!\left(\frac{\kappa + 1}{\kappa - 1}\right)} \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k.$$

### C. Power, Shifted Inverse, Rayleigh Quotient, and QR Eigenvalue Rates

For diagonalizable $A$ with $|\lambda_1| > |\lambda_2| \ge \dots \ge |\lambda_n|$ and starting vector $v_0 = \sum_{j=1}^n c_j q_j$ ($c_1 \neq 0$), factoring out $\lambda_1^k$ from $A^k v_0$ yields

$$A^k v_0 = \lambda_1^k \left(c_1 q_1 + \sum_{j=2}^n c_j \left(\frac{\lambda_j}{\lambda_1}\right)^k q_j\right),$$

proving linear convergence to $\operatorname{span}\{q_1\}$ at rate $|\lambda_2 / \lambda_1|^k$. Applying power iteration to $(A - \sigma I)^{-1}$ replaces eigenvalues $\lambda_j$ by $(\lambda_j - \sigma)^{-1}$; if $\sigma$ is closest to $\lambda_m$, the error contracts at rate $|\lambda_m - \sigma| / \min_{j \neq m} |\lambda_j - \sigma|$. For symmetric $A$ and unit vector $v = \cos\theta\,q_m + \sin\theta\,w$ ($w \perp q_m$, $\|w\|_2 = 1$), orthogonality eliminates the cross term $q_m^T A w = \lambda_m q_m^T w = 0$:

$$\mu(v) = v^T A v = \lambda_m \cos^2\theta + (w^T A w)\sin^2\theta \implies \mu(v) - \lambda_m = (w^T A w - \lambda_m)\sin^2\theta = O(\theta^2).$$

Substituting $\sigma_k = \mu(v_k)$ (so $|\lambda_m - \sigma_k| = O(\theta_k^2)$) into inverse iteration contracts $\theta_{k+1} = O(|\lambda_m - \sigma_k|\,\theta_k) = O(\theta_k^3)$, proving **cubic** convergence! Finally, in the shifted QR algorithm $A_k - \sigma_k I = Q_k R_k$, $A_{k+1} = R_k Q_k + \sigma_k I$, substituting $R_k = Q_k^T(A_k - \sigma_k I)$ gives $A_{k+1} = Q_k^T A_k Q_k$, proving exact orthogonal similarity while implicitly performing simultaneous inverse iteration on every nested subspace at subdiagonal convergence rate $|\lambda_{i+1} - \sigma_k| / |\lambda_i - \sigma_k|$.

## 5. Quantitative Scaling & Regime Comparison

| Iterative / Eigenvalue Algorithm | Matrix Class | Per-Iteration Work | Asymptotic Rate / Iteration Scaling | Key Condition |
| --- | --- | --- | --- | --- |
| Jacobi splitting | Diagonally dominant / SPD | $O(\operatorname{nnz}(A))$ | $\rho(G_J)^k$ ($O(N^2)$ for 1D Poisson) | Fully parallelizable per sweep |
| Gauss–Seidel | Diagonally dominant / SPD | $O(\operatorname{nnz}(A))$ | $\rho(G_J)^{2k}$ ($2\times$ faster on 2-cyclic) | Sequential in-place sweep |
| Optimal SOR ($\omega_{\mathrm{opt}}$) | Consistently ordered SPD | $O(\operatorname{nnz}(A))$ | $(\omega_{\mathrm{opt}} - 1)^k$ ($O(N)$ on Poisson) | Sensitive to $\omega$ accuracy |
| Conjugate Gradient (CG) | SPD | $O(\operatorname{nnz}(A))$ | $2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k$ ($O(\sqrt{\kappa})$ steps) | Exact $A$-orthogonality degrades under roundoff |
| Power / Inverse iteration | General / shifted | $1$ matvec / $1$ triangular solve | $|\lambda_2/\lambda_1|^k$ or $|\lambda_m - \sigma|/|\lambda_{\text{next}} - \sigma|$ | Rayleigh shift gives $O(\theta^3)$ on symmetric $A$ |
| Shifted QR eigenvalue iteration | Hessenberg / tridiagonal | $O(n^2)$ / $O(n)$ per QR step | Quadratic (Rayleigh/Wilkinson shift) / cubic | Full spectrum in $O(n^3)$ / $O(n^2)$ total |

## 6. Worked Example: Jacobi Spectral Radius, CG Bound, and Rayleigh Quotient Accuracy

1. **$2\times 2$ Jacobi vs. Gauss–Seidel:** Let $A = \begin{bmatrix} 4 & -1 \\ -1 & 4 \end{bmatrix}$. Then $G_J = \begin{bmatrix} 0 & 1/4 \\ 1/4 & 0 \end{bmatrix}$ has eigenvalues $\pm 0.25$, so $\rho(G_J) = 0.25$. For Gauss–Seidel, $G_{GS} = \begin{bmatrix} 4 & 0 \\ -1 & 4 \end{bmatrix}^{-1} \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 1/4 \\ 0 & 1/16 \end{bmatrix}$, giving $\rho(G_{GS}) = 1/16 = 0.0625 = \rho(G_J)^2$.
2. **CG error bound:** For an SPD matrix with $\kappa_2(A) = 81$ after $k = 10$ CG steps:
   $$\frac{\sqrt{81} - 1}{\sqrt{81} + 1} = \frac{8}{10} = 0.80 \implies \frac{\|e_{10}\|_A}{\|e_0\|_A} \le 2\,(0.80)^{10} \approx 0.21475.$$
3. **Rayleigh quotient accuracy:** For $A = \operatorname{diag}(10, 2)$ and $v = [1, 0.1]^T$, $\|v\|_2^2 = 1.01$ and $v^T A v = 10(1)^2 + 2(0.1)^2 = 10.02$, so $\mu(v) = 10.02 / 1.01 = 9.920792$, an eigenvalue error of $0.0792$ even though the eigenvector angle error is $0.10$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Loss of Krylov $A$-orthogonality in finite-precision CG:** Rounding errors gradually destroy orthogonality among CG residuals, causing delayed convergence and preventing exact $n$-step termination; periodic exact residual refresh $r_k = b - A x_k$ and SPD preconditioning mitigate drift.
2. **Non-normal transient growth despite $\rho(G) < 1$:** When $G$ is highly non-normal (ill-conditioned eigenvector matrix $S$), $\|G^k\|_2$ can grow by orders of magnitude before eventually decaying at rate $\rho(G)^k$, causing premature overflow or false divergence flags.
3. **Clustered eigenvalues stalling power and unshifted QR:** When $|\lambda_2 / \lambda_1| = 0.999$, power iteration stalls; likewise, symmetry loss in non-symmetric matrices can degrade Rayleigh quotient accuracy from $O(\theta^2)$ back to $O(\theta)$.
4. **Residual-norm vs. energy-norm stopping illusion:** A small Euclidean residual $\|r_k\|_2 / \|b\|_2 \le 10^{-6}$ does not guarantee small solution error $\|e_k\|_2 / \|x^*\|_2$ when $\kappa_2(A) \sim 10^{10}$, because $\|e_k\|_2 \le \|A^{-1}\|_2 \|r_k\|_2$.

All iterative-solver and eigenvalue benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
