# Gaussian Beams, Rayleigh Range & Complex $q$-Parameter Propagation

## Learning aims

Laser beams used for confocal scanning, light-sheet illumination, Raman spectroscopy, and optical trapping do not propagate as infinite plane waves or sharp top-hat cones; they travel as lowest-order transverse electromagnetic ($\mathrm{TEM}_{00}$) Gaussian modes. This lesson derives Gaussian beam propagation from the paraxial Helmholtz equation, relates beam waist $w_0$, Rayleigh range $z_R$, spot size $w(z)$, wavefront curvature $R(z)$, Gouy phase, and peak irradiance, and applies the complex beam parameter $q(z)$ to ABCD lens focusing and $M^2$ beam-quality diagnostics.

## Paraxial Helmholtz equation and fundamental Gaussian mode

Start from the monochromatic scalar Helmholtz equation $(\nabla^2 + k^2) E(\mathbf{r}) = 0$ with $k = 2\pi n/\lambda_0 = 2\pi/\lambda$. Separating out the rapid plane-wave carrier along $+z$ via $E(r, z) = \psi(r, z)\,e^{ikz}$ and assuming the envelope varies slowly over one wavelength ($|\partial^2\psi/\partial z^2| \ll |2k\,\partial\psi/\partial z|$) gives the **paraxial Helmholtz equation**:

$$\nabla_\perp^2 \psi + 2ik\frac{\partial \psi}{\partial z} = 0,$$

which has the exact mathematical form of a 2D free-particle Schrödinger equation with $z$ playing the role of time! Its lowest-order rotationally symmetric solution is the **fundamental Gaussian beam**:

$$E(r, z) = E_0\,\frac{w_0}{w(z)}\,\exp\!\left(-\frac{r^2}{w(z)^2}\right)\exp\!\left(i\left[kz + \frac{k r^2}{2 R(z)} - \zeta(z)\right]\right).$$

Three axial functions completely specify the beam once the **beam waist radius** $w_0$ (the $1/e$ field radius, or $1/e^2$ irradiance radius, at $z = 0$) and medium wavelength $\lambda$ are known. Define the **Rayleigh range** $z_R$:

$$z_R = \frac{\pi w_0^2}{\lambda}.$$

Then:
1. **Spot radius $w(z)$:**
   $$w(z) = w_0\sqrt{1 + \left(\frac{z}{z_R}\right)^2}.$$
   At $z = \pm z_R$, the spot radius expands by $\sqrt{2}$, the beam cross-sectional area doubles, and the on-axis irradiance drops to half its peak waist value. The distance $b = 2 z_R$ is the **confocal parameter** (the useful depth of focus of a Gaussian beam, crucial in light-sheet microscopy).
2. **Wavefront radius of curvature $R(z)$:**
   $$R(z) = z\left[1 + \left(\frac{z_R}{z}\right)^2\right].$$
   At the waist ($z = 0$), wavefronts are strictly planar ($R \to \infty$); curvature reaches its tightest minimum magnitude $|R_{\min}| = 2 z_R$ at $z = \pm z_R$; in the far field ($|z| \gg z_R$), $R(z) \approx z$, resembling a spherical wave emitted from $z = 0$.
3. **Gouy phase shift $\zeta(z)$:**
   $$\zeta(z) = \arctan\!\left(\frac{z}{z_R}\right).$$
   As a focused Gaussian beam passes from $z = -\infty$ to $+\infty$, it accumulates an extra axial phase advance of $\pi$ relative to an infinite plane wave—directly measurable in interferometry and essential for longitudinal mode spacing in laser cavities.
4. **Far-field half-angle divergence $\theta_0$:** For $|z| \gg z_R$, $w(z) \approx (w_0 / z_R)\,z$, giving
   $$\theta_0 = \frac{w_0}{z_R} = \frac{\lambda}{\pi w_0}.$$
   Notice the fundamental space–bandwidth product: $w_0\,\theta_0 = \lambda/\pi$ is an invariant for an ideal diffraction-limited Gaussian beam.

