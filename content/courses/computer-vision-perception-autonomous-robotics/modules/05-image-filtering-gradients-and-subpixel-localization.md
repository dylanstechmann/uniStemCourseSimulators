# Image Filtering, Spatial Gradients & Sub-Pixel Edge/Centroid Localization for Labware

## Learning aims

Geometric camera calibration and stereo triangulation assume that the vision front end can extract feature coordinates—microplate well centers, pipette tip apexes, vial rims, and fiducial corners—to far better than one whole pixel. If raw image quantization limits localization to $\pm 0.5\ \mathrm{px}$ on a $0.50\ \mathrm{mm/px}$ overhead camera, single-frame pixel rounding alone injects $\pm 0.25\ \mathrm{mm}$ of jitter before lens distortion or stereo uncertainty even enter the budget. Fortunately, because real optical point-spread functions blur sharp physical edges smoothly across several neighboring pixels, linear spatial filtering, gradient operators, intensity-weighted centroids, and parabolic peak interpolation routinely recover feature centers to $0.05\text{ to }0.15\ \mathrm{px}$—effectively multiplying sensor precision five- to tenfold in software.

This lesson develops discrete 2D spatial convolution, derives the computational speedup of separable Gaussian smoothing kernels, analyzes Sobel discrete gradient magnitude and orientation alongside Canny non-maximum suppression and hysteresis thresholding, and derives closed-form sub-pixel parabolic peak and intensity-weighted centroid estimators together with their noise-scaling limits. All laboratory examples are original synthetic teaching formulations and confer no clinical liquid-handling qualification, ISO-10218 safety sign-off, or live robot authorization.

## Linear spatial filtering and separable Gaussian smoothing

A monochrome image is a discrete two-dimensional intensity array $I[v, u]$ sampled on pixel coordinates $(u, v)$. Applying a linear shift-invariant (LSI) spatial filter with $(2m + 1) \times (2m + 1)$ kernel $h$ (width $k = 2m + 1$) produces the filtered response $J = I * h$ via discrete convolution (or cross-correlation when $h$ is symmetric):

$$
J[v, u] = \sum_{j = -m}^{m} \sum_{i = -m}^{m} h[j, i]\, I[v - j, u - i].
$$

Direct evaluation of a $k \times k$ kernel requires $k^2$ multiply-accumulate (MAC) operations per output pixel. On a $1280 \times 960$ ($1.23$ megapixel) video stream running at $30\ \mathrm{Hz}$ on an embedded laboratory controller, large 2D smoothing kernels quickly exhaust CPU cycles unless the filter exploits **rank-1 separability**. A 2D kernel $h[j, i]$ is **separable** if it factors as the outer product of a vertical 1D kernel $h_v[j]$ and a horizontal 1D kernel $h_u[i]$:

$$
h[j, i] = h_v[j]\, h_u[i] \implies J[v, u] = \sum_{j = -m}^{m} h_v[j] \left( \sum_{i = -m}^{m} h_u[i]\, I[v - j, u - i] \right).
$$

The canonical noise-suppression filter in computer vision—the isotropic 2D **Gaussian kernel** of standard deviation $\sigma$—is strictly separable because the exponential of a sum factors into a product of exponentials:

$$
G_\sigma(x, y) = \frac{1}{2\pi \sigma^2} \exp\!\left(-\frac{x^2 + y^2}{2\sigma^2}\right) = \left[\frac{1}{\sqrt{2\pi}\,\sigma}\exp\!\left(-\frac{x^2}{2\sigma^2}\right)\right] \left[\frac{1}{\sqrt{2\pi}\,\sigma}\exp\!\left(-\frac{y^2}{2\sigma^2}\right)\right].
$$

Gaussian smoothing suppresses high-frequency CMOS photon shot noise and readout noise while avoiding the ringing sidelobes of box-filter averaging (whose Fourier transform is a $\operatorname{sinc}$ function with negative ripples). Truncating the discrete Gaussian at radius $m = \lceil 3\sigma \rceil$ captures more than $99.7\%$ of kernel mass; normalizing the discrete weights so $\sum h = 1$ preserves mean image brightness on flat surfaces.

## Spatial gradients, Sobel operators, and Canny edge detection

Physical object boundaries—such as the dark circular cavity of a $96$-well microplate against a bright polypropylene skirt, or the metallic glint of a stainless-steel dispensing needle—appear as steep spatial intensity transitions. Because raw finite differences $I[v, u + 1] - I[v, u]$ amplify high-frequency pixel noise catastrophically, derivative operators always combine **differentiation along one axis with smoothing perpendicular to that axis**. The $3 \times 3$ **Sobel operator** implements this principle via separable kernels:

$$
S_x = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} \begin{bmatrix} -1 & 0 & 1 \end{bmatrix} = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix}, \qquad S_y = \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 1 \end{bmatrix} = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}.
$$

