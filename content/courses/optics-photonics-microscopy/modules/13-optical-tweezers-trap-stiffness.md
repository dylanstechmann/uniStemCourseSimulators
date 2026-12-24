# Optical Forces, Gradient vs. Scattering Regimes & Optical Tweezers Trap Stiffness

## Learning aims

Photons carry linear momentum $p = h/\lambda = E/c$, so redirecting or scattering a focused laser beam exerts measurable piconewton forces on dielectric microparticles, bacteria, and bead-tethered biomolecules. Arthur Ashkin's single-beam gradient optical trap ("optical tweezers") uses a high-NA objective to hold a microscopic bead in three dimensions like a Hookean spring of stiffness $\kappa$. This lesson distinguishes Rayleigh-dipole versus ray-optics trapping regimes, derives the three independent trap-stiffness calibration methods (equipartition, Stokes viscous drag, and Lorentzian power-spectrum corner frequency), and diagnoses Faxén wall-drag bias and bandwidth filtering pitfalls.

## Radiation pressure, gradient force, and 3D trapping stability

A light beam of power $P$ propagating in a medium of refractive index $n_m$ carries momentum flux $n_m P / c$. When the beam interacts with a dielectric sphere of radius $a$ and refractive index $n_p > n_m$, the net optical force decomposes into two competing components:
1. **Scattering force ($\mathbf{F}_{\mathrm{scat}}$):** Pushes the particle **downstream** along the beam propagation direction $+z$, proportional to local irradiance $I(\mathbf{r})$.
2. **Gradient force ($\mathbf{F}_{\mathrm{grad}}$):** Pulls a higher-index particle ($n_p > n_m$) **toward the region of maximum optical intensity**, proportional to $\nabla I(\mathbf{r})$.

The exact physical description depends on the size ratio $a / \lambda$:
- **Rayleigh (dipole) regime ($a \ll \lambda$):** The bead acts as an induced electric dipole of polarizability $\alpha = 4\pi \varepsilon_0 n_m^2 a^3 \frac{m^2 - 1}{m^2 + 2}$ (where $m = n_p / n_m$). The gradient and scattering forces are
  $$\mathbf{F}_{\mathrm{grad}} = \frac{2\pi n_m a^3}{c}\left(\frac{m^2 - 1}{m^2 + 2}\right)\nabla I(\mathbf{r}), \qquad F_{\mathrm{scat}} = \frac{I(\mathbf{r})\,\sigma_{\mathrm{scat}}\,n_m}{c},$$
  where $\sigma_{\mathrm{scat}} = \frac{128\pi^5 a^6}{3\lambda^4}\left(\frac{m^2 - 1}{m^2 + 2}\right)^2$. Notice the radius scaling: $F_{\mathrm{grad}} \propto a^3$ while $F_{\mathrm{scat}} \propto a^6$, and axial stability requires the backward axial gradient force just downstream of the waist to exceed the forward scattering force—forcing a **steep axial intensity gradient** achieved only with a high-NA objective ($\mathrm{NA} \ge 1.0$–$1.2$, overfilling the back aperture so steep marginal rays dominate!).
- **Ray-optics (Mie/geometric) regime ($a \gg \lambda$):** Each individual ray refracts through the transparent sphere; rays closer to the high-intensity beam axis carry more power and deflect away from the axis, transferring equal and opposite restoring momentum toward the focal spot. Again, steep marginal rays produce backward axial restoring force overcoming central-ray radiation pressure.

For small displacements $x$ from the equilibrium position (just slightly downstream of the geometric focus), the restoring force is linear and Hookean:

$$F_{\mathrm{trap}}(x) = -\kappa\,x, \qquad U(x) = \frac{1}{2}\kappa x^2,$$

where $\kappa$ is the **trap stiffness** (commonly quoted in $\text{pN}/\mu\text{m} = 10^{-6}\text{ N/m}$ or $\text{N/m}$), scaling linearly with laser power $P$ before thermal heating alters fluid viscosity.

## Derivation: Three independent trap-stiffness calibration methods

In an aqueous buffer at absolute temperature $T$ and dynamic viscosity $\eta$, a trapped bead of radius $a$ experiences viscous Stokes drag $\gamma = 6\pi \eta a$ and random thermal Brownian kicks $F_{\mathrm{th}}(t)$ satisfying $\langle F_{\mathrm{th}}(t) F_{\mathrm{th}}(t') \rangle = 2 k_B T \gamma\,\delta(t - t')$. Because bead inertia is utterly negligible at microscopic Reynolds numbers ($\mathrm{Re} \sim 10^{-5}$, inertial relaxation time $m/\gamma \sim 10^{-7}\text{ s}$), its 1D motion obeys the **overdamped Langevin equation**:

$$\gamma \frac{dx}{dt} + \kappa x(t) = F_{\mathrm{th}}(t).$$

Three distinct calibration routes extract $\kappa$:

### 1. Equipartition theorem (thermal position variance)
In thermal equilibrium, the Boltzmann distribution $P(x) \propto \exp[-\kappa x^2 / (2 k_B T)]$ assigns $\frac{1}{2}k_B T$ of mean potential energy to each quadratic degree of freedom:

$$\frac{1}{2}\kappa \langle x^2 \rangle = \frac{1}{2} k_B T \implies \kappa_{\mathrm{eq}} = \frac{k_B T}{\langle x^2 \rangle}.$$

Equipartition requires **no knowledge of viscosity $\eta$ or bead radius $a$**, making it robust to sphere-size uncertainty—yet it requires accurate position-detector calibration (volts to nm) and is **biased high** whenever finite camera exposure time or electronic low-pass filtering averages out high-frequency motion (shrinking measured $\langle x^2 \rangle$), or **biased low** by low-frequency mechanical stage drift (inflating $\langle x^2 \rangle$).

