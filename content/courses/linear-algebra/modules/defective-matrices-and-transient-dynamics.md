# Defective matrices, transient growth and matrix exponentials

An eigenvalue describes scaling along an eigenvector; it does not automatically describe the Euclidean norm of every state at every finite time. A square matrix can lack a complete basis of eigenvectors, and even an asymptotically stable matrix can exhibit temporary norm amplification before decaying to zero. This reading extends [linear dynamics](03-eigenvalues-and-linear-dynamical-systems.md), [the spectral theorem](09-symmetric-matrices-spectral-theorem-and-quadratic-forms.md), and the Markov chain lesson to show precisely where diagonalization arguments require additional hypotheses. All states and matrices are exact constructed examples, not biological populations or control-system specifications.

## Repeated eigenvalues do not supply independent eigenvectors

Consider the upper-triangular $2 \times 2$ Jordan-type matrix

$$
J = \begin{bmatrix}1/2 & 2 \\ 0 & 1/2\end{bmatrix},
\qquad
\det(J - \lambda I) = \left(\lambda - \frac{1}{2}\right)^2 = 0.
$$

To find all eigenvectors for the repeated eigenvalue $\lambda = 1/2$, solve $(J - \frac{1}{2}I)\mathbf{x} = \mathbf{0}$:

$$
\begin{bmatrix}0 & 2 \\ 0 & 0\end{bmatrix}\begin{bmatrix}x_1 \\ x_2\end{bmatrix} = \begin{bmatrix}0 \\ 0\end{bmatrix} \implies x_2 = 0 \implies N\!\left(J - \frac{1}{2}I\right) = \operatorname{span}\left\{\begin{bmatrix}1 \\ 0\end{bmatrix}\right\}.
$$

The eigenspace has geometric multiplicity $\dim N(J - \frac{1}{2}I) = 1$, strictly smaller than the algebraic multiplicity $2$. Because no invertible matrix $S$ of two linearly independent eigenvector columns exists, the diagonalization $J = S\Lambda S^{-1}$ is unavailable.

Call such a matrix **defective**. This does not contradict the spectral theorem because $J \ne J^\top$ is not symmetric: a real symmetric matrix with a repeated eigenvalue always admits an orthonormal basis spanning its eigenspace. Counting roots of the characteristic polynomial (algebraic multiplicity) is fundamentally different from counting linearly independent eigenvectors (geometric multiplicity). The distinction is an exact structural property, not an artifact of floating-point tolerances.

## A nilpotent part gives exact powers

Split $J$ into a scalar multiple of the identity plus a strictly upper-triangular nilpotent part:

$$
J = \lambda I + N, \qquad \lambda = \frac{1}{2}, \qquad N = \begin{bmatrix}0 & 2 \\ 0 & 0\end{bmatrix}, \qquad N^2 = \begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}.
$$

Because $\lambda I$ commutes with $N$ and $N^k = 0$ for every $k \ge 2$, the binomial expansion of $(\lambda I + N)^n$ terminates after just two terms:

$$
J^n = (\lambda I + N)^n = \lambda^n I + n\lambda^{n-1} N = \begin{bmatrix}\lambda^n & 2n\lambda^{n-1} \\ 0 & \lambda^n\end{bmatrix}, \qquad n \ge 1.
$$

For $n = 0$, use $J^0 = I$ directly; if $\lambda = 0$, handle the purely nilpotent matrix separately ($N^1 = N$ and $N^n = 0$ for $n \ge 2$) rather than evaluating $0^{n-1}$. This is a targeted $2 \times 2$ derivation, not a general Jordan canonical-form algorithm.

Starting from the unit initial state $\mathbf{x}_0 = (0, 1)^\top$, the exact trajectory after $n$ discrete steps is

$$
\mathbf{x}_n = J^n\begin{bmatrix}0 \\ 1\end{bmatrix} = \begin{bmatrix}2n\left(\tfrac{1}{2}\right)^{n-1} \\ \left(\tfrac{1}{2}\right)^n\end{bmatrix}.
$$

The first three states are $\mathbf{x}_1 = (2, 1/2)^\top$, $\mathbf{x}_2 = (2, 1/4)^\top$, and $\mathbf{x}_3 = (3/2, 1/8)^\top$. The initial Euclidean norm is $\|\mathbf{x}_0\|_2 = 1$, yet after a single step $\|\mathbf{x}_1\|_2 = \sqrt{4 + 1/4} = \sqrt{17}/2 \approx 2.062 > 2$. Even so, both components decay to zero as $n \to \infty$ because the geometric factor $(1/2)^n$ eventually overwhelms the linear polynomial factor $n$. Thus having every eigenvalue inside the unit circle ($|\lambda_i| < 1$) guarantees asymptotic stability ($\mathbf{x}_n \to \mathbf{0}$) in finite dimensions without guaranteeing monotone norm decay.

Never replace $J^n$ by $\lambda^n I$: doing so erases the off-diagonal coupling $n\lambda^{n-1}N$ that produces the transient surge. Conversely, never infer divergence from a single amplified step. Always distinguish one-step norm growth, peak transient amplification, and long-time asymptotic convergence.

## Continuous time has a related polynomial factor

For the continuous-time generator $A = \begin{bmatrix}-1 & 4 \\ 0 & -1\end{bmatrix}$, write $A = -I + N$ with $N = \begin{bmatrix}0 & 4 \\ 0 & 0\end{bmatrix}$ and $N^2 = 0$. Since $-I$ and $N$ commute, the matrix exponential factors as $e^{At} = e^{-tI} e^{tN}$, and the series for $e^{tN} = \sum_{k=0}^\infty \frac{t^k}{k!}N^k$ terminates at $k = 1$:

