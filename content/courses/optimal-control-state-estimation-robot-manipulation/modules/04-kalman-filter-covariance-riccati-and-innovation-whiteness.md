# Optimal Linear State Estimation: Kalman Filter Covariance Propagation, Steady-State Riccati & Innovation Whiteness

## Learning aims

Full-state LQR assumes every position, velocity, and internal disturbance state $x_k$ is known cleanly and instantaneously at every control tick. On real robotic manipulators, optical or magnetic encoders measure joint angles $q_k$ directly—quantized and corrupted by electrical noise—while joint velocities $\dot{q}_k$, end-effector pose offsets, and external contact biases must be reconstructed indirectly from noisy, delayed, multi-rate sensors. Naive finite differencing $(q_k - q_{k-1}) / T_s$ amplifies encoder quantization noise by $1 / T_s$ ($1000\times$ at $1\ \mathrm{kHz}$!), flooding torque loops with chatter.

The **Kalman filter** solves minimum-mean-square-error (MMSE) linear state estimation recursively by fusing a physics-based dynamical prediction with live sensor measurements weighted precisely by their relative uncertainty covariances. Beyond writing the standard predict–update recursion, rigorous engineering deployment requires four deeper pillars: deriving the optimal Kalman gain via variance minimization, protecting covariance positive-semidefiniteness against embedded floating-point roundoff via the **Joseph stabilized form**, exploiting **LQR–Kalman duality** to compute steady-state estimation RMSE and observer bandwidth analytically from CARE/DARE, and auditing live estimator health via **innovation whiteness** and **Normalized Innovation Squared (NIS)** $\chi^2$ consistency tests.

## Stochastic linear-Gaussian state-space model

Consider a discrete-time linear dynamic system driven by zero-mean white Gaussian process noise $w_k \sim \mathcal{N}(0, Q)$ and observed through sensor noise $v_k \sim \mathcal{N}(0, R)$ (uncorrelated with each other and with initial state $x_0 \sim \mathcal{N}(\hat{x}_0, P_0)$):

$$
x_{k+1} = A x_k + B u_k + w_k, \qquad y_k = H x_k + v_k.
$$

Maintain at each step $k$ the **a priori** (predicted) mean and error covariance $(\hat{x}_k^-, P_k^-)$ before reading $y_k$, and the **a posteriori** (updated) mean and covariance $(\hat{x}_k^+, P_k^+)$ after assimilating $y_k$. During the **time-update (predict) step**, state uncertainty expands through the plant dynamics and additive process noise $Q$:

$$
\hat{x}_k^- = A \hat{x}_{k-1}^+ + B u_{k-1}, \qquad P_k^- = A P_{k-1}^+ A^\top + Q.
$$

When measurement $y_k$ arrives, form the **innovation (measurement residual)** $\nu_k \equiv y_k - H \hat{x}_k^-$ and apply a linear correction $\hat{x}_k^+ = \hat{x}_k^- + K_k \nu_k$.

## Derivation: Joseph form, optimal Kalman gain, steady-state CARE duality, and NIS whiteness

### 1. Joseph-form covariance update and exact optimal Kalman gain

Define estimation errors $e_k^- = x_k - \hat{x}_k^-$ and $e_k^+ = x_k - \hat{x}_k^+$. Substituting $y_k = H x_k + v_k$ into the linear update yields the exact error propagation identity for *any* gain matrix $K_k$:

$$
e_k^+ = (I - K_k H)\,e_k^- - K_k v_k.
$$

Because prior error $e_k^-$ is uncorrelated with fresh measurement noise $v_k$, taking the expectation $\mathbb{E}[e_k^+ (e_k^+)^\top]$ immediately gives the **Joseph stabilized covariance update**:

$$
P_k^+ = (I - K_k H)\,P_k^-\,(I - K_k H)^\top + K_k R K_k^\top.
$$

Notice two critical virtues of the Joseph form over the textbook shortcut $P_k^+ = (I - K_k H) P_k^-$: first, it remains **exact** even when $K_k$ is suboptimal or perturbed; second, because it sums two symmetric congruent positive-semidefinite matrices, finite-precision arithmetic cannot accidentally flip an eigenvalue negative and crash a downstream Cholesky solver!

