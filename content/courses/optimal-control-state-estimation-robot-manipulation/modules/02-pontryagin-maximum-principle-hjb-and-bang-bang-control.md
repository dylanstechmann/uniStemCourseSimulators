# Calculus of Variations, Pontryagin's Maximum Principle, Hamilton-Jacobi-Bellman (HJB) & Bang-Bang Control

## Learning aims

Minimum-energy LTI steering in Lesson 1 solved an unconstrained quadratic problem where actuator torque could spike arbitrarily high if a horizon shrank. Real robotic manipulators, gantry stages, and spacecraft reaction wheels never enjoy infinite actuator authority: every brushless motor drive hits a hard current/torque ceiling $|u(t)| \le u_{\max}$ and every nonlinear mechanism obeys coupled state equations $\dot{x} = f(x, u)$ far outside any single LTI linearization. How do we derive optimal trajectories when dynamics are nonlinear, running costs are non-quadratic (such as minimum time or minimum fuel), and controls must stay strictly inside a closed bounded set $\mathcal{U}$?

Two monumental frameworks of continuous-time optimal control answer that question from complementary perspectives. **Pontryagin's Maximum Principle (PMP)** generalizes the classical Euler–Lagrange calculus of variations to bounded, non-smooth control sets $\mathcal{U}$, introducing an adjoint **costate** vector $\lambda(t)$ and a control **Hamiltonian** $H(x, u, \lambda)$ that yields sharp open-loop necessary conditions—including the classic **bang-bang** switching law for minimum-time slews and the subtle phenomenon of **singular arcs**. Conversely, Bellman's **Hamilton–Jacobi–Bellman (HJB)** partial differential equation embeds the trajectory inside the entire state space via an optimal **value function** $V(x, t)$, yielding globally sufficient closed-loop feedback at the steep price of the curse of dimensionality.

## The Bolza optimal-control problem and control Hamiltonian

Consider steering nonlinear dynamics $\dot{x}(t) = f(x(t), u(t))$ from $x(0) = x_0$ over horizon $[0, T]$ (with $T$ either fixed or free) to minimize a Bolza performance index combining terminal cost $\Phi(x(T), T)$ and running cost $L(x(t), u(t))$ subject to admissible controls $u(t) \in \mathcal{U}$:

$$
J(u) = \Phi\bigl(x(T), T\bigr) + \int_0^T L\bigl(x(t), u(t)\bigr)\,dt.
$$

Adjoining the differential constraint $\dot{x} - f(x, u) = 0$ with a time-varying Lagrange multiplier (costate) trajectory $\lambda(t) \in \mathbb{R}^n$ motivates the **control Hamiltonian**:

$$
H(x, u, \lambda) \equiv L(x, u) + \lambda^\top f(x, u).
$$

Integrating the adjoined cost functional by parts transforms $\int_0^T \lambda^\top \dot{x}\,dt$ into boundary terms plus $-\int_0^T \dot{\lambda}^\top x\,dt$, directly exposing how infinitesimal perturbations in state $x(t)$, control $u(t)$, and terminal time $T$ alter $J$.

## Derivation: Pontryagin's Principle, minimum-time bang-bang switching, and the HJB PDE

### 1. First-order necessary conditions (Pontryagin's Minimum/Maximum Principle)

