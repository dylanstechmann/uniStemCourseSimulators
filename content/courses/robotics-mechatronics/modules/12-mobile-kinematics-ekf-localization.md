# Mobile-Robot Kinematics and EKF Localization: Differential Drive and Covariance Updates

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Planar Differential-Drive Kinematics

A two-wheel differential-drive mobile robot with wheel radius $r$ and axle track width $b$ translates right and left wheel angular velocities $(\omega_R, \omega_L)$ into body-frame forward speed $v$ and yaw rate $\omega$:

$$v = \frac{r(\omega_R + \omega_L)}{2}, \qquad \omega = \frac{r(\omega_R - \omega_L)}{b}.$$

In inertial pose coordinates $x = (x, y, \theta)^T \in SE(2)$, the continuous unicycle kinematic equations are $\dot{x} = v\cos\theta$, $\dot{y} = v\sin\theta$, and $\dot{\theta} = \omega$. When $\omega \neq 0$, the robot pivots instantaneously about the Instantaneous Center of Curvature (ICC) located along the wheel axle at signed turning radius $R_{\text{ICC}} = v/\omega = \frac{b}{2}\frac{\omega_R + \omega_L}{\omega_R - \omega_L}$.

## 2. First-Principles Derivation

### 2.1 Nonholonomic Kinematic Constraint and Lie-Bracket Controllability

Rolling without sideways tire slip requires the velocity component perpendicular to the chassis heading vector $(\cos\theta, \sin\theta)^T$ to vanish at every instant. Projecting $(\dot{x}, \dot{y})^T$ onto the lateral unit normal $(\sin\theta, -\cos\theta)^T$ gives the Pfaffian velocity constraint:

$$\dot{x}\sin\theta - \dot{y}\cos\theta = 0 \quad \Longleftrightarrow \quad A(x)\,\dot{x} = \begin{bmatrix} \sin\theta & -\cos\theta & 0 \end{bmatrix} \begin{bmatrix} \dot{x} \\ \dot{y} \\ \dot{\theta} \end{bmatrix} = 0.$$

Is this constraint **holonomic** (integrable into a geometric restriction $h(x, y, \theta) = \text{const}$ that reduces reachable configuration dimension) or **nonholonomic**? If an integrating factor $\mu(x, y, \theta) \neq 0$ existed such that $\mu(\sin\theta\,dx - \cos\theta\,dy) = dh$, then mixed partials of $h$ would satisfy the Frobenius integrability test $\mathbf{a} \cdot (\nabla \times \mathbf{a}) = 0$ for $\mathbf{a} = (\sin\theta, -\cos\theta, 0)^T$. Evaluating directly:

$$\nabla \times \mathbf{a} = \begin{bmatrix} \partial_y(0) - \partial_\theta(-\cos\theta) \\ \partial_\theta(\sin\theta) - \partial_x(0) \\ \partial_x(-\cos\theta) - \partial_y(\sin\theta) \end{bmatrix} = \begin{bmatrix} -\sin\theta \\ \cos\theta \\ 0 \end{bmatrix} \quad \Longrightarrow \quad \mathbf{a} \cdot (\nabla \times \mathbf{a}) = -\sin^2\theta - \cos^2\theta = -1 \neq 0.$$

Equivalently, writing the driftless system $\dot{x} = g_1(x)v + g_2(x)\omega$ with vector fields $g_1 = (\cos\theta, \sin\theta, 0)^T$ and $g_2 = (0, 0, 1)^T$, their Lie bracket is:

$$[g_1, g_2] = \frac{\partial g_2}{\partial x} g_1 - \frac{\partial g_1}{\partial x} g_2 = 0 - \begin{bmatrix} -\sin\theta \\ \cos\theta \\ 0 \end{bmatrix} = \begin{bmatrix} \sin\theta \\ -\cos\theta \\ 0 \end{bmatrix}.$$

Because $\det\bigl([g_1,\; g_2,\; [g_1, g_2]]\bigr) = -1 \neq 0$ everywhere, the constraint is strictly **nonholonomic**: the robot cannot slide directly sideways at any instant, yet alternating forward/backward motion and steering (parallel parking) generates net displacement along $[g_1, g_2]$ and reaches every pose in $SE(2)$.

### 2.2 Wheel-Odometry Linearization and Covariance Propagation

Discretizing over sample interval $\Delta t$ with noisy odometry inputs $u_k = (v_k, \omega_k)^T$ and input noise covariance $\Sigma_u = \text{diag}(\sigma_v^2, \sigma_\omega^2)$ gives the nonlinear transition $x_k = f(x_{k-1}, u_k) + w_k$:

$$f(x_{k-1}, u_k) = \begin{bmatrix} x_{k-1} + v_k \Delta t \cos\theta_{k-1} \\ y_{k-1} + v_k \Delta t \sin\theta_{k-1} \\ \theta_{k-1} + \omega_k \Delta t \end{bmatrix}.$$

