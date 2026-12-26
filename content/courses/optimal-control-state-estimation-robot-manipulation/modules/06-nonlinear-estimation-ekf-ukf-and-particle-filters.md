# Nonlinear State Estimation: Extended Kalman Filter (EKF), Unscented Kalman Filter (UKF) & Particle Filter Resampling

## Learning aims

Manipulator forward kinematics, mobile-base odometry, range–bearing beacons, and contact-force geometry are inherently **nonlinear**: polar measurements $r = \sqrt{x^2 + y^2}$ bend circles into curved manifolds, rigid-body rotations live on $SO(3)$, and symmetric corridors generate bimodal localization hypotheses. When either process dynamics $x_{k+1} = f(x_k, u_k) + w_k$ or measurement map $y_k = h(x_k) + v_k$ is nonlinear, a Gaussian prior mapped through $f$ or $h$ is no longer Gaussian, so exact Bayesian posterior propagation has no closed-form finite-dimensional recursion.

Practicing robotics engineers therefore choose among three canonical nonlinear Bayesian filters spanning a sharp accuracy-versus-compute spectrum: the **Extended Kalman Filter (EKF)** via local first-order Taylor Jacobians, the **Unscented Kalman Filter (UKF)** via deterministic $2 n + 1$ sigma-point propagation capturing curvature bias without analytic derivatives, and **Sequential Monte Carlo Particle Filters** representing arbitrary non-Gaussian and multimodal posteriors via weighted sample clouds governed by **effective sample size** $N_{\mathrm{eff}}$ and adaptive systematic resampling. Knowing when EKF curvature bias triggers covariance overconfidence, how UKF captures exact quadratic means, and why particle filters collapse in high state dimensions prevents catastrophic estimation failures in autonomous manipulation.

## The nonlinear Bayesian filtering recursion

For nonlinear discrete dynamics $x_{k+1} = f(x_k, u_k) + w_k$ ($w_k \sim \mathcal{N}(0, Q)$) and observation $y_k = h(x_k) + v_k$ ($v_k \sim \mathcal{N}(0, R)$), the exact Chapman–Kolmogorov prediction and Bayes measurement update are:

$$
p(x_k \mid y_{1:k-1}) = \int p(x_k \mid x_{k-1}, u_{k-1})\,p(x_{k-1} \mid y_{1:k-1})\,dx_{k-1}, \qquad p(x_k \mid y_{1:k}) \propto p(y_k \mid x_k)\,p(x_k \mid y_{1:k-1}).
$$

Because these integrals cannot be evaluated analytically in general, EKF, UKF, and particle filters approximate the prior and posterior densities through linearization, deterministic quadrature, or Monte Carlo importance sampling.

## Derivation: EKF Jacobians, UKF sigma points, and particle-filter $N_{\mathrm{eff}}$

### 1. Extended Kalman Filter (EKF) and first-order curvature bias

The EKF keeps the exact nonlinear functions for mean prediction ($\hat{x}_k^- = f(\hat{x}_{k-1}^+, u_{k-1})$ and $\hat{y}_k^- = h(\hat{x}_k^-)$), while linearizing covariance propagation around the current state estimate via first-order Jacobian matrices $F_{k-1} = \partial f / \partial x |_{\hat{x}_{k-1}^+}$ and $H_k = \partial h / \partial x |_{\hat{x}_k^-}$:

$$
P_k^- = F_{k-1} P_{k-1}^+ F_{k-1}^\top + Q, \qquad S_k = H_k P_k^- H_k^\top + R, \qquad K_k = P_k^- H_k^\top S_k^{-1}.
$$

For a planar range beacon at the origin measuring $h(x, y) = \sqrt{x^2 + y^2}$, the EKF measurement Jacobian is:

$$
H = \begin{bmatrix} \dfrac{\partial h}{\partial x} & \dfrac{\partial h}{\partial y} \end{bmatrix} = \begin{bmatrix} \dfrac{x}{\sqrt{x^2 + y^2}} & \dfrac{y}{\sqrt{x^2 + y^2}} \end{bmatrix}.
$$

