# Coupled systems, equilibria, and stability

A coupled dynamical system tracks several interacting states simultaneously. For a state vector $\mathbf{x}(t) \in \mathbb{R}^n$, write the autonomous first-order system as

$$
\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x}).
$$

An **equilibrium** $\mathbf{x}^*$ satisfies $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$, so every component of the rate vector vanishes simultaneously there. An equilibrium is a stationary point, not necessarily the only long-term outcome. To determine whether nearby trajectories return to $\mathbf{x}^*$ or depart from it, analyze small perturbations around that equilibrium.

## Linearize near an equilibrium

Introduce the perturbation vector $\boldsymbol{\delta}(t) = \mathbf{x}(t) - \mathbf{x}^*$. For a continuously differentiable vector field $\mathbf{f}$, a multivariable **Taylor expansion** around $\mathbf{x}^*$ gives

$$
\begin{aligned}
\dot{\boldsymbol{\delta}} &= \mathbf{f}(\mathbf{x}^* + \boldsymbol{\delta})
= \underbrace{\mathbf{f}(\mathbf{x}^*)}_{\mathbf{0}} + J\boldsymbol{\delta} + O\!\left(\|\boldsymbol{\delta}\|^2\right), \\
J &= \left.\frac{\partial\mathbf{f}}{\partial\mathbf{x}}\right|_{\mathbf{x}^*}
= \begin{bmatrix}
\dfrac{\partial f_1}{\partial x_1} & \cdots & \dfrac{\partial f_1}{\partial x_n} \\[8pt]
\vdots & \ddots & \vdots \\[4pt]
\dfrac{\partial f_n}{\partial x_1} & \cdots & \dfrac{\partial f_n}{\partial x_n}
\end{bmatrix}_{\mathbf{x}^*}.
\end{aligned}
$$

The **Jacobian** matrix $J$ records the sensitivity of every component rate to perturbations in every state variable. Sufficiently close to $\mathbf{x}^*$, the linear system $\dot{\boldsymbol{\delta}} = J\boldsymbol{\delta}$ governs the leading local dynamics whenever its linear modes dominate the $O(\|\boldsymbol{\delta}\|^2)$ remainder. Substituting the modal ansatz $\boldsymbol{\delta}(t) = \mathbf{v}e^{\lambda t}$ yields the eigenvalue problem

$$
J\mathbf{v} = \lambda\mathbf{v},
\qquad
\det(J - \lambda I) = 0.
$$

For a two-dimensional system, the characteristic polynomial expands directly in terms of the trace $T = \operatorname{tr}(J)$ and determinant $D = \det(J)$:

$$
\lambda^2 - T\lambda + D = 0
\implies
\lambda_{1,2} = \frac{T \pm \sqrt{T^2 - 4D}}{2}.
$$

The real part $\operatorname{Re}(\lambda)$ sets exponential growth or decay of that mode: $\operatorname{Re}(\lambda) < 0$ produces decay, while $\operatorname{Re}(\lambda) > 0$ produces growth. A nonzero imaginary part $\operatorname{Im}(\lambda)$ adds oscillation at angular frequency $|\operatorname{Im}(\lambda)|$. Eigenvalues have units of inverse time, so their numerical values depend on the time unit chosen for the model.

## Classify the local modes

For a two-state system, four local patterns cover the generic (hyperbolic) cases:

- **Stable node ($\lambda_1, \lambda_2 \in \mathbb{R}$, both negative):** nearby perturbations decay exponentially without sustained oscillation, approaching the equilibrium along the slower eigendirection.
- **Stable spiral ($\lambda_{1,2} = \alpha \pm i\beta$ with $\alpha < 0$, $\beta \neq 0$):** trajectories spiral inward while oscillating at angular frequency $|\beta|$ inside the decaying envelope $e^{\alpha t}$.
- **Saddle ($\lambda_1 > 0 > \lambda_2$):** real eigenvalues of opposite sign produce one decaying direction and one growing direction; the equilibrium is unstable.
- **Any eigenvalue with $\operatorname{Re}(\lambda) > 0$:** an arbitrarily small perturbation with a component in the growing eigenspace departs locally. One positive mode is sufficient for instability.

An equilibrium is **hyperbolic** if no eigenvalue of $J$ has zero real part ($\operatorname{Re}(\lambda_k) \neq 0$ for every $k$). By the Hartman–Grobman linearization principle for smooth systems:

$$
\begin{cases}
\operatorname{Re}(\lambda_k) < 0 \ \text{for all } k & \implies \text{locally asymptotically stable}, \\
\operatorname{Re}(\lambda_k) > 0 \ \text{for some } k & \implies \text{unstable}, \\
\max_k \operatorname{Re}(\lambda_k) = 0 & \implies \text{nonhyperbolic (linearization inconclusive)}.
\end{cases}
$$

