# Rigid-Body Manipulator Dynamics: Lagrangian Formulation, Coriolis/Skew-Symmetry & Operational-Space Inertia

## Learning aims

Introductory robotics modules introduce Denavit–Hartenberg forward kinematics, differential velocity Jacobians $\dot{x} = J(q)\dot{q}$, and independent per-joint PID loops that treat each link as a simple constant scalar inertia. The instant a multi-DOF manipulator moves rapidly, carries variable payloads, or presses against a physical workpiece, independent joint PID breaks down: accelerating the elbow injects violent inertial reaction torques straight into the shoulder, centrifugal and Coriolis terms couple velocities quadratically across axes, and gravity torques shift smoothly with posture $q$. Worse still, tasks live in **Cartesian operational space** (end-effector pose and contact force), whereas motors act in **joint space**!

To control physical interaction cleanly, senior roboticists formulate full multi-body **Euler–Lagrange manipulator dynamics**, exploit their fundamental geometric energy invariance—the **skew-symmetry passivity property of $\dot{M}(q) - 2 C(q, \dot{q})$**—map Cartesian contact forces cleanly to joint torques via **virtual work** $\tau = J(q)^\top F$, quantify kinematic conditioning with the **Yoshikawa manipulability index**, and project rigid-body inertia directly into task space via Khatib's **operational-space inertia matrix** $\Lambda(q) = (J M^{-1} J^\top)^{-1}$.

## Euler–Lagrange equations and structural properties

For an $n$-DOF rigid-body serial manipulator with generalized joint coordinates $q \in \mathbb{R}^n$, total kinetic energy is a strictly positive-definite quadratic form in joint velocity $\dot{q}$, while potential energy $U(q)$ captures gravitational elevation across all $n$ links:

$$
T(q, \dot{q}) = \frac{1}{2}\,\dot{q}^\top M(q)\,\dot{q}, \qquad \mathcal{L}(q, \dot{q}) = T(q, \dot{q}) - U(q).
$$

Evaluating the Euler–Lagrange equations $\frac{d}{dt}(\partial \mathcal{L} / \partial \dot{q}) - \partial \mathcal{L} / \partial q = \tau_{\mathrm{gen}}$ yields the canonical **rigid-body manipulator equation**:

$$
M(q)\,\ddot{q} + C(q, \dot{q})\,\dot{q} + g(q) = \tau + J(q)^\top F_{\mathrm{ext}},
$$

where $M(q) = M(q)^\top \succ 0$ is the configuration-dependent joint inertia matrix, $g(q) = \nabla_q U(q)$ is the static gravity torque vector, $\tau$ is motor joint torque, and $F_{\mathrm{ext}}$ is the external Cartesian wrench applied *by the environment on the end-effector* (equivalently, exerting static force $F$ *onto* a workpiece requires motor torque $\tau = J(q)^\top F + g(q)$).

## Derivation: Christoffel skew-symmetry passivity, virtual work, and operational-space inertia

### 1. Skew-symmetry of $\dot{M} - 2 C$ and mechanical passivity

Constructing the Coriolis/centrifugal matrix $C(q, \dot{q})$ via **Christoffel symbols of the first kind**:

$$
C_{ij}(q, \dot{q}) = \frac{1}{2} \sum_{k=1}^n \left(\frac{\partial M_{ij}}{\partial q_k} + \frac{\partial M_{ik}}{\partial q_j} - \frac{\partial M_{jk}}{\partial q_i}\right) \dot{q}_k,
$$

produces a remarkable exact matrix identity: the matrix $N(q, \dot{q}) \equiv \dot{M}(q) - 2 C(q, \dot{q})$ is **strictly skew-symmetric** ($N^\top = -N$), so $\dot{q}^\top (\dot{M} - 2 C) \dot{q} = 0$ identically for all $(q, \dot{q})$! Differentiating total mechanical energy $E = \frac{1}{2} \dot{q}^\top M \dot{q} + U(q)$ along any unforced motion ($F_{\mathrm{ext}} = 0$) immediately proves **open-loop passivity**:

$$
\dot{E} = \dot{q}^\top M \ddot{q} + \frac{1}{2} \dot{q}^\top \dot{M} \dot{q} + \dot{q}^\top g(q) = \dot{q}^\top (\tau - C \dot{q} - g) + \frac{1}{2} \dot{q}^\top \dot{M} \dot{q} + \dot{q}^\top g = \dot{q}^\top \tau + \frac{1}{2} \dot{q}^\top(\dot{M} - 2 C)\dot{q} = \dot{q}^\top \tau.
$$

Coriolis and centrifugal terms perform **zero net mechanical work**! That single energy identity allows simple PD + gravity-compensation controllers ($\tau = g(q) - K_p (q - q_d) - K_d \dot{q}$) to stabilize arbitrarily coupled nonlinear $n$-DOF arms globally via Lyapunov function $V = \frac{1}{2} \dot{q}^\top M \dot{q} + \frac{1}{2} \tilde{q}^\top K_p \tilde{q}$ without ever inverting $M(q)$!

### 2. Virtual-work force mapping and Yoshikawa manipulability

Equating virtual mechanical work performed in joint space ($\delta W = \tau^\top \delta q$) to Cartesian task work ($\delta W = F^\top \delta x = F^\top J(q) \delta q$) for all virtual displacements $\delta q$ yields the exact **static force–torque transpose law**:

$$
\tau = J(q)^\top F.
$$

Crucially, $\tau = J(q)^\top F$ requires **no matrix inversion** and remains completely bounded and well-defined even right on top of a kinematic singularity! To quantify how far a posture sits from singular configurations, Yoshikawa defined the **manipulability measure** proportional to the volume of the velocity ellipsoid $\{\dot{x} = J \dot{q} : \|\dot{q}\|_2 \le 1\}$:

