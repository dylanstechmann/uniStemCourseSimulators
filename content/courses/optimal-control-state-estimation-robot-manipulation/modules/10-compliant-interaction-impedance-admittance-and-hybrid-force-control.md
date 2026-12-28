# Compliant Interaction Control: Impedance, Admittance, Stiffness/Damping Shaping & Hybrid Force-Position Control

## Learning aims

A pure high-gain position-controlled robot arm excels at moving through empty air, yet turns violently unstable the instant it touches a rigid steel fixture or inserts a tight peg into a chamfered hole. Even a $1\ \mathrm{mm}$ CAD registration error against a $50\ \mathrm{kN/m}$ worktable generates a $50\ \mathrm{N}$ contact spike that saturates motors, bends tooling, and triggers violent contact bounce! Because physical environments impose kinematic constraints (you cannot push through a solid table), attempting to command arbitrary position and force independently along the same axis violates Newton's laws.

Neville Hogan's **impedance control** paradigm resolves this fundamental physical clash by reframing manipulation around **dynamic energy exchange** rather than pure trajectory tracking: instead of forcing infinite stiffness, the robot regulates the dynamic relationship between end-effector displacement and interaction force—acting like a programmable virtual mass–spring–damper $(M_d, B_v, K_v)$. Mastering **impedance versus admittance causality**, closed-form **series contact stiffness**, **in-contact damping collapse**, **Colgate–Schenkel zero-order-hold passivity ceilings**, and **Raibert–Craig orthogonal hybrid force–position control** equips engineers to design stable physical contact behaviors from first principles.

## Mechanical causality: impedance versus admittance control

Physical interaction always pairs a **flow** variable (velocity $\dot{x}$ or displacement $x$) with an **effort** variable (interaction force $F$) whose product $F^\top \dot{x}$ equals mechanical power. Hogan observed that any rigid physical environment behaves predominantly as an **admittance** (it accepts input force and responds with displacement, with near-zero compliance when rigid). To avoid algebraic causal conflicts, the robot interacting with a stiff environment should act as a mechanical **impedance**—measuring motion $(x, \dot{x})$ and commanding actuator torque/force $F$:

$$
\text{Impedance:} \quad (x, \dot{x}) \longmapsto F_{\mathrm{cmd}} = K_v(x_d - x) - B_v \dot{x}, \qquad \tau = J(q)^\top F_{\mathrm{cmd}} + g(q).
$$

Conversely, on high-gear-ratio industrial arms with large gearbox friction where open-loop torque control is impossible, engineers mount a wrist force–torque (F/T) sensor and run **admittance control**—measuring external force $F_{\mathrm{ext}}$ and integrating a virtual mass–damper–spring ODE to generate a motion reference fed into an inner high-gain position/velocity servo:

$$
\text{Admittance:} \quad F_{\mathrm{ext}} \longmapsto M_d \ddot{x}_r + B_d \dot{x}_r + K_d (x_r - x_d) = F_{\mathrm{ext}}.
$$

Impedance control shines on **backdrivable low-inertia arms contacting stiff surfaces** (no wrist F/T sensor required for basic stiffness shaping!), whereas admittance control excels on **geared non-backdrivable arms interacting with soft/compliant loads**—yet degrades violently against stiff walls because inner position-loop delay lags sensed force spikes!

## Derivation: series contact force, in-contact damping collapse, Colgate passivity, and hybrid selection

### 1. Series contact stiffness and steady-state contact force

Consider a 1-DOF impedance-controlled end-effector with operational-space inertia $M_x$, virtual stiffness $K_v$, and virtual damping $B_v$, positioned at virtual equilibrium penetration $x_d > 0$ past an elastic surface located at $x = 0$ with environment stiffness $K_e$. During contact ($x \ge 0$), the surface pushes back with $F_e = K_e x$ while the impedance law drives the arm toward $x_d$:

$$
M_x \ddot{x} + B_v \dot{x} + K_v (x - x_d) = -K_e x \implies M_x \ddot{x} + B_v \dot{x} + (K_v + K_e)\,x = K_v x_d.
$$

