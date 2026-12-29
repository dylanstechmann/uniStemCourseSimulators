# Sparse Linear Solvers (CG, GMRES, AMG Preconditioning), Matrix Conditioning & Modal/Buckling Eigenproblems

## Learning aims

Assembling a 3D finite element mesh with $N = 2 \times 10^6$ degrees of freedom produces a stiffness matrix $\mathbf{K}$ with $4 \times 10^{12}$ nominal entries—over $32$ terabytes if stored densely—yet fewer than $10^{-5}$ of those entries are nonzero because each node couples only to its immediate element neighbors! Even more critically, refining mesh spacing $h$ drives the matrix spectral condition number $\kappa_2(\mathbf{K}) = \lambda_{\max}/\lambda_{\min}$ upward as $O(h^{-2})$ for second-order PDEs (and $O(h^{-4})$ for fourth-order beam/plate bending!), causing naive unpreconditioned iterative solvers to stall and dense/direct LU factorizations in 3D to exhaust RAM through catastrophic fill-in. Meanwhile, structural vibration and stability analyses replace static $\mathbf{K}\mathbf{U} = \mathbf{F}$ solves with large sparse **generalized eigenproblems** governing natural frequencies and critical Euler buckling loads!

Building directly on linear algebra (`linear-algebra`) and numerical methods (`numerical-methods`), this module quantifies sparse direct versus Krylov iterative solver scaling (**Conjugate Gradient** for symmetric positive definite elasticity/conduction and **GMRES** for nonsymmetric CFD systems), derives the **CG condition-number convergence bound**, explains why **Algebraic Multigrid (AMG)** preconditioning restores mesh-independent $O(N)$ scalability, and solves structural **modal vibration** and **linear buckling** generalized eigenproblems using consistent versus lumped mass matrices and geometric stiffness.

## Sparse storage, direct fill-in versus Krylov iteration, and matrix conditioning

Finite element and finite volume stiffness matrices are stored in **Compressed Sparse Row (CSR)** format—holding only the nonzero values, column indices, and row pointers so memory scales linearly as $O(N)$. When solving $\mathbf{K}\mathbf{U} = \mathbf{F}$ directly via sparse Cholesky ($\mathbf{K} = \mathbf{L}\mathbf{L}^T$ for SPD systems) or sparse LU ($\mathbf{K} = \mathbf{L}\mathbf{U}$ for nonsymmetric systems), Gaussian elimination introduces new nonzeros inside zero positions called **fill-in**. Even with optimal nested-dissection or Reverse Cuthill–McKee (RCM) node reordering, 3D sparse direct factorization requires $O(N^{4/3})$ memory and $O(N^2)$ floating-point operations—making direct solvers lightning-fast for 2D problems ($N \lesssim 3 \times 10^5$) yet prohibitive for multi-million-DOF 3D models!

**Krylov subspace iterative methods** avoid factorization fill-in completely by constructing approximations inside $\mathcal{K}_k(\mathbf{K}, \mathbf{r}_0) = \operatorname{span}\{\mathbf{r}_0, \mathbf{K}\mathbf{r}_0, \dots, \mathbf{K}^{k-1}\mathbf{r}_0\}$ using only sparse matrix–vector products ($O(N)$ work per iteration!):
- **Conjugate Gradient (CG):** Strictly requires **symmetric positive definite (SPD)** $\mathbf{K} = \mathbf{K}^T \succ 0$ (static linear elasticity, steady heat conduction, pressure Poisson equation). Minimizes exact energy error $\|\mathbf{u} - \mathbf{u}_k\|_{\mathbf{K}}$ over $\mathcal{K}_k$ using short three-term recurrences ($O(N)$ memory!).
- **GMRES (Generalized Minimal Residual):** Handles arbitrary **nonsymmetric** linear systems arising from convection-dominated CFD Jacobians or coupled multiphysics blocks! Minimizes residual norm $\|\mathbf{b} - \mathbf{A}\mathbf{u}_k\|_2$ via Arnoldi orthogonalization; because orthogonalization cost and memory grow with iteration count $k$, large CFD codes deploy restarted $\mathrm{GMRES}(m)$ (typically $m = 30$–$100$) or **BiCGSTAB**.

