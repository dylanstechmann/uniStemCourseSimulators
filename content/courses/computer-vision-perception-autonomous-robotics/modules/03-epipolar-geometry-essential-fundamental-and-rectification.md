# Epipolar Geometry, Essential & Fundamental Matrices & Stereo Rectification

## Learning aims

A single calibrated camera collapses every three-dimensional scene point onto a ray, discarding metric depth unless the target lies on a known plane. Adding a second camera displaced by a nonzero baseline vector—or moving a wrist camera to a second viewpoint—restores three-dimensional triangulation, because the rays from both optical centers intersect uniquely at the physical scene point. Before triangulation can succeed, however, the vision pipeline must solve the **correspondence problem**: given pixel $\mathbf{u}_1$ in the left image, where in the right image does its matching projection $\mathbf{u}_2$ lie? Searching an entire two-dimensional image for every pixel is both computationally prohibitive and plagued by false matches on repetitive laboratory hardware such as identical $96$-well microplate grids.

Epipolar geometry collapses that two-dimensional search down to a single one-dimensional line per feature point. This lesson derives the algebraic coplanarity constraint linking two views through the calibrated **Essential matrix** $E$ and uncalibrated **Fundamental matrix** $F$, proves their rank-$2$ singular-value structure and degree-of-freedom counts, quantifies geometric point-to-epipolar-line distance for correspondence gating, establishes Hartley isotropic point normalization for well-conditioned linear estimation, and shows how **stereo rectification** aligns all epipolar lines onto identical horizontal scanlines. All models remain strictly original synthetic teaching constructions and provide no live robot authorization, ISO-10218 safety sign-off, or clinical validation.

## Coplanarity, epipoles, and the Essential and Fundamental matrices

Consider two calibrated cameras $\mathcal{F}_1$ and $\mathcal{F}_2$ observing a static 3D point $\mathbf{P}$ in space. Let $\mathbf{P}_1$ and $\mathbf{P}_2$ denote its coordinates in frames $\mathcal{F}_1$ and $\mathcal{F}_2$, related by rigid extrinsic motion $(R, \mathbf{t}) \in SE(3)$ mapping frame $1$ into frame $2$:

$$
\mathbf{P}_2 = R\, \mathbf{P}_1 + \mathbf{t}.
$$

Here $\mathbf{t}$ is the translation vector from the optical center of camera $2$ to the optical center of camera $1$, expressed in frame $2$ (its norm $B = \|\mathbf{t}\|_2 > 0$ is the stereo **baseline**). The three vectors $\mathbf{P}_2$, $\mathbf{t}$, and $R \mathbf{P}_1$ lie in a single plane—the **epipolar plane** passing through both optical centers $\mathbf{O}_1, \mathbf{O}_2$ and the scene point $\mathbf{P}$. The line connecting $\mathbf{O}_1$ and $\mathbf{O}_2$ intersects image plane $1$ at epipole $\mathbf{e}_1$ and image plane $2$ at epipole $\mathbf{e}_2$, while the intersection of the epipolar plane with image plane $2$ forms the **epipolar line** $\mathbf{l}_2$. Every point along the ray from $\mathbf{O}_1$ through $\mathbf{P}$ must project onto $\mathbf{l}_2$ in camera $2$.

Algebraically, the vector $\mathbf{t} \times \mathbf{P}_2$ is perpendicular to the epipolar plane, so its dot product with $R \mathbf{P}_1$ vanishes identically. Writing the cross product via the $3 \times 3$ skew-symmetric matrix $[\mathbf{t}]_\times$,

$$
[\mathbf{t}]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix},
$$

and noting that $\mathbf{P}_2^T [\mathbf{t}]_\times \mathbf{P}_2 = 0$, we obtain

$$
\mathbf{P}_2^T [\mathbf{t}]_\times \mathbf{P}_2 = \mathbf{P}_2^T [\mathbf{t}]_\times \left(R\, \mathbf{P}_1 + \mathbf{t}\right) = \mathbf{P}_2^T [\mathbf{t}]_\times R\, \mathbf{P}_1 = 0.
$$

Dividing by the positive depths $Z_1 Z_2$ converts 3D coordinates into normalized homogeneous rays $\mathbf{x}_1 = \mathbf{P}_1 / Z_1$ and $\mathbf{x}_2 = \mathbf{P}_2 / Z_2$ and defines the **Essential matrix** $E = [\mathbf{t}]_\times R$:

$$
\mathbf{x}_2^T E\, \mathbf{x}_1 = 0, \qquad E = [\mathbf{t}]_\times R.
$$

Because $E$ encodes three rotational degrees of freedom in $R$ and three translational components in $\mathbf{t}$ minus one overall scale factor (scaling $\mathbf{t}$ by $\alpha > 0$ leaves $\mathbf{x}_2^T E \mathbf{x}_1 = 0$ unchanged—expressing monocular two-view **scale ambiguity**!), the Essential matrix has exactly **five degrees of freedom**. Its singular value decomposition satisfies a famous algebraic signature proved by Huang and Faugeras: a real $3 \times 3$ matrix is a valid Essential matrix if and only if it has **rank $2$ with two equal positive singular values and one zero singular value**:

$$
E = U \operatorname{diag}(\sigma, \sigma, 0) V^T, \qquad \sigma = \|\mathbf{t}\|_2 > 0.
$$

Now substitute calibrated pixel coordinates $\tilde{\mathbf{u}}_1 = K_1 \mathbf{x}_1$ and $\tilde{\mathbf{u}}_2 = K_2 \mathbf{x}_2$ ($\mathbf{x}_i = K_i^{-1} \tilde{\mathbf{u}}_i$) into the Essential constraint to obtain the **Fundamental matrix** $F$ directly in pixel coordinates:

$$
\tilde{\mathbf{u}}_2^T F\, \tilde{\mathbf{u}}_1 = 0, \qquad F = K_2^{-T} E\, K_1^{-1}.
$$

Because $K_1$ and $K_2$ are invertible, $F$ inherits $\operatorname{rank}(F) = 2$ ($\det F = 0$) from $E$, but its two nonzero singular values need no longer be equal. A $3 \times 3$ homogeneous matrix has $9 - 1 = 8$ free parameters up to scale, and imposing $\det(F) = 0$ removes one constraint, leaving **$F$ with exactly seven degrees of freedom**. Moreover, $\mathbf{l}_2 = F \tilde{\mathbf{u}}_1 = (a, b, c)^T$ is the exact homogeneous line equation $a u_2 + b v_2 + c = 0$ of the epipolar line in image $2$, while the right and left null spaces of $F$ locate the epipoles: $F \mathbf{e}_1 = \mathbf{0}$ and $F^T \mathbf{e}_2 = \mathbf{0}$.

## Derivation: point-to-epipolar-line distance, Hartley normalization, and rectified geometry

### 1. Geometric epipolar error versus algebraic residual

When testing whether a candidate matched pixel $\tilde{\mathbf{u}}_2 = (u_2, v_2, 1)^T$ agrees with its epipolar line $\mathbf{l}_2 = F \tilde{\mathbf{u}}_1 = (a, b, c)^T$, the raw algebraic value $|\tilde{\mathbf{u}}_2^T \mathbf{l}_2|$ is scale-dependent and lacks pixel units. Normalizing the line normal vector $(a, b)^T$ recovers the exact **Euclidean perpendicular distance in pixels** from pixel $\mathbf{u}_2$ to line $\mathbf{l}_2$:

$$
d_\perp\!\left(\mathbf{u}_2, \mathbf{l}_2\right) = \frac{\left|\tilde{\mathbf{u}}_2^T \mathbf{l}_2\right|}{\sqrt{a^2 + b^2}} = \frac{\left|a u_2 + b v_2 + c\right|}{\sqrt{a^2 + b^2}}.
$$

In symmetrical stereo matching and RANSAC Fundamental estimation, practitioners frequently evaluate either the symmetric epipolar distance $d_\perp(\mathbf{u}_2, F \tilde{\mathbf{u}}_1)^2 + d_\perp(\mathbf{u}_1, F^T \tilde{\mathbf{u}}_2)^2$ or the first-order **Sampson error** (which approximates true geometric reprojection error to first order in one closed-form division):

$$
d_{\mathrm{Sampson}}^2 = \frac{\left(\tilde{\mathbf{u}}_2^T F \tilde{\mathbf{u}}_1\right)^2}{\left(F \tilde{\mathbf{u}}_1\right)_x^2 + \left(F \tilde{\mathbf{u}}_1\right)_y^2 + \left(F^T \tilde{\mathbf{u}}_2\right)_x^2 + \left(F^T \tilde{\mathbf{u}}_2\right)_y^2}.
$$

