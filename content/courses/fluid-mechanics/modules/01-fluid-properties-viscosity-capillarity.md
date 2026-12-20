# Fluid Continuum Properties, Viscosity, Rheology, and Surface Tension

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational pipeline, pressure-vessel, or clinical claims.

## 1. The Continuum Hypothesis and Fluid State Variables

A fluid deforms continuously under any applied shear stress. Engineering fluid mechanics replaces discrete molecular collisions with smooth continuum fields—density $\rho(\mathbf{x}, t)$, velocity $\mathbf{V}(\mathbf{x}, t)$, and pressure $p(\mathbf{x}, t)$—whenever the Knudsen number $\mathrm{Kn} = \lambda_{\text{mfp}} / L \ll 0.01$. For atmospheric air ($\lambda_{\text{mfp}} \approx 68\text{ nm}$) in a $10\text{ mm}$ duct, $\mathrm{Kn} \approx 6.8 \times 10^{-6}$, confirming continuum validity. Specific weight $\gamma = \rho g$ quantifies gravitational loading, bulk modulus $K_T = \rho(\partial p / \partial \rho)_T$ measures compressibility, and cavitation nucleates whenever local static pressure drops below vapor pressure $p_v(T)$.

## 2. Newtonian Viscosity, Rheology, and Temperature Scaling

In planar Couette shear between a fixed lower wall and a plate moving steadily at speed $U$ across gap $h$ with zero pressure gradient, the no-slip condition yields a linear profile $u(y) = U y / h$ and shear stress
$$\tau = \mu \frac{du}{dy} = \mu \dot{\gamma},$$
where $\mu$ is dynamic viscosity ($\text{Pa}\cdot\text{s}$) and $\nu = \mu / \rho$ is kinematic viscosity ($\text{m}^2/\text{s}$), the diffusivity of momentum.

Liquid and gas viscosities respond oppositely to temperature. In liquids, intermolecular cohesion weakens upon heating ($\mu(T) \approx A \exp(B/T)$); in dilute gases, faster molecular momentum exchange increases viscosity following Sutherland's correlation:
$$\mu(T) = \mu_0 \left(\frac{T}{T_0}\right)^{3/2} \frac{T_0 + S}{T + S}.$$
Under the Ostwald–de Waele power-law model $\tau = K \dot{\gamma}^n$ ($\eta_{\text{app}} = K \dot{\gamma}^{n-1}$), $n < 1$ is shear-thinning (pseudoplastic), $n > 1$ is shear-thickening (dilatant), and $n = 1$ recovers Newtonian flow; Bingham plastics require $|\tau| > \tau_y$ before flowing via $\tau = \tau_y + \mu_p \dot{\gamma}$.

## 3. Surface Tension, Young–Laplace Jump, and Capillary Rise

At a liquid–gas interface of surface energy $\sigma$ ($\text{N/m}$), principal curvature radii $R_1$ and $R_2$ sustain a Young–Laplace pressure jump $\Delta p = \sigma(1/R_1 + 1/R_2)$ across the concave side ($4\sigma / D$ for a droplet, $8\sigma / D$ for a two-sided bubble). In a clean tube of diameter $D$ with contact angle $\theta$, meniscus force $\pi D\sigma\cos\theta$ balances column weight $\rho g (\pi D^2/4) h$ to give Jurin's capillary rise $h = 4\sigma\cos\theta / (\rho g D)$ ($h > 0$ for wetting $\theta < 90^\circ$, $h < 0$ for non-wetting $\theta > 90^\circ$).

## 4. First-Principles Derivation

### A. Kinetic-Theory Knudsen Criterion and Macroscopic Coupling

In a dilute hard-sphere gas of molecular diameter $d_m$ and number density $n = p / (k_B T)$, elementary kinetic theory yields a mean free path
$$\lambda_{\text{mfp}} = \frac{1}{\sqrt{2}\,\pi n d_m^2},$$
while momentum exchange across shear layers yields dynamic viscosity $\mu \approx \frac{1}{2}\rho \bar{c}\,\lambda_{\text{mfp}}$, where mean molecular speed is $\bar{c} = \sqrt{8 R T / \pi}$. Using the acoustic speed $a = \sqrt{\gamma R T}$ to eliminate $\bar{c}$, we obtain $\nu = \mu/\rho \approx \sqrt{\frac{2}{\pi\gamma}}\,a\,\lambda_{\text{mfp}}$. Dividing by $U L$ links the microscopic Knudsen number directly to the macroscopic Mach number $\mathrm{Ma} = U/a$ and Reynolds number $\mathrm{Re} = UL/\nu$:
$$\mathrm{Kn} = \frac{\lambda_{\text{mfp}}}{L} \approx \sqrt{\frac{\pi\gamma}{2}}\,\frac{\mathrm{Ma}}{\mathrm{Re}}.$$
Continuum averaging over a sampling volume of edge $\ell$ requires strict scale separation $\lambda_{\text{mfp}} \ll \ell \ll L$ so statistical density fluctuations ($\propto N^{-1/2}$) vanish before macroscopic gradients vary across $\ell$. At $\mathrm{Kn} > 0.01$, Maxwell velocity slip $u_{\text{wall}} \approx \lambda_{\text{mfp}}(\partial u/\partial y)_w$ invalidates no-slip wall boundaries.

