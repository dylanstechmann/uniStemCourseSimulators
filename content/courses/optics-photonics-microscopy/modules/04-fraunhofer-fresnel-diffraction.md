# Scalar Diffraction: Huygens–Fresnel Integral, Fraunhofer & Fresnel Regimes

## Learning aims

When an optical wave encounters an aperture, slit, lens mount, or microscopic specimen structure of size comparable to or moderately larger than the wavelength $\lambda$, rays no longer travel in straight geometrical shadows: the wavefront spreads laterally and forms interference lobes. This lesson derives scalar Fresnel and Fraunhofer diffraction directly from the Huygens–Fresnel integral, classifies near-field versus far-field behavior via the Fresnel number, computes exact slit and circular-aperture (Airy) irradiance profiles, and analyzes Fresnel half-period zones and zone plates.

## Scalar Huygens–Fresnel principle and Fresnel number

Under scalar wave optics (ignoring polarization coupling at aperture edges when aperture size $a \gg \lambda$), a monochromatic field $U(\xi, \eta, 0)$ in an aperture plane $\Sigma$ propagates a distance $z$ to an observation point $(x, y, z)$ via the **Huygens–Fresnel integral**:

$$U(x, y, z) = \frac{1}{i\lambda} \iint_{\Sigma} U(\xi, \eta, 0)\,\frac{e^{i k r}}{r}\,\cos\theta\,d\xi\,d\eta,$$

where $k = 2\pi/\lambda$, $r = \sqrt{(x - \xi)^2 + (y - \eta)^2 + z^2}$, and $\cos\theta = z/r$ is the obliquity factor. In the paraxial regime ($\sqrt{(x-\xi)^2 + (y-\eta)^2} \ll z$), we replace $r \approx z$ in the denominator and obliquity factor, while expanding $r$ to quadratic order in the rapidly oscillating phase:

$$r \approx z + \frac{(x - \xi)^2 + (y - \eta)^2}{2z} = z + \frac{x^2 + y^2}{2z} - \frac{x\xi + y\eta}{z} + \frac{\xi^2 + \eta^2}{2z}.$$

Substituting into the integral gives the **Fresnel diffraction integral**:

$$U(x, y, z) = \frac{e^{ikz}}{i\lambda z}\,e^{i\frac{k}{2z}(x^2 + y^2)} \iint_{\Sigma} U(\xi, \eta, 0)\,e^{i\frac{k}{2z}(\xi^2 + \eta^2)}\,e^{-i\frac{2\pi}{\lambda z}(x\xi + y\eta)}\,d\xi\,d\eta.$$

The dimensionless **Fresnel number** compares the maximum quadratic aperture phase $k a^2 / (2z) = \pi a^2 / (\lambda z)$ against $\pi$ for an aperture of characteristic half-width or radius $a$:

$$N_F = \frac{a^2}{\lambda z}.$$

- **Near-field (Fresnel) regime ($N_F \gtrsim 1$):** The quadratic phase factor $\exp[i\pi(\xi^2 + \eta^2)/(\lambda z)]$ oscillates significantly across the aperture, producing edge ripples, on-axis intensity oscillations, and self-focusing phenomena.
- **Far-field (Fraunhofer) regime ($N_F \ll 1$, i.e., $z \gg a^2/\lambda$):** The quadratic phase factor is nearly unity everywhere on the aperture ($\exp[i k (\xi^2+\eta^2)/(2z)] \approx 1$), and the diffracted field reduces directly to the **2D spatial Fourier transform** of the aperture transmission function evaluated at spatial frequencies $f_x = x/(\lambda z)$, $f_y = y/(\lambda z)$:

$$U_{\mathrm{Fraun}}(x, y, z) = \frac{e^{ikz}}{i\lambda z}\,e^{i\frac{k}{2z}(x^2 + y^2)} \iint_{\Sigma} U(\xi, \eta, 0)\,e^{-i 2\pi (f_x \xi + f_y \eta)}\,d\xi\,d\eta.$$

Crucially, placing a positive thin lens of focal length $f$ directly behind an aperture cancels the quadratic Fresnel phase in its back focal plane $z = f$, bringing the exact Fraunhofer Fourier transform onto a compact laboratory plane without needing tens of meters of propagation!

## Derivation: Single slit, double slit, Airy disk, and Fresnel zone plates

### Single slit and double slit

For a uniformly illuminated 1D slit of width $a$ along $\xi \in [-a/2, +a/2]$ at angle $\sin\theta \approx x/z$, the Fourier integral yields

$$U(\theta) \propto \int_{-a/2}^{a/2} e^{-i k \xi \sin\theta}\,d\xi = a\,\frac{\sin\beta}{\beta}, \qquad \beta = \frac{\pi a \sin\theta}{\lambda},$$

giving irradiance

$$I(\theta) = I_0 \left(\frac{\sin\beta}{\beta}\right)^2.$$

Exact zeros occur at $\beta = m\pi$ ($m = \pm 1, \pm 2, \ldots$), or $a\sin\theta_m = m\lambda$. The angular full width of the central diffraction lobe between the first zeros ($m = \pm 1$) is $\Delta\theta_{\mathrm{central}} = 2\lambda / a$ (small-angle limit), and on a screen at distance $z$ the central bright fringe has linear width $W_1 = 2\lambda z / a$. Notice the inverse Fourier scaling: narrowing the slit *widens* the far-field diffraction pattern.

For two identical slits of width $a$ separated center-to-center by $d$, convolution of a single slit with two delta impulses multiplies the single-slit diffraction envelope by a cosine interference factor:

$$I(\theta) = I_0 \left(\frac{\sin\beta}{\beta}\right)^2 \cos^2\alpha, \qquad \alpha = \frac{\pi d \sin\theta}{\lambda}.$$

Whenever an interference peak ($d\sin\theta = p\lambda$) coincides with a diffraction zero ($a\sin\theta = m\lambda$), that interference order is suppressed ("missing order" at $p = m\,d/a$).

### Circular aperture (Airy pattern)

For a uniformly illuminated circular aperture of diameter $D = 2a$, transforming the Fraunhofer integral to polar coordinates $(r, \phi)$ and using the Bessel identity $\int_0^{2\pi} e^{-i u \cos\phi}\,d\phi = 2\pi J_0(u)$ and $\int_0^v u J_0(u)\,du = v J_1(v)$ gives the **Airy irradiance distribution**:

$$I(\theta) = I_0 \left[\frac{2 J_1(k a \sin\theta)}{k a \sin\theta}\right]^2.$$

The first zero of the first-order Bessel function $J_1(u)$ occurs at $u_1 = 3.8317\ldots$, giving $k a \sin\theta_1 = \pi D \sin\theta_1 / \lambda = 3.8317$, or

$$\sin\theta_1 \approx \theta_1 = \frac{3.8317}{\pi}\,\frac{\lambda}{D} = 1.2197\,\frac{\lambda}{D} \approx 1.22\,\frac{\lambda}{D}.$$

The bright central disk (the **Airy disk**) contains $83.8\%$ of the total transmitted optical power, with radius $r_{\mathrm{Airy}} = 1.22\,\lambda f / D$ in the focal plane of a lens of focal length $f$.

### Fresnel zones and zone plates

In the near field ($N_F \gtrsim 1$) on the symmetry axis at distance $z$ from a plane wave, partition the aperture into concentric **Fresnel half-period zones** whose outer radii $r_m$ satisfy an optical path increase of $m\lambda/2$ relative to the axial ray:

$$\sqrt{z^2 + r_m^2} - z = \frac{m\lambda}{2} \implies r_m^2 = m\lambda z + \frac{m^2\lambda^2}{4} \approx m\lambda z\qquad (r_m \ll z).$$

Adjacent zones contribute equal-area amplitudes of opposite sign, so alternating zones cancel destructively. Blocking every even (or odd) zone creates a **Fresnel zone plate** whose unblocked zones interfere constructively at the primary focal length

$$f_1 = \frac{r_1^2}{\lambda},$$

with additional weaker higher-order foci at $f_p = f_1 / (2p + 1)$ ($p = 1, 2, \ldots$). By **Babinet's principle**, complementary screens ($\Sigma_1 \cup \Sigma_2 = \mathbb{R}^2$) obey $U_1 + U_2 = U_{\mathrm{free}}$, so away from the unscattered central spot ($U_{\mathrm{free}} = 0$), an opaque disk or wire of diameter $D$ produces the exact same far-field diffraction intensity pattern as an open circular aperture or slit of width $D$.

## Fully worked example

Consider a synthetic circular pinhole of diameter $D = 200\,\mu\text{m}$ (radius $a = 100\,\mu\text{m} = 1.00\times 10^{-4}\text{ m}$) illuminated by a collimated plane wave of wavelength $\lambda = 500\text{ nm} = 5.00\times 10^{-7}\text{ m}$.
1. **Fresnel number at two propagation distances:**
   - At $z_1 = 10.0\text{ mm} = 0.010\text{ m}$:
     $$N_F(z_1) = \frac{(1.00\times 10^{-4})^2}{(5.00\times 10^{-7})(0.010)} = \frac{1.00\times 10^{-8}}{5.00\times 10^{-9}} = 2.00.$$
     Since $N_F = 2.00 \gtrsim 1$, the observation plane lies firmly in the near-field Fresnel regime (specifically spanning two half-period zones, yielding an on-axis intensity minimum!).
   - At $z_2 = 1.00\text{ m}$:
     $$N_F(z_2) = \frac{1.00\times 10^{-8}}{(5.00\times 10^{-7})(1.00)} = 0.0200 \ll 1,$$
     firmly in the far-field Fraunhofer regime.
2. **Airy disk radius at $z_2 = 1.00\text{ m}$:**
   $$r_{\mathrm{Airy}} = 1.22\,\frac{\lambda z_2}{D} = 1.22 \times \frac{(5.00\times 10^{-7}\text{ m})(1.00\text{ m})}{2.00\times 10^{-4}\text{ m}} = 3.05\times 10^{-3}\text{ m} = 3.05\text{ mm}.$$
3. **Fresnel zone plate primary focus:** If the first zone radius is $r_1 = 0.500\text{ mm}$ at $\lambda = 500\text{ nm}$, the primary focal length is
   $$f_1 = \frac{r_1^2}{\lambda} = \frac{(5.00\times 10^{-4}\text{ m})^2}{5.00\times 10^{-7}\text{ m}} = 0.500\text{ m} = 500\text{ mm}.$$

## Regimes and model breakdown

Scalar Huygens–Fresnel theory neglects vector boundary currents on conducting or dielectric aperture rims; when aperture dimensions shrink to $a \lesssim \lambda$ (sub-wavelength nano-apertures or near-field scanning optical microscopy tips), full vector Maxwell solvers (FDTD/FEM) are required. Similarly, the paraxial Fresnel approximation fails at very large diffraction angles ($\mathrm{NA} \gtrsim 0.5$), where the non-paraxial angular spectrum of plane waves or Debye–Wolf vector diffraction integral replaces the quadratic phase expansion. All slit, pinhole, and zone-plate dimensions here are synthetic teaching models and do not constitute laser-beam alignment or eye-safety procedures.
