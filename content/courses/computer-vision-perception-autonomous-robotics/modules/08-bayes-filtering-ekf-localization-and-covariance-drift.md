# Bayes Filtering, Extended Kalman Filter (EKF) Localization & Covariance Drift

## Learning aims

Mobile laboratory shuttles ferrying microplates between incubators, liquid handlers, and plate readers cannot rely purely on wheel odometry or inertial integration: tiny encoder quantization errors, wheel slip on epoxy floors, and gyroscope bias accumulate relentlessly into growing pose drift. Equally, raw single-frame optical or LiDAR localization fixes carry measurement noise and occasional gross outliers caused by reflective glass doors or passing human operators. State estimation fuses both imperfect streams optimally over time, weighting every sensor update strictly by its relative precision while tracking quantitative confidence bounds around the robot's pose.

This lesson develops recursive probabilistic state estimation from Bayes' rule to the linear **Kalman Filter** and nonlinear **Extended Kalman Filter (EKF)**. You will derive the exact two-step prediction-update equations, prove precision-addition variance reduction in scalar and matrix form, quantify open-loop $\sqrt{N}$ random-walk uncertainty drift under pure odometry, compute the **Mahalanobis $\chi^2$ innovation gate** to reject corrupted observations before they poison the state estimate, and identify where EKF first-order linearization breaks down under large heading uncertainty. All examples are original synthetic teaching formulations and confer no physical robot safety certification, live actuator authorization, or clinical automation validation.

## Recursive Bayes filtering and the linear/extended Kalman filter

Model a robot's latent state at discrete time step $t$ as $\mathbf{x}_t \in \mathbb{R}^n$ (for instance, planar pose $(x_t, y_t, \theta_t)^T$), evolving under known motion command $\mathbf{u}_t$ and producing sensor observation $\mathbf{z}_t \in \mathbb{R}^m$. Under the **Markov assumption** (future state depends only on current state and control; current measurement depends only on current state), the posterior **belief** $\operatorname{bel}(\mathbf{x}_t) = p(\mathbf{x}_t \mid \mathbf{z}_{1:t}, \mathbf{u}_{1:t})$ updates recursively in two steps:

1. **Prediction (motion propagation):** marginalizes over the prior state using the probabilistic transition model $p(\mathbf{x}_t \mid \mathbf{u}_t, \mathbf{x}_{t-1})$, widening uncertainty as process noise enters:
   $$
   \overline{\operatorname{bel}}(\mathbf{x}_t) = \int p(\mathbf{x}_t \mid \mathbf{u}_t, \mathbf{x}_{t-1})\,\operatorname{bel}(\mathbf{x}_{t-1})\, d\mathbf{x}_{t-1}.
   $$
2. **Correction (measurement update):** multiplies the predicted belief by the observation likelihood $p(\mathbf{z}_t \mid \mathbf{x}_t)$ and normalizes by constant $\eta$, shrinking uncertainty along observed directions:
   $$
   \operatorname{bel}(\mathbf{x}_t) = \eta\, p(\mathbf{z}_t \mid \mathbf{x}_t)\, \overline{\operatorname{bel}}(\mathbf{x}_t).
   $$

When the dynamics $\mathbf{x}_t = g(\mathbf{x}_{t-1}, \mathbf{u}_t) + \boldsymbol{\epsilon}_t$ and sensor model $\mathbf{z}_t = h(\mathbf{x}_t) + \boldsymbol{\delta}_t$ suffer additive zero-mean Gaussian process noise $\boldsymbol{\epsilon}_t \sim \mathcal{N}(\mathbf{0}, R_t)$ and measurement noise $\boldsymbol{\delta}_t \sim \mathcal{N}(\mathbf{0}, Q_t)$, the **Extended Kalman Filter (EKF)** approximates the belief as a single Gaussian $\mathcal{N}(\boldsymbol{\mu}_t, \Sigma_t)$ by linearizing $g$ and $h$ around the current operating mean via Jacobians $G_t = \left.\frac{\partial g}{\partial \mathbf{x}}\right|_{\boldsymbol{\mu}_{t-1}, \mathbf{u}_t}$ and $H_t = \left.\frac{\partial h}{\partial \mathbf{x}}\right|_{\bar{\boldsymbol{\mu}}_t}$:

- **EKF Prediction Step:**
  $$
  \bar{\boldsymbol{\mu}}_t = g(\boldsymbol{\mu}_{t-1}, \mathbf{u}_t), \qquad \bar{\Sigma}_t = G_t\, \Sigma_{t-1}\, G_t^T + R_t.
  $$
