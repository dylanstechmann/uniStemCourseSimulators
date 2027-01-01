# Numerical Methods for Scientific Computing

**Maturity: partial. Version: 0.5.0.**

First-principles quantitative numerical analysis linking IEEE-754 floating-point arithmetic, backward error and problem conditioning, bracketing/fixed-point/Newton/secant root finding, LU/Cholesky/QR/SVD direct solvers with sparse CSC/CSR storage and fill-reducing elimination orderings, Jacobi/Gauss-Seidel/CG/Arnoldi/GMRES iterative solvers and QR eigenvalue iterations, Lagrange/Newton/Chebyshev polynomial interpolation, cubic splines, Richardson differentiation and Gauss-Legendre quadrature, explicit/adaptive Runge-Kutta and stiff A/L-stable BDF ODE integrators, multivariate Newton/BFGS optimization, FFT aliasing and spectral differentiation, and finite-difference PDE stability across synthetic models.

## Prerequisites

Programming & Numerical Methods for Bioengineering, Calculus II, and Linear Algebra are required planned prerequisites (`course_ids: ["programming", "calculus-2", "linear-algebra"]`), with Probability and Statistics recommended (`recommended_course_ids: ["statistics"]`). These planned relationships establish no university equivalency, certification, or academic credit.

## Authored outcomes

- Quantify IEEE-754 floating-point rounding bounds, problem conditioning, backward error, and root-finding convergence rates across bracketing, fixed-point, secant, and Newton-Raphson algorithms.
- Formulate direct and iterative linear solvers (sparse CSC/CSR storage, fill-reducing elimination orderings, LU with partial pivoting, Cholesky, QR, truncated SVD, Jacobi/Gauss-Seidel, Conjugate Gradient, Arnoldi/GMRES) and eigenvalue iterations with explicit FLOP/storage cost and conditioning bounds.
- Construct polynomial, Chebyshev, and cubic spline interpolants alongside Richardson-extrapolated finite differences and Newton-Cotes / Gauss-Legendre quadrature formulas with truncation-error control.
- Analyze explicit and stiff implicit ODE integrators, multivariate Newton/BFGS optimization updates, and FFT spectral differentiation/aliasing limits using stability regions and step-size criteria.
- Reconcile synthetic solver convergence, CG residual contraction, and stiff amplification traces while preserving blank unrecorded channels and correlated parameter-sweep provenance.
- Synthesize coupled finite-difference PDE stability, solver runtime, and error-budget constraints across synthetic discretizations and distinguish mathematical verification from software certification or operational claims.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [IEEE-754 Floating-Point Arithmetic, Rounding Error, Conditioning & Stability](modules/01-floating-point-error-conditioning.md) | 7 | 5 |
| 2 | [Root Finding I: Bisection Bracketing, Fixed-Point Contraction & Acceleration](modules/02-root-finding-bracketing-fixed-point.md) | 7 | 5 |
| 3 | [Root Finding II: Newton-Raphson, Secant Method & Asymptotic Convergence Orders](modules/03-root-finding-newton-secant-convergence.md) | 7 | 5 |
| 4 | [Direct Linear Solvers: LU Factorization, Partial Pivoting, Growth Factor & Cholesky](modules/04-direct-linear-solvers-lu-cholesky.md); [Sparse Matrices: CSC/CSR Storage, Elimination Graphs, Fill-In & Fill-Reducing Orderings](modules/16-sparse-matrices-elimination-fill.md) | 18 | 9 |
| 5 | [Orthogonalization, Linear Least Squares, QR Factorization & SVD Regularization](modules/05-least-squares-qr-svd.md) | 7 | 5 |
| 6 | [Iterative Linear Solvers & Eigenvalue Algorithms: Jacobi, Gauss-Seidel, CG & QR Iteration](modules/06-iterative-solvers-eigenvalues.md); [Krylov Methods & GMRES: Arnoldi, Hessenberg Decomposition, Least-Squares Residuals, Restarts & CG Comparison](modules/17-krylov-arnoldi-gmres.md) | 18 | 9 |
| 7 | [Polynomial Interpolation: Lagrange, Newton Divided Differences & Chebyshev Nodes](modules/07-polynomial-interpolation-chebyshev.md) | 7 | 5 |
| 8 | [Piecewise Cubic Splines: Hermite, Natural, Clamped & Minimum-Curvature Approximation](modules/08-cubic-splines-piecewise-approximation.md) | 7 | 5 |
| 9 | [Numerical Differentiation, Richardson Extrapolation & Gauss-Legendre Quadrature](modules/09-differentiation-quadrature-gauss.md) | 8 | 5 |
| 10 | [Initial-Value ODEs: Explicit Runge-Kutta, Local/Global Error & Adaptive Embedded Pairs](modules/10-ode-runge-kutta-adaptive-stepping.md) | 9 | 5 |
| 11 | [Stiff ODEs, A-Stability, Implicit Solvers & Backward Differentiation Formulas](modules/11-stiff-odes-implicit-bdf.md) | 8 | 5 |
| 12 | [Nonlinear Systems & Numerical Optimization: Multivariate Newton, Steepest Descent & BFGS](modules/12-nonlinear-systems-optimization.md); [Virtual Lab: Synthetic Solver Convergence, Stiff Stability & Conditioning Reconciliation](labs/numerical-solver-traces-lab.md) | 13 | 9 |
| 13 | [Discrete Fourier Transform, FFT Complexity, Aliasing & Spectral Differentiation](modules/13-fft-spectral-methods-aliasing.md); [Coupled PDE & Iterative Solver Audit Project Guide (Optional, Ungraded)](assignments/pde-solver-audit-project-guide.md) | 12 | 8 |
| 14 | [Finite-Difference BVPs, Parabolic/Hyperbolic PDEs, CFL & Von Neumann Stability](modules/14-finite-difference-bvp-pde-stability.md); [Case Analysis: Error Budget Verification, Solver Conditioning & Discretization Identifiability](modules/15-error-budget-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.5.0, formative-only): 19 modules/lessons comprising 17 topic readings (including the new `numerical-methods-17` sparse CSC/CSR storage, elimination-graph fill-in, symbolic elimination tree, and fill-reducing ordering lesson and `numerical-methods-18` Arnoldi/Hessenberg and GMRES least-squares/restart/CG-comparison lesson), 1 synthetic CSV solver-trace virtual lab (`labs/numerical-solver-traces-lab.md`), and 1 optional coupled PDE/solver audit project guide (`assignments/pde-solver-audit-project-guide.md`) with rehearsal and candidate CSVs; 141 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, single-choice, and structured analytic-rubric items, with 42 seeded `authored-variants-v1` variants, including 2 new structured items); 88 retrieval cards; and 6 self-assessment Case studio entries. All checks are ungraded practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All matrices, sparse graphs, fill counts, Krylov residuals, error norms, stability traces, and PDE configurations are original synthetic teaching models. Software qualification for safety-critical flight (DO-178C), automotive, nuclear, or medical-device (IEC 62304) systems, FDA/EMA regulatory approval pathways, clinical trial execution, drug commercialization, and human or patient dosing calculations are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 2.086, 18.335J, 18.330, 18.085) and public technical references (NIST DLMF Ch. 3, LibreTexts Scientific Computing) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
