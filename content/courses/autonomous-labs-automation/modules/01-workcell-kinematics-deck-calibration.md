# Workcell Kinematics, Deck Calibration, Affine Fiducials & Tip-to-Well Error Budgets

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Automated liquid-handling workcells translate software well addresses (columns 1–24, rows A–P on a 384-well microplate) into continuous multi-axis gantry coordinates. Because benchtop pipetting robots seat removable plastic labware in spring-loaded nests over aluminum deck plates, tip-to-well alignment depends on both gantry kinematics and an explicit fiducial coordinate transform.

## 1. Homogeneous 2D Affine Deck Calibration

Let $(x_d, y_d)^T$ denote nominal deck-slot CAD coordinates (in $\text{mm}$) and $(x_m, y_m)^T$ denote machine encoder coordinates. Translation, small yaw $\theta$, axis scale factors $(s_x, s_y)$, and shear $\gamma$ yield a 2D homogeneous affine transform:

$$\begin{bmatrix} x_m \\ y_m \\ 1 \end{bmatrix} = \begin{bmatrix} a_{11} & a_{12} & t_x \\ a_{21} & a_{22} & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x_d \\ y_d \\ 1 \end{bmatrix}$$

In the rigid-body case ($s_x = s_y = 1$, $\gamma = 0$), the upper-left $2 \times 2$ block reduces to $R(\theta)$ with $\det R = 1$. Fitting all six parameters $(a_{11}, a_{12}, t_x, a_{21}, a_{22}, t_y)$ requires at least three non-collinear fiducials; probing $k \ge 4$ corners produces an overdetermined linear system $D\,\mathbf{p} = \mathbf{m}$ solved by ordinary least squares:

$$\hat{\mathbf{p}} = (D^T D)^{-1} D^T \mathbf{m}, \qquad \mathbf{r} = \mathbf{m} - D\hat{\mathbf{p}}$$

The residual RMS $\sigma_{\text{fid}} = \sqrt{\frac{1}{n_{\text{dof}}} \sum_{i=1}^k \|\mathbf{r}_i\|^2}$ ($n_{\text{dof}} = 2k - 6$) diagnoses deck warp, bent tip cones, or optical distortion; nearly collinear fiducials inflate $\kappa(D^T D)$ and amplify probing noise across distant plate corners.

## 2. Planar Arm Kinematics & Rotational Lever-Arm Sensitivity

For a Cartesian gantry, angular error enters via rail yaw or Z-carriage roll. For a planar two-link SCARA arm of link lengths $(L_1, L_2)$ and joint angles $(\theta_1, \theta_2)$, forward kinematics gives:

$$x = L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2), \qquad y = L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2)$$

Small angular perturbations $(\delta\theta_1, \delta\theta_2)$ map linearly through the manipulator Jacobian $J(\theta_1, \theta_2)$:

$$\begin{bmatrix} \delta x \\ \delta y \end{bmatrix} = J(\theta_1, \theta_2) \begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix} = \begin{bmatrix} -L_1 \sin\theta_1 - L_2 \sin(\theta_1 + \theta_2) & -L_2 \sin(\theta_1 + \theta_2) \\ L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2) & L_2 \cos(\theta_1 + \theta_2) \end{bmatrix} \begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix}$$

Across effective radial lever arm $L_{\text{arm}}$, angular uncertainty $\sigma_\theta$ (in radians) creates lateral tip dispersion $\sigma_{\text{rot}} = L_{\text{arm}} \sigma_\theta$ (e.g., $0.00040\text{ rad}$ over $300\text{ mm}$ yields $0.120\text{ mm}$ error).

## First-Principles Derivation

### 3D Rigid-Body Procrustes / Kabsch Registration and Residual Propagation

