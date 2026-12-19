# Model-Based Motion Control: PD+Gravity and Computed-Torque Feedback Linearization

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Setpoint Regulation: PD Gravity Droop vs. PD + Gravity Compensation

Controlling the nonlinear coupled manipulator $M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q) = \tau$ toward a fixed desired angle $q_d$ with pure proportional–derivative feedback $\tau = K_p e - K_d \dot{q}$ (tracking error $e = q_d - q$, symmetric positive-definite gains $K_p, K_d \succ 0$) leaves a permanent static droop at equilibrium ($\dot{q} = \ddot{q} = 0$):

$$K_p e_{\text{ss}} = g(q_{\text{eq}}) \quad \Longrightarrow \quad e_{\text{ss}} = K_p^{-1} g(q_{\text{eq}}).$$

Adding an integral term (PID) eliminates steady error only by eroding phase margin and inviting integrator windup under actuator saturation or unexpected wall contact. By contrast, **PD + feedforward gravity compensation** $\tau = K_p e - K_d \dot{q} + g(q)$ cancels static loading directly. Define the physical energy Lyapunov candidate $V(e, \dot{q}) = \frac{1}{2}\dot{q}^T M(q)\dot{q} + \frac{1}{2}e^T K_p e > 0$ (strictly positive for $(e, \dot{q}) \neq (0, 0)$). Differentiating along closed-loop trajectories ($\dot{e} = -\dot{q}$) and applying Christoffel skew-symmetry $\dot{q}^T(\dot{M} - 2C)\dot{q} = 0$ yields:

$$\dot{V} = \dot{q}^T\bigl(\tau - C\dot{q} - g\bigr) + \frac{1}{2}\dot{q}^T \dot{M}\dot{q} - \dot{q}^T K_p e = \dot{q}^T\bigl(K_p e - K_d \dot{q}\bigr) - \dot{q}^T K_p e = -\dot{q}^T K_d \dot{q} \le 0.$$

Because $\dot{V} = 0$ implies $\dot{q} \equiv 0 \implies \ddot{q} \equiv 0 \implies M(q)\ddot{q} = K_p e = 0 \implies e = 0$, LaSalle's invariance principle guarantees global asymptotic setpoint convergence for ANY positive-definite $(K_p, K_d)$ without knowing $M(q)$ or $C(q, \dot{q})$!

## 2. First-Principles Derivation

### 2.1 Computed-Torque Inverse-Dynamics Feedback Linearization

For fast trajectory tracking $\bigl(q_d(t), \dot{q}_d(t), \ddot{q}_d(t)\bigr)$, fixed-gain PD + gravity suffers time-varying bandwidth as $M(q)$ changes across the workspace and lags behind $\ddot{q}_d$ and Coriolis torques. **Computed-torque control** partitions actuation into a nonlinear inverse-dynamics inner loop and a linear PD outer loop (note: literature uses $K_d$ or $K_v$ interchangeably for the derivative gain matrix):

$$\tau = \hat{M}(q)\left(\ddot{q}_d + K_d \dot{e} + K_p e\right) + \hat{C}(q, \dot{q})\,\dot{q} + \hat{g}(q), \qquad e = q_d - q, \quad \dot{e} = \dot{q}_d - \dot{q}.$$

Substitute $\tau$ into the rigid manipulator plant $M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q) = \tau$. Assuming exact model cancellation ($\hat{M} = M$, $\hat{C} = C$, $\hat{g} = g$), the Coriolis and gravity terms cancel identically:

$$M(q)\,\ddot{q} = M(q)\left(\ddot{q}_d + K_d \dot{e} + K_p e\right) \quad \Longrightarrow \quad M(q)\left(\ddot{q}_d - \ddot{q} + K_d \dot{e} + K_p e\right) = 0.$$

Because $M(q)$ is strictly positive definite and hence globally invertible everywhere, left-multiplying by $M(q)^{-1}$ and substituting $\ddot{e} = \ddot{q}_d - \ddot{q}$ yields exact decoupled linear second-order error dynamics across all $n$ joints:

$$\ddot{e} + K_d \dot{e} + K_p e = 0.$$

