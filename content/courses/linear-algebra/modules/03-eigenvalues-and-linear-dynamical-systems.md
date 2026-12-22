# Eigenvalues and linear dynamical systems

An eigenvector is a nonzero direction that a square matrix $A \in \mathbb{R}^{n \times n}$ sends to a scalar multiple of itself:

$$
A\mathbf{v} = \lambda\mathbf{v}, \qquad \mathbf{v} \ne \mathbf{0} \iff (A - \lambda I)\mathbf{v} = \mathbf{0}.
$$

The eigenvalue $\lambda$ tells how that direction is scaled in one matrix application. This simple relation becomes powerful in a dynamical system because repeated updates or continuous evolution apply the same linear map again and again. When the state can be decomposed into eigenvector directions, each component evolves independently according to its own eigenvalue.

The eigenvalues themselves are the roots of the characteristic equation $\det(A - \lambda I) = 0$; the [determinants lesson](14-determinants-volume-row-operations-and-invertibility.md) explains why that test detects exactly the values of $\lambda$ that make $A - \lambda I$ singular.

## Learning objectives

By the end of this lesson, you should be able to:

1. Interpret eigenvalues in discrete- and continuous-time linear dynamics.
2. Connect diagonalization to mode-by-mode behavior.

## Decompose the state into modes

Suppose $A$ has $n$ linearly independent eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$. Put them into the columns of the invertible eigenvector matrix $S = \begin{bmatrix}\mathbf{v}_1 & \cdots & \mathbf{v}_n\end{bmatrix}$, and put their eigenvalues on the diagonal of $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Because $AS = S\Lambda$, right-multiplying by $S^{-1}$ yields the diagonalization

$$
A = S\Lambda S^{-1}, \qquad A^k = S\Lambda^k S^{-1}.
$$

Writing the initial state as $\mathbf{x}_0 = S\mathbf{c}$ (where $\mathbf{c} = S^{-1}\mathbf{x}_0$) expresses it as a linear combination of eigenvector modes. In discrete time, for the recurrence

$$
\mathbf{x}_{k+1} = A\mathbf{x}_k,
$$

the state after $k$ updates evolves mode-by-mode:

$$
\mathbf{x}_k = A^k\mathbf{x}_0 = S\Lambda^k\mathbf{c} = \sum_{i=1}^n c_i \lambda_i^k \mathbf{v}_i.
$$

The component along eigenvector $\mathbf{v}_i$ is multiplied by $\lambda_i^k$. If $|\lambda_i| < 1$, that mode decays; if $|\lambda_i| > 1$, its magnitude grows; if $\lambda_i < 0$, its sign alternates as it is scaled. A complex conjugate eigenvalue pair $\lambda = r e^{\pm i\theta}$ produces rotating or oscillating real components, with amplitude controlled by $r^k = |\lambda|^k$.

The modal coefficient vector $\mathbf{c} = S^{-1}\mathbf{x}_0$ matters. A fast-growing eigenmode has no effect on a particular trajectory if that trajectory has $c_i = 0$, though tiny perturbations can excite it. Eigenvalues characterize the system map; the initial condition determines which modes are present in a trajectory.

## Worked example: discrete modes

Take the diagonal system

$$
A = \begin{bmatrix}0.8 & 0 \\ 0 & -0.5\end{bmatrix}, \qquad \mathbf{x}_0 = \begin{bmatrix}1 \\ 2\end{bmatrix}.
$$

The standard coordinate axes are eigenvectors with eigenvalues $\lambda_1 = 0.8$ and $\lambda_2 = -0.5$. After $k = 3$ steps,

$$
\mathbf{x}_3 = A^3\mathbf{x}_0 = \begin{bmatrix}0.8^3 & 0 \\ 0 & (-0.5)^3\end{bmatrix}\begin{bmatrix}1 \\ 2\end{bmatrix} = \begin{bmatrix}0.512 \\ -0.25\end{bmatrix}.
$$

The first component decays monotonically without changing sign ($1 \to 0.8 \to 0.64 \to 0.512$). The second decays while alternating sign ($2 \to -1 \to 0.5 \to -0.25$). In general, a finite-dimensional discrete-time linear system is asymptotically stable when every eigenvalue satisfies $|\lambda_i| < 1$, so every mode tends to zero. An eigenvalue on the unit circle ($|\lambda_i| = 1$) does not decay, and a Jordan block on the unit circle can add polynomial growth; therefore "magnitude at most $1$" alone is not enough to conclude asymptotic decay.

## Continuous-time modes

For the continuous-time linear ODE system

$$
\dot{\mathbf{x}}(t) = A\mathbf{x}(t), \qquad \mathbf{x}(0) = \mathbf{x}_0,
$$

the exact solution is given by the matrix exponential $\mathbf{x}(t) = e^{At}\mathbf{x}_0$, defined by the convergent power series $e^{At} = \sum_{k=0}^\infty \frac{t^k}{k!} A^k$. Along any eigenvector $\mathbf{v}_i$ with $A\mathbf{v}_i = \lambda_i\mathbf{v}_i$, each power satisfies $A^k\mathbf{v}_i = \lambda_i^k\mathbf{v}_i$, so

$$
e^{At}\mathbf{v}_i = \left(\sum_{k=0}^\infty \frac{(\lambda_i t)^k}{k!}\right)\mathbf{v}_i = e^{\lambda_i t}\mathbf{v}_i.
$$

When $A = S\Lambda S^{-1}$ is diagonalizable, the full solution separates into independent continuous modes:

$$
\mathbf{x}(t) = e^{At}\mathbf{x}_0 = S e^{\Lambda t} S^{-1}\mathbf{x}_0 = \sum_{i=1}^n c_i e^{\lambda_i t}\mathbf{v}_i.
$$