### B. Exact Concentric-Cylinder Rotational Viscometer Torque Integral

Consider steady, axisymmetric, purely azimuthal laminar flow $v_\theta(r)$ of a Newtonian fluid in the annular gap $R_1 \le r \le R_2$ between an inner cylinder rotating at angular speed $\Omega$ ($v_\theta(R_1) = \Omega R_1$) and a stationary outer cup ($v_\theta(R_2) = 0$) of wetted length $L$, neglecting end effects. An angular-momentum balance on a cylindrical shell of radius $r$ and thickness $dr$ requires the transmitted torque $T(r) = (2\pi r L)\,r\,\tau_{r\theta}$ to be radially constant:
$$\frac{d}{dr}\!\left(r^2 \tau_{r\theta}\right) = 0 \implies \tau_{r\theta}(r) = \frac{T}{2\pi L r^2}.$$
In cylindrical coordinates, rigid-body rotation ($v_\theta \propto r$) produces zero shear deformation, so the Newtonian constitutive stress depends on the radial gradient of angular speed $\omega(r) = v_\theta / r$:
$$\tau_{r\theta} = -\mu r \frac{d}{dr}\!\left(\frac{v_\theta}{r}\right).$$
Equating both expressions for $\tau_{r\theta}$ yields a separable first-order ODE for $\omega(r) = v_\theta(r)/r$:
$$\frac{d\omega}{dr} = -\frac{T}{2\pi \mu L r^3}.$$
Integrating from $r = R_1$ ($\omega = \Omega$) to $r = R_2$ ($\omega = 0$) gives:
$$0 - \Omega = -\frac{T}{2\pi \mu L}\int_{R_1}^{R_2} r^{-3}\,dr = -\frac{T}{4\pi \mu L}\left(\frac{1}{R_1^2} - \frac{1}{R_2^2}\right) = -\frac{T(R_2^2 - R_1^2)}{4\pi \mu L R_1^2 R_2^2}.$$
Solving for the exact resisting shaft torque $T$ produces the Margules viscometer identity:
$$T = \frac{4\pi \mu \Omega L R_1^2 R_2^2}{R_2^2 - R_1^2}.$$
Writing $R_2 = R_1 + \delta$ with relative gap ratio $\epsilon = \delta / R_1 \ll 1$, we expand $R_2^2 = R_1^2(1 + 2\epsilon + \epsilon^2)$ and $R_2^2 - R_1^2 = 2 R_1^2 \epsilon(1 + \epsilon/2)$:
$$T = \frac{2\pi \mu \Omega L R_1^3}{\delta}\,\frac{1 + 2\epsilon + \epsilon^2}{1 + \epsilon/2} = \frac{2\pi \mu \Omega L R_1^3}{\delta}\left(1 + \frac{3}{2}\epsilon + O(\epsilon^2)\right).$$
This proves both the textbook narrow-gap Couette limit $T_{\text{thin}} = 2\pi\mu \Omega R_1^3 L / \delta$ and its leading curvature bias: even a seemingly modest $10\%$ gap ratio ($\epsilon = 0.10$) underestimates true torque by approximately $15\%$ if the narrow-gap planar approximation is used uncritically.

### C. Virtual-Work Proof of Young–Laplace Jump and Capillary-Length Bounds

Consider an infinitesimal doubly curved interfacial patch with orthogonal principal arc lengths $ds_1 = R_1\,d\theta_1$ and $ds_2 = R_2\,d\theta_2$ and initial area $dA = ds_1\,ds_2$. Displacing the interface normally outward toward the convex side by an infinitesimal distance $\delta n$ sweeps volume $\delta \forall = dA\,\delta n$ while stretching each arc length to $ds_1' = (R_1 + \delta n)\,d\theta_1 = ds_1(1 + \delta n / R_1)$ and $ds_2' = ds_2(1 + \delta n / R_2)$. To first order in $\delta n$, the surface area change is:
$$\delta A = ds_1' ds_2' - ds_1 ds_2 = ds_1 ds_2 \left(\frac{\delta n}{R_1} + \frac{\delta n}{R_2} + O(\delta n^2)\right) = dA\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\delta n.$$
At mechanical equilibrium, virtual pressure work $(p_{\text{in}} - p_{\text{out}})\,\delta\forall$ equals the increase in interfacial free energy $\sigma\,\delta A$:
$$(p_{\text{in}} - p_{\text{out}})\,dA\,\delta n = \sigma\,dA\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\delta n \implies \Delta p = \sigma\left(\frac{1}{R_1} + \frac{1}{R_2}\right).$$
Inside a circular tube of radius $R = D/2$ with static contact angle $\theta$, a spherical cap meniscus has equal principal radii $R_1 = R_2 = R / \cos\theta$, giving hydrostatic suction $\Delta p = 2\sigma\cos\theta / R = 4\sigma\cos\theta / D$ directly beneath the meniscus. Equating this suction to the hydrostatic column weight $\rho g h$ recovers Jurin's height $h = 4\sigma\cos\theta / (\rho g D)$. Comparing hydrostatic pressure variation across the meniscus height ($\sim \rho g R$) to the capillary jump ($\sim \sigma / R$) defines the **Bond number** $\mathrm{Bo} = \rho g R^2 / \sigma = (R / \ell_c)^2$, where $\ell_c = \sqrt{\sigma/(\rho g)}$ is the capillary length ($\approx 2.73\text{ mm}$ for clean water). Spherical-cap Jurin scaling holds accurately only when $\mathrm{Bo} \ll 1$ ($D \ll 2\ell_c$).