Expanding $f$ to first order around prior mean $\hat{x}_{k-1|k-1}$ defines the **state-transition Jacobian** $F_k = \frac{\partial f}{\partial x}\big|_{\hat{x}_{k-1}}$ and **control-input Jacobian** $G_k = \frac{\partial f}{\partial u}\big|_{\hat{x}_{k-1}}$:

$$F_k = \begin{bmatrix} 1 & 0 & -v_k \Delta t \sin\hat{\theta} \\ 0 & 1 & +v_k \Delta t \cos\hat{\theta} \\ 0 & 0 & 1 \end{bmatrix}, \qquad G_k = \begin{bmatrix} \Delta t \cos\hat{\theta} & 0 \\ \Delta t \sin\hat{\theta} & 0 \\ 0 & \Delta t \end{bmatrix}.$$

Propagating estimation error $\tilde{x}_{k|k-1} \approx F_k \tilde{x}_{k-1|k-1} + G_k \delta u_k + w_k$ yields the **EKF prior covariance update**:

$$P_{k|k-1} = F_k P_{k-1|k-1} F_k^T + Q_k, \qquad Q_k = G_k \Sigma_u G_k^T + Q_{\text{add}}.$$

Look at the physical geometry revealed by $F_k P_{k-1|k-1} F_k^T$ when driving straight along $+x$ ($\hat{\theta} = 0$, diagonal prior $P = \text{diag}(P_{xx}, P_{yy}, P_{\theta\theta})$):

$$\left(P_{k|k-1}\right)_{xx} = P_{xx} + Q_{xx}, \qquad \left(P_{k|k-1}\right)_{yy} = P_{yy} + (v_k \Delta t)^2 P_{\theta\theta} + Q_{yy}, \qquad \left(P_{k|k-1}\right)_{y\theta} = (v_k \Delta t)\,P_{\theta\theta}.$$

Heading uncertainty $P_{\theta\theta}$ couples directly into cross-track lateral position variance scaled **quadratically** by travel distance $(v_k \Delta t)^2$, creating the characteristic "banana-shaped" dead-reckoning uncertainty cloud whenever exteroceptive landmark measurements are absent.

### 2.3 EKF Measurement Update and Joseph-Form Covariance Derivation

When a sensor returns measurement $z_k = h(x_k) + \nu_k$ ($\text{Cov}(\nu_k) = R_k \succ 0$), linearize $h$ around $\hat{x}_{k|k-1}$ via $H_k = \frac{\partial h}{\partial x}\big|_{\hat{x}_{k|k-1}}$ and update state linearly with gain matrix $K_k$:

$$\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k\bigl(z_k - h(\hat{x}_{k|k-1})\bigr).$$

Form the posterior error $\tilde{x}_{k|k} = x_k - \hat{x}_{k|k} \approx (I - K_k H_k)\tilde{x}_{k|k-1} - K_k \nu_k$. Since prior error $\tilde{x}_{k|k-1}$ and measurement noise $\nu_k$ are uncorrelated, taking $\mathbb{E}[\tilde{x}_{k|k}\tilde{x}_{k|k}^T]$ produces the **exact Joseph-form posterior covariance** valid for ANY gain $K_k$:

$$P_{k|k} = \left(I - K_k H_k\right) P_{k|k-1} \left(I - K_k H_k\right)^T + K_k R_k K_k^T.$$

Now derive the optimal Kalman gain by minimizing total mean-squared estimation error $\text{tr}(P_{k|k})$ with respect to $K_k$. Using matrix calculus identities $\frac{\partial}{\partial K}\text{tr}(K A K^T) = 2 K A$ (for symmetric $A$) and $\frac{\partial}{\partial K}\text{tr}(K B) = B^T$:

$$\frac{\partial\,\text{tr}(P_{k|k})}{\partial K_k} = -2\left(I - K_k H_k\right) P_{k|k-1} H_k^T + 2 K_k R_k = 0 \quad \Longrightarrow \quad K_k\left(H_k P_{k|k-1} H_k^T + R_k\right) = P_{k|k-1} H_k^T.$$

Defining the innovation covariance $S_k = H_k P_{k|k-1} H_k^T + R_k$ yields the **Kalman gain** $K_k = P_{k|k-1} H_k^T S_k^{-1}$. Substituting this optimal $K_k$ into the Joseph form collapses the last two terms to the textbook algebraic shortcut $P_{k|k} = (I - K_k H_k)P_{k|k-1}$. However, in finite-precision floating-point arithmetic, subtracting $K_k H_k P_{k|k-1}$ can lose symmetry or produce negative eigenvalues when $R_k$ is tiny; the **Joseph form** is a sum of two symmetric positive semi-definite quadratic congruences, guaranteeing symmetry and PSD stability even under roundoff error or suboptimal gains.

