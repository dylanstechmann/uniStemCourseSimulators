# State-Space Realizations, Matrix Exponential, Controllability, and Observability

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. State-Space Realizations, Canonical Forms, and Similarity Invariance

Modern control represents an $n$-th order LTI plant with internal state $x(t) \in \mathbb{R}^n$, input $u(t) \in \mathbb{R}^m$, and measured output $y(t) \in \mathbb{R}^p$ as a coupled first-order matrix differential system:

$$\dot{x}(t) = A x(t) + B u(t), \qquad y(t) = C x(t) + D u(t).$$

Taking the Laplace transform yields $X(s) = (sI - A)^{-1}x(0) + (sI - A)^{-1}B U(s)$, giving the zero-state transfer matrix $G(s) = C(sI - A)^{-1}B + D$. Any invertible coordinate change $z = T x$ maps $(A, B, C, D) \mapsto (TAT^{-1},\; TB,\; CT^{-1},\; D)$, leaving the eigenvalues of $A$, characteristic polynomial $\det(sI - A)$, and input-output transfer function $G(s)$ strictly invariant. For a strictly proper scalar plant $G(s) = \frac{b_{n-1}s^{n-1} + \cdots + b_0}{s^n + a_{n-1}s^{n-1} + \cdots + a_0}$, the **controllable canonical form** places $[0, \dots, 0, 1]^T$ in $B$, $[-a_0, \dots, -a_{n-1}]$ in the bottom row of companion matrix $A$, and $C = [b_0, \dots, b_{n-1}]$.

## 2. First-Principles Derivation: Matrix Exponential, Kalman Rank Criteria, and PBH Modal Tests

### 2.1 Matrix Exponential $e^{At}$ and Variation-of-Constants Solution

Define the **matrix exponential** (state transition matrix) by the globally convergent power series:

$$\Phi(t) = e^{At} = \sum_{k=0}^\infty \frac{A^k t^k}{k!} = I + At + \frac{A^2 t^2}{2!} + \cdots.$$

Differentiating term-by-term yields $\frac{d}{dt} e^{At} = A e^{At} = e^{At} A$ with $e^{A\cdot 0} = I$, and $e^{At} e^{-At} = e^{(A - A)t} = I$ because $A$ and $-A$ commute. To solve the forced state equation $\dot{x} - Ax = Bu$, left-multiply by the matrix integrating factor $e^{-At}$:

$$\frac{d}{dt}\!\left(e^{-At} x(t)\right) = e^{-At}\dot{x}(t) - e^{-At}A x(t) = e^{-At} B u(t).$$

Integrating from $0$ to $t$ and left-multiplying by $e^{At}$ proves the exact **variation-of-constants solution**:

$$x(t) = e^{At} x(0) + \int_0^t e^{A(t - \tau)} B u(\tau)\,d\tau.$$