### Irradiance and total optical power

Because the irradiance profile is $I(r, z) = I_0(z)\exp(-2r^2/w(z)^2)$, integrating over the transverse plane gives the total optical power $P$:

$$P = \int_0^\infty I_0(z)\,e^{-2r^2/w(z)^2}\,2\pi r\,dr = \frac{\pi w(z)^2}{2}\,I_0(z) \implies I_0(z) = \frac{2P}{\pi w(z)^2}.$$

Thus the peak on-axis irradiance is **twice** the power divided by the spot area $\pi w^2$. The encircled power inside radius $r$ is $P(r) = P[1 - \exp(-2r^2/w^2)]$: radius $r = w$ encloses $1 - e^{-2} = 86.5\%$ of total power, while a clear aperture of radius $r = 1.5\,w$ encloses $98.9\%$ without strong hard-edge clipping ripples.

## Derivation: Complex $q$-parameter, ABCD focusing law, and $M^2$ factor

Combine the spot radius and wavefront curvature into a single complex scalar, the **complex beam parameter** $q(z)$:

$$\frac{1}{q(z)} = \frac{1}{R(z)} + i\frac{\lambda}{\pi w(z)^2}.$$

At the beam waist ($z = 0$, $R \to \infty$), $q(0) = -i z_R$ (under the $+ikz$ phase convention; equivalently $1/q = 1/R - i\lambda/(\pi w^2)$ with $q(0) = +i z_R$ under the $e^{-ikz}$ convention—both yield identical real $R(z)$ and $w(z)$). Substituting $\psi(r,z) \propto q(z)^{-1}\exp[i k r^2/(2 q(z))]$ into the paraxial Helmholtz equation shows that free-space propagation simply adds $d$: $q_2 = q_1 + d$, while passing through a thin lens of focal length $f$ shifts curvature by $-1/f$: $1/q_2 = 1/q_1 - 1/f$. Consequently, across **any** paraxial optical system represented by its ray matrix $\begin{pmatrix} A & B \\ C & D \end{pmatrix}$ in uniform index, Kogelnik's **ABCD law** transforms $q$ as a Möbius fraction:

$$q_2 = \frac{A q_1 + B}{C q_1 + D}.$$

Let us apply Kogelnik's law to focus a collimated Gaussian beam of waist $w_1$ located at the front of a thin lens of focal length $f$ ($q_1 = i z_{R1}$ with $z_{R1} = \pi w_1^2/\lambda$). Immediately after the lens, $1/q_2 = -1/f - i/z_{R1}$ (using $q_1 = +i z_{R1}$ convention, $1/q_2 = 1/q_1 - 1/f = -1/f - i/z_{R1}$). Propagating a distance $z$ past the lens gives $q(z) = q_2 + z$; the new waist occurs where $\mathrm{Re}\{q(z)\} = 0$, yielding the focused waist position and radius:

$$z_w = \frac{f}{1 + (f/z_{R1})^2}, \qquad w_2 = \frac{w_1}{\sqrt{1 + (z_{R1}/f)^2}}.$$

When the input beam is well collimated relative to the lens ($z_{R1} \gg f$), $z_w \approx f$ and the focused spot radius simplifies to the fundamental **laser focusing formula**:

$$w_2 \approx \frac{\lambda f}{\pi w_1}.$$

Notice a vital insight: to focus a Gaussian beam to a *smaller* waist $w_2$, you must **expand** the input beam diameter $2 w_1$ filling the lens (without clipping the rim!).

Real multi-mode or aberrated laser beams diverge faster than an ideal $\mathrm{TEM}_{00}$ mode by the **beam-quality factor** $M^2 \ge 1$. For a given waist $w_0$, an $M^2$ beam obeys

