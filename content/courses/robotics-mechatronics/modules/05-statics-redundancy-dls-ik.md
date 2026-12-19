# Static Force-Torque Duality, Null-Space Redundancy, and Damped Least-Squares IK

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Inverse Kinematics and Static Equilibrium Context

Whereas forward kinematics evaluates a unique end-effector pose $T_{sb}(q)$ from joint angles $q$, practical manipulation requires solving two inverse problems: computing joint actuator torques $\tau \in \mathbb{R}^n$ that sustain an external end-effector wrench $\mathcal{F} \in \mathbb{R}^m$ in static equilibrium, and inverting $T_{sb}(q) = T_{\text{des}}$ (inverse kinematics, IK) when solutions admit multiple branches, kinematic redundancies ($n > m$), or proximity to singularities.

For a planar 2R arm reaching $(x, y)$ inside $|L_1 - L_2| \le r \le L_1 + L_2$ ($r^2 = x^2 + y^2$), the law of cosines yields two isolated branches:

$$\cos(q_2) = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2 L_1 L_2}, \qquad q_2 = \pm \arccos\bigl(\cos(q_2)\bigr),$$

corresponding to elbow-down ($q_2 > 0$, $\det J > 0$) and elbow-up ($q_2 < 0$, $\det J < 0$). Because $\det J = L_1 L_2 \sin q_2$ reverses sign between branches, a continuous path cannot switch branches without crossing a boundary singularity ($q_2 = 0$ or $\pi$).

## 2. First-Principles Derivation

### 2.1 Virtual-Work Proof of Static Force-Torque Duality

Consider a frictionless rigid manipulator in static equilibrium ($\dot{q} = \ddot{q} = 0$, neglecting gravity or absorbing it into a feedforward term) whose actuators apply joint torque vector $\tau \in \mathbb{R}^n$ while the end-effector applies static wrench $\mathcal{F} \in \mathbb{R}^m$ onto the environment (equivalently resisting reaction wrench $-\mathcal{F}$). By the **principle of virtual work**, for every kinematically admissible infinitesimal virtual displacement $\delta q \in \mathbb{R}^n$, the net virtual work done by actuators minus the virtual work delivered to the environment must vanish:

$$\delta W = \tau^T \delta q - \mathcal{F}^T \delta x = 0.$$

Differentiating forward kinematics relates virtual displacements linearly through the geometric or body/space Jacobian: $\delta x = J(q)\,\delta q$. Substituting into the virtual work balance gives:

$$\tau^T \delta q = \mathcal{F}^T J(q)\,\delta q = \left(J(q)^T \mathcal{F}\right)^T \delta q \quad \forall\,\delta q \in \mathbb{R}^n \quad \Longrightarrow \quad \tau = J(q)^T \mathcal{F}.$$

This transpose duality induces an exact reciprocal geometry between velocity and force ellipsoids: unit joint torques $\|\tau\|_2 \le 1$ map to wrenches satisfying $\mathcal{F}^T (J J^T) \mathcal{F} \le 1$, whose semi-axes equal $1/\sigma_k$ along $u_k$. Directions of weak velocity ($\sigma_k \to 0$, near singularity) are simultaneously directions of huge mechanical advantage where rigid links absorb reaction forces directly in $\text{null}(J^T)$.

### 2.2 Moore–Penrose Pseudoinverse and Null-Space Projection

When a manipulator is kinematically redundant ($n > m$) with full row rank ($\text{rank}(J) = m$), the velocity equation $J\dot{\theta} = v$ admits infinitely many solutions. To find the unique minimum-norm joint velocity, minimize $\mathcal{J}(\dot{\theta}) = \frac{1}{2}\dot{\theta}^T \dot{\theta}$ subject to $J\dot{\theta} - v = 0$ using Lagrange multiplier $\mu \in \mathbb{R}^m$:

$$\mathcal{L}(\dot{\theta}, \mu) = \frac{1}{2}\dot{\theta}^T \dot{\theta} + \mu^T(v - J\dot{\theta}).$$

Setting stationarity $\nabla_{\dot{\theta}} \mathcal{L} = \dot{\theta} - J^T \mu = 0$ yields $\dot{\theta} = J^T \mu$. Substituting into the constraint gives $J J^T \mu = v \implies \mu = (J J^T)^{-1} v$, recovering the right **Moore–Penrose pseudoinverse**:

$$J^+ = J^T \left(J J^T\right)^{-1}, \qquad \dot{\theta}_{\min} = J^+ v.$$

