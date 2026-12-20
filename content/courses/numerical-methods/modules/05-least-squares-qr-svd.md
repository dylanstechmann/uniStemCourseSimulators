# Orthogonalization, Linear Least Squares, QR Factorization, and SVD Regularization

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Overdetermined Least Squares and Normal Equations vs. QR

Given $A \in \mathbb{R}^{m \times n}$ with $m \ge n$ and $b \in \mathbb{R}^m$, the linear least-squares problem seeks $x^* = \arg\min_x \|Ax - b\|_2$. Setting the gradient of $\frac{1}{2}\|Ax - b\|_2^2$ to zero yields the **normal equations**:

$$A^T A\,x = A^T b.$$

While Cholesky factorization of the symmetric matrix $A^T A$ costs roughly $m n^2 + \frac{1}{3} n^3$ FLOPs, forming $A^T A$ explicitly **squares the condition number**: $\kappa_2(A^T A) = [\kappa_2(A)]^2$. If $\kappa_2(A) = 10^8$ in `binary64` arithmetic ($u \approx 1.11 \times 10^{-16}$), then $\kappa_2(A^T A) = 10^{16} \sim u^{-1}$ destroys all significant digits in $A^T A$ before factorization even begins.

By contrast, thin **QR factorization** writes $A = Q R$ where $Q \in \mathbb{R}^{m \times n}$ has orthonormal columns ($Q^T Q = I_n$) and $R \in \mathbb{R}^{n \times n}$ is upper triangular. Extending $Q$ to an orthogonal matrix $\hat{Q} = [Q,\; Q_\perp] \in \mathbb{R}^{m \times m}$ and invoking Euclidean invariance decomposes the squared residual orthogonally:

$$\|Ax - b\|_2^2 = \|\hat{Q}^T(Ax - b)\|_2^2 = \|Rx - Q^T b\|_2^2 + \|Q_\perp^T b\|_2^2.$$

Minimizing reduces to solving the upper-triangular system $Rx = Q^T b$, whose sensitivity scales as $\kappa_2(R) = \kappa_2(A)$ rather than $\kappa_2(A)^2$ whenever the minimum residual $\|r\|_2$ is small.

## 2. Gram–Schmidt Loss of Orthogonality vs. Householder Reflections

Classical Gram–Schmidt (CGS) projects each column $a_j$ against all prior orthonormal vectors $q_1, \dots, q_{j-1}$ simultaneously. When columns are nearly linearly dependent, subtractive cancellation causes severe loss of orthogonality ($\|Q^T Q - I\|_2 \sim \kappa_2(A)^2 u$). **Modified Gram–Schmidt (MGS)** updates the column residual sequentially after each projection, reducing orthogonality loss to $\sim \kappa_2(A)\,u$. **Householder QR** avoids explicit projection subtraction by constructing $Q$ implicitly as a product of orthogonal reflectors $H_k = I - 2 v_k v_k^T / \|v_k\|_2^2$, achieving unconditional machine-precision orthogonality $\|Q^T Q - I\|_2 = O(u)$ independent of $\kappa_2(A)$ at cost $\approx 2 m n^2 - \frac{2}{3} n^3$ FLOPs.

## 3. Singular Value Decomposition (SVD), Pseudoinverse, and Rank Approximation

Every matrix $A \in \mathbb{R}^{m \times n}$ admits a Singular Value Decomposition $A = U \Sigma V^T$, where $U \in \mathbb{R}^{m \times m}$ and $V \in \mathbb{R}^{n \times n}$ are orthogonal, and $\Sigma \in \mathbb{R}^{m \times n}$ carries diagonal singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0 = \sigma_{r+1} = \dots = \sigma_{\min(m,n)}$, with $r = \operatorname{rank}(A)$. Key geometric and numerical invariants follow directly:
- **Spectral norm and 2-norm condition number:** $\|A\|_2 = \sigma_1$ and for full-column-rank matrices $\kappa_2(A) = \sigma_1 / \sigma_n$.
- **Eckart–Young–Mirsky theorem:** Truncating the SVD to its top $k$ outer products $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ yields the best rank-$k$ approximation in both spectral norm ($\|A - A_k\|_2 = \sigma_{k+1}$) and Frobenius norm ($\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}$).
- **Moore–Penrose pseudoinverse and Truncated SVD (TSVD):** Setting $A^+ = V \Sigma^+ U^T$ gives the unique minimum-norm least-squares solution $x^+ = \sum_{i=1}^r \frac{u_i^T b}{\sigma_i} v_i$. Zeroing noise-amplifying singular values $\sigma_i < \tau$ prevents perturbations in $u_i^T b$ from exploding by $1/\sigma_i$.

