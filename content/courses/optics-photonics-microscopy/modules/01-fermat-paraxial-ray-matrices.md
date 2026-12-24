# Fermat's Principle, Snell's Law & Paraxial ABCD Ray Matrices

## Learning aims

Geometrical optics forms the skeleton of every camera, spectrometer, laser relay, and compound microscope. Before wave diffraction or photon noise enters the budget, an optical engineer must trace where rays travel, where conjugate images form, and whether a cascaded optical train remains stable. This lesson builds geometrical optics from a single variational statement—Fermat's principle of stationary optical path—and develops the $2\times 2$ paraxial ABCD ray-transfer matrix formalism used to analyze multi-element lenses, dielectric plates, curved mirrors, and optical cavities.

## Fermat's principle and optical path length

In an isotropic medium whose refractive index $n(\mathbf{r}) = c / v(\mathbf{r})$ varies smoothly or piecewise across interfaces, the optical path length (OPL) along a curve $\Gamma$ from point $A$ to point $B$ is the line integral

$$\mathrm{OPL}[\Gamma] = \int_A^B n(\mathbf{r})\,ds.$$

Fermat's principle states that a physically realized ray path makes the first variation of the optical path length stationary with respect to infinitesimal smooth path perturbations holding endpoints fixed:

$$\delta \int_A^B n(\mathbf{r})\,ds = 0.$$

Although often introduced as a "least-time" rule, the exact condition is stationarity: rays reflected from a concave mirror can correspond to a local minimum, a saddle point, or even a local maximum of transit time depending on whether the endpoints lie inside or outside the mirror's center of curvature. Crucially, the stationary-path condition directly expresses the high-frequency ($\lambda \to 0$) stationary-phase limit of Maxwell's wave optics: neighboring wavelets interfere constructively only where the phase $\phi = k_0\,\mathrm{OPL}$ is stationary to first order.

In a homogeneous medium ($n = \text{const}$), straight lines satisfy $\delta \int ds = 0$. At a planar boundary separating refractive indices $n_1$ and $n_2$, extremizing the two-segment optical path immediately yields Snell's law of refraction,

$$n_1 \sin\theta_1 = n_2 \sin\theta_2,$$

together with the law of reflection ($\theta_r = \theta_i$) and coplanarity of the incident ray, surface normal, and refracted ray. When light travels from a denser medium ($n_1 > n_2$) into a rarer medium at an angle exceeding the critical angle $\theta_c = \arcsin(n_2/n_1)$, no real refracted angle satisfies Snell's law and total internal reflection (TIR) occurs—the physical basis of optical fibers, prism couplers, and TIRF microscopy.

## Paraxial approximation and $2\times 2$ ABCD ray matrices

Consider a rotationally symmetric optical system aligned along the $z$-axis. A meridional ray at axial plane $z$ is described by its transverse height $y(z)$ and its slope angle $\theta(z) \approx dy/dz$ relative to the optical axis. In the **paraxial approximation**, all ray angles and surface-incidence angles remain small enough that $\sin\theta \approx \theta$, $\tan\theta \approx \theta$, and $\cos\theta \approx 1$. Under this linearization, Snell's law becomes $n_1\theta_1 = n_2\theta_2$, and every optical element acts as a linear operator on the ray column vector $\mathbf{r} = \begin{pmatrix} y \\ \theta \end{pmatrix}$:

$$\begin{pmatrix} y_2 \\ \theta_2 \end{pmatrix} = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \begin{pmatrix} y_1 \\ \theta_1 \end{pmatrix}.$$

Four elementary building blocks generate almost any paraxial system:
1. **Free-space propagation** over distance $d$ in a uniform medium leaves $\theta$ unchanged and translates height linearly:
   $$\mathbf{M}_{\mathrm{prop}}(d) = \begin{pmatrix} 1 & d \\ 0 & 1 \end{pmatrix}.$$
2. **Refraction at a spherical interface** of radius $R$ (sign convention: $R > 0$ when the center of curvature lies to the right of the vertex, i.e., convex toward incoming rays) from index $n_1$ to $n_2$ preserves height ($y_2 = y_1$) and bends the slope:
   $$\mathbf{M}_{\mathrm{surf}}(n_1, n_2, R) = \begin{pmatrix} 1 & 0 \\ -\frac{n_2 - n_1}{n_2 R} & \frac{n_1}{n_2} \end{pmatrix}.$$
   Setting $R \to \infty$ recovers a planar dielectric interface, where $\theta_2 = (n_1/n_2)\theta_1$.
