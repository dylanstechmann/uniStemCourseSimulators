# Planning, sensing, and closed-loop execution

Planning and feedback solve different parts of a motion task. A path describes a geometric route through a modeled workspace. A trajectory assigns time to that route, giving desired position, velocity, and acceleration over time. A controller compares the desired motion with sensor estimates and adjusts actuator commands when the observed system differs from the plan.

## From a geometric path to timed motion

For a joint-space path $\mathbf{q}(s)$ parameterized by $s \in [0, 1]$, the path parameter moves from its start to its end. A time-scaling function $s(t)$ turns that geometric curve into a timed trajectory $\mathbf{q}(s(t))$. Differentiating with the chain rule separates geometric curvature from timing:

$$
\begin{aligned}
\dot{\mathbf{q}}(t) &= \mathbf{q}'(s)\,\dot{s}(t), \\
\ddot{\mathbf{q}}(t) &= \mathbf{q}'(s)\,\ddot{s}(t) + \mathbf{q}''(s)\,\bigl[\dot{s}(t)\bigr]^2,
\end{aligned}
$$

where primes denote derivatives with respect to $s$ and dots denote time derivatives. The geometry $\mathbf{q}(s)$ stays unchanged while a slower time scaling (smaller $\dot{s}$ and $\ddot{s}$) reduces desired speed and acceleration. Even so, the chosen timing must still respect actuator limits, obstacle clearance, and the modeling assumptions of the mechanism. A collision-free geometric path alone is not evidence that a physical robot can execute it as planned.

The plan also depends on coordinate frames and estimated obstacle positions. If a plate or tool frame is offset, accurately measured joint angles can still map to the wrong task-space location. A fiducial or another external reference can help estimate that frame offset. A sensor reading is evidence with uncertainty; comparing it with an expected value creates a residual $\mathbf{r}_k = \mathbf{y}_k - \hat{\mathbf{y}}_k$, but the residual alone does not distinguish calibration bias, an external disturbance, a plant model error, or a sensor fault.

## Feedback corrects measured deviations

Consider a deliberately simple static measurement model $y_k = u_k + b$, where $u_k$ is the commanded position, $b$ is a fixed sensor or frame bias, and the target is $r = 1$. With $b = 0.1$ and initial command $u_0 = 0$, the first reading is $y_0 = 0.1$ and the initial tracking error is $e_0 = r - y_0 = 0.9$. Apply the discrete proportional update

$$
u_{k+1} = u_k + K e_k, \qquad e_k = r - y_k, \qquad K = 0.5.
$$

Substituting $y_{k+1} = u_{k+1} + b$ derives the closed-form error recurrence:

$$
\begin{aligned}
e_{k+1} &= r - (u_{k+1} + b) = r - (u_k + K e_k + b) = (r - y_k) - K e_k = (1 - K)e_k, \\
e_k &= (1 - K)^k e_0, \qquad u_k = (r - b) - (1 - K)^k e_0.
\end{aligned}
$$

For $0 < K < 2$, $|1 - K| < 1$ so $e_k \to 0$ and $u_k \to r - b = 0.9$ geometrically despite the unknown bias $b$. Evaluating the first three updates for $K = 0.5$ gives:

$$
\begin{aligned}
k = 0: &\quad u_0 = 0, & y_0 &= 0.1, & e_0 &= 0.9, \\
k = 1: &\quad u_1 = 0 + 0.5(0.9) = 0.45, & y_1 &= 0.55, & e_1 &= 0.45, \\
k = 2: &\quad u_2 = 0.45 + 0.5(0.45) = 0.675, & y_2 &= 0.775, & e_2 &= 0.225, \\
k = 3: &\quad u_3 = 0.675 + 0.5(0.225) = 0.7875, & y_3 &= 0.8875, & e_3 &= 0.1125.
\end{aligned}
$$

In this simplified model the error halves at each step and approaches zero despite the fixed bias. This arithmetic illustrates why feedback can reject an unmodeled offset when new measurements are available.

It is not a stability proof for a real mechanism. Delay, noise, saturation, backlash, and dynamic coupling change the closed-loop response. A gain that converges smoothly for a static algebraic update may oscillate or diverge on a dynamic plant. The later motor-feedback and sensing lessons examine measured limits, residual evidence, and model assumptions in more detail.

## Contact: position tracking, force regulation, and compliance

In free motion, a position command describes the tool path. After contact, the same position command also compresses the environment, so the resulting contact force depends on how stiff that environment is. For a deliberately simple one-dimensional linear spring model,

$$
F = k\delta,
$$

where $k$ is contact stiffness in $\mathrm{N/m}$ and $\delta$ is normal indentation in $\mathrm{m}$. Suppose the commanded indentation is $\delta = 2.0\,\mathrm{mm} = 2.0 \times 10^{-3}\,\mathrm{m}$ and the task's stated force limit is $F_{\mathrm{lim}} = 1.0\,\mathrm{N}$:

$$
\begin{aligned}
k = 400\,\mathrm{N/m}: &\quad F = (400\,\mathrm{N/m})(2.0 \times 10^{-3}\,\mathrm{m}) = 0.80\,\mathrm{N} \le 1.0\,\mathrm{N}, \\
k = 600\,\mathrm{N/m}: &\quad F = (600\,\mathrm{N/m})(2.0 \times 10^{-3}\,\mathrm{m}) = 1.20\,\mathrm{N} > 1.0\,\mathrm{N}.
\end{aligned}
$$

A pure position controller that tracks the same $2.0\,\mathrm{mm}$ indentation therefore cannot hold contact force constant when environment stiffness varies. The second modeled condition exceeds the $1.0\,\mathrm{N}$ limit. This is a model-based comparison, not a protective limit for hardware.

Force regulation instead uses a measured contact force and adjusts normal position to drive the force error $e_F$ toward zero:

$$
\begin{aligned}
e_F &= F_d - F_{\mathrm{measured}}, \\
\delta_d &= \frac{F_d}{k} = \frac{1.0\,\mathrm{N}}{400\,\mathrm{N/m}} = 2.5 \times 10^{-3}\,\mathrm{m} = 2.5\,\mathrm{mm}.
\end{aligned}
$$

At $\delta = 2.0\,\mathrm{mm}$ against $k = 400\,\mathrm{N/m}$, the current force is $F_{\mathrm{measured}} = 0.80\,\mathrm{N}$, so $e_F = 1.0 - 0.80 = 0.20\,\mathrm{N} > 0$, signaling the controller to increase indentation under this sign convention. More generally, compliant impedance control shapes the dynamic relation between contact force and position deviation $(x - x_d)$:

$$
F_{\mathrm{ext}} = M_d(\ddot{x} - \ddot{x}_d) + B_d(\dot{x} - \dot{x}_d) + K_d(x - x_d),
$$

while admittance control maps measured force into a compliant motion correction. A force sensor, a controller, and a model of the contact dynamics are needed; commanding a target force alone does not guarantee that contact remains stable or bounded.

Hybrid position-force control assigns orthogonal task directions in a contact frame $\{C\}$ to different objectives using a diagonal selection matrix $S$ (entries $1$ along force-controlled normal axes and $0$ along position-controlled tangent axes):

$$
\mathbf{u}_C = S\,\mathbf{u}_{\mathrm{force}} + (I - S)\,\mathbf{u}_{\mathrm{pos}}, \qquad S(I - S) = \mathbf{0}.
$$

In a surface-following task, this regulates force along the constrained normal while tracking position along the unconstrained tangent. The contact frame must be aligned well enough that those axes match the real surface normal and tangent. A compliant tool or surface softens abrupt contact, but compliance alone does not ensure a bounded force or a stable feedback loop.

These calculations use a quasistatic, frictionless, linear spring. They omit inertia, impact and contact transients, friction, sensor noise and latency, actuator saturation, changing contact geometry, and force-loop stability. They cannot establish safe operation, hardware performance, or a validated force limit. MIT OCW 2.12's undergraduate calendar explicitly includes hybrid position-force control and compliance in lectures 12–13; this short synthetic treatment is a local comparator-informed primer, not a reconstruction of that course.

## Monitor limits and define recovery

Execution should compare observations with declared operating bounds and define explicit transitions when sensing is lost, an actuator saturates, or the observed state leaves its permitted envelope:

$$
\begin{aligned}
|\mathbf{q}_{\mathrm{cmd}}(t) - \mathbf{q}_{\mathrm{meas}}(t)| &\le \mathbf{e}_{\max}, \\
|\boldsymbol{\tau}_{\mathrm{cmd}}(t)| &\le \boldsymbol{\tau}_{\max}, \\
c_{\mathrm{meas}}(t) - u_{\mathrm{margin}} &\ge c_{\mathrm{req}} > 0.
\end{aligned}
$$

A controlled stop, hold, or other safe response depends on the mechanism and risk analysis; this course's synthetic examples do not validate a protective function or safety-rated system. For laboratory automation, repeatability, contamination boundaries, and recovery after an interrupted protocol also need explicit treatment rather than an assumption that retrying is always harmless.

Before interpreting a run, record the planned path, timing, frame assumptions, sensor source, uncertainty, and actuator limits. Compare the measured trajectory with the planned one, report residuals with units, and separate observed deviation from a possible cause. These practices improve a model-based diagnosis but do not establish that a real robot is calibrated, collision-free, or safe to operate.

The scalar update and examples are constructed for instruction. They specify no hardware, biological interaction, operating envelope, or validated recovery procedure.
