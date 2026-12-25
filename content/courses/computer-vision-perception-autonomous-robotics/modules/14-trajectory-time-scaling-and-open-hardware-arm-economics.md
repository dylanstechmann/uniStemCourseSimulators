# Trajectory Time-Scaling Under Velocity/Torque Bounds & Open-Hardware Lab-Arm Error/BOM Economics

## Learning aims

A collision-free geometric path returned by A* or RRT* specifies *where* a robotic manipulator should move, not *how fast* it can traverse each segment without stalling stepper/BLDC motors, sloshing open microplate wells, or tripping joint current limits. Converting geometric path waypoints into smooth, time-parameterized motor commands requires **trajectory time-scaling** under explicit velocity, acceleration, and actuator-torque bounds. Equally important for academic and hobbyist laboratories deciding between a \$2,600 commercial benchtop pick-and-place vision station and an open-hardware 3D-printed/machined robot arm equipped with stereo cameras, engineering feasibility must always be paired with transparent **make-versus-buy BOM amortization economics** that include design non-recurring engineering (NRE), calibration fixtures, and realistic assembly yield.

This lesson derives symmetric **trapezoidal** and **triangular velocity profiles**, formulates **cubic polynomial joint splines** with exact peak velocity and acceleration ratios, bounds dynamic **actuator torque margins** against inertia, gravity, and friction, and develops yield-adjusted **open-hardware lab-arm cost models**. The trapezoidal pick-and-place speed curve derived here anchors our second interactive graph exercise. All motion profiles and synthetic currency unit ($\mathrm{CU}$) budgets are original synthetic teaching formulations and provide no live actuator authorization, commercial procurement quotes, ISO-10218 safety certification, or clinical automation claims.

## Trapezoidal and cubic trajectory time-scaling

Parameterize a geometric path of total Euclidean (or joint-space) arc length $\Delta s > 0$ by time $t \in [0, T]$ starting from rest ($v(0) = 0$) and finishing at rest ($v(T) = 0$), subject to hard kinematic ceilings $|v(t)| \le v_{\max}$ and $|a(t)| \le a_{\max}$.

### 1. Symmetric trapezoidal versus triangular velocity profiles

The **time-optimal** rest-to-rest trajectory under bounded speed and acceleration follows a three-phase **bang-coast-bang (trapezoidal)** profile: constant acceleration $+a_{\max}$ over $t \in [0, t_a]$, constant cruise speed $v_{\max}$ over $t \in [t_a, T - t_a]$, and constant deceleration $-a_{\max}$ over $t \in [T - t_a, T]$.

- Ramp duration to reach cruise speed is $t_a = v_{\max} / a_{\max}$, covering ramp distance $s_a = \frac{1}{2} a_{\max} t_a^2 = \frac{v_{\max}^2}{2 a_{\max}}$ on acceleration and another $s_d = s_a$ on deceleration.
- Therefore, a nonzero cruise plateau exists if and only if total path span meets the **trapezoidal cruise condition**:
  $$
  \Delta s \ge 2 s_a = \frac{v_{\max}^2}{a_{\max}}.
  $$
- When $\Delta s \ge v_{\max}^2 / a_{\max}$, remaining cruise distance is $s_c = \Delta s - v_{\max}^2 / a_{\max}$, cruise duration is $t_c = s_c / v_{\max} = \Delta s / v_{\max} - v_{\max} / a_{\max}$, and total rest-to-rest motion time simplifies cleanly to
  $$
  T_{\mathrm{trap}} = 2 t_a + t_c = \frac{\Delta s}{v_{\max}} + \frac{v_{\max}}{a_{\max}}.
  $$
- When a short hop between adjacent microplate wells satisfies $\Delta s < v_{\max}^2 / a_{\max}$, the arm never reaches $v_{\max}$ before it must begin braking! The cruise phase vanishes, yielding a **triangular velocity profile** with lower peak speed $v_{\mathrm{peak}} = \sqrt{a_{\max} \Delta s} < v_{\max}$ and total duration
  $$
  T_{\mathrm{tri}} = 2 \sqrt{\frac{\Delta s}{a_{\max}}}.
  $$
Notice a classic operational pitfall: naively plugging a short $\Delta s$ into $T_{\mathrm{trap}}$ without checking $\Delta s \ge v_{\max}^2 / a_{\max}$ implies negative cruise time $t_c < 0$ and predicts an impossible trajectory!

### 2. Smooth cubic polynomial joint splines