Convolving image $I$ with $S_x$ and $S_y$ yields directional gradient estimates $G_x$ and $G_y$ at every pixel, from which **gradient magnitude** $G$ and **gradient orientation** $\theta$ (pointing perpendicular to the edge, from dark toward bright) follow as

$$
G = \sqrt{G_x^2 + G_y^2}, \qquad \theta = \operatorname{atan2}(G_y, G_x).
$$

To convert continuous gradient maps into clean, single-pixel-wide contours for fitting circular well rims or straight fiducial borders, the **Canny edge detector** executes four disciplined stages: (1) Gaussian pre-smoothing with scale $\sigma$; (2) Sobel gradient computation $(G, \theta)$; (3) **non-maximum suppression (NMS)**, which suppresses every pixel whose gradient magnitude $G$ is not strictly greater than its two interpolated neighbors along the gradient direction $\theta$, thinning thick ramps into $1\ \mathrm{px}$ ridges; and (4) **dual-threshold hysteresis**, which marks pixels above high threshold $T_{\mathrm{high}}$ as strong edges, discards pixels below $T_{\mathrm{low}}$, and retains intermediate weak edges ($T_{\mathrm{low}} \le G < T_{\mathrm{high}}$) *only* if they connect continuously to a strong edge. Hysteresis bridges faint shadowed well rims without admitting isolated noise specks.

## Derivation: separable speedup, parabolic peak interpolation, and centroid precision

### 1. Computational speedup of separable 2D convolution

Evaluating a direct $k \times k$ convolution performs $k^2$ multiplications per pixel. Factoring the kernel into a horizontal $1 \times k$ pass ($k$ multiplications per pixel) followed by a vertical $k \times 1$ pass ($k$ multiplications per pixel) totals exactly $2k$ multiplications per pixel. The theoretical arithmetic **separability speedup factor** is therefore

$$
S_{\mathrm{sep}}(k) = \frac{k^2}{2k} = \frac{k}{2}.
$$

For a small $3 \times 3$ kernel, separability saves a modest $1.5\times$; for a $9 \times 9$ Gaussian smoothing kernel ($\sigma \approx 1.5\ \mathrm{px}$), separability drops operations from $81$ to $18$ MACs per pixel—a $4.50\times$ speedup—and for a $21 \times 21$ kernel it reaches $10.5\times$, turning sluggish software preprocessing into real-time deterministic latency.

### 2. Closed-form 1D parabolic sub-pixel peak localization

Suppose an NMS edge ridge or a bright laser/pipette-tip scanline peaks at integer pixel index $u_0$ with measured intensity (or gradient magnitude) $I_0$, flanked by immediate neighbors $I_{-1}$ at $u_0 - 1$ and $I_{+1}$ at $u_0 + 1$, satisfying $I_0 \ge I_{-1}$ and $I_0 \ge I_{+1}$ with at least one strict inequality. Fit a local quadratic parabola $q(\Delta u) = a (\Delta u)^2 + b (\Delta u) + c$ through the three points $(-1, I_{-1})$, $(0, I_0)$, and $(+1, I_{+1})$:

$$
c = I_0, \qquad a - b + c = I_{-1}, \qquad a + b + c = I_{+1}.
$$

Adding and subtracting the outer equations gives exact quadratic coefficients:

$$
a = \frac{I_{-1} - 2 I_0 + I_{+1}}{2} < 0, \qquad b = \frac{I_{+1} - I_{-1}}{2}.
$$

Setting the first derivative $q'(\Delta u) = 2 a \Delta u + b = 0$ locates the continuous sub-pixel maximum offset $\Delta u = -b / (2 a)$:

$$
\Delta u = \frac{I_{-1} - I_{+1}}{2 \left(I_{-1} - 2 I_0 + I_{+1}\right)}, \qquad u^* = u_0 + \Delta u.
$$

Verify symmetry and bounds immediately: if $I_{-1} = I_{+1}$, the numerator vanishes and $\Delta u = 0$; if $I_{+1} = I_0 > I_{-1}$ (flat two-pixel plateau), $\Delta u = (I_{-1} - I_0) / (2(I_{-1} - I_0)) = +0.50\ \mathrm{px}$, placing the peak cleanly halfway between $u_0$ and $u_0 + 1$! Thus $|\Delta u| \le 0.50\ \mathrm{px}$ always holds at a valid discrete local maximum.

### 3. Intensity-weighted centroid and noise suppression

For circular blobs such as backlit microplate wells, fiducial dots, or illuminated pipette tips spanning multiple pixels, the **intensity-weighted centroid** averages background-subtracted weights $w_i = \max(0, I_i - I_{\mathrm{bg}})$ across pixel indices $(u_i, v_i)$ inside the region of interest:

$$
\bar{u} = \frac{\sum_i u_i\, w_i}{\sum_i w_i}, \qquad \bar{v} = \frac{\sum_i v_i\, w_i}{\sum_i w_i}.
$$