Real liquid-handling decks are never strictly planar: machined plates exhibit roll, pitch, and Z-height offsets relative to gantry rails. Consider $N \ge 3$ non-collinear 3D fiducial markers with nominal deck coordinates $\mathbf{p}_i \in \mathbb{R}^3$ and noisy probed machine coordinates $\mathbf{q}_i = R\,\mathbf{p}_i + \mathbf{t} + \boldsymbol{\varepsilon}_i$, where $R \in SO(3)$ is a proper rotation ($R^T R = I_3$, $\det R = +1$), $\mathbf{t} \in \mathbb{R}^3$ is translation, and $\boldsymbol{\varepsilon}_i \sim \mathcal{N}(\mathbf{0}, \sigma_p^2 I_3)$ denotes isotropic independent probing noise. Minimizing the sum of squared Euclidean residuals yields the orthogonal Procrustes objective:

$$E(R, \mathbf{t}) = \sum_{i=1}^{N} \|\mathbf{q}_i - R\,\mathbf{p}_i - \mathbf{t}\|^2$$

Differentiating $E$ with respect to $\mathbf{t}$ and setting the gradient to zero decouples translation identically at the fiducial centroids $\bar{\mathbf{p}} = \frac{1}{N}\sum_{i=1}^N \mathbf{p}_i$ and $\bar{\mathbf{q}} = \frac{1}{N}\sum_{i=1}^N \mathbf{q}_i$:

$$\frac{\partial E}{\partial \mathbf{t}} = -2\sum_{i=1}^{N}(\mathbf{q}_i - R\,\mathbf{p}_i - \mathbf{t}) = \mathbf{0} \implies \hat{\mathbf{t}} = \bar{\mathbf{q}} - R\,\bar{\mathbf{p}}$$

Substituting $\hat{\mathbf{t}}$ and introducing centered coordinates $\tilde{\mathbf{p}}_i = \mathbf{p}_i - \bar{\mathbf{p}}$ and $\tilde{\mathbf{q}}_i = \mathbf{q}_i - \bar{\mathbf{q}}$ expands the residual norm:

$$E(R) = \sum_{i=1}^{N} \|\tilde{\mathbf{q}}_i\|^2 + \sum_{i=1}^{N} \|\tilde{\mathbf{p}}_i\|^2 - 2\sum_{i=1}^{N} \tilde{\mathbf{q}}_i^T R\,\tilde{\mathbf{p}}_i = \text{const} - 2\operatorname{tr}(R\,H)$$

where the $3 \times 3$ cross-covariance matrix is $H = \sum_{i=1}^{N} \tilde{\mathbf{p}}_i \tilde{\mathbf{q}}_i^T$. Computing its singular value decomposition $H = U \Sigma V^T$ gives $\operatorname{tr}(R\,H) = \operatorname{tr}(\Sigma\,V^T R U)$. Because $V^T R U$ is orthogonal, every diagonal entry is at most $1$, so the global maximum over proper rotations $SO(3)$ is attained by the **Kabsch solution**:

$$\hat{R} = V \operatorname{diag}\!\big(1,\, 1,\, \det(V U^T)\big)\, U^T$$

The sign factor $\det(V U^T) \in \{+1, -1\}$ enforces right-handed chirality, preventing noisy nearly planar fiducials from mirroring.

To propagate touch-probe repeatability $\sigma_p$ into any well at centered offset $\tilde{\mathbf{p}}_*$ (radial distance $r_{\text{ext}} = \|\tilde{\mathbf{p}}_*\|$), linearize $\delta\hat{\mathbf{q}}_* = \delta\hat{\mathbf{t}} + \delta\boldsymbol{\omega} \times \tilde{\mathbf{p}}_*$. Averaging over $N$ probes gives translational variance $\sigma_p^2 / N$, while yaw estimation over squared fiducial radius $S_r^2 = \sum_{i=1}^N r_i^2$ yields rotational variance $\sigma_p^2 / S_r^2$. Centroid orthogonality ($\sum \tilde{\mathbf{p}}_i = \mathbf{0}$) makes the two uncorrelated, giving lateral registration prediction variance:

$$\sigma_{\text{reg}}^2(r_{\text{ext}}) = \sigma_p^2 \left(\frac{1}{N} + \frac{r_{\text{ext}}^2}{S_r^2}\right)$$

