# State-Space Controllability, Observability Gramians, PBH Tests & Minimum-Energy Control

## Learning aims

Introductory feedback-control courses teach engineers to stack matrices into the Kalman controllability test matrix $\mathcal{C} = [B,\, AB,\, \dots,\, A^{n-1}B]$ and declare a robotic manipulator "controllable" the instant $\mathrm{rank}(\mathcal{C}) = n$. In real high-dimensional multi-joint robotics and underactuated aerospace mechanisms, that binary yes-or-no verdict is dangerously incomplete. A serial manipulator approaching a workspace boundary or an underactuated cart-pole with weak coupling can easily possess exact full algebraic rank while demanding ten million newton-meters of actuator torque to shift a state coordinate by one millimeter. Binary rank tells you whether an idealized infinite-power mathematical trajectory exists; it says nothing about **how much energy** that trajectory costs, which state directions are nearly unreachable, or which sensor combinations hide fast internal modes beneath tiny signal-to-noise ratios.

Moving to senior-level optimal control requires upgrading from binary algebraic rank tests to **quantitative geometric energy operators**: the finite- and infinite-horizon **controllability Gramian** $W_c(T)$ and **observability Gramian** $W_o(T)$, algebraic Lyapunov equations, the **Popov–Belevitch–Hautus (PBH)** modal rank test separating full controllability/observability from the weaker structural conditions of **stabilizability** and **detectability**, minimum-energy open-loop input synthesis $u^*(t)$, and singular-value conditioning diagnostics via the Gramian condition number $\kappa(W_c)$. Together these tools explain why certain robotic joints starve downstream LQR, Kalman filter, and MPC algorithms regardless of how aggressively a designer tunes weighting matrices.

## Quantitative state-space geometry and Lyapunov operators

Consider a continuous-time linear time-invariant (LTI) dynamic system with state $x(t) \in \mathbb{R}^n$, actuator input $u(t) \in \mathbb{R}^m$, and sensor output $y(t) \in \mathbb{R}^p$:

$$
\dot{x}(t) = A x(t) + B u(t), \qquad y(t) = C x(t).
$$

Starting from $x(0) = x_0$, the variation-of-constants solution maps any square-integrable input history $u(\cdot) \in L_2([0, T])$ to the terminal state $x(T)$:

$$
x(T) = e^{A T} x_0 + \int_0^T e^{A (T - \tau)} B u(\tau)\,d\tau.
$$

Define the linear reachability map $\mathcal{L}_T(u) \equiv \int_0^T e^{A(T - \tau)} B u(\tau)\,d\tau$. Its adjoint operator $\mathcal{L}_T^* : \mathbb{R}^n \to L_2([0, T])$ maps a vector $\eta \in \mathbb{R}^n$ to the time signal $(\mathcal{L}_T^* \eta)(\tau) = B^\top e^{A^\top(T - \tau)} \eta$. Composing $\mathcal{L}_T \mathcal{L}_T^*$ produces the symmetric positive-semidefinite **finite-horizon controllability Gramian**:

$$
W_c(T) = \int_0^T e^{A t} B B^\top e^{A^\top t}\,dt.
$$

Dually, setting $u(t) \equiv 0$ and integrating the squared output energy $\int_0^T \|y(t)\|_2^2\,dt = x_0^\top W_o(T) x_0$ defines the **finite-horizon observability Gramian**:

$$
W_o(T) = \int_0^T e^{A^\top t} C^\top C e^{A t}\,dt.
$$

The geometry of both Gramians is immediately physical. For unit control energy $\int_0^T \|u(t)\|_2^2\,dt \le 1$ starting from the origin, the set of reachable terminal states at time $T$ is the ellipsoid $\mathcal{E}_c(T) = \{x \in \mathbb{R}^n : x^\top W_c(T)^{-1} x \le 1\}$. Its semi-axes point along the unit eigenvectors $v_i$ of $W_c(T)$ with lengths $\sqrt{\lambda_i(W_c(T))}$. A tiny eigenvalue $\lambda_{\min}(W_c)$ means the ellipsoid is flattened nearly to a pancake along $v_{\min}$, so moving even a small distance along that direction requires prohibitive control energy scaling as $1 / \lambda_{\min}$. Dually, a tiny eigenvalue $\lambda_{\min}(W_o)$ means initial states aligned with that eigenvector generate almost zero output energy at the sensors, drowning the mode beneath measurement noise.

## Derivation: minimum-energy steering, Lyapunov equations, and PBH modal tests

### 1. Minimum-energy open-loop control law