## 5. Quantitative Scaling & Regime Comparison

| Regime / Property Model | Dimensionless Criterion | Governing Constitutive / Scaling Law | Practical Failure Threshold |
| --- | --- | --- | --- |
| Continuum no-slip flow | $\mathrm{Kn} < 10^{-3}$ | Smooth fields $\rho, \mathbf{V}, p$; $u_{\text{wall}} = 0$ | Slip error exceeds $1\%$ near $\mathrm{Kn} \approx 10^{-2}$ |
| Slip & transitional gas flow | $10^{-2} \le \mathrm{Kn} \le 10$ | Maxwell wall slip; Boltzmann / DSMC kinetic transport | Continuum Navier–Stokes underpredicts mass flux |
| Newtonian viscous shear | $n = 1$, $\tau_y = 0$ | $\tau = \mu\dot{\gamma}$; exact annulus $T = \frac{4\pi\mu\Omega L R_1^2 R_2^2}{R_2^2 - R_1^2}$ | Viscous heating ($\mathrm{Br} = \mu U^2/(k\Delta T) \gtrsim 0.1$) lowers $\mu$ |
| Power-law / yield-stress fluids | $n \ne 1$ or $\mathrm{Bn} = \tau_y h / (\mu_p U) > 0$ | $\eta_{\text{app}} = K\dot{\gamma}^{n-1}$ or $\tau = \tau_y + \mu_p\dot{\gamma}$ | Unyielded plug core forms where $|\tau| \le \tau_y$ |
| Capillary-dominated meniscus | $\mathrm{Bo} = \rho g R^2 / \sigma \ll 1$ | Spherical cap; Jurin rise $h = 4\sigma\cos\theta / (\rho g D)$ | Gravity flattens meniscus once $R \gtrsim \ell_c$ |

## 6. Worked Example: Synthetic Couette Shear and Capillary Rise

Consider a synthetic lubricating oil ($\mu = 0.0400\text{ Pa}\cdot\text{s}$) sheared inside a $h = 1.20\text{ mm}$ planar bearing gap under a moving slider at $U = 1.80\text{ m/s}$:
1. **Shear strain rate:** $\dot{\gamma} = \frac{U}{h} = \frac{1.80}{1.20 \times 10^{-3}} = 1500\text{ s}^{-1}$.
2. **Wall shear stress:** $\tau = \mu \dot{\gamma} = 0.0400 \times 1500 = 60.0\text{ Pa}$.

Separately, evaluate the capillary rise of synthetic water ($\sigma = 0.0728\text{ N/m}$, $\rho = 998\text{ kg/m}^3$, $\theta = 0^\circ$, $g = 9.81\text{ m/s}^2$) in a vertical tube of diameter $D = 2.00\text{ mm}$ ($R = 1.00\text{ mm}$, so $\mathrm{Bo} = 998 \times 9.81 \times (1.00 \times 10^{-3})^2 / 0.0728 = 0.134 \ll 1$):
$$h = \frac{4 \times 0.0728 \times \cos(0^\circ)}{998 \times 9.81 \times 2.00 \times 10^{-3}} = \frac{0.2912}{19.5808} = 0.01487\text{ m} = 14.87\text{ mm}.$$

## 7. Model Breakdown & Experimental Confounders

1. **Viscous dissipation (Nahme–Griffith heating):** At high rotational viscometer speeds, mechanical shear heating $\mu\dot{\gamma}^2$ warms the fluid film and exponentially lowers liquid viscosity $\mu(T)$, creating false shear-thinning signatures in a truly Newtonian fluid.
2. **Taylor centrifugal vortices:** When the inner cylinder rotates above a critical Taylor number ($\mathrm{Ta} \gtrsim 1708$), centrifugal instability replaces purely azimuthal Couette flow with toroidal secondary vortices, sharply raising measured shaft torque above the laminar Margules prediction.
3. **End effects and eccentricity in viscometers:** Bottom-disk shear and even small radial shaft misalignment shift apparent torque upward unless guard rings or calibrated end-correction lengths are used.
4. **Surfactant contamination and contact-angle hysteresis:** Trace amphiphilic impurities depress surface tension $\sigma$ by $20\text{–}50\%$, while microscopic glass roughness pins advancing versus receding contact angles ($\theta_A > \theta_R$), causing path-dependent capillary rise heights.

All fluid properties and worked cases here are synthetic instructional models and provide no ASME pressure-piping certification, hardware lubricant qualification, airworthiness clearance, or clinical diagnostic guidance.