Now minimize total posterior error variance $\mathrm{tr}(P_k^+)$ with respect to $K_k$ by setting the matrix gradient to zero:

$$
\frac{\partial\,\mathrm{tr}(P_k^+)}{\partial K_k} = -2(I - K_k H) P_k^- H^\top + 2 K_k R = 0 \implies K_k\bigl(H P_k^- H^\top + R\bigr) = P_k^- H^\top.
$$

Defining the **innovation covariance** $S_k \equiv H P_k^- H^\top + R$, the unique MMSE optimal **Kalman gain** is:

$$
K_k = P_k^- H^\top S_k^{-1} = P_k^- H^\top\bigl(H P_k^- H^\top + R\bigr)^{-1}.
$$

For a scalar measurement ($H$, prior variance $P_{\mathrm{prior}}$, sensor variance $R_m$), this reduces to the clean rational expression:

$$
K_k = \frac{P_{\mathrm{prior}}\,H}{H^2 P_{\mathrm{prior}} + R_m}, \qquad P_{\mathrm{post}} = \frac{P_{\mathrm{prior}}\,R_m}{H^2 P_{\mathrm{prior}} + R_m}.
$$

Inspect the two limits: when the sensor is very accurate ($R_m \ll H^2 P_{\mathrm{prior}}$), $K_k \to 1 / H$ and the filter trusts the fresh measurement; when the sensor is very noisy ($R_m \gg H^2 P_{\mathrm{prior}}$), $K_k \to 0$ and the filter coasts on its model prediction.

### 2. Steady-state continuous-time Kalman CARE and LQR duality

In continuous time, consider $\dot{x} = A x + w$ (process noise spectral density $Q_w$) and $y = C x + v$ (sensor spectral density $R_v$). Steady-state error covariance $P_\infty$ and continuous Kalman observer gain $L_\infty = P_\infty C^\top R_v^{-1}$ satisfy the **estimator CARE**:

$$
A P_\infty + P_\infty A^\top + Q_w - P_\infty C^\top R_v^{-1} C P_\infty = 0.
$$

Comparing directly with Lesson 3's controller CARE ($A^\top P + P A + Q - P B R^{-1} B^\top P = 0$) reveals exact **LQR–Kalman duality**: replacing $(A, B, Q, R)$ by $(A^\top, C^\top, Q_w, R_v)$ maps regulator synthesis into optimal estimator synthesis! Under detectability of $(A, C)$ and stabilizability of $(A, Q_w^{1/2})$, a unique stabilizing $P_\infty \succeq 0$ exists. For our scalar damped position process $\dot{x} = -a_e x + w$ ($a_e \ge 0$) with $y = x + v$, the estimator CARE $-2 a_e P_\infty + q_w - P_\infty^2 / r_v = 0$ solves cleanly to:

$$
L_\infty = \frac{P_\infty}{r_v} = -a_e + \sqrt{a_e^2 + \frac{q_w}{r_v}}, \qquad P_\infty = r_v\,L_\infty, \qquad \sigma_x = \sqrt{P_\infty}.
$$

### 3. Innovation whiteness and Normalized Innovation Squared (NIS)

A central theorem of Kalman filtering states that if the linear-Gaussian model $(A, H, Q, R)$ matches reality, the innovation sequence $\{\nu_k\}$ is **zero-mean, temporally uncorrelated (white) Gaussian noise** with covariance $S_k$. Consequently, the dimensionless **Normalized Innovation Squared (NIS)** statistic follows a $\chi^2$ distribution with $m_y = \dim(y_k)$ degrees of freedom:

$$
\mathrm{NIS}_k \equiv \nu_k^\top S_k^{-1} \nu_k \sim \chi^2(m_y), \qquad \mathbb{E}[\mathrm{NIS}_k] = m_y.
$$

Monitoring time-averaged NIS and lag-1 innovation autocorrelation provides a live, ground-truth-free health gauge: persistent $\mathrm{NIS} \gg m_y$ or strongly correlated innovations immediately flags unmodeled sensor bias, underestimated $Q$, or dynamic model mismatch!

