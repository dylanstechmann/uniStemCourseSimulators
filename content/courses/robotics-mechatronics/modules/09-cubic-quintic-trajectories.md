# Joint-Space and Task-Space Trajectory Generation: Cubic, Quintic, and Trapezoidal Profiles

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Decoupling Path Geometry from Monotonic Time-Scaling

Smooth robotic motion separates spatial path generation $q(s)$ ($s \in [0, 1]$) from scalar time-scaling $s(t)$ mapping time $t \in [0, T]$ onto $[0, 1]$. By the chain rule, $\dot{q} = \frac{dq}{ds}\dot{s}$ and $\ddot{q} = \frac{dq}{ds}\ddot{s} + \frac{d^2 q}{ds^2}\dot{s}^2$; re-parameterizing $s(t)$ changes velocity and acceleration demands along the exact same geometric workspace curve. Rest-to-rest point-to-point moves over $\Delta q = q_f - q_0$ use normalized time $\tau = t/T \in [0, 1]$.

## 2. Cubic and Quintic Polynomial Trajectories

Enforcing four boundary conditions—initial and final positions ($0, \Delta q$) and zero endpoint velocities ($\dot{q}(0) = \dot{q}(T) = 0$)—uniquely determines a degree-3 cubic time-scaling $s(\tau) = 3\tau^2 - 2\tau^3$:

$$q(t) = q_0 + \Delta q\left(3\tau^2 - 2\tau^3\right), \qquad \dot{q}_{\max} = \frac{3}{2}\frac{\Delta q}{T}, \qquad \ddot{q}(0) = -\ddot{q}(T) = \frac{6\Delta q}{T^2}.$$

While velocity is smooth, a cubic polynomial jumps discontinuously from $0$ to $\pm 6\Delta q / T^2$ in acceleration at $t = 0$ and $t = T$, causing step torque spikes that excite flexible drivetrains. Adding two more boundary conditions ($\ddot{q}(0) = \ddot{q}(T) = 0$) requires six coefficients—a quintic polynomial $s(\tau) = 10\tau^3 - 15\tau^4 + 6\tau^5$—yielding continuous zero-endpoint acceleration with peak midpoint velocity $\dot{q}_{\max} = 1.875\,\Delta q / T$ and peak acceleration $\ddot{q}_{\text{peak}} = \frac{10}{\sqrt{3}}\frac{\Delta q}{T^2}$ at $\tau = \frac{1}{2} \mp \frac{1}{2\sqrt{3}}$.

## 3. Trapezoidal and Triangular Velocity Profiles

Time-optimal actuator-limited point-to-point slews subject to velocity cap $v_{\max}$ and acceleration cap $a_{\max}$ accelerate at $+a_{\max}$ for $t_a = v_{\max}/a_{\max}$, cruise at $v_{\max}$, and decelerate at $-a_{\max}$. A cruise phase exists whenever $\Delta q > v_{\max}^2 / a_{\max}$, giving minimum total move duration:

$$T = \frac{\Delta q}{v_{\max}} + \frac{v_{\max}}{a_{\max}} \qquad (\Delta q > v_{\max}^2 / a_{\max}).$$

If $\Delta q \le v_{\max}^2 / a_{\max}$, the profile never reaches $v_{\max}$ and collapses into a bang-bang triangular profile of duration $T = 2\sqrt{\Delta q / a_{\max}}$.

## 4. Joint-Space vs. Task-Space Interpolation

Straight-line Cartesian interpolation $p(s) = p_0 + s(p_f - p_0)$ guarantees predictable geometric paths in cluttered workcells, yet maps to joint velocities via $\dot{q} = J(q)^{-1}\dot{x}$. Consequently, a moderate straight-line Cartesian speed passing near a kinematic singularity ($\det J(q) \to 0$) can demand violent joint-velocity spikes, whereas joint-space polynomials remain smooth in $q$ while tracing curved paths in Cartesian space.

## 5. Worked Example: Cubic, Quintic, and Trapezoidal Move Metrics

For a rest-to-rest move of $\Delta q = 1.20\text{ rad}$ in $T = 0.80\text{ s}$:
1. **Cubic profile:** $v_{\max} = 1.5 \times 1.20 / 0.80 = 2.25\text{ rad/s}$, with endpoint acceleration step $\ddot{q}(0) = 6 \times 1.20 / 0.80^2 = 11.25\text{ rad/s}^2$.
2. **Quintic profile:** $v_{\max} = 1.875 \times 1.20 / 0.80 = 2.8125\text{ rad/s}$, trading a $25\%$ higher midpoint speed for continuous zero acceleration at both ends.
3. **Trapezoidal slew:** Moving $\Delta q = 2.00\text{ rad}$ under $v_{\max} = 1.60\text{ rad/s}$ and $a_{\max} = 3.20\text{ rad/s}^2$ exceeds threshold $1.60^2 / 3.20 = 0.80\text{ rad}$, giving minimum duration $T = 2.00 / 1.60 + 1.60 / 3.20 = 1.75\text{ s}$.

## 6. Model Boundaries

Polynomial and trapezoidal profiles assume unobstructed workspaces and rigid-body tracking; real-time collision avoidance and physical human-robot speed-and-separation monitoring (ISO/TS 15066) are excluded.
