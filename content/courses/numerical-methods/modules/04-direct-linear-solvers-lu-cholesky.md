# Direct Linear Solvers: LU Factorization, Partial Pivoting, Growth Factor, and Cholesky

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Gaussian Elimination, $LU$ Factorization, and Operation Counts

Solving a dense $n \times n$ linear system $Ax = b$ via Gaussian elimination factors $A$ into a unit lower triangular matrix $L$ ($\ell_{ii} = 1$) and an upper triangular matrix $U$. At elimination stage $k = 1, \dots, n - 1$, multiplying row $k$ by multipliers $\ell_{ik} = a_{ik}^{(k)} / a_{kk}^{(k)}$ and subtracting from rows $i > k$ zeroes subdiagonal entries in column $k$. Counting floating-point operations (additions/subtractions plus multiplications/divisions):

$$\text{FLOPs}_{LU} = \sum_{k=1}^{n-1} 2(n - k)^2 \approx \frac{2}{3} n^3.$$

Once $PA = LU$ is stored, solving $Ax = b$ for any new right-hand side $b$ requires only forward substitution ($Ly = Pb$, $n^2$ FLOPs) and backward substitution ($Ux = y$, $n^2$ FLOPs), totaling $2n^2$ FLOPs—saving orders of magnitude when multiple right-hand sides share the same matrix $A$.

## 2. Partial Pivoting and Wilkinson's Growth Factor

Unpivoted $LU$ fails if any pivot $a_{kk}^{(k)}$ is zero, and suffers catastrophic backward instability if $|a_{kk}^{(k)}|$ is tiny relative to remaining submatrix entries, generating huge multipliers $|\ell_{ik}| \gg 1$ that swamp subsequent rows in floating-point addition. **Partial pivoting** permutes rows ($PA = LU$) at step $k$ so that $|a_{pk}^{(k)}| = \max_{i \ge k} |a_{ik}^{(k)}|$, guaranteeing $|\ell_{ik}| \le 1$.

Backward stability of $PA = LU$ is governed by the **growth factor**:

$$\rho_n = \frac{\max_{i,j,k} |a_{ij}^{(k)}|}{\max_{i,j} |a_{ij}|} = \frac{\|U\|_{\max}}{\|A\|_{\max}}.$$

Backward error satisfies $\| \Delta A \|_\infty \le c\,n^3\,\rho_n\,u\,\|A\|_\infty$. Although adversarial matrices exist with $\rho_n = 2^{n-1}$ under partial pivoting, typical matrices exhibit $\rho_n = O(1)$–$O(n)$, making $PA = LU$ backward stable in practice. Complete pivoting ($PAQ = LU$) restricts growth further at $O(n^3)$ search cost.

## 3. Symmetric Positive Definite Systems and Cholesky Factorization

If $A \in \mathbb{R}^{n \times n}$ is symmetric ($A = A^T$) and positive definite ($x^T A x > 0$ for all $x \neq 0$), then $A$ admits a unique **Cholesky factorization** $A = L L^T$ with strictly positive diagonal entries $\ell_{jj} > 0$:

$$\ell_{jj} = \sqrt{a_{jj} - \sum_{s=1}^{j-1} \ell_{js}^2}, \qquad \ell_{ij} = \frac{1}{\ell_{jj}}\left(a_{ij} - \sum_{s=1}^{j-1} \ell_{is}\ell_{js}\right) \quad (i > j).$$

Because $x^T A x = \|L^T x\|_2^2$, every diagonal radical remains strictly positive in exact arithmetic, no pivoting is ever required, entry magnitudes satisfy $|\ell_{ij}| \le \sqrt{a_{ii}}$ (growth factor bounded by $1$), and symmetry halves the arithmetic cost to $\approx \frac{1}{3} n^3$ FLOPs and $\frac{1}{2} n^2$ storage.

## 4. Banded and Tridiagonal Solvers (Thomas Algorithm)

Discretizing 1D differential equations generates tridiagonal systems of bandwidth $1$ (entries only on $a_i$ subdiagonal, $b_i$ main diagonal, $c_i$ superdiagonal). Specialized $LU$ without fill-in outside the band—the **Thomas algorithm**—runs in $O(n)$ time (~$8n$ FLOPs total for factorization and solve) and $O(n)$ storage, provided diagonal dominance ($|b_i| > |a_i| + |c_i|$) or SPD structure prevents zero pivots.

## 5. Worked Example: $2\times 2$ Growth, $3\times 3$ Cholesky, and FLOP Scaling

1. **Pivot instability without pivoting:** Consider $A = \begin{bmatrix} 10^{-4} & 1 \\ 1 & 1 \end{bmatrix}$. Unpivoted $LU$ gives multiplier $\ell_{21} = 10^4$, $U_{22} = 1 - 10^4 = -9999$, and growth factor $\rho = 9999 / 1 = 9999$. Partial pivoting swaps rows 1 and 2, giving $\ell_{21} = 10^{-4}$, $U_{22} = 1 - 10^{-4} = 0.9999$, and $\rho = 1.0$.
2. **Exact $3\times 3$ Cholesky:** For $A = \begin{bmatrix} 4 & 2 & -2 \\ 2 & 10 & 2 \\ -2 & 2 & 5 \end{bmatrix}$:
   - Column 1: $\ell_{11} = \sqrt{4} = 2$, $\ell_{21} = 2/2 = 1$, $\ell_{31} = -2/2 = -1$.
   - Column 2: $\ell_{22} = \sqrt{10 - 1^2} = 3$, $\ell_{32} = (2 - (1)(-1))/3 = 3/3 = 1$.
   - Column 3: $\ell_{33} = \sqrt{5 - (-1)^2 - 1^2} = \sqrt{3} \approx 1.73205$.
3. **FLOP scaling:** Increasing a dense $LU$ matrix from $n = 500$ to $n = 2000$ ($4\times$ dimension) scales $\frac{2}{3}n^3$ cost by $4^3 = 64\times$ (from $8.33 \times 10^7$ to $5.33 \times 10^9$ FLOPs), whereas a tridiagonal Thomas solve scales only $4\times$.

## 6. Model Assumptions and Scope Boundaries

Direct dense factorization assumes $A$ fits in memory ($O(n^2)$ storage) and is nonsingular. When $\kappa(A) u \gtrsim 1$, even a backward-stable $PA = LU$ solution can exhibit $O(1)$ forward error. Cholesky requires exact symmetry and positive definiteness; slight roundoff negativity on nearly semidefinite matrices requires shifted or pivoted $LDL^T$. All examples are synthetic mathematical benchmarks.