## 4. First-Principles Derivation

### A. Normal-Equation Condition Squaring vs. Householder $QR$ Preservation

Let $A \in \mathbb{R}^{m \times n}$ ($m \ge n$) have full column rank $n$ and SVD $A = U \Sigma V^T$ with $\Sigma = \begin{bmatrix} \Sigma_1 \\ 0 \end{bmatrix}$ and $\Sigma_1 = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$. Computing the Gram matrix directly yields

$$A^T A = V \Sigma^T U^T U \Sigma V^T = V \Sigma_1^2 V^T = V \operatorname{diag}(\sigma_1^2, \dots, \sigma_n^2) V^T.$$

Because $V$ is orthogonal, the eigenvalues of the symmetric positive definite matrix $A^T A$ are precisely $\lambda_i = \sigma_i^2$. Hence the spectral condition number squares exactly:

$$\kappa_2(A^T A) = \frac{\lambda_{\max}(A^T A)}{\lambda_{\min}(A^T A)} = \frac{\sigma_1^2}{\sigma_n^2} = \left(\frac{\sigma_1}{\sigma_n}\right)^2 = [\kappa_2(A)]^2.$$

Now consider Householder $QR$ factorization. For any nonzero vector $x \in \mathbb{R}^p$, choose $v = x + \operatorname{sign}(x_1)\|x\|_2 e_1$ (selecting the sign matching $x_1$ so the first component adds constructively rather than canceling) and form the reflector $H = I - 2 \frac{v v^T}{v^T v}$. Direct multiplication confirms both symmetry ($H^T = H$) and exact orthogonality:

$$H^T H = \left(I - 2 \frac{v v^T}{v^T v}\right)\!\left(I - 2 \frac{v v^T}{v^T v}\right) = I - 4 \frac{v v^T}{v^T v} + 4 \frac{v (v^T v) v^T}{(v^T v)^2} = I.$$

Furthermore, since $v^T v = \|x\|_2^2 + 2 |x_1|\|x\|_2 + \|x\|_2^2 = 2\|x\|_2(\|x\|_2 + |x_1|)$ and $v^T x = \|x\|_2^2 + |x_1|\|x\|_2 = \frac{1}{2} v^T v$, applying $H$ to $x$ annihilates every subdiagonal component cleanly:

$$H x = x - 2 \frac{v^T x}{v^T v} v = x - v = -\operatorname{sign}(x_1)\|x\|_2 e_1.$$

Applying $n$ such reflectors sequentially gives $H_n \cdots H_1 A = \begin{bmatrix} R \\ 0 \end{bmatrix}$, so $A = Q R$ with $Q = H_1 \cdots H_n \begin{bmatrix} I_n \\ 0 \end{bmatrix}$ and $R^T R = A^T A$. Therefore $R$ shares the exact singular values $\sigma_1, \dots, \sigma_n$ of $A$, proving $\kappa_2(R) = \sigma_1 / \sigma_n = \kappa_2(A)$ without squaring!

### B. SVD Eckart–Young–Mirsky Low-Rank Approximation Theorem

Let $A = \sum_{i=1}^r \sigma_i u_i v_i^T$ have rank $r$, fix $1 \le k < r$, and set $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$. Clearly $\operatorname{rank}(A_k) = k$ and $\|A - A_k\|_2 = \|\sum_{i=k+1}^r \sigma_i u_i v_i^T\|_2 = \sigma_{k+1}$. To prove no matrix $B \in \mathbb{R}^{m \times n}$ of rank at most $k$ can beat $\sigma_{k+1}$ in the spectral norm, observe that $\dim(\operatorname{null}(B)) = n - \operatorname{rank}(B) \ge n - k$. Meanwhile, the span $W_{k+1} = \operatorname{span}\{v_1, \dots, v_{k+1}\}$ has dimension $k + 1$. Because $(n - k) + (k + 1) = n + 1 > n$, the subspaces $\operatorname{null}(B)$ and $W_{k+1}$ must intersect nontrivially: there exists a unit vector $z \in \operatorname{null}(B) \cap W_{k+1}$ with $\|z\|_2 = 1$ and $z = \sum_{i=1}^{k+1} c_i v_i$ ($\sum_{i=1}^{k+1} c_i^2 = 1$). Since $Bz = 0$, we obtain