In steady state ($\dot{x} = \ddot{x} = 0$), equating virtual spring force $K_v(x_d - x)$ to surface force $K_e x$ yields exact equilibrium displacement $x_{\mathrm{ss}} = K_v x_d / (K_v + K_e)$ and **steady-state contact force** governed by two springs in series:

$$
K_{\mathrm{eq}} = \frac{K_v\,K_e}{K_v + K_e}, \qquad F_{\mathrm{ss}} = K_e\,x_{\mathrm{ss}} = \frac{K_v\,K_e\,x_d}{K_v + K_e}.
$$

Inspect the two physical regimes: against a nearly rigid wall ($K_e \gg K_v$), $K_{\mathrm{eq}} \to K_v$ so contact force saturates safely at $F_{\mathrm{ss}} \approx K_v x_d$—turning pure position offset $x_d$ into a clean force setpoint!

### 2. Free-space versus in-contact damping ratio collapse

In free space ($K_e = 0$), natural frequency is $\omega_{n,\mathrm{free}} = \sqrt{K_v / M_x}$, so achieving desired free-space damping ratio $\zeta_{\mathrm{free}}$ requires virtual damping:

$$
B_v = 2\,\zeta_{\mathrm{free}}\sqrt{M_x\,K_v}.
$$

Look closely at what happens the millisecond the end-effector touches the table ($K_e > 0$)! Total restoring stiffness leaps from $K_v$ to $K_v + K_e$, while virtual damping $B_v$ stays unchanged—causing the **in-contact damping ratio** to drop sharply:

$$
\zeta_{\mathrm{contact}} = \frac{B_v}{2\sqrt{M_x\,(K_v + K_e)}} = \frac{\zeta_{\mathrm{free}}}{\sqrt{1 + K_e / K_v}}.
$$

Touching a surface just $3\times$ stiffer than $K_v$ cuts damping ratio directly in half (e.g., $0.800 \to 0.400$)! Touching a $100\times$ stiffer steel anvil slashes damping $10\times$ into violent bouncing unless damping is increased or virtual stiffness is softened!

### 3. Colgate–Schenkel discrete-time sampled-data passivity ceiling

In continuous time, a pure spring–damper $F = -K_v x - B_v \dot{x}$ ($K_v, B_v > 0$) is strictly passive and stable against *any* passive environment $K_e \in [0, \infty)$. On a real digital controller running at sampling period $T_s$ with a zero-order hold (ZOH), holding force constant across $T_s$ creates a subtle **energy leak**: the robot pushes slightly harder while rebounding out of the wall than while compressing into it, injecting net mechanical energy proportional to $K_v T_s / 2$ per cycle! Colgate and Schenkel proved that guaranteeing unconditional sampled-data passivity requires physical viscous damping $b_{\mathrm{phys}}$ to exceed the ZOH energy leak (plus discrete virtual damping lag):

$$
b_{\mathrm{phys}} > \frac{K_v\,T_s}{2} + |B_v| \implies K_{v,\max} = \frac{2\,b_{\mathrm{phys}}}{T_s} \quad (B_v = 0).
$$

Faster sampling (smaller $T_s$) and physical/electromagnetic damping directly widen the maximum chatter-free virtual stiffness!

### 4. Raibert–Craig orthogonal hybrid force–position control

When tasks demand exact force tracking along constrained surface normals (such as polishing a flat horizontal tabletop along $z$) alongside crisp trajectory tracking along unconstrained tangent planes ($x, y$), Mason partitioned task space into orthogonal **natural constraints** (imposed by geometry) and **artificial constraints** (commanded by the controller). **Raibert–Craig hybrid control** introduces a diagonal binary selection matrix $S$ ($1$ on motion axes, $0$ on force axes) and its orthogonal complement $I - S$:

$$
F_{\mathrm{cmd}} = S\,F_{\mathrm{motion}}(x_d - x, \dot{x}) + (I - S)\,F_{\mathrm{force}}(F_d - F_{\mathrm{meas}}).
$$

