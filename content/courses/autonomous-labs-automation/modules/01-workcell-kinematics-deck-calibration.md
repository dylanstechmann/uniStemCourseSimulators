# Workcell Kinematics, Deck Calibration, Affine Fiducials & Tip-to-Well Error Budgets

Automated liquid-handling workcells translate software well addresses (such as column 1–24 and row A–P on a 384-well microplate) into continuous multi-axis gantry coordinates. Unlike rigid metal machining centers, benchtop pipetting robots operate on removable plastic labware seated in spring-loaded nests over aluminum deck plates. Consequently, tip-to-well alignment depends on both the electromechanical kinematics of the Cartesian or SCARA gantry and an explicit coordinate transformation calibrated against deck fiducial markers.

## 1. Homogeneous 2D Affine Deck Calibration

Let $(x_d, y_d)^T$ denote nominal CAD coordinates in the local deck-slot frame (in $\text{mm}$) and $(x_m, y_m)^T$ denote machine encoder coordinates. Rigid translation and small yaw misalignment $\theta$ combined with orthogonal axis scale factors $(s_x, s_y)$ and non-orthogonality shear $\gamma$ yield a 2D homogeneous affine transformation:

$$\begin{bmatrix} x_m \\ y_m \\ 1 \end{bmatrix} = \begin{bmatrix} a_{11} & a_{12} & t_x \\ a_{21} & a_{22} & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x_d \\ y_d \\ 1 \end{bmatrix}$$

In the rigid-body special case ($s_x = s_y = 1$, $\gamma = 0$), the upper-left $2 \times 2$ submatrix reduces to the planar rotation matrix $R(\theta)$ with $\det R = 1$. Determining all six affine parameters $(a_{11}, a_{12}, t_x, a_{21}, a_{22}, t_y)$ requires measuring at least three non-collinear deck fiducials $(x_{d,i}, y_{d,i})$ against observed machine positions $(x_{m,i}, y_{m,i})$. Measuring four corner fiducials produces an overdetermined linear system $D\,\mathbf{p} = \mathbf{m}$ solvable via ordinary least squares:

$$\hat{\mathbf{p}} = (D^T D)^{-1} D^T \mathbf{m}, \qquad \mathbf{r} = \mathbf{m} - D\hat{\mathbf{p}}$$

The root-mean-square residual $\sigma_{\text{fid}} = \sqrt{\frac{1}{n_{\text{dof}}} \sum_{i=1}^k \|\mathbf{r}_i\|^2}$ (with degrees of freedom $n_{\text{dof}} = 2k - 6$ for $k$ 2D fiducials) provides an immediate diagnostic of deck warp, bent tip cones, or camera lens distortion. When fiducials are nearly collinear, the condition number $\kappa(D^T D)$ grows rapidly, amplifying single-micron probing noise into millimeter-scale errors across distant plate corners.

## 2. Planar Arm Kinematics & Rotational Lever-Arm Sensitivity

For a Cartesian XYZ gantry, linear encoders map directly to orthogonal axes, so angular error appears primarily through rail yaw or Z-carriage roll. For a SCARA or articulated multi-channel pipetting arm of link lengths $(L_1, L_2)$ and joint angles $(\theta_1, \theta_2)$, forward kinematics gives:

$$x = L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2), \qquad y = L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2)$$

Small encoder or backlash perturbations $(\delta\theta_1, \delta\theta_2)$ propagate linearly through the manipulator Jacobian $J(\theta_1, \theta_2)$:

$$\begin{bmatrix} \delta x \\ \delta y \end{bmatrix} = J(\theta_1, \theta_2) \begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix} = \begin{bmatrix} -L_1 \sin\theta_1 - L_2 \sin(\theta_1 + \theta_2) & -L_2 \sin(\theta_1 + \theta_2) \\ L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2) & L_2 \cos(\theta_1 + \theta_2) \end{bmatrix} \begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix}$$

