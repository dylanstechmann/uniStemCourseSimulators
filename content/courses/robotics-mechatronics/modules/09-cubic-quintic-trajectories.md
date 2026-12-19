# Joint-Space and Task-Space Trajectory Generation: Cubic, Quintic, and Trapezoidal Profiles

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Decoupling Path Geometry from Monotonic Time-Scaling

Motion generation decomposes a robot maneuver into a purely geometric **path** $q(s)$ parameterized by a scalar progress variable $s \in [0, 1]$, and a monotonic **time-scaling** $s(t)$ mapping physical time $t \in [0, T]$ onto $[0, 1]$. By the chain rule:

$$\dot{q}(t) = \frac{dq}{ds}\,\dot{s}(t), \qquad \ddot{q}(t) = \frac{dq}{ds}\,\ddot{s}(t) + \frac{d^2 q}{ds^2}\,\dot{s}(t)^2.$$

For a straight point-to-point joint move $q(s) = q_0 + s\,\Delta q$ ($\Delta q = q_f - q_0$), $\frac{d^2 q}{ds^2} = 0$, so velocity, acceleration, and jerk inherit the derivatives of $s(t)$ directly. Introducing dimensionless normalized time $\tau = t/T \in [0, 1]$ gives $\frac{d}{dt} = \frac{1}{T}\frac{d}{d\tau}$, revealing universal scaling laws: peak velocity scales as $1/T$, peak acceleration as $1/T^2$, and peak jerk as $1/T^3$.

## 2. First-Principles Derivation

### 2.1 Boundary-Value Derivation of Cubic Polynomial Trajectories

Seek a smooth polynomial $s(\tau) = a_0 + a_1\tau + a_2\tau^2 + a_3\tau^3$ satisfying four rest-to-rest boundary conditions: $s(0) = 0$, $s(1) = 1$, $s'(0) = 0$, and $s'(1) = 0$.
1. Evaluating at $\tau = 0$ immediately forces $a_0 = 0$ and $a_1 = 0$.
2. Evaluating $s(1) = 1$ and $s'(1) = 0$ yields the $2 \times 2$ linear system:
   $$a_2 + a_3 = 1, \qquad 2 a_2 + 3 a_3 = 0 \quad \Longrightarrow \quad a_2 = 3, \quad a_3 = -2.$$

Hence the unique **cubic time-scaling** and its time derivatives are:

$$s(\tau) = 3\tau^2 - 2\tau^3, \qquad \dot{s}(t) = \frac{6}{T}\tau(1 - \tau), \qquad \ddot{s}(t) = \frac{6}{T^2}(1 - 2\tau).$$

Setting $\ddot{s} = 0$ locates the velocity maximum at midpoint $\tau = 1/2$: $\dot{q}_{\max} = \frac{3}{2}\frac{\Delta q}{T} = 1.500\,\frac{\Delta q}{T}$. However, acceleration is strictly linear in $\tau$ and jumps discontinuously from $0$ to $+6\Delta q/T^2$ at $t = 0$ and from $-6\Delta q/T^2$ back to $0$ at $t = T$. Those impulse-jerk steps ($\dddot{q} \to \pm\infty$ at endpoints) inject broadband excitation directly into harmonic-drive torsional resonances.

### 2.2 Boundary-Value & Variational Derivation of Minimum-Jerk Quintic Trajectories

To eliminate endpoint acceleration discontinuities, impose six boundary conditions: $s(0) = 0$, $s(1) = 1$, $s'(0) = s'(1) = 0$, and $s''(0) = s''(1) = 0$. Equivalently, in the calculus of variations, minimizing integrated squared jerk $J_{\text{jerk}} = \frac{1}{2}\int_0^T \bigl(\dddot{q}(t)\bigr)^2\,dt$ satisfies the Euler–Poisson equation $\frac{d^6 q}{dt^6} = 0$, proving that the **minimum-jerk trajectory** is uniquely a degree-5 quintic polynomial $s(\tau) = \sum_{k=0}^5 a_k \tau^k$.

1. The three boundary conditions at $\tau = 0$ force $a_0 = a_1 = a_2 = 0$, leaving $s(\tau) = a_3\tau^3 + a_4\tau^4 + a_5\tau^5$.
2. Applying $s(1) = 1$, $s'(1) = 0$, and $s''(1) = 0$ yields the $3 \times 3$ linear system:
   $$\begin{bmatrix} 1 & 1 & 1 \\ 3 & 4 & 5 \\ 6 & 12 & 20 \end{bmatrix} \begin{bmatrix} a_3 \\ a_4 \\ a_5 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}.$$
3. Eliminating $a_3$ via row operations ($R_2 - 3 R_1 \implies a_4 + 2 a_5 = -3$; $R_3 - 6 R_1 \implies 6 a_4 + 14 a_5 = -6 \implies 3 a_4 + 7 a_5 = -3$) gives $a_5 = +6$, $a_4 = -15$, and $a_3 = +10$.