- **EKF Measurement Update Step:**
  Compute the **innovation** (measurement residual) $\boldsymbol{\nu}_t = \mathbf{z}_t - h(\bar{\boldsymbol{\mu}}_t)$, **innovation covariance** $S_t$, optimal **Kalman gain** $K_t$, and posterior mean and covariance:
  $$
  S_t = H_t\, \bar{\Sigma}_t\, H_t^T + Q_t, \qquad K_t = \bar{\Sigma}_t\, H_t^T\, S_t^{-1},
  $$
  $$
  \boldsymbol{\mu}_t = \bar{\boldsymbol{\mu}}_t + K_t\,\boldsymbol{\nu}_t, \qquad \Sigma_t = \left(I - K_t H_t\right)\bar{\Sigma}_t.
  $$

For numerical stability in floating-point implementations (preventing small rounding errors from making $\Sigma_t$ lose symmetry or positive-definiteness), robotics engineers routinely evaluate the equivalent **Joseph stabilized covariance form** $\Sigma_t = (I - K_t H_t)\bar{\Sigma}_t(I - K_t H_t)^T + K_t Q_t K_t^T$, which stays strictly symmetric positive definite even under imperfect gains.

## Derivation: scalar precision addition, open-loop drift, and Mahalanobis gating

### 1. Precision addition and strictly bounded posterior variance

Examine the 1D direct-observation case ($H = 1$) where predicted state has mean $\bar{x}$ and variance $\bar{\sigma}^2$, and a fresh optical beacon measures $z$ with noise variance $Q = \sigma_z^2$. Substituting into the Kalman update yields $S = \bar{\sigma}^2 + \sigma_z^2$ and scalar gain

$$
K = \frac{\bar{\sigma}^2}{\bar{\sigma}^2 + \sigma_z^2} \in (0, 1).
$$

Notice the clean physical interpolation: when the sensor is extraordinarily precise ($\sigma_z^2 \ll \bar{\sigma}^2$), $K \to 1$ and the posterior trusts the new measurement; when the sensor is noisy ($\sigma_z^2 \gg \bar{\sigma}^2$), $K \to 0$ and the filter trusts its motion prediction. Now compute the posterior variance $\sigma_{\mathrm{post}}^2 = (1 - K)\bar{\sigma}^2$:

$$
\sigma_{\mathrm{post}}^2 = \left(1 - \frac{\bar{\sigma}^2}{\bar{\sigma}^2 + \sigma_z^2}\right)\bar{\sigma}^2 = \frac{\bar{\sigma}^2\, \sigma_z^2}{\bar{\sigma}^2 + \sigma_z^2} \implies \frac{1}{\sigma_{\mathrm{post}}^2} = \frac{1}{\bar{\sigma}^2} + \frac{1}{\sigma_z^2}.
$$

That harmonic identity is the **precision-addition law**: fusing two independent Gaussian estimates adds their inverse variances (precisions / Fisher information)! Consequently, the posterior standard deviation $\sigma_{\mathrm{post}}$ is **strictly smaller than both** the prior $\bar{\sigma}$ and the sensor noise $\sigma_z$—just like parallel resistors yield lower resistance than either branch alone.

### 2. Open-loop random-walk covariance drift

Suppose a mobile lab shuttle travels $N$ consecutive odometry steps along a corridor without seeing any fiducial beacon ($G_t = 1$, independent step variance $R_t = \sigma_w^2$ per step, starting from initial variance $\sigma_0^2$). Applying $\bar{\Sigma}_t = \Sigma_{t-1} + \sigma_w^2$ recursively $N$ times gives linear variance growth and **square-root standard-deviation drift**:

$$
\sigma_N^2 = \sigma_0^2 + N\, \sigma_w^2 \implies \sigma_N = \sqrt{\sigma_0^2 + N\, \sigma_w^2}.
$$

In 2D planar odometry where heading error $\sigma_\theta$ also random-walks as $\sqrt{N}$, cross-track lateral position uncertainty grows even faster (as $N^{3/2}$ over long straight corridors!), demonstrating why periodic visual or fiducial anchor updates—or global SLAM loop closures—are indispensable for long-horizon benchtop transport.

### 3. Mahalanobis $\chi^2$ innovation outlier gating

Because a Gaussian likelihood assigns vanishing probability density to extreme outliers, a single false reflection or swapped barcode ID with huge innovation $\boldsymbol{\nu}_t$ pulls the EKF mean sharply off track unless gated beforehand. Under the null hypothesis that $\mathbf{z}_t$ is a valid inlier observation, $\boldsymbol{\nu}_t \sim \mathcal{N}(\mathbf{0}, S_t)$, so the squared **Mahalanobis distance** follows a chi-square distribution with $m = \dim(\mathbf{z}_t)$ degrees of freedom:

$$
d_M^2 = \boldsymbol{\nu}_t^T S_t^{-1} \boldsymbol{\nu}_t \sim \chi_m^2.
$$

