# Static Force-Torque Duality, Null-Space Redundancy, and Damped Least-Squares IK

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Static Force-Torque Virtual Work Duality

When a manipulator holds static equilibrium while its end-effector exerts a 6D wrench $\mathcal{F} \in \mathbb{R}^m$ onto the environment, virtual displacements $\delta x = J(q)\,\delta q$ must satisfy the principle of virtual work: the virtual work done by joint actuator torques $\tau \in \mathbb{R}^n$ equals the virtual work delivered by the end-effector wrench, $\tau^T \delta q = \mathcal{F}^T \delta x = \mathcal{F}^T J(q)\,\delta q$. Because this holds for every kinematically admissible $\delta q$, static equilibrium requires:

$$\tau = J(q)^T \mathcal{F}.$$

Static duality mirrors velocity kinematics with an inverse geometry: near a singularity where $J$ loses column rank, small joint torques can generate arbitrarily large wrenches along singular directions in $\text{null}(J^T)$, because the rigid link structure absorbs the reaction force directly.

## 2. Analytical Inverse Kinematics and Branch Topology

Unlike forward kinematics, inverse kinematics (IK) seeks joint vectors $q$ achieving a target pose $T_{\text{des}} \in SE(3)$ and generally admits multiple isolated solutions or continuous solution manifolds. For a planar 2R arm reaching target $(x, y)$ within the annulus $|L_1 - L_2| \le r \le L_1 + L_2$ ($r^2 = x^2 + y^2$), the law of cosines yields two elbow angles:

$$\cos(q_2) = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2 L_1 L_2}, \qquad q_2 = \pm \arccos\bigl(\cos(q_2)\bigr),$$

corresponding to elbow-down ($q_2 > 0$, $\det J > 0$) and elbow-up ($q_2 < 0$, $\det J < 0$) branches. Because $\det J = L_1 L_2 \sin(q_2)$ changes sign between the two branches, a continuous joint trajectory cannot transition from elbow-down to elbow-up without passing directly through the singular boundary $q_2 = 0$ or $q_2 = \pi$.

## 3. Damped Least-Squares (DLS) Numerical Inverse Kinematics

When closed-form IK is unavailable or paths approach singularities, iterative Newton-Raphson updates $\Delta q = J(q)^\dagger \Delta x$ diverge as $\sigma_{\min} \to 0$ because the pseudoinverse amplifies errors by $1/\sigma_{\min}$. Damped least-squares (Levenberg-Marquardt) IK stabilizes the step by minimizing the regularized cost $\|\Delta x - J\Delta q\|_2^2 + \lambda^2 \|\Delta q\|_2^2$:

$$\Delta q_{\text{DLS}} = J^T \left(J J^T + \lambda^2 I_m\right)^{-1} \Delta x = \sum_{k=1}^r \frac{\sigma_k}{\sigma_k^2 + \lambda^2} (u_k^T \Delta x)\, v_k,$$

where $\lambda > 0$ is the damping constant. Far from singularities ($\sigma_k \gg \lambda$), $\sigma_k/(\sigma_k^2 + \lambda^2) \approx 1/\sigma_k$ recovers exact Newton convergence; as $\sigma_k \to 0$, the gain smoothly vanishes instead of exploding.

## 4. Redundant Manipulators and Null-Space Projection

When $n > m$ (more joints than task coordinates) and $J$ has full row rank, the right Moore-Penrose pseudoinverse $J^\dagger = J^T (J J^T)^{-1}$ solves $J\dot{q} = v_{\text{des}}$ with minimum Euclidean joint-velocity norm $\|\dot{q}\|_2^2$. Adding any vector from the null space of $J$ via the orthogonal projector $(I_n - J^\dagger J)$ enables simultaneous secondary objectives—such as avoiding joint limits or maximizing manipulability—via gradient $z \in \mathbb{R}^n$:

$$\dot{q} = J^\dagger v_{\text{des}} + \left(I_n - J^\dagger J\right) z.$$

Since $J(I_n - J^\dagger J) = 0$, the second term produces zero instantaneous end-effector twist while reconfiguring internal posture.

## 5. Worked Example: DLS Regularization and Static Torque Duality

Consider two coupled calculations:
1. **DLS step near singularity:** Suppose a Jacobian singular mode has $\sigma = 0.050\text{ m/rad}$, projected error $u^T \Delta x = 0.025\text{ m}$, and damping $\lambda = 0.100\text{ m/rad}$. An undamped pseudoinverse commands $\Delta q = 0.025 / 0.050 = 0.500\text{ rad}$, whereas DLS yields:
   $$\Delta q_{\text{DLS}} = \frac{0.050}{0.050^2 + 0.100^2}\,(0.025) = \frac{0.050}{0.0125}\,(0.025) = 4.00 \times 0.025 = 0.100\text{ rad}.$$
2. **2R static torque:** For $L_1 = 0.50\text{ m}$, $L_2 = 0.40\text{ m}$ at $q_1 = 0$, $q_2 = \pi/2$ with $J = \begin{bmatrix} -0.40 & -0.40 \\ 0.50 & 0 \end{bmatrix}$ resisting/applying $F = (20.0, -30.0)^T\text{ N}$:
   $$\tau_1 = -0.40(20.0) + 0.50(-30.0) = -23.0\text{ N}\cdot\text{m}, \qquad \tau_2 = -0.40(20.0) + 0(-30.0) = -8.0\text{ N}\cdot\text{m}.$$

## 6. Model Boundaries

Null-space internal motion satisfies $J\dot{q}_{\text{null}} = 0$ purely kinematically; accelerating links in the null space still demands nonzero dynamic inertial and gravitational actuator torques. Static duality omits friction, and DLS convergence guarantees remain local.
