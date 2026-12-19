# Mechatronic Sensors and Sampled-Data Loops: Encoders, IMUs, Aliasing, and ZOH Lag

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Digital Feedback Architecture in Mechatronic Joints

Closed-loop robotic control converts continuous physical motion—joint angles, motor currents, and body inertial rates—into discrete digital samples at sampling rate $f_s = 1/T_s$, computes a digital control torque, and holds that command across the sample interval via a zero-order hold (ZOH) PWM bridge. Four coupled sampled-data phenomena govern achievable servo bandwidth: encoder quantization, finite-difference derivative noise amplification, IMU stochastic drift, and sampling-induced aliasing plus ZOH phase lag.

## 2. First-Principles Derivation

### 2.1 Quadrature Resolution and Finite-Difference Velocity Noise Amplification

An incremental optical or magnetic encoder emits two square-wave channels $A$ and $B$ shifted by $90^\circ$ electrical phase, producing $\text{PPR}$ full cycles per shaft revolution. Decoding every rising and falling edge on both channels ($4\times$ quadrature decoding) resolves $N_c = 4\,\text{PPR}$ discrete states per revolution, giving exact angular quantization step:

$$\Delta\theta = \frac{2\pi}{4\,\text{PPR}} \quad [\text{rad/count}].$$

Modeling quantization error $e_k = \hat{\theta}_k - \theta_k$ as zero-mean uniformly distributed over $[-\Delta\theta/2,\; +\Delta\theta/2]$ gives quantization variance and RMS standard deviation:

$$\sigma_\theta^2 = \frac{1}{\Delta\theta}\int_{-\Delta\theta/2}^{+\Delta\theta/2} e^2\,de = \frac{\Delta\theta^2}{12}, \qquad \sigma_\theta = \frac{\Delta\theta}{\sqrt{12}}.$$

Now estimate joint velocity via backward finite difference $\hat{\omega}_k = (\hat{\theta}_k - \hat{\theta}_{k-1}) / T_s$. Assuming consecutive quantization errors $e_k$ and $e_{k-1}$ are uncorrelated (valid whenever speed exceeds a few counts per sample or dithering is present), variances add: $\text{Var}(e_k - e_{k-1}) = \sigma_\theta^2 + \sigma_\theta^2 = 2\sigma_\theta^2$. Dividing by $T_s$ yields the **finite-difference velocity noise RMS standard deviation**:

$$\sigma_{\dot{\theta}} = \frac{\sqrt{2}\,\sigma_\theta}{T_s} = \frac{\Delta\theta}{\sqrt{6}\,T_s}, \qquad \Delta\omega_{\text{step}} = \frac{\Delta\theta}{T_s}.$$

Observe the fundamental mechatronic trade-off: cutting sample period $T_s$ in half halves ZOH control lag, yet **doubles** finite-difference velocity noise $\sigma_{\dot{\theta}} \propto 1/T_s$ (which then gets multiplied by derivative gain $K_d$, injecting audible torque chatter and copper heating into the motor). Eliminating this trade-off requires higher encoder counts, reciprocal edge-period timing ($1/\Delta t_{\text{edge}}$) at low speeds, or a model-based Luenberger/Kalman velocity observer.

### 2.2 IMU Gyroscope Bias Random-Walk and Allan Variance Drift

A MEMS rate gyroscope measures $\omega_g(t) = \omega_{\text{true}}(t) + b(t) + \eta_\omega(t)$, where $\eta_\omega(t)$ is white angular-rate noise with one-sided power spectral density $S_\omega = N_{\text{ARW}}^2$ (angle random walk coefficient $N_{\text{ARW}}$ in $\text{rad}/\sqrt{\text{s}}$) and $b(t)$ is a slowly wandering bias driven by white rate-random-walk noise $\dot{b}(t) = \eta_b(t)$ with PSD $S_b = K_{\text{RRW}}^2$. Integrating $\omega_g(t)$ over time $t$ accumulates two distinct error mechanisms:
1. **Angle Random Walk (ARW):** Integrating white rate noise $\int_0^t \eta_\omega(\tau)\,d\tau$ produces Brownian angle diffusion whose variance grows linearly with time: $\sigma_{\theta,\text{ARW}}(t) = N_{\text{ARW}}\sqrt{t}$.
2. **Bias Random Walk (RRW):** Integrating a constant bias offset $b_0$ creates deterministic linear drift $b_0 t$, while integrating Brownian bias $b(t)$ ($\text{Var}(b(t)) = K_{\text{RRW}}^2 t$) produces super-diffusive orientation variance $\text{Var}\!\left(\int_0^t b(\tau)\,d\tau\right) = \frac{1}{3}K_{\text{RRW}}^2 t^3$, so $\sigma_{\theta,\text{RRW}}(t) \propto t^{3/2}$.

