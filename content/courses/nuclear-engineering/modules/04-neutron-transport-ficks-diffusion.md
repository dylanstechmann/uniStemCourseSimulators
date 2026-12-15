# One-Speed Neutron Transport vs. Fick's-Law Diffusion, Extrapolation Distance, and Diffusion Length

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. The Neutron Balance and Linear Transport vs. Diffusion

Exact neutron transport tracks angular flux $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ across position, direction unit vector $\boldsymbol{\Omega}$, energy, and time via the linear Boltzmann transport equation. Integrating over all solid angles $\boldsymbol{\Omega}$ yields two fundamental macroscopic quantities: scalar flux $\phi(\mathbf{r}) = \int_{4\pi} \psi\,d\Omega$ and net neutron current vector $\mathbf{J}(\mathbf{r}) = \int_{4\pi} \boldsymbol{\Omega}\,\psi\,d\Omega$, whose dot product $\mathbf{J}\cdot\hat{\mathbf{n}}$ gives the net number of neutrons crossing a unit surface normal to $\hat{\mathbf{n}}$ per second.

In the one-speed approximation (all neutrons treated at a single effective speed $v$), steady-state conservation in a differential volume equates net leakage plus absorption to volumetric source production $S(\mathbf{r})$:

$$\nabla \cdot \mathbf{J}(\mathbf{r}) + \Sigma_a(\mathbf{r})\,\phi(\mathbf{r}) = S(\mathbf{r}).$$

This continuity equation is exact for one-speed neutrons, but contains two unknowns ($\mathbf{J}$ and $\phi$). Closing the system with Fick's law relates net current to the negative spatial gradient of scalar flux:

$$\mathbf{J}(\mathbf{r}) = -D\,\nabla\phi(\mathbf{r}),$$

where $D$ is the neutron diffusion coefficient ($\text{cm}$). From kinetic transport theory ($P_1$ approximation with linearly anisotropic scattering), the transport cross section $\Sigma_{\text{tr}}$ and diffusion coefficient are:

$$\Sigma_{\text{tr}} = \Sigma_t - \bar{\mu}_0\,\Sigma_s = \Sigma_a + (1 - \bar{\mu}_0)\,\Sigma_s, \qquad D = \frac{1}{3\,\Sigma_{\text{tr}}} = \frac{\lambda_{\text{tr}}}{3},$$

where $\bar{\mu}_0 \approx 2/(3A)$ is the average lab scattering cosine. Substituting Fick's law into continuity yields the steady-state one-speed neutron diffusion equation for uniform regions:

$$-D\,\nabla^2 \phi(\mathbf{r}) + \Sigma_a\,\phi(\mathbf{r}) = S(\mathbf{r}), \qquad \text{or} \qquad \nabla^2\phi(\mathbf{r}) - \frac{1}{L^2}\phi(\mathbf{r}) = -\frac{S(\mathbf{r})}{D},$$

where the neutron diffusion length $L$ ($\text{cm}$) and diffusion area $L^2$ ($\text{cm}^2$) are defined by:

$$L = \sqrt{\frac{D}{\Sigma_a}} \quad [\text{cm}].$$

Physically, for a point source in an infinite uniform non-multiplying medium, the diffusion flux decays as $\phi(r) = \frac{S_0}{4\pi D r} e^{-r/L}$, and the mean-squared crow-flight distance traveled from birth to absorption satisfies $\langle r^2 \rangle = 6 L^2$.

## 2. Validity Limits of Diffusion Theory and Boundary Conditions

Fick's law is an asymptotic $P_1$ truncation that holds when angular flux varies gently over a mean free path. Diffusion theory becomes inaccurate under three distinct conditions:
1. **Strong absorption ($\Sigma_a \not\ll \Sigma_s$):** If $\Sigma_a$ approaches or exceeds $\Sigma_s$, the angular flux is strongly collimated away from sources and $D = 1/(3\Sigma_{\text{tr}})$ overpredicts flux attenuation.
2. **Localized point/plane sources or sharp material interfaces:** Within $1\text{–}3$ mean free paths ($\lambda_{\text{tr}}$) of concentrated sources or strong absorber boundaries, higher angular moments decay over short transport transients not captured by $P_1$.
3. **Free vacuum surfaces:** At an interface between a diffusing slab and vacuum, neutrons can exit into the vacuum, while *zero* neutrons return inward ($J_-(x_b) = 0$). Fick's law cannot simultaneously enforce $\phi(x_b) > 0$ and zero inward partial current $J_- = \frac{\phi}{4} + \frac{D}{2}\frac{d\phi}{dx} = 0$ unless the linear tangent of $\phi$ is extrapolated beyond the physical boundary by the **extrapolation distance** $d$:

$$d = 2 D = \frac{2}{3}\lambda_{\text{tr}} \quad \text{(diffusion theory)}, \qquad d_{\text{Milne}} = 0.7104\,\lambda_{\text{tr}} \quad \text{(exact transport Milne problem)}.$$

Setting $\phi(\tilde{x}_b) = 0$ at the extrapolated boundary $\tilde{x}_b = x_b + d$ provides an accurate Dirichlet boundary condition for diffusion inside the bulk core. At an interface between two adjacent media ($1$ and $2$), exact one-speed diffusion enforces continuity of both scalar flux ($\phi_1 = \phi_2$) and normal net current ($-D_1 \nabla\phi_1\cdot\hat{\mathbf{n}} = -D_2 \nabla\phi_2\cdot\hat{\mathbf{n}}$).

## 3. Canonical Solutions: Infinite Planar Source and Bare Non-Multiplying Slab

Consider an infinite planar isotropic source emitting $S_p$ neutrons/(cm$^2\cdot$s) at $x = 0$ inside an infinite medium. By symmetry and current continuity across $x = 0$ ($\lim_{x\to 0^+} J(x) = S_p / 2$), solving $d^2\phi/dx^2 - \phi/L^2 = 0$ for $x > 0$ yields:

$$\phi(x) = \frac{S_p L}{2 D}\,e^{-|x|/L}.$$

Now bound the slab at finite physical half-thickness $a$ with vacuum on both sides ($x = \pm a$), placing extrapolated zeros at $\tilde{a} = a + d$. Requiring $\phi(\tilde{a}) = 0$ modifies the solution for $x > 0$ to:

$$\phi(x) = \frac{S_p L}{2 D}\,\frac{\sinh\!\left(\frac{\tilde{a} - x}{L}\right)}{\cosh\!\left(\frac{\tilde{a}}{L}\right)},$$

from which the total leakage fraction escaping both faces at $x = \pm a$ follows directly from evaluating $-2 D \phi'(a) / S_p$.

## 4. Worked Example: Transport Correction, Diffusion Length, and Extrapolation Distance

Consider a synthetic moderating medium of mass number $A = 12$ with $\Sigma_s = 0.360\text{ cm}^{-1}$ and $\Sigma_a = 0.00200\text{ cm}^{-1}$:

1. **Average scattering cosine and transport cross section:**
   $$\bar{\mu}_0 = \frac{2}{3(12)} = 0.05556,$$
   $$\Sigma_{\text{tr}} = \Sigma_a + (1 - \bar{\mu}_0)\Sigma_s = 0.00200 + (1 - 0.05556)(0.360) = 0.00200 + 0.3400 = 0.3420\text{ cm}^{-1}.$$
2. **Diffusion coefficient and transport mean free path:**
   $$\lambda_{\text{tr}} = \frac{1}{0.3420} = 2.924\text{ cm}, \qquad D = \frac{1}{3(0.3420)} = 0.9747\text{ cm}.$$
3. **Diffusion length $L$ and rms crow-flight absorption distance:**
   $$L = \sqrt{\frac{0.9747}{0.00200}} = \sqrt{487.33} = 22.08\text{ cm}, \qquad \sqrt{\langle r^2 \rangle} = \sqrt{6}\,L = 54.07\text{ cm}.$$
4. **Milne transport extrapolation distance vs. diffusion $2D$:**
   $$d_{\text{Milne}} = 0.7104 \times 2.924 = 2.077\text{ cm}, \qquad d_{\text{diff}} = 2(0.9747) = 1.949\text{ cm}.$$

If an infinite planar source of $S_p = 1.00 \times 10^8\text{ cm}^{-2}\cdot\text{s}^{-1}$ lies at $x = 0$ in an infinite block of this material, the flux at $x = 0$ is $\phi(0) = \frac{1.00 \times 10^8 \times 22.08}{2 \times 0.9747} = 1.132 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}$, and at $x = L$ it drops to $1/e$ of that value ($4.166 \times 10^8\text{ cm}^{-2}\cdot\text{s}^{-1}$).

## 5. Model Assumptions and Scope Boundaries

One-speed diffusion theory assumes isotropic volumetric sources, weak absorption ($\Sigma_a / \Sigma_{\text{tr}} \ll 1$), planar or smooth curvature relative to $\lambda_{\text{tr}}$, and negligible energy-group coupling. Curved vacuum surfaces modify the $0.7104\,\lambda_{\text{tr}}$ Milne factor when surface radius of curvature is comparable to $\lambda_{\text{tr}}$. All parameters above are synthetic pedagogical models; safety-grade criticality transport calculations require multi-group discrete-ordinates ($S_N$) or continuous-energy Monte Carlo solvers beyond this course.