Selecting diagonal outer-loop gains $K_p = \text{diag}(\omega_{n,i}^2)$ and $K_d = \text{diag}(2\zeta_i\omega_{n,i})$ assigns invariant closed-loop natural frequency $\omega_{n,i}$ and damping ratio $\zeta_i$ at every arm configuration—completely independent of link extension or coupling. Notice the critical role of feedforward $\hat{M}(q)\ddot{q}_d$: omitting it leaves a forcing term $\ddot{q}_d$ on the right-hand side, forcing tracking error $e$ to grow just to generate inertial acceleration torque.

### 2.2 Parametric Mismatch and Disturbance Sensitivity Derivation

In real hardware, payload mass changes, CAD inertia tolerances, and unmodeled friction guarantee $\hat{M} \neq M$, $\hat{C} \neq C$, and $\hat{g} \neq g$. Define parameter modeling errors $\tilde{M} = M - \hat{M}$, $\tilde{C} = C - \hat{C}$, and $\tilde{g} = g - \hat{g}$, and substitute $\ddot{q} = \ddot{q}_d - \ddot{e}$ directly into $M(\ddot{q}_d - \ddot{e}) + C\dot{q} + g = \hat{M}(\ddot{q}_d + K_d\dot{e} + K_p e) + \hat{C}\dot{q} + \hat{g}$:

$$M(q)\,\ddot{e} + \hat{M}(q)\left(K_d \dot{e} + K_p e\right) = \tilde{M}(q)\,\ddot{q}_d + \tilde{C}(q, \dot{q})\,\dot{q} + \tilde{g}(q).$$

Dividing through by true inertia $M(q)$ reveals **two distinct failure mechanisms** of imperfect feedback linearization:

$$\ddot{e} + \left(M^{-1}\hat{M}\right)K_d\,\dot{e} + \left(M^{-1}\hat{M}\right)K_p\,e = M^{-1}\bigl(\tilde{M}\ddot{q}_d + \tilde{C}\dot{q} + \tilde{g}\bigr) \equiv d(t).$$

1. **Additive feedforward disturbance $d(t)$:** Unmodeled gravity $\tilde{g} = g - \hat{g}$ reintroduces steady-state error $e_{\text{ss}} = (\hat{M} K_p)^{-1}\tilde{g}$ (if true payload is heavier than modeled, $\tilde{g} > 0 \implies e_{\text{ss}} > 0$, i.e., downward sag), while unmodeled inertia $\tilde{M}\ddot{q}_d$ injects acceleration-proportional lag.
2. **Multiplicative pole-shift ratio $\rho = \hat{M}/M$:** On a single axis (or scalar mode) with $\rho = \hat{M}/M > 0$ and nominal gains $K_p = \omega_n^2$, $K_d = 2\zeta\omega_n$, the homogeneous characteristic polynomial shifts to:
   $$s^2 + \left(\rho\cdot 2\zeta\omega_n\right) s + \left(\rho\,\omega_n^2\right) = 0 \quad \Longrightarrow \quad \omega_{n,\text{eff}} = \omega_n\sqrt{\rho}, \qquad \zeta_{\text{eff}} = \zeta\sqrt{\rho}.$$

Look closely at that square-root scaling: picking up an unmodeled heavy payload lowers $\rho = \hat{M}/M < 1$, which simultaneously slows loop bandwidth AND **reduces the damping ratio** by $\sqrt{\rho}$, pushing a nominally critically damped ($\zeta = 1$) joint into underdamped overshoot! Conversely, overestimating inertia ($\rho > 1$) raises loop gain proportionally to $\rho$, pushing crossover frequency toward unmodeled structural resonances and ZOH phase-lag instability. In multi-DOF arms where $M^{-1}\hat{M}$ is non-symmetric, severe off-diagonal mismatch can even destabilize eigenvalues despite diagonal $(K_p, K_d)$.

## 3. Quantitative Scaling & Regime Comparison