Equivalently, $\Phi(t) = \mathcal{L}^{-1}\!\left\{(sI - A)^{-1}\right\}$. When $A$ is diagonalizable ($A = V\Lambda V^{-1}$), $e^{At} = V e^{\Lambda t} V^{-1}$. When $A$ is **defective** (non-diagonalizable), decomposing a Jordan block as $J = \lambda I + N$ (where $N$ is nilpotent, $N^k = 0$, and commutes with $\lambda I$) gives $e^{Jt} = e^{\lambda t} e^{Nt} = e^{\lambda t}\!\left(I + tN + \frac{t^2}{2!}N^2 + \cdots\right)$—producing polynomial-exponential modes $t^j e^{\lambda t}$! For a $2 \times 2$ Jordan block $A = \begin{bmatrix} \lambda & 1 \\ 0 & \lambda \end{bmatrix}$ ($N^2 = 0$), this yields the exact closed form $e^{At} = e^{\lambda t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$.

### 2.2 Cayley–Hamilton Proof of the Kalman Controllability and Observability Matrices

A pair $(A, B)$ is **completely controllable** if any initial state $x(0)$ can be steered to any target $x_f$ in finite time $t_1 > 0$. Setting $x(0) = 0$, the reachable state is $x(t_1) = \int_0^{t_1} e^{A(t_1 - \tau)} B u(\tau)\,d\tau$. By the **Cayley–Hamilton theorem**, $A$ satisfies its own degree-$n$ characteristic polynomial $A^n + a_{n-1}A^{n-1} + \cdots + a_0 I = 0$, so every power $A^k$ for $k \ge n$ is an exact linear combination of $\{I, A, A^2, \dots, A^{n-1}\}$. Substituting into the infinite series for $e^{A(t_1 - \tau)}$ proves that there exist scalar functions $\alpha_0, \dots, \alpha_{n-1}$ such that:

$$e^{A(t_1 - \tau)} = \sum_{k=0}^{n-1} \alpha_k(t_1 - \tau)\,A^k \implies x(t_1) = \sum_{k=0}^{n-1} A^k B \int_0^{t_1} \alpha_k(t_1 - \tau)\,u(\tau)\,d\tau.$$

Every reachable state therefore lies inside the column space of the **Kalman controllability matrix**:

$$\mathcal{C} = \begin{bmatrix} B & AB & A^2 B & \cdots & A^{n-1} B \end{bmatrix} \in \mathbb{R}^{n \times nm}.$$

If $\operatorname{rank}(\mathcal{C}) < n$, reachable states are confined to a strict subspace of $\mathbb{R}^n$, so $(A, B)$ is uncontrollable. Conversely, if $\operatorname{rank}(\mathcal{C}) = n$, the symmetric **controllability Gramian** $W_c(t_1) = \int_0^{t_1} e^{A\tau} B B^T e^{A^T\tau}\,d\tau$ is strictly positive definite (for if $w^T W_c(t_1) w = 0$, then $w^T e^{A\tau} B \equiv 0$ on $[0, t_1]$; differentiating $0, 1, \dots, n-1$ times at $\tau = 0$ yields $w^T \mathcal{C} = 0 \implies w = 0$), and the minimum-energy control $u(\tau) = B^T e^{A^T(t_1 - \tau)} W_c(t_1)^{-1}\bigl(x_f - e^{At_1}x(0)\bigr)$ drives the state exactly to $x_f$!

Dually, reconstructing $x(0)$ uniquely from zero-input output $y(t) = C e^{At} x(0)$ and its derivatives $y^{(k)}(0) = C A^k x(0)$ ($k = 0, \dots, n-1$) yields $\begin{bmatrix} y(0) & \dot{y}(0) & \cdots & y^{(n-1)}(0) \end{bmatrix}^T = \mathcal{O}\,x(0)$, proving $(A, C)$ is **completely observable** if and only if the **Kalman observability matrix** has full column rank $n$:

$$\mathcal{O} = \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{n-1} \end{bmatrix}, \qquad \operatorname{rank}(\mathcal{O}) = n.$$

### 2.3 Proof of the Popov–Belevitch–Hautus (PBH) Eigenvector Test

While Kalman rank tests determine *whether* a system is controllable or observable, they do not directly reveal *which* eigenvalue is hidden. The **PBH test** resolves every mode $\lambda \in \operatorname{eig}(A)$ individually:
- **PBH Controllability:** Mode $\lambda$ is controllable iff $\operatorname{rank}\begin{bmatrix} \lambda I - A & B \end{bmatrix} = n$ (equivalently, no nonzero left eigenvector $w^T A = \lambda w^T$ satisfies $w^T B = 0$). **Proof of necessity:** Suppose $w^T \neq 0$ satisfies $w^T A = \lambda w^T$ and $w^T B = 0$. By induction, $w^T A^k B = \lambda^k w^T B = 0$ for all $k \ge 0$, so $w^T \mathcal{C} = 0$, immediately dropping $\operatorname{rank}(\mathcal{C}) < n$ and hiding mode $\lambda$ from $u(t)$.
- **PBH Observability:** Mode $\lambda$ is observable iff $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = n$ (equivalently, no nonzero right eigenvector $Av = \lambda v$ satisfies $Cv = 0$). **Proof:** If $Av = \lambda v$ and $Cv = 0$, then $x(0) = v$ produces $y(t) = C e^{At} v = e^{\lambda t} C v \equiv 0$ for all $t \ge 0$ (and $\mathcal{O}v = 0$), rendering mode $\lambda$ completely invisible at the sensor.

A realization $(A, B, C, D)$ is **minimal** (dimension equals McMillan degree of $G(s)$ with zero pole-zero cancellations) iff it is both completely controllable and completely observable. Even when non-minimal, closed-loop stabilization remains possible iff the system is **stabilizable** (every unstable mode $\mathrm{Re}(\lambda) \ge 0$ is controllable) and **detectable** (every unstable mode is observable).

## 3. Quantitative Scaling & Regime Comparison Table

| Structural Property | Algebraic / Modal Criterion | Transfer-Function Implication | Closed-Loop Stabilizability / Reconstruction | Practical Numerical Measure |
| --- | --- | --- | --- | --- |
| Minimal realization | $\operatorname{rank}(\mathcal{C}) = n$ and $\operatorname{rank}(\mathcal{O}) = n$ | Zero pole-zero cancellations in $C(sI - A)^{-1}B$ | Arbitrary controller and observer poles assignable | Condition numbers $\kappa(\mathcal{C}), \kappa(\mathcal{O})$ |
| Stabilizable (not controllable) | Uncontrollable modes all have $\mathrm{Re}(\lambda) < 0$ | Stable hidden pole canceled from $G(s)$ | Unstable modes still movable by $u = -Kx$ | Smallest $\sigma_{\min}\bigl([\lambda I - A,\; B]\bigr)$ for $\mathrm{Re}(\lambda) \ge 0$ |
| Detectable (not observable) | Unobservable modes all have $\mathrm{Re}(\lambda) < 0$ | Stable hidden mode invisible in $y(t)$ | Observer error still decays exponentially | Smallest $\sigma_{\min}\bigl([\lambda I - A;\; C]\bigr)$ for $\mathrm{Re}(\lambda) \ge 0$ |
| Uncontrollable unstable mode | $\exists\,w^T A = \lambda w^T$ with $w^T B = 0$, $\mathrm{Re}(\lambda) \ge 0$ | Unstable pole canceled in $G(s)$ (BIBO mirage) | **Cannot** be stabilized by any feedback $u$ | Must redesign actuator placement ($B$) |
| Unobservable unstable mode | $\exists\,Av = \lambda v$ with $Cv = 0$, $\mathrm{Re}(\lambda) \ge 0$ | Unstable pole invisible at $y(t)$ | **Cannot** be estimated by any observer | Must add/relocate sensors ($C$) |

## 4. Worked Example: Synthetic Two-State Modal Rank Audit

Consider the synthetic second-order plant:

$$A = \begin{bmatrix} -2 & 0 \\ 1 & 1 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} 0 & 1 \end{bmatrix}, \qquad D = 0.$$

