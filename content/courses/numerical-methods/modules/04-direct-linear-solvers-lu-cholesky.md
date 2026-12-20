# Direct Linear Solvers: LU Factorization, Partial Pivoting, Growth Factor, and Cholesky

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Gaussian Elimination, $LU$ Factorization, and Operation Counts

Solving a dense $n \times n$ linear system $Ax = b$ via Gaussian elimination factors $A$ into a unit lower triangular matrix $L$ ($\ell_{ii} = 1$) and an upper triangular matrix $U$. At elimination stage $k = 1, \dots, n - 1$, multiplying row $k$ by multipliers $\ell_{ik} = a_{ik}^{(k)} / a_{kk}^{(k)}$ and subtracting from rows $i > k$ zeroes subdiagonal entries in column $k$. Counting floating-point operations (additions/subtractions plus multiplications/divisions) yields leading cubic cost $\approx \frac{2}{3} n^3$ FLOPs.

Once $PA = LU$ is stored, solving $Ax = b$ for any new right-hand side $b$ requires only forward substitution ($Ly = Pb$, $n^2$ FLOPs) and backward substitution ($Ux = y$, $n^2$ FLOPs), totaling $2n^2$ FLOPs—saving orders of magnitude when multiple right-hand sides share the same matrix $A$.

## 2. Partial Pivoting and Wilkinson's Growth Factor

Unpivoted $LU$ fails if any pivot $a_{kk}^{(k)}$ is zero, and suffers catastrophic backward instability if $|a_{kk}^{(k)}|$ is tiny relative to remaining submatrix entries, generating huge multipliers $|\ell_{ik}| \gg 1$ that swamp subsequent rows in floating-point addition. **Partial pivoting** permutes rows ($PA = LU$) at step $k$ so that $|a_{pk}^{(k)}| = \max_{i \ge k} |a_{ik}^{(k)}|$, guaranteeing $|\ell_{ik}| \le 1$.

Backward stability of $PA = LU$ is governed by **Wilkinson's growth factor**:

$$\rho_n = \frac{\max_{i,j,k} |a_{ij}^{(k)}|}{\max_{i,j} |a_{ij}|}.$$

Wilkinson's backward error theorem shows that computed factors satisfy $\hat{L}\hat{U} = PA + \Delta A$ with $\|\Delta A\|_\infty \le c\,n^3\,\rho_n\,u\,\|A\|_\infty$. Although adversarial matrices exist with $\rho_n = 2^{n-1}$ under partial pivoting, typical matrices exhibit $\rho_n = O(1)\text{–}O(n)$, making $PA = LU$ backward stable in practice. Complete pivoting ($PAQ = LU$) restricts growth further at $O(n^3)$ search cost.

## 3. Symmetric Positive Definite Systems and Cholesky Factorization

If $A \in \mathbb{R}^{n \times n}$ is symmetric ($A = A^T$) and positive definite ($x^T A x > 0$ for all $x \neq 0$), then $A$ admits a unique **Cholesky factorization** $A = L L^T$ with strictly positive diagonal entries $\ell_{jj} > 0$:

$$\ell_{jj} = \sqrt{a_{jj} - \sum_{s=1}^{j-1} \ell_{js}^2}, \qquad \ell_{ij} = \frac{1}{\ell_{jj}}\left(a_{ij} - \sum_{s=1}^{j-1} \ell_{is}\ell_{js}\right) \quad (i > j).$$

Symmetry halves both arithmetic cost ($\approx \frac{1}{3} n^3$ FLOPs) and memory ($\frac{1}{2} n^2$ entries), and positive definiteness eliminates pivoting entirely with guaranteed growth bound $1$.

## 4. Banded and Tridiagonal Solvers (Thomas Algorithm)

Discretizing 1D differential equations generates tridiagonal systems of bandwidth $1$ (entries only on subdiagonal $a_i$, main diagonal $b_i$, and superdiagonal $c_i$). Specialized $LU$ without fill-in outside the band—the **Thomas algorithm**—runs in $O(n)$ time ($\approx 8n$ FLOPs total for factorization and solve) and $O(n)$ storage, provided strict diagonal dominance ($|b_i| > |a_i| + |c_i|$) or SPD structure prevents zero pivots.

## 5. First-Principles Derivation