| Motion Controller | Model Information Required | Steady-State Gravity Error | Bandwidth Uniformity Across Workspace | Parametric Robustness |
| --- | --- | --- | --- | --- |
| Pure joint PD ($\tau = K_p e - K_d\dot{q}$) | None | $e_{\text{ss}} = K_p^{-1} g(q_{\text{eq}}) \neq 0$ | Varies strongly with $M(q)^{-1/2}$ | High; passive without model |
| Joint PID | None | Zero (at constant $q_d$) | Configuration-dependent | Windup risk; lower phase margin |
| PD + gravity ($\tau = K_p e - K_d\dot{q} + \hat{g}$) | Static gravity $\hat{g}(q)$ | Zero if $\hat{g} = g$ | Configuration-dependent $\omega_n(q)$ | Globally stable (LaSalle) for any $K_p, K_d \succ 0$ |
| Computed torque (exact model) | Full $(\hat{M}, \hat{C}, \hat{g})$ | Zero across trajectories | Exact invariant $(\omega_n, \zeta)$ everywhere | Fragile to large $\rho = \hat{M}/M$ mismatch |
| Passivity-based / Slotine–Li | Linear regressor $Y(q, \dot{q}, \dot{q}_r, \ddot{q}_r)\hat{\pi}$ | Zero (online adaptive) | Converges under payload changes | Exploits $\dot{M} - 2C$ skew-symmetry |

## 4. Worked Example: Gravity Droop, Computed-Torque Command, and Inertia-Mismatch Damping

1. **PD gravity droop:** A single joint with $K_p = 150\text{ N}\cdot\text{m/rad}$ holding $g(q_{\text{eq}}) = 12.0\text{ N}\cdot\text{m}$ without gravity compensation suffers static sag $e_{\text{ss}} = 12.0 / 150 = 0.0800\text{ rad}$ ($4.58^\circ$).
2. **Computed-torque gains and torque command:** For nominal $\omega_n = 15.0\text{ rad/s}$ and $\zeta = 1.0$, select $K_p = 15.0^2 = 225\text{ s}^{-2}$ and $K_d = K_v = 2(1.0)(15.0) = 30.0\text{ s}^{-1}$. On a 1-DOF link ($\hat{M} = 0.50\text{ kg}\cdot\text{m}^2$, $\hat{C}\dot{q} = 0.80\text{ N}\cdot\text{m}$, $\hat{g} = 6.00\text{ N}\cdot\text{m}$) with $\ddot{q}_d = 4.00\text{ rad/s}^2$, $e = 0.020\text{ rad}$, and $\dot{e} = -0.100\text{ rad/s}$:
   $$\tau = 0.50\bigl(4.00 + 30.0(-0.100) + 225(0.020)\bigr) + 0.80 + 6.00 = 0.50(5.50) + 6.80 = 9.55\text{ N}\cdot\text{m}.$$
3. **Parametric inertia mismatch:** Suppose a critically damped loop ($\zeta = 1.0$, $\omega_n = 16.0\text{ rad/s}$, $K_p = 256\text{ s}^{-2}$, $K_d = 32.0\text{ s}^{-1}$) assumes $\hat{M} = 0.50\text{ kg}\cdot\text{m}^2$, while an unmodeled payload increases true inertia to $M = 0.80\text{ kg}\cdot\text{m}^2$. The mismatch ratio is $\rho = 0.50 / 0.80 = 0.625$, shifting effective natural frequency to $\omega_{n,\text{eff}} = 16.0\sqrt{0.625} = 12.65\text{ rad/s}$ and effective damping ratio to $\zeta_{\text{eff}} = 1.0\sqrt{0.625} = 0.7906$ (introducing $\sim 1.7\%$ step overshoot where zero overshoot was designed).

## 5. Model Breakdown & Hardware Confounders

- **Torque saturation and voltage clipping:** Computed-torque cancellation assumes actuators can deliver arbitrary instantaneous torque; when $\tau$ hits motor current or bus-voltage ceilings, the inner loop stops canceling nonlinearities and large multi-axis coupling errors can trigger limit cycles.
- **Velocity noise through high $K_d$:** High desired $\omega_n$ scales $K_p \propto \omega_n^2$ and $K_d \propto \omega_n$, amplifying finite-difference encoder quantization noise (Module 8) directly into motor torque ripple and winding heat.
- **Unmodeled joint elasticity and scope boundary:** Flexible-joint manipulators (harmonic drives) add an extra resonant pole pair where link inertia decouples from motor inertia above the anti-resonance frequency, violating rigid feedback linearization. No physical robot safety certification or functional safety interlock is implied.
