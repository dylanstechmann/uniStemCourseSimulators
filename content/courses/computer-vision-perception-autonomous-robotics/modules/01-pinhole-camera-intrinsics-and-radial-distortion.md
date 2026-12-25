# Pinhole Camera Projection, Intrinsic Matrix K & Radial Lens Distortion

## Learning aims

An autonomous laboratory robot cannot aspirate a $50\ \mu\mathrm{L}$ sample from a $96$-well microplate or pick a barcoded reagent vial unless it converts two-dimensional pixel coordinates on a silicon image sensor into accurate three-dimensional metric positions on the workcell deck. That geometric bridge starts inside the camera itself. Even before accounting for where the camera is mounted on the gantry or robot wrist, optical focal length, sensor pixel pitch, principal-point offset, and radial lens curvature systematically bend rays between the physical workspace and the pixel array. A seemingly modest barrel distortion of two percent at the image periphery shifts a corner well by several millimeters—far wider than the radial clearance of a disposable pipette tip.

This lesson develops the mathematical foundations of single-camera projective image formation from first principles. You will formulate the ideal pinhole projection in homogeneous coordinates, decompose the $3 \times 3$ upper-triangular camera intrinsic matrix $K$ into focal length in pixels, pixel aspect ratio, skew, and principal point, compute ground sampling distance and angular field of view, and model nonlinear Brown-Conrady radial and tangential lens distortion. All models and examples in this course are original synthetic teaching formulations developed for self-directed STEM learning; they do not substitute for calibrated optical metrology, ISO-10218 physical robot safety certification, or clinical liquid-handling validation.

## Pinhole image formation and the camera coordinate frame

In the standard right-handed camera coordinate frame $\mathcal{F}_C$, the origin sits at the optical center (pinhole aperture) $\mathbf{O}_C$, the $+X_C$ axis points right along sensor rows, the $+Y_C$ axis points downward along sensor columns (matching standard image array indexing where row $v$ increases from top to bottom), and the $+Z_C$ axis points forward along the optical axis into the scene. Consider a three-dimensional point $\mathbf{P}_C = (X, Y, Z)^T$ in front of the camera with strictly positive depth $Z > 0$. A straight ray connecting $\mathbf{P}_C$ through the optical center $\mathbf{O}_C$ intersects the virtual image plane placed at $z = +f$ in front of the pinhole (avoiding the sign inversion of a physical rear sensor plane without changing geometry) at metric image coordinates $(x_i, y_i)$ determined by similar triangles:

$$
\frac{x_i}{f} = \frac{X}{Z}, \qquad \frac{y_i}{f} = \frac{Y}{Z}.
$$

Dividing $(X, Y, Z)$ by depth $Z$ defines the dimensionless **normalized image coordinates** on the unit focal plane $z = 1$:

$$
x_n = \frac{X}{Z}, \qquad y_n = \frac{Y}{Z}, \qquad \mathbf{x}_n = \begin{bmatrix} x_n \\ y_n \\ 1 \end{bmatrix}.
$$

Notice a foundational geometric loss at this first step: scaling $\mathbf{P}_C$ by any positive constant $\alpha > 0$ yields the identical normalized point $(\alpha X / (\alpha Z), \alpha Y / (\alpha Z)) = (x_n, y_n)$. A single monocular pinhole camera collapses an entire three-dimensional ray to one two-dimensional image point, destroying absolute metric depth unless additional geometric priors—such as a known planar deck height, a fiducial marker of known physical size, or a second calibrated viewpoint—are supplied.

To map metric image-plane distances $(x_i, y_i) = (f x_n, f y_n)$ onto discrete CMOS or CCD sensor pixels $(u, v)$, divide by the horizontal and vertical pixel pitches $p_x$ and $p_y$ (typically $2\text{ to }6\ \mu\mathrm{m}$ per pixel in industrial machine-vision cameras) and shift the origin from the optical axis intersection to the top-left corner of the pixel grid using the principal point $(c_x, c_y)$:

$$
u = \frac{f}{p_x} x_n + s y_n + c_x = f_x x_n + s y_n + c_x, \qquad v = \frac{f}{p_y} y_n + c_y = f_y y_n + c_y.
$$