At an effective radial lever arm $L_{\text{arm}}$, an angular uncertainty $\sigma_\theta$ (in radians) contributes lateral tip dispersion $\sigma_{\text{rot}} = L_{\text{arm}} \sigma_\theta$. Even an apparently small angular backlash of $0.00040\text{ rad}$ ($0.023^\circ$) across a $300\text{ mm}$ lever arm introduces $0.120\text{ mm}$ of lateral tip error, which can exceed thermal expansion over a $10\text{ K}$ lab swing.

## 3. Root-Sum-Square (RSS) Tip-to-Well Error Budget & Clearance Margin

Following NIST Technical Note 1297 uncertainty-combination principles, independent random positioning error sources combine in quadrature rather than arithmetic summation:

$$\sigma_{xy} = \sqrt{\sigma_{\text{stage}}^2 + \sigma_{\text{fid}}^2 + (L_{\text{arm}} \sigma_\theta)^2}$$

Here $\sigma_{\text{stage}}$ captures linear axis repeatability, $\sigma_{\text{fid}}$ captures fiducial registration uncertainty, and $L_{\text{arm}} \sigma_\theta$ captures angular backlash or yaw coupling. By contrast, uncalibrated systematic bias (such as an uncompensated thermal offset or plate-nest datum shift) must be added deterministically rather than inside the RSS square root.

Consider a 384-well microplate with well pitch $4.50\text{ mm}$ and circular well opening radius $r_{\text{well}} = 1.65\text{ mm}$ probed by a disposable tip of outer radius $r_{\text{tip}} = 0.70\text{ mm}$. Defining a $3\sigma_{xy}$ radial envelope gives the geometric collision-free clearance margin:

$$\Delta_{\text{margin}} = r_{\text{well}} - r_{\text{tip}} - 3\sigma_{xy}$$

If $\Delta_{\text{margin}} \le 0$, the $3\sigma$ tail predicts tip-to-wall contact, risking tip bending, cross-well droplet splash, or premature Z-crash detection.

## 4. Worked Numerical Example: Synthetic Deck `SynthDeck-01`

Suppose synthetic workcell `SynthDeck-01` has linear stage repeatability $\sigma_{\text{stage}} = 0.060\text{ mm}$, fiducial fit residual $\sigma_{\text{fid}} = 0.050\text{ mm}$, effective lever arm $L_{\text{arm}} = 240.0\text{ mm}$, and angular repeatability $\sigma_\theta = 0.00030\text{ rad}$.

1. **Rotational lever-arm term:** $L_{\text{arm}} \sigma_\theta = 240.0 \times 0.00030 = 0.0720\text{ mm}$.
2. **Combined RSS error:**
   $$\sigma_{xy} = \sqrt{0.060^2 + 0.050^2 + 0.0720^2} = \sqrt{0.0036 + 0.0025 + 0.005184} = \sqrt{0.011284} = 0.1062\text{ mm}$$
3. **Clearance margin in a 384-well plate** ($r_{\text{well}} = 1.65\text{ mm}$, $r_{\text{tip}} = 0.70\text{ mm}$):
   $$\Delta_{\text{margin}} = 1.65 - 0.70 - 3(0.1062) = 0.95 - 0.3187 = 0.6313\text{ mm}$$

Because $\Delta_{\text{margin}} = 0.631\text{ mm} > 0$, random dispersion leaves ample clearance—provided no uncalibrated $0.7\text{ mm}$ systematic nest shift exists.

## 5. Failure Modes & Non-Operational Boundaries

Three recurring kinematics failures appear in automated bench models: (i) **collinear fiducial degeneration**, where calibrating three points along a single row creates an ill-conditioned $D^T D$ matrix; (ii) **unmodeled Z-height coupled tilt**, where an upright tip tilted by $\phi$ shifts $(x, y)$ by $L_{\text{tip}} \sin\phi$ at plate bottom relative to deck top; and (iii) **thermal frame drift**, where a $5\text{ K}$ change in an aluminum gantry of span $500\text{ mm}$ ($\alpha_{\text{Al}} \approx 23 \times 10^{-6}\text{ K}^{-1}$) introduces $0.0575\text{ mm}$ deterministic drift. All equations here represent idealized synthetic engineering budgets and establish no physical robot safety certification or live calibration SOP.
