# Nonlinear Trajectory Optimization: Direct Collocation, Shooting Methods, Differential Dynamic Programming (DDP) & iLQR

## Learning aims

Closed-form Pontryagin solutions exist only for textbook double integrators and a handful of low-dimensional plants. Planning a dynamic torque-limited swing-up of an underactuated acrobot, an agile 6-DOF manipulator pick-and-place sweep around workspace obstacles, or a multi-contact reaching motion requires **numerical nonlinear trajectory optimization**: transcribing continuous-time optimal control into a finite-dimensional optimization problem solved iteratively on digital hardware.

Modern robotics relies on two dominant algorithmic families whose numerical structure could hardly be more different. **Direct transcription methods**—specifically **direct collocation** and **multiple shooting**—treat both discretized state knots $x_k$ and controls $u_k$ as optimization variables inside a sparse nonlinear program (NLP) enforced by local integration **defect constraints**, taming the exponential sensitivity blow-up of naive single shooting and accommodating arbitrary nonconvex state/obstacle constraints seamlessly. Conversely, **Differential Dynamic Programming (DDP)** and its faster Gauss–Newton cousin **iterative LQR (iLQR)** exploit Markov time structure via recursive Riccati backward passes and line-searched nonlinear forward rollouts, achieving blazing speed while delivering **local time-varying feedback gains $K_k$** for free!

## Transcription paradigms: shooting versus collocation

Consider minimizing a discrete-time nonlinear Bolza objective across $N$ intervals of step size $h = T / N$:

$$
J = \Phi(x_N) + \sum_{k=0}^{N-1} \ell(x_k, u_k), \qquad \dot{x} = f(x, u).
$$

In **direct single shooting**, only the open-loop control sequence $U = (u_0, \dots, u_{N-1})$ is passed to the NLP optimizer; states $x_1, \dots, x_N$ are obtained by integrating forward sequentially from $x_0$. While the decision vector is small ($N n_u$), single shooting has a notorious pathology on unstable systems (such as balancing an upright pendulum or humanoid): if the local linearization has positive Lyapunov growth rate $\lambda > 0$, a tiny perturbation $\delta u_0$ at $t = 0$ amplifies exponentially across horizon $T$ by factor $e^{\lambda T}$! The terminal constraint Jacobian becomes astronomically ill-conditioned, and an engineer cannot even initialize the intermediate trajectory near a known collision-free goal path.

## Derivation: trapezoidal collocation defects, DDP/iLQR backward pass, and Levenberg–Marquardt regularization

### 1. Trapezoidal direct collocation and sparse NLP structure

**Direct collocation** breaks the long-horizon chain completely by including *both* state knots $x_0, \dots, x_N \in \mathbb{R}^{n_x}$ and control knots $u_0, \dots, u_N \in \mathbb{R}^{n_u}$ directly in the decision vector—giving $(N + 1)(n_x + n_u)$ scalar NLP variables! Dynamics are enforced locally across each short interval $[t_k, t_{k+1}]$ via **trapezoidal collocation defect constraints** (exact second-order implicit quadrature, where $f_k \equiv f(x_k, u_k)$):

$$
d_k \equiv x_{k+1} - x_k - \frac{h}{2}\bigl(f(x_k, u_k) + f(x_{k+1}, u_{k+1})\bigr) = 0, \qquad k = 0, \dots, N - 1.
$$

(Higher-order **Hermite–Simpson** collocation fits a cubic spline per interval with midpoint evaluation, achieving fourth-order accuracy.) Look at the Jacobian of the defect stack $d = [d_0; \dots; d_{N-1}]$: row $k$ depends **only** on $(x_k, u_k, x_{k+1}, u_{k+1})$! That creates a tightly **banded sparse KKT matrix** solvable in $O(N)$ per interior-point/SQP iteration, eliminates $e^{\lambda T}$ single-shooting chaos, and allows engineers to seed an initial straight-line or RRT state path straight through obstacles!

### 2. DDP versus iLQR Riccati backward pass

Starting from a dynamically feasible nominal trajectory $(\bar{x}_k, \bar{u}_k)$ with discrete dynamics $x_{k+1} = f_d(x_k, u_k)$, expand the Bellman action-value function $Q_k(\delta x, \delta u) \equiv \ell(x_k, u_k) + V_{k+1}(f_d(x_k, u_k))$ to second order around $(\bar{x}_k, \bar{u}_k)$:

$$
\delta Q_k(\delta x, \delta u) \approx \frac{1}{2} \begin{bmatrix} 1 \\ \delta x \\ \delta u \end{bmatrix}^\top \begin{bmatrix} 0 & Q_x^\top & Q_u^\top \\ Q_x & Q_{xx} & Q_{xu} \\ Q_u & Q_{ux} & Q_{uu} \end{bmatrix} \begin{bmatrix} 1 \\ \delta x \\ \delta u \end{bmatrix}.
$$

In **full DDP**, the Hessians include expensive third-order dynamics tensor contractions ($V_x^\top f_{xx}, V_x^\top f_{xu}, V_x^\top f_{uu}$), giving local quadratic Newton convergence. **Iterative LQR (iLQR)** drops those second-order dynamics tensors, retaining only first-order dynamics Jacobians $(f_x, f_u)$ in a fast **Gauss–Newton** approximation:

$$
Q_x = \ell_x + f_x^\top V_x', \qquad Q_u = \ell_u + f_u^\top V_x',
$$

$$
Q_{xx} = \ell_{xx} + f_x^\top V_{xx}' f_x, \qquad Q_{ux} = \ell_{ux} + f_u^\top V_{xx}' f_x, \qquad Q_{uu} = \ell_{uu} + f_u^\top V_{xx}' f_u.
$$