Because $A$ is lower-triangular, its eigenvalues are $\lambda_1 = -2$ (stable) and $\lambda_2 = +1$ (unstable).
- **Kalman controllability:** $AB = \begin{bmatrix} -2 \\ 1 \end{bmatrix}$, so $\mathcal{C} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}$ has $\det(\mathcal{C}) = +1 \neq 0$ ($\operatorname{rank} = 2$, completely controllable).
- **Kalman observability:** $CA = \begin{bmatrix} 1 & 1 \end{bmatrix}$, so $\mathcal{O} = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ has $\det(\mathcal{O}) = -1 \neq 0$ ($\operatorname{rank} = 2$, completely observable). Thus the realization is minimal with $G(s) = \frac{1}{(s+2)(s-1)}$.
- **Hidden-mode contrast:** Replacing $B$ with $B' = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ gives $AB' = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, making $\det(\mathcal{C}') = 0$ ($\operatorname{rank} = 1$). Applying the PBH test: at $\lambda_1 = -2$, $\begin{bmatrix} \lambda_1 I - A & B' \end{bmatrix} = \begin{bmatrix} 0 & 0 & 0 \\ -1 & -3 & 1 \end{bmatrix}$ has rank $1 < 2$ (**fails**), whereas at $\lambda_2 = +1$, $\begin{bmatrix} 3 & 0 & 0 \\ -1 & 0 & 1 \end{bmatrix}$ has rank $2$ (**passes**). Thus only the *stable* mode $\lambda_1 = -2$ is uncontrollable ($G'(s) = \frac{1}{s-1}$), meaning $(A, B')$ remains stabilizable.

## 5. Model Breakdown & Physical Confounders

1. **Binary rank tests hide extreme ill-conditioning:** A system with $\det(\mathcal{C}) = 10^{-8}$ is algebraically full-rank yet **practically uncontrollable**: the minimum-energy Gramian inverse $W_c^{-1}$ demands astronomical actuator authority ($\|u\| \propto 1/\sigma_{\min}(W_c)$) that immediately saturates real hardware.
2. **Loss of controllability under digital sampling:** Sampling a continuous controllable oscillatory plant at a pathological period $T_s = k\pi/\omega_d$ collapses the discrete pair $(e^{AT_s}, \int_0^{T_s} e^{A\tau}B\,d\tau)$ into an uncontrollable mode (Kalman–Ho–Narendra sampling pathology).
3. **Model truncation and spillover:** Dropping high-frequency flexible modes to construct a low-order $(A, B, C)$ model can cause unmodeled modes to be excited by $u(t)$ (control spillover) and aliased into $y(t)$ (observation spillover).
4. **Nonlinear equilibrium dependence:** Controllability and observability of a linearized Jacobian $(A(x_0), B(x_0), C(x_0))$ are purely local; rank can collapse along singular operating manifolds (such as kinematic singularities in robotic links).

All matrices and modal tests here are original synthetic educational exercises carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
