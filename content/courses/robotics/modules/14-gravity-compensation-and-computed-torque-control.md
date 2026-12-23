# Model-based joint control: gravity compensation and computed torque

The [mass-matrix lesson](10-mass-matrix-gravity-and-energy-ledgers.md) built the dynamic equation $\boldsymbol{\tau} = M(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{h}(\mathbf{q}, \dot{\mathbf{q}}) + \mathbf{G}(\mathbf{q})$ for a two-link arm in a vertical plane, and the [motor-envelope lesson](11-motor-envelope-backlash-and-sampled-feedback.md) tuned PD feedback for a single joint with no gravity. This lesson joins the two. It asks what PD feedback alone does to a two-link arm under gravity, how a gravity model removes the resulting sag, and how the full dynamic model makes each joint's error obey the same linear equation in every posture. That last scheme is **computed-torque control**. Each step relies on a dynamic model, so the lesson also traces what a modeling error does. The arm, masses, and gains are synthetic teaching values.

The undergraduate [MIT OCW 2.12 Introduction to Robotics (Fall 2005) syllabus](https://ocw.mit.edu/courses/2-12-introduction-to-robotics-fall-2005/pages/syllabus/) schedules computed-torque control (L19) directly after its two dynamics lectures (L17–L18). This lesson follows that placement within the local dynamics week. It uses 2.12 as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Predict the steady-state sag of a PD-controlled arm under gravity, and calculate the residual error left when the gravity model has the wrong mass.
2. Write the computed-torque law, explain why it makes each joint error obey a linear second-order equation independent of posture, choose its gains from a natural frequency and damping ratio, and calculate the feedforward torque at a trajectory point.
3. Trace how model error, torque limits and sampling break the ideal cancellation, and compare fixed-gain PD with computed torque.

## The model

Use the vertical-plane arm from the mass-matrix lesson: massless links $L_1 = 0.30\,\mathrm{m}$ and $L_2 = 0.20\,\mathrm{m}$, elbow point mass $m_1 = 1\,\mathrm{kg}$, tool point mass $m_2 = 0.5\,\mathrm{kg}$, and $g = 9.81\,\mathrm{m/s^2}$. Shoulder angle $q_1$ is measured from horizontal and elbow angle $q_2$ relative to link $1$. At $\mathbf{q} = (0, 90^\circ)$ the first link is horizontal and the second points straight up:

$$
\begin{aligned}
\mathbf{G}(\mathbf{q}) &=
\begin{bmatrix}
(m_1 + m_2)g L_1 \cos q_1 + m_2 g L_2 \cos(q_1 + q_2) \\
m_2 g L_2 \cos(q_1 + q_2)
\end{bmatrix}
\;\Longrightarrow\;
\mathbf{G}(0, 90^\circ) = \begin{bmatrix} 4.4145 \\ 0 \end{bmatrix}\,\mathrm{N\cdot m}, \\
M(0, 90^\circ) &=
\begin{bmatrix}
0.155 & 0.020 \\
0.020 & 0.020
\end{bmatrix}\,\mathrm{kg\cdot m^2}.
\end{aligned}
$$

Write the desired posture as $\mathbf{q}_d$ and the tracking error as $\mathbf{e} = \mathbf{q}_d - \mathbf{q}$.

## PD alone sags under gravity

Apply proportional–derivative torque feedback $\boldsymbol{\tau} = K_p \mathbf{e} - K_d \dot{\mathbf{q}}$ with diagonal torque gains $K_p = \operatorname{diag}(50, 20)\,\mathrm{N\cdot m/rad}$ toward the stationary target $\mathbf{q}_d = (0, 90^\circ)$. At static equilibrium ($\dot{\mathbf{q}} = \ddot{\mathbf{q}} = \mathbf{0}$), the derivative term vanishes and proportional stiffness alone must hold gravity:

$$
\begin{aligned}
K_p \mathbf{e} &= \mathbf{G}(\mathbf{q}_d - \mathbf{e}), \\
\text{First-order estimate:} &\quad e_1 \approx \frac{G_1(\mathbf{q}_d)}{K_{p,1}} = \frac{4.4145\,\mathrm{N\cdot m}}{50\,\mathrm{N\cdot m/rad}} = 0.0883\,\mathrm{rad} \approx 5.1^\circ, \\
\text{Exact nonlinear equilibrium:} &\quad \mathbf{e} \approx (0.0898,\, 0.0046)\,\mathrm{rad}.
\end{aligned}
$$

Because the shoulder droops below horizontal, the gravity vector changes slightly and link $2$ tilts slightly off vertical, inducing a small elbow sag ($e_2 \approx 0.0046\,\mathrm{rad}$) as well. Raising $K_p$ shrinks static sag inversely ($e \propto 1/K_p$) but never eliminates it, and large gains amplify disturbance torques and risk saturation. An integral term can remove steady error, but adds its own dynamics and requires an anti-windup policy, as noted in the motor-envelope lesson.

## Gravity compensation

Add a modeled gravity feedforward torque $\hat{\mathbf{G}}(\mathbf{q})$ (where hats mark model estimates):

$$
\begin{aligned}
\boldsymbol{\tau} &= K_p \mathbf{e} - K_d \dot{\mathbf{q}} + \hat{\mathbf{G}}(\mathbf{q}), \\
\text{At static equilibrium } (\dot{\mathbf{q}} = \ddot{\mathbf{q}} = \mathbf{0}): &\quad
K_p \mathbf{e} = \mathbf{G}(\mathbf{q}) - \hat{\mathbf{G}}(\mathbf{q}) \equiv \Delta\mathbf{G}(\mathbf{q}).
\end{aligned}
$$

If $\hat{\mathbf{G}} = \mathbf{G}$ exactly, then $K_p\mathbf{e} = \mathbf{0} \implies \mathbf{e} = \mathbf{0}$, leaving the PD gains free to shape transient response rather than fight gravity.

**Wrong mass.** Suppose the true tool mass is $m_2 = 0.6\,\mathrm{kg}$ while the model assumes $\hat{m}_2 = 0.5\,\mathrm{kg}$ ($\Delta m_2 = 0.1\,\mathrm{kg}$). Evaluating the uncompensated gravity mismatch and residual shoulder sag at $\mathbf{q}_d = (0, 90^\circ)$ gives

$$
\begin{aligned}
\Delta\mathbf{G}(\mathbf{q}) &= \Delta m_2\,g
\begin{bmatrix} L_1\cos q_1 + L_2\cos(q_1 + q_2) \\ L_2\cos(q_1 + q_2) \end{bmatrix}
= (0.1)(9.81)\begin{bmatrix} 0.30 \\ 0 \end{bmatrix}
= \begin{bmatrix} 0.2943 \\ 0 \end{bmatrix}\,\mathrm{N\cdot m}, \\
e_1 &\approx \frac{\Delta G_1}{K_{p,1}} = \frac{0.2943}{50} \approx 0.0059\,\mathrm{rad}.
\end{aligned}
$$

That residual sag is fifteen times smaller than without compensation, though still nonzero. Gravity compensation converts a large systematic gravity droop into a smaller error proportional to parameter mismatch.

## Fixed gains feel different in different postures

Even with exact gravity compensation, the shoulder's effective inertia $M_{11}(q_2) = m_1 L_1^2 + m_2(L_1^2 + L_2^2 + 2L_1 L_2 \cos q_2)$ changes markedly with elbow angle: $M_{11}(90^\circ) = 0.155\,\mathrm{kg\cdot m^2}$ when bent versus $M_{11}(0^\circ) = 0.215\,\mathrm{kg\cdot m^2}$ when straight. Locking the elbow with fixed shoulder gain $K_p = 15.5\,\mathrm{N\cdot m/rad}$ yields two distinct natural frequencies:

$$
\begin{aligned}
\omega_n(q_2 = 90^\circ) &= \sqrt{\frac{K_p}{M_{11}(90^\circ)}} = \sqrt{\frac{15.5}{0.155}} = \sqrt{100} = 10.0\,\mathrm{rad/s}, \\
\omega_n(q_2 = 0^\circ) &= \sqrt{\frac{K_p}{M_{11}(0^\circ)}} = \sqrt{\frac{15.5}{0.215}} \approx 8.49\,\mathrm{rad/s}.
\end{aligned}
$$

The natural frequency drops from **10.0 rad/s** in the bent posture to **8.49 rad/s** when straight, while the off-diagonal coupling $M_{12}(q_2)$ simultaneously transfers shoulder acceleration disturbances into the elbow. Fixed-gain PD tuned at one posture becomes slower, differently damped, and more strongly coupled in another.

## Computed torque

Computed-torque control uses inverse dynamics in an inner nonlinear feedback linearization loop to cancel configuration-dependent inertia, velocity products, and gravity:

$$
\boldsymbol{\tau} = \hat{M}(\mathbf{q})\Bigl(\ddot{\mathbf{q}}_d + K_d \dot{\mathbf{e}} + K_p \mathbf{e}\Bigr) + \hat{\mathbf{h}}(\mathbf{q}, \dot{\mathbf{q}}) + \hat{\mathbf{G}}(\mathbf{q}).
$$

Substituting this torque law into the plant equation $M\ddot{\mathbf{q}} + \mathbf{h} + \mathbf{G} = \boldsymbol{\tau}$ when the model is exact ($\hat{M} = M$, $\hat{\mathbf{h}} = \mathbf{h}$, $\hat{\mathbf{G}} = \mathbf{G}$) cancels $\mathbf{h}$ and $\mathbf{G}$ and divides out the positive-definite matrix $M(\mathbf{q})$:

$$
\begin{aligned}
M(\mathbf{q})\bigl(\ddot{\mathbf{q}}_d - \ddot{\mathbf{q}} + K_d \dot{\mathbf{e}} + K_p \mathbf{e}\bigr) &= \mathbf{0} \\
\implies \ddot{\mathbf{e}} + K_d \dot{\mathbf{e}} + K_p \mathbf{e} &= \mathbf{0}.
\end{aligned}
$$

Every joint now obeys an identical, decoupled, posture-independent linear second-order error ODE! Crucially, here $K_p$ and $K_d$ are **acceleration gains** with units $\mathrm{s^{-2}}$ and $\mathrm{s^{-1}}$, not torque gains ($\mathrm{N\cdot m/rad}$). Choosing diagonal gains from desired natural frequency $\omega_n$ and damping ratio $\zeta$:

$$
K_p = \omega_n^2\,I, \qquad K_d = 2\zeta\omega_n\,I \qquad
\Bigl(\omega_n = 10\,\mathrm{rad/s},\; \zeta = 1 \implies K_p = 100\,\mathrm{s^{-2}},\; K_d = 20\,\mathrm{s^{-1}}\Bigr).
$$

**Feedforward at a trajectory point.** Along a planned trajectory passing through $\mathbf{q} = (0, 90^\circ)$ with $\dot{\mathbf{q}} = (1, 2)^\top\,\mathrm{rad/s}$, $\ddot{\mathbf{q}}_d = (1, 0)^\top\,\mathrm{rad/s^2}$, and zero tracking error ($\mathbf{e} = \dot{\mathbf{e}} = \mathbf{0}$), the law reduces to pure inverse-dynamics feedforward $\boldsymbol{\tau} = M\ddot{\mathbf{q}}_d + \mathbf{h} + \mathbf{G}$:

$$
\begin{aligned}
\mathbf{h}(0, 90^\circ; 1, 2) &=
\begin{bmatrix} -m_2 L_1 L_2 \sin 90^\circ\,(2\dot{q}_1\dot{q}_2 + \dot{q}_2^2) \\ +m_2 L_1 L_2 \sin 90^\circ\,\dot{q}_1^2 \end{bmatrix}
= \begin{bmatrix} -(0.03)(4 + 4) \\ +(0.03)(1) \end{bmatrix}
= \begin{bmatrix} -0.24 \\ 0.03 \end{bmatrix}\,\mathrm{N\cdot m}, \\
M\ddot{\mathbf{q}}_d &=
\begin{bmatrix} 0.155 & 0.020 \\ 0.020 & 0.020 \end{bmatrix}
\begin{bmatrix} 1 \\ 0 \end{bmatrix}
= \begin{bmatrix} 0.155 \\ 0.020 \end{bmatrix}\,\mathrm{N\cdot m}, \\
\boldsymbol{\tau} &= M\ddot{\mathbf{q}}_d + \mathbf{h} + \mathbf{G}
= \begin{bmatrix} 0.155 - 0.24 + 4.4145 \\ 0.020 + 0.03 + 0 \end{bmatrix}
= \begin{bmatrix} 4.3295 \\ 0.050 \end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

Gravity dominates the shoulder, yet the velocity-product term subtracts $0.24\,\mathrm{N\cdot m}$—larger in magnitude than the $0.155\,\mathrm{N\cdot m}$ inertial term. Omitting $\mathbf{h}$ would over-drive the shoulder by $0.24\,\mathrm{N\cdot m}$.

## What breaks the cancellation

- **Model error.** When $\hat{M}, \hat{\mathbf{h}}, \hat{\mathbf{G}}$ differ from the true plant, static equilibrium with the $0.6\,\mathrm{kg}$ tool satisfies $\hat{M}K_p\mathbf{e} = \Delta\mathbf{G}$, giving

$$
\mathbf{e} = \frac{1}{K_p}\,\hat{M}^{-1}\Delta\mathbf{G}.
$$

With $K_p = 100\,\mathrm{s^{-2}}$, this yields about **0.022 rad** at the shoulder and an error of similar size and opposite sign at the elbow. The elbow develops a steady error even though $\Delta G_2 = 0$, because the off-diagonal entries of $\hat{M}^{-1}$ couple the joints. In computed torque, model mismatch enters as a coupled disturbance that the outer loop must reject.
- **Torque limits.** Exact cancellation requires delivering $\boldsymbol{\tau}$ without clipping. If $\boldsymbol{\tau}_{\mathrm{deliv}} = \operatorname{sat}(\boldsymbol{\tau}, \boldsymbol{\tau}_{\max}) \neq \boldsymbol{\tau}$, an uncancelled residual $M^{-1}(\boldsymbol{\tau}_{\mathrm{deliv}} - \boldsymbol{\tau})$ breaks both linearity and joint decoupling.
- **Sampling and delay.** Discrete-time measurement of $\mathbf{q}$ and noisy differenced $\dot{\mathbf{q}}$ introduce phase lag that erodes damping, just as in the single-joint case.
- **Unmodeled effects.** Friction, gear compliance, motor electrical dynamics, and payload shifts remain absent from $\hat{M}, \hat{\mathbf{h}}, \hat{\mathbf{G}}$ unless explicitly modeled and identified.

## Common mistakes

- Expecting pure PD to settle with zero error under gravity; proportional feedback requires nonzero sag to generate holding torque.
- Confusing PD torque gains ($\mathrm{N\cdot m/rad}$) with computed-torque acceleration gains ($\mathrm{s^{-2}}$).
- Dropping the Coriolis/centrifugal term $\mathbf{h}$ during fast coordinated motion.
- Assuming gravity compensation eliminates error when payload mass is uncertain.
- Assuming computed torque stays decoupled after model mismatch or actuator saturation.
- Tuning fixed PD gains in a single posture and assuming identical natural frequency and damping across the workspace.

## Worked example

**Problem.** The arm holds $\mathbf{q}_d = (0, 90^\circ)$ under PD control with $K_p = \operatorname{diag}(50, 20)\,\mathrm{N\cdot m/rad}$ and no gravity model. The designer compares adding gravity compensation against switching to computed torque with $\omega_n = 10\,\mathrm{rad/s}$ and $\zeta = 1$. The tool's true mass is $m_2 = 0.6\,\mathrm{kg}$ while the model assumes $\hat{m}_2 = 0.5\,\mathrm{kg}$. Compare the steady errors.

**Step 1: PD alone.** With total shoulder mass $m_1 + m_2 = 1.6\,\mathrm{kg}$, the true gravity torque and linearized shoulder sag are

$$
G_{1,\mathrm{true}} = 1.6 \times 9.81 \times 0.30 = 4.709\,\mathrm{N\cdot m}, \qquad
e_{1,\mathrm{PD}} \approx \frac{4.709}{50} \approx 0.094\,\mathrm{rad}.
$$

**Step 2: PD with gravity compensation.** Only the unmodeled mass difference $\Delta G_1 = 0.2943\,\mathrm{N\cdot m}$ remains:

$$
e_{1,\mathrm{PD+G}} \approx \frac{\Delta G_1}{K_{p,1}} = \frac{0.2943}{50} \approx 0.0059\,\mathrm{rad}.
$$

**Step 3: Computed torque.** With $K_p = 100\,\mathrm{s^{-2}}$ and $\det\hat{M} = (0.155)(0.020) - (0.020)^2 = 0.0027$, inverting $\hat{M}$ gives the coupled steady error at the target posture:

$$
\begin{aligned}
\hat{M}^{-1} &= \frac{1}{0.0027}
\begin{bmatrix} 0.020 & -0.020 \\ -0.020 & 0.155 \end{bmatrix}, \\
\mathbf{e}_{\mathrm{CT}} &= \frac{1}{100}\,\hat{M}^{-1}\Delta\mathbf{G}
= \frac{1}{0.27}
\begin{bmatrix} 0.020 & -0.020 \\ -0.020 & 0.155 \end{bmatrix}
\begin{bmatrix} 0.2943 \\ 0 \end{bmatrix}
= \begin{bmatrix} +0.0218 \\ -0.0218 \end{bmatrix}\,\mathrm{rad}.
\end{aligned}
$$

**Step 4: Interpret.** Computed torque exhibits larger static sag here than gravity-compensated PD because its effective static torque stiffness at the shoulder is $\hat{M}_{11}K_p = (0.155)(100) = 15.5\,\mathrm{N\cdot m/rad}$, well below the PD design's $50\,\mathrm{N\cdot m/rad}$. Computed torque's strength is posture-independent, decoupled transient dynamics—not automatic payload-error immunity. Payload identification, a higher $K_p$ within actuator torque limits, or a bounded outer integral term addresses steady mismatch.

## Limits of this lesson

All masses, lengths, and gains are synthetic, and the arm is an idealized point-mass model without friction, motor dynamics, or structural flexibility. The analysis assumes continuous-time control, exact state measurement, and unsaturated actuators except where noted. Lyapunov stability proofs for PD with gravity compensation, adaptive and robust computed torque, and operational-space control are not developed. Nothing here is a controller setting or safety assessment for any real robot, and no human-interaction or safety-rated function is addressed. Original instruction has substantial AI assistance, and the course stays partial, unreviewed, and formative-only.