Trapezoidal velocity profiles exhibit step jumps in acceleration (infinite **jerk** $j = \dddot{s}$), which excite mechanical vibrations in lightweight desktop arms and ripple liquid surfaces inside open microplates. A **cubic polynomial trajectory** $q(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$ over $t \in [0, T]$ with zero endpoint velocities ($\dot{q}(0) = \dot{q}(T) = 0$) and span $\Delta q = q(T) - q(0)$ enforces finite continuous acceleration:

$$
q(t) = q(0) + 3 \Delta q \left(\frac{t}{T}\right)^2 - 2 \Delta q \left(\frac{t}{T}\right)^3.
$$

Differentiating once and twice locates peak velocity at midpoint $t = T/2$ and peak acceleration magnitude at endpoints $t = 0, T$:

$$
\left|\dot{q}\right|_{\max} = \frac{3\,\left|\Delta q\right|}{2\, T} = 1.50\,\frac{\left|\Delta q\right|}{T}, \qquad \left|\ddot{q}\right|_{\max} = \frac{6\,\left|\Delta q\right|}{T^2}.
$$

Enforcing both joint speed and acceleration limits determines the minimum feasible cubic duration $T_{\mathrm{cubic}} = \max\!\left(\frac{1.5|\Delta q|}{v_{\max}},\ \sqrt{\frac{6|\Delta q|}{a_{\max}}}\right)$ (or quintic polynomials when zero endpoint acceleration and bounded jerk are also required).

## Derivation: actuator torque margin and yield-adjusted open-hardware BOM economics

### 1. Rigid-body joint torque ceiling and safety factor

Accelerating a manipulator link plus payload smoothly at angular acceleration $\alpha_{\max}$ while holding link-plus-gripper mass against gravity and overcoming gearbox friction demands peak motor torque $\tau_{\mathrm{req}}$ from the Newton-Euler rotational equation of motion:

$$
\tau_{\mathrm{req}} = I_{\mathrm{eff}}\, \alpha_{\max} + m\, g\, L_{\mathrm{cm}} + \tau_f,
$$

where $I_{\mathrm{eff}}$ is effective reflected inertia about the joint axis ($\mathrm{kg \cdot m^2}$), $m g L_{\mathrm{cm}}$ is worst-case horizontal gravitational static moment ($\mathrm{N \cdot m}$), and $\tau_f$ is Coulomb plus viscous drivetrain friction torque ($\mathrm{N \cdot m}$). Comparing actuator rated peak torque $\tau_{\mathrm{peak}}$ against $\tau_{\mathrm{req}}$ defines the dynamic **torque safety factor**:

$$
\mathrm{SF}_\tau = \frac{\tau_{\mathrm{peak}}}{\tau_{\mathrm{req}}}.
$$

Open-loop stepper motors lose steps catastrophically the instant $\mathrm{SF}_\tau < 1.0$, silently desynchronizing forward kinematics from true arm position until re-homed! Retaining $\mathrm{SF}_\tau \ge 1.5\text{ to }2.0$ absorbs unmodeled cable-drag torque and transient back-EMF drop at high speed.

### 2. Yield-adjusted open-hardware lab-cell make-versus-buy amortization

Research laboratories frequently evaluate whether building $N_{\mathrm{batch}}$ open-hardware stereo-guided lab arms in-house is economically justified relative to purchasing a turnkey commercial automation unit priced at $P_{\mathrm{buy}}$ (expressed in arbitrary synthetic currency units, $\mathrm{CU}$). Total in-house expenditure combines one-time fixed non-recurring engineering and calibration-jig costs $C_{\mathrm{fix}}$ (CAD customization, stereo calibration plate, firmware integration) plus per-cell variable bill-of-materials and assembly cost $c_{\mathrm{var}}$ (cameras, stepper/servo actuators, aluminum extrusions, machined/printed brackets, assembly labor) adjusted by first-pass build/calibration yield $Y \in (0, 1]$:

$$
c_{\mathrm{unit}}(N_{\mathrm{batch}}) = \frac{C_{\mathrm{fix}}}{N_{\mathrm{batch}}} + \frac{c_{\mathrm{var}}}{Y}.
$$

Dividing the commercial benchmark price $P_{\mathrm{buy}}$ by the yield-adjusted in-house unit cost gives the dimensionless **open-hardware cost-reduction factor** $F_{\mathrm{cost}}$:

$$
F_{\mathrm{cost}} = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}} = \frac{P_{\mathrm{buy}}}{C_{\mathrm{fix}} / N_{\mathrm{batch}} + c_{\mathrm{var}} / Y}.
$$

Notice two stark failure modes hidden inside naive BOM spreadsheets: (1) ignoring yield $Y$ (for instance, misprinted compliant mounts, dead motor drivers, or failed stereo calibration assemblies) understates true variable cost by $(1/Y - 1)$—at $Y = 0.75$, variable spend inflates $+33.3\%$; and (2) forgetting $C_{\mathrm{fix}}$ makes a single prototype ($N_{\mathrm{batch}} = 1$) look deceptively cheap when amortized engineering labor actually swamps hardware component prices! Solving $c_{\mathrm{unit}}(N_{\mathrm{BE}}) = P_{\mathrm{buy}}$ identifies the exact **break-even batch size**:

$$
N_{\mathrm{BE}} = \frac{C_{\mathrm{fix}}}{P_{\mathrm{buy}} - c_{\mathrm{var}} / Y} \qquad \left(\text{valid when } P_{\mathrm{buy}} > c_{\mathrm{var}} / Y\right).
$$