Suppose we wish to steer the LTI plant from $x(0) = x_0$ to a desired target state $x(T) = x_f$ while minimizing total squared control energy $J_u = \int_0^T \|u(t)\|_2^2\,dt$. Let $\Delta x \equiv x_f - e^{A T} x_0$ denote the required forced displacement beyond the natural drift $e^{A T} x_0$. Whenever $W_c(T) \succ 0$ is strictly positive definite, define the candidate input:

$$
u^*(t) = B^\top e^{A^\top (T - t)} W_c(T)^{-1} \bigl(x_f - e^{A T} x_0\bigr), \qquad t \in [0, T].
$$

Substituting $u^*(t)$ into the variation-of-constants integral verifies immediately that $\mathcal{L}_T(u^*) = W_c(T) W_c(T)^{-1} \Delta x = \Delta x$, so $x(T) = x_f$ exactly. To prove global optimality, let $u(t) = u^*(t) + \delta u(t)$ be any other input reaching $x_f$. Then $\mathcal{L}_T(\delta u) = 0$, so the cross-term vanishes identically:

$$
\int_0^T \bigl(u^*(t)\bigr)^\top \delta u(t)\,dt = \Delta x^\top W_c(T)^{-1} \int_0^T e^{A(T - t)} B\,\delta u(t)\,dt = \Delta x^\top W_c(T)^{-1} \mathcal{L}_T(\delta u) = 0.
$$

Hence $\int_0^T \|u\|^2\,dt = \int_0^T \|u^*\|^2\,dt + \int_0^T \|\delta u\|^2\,dt \ge \int_0^T \|u^*\|^2\,dt$, proving $u^*(t)$ is the unique minimum-energy steering control with exact minimum energy cost:

$$
E_{\min} = \int_0^T \|u^*(t)\|_2^2\,dt = \bigl(x_f - e^{A T} x_0\bigr)^\top W_c(T)^{-1} \bigl(x_f - e^{A T} x_0\bigr).
$$

Comparing worst-case versus best-case unit-displacement steering energy yields the **Gramian condition number**:

$$
\kappa(W_c) = \frac{\lambda_{\max}(W_c)}{\lambda_{\min}(W_c)}.
$$

In practical robotic hardware with finite torque and battery-power ceilings, $\kappa(W_c)$ quantifies directional anisotropy far more faithfully than binary Kalman rank.

### 2. Algebraic Lyapunov equations for Hurwitz systems

When all eigenvalues of $A$ lie strictly in the open left half-plane (Hurwitz stability), both Gramians converge as $T \to \infty$. Integrating the exact matrix derivative $\frac{d}{dt}(e^{A t} B B^\top e^{A^\top t}) = A e^{A t} B B^\top e^{A^\top t} + e^{A t} B B^\top e^{A^\top t} A^\top$ from $t = 0$ to $\infty$ yields the **algebraic Lyapunov equations**:

$$
A W_c + W_c A^\top + B B^\top = 0, \qquad A^\top W_o + W_o A + C^\top C = 0.
$$

For a stable scalar mode $\dot{x} = -a x + b u$ ($a > 0$) with output $y = c x$, these integral and Lyapunov equations reduce cleanly to closed form:

$$
W_c(T) = \int_0^T b^2 e^{-2 a t}\,dt = \frac{b^2}{2 a}\bigl(1 - e^{-2 a T}\bigr), \qquad W_o(\infty) = \frac{c^2}{2 a}.
$$

For an undamped double-integrator joint $\ddot{p} = u$ with $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, the matrix exponential is $e^{A t} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$, yielding the closed-form finite-horizon controllability Gramian and determinant:

$$
W_c(T) = \int_0^T \begin{bmatrix} t^2 & t \\ t & 1 \end{bmatrix} dt = \begin{bmatrix} T^3 / 3 & T^2 / 2 \\ T^2 / 2 & T \end{bmatrix}, \qquad \det\bigl(W_c(T)\bigr) = \frac{T^4}{12}.
$$

Notice how rapidly $\det(W_c(T))$ collapses as horizon $T$ shrinks ($T^4$ scaling!): cutting a slewing time budget in half amplifies position-correction control energy by a factor of eight!

### 3. Popov–Belevitch–Hautus (PBH) modal rank criteria