### A. Exact FLOP Scaling of Dense $LU$ Factorization ($\frac{2}{3}n^3$)

At stage $k \in \{1, \dots, n - 1\}$ of Gaussian elimination, there are $m = n - k$ active trailing rows and columns. Computing the multipliers $\ell_{ik} = a_{ik}^{(k)} / a_{kk}^{(k)}$ for $i = k+1, \dots, n$ requires $m$ divisions. Updating each entry $a_{ij}^{(k+1)} = a_{ij}^{(k)} - \ell_{ik} a_{kj}^{(k)}$ across the $m \times m$ Schur complement ($k+1 \le i, j \le n$) requires $1$ multiplication and $1$ subtraction, totaling $2m^2$ FLOPs. Summing over all $n - 1$ stages using Faulhaber's formulas $\sum_{m=1}^{n-1} m^2 = \frac{(n-1)n(2n-1)}{6}$ and $\sum_{m=1}^{n-1} m = \frac{(n-1)n}{2}$ yields:

$$\mathrm{FLOPs}_{LU} = \sum_{m=1}^{n-1} \left(2m^2 + m\right) = \frac{2n^3 - 3n^2 + n}{3} + \frac{n^2 - n}{2} = \frac{2}{3} n^3 - \frac{1}{2} n^2 - \frac{1}{6} n.$$

Thus dense $LU$ scales asymptotically as $\frac{2}{3}n^3$ FLOPs. By contrast, forward substitution computes $y_i = b_i - \sum_{j=1}^{i-1} \ell_{ij} y_j$ ($2(i-1)$ FLOPs per row, summing to $n^2 - n$), and backward substitution computes $x_i = (y_i - \sum_{j=i+1}^n u_{ij} x_j)/u_{ii}$ ($n^2$ FLOPs), confirming the $O(n^2)$ reuse advantage for multiple right-hand sides.

### B. Partial-Pivoting Wilkinson Growth Bound and Unpivoted Instability

At step $k$ of partial pivoting, row swapping places the largest-magnitude entry in column $k$ on the diagonal, forcing $|\ell_{ik}| \le 1$ for every $i > k$. Consequently, each trailing entry update satisfies the worst-case bound

$$\left|a_{ij}^{(k+1)}\right| = \left|a_{ij}^{(k)} - \ell_{ik} a_{kj}^{(k)}\right| \le \left|a_{ij}^{(k)}\right| + \left|a_{kj}^{(k)}\right| \le 2 \max_{r,s} \left|a_{rs}^{(k)}\right|.$$

Iterating across $n - 1$ elimination stages proves the sharp worst-case bound $\rho_n \le 2^{n-1}$—attained by the famous Wilkinson matrix with $+1$ on the diagonal and last column and $-1$ strictly below the diagonal. In floating-point arithmetic, each Schur-complement update incurs absolute rounding error bounded by $u\big(|a_{ij}^{(k)}| + |\ell_{ik}||a_{kj}^{(k)}|\big) \le 2 u \max |a^{(k)}|$. Summing backward perturbations across all stages yields $|\Delta A_{ij}| \le c\,n\,\rho_n\,u\,\|A\|_{\max}$, showing directly why $\rho_n$ controls backward stability: without pivoting, a tiny pivot $a_{11} = \varepsilon$ generates $|\ell_{21}| = O(\varepsilon^{-1})$ and $\rho_n = O(\varepsilon^{-1})$, completely destroying backward stability even when $A$ itself is well-conditioned ($\kappa(A) = O(1)$).

### C. SPD Cholesky Existence, Unconditional Stability, and $\frac{1}{3}n^3$ Cost

Partition an SPD matrix $A \in \mathbb{R}^{n \times n}$ as

$$A = \begin{bmatrix} \alpha & w^T \\ w & B \end{bmatrix}, \qquad \alpha = e_1^T A e_1 > 0.$$

Writing the first block Cholesky step gives

$$A = \begin{bmatrix} \sqrt{\alpha} & 0 \\ w/\sqrt{\alpha} & I_{n-1} \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & S \end{bmatrix} \begin{bmatrix} \sqrt{\alpha} & w^T/\sqrt{\alpha} \\ 0 & I_{n-1} \end{bmatrix}, \qquad S = B - \frac{1}{\alpha} w w^T.$$