## Fully worked example

Design and audit a synthetic open-hardware benchtop pick-and-place arm cell transferring microplates across span $\Delta s = 0.48\ \mathrm{m}$:

1. **Trapezoidal velocity profile ($v_{\max} = 0.40\ \mathrm{m/s}$, $a_{\max} = 0.80\ \mathrm{m/s^2}$):**
   Check the cruise feasibility threshold first:
   $$
   \frac{v_{\max}^2}{a_{\max}} = \frac{0.40^2}{0.80} = \frac{0.16}{0.80} = 0.20\ \mathrm{m} \le \Delta s = 0.48\ \mathrm{m} \implies \text{trapezoidal profile holds}.
   $$
   Compute acceleration time, cruise time, and total move duration:
   $$
   t_a = \frac{0.40}{0.80} = 0.50\ \mathrm{s}, \qquad t_c = \frac{0.48 - 0.20}{0.40} = 0.70\ \mathrm{s}, \qquad T_{\mathrm{trap}} = 2(0.50) + 0.70 = 1.70\ \mathrm{s}.
   $$
   Verify instantaneous velocity $v(t)$ at the four key trajectory timestamps used in our interactive velocity-profile plot:
   - $t = 0.25\ \mathrm{s}$ (mid-acceleration ramp): $v = 0.80 \times 0.25 = 0.20\ \mathrm{m/s}$.
   - $t = 0.50\ \mathrm{s}$ (start of cruise plateau): $v = 0.80 \times 0.50 = 0.40\ \mathrm{m/s}$.
   - $t = 1.20\ \mathrm{s}$ (end of cruise plateau, $t_a + t_c$): $v = 0.40\ \mathrm{m/s}$.
   - $t = 1.45\ \mathrm{s}$ (mid-deceleration ramp, $0.25\ \mathrm{s}$ before stop): $v = 0.80 \times (1.70 - 1.45) = 0.20\ \mathrm{m/s}$.

2. **Shoulder-joint dynamic torque margin:**
   Given effective reflected inertia $I_{\mathrm{eff}} = 0.080\ \mathrm{kg \cdot m^2}$, peak angular acceleration $\alpha_{\max} = 4.00\ \mathrm{rad/s^2}$, worst-case gravitational static moment $m g L_{\mathrm{cm}} = 1.60\ \mathrm{N \cdot m}$, friction $\tau_f = 0.20\ \mathrm{N \cdot m}$, and rated peak actuator torque $\tau_{\mathrm{peak}} = 4.50\ \mathrm{N \cdot m}$:
   $$
   \tau_{\mathrm{req}} = 0.080(4.00) + 1.60 + 0.20 = 0.32 + 1.60 + 0.20 = 2.12\ \mathrm{N \cdot m}, \qquad \mathrm{SF}_\tau = \frac{4.50}{2.12} = 2.123.
   $$
   Observe that static gravity accounts for $75.5\%$ of torque demand, whereas inertial acceleration takes only $15.1\%$—meaning heavier liquid payloads erode $\mathrm{SF}_\tau$ sharply even at low speeds!

3. **Open-hardware lab-cell BOM amortization ($N_{\mathrm{batch}} = 10$ units):**
   With fixed NRE/jig investment $C_{\mathrm{fix}} = 1500.0\ \mathrm{CU}$, variable BOM plus assembly $c_{\mathrm{var}} = 450.0\ \mathrm{CU}$, assembly/calibration yield $Y = 0.90$, and commercial reference $P_{\mathrm{buy}} = 2600.0\ \mathrm{CU}$:
   $$
   c_{\mathrm{unit}} = \frac{1500.0}{10} + \frac{450.0}{0.90} = 150.0 + 500.0 = 650.00\ \mathrm{CU}, \qquad F_{\mathrm{cost}} = \frac{2600.0}{650.00} = 4.00\ \text{fold}.
   $$
   Break-even occurs rapidly at $N_{\mathrm{BE}} = 1500.0 / (2600.0 - 500.0) = 0.714$ units ($1$ unit), provided recurring calibration maintenance and operator support time are not hidden off-budget.

## Regimes and model breakdown

Two major simplifications bound these models. First, rigid-body trapezoidal timing ignores **joint flexibility, belt backlash, and coupled multi-axis Coriolis/centrifugal torques**; high-speed movements on open-hardware 3D-printed arms can oscillate for $0.3\text{ to }0.8\ \mathrm{s}$ after nominal arrival $T_{\mathrm{trap}}$, requiring input shaping or S-curve (jerk-limited) trajectories before optical inspection or pipetting resumes. Second, synthetic unitless currency ($\mathrm{CU}$) models omit ongoing software maintenance, replacement spare parts, institutional overhead rates, and regulatory compliance costs—commercial laboratory robots often justify higher upfront purchase prices through vendor service contracts and regulatory documentation rather than raw hardware BOM cost. All trajectory and cost figures here are strictly synthetic teaching models without operational safety clearance or procurement authority.
