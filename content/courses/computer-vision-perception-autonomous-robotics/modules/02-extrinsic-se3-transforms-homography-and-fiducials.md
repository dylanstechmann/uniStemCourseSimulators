# Extrinsic Rigid Transforms SE(3), Planar Homography & ArUco Fiducial Lab-Deck Registration

## Learning aims

Knowing where a reagent vial projects inside an overhead camera frame is only half of the localization chain; a robotic manipulator moves its joints in the robot base frame $\mathcal{F}_B$, not in camera coordinates $\mathcal{F}_C$. Converting a camera-frame detection into an executable pick coordinate requires a rigid six-degree-of-freedom extrinsic transformation in the Special Euclidean group $SE(3)$, carefully composed across camera mounts, deck fixtures, and end-effector frames without introducing handedness flips or sign errors. Equally important, many benchtop automation tasks inspect flat liquid-handling decks, calibration boards, or planar microplate tops where depth lies on a single plane—allowing a projective planar homography $H$ and square fiducial markers (such as ArUco or AprilTag patterns) to register deck coordinates rapidly.

This lesson builds fluent, error-proof coordinate-frame algebra on $SO(3)$ and $SE(3)$, formulates the hand-eye calibration problem $A X = X B$, derives the $3 \times 3$ planar homography matrix and its four-point correspondence requirement, and quantifies how tiny sub-pixel corner jitter on a small fiducial tag magnifies into large lateral registration errors when extrapolated across a benchtop workspace. All numerical models and fiducial examples are original synthetic teaching formulations and confer no live actuator authorization, ISO-10218 robot safety certification, or clinical laboratory validation.

## Rigid transformations on SO(3) and SE(3)

A three-dimensional rigid body orientation between frame $\mathcal{F}_A$ and frame $\mathcal{F}_B$ is represented by a $3 \times 3$ rotation matrix $R_{BA} \in SO(3)$ whose columns express the unit basis vectors of $\mathcal{F}_A$ resolved in $\mathcal{F}_B$. Membership in the Special Orthogonal group $SO(3)$ enforces six independent algebraic constraints on the nine entries of $R_{BA}$, leaving exactly three rotational degrees of freedom:

$$
SO(3) = \left\{ R \in \mathbb{R}^{3 \times 3} \;\middle|\; R^T R = I_3, \quad \det(R) = +1 \right\}.
$$

Checking $\det(R) = +1$ (rather than $-1$, which represents an improper mirror reflection) is mandatory whenever constructing a camera-to-base frame by inspection. Combining rotation $R_{BA}$ with the translation vector $\mathbf{t}_{BA} \in \mathbb{R}^3$ (pointing from the origin of $\mathcal{F}_B$ to the origin of $\mathcal{F}_A$, expressed in $\mathcal{F}_B$) yields the $4 \times 4$ homogeneous transformation matrix $T_{BA} \in SE(3)$:

$$
T_{BA} = \begin{bmatrix} R_{BA} & \mathbf{t}_{BA} \\ \mathbf{0}^T & 1 \end{bmatrix}, \qquad \begin{bmatrix} \mathbf{p}_B \\ 1 \end{bmatrix} = T_{BA} \begin{bmatrix} \mathbf{p}_A \\ 1 \end{bmatrix} \iff \mathbf{p}_B = R_{BA}\, \mathbf{p}_A + \mathbf{t}_{BA}.
$$

Adopt strict subscript-cancellation discipline: the right subscript of $T_{BA}$ cancels the subscript of $\mathbf{p}_A$ to yield $\mathbf{p}_B$. Chaining multiple transforms across a robotic cell—for example, mapping a well center $\mathbf{p}_D$ in deck frame $\mathcal{F}_D$ through camera frame $\mathcal{F}_C$ into base frame $\mathcal{F}_B$—follows associative matrix multiplication:

$$
T_{BD} = T_{BC}\, T_{CD} = \begin{bmatrix} R_{BC} R_{CD} & R_{BC} \mathbf{t}_{CD} + \mathbf{t}_{BC} \\ \mathbf{0}^T & 1 \end{bmatrix}.
$$

Equally crucial, never compute $T_{BA}^{-1}$ via generic numerical matrix inversion when its analytical group inverse is exact, faster, and preserves orthogonality:

$$
T_{AB} = T_{BA}^{-1} = \begin{bmatrix} R_{BA}^T & -R_{BA}^T \mathbf{t}_{BA} \\ \mathbf{0}^T & 1 \end{bmatrix}.
$$

