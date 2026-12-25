# Image-Based Visual Servoing (IBVS), Interaction Matrix & Closed-Loop Gain Stability

## Learning aims

Open-loop "look-then-move" robotic grasping—capturing a single camera image, solving extrinsic transforms into robot base coordinates, and driving blindly to the computed waypoint—accumulates every single static calibration error across camera intrinsics $K$, hand-eye transform $T_{EC}$, stereo baseline drift, and joint-encoder backlash. Closing the feedback loop directly inside the camera image eliminates steady-state hand-eye and kinematic positioning bias: if an eye-in-hand camera observes a pipette tip approaching a target microplate well and drives the image feature error $\mathbf{e}(t) = \mathbf{s}(t) - \mathbf{s}^*$ continuously to zero, moderate calibration errors in $K$ or robot link lengths affect convergence *path* and *rate* without degrading final alignment accuracy!

This lesson formulates **Image-Based Visual Servoing (IBVS)** from first-principles projective velocity kinematics. You will derive the $2 \times 6$ point-feature **interaction matrix (image Jacobian)** $L_s$ linking 6-DoF camera spatial velocity $(\mathbf{v}_c, \boldsymbol{\omega}_c)$ directly to normalized image feature velocity $(\dot{x}, \dot{y})$, construct the proportional exponential visual-servoing law $\mathbf{v}_c = -\lambda \hat{L}_s^+ \mathbf{e}$, analyze continuous settling time alongside **discrete-time sampled stability bounds** ($0 < \lambda T_s < 2$), and prove quantitatively why **overestimating target depth $\hat{Z} > Z$** inflates loop gain and triggers closed-loop instability. All models are original synthetic teaching formulations and provide no live actuator authorization, ISO-10218 physical safety certification, or clinical validation.

## Visual servoing architectures: PBVS versus IBVS

Robotic visual feedback splits into two canonical architectures distinguished by the space in which the error signal $\mathbf{e}(t)$ is defined:

1. **Position-Based Visual Servoing (PBVS)** extracts a full 3D pose $(R_{CT}, \mathbf{t}_{CT}) \in SE(3)$ on every camera frame (via PnP or stereo) and defines $\mathbf{e}(t)$ in 3D Cartesian space. PBVS generates clean straight-line 3D camera trajectories, yet remains directly vulnerable to intrinsic/extrinsic calibration bias and can inadvertently swing the target outside the camera's field of view during large rotations.
2. **Image-Based Visual Servoing (IBVS)** defines the error vector $\mathbf{e}(t) = \mathbf{s}(t) - \mathbf{s}^*$ directly in 2D normalized image coordinates $\mathbf{s} = (x_1, y_1, \dots, x_k, y_k)^T$ (using $k \ge 3$ non-collinear points, commonly $k = 4$ fiducial corners so $L_s \in \mathbb{R}^{8 \times 6}$ has full column rank $6$). Because the controller drives $\mathbf{s}(t) \to \mathbf{s}^*$ directly in the sensor plane, IBVS achieves zero steady-state image error even under modest intrinsic or manipulator Jacobian modeling inaccuracies—making eye-in-hand IBVS a workhorse for fine alignment before labware grasping.

## Derivation: the 2×6 point-feature interaction matrix and discrete gain stability

### 1. Exact projective velocity kinematics ($L_s$)

Consider a static 3D feature point observed in a moving camera frame $\mathcal{F}_C$ at instantaneous coordinates $\mathbf{P} = (X, Y, Z)^T$. Let the camera move with linear velocity $\mathbf{v} = (v_x, v_y, v_z)^T$ and angular velocity $\boldsymbol{\omega} = (\omega_x, \omega_y, \omega_z)^T$, both expressed in the instantaneous camera frame $\mathcal{F}_C$. From rigid-body kinematics, the apparent velocity of a world-fixed point as seen inside the moving camera frame is

$$
\dot{\mathbf{P}} = -\mathbf{v} - \boldsymbol{\omega} \times \mathbf{P} = \begin{bmatrix} -v_x - \omega_y Z + \omega_z Y \\ -v_y - \omega_z X + \omega_x Z \\ -v_z - \omega_x Y + \omega_y X \end{bmatrix}.
$$

Now differentiate the normalized image coordinates $x = X / Z$ and $y = Y / Z$ with respect to time using the quotient rule:

$$
\dot{x} = \frac{\dot{X} - x\,\dot{Z}}{Z}, \qquad \dot{y} = \frac{\dot{Y} - y\,\dot{Z}}{Z}.
$$

Substitute $\dot{X}, \dot{Y}, \dot{Z}$ from $\dot{\mathbf{P}}$ and replace $X/Z = x$ and $Y/Z = y$:

$$
\dot{x} = \frac{-v_x - \omega_y Z + \omega_z Y - x(-v_z - \omega_x Y + \omega_y X)}{Z} = -\frac{1}{Z} v_x + \frac{x}{Z} v_z + x y\, \omega_x - (1 + x^2)\, \omega_y + y\, \omega_z,
$$

