# Physical Interaction Control: Impedance, Admittance, and Hybrid Force-Position Regulation

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Why Pure Motion Control Fails in Rigid Contact

Stiff position controllers act mechanically as low-impedance velocity/position sources. When a position-controlled end-effector encounters a rigid fixture or workpiece with even a small positional registration error $\Delta x$, contact force spikes to $F = K_e \Delta x$. Combined with discrete ZOH sampling lag and non-collocated link compliance, large environment stiffness $K_e$ drives closed-loop contact instability (chattering/bouncing limit cycles). Predictable physical interaction—polishing, peg-in-hole assembly, or compliant human–robot handover—requires regulating the dynamic relationship between motion and force rather than enforcing position rigidly.

## 2. First-Principles Derivation

### 2.1 Hogan Operational-Space Impedance Control

Rather than controlling position or force in isolation, Neville Hogan's **impedance control** shapes the end-effector's dynamic port impedance from environmental motion error $x_e = x - x_0$ (relative to virtual equilibrium trajectory $x_0(t)$) to external interaction wrench $F_{\text{ext}}$ (applied by the environment onto the robot):

$$M_d \ddot{x}_e + B_d \dot{x}_e + K_d x_e = F_{\text{ext}},$$

where $M_d, B_d, K_d \succ 0$ are symmetric positive-definite desired virtual inertia, damping, and stiffness matrices.

To realize this target behavior on a rigid manipulator $M(q)\ddot{q} + C(q,\dot{q})\dot{q} + g(q) = \tau + J(q)^T F_{\text{ext}}$, map dynamics into task space via $\ddot{x} = J\ddot{q} + \dot{J}\dot{q}$. Solving the manipulator equation for $\ddot{q}$ and multiplying by $J$:

$$\ddot{x} - \dot{J}\dot{q} = J M^{-1}\bigl(\tau + J^T F_{\text{ext}} - C\dot{q} - g\bigr).$$

Define the **operational-space inertia matrix** $\Lambda(q) = \left(J M^{-1} J^T\right)^{-1}$ (symmetric positive definite away from singularities). Substituting the desired impedance acceleration $\ddot{x} = \ddot{x}_0 + M_d^{-1}\bigl(F_{\text{ext}} - B_d\dot{x}_e - K_d x_e\bigr)$ yields the exact operational-space impedance torque law:

$$\tau = J^T\left[\Lambda\left(\ddot{x}_0 - \dot{J}\dot{q} + M_d^{-1}\bigl(-B_d\dot{x}_e - K_d x_e\bigr)\right) + \left(\Lambda M_d^{-1} - I\right)F_{\text{ext}}\right] + C(q,\dot{q})\,\dot{q} + g(q).$$

Notice an astonishing simplification when you keep the robot's natural operational inertia ($M_d = \Lambda(q)$): the force-feedback multiplier $(\Lambda M_d^{-1} - I)$ vanishes identically! No wrist force/torque sensor is even required—pure gravity-compensated Cartesian stiffness–damping control $\tau = J(q)^T\bigl[K_d(x_0 - x) - B_d\dot{x}\bigr] + g(q)$ yields an exact configuration-dependent joint stiffness matrix $K_q(q) = J(q)^T K_d J(q)$ by static virtual work.

Now examine steady-state and transient contact against an elastic surface of stiffness $K_e$ at rest location $x_e^{\text{surf}}$ exerting $F_{\text{ext}} = -K_e(x - x_e^{\text{surf}})$ (for $x > x_e^{\text{surf}}$):
1. **Steady-state contact force (springs in series):** Balancing $K_d(x_0 - x) = K_e(x - x_e^{\text{surf}})$ eliminates $x$ to give:
   $$F_{\text{ss}} = \frac{K_d K_e}{K_d + K_e}\left(x_0 - x_e^{\text{surf}}\right), \qquad x - x_e^{\text{surf}} = \frac{F_{\text{ss}}}{K_e}.$$