### 2. Viscous Stokes drag calibration
Translating the fluid stage past the trapped bead at steady velocity $v$ balances the optical restoring force against Stokes drag:

$$\kappa x_{\mathrm{eq}} = \gamma v = 6\pi\eta a v \implies \kappa_{\mathrm{drag}} = \frac{6\pi\eta a v}{x_{\mathrm{eq}}}.$$

Near a coverslip surface at center-to-wall height $h$, hydrodynamic wall coupling increases effective drag according to **Faxén's law**:

$$\gamma_{\parallel}(h) = \frac{6\pi\eta a}{1 - \frac{9}{16}(a/h) + \frac{1}{8}(a/h)^3 - \frac{45}{256}(a/h)^4 - \frac{1}{16}(a/h)^5}.$$

Ignoring Faxén's correction when $h = 2a$ underestimates $\gamma$—and therefore $\kappa$—by roughly $28\%$!

### 3. Power spectral density (Lorentzian corner frequency)
Fourier-transforming the overdamped Langevin equation gives $(-i 2\pi f \gamma + \kappa)\tilde{x}(f) = \tilde{F}_{\mathrm{th}}(f)$, yielding the one-sided thermal **Lorentzian power spectral density**:

$$S_x(f) = \frac{k_B T}{\pi^2 \gamma (f^2 + f_c^2)}, \qquad f_c = \frac{\kappa}{2\pi \gamma} = \frac{\kappa}{12\pi^2 \eta a}.$$

Below the **corner frequency** $f_c$, the spectrum is a flat white-noise plateau (harmonic confinement suppresses slow wandering); above $f_c$, it rolls off as $1/f^2$ (free Brownian diffusion over short times). Fitting $f_c$ from a quadrant photodiode (QPD) spectrum requires **no voltage-to-position calibration factor** at all! Even better: combining the $f_c$ fit (which needs $\gamma$ but not detector sensitivity $\beta$) with the plateau height $S_0 = k_B T / (\pi^2 \gamma f_c^2)$ calibrates *both* $\kappa$ and the QPD sensitivity $\beta$ (nm/V) simultaneously!

## Fully worked example

A synthetic polystyrene microsphere of radius $a = 0.500\,\mu\text{m} = 5.00\times 10^{-7}\text{ m}$ is trapped far from the coverslip ($h \gg a$) in water of viscosity $\eta = 1.00\times 10^{-3}\text{ Pa}\cdot\text{s}$ at $T = 300\text{ K}$ ($k_B T = 4.142\times 10^{-21}\text{ J} = 4.142\text{ pN}\cdot\text{nm}$).
1. **Stokes drag coefficient:**
   $$\gamma = 6\pi\eta a = 6\pi(1.00\times 10^{-3}\text{ Pa}\cdot\text{s})(5.00\times 10^{-7}\text{ m}) = 9.425\times 10^{-9}\text{ N}\cdot\text{s/m}.$$
2. **Power-spectrum corner frequency calibration:** A QPD Lorentzian fit measures $f_c = 800\text{ Hz}$. Therefore:
   $$\kappa = 2\pi\gamma f_c = 2\pi(9.425\times 10^{-9}\text{ N}\cdot\text{s/m})(800\text{ s}^{-1}) = 4.737\times 10^{-5}\text{ N/m}\ (47.37\text{ pN}/\mu\text{m}).$$
3. **Cross-check via equipartition thermal RMS amplitude:**
   $$\langle x^2 \rangle = \frac{k_B T}{\kappa} = \frac{4.142\times 10^{-21}\text{ J}}{4.737\times 10^{-5}\text{ N/m}} = 8.743\times 10^{-17}\text{ m}^2 \implies x_{\mathrm{rms}} = \sqrt{\langle x^2 \rangle} = 9.35\times 10^{-9}\text{ m} = 9.35\text{ nm}.$$
4. **Cross-check via steady drag deflection:** Flowing water at $v = 100\,\mu\text{m/s} = 1.00\times 10^{-4}\text{ m/s}$ exerts $F_{\mathrm{drag}} = \gamma v = 9.425\times 10^{-13}\text{ N} = 0.9425\text{ pN}$, displacing the bead by
   $$x_{\mathrm{eq}} = \frac{F_{\mathrm{drag}}}{\kappa} = \frac{9.425\times 10^{-13}\text{ N}}{4.737\times 10^{-5}\text{ N/m}} = 1.990\times 10^{-8}\text{ m} = 19.9\text{ nm}.$$
   If instead the bead sat at $h = 1.00\,\mu\text{m}$ ($a/h = 0.50$) above the coverslip, the leading Faxén factor $1 - \frac{9}{16}(0.50) + \frac{1}{8}(0.125) - \frac{45}{256}(0.0625) - \frac{1}{16}(0.03125) = 0.7214$ increases true drag by $1/0.7214 = 1.386\times$, demonstrating why bulk-viscosity formulas fail severely close to glass walls.

## Regimes and model breakdown

The harmonic-spring model breaks down for displacements comparable to the beam waist or bead radius ($x \gtrsim 0.5\,a$), where the restoring force saturates and drops past the maximum escape force. Furthermore, local laser absorption heats water (about $8$–$15\text{ K/W}$ at $1064\text{ nm}$), reducing viscosity $\eta(T)$ by $\sim 2\%/\text{K}$ and systematically shifting drag/Lorentzian stiffness unless temperature is corrected. Finally, finite sampling frequency $f_s$ introduces aliasing in the power spectrum that must be modeled explicitly rather than ignored. All trapping powers and bead calculations here are synthetic educational models and do not authorize physical high-power infrared laser trapping or biological manipulation.
