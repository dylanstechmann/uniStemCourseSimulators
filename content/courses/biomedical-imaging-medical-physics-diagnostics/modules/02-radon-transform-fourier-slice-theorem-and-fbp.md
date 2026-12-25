# Radon Transform, Sinograms, Fourier Slice Theorem & Filtered Back-Projection (FBP) CT Reconstruction

## Learning aims

A single X-ray radiograph compresses an entire three-dimensional phantom along one viewing direction into a flat two-dimensional shadow, superimposing foreground and background inserts inseparably. Computed tomography (CT) resolves that depth ambiguity by acquiring line-integral projections from hundreds of angles around the phantom and mathematically inverting those integrals back into a crisp two-dimensional attenuation cross-section $\mu(x, y)$. This lesson develops the complete analytical backbone of parallel-beam tomographic reconstruction: defining the 2D Radon transform and its sinusoidal sinogram geometry, computing closed-form projections for circular phantom cylinders and off-center calibration wires, proving the 2D Fourier Slice (Central Section) Theorem, deriving the mandatory $|\omega|$ ramp filter from the polar Fourier Jacobian to cure the $1/r$ blur of simple back-projection, and evaluating detector Nyquist sampling, peripheral angular view budgets, and Hann-apodized noise-versus-resolution filter trade-offs.

