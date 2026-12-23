# Actuators, gearing and sensing for a lab robot joint: torque budgets, resolution and failure limits

A robot joint that moves a pipette or a camera over a plate combines a motor, a gearbox, a position sensor, and a controller. Whether it works depends on quantitative budgets: can the motor, through its gears, hold and accelerate the load with margin; how finely can the sensor resolve joint angle; and what happens when something goes wrong? This lesson works through those budgets for a synthetic single joint and connects them to the design of a safe closed loop.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute output torque and speed through a gearbox with a stated efficiency, and the gravity torque a load imposes.
2. Calculate a torque margin and evaluate whether a joint can hold and move its load.
3. Calculate encoder resolution at the joint and at the tool, compare it with mechanical backlash, and design failure limits for the control loop.

## Gearing trades speed for torque

A gearbox with reduction ratio $N = \omega_{\mathrm{motor}} / \omega_{\mathrm{out}} > 1$ and forward efficiency $\eta \in (0, 1]$ multiplies torque and divides speed:

$$
\tau_{\mathrm{out}} = \eta N \tau_{\mathrm{motor}}, \qquad
\omega_{\mathrm{out}} = \frac{\omega_{\mathrm{motor}}}{N}, \qquad
P_{\mathrm{out}} = \tau_{\mathrm{out}}\omega_{\mathrm{out}} = \eta\,(\tau_{\mathrm{motor}}\omega_{\mathrm{motor}}) = \eta P_{\mathrm{in}}.
$$

**Synthetic joint:** a motor supplying $\tau_{\mathrm{motor}} = 0.05\,\mathrm{N\cdot m}$ continuous torque at $\omega_{\mathrm{motor}} = 3000\,\mathrm{rpm}$, coupled through a $50:1$ gearbox ($N = 50$) with efficiency $\eta = 0.8$, delivers:

$$
\begin{aligned}
\tau_{\mathrm{out}} &= (0.8)(50)(0.05\,\mathrm{N\cdot m}) = 2.0\,\mathrm{N\cdot m}, \\
\omega_{\mathrm{out}} &= \frac{3000\,\mathrm{rpm}}{50} = 60\,\mathrm{rpm} = 2\pi\,\mathrm{rad/s} \approx 6.28\,\mathrm{rad/s}, \\
P_{\mathrm{in}} &= (0.05\,\mathrm{N\cdot m})\!\left(\frac{3000 \times 2\pi}{60}\,\mathrm{rad/s}\right) \approx 15.71\,\mathrm{W}, \qquad
P_{\mathrm{out}} = (2.0)(2\pi) \approx 12.57\,\mathrm{W} = 0.8\,P_{\mathrm{in}}.
\end{aligned}
$$

Power is conserved apart from gear-mesh and bearing losses: the gearbox cannot increase both torque and speed.

## Torque budget

For a horizontal arm holding a tool of mass $m = 0.2\,\mathrm{kg}$ at lever arm $r = 30\,\mathrm{cm} = 0.30\,\mathrm{m}$ under $g = 9.81\,\mathrm{m/s^2}$, the worst-case static gravity torque occurs when the arm is horizontal ($\cos\theta = 1$):