Notice that the inverse translation is $-R_{BA}^T \mathbf{t}_{BA}$, *not* simply $-\mathbf{t}_{BA}$! Negating $\mathbf{t}_{BA}$ without rotating it into $\mathcal{F}_A$ is one of the most frequent bugs in ad-hoc robotics scripts and silently corrupts every downstream grasp waypoint.

In practical laboratory workcells, determining the fixed rigid mount between a camera and a robot is the classic **hand-eye calibration** problem. For an **eye-in-hand** camera bolted to the robot wrist flange $\mathcal{F}_E$, let $X = T_{EC}$ denote the unknown fixed flange-to-camera transform. Moving the arm between two poses $i$ and $j$ while viewing a stationary calibration board yields relative flange motion $A_{ij} = T_{B E_i}^{-1} T_{B E_j}$ (from forward kinematics) and relative camera motion $B_{ij} = T_{C_i W} T_{C_j W}^{-1}$ (from target pose estimation), closing the kinematic loop via the Sylvester-type matrix equation

$$
A_{ij}\, X = X\, B_{ij}.
$$

At least two relative motions with non-parallel rotation axes are required to solve $A X = X B$ uniquely for both rotation $R_X$ and translation $\mathbf{t}_X$; pure planar translations or rotations about a single vertical axis leave translation along that axis unobservable. For an **eye-to-hand** overhead camera fixed to the bench frame, the identical algebraic form applies with $X = T_{BC}$ linking base to camera via a fiducial held in the robot gripper.

## Planar homography and reprojection error

Whenever all observed points lie on a single physical plane—such as the $Z_W = 0$ deck surface of an automated liquid handler or a flat checkerboard target—the full $3 \times 4$ camera projection matrix $P = K \begin{bmatrix} \mathbf{r}_1 & \mathbf{r}_2 & \mathbf{r}_3 & \mathbf{t} \end{bmatrix}$ drops its third column $\mathbf{r}_3$ because $Z_W = 0$:

$$
s \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = K \begin{bmatrix} \mathbf{r}_1 & \mathbf{r}_2 & \mathbf{t} \end{bmatrix} \begin{bmatrix} X_W \\ Y_W \\ 1 \end{bmatrix} = H \begin{bmatrix} X_W \\ Y_W \\ 1 \end{bmatrix}.
$$

The resulting $3 \times 3$ nonsingular matrix $H \propto K \begin{bmatrix} \mathbf{r}_1 & \mathbf{r}_2 & \mathbf{t} \end{bmatrix}$ is a **planar homography**. Although $H$ contains nine scalar entries, homogeneous scaling invariance ($H$ and $\alpha H$ induce identical pixel projections for any $\alpha \neq 0$) reduces $H$ to **eight independent degrees of freedom**. Each matched 2D-to-2D correspondence $(X_i, Y_i) \leftrightarrow (u_i, v_i)$ supplies two linear homogeneous equations after eliminating scale $s = h_{31} X_i + h_{32} Y_i + h_{33}$:

$$
u_i \left(h_{31} X_i + h_{32} Y_i + h_{33}\right) - \left(h_{11} X_i + h_{12} Y_i + h_{13}\right) = 0,
$$

$$
v_i \left(h_{31} X_i + h_{32} Y_i + h_{33}\right) - \left(h_{21} X_i + h_{22} Y_i + h_{23}\right) = 0.
$$

Therefore, solving for $H$ via the **Direct Linear Transform (DLT)** requires a minimum of **four point correspondences** with no three points collinear—conveniently supplied by the four outer corners of a single square ArUco fiducial marker! When more than four points are measured (such as four perimeter deck fiducials providing $16$ corners), DLT yields an initial algebraic estimate that is refined by minimizing geometric **reprojection root-mean-square error (RMSE)** across all $N$ corners:

$$
e_{\mathrm{rms}} = \sqrt{\frac{1}{N} \sum_{i=1}^{N} \left[ \left(u_i - \hat{u}_i\right)^2 + \left(v_i - \hat{v}_i\right)^2 \right]}.
$$

Once $K$ is known and $H$ is estimated, the deck pose $(R_{CW}, \mathbf{t}_{CW})$ is recovered directly from $K^{-1} H = \lambda \begin{bmatrix} \mathbf{r}_1 & \mathbf{r}_2 & \mathbf{t} \end{bmatrix}$ by normalizing $\lambda = \|\mathbf{h}_1'\|_2$ (or the average norm of the first two columns), setting $\mathbf{r}_1 = \mathbf{h}_1' / \lambda$, $\mathbf{r}_2 = \mathbf{h}_2' / \lambda$, $\mathbf{r}_3 = \mathbf{r}_1 \times \mathbf{r}_2$, $\mathbf{t} = \mathbf{h}_3' / \lambda$, and projecting $\begin{bmatrix} \mathbf{r}_1 & \mathbf{r}_2 & \mathbf{r}_3 \end{bmatrix}$ onto the nearest proper rotation matrix in $SO(3)$ via singular value decomposition (SVD).