If each pixel carries independent additive zero-mean sensor noise of standard deviation $\sigma_{\mathrm{img}}$ while the circular spot spans $N_{\mathrm{pix}}$ pixels of radius $R_{\mathrm{px}}$ and mean signal $S_{\mathrm{sig}}$ ($\mathrm{SNR} = S_{\mathrm{sig}} / \sigma_{\mathrm{img}}$), first-order error propagation shows that centroid standard deviation scales inversely with both SNR and $\sqrt{N_{\mathrm{pix}}}$:

$$
\sigma_{\bar{u}} \propto \frac{R_{\mathrm{px}}}{\mathrm{SNR}\,\sqrt{N_{\mathrm{pix}}}}.
$$

Because $N_{\mathrm{pix}} \approx \pi R_{\mathrm{px}}^2$, centroid uncertainty drops rapidly as illumination SNR rises—yet **sensor saturation** (clipping bright pixels at $255$ in an $8$-bit image) or **asymmetric specular glare** on one rim of a transparent plastic tube breaks intensity symmetry and injects systematic bias far larger than random noise!

## Fully worked example

An autonomous liquid-handling bench inspects a backlit $96$-well plate and an overhead pipette tip using a $1280 \times 960\ \mathrm{px}$ monochrome camera ($\Delta s = 0.500\ \mathrm{mm/px}$). Verify all four image-processing calculations:

1. **Separable $9 \times 9$ Gaussian filter speedup:**
   Direct 2D convolution evaluates $k^2 = 9^2 = 81$ MACs/px, whereas separable horizontal plus vertical 1D passes require $2k = 18$ MACs/px:
   $$
   S_{\mathrm{sep}}(9) = \frac{81}{18} = 4.50\times.
   $$
   Across $1.23 \times 10^6$ pixels at $30\ \mathrm{Hz}$, separability trims compute from $2.99 \times 10^9$ to $6.64 \times 10^8$ MACs/s—keeping preprocessing comfortably on a lightweight embedded processor.

2. **Sobel gradient magnitude and orientation at a microplate well rim:**
   At a rim pixel where Sobel filtering reports $G_x = +120.0$ and $G_y = -160.0$ (intensity units),
   $$
   G = \sqrt{120.0^2 + (-160.0)^2} = \sqrt{14{,}400 + 25{,}600} = \sqrt{40{,}000} = 200.0,
   $$
   $$
   \theta = \operatorname{atan2}(-160.0, 120.0) = -53.13^\circ.
   $$
   The local well-rim tangent runs perpendicular to $\theta$, at $+36.87^\circ$ from the horizontal image axis.

3. **Parabolic sub-pixel peak localization of a pipette tip:**
   Along a horizontal gradient profile centered at integer peak $u_0 = 412\ \mathrm{px}$, the three sampled responses are $(I_{-1}, I_0, I_{+1}) = (180.0, 240.0, 210.0)$. Compute the quadratic offset:
   $$
   \Delta u = \frac{180.0 - 210.0}{2\left(180.0 - 2(240.0) + 210.0\right)} = \frac{-30.0}{2(-90.0)} = \frac{-30.0}{-180.0} = +0.1667\ \mathrm{px}.
   $$
   Hence the refined sub-pixel tip center is $u^* = 412.167\ \mathrm{px}$. At $\Delta s = 0.500\ \mathrm{mm/px}$, ignoring that $+0.167\ \mathrm{px}$ sub-pixel shift would have left an avoidable $0.083\ \mathrm{mm}$ quantization bias.

4. **Intensity-weighted centroid across a bright calibration dot:**
   Three contiguous pixels at column coordinates $u = (10, 11, 12)\ \mathrm{px}$ record background-subtracted intensities $(25.0, 100.0, 75.0)$:
   $$
   \bar{u} = \frac{10(25.0) + 11(100.0) + 12(75.0)}{25.0 + 100.0 + 75.0} = \frac{250.0 + 1100.0 + 900.0}{200.0} = \frac{2250.0}{200.0} = 11.250\ \mathrm{px}.
   $$

## Regimes and model breakdown

Sub-pixel parabolic and centroid estimators fail silently under four common benchtop imaging defects: (1) **pixel saturation/clipping**, which flattens intensity peaks and shifts centroids whenever illumination drifts; (2) **non-uniform directional lighting or specular reflections** on curved glass vials and liquid menisci, which pull intensity centroids toward the glare spot rather than the true geometric center (requiring diffuse dome lighting, polarization filters, or geometric circle fitting to outer Canny contours instead of raw brightness centroids); (3) **undersampled aliasing** when optical focus is so sharp that an edge transitions across less than one pixel width, introducing systematic "pixel-locking" bias toward integer coordinates; and (4) **motion blur** during robot arm slewing, which smears isotropic blobs into asymmetric streaks. All filter and localization numbers here are synthetic educational models and carry no operational automation or clinical certification.