Thus the exact **minimum-jerk quintic time-scaling** and its derivatives are:

$$s(\tau) = 10\tau^3 - 15\tau^4 + 6\tau^5,$$

$$s'(\tau) = 30\tau^2 - 60\tau^3 + 30\tau^4 = 30\tau^2(1 - \tau)^2,$$

$$s''(\tau) = 60\tau - 180\tau^2 + 120\tau^3 = 60\tau(\tau - 1)(2\tau - 1),$$

$$s'''(\tau) = 60 - 360\tau + 360\tau^2 = 60\left(6\tau^2 - 6\tau + 1\right).$$

Now prove the exact peak velocity and peak acceleration bounds:
- **Peak velocity:** Setting $s''(\tau) = 0$ inside $(0, 1)$ gives $\tau = 1/2$, where $s'(1/2) = 30(1/4)(1/4) = \frac{15}{8} = 1.875$. Hence:
  $$\dot{q}_{\max} = \frac{15}{8}\,\frac{\Delta q}{T} = 1.875\,\frac{\Delta q}{T}.$$
- **Peak acceleration:** Setting jerk $s'''(\tau) = 0$ solves $6\tau^2 - 6\tau + 1 = 0$:
  $$\tau^* = \frac{6 \mp \sqrt{36 - 24}}{12} = \frac{1}{2} \mp \frac{1}{2\sqrt{3}} \approx 0.2113,\; 0.7887.$$
  Substituting $\tau^* = \frac{1}{2} - \frac{1}{2\sqrt{3}}$ into $s''(\tau) = 60\tau(\tau - 1)(2\tau - 1)$ evaluates $\tau^*(\tau^* - 1) = \left(\frac{1}{2} - \frac{1}{2\sqrt{3}}\right)\left(-\frac{1}{2} - \frac{1}{2\sqrt{3}}\right) = -\frac{1}{4} + \frac{1}{12} = -\frac{1}{6}$ and $2\tau^* - 1 = -\frac{1}{\sqrt{3}}$, giving:
  $$s''(\tau^*) = 60\left(-\frac{1}{6}\right)\left(-\frac{1}{\sqrt{3}}\right) = \frac{10}{\sqrt{3}} \approx 5.77350 \quad \Longrightarrow \quad |\ddot{q}|_{\max} = \frac{10}{\sqrt{3}}\,\frac{|\Delta q|}{T^2} \approx 5.774\,\frac{|\Delta q|}{T^2}.$$

Remarkably, compared to a cubic profile of equal duration $T$, the quintic profile trades a $25\%$ higher peak velocity ($1.875$ vs. $1.500$) while actually **lowering** peak acceleration by $3.8\%$ ($5.774$ vs. $6.000$) AND eliminating endpoint torque steps! When both velocity cap $v_{\max}$ and acceleration cap $a_{\max}$ constrain a quintic slew, minimum feasible duration is $T_{\min} = \max\!\left(\frac{1.875\,|\Delta q|}{v_{\max}},\; \sqrt{\frac{(10/\sqrt{3})\,|\Delta q|}{a_{\max}}}\right)$.

### 2.3 Time-Optimal Trapezoidal and Triangular Velocity Bounds

By Pontryagin's minimum principle, the time-optimal rest-to-rest trajectory subject solely to box constraints $|\dot{q}| \le v_{\max}$ and $|\ddot{q}| \le a_{\max}$ is bang–coast–bang (**trapezoidal velocity**): accelerate at $+a_{\max}$ for $t_a = v_{\max}/a_{\max}$ (covering $\frac{1}{2}a_{\max}t_a^2 = \frac{v_{\max}^2}{2 a_{\max}}$), cruise at $v_{\max}$ for $t_c = T - 2 t_a$, and decelerate at $-a_{\max}$ for $t_a$. Total displacement is $\Delta q = v_{\max}(t_c + t_a) = v_{\max}(T - v_{\max}/a_{\max})$. A positive cruise interval ($t_c > 0$) exists if and only if $\Delta q > v_{\max}^2 / a_{\max}$, yielding:

$$T_{\text{trap}} = \frac{\Delta q}{v_{\max}} + \frac{v_{\max}}{a_{\max}} \qquad \left(\Delta q > \frac{v_{\max}^2}{a_{\max}}\right).$$

When $\Delta q \le v_{\max}^2 / a_{\max}$, the axis never reaches $v_{\max}$ before braking; setting $t_c = 0$ and $\Delta q = 2\cdot\frac{1}{2}a_{\max}(T/2)^2 = \frac{1}{4}a_{\max}T^2$ produces the bang–bang **triangular** duration $T_{\text{tri}} = 2\sqrt{\Delta q / a_{\max}}$ with peak speed $\sqrt{\Delta q\,a_{\max}} \le v_{\max}$.

