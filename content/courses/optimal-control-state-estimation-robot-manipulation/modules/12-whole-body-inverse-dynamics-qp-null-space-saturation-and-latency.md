# Whole-Body Inverse-Dynamics QP, Null-Space Projection, Actuator Torque Saturation & Sampled-Data Latency

## Learning aims

Modern redundant manipulators (7-DOF arms, dual-arm benches, and mobile manipulators) rarely pursue a single isolated objective: simultaneously they must track a 6D end-effector pose or contact wrench, maintain a comfortable elbow posture away from joint limits, keep every contact force strictly inside its Coulomb friction cone, stay beneath continuous motor torque caps $|\tau_i| \le \tau_{i,\max}$, and execute the entire optimization cleanly inside a $1\text{–}5\ \mathrm{ms}$ real-time control loop!

This module unifies rigid-body dynamics (Lesson 9), compliant interaction (Lesson 10), and friction-cone contact (Lesson 11) inside the architecture powering modern robotic control stacks: **Whole-Body Inverse-Dynamics Quadratic Programming (WBC-QP)**. We derive Khatib's **dynamically consistent null-space torque projector** $N^\top$ (contrasting strict hierarchical task decoupling against soft weighted QP compromises), prove why constrained QP torque redistribution dominates naive per-joint clipping under saturation (alongside **integrator anti-windup**), and quantify exact **sampled-data zero-order-hold plus compute-latency phase-margin erosion** $\Delta\phi = \omega_c (T_s / 2 + \tau_{\mathrm{comp}})$ that caps real-time controller bandwidth.

## Whole-body inverse-dynamics QP formulation

Given live joint state $(q, \dot{q})$, a Whole-Body Inverse-Dynamics QP solves simultaneously for optimal joint accelerations $\ddot{q}$, actuator torques $\tau$, and contact forces $f_c$ at every control tick:

$$
\min_{\ddot{q},\, \tau,\, f_c} \; \sum_{k} w_k \bigl\|J_k \ddot{q} + \dot{J}_k \dot{q} - \ddot{x}_{k,\mathrm{des}}\bigr\|_2^2 + w_{\mathrm{reg}} \|\tau\|_2^2,
$$

subject to exact linear multi-body equations of motion, hard actuator torque limits, and linearized polyhedral friction cones:

$$
M(q)\,\ddot{q} + C(q, \dot{q})\,\dot{q} + g(q) = S_a^\top \tau + J_c(q)^\top f_c, \qquad \tau_{\min} \le \tau \le \tau_{\max}, \qquad A_f\,f_c \le 0.
$$

Because $M(q)$, $J_k(q)$, and $J_c(q)$ are evaluated at the current measured configuration $q$, every constraint is **strictly linear** in the decision vector $[\ddot{q};\, \tau;\, f_c]$ and the objective is convex quadratic—yielding a single compact QP solvable in sub-millisecond to few-millisecond RTOS budgets!

## Derivation: dynamically consistent null-space projection, QP saturation handling, and sampled-data latency

### 1. Dynamically consistent null-space torque projection versus weighted QPs

Suppose a redundant manipulator ($n > m$) executes a primary operational-space task $\dot{x} = J(q) \dot{q}$ alongside a secondary posture-keeping torque $\tau_0$. If we project $\tau_0$ through a matrix $N^\top$ and apply $\tau = J^\top F + N^\top \tau_0$, what condition guarantees that secondary posture torque $N^\top \tau_0$ generates **identically zero primary-task acceleration**? Substituting $\tau_{\mathrm{null}} = N^\top \tau_0$ into $\ddot{x} = J M^{-1} \tau + \dots$ requires:

$$
J\,M^{-1}\,N^\top = 0.
$$

Notice immediately that the unweighted geometric Moore–Penrose projector $I - J^\top (J J^\top)^{-1} J$ **fails** that condition whenever $M(q)$ is non-isotropic, leaking posture torques straight into end-effector accelerations through off-diagonal inertial coupling! Defining Khatib's **dynamically consistent generalized inverse** $\bar{J}$ and **dynamically consistent null-space projector** $N^\top$:

$$
\bar{J} \equiv M^{-1} J^\top \Lambda(q) = M^{-1} J^\top \bigl(J M^{-1} J^\top\bigr)^{-1}, \qquad N^\top \equiv I - J^\top \bar{J}^\top = I - J^\top \Lambda(q) J M^{-1},
$$