Similarly, mapping polar range–bearing coordinates $(r, \theta)$ to Cartesian position $(x, y) = (r \cos\theta,\, r \sin\theta)$ gives Jacobian $J_{\mathrm{polar}} = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}$. At $\theta = 0$ with bearing uncertainty $\sigma_\theta$ (and zero range error), first-order linearized cross-range variance is simply $\sigma_y^2 = (r\,\sigma_\theta)^2$. Notice what first-order linearization **misses**: for a scalar Gaussian $x \sim \mathcal{N}(\mu, \sigma^2)$ passed through a quadratic sensor $y = x^2$, the true mean is:

$$
\mathbb{E}[x^2] = \mu^2 + \sigma^2,
$$

whereas EKF drops the second-order curvature term $\frac{1}{2} h''(\mu)\,\sigma^2 = +\sigma^2$ and predicts $y_{\mathrm{EKF}} = \mu^2$! When prior uncertainty $\sigma$ is large, dropping curvature systematically biases innovations and shrinks $P_k^+$ too aggressively (**covariance overconfidence**), causing EKF divergence.

### 2. Unscented Kalman Filter (UKF) and $2 n + 1$ sigma points

Julier and Uhlmann's **Unscented Transform** rests on a crisp insight: *it is easier to approximate a probability distribution than to approximate an arbitrary nonlinear function*. Given an $n$-dimensional Gaussian prior $(\hat{x}, P)$, compute its matrix square root $L$ ($P = L L^\top$, via Cholesky factorization) and construct $2 n + 1$ deterministic **sigma points**:

$$
\mathcal{X}^{(0)} = \hat{x}, \qquad \mathcal{X}^{(i)} = \hat{x} + \sqrt{n + \lambda}\,L_{: , i}, \qquad \mathcal{X}^{(n + i)} = \hat{x} - \sqrt{n + \lambda}\,L_{: , i} \quad (i = 1, \dots, n),
$$

with scaling parameter $\lambda = \alpha^2(n + \kappa) - n$ and weights $W_m^{(0)} = \lambda / (n + \lambda)$, $W_c^{(0)} = W_m^{(0)} + (1 - \alpha^2 + \beta)$, and $W_m^{(i)} = W_c^{(i)} = 1 / [2(n + \lambda)]$ for $i = 1, \dots, 2 n$. Passing every sigma point through the **exact nonlinear map** $\mathcal{Y}^{(i)} = h(\mathcal{X}^{(i)})$ and computing weighted sample mean and covariance:

$$
\hat{y} = \sum_{i=0}^{2n} W_m^{(i)} \mathcal{Y}^{(i)}, \qquad P_{yy} = \sum_{i=0}^{2n} W_c^{(i)}\bigl(\mathcal{Y}^{(i)} - \hat{y}\bigr)\bigl(\mathcal{Y}^{(i)} - \hat{y}\bigr)^\top + R,
$$

requires **zero analytic Jacobians** and captures transformed means to **at least second order** (exact third order for symmetric Gaussian priors!)—reproducing $\mathbb{E}[x^2] = \mu^2 + \sigma^2$ identically!

### 3. Particle Filters (SIR), weight degeneracy, and $N_{\mathrm{eff}}$

Both EKF and UKF compress every belief into one unimodal Gaussian $(\hat{x}, P)$. When a mobile manipulator localizes in a symmetric hallway or tracks ambiguous multi-contact hypotheses, the true posterior has multiple disconnected peaks. A **Sequential Importance Resampling (SIR) particle filter** represents $p(x_k \mid y_{1:k})$ by $N_p$ weighted particles $\{(x_k^{(i)}, w_k^{(i)})\}_{i=1}^{N_p}$ ($\sum w_k^{(i)} = 1$): propagate each particle through stochastic dynamics $x_k^{(i)} \sim p(x_k \mid x_{k-1}^{(i)}, u_{k-1})$, multiply weights by measurement likelihood $w_k^{(i)} \propto w_{k-1}^{(i)}\,p(y_k \mid x_k^{(i)})$, and normalize.