## 3. Quantitative Scaling & Regime Comparison

| Localization / Update Regime | Governing Expression | Uncertainty Scaling | Failure / Breakdown Mode | Engineering Countermeasure |
| --- | --- | --- | --- | --- |
| Pure wheel dead-reckoning | $P_{yy} \mathrel{+}= (v\Delta t)^2 P_{\theta\theta}$ | Lateral variance grows quadratically in travel | Heading bias & wheel slip cause unbounded drift | Fuse IMU yaw rate + periodic landmark fixes |
| High-precision sensor ($R \ll H P H^T$) | $K \to H^{-1}$, $P_{k|k} \to (H^T R^{-1} H)^{-1}$ | Posterior pinned to sensor noise $R$ | Standard $(I - KH)P$ risks negative-eigenvalue roundoff | Use symmetric Joseph form or square-root filter |
| Noisy sensor ($R \gg H P H^T$) | $K \to 0$, $P_{k|k} \to P_{k|k-1}$ | Filter trusts motion prediction over sensor | Slow correction if prior mean is biased | Check innovation gate (NIS) for outlier rejection |
| Strong heading error ($\sigma_\theta \gtrsim 20^\circ$) | $F_k$ linearized at wrong $\hat{\theta}$ | First-order Jacobian underestimates arc curvature | EKF inconsistency / overconfident covariance | Unscented KF (UKF), Lie-group IEKF, or particle filter |

## 4. Worked Example: Differential-Drive Rates, Covariance Growth, and 1D EKF Update

1. **Differential-drive chassis ($r = 0.10\text{ m}$, $b = 0.50\text{ m}$, $\omega_R = 8.00\text{ rad/s}$, $\omega_L = 6.00\text{ rad/s}$):**
   $$v = \frac{0.10(8.00 + 6.00)}{2} = 0.700\text{ m/s}, \qquad \omega = \frac{0.10(8.00 - 6.00)}{0.50} = 0.400\text{ rad/s}, \qquad R_{\text{ICC}} = \frac{0.700}{0.400} = 1.75\text{ m}.$$
2. **Unicycle EKF covariance propagation along $+x$ ($\hat{\theta} = 0$):** Suppose $P_{k-1|k-1} = \text{diag}(0.040\text{ m}^2,\; 0.040\text{ m}^2,\; 0.020\text{ rad}^2)$, $v = 1.50\text{ m/s}$, $\Delta t = 2.00\text{ s}$ ($v\Delta t = 3.00\text{ m}$), and $Q_k = \text{diag}(0.010\text{ m}^2,\; 0.015\text{ m}^2,\; 0.0040\text{ rad}^2)$. With $F_k = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 3.00 \\ 0 & 0 & 1 \end{bmatrix}$:
   $$\left(P_{k|k-1}\right)_{yy} = 0.040 + (3.00)^2(0.020) + 0.015 = 0.040 + 0.180 + 0.015 = 0.235\text{ m}^2,$$
   nearly $6\times$ the initial lateral variance, whereas $(P_{k|k-1})_{xx} = 0.050\text{ m}^2$.
3. **Scalar EKF update ($H = 1$):** From prior $\hat{x}_{k|k-1} = 5.20\text{ m}$, $P_{k|k-1} = 0.0800\text{ m}^2$ and measurement $z_k = 5.45\text{ m}$, $R = 0.0200\text{ m}^2$:
   $$K = \frac{0.0800}{0.0800 + 0.0200} = 0.800, \qquad \hat{x}_{k|k} = 5.20 + 0.800(5.45 - 5.20) = 5.400\text{ m},$$
   and Joseph check confirms $P_{k|k} = (0.200)^2(0.0800) + (0.800)^2(0.0200) = 0.0032 + 0.0128 = 0.0160\text{ m}^2$.

## 5. Model Breakdown & Hardware Confounders

- **Wheel slip, tire wear, and floor non-flatness:** Unequal effective wheel radii ($r_R \neq r_L$) from asymmetric load or tire wear inject systematic heading curvature bias that violates zero-mean Gaussian process noise $w_k$, requiring online calibration or IMU-fused odometry.
- **Multimodal ambiguity and false landmark association:** An EKF maintains a single unimodal Gaussian hypothesis; matching a range-bearing measurement to the wrong symmetric corridor pillar permanently corrupts $\hat{x}$ unless protected by Mahalanobis innovation gating ($\text{NIS} = y^T S^{-1} y < \chi^2_\alpha$) or Monte Carlo particle localization (AMCL).
- **Heading angle wrapping and scope boundary:** Subtracting raw angles without wrapping innovations onto $(-\pi, \pi]$ causes violent $2\pi$ filter jumps across the branch cut. Synthetic EKF localization models provide no autonomous mobile robot safety certification or public-road deployment approval.
