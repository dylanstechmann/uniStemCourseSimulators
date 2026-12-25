# Feature Descriptors, RANSAC Outlier Iteration Bounds & PnP 6-DoF Pose Estimation

## Learning aims

Real laboratory scenes are rarely spotless isolated targets: stainless-steel clamps cast sharp shadows, adjacent tube racks share nearly identical geometric patterns, and a moving manipulator wrist partially occludes deck markers during approach. When matching keypoints between a stored CAD template and a live camera frame—or between sequential SLAM keyframes—even a strong descriptor matcher routinely leaves $30\%\text{ to }60\%$ **gross outliers** (completely mismatched pixel pairs). Feeding even a single gross outlier into an ordinary least-squares homography or 6-DoF pose estimator drags the fitted robot target centimeters off course because squared residuals weight large errors quadratically.

This lesson constructs the robust feature-to-pose pipeline from first principles. You will analyze the **Harris corner structure tensor** and eigenvalue classification, apply **Lowe's descriptor ratio test** to filter ambiguous repetitive labware matches, derive the exact probabilistic **RANSAC iteration bound** $N = \ln(1 - p)/\ln(1 - w^s)$ showing why minimal subset size $s$ and outlier ratio $(1 - w)$ trigger exponential latency blow-ups, and formulate **Perspective-n-Point (PnP)** 6-DoF camera pose estimation alongside planar pose-flip failure modes. All models are original synthetic teaching formulations and confer no live actuator authorization, ISO-10218 safety certification, or clinical validation.

## Corner detection and descriptor matching

Reliable geometric pose estimation starts with repeatable 2D keypoints that are localized tightly in *both* horizontal and vertical directions—eliminating flat textureless regions (unlocalized in both axes) and straight edges (which suffer the **aperture problem**, sliding freely along the edge direction). Consider shifting a small image window $W$ by displacement $(\Delta u, \Delta v)$. Approximating intensity change $I(u + \Delta u, v + \Delta v) - I(u, v) \approx I_u \Delta u + I_v \Delta v$ via first-order Taylor expansion turns the weighted sum of squared intensity differences into a quadratic form governed by the $2 \times 2$ symmetric **Harris structure tensor** (second-moment matrix) $M$:

$$
E(\Delta u, \Delta v) \approx \begin{bmatrix} \Delta u & \Delta v \end{bmatrix} M \begin{bmatrix} \Delta u \\ \Delta v \end{bmatrix}, \qquad M = \sum_{(u,v) \in W} w(u, v) \begin{bmatrix} I_u^2 & I_u I_v \\ I_u I_v & I_v^2 \end{bmatrix}.
$$

The two nonnegative eigenvalues $\lambda_1 \ge \lambda_2 \ge 0$ of $M$ measure principal intensity curvatures across the window:
- **Flat region:** both $\lambda_1$ and $\lambda_2$ are tiny; shifting the patch barely changes appearance.
- **Straight edge:** $\lambda_1 \gg \lambda_2 \approx 0$; shifting perpendicular to the edge changes intensity strongly, while shifting parallel does not.
- **Distinctive corner:** both $\lambda_1$ and $\lambda_2$ are large and comparable, locking location in two dimensions.

To classify corners rapidly without computing square roots for explicit eigenvalue solves at every pixel, Harris and Stephens introduced the trace-determinant corner response score (with empirical sensitivity parameter $\kappa \in [0.04, 0.06]$):

$$
R = \det(M) - \kappa \left(\operatorname{tr} M\right)^2 = \lambda_1 \lambda_2 - \kappa (\lambda_1 + \lambda_2)^2.
$$

Verify the sign behavior: on a flat region $R \approx 0$; along a sharp edge ($\lambda_2 \approx 0$) $R \approx -\kappa \lambda_1^2 < 0$; and at a strong corner ($\lambda_1 \approx \lambda_2 \gg 0$) $R \approx (1 - 4\kappa)\lambda_1^2 \gg 0$. (Alternatively, the Shi-Tomasi criterion tests $\min(\lambda_1, \lambda_2) > \tau$ directly, which often proves more stable for optical-flow feature tracking.)

Once keypoints are detected across image scales (as in SIFT, SURF, or binary ORB descriptors), each keypoint is encoded by a rotation-normalized local gradient or binary intensity-comparison vector $\mathbf{d}_i$. Matching descriptor $\mathbf{d}_i$ from image $1$ against candidate descriptors in image $2$ by nearest-neighbor distance $d_1$ alone accepts false matches whenever the scene contains identical repeating structures (such as twenty identical bottle caps). **Lowe's ratio test** compares the closest descriptor distance $d_1$ against the *second-closest* match distance $d_2$ and accepts the match only when the winner stands decisively apart from its runner-up:

