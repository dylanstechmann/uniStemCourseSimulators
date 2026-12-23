# Sensing residuals and stall-case evidence

**Status:** original formative instruction with substantial AI assistance. All measurements, residuals and thresholds below are synthetic. This lesson uses the preserved near-extension stall case to ask what a collection of observations can distinguish. It supplies no real commissioning or troubleshooting procedure.

## Learning objectives

1. Calculate following errors, sensor-rate checks and transmission discrepancies with explicit timestamps.
2. Compare calibration, saturation, transmission and sensing hypotheses using independent information.
3. Bound conclusions from a model-based diagnostic without claiming unique fault identification.

## A residual compares two declared quantities

A following error compares commanded and measured joint angles at a common timestamp $t_k$:

$$
\begin{aligned}
e(t_k) &= q_{\mathrm{command}}(t_k) - q_{\mathrm{measured}}(t_k), \\
e_{\mathrm{async}}(t_k) &= q_{\mathrm{command}}(t_k) - q_{\mathrm{measured}}(t_k - \Delta t_{\mathrm{skew}})
\approx e(t_k) + \dot{q}(t_k)\,\Delta t_{\mathrm{skew}}.
\end{aligned}
$$

Its operational meaning depends on which sensor provides $q_{\mathrm{measured}}$, how the command is timestamped, and whether both channels are synchronized. Comparing a fresh command against a stale reading creates a composite residual that mixes tracking lag with clock skew $\Delta t_{\mathrm{skew}}$. Comparing motor-equivalent position $q_{\mathrm{motor}}/N$ with an independent output-shaft angle $q_{\mathrm{output}}$ instead isolates a transmission discrepancy:

$$
\Delta q_{\mathrm{trans}}(t_k) = \frac{q_{\mathrm{motor}}(t_k)}{N} - q_{\mathrm{output}}(t_k).
$$

Record coordinate frame, units, sample time, and sensor identity alongside every channel. Mixing degrees and radians produces an artificial discrepancy without any mechanical fault, and milliseconds must be converted to seconds before differentiating.

For our paper example, a synchronized output-position sample $q_{\mathrm{measured}} = 0.12\,\mathrm{rad}$ compared with command $q_{\mathrm{command}} = 0.20\,\mathrm{rad}$ yields

$$
e = 0.20\,\mathrm{rad} - 0.12\,\mathrm{rad} = 0.08\,\mathrm{rad}.
$$

That residual quantifies lag under the declared sign convention. By itself, it cannot uniquely distinguish friction, collision, an infeasible trajectory, torque saturation, a faulty encoder, or an offset command frame.

## Plausibility needs an independent bound

Suppose a justified conditional mechanical bound limits joint speed magnitude to $|\dot{q}(t)| \le \omega_{\mathrm{bound}}$ across sample interval $\Delta t$, with measurement allowance $\varepsilon_{\mathrm{sens}} \ge 0$. Any physically plausible adjacent-sample change must satisfy

$$
\begin{aligned}
|\Delta q_k| &= |q_k - q_{k-1}| \le \omega_{\mathrm{bound}}\,\Delta t + 2\varepsilon_{\mathrm{sens}}, \\
\left|\hat{\omega}_k\right| &= \frac{|q_k - q_{k-1}|}{\Delta t}.
\end{aligned}
$$

With $\omega_{\mathrm{bound}} = 2\,\mathrm{rad/s}$, $\Delta t = 0.01\,\mathrm{s}$, and $\varepsilon_{\mathrm{sens}} = 0$, the noiseless step bound and observed $0.10\,\mathrm{rad}$ jump compare as

$$
\begin{aligned}
|\Delta q|_{\mathrm{bound}} &= (2\,\mathrm{rad/s})(0.01\,\mathrm{s}) = 0.02\,\mathrm{rad}, \\
\hat{\omega}_{\mathrm{jump}} &= \frac{0.10\,\mathrm{rad}}{0.01\,\mathrm{s}} = 10\,\mathrm{rad/s} > 2\,\mathrm{rad/s}, \qquad
0.10\,\mathrm{rad} > 0.02\,\mathrm{rad}.
\end{aligned}
$$