To prove the Schur complement $S$ remains strictly SPD, take any nonzero vector $z \in \mathbb{R}^{n-1}$ and set $x = \begin{bmatrix} -\alpha^{-1} w^T z \\ z \end{bmatrix} \neq 0$. Expanding $x^T A x > 0$ yields:

$$0 < x^T A x = \alpha\left(-\frac{w^T z}{\alpha}\right)^2 + 2\left(-\frac{w^T z}{\alpha}\right)(w^T z) + z^T B z = z^T\left(B - \frac{1}{\alpha} w w^T\right)z = z^T S z.$$

By induction on $n$, every subsequent diagonal pivot remains strictly positive and $A = L L^T$ exists uniquely without any row pivoting. Moreover, comparing diagonal entries of $A = L L^T$ gives $a_{ii} = \sum_{k=1}^i \ell_{ik}^2$, immediately proving the unconditional entry bound

$$|\ell_{ik}| \le \sqrt{a_{ii}} \quad \text{and} \quad \|L\|_F^2 = \operatorname{tr}(A) \implies \|L\|_2 = \|A\|_2^{1/2}.$$

Thus Cholesky suffers zero entry growth ($\rho_{\mathrm{Chol}} \le 1$). Because symmetry requires updating only the lower triangle of $S$ at stage $k$ ($\frac{1}{2}m(m+1)$ entries, $2$ FLOPs each), the operation count halves cleanly:

$$\mathrm{FLOPs}_{\mathrm{Chol}} = \sum_{m=1}^{n-1} \left(m^2 + 2m + 1\right) \approx \frac{1}{3} n^3.$$

### D. Matrix Condition-Number Perturbation Bound

Suppose $A \in \mathbb{R}^{n \times n}$ is nonsingular, $Ax = b$ ($b \neq 0$), and a perturbed right-hand side $b + \delta b$ produces $A(x + \delta x) = b + \delta b$. Subtracting $Ax = b$ gives $A\,\delta x = \delta b \implies \delta x = A^{-1}\delta b$. For any induced operator norm $\|\cdot\|$, submultiplicativity yields two inequalities:

$$\|\delta x\| = \|A^{-1}\delta b\| \le \|A^{-1}\|\,\|\delta b\|, \qquad \|b\| = \|Ax\| \le \|A\|\,\|x\| \implies \frac{1}{\|x\|} \le \frac{\|A\|}{\|b\|}.$$

Multiplying these two positive inequalities proves the fundamental linear-system perturbation theorem:

$$\frac{\|\delta x\|}{\|x\|} \le \|A\|\,\|A^{-1}\|\,\frac{\|\delta b\|}{\|b\|} = \kappa(A)\,\frac{\|\delta b\|}{\|b\|}.$$

If the matrix itself is perturbed to $(A + \delta A)(x + \delta x) = b$ with $\|A^{-1}\delta A\| < 1$, rewriting $\delta x = -A^{-1}\delta A\,(x + \delta x)$ yields $\frac{\|\delta x\|}{\|x + \delta x\|} \le \kappa(A)\frac{\|\delta A\|}{\|A\|}$ and, via the Neumann series $(I + A^{-1}\delta A)^{-1}$, $\frac{\|\delta x\|}{\|x\|} \le \frac{\kappa(A)}{1 - \kappa(A)\|\delta A\|/\|A\|}\frac{\|\delta A\|}{\|A\|}$. Equality is attainable whenever $b$ aligns with the largest singular vector of $A$ and $\delta b$ aligns with the smallest singular vector.

## 6. Quantitative Scaling & Regime Comparison

