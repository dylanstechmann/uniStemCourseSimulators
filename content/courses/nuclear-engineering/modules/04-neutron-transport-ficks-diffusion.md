# One-Speed Neutron Transport vs. Fick's-Law Diffusion, Extrapolation Distance, and Diffusion Length

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. The Neutron Balance and Linear Transport vs. Diffusion

Exact neutron transport tracks the angular neutron flux $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ across position $\mathbf{r}$, direction unit vector $\boldsymbol{\Omega}$, energy $E$, and time $t$ via the linear Boltzmann transport equation. Integrating over all $4\pi$ solid angles yields two macroscopic moments: the scalar flux $\phi(\mathbf{r}) = \int_{4\pi} \psi\,d\Omega$ (track length per unit volume per second) and the net neutron current vector $\mathbf{J}(\mathbf{r}) = \int_{4\pi} \boldsymbol{\Omega}\,\psi\,d\Omega$, whose normal projection $\mathbf{J}\cdot\hat{\mathbf{n}}$ gives net neutrons crossing a unit surface per second.

In the steady-state one-speed approximation, conservation in a differential volume equates net leakage plus absorption to volumetric isotropic source production $S(\mathbf{r})$:

$$\nabla \cdot \mathbf{J}(\mathbf{r}) + \Sigma_a(\mathbf{r})\,\phi(\mathbf{r}) = S(\mathbf{r}).$$

This continuity equation is exact, but contains two unknowns ($\phi$ and $\mathbf{J}$). Closing the hierarchy with Fick's law $\mathbf{J} = -D\nabla\phi$ yields the steady-state one-speed neutron diffusion equation for uniform regions:

$$-D\,\nabla^2 \phi(\mathbf{r}) + \Sigma_a\,\phi(\mathbf{r}) = S(\mathbf{r}), \qquad \text{or} \qquad \nabla^2\phi(\mathbf{r}) - \frac{1}{L^2}\phi(\mathbf{r}) = -\frac{S(\mathbf{r})}{D}, \qquad L = \sqrt{\frac{D}{\Sigma_a}}.$$

## 2. First-Principles Derivations

### 2.1 From the 1D Boltzmann Transport Equation ($P_1$ Expansion) to Fick's Law

Consider steady, planar one-speed neutron transport along $x$ with direction cosine $\mu = \boldsymbol{\Omega}\cdot\hat{\mathbf{x}} \in [-1, 1]$ and azimuthal symmetry, writing the reduced angular flux $\varphi(x, \mu) = 2\pi \psi(x, \mu)$ so $\phi(x) = \int_{-1}^{1} \varphi\,d\mu$ and $J(x) = \int_{-1}^{1} \mu\,\varphi\,d\mu$. With isotropic source $S(x)$ and azimuthally integrated scattering kernel $\Sigma_s(\mu' \to \mu)$, the steady 1D Boltzmann transport equation reads:

$$\mu\,\frac{\partial \varphi(x, \mu)}{\partial x} + \Sigma_t\,\varphi(x, \mu) = \int_{-1}^{1} \Sigma_s(\mu' \to \mu)\,\varphi(x, \mu')\,d\mu' + \frac{S(x)}{2}.$$

Expand both the angular flux and scattering kernel in Legendre polynomials $P_\ell(\mu)$ truncated at $\ell = 1$ (the **$P_1$ approximation**):

$$\varphi(x, \mu) \approx \frac{1}{2}\phi(x) + \frac{3}{2}\mu\,J(x), \qquad \Sigma_s(\mu' \to \mu) \approx \frac{\Sigma_s}{2}\left(1 + 3\bar{\mu}_0\,\mu\mu'\right),$$

where $\bar{\mu}_0 = \langle \cos\theta_{\text{lab}} \rangle \approx 2/(3A)$ is the average lab scattering cosine. Integrating the transport equation over $\mu \in [-1, 1]$ (the $P_0$ moment, using $\int_{-1}^{1} \mu\,d\mu = 0$ and $\int_{-1}^{1} \mu^2\,d\mu = 2/3$) recovers exact continuity:

$$\frac{dJ}{dx} + \Sigma_a\,\phi(x) = S(x).$$

Next, multiply the transport equation by $\mu$ and integrate over $\mu \in [-1, 1]$ (the $P_1$ moment). Because $\int_{-1}^{1} \mu^2 \varphi\,d\mu = \frac{1}{3}\phi(x)$ under the $P_1$ truncation (zero second moment $P_2 = 0$), and the anisotropic scattering term contributes $\bar{\mu}_0 \Sigma_s J(x)$, the first angular moment closes directly as:

$$\frac{1}{3}\frac{d\phi}{dx} + \Sigma_t\,J(x) = \bar{\mu}_0\,\Sigma_s\,J(x).$$

Collecting $J(x)$ defines the **transport cross section** $\Sigma_{\text{tr}}$ and proves **Fick's law** from transport theory:

$$\Sigma_{\text{tr}} = \Sigma_t - \bar{\mu}_0\,\Sigma_s = \Sigma_a + (1 - \bar{\mu}_0)\,\Sigma_s, \qquad J(x) = -\frac{1}{3\,\Sigma_{\text{tr}}}\frac{d\phi}{dx} = -D\,\frac{d\phi}{dx}, \qquad D = \frac{1}{3\,\Sigma_{\text{tr}}} = \frac{\lambda_{\text{tr}}}{3}.$$

Notice how forward-peaked scattering ($\bar{\mu}_0 > 0$) lowers $\Sigma_{\text{tr}}$ and raises $D$: neutrons deflected forward keep traveling in roughly the same direction, lengthening the effective randomization mean free path $\lambda_{\text{tr}} = 1/\Sigma_{\text{tr}}$.

### 2.2 Steady-State Diffusion Green's Functions and Crow-Flight Distance

For a unit infinite planar isotropic source $S(x) = S_p\,\delta(x)$ inside an infinite uniform diffusing medium, the homogeneous ODE $d^2\phi/dx^2 - \phi/L^2 = 0$ holds for $x \neq 0$, yielding bounded symmetric decay $\phi(x) = C\,e^{-|x|/L}$. Integrating the balance equation across an infinitesimal slab $(-\epsilon, +\epsilon)$ establishes the current jump condition $J(0^+) - J(0^-) = S_p$; by symmetry $J(0^+) = -D\phi'(0^+) = S_p / 2$, fixing $C = S_p L / (2 D)$ and giving the 1D planar Green's function:

$$\phi(x) = \frac{S_p L}{2 D}\,e^{-|x|/L}.$$

In 3D spherical symmetry around a point source $S_0\,\delta^3(\mathbf{r})$, substituting $u(r) = r\phi(r)$ turns $\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 \frac{d\phi}{dr}\right) - \frac{\phi}{L^2} = 0$ into $u'' - u/L^2 = 0$, giving $\phi(r) = \frac{C_0}{r}e^{-r/L}$. Enforcing $\lim_{r\to 0} 4\pi r^2 J(r) = S_0$ yields the 3D point-source Green's function:

$$\phi(r) = \frac{S_0}{4\pi D r}\,e^{-r/L}.$$

Because $\Sigma_a \phi(r)\,4\pi r^2\,dr$ is the absorption rate in spherical shell $[r, r + dr]$, the mean-squared crow-flight distance traveled from birth to absorption follows directly by integrating $\int_0^\infty r^3 e^{-r/L}\,dr = 6 L^4$ against $\int_0^\infty r e^{-r/L}\,dr = L^2$:

$$\langle r^2 \rangle = \frac{\int_0^\infty r^2\,\Sigma_a \phi(r)\,4\pi r^2\,dr}{\int_0^\infty \Sigma_a \phi(r)\,4\pi r^2\,dr} = \frac{\int_0^\infty r^3 e^{-r/L}\,dr}{\int_0^\infty r e^{-r/L}\,dr} = 6 L^2 \quad \Longrightarrow \quad r_{\text{rms}} = \sqrt{6}\,L.$$

### 2.3 Partial Currents, Vacuum Extrapolation Distance $d$, and Finite-Slab Leakage

Integrating the $P_1$ angular flux $\varphi(x, \mu) = \frac{1}{2}\phi + \frac{3}{2}\mu J$ over the forward ($\mu > 0$) and backward ($\mu < 0$) hemispheres produces the diffusion **partial currents**:

$$J_+(x) = \int_0^1 \mu\,\varphi\,d\mu = \frac{\phi(x)}{4} - \frac{D}{2}\frac{d\phi}{dx}, \qquad J_-(x) = \int_{-1}^0 |\mu|\,\varphi\,d\mu = \frac{\phi(x)}{4} + \frac{D}{2}\frac{d\phi}{dx},$$

satisfying $J_+ - J_- = -D\,d\phi/dx = J$ identically. At a free vacuum boundary $x = a$ where no neutrons return from the vacuum, Marshak's diffusion boundary condition sets $J_-(a) = 0$:

$$\frac{\phi(a)}{4} + \frac{D}{2}\left.\frac{d\phi}{dx}\right|_{x=a} = 0 \quad \Longrightarrow \quad \frac{\phi(a)}{-\phi'(a)} = 2 D = \frac{2}{3}\lambda_{\text{tr}}.$$

Extending the linear tangent line from $x = a$ reaches zero at the **extrapolated boundary** $\tilde{a} = a + d$, where $d_{\text{diff}} = 2 D = 0.6667\,\lambda_{\text{tr}}$. Solving the exact half-space Boltzmann transport **Milne problem** (via Wiener–Hopf factorization for a pure scatterer) shifts the asymptotic extrapolated zero slightly outward to:

$$d_{\text{Milne}} = 0.7104\,\lambda_{\text{tr}} = \frac{0.7104}{\Sigma_{\text{tr}}}.$$

Imposing $\phi(\tilde{a}) = 0$ on a symmetric finite bare slab ($|x| \le a$) driven by a central planar source $S_p$ at $x = 0$ solves $\phi'' - \phi/L^2 = 0$ with $J(0^+) = S_p/2$ and $\phi(\tilde{a}) = 0$:

$$\phi(x) = \frac{S_p L}{2 D}\,\frac{\sinh\!\left(\frac{\tilde{a} - x}{L}\right)}{\cosh\!\left(\frac{\tilde{a}}{L}\right)}, \qquad J(x) = -D\phi'(x) = \frac{S_p}{2}\,\frac{\cosh\!\left(\frac{\tilde{a} - x}{L}\right)}{\cosh\!\left(\frac{\tilde{a}}{L}\right)}.$$

Evaluating total current leaving both extrapolated faces $2 J(\tilde{a})$ gives the exact **finite-slab leakage fraction**:

$$f_{\text{leak}} = \frac{2 J(\tilde{a})}{S_p} = \frac{1}{\cosh(\tilde{a}/L)} = \operatorname{sech}\!\left(\frac{\tilde{a}}{L}\right),$$

leaving $1 - \operatorname{sech}(\tilde{a}/L)$ absorbed inside the slab. At internal interfaces between media $1$ and $2$, diffusion enforces continuity of both scalar flux ($\phi_1 = \phi_2$) and normal current ($-D_1\nabla\phi_1\cdot\hat{\mathbf{n}} = -D_2\nabla\phi_2\cdot\hat{\mathbf{n}}$).

## 3. Quantitative Scaling & Regime Comparison

| Transport / Diffusion Regime | Dimensionless Parameter | Governing Approximation | Accuracy & Failure Boundary |
| --- | --- | --- | --- |
| Deep diffusive bulk | $c = \Sigma_s / \Sigma_t \to 1$, $x \gg \lambda_{\text{tr}}$ | Fick's law $J = -D\nabla\phi$, $D = 1/(3\Sigma_{\text{tr}})$ | Asymptotically exact ($P_1$ error $\mathcal{O}\left((1 - c)^2\right)$) |
| Moderately absorbing medium | $1 - c = \Sigma_a / \Sigma_t \sim 0.1\text{–}0.3$ | Asymptotic transport diffusion length $\kappa_0$ | Standard $L = \sqrt{D/\Sigma_a}$ errs by $> 5\%$ once $c < 0.8$ |
| Strong absorber / black control blade | $\Sigma_a \gtrsim \Sigma_s$ ($c \lesssim 0.5$) | Full $S_N$ or integral transport required | $P_1$ angular flux goes negative; Fick's law invalid |
| Vacuum boundary layer | $|x - x_b| \lesssim 2\lambda_{\text{tr}}$ | Extrapolated zero $\phi(x_b + 0.7104\lambda_{\text{tr}}) = 0$ | Accurate in bulk; misses exact dip near $x = x_b$ |
| Optically thin slab | $\tilde{a} / L \ll 1$ | $f_{\text{leak}} = \operatorname{sech}(\tilde{a}/L) \approx 1 - \frac{1}{2}(\tilde{a}/L)^2$ | Nearly all source neutrons escape; angular streaming dominates |
| Optically thick slab | $\tilde{a} / L \gg 1$ | $f_{\text{leak}} \approx 2 e^{-\tilde{a}/L}$ | Exponentially small boundary leakage; infinite-medium bulk |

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

If an infinite planar source of $S_p = 1.00 \times 10^8\text{ cm}^{-2}\cdot\text{s}^{-1}$ lies at $x = 0$ in an infinite block of this material, $\phi(0) = \frac{1.00 \times 10^8 \times 22.08}{2 \times 0.9747} = 1.132 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}$, dropping to $1/e$ ($4.166 \times 10^8\text{ cm}^{-2}\cdot\text{s}^{-1}$) at $x = L$.

## 5. Model Breakdown & Engineering Confounders

- **Breakdown near localized sources and sharp absorbers:** Within $1\text{–}3\,\lambda_{\text{tr}}$ of point/plane sources, fuel-cladding interfaces, or control rods, higher angular Legendre moments ($P_2, P_3, \dots$) persist and create steep transport transients that $P_1$ diffusion smooths away.
- **Unphysical infinite propagation speed in time-dependent diffusion:** Dropping $\frac{1}{v}\frac{\partial J}{\partial t}$ in the $P_1$ current equation turns hyperbolic telegrapher wave propagation into parabolic Fickian diffusion; this approximation is safe whenever flux changes slowly compared to collision frequency $v\Sigma_{\text{tr}}$.
- **Curved-surface Milne shifts:** The exact factor $0.7104\,\lambda_{\text{tr}}$ holds for a planar half-space with $c = 1$; small-radius cylinders or black pins ($R \sim \lambda_{\text{tr}}$) require curvature-dependent extrapolation distances up to $4\lambda_{\text{tr}}/3$.
- **Energy-group coupling:** Collapsing energy into one speed misses fast-to-thermal spatial redistribution across material boundaries, motivating the two-group and multi-group formulations in Modules 5–6.

All parameters above are synthetic pedagogical models; safety-grade criticality transport calculations require multi-group discrete-ordinates ($S_N$) or continuous-energy Monte Carlo solvers beyond this course.