This flags a discrepancy requiring investigation, not proof that one specific encoder failed. The assumed speed bound itself must be grounded—a software speed cap does not bound back-driving or impact—and encoder wrap, missed counts, resets, or timestamp drops can produce identical jumps.

Two sensors can provide independent information or share a common bias $b_{\mathrm{shared}}$. For $n$ readings $y_i = y_{\mathrm{true}} + b_{\mathrm{shared}} + \nu_i$ with zero-mean noise $\nu_i$ of variance $\sigma^2$ and pairwise correlation $\rho$, the sample mean $\bar{y} = \frac{1}{n}\sum_{i=1}^n y_i$ obeys

$$
\mathbb{E}[\bar{y} - y_{\mathrm{true}}] = b_{\mathrm{shared}}, \qquad
\operatorname{Var}(\bar{y}) = \frac{\sigma^2}{n} + \frac{n - 1}{n}\rho\,\sigma^2.
$$

Averaging independent sensors ($\rho = 0$) shrinks random variance as $\sigma^2/n$, and in a linear-Gaussian state update (such as a one-dimensional Kalman correction $\hat{x}^+ = \hat{x}^- + K(z - H\hat{x}^-)$) weighting balances process and measurement covariances; however, neither averaging nor filtering eliminates an unmodeled common calibration or clock bias $b_{\mathrm{shared}}$.

## Build hypotheses that make different predictions

Each candidate fault mechanism leaves a distinct mathematical signature across channels:

$$
\begin{aligned}
\text{Frame mislocalization:} &\quad \delta\mathbf{p}_B = \delta\mathbf{t}_{BP} + \delta\phi\,R'_{BP}\,\mathbf{p}_P \quad (\text{varies with lever arm } r), \\
\text{Transmission play/compliance:} &\quad \Delta q_{\mathrm{trans}} = q_{\mathrm{motor}}/N - q_{\mathrm{output}} \neq 0 \quad (\text{reverses with load/direction}), \\
\text{Near-extension velocity cap:} &\quad \dot{\mathbf{q}}_{\mathrm{req}} = J(\mathbf{q})^{-1}\mathbf{v}_d \quad (\text{inward vs.\ tangent asymmetry}), \\
\text{Actuator torque saturation:} &\quad \hat{\tau}_{\mathrm{out}} = \eta N k_t I_{\mathrm{delivered}} - \tau_{\mathrm{loss}} \quad (\text{current hits } I_{\max}).
\end{aligned}
$$

- **Frame mislocalization** produces repeatable Cartesian errors across targets even while joint encoders track commands accurately. Translation bias stays nearly constant, whereas orientation bias scales linearly with lever arm $r$ and rotates across the workspace, and tool-offset error rotates with wrist orientation.
- **Transmission discrepancy** varies with direction reversal and load. Clean motor-side tracking paired with output lag is consistent with backlash or torsional compliance, not unique proof of either; independent output sensing across multiple configurations helps separate them.
- **Near-extension velocity limits** show strong directional asymmetry: inward radial velocity near $q_2 \approx 0$ demands large joint rates while tangential motion at the same posture stays small.
- **Torque saturation** requires delivered-current evidence with validated motor constants and drive models; commanded current is not proof of delivery, and static force mapping $J^\top \mathbf{F}$ does not capture inertial acceleration demand $M\ddot{\mathbf{q}} + \mathbf{h}$.

## Detection is not a validated response

A paper threshold can flag stale timestamps, excessive following error, or a plausibility jump. Deciding how a physical machine reacts after a flag requires a separately validated protective design for its mechanics and hazards: cutting motor power behaves very differently on a gravity-loaded vertical arm than on a horizontal table. Likewise, passing a synthetic threshold verifies only that the code implements its declared arithmetic, not sensitivity or false-alarm rates on real hardware fault populations.