## Fully worked example

Verify five Kalman estimation calculations matching our Module 4 practice bank:

1. **Scalar posterior variance update ($P_{\mathrm{prior}} = 4.00\ \mathrm{mm^2}$, $R = 1.00\ \mathrm{mm^2}$, $H = 1$):**
   Kalman gain is $K = 4.00 / (4.00 + 1.00) = 0.800$, yielding posterior variance:
   $$
   P_{\mathrm{post}} = (1 - 0.800)(4.00) = 0.800\ \mathrm{mm^2}.
   $$
   (With $P_{\mathrm{prior}} = 6.00\ \mathrm{mm^2}$ and $R = 4.00\ \mathrm{mm^2}$, $K = 0.600$ gives $P_{\mathrm{post}} = 2.40\ \mathrm{mm^2}$.)

2. **Scalar state measurement update ($\hat{x}^- = 10.0\ \mathrm{mm}$, $y_k = 12.4\ \mathrm{mm}$, $K_k = 0.750$):**
   $$
   \hat{x}^+ = 10.0 + 0.750(12.4 - 10.0) = 10.0 + 1.80 = 11.8\ \mathrm{mm}.
   $$

3. **Steady-state continuous Kalman RMSE ($a_e = 6.00\ \mathrm{s^{-1}}$, $q_w = 64.0\ \mathrm{mm^2/s}$, $r_v = 1.00\ \mathrm{mm^2\cdot s}$):**
   $$
   L_\infty = -6.00 + \sqrt{36.0 + 64.0} = 4.00\ \mathrm{s^{-1}}, \qquad P_\infty = 1.00(4.00) = 4.00\ \mathrm{mm^2} \implies \sigma_x = 2.00\ \mathrm{mm}.
   $$

4. **Joseph-form covariance check with suboptimal gain ($P_{\mathrm{prior}} = 4.00\ \mathrm{mm^2}$, $R = 2.00\ \mathrm{mm^2}$, $K = 0.500$):**
   $$
   P_{\mathrm{post}} = (1 - 0.500)^2(4.00) + (0.500)^2(2.00) = 1.00 + 0.50 = 1.50\ \mathrm{mm^2}.
   $$
   (Compare with optimal $K^* = 4 / 6 = 0.667$, which achieves slightly lower $P^* = 1.333\ \mathrm{mm^2}$!)

5. **NIS consistency check ($\nu_k = 1.50\ \mathrm{mm}$, $P_{\mathrm{prior}} = 0.360\ \mathrm{mm^2}$, $R = 0.640\ \mathrm{mm^2}$):**
   Innovation variance is $S_k = 0.360 + 0.640 = 1.000\ \mathrm{mm^2}$, giving:
   $$
   \mathrm{NIS}_k = \frac{(1.50)^2}{1.000} = 2.25.
   $$

## Regimes and model breakdown

Four failure modes break naive linear Kalman filters on physical manipulators:
- **Zero-process-noise ($Q = 0$) filter divergence:** If a designer sets $Q = 0$ trusting a nominal CAD model too heavily, $P_k \to 0$ and $K_k \to 0$, causing the filter to ignore incoming sensors while unmodeled friction or thermal drift pulls the true state away unchecked.
- **Unmodeled sensor bias:** Constant accelerometer or wrist force-torque zero-offset bias violates zero-mean $v_k$, inflating empirical MSE by $+b^2$ (demonstrated directly in Lesson 13 Lab 1 row `K6`) unless the bias is augmented into the state vector!
- **Heavy-tailed outliers:** Gaussian likelihood assumes exponentially vanishing tails; a single spurious camera or sonar spike can yank $\hat{x}_k^+$ wildly off course unless Mahalanobis NIS gating ($\mathrm{NIS}_k > \chi^2_{\mathrm{thresh}}$) rejects outliers.
- **Nonlinear kinematics & non-Gaussian posteriors:** Curved trigonometry, contact switches, and symmetric localization ambiguities exceed linear-Gaussian scope, demanding EKF, UKF, or particle filters (Lesson 6).

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