$$
e^{At} = e^{-t}(I + tN) = e^{-t}\begin{bmatrix}1 & 4t \\ 0 & 1\end{bmatrix}.
$$

At $t = 0$, $e^{A\cdot 0} = I$, and direct differentiation verifies $\frac{d}{dt}e^{At} = -e^{-t}(I + tN) + e^{-t}N = (-I + N)e^{-t}(I + tN) = A e^{At}$. Starting from $\mathbf{x}(0) = (0, 1)^\top$, the exact solution is

$$
\mathbf{x}(t) = e^{At}\begin{bmatrix}0 \\ 1\end{bmatrix} = \begin{bmatrix}4t e^{-t} \\ e^{-t}\end{bmatrix},
\qquad
\|\mathbf{x}(1)\|_2 = \frac{\sqrt{17}}{e} \approx 1.516 > 1 = \|\mathbf{x}(0)\|_2.
$$

Thus the Euclidean norm rises above $1$ despite both eigenvalues being strictly negative ($\lambda = -1$). The first component $x_1(t) = 4t e^{-t}$ reaches its maximum at $t = 1$ (where $\dot{x}_1 = 4(1 - t)e^{-t} = 0$); that does not imply the full vector norm $\|\mathbf{x}(t)\|_2$ peaks at the exact same instant, since different observables can peak at different times.

Solving the coupled scalar ODEs directly gives an independent verification: $\dot{x}_2 = -x_2$ with $x_2(0) = 1$ yields $x_2(t) = e^{-t}$, and substituting into $\dot{x}_1 + x_1 = 4e^{-t}$ with integrating factor $e^t$ and $x_1(0) = 0$ gives $x_1(t) = 4t e^{-t}$. A numerical ODE solver should match both this finite-time transient and the eventual exponential decay under step-size refinement.

## Norm growth depends on the symmetric part

For any real trajectory of $\dot{\mathbf{x}} = A\mathbf{x}$, differentiate the squared Euclidean norm $\|\mathbf{x}(t)\|_2^2 = \mathbf{x}^\top\mathbf{x}$:

$$
\frac{d}{dt}\|\mathbf{x}(t)\|_2^2 = \dot{\mathbf{x}}^\top\mathbf{x} + \mathbf{x}^\top\dot{\mathbf{x}} = \mathbf{x}^\top(A^\top + A)\mathbf{x} = 2\,\mathbf{x}^\top A_{\mathrm{sym}}\mathbf{x},
\qquad
A_{\mathrm{sym}} = \frac{A + A^\top}{2}.
$$

If the symmetric part $A_{\mathrm{sym}}$ is negative definite (every eigenvalue of $A_{\mathrm{sym}}$ is strictly negative, $\mu_{\max}(A_{\mathrm{sym}}) < 0$), then $\frac{d}{dt}\|\mathbf{x}(t)\|_2^2 < 0$ for every nonzero state, guaranteeing monotone instantaneous decay in Euclidean norm and the envelope bound $\|\mathbf{x}(t)\|_2 \le e^{\mu_{\max} t}\|\mathbf{x}(0)\|_2$. That condition is strictly stronger than $\operatorname{Re}(\lambda_i(A)) < 0$: $A_{\mathrm{sym}}$ governs the instantaneous Euclidean norm rate rather than replacing the full evolution equation $\dot{\mathbf{x}} = A\mathbf{x}$.

Importantly, a matrix need not be normal ($A^\top A = AA^\top$) or diagonalizable to exhibit monotone norm decay. Consider the contrasting defective matrix

$$
A_2 = \begin{bmatrix}-2 & 3 \\ 0 & -2\end{bmatrix},
\qquad
A_{2,\mathrm{sym}} = \frac{A_2 + A_2^\top}{2} = \begin{bmatrix}-2 & 3/2 \\ 3/2 & -2\end{bmatrix},
\qquad
\lambda(A_{2,\mathrm{sym}}) = -2 \pm 1.5 = \{-0.5,\; -3.5\}.
$$

Because both eigenvalues of $A_{2,\mathrm{sym}}$ are strictly negative, every nonzero trajectory of $\dot{\mathbf{x}} = A_2\mathbf{x}$ decreases monotonically in Euclidean norm even though $\lambda = -2$ is defective with geometric multiplicity $1$. The [dynamics assignment](../assignments/coursework-03-dynamics-and-transients.md) asks you to prove that contrast explicitly rather than equating non-normality with guaranteed transient growth.

## Coordinates and interpretation

An invertible change of basis $\mathbf{x} = S\mathbf{z}$ can alter ordinary coordinate Euclidean norms $\|\mathbf{z}\|_2$. To track the same physical norm across bases, carry its metric Gram matrix $G = S^\top S$ as developed in the [coordinate reading](factorizations-maps-and-coordinates.md). Eigenvalues are similarity invariants ($\lambda(S^{-1}AS) = \lambda(A)$), whereas coordinate Euclidean norms and instantaneous norm derivatives depend on the chosen metric. Whenever state components carry distinct physical units or scales, a meaningful norm requires an explicit dimensional weighting matrix.

Use exact matrix powers or component ODE solutions as verification references, state the observable being tracked, and declare the norm and metric explicitly. Separate long-time asymptotic stability from finite-time transient amplification and from any physical admissibility bounds. This original AI-assisted instruction uses [MIT OCW 18.06 Spring 2010 syllabus](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/calendar/) as link-only scope comparators for diagonalization, linear differential equations, and change of basis. No source proof, problem, or code was imported. General Jordan canonical-form theory, complex/Fourier methods, pseudospectra, and real-model validation remain deferred. The package remains partial and unreviewed; workload and qualified proof review are open.