2. **Transient contact dynamics (springs in parallel):** Writing perturbation $\tilde{x} = x - x_{\text{eq}}$ around equilibrium turns the Hogan equation into:
   $$M_d \ddot{\tilde{x}} + B_d \dot{\tilde{x}} + \left(K_d + K_e\right)\tilde{x} = 0 \quad \Longrightarrow \quad \zeta_{\text{contact}} = \frac{B_d}{2\sqrt{M_d(K_d + K_e)}} = \zeta_{\text{free}}\sqrt{\frac{K_d}{K_d + K_e}}.$$
   Because environment stiffness $K_e$ adds directly to virtual stiffness $K_d$, touching a stiff wall ($K_e \gg K_d$) sharply **lowers** the contact damping ratio relative to free space, triggering contact ringing unless $B_d$ is sized for $K_d + K_e$.

### 2.2 Contact-Stability Passivity Condition (Continuous and Discrete)

Why does Hogan impedance control guarantee coupled stability against ANY passive environment (arbitrary unknown stiffness $K_e \in [0, \infty)$)? Define the virtual mechanical energy storage function for constant $x_0$:

$$V(x_e, \dot{x}_e) = \frac{1}{2}\dot{x}_e^T M_d \dot{x}_e + \frac{1}{2} x_e^T K_d x_e \ge 0.$$

Differentiating along the impedance dynamics $M_d \ddot{x}_e = F_{\text{ext}} - B_d \dot{x}_e - K_d x_e$ gives:

$$\dot{V} = \dot{x}_e^T\left(F_{\text{ext}} - B_d \dot{x}_e - K_d x_e\right) + \dot{x}_e^T K_d x_e = \dot{x}_e^T F_{\text{ext}} - \dot{x}_e^T B_d \dot{x}_e \le \dot{x}_e^T F_{\text{ext}}.$$

Integrating yields $\int_0^T \dot{x}_e^T F_{\text{ext}}\,dt \ge V(T) - V(0) \ge -V(0)$ whenever $M_d, K_d \succ 0$ and $B_d \succeq 0$. Thus the continuous impedance-controlled robot is strictly **passive** at its interaction port $(\dot{x}_e, F_{\text{ext}})$; because the negative feedback interconnection of any two passive systems is Lyapunov-stable, contact with any passive wall cannot diverge!

However, implementing a virtual spring $K_d$ and damper $B_d$ through a digital ZOH of period $T_s$ leaks active energy proportional to $\frac{1}{2} K_d T_s \dot{x}^2$ during velocity reversals. Colgate and Schenkel proved the classic **discrete passivity boundary** relating physical viscous damping $b_{\text{phys}}$ and digital parameters:

$$b_{\text{phys}} > \frac{K_d T_s}{2} + |B_d| \quad \text{(worst-case non-collocated ZOH)}, \qquad b_{\text{phys}} + B_d > \frac{K_d T_s}{2} \quad \text{(low-frequency energy dissipation)}.$$

Raising virtual stiffness $K_d$ or slowing the sample rate $1/T_s$ eventually breaks passivity and induces high-frequency contact buzz.

### 2.3 Raibert–Craig Hybrid Position/Force Orthogonal Selection Matrices

In constrained tasks with known geometry (e.g., sliding a polishing head across a rigid table), Mason's natural constraints partition the $6$-DOF task frame $\{c\}$ into mutually orthogonal subspaces via a diagonal binary **selection matrix** $S = \text{diag}(s_1, \dots, s_6)$ ($s_i \in \{0, 1\}$), where $s_i = 1$ selects force-controlled axes (blocked by rigid surface normals) and $1 - s_i = 1$ selects motion-controlled axes (free tangents). Because $S$ is an orthogonal projector:

$$S^2 = S, \qquad (I_6 - S)^2 = I_6 - S, \qquad S(I_6 - S) = 0,$$

the Raibert–Craig hybrid law superimposes non-interfering force and motion commands:

$$\tau = J_c(q)^T \Bigl[ S\,F_{\text{ctrl}}\bigl(F_d - F_{\text{meas}}\bigr) + (I_6 - S)\,\Lambda_c\,a_{\text{ctrl}}\bigl(x_d - x\bigr) \Bigr] + \hat{h}(q, \dot{q}).$$

Orthogonality ensures that force-loop corrections lie strictly perpendicular to motion-loop accelerations ($\mathcal{F}_{\text{force}}^T v_{\text{motion}} = 0$), avoiding contradictory simultaneous force and position commands along the same axis.

## 3. Quantitative Scaling & Regime Comparison

