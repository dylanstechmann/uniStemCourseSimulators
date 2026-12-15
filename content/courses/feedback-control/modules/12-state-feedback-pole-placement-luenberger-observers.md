# Full-State Feedback Pole Placement and Luenberger Observers

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Full-State Feedback and Pole Placement (Ackermann's Formula)

Given a completely controllable system $\dot{x} = Ax + Bu$, $y = Cx$, applying linear state feedback $u = -Kx + N_r r$ produces the closed-loop state equation:

$$\dot{x} = (A - BK)x + B N_r r.$$

If $(A, B)$ is controllable, the eigenvalues of $A - BK$ can be assigned arbitrarily (in conjugate pairs for real $K$) to match any desired monic characteristic polynomial $\alpha_c(s) = s^n + \alpha_{n-1}s^{n-1} + \cdots + \alpha_0$. For single-input systems, **Ackermann's formula** computes $K \in \mathbb{R}^{1 \times n}$ directly via the Cayley-Hamilton polynomial $\alpha_c(A)$:

$$K = \begin{bmatrix} 0 & \cdots & 0 & 1 \end{bmatrix} \mathcal{C}^{-1}\,\alpha_c(A),$$

or equivalently by matching coefficients of $\det(sI - A + BK) \equiv \alpha_c(s)$.

Notice that state feedback moves poles without moving open-loop zeros, and does not automatically yield unity DC gain for step commands $r$. Setting the feedforward reference precompensator $N_r$ cancels steady-state step offset when $A - BK$ is invertible and $C(A-BK)^{-1}B \neq 0$:

$$N_r = \frac{-1}{C(A - BK)^{-1}B},$$

though note that $N_r$ relies on exact plant knowledge and does not reject constant disturbances (which requires augmenting the state with an integral-of-error state $\dot{x}_I = r - y$).

## 2. Luenberger Observers and the Separation Principle

When only $y = Cx$ is measured rather than the full state vector $x$, a **full-order Luenberger observer** reconstructs state estimate $\hat{x}(t)$ by fusing a plant model copy with an output-error correction gain $L \in \mathbb{R}^{n \times 1}$:

$$\dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x}) = (A - LC)\hat{x} + Bu + Ly.$$

Defining the estimation error $e = x - \hat{x}$ yields homogeneous error dynamics:

$$\dot{e} = (A - LC)e.$$

By duality with $(A^T, C^T)$, if $(A, C)$ is observable, $L$ can place the eigenvalues of $A - LC$ anywhere in the LHP—typically $3\times$ to $5\times$ faster than the controller poles so $\hat{x}$ converges rapidly without overly amplifying sensor noise.

Combining the observer and controller via $u = -K\hat{x} + N_r r$ yields the $2n \times 2n$ block-triangular closed-loop state matrix in coordinates $(x, e)$:

$$\begin{bmatrix} \dot{x} \\ \dot{e} \end{bmatrix} = \begin{bmatrix} A - BK & BK \\ 0 & A - LC \end{bmatrix} \begin{bmatrix} x \\ e \end{bmatrix} + \begin{bmatrix} B N_r \\ 0 \end{bmatrix} r.$$

Because the matrix is block upper-triangular, the **Separation Principle** holds: the $2n$ closed-loop eigenvalues are the exact union of the controller eigenvalues $\text{eig}(A - BK)$ and observer eigenvalues $\text{eig}(A - LC)$, allowing independent design of $K$ and $L$!

## 3. Worked Example: Synthetic Double-Integrator Pole Placement and Observer

Consider a synthetic double-integrator actuator $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$.
- **Controller gain $K = [k_1, k_2]$:** Target poles at $s = -3 \pm j4$ ($\omega_n = 5.0$, $\zeta = 0.60$) require $\alpha_c(s) = s^2 + 6s + 25$. Computing $A - BK = \begin{bmatrix} 0 & 1 \\ -k_1 & -k_2 \end{bmatrix}$ gives $\det(sI - A + BK) = s^2 + k_2 s + k_1$, so $k_1 = 25.0$ and $k_2 = 6.0$.
- **Reference precompensator $N_r$:** Since $C(A-BK)^{-1}B = -1/25$, $N_r = 25.0$ ensures $y(\infty) = 1.00$ for a unit step.
- **Observer gain $L = [l_1, l_2]^T$:** Placing observer poles roughly $4\times$ faster at $s = -12, -12$ gives $\alpha_o(s) = s^2 + 24s + 144$. Since $A - LC = \begin{bmatrix} -l_1 & 1 \\ -l_2 & 0 \end{bmatrix}$ has characteristic polynomial $s^2 + l_1 s + l_2$, matching yields $l_1 = 24.0$ and $l_2 = 144.0$.

## 4. Model Assumptions and Scope Boundaries

Although the Separation Principle guarantees nominal eigenvalue decoupling, observer-based state feedback can exhibit narrower phase margins than full-state feedback under plant uncertainty (motivated by Loop Transfer Recovery). All matrices are synthetic educational exercises.