$$\|A - B\|_2^2 \ge \|(A - B) z\|_2^2 = \|A z\|_2^2 = \left\|\sum_{i=1}^{k+1} \sigma_i c_i u_i\right\|_2^2 = \sum_{i=1}^{k+1} \sigma_i^2 c_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} c_i^2 = \sigma_{k+1}^2.$$

Taking square roots proves $\|A - B\|_2 \ge \sigma_{k+1} = \|A - A_k\|_2$ for every rank-$\le k$ matrix $B$. By Weyl's singular-value interlacing inequality $\sigma_{i + k}(A) \le \sigma_i(A - B)$ (proved identically by intersecting $\operatorname{null}(B)$ with $W_{i+k}$), summing squares over $i = 1, \dots, r - k$ simultaneously proves Frobenius optimality:

$$\|A - B\|_F^2 = \sum_{i=1}^{\min(m,n)} \sigma_i(A - B)^2 \ge \sum_{i=1}^{r - k} \sigma_{i + k}(A)^2 = \sum_{j=k+1}^r \sigma_j^2 = \|A - A_k\|_F^2.$$

### C. Moore–Penrose Pseudoinverse Minimum-Norm Least-Squares Solution

Consider a general (possibly rank-deficient, $r < n$) least-squares problem $\min_{x \in \mathbb{R}^n} \|Ax - b\|_2$ using $A = U \Sigma V^T$. Change coordinates to $y = V^T x$ (so $\|x\|_2 = \|y\|_2$) and $c = U^T b$ ($c_i = u_i^T b$). Because $U^T$ is orthogonal, the squared residual decouples into independent scalar coordinates:

$$\|Ax - b\|_2^2 = \|U^T(U\Sigma V^T x - b)\|_2^2 = \|\Sigma y - c\|_2^2 = \sum_{i=1}^r (\sigma_i y_i - c_i)^2 + \sum_{i=r+1}^m c_i^2.$$

The second sum $\sum_{i=r+1}^m (u_i^T b)^2$ lies in $\operatorname{range}(A)^\perp$ and is completely independent of $y$; it fixes the irreducible minimum residual norm $\|Ax^* - b\|_2$. The first sum is minimized to zero if and only if $y_i = c_i / \sigma_i = (u_i^T b)/\sigma_i$ for $i = 1, \dots, r$. The remaining nullspace coordinates $y_{r+1}, \dots, y_n$ do not affect $\|Ax - b\|_2$ at all, yet they increase the solution norm via $\|x\|_2^2 = \|y\|_2^2 = \sum_{i=1}^r (c_i / \sigma_i)^2 + \sum_{i=r+1}^n y_i^2$. Minimizing $\|x\|_2$ uniquely forces $y_{r+1} = \dots = y_n = 0$, proving that the unique minimum-norm least-squares solution is

$$x^+ = V \begin{bmatrix} \Sigma_r^{-1} & 0 \\ 0 & 0 \end{bmatrix} U^T b = A^+ b = \sum_{i=1}^r \frac{u_i^T b}{\sigma_i}\,v_i, \qquad \|x^+\|_2 = \sqrt{\sum_{i=1}^r \left(\frac{u_i^T b}{\sigma_i}\right)^2}.$$

## 5. Quantitative Scaling & Regime Comparison