While the Kalman controllability matrix hides *which* physical mode is uncontrollable or unobservable, the **PBH eigenvector test** diagnoses controllability and observability mode by mode:
- **Controllability:** $(A, B)$ is controllable if and only if $\mathrm{rank}([\lambda I - A,\; B]) = n$ for every eigenvalue $\lambda \in \sigma(A)$ (equivalently, no left eigenvector $w^\top A = \lambda w^\top$ satisfies $w^\top B = 0$).
- **Stabilizability:** $(A, B)$ is stabilizable if and only if $\mathrm{rank}([\lambda I - A,\; B]) = n$ for every unstable or marginally stable eigenvalue with $\mathrm{Re}(\lambda) \ge 0$. Any uncontrollable mode already decays exponentially on its own!
- **Observability & Detectability:** Dually, $(A, C)$ is observable iff $\mathrm{rank}([\lambda I - A^\top,\; C^\top]) = n$ for all $\lambda \in \sigma(A)$, and detectable iff full rank holds for all $\mathrm{Re}(\lambda) \ge 0$.

Stabilizability and detectability—not full controllability and observability—are the exact minimal structural hypotheses guaranteeing unique stabilizing solutions to both the LQR and Kalman Riccati equations in Lessons 3 and 4.

## Fully worked example

Evaluate five benchmark Gramian and PBH calculations directly matching our Module 1 practice bank:

1. **Finite-horizon scalar controllability Gramian ($a = 2.00\ \mathrm{s^{-1}}$, $b = 4.00$, $T = 0.500\ \mathrm{s}$):**
   $$
   W_c(0.500) = \frac{4.00^2}{2(2.00)}\bigl(1 - e^{-2(2.00)(0.500)}\bigr) = 4.00\bigl(1 - e^{-2.00}\bigr) = 4.00(0.86466) = 3.459.
   $$
   (For a slower axis with $a = 1.50\ \mathrm{s^{-1}}$, $b = 3.00$, and $T = 1.00\ \mathrm{s}$, $W_c(1.00) = (9.00 / 3.00)(1 - e^{-3.00}) = 2.851$.)

2. **Infinite-horizon observability Gramian via Lyapunov equation ($a = 3.00\ \mathrm{s^{-1}}$, $c = 6.00$):**
   Solving $-2 a W_o + c^2 = 0$ yields:
   $$
   W_o = \frac{6.00^2}{2(3.00)} = \frac{36.0}{6.00} = 6.00\ \mathrm{s}.
   $$

3. **Minimum-energy kinematic joint slew ($\dot{q} = b u$, $b = 2.00$, $q_0 = 0$, $q_f = 1.20\ \mathrm{rad}$, $T = 0.600\ \mathrm{s}$):**
   Because $a = 0$, the controllability Gramian is $W_c(T) = b^2 T = 4.00(0.600) = 2.40$, giving minimum control energy:
   $$
   E_{\min} = \frac{(1.20 - 0)^2}{2.40} = \frac{1.44}{2.40} = 0.600.
   $$

4. **Gramian conditioning anisotropy ($\lambda_{\max} = 12.0$, $\lambda_{\min} = 0.150$):**
   $$
   \kappa(W_c) = \frac{12.0}{0.150} = 80.0.
   $$
   Driving a unit step along the worst eigenvector requires $80\times$ more input energy than along the best eigenvector!

5. **Double-integrator Gramian determinant ($T = 2.00\ \mathrm{s}$) and PBH modal diagnosis:**
   $$
   \det\bigl(W_c(2.00)\bigr) = \frac{2.00^4}{12} = \frac{16.0}{12} = 1.333.
   $$
   On the decoupled diagonal system $A = \mathrm{diag}(-2, -5)$ with $B = [1,\, 0]^\top$, forming $[-5 I - A,\, B] = \begin{bmatrix} -3 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ reveals rank $1 < 2$: the fast mode at $\lambda = -5$ is uncontrollable, yet because $-5 < 0$ it decays naturally, so $(A, B)$ remains **stabilizable**.

## Regimes and model breakdown

Four boundaries limit pure LTI Gramian analysis on real robotic arms:
- **Linearization locality:** Nonlinear manipulator dynamics $M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q) = \tau$ change their local $(A, B)$ matrices continuously with posture $q$; Gramians computed around a stretched elbow fail near singularities.
- **Unconstrained L2 energy vs. hard torque ceilings:** Minimum-energy steering $u^*(t)$ minimizes integral squared torque without enforcing instantaneous box bounds $|u(t)| \le u_{\max}$; peak-limited trajectories require Pontryagin bang-bang or MPC formulations (Lessons 2 and 8).
- **Non-Hurwitz infinite horizons:** Unstable modes ($\mathrm{Re}(\lambda) \ge 0$) make $W_c(\infty)$ diverge, requiring finite-horizon Gramians or Riccati-stabilized balanced truncation.
- **Unmodeled friction and contact discontinuities:** Static Coulomb friction and intermittent contact make controllability non-smooth and direction-dependent (Lesson 11).

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
