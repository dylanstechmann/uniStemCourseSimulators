# Krylov Methods and GMRES: Arnoldi, Least-Squares Residuals, Restarts, and CG Comparison

**Course:** Numerical Methods for Scientific Computing (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-qualification, production-benchmark, regulatory, or clinical claims.

## 1. Krylov Subspaces for Nonsymmetric Systems

Conjugate Gradient relies on symmetry and positive definiteness, so it cannot be applied directly to a general nonsymmetric matrix $A \in \mathbb{R}^{n \times n}$. Instead, starting from $x_0$ with residual $r_0 = b - A x_0$ and $\beta = \|r_0\|_2$, Krylov subspace methods search the affine space

$$x_m \in x_0 + \mathcal{K}_m(A, r_0), \qquad \mathcal{K}_m(A, r_0) = \operatorname{span}\{r_0, A r_0, \dots, A^{m-1} r_0\}.$$

The **Generalized Minimal Residual (GMRES)** method chooses the iterate in this affine space that minimizes the Euclidean residual norm $\|b - A x_m\|_2$.

## 2. Arnoldi Orthogonalization and the Hessenberg Relation

The Arnoldi process builds an orthonormal basis $V_m = [q_1, \dots, q_m]$ of $\mathcal{K}_m(A, r_0)$ with $q_1 = r_0 / \beta$ by modified Gram–Schmidt. At step $j$:

$$w = A q_j, \qquad h_{ij} = q_i^T w \quad (i = 1, \dots, j), \qquad w \leftarrow w - \sum_{i=1}^{j} h_{ij} q_i, \qquad h_{j+1,j} = \|w\|_2, \qquad q_{j+1} = \frac{w}{h_{j+1,j}}.$$

Stacking the coefficients yields the Arnoldi decomposition

$$A V_m = V_{m+1} \bar{H}_m,$$

where $V_{m+1}$ has orthonormal columns and $\bar{H}_m$ is $(m+1) \times m$ upper Hessenberg (entries $h_{ij} = 0$ for $i > j+1$). If $h_{j+1,j} = 0$, the Krylov subspace is invariant under $A$ and the corresponding linear system is solved exactly in that subspace (in exact arithmetic). In finite precision, classical and modified Gram–Schmidt lose orthogonality, so practical implementations reorthogonalize.

## 3. GMRES as Least-Squares Residual Minimization

Any candidate $x_m = x_0 + V_m y$ has residual

$$b - A(x_0 + V_m y) = r_0 - A V_m y = \beta V_{m+1} e_1 - V_{m+1} \bar{H}_m y = V_{m+1}\big(\beta e_1 - \bar{H}_m y\big).$$

Because $V_{m+1}$ is orthonormal, minimizing the Euclidean residual norm is exactly the small $(m+1) \times m$ least-squares problem

$$\min_{y \in \mathbb{R}^m} \left\|\beta e_1 - \bar{H}_m y\right\|_2,$$

solved by the normal equations $\bar{H}_m^T \bar{H}_m y = \beta \bar{H}_m^T e_1$ (or a QR factorization of $\bar{H}_m$). Each step costs one matrix-vector product plus $O(mn)$ orthogonalization work, stores $O(mn)$ basis entries, and full GMRES terminates in at most $n$ steps in exact arithmetic. Since the Krylov subspaces are nested, the GMRES residual norm is monotone nonincreasing.

## 4. Restarted GMRES and Convergence Behavior

Storing all $m$ basis vectors is prohibitive for large $n$, so **restarted GMRES($m$)** stops after $m$ steps, updates $x_0 \leftarrow x_m$, resets the basis, and builds a new Krylov subspace from the new residual. Restarting bounds memory at $O(mn)$ but discards the larger Krylov subspace: restarted GMRES can stagnate or lose the rapid convergence of full GMRES on difficult nonnormal systems. If each restart cycle contracts the residual by a factor $\rho$, then after $c$ cycles the residual ratio is at most $\rho^c$; for example, $\rho = 0.40$ over four cycles gives $0.40^4 = 0.0256$.

## 5. Comparison with CG on a Synthetic Nonsymmetric System

For SPD $A$, CG minimizes the $A$-norm of error over Krylov subspaces and has a short three-term recurrence, requiring constant work per iteration and no restart. GMRES minimizes the Euclidean residual, applies to general nonsymmetric matrices, and requires the growing Arnoldi basis. Applying CG to the normal equations $A^T A$ restores symmetry and positive definiteness for nonsymmetric $A$, but the condition number squares:

$$\kappa_2(A^T A) = \kappa_2(A)^2.$$

That squaring can slow convergence and amplify roundoff. For our synthetic $3 \times 3$ matrix below, $\kappa_2(A) \approx 1.9081$ while $\kappa_2(A^T A) \approx 3.6408$, consistent with $\kappa_2(A)^2 \approx 1.9081^2$.

## 6. First-Principles Derivation

The GMRES normal equations follow from differentiating $\phi(y) = \|\beta e_1 - \bar{H}_m y\|_2^2 = \beta^2 - 2\beta e_1^T \bar{H}_m y + y^T \bar{H}_m^T \bar{H}_m y$: setting $\nabla_y \phi = -2\beta \bar{H}_m^T e_1 + 2 \bar{H}_m^T \bar{H}_m y = 0$ gives $\bar{H}_m^T \bar{H}_m y = \beta \bar{H}_m^T e_1$. If $\bar{H}_m$ has full column rank, $y$ is unique. For nested subspaces $\mathcal{K}_m \subset \mathcal{K}_{m+1}$ the feasible set of residuals grows, so the minimum residual norm cannot increase. At step $m$ with orthonormal $V_m$, the residual norm equals the least-squares value because orthogonal transformations preserve the 2-norm. Restarting replaces the nested subspace by a fresh one of dimension at most $m$, so the full-GMRES monotonicity proof no longer implies fast global convergence.

## 7. Worked Example: One Explicit Arnoldi/GMRES Calculation

Take the synthetic nonsymmetric matrix and right-hand side

$$A = \begin{bmatrix} 4 & 1 & 0 \\ -1 & 3 & 1 \\ 0 & -1 & 2 \end{bmatrix}, \qquad b = r_0 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \qquad x_0 = 0, \qquad \beta = 1.$$

Then $q_1 = [1,0,0]^T$. The first Arnoldi step gives $w = A q_1 = [4,-1,0]^T$, $h_{11} = q_1^T w = 4$, $w_\perp = [0,-1,0]^T$, $h_{21} = 1$, and $q_2 = [0,-1,0]^T$. With $\bar{H}_1 = [4;\,1]$, the one-step GMRES coefficient is $y_1 = 4 / (4^2 + 1^2) = 4/17$, and the residual norm is

$$\beta \frac{h_{21}}{\sqrt{h_{11}^2 + h_{21}^2}} = \frac{1}{\sqrt{17}} \approx 0.242536.$$

The second Arnoldi step computes $w = A q_2 = [-1,-3,1]^T$; subtracting $h_{12} q_1 = -1 \cdot q_1$ leaves $[0,-3,1]^T$, then $h_{22} = q_2^T w = 3$ leaves $[0,0,1]^T$, so $h_{32} = 1$ and $q_3 = [0,0,1]^T$. Thus

$$\bar{H}_2 = \begin{bmatrix} 4 & -1 \\ 1 & 3 \\ 0 & 1 \end{bmatrix}, \qquad \bar{H}_2^T \bar{H}_2 = \begin{bmatrix} 17 & -1 \\ -1 & 11 \end{bmatrix}, \qquad \bar{H}_2^T e_1 = \begin{bmatrix} 4 \\ -1 \end{bmatrix}.$$

Solving gives $y = [43/186,\, -13/186]^T$ and residual norm $1/\sqrt{186} \approx 0.073324$. The third step adds $A q_3 = [0,1,2]^T$, making the Krylov dimension full ($3$) and driving the exact-arithmetic residual to zero.

For comparison, $A^T A$ has eigenvalues $17.2192$, $11.0513$, and $4.7295$, so $\kappa_2(A^T A) = 3.6408$ and the CG Chebyshev factor is $\rho = (\sqrt{3.6408}-1)/(\sqrt{3.6408}+1) \approx 0.312263$. At $k = 2$, the CG bound on $A^T A$ is $2\rho^2 \approx 0.195016$, larger than the GMRES residual $0.073324$ on the original nonsymmetric system. These figures are synthetic illustrative arithmetic, not production benchmark measurements.

## 8. Model Limits and Confounders

Loss of Arnoldi orthogonality in finite precision can corrupt the Hessenberg relation and make computed GMRES residuals disagree with the true residual $b - A x_m$; residual replacement or reorthogonalization mitigates this. Eigenvalue-only convergence predictions are unreliable for highly nonnormal matrices, where pseudospectra and field-of-values bounds better describe GMRES behavior. Restarted GMRES may stagnate, and applying CG to normal equations squares the condition number and can destroy accuracy. All matrices, systems, and residual histories in this reading are small synthetic teaching models; no software qualification, safety-critical certification (DO-178C, IEC 62304), regulatory, or clinical claim is made.