$$
\frac{d_1}{d_2} < \tau_{\mathrm{ratio}} \quad (\text{typically } \tau_{\mathrm{ratio}} \in [0.70, 0.80]).
$$

On repetitive labware where two identical caps look nearly indistinguishable, $d_1 \approx d_2$ so $d_1 / d_2 \approx 0.95 > \tau_{\mathrm{ratio}}$, cleanly pruning ambiguous correspondences before geometric verification.

## Derivation: RANSAC probabilistic iteration bound and finite-trial success

Even after Lowe's ratio test, cluttered scenes still contain wrong matches. **Random Sample Consensus (RANSAC)** achieves immunity to gross outliers by repeatedly drawing a **minimal subset** of $s$ correspondences at random, fitting a candidate geometric model strictly to those $s$ points, counting how many of the remaining correspondences agree within a geometric inlier threshold $\varepsilon_{\mathrm{in}}$ (the **consensus set**), and finally refitting the model via nonlinear least squares on the largest consensus set found.

Derive the exact number of random iterations $N$ required to guarantee—with target confidence probability $p \in (0, 1)$ (commonly $p = 0.99$ or $0.995$)—that at least one sampled $s$-tuple consists purely of true inliers. Let $w \in (0, 1)$ denote the true fraction of inliers among all candidate matches (the **inlier ratio**; hence the outlier ratio is $1 - w$). Assuming independent sampling (exact with replacement and tightly approximated without replacement when total matches $M \gg s$):

1. The probability that a single randomly drawn subset of size $s$ contains *only* true inliers is
   $$
   P(\text{all } s \text{ inliers}) = w^s.
   $$
2. The probability that a single trial is contaminated by at least one outlier is therefore $1 - w^s$.
3. Across $N$ independent trials, the probability that *every single trial* fails (is contaminated by at least one outlier) is $(1 - w^s)^N$. Hence the probability of drawing at least one pure-inlier sample within $N$ trials is
   $$
   P_{\mathrm{succ}}(N) = 1 - \left(1 - w^s\right)^N.
   $$
4. Requiring $P_{\mathrm{succ}}(N) \ge p$ gives $(1 - w^s)^N \le 1 - p$. Taking natural logarithms of both sides—and remembering that $\ln(1 - w^s) < 0$, which reverses the inequality upon division—yields the exact **RANSAC iteration bound**:
   $$
   N \ge \frac{\ln(1 - p)}{\ln\!\left(1 - w^s\right)}.
   $$

Inspect the dramatic exponential sensitivity to **both** minimal subset size $s$ and inlier ratio $w$! When $w^s \ll 1$, $\ln(1 - w^s) \approx -w^s$, so $N \approx -\ln(1 - p)\, w^{-s}$:
- For **2D line fitting** ($s = 2$) at $w = 0.50, p = 0.99$: $N = \lceil 16.0 \rceil = 16$ trials.
- For **P3P camera pose** ($s = 3$) at $w = 0.50, p = 0.99$: $N = \lceil 34.5 \rceil = 35$ trials.
- For **planar homography or P4P** ($s = 4$) at $w = 0.50, p = 0.99$: $N = \lceil 71.4 \rceil = 72$ trials.
- For **5-point Essential matrix** ($s = 5$) at $w = 0.50, p = 0.99$: $N = \lceil 145.1 \rceil = 146$ trials.
- For **8-point Fundamental matrix** ($s = 8$) at $w = 0.50, p = 0.99$: $N = \lceil 1176.6 \rceil = 1177$ trials!

Even more starkly, if partial arm occlusion drops the inlier ratio on a P4P pose solver ($s = 4$) from $w = 0.50$ down to $w = 0.25$, required iterations skyrocket $16.5\times$ from $72$ to $1177$! That exponential $w^{-s}$ cliff explains why real-time vision loops always prefer the **smallest possible minimal solver** (such as P3P inside RANSAC rather than 6-point DLT) and dynamically update $N$ online using the best inlier fraction $\hat{w}$ discovered so far.

## Perspective-n-Point (PnP) 6-DoF pose estimation

Given known camera intrinsics $K$ and $n$ correspondences between known 3D object-model coordinates $\mathbf{X}_i \in \mathbb{R}^3$ (for example, CAD fiducial corners on a microplate rack) and observed undistorted 2D pixels $\mathbf{u}_i = (u_i, v_i)^T$, the **Perspective-n-Point (PnP)** problem seeks the rigid object-to-camera pose $(R, \mathbf{t}) \in SE(3)$ minimizing total squared geometric reprojection error:

$$
\min_{R \in SO(3),\ \mathbf{t} \in \mathbb{R}^3} \sum_{i=1}^{n} \left\| \mathbf{u}_i - \pi\!\left(K \left(R\, \mathbf{X}_i + \mathbf{t}\right)\right) \right\|_2^2, \qquad \pi\!\begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} a/c \\ b/c \end{bmatrix}.
$$

Each 2D point supplies $2$ scalar equations against $6$ pose degrees of freedom, so the theoretical minimum is **three points (P3P)**—which yields a quartic polynomial with up to **four distinct real solutions** resolved cleanly by verifying a fourth point (P4P). Once RANSAC-P3P isolates the clean inlier set, iterative **Levenberg-Marquardt** refinement (parameterizing incremental rotations on the Lie algebra $\mathfrak{so}(3)$ via $\delta R \approx I + [\boldsymbol{\omega}]_\times$) converges to the maximum-likelihood 6-DoF pose under isotropic pixel noise.

## Fully worked example

Audit the feature detection, matching, and RANSAC pose-estimation budget for a synthetic lab-deck vision module tracking a $4$-corner fiducial fixture:

1. **Harris corner response score:**
   At a candidate fixture corner, the structure tensor yields eigenvalues $\lambda_1 = 800.0$ and $\lambda_2 = 500.0$ with sensitivity parameter $\kappa = 0.04$:
   $$
   \det(M) = 800.0 \times 500.0 = 400{,}000, \qquad \operatorname{tr}(M) = 800.0 + 500.0 = 1300.0,
   $$
   $$
   R = 400{,}000 - 0.04 \times (1300.0)^2 = 400{,}000 - 0.04 \times 1{,}690{,}000 = 400{,}000 - 67{,}600 = +332{,}400.
   $$
   The large positive score confirms a strong 2D corner (by contrast, an edge with $\lambda_1 = 800, \lambda_2 = 0$ would yield $R = -25{,}600 < 0$).

2. **Lowe's descriptor ratio screening:**
   A candidate keypoint has nearest descriptor distance $d_1 = 42.0$ and second-nearest distance $d_2 = 70.0$:
   $$
   \frac{d_1}{d_2} = \frac{42.0}{70.0} = 0.600 < 0.75 \implies \text{accepted}.
   $$
   A competing keypoint on an identical neighboring well with $d_1 = 54.0$ and $d_2 = 58.0$ gives $d_1 / d_2 = 0.931 > 0.75$ and is rejected cleanly.

3. **RANSAC iteration bounds and finite-trial success probability:**
   For planar homography or P4P ($s = 4$) at nominal clutter ($w = 0.50$) and target confidence $p = 0.99$, $w^4 = 0.50^4 = 0.0625$:
   $$
   N_{s=4} = \frac{\ln(1 - 0.99)}{\ln(1 - 0.0625)} = \frac{-4.60517}{-0.064539} = 71.36 \implies 72\ \text{iterations}.
   $$
   If a fixed real-time controller caps execution early at $k = 50$ trials, its achieved success probability drops to
   $$
   P_{\mathrm{succ}}(50) = 1 - (1 - 0.0625)^{50} = 1 - 0.03968 = 0.9603 \quad (96.03\%),
   $$
   leaving nearly a $4\%$ chance of gross pose failure on every frame! Worse, switching to an 8-point solver ($s = 8$) at the exact same $w = 0.50$ shrinks $w^8 = 1/256 = 0.003906$ and drives $N_{s=8} = 1176.6 \implies 1177$ iterations—identical to what happens when partial occlusion halves $w$ from $0.50$ to $0.25$ on $s = 4$ ($0.25^4 = 1/256$)!

## Regimes and model breakdown

Two subtle failure modes compromise RANSAC-PnP in autonomous labs even when average reprojection error looks tiny. First, **planar pose flip ambiguity** occurs when all 3D object points lie on a single plane viewed nearly head-on (small subtended field angle): two mirrored out-of-plane tilt orientations produce nearly identical 2D projections, causing orientation estimates to jump abruptly by $30^\circ\text{ to }60^\circ$ under sub-pixel noise (addressed by multi-plane 3D marker cages or IPPE specialized planar solvers). Second, **structured coherent outliers**—for example, when an entire misplaced microplate shifts by exactly one $9.0\ \mathrm{mm}$ well pitch—form a large false consensus set that fools standard RANSAC completely! Semantic barcode/ArUco ID verification and global deck geometry constraints are mandatory to detect structured aliasing. All vision examples here remain synthetic educational models without operational or ISO-10218 safety authorization.