Here $f_x = f / p_x$ and $f_y = f / p_y$ are the horizontal and vertical focal lengths expressed in pixel units, and $s$ is the pixel skew parameter accounting for non-orthogonal sensor axes (effectively zero on modern solid-state CMOS arrays, so $s = 0$ in almost all robotics workcells). Collecting these five intrinsic parameters into an upper-triangular $3 \times 3$ **intrinsic calibration matrix** $K$ turns perspective projection into a clean linear operation in projective (homogeneous) coordinates up to unknown positive depth scale $Z$:

$$
Z \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ Y \\ Z \end{bmatrix} = K\, \mathbf{P}_C.
$$

Separating camera-internal optics ($K$) from scene depth ($Z$) makes pixel-to-ray back-projection immediate. Given an undistorted pixel $\tilde{\mathbf{u}} = (u, v, 1)^T$, multiplying by $K^{-1}$ recovers the unit-depth ray direction $\mathbf{x}_n = K^{-1} \tilde{\mathbf{u}}$:

$$
K^{-1} = \begin{bmatrix} 1/f_x & -s/(f_x f_y) & (s c_y - c_x f_y)/(f_x f_y) \\ 0 & 1/f_y & -c_y/f_y \\ 0 & 0 & 1 \end{bmatrix} \xrightarrow{s = 0} \begin{bmatrix} 1/f_x & 0 & -c_x/f_x \\ 0 & 1/f_y & -c_y/f_y \\ 0 & 0 & 1 \end{bmatrix}.
$$

## Spatial resolution, field of view, and optical distortion

Three derived optical metrics immediately dictate whether a candidate camera and lens assembly can see the entire robotic lab deck while resolving small mechanical features such as microplate wells, cap threads, or fiducial corners.

First, the **ground sampling distance (GSD)** or metric lateral resolution $\Delta s$ at working standoff distance $Z$ is the physical distance on a fronto-parallel plane subtended by one pixel:

$$
\Delta s_x = \frac{Z}{f_x} = \frac{Z\, p_x}{f}, \qquad \Delta s_y = \frac{Z}{f_y} = \frac{Z\, p_y}{f}.
$$

Doubling the standoff height $Z$ doubles $\Delta s$ (halving spatial sharpness in millimeters per pixel), whereas doubling the lens focal length $f$ halves $\Delta s$ at the cost of narrowing the field of view. Second, for a sensor of width $W$ pixels and height $H$ pixels centered at $c_x = W/2$ and $c_y = H/2$, the **horizontal and vertical angular fields of view** are

$$
\mathrm{FOV}_x = 2 \arctan\!\left(\frac{W}{2 f_x}\right), \qquad \mathrm{FOV}_y = 2 \arctan\!\left(\frac{H}{2 f_y}\right).
$$

Notice that at standoff $Z$, the physical workspace width visible across the sensor equals $W_{\mathrm{deck}} = W \Delta s_x = W Z / f_x = 2 Z \tan(\mathrm{FOV}_x / 2)$. Engineers face an unavoidable coupling between coverage and resolution: covering a wide $600\ \mathrm{mm}$ liquid-handling deck with a fixed $1280\ \mathrm{px}$ sensor forces $\Delta s \ge 0.47\ \mathrm{mm/px}$ regardless of how short a focal length is chosen, unless camera resolution is increased or an eye-in-hand wrist camera moves close to each target.

Third, real glass and molded polymer lenses deviate from ideal collinear pinhole geometry—most strongly in compact wide-angle lenses mounted close to a benchtop robot deck. Because optical elements are rotationally symmetric about the optical axis, the dominant aberration is **radial distortion**, parameterized in the **Brown-Conrady model** as an even polynomial in normalized radius $r = \sqrt{x_n^2 + y_n^2}$:

$$
x_d = x_n \left(1 + k_1 r^2 + k_2 r^4 + k_3 r^6\right) + \left[2 p_1 x_n y_n + p_2 \left(r^2 + 2 x_n^2\right)\right],
$$

$$
y_d = y_n \left(1 + k_1 r^2 + k_2 r^4 + k_3 r^6\right) + \left[p_1 \left(r^2 + 2 y_n^2\right) + 2 p_2 x_n y_n\right].
$$

Here $k_1, k_2, k_3$ are dimensionless radial distortion coefficients and $p_1, p_2$ are tangential (decentering) coefficients arising when lens elements are not perfectly parallel to the image sensor. Crucially, distortion operates in **normalized focal-plane coordinates $(x_n, y_n)$**, *before* multiplication by $K$ to obtain distorted pixel coordinates $u_d = f_x x_d + c_x$ and $v_d = f_y y_d + c_y$. When $k_1 < 0$, outer rays bend inward toward the image center, producing **barrel distortion** (straight deck edges bow outward like a barrel); when $k_1 > 0$, outer rays bow outward, producing **pincushion distortion**.