To separate these noise processes cleanly from stationary IMU logs, compute the **Allan variance** $\sigma_A^2(\tau) = \frac{1}{2}\mathbb{E}\bigl[(\bar{\omega}_{k+1}(\tau) - \bar{\omega}_k(\tau))^2\bigr]$ of consecutive non-overlapping block averages $\bar{\omega}_k(\tau)$ of duration $\tau$:

$$\sigma_A^2(\tau) = \frac{N_{\text{ARW}}^2}{\tau} + \left(\frac{2\ln 2}{\pi}\right) B^2 + \frac{K_{\text{RRW}}^2\,\tau}{3},$$

where $B$ is flicker bias instability. On a log–log plot of Allan deviation $\sigma_A(\tau)$ versus averaging time $\tau$, white rate noise displays slope $-1/2$, bias instability forms the minimum flat floor (slope $0$), and bias random walk rises with slope $+1/2$—directly setting the optimal complementary-filter crossover time constant $\tau_c$ where low-frequency accelerometer tilt correction takes over:

$$\hat{\theta}_k = \alpha\left(\hat{\theta}_{k-1} + \omega_{g,k} T_s\right) + (1 - \alpha)\,\theta_{\text{acc},k}, \qquad \alpha = \frac{\tau_c}{\tau_c + T_s}.$$

### 2.3 Exact Zero-Order-Hold (ZOH) Transfer Function and Phase Lag

A ZOH reconstructs discrete control samples $u_k$ as piecewise-constant pulses of width $T_s$. Its continuous-time impulse response is $g_{\text{ZOH}}(t) = \mathbf{1}_{[0, T_s]}(t) = u_{\text{step}}(t) - u_{\text{step}}(t - T_s)$, whose Laplace transform is:

$$G_{\text{ZOH}}(s) = \frac{1 - e^{-s T_s}}{s}.$$

Evaluating on the imaginary axis $s = j\omega$ and factoring out the half-period phase exponential $e^{-j\omega T_s/2}$ yields:

$$G_{\text{ZOH}}(j\omega) = \frac{e^{-j\omega T_s/2}\left(e^{+j\omega T_s/2} - e^{-j\omega T_s/2}\right)}{j\omega} = T_s\,\frac{\sin(\omega T_s / 2)}{\omega T_s / 2}\,e^{-j\omega T_s / 2}.$$

For all frequencies below the sampling frequency ($\omega < 2\pi / T_s$), the sinc magnitude is strictly positive, so the **exact phase lag introduced by ZOH** is linear in frequency:

$$\angle G_{\text{ZOH}}(j\omega) = -\frac{\omega T_s}{2} \quad [\text{rad}].$$

At loop gain-crossover frequency $\omega_c$, ZOH erodes phase margin by $\phi_{\text{ZOH}} = \omega_c T_s / 2$ (and computational delay $T_d$ adds another $-\omega_c T_d$). Keeping ZOH phase loss below $5^\circ\text{–}10^\circ$ forces the classic digital control rule $f_s \gtrsim 10\text{–}20\,f_c$. Simultaneously, by Nyquist–Shannon sampling, any unattenuated structural tone above $f_N = f_s/2$ folds irreversibly into baseband at $f_{\text{alias}} = |f_{\text{sig}} - k f_s| \in [0, f_s/2]$; only an analog anti-aliasing filter upstream of the ADC can prevent aliasing.

## 3. Quantitative Scaling & Regime Comparison

| Sampled-Data / Sensor Effect | Governing Law | Dependence on Sample Period $T_s$ | Log–Log / Frequency Signature | Engineering Mitigation |
| --- | --- | --- | --- | --- |
| Quadrature quantization | $\sigma_\theta = \Delta\theta / \sqrt{12}$ | Independent of $T_s$ | Flat white-noise floor | Higher PPR or magnetic sine-cosine interpolation |
| Backward-difference velocity noise | $\sigma_{\dot{\theta}} = \Delta\theta / (\sqrt{6} T_s)$ | Inversely proportional ($\propto 1/T_s$) | High-frequency noise amplification | Reciprocal edge timing or state observer |
| ZOH phase margin erosion | $\phi_{\text{ZOH}} = \omega_c T_s / 2$ | Linearly proportional ($\propto T_s$) | Linear phase lag ($-\omega T_s / 2$) | Increase $f_s \ge 15 f_c$; minimize compute delay |
| Spectral aliasing | $f_{\text{alias}} = |f_{\text{sig}} - k f_s|$ | Nyquist ceiling $f_N = 1/(2 T_s)$ | Irreversible baseband folding | Analog RC/Butterworth low-pass before ADC |
| IMU Allan deviation $\sigma_A(\tau)$ | $\sqrt{N^2/\tau + c_0 B^2 + K^2\tau/3}$ | Averaging window $\tau$ | Slopes $-1/2$ (ARW), $0$ (BI), $+1/2$ (RRW) | Complementary filter / EKF tilt & magnetometer fusion |