### 2. Why the 8-point algorithm requires Hartley isotropic normalization

Each correspondence $(u_1, v_1) \leftrightarrow (u_2, v_2)$ generates one linear equation in the nine entries of $F$:

$$
\begin{bmatrix} u_2 u_1 & u_2 v_1 & u_2 & v_2 u_1 & v_2 v_1 & v_2 & u_1 & v_1 & 1 \end{bmatrix} \mathbf{f} = 0.
$$

Stacking $n \ge 8$ matches forms $A \mathbf{f} = \mathbf{0}$. On a $1280 \times 960$ image, however, entries like $u_2 u_1$ reach magnitude $10^6$, linear entries like $u_1$ reach $10^3$, and the last column equals $1$. That million-fold spread makes $A^T A$ severely ill-conditioned (condition numbers easily exceeding $10^{12}$), causing raw SVD solutions to amplify sub-pixel corner noise wildly. **Hartley isotropic normalization** applies similarity transforms $T_1, T_2$ that shift each image's point centroid to $(0, 0)$ and scale coordinates by $s = \sqrt{2} / \bar{r}$ so that mean radial distance from the origin equals $\sqrt{2}$:

$$
\bar{r} = \frac{1}{N} \sum_{i=1}^{N} \sqrt{(u_i - \bar{u})^2 + (v_i - \bar{v})^2}, \qquad s = \frac{\sqrt{2}}{\bar{r}}, \qquad T = \begin{bmatrix} s & 0 & -s \bar{u} \\ 0 & s & -s \bar{v} \\ 0 & 0 & 1 \end{bmatrix}.
$$

After estimating $\hat{F}$ from normalized points, enforcing rank $2$ by zeroing the smallest singular value $\sigma_3 \to 0$, and transforming back via $F = T_2^T \hat{F} T_1$, numerical accuracy improves by several orders of magnitude.

### 3. Stereo rectification and pure horizontal epipolar lines

Now consider an ideal horizontally aligned stereo pair with identical intrinsics ($K_1 = K_2 = K$), zero relative rotation ($R = I_3$), and pure horizontal baseline $\mathbf{t} = (-B, 0, 0)^T$ (or $(+B, 0, 0)^T$). Evaluating the Essential matrix $E = [\mathbf{t}]_\times I_3$ gives

$$
E = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & -t_x \\ 0 & t_x & 0 \end{bmatrix} \implies \mathbf{x}_2^T E\, \mathbf{x}_1 = t_x (y_{n1} - y_{n2}) = 0 \implies y_{n1} = y_{n2} \iff v_1 = v_2.
$$

Every epipolar line becomes a **pure horizontal image row** ($v_2 = v_1$), and the epipoles move to infinity along the horizontal axis! **Stereo rectification** computes two virtual in-place 3D camera rotations $R_{\mathrm{rect},1}$ and $R_{\mathrm{rect},2}$ that rotate both optical axes perpendicular to the baseline vector $\mathbf{t}$ and align both image $x$-axes parallel to $\mathbf{t}$, applying planar homographies $H_1 = K_{\mathrm{rect}} R_{\mathrm{rect},1} K_1^{-1}$ and $H_2 = K_{\mathrm{rect}} R_{\mathrm{rect},2} K_2^{-1}$ to warp raw left and right images onto coplanar scanlines. In a $1280 \times 960$ image, restricting stereo block matching from all $960$ rows to the single rectified row cuts search dimensionality by $960\times$ (and restricting to a finite disparity range $d \in [0, d_{\max}]$ cuts total search candidates by $W H / d_{\max}$).

Finally, when decomposing an estimated Essential matrix $E = U \operatorname{diag}(\sigma, \sigma, 0) V^T$ into candidate camera poses, algebra yields **four distinct $(R, \mathbf{t})$ combinations** (two rotations $U W V^T, U W^T V^T$ paired with $\pm \mathbf{u}_3$, where $W$ is a $90^\circ$ rotation about $z$). Only **one** of those four pairs places triangulated scene points strictly in front of *both* cameras ($Z_1 > 0$ and $Z_2 > 0$); testing this **cheirality condition** selects the unique physically valid pose.