3. **Thin lens** of focal length $f$ in air (equivalent to cascading two closely spaced curved interfaces) deflects a ray proportionally to its height:
   $$\mathbf{M}_{\mathrm{lens}}(f) = \begin{pmatrix} 1 & 0 \\ -\frac{1}{f} & 1 \end{pmatrix}.$$
4. **Spherical mirror** of radius $R$ ($R > 0$ for concave mirror facing incident light, focal length $f = R/2$) acts identically to a thin lens in unfolded coordinates:
   $$\mathbf{M}_{\mathrm{mir}}(R) = \begin{pmatrix} 1 & 0 \\ -\frac{2}{R} & 1 \end{pmatrix}.$$

Because matrix multiplication applies right-to-left, a ray passing sequentially through elements $\mathbf{M}_1, \mathbf{M}_2, \ldots, \mathbf{M}_k$ obeys the cascaded system matrix

$$\mathbf{M}_{\mathrm{sys}} = \mathbf{M}_k \cdots \mathbf{M}_2 \mathbf{M}_1.$$

## Derivation: Determinant invariance, imaging condition, and cavity stability

Every elementary matrix above has determinant equal to the ratio of input to output refractive index: $\det(\mathbf{M}_{\mathrm{prop}}) = 1$, $\det(\mathbf{M}_{\mathrm{lens}}) = 1$, and $\det(\mathbf{M}_{\mathrm{surf}}) = n_1/n_2$. By multiplicativity of determinants, any sequence of paraxial elements connecting an input medium of index $n_{\mathrm{in}}$ to an output medium of index $n_{\mathrm{out}}$ obeys the **Lagrange–Helmholtz invariant**:

$$\det\begin{pmatrix} A & B \\ C & D \end{pmatrix} = AD - BC = \frac{n_{\mathrm{in}}}{n_{\mathrm{out}}}.$$

In particular, whenever input and output lie in the same medium (such as air, $n_{\mathrm{in}} = n_{\mathrm{out}} = 1$), $\det(\mathbf{M}_{\mathrm{sys}}) = AD - BC = 1$, a powerful algebraic sanity check for catching sign or ordering errors.

The four matrix entries carry direct physical interpretations:
- **Imaging condition ($B = 0$):** Since $y_2 = A y_1 + B \theta_1$, all rays leaving an object point $y_1$ regardless of launch angle $\theta_1$ reconverge to a single image height $y_2 = A y_1$ if and only if $B = 0$. The entry $A$ is then the transverse lateral magnification $m_T = y_2/y_1$, and $D = n_{\mathrm{in}}/(n_{\mathrm{out}} A)$ is the angular magnification.
- **Effective focal length ($C = -1/f_{\mathrm{eff}}$):** A collimated beam entering parallel to the axis ($\theta_1 = 0$) exits with slope $\theta_2 = C y_1$ and intersects the axis at back focal distance $-A/C$ behind the output plane; the system effective focal length in air is therefore $f_{\mathrm{eff}} = -1/C$.
- **Afocal / telescopic system ($C = 0$):** Parallel input rays exit parallel ($\theta_2 = D\theta_1$) with angular magnification $D$ and beam-diameter scaling $A = 1/D$.
- **Resonator stability:** For a periodic optical cavity with round-trip matrix $\mathbf{M}_{\mathrm{rt}}$ (in uniform index, $\det \mathbf{M}_{\mathrm{rt}} = 1$), after $N$ round trips the ray vector is $\mathbf{M}_{\mathrm{rt}}^N \mathbf{r}_0$. The eigenvalues satisfy $\lambda^2 - (A+D)\lambda + 1 = 0$. Rays remain bounded for arbitrarily large $N$ if and only if the eigenvalues lie on the unit circle, requiring

$$-1 \le \frac{A + D}{2} \le 1.$$

For a two-mirror cavity of length $L$ and concave radii $R_1, R_2$, defining $g_1 = 1 - L/R_1$ and $g_2 = 1 - L/R_2$ gives $(A+D)/2 = 2g_1 g_2 - 1$, yielding the classic laser resonator stability inequality $0 \le g_1 g_2 \le 1$.

## Fully worked example

