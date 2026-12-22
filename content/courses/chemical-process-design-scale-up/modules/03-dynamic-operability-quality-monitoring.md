**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Dynamic operability, control separation and operations quality

## Learning objectives

- Derive and interpret local first-order-plus-dead-time (FOPDT) transfer dynamics, dead-time controllability limits and saturated PID arithmetic within declared synthetic model boundaries.
- Distinguish ratio, feedforward and override architectures while strictly separating basic process control, operator alarms and independent protective functions against common-cause dependencies.
- Derive lag-one autocorrelation and AR(1) effective sample size ($n_{\text{eff}}$) to evaluate SPC, PAT, deviation/OOS/OOT, CAPA and continued-verification records without committing independent-replication errors.

## 1. Dynamic operability transcends steady-state closure

A flowsheet that closes material and energy balances at steady state can still be dynamically uncontrollable, poorly observable or prone to limit-cycle oscillation during startup, grade transitions or utility upsets. Dynamic operability review evaluates five coupled questions: which state variables drift fastest, what delays separate actuation from measurement, where actuators saturate or exhibit valve stiction, how recycle loops feed disturbances back upstream, and which process constraints interact simultaneously.

Sensors contribute finite response lag, drift, calibration bias, measurement noise and sample-line dead time. Final control elements contribute finite rangeability, slew-rate limits, deadband, stiction, saturation bounds and fail-safe position behavior. Because chemical unit operations are nonlinear—exhibiting gain shifts with throughput, vapor-pressure curvature and Arrhenius sensitivity—a linear dynamic model identified near one nominal operating point does not hold globally and must carry explicit validity and invalidation criteria.

## 2. First-principles dynamic models, controllability bounds and autocorrelation

### 2.1 FOPDT transfer model, phase-margin dead-time limit and saturated PID arithmetic

Near a declared steady operating point $(u_0, y_0)$, deviation variables $U(s) = \mathcal{L}\{u(t) - u_0\}$ and $Y'(s) = \mathcal{L}\{y(t) - y_0\}$ are frequently approximated by a local First-Order-Plus-Dead-Time (FOPDT) transfer function:

$$G(s) = \frac{Y'(s)}{U(s)} = \frac{K\, e^{-L s}}{\tau s + 1},$$

where $K$ is the local steady-state process gain, $\tau > 0$ is the dominant lag time constant, and $L \ge 0$ is the apparent transport or measurement dead time. Applying a sustained step change $\Delta u = u_2 - u_1$ between two confirmed steady states yields the static gain estimate:

$$K = \frac{\Delta y}{\Delta u} = \frac{y_2 - y_1}{u_2 - u_1}.$$

When output moves from $12$ to $18$ model units for an input step from $5$ to $8$ command units, $K = (18 - 12)/(8 - 5) = 2.0$. That ratio relies strictly on quiet steady endpoints and local linearity; estimating $K$ from transient or saturated data or ignoring unmeasured load disturbances yields biased models.

Dead time $L$ imposes an inescapable fundamental limit on feedback performance regardless of tuning algorithm. At angular frequency $\omega$, the pure delay $e^{-Ls}$ introduces phase lag $\phi_L(\omega) = -\omega L$ with unit gain $|e^{-j\omega L}| = 1$, pushing the Nyquist locus clockwise toward the critical stability point $(-1, 0)$. Under Internal Model Control (IMC) for an FOPDT plant, the closed-loop time constant $\lambda$ cannot safely drop below the dead-time barrier ($\lambda \gtrsim \max(0.25\tau,\, 0.8 L)$), and the dimensionless **controllability ratio** $\theta_c = L / (L + \tau)$ (or $L/\tau$) diagnoses feedback difficulty: when $L/\tau \ll 1$, lag dominates and standard feedback rejects disturbances rapidly; when $L/\tau > 1$, dead time dominates, forcing sluggish detuning or model-based dead-time compensation.

Ideal continuous PID feedback maps tracking error $e(t) = r(t) - y(t)$ into requested command $u_{\text{req}}(t)$:

$$u_{\text{req}}(t) = u_{\text{bias}} + K_c \left[ e(t) + \frac{1}{\tau_I}\int_0^t e(\xi)\,d\xi + \tau_D \frac{de(t)}{dt} \right],$$

followed by physical actuator clipping across $[u_{\min}, u_{\max}]$:

$$u_{\text{applied}}(t) = \min\!\big(u_{\max},\,\max(u_{\min},\, u_{\text{req}}(t))\big).$$

For a synthetic proportional check with $u_{\text{bias}} = 20$, $K_c = 3$, error $9 - 4 = 5$ and limits $[0, 40]$, $u_{\text{req}} = 20 + 3(5) = 35$, which lies inside $[0, 40]$ so $u_{\text{applied}} = 35$. If an alternate request ($25 + 4(12 - 5) = 53$) exceeds upper limit $50$, the actuator clamps at $u_{\text{applied}} = 50$. Without anti-windup clamping or back-calculation, the integral term continues accumulating unacted error during saturation, creating severe overshoot when error reverses. This course provides no tuning recipes, controller downloads or operating parameters.

### 2.2 Lag-one autocorrelation and effective sample size ($n_{\text{eff}}$)

Statistical process control (SPC) charts assume rational subgroups whose residuals $e_1, e_2, \dots, e_n$ are independently and identically distributed with mean $\bar{e}$ and variance $\sigma^2$. Real continuous-process sensors sampled faster than the process time constant $\tau$ produce strongly autocorrelated serial records. The sample lag-one autocorrelation coefficient is:

$$r_1 = \frac{\sum_{t=1}^{n-1}(e_t - \bar{e})(e_{t+1} - \bar{e})}{\sum_{t=1}^{n}(e_t - \bar{e})^2}.$$

For the alternating synthetic residual sequence $[1, -1, 1, -1]$ with $\bar{e} = 0$, the numerator is $(1)(-1) + (-1)(1) + (1)(-1) = -3$ and the denominator is $1^2 + (-1)^2 + 1^2 + (-1)^2 = 4$, giving $r_1 = -3/4 = -0.75$.

To see why ignoring positive serial correlation invalidates naive SPC and confidence intervals, derive the variance of the sample mean $\bar{e} = \frac{1}{n}\sum_{t=1}^{n} e_t$ for a stationary first-order autoregressive AR(1) residual sequence $e_t = \rho_1 e_{t-1} + \eta_t$ with $|\rho_1| < 1$ and lag-$k$ covariance $\text{Cov}(e_t, e_{t+k}) = \sigma^2 \rho_1^{|k|}$:

$$\text{Var}(\bar{e}) = \frac{1}{n^2}\sum_{t=1}^{n}\sum_{s=1}^{n}\text{Cov}(e_t, e_s) = \frac{\sigma^2}{n}\left[1 + 2\sum_{k=1}^{n-1}\left(1 - \frac{k}{n}\right)\rho_1^k\right].$$

For moderate-to-large $n$, $(1 - k/n) \to 1$ over lags where $\rho_1^k$ is non-negligible, summing the geometric series $\sum_{k=1}^{\infty} \rho_1^k = \rho_1/(1 - \rho_1)$ to give the exact asymptotic variance-inflation factor:

$$\text{Var}(\bar{e}) \approx \frac{\sigma^2}{n}\left(1 + \frac{2\rho_1}{1 - \rho_1}\right) = \frac{\sigma^2}{n}\cdot\frac{1 + \rho_1}{1 - \rho_1} \equiv \frac{\sigma^2}{n_{\text{eff}}}.$$

Equating this to the independent-sample form $\sigma^2 / n_{\text{eff}}$ defines the **effective independent sample size**:

$$n_{\text{eff}} = n\,\frac{1 - \rho_1}{1 + \rho_1}.$$

With $n = 60$ consecutive instrument residuals at $\rho_1 = 0.60$, $n_{\text{eff}} = 60(0.40/1.60) = 15.0$: sixty correlated readings contain only the information of fifteen independent runs, and naive standard errors $\sigma/\sqrt{n}$ understate true uncertainty by factor $\sqrt{(1+\rho_1)/(1-\rho_1)} = 2.0$. Thus repeated instrument records within a scenario are correlated and descriptive, not independent replicates, and missing values remain unknown rather than zero-filled.

## 3. Quantitative comparison: control structures, separation layers and SPC regimes

| Operational Layer / Regime | Mathematical / Structural Signature | Capabilities & Scope | Primary Failure Mode or Confounder | Evidence & Gate Rule |
| --- | --- | --- | --- | --- |
| Lag-dominant FOPDT | $L/\tau \ll 1$ | High feedback bandwidth; rapid disturbance rejection | Unmodeled high-frequency resonance or valve stiction | Verify local linearity & residual whiteness |
| Dead-time-dominant FOPDT | $L/\tau > 1$ | Limited feedback speed; requires feedforward or Smith compensation | Aggressive gain causes sustained oscillation; unmeasured drift | Document dead-time origin & invalidation limits |
| Ratio / Feedforward / Override | Causal disturbance path or min/max selector | Rejects measured upsets; mediates competing constraints | Scaling bias; unmeasured upset; bumpless-transfer bump | Feedforward never eliminates feedback or protection |
| Alarm vs Interlock (SIS) | Independent claim, sensor, logic & final element | Alarm alerts operator; interlock enforces safe-state demand | Shared sensor/power/logic creates common-cause dependence | Never credit BPCS alarm as an independent IPL |
| Correlated SPC ($\rho_1 > 0$) | $n_{\text{eff}} = n(1-\rho_1)/(1+\rho_1)$ | Reveals serial drift or high-frequency oversampling | Naive $\pm 3\sigma/\sqrt{n}$ limits trigger false alarms or miss bias | Preserve time order; never pool repeated runs |

## 4. Control separation, PAT inference and operations quality governance

Basic process control serves routine production objectives; operator alarms communicate abnormal deviations requiring structured human diagnosis under defined prioritization rules; interlocks and safety instrumented functions make independent risk-reduction claims requiring separate hazard provenance, proof-test evidence and management of change. Any shared transmitter, power bus, I/O card, logic solver, control valve or operator workload introduces common-cause coupling that invalidates independence claims. This survey provides no bypass, isolation, startup, shutdown or emergency procedure.

Process analytical technology (PAT) connects a direct physical measurement (such as an optical or spectroscopic signal) to a target quality attribute via a chemometric or mechanistic inference model. Because the surrogate reading is not the attribute itself, calibration transfer across scales, reference-assay uncertainty, sampling representativeness and periodic model-drift verification remain mandatory G5 evidence items.

Quality governance distinguishes three non-interchangeable categories: a **deviation** records departure from an approved procedure or range; **out-of-specification (OOS)** indicates a test result outside declared specification limits; **out-of-trend (OOT)** flags an unexpected trajectory within specification limits. Investigations preserve raw records, separate laboratory from process causes, prohibit testing into compliance and require qualified quality authority—no regulated batch disposition is provided here. Corrective and preventive action (CAPA) tracks root cause, containment, implementation and **effectiveness verification**; if $9$ of $12$ CAPA packages are verified effective, the $75\%$ ratio is descriptive while the $3$ unresolved packages hold G7 open. Continued verification monitors whether control, PAT calibration and autocorrelation structures remain stable across equipment and organizational changes.

## 5. Application links, failure modes and model limits

The owner's `open-perfusion-rig` and `perfusion-calibration-lab` repositories are link-only personal hobby and learning references illustrating the separation between modeled actuation, measured delivery, repeated readings and independent runs; no firmware, calibration curve, dataset or validation claim is copied. Recurrent operational-review failure modes include identifying FOPDT gain during actuator saturation, misclassifying BPCS alarms as independent interlocks, inflating sample sizes by pooling correlated instrument records ($n$ vs $n_{\text{eff}}$), treating control limits as product specifications, and equating CAPA task closure with verified root-cause effectiveness.

## Scope and sources

Existing control and statistics records are reused as accurate prerequisite links. NIST/SEMATECH process monitoring/control is link-only. FDA's January 2011 Process Validation: General Principles and Practices page is linked for lifecycle and continued-verification context; this course does not perform process validation or commercial release. All examples are synthetic and formative, with no controller, operating or acceptance settings.
