# Mobile-Robot Kinematics and EKF Localization: Differential Drive and Covariance Updates

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Differential-Drive Chassis Kinematics and Nonholonomic Constraints

A planar two-wheel differential-drive mobile robot with wheel radius $r$ and axle track width $b$ maps right and left wheel angular speeds $(\omega_R, \omega_L)$ into body forward speed $v$ and yaw rate $\omega$:

$$v = \frac{r(\omega_R + \omega_L)}{2}, \qquad \omega = \frac{r(\omega_R - \omega_L)}{b}.$$

In inertial frame $(x, y, \theta)^T \in SE(2)$, the continuous unicycle motion model is $\dot{x} = v\cos\theta$, $\dot{y} = v\sin\theta$, $\dot{\theta} = \omega$. Notice that rolling without lateral slip imposes the non-integrable (nonholonomic) velocity constraint $-\dot{x}\sin\theta + \dot{y}\cos\theta = 0$: the robot cannot slide instantaneously sideways, even though parallel-parking maneuvers can still reach every $(x, y, \theta)$ pose in $SE(2)$.

## 2. Extended Kalman Filter (EKF) Prediction and Linearized Jacobians

Over discrete step $\Delta t$, Euler odometry advances the state estimate $\hat{x}_k = [\hat{x}, \hat{y}, \hat{\theta}]^T$ by $\hat{x}_{k|k-1} = f(\hat{x}_{k-1}, u_k)$. Propagating state uncertainty requires linearizing $f$ with respect to state $x$ to form the state-transition Jacobian $F_k = \frac{\partial f}{\partial x}\big|_{\hat{x}_{k-1}}$:

$$F_k = \begin{bmatrix} 1 & 0 & -v \Delta t \sin\hat{\theta} \\ 0 & 1 & +v \Delta t \cos\hat{\theta} \\ 0 & 0 & 1 \end{bmatrix}, \qquad P_{k|k-1} = F_k P_{k-1|k-1} F_k^T + Q_k,$$

where $Q_k \succeq 0$ captures odometry slip and process noise. During pure dead-reckoning without external landmark observations, $P_{k|k-1}$ grows monotonically as noise accumulates.

## 3. EKF Measurement Update and Joseph-Form Covariance Preservation

When an exteroceptive sensor delivers measurement $z_k = h(x_k) + \nu_k$ with noise covariance $R_k$ and linearized observation Jacobian $H_k = \frac{\partial h}{\partial x}\big|_{\hat{x}_{k|k-1}}$, the EKF computes innovation covariance $S_k$, Kalman gain $K_k$, and posterior state/covariance updates:

$$S_k = H_k P_{k|k-1} H_k^T + R_k, \qquad K_k = P_{k|k-1} H_k^T S_k^{-1}, \qquad \hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k\bigl(z_k - h(\hat{x}_{k|k-1})\bigr).$$

While algebraic equivalence writes $P_{k|k} = (I - K_k H_k)P_{k|k-1}$, numerical implementations often adopt the symmetric Joseph form $P_{k|k} = (I - K_k H_k)P_{k|k-1}(I - K_k H_k)^T + K_k R_k K_k^T$ to preserve symmetry and positive semi-definiteness under finite floating-point precision.

## 4. Worked Example: Differential-Drive Chassis and 1D EKF Update

1. **Differential drive:** Given $r = 0.10\text{ m}$, $b = 0.50\text{ m}$, $\omega_R = 8.00\text{ rad/s}$, and $\omega_L = 6.00\text{ rad/s}$:
   $$v = \frac{0.10(8.00 + 6.00)}{2} = 0.700\text{ m/s}, \qquad \omega = \frac{0.10(8.00 - 6.00)}{0.50} = 0.400\text{ rad/s}.$$
2. **Scalar EKF step ($H = 1$):** Suppose prior prediction gives $\hat{x}_{k|k-1} = 5.20\text{ m}$ and $P_{k|k-1} = 0.0800\text{ m}^2$ (from $P_{k-1}=0.065 + Q=0.015$), and a range measurement returns $z_k = 5.45\text{ m}$ with $R = 0.0200\text{ m}^2$:
   $$K = \frac{0.0800}{0.0800 + 0.0200} = 0.800, \qquad \hat{x}_{k|k} = 5.20 + 0.800(5.45 - 5.20) = 5.400\text{ m},$$
   $$P_{k|k} = (1 - 0.800)(0.0800) = 0.0160\text{ m}^2.$$

## 5. Model Boundaries

Because EKF relies on first-order Taylor linearization around a single Gaussian mean, severe heading errors or multimodal data-association ambiguities can cause filter divergence. Synthetic EKF models carry no autonomous mobile robot safety or public-road deployment approval.
