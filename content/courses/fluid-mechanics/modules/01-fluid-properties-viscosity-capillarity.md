# Fluid Continuum Properties, Viscosity, Rheology, and Surface Tension

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational pipeline, pressure-vessel, or clinical claims.

## 1. The Continuum Hypothesis and Fluid State Variables

A fluid is a substance that deforms continuously under an applied shear stress, regardless of how small that shear stress may be. Rather than tracking individual molecular collisions, engineering fluid mechanics treats density $\rho(\mathbf{x}, t)$, velocity $\mathbf{V}(\mathbf{x}, t)$, and pressure $p(\mathbf{x}, t)$ as smooth fields defined over fluid parcels large enough to contain many molecules yet small compared with the macroscopic apparatus length scale $L$.

This continuum approximation holds when the Knudsen number,
$$\text{Kn} = \frac{\lambda_{\text{mfp}}}{L},$$
satisfies $\text{Kn} \ll 0.01$, where $\lambda_{\text{mfp}}$ is the molecular mean free path. For atmospheric air ($\lambda_{\text{mfp}} \approx 68\text{ nm}$) flowing through a $10\text{ mm}$ duct, $\text{Kn} \approx 6.8 \times 10^{-6}$, confirming continuum validity; only in high-altitude rarefied gas dynamics or sub-micrometer gas channels does slip-flow modeling become necessary. Fluid density $\rho = m/\forall$ and specific weight $\gamma = \rho g$ quantify inertia and gravitational loading, while bulk compressibility $K = \rho (\partial p / \partial \rho)_T$ defines how strongly pressure changes compress the medium. Whenever local static pressure falls below the liquid vapor pressure $p_v(T)$, vapor bubbles nucleate in a process called cavitation.

## 2. Newtonian Viscosity, Rheology, and Temperature Scaling

When a Newtonian fluid fills a narrow gap of thickness $h$ between a stationary lower wall and a plate translating steadily at speed $U$ with negligible streamwise pressure gradient, the no-slip boundary condition enforces $u(0) = 0$ and $u(h) = U$, yielding a linear velocity profile $u(y) = U y / h$ and uniform shear strain rate $\dot{\gamma} = du/dy = U/h$. Newton's law of viscosity relates shear stress $\tau$ linearly to strain rate:
$$\tau = \mu \frac{du}{dy} = \mu \dot{\gamma},$$
where $\mu$ is dynamic viscosity ($\text{Pa}\cdot\text{s} = \text{N}\cdot\text{s}/\text{m}^2$) and $\nu = \mu / \rho$ is kinematic viscosity ($\text{m}^2/\text{s}$). In a concentric-cylinder viscometer of inner radius $R$, radial gap $\delta \ll R$, wetted length $L$, and angular speed $\Omega$, the resisting torque is $T = \tau (2\pi R L) R \approx 2\pi \mu \Omega R^3 L / \delta$.

Temperature changes affect liquid and gas viscosities oppositely because their momentum-transport mechanisms differ. In liquids, cohesive intermolecular barriers dominate, so viscosity drops sharply with heating according to an Arrhenius/Andrade exponential trend $\mu(T) \approx A \exp(B/T)$. In dilute gases, thermal agitation drives molecular momentum exchange across streamlines, so viscosity rises with temperature following kinetic theory ($\mu \propto T^{1/2}$) and Sutherland's correlation:
$$\mu(T) = \mu_0 \left(\frac{T}{T_0}\right)^{3/2} \frac{T_0 + S}{T + S}.$$

Non-Newtonian fluids depart from constant $\mu$. Under the Ostwald–de Waele power-law model,
$$\tau = K \dot{\gamma}^n, \qquad \eta_{\text{app}}(\dot{\gamma}) = \frac{\tau}{\dot{\gamma}} = K \dot{\gamma}^{n-1},$$
fluids with $n < 1$ are shear-thinning (pseudoplastic, apparent viscosity decreases as $\dot{\gamma}$ rises), $n > 1$ are shear-thickening (dilatant), and $n = 1$ recovers Newtonian behavior with $K = \mu$. Bingham plastics sustain a finite yield stress $\tau_y$ before flowing according to $\tau = \tau_y + \mu_p \dot{\gamma}$ for $|\tau| > \tau_y$.

## 3. Surface Tension, Young–Laplace Jump, and Capillary Rise

At a liquid–gas or immiscible liquid–liquid interface, imbalanced cohesive forces create surface energy per unit area $\sigma$ ($\text{N/m} = \text{J/m}^2$). Force equilibrium across a curved interface with principal radii of curvature $R_1$ and $R_2$ gives the Young–Laplace pressure jump across the concave side:
$$\Delta p = p_{\text{in}} - p_{\text{out}} = \sigma \left(\frac{1}{R_1} + \frac{1}{R_2}\right).$$
For a spherical droplet of diameter $D = 2R$, $\Delta p = 4\sigma / D$; for a soap bubble with two free liquid–air surfaces, $\Delta p = 8\sigma / D$.

Inside a clean cylindrical tube of diameter $D$ dipped in a liquid of contact angle $\theta$, vertical equilibrium between the upward meniscus surface-tension ring force $\pi D \sigma \cos\theta$ and the weight of the lifted liquid column $\rho g (\pi D^2 / 4) h$ produces Jurin's capillary rise formula:
$$h = \frac{4\sigma \cos\theta}{\rho g D}.$$
Wetting liquids ($\theta < 90^\circ$) rise ($h > 0$), whereas non-wetting liquids such as mercury on glass ($\theta > 90^\circ$) experience capillary depression ($h < 0$).

## 4. Worked Example: Synthetic Couette Shear and Capillary Rise

Consider a synthetic lubricating oil ($\mu = 0.0400\text{ Pa}\cdot\text{s}$) sheared inside a $h = 1.20\text{ mm}$ planar bearing gap under a moving slider at $U = 1.80\text{ m/s}$:
1. **Shear strain rate:** $\dot{\gamma} = \frac{U}{h} = \frac{1.80}{1.20 \times 10^{-3}} = 1500\text{ s}^{-1}$.
2. **Wall shear stress:** $\tau = \mu \dot{\gamma} = 0.0400 \times 1500 = 60.0\text{ Pa}$.

Separately, evaluate the capillary rise of synthetic water ($\sigma = 0.0728\text{ N/m}$, $\rho = 998\text{ kg/m}^3$, $\theta = 0^\circ$, $g = 9.81\text{ m/s}^2$) in a vertical tube of diameter $D = 2.00\text{ mm}$:
$$h = \frac{4 \times 0.0728 \times \cos(0^\circ)}{998 \times 9.81 \times 2.00 \times 10^{-3}} = \frac{0.2912}{19.5808} = 0.01487\text{ m} = 14.87\text{ mm}.$$

## 5. Model Assumptions and Scope Boundaries

Linear Couette shear requires steady, laminar, isothermal flow with zero streamwise pressure gradient and negligible viscous heating. Jurin's formula assumes a cylindrical meniscus of constant curvature ($D$ much smaller than the capillary length $\sqrt{\sigma / (\rho g)}$) and static equilibrium free of contact-angle hysteresis. All fluid properties and examples here are synthetic instructional models and provide no hardware certification, lubricant qualification, or clinical diagnostic guidance.