Because nonconvex cost terms or residual dynamics curvature can leave $Q_{uu}$ indefinite, iLQR adds **Levenberg–Marquardt regularization** $\tilde{Q}_{uu} = Q_{uu} + \mu I \succ 0$ ($\mu \ge 0$) before solving for the affine local control update $\delta u_k = k_k + K_k \delta x_k$:

$$
k_k = -\tilde{Q}_{uu}^{-1} Q_u, \qquad K_k = -\tilde{Q}_{uu}^{-1} Q_{ux}.
$$

Here $k_k$ is the **feedforward step** and $K_k$ is a ready-made **time-varying linear feedback gain**! Propagating the quadratic value approximation backward ($V_x = Q_x + K_k^\top Q_{uu} k_k + K_k^\top Q_u + Q_{ux}^\top k_k$, $V_{xx} = Q_{xx} + K_k^\top Q_{uu} K_k + K_k^\top Q_{ux} + Q_{ux}^\top K_k$) completes the backward pass in strictly $O(N)$ time.

### 3. Forward rollout and backtracking line search

During the nonlinear forward pass, apply backtracking step size $\alpha \in (0, 1]$ on the feedforward term only—keeping feedback gain $K_k$ at full strength to stabilize drift along the rollout:

$$
u_k^{\mathrm{new}} = \bar{u}_k + \alpha\,k_k + K_k\bigl(x_k^{\mathrm{new}} - \bar{x}_k\bigr).
$$

Accept $\alpha$ when actual nonlinear cost decrease $\Delta J_{\mathrm{act}} = J_{\mathrm{old}} - J_{\mathrm{new}}$ achieves a healthy fraction (typically $\ge 0.01$) of the quadratic **expected cost reduction**:

$$
\Delta J_{\mathrm{red}}(\alpha) = -\sum_{k=0}^{N-1} \left(\alpha\,k_k^\top Q_u + \frac{1}{2}\,\alpha^2\,k_k^\top Q_{uu} k_k\right) > 0.
$$

## Fully worked example

Verify five trajectory-optimization calculations matching our Module 7 practice bank:

1. **Trapezoidal collocation defect ($h = 0.200\ \mathrm{s}$, $x_k = 1.00\ \mathrm{m}$, $x_{k+1} = 1.65\ \mathrm{m}$, $f_k = 2.00\ \mathrm{m/s}$, $f_{k+1} = 4.00\ \mathrm{m/s}$):**
   $$
   d_k = 1.65 - 1.00 - \frac{0.200}{2}(2.00 + 4.00) = 0.650 - 0.600 = 0.0500\ \mathrm{m}.
   $$
   (On an adjacent knot with $x_k = 2.00\ \mathrm{m}$, $x_{k+1} = 2.92\ \mathrm{m}$, $f_k = 3.00\ \mathrm{m/s}$, $f_{k+1} = 5.00\ \mathrm{m/s}$, $d_k = 0.920 - 0.800 = 0.120\ \mathrm{m}$.)

2. **Sparse direct-collocation NLP variable count ($N = 40$ intervals, $n_x = 6$ states, $n_u = 3$ torques):**
   With $N + 1 = 41$ knots storing both $x_k$ and $u_k$:
   $$
   N_{\mathrm{vars}} = (40 + 1)(6 + 3) = 41 \times 9 = 369\ \text{scalar NLP variables}.
   $$

3. **Single-shooting exponential sensitivity blow-up ($\lambda = 2.00\ \mathrm{s^{-1}}$, $T = 3.00\ \mathrm{s}$):**
   $$
   e^{\lambda T} = e^{(2.00)(3.00)} = e^{6.00} = 403.4.
   $$
   A $1\ \mathrm{mN\cdot m}$ torque nudge at $t = 0$ explodes over $400\times$ by $t = 3\ \mathrm{s}$!

4. **Regularized scalar iLQR feedforward step ($Q_u = -6.00$, $Q_{uu} = 1.50$, $\mu = 0.500$):**
   $$
   k_{\mathrm{ff}} = -\frac{Q_u}{Q_{uu} + \mu} = -\frac{-6.00}{1.50 + 0.500} = +3.00.
   $$

5. **Predicted iLQR line-search cost reduction ($\alpha = 1.00$, $k_{\mathrm{ff}} = 2.00$, $Q_u = -4.00$, $Q_{uu} = 2.00$):**
   $$
   \Delta J_{\mathrm{red}} = -\left[(1.00)(2.00)(-4.00) + \frac{1}{2}(1.00)^2(2.00)^2(2.00)\right] = -(-8.00 + 4.00) = 4.00.
   $$

## Regimes and model breakdown

Four boundaries define the limits of local nonlinear trajectory optimization:
- **Local minima on nonconvex obstacles:** Both direct collocation and iLQR rely on local gradients; initializing a straight line straight through a table pillar can trap the solver in a poor local optimum unless seeded by sampling-based planners (RRT*/PRM) or convex-set graphs of convex sets (GCS).
- **Constraint handling in vanilla iLQR:** Unconstrained iLQR ignores hard torque and obstacle inequalities; enforcing bounds requires Control-Limited DDP (box-QP backward passes) or Augmented Lagrangian iLQR (ALTRO).
- **Collocation quadrature error:** Coarse knot spacing $h$ can hide inter-knot constraint violations ("corner cutting" through obstacles) even when every knot defect $d_k = 0$ holds to $10^{-10}$.
- **Real-time solve budget:** Offline trajectory optimization produces a single open-loop plan; closing the loop online under hard constraints leads directly to receding-horizon Model Predictive Control (Lesson 8).

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
