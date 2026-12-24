# Thin/Thick Lens Imaging, Principal Planes & Seidel Aberrations

## Learning aims

Moving from abstract ray transfer to real imaging hardware requires replacing zero-thickness idealized lenses with finite-thickness glass elements, cemented doublets, and aperture stops. This lesson derives the thin-lens and thick-lens imaging equations, locates cardinal points (focal points and principal planes), quantifies lateral and longitudinal magnification, and introduces both chromatic dispersion (achromatic doublets via Abbe numbers) and the five primary monochromatic Seidel aberrations.

## Thin-lens conjugates, magnification, and Newtonian form

Consider a thin lens of focal length $f$ in air with an object at distance $s_o$ before the lens and an image at distance $s_i$ behind it (standard optical sign convention: $s_o > 0$ for real objects to the left, $s_i > 0$ for real images to the right, $f > 0$ for converging lenses). Cascading propagation $s_o$, thin lens $f$, and propagation $s_i$ yields the system matrix

$$\mathbf{M}_{\mathrm{img}} = \begin{pmatrix} 1 & s_i \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix} \begin{pmatrix} 1 & s_o \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 - \frac{s_i}{f} & s_o + s_i - \frac{s_o s_i}{f} \\ -\frac{1}{f} & 1 - \frac{s_o}{f} \end{pmatrix}.$$

Imposing the imaging condition $B = 0$ immediately produces the **Gaussian thin-lens equation**:

$$\frac{1}{s_o} + \frac{1}{s_i} = \frac{1}{f}, \qquad s_i = \frac{s_o f}{s_o - f}.$$

The top-left element $A = 1 - s_i/f = -s_i/s_o$ gives the **transverse (lateral) magnification** purely in terms of $f$ and $s_o$:

$$m_T = -\frac{s_i}{s_o} = -\frac{f}{s_o - f}.$$

For $s_o > f > 0$, the real image is inverted ($m_T < 0$). Differentiating $1/s_o + 1/s_i = 1/f$ yields the **longitudinal (axial) magnification** $m_L = ds_i/ds_o = -(s_i/s_o)^2 = -m_T^2$ (with magnitude $|m_L| = m_T^2$ in air, or $n_i/n_o \cdot m_T^2$ between different object/image refractive indices). Because axial magnification scales as the square of transverse magnification, a $40\times$ microscope objective stretches a $1\,\mu\text{m}$ specimen thickness into a $1.6\text{ mm}$ axial image shift, producing a very shallow focal depth in image space. Defining distances measured from the front and back focal points, $x_o = s_o - f$ and $x_i = s_i - f$, yields the compact **Newtonian form** $x_o x_i = f^2$, with $m_T = -f/x_o = -x_i/f$.

## Thick-lens power and principal planes

Real glass lenses possess nonzero center thickness $d$, front radius $R_1$, rear radius $R_2$, and refractive index $n$. Cascading entry refraction $\mathbf{M}_{\mathrm{surf}}(1, n, R_1)$, internal propagation $\mathbf{M}_{\mathrm{prop}}(d)$, and exit refraction $\mathbf{M}_{\mathrm{surf}}(n, 1, R_2)$ yields the vertex-to-vertex ABCD matrix:

$$\mathbf{M}_{\mathrm{thick}} = \begin{pmatrix} 1 - \frac{(n-1)d}{n R_1} & \frac{d}{n} \\ -(n-1)\left(\frac{1}{R_1} - \frac{1}{R_2} + \frac{(n-1)d}{n R_1 R_2}\right) & 1 + \frac{(n-1)d}{n R_2} \end{pmatrix}.$$

The optical power $\Phi = 1/f = -C$ is therefore the **thick-lens lensmaker equation**:

$$\frac{1}{f} = (n - 1)\left[\frac{1}{R_1} - \frac{1}{R_2} + \frac{(n - 1)d}{n R_1 R_2}\right].$$

Remarkably, any centered thick lens behaves identically to a thin lens of focal length $f$ once object and image distances are measured not from the physical vertices $V_1, V_2$, but from the **front and rear principal planes** $H_1$ and $H_2$, defined as the pair of conjugate planes with unit transverse magnification ($m_T = +1$). From the vertex-to-vertex matrix entries, the distances from the physical vertices to the principal planes (positive to the right) are

$$h_1 = \frac{D - 1}{C} = -\frac{f(n-1)d}{n R_2}, \qquad h_2 = \frac{1 - A}{C} = -\frac{f(n-1)d}{n R_1}.$$

The back focal length measured from the rear glass vertex $V_2$ to the rear focal point $F_2$ is then $\mathrm{BFL} = -A/C = f + h_2$.

## Derivation: Chromatic dispersion and Seidel aberrations

Glass refractive index varies with wavelength (normal dispersion: $n_{\mathrm{blue}} > n_{\mathrm{red}}$). Optical designers characterize dispersion over the Fraunhofer $F$ ($486.1\text{ nm}$), $d$ ($587.6\text{ nm}$), and $C$ ($656.3\text{ nm}$) lines using the **Abbe number**

$$V_d = \frac{n_d - 1}{n_F - n_C}.$$

Crown glasses exhibit high Abbe numbers ($V_d \approx 60$, low dispersion), while flint glasses exhibit low Abbe numbers ($V_d \approx 30$–$36$, high dispersion). For a thin lens of power $\Phi = (n - 1)K$ (where $K = 1/R_1 - 1/R_2$), the fractional power shift between $F$ and $C$ wavelengths is $\Delta \Phi = \Phi / V_d$. To eliminate primary longitudinal chromatic aberration in a **contact achromatic doublet** of total power $\Phi_{\mathrm{tot}} = \Phi_1 + \Phi_2$, the individual powers must satisfy $\Delta\Phi_1 + \Delta\Phi_2 = 0$, giving the simultaneous linear system:

$$\Phi_1 + \Phi_2 = \Phi_{\mathrm{tot}}, \qquad \frac{\Phi_1}{V_1} + \frac{\Phi_2}{V_2} = 0.$$

Solving yields

$$\Phi_1 = \Phi_{\mathrm{tot}}\frac{V_1}{V_1 - V_2}, \qquad \Phi_2 = -\Phi_{\mathrm{tot}}\frac{V_2}{V_1 - V_2}.$$

Thus an achromatic converging doublet pairs a stronger positive low-dispersion crown element with a weaker negative high-dispersion flint element.

Beyond chromatic error, retaining the next term in Snell's law ($\sin\theta \approx \theta - \theta^3/6$) introduces wavefront phase error $W(\rho, h, \phi)$ relative to the ideal Gaussian reference sphere, where $\rho$ is normalized exit-pupil radius, $h$ is normalized field height, and $\phi$ is pupil azimuth. Symmetry restricts the fourth-order wavefront aberration expansion to the **five primary monochromatic Seidel aberrations**:

$$W(\rho, h, \phi) = W_{040}\rho^4 + W_{131} h \rho^3 \cos\phi + W_{222} h^2 \rho^2 \cos^2\phi + W_{220} h^2 \rho^2 + W_{311} h^3 \rho \cos\phi.$$

Each term exhibits a distinct physical signature and dependence on pupil radius ($\mathrm{NA}$) and field height ($h$):
1. **Spherical aberration ($W_{040}\rho^4$):** On-axis aberration ($h^0$) in which marginal rays focus at a different axial plane than paraxial rays; transverse blur scales as $\mathrm{NA}^3$. Stopping down the aperture dramatically reduces spherical blur.
2. **Coma ($W_{131} h \rho^3 \cos\phi$):** Off-axis asymmetric comet-shaped flare scaling linearly with field height and quadratically with transverse aperture; minimized on-axis by satisfying the Abbe sine condition.
3. **Astigmatism ($W_{222} h^2 \rho^2 \cos^2\phi$):** Tangential and sagittal ray fans from an off-axis point focus at separate axial depths.
4. **Petzval field curvature ($W_{220} h^2 \rho^2$):** Even when astigmatism is zero, a flat object maps onto a curved paraboloidal image surface of Petzval radius $R_P$ satisfying $1/R_P = -\sum_j \Phi_j / n_j$. Plan-apochromat microscope objectives add internal compensating lenses specifically to flatten the Petzval field.
5. **Distortion ($W_{311} h^3 \rho \cos\phi$):** Preserves sharpness but shifts radial image magnification nonlinearly with $h^3$, producing pincushion ($>0$) or barrel ($<0$) warping—critical to calibrate before quantitative distance measurements across a wide camera field.

## Fully worked example

Design a synthetic thin contact achromatic doublet of focal length $f_{\mathrm{tot}} = 100.0\text{ mm}$ ($\Phi_{\mathrm{tot}} = 0.0100\text{ mm}^{-1}$) using a synthetic crown glass with $V_1 = 64.0$ and a synthetic flint glass with $V_2 = 36.0$. From the achromatic condition:

$$\Phi_1 = 0.0100 \times \frac{64.0}{64.0 - 36.0} = \frac{0.640}{28.0} = 0.022857\text{ mm}^{-1} \implies f_1 = +43.75\text{ mm},$$

$$\Phi_2 = -0.0100 \times \frac{36.0}{64.0 - 36.0} = -\frac{0.360}{28.0} = -0.012857\text{ mm}^{-1} \implies f_2 = -77.78\text{ mm}.$$

Check the sum: $\Phi_1 + \Phi_2 = 0.022857 - 0.012857 = 0.010000\text{ mm}^{-1}$ ($f_{\mathrm{tot}} = 100.0\text{ mm}$), and the primary chromatic sum $\Phi_1/V_1 + \Phi_2/V_2 = 0.0003571 - 0.0003571 = 0$.

Now evaluate a synthetic biconvex thick lens with $n = 1.50$, $R_1 = +50.0\text{ mm}$, $R_2 = -50.0\text{ mm}$, and center thickness $d = 15.0\text{ mm}$:

$$\frac{1}{f} = 0.50\left[\frac{1}{50.0} - \frac{1}{-50.0} + \frac{0.50 \times 15.0}{1.50 \times 50.0 \times (-50.0)}\right] = 0.50\left[0.0400 - 0.0020\right] = 0.0190\text{ mm}^{-1},$$

giving $f = 52.63\text{ mm}$ (compared with $50.0\text{ mm}$ in the thin-lens limit, a $5.3\%$ increase). The rear principal plane shift is $h_2 = -f(n-1)d/(n R_1) = -52.63(0.50)(15.0)/(1.50 \times 50.0) = -5.263\text{ mm}$ (inside the glass), so the physical back focal length from the rear glass vertex is $\mathrm{BFL} = 52.63 - 5.263 = 47.37\text{ mm}$.

## Regimes and model breakdown

Thin-lens formulas hold only when $d \ll |R_1|, |R_2|, f$. Thick-lens cardinal-plane equations remain exact within the paraxial regime, yet even thick-lens matrices neglect finite glass absorption, surface reflections, and higher-order (fifth- and seventh-order) aberrations. In high-NA immersion microscopy, a seemingly minor mismatch in coverslip thickness (for instance, $0.19\text{ mm}$ instead of the design $0.17\text{ mm}$) or immersion-oil refractive index introduces strong depth-dependent spherical aberration that no paraxial refocus can eliminate. All glass indices, lens shapes, and doublet prescriptions here are synthetic instructional examples and do not represent commercial catalog lenses or certified optical manufacturing specifications.