To exploit the remaining $n - m$ internal degrees of freedom for a secondary objective (such as joint-limit avoidance or manipulability gradient ascent $\dot{\theta}_0 = k_0 \nabla_\theta w(\theta)$), project $\dot{\theta}_0$ orthogonally onto $\text{null}(J)$ using $P_N = I_n - J^+ J$:

$$\dot{\theta} = J^+ v + \left(I_n - J^+ J\right)\dot{\theta}_0.$$

Direct matrix algebra verifies the three exact projector properties:
1. **Task invariance:** $J P_N = J - (J J^T)(J J^T)^{-1} J = J - J = 0$, so $J\dot{\theta} = J J^+ v + 0 = v$ identically.
2. **Idempotency:** $P_N^2 = I_n - 2 J^+ J + J^+ (J J^+) J = I_n - J^+ J = P_N$.
3. **Orthogonality and symmetry:** $P_N^T = P_N$ and $(J^+ v)^T (P_N \dot{\theta}_0) = v^T (J^+)^T P_N \dot{\theta}_0 = 0$, confirming Pythagorean norm decomposition $\|\dot{\theta}\|_2^2 = \|J^+ v\|_2^2 + \|P_N \dot{\theta}_0\|_2^2$.

### 2.3 Levenberg–Marquardt Damped Least-Squares (DLS) Singular-Value Proof

Near a kinematic singularity ($\sigma_{\min} \to 0$), Newton–Raphson IK updates $\Delta\theta = J^+ \Delta x$ blow up as $1/\sigma_{\min}$. **Damped least-squares (DLS)** IK minimizes a regularized trade-off between task residual and joint step norm with damping factor $\lambda > 0$:

$$\mathcal{J}_{\text{DLS}}(\Delta\theta) = \|J\Delta\theta - \Delta x\|_2^2 + \lambda^2 \|\Delta\theta\|_2^2.$$

Setting the gradient $\nabla_{\Delta\theta}\mathcal{J}_{\text{DLS}} = 2 J^T(J\Delta\theta - \Delta x) + 2\lambda^2 \Delta\theta = 0$ yields the normal equations:

$$\left(J^T J + \lambda^2 I_n\right)\Delta\theta = J^T \Delta x \quad \Longrightarrow \quad \Delta\theta_{\text{DLS}} = \left(J^T J + \lambda^2 I_n\right)^{-1} J^T \Delta x.$$

Applying the push-through matrix identity $J^T(J J^T + \lambda^2 I_m) = (J^T J + \lambda^2 I_n) J^T$ (valid because both matrices are strictly positive definite for $\lambda > 0$) transforms this into the lower-dimensional task-space inverse:

$$\Delta\theta_{\text{DLS}} = J^T \left(J J^T + \lambda^2 I_m\right)^{-1} \Delta x.$$

Substituting the SVD $J = U\Sigma V^T$ ($J J^T = U\Sigma\Sigma^T U^T$) diagonalizes the inverse mode by mode:

$$\Delta\theta_{\text{DLS}} = \sum_{k=1}^r \frac{\sigma_k}{\sigma_k^2 + \lambda^2}\left(u_k^T \Delta x\right) v_k.$$

Inspect the modal gain function $g(\sigma) = \sigma / (\sigma^2 + \lambda^2)$:
- Far from singularities ($\sigma \gg \lambda$), $g(\sigma) \approx 1/\sigma$ reproduces exact pseudoinverse convergence.
- Differentiating $g'(\sigma) = (\lambda^2 - \sigma^2)/(\sigma^2 + \lambda^2)^2 = 0$ proves that $g(\sigma)$ achieves a strict global maximum at $\sigma = \lambda$ with bounded peak gain $g_{\max} = \frac{1}{2\lambda}$.
- As $\sigma \to 0$ at an exact singularity, $g(\sigma) \approx \sigma/\lambda^2 \to 0$ smoothly, eliminating joint-velocity explosion at the cost of a small bounded steady tracking error along the singular direction.

## 3. Quantitative Scaling & Regime Comparison