Thus the real part $\operatorname{Re}(\lambda_i)$ controls the exponential envelope. A negative real part ($\operatorname{Re}(\lambda_i) < 0$) means decay; a positive real part ($\operatorname{Re}(\lambda_i) > 0$) means growth. If $\lambda = \alpha + i\beta$, Euler's formula gives $e^{\lambda t} = e^{\alpha t}(\cos \beta t + i\sin \beta t)$, so the associated real motion oscillates with envelope proportional to $e^{\alpha t}$ while $\beta$ sets the angular frequency in the chosen time unit. For the scalar equation $\dot{x} = -2x$, $x(t) = x(0)e^{-2t}$. Its $e$-folding time is $t_e = 1/2$ time unit because the amplitude is multiplied by $e^{-2(1/2)} = e^{-1}$ after that interval.

For a finite-dimensional continuous-time linear system, the origin is asymptotically stable when every eigenvalue has strictly negative real part ($\operatorname{Re}(\lambda_i) < 0$ for all $i$). An eigenvalue with positive real part creates a growing direction. Eigenvalues on the imaginary axis ($\operatorname{Re}(\lambda_i) = 0$) require more care: a simple oscillatory mode may remain bounded without decaying, while a defective eigenvalue can produce polynomial growth. A stability conclusion should state the time model and check all eigenvalues, not just the trace or a few matrix entries.

## Markov and transition matrices

A transition matrix $M$ updates a probability distribution from one step to the next: $\mathbf{p}_{k+1} = M\mathbf{p}_k$. In a Markov model, a stationary distribution $\boldsymbol{\pi}$ is unchanged by the update and satisfies $M\boldsymbol{\pi} = \boldsymbol{\pi}$, corresponding to an eigenvalue $\lambda_1 = 1$ (with row- or column-vector conventions determining which side $M$ acts on). Other eigenvalues describe how deviations $\mathbf{p}_k - \boldsymbol{\pi}$ evolve. Under suitable transition conditions, modes with $|\lambda_i| < 1$ decay and the distribution approaches stationarity; a mode with $|\lambda_2|$ near $1$ decays slowly. Periodicity (such as $\lambda = -1$), multiple stationary classes, and the direction of the update can change the conclusion, so a transition matrix is not automatically a convergence guarantee.

## When diagonalization does not apply directly

Not every matrix has a complete set of $n$ linearly independent real eigenvectors. A real matrix can have complex eigenvalues, and a repeated eigenvalue may have geometric multiplicity smaller than its algebraic multiplicity ($\dim N(A - \lambda I) < m_{\mathrm{alg}}(\lambda)$). In that case, $A$ cannot be written as $S\Lambda S^{-1}$ over the real numbers. Generalized eigenvectors and a Jordan block such as $J = \begin{bmatrix}\lambda & 1 \\ 0 & \lambda\end{bmatrix}$ describe the coupled directions; their solutions include polynomial-exponential factors such as $t e^{\lambda t}$ in continuous time or $k\lambda^{k-1}$ in discrete time. The exponential or geometric power still governs long-term behavior when its rate lies strictly inside or outside the stability boundary, but short-term trajectories can differ sharply from a pure exponential mode.

Even when a matrix is diagonalizable, its eigenvectors need not be orthogonal. If columns of $S$ are nearly parallel ($\kappa_2(S) \gg 1$), small changes in the initial state or matrix can strongly alter the modal coefficients $\mathbf{c} = S^{-1}\mathbf{x}_0$. A system with decaying eigenvalues can also show temporary norm amplification before it decays, especially when eigenvectors are non-orthogonal. Eigenvalues summarize modal rates; they do not by themselves report every transient or sensitivity effect.

## Linearization is local

For a nonlinear model $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$ near an equilibrium $\mathbf{x}^*$ where $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$, the Jacobian matrix $A = D\mathbf{f}(\mathbf{x}^*)$ describes the first-order local linearization $\dot{\boldsymbol{\xi}} \approx A\boldsymbol{\xi}$ for small displacements $\boldsymbol{\xi} = \mathbf{x} - \mathbf{x}^*$. Its eigenvalues characterize nearby behavior under the linear approximation. The conclusion is local: far from the equilibrium, nonlinear terms can dominate, change which states are reachable, or create other equilibria and cycles. State where the model was linearized, the units and time scale, and the range over which the approximation is expected to be useful.

## Common reasoning errors

- Using the continuous-time real-part rule ($\operatorname{Re}(\lambda) < 0$) for a discrete-time update, where eigenvalue magnitude ($|\lambda| < 1$) is the key quantity.
- Assuming that one eigenvalue with $|\lambda| < 1$ makes every discrete mode decay.
- Inferring stability from the trace, determinant, or signs of entries without examining the entire spectrum.
- Assuming a matrix is diagonalizable merely because it has real eigenvalues.
- Treating a stable eigenvalue spectrum as proof that no transient growth occurs.
- Extending a local linearization result to all states of a nonlinear system.

## Further study

MIT OpenCourseWare 18.06SC, *Linear Algebra*, Massachusetts Institute of Technology, offers independent study materials for [Diagonalization and Powers of A](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/diagonalization-and-powers-of-a/) and [Differential Equations and $e^{At}$](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/differential-equations-and-exp-at/). These links are for further study; no source text or problem has been reused in this reading.

## Limits of this lesson

The calculations illustrate linear models with known matrices. In applications, the matrix is estimated, the system may be noisy or time-varying, and a local linear approximation may not hold outside a neighborhood. Eigenvalues organize the behavior of the stated model; they do not validate that model or its assumptions.