## 3. Quantitative Scaling & Regime Comparison

| Trajectory Profile | Continuity Class | Peak Velocity ($\Delta q / T$) | Peak Acceleration ($\Delta q / T^2$) | Endpoint Acceleration / Jerk | Primary Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Cubic polynomial ($3\tau^2 - 2\tau^3$) | $C^1$ (position, velocity) | $1.500$ | $6.000$ | Discontinuous $\pm 6\Delta q/T^2$ / impulse | Simple, low $v_{\max}$, excites structural ringing |
| Minimum-jerk quintic ($10\tau^3 - 15\tau^4 + 6\tau^5$) | $C^2$ (through acceleration) | $1.875$ | $10/\sqrt{3} \approx 5.774$ | Zero / finite ($60\Delta q/T^3$) | Smooth actuator torque; $25\%$ higher peak speed |
| Trapezoidal velocity (cruise active) | $C^1$ (piecewise-constant $\ddot{q}$) | $v_{\max}$ (saturated) | $a_{\max}$ (saturated) | Step $\pm a_{\max}$ / impulse | Time-optimal under $(v_{\max}, a_{\max})$ caps |
| Triangular velocity ($\Delta q \le v_{\max}^2/a_{\max}$) | $C^1$ (bang–bang $\ddot{q}$) | $\sqrt{\Delta q\,a_{\max}} \le v_{\max}$ | $a_{\max}$ | Step $\pm a_{\max}$ / reversal impulse | Shortest duration for short slews |
| S-curve (jerk-limited 7-segment) | $C^2$ (trapezoidal $\ddot{q}$) | $\le v_{\max}$ | $\le a_{\max}$ | Zero / bounded $\pm j_{\max}$ | Industrial standard balancing cycle time & vibration |

## 4. Worked Example: Cubic, Quintic, and Trapezoidal Sizing

1. **Cubic vs. quintic over $\Delta q = 1.20\text{ rad}$, $T = 0.80\text{ s}$:**
   - Cubic: $v_{\max} = 1.500 \times 1.20 / 0.80 = 2.25\text{ rad/s}$, endpoint acceleration jump $\ddot{q}(0) = 6 \times 1.20 / 0.80^2 = 11.25\text{ rad/s}^2$.
   - Quintic: $v_{\max} = 1.875 \times 1.20 / 0.80 = 2.8125\text{ rad/s}$, peak acceleration $|\ddot{q}|_{\max} = (10/\sqrt{3}) \times 1.20 / 0.80^2 = 10.825\text{ rad/s}^2$ at $t = 0.169\text{ s}$ and $0.631\text{ s}$, with zero endpoint acceleration.
2. **Trapezoidal slew:** Moving $\Delta q = 2.00\text{ rad}$ under $v_{\max} = 1.60\text{ rad/s}$ and $a_{\max} = 3.20\text{ rad/s}^2$ exceeds the cruise threshold $v_{\max}^2 / a_{\max} = 1.60^2 / 3.20 = 0.80\text{ rad}$, giving $T = 2.00 / 1.60 + 1.60 / 3.20 = 1.750\text{ s}$.
3. **Actuator-limited minimum quintic duration:** Moving $\Delta q = 1.80\text{ rad}$ under $v_{\max} = 3.50\text{ rad/s}$ and $a_{\max} = 8.00\text{ rad/s}^2$:
   $$T_v = \frac{1.875 \times 1.80}{3.50} = 0.9643\text{ s}, \qquad T_a = \sqrt{\frac{(10/\sqrt{3}) \times 1.80}{8.00}} = \sqrt{1.2990} = 1.1398\text{ s}.$$
   The acceleration cap governs, setting $T_{\min} = \max(T_v, T_a) = 1.140\text{ s}$.

## 5. Model Breakdown & Hardware Confounders

- **Task-space singularities during straight-line interpolation:** A smooth Cartesian straight-line profile $p(s) = p_0 + s(p_f - p_0)$ maps into joint velocity via $\dot{q} = J(q)^{-1}\dot{x}$; passing close to a kinematic singularity ($\sigma_{\min} \to 0$) spikes $\dot{q}$ and $\ddot{q}$ violently even for a slow Cartesian quintic, whereas joint-space trajectories remain smooth in $q$ while tracing curved workspace paths.
- **Configuration-varying dynamic torque limits:** Constant kinematic caps $(v_{\max}, a_{\max})$ ignore how gravity $g(q)$, inertia $M(q)$, and back-EMF ($V_s - K_e N \dot{q}$) shrink available acceleration near full extension and high speed; true time-optimal motion along a fixed path requires dynamic time-scaling (Bobrow/TOPP-RA).
- **Structural resonance and scope boundary:** High-jerk steps excite flexible links and harmonic drives unless filtered via input shaping or S-curves. These trajectory models assume unobstructed space and carry no ISO/TS 15066 speed-and-separation safety certification.