Without resampling, one particle inevitably accumulates almost all probability mass (**weight degeneracy**). Quantify active particle diversity via the **effective sample size**:

$$
N_{\mathrm{eff}} = \frac{1}{\sum_{i=1}^{N_p} \bigl(w_k^{(i)}\bigr)^2} \in [1, N_p].
$$

Uniform weights ($w_i = 1 / N_p$) achieve $N_{\mathrm{eff}} = N_p$, whereas a collapsed cloud ($w_1 \to 1$) drops to $N_{\mathrm{eff}} \to 1$. Resampling *every* step accelerates **sample impoverishment** (duplicating one ancestor repeatedly until diversity dies); best practice runs low-variance **systematic resampling** only when $N_{\mathrm{eff}} < N_{\mathrm{thresh}}$ (typically $N_p / 2$), supplemented by modest roughening/process noise.

## Fully worked example

Verify five nonlinear estimation calculations matching our Module 6 practice bank:

1. **Planar range-beacon EKF Jacobian ($x = 3.00\ \mathrm{m}$, $y = 4.00\ \mathrm{m}$):**
   Range is $r = \sqrt{3.00^2 + 4.00^2} = 5.00\ \mathrm{m}$, giving:
   $$
   H_x = \frac{\partial h}{\partial x} = \frac{3.00}{5.00} = 0.600.
   $$
   (At $(8.00\ \mathrm{m}, 6.00\ \mathrm{m})$, $r = 10.0\ \mathrm{m}$ gives $H_x = 0.800$.)

2. **UKF exact quadratic mean capture ($x \sim \mathcal{N}(2.00\ \mathrm{m},\; 0.500^2\ \mathrm{m^2})$, $y = x^2$):**
   While first-order EKF predicts $y_{\mathrm{EKF}} = 2.00^2 = 4.00\ \mathrm{m^2}$, UKF captures exact second-order curvature:
   $$
   \mathbb{E}[y] = \mu^2 + \sigma^2 = 4.00 + 0.250 = 4.25\ \mathrm{m^2}.
   $$

3. **UKF sigma-point count for a 6-DOF manipulator ($n = 12$ joint position/velocity states):**
   $$
   N_{\sigma} = 2 n + 1 = 2(12) + 1 = 25\ \text{deterministic sigma points}.
   $$

4. **Linearized polar cross-range variance ($r = 4.00\ \mathrm{m}$, $\theta = 0$, $\sigma_\theta = 0.100\ \mathrm{rad}$):**
   $$
   \sigma_y^2 = (r\,\sigma_\theta)^2 = (4.00 \times 0.100)^2 = 0.160\ \mathrm{m^2}.
   $$

5. **Particle filter effective sample size ($w = [0.60, 0.10, 0.10, 0.10, 0.10]$):**
   $$
   \sum_{i=1}^5 w_i^2 = 0.36 + 4(0.01) = 0.40 \implies N_{\mathrm{eff}} = \frac{1}{0.40} = 2.50.
   $$
   Because $N_{\mathrm{eff}} = 2.50 \le N_p / 2$, adaptive systematic resampling is triggered immediately.

## Regimes and model breakdown

Three operational trade-offs guide estimator selection on real robotics stacks:
- **Curse of dimensionality in particle filters:** Because volume grows exponentially with $n$, pure particle filters suffer instant weight collapse above $n \approx 6\text{–}8$ unless partitioned via Rao–Blackwellized particle filtering (running analytical EKF/Kalman updates on conditionally linear states).
- **Manifold geometry ($SO(3)$ / $SE(3)$):** Subtracting Euler angles directly inside EKF or UKF creates gimbal lock and wrap-around discontinuities; 3D pose estimation requires Lie-algebra error-state (invariant) EKF or manifold UKF updates on $\mathfrak{so}(3)$.
- **Non-smooth contact impacts:** Instantaneous rigid impacts produce discontinuous velocity jumps whose Jacobians do not exist, favoring hybrid mode-switching filters or smoothed contact dynamics.

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
