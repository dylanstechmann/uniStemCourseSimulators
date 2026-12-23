# Controller design and sampled implementation

## Learning objectives

1. Compare proportional, integral and derivative action, including the conditions under which integral action can remove a steady-state offset.
2. Explain how actuator saturation, sensor noise and digital sampling constrain an ideal controller model.

## A controller turns error into an action

A feedback controller receives an error $e(t) = r(t) - y(t)$ between a reference and a measured output, then calculates a command $u(t)$ for an actuator. The signs, units and limits of those signals depend on the chosen system. A common continuous-time parallel **PID** control law and its Laplace transfer function (for zero initial integral state) are

$$
\begin{aligned}
u(t) &= K_p\,e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d\,\frac{de(t)}{dt}, \\
C(s) &= \frac{U(s)}{E(s)} = K_p + \frac{K_i}{s} + K_d s = K_p\!\left(1 + \frac{1}{T_i s} + T_d s\right),
\end{aligned}
$$

where the standard time-constant parameters relate to the parallel gains by $T_i = K_p/K_i$ and $T_d = K_d/K_p$ (for $K_p \ne 0$). The proportional, integral and derivative terms use present, accumulated past, and instantaneous rate-of-change information from the error history. This formula is an ideal model: an actual actuator has finite range and rate, and software or electronics approximate the calculation. The [MIT OpenCourseWare feedback-control notes](https://ocw.mit.edu/courses/2-017j-design-of-electromechanical-robotic-systems-fall-2009/resources/mit2_017jf09_feedback/) are a link-only reference for PID action and integrator windup. A separate [MIT digital-control course](https://ocw.mit.edu/courses/2-171-analysis-and-design-of-digital-control-systems-fall-2006/) is a link-only reference for computation, sampling and implementation limits.

The units of each gain follow directly from dimensional consistency across the three summed terms in $u(t)$:

$$
[K_p] = \frac{[u]}{[e]}, \qquad [K_i] = \frac{[u]}{[e]\cdot\mathrm{time}}, \qquad [K_d] = \frac{[u]\cdot\mathrm{time}}{[e]}.
$$

If $e$ is measured in degrees and $u$ in volts, then $K_p$ has units $\mathrm{V}/\text{degree}$, $K_i$ has units $\mathrm{V}/(\text{degree}\cdot\text{time})$, and $K_d$ has units $\mathrm{V}\cdot\text{time}/\text{degree}$. Different error and actuator units produce different gain units. Treating $K_p$, $K_i$ and $K_d$ as interchangeable dimensionless numbers hides their distinct roles and time scales.

## Compare the three actions

Proportional action responds to the error that exists now:

$$
u_P(t) = K_p\,e(t).
$$

A larger proportional gain commands a larger change for the same error and can speed correction. However, when a constant load requires a nonzero equilibrium actuator command $u_{\mathrm{ss}} \ne 0$, a proportional-only controller requires a nonzero steady error $e_{\mathrm{ss}} = u_{\mathrm{ss}}/K_p$ to sustain it. Raising $K_p$ reduces that offset, but it can also increase overshoot, amplify measurement noise and use more actuator range. The direction of a gain change is not, by itself, a guarantee of a stable or acceptable response.

Integral action responds to accumulated error:

$$
u_I(t) = K_i \int_0^t e(\tau)\,d\tau \iff \frac{du_I(t)}{dt} = K_i\,e(t).
$$

If a constant error persists, $u_I(t)$ keeps ramping the command. In a stable, unsaturated closed loop with $K_i \ne 0$, equilibrium requires $\dot{u}_I = 0$ and therefore forces $e_{\mathrm{ss}} = 0$, while $u_I(\infty)$ holds whatever steady actuator command $u_{\mathrm{ss}}$ balances the constant load. Integral action also adds a pole at $s = 0$ (memory and $-90^\circ$ phase lag at low frequencies), which can increase overshoot or reduce phase margin. It is not an instant correction: the integral must accumulate, and the rest of the loop must be able to respond.

Derivative action responds to the error's rate of change:

$$
u_D(t) = K_d\,\frac{de(t)}{dt}, \qquad U_{D,\mathrm{filt}}(s) = -\frac{K_d s}{\tau_d s + 1}\,Y(s).
$$

Derivative action can anticipate an approaching error change and add phase lead and damping in some models. Because ideal differentiation $|K_d j\omega| = K_d \omega$ grows without bound with frequency, small high-frequency sensor fluctuations create large actuator spikes. Practical derivative action therefore uses a first-order low-pass filter (time constant $\tau_d > 0$, capping high-frequency gain at $K_d/\tau_d$) and often acts on $-y(t)$ rather than $e(t) = r(t) - y(t)$, avoiding an impulsive “derivative kick” when the setpoint jumps. Filtering the derivative also alters phase and response; it is not a free noise fix.

These terms are building blocks, not a list of settings. A proportional-only, PI, PD or PID controller can be appropriate for different models and goals. The later PI-tuning lesson calculates a specific controller law, crossover and tuning comparisons; this overview does not duplicate those derivations or recommend gains for a real process.

## Saturation can make the integral remember too much

An actuator cannot exceed its physical or configured limits $[u_{\min}, u_{\max}]$, so the plant actually receives the clipped command

$$
u_{\mathrm{applied}}(t) = \operatorname{sat}\bigl(u_{\mathrm{cmd}}(t)\bigr) = \min\!\Bigl(u_{\max},\,\max\bigl(u_{\min},\,u_{\mathrm{cmd}}(t)\bigr)\Bigr).
$$

If a heater command is capped at $u_{\max}$ while the measured output remains below its reference, the error stays positive even though the actuator cannot deliver more power. If the integral state $I(t)$ keeps integrating $e(t)$, its stored value grows large. After the error reverses sign or the command drops back inside the actuator range, the large stored integral keeps pushing in the old direction and produces a substantial overshoot. This phenomenon is **integrator windup**.

The preserved practice scenario describes a PI controller whose actuator saturates during a large setpoint step and asks why the output later overshoots. The likely cause is that the integral kept accumulating while the actuator could not respond. This is a model-level explanation; saturation alone does not identify every cause of overshoot in an actual system, which could also involve delay, plant dynamics, a changed load or incorrect feedback polarity.

**Anti-windup** methods coordinate the stored integral state with the actuator's achievable command. Two standard mechanisms are **conditional integration** (clamping) and **back-calculation** (tracking with time constant $T_t > 0$):

$$
\begin{aligned}
\text{Conditional integration:} &\quad \frac{dI}{dt} = \begin{cases} 0, & u_{\mathrm{cmd}} \neq u_{\mathrm{applied}} \text{ and } e\,(u_{\mathrm{cmd}} - u_{\mathrm{applied}}) > 0, \\ K_i\,e(t), & \text{otherwise}, \end{cases} \\
\text{Back-calculation:} &\quad \frac{dI}{dt} = K_i\,e(t) + \frac{1}{T_t}\bigl(u_{\mathrm{applied}}(t) - u_{\mathrm{cmd}}(t)\bigr).
\end{aligned}
$$

Conditional integration pauses accumulation whenever saturation is active and the error would drive the command deeper into the limit; back-calculation drives the integral back toward the feasible actuator range via the mismatch $u_{\mathrm{applied}} - u_{\mathrm{cmd}}$. Both methods require deliberate design around the actuator and signal units; neither makes the physical actuator limit disappear. A reset or clamp can also be appropriate in a specified controller, but its behavior must be considered at mode changes and startup.

## A digital controller acts at sample times

A digital controller samples a sensor at discrete instants $t_k = kT_s$ ($k = 0, 1, 2, \dots$), calculates a command $u[k]$, and commonly holds that command constant over the interval $kT_s \le t < (k + 1)T_s$. Here $T_s$ is the **sampling period** and $f_s = 1/T_s$ is the **sampling frequency**. This **zero-order hold (ZOH)** has impulse response $h_{\mathrm{ZOH}}(t) = 1$ on $[0, T_s)$ and frequency response

$$
\begin{aligned}
G_{\mathrm{ZOH}}(s) &= \int_0^{T_s} e^{-st}\,dt = \frac{1 - e^{-sT_s}}{s}, \\
G_{\mathrm{ZOH}}(j\omega) &= \frac{1 - e^{-j\omega T_s}}{j\omega} = T_s\,e^{-j\omega T_s/2}\,\frac{\sin(\omega T_s / 2)}{\omega T_s / 2} = T_s\,e^{-j\omega T_s/2}\,\operatorname{sinc}\!\left(\frac{\omega T_s}{2}\right).
\end{aligned}
$$

The factor $e^{-j\omega T_s/2}$ represents an effective half-sample phase lag $-\omega T_s/2$ in the main lobe, while computation time and communication add further delay. These phase costs become critical when the loop responds on a time scale comparable to $T_s$.

If $T_s$ is too long for the dynamics that matter, a brief change may occur between readings and the controller reacts late. A faster update is not automatically better: it raises computation and communication demands, can make quantization or high-frequency noise more visible, and cannot restore information that was already aliased. The previous frequency-response lesson explains why an analog anti-alias filter must precede conversion; the later sampling unit develops alias calculations, sample-period selection and discrete PI equations in more detail.

Finite ADC and DAC resolution quantize measurements and commands into discrete levels. For a uniform $N$-bit converter spanning full-scale range $\Delta_{\mathrm{FS}}$, the step size (least significant bit) and maximum rounding error satisfy

$$
q = \frac{\Delta_{\mathrm{FS}}}{2^N}, \qquad |e_q| \le \frac{q}{2}.
$$

Numerical rounding and bounded data types can also affect a software update. A controller implementation should therefore be understood as a timed sequence of measurements, calculations and actuator commands, not simply as its ideal continuous equation. The loop may miss a deadline, use a stale sensor sample or saturate even when the continuous transfer model predicts an acceptable result.

## Keep sensor noise and actuator limits in the same picture

Measurement noise enters the error calculation and can be converted into command variation. Derivative action is especially sensitive to rapid changes, while high proportional gain can also make a controller react more strongly to noise. Filtering may reduce some high-frequency variation but adds delay and phase lag. In a feedback loop, that extra lag can affect stability margin; the later case lesson studies the consequence of filtering a measurement in a fast loop.

Saturation, noise and sampling are connected. A noisy reading may trigger rapid command changes; a command may then reach its limit; accumulated integral action can persist while the actuator is capped; and delayed samples can make the controller respond to old information. No single P, I or D term explains every response without the plant, sensor, actuator, sample timing and controller implementation. The ideal equation is a starting model for analysis, not a complete device description.

For the preserved integral-action question, identify which term accumulates error and remember that offset removal assumes a stable loop with sufficient actuator authority. For the windup question, trace what the integral state does while the actuator is saturated. For a digital implementation, name the sample period and held output, then consider sensor noise, quantization and delays. These checks explain the controller mechanisms without supplying real-world settings, safety procedures or test protocols.