With four corner fiducials at radius $r_{\text{fid}}$ ($S_r^2 = 4 r_{\text{fid}}^2$), centroid variance drops to $0.25\,\sigma_p^2$, whereas extrapolating to $r_{\text{ext}} = 2 r_{\text{fid}}$ inflates variance to $1.25\,\sigma_p^2$ ($5\times$ worse).

### Abbe Angular-Offset Error and Full Well-Center Tolerance Stack-Up

In a benchtop gantry, linear encoders mount on the upper rail carriage at a perpendicular vertical **Abbe offset** $L_{\text{Abbe}}$ above the disposable pipette tip orifice (typically $60\text{–}150\text{ mm}$). If rail straightness warp or Z-head mounting backlash tilts the carriage by angle $\theta$ in the XZ plane, exact rigid-body displacement of the tip relative to the encoder scale is:

$$\delta x_{\text{Abbe}} = L_{\text{Abbe}} \sin\theta, \qquad \delta z_{\text{Abbe}} = L_{\text{Abbe}}(1 - \cos\theta)$$

For small tilts ($\theta \ll 1\text{ rad}$), $\delta x_{\text{Abbe}} \approx L_{\text{Abbe}}\theta$ is first-order in $\theta$, whereas Z-foreshortening $\delta z_{\text{Abbe}} \approx \frac{1}{2} L_{\text{Abbe}}\theta^2$ is second-order. Consequently, lateral well-centering accuracy degrades far faster than liquid-level immersion depth under guideway pitch or roll.

Following NIST Technical Note 1297 uncertainty-combination principles, independent zero-mean random positioning dispersions—linear stage repeatability $\sigma_{\text{stage}}$, fiducial registration dispersion $\sigma_{\text{reg}}(r_{\text{ext}})$ (or empirical residual $\sigma_{\text{fid}}$), and rotational lever-arm backlash $L_{\text{arm}}\sigma_\theta$—combine in quadrature (root-sum-square, RSS):

$$\sigma_{xy} = \sqrt{\sigma_{\text{stage}}^2 + \sigma_{\text{fid}}^2 + (L_{\text{arm}} \sigma_\theta)^2}$$

By contrast, uncalibrated deterministic biases—such as static Z-mount Abbe tilt $L_{\text{Abbe}}\sin\theta_{\text{tilt}}$ and uncompensated gantry thermal expansion $\alpha_{\text{frame}} L_{\text{span}} \Delta T$—act in a consistent direction across every well and must be summed linearly outside the RSS radical as $b_{\text{sys}} = L_{\text{Abbe}}\sin\theta_{\text{tilt}} + \alpha_{\text{frame}} L_{\text{span}} |\Delta T|$. Against a microplate well opening of radius $r_{\text{well}}$ and disposable tip outer radius $r_{\text{tip}}$, the conservative $3\sigma$ collision-free clearance margin is:

$$\Delta_{\text{margin}} = r_{\text{well}} - r_{\text{tip}} - b_{\text{sys}} - 3\sigma_{xy}$$

In the zero-bias baseline ($b_{\text{sys}} = 0$), this reduces to $\Delta_{\text{margin}} = r_{\text{well}} - r_{\text{tip}} - 3\sigma_{xy}$. Whenever $\Delta_{\text{margin}} \le 0$, the $3\sigma$ positioning envelope intersects the well wall, risking bent plastic tips, droplet splash into neighboring wells, or premature Z-axis crash faults.

## Quantitative Scaling & Regime Comparison