satisfies $J M^{-1} N^\top = J M^{-1} - (J M^{-1} J^\top)(J M^{-1} J^\top)^{-1} J M^{-1} = 0$ **identically**!

When instead a single-stage **weighted WBC-QP** balances a high-priority task ($w_1, a_1$) against a secondary task ($w_2, a_2$) along a coupled scalar axis by minimizing $w_1 (a - a_1)^2 + w_2 (a - a_2)^2$, setting the derivative to zero gives the weighted compromise:

$$
a^* = \frac{w_1 a_1 + w_2 a_2}{w_1 + w_2}.
$$

Even with a $9:1$ weight ratio ($w_1 = 90, w_2 = 10$), soft weighting allows $10\%$ primary-task leakage—illustrating the exact speed-versus-strict-hierarchy trade-off between single weighted QPs and cascaded hierarchical QPs!

### 2. Actuator torque saturation, QP redistribution, and anti-windup

For a joint carrying gravity/external load $\tau_{\mathrm{ext}}$ plus contact moment $L_{\mathrm{arm}} F_{\mathrm{ss}}$ against continuous QDD torque rating $\tau_{\max}$, define **actuator torque utilization**:

$$
\tau_{\mathrm{req}} = \tau_{\mathrm{ext}} + L_{\mathrm{arm}}\,F_{\mathrm{ss}}, \qquad u_\tau = 100\,\frac{\tau_{\mathrm{req}}}{\tau_{\max}}.
$$

When a single joint hits $100\%$ saturation ($|\tau_i| > \tau_{i,\max}$), naive post-hoc per-joint clipping ($\tau_i \leftarrow \mathrm{clip}(\tau_i, \pm \tau_{i,\max})$) rotates the net end-effector force vector away from the desired task direction and can accidentally push a fingertip outside its Coulomb friction cone! A constrained WBC-QP instead redistributes torque coherently across redundant joints inside $|\tau| \le \tau_{\max}$ while maintaining friction-cone feasibility. Simultaneously, any outer integral error term must include **conditional clamping or back-calculation anti-windup** so accumulated error during saturation does not launch a violent overshoot when torque un-clips.

### 3. Sampled-data zero-order-hold and compute-latency phase erosion

Every digital feedback loop running at sampling period $T_s$ experiences two unavoidable time delays before actuator torque changes physically:
1. **Zero-order-hold (ZOH) half-sample delay:** Holding each command constant over $[k T_s, (k+1) T_s]$ has frequency response $(1 - e^{-j\omega T_s}) / (j\omega T_s)$, contributing exact phase lag $-\omega T_s / 2$ (equivalent to pure delay $T_s / 2$);
2. **Compute and bus transport latency $\tau_{\mathrm{comp}}$:** Sensor ADC readout, Kalman update, QP solve time $t_{\mathrm{qp}}$, and CAN-FD/EtherCAT frame propagation add pure delay $e^{-j\omega \tau_{\mathrm{comp}}}$.

Total effective loop delay is therefore $\tau_{\mathrm{eff}} = T_s / 2 + \tau_{\mathrm{comp}}$, eroding nominal continuous-time phase margin $\mathrm{PM}_0$ linearly with crossover frequency $\omega_c$:

$$
\tau_{\mathrm{eff}} = \frac{T_s}{2} + \tau_{\mathrm{comp}}, \qquad \Delta\phi_{\mathrm{delay}} = \omega_c\,\tau_{\mathrm{eff}}, \qquad \mathrm{PM}_{\mathrm{eff}} = \mathrm{PM}_0 - \omega_c\,\tau_{\mathrm{eff}}.
$$

Notice the sharp engineering constraint: pushing crossover $\omega_c$ higher makes the controller *more* vulnerable to every microsecond of QP solve jitter! Enforcing a minimum phase-margin floor $\mathrm{PM}_{\min}$ directly bounds maximum tolerable compute latency:

$$
\tau_{\mathrm{comp},\max} = \frac{\mathrm{PM}_0 - \mathrm{PM}_{\min}}{\omega_c} - \frac{T_s}{2}.
$$

## Fully worked example

Verify five whole-body QP, saturation, and latency calculations matching our Module 12 practice bank:

1. **Sampled-data effective phase margin ($\mathrm{PM}_0 = 1.05\ \mathrm{rad}$, $\omega_c = 25.0\ \mathrm{rad/s}$, $T_s = 4.00\ \mathrm{ms}$, $\tau_{\mathrm{comp}} = 4.00\ \mathrm{ms}$):**
   Total effective delay is $\tau_{\mathrm{eff}} = 2.00 + 4.00 = 6.00\ \mathrm{ms}$ ($0.00600\ \mathrm{s}$), eroding $\Delta\phi = 25.0(0.00600) = 0.150\ \mathrm{rad}$:
   $$
   \mathrm{PM}_{\mathrm{eff}} = 1.05 - 0.150 = 0.900\ \mathrm{rad}.
   $$
   (With $\omega_c = 30.0\ \mathrm{rad/s}$, $T_s = 6.00\ \mathrm{ms}$, $\tau_{\mathrm{comp}} = 7.00\ \mathrm{ms}$, $\tau_{\mathrm{eff}} = 10.0\ \mathrm{ms}$ drops $\mathrm{PM}_{\mathrm{eff}}$ to $0.750\ \mathrm{rad}$. Across $\tau_{\mathrm{eff}} \in \{5.0, 15.0, 25.0\}\ \mathrm{ms}$ at $\mathrm{PM}_0 = 1.00\ \mathrm{rad}$, $\omega_c = 20.0\ \mathrm{rad/s}$, $\mathrm{PM}_{\mathrm{eff}}$ traces the exact line $0.90,\; 0.70,\; 0.50\ \mathrm{rad}$.)

2. **Maximum tolerable compute latency ($\mathrm{PM}_0 = 1.05\ \mathrm{rad}$, $\mathrm{PM}_{\min} = 0.700\ \mathrm{rad}$, $\omega_c = 25.0\ \mathrm{rad/s}$, $T_s = 4.00\ \mathrm{ms}$):**
   $$
   \tau_{\mathrm{eff},\max} = \frac{1.05 - 0.700}{25.0} = 0.0140\ \mathrm{s} = 14.0\ \mathrm{ms} \implies \tau_{\mathrm{comp},\max} = 14.0 - 2.00 = 12.0\ \mathrm{ms}.
   $$

3. **Dynamically consistent null-space torque projection ($M = I_2$, $J = [1, 1]$, $N^\top = [[0.50, -0.50], [-0.50, 0.50]]$, $\tau_0 = [4.00, 0.00]^\top\ \mathrm{N\cdot m}$):**
   $$
   \tau_{\mathrm{null}} = N^\top \tau_0 = \begin{bmatrix} 2.00 \\ -2.00 \end{bmatrix}\ \mathrm{N\cdot m} \implies (\tau_{\mathrm{null}})_1 = 2.00\ \mathrm{N\cdot m}, \quad J M^{-1} \tau_{\mathrm{null}} = 0.
   $$

4. **Weighted WBC-QP compromise ($w_1 = 90.0$, $a_1 = 4.00\ \mathrm{m/s^2}$, $w_2 = 10.0$, $a_2 = 0.00\ \mathrm{m/s^2}$):**
   $$
   a^* = \frac{90.0(4.00) + 10.0(0.00)}{90.0 + 10.0} = 3.60\ \mathrm{m/s^2}.
   $$

5. **Joint torque utilization ($\tau_g = 2.40\ \mathrm{N\cdot m}$, $L_{\mathrm{arm}} = 0.300\ \mathrm{m}$, $F = 12.0\ \mathrm{N}$, $\tau_{\max} = 8.00\ \mathrm{N\cdot m}$):**
   $$
   \tau_{\mathrm{req}} = 2.40 + (0.300)(12.0) = 6.00\ \mathrm{N\cdot m} \implies u_\tau = 100\,\frac{6.00}{8.00} = 75.0\%.
   $$

## Regimes and model breakdown

Three runtime hazards bound whole-body QP deployment:
- **QP active-set jitter:** Worst-case solve time jumps when multiple torque and friction-cone constraints activate simultaneously; hard real-time budgets must size $\tau_{\mathrm{comp}}$ against $99.9\text{th}$-percentile solve latency rather than average runtime!
- **Conflicting infeasible hard constraints:** Combining hard workspace acceleration bounds with tight torque caps can make the QP infeasible; practical WBC-QPs keep dynamics, torque caps, and friction cones hard while putting task accelerations in the quadratic objective.
- **Unmodeled actuator current-loop dynamics:** Treating motor torque $\tau$ as instantaneous ignores inner electrical $L/R$ current-loop lag ($\sim 0.3\text{–}1\ \mathrm{ms}$) that adds on top of $\tau_{\mathrm{eff}}$.

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
