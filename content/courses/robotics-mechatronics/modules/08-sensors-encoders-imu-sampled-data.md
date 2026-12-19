# Mechatronic Sensors and Sampled-Data Loops: Encoders, IMUs, Aliasing, and ZOH Lag

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Quadrature Optical Encoders and Velocity Quantization

Digital joint feedback relies predominantly on incremental optical or magnetic encoders outputting two square-wave channels $A$ and $B$ shifted by $90^\circ$ electrical phase. Decoding both rising and falling edges on both channels—known as $4\times$ quadrature decoding—yields $N_c = 4 \cdot \text{PPR}$ counts per revolution and angular quantization step:

$$\Delta\theta = \frac{2\pi}{4 \cdot \text{PPR}} \quad [\text{rad/count}].$$

Estimating angular velocity via backward finite difference $\hat{\omega}_k = (\theta_k - \theta_{k-1}) / T_s$ introduces discrete velocity step $\Delta\omega = \Delta\theta / T_s$. Notice the fundamental mechatronic trade-off: shrinking the sample period $T_s$ reduces control delay yet proportionally amplifies single-count encoder quantization jitter in $\hat{\omega}_k$, motivating multi-tick reciprocal timing or state-observer velocity estimation.

## 2. Sampling, Aliasing, and Zero-Order-Hold (ZOH) Phase Lag

Embedded controllers sample analog sensors at frequency $f_s = 1/T_s$. By the Nyquist–Shannon sampling theorem, avoiding spectral folding (aliasing) requires $f_s > 2 f_{\max}$. Any unattenuated vibration tone at $f_{\text{sig}} > f_s/2$ folds irreversibly to an apparent baseband frequency $f_{\text{alias}} = |f_{\text{sig}} - k f_s|$ (for integer $k$ placing the result in $[0, f_s/2]$); once sampled without an analog anti-aliasing low-pass filter upstream of the ADC, no post-ADC digital filter can distinguish the alias from a true low-frequency signal.

Meanwhile, holding each computed motor command constant across $T_s$ (zero-order hold, ZOH) inserts an effective half-sample delay $T_s / 2$. At open-loop crossover frequency $\omega_c$, ZOH erodes phase margin by:

$$\phi_{\text{ZOH}} \approx \omega_c \frac{T_s}{2} \quad [\text{rad}].$$

## 3. Inertial Measurement Units (IMUs) and Complementary Filtering

Strapdown MEMS gyroscopes track fast rotational rates $\omega_g(t)$ accurately over short intervals, yet integrating small constant bias $b_g$ and rate noise causes unbounded orientation drift ($\int b_g\,dt \propto t$). Conversely, 3-axis accelerometers observe gravity direction accurately at low frequencies while suffering severe corruption from dynamic linear accelerations. A discrete first-order complementary filter fuses both sensors with crossover time constant $\tau$:

$$\hat{\theta}_k = \alpha\left(\hat{\theta}_{k-1} + \omega_{g,k} T_s\right) + (1 - \alpha)\,\theta_{\text{acc},k}, \qquad \alpha = \frac{\tau}{\tau + T_s},$$

trusting high-pass gyroscope integration on rapid transients and low-pass accelerometer tilt to eliminate long-term drift.

## 4. Worked Example: Quadrature Resolution, ZOH Lag, Aliasing, and Filter Weights

Consider a digital loop running at $f_s = 200\text{ Hz}$ ($T_s = 0.0050\text{ s}$) with a $1000\text{-PPR}$ encoder ($4000\text{ counts/rev}$):

1. **Encoder velocity step:** $\Delta\theta = 2\pi / 4000 = 1.5708 \times 10^{-3}\text{ rad}$, giving $\Delta\omega = 1.5708 \times 10^{-3} / 0.0050 = 0.31416\text{ rad/s}$.
2. **ZOH phase lag at $\omega_c = 50.0\text{ rad/s}$:** $\phi_{\text{ZOH}} = 50.0 \times 0.0050 / 2 = 0.125\text{ rad}$ ($7.16^\circ$).
3. **Aliasing and complementary filter:** An unfiltered $135\text{ Hz}$ resonance sampled at $200\text{ Hz}$ folds to $f_{\text{alias}} = |135 - 200| = 65.0\text{ Hz}$. With $\tau = 0.495\text{ s}$, the high-pass gyro weight is $\alpha = 0.495 / (0.495 + 0.0050) = 0.990$.

## 5. Model Boundaries

Idealized ZOH and complementary-filter models omit ADC nonlinearities, SPI/CAN bus jitter, and IMU scale-factor cross-axis misalignment. This material conveys no functional safety (SIL/PL) hardware certification.