| Labware / Calibration Regime | Well Radius $r_{\text{well}}$ ($\text{mm}$) | Nominal Clearance $r_{\text{well}} - r_{\text{tip}}$ ($\text{mm}$) | Dominant Error Term | Design Tolerance Constraint |
| --- | ---: | ---: | --- | --- |
| 96-well standard SBS plate | $3.20\text{–}3.45$ | $\approx 2.50$ | Plastic nest clearance & tip straightness | Tolerates $\sigma_{xy} \le 0.40\text{ mm}$ easily |
| 384-well microplate (standard) | $1.65$ | $\approx 0.95$ | Lever-arm backlash $L_{\text{arm}}\sigma_\theta$ & Abbe tilt | Requires $b_{\text{sys}} + 3\sigma_{xy} < 0.95\text{ mm}$ |
| 1536-well high-density plate | $0.75\text{–}0.85$ | $\approx 0.35\text{–}0.45$ | Fiducial extrapolation & tip cone runout | Demands closed-loop optical centering & $\sigma_{xy} < 0.08\text{ mm}$ |
| Deep-well 96-block ($Z = 42\text{ mm}$) | $3.40$ | $\approx 2.60$ | Vertical Abbe plunge tilt $L_{\text{Abbe}}\sin\theta$ | Z-verticality must hold $\theta < 0.005\text{ rad}$ |
| Collinear 3-fiducial deck strip | Any | Same as plate | Ill-conditioned $\kappa(D^T D) \to \infty$ | Unidentifiable perpendicular scale/shear; invalid fit |

## 3. Worked Numerical Example: Synthetic Deck `SynthDeck-01`

Suppose synthetic workcell `SynthDeck-01` has linear stage repeatability $\sigma_{\text{stage}} = 0.060\text{ mm}$, fiducial fit residual $\sigma_{\text{fid}} = 0.050\text{ mm}$, effective lever arm $L_{\text{arm}} = 240.0\text{ mm}$, and angular repeatability $\sigma_\theta = 0.00030\text{ rad}$ (with $b_{\text{sys}} = 0$).

1. **Rotational lever-arm term:** $L_{\text{arm}} \sigma_\theta = 240.0 \times 0.00030 = 0.0720\text{ mm}$.
2. **Combined RSS error:**
   $$\sigma_{xy} = \sqrt{0.060^2 + 0.050^2 + 0.0720^2} = \sqrt{0.0036 + 0.0025 + 0.005184} = \sqrt{0.011284} = 0.1062\text{ mm}$$
3. **Clearance margin in a 384-well plate** ($r_{\text{well}} = 1.65\text{ mm}$, $r_{\text{tip}} = 0.70\text{ mm}$):
   $$\Delta_{\text{margin}} = 1.65 - 0.70 - 3(0.1062) = 0.95 - 0.3187 = 0.6313\text{ mm}$$

Now examine sensitivity to an uncalibrated vertical Abbe pitch error $\theta = 0.0030\text{ rad}$ ($0.172^\circ$) acting across $L_{\text{Abbe}} = 110.0\text{ mm}$: the deterministic shift $\delta x_{\text{Abbe}} = 110.0 \sin(0.0030) = 0.3300\text{ mm}$ subtracts linearly, cutting $\Delta_{\text{margin}}$ nearly in half to $0.301\text{ mm}$ even though encoder repeatability $\sigma_{xy}$ did not change at all.

## Model Breakdown & Hardware Confounders

Rigid-body Procrustes and linear RSS budgets break down under five recurring physical workcell confounders:
- **Collinear fiducials:** Clustering probes along one rail collapses $S_r^2$ orthogonally and blows up $\kappa(D^T D)$, turning micron touch noise into corner crashes.
- **Labware bow & ANSI/SLAS datum slack:** Heat-sealed polypropylene plates warp, and spring-loaded nest clips introduce $\pm 0.15\text{–}0.25\text{ mm}$ seating hysteresis outside fixed CAD coordinates.
- **Tip concentricity runout:** Molded disposable tips bow $0.10\text{–}0.30\text{ mm}$ at the orifice, varying randomly on every pickup cycle beyond deck calibration.
- **Thermal frame gradients:** A $5\text{ K}$ swing across a $500\text{ mm}$ aluminum rail ($\alpha_{\text{Al}} \approx 23 \times 10^{-6}\text{ K}^{-1}$) adds $0.0575\text{ mm}$ deterministic drift, while cold blocks bow the deck locally.
- **Non-telecentric vision parallax:** Overhead alignment cameras exhibit perspective shift between shallow 384-well plates and deep troughs.

All equations and parameters above are original synthetic engineering models for formative study only; they establish no physical robot actuation procedure, live calibration SOP, or safety certification.
