# Solving linear systems: factor once, check the residual, preserve sparsity

**Status:** original ungraded instruction with substantial AI assistance. The matrices are synthetic. This week-11 reading extends the conditioning lesson from interpreting a computed answer to choosing and checking an algorithm. Linear Algebra provides the underlying vector-space definitions; numerical computing adds finite-precision behavior, storage and stopping rules.

## An inverse is an explanation, not the usual algorithm

For $\mathbf{A}\mathbf{x} = \mathbf{b}$ with a nonsingular square matrix $\mathbf{A} \in \mathbb{R}^{n \times n}$, $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$ is a mathematical identity. A numerical solver usually factors $\mathbf{A}$ into triangular factors and solves triangular systems instead of constructing every entry of $\mathbf{A}^{-1}$. This avoids unnecessary work, gives better numerical accuracy, and provides a clear path for reusing one factorization across many right-hand sides. It does not make an ill-conditioned problem well-conditioned.

Take $\mathbf{A} = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and $\mathbf{b} = \begin{bmatrix} 6 \\ 8 \end{bmatrix}$. Eliminate the lower-left entry with multiplier $\ell_{21} = 2/4 = 0.5$ by subtracting $0.5$ times the first row from the second, yielding the $\mathbf{A} = \mathbf{L}\mathbf{U}$ factorization:

$$
\mathbf{A} = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0.5 & 1 \end{bmatrix}\begin{bmatrix} 4 & 1 \\ 0 & 2.5 \end{bmatrix} = \mathbf{L}\mathbf{U}.
$$

Solving $\mathbf{L}\mathbf{y} = \mathbf{b}$ by forward substitution gives $\mathbf{y} = [6, 5]^\top$; solving $\mathbf{U}\mathbf{x} = \mathbf{y}$ by back substitution gives $x_2 = 5/2.5 = 2$ and $x_1 = (6 - 2)/4 = 1$.

Multiplying $\mathbf{L}\mathbf{U}$ recovers $\mathbf{A}$, checking the factorization independently of $\mathbf{b}$. Substituting $\mathbf{x} = [1, 2]^\top$ into $\mathbf{A}\mathbf{x}$ gives $[6, 8]^\top = \mathbf{b}$, checking the solve. These checks catch different defects. A factorization could be correct while a right-hand-side permutation or substitution index is wrong.

## Pivoting changes the factorization contract

The nonsingular matrix $\begin{bmatrix} 0 & 1 \\ 2 & 3 \end{bmatrix}$ has a zero first pivot. Division by that pivot fails even though the system has a unique solution. Swapping rows via a permutation matrix $\mathbf{P}$ makes elimination possible and updates the factorization contract to

$$
\mathbf{P}\mathbf{A} = \mathbf{L}\mathbf{U}, \qquad \mathbf{L}\mathbf{y} = \mathbf{P}\mathbf{b}, \qquad \mathbf{U}\mathbf{x} = \mathbf{y}.
$$

Applying $\mathbf{P}$ to $\mathbf{A}$ alone without permuting $\mathbf{b}$ solves a different system.

**Partial pivoting** chooses the largest-magnitude available pivot in the current column, ensuring $|\ell_{ij}| \le 1$. It usually limits dangerous element growth, though it is not a universal guarantee against all growth or all input conditioning. For physical quantities with disparate units, sensible scaling also matters. A tiny pivot in one unit system does not by itself give a scale-independent singularity diagnosis.

A library solver should report singularity or failure explicitly. Replacing a failed solve with zeros, silently deleting equations or accepting a nonfinite vector hides the defect. When rank deficiency is meaningful, formulate a least-squares or constrained problem and state what identifies its solution. That is a model decision, not an exception handler.

## Cost depends on what is reused

Dense LU factorization costs roughly $\frac{2}{3}n^3$ floating-point operations once, whereas each forward/back triangular solve costs only $2n^2$ operations. For $m$ distinct right-hand sides sharing the same matrix $\mathbf{A}$, reusing the factors dramatically lowers total work:

$$
W_{\text{reuse}}(n, m) \approx \frac{2}{3}n^3 + 2m n^2 \qquad \text{versus} \qquad W_{\text{refactor}}(n, m) \approx \frac{2}{3}m n^3.
$$

Solving $m = 10$ right-hand sides need not perform $10$ factorizations when $\mathbf{A}$ is unchanged. If $\mathbf{A}$ changes between runs, reusing old factors without justification solves the wrong problem.

For $n = 1000$, dense double-precision storage for $\mathbf{A}$ alone is $1000^2 \times 8 = 8{,}000{,}000\;\text{bytes}$ ($8\;\text{MB}$). Actual solver memory can be larger because factors, copies and workspace also occupy space. This estimate is not a benchmark or a promise about elapsed time. Cache layout, hardware, implementation and matrix structure affect performance.

## Iteration is a recurrence with a convergence condition

Split $\mathbf{A} = \mathbf{D} + \mathbf{R}$, where $\mathbf{D} = \operatorname{diag}(a_{11}, \dots, a_{nn})$ contains the diagonal (requiring $a_{ii} \ne 0$) and $\mathbf{R} = \mathbf{A} - \mathbf{D}$ holds the off-diagonal entries. **Jacobi iteration** updates all components simultaneously from the previous iterate, whereas Gauss–Seidel uses updated components immediately in place:

$$
\mathbf{x}^{(k+1)} = \mathbf{D}^{-1}\bigl(\mathbf{b} - \mathbf{R}\mathbf{x}^{(k)}\bigr), \qquad \mathbf{e}^{(k+1)} = \mathbf{B}\mathbf{e}^{(k)}, \qquad \mathbf{B} = -\mathbf{D}^{-1}\mathbf{R},
$$

where $\mathbf{e}^{(k)} = \mathbf{x}^{(k)} - \mathbf{x}^*$. Either method can be appropriate, but a test and convergence analysis must match the implemented recurrence. Exact convergence for all initial guesses holds if and only if the spectral radius satisfies $\rho(\mathbf{B}) < 1$; a simple sufficient condition is $q = \|\mathbf{B}\|_\infty < 1$ (guaranteed when $\mathbf{A}$ is strictly row diagonally dominant, $|a_{ii}| > \sum_{j \ne i} |a_{ij}|$).

For $\mathbf{A} = \begin{bmatrix} 4 & -1 \\ -1 & 4 \end{bmatrix}$, $\mathbf{b} = [1, 2]^\top$ and $\mathbf{x}^{(0)} = [0, 0]^\top$, Jacobi gives $\mathbf{x}^{(1)} = [0.25, 0.5]^\top$ and $\mathbf{x}^{(2)} = [0.375, 0.5625]^\top$. The exact solution is $\mathbf{x}^* = [0.4, 0.6]^\top$. The iteration matrix $\mathbf{B} = -\mathbf{D}^{-1}\mathbf{R}$ has off-diagonal entries $0.25$, so $q = \|\mathbf{B}\|_\infty = 0.25 < 1$. Summing the geometric error tail yields a computable **a posteriori bound**:

$$
\|\mathbf{x}^* - \mathbf{x}^{(k)}\|_\infty \le \frac{q}{1 - q}\,\|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|_\infty.
$$

At $k = 2$, the iterate change is $\|\mathbf{x}^{(2)} - \mathbf{x}^{(1)}\|_\infty = 0.125$, giving bound $\frac{0.25}{0.75}(0.125) = \frac{1}{24} \approx 0.0416667$, which safely upper-bounds the actual error $\|\mathbf{x}^* - \mathbf{x}^{(2)}\|_\infty = 0.0375$. The bound follows from the contraction $q < 1$; it is not valid merely because a routine is called “iterative.” A sufficient norm test can fail even when a more detailed spectral analysis ($\rho(\mathbf{B}) < 1$) shows convergence.

## Stopping should describe the original equation

A small change $\|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|$ between iterates can indicate convergence, stagnation or an inappropriately scaled update. Also evaluate the residual $\mathbf{r} = \mathbf{b} - \mathbf{A}\hat{\mathbf{x}}$ and its normwise relative backward error:

$$
\eta(\hat{\mathbf{x}}) = \frac{\|\mathbf{b} - \mathbf{A}\hat{\mathbf{x}}\|}{\|\mathbf{A}\|\,\|\hat{\mathbf{x}}\| + \|\mathbf{b}\|},
$$

with a declared norm and explicit handling of a zero denominator. Relate the residual to conditioning ($\kappa(\mathbf{A})$) before claiming a small forward error. The earlier conditioning lesson provides a nearly dependent example where these differ substantially.

Use an iteration cap and explicit failure status. Record method, initial guess, tolerances, iteration count and final residual. A routine that returns its last vector after reaching the cap without a warning makes nonconvergence look like success.

## Preserve the structure of a discretized balance

A one-dimensional steady diffusion problem, $-u''(x) = f(x)$ on $(0, L)$ with fixed Dirichlet endpoint values $u(0) = u_L$ and $u(L) = u_R$, discretized by centered finite differences on $n$ interior grid points of spacing $h = L/(n+1)$, produces a sparse symmetric positive definite **tridiagonal** linear system:

$$
\frac{-u_{i-1} + 2u_i - u_{i+1}}{h^2} = f_i \quad (i = 1, \dots, n) \implies
\begin{bmatrix}
2 & -1 & & \\
-1 & 2 & \ddots & \\
& \ddots & \ddots & -1 \\
& & -1 & 2
\end{bmatrix}
\begin{bmatrix} u_1 \\ u_2 \\ \vdots \\ u_n \end{bmatrix} = h^2\mathbf{f} + \begin{bmatrix} u_L \\ 0 \\ \vdots \\ u_R \end{bmatrix}.
$$

Nonzero endpoint values $u_L, u_R$ contribute directly to the right-hand side; discarding them changes the boundary-value problem.

An $n \times n$ tridiagonal matrix has at most $\mathrm{nnz} = 3n - 2$ potentially nonzero entries, compared with $n^2$ dense entries. At $n = 1000$ this is $2998$ values. Three-diagonal storage uses roughly $8 \times 2998 = 23{,}984\;\text{bytes}$ for values alone (less than $0.3\%$ of dense $8\;\text{MB}$ storage); sparse index and metadata overhead depend on the representation. Do not describe this value-only count as the entire memory footprint.

A specialized tridiagonal elimination (Thomas algorithm) takes $O(n)$ flops and $O(n)$ storage under suitable pivot conditions (such as diagonal dominance). A general sparse factorization in 2D or 3D can introduce fill-in, so “sparse input” does not guarantee equally sparse factors. Constructing a dense matrix and then converting it to sparse already paid the $O(n^2)$ dense memory cost. Assemble the intended structure directly when large $n$ makes that cost important.

## Worked verification task

For the LU example, reuse $\mathbf{L}$ and $\mathbf{U}$ with a second right-hand side $[1, 0]^\top$. Forward substitution gives $\mathbf{y} = [1, -0.5]^\top$, and back substitution gives $\mathbf{x} = [0.3, -0.2]^\top$. Multiplication by the original $\mathbf{A}$ recovers $[1, 0]^\top$. A separate Jacobi rehearsal uses the same diagonally dominant $\mathbf{A}$ with $\mathbf{b} = [2, 1]^\top$, so the first two iterates from zero are $[0.5, 0.25]^\top$ and $[0.5625, 0.375]^\top$. Compute its exact solution and the contraction bound yourself.

For a discretized diffusion test, choose a polynomial with a known second derivative and fixed endpoints, build the interior right-hand side, and check the recovered grid values. Then refine the grid for a non-polynomial reference and separate discretization error from linear-solver error. A tiny linear residual only verifies the discrete equations; it does not prove a fine enough physical grid.

## Scope and sources

[MIT OCW 2.086 Fall 2014 syllabus](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/) frame the linear-system and sparse-computation strand. This original reading develops small factorizations, one convergent iteration and structured discretization. General preconditioning, production sparse solvers and full roundoff analysis require further study. No external asset or code is copied. Original material is CC BY 4.0; review and workload measurement remain open.