## Derivation: radial pixel shift scaling and differential lateral error sensitivity

To predict when radial lens distortion breaks a robotic grasping tolerance—and why calibration corners near the image edge carry dramatically higher leverage than center corners—derive the exact radial pixel displacement $\Delta r_{\mathrm{px}}$ and its metric deck projection $\Delta R_{\mathrm{deck}}$.

Assume negligible tangential distortion ($p_1 = p_2 = 0$), square pixels ($f_x = f_y = f_{\mathrm{px}}$), and fourth-order radial modeling ($k_3 = 0$). Converting $(x_n, y_n) = (r \cos\phi, r \sin\phi)$ into polar coordinates on the normalized plane transforms the distorted normalized radius $r_d$ into

$$
r_d = r \left(1 + k_1 r^2 + k_2 r^4\right) \implies \Delta r_n = r_d - r = k_1 r^3 + k_2 r^5.
$$

Multiplying by focal length $f_{\mathrm{px}}$ gives the radial pixel shift on the image sensor:

$$
\Delta r_{\mathrm{px}} = f_{\mathrm{px}}\, r \left(k_1 r^2 + k_2 r^4\right) = f_{\mathrm{px}} k_1 r^3 + f_{\mathrm{px}} k_2 r^5.
$$

Now map this uncompensated pixel error back onto a fronto-parallel lab deck at standoff $Z$ using the ground sampling distance $\Delta s = Z / f_{\mathrm{px}}$. Remarkably, the pixel focal length $f_{\mathrm{px}}$ cancels cleanly:

$$
\Delta R_{\mathrm{deck}} = \left|\Delta r_{\mathrm{px}}\right| \frac{Z}{f_{\mathrm{px}}} = Z\, r \left|k_1 r^2 + k_2 r^4\right|.
$$

Examine the cubic scaling law in normalized radius $r$: doubling distance from the optical center ($r \to 2r$) increases the dominant $k_1 r^3$ distortion shift by a factor of $2^3 = 8$! Consequently, a camera that appears perfectly accurate when validating a single microplate parked directly beneath the lens ($r \approx 0.05$, where $r^3 = 0.000125$) can simultaneously fail catastrophically at the deck corners ($r \approx 0.40$, where $r^3 = 0.064$, more than $500\times$ larger!). This cubic sensitivity also explains a core rule of camera calibration: checkerboard targets must visit all four image corners at tilted orientations so that $r^3$ and $r^5$ terms excite measurable residuals above pixel-corner noise; calibrating exclusively in the central third of the image leaves $k_1$ and $k_2$ poorly observable and produces dangerous extrapolation blow-up near the borders.

Finally, invert the forward distortion map to undistort raw pixels. Because $r_d = r(1 + k_1 r^2 + k_2 r^4)$ is a fifth-degree polynomial in $r$ with no simple closed-form inverse, vision libraries evaluate $(x_n, y_n)$ via fixed-point iteration or Newton-Raphson updates starting from $r^{(0)} = r_d$:

$$
r^{(m+1)} = r^{(m)} - \frac{r^{(m)}\left(1 + k_1 (r^{(m)})^2 + k_2 (r^{(m)})^4\right) - r_d}{1 + 3 k_1 (r^{(m)})^2 + 5 k_2 (r^{(m)})^4}.
$$

Provided the lens mapping remains monotonic across the sensor ($1 + 3 k_1 r^2 + 5 k_2 r^4 > 0$), Newton iteration converges to sub-thousandth-pixel precision in three to five steps and can be precomputed into a static pixel remap lookup table for real-time lab-deck streaming.

## Fully worked example

An overhead machine-vision camera mounted above a synthetic autonomous microplate deck uses a lens of focal length $f = 8.0\ \mathrm{mm}$ paired with a $1280 \times 960\ \mathrm{px}$ monochrome CMOS sensor with square pixel pitch $p_x = p_y = 5.0\ \mu\mathrm{m}$, centered principal point $(c_x, c_y) = (640.0, 480.0)\ \mathrm{px}$, zero skew ($s = 0$), and Brown-Conrady radial coefficients $k_1 = -0.150$ and $k_2 = +0.020$ ($p_1 = p_2 = 0$). Evaluate all intrinsic metrics and predict both ideal and distorted projections for a sample vial and a deck corner.