| Solver Family | Matrix Requirement | 3D Memory Scaling | 3D Work Scaling | Mesh-Refinement Sensitivity |
|---|---|---|---|---|
| Sparse direct Cholesky / LU | SPD / general invertible | $O(N^{4/3})$ (fill-in) | $O(N^2)$ | Insensitive to $\kappa$, RAM-limited in 3D |
| Unpreconditioned CG | Strictly SPD | $O(N)$ | $O(N^{4/3})$ ($\propto N\sqrt{\kappa}$) | Iterations grow $\propto h^{-1}$ as mesh refines |
| Jacobi / ILU(0) preconditioned CG/GMRES | SPD / general | $O(N)$ | $O(N^{4/3})$ (smaller constant) | Still grows $\propto h^{-1}$ (misses smooth global modes) |
| **AMG-preconditioned CG / GMRES** | SPD / elliptic-dominated | $O(N)$ | **Near-linear $O(N \log N)$ to $O(N)$** | Mesh-independent $\kappa_{\mathrm{prec}} = O(1)$! |

## Derivation: condition-number scaling, CG convergence, AMG, and structural eigenproblems

### 1. Elliptic stiffness condition number and the CG convergence bound

For a second-order elliptic PDE discretized on a uniform mesh of spacing $h$ across domain length $L$, the smallest eigenvalue corresponds to the smoothest global half-sine mode ($\lambda_{\min} \sim (\pi/L)^2 h^d$ after mass scaling, or $O(h^2)$ relative to diagonal), while the largest eigenvalue corresponds to the highest-frequency node-to-node Nyquist mode ($\lambda_{\max} \sim 4/h^2$ times the same factor). Their ratio—the **2-norm spectral condition number**—scales inversely with mesh size squared:

$$
\kappa_2(\mathbf{K}) = \frac{\lambda_{\max}(\mathbf{K})}{\lambda_{\min}(\mathbf{K})} \propto \left(\frac{L}{h}\right)^2.
$$

Halving mesh spacing $h \to h/2$ multiplies $\kappa_2(\mathbf{K})$ by **$4\times$** in 1D, 2D, and 3D alike! (For fourth-order thin-plate or Euler–Bernoulli beam bending, $\kappa_2 \propto h^{-4}$—halving $h$ multiplies $\kappa_2$ by **$16\times$**!)

By minimax Chebyshev polynomial approximation on $[\lambda_{\min}, \lambda_{\max}]$, the worst-case Conjugate Gradient energy-norm error after $k$ iterations satisfies the classic **CG convergence bound**:

$$
\frac{\|\mathbf{u} - \mathbf{u}_k\|_{\mathbf{K}}}{\|\mathbf{u} - \mathbf{u}_0\|_{\mathbf{K}}} \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k \approx 2\,\exp\!\left(-\frac{2k}{\sqrt{\kappa}}\right).
$$

Solving for the upper-bound iteration count $k$ needed to guarantee relative error reduction $\epsilon$:

$$
k \ge \frac{\ln(\epsilon / 2)}{\ln\!\left(\dfrac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)} \approx \frac{\sqrt{\kappa}}{2}\,\ln\!\left(\frac{2}{\epsilon}\right).
$$

Without preconditioning, $k \propto \sqrt{\kappa} \propto h^{-1}$: refining a 3D mesh $2\times$ multiplies DOFs by $8\times$ AND doubles CG iterations, driving total work up $16\times$ ($O(N^{4/3})$)! Applying a symmetric positive definite **preconditioner** $\mathbf{M} \approx \mathbf{K}$ replaces $\kappa(\mathbf{K})$ with $\kappa(\mathbf{M}^{-1}\mathbf{K})$. Simple diagonal (Jacobi) or single-level Incomplete LU ($\mathrm{ILU}(0)$) smoothers damp local high-frequency errors rapidly yet leave long-wavelength smooth errors untouched! **Algebraic Multigrid (AMG)** overcomes this completely by coarsening matrix graph connections algebraically into a hierarchy of coarser levels where smooth errors look oscillatory and vanish in a few Gauss–Seidel smoothing sweeps, keeping $\kappa(\mathbf{M}_{\mathrm{AMG}}^{-1}\mathbf{K}) = O(1)$ independent of $h$!