$$
\begin{aligned}
\tau_g &= m g r = (0.2\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(0.30\,\mathrm{m}) = 0.5886\,\mathrm{N\cdot m} \approx 0.589\,\mathrm{N\cdot m}, \\
S_\tau &= \frac{\tau_{\mathrm{out}}}{\tau_g} = \frac{2.0\,\mathrm{N\cdot m}}{0.589\,\mathrm{N\cdot m}} \approx 3.4.
\end{aligned}
$$

The complete joint torque budget must cover static gravity, dynamic acceleration, friction that rises with temperature and wear, and the arm's own weight:

$$
\tau_{\mathrm{req}}(t) = \tau_g(\theta) + I_{\mathrm{eff}}\alpha(t) + \tau_{\mathrm{fric}} + \tau_{\mathrm{arm}}(\theta) \le \tau_{\mathrm{out}}.
$$

A common design practice is to require a static holding margin $S_\tau \ge 2$ under the worst static case and then verify peak and continuous dynamic cases; the exact margin is an application-specific engineering decision.

## Sensing position

An incremental encoder on the motor shaft with $C_{\mathrm{enc}} = 1024\,\mathrm{counts/rev}$ behind an $N = 50$ reduction produces $N C_{\mathrm{enc}} = 51{,}200\,\mathrm{counts/rev}$ at the output shaft. The resulting output angular quantization and linear arc spacing at tool radius $r = 0.30\,\mathrm{m}$ are

$$
\begin{aligned}
\Delta\theta_{\mathrm{enc}} &= \frac{360^\circ}{N C_{\mathrm{enc}}} = \frac{360^\circ}{51{,}200} \approx 0.00703^\circ, \\
\Delta\theta_{\mathrm{enc,rad}} &= \frac{2\pi\,\mathrm{rad}}{51{,}200} \approx 1.227 \times 10^{-4}\,\mathrm{rad}, \\
\Delta s_{\mathrm{enc}} &= r\,\Delta\theta_{\mathrm{enc,rad}} = (0.30\,\mathrm{m})(1.227 \times 10^{-4}\,\mathrm{rad}) \approx 3.68 \times 10^{-5}\,\mathrm{m} = 0.0368\,\mathrm{mm}.
\end{aligned}
$$

However, a motor-side encoder does not observe play downstream of the gears. **Backlash**, the clearance between mating gear teeth, allows the output shaft to move without turning the motor. A synthetic output backlash of $\theta_{\mathrm{backlash}} = 0.1^\circ$ maps to a tool-tip uncertainty of

$$
\begin{aligned}
\Delta s_{\mathrm{backlash}} &= r\,\theta_{\mathrm{backlash,rad}} = (0.30\,\mathrm{m})\!\left(0.1^\circ \times \frac{\pi}{180^\circ}\right) \approx 5.24 \times 10^{-4}\,\mathrm{m} \approx 0.52\,\mathrm{mm}, \\
\frac{\Delta s_{\mathrm{backlash}}}{\Delta s_{\mathrm{enc}}} &= \frac{0.1^\circ}{0.00703^\circ} \approx 14.2 \approx 14.
\end{aligned}
$$

Backlash is about $14$ times larger than the encoder quantization step, so fine motor-side resolution is not joint accuracy. Remedies include mounting a secondary output-side encoder, using preloaded or low-backlash gearing (such as harmonic or cycloidal drives), and approaching precision targets consistently from the same direction so gear teeth stay loaded on one flank.

## Closing the loop safely

A position controller compares commanded angle $\theta_{\mathrm{cmd}}$ and measured angle $\theta_{\mathrm{meas}}$ and drives the motor to reduce tracking error $e = \theta_{\mathrm{cmd}} - \theta_{\mathrm{meas}}$. Explicit failure limits bound risk to people nearby, samples, and hardware, although limits alone do not constitute a validated safety system:

$$
\begin{aligned}
\text{Current (torque) limit:} &\quad |I(t)| \le I_{\max} \implies |\tau(t)| \le \tau_{\max}, \\
\text{Following-error limit:} &\quad |\theta_{\mathrm{cmd}}(t) - \theta_{\mathrm{meas}}(t)| \le e_{\max}, \\
\text{Soft position limits:} &\quad \theta_{\min} \le \theta_{\mathrm{cmd}}(t) \le \theta_{\max}, \\
\text{Sensor plausibility check:} &\quad \frac{|\theta_k - \theta_{k-1}|}{\Delta t} \le \omega_{\mathrm{phys,max}}.
\end{aligned}
$$

- **Current (torque) limit:** caps interaction force if the arm strikes an obstacle.
- **Following-error limit:** triggers a stop if measured position lags the command beyond $e_{\max}$, flagging collisions, stalls, or sensor faults.
- **Soft position limits:** prevent commands outside the reachable or permitted workspace range (see the kinematics lesson).
- **Sensor plausibility checks:** an encoder jump exceeding the physically achievable rate in one sample interval indicates a count slip, wrap error, or wiring fault.
- **Safe stop:** defines power-loss behavior (e.g., a spring-applied holding brake or non-back-drivable gearing) so a raised tool does not drop.

## Choosing the ratio

Because the motor rotor spins at $\omega_{\mathrm{motor}} = N\omega_{\mathrm{out}}$, equating kinetic energy $\tfrac{1}{2}I_m\omega_{\mathrm{motor}}^2 = \tfrac{1}{2}I_{\mathrm{refl}}\omega_{\mathrm{out}}^2$ shows that rotor inertia $I_m$ reflects to the joint output scaled by $N^2$:

$$
I_{\mathrm{eff}} = I_{\mathrm{load}} + N^2 I_m, \qquad
K_{\mathrm{joint}} = \frac{1}{2}\!\left(I_{\mathrm{load}} + N^2 I_m\right)\omega_{\mathrm{out}}^2.
$$

A higher reduction ratio $N$ provides more torque and finer nominal resolution at the output, but lowers top speed and multiplies reflected rotor inertia quadratically, slowing dynamic response and storing more kinetic energy during an impact. A lower ratio is faster and more back-drivable, which some collaborative robots use deliberately so a person can push the arm away. The appropriate ratio balances task speed, load torque, inertia matching, and hazard requirements together.

## Common mistakes

- Forgetting gearbox efficiency $\eta$, which overstates output torque.
- Sizing the motor for static gravity load only while ignoring acceleration torque $I_{\mathrm{eff}}\alpha$.
- Treating motor-side encoder resolution $\Delta s_{\mathrm{enc}}$ as tool accuracy despite gear backlash.
- Omitting a following-error limit, delaying collision or stall detection until damage occurs.

## Worked example

**Problem.** The $0.2\,\mathrm{kg}$ tool is replaced with a $0.6\,\mathrm{kg}$ gripper at the same radius $r = 0.30\,\mathrm{m}$. Does the joint still have a static torque margin of at least $2$?

**Step 1.** Compute the new horizontal gravity torque and torque margin:

$$
\begin{aligned}
\tau_{g,\mathrm{new}} &= m_{\mathrm{new}} g r = (0.6\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(0.30\,\mathrm{m}) = 1.7658\,\mathrm{N\cdot m} \approx 1.766\,\mathrm{N\cdot m}, \\
S_{\tau,\mathrm{new}} &= \frac{\tau_{\mathrm{out}}}{\tau_{g,\mathrm{new}}} = \frac{2.0\,\mathrm{N\cdot m}}{1.766\,\mathrm{N\cdot m}} \approx 1.13 < 2, \\
\tau_{\mathrm{avail}} &= \tau_{\mathrm{out}} - \tau_{g,\mathrm{new}} = 2.0 - 1.766 = 0.234\,\mathrm{N\cdot m}.
\end{aligned}
$$

**Step 2.** Because $S_{\tau,\mathrm{new}} = 1.13$ is barely above $1$, the joint can barely hold the gripper statically and retains only $0.234\,\mathrm{N\cdot m}$ for acceleration, arm weight, and friction—failing the $S_\tau \ge 2$ target.

**Step 3.** Engineering options include selecting a higher gear reduction (more torque, lower speed, larger $N^2 I_m$), choosing a higher-torque motor, mounting the gripper closer to the joint axis (reducing $r$), or counterbalancing the arm. Each option shifts speed, reflected inertia, cost, or reach, illustrating the actuator design trade-off.

## Limits of this lesson

All values are synthetic. Real joints require thermal duty-cycle limits, full dynamic models, and compliance with the safety requirements for the specific machine; this lesson covers first-pass budgets only.