## Fully worked example

Inspect a synthetic two-camera robotic perception rig calibrated for an autonomous sample-sorting bench:

1. **Pure horizontal baseline Essential matrix and singular values:**
   Suppose camera 2 sits shifted horizontally by baseline $\mathbf{t} = (0.120, 0, 0)^T\ \mathrm{m}$ with identity relative rotation $R = I_3$. Its Essential matrix is
   $$
   E = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0.120 & 0 \end{bmatrix} - \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0.120 \\ 0 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & -0.120 \\ 0 & 0.120 & 0 \end{bmatrix}.
   $$
   Computing $E^T E = \operatorname{diag}(0,\ 0.0144,\ 0.0144)$ immediately confirms singular values $(\sigma_1, \sigma_2, \sigma_3) = (0.120,\ 0.120,\ 0.000)\ \mathrm{m}$—matching the exact rank-$2$, equal-singular-value Essential signature with $\sigma_1 = \sigma_2 = \|\mathbf{t}\|_2 = 0.120\ \mathrm{m}$.

2. **Point-to-epipolar-line distance gating:**
   Before rectification, projecting a vial-cap corner $\tilde{\mathbf{u}}_1$ through the Fundamental matrix yields the right-image epipolar line $\mathbf{l}_2 = F \tilde{\mathbf{u}}_1 = (3.0, -4.0, 200.0)^T$. A candidate feature matcher proposes pixel $\mathbf{u}_2 = (100.0, 128.0)$ in image $2$. Evaluate the algebraic dot product and line-normal norm:
   $$
   \left|\tilde{\mathbf{u}}_2^T \mathbf{l}_2\right| = \left|3.0(100.0) - 4.0(128.0) + 200.0\right| = \left|300.0 - 512.0 + 200.0\right| = 12.0, \qquad \sqrt{3.0^2 + (-4.0)^2} = 5.0.
   $$
   The exact geometric epipolar error is
   $$
   d_\perp = \frac{12.0}{5.0} = 2.40\ \mathrm{px}.
   $$
   Against a typical $1.00\ \mathrm{px}$ geometric epipolar acceptance gate, this match fails decisively and must be rejected as an outlier (such as a false match onto an adjacent identical microplate well!).

3. **Hartley normalization scale factor and rectified search reduction:**
   Given feature correspondences across a $1280 \times 960\ \mathrm{px}$ sensor whose mean radial distance from their centroid is $\bar{r} = 350.0\ \mathrm{px}$, Hartley isotropic normalization rescales pixel coordinates by
   $$
   s = \frac{\sqrt{2}}{350.0} = 4.041 \times 10^{-3}\ \mathrm{px}^{-1} \quad (\text{or } 4.041\ \text{per } 1000\ \mathrm{px}),
   $$
   mapping mean radius cleanly onto $\sqrt{2}$ before SVD estimation. After stereo rectification onto horizontal scanlines with maximum disparity window $d_{\max} = 160\ \mathrm{px}$, the per-pixel search space drops from $1280 \times 960 = 1{,}228{,}800$ candidate locations to $160$ pixels along one row—a speedup factor of $1{,}228{,}800 / 160 = 7680\times$ (and $960\times$ in vertical row elimination alone).

## Regimes and model breakdown

Two classic geometric degeneracies break Fundamental and Essential matrix estimation. First, if all observed scene points lie on a **single flat plane** (such as an empty lab benchtop with zero 3D height relief) or if the camera undergoes **pure rotation** ($\mathbf{t} = \mathbf{0}$), the 8-point linear system becomes rank-deficient and $F$ is no longer uniquely determined; homography estimation must be used instead. Second, standard stereo rectification fails whenever the epipole lies *inside* the image (forward camera motion directly along the optical axis, where epipolar lines radiate like spokes from the focus of expansion rather than running parallel). Finally, residual vertical rectification error $|v_L - v_R| > 0.5\ \mathrm{px}$ caused by mechanical stereo-bar flex or thermal expansion breaks 1D scanline block matching and injects severe systematic depth bias—a failure mode directly audited in the Lesson 13 virtual lab. All stereo-geometry derivations here are synthetic teaching models and confer no operational robot or safety certification.