| Least-Squares Method | Leading FLOPs ($m \ge n$) | Orthogonality Loss $\|Q^T Q - I\|_2$ | Effective Conditioning | Rank-Deficiency Handling |
| --- | --- | --- | --- | --- |
| Normal equations ($A^T A$ + Cholesky) | $m n^2 + \frac{1}{3} n^3$ | N/A | $\kappa_2(A)^2$ (squares $\kappa$) | Fails when $\kappa_2(A) \gtrsim u^{-1/2}$ |
| Classical Gram–Schmidt (CGS) | $2 m n^2$ | $O(\kappa_2(A)^2 u)$ | Poor for ill-conditioned $A$ | Unstable; loses orthogonality rapidly |
| Modified Gram–Schmidt (MGS) | $2 m n^2$ | $O(\kappa_2(A) u)$ | $\kappa_2(A)$ for $Rx = Q^T b$ | Needs column pivoting for rank deficiency |
| Householder $QR$ | $2 m n^2 - \frac{2}{3} n^3$ | $O(u)$ unconditional | $\kappa_2(A) + \kappa_2(A)^2 \frac{\|r\|_2}{\|A\|_2\|x\|_2}$ | Column-pivoted $QR$ detects rank |
| Full / Thin SVD ($U \Sigma V^T$) | $\approx 2 m n^2 + 11 n^3$ | $O(u)$ unconditional | $\kappa_2(A)$ (exact singular cutoff) | Exact pseudoinverse $A^+$ and TSVD |

## 6. Worked Example: Conditioning Squaring, Householder Reflection, and TSVD

Consider a synthetic ill-conditioned matrix $A = \begin{bmatrix} 1 & 1 \\ \delta & 0 \\ 0 & \delta \end{bmatrix}$ with $\delta = 1.0 \times 10^{-4}$:

1. **Singular values and $\kappa_2(A)$ vs. $\kappa_2(A^T A)$:** $A^T A = \begin{bmatrix} 1 + \delta^2 & 1 \\ 1 & 1 + \delta^2 \end{bmatrix}$ has eigenvalues $\lambda_1 = 2 + \delta^2 \approx 2.00000001$ and $\lambda_2 = \delta^2 = 1.0 \times 10^{-8}$. Hence $\sigma_1 = \sqrt{2 + \delta^2} \approx 1.414214$, $\sigma_2 = \delta = 10^{-4}$, so $\kappa_2(A) = \sigma_1 / \sigma_2 \approx 1.4142 \times 10^4$, whereas $\kappa_2(A^T A) = \lambda_1 / \lambda_2 \approx 2.0000 \times 10^8$—squaring the condition number!
2. **Householder vector:** To map $x = [3, 4, 0]^T$ onto $\pm\|x\|_2 e_1$, form $v = x + \operatorname{sign}(3)\|x\|_2 e_1 = [8, 4, 0]^T$ so $v^T v = 80$, and $H x = x - 2 \frac{v^T x}{v^T v} v = [3, 4, 0]^T - 2 \frac{40}{80} [8, 4, 0]^T = [-5, 0, 0]^T$.
3. **Rank-2 Eckart–Young error:** For singular values $(12.0, 4.0, 0.30, 0.05)$, the best rank-$2$ Frobenius error is $\sqrt{0.30^2 + 0.05^2} = \sqrt{0.0925} \approx 0.304138$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Large-residual $\kappa_2(A)^2$ sensitivity in least squares:** Even backward-stable Householder $QR$ obeys Wedin's perturbation bound containing $\kappa_2(A) + \kappa_2(A)^2 \frac{\|r\|_2}{\|A\|_2\|x\|_2}$; when $b$ does not lie close to $\operatorname{range}(A)$ (large residual angle $\theta$), perturbation sensitivity approaches $\kappa_2(A)^2$ intrinsically.
2. **Normal-equation numerical rank collapse:** When $\delta = 10^{-8}$ in `binary64`, $1 + \delta^2 = 1 + 10^{-16}$ rounds identically to $1.0$, rendering $\operatorname{fl}(A^T A)$ numerically singular even though $\kappa_2(A) \approx 1.4 \times 10^8$ still retains $8$ full digits of information under $QR$ or SVD.
3. **Small singular values magnifying noisy right-hand sides:** In inverse problems with measurement noise $\eta$ in $b = b_{\mathrm{exact}} + \eta$, exact pseudoinverse division adds $\sum (u_i^T \eta / \sigma_i) v_i$, causing $\|x^+\|_2$ to explode if $\sigma_i \ll \|u_i^T \eta\|$; TSVD truncation or Tikhonov damping $\sigma_i / (\sigma_i^2 + \lambda)$ trades controlled bias for variance suppression.
4. **Errors-in-variables design noise:** Ordinary least squares assumes noise enters only $b$; when columns of $A$ carry measurement noise, Total Least Squares (extracting the smallest right singular vector of $[A,\; b]$) is required.

All orthogonalization and SVD benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