For any optimal trajectory $(x^*(t), u^*(t))$ over $[0, T^*]$, there exists a continuous nonzero costate trajectory $\lambda^*(t)$ satisfying the coupled canonical Hamiltonian ODEs and pointwise minimization condition (in control-engineering convention minimizing $H$; Pontryagin's original sign convention maximizes $-H$):

$$
\dot{x}^* = \frac{\partial H}{\partial \lambda} = f(x^*, u^*), \qquad \dot{\lambda}^* = -\frac{\partial H}{\partial x} = -\nabla_x L(x^*, u^*) - \left(\frac{\partial f}{\partial x}\right)^\top \lambda^*,
$$

$$
u^*(t) = \arg\min_{u \in \mathcal{U}} H\bigl(x^*(t), u, \lambda^*(t)\bigr), \qquad \lambda^*(T^*) = \nabla_x \Phi\bigl(x^*(T^*), T^*\bigr).
$$

When $\mathcal{U} = \mathbb{R}^m$ is unconstrained and $H$ is smooth and convex in $u$, pointwise minimization reduces to the classical calculus-of-variations stationarity equation $\partial H / \partial u = 0$. For instance, with scalar quadratic running cost $L = \frac{1}{2}(q x^2 + r u^2)$ and linear dynamics $\dot{x} = a x + b u$:

$$
\frac{\partial H}{\partial u} = r u^* + b \lambda = 0 \implies u^*(t) = -\frac{b}{r}\,\lambda(t).
$$

Moreover, whenever $f$ and $L$ do not depend explicitly on time $t$ (autonomous problem), the optimal Hamiltonian $H^*(t) \equiv H(x^*(t), u^*(t), \lambda^*(t))$ stays **strictly constant** along the optimal trajectory, and if terminal time $T$ is free with zero explicit time cost $\partial \Phi / \partial T = 0$, the transversality condition forces $H^*(t) \equiv 0$ everywhere!

### 2. Minimum-time bang-bang control and singular arcs

Now set $L(x, u) \equiv 1$ (minimizing total time $J = \int_0^T 1\,dt = T$) on a frictionless double-integrator robot axis $\dot{p} = v$, $\dot{v} = u$ subject to hard acceleration limits $|u(t)| \le u_{\max}$. The Hamiltonian is linear (affine) in $u$:

$$
H(p, v, u, \lambda_1, \lambda_2) = 1 + \lambda_1 v + \lambda_2 u.
$$

The costate equations give $\dot{\lambda}_1 = -\partial H / \partial p = 0$ (so $\lambda_1(t) = c_1$ is constant) and $\dot{\lambda}_2 = -\partial H / \partial v = -\lambda_1$ (so $\lambda_2(t) = c_2 - c_1 t$ is affine in time and can cross zero at most **once**!). Minimizing $H$ over $[-u_{\max}, +u_{\max}]$ drives the actuator strictly to its saturation bounds (**bang-bang control**):

$$
u^*(t) = -u_{\max}\,\mathrm{sgn}\!\bigl(\lambda_2(t)\bigr).
$$

Starting from rest at positive displacement $(p_0, 0)$ ($p_0 > 0$) and steering to the origin $(0, 0)$, the axis accelerates at full reverse $-u_{\max}$ for half the distance until hitting the parabolic **switching curve**, then brakes at full positive $+u_{\max}$ to arrive at rest at $(0, 0)$. Integrating $\dot{v} = \pm u_{\max}$ across the two symmetric halves of duration $t_s = T^* / 2$ gives:

$$
\frac{p_0}{2} = \frac{1}{2} u_{\max} t_s^2 \implies t_s = \sqrt{\frac{p_0}{u_{\max}}}, \qquad T^* = 2\sqrt{\frac{p_0}{u_{\max}}}, \qquad |v_{\mathrm{peak}}| = u_{\max} t_s = \sqrt{p_0\,u_{\max}}.
$$

Along the braking branch approaching the origin with velocity $v < 0$ under $+u_{\max}$, stopping distance defines the exact parabolic phase-plane **switching curve**:

$$
p_{\mathrm{sw}}(v) = -\frac{v\,|v|}{2\,u_{\max}}, \qquad |p_{\mathrm{sw}}| = \frac{v^2}{2\,u_{\max}}.
$$

In more general control-affine systems $H = L_0(x) + \lambda^\top f(x) + \sigma(t) u$, what happens if the switching function $\sigma(t) \equiv \lambda^\top(t) g(x(t))$ vanishes identically over a nonzero interval? Pointwise minimization fails to pin down $u^*(t)$ directly—a **singular arc**! One must differentiate $\sigma(t) = 0$ repeatedly with respect to time ($\dot{\sigma} = 0$, $\ddot{\sigma} = 0$, ...) using the state and costate equations until $u$ appears explicitly (always at an even derivative order $2 q$), then check the generalized Legendre–Clebsch condition for optimality.

### 3. Hamilton–Jacobi–Bellman (HJB) PDE and global sufficiency

Instead of solving an open-loop two-point boundary-value problem (TPBVP) from a single initial state $x_0$, define the optimal **cost-to-go (value function)** from every state $x$ at time $t$:

$$
V(x, t) \equiv \min_{u(\cdot) \in \mathcal{U}} \left[ \Phi\bigl(x(T), T\bigr) + \int_t^T L\bigl(x(\tau), u(\tau)\bigr)\,d\tau \right].
$$

Applying Bellman's Principle of Optimality over an infinitesimal step $[t, t + dt]$ and expanding $V(x + f\,dt, t + dt)$ to first order produces the nonlinear **Hamilton–Jacobi–Bellman PDE**:

$$
-\frac{\partial V}{\partial t} = \min_{u \in \mathcal{U}} \left[ L(x, u) + \bigl(\nabla_x V(x, t)\bigr)^\top f(x, u) \right], \qquad V(x, T) = \Phi(x, T).
$$

Whenever a continuously differentiable $V(x, t)$ solves the HJB PDE, the minimizing control $u^*(x, t)$ is **globally sufficient** and yields a closed-loop feedback law everywhere—and along any optimal path, $\lambda^*(t) = \nabla_x V(x^*(t), t)$, unifying Pontryagin's costates with dynamic programming! For an infinite-horizon quadratic problem where $V(x) = \frac{1}{2} x^\top P x$, substituting $\nabla_x V = P x$ collapses the HJB PDE cleanly into the algebraic Riccati equation of Lesson 3!

## Fully worked example

Verify five concrete optimal-control calculations matching our Module 2 practice bank:

1. **Minimum-time bang-bang gantry slew ($p_0 = 2.00\ \mathrm{m}$, $u_{\max} = 2.00\ \mathrm{m/s^2}$):**
   Switching occurs at $t_s = \sqrt{2.00 / 2.00} = 1.00\ \mathrm{s}$, giving total maneuver time:
   $$
   T^* = 2\sqrt{\frac{2.00}{2.00}} = 2.00\ \mathrm{s}.
   $$
   (Stretching the slew distance to $p_0 = 4.50\ \mathrm{m}$ at the same $u_{\max} = 2.00\ \mathrm{m/s^2}$ yields $t_s = \sqrt{2.25} = 1.50\ \mathrm{s}$ and $T^* = 3.00\ \mathrm{s}$.)

2. **Peak velocity at the switching instant ($p_0 = 3.20\ \mathrm{m}$, $u_{\max} = 5.00\ \mathrm{m/s^2}$):**
   $$
   |v_{\mathrm{peak}}| = \sqrt{(3.20)(5.00)} = \sqrt{16.0} = 4.00\ \mathrm{m/s}.
   $$

3. **Unconstrained Pontryagin stationarity ($r = 0.500$, $b = 3.00$, $\lambda(t) = -2.00$):**
   Setting $\partial H / \partial u = r u^* + b \lambda = 0$ gives:
   $$
   u^*(t) = -\frac{3.00}{0.500}(-2.00) = +12.0.
   $$

4. **Steady-state HJB quadratic value function ($P = 4.00\ \mathrm{J/m^2}$, $x_0 = 1.50\ \mathrm{m}$):**
   $$
   V(x_0) = \frac{1}{2}(4.00)(1.50)^2 = 4.50\ \mathrm{J}.
   $$

5. **Braking switching position ($v = -3.00\ \mathrm{m/s}$, $u_{\max} = 2.50\ \mathrm{m/s^2}$):**
   $$
   p_{\mathrm{sw}} = \frac{(-3.00)^2}{2(2.50)} = \frac{9.00}{5.00} = 1.80\ \mathrm{m}.
   $$
   Engaging full $+2.50\ \mathrm{m/s^2}$ braking at $p = 1.80\ \mathrm{m}$ brings the gantry to zero speed right at $p = 0$.

## Regimes and model breakdown

Four practical limitations govern Pontryagin and HJB deployment on robotic hardware:
- **Bang-bang chattering and actuator wear:** Discontinuous torque flips excite unmodeled link/gearbox structural vibrations and wear mechanical transmissions; practical manipulators smooth switching curves with linear boundary layers or explicit jerk/slew-rate constraints (Lesson 8).
- **TPBVP local-minima sensitivity:** Pontryagin's principle is only *necessary*, and shooting backward/forward on nonlinear TPBVPs can diverge exponentially or settle into suboptimal local extrema.
- **Curse of dimensionality in HJB:** Discretizing $V(x)$ on even $20$ grid nodes per axis across a 6-DOF arm ($n = 12$ states) requires $20^{12} = 4.096 \times 10^{15}$ grid points—completely intractable without LQR linearization (Lesson 3), local trajectory optimization (Lesson 7), or value-function approximation.
- **Model-mismatch sensitivity:** Open-loop bang-bang switching times miss the origin whenever friction or payload mass shifts even $5\%$, motivating closed-loop feedback laws (Lessons 3 and 8).

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
