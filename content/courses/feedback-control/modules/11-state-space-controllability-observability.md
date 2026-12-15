# State-Space Realizations, Matrix Exponential, Controllability, and Observability

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. State-Space Representation, Canonical Forms, and Transfer Matrix

In modern control, an $n$-th order LTI system with state vector $x(t) \in \mathbb{R}^n$, input $u(t) \in \mathbb{R}^m$, and output $y(t) \in \mathbb{R}^p$ is modeled by coupled first-order differential equations:

$$\dot{x}(t) = A x(t) + B u(t), \qquad y(t) = C x(t) + D u(t).$$

Taking Laplace transforms gives $X(s) = (sI - A)^{-1}x(0) + (sI - A)^{-1}B U(s)$, so the zero-state transfer function is $G(s) = C(sI - A)^{-1}B + D$, and the system poles are a subset of the eigenvalues of $A$, $\det(sI - A) = 0$. In the time domain, the **state transition matrix** $\Phi(t) = e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$ solves $x(t) = e^{At}x(0) + \int_0^t e^{A(t-\tau)}B u(\tau)\,d\tau$.

Given a strictly proper scalar transfer function $G(s) = \frac{b_{n-1}s^{n-1} + \cdots + b_1 s + b_0}{s^n + a_{n-1}s^{n-1} + \cdots + a_1 s + a_0}$, the **controllable canonical form** places $[0,\dots,0,1]^T$ in $B$ and $[-a_0, -a_1, \dots, -a_{n-1}]$ in the bottom row of companion matrix $A$, with $C = [b_0, b_1, \dots, b_{n-1}]$.

## 2. Kalman Controllability and Observability Rank Conditions

Two structural properties govern whether all internal modes can be steered by $u(t)$ and reconstructed from $y(t)$:
- **Controllability:** $(A, B)$ is completely controllable iff any initial state $x(0)$ can be driven to any target state in finite time, which holds iff the **controllability matrix** has full row rank $n$:
  $$\mathcal{C} = \begin{bmatrix} B & AB & A^2B & \cdots & A^{n-1}B \end{bmatrix}, \qquad \text{rank}(\mathcal{C}) = n.$$
- **Observability:** $(A, C)$ is completely observable iff $x(0)$ can be uniquely inferred from $y(t)$ and $u(t)$ over $[0, t_1]$, which holds iff the **observability matrix** has full column rank $n$:
  $$\mathcal{O} = \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{n-1} \end{bmatrix}, \qquad \text{rank}(\mathcal{O}) = n.$$

Equivalently, the **Popov-Belevitch-Hautus (PBH)** modal test states that an eigenvalue $\lambda$ of $A$ is controllable iff $\text{rank}[\lambda I - A \;\; B] = n$, and observable iff $\text{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = n$.

## 3. Minimal Realizations and Hidden Modes

A state-space realization $(A, B, C, D)$ is **minimal** if and only if it is both completely controllable and completely observable, in which case its state dimension $n$ equals the McMillan degree (denominator degree) of $G(s)$ after canceling common factors. Conversely, whenever a state-space model loses controllability or observability at eigenvalue $\lambda_0$, that mode cancels out of $C(sI - A)^{-1}B$ and becomes a **hidden mode**: invisible in input-output transfer data yet still evolving as $e^{\lambda_0 t}$ inside $x(t)$! If $\text{Re}(\lambda_0) \ge 0$, the system can appear BIBO stable in $G(s)$ while remaining internally unstable (**stabilizability** requires every unstable mode to be controllable; **detectability** requires every unstable mode to be observable).

## 4. Worked Example: Synthetic Two-State Structural Modal Rank Audit

Consider the synthetic second-order plant:

$$A = \begin{bmatrix} -2 & 0 \\ 1 & 1 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} 0 & 1 \end{bmatrix}, \qquad D = 0.$$

The eigenvalues of lower-triangular $A$ are $\lambda_1 = -2$ and $\lambda_2 = +1$ (one unstable mode!).
- **Controllability:** $AB = \begin{bmatrix} -2 \\ 1 \end{bmatrix}$, so $\mathcal{C} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}$ has $\det(\mathcal{C}) = 1 \neq 0 \implies \text{rank}(\mathcal{C}) = 2$ (fully controllable).
- **Observability:** $CA = \begin{bmatrix} 1 & 1 \end{bmatrix}$, so $\mathcal{O} = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ has $\det(\mathcal{O}) = -1 \neq 0 \implies \text{rank}(\mathcal{O}) = 2$ (fully observable).
- **Hidden-mode contrast:** If $B$ changed to $B' = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, then $AB' = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ makes $\det(\mathcal{C}') = 0$ ($\text{rank}=1$). The PBH test at $\lambda_1 = -2$ still passes, meaning only the stable mode $\lambda_1=-2$ is uncontrollable (system is stabilizable), whereas changing $A_{21}$ to $0$ with $B' = [0, 1]^T$ would hide $\lambda_1$ completely from $u$ while keeping $G(s) = \frac{1}{s-1}$.

## 5. Model Assumptions and Scope Boundaries

Linear state-space rank tests are binary algebraic properties that ignore numerical ill-conditioning near singularity (singular values of $\mathcal{C}$ and $\mathcal{O}$ matter practically) and neglect nonlinear saturation. All matrices here are synthetic exercises.