$$\theta_{\mathrm{real}} = M^2\,\frac{\lambda}{\pi w_0}, \qquad z_{R,\mathrm{real}} = \frac{\pi w_0^2}{M^2 \lambda}, \qquad w_{\mathrm{real}}(z) = w_0\sqrt{1 + \left(\frac{M^2 \lambda z}{\pi w_0^2}\right)^2},$$

so focusing through a lens yields a waist $M^2$ times larger than the diffraction limit, cutting peak irradiance by $(M^2)^{-2}$.

## Fully worked example

A synthetic continuous-wave excitation beam ($\lambda = 532\text{ nm} = 5.32\times 10^{-7}\text{ m}$, ideal $M^2 = 1.0$, optical power $P = 20.0\text{ mW} = 0.0200\text{ W}$) leaves a beam expander with waist $w_1 = 2.00\text{ mm} = 2.00\times 10^{-3}\text{ m}$ at a focusing lens of focal length $f = 50.0\text{ mm} = 0.0500\text{ m}$.
1. **Input Rayleigh range:**
   $$z_{R1} = \frac{\pi w_1^2}{\lambda} = \frac{\pi (2.00\times 10^{-3}\text{ m})^2}{5.32\times 10^{-7}\text{ m}} = 23.62\text{ m}.$$
   Since $z_{R1} = 23.62\text{ m} \gg f = 0.0500\text{ m}$, the focused waist lies virtually exactly at $z_w = f = 50.0\text{ mm}$.
2. **Focused waist radius and Rayleigh range:**
   $$w_2 = \frac{\lambda f}{\pi w_1} = \frac{(5.32\times 10^{-7}\text{ m})(0.0500\text{ m})}{\pi (2.00\times 10^{-3}\text{ m})} = 4.2335\times 10^{-6}\text{ m} = 4.23\,\mu\text{m},$$
   $$z_{R2} = \frac{\pi w_2^2}{\lambda} = \frac{\pi (4.2335\times 10^{-6}\text{ m})^2}{5.32\times 10^{-7}\text{ m}} = 1.058\times 10^{-4}\text{ m} = 105.8\,\mu\text{m}.$$
   The confocal parameter is $2 z_{R2} = 211.7\,\mu\text{m}$, and the far-field divergence half-angle is $\theta_2 = w_2/z_{R2} = w_1/f = 0.0400\text{ rad}$ ($40.0\text{ mrad}$).
3. **Peak on-axis irradiance at the focus:**
   $$I_0 = \frac{2P}{\pi w_2^2} = \frac{2(0.0200\text{ W})}{\pi (4.2335\times 10^{-6}\text{ m})^2} = 7.104\times 10^{8}\text{ W/m}^2 = 7.104\times 10^{4}\text{ W/cm}^2.$$
   Notice how even a modest $20\text{ mW}$ synthetic beam reaches over $7\times 10^4\text{ W/cm}^2$ at a $4.2\,\mu\text{m}$ waist—high enough to rapidly photobleach fluorophores or damage biological samples, and illustrating mathematically why physical lasers require institutional laser-safety governance completely outside this textbook simulation.

## Regimes and model breakdown

The paraxial Gaussian model holds accurately for divergence angles $\theta_0 \lesssim 0.25\text{ rad}$ ($\mathrm{NA} \lesssim 0.25$). When a beam is focused tightly by a high-NA microscope objective ($\mathrm{NA} = 1.2$–$1.4$), two breakdowns occur: (a) the paraxial approximation fails and vector longitudinal $E_z$ components emerge near focus, and (b) truncating the Gaussian wings at the objective back aperture converts the focus from a smooth Gaussian into a truncated Airy-like diffraction pattern. Furthermore, high irradiance can induce thermal lensing or nonlinear self-focusing in absorbing media. All beam powers and focusing geometries here are synthetic instructional calculations and do not authorize physical laser operation, beam alignment, or eye-safety classification.