$$
w(q) = \sqrt{\det\bigl(J(q) J(q)^\top\bigr)}.
$$

For a square 2-link planar arm with link lengths $L_1, L_2$ and elbow angle $q_2$, $w(q) = |\det(J)| = L_1 L_2 |\sin(q_2)|$, peaking cleanly at $q_2 = \pm \pi / 2$ and collapsing to zero at full extension ($q_2 = 0$) or full fold ($q_2 = \pi$).

### 3. Khatib's operational-space inertia matrix $\Lambda(q)$

To shape Cartesian acceleration $\ddot{x}$ directly during compliant interaction, differentiate $\dot{x} = J(q) \dot{q}$ once to obtain $\ddot{x} = J \ddot{q} + \dot{J} \dot{q}$, and substitute $\ddot{q} = M^{-1}(\tau - C \dot{q} - g)$:

$$
\ddot{x} = J M^{-1} \tau - J M^{-1}(C \dot{q} + g) + \dot{J} \dot{q}.
$$

Now command task-space force $F$ through $\tau = J^\top F$, obtaining $\ddot{x} = (J M^{-1} J^\top) F + \dots$. Inverting the symmetric positive-definite Cartesian mobility matrix $J M^{-1} J^\top$ (away from kinematic singularities) yields Khatib's **operational-space effective inertia** $\Lambda(q)$:

$$
\Lambda(q) = \bigl(J(q)\,M(q)^{-1}\,J(q)^\top\bigr)^{-1}, \qquad \Lambda(q)\,\ddot{x} + \mu(q, \dot{q}) + p(q) = F + F_{\mathrm{ext}}.
$$

For a redundant arm with $n > m$ joints, $\Lambda(q)$ automatically weights each joint's inertial contribution inversely with $M(q)$, projecting exact rigid-body dynamics into Cartesian space cleanly for Lesson 10's impedance control and Lesson 12's null-space QP!

## Fully worked example

Verify five rigid-body and operational-space calculations matching our Module 9 practice bank:

1. **Virtual-work elbow torque ($J = [[0.40, 0.20], [0.00, 0.30]]\ \mathrm{m}$, $F = [10.0, 20.0]^\top\ \mathrm{N}$):**
   Multiplying row 2 of $J^\top$ (column 2 of $J$) by $F$:
   $$
   \tau_2 = (0.20)(10.0) + (0.30)(20.0) = 2.00 + 6.00 = 8.00\ \mathrm{N\cdot m}.
   $$
   (For $J = [[0.50, 0.25], [0.00, 0.40]]\ \mathrm{m}$ and $F = [12.0, 15.0]^\top\ \mathrm{N}$, $\tau_2 = 3.00 + 6.00 = 9.00\ \mathrm{N\cdot m}$.)

2. **Operational-space inertia of a redundant 2-DOF arm ($J = [0.600, 0.400]\ \mathrm{m}$, $M = \mathrm{diag}(0.360, 0.160)\ \mathrm{kg\cdot m^2}$):**
   Scalar Cartesian mobility is $J M^{-1} J^\top = 0.600^2 / 0.360 + 0.400^2 / 0.160 = 1.00 + 1.00 = 2.00\ \mathrm{kg^{-1}}$, giving:
   $$
   \Lambda(q) = \frac{1}{2.00} = 0.500\ \mathrm{kg}.
   $$

3. **Coupled 2-link kinetic energy ($M = [[1.20, 0.40], [0.40, 0.50]]\ \mathrm{kg\cdot m^2}$, $\dot{q} = [2.00, 1.00]^\top\ \mathrm{rad/s}$):**
   $$
   T = \frac{1}{2}\Bigl[1.20(4.00) + 2(0.40)(2.00)(1.00) + 0.50(1.00)\Bigr] = \frac{1}{2}(6.90) = 3.45\ \mathrm{J}.
   $$

4. **Yoshikawa manipulability ($L_1 = 0.500\ \mathrm{m}$, $L_2 = 0.400\ \mathrm{m}$, $q_2 = \pi / 6\ \mathrm{rad}$):**
   $$
   w(q) = (0.500)(0.400)\sin(\pi / 6) = 0.200(0.500) = 0.100\ \mathrm{m^2}.
   $$

5. **Horizontal link static gravity compensation ($m = 2.00\ \mathrm{kg}$, $L_c = 0.250\ \mathrm{m}$, $g = 9.81\ \mathrm{m/s^2}$):**
   $$
   g(0) = m\,g\,L_c = (2.00)(9.81)(0.250) = 4.905\ \mathrm{N\cdot m}.
   $$

## Regimes and model breakdown

Four physical limits constrain rigid-body operational-space models:
- **Kinematic singularities:** As $\sigma_{\min}(J) \to 0$, mobility along the singular axis vanishes and $\Lambda(q)$ blows up toward infinity unless damped least-squares regularization $(J M^{-1} J^\top + \lambda^2 I)^{-1}$ is enforced.
- **Computed-torque parameter fragility:** Exact feedback linearization $\tau = \hat{M}(q) v + \hat{C} \dot{q} + \hat{g}$ degrades rapidly if payload mass or link inertias carry $20\text{–}50\%$ error, requiring robust outer feedback or adaptive inertia estimation.
- **Joint flexibility and gearbox friction:** Harmonic drives and long slender links introduce series elasticity ($\sim 10\text{–}30\ \mathrm{Hz}$) and nonlinear Stribeck friction absent from rigid Euler–Lagrange models.
- **Unilateral contact switching:** Rigid-body ODEs change instantaneously when an end-effector touches a stiff surface, demanding compliant impedance control (Lesson 10) and unilateral contact mechanics (Lesson 11).

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