Because $S(I - S) = 0$, motion and force loops never fight each other along the same coordinate!

## Fully worked example

Verify five compliant-interaction calculations matching our Module 10 practice bank:

1. **Steady-state series contact force ($K_v = 600.0\ \mathrm{N/m}$, $K_e = 1800.0\ \mathrm{N/m}$, $x_d = 20.0\ \mathrm{mm}$):**
   $$
   K_{\mathrm{eq}} = \frac{(600.0)(1800.0)}{600.0 + 1800.0} = 450.0\ \mathrm{N/m}, \qquad F_{\mathrm{ss}} = (450.0)(0.0200) = 9.00\ \mathrm{N}.
   $$
   (For $K_v = 500.0\ \mathrm{N/m}$, $K_e = 2000.0\ \mathrm{N/m}$, $x_d = 30.0\ \mathrm{mm}$, $K_{\mathrm{eq}} = 400.0\ \mathrm{N/m}$ gives $F_{\mathrm{ss}} = 12.0\ \mathrm{N}$.)

2. **Virtual damping design ($M_x = 2.50\ \mathrm{kg}$, $K_v = 1000.0\ \mathrm{N/m}$, $\zeta = 0.800$):**
   $$
   B_v = 2(0.800)\sqrt{(2.50)(1000.0)} = 1.60(50.0) = 80.0\ \mathrm{N\cdot s/m}.
   $$

3. **In-contact damping collapse ($M_x = 2.00\ \mathrm{kg}$, $K_v = 800.0\ \mathrm{N/m}$, $B_v = 64.0\ \mathrm{N\cdot s/m}$, $K_e = 2400.0\ \mathrm{N/m}$):**
   Free-space damping is $\zeta_{\mathrm{free}} = 64.0 / (2\sqrt{1600}) = 0.800$; upon touching the $2400\ \mathrm{N/m}$ fixture ($K_{\mathrm{tot}} = 3200\ \mathrm{N/m}$):
   $$
   \zeta_{\mathrm{contact}} = \frac{64.0}{2\sqrt{(2.00)(3200)}} = \frac{64.0}{160.0} = 0.400.
   $$

4. **Colgate ZOH passivity virtual stiffness ceiling ($b_{\mathrm{phys}} = 1.50\ \mathrm{N\cdot s/m}$, $T_s = 5.00\ \mathrm{ms}$):**
   $$
   K_{v,\max} = \frac{2(1.50)}{0.00500} = 600.0\ \mathrm{N/m}.
   $$

5. **Pure viscous admittance steady velocity ($B_d = 75.0\ \mathrm{N\cdot s/m}$, $F_{\mathrm{ext}} = 15.0\ \mathrm{N}$, $K_d = 0$):**
   $$
   v_{\mathrm{ss}} = \frac{F_{\mathrm{ext}}}{B_d} = \frac{15.0}{75.0} = 0.200\ \mathrm{m/s}.
   $$

## Regimes and model breakdown

Four practical limits govern real-world compliant manipulation:
- **Virtual inertia reduction instability:** Attempting to make an arm feel lighter than its true physical inertia ($M_d \ll M_x$) requires feeding back measured contact force with positive acceleration gain $(M_x / M_d - 1)$, amplifying F/T sensor noise and breaking contact passivity rapidly.
- **Pure integral force loops on impact:** Integral force feedback introduces $90^\circ$ phase lag, causing severe rebound oscillation during rigid approach-to-contact transitions unless impact-damping phases precede integral action.
- **Unmodeled surface normal tilt:** Misestimating the surface normal angle in Raibert–Craig hybrid control leaks position commands into the stiff wall and causes wedging or jamming during peg-in-hole insertion.
- **Non-operational cobot safety boundary:** Soft virtual impedance $K_v$ alone **never** substitutes for ISO 10218 / ISO/TS 15066 certified safety-rated force/power limiting, collision biomechanics validation, or hardware Safe Torque Off!

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