### 2. Modal natural frequencies and linear Euler buckling generalized eigenproblems

Undamped free harmonic vibration $\mathbf{u}(t) = \boldsymbol{\phi}\sin(\omega t)$ converts Newton's second law $\mathbf{M}\ddot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{0}$ into the **generalized modal eigenproblem**:

$$
\left(\mathbf{K} - \omega_i^2\,\mathbf{M}\right)\boldsymbol{\phi}_i = \mathbf{0}, \qquad f_i = \frac{\omega_i}{2\pi}, \qquad \omega_i^2 = \frac{\boldsymbol{\phi}_i^T\,\mathbf{K}\,\boldsymbol{\phi}_i}{\boldsymbol{\phi}_i^T\,\mathbf{M}\,\boldsymbol{\phi}_i} \quad (\text{Rayleigh quotient}).
$$

Integrating kinetic energy $\frac{1}{2}\int \rho A\,\dot{u}^2\,dx$ using the same element shape functions $N_i$ yields the **consistent mass matrix** $\mathbf{m}_C^{(e)} = \frac{\rho A L_e}{6}\begin{bmatrix}2 & 1\\ 1 & 2\end{bmatrix}$, whereas lumping half the element mass at each node gives the diagonal **lumped mass matrix** $\mathbf{m}_L^{(e)} = \frac{\rho A L_e}{2}\begin{bmatrix}1 & 0\\ 0 & 1\end{bmatrix}$. By the Rayleigh–Ritz minimax theorem, a conforming mesh with **consistent mass strictly over-estimates** exact continuum natural frequencies ($\omega_{i,C} \ge \omega_{i,\mathrm{exact}}$), whereas lumped mass typically under-estimates low modes while enabling diagonal inversion in explicit time stepping!

Under compressive prestress $\sigma_0$, geometric nonlinearity adds a **geometric (stress) stiffness matrix** $\mathbf{K}_G$ proportional to axial load $P$, yielding the **linear buckling generalized eigenproblem**:

$$
\left(\mathbf{K} + \lambda_{\mathrm{cr}}\,\mathbf{K}_G\right)\boldsymbol{\phi} = \mathbf{0} \implies P_{\mathrm{cr}} = \lambda_{\mathrm{cr}}\,P_{\mathrm{ref}}.
$$

For a single 2-node Hermitian Euler–Bernoulli beam element of flexural rigidity $EI$ and length $L$ clamped at one end and free at the tip, the consistent elastic and geometric stiffness matrices yield $P_{\mathrm{cr,FEM}} = 2.486\,EI/L^2$—barely $0.75\%$ above Euler's exact analytical flagpole buckling load $\frac{\pi^2}{4}EI/L^2 = 2.4674\,EI/L^2$! Linear eigenvalue buckling ignores initial geometric imperfections, residual welding stresses, and material yielding, so it usually **overestimates** the collapse load of real columns and is badly unconservative for thin shells. It is not a bound for every structure: an edge-supported flat plate has stable post-buckling strength and can carry more than its eigenvalue load.

## Fully worked example

Evaluate condition-number scaling, exact CG iteration bounds, AMG speedup, 1-element consistent modal frequency, and linear buckling load.

1. **Elliptic condition-number refinement scaling:**
   A 2D linear elasticity mesh with spacing $h_0 = 4.0\ \mathrm{mm}$ has $\kappa_0 = 2.50 \times 10^4$. Since $\kappa \propto h^{-2}$:
   - Refining uniformly by $r_g = 2$ ($h = 2.0\ \mathrm{mm}$): $\kappa = 2.50 \times 10^4 \times 2^2 = 1.00 \times 10^5$.
   - Refining uniformly by $r_g = 4$ ($h = 1.0\ \mathrm{mm}$): $\kappa = 2.50 \times 10^4 \times 4^2 = 4.00 \times 10^5$!