$$
\dot{y} = \frac{-v_y - \omega_z X + \omega_x Z - y(-v_z - \omega_x Y + \omega_y X)}{Z} = -\frac{1}{Z} v_y + \frac{y}{Z} v_z + (1 + y^2)\, \omega_x - x y\, \omega_y - x\, \omega_z.
$$

Collecting terms into matrix form $\dot{\mathbf{s}} = L_s \boldsymbol{\xi}_c$ with camera spatial velocity twist $\boldsymbol{\xi}_c = (v_x, v_y, v_z, \omega_x, \omega_y, \omega_z)^T$ yields the celebrated **$2 \times 6$ IBVS interaction matrix**:

$$
L_s = \begin{bmatrix} -\dfrac{1}{Z} & 0 & \dfrac{x}{Z} & x y & -(1 + x^2) & y \\[8pt] 0 & -\dfrac{1}{Z} & \dfrac{y}{Z} & 1 + y^2 & -x y & -x \end{bmatrix}.
$$

Study the physics encoded inside every column of $L_s$:
- **Columns 1–3 (translations) all scale as $1 / Z$!** Moving the camera sideways by $10\ \mathrm{mm}$ produces twice the pixel motion at $Z = 0.20\ \mathrm{m}$ as at $Z = 0.40\ \mathrm{m}$, while forward looming ($v_z$) pushes features radially outward proportionally to $(x/Z, y/Z)$—vanishing right at the optical center $(0, 0)$.
- **Columns 4–6 (rotations) are completely independent of depth $Z$!** Pure pan ($\omega_y$), tilt ($\omega_x$), and roll ($\omega_z$) sweep rays across the image purely by focal-plane geometry regardless of target distance.

### 2. Proportional control, continuous settling, and discrete stability under depth error

Stacking $k$ feature points gives $\dot{\mathbf{e}} = \dot{\mathbf{s}} = L_s \boldsymbol{\xi}_c$ (for a stationary target $\dot{\mathbf{s}}^* = \mathbf{0}$). Choosing the desired continuous-time exponential error decay $\dot{\mathbf{e}} = -\lambda \mathbf{e}$ ($\lambda > 0$) and inverting an estimated interaction matrix $\hat{L}_s$ (evaluated using estimated depth $\hat{Z}$) via the Moore-Penrose pseudoinverse $\hat{L}_s^+ = (\hat{L}_s^T \hat{L}_s)^{-1} \hat{L}_s^T$ produces the standard IBVS velocity command:

$$
\boldsymbol{\xi}_c = -\lambda\, \hat{L}_s^+\, \mathbf{e}.
$$

When $\hat{L}_s = L_s$ and the feature set is well-conditioned, $\dot{\mathbf{e}} = -\lambda \mathbf{e}$ integrates directly to $\mathbf{e}(t) = \mathbf{e}(0) e^{-\lambda t}$. The continuous **settling time** $t_s$ needed to shrink initial pixel error $\|\mathbf{e}(0)\|$ down to tolerance $\|\mathbf{e}_{\mathrm{tol}}\|$ is therefore

$$
t_s = \frac{1}{\lambda} \ln\!\left(\frac{\|\mathbf{e}(0)\|}{\|\mathbf{e}_{\mathrm{tol}}\|}\right).
$$

Now examine what happens in a real digital vision controller operating at fixed camera frame period $T_s = 1 / f_{\mathrm{cam}}$ (zero-order hold velocity over each frame) when translational control uses an approximate target depth $\hat{Z}$ rather than true depth $Z$. Because translational columns of $L_s$ scale as $1/Z$, the inverse $\hat{L}_s^+$ scales linearly with $\hat{Z}$. Consequently, the actual closed-loop product $L_s \hat{L}_s^+$ introduces the **depth-mismatch gain multiplier** $\rho_Z = \hat{Z} / Z$:

$$
\lambda_{\mathrm{eff}} = \lambda \left(\frac{\hat{Z}}{Z}\right) = \lambda\, \rho_Z.
$$

Over one discrete camera frame period $T_s$, scalar error evolves by Euler integration $\mathbf{e}_{k+1} = (1 - \lambda_{\mathrm{eff}} T_s)\,\mathbf{e}_k$. Defining the dimensionless discrete step factor $\eta_{\mathrm{IBVS}} = \lambda_{\mathrm{eff}} T_s = \lambda \rho_Z T_s$ immediately exposes three crisp dynamic regimes:
- **$0 < \eta_{\mathrm{IBVS}} \le 1$ (Monotonic overdamped convergence):** error contracts smoothly with no sign reversal ($\eta = 1$ reaches deadbeat convergence in one ideal step).
- **$1 < \eta_{\mathrm{IBVS}} < 2$ (Damped oscillatory overshoot):** error flips sign on every camera frame while decaying in amplitude—risking gripper collisions near narrow microplate rims!
- **$\eta_{\mathrm{IBVS}} \ge 2$ (Unstable divergence):** $|1 - \eta_{\mathrm{IBVS}}| \ge 1$, so image errors grow exponentially frame by frame!