All reconstructed phantom cross-sections, projection geometries, and sampling budgets in this module are strictly `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project. They are unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, carrying zero human imaging protocols, zero patient radiological exposure guidance, and zero FDA 510(k) regulatory clearance claims.

## Parallel-beam coordinates, the Radon transform, and sinograms

Consider a two-dimensional slice of a cylindrical water-and-acrylic phantom represented by linear attenuation field $\mu(x, y)$ supported inside a circular reconstruction field of view of diameter $D$. Rotate a detector coordinate axis $s$ by projection angle $\theta \in [0, \pi)$ relative to the $x$-axis using orthogonal unit vectors $\hat{\mathbf{n}}_\theta = (\cos\theta, \sin\theta)$ (along the detector array) and $\hat{\mathbf{u}}_\theta = (-\sin\theta, \cos\theta)$ (along the parallel X-ray rays):

$$
s = x\cos\theta + y\sin\theta, \qquad t = -x\sin\theta + y\cos\theta.
$$

Each parallel X-ray ray labeled by lateral detector offset $s$ and angle $\theta$ integrates $\mu(x, y)$ along the straight line $x\cos\theta + y\sin\theta = s$. Using the Dirac delta functional $\delta(\cdot)$, the **2D Radon transform** $\mathcal{R}\{\mu\}(s, \theta) \equiv p_\theta(s)$ is written compactly as:

$$
p_\theta(s) = \iint_{\mathbb{R}^2} \mu(x, y)\,\delta(x\cos\theta + y\sin\theta - s)\,dx\,dy = \int_{-\infty}^{\infty} \mu(s\cos\theta - t\sin\theta,\; s\sin\theta + t\cos\theta)\,dt.
$$

Stacking every 1D projection profile $p_\theta(s)$ row by row as a 2D image indexed by $(s, \theta)$ forms the **sinogram**. Why does that name arise? Place a tiny high-contrast tungsten calibration wire at fixed phantom coordinates $(x_0, y_0) = (r_0\cos\phi_0, r_0\sin\phi_0)$, modeled as $\mu(x, y) = \delta(x - x_0)\delta(y - y_0)$. Its Radon transform collapses cleanly to a pure sinusoidal trajectory across the sinogram:

$$
s(\theta) = x_0\cos\theta + y_0\sin\theta = r_0\cos(\theta - \phi_0).
$$

Furthermore, observe parallel-beam **half-turn redundancy**: shifting $\theta \to \theta + \pi$ reverses ray direction and flips lateral detector coordinate $s \to -s$, giving $p_{\theta + \pi}(-s) = p_\theta(s)$. Therefore, an ideal parallel-beam monochromatic scan spanning $\theta \in [0, \pi)$ ($180^\circ$) already captures complete projection data without needing a full $360^\circ$ rotation (whereas fan-beam geometries require $180^\circ$ plus the fan angle for short-scan completeness).

For a uniform circular phantom cylinder of radius $R$ and attenuation $\mu_0$ centered at the origin, rotational symmetry makes $p_\theta(s)$ independent of $\theta$, equal simply to $\mu_0$ times the Euclidean chord length across the disk at offset $|s| \le R$:

$$
p_\theta(s) = \begin{cases} 2\,\mu_0\sqrt{R^2 - s^2}, & |s| \le R, \\ 0, & |s| > R. \end{cases}
$$

By linearity of the Radon transform, concentric rings or off-center circular inserts simply superpose shifted semi-elliptical profiles inside the sinogram.

## Derivation: 2D Fourier slice theorem and filtered back-projection (FBP)

How do we invert $p_\theta(s)$ back into $\mu(x, y)$? Take the 1D continuous Fourier transform of projection $p_\theta(s)$ with respect to detector coordinate $s$ at radial spatial frequency $\omega$ (in $\mathrm{rad/mm}$, or $f = \omega / (2\pi)$ in $\mathrm{mm}^{-1}$):

$$
P_\theta(\omega) = \int_{-\infty}^{\infty} p_\theta(s)\,e^{-i \omega s}\,ds.
$$

Substitute the delta-function definition of $p_\theta(s)$ and perform the $s$-integral first, collapsing $\delta(x\cos\theta + y\sin\theta - s)$ onto $s = x\cos\theta + y\sin\theta$:

$$
P_\theta(\omega) = \iint_{\mathbb{R}^2} \mu(x, y)\,e^{-i \omega (x\cos\theta + y\sin\theta)}\,dx\,dy = M(\omega\cos\theta,\; \omega\sin\theta),
$$

where $M(\omega_x, \omega_y) = \iint \mu(x, y)\,e^{-i(\omega_x x + \omega_y y)}\,dx\,dy$ is the 2D Fourier transform of the unknown phantom slice! This identity is the celebrated **2D Fourier Slice (Central Section) Theorem**: the 1D Fourier transform of every projection at angle $\theta$ equals the 2D object spectrum evaluated directly along the central radial spoke passing through the origin of $(\omega_x, \omega_y)$ frequency space at angle $\theta$.

Now invert $M(\omega_x, \omega_y)$ back to image space $(x, y)$ by converting Cartesian frequency coordinates $(\omega_x, \omega_y) = (\omega\cos\theta, \omega\sin\theta)$ into polar coordinates $(\omega, \theta)$ over $\theta \in [0, \pi)$ and signed radial frequency $\omega \in (-\infty, \infty)$. The critical mathematical pivot is the **2D polar Jacobian** $d\omega_x\,d\omega_y = |\omega|\,d\omega\,d\theta$:

$$
\mu(x, y) = \frac{1}{(2\pi)^2} \int_0^\pi \int_{-\infty}^{\infty} M(\omega\cos\theta,\; \omega\sin\theta)\,e^{+i \omega (x\cos\theta + y\sin\theta)}\,|\omega|\,d\omega\,d\theta.
$$

Replacing $M(\omega\cos\theta, \omega\sin\theta)$ with the measured projection spectrum $P_\theta(\omega)$ from the Fourier Slice Theorem immediately delivers the exact **Filtered Back-Projection (FBP)** reconstruction formula:

$$
\tilde{p}_\theta(s) = \frac{1}{2\pi} \int_{-\infty}^{\infty} P_\theta(\omega)\,|\omega|\,e^{+i \omega s}\,d\omega, \qquad \mu(x, y) = \frac{1}{2\pi} \int_0^\pi \tilde{p}_\theta(x\cos\theta + y\sin\theta)\,d\theta.
$$

Look closely at what happens if you omit the $|\omega|$ **ramp filter** and perform naive **simple back-projection** $b(x, y) = \int_0^\pi p_\theta(x\cos\theta + y\sin\theta)\,d\theta$. Because radial Fourier spokes crowd densely near the origin $(\omega \to 0)$ and fan far apart at high frequencies, simple back-projection overweights low frequencies by $1 / |\omega|$, whose 2D inverse Fourier transform is the broad $1 / r$ blur kernel:

$$
b(x, y) = \mu(x, y) * * \left(\frac{1}{\sqrt{x^2 + y^2}}\right).
$$

Multiplying each 1D projection spectrum by $|\omega|$ (the ideal **Ram-Lak** ramp filter) restores uniform 2D spectral density and eliminates the $1/r$ halo completely!

Because real finite-flux detectors carry white or near-white quantum projection noise at high spatial frequencies, the sharp Ram-Lak ramp $|\omega|$ amplifies high-frequency noise strongly up to the detector Nyquist cutoff $f_N = 1 / (2\Delta s)$. Practical FBP therefore multiplies the ideal ramp by an apodizing window $W(f)$—such as the **Hann window**—to trade a modest loss in fine edge sharpness for substantial variance reduction:

$$
H_{\mathrm{Hann}}(f) = |f|\,\frac{1}{2}\left[1 + \cos\!\left(\frac{\pi f}{f_c}\right)\right] \quad (|f| \le f_c), \qquad f_N = \frac{1}{2\,\Delta s}.
$$

Finally, to avoid radial spoke gaps at the perimeter of a phantom of diameter $D$ (radius $D/2$) reconstructed up to bandlimit $f_{\max}$, circumferential frequency spacing $\Delta\theta \cdot f_{\max}$ must satisfy Nyquist sampling $\Delta\theta \cdot f_{\max} \le 1 / D$ (equivalently, azimuthal arc spacing $(\pi / N_\theta)(D/2) \le 1 / (2 f_{\max})$ across $180^\circ$), giving the minimum parallel-beam angular view budget:

$$
N_\theta \ge \frac{\pi}{2}\,D\,f_{\max}.
$$

Undersampling $N_\theta$ below this bound leaves spoke gaps near the outer periphery of the phantom, generating characteristic tangential **view-aliasing streaks** radiating from off-center high-contrast pins.

## Fully worked example

Execute five concrete parallel-beam CT reconstruction calculations on a synthetic acrylic-and-wire phantom bench:

1. **Analytical Radon projection of a centered acrylic cylinder ($R = 4.00\ \mathrm{cm}$, $\mu = 0.220\ \mathrm{cm}^{-1}$):**
   At lateral detector offset $s = 2.40\ \mathrm{cm}$, half-chord height is $\sqrt{4.00^2 - 2.40^2} = \sqrt{16.00 - 5.76} = \sqrt{10.24} = 3.20\ \mathrm{cm}$, so full chord length is $6.40\ \mathrm{cm}$ and the dimensionless line integral is:
   $$
   p_\theta(2.40\ \mathrm{cm}) = 2(0.220)(3.20) = 1.4080.
   $$
   For a wider water-agar cylinder ($R = 5.00\ \mathrm{cm}$, $\mu = 0.200\ \mathrm{cm}^{-1}$) at $s = 3.00\ \mathrm{cm}$, chord length is $2\sqrt{25 - 9} = 8.00\ \mathrm{cm}$ and $p_\theta(3.00\ \mathrm{cm}) = 1.6000$.

2. **Sinogram locus of an off-center calibration pin at $(x_0, y_0) = (3.00\ \mathrm{cm}, 4.00\ \mathrm{cm})$:**
   At projection angle $\theta = 60.0^\circ = \pi / 3\ \mathrm{rad}$ ($\cos 60^\circ = 0.500$, $\sin 60^\circ = 0.86603$):
   $$
   s(60^\circ) = 3.00(0.500) + 4.00(0.86603) = 1.500 + 3.4641 = 4.964\ \mathrm{cm},
   $$
   nearly reaching its radial peak amplitude $r_0 = \sqrt{3^2 + 4^2} = 5.00\ \mathrm{cm}$ at $\phi_0 = \arctan(4/3) = 53.13^\circ$.

3. **Radial detector Nyquist spatial frequency ($\Delta s = 0.500\ \mathrm{mm}$):**
   $$
   f_N = \frac{1}{2\,\Delta s} = \frac{1}{2(0.500\ \mathrm{mm})} = 1.000\ \mathrm{mm}^{-1}.
   $$

4. **Minimum angular views across $180^\circ$ ($D = 200.0\ \mathrm{mm}$, $f_{\max} = 0.800\ \mathrm{mm}^{-1}$):**
   $$
   N_\theta = \frac{\pi}{2}(200.0)(0.800) = 80\pi = 251.33\ \text{views} \quad (\ge 252\ \text{integer views}).
   $$

5. **Hann-apodized ramp gain at $f = 0.50\,f_c$ ($f_c = 1.00\ \mathrm{mm}^{-1}$):**
   Whereas ideal Ram-Lak yields normalized gain $|f| / f_c = 0.500$, applying the Hann window gives:
   $$
   \frac{H_{\mathrm{Hann}}(0.50\,f_c)}{f_c} = 0.500 \times \frac{1}{2}\bigl(1 + \cos(\pi/2)\bigr) = 0.500 \times 0.500 = 0.250,
   $$
   halving filter gain at mid-band and tapering smoothly to zero at $f = f_c$ to suppress high-frequency noise amplification.

## Regimes and model breakdown

Analytical parallel-beam FBP assumes continuous, dense, noiseless, strictly linear ray integrals over $180^\circ$. Four realistic regimes break those idealized assumptions:

- **Sparse-view and limited-angle geometry:** When mechanical constraints limit scans to $N_\theta \ll (\pi/2) D f_{\max}$ or a restricted angular arc ($< 180^\circ$), FBP creates severe streak and missing-wedge distortion artifacts; iterative algebraic and regularized reconstructions (Module 3) recover cleaner phantoms by incorporating prior constraints.
- **Cone-beam divergence (Feldkamp–Davis–Kress FDK):** Wide cone angles in desktop micro-CT violate Tuy's exact 3D data-sufficiency condition away from the central midplane, causing axial cone-beam intensity drop-off at large axial offsets.
- **Truncated projections (interior problem):** If a phantom extends outside the detector width, missing outer line integrals bias reconstructed HU values inside the field of view unless extrapolated or reconstructed iteratively.
- **Non-ideal physics:** Polychromatic beam hardening, Compton scatter, and finite detector width violate strict linearity of $p_\theta(s) = \mathcal{R}\{\mu\}$, motivating the artifact modeling developed in Module 3.

All projection profiles and FBP derivations in this lesson are `synthetic-original` educational phantom models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging, patient radiological exposure, or FDA 510(k) device claims.