2. **Exact CG iteration bound and AMG preconditioning reduction:**
   - For $\kappa = 100$ ($\sqrt{\kappa} = 10$) and target relative energy error $\epsilon = 10^{-4}$:

$$
\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} = \frac{9}{11}, \qquad k = \frac{\ln(5.00 \times 10^{-5})}{\ln(9/11)} = \frac{-9.90349}{-0.20067} = 49.35\ \text{iterations}\ (\text{50 integer steps}).
$$

   - If an unpreconditioned 3D mesh has $\kappa = 1.00 \times 10^4$ ($\sqrt{\kappa} = 100$) and AMG reduces preconditioned $\kappa_{\mathrm{AMG}} = 4.00$ ($\sqrt{\kappa_{\mathrm{AMG}}} = 2$), asymptotic CG iteration count drops by factor:

$$
\frac{\sqrt{\kappa}}{\sqrt{\kappa_{\mathrm{AMG}}}} = \frac{100}{2} = 50.0\ \text{fold!}
$$

3. **1-element fixed–free steel bar fundamental modal frequency (consistent vs. lumped vs. exact):**
   Consider a steel rod ($E = 200{,}000\ \mathrm{MPa} = 2.00 \times 10^{11}\ \mathrm{Pa}$, $\rho = 7850\ \mathrm{kg/m^3}$, $L = 1.00\ \mathrm{m}$). Longitudinal wave speed is $c = \sqrt{E/\rho} = \sqrt{2.00 \times 10^{11}/7850} = 5047.54\ \mathrm{m/s}$. Eliminating the clamped base DOF leaves $k_{22} = EA/L$, consistent $m_{22,C} = \rho A L / 3$, and lumped $m_{22,L} = \rho A L / 2$:

$$
\omega_{1,C} = \sqrt{\frac{k_{22}}{m_{22,C}}} = \frac{\sqrt{3}\,c}{L} = 8742.6\ \mathrm{rad/s} \implies f_{1,C} = \frac{8742.6}{2\pi} = 1391.4\ \mathrm{Hz}.
$$

   Compare exact continuum $f_{1,\mathrm{exact}} = c/(4L) = 1261.9\ \mathrm{Hz}$ ($+10.3\%$ consistent upper bound) and lumped $f_{1,L} = \sqrt{2}\,c/(2\pi L) = 1136.1\ \mathrm{Hz}$ ($-10.0\%$ lower estimate)!

4. **1-element cantilever linear Euler buckling load:**
   For a cantilever column with $EI = 400{,}000\ \mathrm{N\cdot m^2}$ and $L = 2.00\ \mathrm{m}$, keep the tip deflection and rotation as the two free degrees of freedom. With $\mu = P L^2/(30\,EI)$, setting $\det(\mathbf{K} - P\,\mathbf{K}_G^{(1)}) = 0$ for the unit-load geometric stiffness $\mathbf{K}_G^{(1)}$ gives:

$$
(12 - 36\mu)(4 - 4\mu) - (6 - 3\mu)^2 = 135\mu^2 - 156\mu + 12 = 0 \implies \mu = 0.082865, \qquad P_{\mathrm{cr,FEM}} = 30\mu\,\frac{EI}{L^2} = 2.486\,\frac{EI}{L^2}.
$$

$$
P_{\mathrm{cr,FEM}} = 2.486\,\frac{400{,}000}{(2.00)^2} = 248{,}600\ \mathrm{N} = 248.6\ \mathrm{kN},
$$

   strictly bounding Euler's exact $246.7\ \mathrm{kN}$ from above by $+0.75\%$!

## Regimes, assumptions, and non-operational scope boundaries

Real-world AMG scalability degrades on strongly anisotropic stretched boundary-layer meshes or indefinite incompressible saddle-point matrices (Module 9), requiring semi-coarsening or Schur-complement block preconditioners. Likewise, linear buckling eigenanalysis NEVER predicts imperfection-sensitive shell snap-through or elastoplastic column collapse—nonlinear arc-length (Riks) post-buckling analysis and physical proof testing are mandatory for real structures. All solver benchmarks and eigenproblems in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural stamp, no ASME BPVC or nuclear qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