| Direct Solver | Matrix Structure Required | Factorization FLOPs | Solve FLOPs (per RHS) | Memory | Growth / Pivoting Behavior |
| --- | --- | --- | --- | --- | --- |
| Unpivoted $LU$ | Nonzero leading minors | $\frac{2}{3} n^3$ | $2 n^2$ | $n^2$ | Unbounded $\rho_n$; backward unstable |
| $PA = LU$ (partial pivoting) | General nonsingular dense | $\frac{2}{3} n^3$ | $2 n^2$ | $n^2$ | $|\ell_{ik}| \le 1$; $\rho_n = O(1)\text{–}O(n)$ typically |
| $PAQ = LU$ (complete pivoting) | General nonsingular dense | $\frac{2}{3} n^3 + O(n^3)$ search | $2 n^2$ | $n^2$ | Near-optimal growth; high memory overhead |
| Cholesky $A = L L^T$ | Symmetric positive definite | $\frac{1}{3} n^3$ | $2 n^2$ | $\frac{1}{2} n^2$ | No pivoting needed; unconditionally $\rho \le 1$ |
| Banded $LU$ (bandwidth $p$) | Narrow band ($p \ll n$) | $\approx 2 n p^2$ | $\approx 4 n p$ | $O(n p)$ | Pivoting widens upper band from $p$ to $2p$ |
| Thomas algorithm ($p = 1$) | Diagonally dominant / SPD tridiagonal | $\approx 3 n$ | $\approx 5 n$ | $4 n$ | Zero fill-in; linear $O(n)$ scaling |

## 7. Worked Example: $2\times 2$ Growth, $3\times 3$ Cholesky, and FLOP Scaling

1. **Pivot instability without pivoting:** Consider $A = \begin{bmatrix} 10^{-4} & 1 \\ 1 & 1 \end{bmatrix}$. Unpivoted $LU$ gives multiplier $\ell_{21} = 10^4$, $U_{22} = 1 - 10^4 = -9999$, and growth factor $\rho = 9999 / 1 = 9999$. Partial pivoting swaps rows $1$ and $2$, giving $\ell_{21} = 10^{-4}$, $U_{22} = 1 - 10^{-4} = 0.9999$, and $\rho = 1.0$.
2. **Exact $3\times 3$ Cholesky:** For $A = \begin{bmatrix} 4 & 2 & -2 \\ 2 & 10 & 2 \\ -2 & 2 & 5 \end{bmatrix}$:
   - Column 1: $\ell_{11} = \sqrt{4} = 2$, $\ell_{21} = 2/2 = 1$, $\ell_{31} = -2/2 = -1$.
   - Column 2: $\ell_{22} = \sqrt{10 - 1^2} = 3$, $\ell_{32} = (2 - (1)(-1))/3 = 3/3 = 1$.
   - Column 3: $\ell_{33} = \sqrt{5 - (-1)^2 - 1^2} = \sqrt{3} \approx 1.73205$.
3. **FLOP scaling:** Increasing a dense $LU$ matrix from $n = 500$ to $n = 2000$ ($4\times$ dimension) scales $\frac{2}{3}n^3$ cost by $4^3 = 64\times$ (from $8.33 \times 10^7$ to $5.33 \times 10^9$ FLOPs), whereas a tridiagonal Thomas solve scales only $4\times$.

## 8. Model Breakdown & Floating-Point/Solver Confounders

1. **Poor row scaling fooling partial pivoting:** Multiplying one row by $10^8$ artificially forces partial pivoting to select that row as a pivot even if its entry is small relative to its own row norm; equilibrated (scaled) partial pivoting or row/column scaling prevents this artifact.
2. **Small residual masking massive forward error:** A backward-stable $PA = LU$ solve produces a tiny residual $\|b - A\hat{x}\| / (\|A\|\|\hat{x}\|) = O(u)$, yet whenever $\kappa(A) \sim 10^{12}$ in `binary64`, the forward error $\|\hat{x} - x\|/\|x\|$ can still reach $10^{-4}$; iterative refinement in extended precision can diagnose or repair this when $\kappa(A) u < 1$.
3. **Near-semidefinite Cholesky breakdown:** A theoretically SPD matrix with $\lambda_{\min} / \lambda_{\max} \lesssim n u$ can produce a slightly negative radicand $a_{jj} - \sum \ell_{js}^2 < 0$ in floating-point arithmetic, requiring diagonal regularization or Bunch–Kaufman pivoted $LDL^T$.
4. **Sparse fill-in explosion:** Applying dense or naively ordered $LU$ to a $2$D/$3$D sparse PDE mesh creates $O(n^{3/2})$ to $O(n^2)$ nonzeros inside $L$ and $U$ (fill-in), exhausting RAM unless fill-reducing reorderings (nested dissection) or iterative Krylov solvers are used.

All linear-solver matrices and benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