## Worked example

At a shared timestamp, motor-equivalent angle is $q_{\mathrm{motor}}/N = 0.20\,\mathrm{rad}$ and independently measured output angle is $q_{\mathrm{output}} = 0.19\,\mathrm{rad}$ at lever arm $r = 0.30\,\mathrm{m}$:

$$
\begin{aligned}
\Delta q_{\mathrm{trans}} &= 0.20 - 0.19 = 0.01\,\mathrm{rad}, \\
\Delta s_{\mathrm{tip}} &\approx r\,\Delta q_{\mathrm{trans}} = (0.30\,\mathrm{m})(0.01\,\mathrm{rad}) = 0.003\,\mathrm{m} = 3.0\,\mathrm{mm}.
\end{aligned}
$$

This $3.0\,\mathrm{mm}$ tip error far exceeds a finely quantized motor-side encoder step, showing why count resolution does not establish post-gearbox accuracy.

For a separate uncertainty combination, a joint standard uncertainty $u_q = 0.001\,\mathrm{rad}$ at radius $r = 0.50\,\mathrm{m}$ pairs with an independent frame standard uncertainty $u_{\mathrm{frame}} = 0.8\,\mathrm{mm}$, while two fiducial $x$-residuals equal $r_1 = r_2 = 2.0\,\mathrm{mm}$:

$$
\begin{aligned}
u_{\mathrm{tan}} &= r\,u_q = (0.50\,\mathrm{m})(0.001\,\mathrm{rad}) = 0.0005\,\mathrm{m} = 0.5\,\mathrm{mm}, \\
u_{\mathrm{comb}} &= \sqrt{u_{\mathrm{tan}}^2 + u_{\mathrm{frame}}^2} = \sqrt{0.5^2 + 0.8^2}\,\mathrm{mm} = \sqrt{0.89}\,\mathrm{mm} \approx 0.943398\,\mathrm{mm} < 0.5 + 0.8 = 1.3\,\mathrm{mm}, \\
\bar{r}_x &= \frac{2.0 + 2.0}{2}\,\mathrm{mm} = 2.0\,\mathrm{mm}.
\end{aligned}
$$

Here $0.943398\,\mathrm{mm}$ is a conditional standard uncertainty, not a deterministic worst-case bound ($1.3\,\mathrm{mm}$), and two identical $2.0\,\mathrm{mm}$ fiducial residuals provide zero evidence that shared bias is absent.

Revisit the preserved stall case: an arm reaches a target in simulation yet stalls near full extension. Separate geometric reachability, inverse joint-rate demands, and dynamic/actuator limits first; then inspect synchronized joint motion, delivered current, output position, and frame/load checks. The preserved case's reference to amplified torque is conditional on dynamic trajectory requirements: finite endpoint force mapping alone does not universally diverge. A two-link position arm also lacks continuous redundancy away from singularity, so a redundancy-based remedy requires additional usable degrees of freedom or a relaxed task.

## Common mistakes

Comparing asynchronous channels, treating commands as delivered measurements, assuming averaging eliminates shared bias, and declaring a single large residual to be proof of one unique fault all overstate the evidence. Interpreting a toy arithmetic threshold as a validated protective function is another error. Keep observed discrepancies, competing physical hypotheses, and justified conclusions strictly separated.

## Limits of this lesson

The constructions omit real sensor specifications, fault populations, drive dynamics, and validated machine responses. Written diagnoses remain self-assessed; software checks score only selected numbers and choices. Existing robotics/control links and the [Modern Robotics torque-control supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/11-4-motion-control-with-torque-or-force-inputs-part-1-of-3/) are link-only. Original examples are CC BY 4.0 with substantial AI assistance. No measurements or third-party assets were imported; qualified subject and accessibility review remain outstanding.