For scalar 1D measurements ($m = 1$), $d_M^2 = \nu^2 / S$: rejecting any measurement with $d_M^2 > 9.0$ corresponds to a $3\sigma$ innovation gate ($99.73\%$ inlier acceptance), while $d_M^2 > 3.84$ sets a $95\%$ gate. Gating protects the filter from catastrophic single-step jumps without artificially inflating $Q_t$.

## Fully worked example

Audit a synthetic 1D optical-rail lab shuttle navigating between two automated pipetting stations:

1. **Open-loop odometry drift across $N = 16$ blind steps:**
   Starting from initial docking variance $\sigma_0^2 = 4.0\ \mathrm{mm^2}$ ($\sigma_0 = 2.0\ \mathrm{mm}$), each $0.10\ \mathrm{m}$ drive increment injects independent encoder slip variance $\sigma_w^2 = 9.0\ \mathrm{mm^2}$. After $16$ steps without visual landmarks,
   $$
   \sigma_{16}^2 = 4.0 + 16(9.0) = 4.0 + 144.0 = 148.0\ \mathrm{mm^2}, \qquad \sigma_{16} = \sqrt{148.0} = 12.17\ \mathrm{mm}.
   $$
   A $12.17\ \mathrm{mm}$ ($1\sigma$) uncertainty easily exceeds typical plate-nest mechanical chamfers, proving open-loop travel cannot dock accurately.

2. **Kalman update with a valid optical beacon reading:**
   At an intermediate station, the EKF predicts $\bar{x} = 100.0\ \mathrm{mm}$ with predicted variance $\bar{\sigma}^2 = 16.0\ \mathrm{mm^2}$ ($\bar{\sigma} = 4.0\ \mathrm{mm}$). An overhead fiducial beacon observes $z = 106.0\ \mathrm{mm}$ with measurement variance $Q = 9.0\ \mathrm{mm^2}$ ($\sigma_z = 3.0\ \mathrm{mm}$):
   - Innovation and innovation variance: $\nu = 106.0 - 100.0 = +6.0\ \mathrm{mm}$, $S = 16.0 + 9.0 = 25.0\ \mathrm{mm^2}$.
   - Mahalanobis outlier check:
     $$
     d_M^2 = \frac{6.0^2}{25.0} = \frac{36.0}{25.0} = 1.44 < 9.0 \implies \text{accepted inlier}.
     $$
   - Optimal Kalman gain:
     $$
     K = \frac{16.0}{25.0} = 0.640.
     $$
   - Posterior mean and standard deviation:
     $$
     \hat{x} = 100.0 + 0.640(6.0) = 103.84\ \mathrm{mm}, \qquad \sigma_{\mathrm{post}}^2 = (1 - 0.640)(16.0) = 5.76\ \mathrm{mm^2} \implies \sigma_{\mathrm{post}} = 2.40\ \mathrm{mm}.
     $$
   Verify precision addition: $1/16 + 1/9 = 25/144 \implies \sigma_{\mathrm{post}}^2 = 144/25 = 5.76\ \mathrm{mm^2}$, strictly sharper than both prior ($4.0\ \mathrm{mm}$) and sensor ($3.0\ \mathrm{mm}$)!

3. **Mahalanobis rejection of a corrupted reflection reading:**
   If a glossy stainless shield produces a spurious measurement $z_{\mathrm{bad}} = 125.0\ \mathrm{mm}$ at the same prior ($\nu = +25.0\ \mathrm{mm}$, $S = 25.0\ \mathrm{mm^2}$), $d_M^2 = 25.0^2 / 25.0 = 25.0 > 9.0$ ($5\sigma$ violation)—the gate rejects the reading cleanly before it can drag $\hat{x}$ by $+16.0\ \mathrm{mm}$!

## Regimes and model breakdown

The EKF fails in three critical robotic regimes: (1) **multimodal ambiguity** (such as the "kidnapped robot" problem or two identical lab corridors), because a unimodal Gaussian cannot represent two disjoint belief hypotheses simultaneously—requiring a Monte Carlo **Particle Filter** instead; (2) **large heading uncertainty**, where trigonometric functions $\cos\theta, \sin\theta$ bend strongly across $\pm 2\sigma_\theta$ so first-order EKF Jacobians systematically underestimate true uncertainty (producing an **overconfident, inconsistent** covariance matrix that triggers false Mahalanobis rejections—mitigated by Unscented Kalman Filters or invariant EKFs on Lie groups); and (3) **correlated repeated static errors** (such as a fixed wheel-diameter bias), which violate the EKF's independent zero-mean white-noise assumption unless explicitly augmented into the state vector. All filtering models here are synthetic teaching examples and provide no operational robot certification.