| Inverse-Kinematics / Force Method | Governing Matrix Operator | Singularity Behavior ($\sigma_{\min} \to 0$) | Tracking Error vs. Joint-Rate Bound | Typical Application |
| --- | --- | --- | --- | --- |
| Undamped pseudoinverse | $J^+ = J^T(J J^T)^{-1}$ | Diverges as $1/\sigma_{\min}$ | Exact task velocity; unbounded $\dot{\theta}$ | Well-conditioned workspace ($\kappa(J) < 10$) |
| Damped least-squares (DLS) | $J^T(J J^T + \lambda^2 I)^{-1}$ | Smoothly vanishes as $\sigma_{\min}/\lambda^2$ | Peak gain capped at $1/(2\lambda)$ | Singular boundary & wrist traversal |
| Jacobian transpose IK | $\alpha J^T \Delta x$ | Globally smooth; no inversion | Slow convergence when $\kappa(J) \gg 1$ | Computationally cheap passive compliance |
| Null-space redundancy | $J^+ v + (I - J^+ J)\dot{\theta}_0$ | Requires DLS inside $J^+$ near rank drop | Zero first-order task disturbance ($J P_N = 0$) | 7-DOF obstacle & joint-limit avoidance |
| Static force duality | $\tau = J^T \mathcal{F}$ | Always bounded; zero torque in $\text{null}(J^T)$ | Exact static mapping without friction | Holding torque & gravity-load sizing |

## 4. Worked Example: DLS Regularization, Static Torque, and Null-Space Projection

1. **DLS singular mode:** For $\sigma = 0.050\text{ m/rad}$, $u^T \Delta x = 0.025\text{ m}$, and $\lambda = 0.100\text{ m/rad}$, an undamped pseudoinverse demands $\Delta q = 0.025 / 0.050 = 0.500\text{ rad}$, whereas DLS caps peak gain at $1/(2\lambda) = 5.00\text{ rad/m}$ and produces:
   $$\Delta q_{\text{DLS}} = \frac{0.050}{0.050^2 + 0.100^2}\,(0.025) = 4.00 \times 0.025 = 0.100\text{ rad}.$$
2. **2R static torque:** For $L_1 = 0.50\text{ m}$, $L_2 = 0.40\text{ m}$ at $q_1 = 0$, $q_2 = \pi/2$, $J = \begin{bmatrix} -0.40 & -0.40 \\ 0.50 & 0 \end{bmatrix}$. Exerting $F = (20.0, -30.0)^T\text{ N}$ requires $\tau_1 = -0.40(20.0) + 0.50(-30.0) = -23.0\text{ N}\cdot\text{m}$ and $\tau_2 = -0.40(20.0) = -8.0\text{ N}\cdot\text{m}$.
3. **Redundant 3R null-space velocity:** Suppose a 3R arm has $2 \times 3$ Jacobian $J = \begin{bmatrix} 0.60 & 0.80 & 0 \\ 0 & 0 & 0.50 \end{bmatrix}\text{ m/rad}$. Then $J J^T = \text{diag}(1.00, 0.25)$, so $J^+ = \begin{bmatrix} 0.60 & 0 \\ 0.80 & 0 \\ 0 & 2.00 \end{bmatrix}$ and $P_N = I_3 - J^+ J = \begin{bmatrix} 0.64 & -0.48 & 0 \\ -0.48 & 0.36 & 0 \\ 0 & 0 & 0 \end{bmatrix}$. For $v_{\text{des}} = (0.50, 0.20)^T\text{ m/s}$ and posture-centering rate $\dot{q}_0 = (1.00, -0.50, 0.40)^T\text{ rad/s}$:
   $$\dot{q} = \begin{bmatrix} 0.300 \\ 0.400 \\ 0.400 \end{bmatrix} + \begin{bmatrix} 0.880 \\ -0.660 \\ 0 \end{bmatrix} = \begin{bmatrix} 1.180 \\ -0.260 \\ 0.400 \end{bmatrix}\text{ rad/s},$$
   verifying $J\dot{q} = \bigl(0.60(1.180) + 0.80(-0.260),\; 0.50(0.400)\bigr)^T = (0.500, 0.200)^T = v_{\text{des}}$ exactly.

## 5. Model Breakdown & Hardware Confounders

- **Dynamic torque demand of kinematic null-space motion:** Although $J\dot{q}_{\text{null}} = 0$ produces zero end-effector velocity, accelerating heavy proximal links in $\text{null}(J)$ induces inertial and Coriolis reaction torques that disturb end-effector force unless dynamically consistent null-space projectors ($J^{\#} = M^{-1} J^T (J M^{-1} J^T)^{-1}$) are used.
- **Non-integrability (cyclic drift) of pseudoinverse control:** Integrating $\dot{q} = J^+(q)\,\dot{x}$ around a closed end-effector loop does not generally return $q$ to its starting posture because the pseudoinverse distribution is non-holonomic; posture drift requires a null-space restoring potential.
- **Joint-friction hysteresis and local IK minima:** Static duality omits gearbox stiction and harmonic-drive hysteresis, while iterative DLS IK can stall in local minima against hard joint limits without global seed restarts. No physical robot safety certification is implied.