## Derivation: fiducial angular lever-arm extrapolation error

A pervasive mistake in benchtop robotics is printing a single compact $40\ \mathrm{mm}$ ArUco sticker, taping it near one edge of a $400\ \mathrm{mm}$ deck, and extrapolating every microplate well coordinate from that single marker's estimated pose. Derive the exact lateral extrapolation uncertainty induced by sub-pixel corner noise $\sigma_u$ on a square marker of side length $s_m$ observed fronto-parallel at standoff $Z$ and focal length $f$.

Each of the four square corners sits at distance $r_m = s_m / \sqrt{2}$ from the marker center. An isotropic pixel localization standard deviation $\sigma_u$ maps to metric corner position noise $\sigma_c = (Z / f) \sigma_u$ along the tangential direction perpendicular to each corner's radial vector. A small in-plane yaw perturbation $\delta\psi$ shifts each corner tangentially by $r_m \delta\psi$. Under ordinary least squares over the four independent corner tangential displacements $\delta \tau_i = r_m \delta\psi + \epsilon_i$ with $\operatorname{Var}(\epsilon_i) = \sigma_c^2$, the Fisher information for yaw angle $\psi$ sums over all four corners:

$$
\mathcal{I}(\psi) = \sum_{i=1}^{4} \frac{r_m^2}{\sigma_c^2} = \frac{4 r_m^2}{\sigma_c^2} = \frac{4 (s_m^2 / 2)}{\sigma_c^2} = \frac{2 s_m^2}{\sigma_c^2}.
$$

Inverting Fisher information yields the Cramér-Rao lower bound on marker yaw standard deviation:

$$
\sigma_\psi = \frac{1}{\sqrt{\mathcal{I}(\psi)}} = \frac{\sigma_c}{\sqrt{2}\, s_m} = \frac{Z\, \sigma_u}{\sqrt{2}\, f\, s_m}.
$$

Now extrapolate the estimated deck frame to a target tube located at radial distance $L_{\mathrm{ext}}$ away from the marker center. The angular yaw jitter sweeps a perpendicular lateral registration error $\sigma_{\mathrm{ext}} = L_{\mathrm{ext}}\, \sigma_\psi$:

$$
\sigma_{\mathrm{ext}} = \left(\frac{L_{\mathrm{ext}}}{\sqrt{2}\, s_m}\right) \sigma_c.
$$

Look closely at the dimensionless **lever-arm amplification factor** $L_{\mathrm{ext}} / (\sqrt{2}\, s_m)$: if $L_{\mathrm{ext}} = 300\ \mathrm{mm}$ and $s_m = 40\ \mathrm{mm}$, single-corner noise is magnified more than fivefold! By contrast, placing four fiducials at the *outer perimeter* of a $400\ \mathrm{mm}$ deck replaces $s_m$ with the deck span ($\sim 400\ \mathrm{mm}$) and shifts every target *inside* the convex hull of the markers ($L_{\mathrm{ext}} \le s_{\mathrm{deck}} / 2$), slashing rotational extrapolation error by an order of magnitude—and simultaneously suppressing out-of-plane pitch/roll tilt errors that grow even more severely than in-plane yaw.

## Fully worked example

Consider an overhead calibrated camera $\mathcal{F}_C$ mounted $1.000\ \mathrm{m}$ above a synthetic laboratory robot base $\mathcal{F}_B$ looking straight downward, rotated so that camera $+x_C$ aligns with robot $+y_B$, camera $+y_C$ aligns with robot $+x_B$, and camera $+z_C$ aligns with robot $-z_B$, with optical center located at $\mathbf{t}_{BC} = (0.400, 0.250, 1.000)^T\ \mathrm{m}$ in $\mathcal{F}_B$.