1. **Pixel focal length and intrinsic matrix $K$:**
   Convert $f = 8.0\ \mathrm{mm} = 8000\ \mu\mathrm{m}$ and divide by pixel pitch $p = 5.0\ \mu\mathrm{m}$:
   $$
   f_x = f_y = \frac{8000\ \mu\mathrm{m}}{5.0\ \mu\mathrm{m/px}} = 1600.0\ \mathrm{px}, \qquad K = \begin{bmatrix} 1600.0 & 0 & 640.0 \\ 0 & 1600.0 & 480.0 \\ 0 & 0 & 1 \end{bmatrix}.
   $$

2. **Ideal pinhole projection of a vial at $\mathbf{P}_C = (0.120, -0.060, 0.800)^T\ \mathrm{m}$:**
   Compute normalized focal-plane coordinates first:
   $$
   x_n = \frac{0.120}{0.800} = +0.150, \qquad y_n = \frac{-0.060}{0.800} = -0.075.
   $$
   Multiply by $K$:
   $$
   u = 1600.0(0.150) + 640.0 = 240.0 + 640.0 = 880.0\ \mathrm{px}, \qquad v = 1600.0(-0.075) + 480.0 = -120.0 + 480.0 = 360.0\ \mathrm{px}.
   $$

3. **Ground sampling distance (GSD) and horizontal field of view:**
   At working height $Z = 0.800\ \mathrm{m} = 800.0\ \mathrm{mm}$, each pixel spans
   $$
   \Delta s = \frac{800.0\ \mathrm{mm}}{1600.0\ \mathrm{px}} = 0.500\ \mathrm{mm/px},
   $$
   covering a deck width of $1280 \times 0.500 = 640.0\ \mathrm{mm}$ and height of $960 \times 0.500 = 480.0\ \mathrm{mm}$. The horizontal angular field of view is
   $$
   \mathrm{FOV}_x = 2 \arctan\!\left(\frac{1280}{2 \times 1600}\right) = 2 \arctan(0.400) = 2 \times 21.801^\circ = 43.60^\circ.
   $$

4. **Corner radial lens distortion audit at normalized radius $r = 0.40$ ($Z = 0.800\ \mathrm{m}$):**
   Compute $r^2 = 0.1600$ and $r^4 = 0.0256$:
   $$
   k_1 r^2 + k_2 r^4 = (-0.150)(0.1600) + (0.020)(0.0256) = -0.024000 + 0.000512 = -0.023488.
   $$
   The radial pixel shift is negative (barrel distortion pulling corner wells inward toward the image center):
   $$
   \Delta r_{\mathrm{px}} = 1600.0 \times 0.40 \times (-0.023488) = -15.032\ \mathrm{px}.
   $$
   Projected onto the deck at $\Delta s = 0.500\ \mathrm{mm/px}$, omitting lens undistortion introduces a systematic lateral grasp error of
   $$
   \Delta R_{\mathrm{deck}} = 15.032 \times 0.500 = 7.516\ \mathrm{mm}.
   $$
   Because standard $96$-well microplates space adjacent well centers only $9.0\ \mathrm{mm}$ apart (with well inner diameters near $6.5\ \mathrm{mm}$), an uncalibrated $7.52\ \mathrm{mm}$ radial bias would drive a synthetic pipette directly into the adjacent well wall!

## Regimes and model breakdown

The pinhole plus Brown-Conrady model assumes a single effective projection center, thin-lens depth of field, and moderate field angles ($\mathrm{FOV} \lesssim 110^\circ$). Three physical regimes break this model in real robotic workcells: (1) ultra-wide fisheye lenses ($\mathrm{FOV} > 140^\circ$), where $\tan\theta$ diverges and equidistant or Kannala-Brandt angular projection models must replace polynomial radial expansion; (2) **rolling-shutter CMOS sensors** mounted on moving manipulator wrists, where sequential row readout skews vertical lines and corrupts static $K$ geometry during motion unless global-shutter imagers or continuous-time motion models are used; and (3) thermal focus breathing and mechanical lens-barrel slip, which shift $f_x, c_x, c_y$ after warm-up or vibration. All optical calculations in this module use synthetic teaching parameters and provide no accredited optical calibration, live actuator authorization, or ISO-10218 safety sign-off.
