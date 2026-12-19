# Orthogonalization, Linear Least Squares, QR Factorization, and SVD Regularization

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Overdetermined Least Squares and Normal Equations vs. QR

Given $A \in \mathbb{R}^{m \times n}$ with $m \ge n$ and $b \in \mathbb{R}^m$, the linear least-squares problem seeks $x^* = \arg\min_x \|Ax - b\|_2$. Setting the gradient of $\|Ax - b\|_2^2$ to zero produces the **normal equations**:

$$A^T A\,x = A^T b.$$

While Cholesky factorization of $A^T A$ costs roughly $m n^2 + \frac{1}{3} n^3$ FLOPs, forming $A^T A$ explicitly **squares the condition number**:

$$\kappa_2(A^T A) = [\kappa_2(A)]^2.$$

If $\kappa_2(A) = 10^8$ in `binary64` arithmetic ($u \approx 1.11 \times 10^{-16}$), then $\kappa_2(A^T A) = 10^{16} \sim u^{-1}$ destroys all significant digits in $A^T A$ before factorization even begins.

By contrast, thin **QR factorization** writes $A = Q R$ where $Q \in \mathbb{R}^{m \times n}$ has orthonormal columns ($Q^T Q = I_n$) and $R \in \mathbb{R}^{n \times n}$ is upper triangular. Substituting into the residual norm preserves Euclidean lengths because orthogonal transformations preserve $\ell_2$ norms:

$$\|Ax - b\|_2^2 = \|Q^T(Ax - b)\|_2^2 + \|(I - Q Q^T) b\|_2^2 = \|Rx - Q^T b\|_2^2 + \|r_\perp\|_2^2.$$

Minimizing reduces to solving the upper-triangular system $Rx = Q^T b$, whose sensitivity scales as $\kappa_2(R) = \kappa_2(A)$ rather than $\kappa_2(A)^2$ (with an additional $\kappa_2(A)^2 \|r\| / (\|A\|\|x\|)$ term only when residuals are large, and full backward stability via Householder reflections).

## 2. Gram-Schmidt Loss of Orthogonality vs. Householder Reflections

Classical Gram-Schmidt (CGS) projects each column $a_j$ against prior orthonormal vectors $q_1, \dots, q_{j-1}$ simultaneously. When columns are nearly linearly dependent, cancellation causes severe loss of orthogonality ($\|Q^T Q - I\| \sim \kappa(A)^2 u$). **Modified Gram-Schmidt (MGS)** updates the residual vector sequentially after each projection, reducing orthogonality loss to $\sim \kappa(A)\,u$, while **Householder QR** constructs $Q$ as a product of orthogonal reflectors $H_k = I - 2 v_k v_k^T / \|v_k\|_2^2$, achieving unconditional machine-precision orthogonality $\|Q^T Q - I\|_2 = O(u)$ independent of $\kappa(A)$ at cost $\approx 2 m n^2 - \frac{2}{3} n^3$ FLOPs.

## 3. Singular Value Decomposition (SVD), Pseudoinverse, and Rank Approximation

Every matrix $A \in \mathbb{R}^{m \times n}$ admits a Singular Value Decomposition $A = U \Sigma V^T$, where $U \in \mathbb{R}^{m \times m}$ and $V \in \mathbb{R}^{n \times n}$ are orthogonal, and $\Sigma$ holds non-negative singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_{\min(m,n)} \ge 0$. Key geometric and numerical invariants follow immediately:
- **Spectral norm and 2-norm condition number:** $\|A\|_2 = \sigma_1$ and for nonsingular square matrices $\kappa_2(A) = \sigma_1 / \sigma_n$.
- **Eckart–Young–Mirsky theorem:** Truncating the SVD to its top $k$ terms $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ yields the best rank-$k$ approximation in both spectral norm ($\|A - A_k\|_2 = \sigma_{k+1}$) and Frobenius norm ($\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}$).
- **Moore–Penrose pseudoinverse and Truncated SVD (TSVD):** Setting $A^+ = V \Sigma^+ U^T$ gives the minimum-norm least-squares solution $x_{\text{LS}} = \sum_{\sigma_i > 0} \frac{u_i^T b}{\sigma_i} v_i$. Zeroing tiny noise-amplifying singular values $\sigma_i < \tau$ prevents measurement noise in $u_i^T b$ from exploding by $1/\sigma_i$.

## 4. Worked Example: Conditioning Squaring, Householder Reflection, and TSVD

Consider a synthetic ill-conditioned matrix $A = \begin{bmatrix} 1 & 1 \\ \delta & 0 \\ 0 & \delta \end{bmatrix}$ with $\delta = 1.0 \times 10^{-4}$:

1. **Singular values and $\kappa_2(A)$ vs. $\kappa_2(A^T A)$:** $A^T A = \begin{bmatrix} 1 + \delta^2 & 1 \\ 1 & 1 + \delta^2 \end{bmatrix}$ has eigenvalues $\lambda_1 = 2 + \delta^2 \approx 2.00000001$ and $\lambda_2 = \delta^2 = 1.0 \times 10^{-8}$. Hence $\sigma_1 = \sqrt{2 + \delta^2} \approx 1.4142136$, $\sigma_2 = \delta = 10^{-4}$, so $\kappa_2(A) = \sigma_1 / \sigma_2 \approx 1.4142 \times 10^4$, whereas $\kappa_2(A^T A) = \lambda_1 / \lambda_2 \approx 2.0000 \times 10^8$—squaring the condition number!
2. **Householder vector:** To map $x = [3, 4, 0]^T$ onto $\|x\|_2 e_1 = [5, 0, 0]^T$, form $v = x - (-5)e_1 = [8, 4, 0]^T$ (choosing sign opposite $x_1$ to avoid cancellation) so $v^T v = 80$, and $H x = x - 2 \frac{v^T x}{v^T v} v = [3, 4, 0]^T - 2 \frac{40}{80} [8, 4, 0]^T = [-5, 0, 0]^T$.
3. **Rank-1 Eckart–Young error:** For singular values $(12.0, 4.0, 0.30, 0.05)$, the best rank-2 Frobenius error is $\sqrt{0.30^2 + 0.05^2} = \sqrt{0.0925} \approx 0.304138$.

## 5. Model Assumptions and Scope Boundaries

Least-squares optimality assumes additive errors enter primarily the right-hand side $b$; errors in the design matrix $A$ call for total least squares. TSVD threshold $\tau$ trades bias for variance and does not supply statistical confidence intervals without explicit noise models. All examples are synthetic numerical illustrations.
