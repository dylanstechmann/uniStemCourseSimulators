# Euler-Lagrange Manipulator Dynamics: Inertia Matrix, Coriolis, and Gravity Terms

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Lagrangian Mechanics for Open-Chain Manipulators

While kinematics governs motion geometry, manipulator dynamics determines the joint torques $\tau \in \mathbb{R}^n$ required to track accelerations $\ddot{q}$ against inertial coupling, velocity-dependent forces, and gravity. Defining total kinetic energy $K(q, \dot{q}) = \frac{1}{2}\dot{q}^T M(q)\dot{q}$ and gravitational potential energy $P(q)$, the system Lagrangian is $\mathcal{L}(q, \dot{q}) = K(q, \dot{q}) - P(q)$. Applying the Euler-Lagrange equations $\frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{q}_i}\right) - \frac{\partial \mathcal{L}}{\partial q_i} = \tau_i$ for $i = 1, \dots, n$ yields the canonical rigid-body manipulator equation:

$$M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q) = \tau.$$

Here $M(q) \in \mathbb{R}^{n \times n}$ is the configuration-dependent mass/inertia matrix, obtained by summing translational and rotational kinetic energy across all $n$ links using link-center Jacobians $J_{v,i}$ and $J_{\omega,i}$:

$$M(q) = \sum_{i=1}^n \left( m_i J_{v,i}(q)^T J_{v,i}(q) + J_{\omega,i}(q)^T R_i(q)\,\mathcal{I}_{i}\,\mathcal{R}_i(q)^T J_{\omega,i}(q) \right),$$

where $m_i$ and $\mathcal{I}_i$ are link $i$'s mass and body-frame centroidal inertia tensor. Because kinetic energy is strictly positive for any nonzero joint velocity, $M(q)$ is symmetric and strictly positive definite ($M(q) = M(q)^T \succ 0$) everywhere.

## 2. Christoffel Symbols, Centrifugal/Coriolis Terms, and Passivity

Differentiating $M(q)\dot{q}$ introduces quadratic velocity products captured by $C(q, \dot{q})\dot{q}$. Although multiple matrix factorizations $C(q, \dot{q})$ yield the identical vector $C(q, \dot{q})\dot{q}$, defining entries via the Christoffel symbols of the first kind:

$$c_{ijk}(q) = \frac{1}{2}\left(\frac{\partial M_{ij}}{\partial q_k} + \frac{\partial M_{ik}}{\partial q_j} - \frac{\partial M_{jk}}{\partial q_i}\right), \qquad C_{ij}(q, \dot{q}) = \sum_{k=1}^n c_{ijk}(q)\,\dot{q}_k$$

ensures the fundamental passivity property: $\dot{M}(q) - 2C(q, \dot{q})$ is strictly skew-symmetric, so $x^T(\dot{M} - 2C)x = 0$ for all $x \in \mathbb{R}^n$. Physically, this states that the time-rate of total kinetic energy $\frac{d}{dt}(\frac{1}{2}\dot{q}^T M\dot{q}) = \dot{q}^T (\tau - g(q))$ equals net generalized power without artificial internal energy generation. Within $C(q, \dot{q})\dot{q}$, squared velocity terms $\dot{q}_j^2$ represent centrifugal torques (pulling outer links radially outward), whereas cross-products $\dot{q}_j \dot{q}_k$ ($j \neq k$) represent Coriolis coupling torques.

## 3. Gravitational Torque Vector $g(q)$

Potential energy $P(q) = -\sum_{i=1}^n m_i \mathbf{g}_0^T p_{c,i}(q)$ depends purely on link center-of-mass heights, giving $g_i(q) = \frac{\partial P}{\partial q_i}$. Unlike Coriolis forces, $g(q)$ persists at rest ($\dot{q} = 0$) and dominates static joint holding torques in vertical-plane manipulators.

## 4. Worked Example: Planar 2R Inertia Matrix and Coupling Torques

Consider a planar 2R manipulator with $m_1 = 2.0\text{ kg}$, $L_1 = 0.50\text{ m}$, $l_{c1} = 0.25\text{ m}$, $I_1 = 0.040\text{ kg}\cdot\text{m}^2$, and $m_2 = 1.5\text{ kg}$, $L_2 = 0.40\text{ m}$, $l_{c2} = 0.20\text{ m}$, $I_2 = 0.020\text{ kg}\cdot\text{m}^2$:

$$M_{11}(q_2) = I_1 + m_1 l_{c1}^2 + I_2 + m_2\left(L_1^2 + l_{c2}^2 + 2 L_1 l_{c2}\cos q_2\right), \qquad M_{12}(q_2) = I_2 + m_2\left(l_{c2}^2 + L_1 l_{c2}\cos q_2\right).$$

Evaluating at $q_2 = \pi/2\text{ rad}$ ($\cos q_2 = 0$, $\sin q_2 = 1$):
1. **Inertia entries:** $M_{11}(\pi/2) = 0.040 + 2.0(0.0625) + 0.020 + 1.5(0.25 + 0.04) = 0.185 + 0.435 = 0.6200\text{ kg}\cdot\text{m}^2$, and $M_{12}(\pi/2) = 0.020 + 1.5(0.040) = 0.0800\text{ kg}\cdot\text{m}^2$.
2. **Gravity at $q_1 = 0, q_2 = \pi/2$:** $g_1 = (2.0 \times 0.25 + 1.5 \times 0.50)(9.81)\cos(0) + 0 = 1.25 \times 9.81 = 12.263\text{ N}\cdot\text{m}$.
3. **Elbow centrifugal torque at $\dot{q}_1 = 2.00\text{ rad/s}$:** $C_2 = m_2 L_1 l_{c2}\sin(q_2)\dot{q}_1^2 = 1.5(0.50)(0.20)(1)(4.00) = 0.600\text{ N}\cdot\text{m}$.

## 5. Model Boundaries

Rigid-body Euler-Lagrange dynamics ignores joint flexibility, Coulomb friction, and motor rotor inertia (incorporated in Module 7). These analytical models carry no physical robot safety certification or operational qualification.