Consider a synthetic two-lens relay in air consisting of thin lens 1 ($f_1 = 100\text{ mm}$) separated by $d = 40\text{ mm}$ from thin lens 2 ($f_2 = 200\text{ mm}$). Let us compute the system ABCD matrix from the plane immediately before lens 1 to the plane immediately after lens 2, verify determinant conservation, and extract the effective focal length and back focal length.

Multiplying right-to-left ($\mathbf{M}_{\mathrm{sys}} = \mathbf{M}_2 \mathbf{M}_{\mathrm{prop}}(d) \mathbf{M}_1$):

$$\mathbf{M}_{\mathrm{prop}}(d)\mathbf{M}_1 = \begin{pmatrix} 1 & 40 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -0.01 & 1 \end{pmatrix} = \begin{pmatrix} 0.60 & 40 \\ -0.01 & 1 \end{pmatrix}.$$

Now apply lens 2 with $-1/f_2 = -0.005\text{ mm}^{-1}$:

$$\mathbf{M}_{\mathrm{sys}} = \begin{pmatrix} 1 & 0 \\ -0.005 & 1 \end{pmatrix} \begin{pmatrix} 0.60 & 40 \\ -0.01 & 1 \end{pmatrix} = \begin{pmatrix} 0.60 & 40\text{ mm} \\ -0.013\text{ mm}^{-1} & 0.80 \end{pmatrix}.$$

Check the determinant: $AD - BC = (0.60)(0.80) - (40)(-0.013) = 0.48 + 0.52 = 1.00$, confirming algebraic consistency. The effective focal length is

$$f_{\mathrm{eff}} = -\frac{1}{C} = \frac{1}{0.013\text{ mm}^{-1}} = 76.92\text{ mm},$$

which matches Gullstrand's doublet formula $1/f_{\mathrm{eff}} = 1/f_1 + 1/f_2 - d/(f_1 f_2) = 0.01 + 0.005 - 40/20000 = 0.013\text{ mm}^{-1}$. A collimated ray at height $y_1 = 10\text{ mm}$, $\theta_1 = 0$ exits lens 2 at $y_2 = 6.0\text{ mm}$ with slope $\theta_2 = -0.13\text{ rad}$, crossing the axis at back focal distance $\mathrm{BFL} = -A/C = 0.60 / 0.013 = 46.15\text{ mm}$ past lens 2—significantly shorter than $f_{\mathrm{eff}}$ because the rear principal plane lies $30.77\text{ mm}$ inside the lens pair.

Next consider a planar glass plate of thickness $t = 12\text{ mm}$ and refractive index $n = 1.50$ in air. Cascading entry refraction, propagation $t$, and exit refraction yields

$$\mathbf{M}_{\mathrm{slab}} = \begin{pmatrix} 1 & 0 \\ 0 & n \end{pmatrix} \begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & 1/n \end{pmatrix} = \begin{pmatrix} 1 & t/n \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 8.0\text{ mm} \\ 0 & 1 \end{pmatrix}.$$

A converging beam traversing the slab shifts its focus downstream by $\Delta z = t(1 - 1/n) = 12(1 - 2/3) = 4.0\text{ mm}$, explaining why inserting a dichroic beamsplitter or coverslip into a converging path alters both focus and spherical aberration.

## Regimes and model breakdown

The paraxial ABCD framework is exact to first order in $\theta$ and $y/R$, making it remarkably accurate for low-NA relays ($\mathrm{NA} \lesssim 0.15$) and laser beam-guiding layouts. It breaks down in three distinct ways:
1. **High-angle rays ($\sin\theta \ne \theta$):** Microscope objectives with $\mathrm{NA} = 0.65$ to $1.40$ collect steep marginal rays where third-order ($\theta^3$) and higher-order Seidel aberrations violate linear ray transfer; exact skew-ray tracing via Snell's law is required.
2. **Aperture stops and vignetting:** A $2\times 2$ ABCD matrix carries no record of finite element diameters; rays can pass the matrix algebra while physically clipping a lens barrel.
3. **Wave diffraction and coherence:** Geometrical rays predict an infinitely sharp point focus, ignoring the diffraction limit set by wavelength $\lambda$ and aperture diameter. Later modules remedy this via scalar diffraction, Fourier optics, and complex $q$-parameter Gaussian propagation (which remarkably reuses the exact same ABCD matrices).

All numerical examples in this lesson are synthetic teaching configurations for formative reasoning and do not constitute physical optical-bench alignment instructions or laser-safety authorization.
