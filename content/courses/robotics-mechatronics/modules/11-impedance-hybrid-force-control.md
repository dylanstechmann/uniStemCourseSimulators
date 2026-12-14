# Physical Interaction Control: Impedance, Admittance, and Hybrid Force-Position Regulation

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Limitations of Pure Motion Control in Contact

Position-controlled manipulators act as stiff velocity sources; upon encountering a rigid wall or misaligned fixture, tiny positional uncertainties $\Delta x$ generate massive impact forces $F = K_e \Delta x$ that trigger limit-cycle bouncing when combined with discrete sampling lag and non-collocated structural compliance. Safe, predictable mechanical interaction therefore requires regulating dynamic force-motion relationships rather than enforcing stiff trajectories blindly.

## 2. Cartesian Impedance Control and Joint Stiffness Mapping

**Impedance control** senses joint/end-effector motion $(x, \dot{x})$ and commands actuator torques so the end-effector behaves dynamically like a programmable virtual mass-spring-damper relative to a virtual equilibrium pose $x_0$:

$$F_{\text{cmd}} = K_d(x_0 - x) + B_d(\dot{x}_0 - \dot{x}) + M_d(\ddot{x}_0 - \ddot{x}) \quad (\text{or pure stiffness-damping } \tau = J(q)^T\bigl[K_d(x_0 - x) - B_d \dot{x}\bigr] + g(q)).$$

When the end-effector rests against a compliant environment of stiffness $K_e$ located at $x_e$, equilibrium balances controller spring force $K_d(x_0 - x)$ against environment compression $K_e(x - x_e)$. Treating controller and environment as two springs in series yields the steady-state contact force and surface deflection:

$$F = \frac{K_d K_e}{K_d + K_e}(x_0 - x_e), \qquad x - x_e = \frac{F}{K_e}.$$

Using static virtual work $\tau = J^T F$, any diagonal Cartesian virtual stiffness $K_x$ induces a configuration-dependent joint stiffness matrix:

$$K_q(q) = J(q)^T K_x J(q),$$

which automatically softens along singular Jacobian directions where end-effector displacement vanishes. Conversely, **admittance control** reverses causality: it measures external wrench $F_{\text{ext}}$ via a wrist force/torque sensor and integrates a virtual mechanical admittance $Y = v / F$ to output reference motion commands to an inner high-gain position/velocity servo.

## 3. Hybrid Force-Position Control

In constrained tasks such as wiping a rigid tabletop or inserting a peg, Mason's natural and artificial constraints partition the 6D task space into two orthogonal complements via diagonal selection matrix $S$: along surface normals where motion is blocked by rigid geometry (natural velocity constraint), the controller regulates **force**; along unconstrained tangents (natural force constraint), the controller regulates **position/velocity**. Simultaneous independent position and force commands along the exact same axis are physically inconsistent.

## 4. Worked Example: Series Contact Force and 2R Joint Stiffness Projection

1. **Series contact equilibrium:** A Cartesian impedance loop ($K_d = 400\text{ N/m}$) commands virtual equilibrium $x_0 - x_e = 0.030\text{ m}$ into a surface of stiffness $K_e = 1200\text{ N/m}$. Equivalent stiffness is $K_{\text{eq}} = (400 \times 1200)/(400 + 1200) = 300\text{ N/m}$, giving steady contact force $F = 300 \times 0.030 = 9.00\text{ N}$ and environment deflection $x - x_e = 9.00 / 1200 = 0.0075\text{ m}$ ($7.50\text{ mm}$).
2. **2R joint stiffness projection:** For a planar 2R arm ($L_1 = 0.50\text{ m}$, $L_2 = 0.40\text{ m}$) at $q_1 = 0, q_2 = \pi/2$, $J = \begin{bmatrix} -0.40 & -0.40 \\ 0.50 & 0 \end{bmatrix}$. Projecting $K_x = \text{diag}(500, 800)\text{ N/m}$ gives diagonal joint stiffnesses:
   $$(K_q)_{11} = (-0.40)^2(500) + (0.50)^2(800) = 280\text{ N}\cdot\text{m/rad}, \qquad (K_q)_{22} = (-0.40)^2(500) = 80.0\text{ N}\cdot\text{m/rad}.$$

## 5. Model Boundaries

Passivity of constant $(K_d, B_d)$ impedance loops degrades under discrete sampling delays or time-varying stiffness injections without energy-tank supervision. Algebraic contact models do not substitute for physical collaborative robot power-and-force limiting verification under ISO/TS 15066.