Notice the striking operational asymmetry of depth errors: **underestimating depth** ($\hat{Z} < Z \implies \rho_Z < 1$) merely slows convergence safely, whereas **overestimating depth** ($\hat{Z} > Z \implies \rho_Z > 1$) amplifies effective gain and can push a previously calm servo loop past $\eta_{\mathrm{IBVS}} = 2$ into violent oscillation!

## Fully worked example

Analyze an eye-in-hand camera hovering at true depth $Z = 0.400\ \mathrm{m}$ above a synthetic microplate target, streaming at $25\ \mathrm{Hz}$ ($T_s = 0.040\ \mathrm{s}$).

1. **Evaluate key entries of the $2 \times 6$ interaction matrix $L_s$:**
   Suppose a target feature projects to normalized image coordinates $(x, y) = (0.100, 0.000)$:
   $$
   L_{11} = -\frac{1}{Z} = -\frac{1}{0.400} = -2.500\ \mathrm{m}^{-1}, \qquad L_{13} = \frac{x}{Z} = \frac{0.100}{0.400} = +0.250\ \mathrm{m}^{-1},
   $$
   $$
   L_{15} = -(1 + x^2) = -(1 + 0.010) = -1.010, \qquad L_{16} = y = 0.000.
   $$
   Observe how $L_{11} = -2.50\ \mathrm{m}^{-1}$ sets lateral translation gain while $L_{15} = -1.010$ shows that pitching the wrist camera shifts image features regardless of depth $Z$.

2. **Continuous settling time at nominal gain $\lambda = 5.0\ \mathrm{s}^{-1}$:**
   Reducing an initial alignment offset of $40.0\ \mathrm{px}$ down to a $0.50\ \mathrm{px}$ fine-grasp threshold ($80$-fold reduction) requires
   $$
   t_s = \frac{\ln(40.0 / 0.50)}{5.0} = \frac{\ln(80.0)}{5.0} = \frac{4.3820}{5.0} = 0.876\ \mathrm{s}.
   $$

3. **Discrete sampled convergence and stability ceiling at $T_s = 0.040\ \mathrm{s}$:**
   With exact depth ($\rho_Z = 1.0$), the per-frame contraction factor at $\lambda = 5.0\ \mathrm{s}^{-1}$ is $1 - \lambda T_s = 1 - 0.200 = 0.800$ (smooth monotonic decay). The monotonic ceiling is $\lambda_{\mathrm{mono}} = 1 / T_s = 25.0\ \mathrm{s}^{-1}$, and the absolute discrete stability limit is
   $$
   \lambda_{\max} = \frac{2}{T_s} = \frac{2}{0.040} = 50.0\ \mathrm{s}^{-1}.
   $$

4. **Depth-overestimation destabilization audit:**
   Now suppose an aggressive gain $\lambda = 20.0\ \mathrm{s}^{-1}$ (nominally monotonic at $\lambda T_s = 0.800$) approaches a tall conical tube whose true standoff drops to $Z = 0.200\ \mathrm{m}$ while a fixed-height controller still assumes $\hat{Z} = 0.600\ \mathrm{m}$ ($\rho_Z = \hat{Z}/Z = 3.00$). The actual effective discrete step surges to
   $$
   \eta_{\mathrm{IBVS}} = \lambda\, \rho_Z\, T_s = 20.0 \times 3.00 \times 0.040 = 2.400 > 2.00!
   $$
   Every frame multiplies pixel error by $1 - 2.400 = -1.400$, reversing sign and growing $+40\%$ per cycle—proving why real-time stereo/depth updating and conservative $\eta_{\mathrm{IBVS}} \le 1.0$ margins are mandatory whenever object heights vary across a lab deck.

## Regimes and model breakdown

IBVS exhibits two classic nonlinear geometric pathologies beyond discrete sampling instability. First, **Chaumette's camera-retreat singularity** arises when commanding a pure $180^\circ$ roll rotation around the optical axis using raw point features: straight-line pixel paths between opposite corners collapse symmetrically through the image center, causing the pseudoinverse to command pure backward translation ($v_z \to -\infty$) to shrink the image to a point before expanding it inverted! Second, **image-Jacobian local minima** can trap $k \ge 4$ point configurations when $\mathbf{e} \in \ker(\hat{L}_s^T)$, producing zero commanded velocity despite nonzero pixel error—and **field-of-view loss** halts visual feedback instantaneously if manipulator motion swings the fiducial outside sensor borders. Hybrid $2\frac{1}{2}\mathrm{D}$ visual servoing and velocity-damped joint limits mitigate these regimes. All IBVS examples here are synthetic teaching models and do not authorize live robot closed-loop control or ISO-10218 safety clearance.
