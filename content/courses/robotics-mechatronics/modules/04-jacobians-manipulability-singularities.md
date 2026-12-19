# Differential Kinematics: Geometric Jacobians, Manipulability, and Singularities

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. The Manipulator Geometric Jacobian

Differential kinematics maps joint-space velocities $\dot{q} \in \mathbb{R}^n$ linearly to end-effector twists $\mathcal{V} = (v_{\text{tip}}, \omega_{\text{tip}})^T$ (or spatial/body screw twists $(\omega, v)^T$) via the configuration-dependent Jacobian matrix $J(q)$:

$$\begin{bmatrix} v_{\text{tip}} \\ \omega_{\text{tip}} \end{bmatrix} = \begin{bmatrix} J_v(q) \\ J_\omega(q) \end{bmatrix} \dot{q} = J(q)\dot{q}.$$

For a serial chain expressed in the fixed base frame, each joint $i$ contributes one column to $J(q)$:
- **Revolute joint $i$** (unit axis $\hat{\omega}_i(q)$ passing through origin $p_i(q)$, with end-effector at $p_{\text{tip}}(q)$): linear column $J_{v,i} = \hat{\omega}_i \times (p_{\text{tip}} - p_i)$ and angular column $J_{\omega,i} = \hat{\omega}_i$.
- **Prismatic joint $i$** (unit sliding axis $\hat{u}_i(q)$): linear column $J_{v,i} = \hat{u}_i$ and angular column $J_{\omega,i} = 0$.

Equivalently, in PoE coordinates, the spatial Jacobian $J_s(q)$ has $i$-th column $[\text{Ad}_{T_{0,i-1}}]\mathcal{S}_i$, and relates to the body-frame Jacobian $J_b(q)$ through the adjoint transformation $J_s(q) = [\text{Ad}_{T_{sb}(q)}] J_b(q)$.

## 2. Velocity Ellipsoids, Yoshikawa Manipulability, and Condition Number

Consider all joint velocities inside the unit Euclidean ball $\|\dot{q}\|_2 \le 1$. Mapping this sphere through $J(q)$ produces an ellipsoid in task velocity space governed by the symmetric matrix $J(q) J(q)^T$:

$$v^T \left(J J^T\right)^{-1} v \le 1.$$

Via the singular value decomposition $J = U \Sigma V^T$, the semi-axis lengths of the velocity ellipsoid equal the nonzero singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$ along the left singular vectors $u_k$. Yoshikawa's scalar manipulability index measures the product of these semi-axes (proportional to ellipsoid volume):

$$w(q) = \sqrt{\det\bigl(J(q)\,J(q)^T\bigr)} = \prod_{k=1}^m \sigma_k.$$

For square full-rank Jacobians ($m = n$), $w(q) = |\det J(q)|$. Because a moderate product $\sigma_1 \sigma_2$ can mask severe directional stretching if $\sigma_1$ is huge while $\sigma_2$ is tiny, engineers also track the Jacobian condition number $\kappa(J) = \sigma_{\max} / \sigma_{\min} \ge 1$. When $\kappa(J) = 1$, the manipulator is kinematically isotropic in that subspace; as $\kappa(J) \to \infty$, small task-space commands along $u_{\min}$ demand unbounded joint speeds.

## 3. Kinematic Singularities

A configuration $q^*$ is kinematically singular whenever $\text{rank}(J(q^*)) < \min(m, n)$, meaning at least one singular value drops to zero ($\sigma_{\min} = 0$) and $w(q^*) = 0$. Common mechanisms include:
1. **Workspace boundary singularities:** Fully extending ($q_2 = 0$) or folding ($q_2 = \pi$) a 2R elbow aligns both Jacobian columns perpendicular to the arm axis, eliminating radial tip velocity.
2. **Interior/shoulder singularities:** Placing a wrist center directly over a vertical waist axis ($z_1$) leaves lateral tangential velocity orthogonal to the plane undefined.
3. **Spherical wrist singularities:** When wrist pitch $q_5 = 0$ or $\pi$, joint axes 4 and 6 become collinear, losing one independent orientation axis.

At any singularity, infeasible velocity directions correspond to structural force-bearing directions in $\text{null}(J^T)$ where external wrenches are supported directly by mechanical links without joint torque.

## 4. Worked Example: Planar 2R Manipulability and Tip Velocity

For a planar 2R arm ($L_1 = 0.50\text{ m}$, $L_2 = 0.40\text{ m}$), differentiating forward kinematics gives the $2 \times 2$ linear Jacobian:

$$J(q) = \begin{bmatrix} -L_1\sin(q_1) - L_2\sin(q_1+q_2) & -L_2\sin(q_1+q_2) \\ L_1\cos(q_1) + L_2\cos(q_1+q_2) & L_2\cos(q_1+q_2) \end{bmatrix}, \qquad \det J(q) = L_1 L_2 \sin(q_2).$$

At $q_1 = 0\text{ rad}$ and $q_2 = \pi/3\text{ rad}$:
1. **Manipulability:** $w = |\det J| = 0.50 \times 0.40 \times |\sin(\pi/3)| = 0.1732\text{ m}^2$ (peaking at $L_1 L_2 = 0.200\text{ m}^2$ when $q_2 = \pi/2$, and vanishing at $q_2 = 0, \pi$).
2. **Tip velocity:** For $\dot{q}_1 = 1.20\text{ rad/s}$ and $\dot{q}_2 = -0.50\text{ rad/s}$ ($\dot{q}_1 + \dot{q}_2 = 0.70\text{ rad/s}$),
   $$v_x = -0.40\sin\frac{\pi}{3}\,(0.70) = -0.2425\text{ m/s}, \qquad v_y = 0.50(1.20) + 0.40\cos\frac{\pi}{3}\,(0.70) = 0.7400\text{ m/s}.$$

## 5. Model Boundaries

Translational and rotational entries of a full $6 \times n$ spatial Jacobian carry mixed units ($\text{m/rad}$ vs. dimensionless), so singular values and condition numbers depend on characteristic length normalization. Near singularities, pure linear velocity analysis ignores dynamic actuator inertia and physical joint-limit hardware stops.