1. **Verify $R_{BC} \in SO(3)$ and map a detected tube into base coordinates:**
   Construct $R_{BC}$ from the basis-vector mapping:
   $$
   R_{BC} = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & -1 \end{bmatrix}, \qquad R_{BC}^T R_{BC} = I_3, \qquad \det(R_{BC}) = (-1)(-1) = +1.
   $$
   Both orthonormality and right-handedness hold strictly. Suppose the camera detects a sample tube cap at $\mathbf{p}_C = (0.100, -0.050, 0.800)^T\ \mathrm{m}$. Applying $T_{BC}$ produces
   $$
   \mathbf{p}_B = R_{BC}\,\mathbf{p}_C + \mathbf{t}_{BC} = \begin{bmatrix} -0.050 \\ +0.100 \\ -0.800 \end{bmatrix} + \begin{bmatrix} 0.400 \\ 0.250 \\ 1.000 \end{bmatrix} = \begin{bmatrix} 0.350 \\ 0.350 \\ 0.200 \end{bmatrix}\ \mathrm{m}.
   $$
   Notice the physical check: the camera sits at $z_B = 1.000\ \mathrm{m}$ looking down ($-z_B$), so a tube $0.800\ \mathrm{m}$ below the lens sits at deck height $z_B = 0.200\ \mathrm{m}$ above the robot base plane.

2. **Compute the exact inverse transform $T_{CB} = T_{BC}^{-1}$:**
   Because $R_{BC}$ is symmetric ($R_{BC}^T = R_{BC}$),
   $$
   \mathbf{t}_{CB} = -R_{BC}^T \mathbf{t}_{BC} = -\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & -1 \end{bmatrix} \begin{bmatrix} 0.400 \\ 0.250 \\ 1.000 \end{bmatrix} = \begin{bmatrix} -0.250 \\ -0.400 \\ +1.000 \end{bmatrix}\ \mathrm{m},
   $$
   with Euclidean norm $\|\mathbf{t}_{CB}\|_2 = \sqrt{(-0.250)^2 + (-0.400)^2 + 1.000^2} = \sqrt{1.2225} = 1.1057\ \mathrm{m}$ (matching $\|\mathbf{t}_{BC}\|_2$ identically, since orthogonal rotations preserve vector norms). Check the round trip: $R_{BC}^T \mathbf{p}_B + \mathbf{t}_{CB} = (0.350 - 0.250,\ 0.350 - 0.400,\ -0.200 + 1.000)^T = (0.100, -0.050, 0.800)^T = \mathbf{p}_C$.

3. **Fiducial lever-arm extrapolation error and reprojection RMSE audit:**
   Using the camera from Lesson 1 ($\Delta s = 0.500\ \mathrm{mm/px}$ at $Z = 0.800\ \mathrm{m}$), an ArUco tag of side $s_m = 40.0\ \mathrm{mm}$ suffers corner localization noise $\sigma_u = 0.20\ \mathrm{px}$, giving metric corner noise $\sigma_c = 0.20 \times 0.500 = 0.100\ \mathrm{mm}$. The marker yaw uncertainty is
   $$
   \sigma_\psi = \frac{0.100}{\sqrt{2} \times 40.0} = 1.768 \times 10^{-3}\ \mathrm{rad} = 1.768\ \mathrm{mrad}.
   $$
   Extrapolating across $L_{\mathrm{ext}} = 300.0\ \mathrm{mm}$ to a distant vial adds lateral uncertainty
   $$
   \sigma_{\mathrm{ext}} = 300.0 \times 1.768 \times 10^{-3} = 0.530\ \mathrm{mm},
   $$
   more than five times larger than the single-corner uncertainty. Meanwhile, if the four detected marker corners exhibit Euclidean pixel reprojection residuals $(0.30, 0.40, 0.50, 0.60)\ \mathrm{px}$ under the fitted homography $H$, the marker reprojection RMSE is
   $$
   e_{\mathrm{rms}} = \sqrt{\frac{0.30^2 + 0.40^2 + 0.50^2 + 0.60^2}{4}} = \sqrt{\frac{0.09 + 0.16 + 0.25 + 0.36}{4}} = \sqrt{0.215} = 0.464\ \mathrm{px}.
   $$

## Regimes and model breakdown

Planar homography registration fails whenever targets sit above or below the reference plane $Z_W = 0$ (parallax height offset $\Delta h$ viewed at off-axis angle $\theta$ introduces lateral displacement $\Delta h \tan\theta$ that a pure 2D homography misinterprets as an in-plane shift!). On tall $50\ \mathrm{mL}$ conical tubes or stacked plate hotels, engineers must either measure height explicitly with stereo/depth sensing or mount fiducials coplanar with the grasp plane. Additionally, glossy laminated ArUco stickers suffer specular glare dropout under overhead LED ring lights, and single planar markers viewed nearly fronto-parallel exhibit two-way tilt flip ambiguity (studied further in Lesson 6 and Lesson 17). All $SE(3)$ and fiducial calculations here are synthetic educational models and do not authorize live robot motion or safety-rated workcell registration.