| Interaction Control Paradigm | Input $\to$ Output Causality | Wrist F/T Sensor Required? | Ideal Environment Regime | Primary Stability Vulnerability |
| --- | --- | --- | --- | --- |
| Impedance control (torque-driven) | Motion $(x, \dot{x}) \to$ Torque $\tau$ | Optional (zero if $M_d = \Lambda$) | Stiff, unknown walls & impacts | ZOH discrete passivity limit ($K_d T_s / 2$) |
| Admittance control (position-driven) | Wrench $F_{\text{ext}} \to$ Motion $x_{\text{ref}}$ | Mandatory | Soft environments & high-friction geared arms | Unstable against very rigid walls ($K_e \to \infty$) |
| Pure stiffness–damping ($J^T[K_d\Delta x - B_d\dot{x}]$) | Joint $(q, \dot{q}) \to$ Torque $\tau$ | No | Backdrivable QDD / direct-drive arms | Unshaped inertia $\Lambda(q)$ varies with posture |
| Raibert–Craig hybrid control | Orthogonal $S$ (force) & $I - S$ (motion) | Mandatory on $S$-axes | Known rigid surface geometry (wiping, grinding) | Surface-normal estimation error cross-couples axes |

## 4. Worked Example: Series Contact Force, Joint Stiffness, and Contact Damping Drop

1. **Series contact force and 2R joint stiffness:** With $K_d = 400\text{ N/m}$, $K_e = 1200\text{ N/m}$, and $x_0 - x_e^{\text{surf}} = 0.030\text{ m}$, series stiffness is $K_{\text{eq}} = (400 \times 1200)/(400 + 1200) = 300\text{ N/m}$, producing steady force $F_{\text{ss}} = 300 \times 0.030 = 9.00\text{ N}$ and surface deflection $9.00 / 1200 = 0.0075\text{ m}$ ($7.50\text{ mm}$). For a planar 2R arm ($L_1 = 0.50\text{ m}$, $L_2 = 0.40\text{ m}$) at $q_1 = 0, q_2 = \pi/2$, $J = \begin{bmatrix} -0.40 & -0.40 \\ 0.50 & 0 \end{bmatrix}$ projects $K_x = \text{diag}(500, 800)\text{ N/m}$ to $(K_q)_{11} = (-0.40)^2(500) + (0.50)^2(800) = 280\text{ N}\cdot\text{m/rad}$ and $(K_q)_{22} = 80.0\text{ N}\cdot\text{m/rad}$.
2. **Contact damping ratio collapse:** A 1-DOF impedance loop with $M_d = 1.60\text{ kg}$ and $K_d = 360\text{ N/m}$ selects $B_d = 2\sqrt{1.60 \times 360} = 48.0\text{ N}\cdot\text{s/m}$ for exact critical damping in free space ($\zeta_{\text{free}} = 1.00$). Upon contacting an elastic workpiece of stiffness $K_e = 1440\text{ N/m}$ ($4 K_d$):
   $$\zeta_{\text{contact}} = \frac{48.0}{2\sqrt{1.60(360 + 1440)}} = \frac{48.0}{2\sqrt{2880}} = \frac{1}{\sqrt{5}} = 0.4472.$$
   Despite being critically damped in air, the robot becomes markedly underdamped ($\sim 21\%$ overshoot) on contact.

## 5. Model Breakdown & Hardware Confounders

- **Inertia shaping instability ($M_d \ll \Lambda$):** Attempting to make a heavy arm feel much lighter than its true operational inertia ($\Lambda M_d^{-1} \gg 1$) amplifies wrist F/T sensor noise and unmodeled structural phase lag through $(\Lambda M_d^{-1} - I)F_{\text{ext}}$, routinely causing contact instability if $M_d < 0.3\text{–}0.5\,\Lambda$.
- **Friction masking in high-ratio gearboxes:** Torque-based impedance fails on non-backdrivable harmonic drives unless joint torque sensors or motor-side disturbance observers cancel gearbox stiction; admittance control overcomes friction in free motion yet destabilizes against stiff walls.
- **Time-varying stiffness and scope boundary:** Rapidly raising $K_d(t)$ while compressed ($x_e \neq 0$) injects active potential energy $\frac{1}{2}x_e^T \dot{K}_d x_e > 0$, breaking passivity unless supervised by an energy tank. Algebraic impedance bounds do not substitute for physical ISO/TS 15066 collaborative power-and-force limiting certification.