## 4. Worked Example: Encoder Velocity Noise, ZOH Lag, Aliasing, and Complementary Weight

1. **200 Hz control loop with 1000-PPR encoder ($N_c = 4000\text{ counts/rev}$, $T_s = 0.0050\text{ s}$):**
   - Angular quantum and velocity step: $\Delta\theta = 2\pi / 4000 = 1.5708 \times 10^{-3}\text{ rad}$, $\Delta\omega_{\text{step}} = \Delta\theta / T_s = 0.31416\text{ rad/s}$.
   - ZOH phase lag at $\omega_c = 50.0\text{ rad/s}$: $\phi_{\text{ZOH}} = 50.0 \times 0.0050 / 2 = 0.125\text{ rad}$ ($7.16^\circ$).
   - Aliasing & complementary filter: An unfiltered $135\text{ Hz}$ structural tone folds to $f_{\text{alias}} = |135 - 200| = 65.0\text{ Hz}$. With crossover $\tau_c = 0.495\text{ s}$, $\alpha = 0.495 / (0.495 + 0.0050) = 0.990$.
2. **1000 Hz finite-difference RMS noise with 2000-PPR encoder ($N_c = 8000\text{ counts/rev}$, $T_s = 0.0010\text{ s}$):**
   $$\Delta\theta = \frac{2\pi}{8000} = 7.8540 \times 10^{-4}\text{ rad}, \qquad \sigma_{\dot{\theta}} = \frac{\Delta\theta}{\sqrt{6}\,T_s} = \frac{7.8540 \times 10^{-4}}{2.4495 \times 0.0010} = 0.3206\text{ rad/s}.$$
   Even with an $8000$-count encoder, differentiating at $1\text{ kHz}$ generates $0.321\text{ rad/s}$ RMS velocity noise; if $K_d = 1.5\text{ N}\cdot\text{m}\cdot\text{s/rad}$, this injects $0.48\text{ N}\cdot\text{m}$ RMS torque chatter directly into the actuator. Switching from fixed-window pulse counting ($M$-method) to measuring high-frequency clock ticks between successive encoder edges ($T$-method, using a $10\text{ MHz}$ timer) keeps relative speed precision high at creeping velocities where $M$-method counts collapse to zero or one tick per sample.
3. **IMU Allan-deviation drift budget:** For a tactical-grade MEMS gyroscope with angle random walk $N_{\text{ARW}} = 0.0020\text{ rad}/\sqrt{\text{s}}$ and bias random walk $K_{\text{RRW}} = 2.0 \times 10^{-4}\text{ rad/s}^{3/2}$, white rate noise dominates short intervals ($\sigma_A(1\text{ s}) \approx 2.0 \times 10^{-3}\text{ rad/s}$), whereas minimizing $N_{\text{ARW}}^2/\tau + K_{\text{RRW}}^2\tau/3$ locates the Allan minimum at $\tau^* = \sqrt{3}\,N_{\text{ARW}}/K_{\text{RRW}} \approx 17.3\text{ s}$. Beyond $\tau^*$, uncompensated bias random walk overtakes white noise, dictating why external aiding (accelerometer gravity vector, wheel odometry, or visual/LiDAR landmarks) is essential for long-horizon orientation accuracy.

## 5. Model Breakdown & Hardware Confounders

- **Encoder eccentricity and index slip:** Mechanical disk runout introduces periodic once-per-revolution sinusoidal angle error that violates uniform white quantization assumptions and masquerades as a velocity ripple at shaft frequency.
- **Accelerometer dynamic corruption:** Complementary tilt estimation assumes $\mathbf{a}_{\text{meas}} \approx -\mathbf{g}_0$; during brisk robot slews or mobile braking, linear acceleration $\ddot{p}$ corrupts $\theta_{\text{acc}}$, requiring adaptive gain scheduling or full EKF inertial propagation.
- **Bus jitter, PWM dead-time, and scope boundary:** Non-deterministic CAN/EtherCAT packet arrival adds variable delay beyond $T_s/2$, while unshielded PWM switching couples common-mode noise into encoder edges. This reading conveys no IEC 61508 SIL / ISO 13849 PL functional safety qualification.