When an eigenvalue has zero real part—including a zero eigenvalue or a purely imaginary pair $\pm i\omega$—linearization alone cannot determine stability; higher-order nonlinear terms may cause trajectories to return, drift, or spiral outward.

**Worked examples.**

1. For $J = \begin{bmatrix}0 & 1 \\ -2 & -3\end{bmatrix}$, we have $T = -3$ and $D = 2$, so the characteristic polynomial factors as

$$
\det(J - \lambda I) = \lambda^2 + 3\lambda + 2 = (\lambda + 1)(\lambda + 2) = 0
\implies \lambda_1 = -1,\quad \lambda_2 = -2.
$$

Both modes decay with characteristic time constants $\tau_1 = \frac{1}{1} = 1$ and $\tau_2 = \frac{1}{2} = 0.5$ time units, giving a locally asymptotically stable node.

2. For $J = \begin{bmatrix}-1 & -2 \\ 2 & -1\end{bmatrix}$, we have $T = -2$ and $D = 1 + 4 = 5$, so the discriminant is $T^2 - 4D = 4 - 20 = -16 < 0$:

$$
\lambda_{1,2} = \frac{-2 \pm \sqrt{-16}}{2} = -1 \pm 2i.
$$

Perturbations oscillate at angular frequency $2$ while their amplitude decays as $e^{-t}$, so the linearized equilibrium is a stable spiral.

3. If a different system has eigenvalues $-2$ and $+0.1$, the positive mode makes the equilibrium unstable; the decaying mode cannot cancel exponential growth along the unstable eigendirection.

## Locate equilibria with nullclines

In a two-dimensional model $\dot{x} = f_1(x, y)$ and $\dot{y} = f_2(x, y)$, the **$x$-nullcline** is the locus where $f_1(x, y) = 0$ (vertical flow arrows) and the **$y$-nullcline** is the locus where $f_2(x, y) = 0$ (horizontal flow arrows):

$$
\mathcal{N}_x = \{(x, y) : f_1(x, y) = 0\},
\qquad
\mathcal{N}_y = \{(x, y) : f_2(x, y) = 0\},
\qquad
\text{equilibria} = \mathcal{N}_x \cap \mathcal{N}_y.
$$

Their intersections are precisely the equilibria because both component rates vanish there. In each region bounded by nullclines, the signs of $f_1$ and $f_2$ stay constant, indicating whether $x$ and $y$ increase or decrease and helping sketch the direction field and candidate basins of attraction.

Nullclines locate candidate equilibria but do not by themselves classify stability. Evaluate the Jacobian at each intersection and inspect its eigenvalues. A nonlinear system can possess multiple equilibria with different local stability, and trajectories far from one equilibrium can approach another equilibrium, hit a physical boundary, or enter a nonlinear limit cycle. A local eigenvalue calculation never establishes **global behavior**.

## A two-state linear example

For the linear system $\dot{\mathbf{x}} = A\mathbf{x}$, the origin $\mathbf{x}^* = \mathbf{0}$ is always an equilibrium. If $A$ has eigenvalues $\lambda_{1,2} = -1 \pm 2i\,\mathrm{s}^{-1}$, the modal perturbation rotates with period

$$
T_{\mathrm{rot}} = \frac{2\pi}{2} = \pi\,\mathrm{s}
$$

while its envelope shrinks as $e^{-t}$ with a $1\,\mathrm{s}$ time constant. If instead the eigenvalues are $-2\,\mathrm{s}^{-1}$ and $+0.1\,\mathrm{s}^{-1}$, the origin is unstable because one mode grows. The signs of the real parts determine local stability, whereas eigenvectors are needed to specify which linear combinations of the state variables align with the fast, slow, or growing modes.

## Check the assumptions

Linearization is a strictly **local** approximation around one specific equilibrium and parameter set. It requires $\mathbf{f}$ to be differentiable at $\mathbf{x}^*$ and the perturbation $\|\boldsymbol{\delta}\|$ to remain small enough that quadratic and higher-order terms are negligible. Changing parameters can shift equilibria, alter the Jacobian entries, and trigger bifurcations where local stability changes. A zero or purely imaginary eigenvalue requires nonlinear analysis such as higher-order expansions, a Lyapunov function, or direct trajectory analysis.

Keep the state definitions, equilibrium coordinates, time units, and parameter values attached to every Jacobian. For any nonlinear system, explicitly state that the conclusion is local and report whether the equilibrium is hyperbolic (no eigenvalue has zero real part). Do not extrapolate a local eigenvalue result into a claim about every initial condition.

## Common mistakes

- Calling a state an equilibrium when only one component of its rate is zero.
- Evaluating the Jacobian at the wrong point or forgetting that its entries depend on the equilibrium and parameters.
- Calling a mixed-sign pair stable because one eigenvalue is negative.
- Reading an imaginary component as growth instead of oscillation frequency.
- Treating zero-real-part modes as stable or unstable from linearization alone.
- Inferring global behavior from a local eigenvalue calculation.
