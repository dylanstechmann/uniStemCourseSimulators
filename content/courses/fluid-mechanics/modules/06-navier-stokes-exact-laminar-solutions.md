# Differential Continuity, Navier-Stokes Equations, and Exact Unidirectional Solutions

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CFD solver certification or medical microfluidic claims.

## 1. Differential Continuity and Incompressible Navier–Stokes Equations

Shrinking a control volume to an infinitesimal point yields local differential conservation equations. Mass conservation is expressed by the continuity equation:
$$\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{V}) = 0.$$
For incompressible fluids ($D\rho/Dt = 0$), density drops out even in unsteady flow, leaving the divergence-free kinematic constraint $\nabla \cdot \mathbf{V} = 0$.

For a Newtonian fluid of constant density $\rho$ and constant dynamic viscosity $\mu$, substituting the linear viscous stress tensor $\boldsymbol{\sigma} = -p\mathbf{I} + 2\mu\mathbf{S}$ into Cauchy's differential momentum equation yields the **incompressible Navier–Stokes equations**:
$$\rho\left(\frac{\partial \mathbf{V}}{\partial t} + (\mathbf{V}\cdot\nabla)\mathbf{V}\right) = -\nabla p + \rho\mathbf{g} + \mu \nabla^2 \mathbf{V}.$$
The nonlinear convective acceleration $(\mathbf{V}\cdot\nabla)\mathbf{V}$ prevents general closed-form solutions, yet in steady, fully developed, unidirectional parallel flows ($\mathbf{V} = u(y)\hat{\mathbf{i}}$ or $u(r)\hat{\mathbf{x}}$), convective acceleration vanishes identically ($u\,\partial u/\partial x = 0$), turning the PDE into an exact linear ODE.

## 2. Generalized Planar Couette–Poiseuille Flow

Consider steady, fully developed laminar flow between infinite horizontal parallel plates separated by $h$ ($y \in [0, h]$), where the lower plate is fixed ($u(0) = 0$), the upper plate moves at $u(h) = U$, and a constant streamwise pressure gradient $dp/dx$ acts along $x$. Because $v = w = 0$ and $\partial/\partial x = 0$ for velocity, the $x$-momentum equation simplifies to $\mu\,d^2 u/dy^2 = dp/dx$. Integrating twice with no-slip walls yields the exact superposition of linear Couette shear and parabolic Poiseuille flow:
$$u(y) = U\frac{y}{h} + \frac{1}{2\mu}\frac{dp}{dx}\left(y^2 - h y\right), \qquad Q = W\left(\frac{U h}{2} - \frac{h^3}{12\mu}\frac{dp}{dx}\right).$$
Notice the cubic $h^3$ scaling of pressure-driven flux and the potential for flow reversal near $y = 0$ under strong adverse pressure gradients ($dp/dx > 0$).

## 3. Hagen–Poiseuille Flow in Circular Pipes

In cylindrical coordinates $(r, \theta, x)$ for steady, axisymmetric, fully developed laminar flow inside a horizontal tube of radius $R = D/2$ under constant pressure drop $\Delta p / L = -dp/dx > 0$, integrating $\frac{\mu}{r}\frac{d}{dr}(r\frac{du}{dr}) = -\frac{\Delta p}{L}$ with centerline regularity and wall no-slip gives the parabolic profile and **Hagen–Poiseuille law**:
$$u(r) = u_{\max}\left(1 - \frac{r^2}{R^2}\right), \qquad Q = \frac{\pi R^4 \Delta p}{8\mu L} = \frac{\pi D^4 \Delta p}{128\mu L}, \qquad \tau_w = \frac{\Delta p\,D}{4L}.$$
Because $Q \propto D^4$, halving pipe diameter at fixed $Q$ raises laminar pressure drop by a factor of $16$. This exact laminar state remains stable only while $\mathrm{Re}_D = \rho \bar{V} D / \mu < 2300$.

## 4. First-Principles Derivation

### A. From Cauchy's Momentum Balance to Incompressible Navier–Stokes

Applying linear momentum conservation to an infinitesimal material volume $d\forall$ with surface traction $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$ and invoking the Gauss divergence theorem on $\oint \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}\,dA = \int (\nabla\cdot\boldsymbol{\sigma})\,d\forall$ yields Cauchy's universal continuum momentum equation (valid for *any* fluid or solid):
$$\rho\frac{Du_i}{Dt} = \frac{\partial \sigma_{ij}}{\partial x_j} + \rho g_i.$$
Angular momentum conservation on the infinitesimal element requires symmetry of the Cauchy stress tensor ($\sigma_{ij} = \sigma_{ji}$). For an isotropic Newtonian fluid, the deviatoric viscous stress tensor $\tau_{ij} = \sigma_{ij} + p\,\delta_{ij}$ is a linear, frame-indifferent function of the symmetric strain-rate tensor $S_{ij} = \frac{1}{2}(\partial_j u_i + \partial_i u_j)$:
$$\sigma_{ij} = -p\,\delta_{ij} + 2\mu S_{ij} + \lambda(\partial_k u_k)\,\delta_{ij},$$
where $\lambda$ is the second viscosity coefficient (Stokes' hypothesis sets $\lambda = -\frac{2}{3}\mu$). For an incompressible constant-$\mu$ fluid, continuity sets $\partial_k u_k = 0$, eliminating $\lambda$ entirely. Taking the divergence of $\sigma_{ij}$:
$$\frac{\partial \sigma_{ij}}{\partial x_j} = -\frac{\partial p}{\partial x_i} + \mu\frac{\partial}{\partial x_j}\!\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right) = -\frac{\partial p}{\partial x_i} + \mu\frac{\partial^2 u_i}{\partial x_j \partial x_j} + \mu\frac{\partial}{\partial x_i}\!\underbrace{\left(\frac{\partial u_j}{\partial x_j}\right)}_{=0}.$$
Substituting back into Cauchy's equation proves the incompressible Navier–Stokes equation:
$$\rho\left(\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right) = -\nabla p + \rho\mathbf{g} + \mu\nabla^2\mathbf{u}.$$

### B. Couette–Poiseuille Reversal Threshold and Hagen–Poiseuille Cylindrical Proof

In planar Couette–Poiseuille flow, define dimensionless wall distance $\eta = y/h \in [0, 1]$ and dimensionless favorable pressure-gradient parameter $P^* = -\frac{h^2}{2\mu U}\frac{dp}{dx}$. The exact profile collapses to:
$$\frac{u(\eta)}{U} = \eta + P^*\,\eta(1 - \eta), \qquad \frac{1}{U}\frac{du}{d\eta} = 1 + P^*(1 - 2\eta).$$
Setting $du/d\eta = 0$ locates the zero-shear velocity extremum at $\eta^* = \frac{1}{2} + \frac{1}{2P^*}$ (inside the channel whenever $|P^*| \ge 1$). Evaluating wall shear at the stationary lower plate ($\eta = 0$) gives $\tau_w(0) = \frac{\mu U}{h}(1 + P^*)$. Thus **incipient backflow** occurs at the exact adverse gradient threshold $P^* = -1$, i.e. $\frac{dp}{dx} = +\frac{2\mu U}{h^2}$; integrating $u(\eta)$ over $\eta \in [0, 1]$ yields $\frac{Q}{W U h} = \frac{1}{2} + \frac{P^*}{6}$, proving that net volumetric flux reverses sign ($Q < 0$) once $P^* < -3$ ($\frac{dp}{dx} > \frac{6\mu U}{h^2}$).

In a circular pipe ($u_r = u_\theta = 0$, $u_x = u(r)$), radial momentum gives $\partial p/\partial r = 0$, so $dp/dx = -\Delta p / L$ is constant. Integrating $\frac{d}{dr}(r\frac{du}{dr}) = -\frac{\Delta p}{\mu L}r$ twice gives:
$$u(r) = -\frac{\Delta p}{4\mu L}r^2 + C_1\ln r + C_2.$$
Boundedness at the centerline ($r = 0$) enforces $C_1 = 0$, and no-slip $u(R) = 0$ sets $C_2 = \frac{\Delta p\,R^2}{4\mu L}$, proving $u(r) = \frac{\Delta p\,R^2}{4\mu L}(1 - r^2/R^2)$. Integrating over the cross section:
$$Q = \int_0^R u(r)\,2\pi r\,dr = \frac{2\pi \Delta p\,R^2}{4\mu L}\int_0^R \left(r - \frac{r^3}{R^2}\right)dr = \frac{\pi \Delta p\,R^4}{8\mu L}, \qquad \bar{V} = \frac{Q}{\pi R^2} = \frac{u_{\max}}{2}.$$

### C. Stokes' First Problem (Impulsively Started Plate) and Viscous Diffusion Scaling

Consider a semi-infinite fluid ($y > 0$) initially at rest above an infinite flat plate at $y = 0$. At $t = 0^+$, the plate accelerates impulsively to constant velocity $U$ with zero pressure gradient ($\nabla p = \mathbf{0}$). Because $v = w = 0$ and $\partial u/\partial x = 0$, continuity holds automatically and convective acceleration vanishes identically, reducing Navier–Stokes to the 1D linear momentum diffusion PDE:
$$\frac{\partial u}{\partial t} = \nu \frac{\partial^2 u}{\partial y^2}, \qquad u(y, 0) = 0, \quad u(0, t > 0) = U, \quad u(\infty, t) = 0.$$
Because the problem has no geometric length scale, dimensional analysis requires $u/U = f(\eta)$ with Boltzmann similarity variable $\eta = \frac{y}{2\sqrt{\nu t}}$. Using $\frac{\partial \eta}{\partial t} = -\frac{\eta}{2t}$ and $\frac{\partial \eta}{\partial y} = \frac{1}{2\sqrt{\nu t}}$, the PDE collapses into an exact linear ODE:
$$f''(\eta) + 2\eta f'(\eta) = 0, \qquad f(0) = 1, \quad f(\infty) = 0.$$
Integrating once gives $f'(\eta) = C_1 e^{-\eta^2}$; integrating from $0$ to $\eta$ and using $\int_0^\infty e^{-\xi^2}\,d\xi = \frac{\sqrt{\pi}}{2}$ yields $C_1 = -\frac{2}{\sqrt{\pi}}$ and the complementary error-function solution:
$$\frac{u(y, t)}{U} = 1 - \frac{2}{\sqrt{\pi}}\int_0^{\eta} e^{-\xi^2}\,d\xi = \operatorname{erfc}\!\left(\frac{y}{2\sqrt{\nu t}}\right).$$
Defining diffusion thickness $\delta_{99}(t)$ where $u/U = 0.01$ ($\operatorname{erfc}(1.821) = 0.01$) proves the fundamental viscous penetration scaling $\delta_{99}(t) \approx 3.64\sqrt{\nu t}$, while wall shear stress decays inversely with $\sqrt{t}$:
$$\tau_w(t) = -\mu\left.\frac{\partial u}{\partial y}\right|_{y=0} = -\frac{\mu U}{2\sqrt{\nu t}}\,f'(0) = \frac{\mu U}{\sqrt{\pi \nu t}}.$$

## 5. Quantitative Scaling & Regime Comparison

| Exact Laminar Navier–Stokes Solution | Active Terms Retained | Velocity / Flux Scaling | Key Dimensionless Threshold |
| --- | --- | --- | --- |
| Planar Couette flow ($dp/dx = 0$) | $\mu\,d^2 u/dy^2 = 0$ | $u \propto y/h$; $Q = WUh/2$ | Transition at $\mathrm{Re}_h = Uh/\nu \approx 1500$ |
| Planar Couette–Poiseuille | $\mu\,d^2 u/dy^2 = dp/dx$ | $u = U\{\eta + P^*\eta(1-\eta)\}$ | Wall reversal $P^* < -1$; net reversal $P^* < -3$ |
| Hagen–Poiseuille circular pipe | $\frac{\mu}{r}\frac{d}{dr}(r\frac{du}{dr}) = dp/dx$ | $Q = \frac{\pi \Delta p R^4}{8\mu L}$; $\bar{V} = u_{\max}/2$ | Laminar valid for $\mathrm{Re}_D < 2300$, $x > 0.06\,\mathrm{Re}_D D$ |
| Stokes' first problem (impulsive plate) | $\partial u/\partial t = \nu\,\partial^2 u/\partial y^2$ | $\delta \sim \sqrt{\nu t}$; $\tau_w = \mu U / \sqrt{\pi\nu t}$ | Singular $\tau_w \to \infty$ as $t \to 0^+$ (finite startup time) |
| Stokes' second problem (oscillating plate) | $\partial u/\partial t = \nu\,\partial^2 u/\partial y^2$ | Penetration depth $\delta_s \sim \sqrt{2\nu/\omega}$ | High-frequency oscillation stays trapped near wall |

## 6. Worked Example: Synthetic Hagen–Poiseuille Tube Pressure Drop

Consider synthetic oil ($\mu = 0.0200\text{ Pa}\cdot\text{s}$, $\rho = 880\text{ kg/m}^3$) flowing steadily at $Q = 2.00 \times 10^{-5}\text{ m}^3/\text{s}$ through a $D = 10.0\text{ mm}$, $L = 2.00\text{ m}$ horizontal tube:
1. **Mean velocity and Reynolds check:** $\bar{V} = \frac{4Q}{\pi D^2} = \frac{4 \times 2.00 \times 10^{-5}}{\pi(0.010)^2} = 0.2546\text{ m/s}$, so $\mathrm{Re}_D = \frac{880 \times 0.2546 \times 0.010}{0.0200} = 112.0 < 2300$ (strictly laminar) and entrance length $L_e \approx 0.06(112)(0.010) = 0.067\text{ m} \ll L$.
2. **Pressure drop:**
   $$\Delta p = \frac{128\mu L Q}{\pi D^4} = \frac{128 \times 0.0200 \times 2.00 \times 2.00 \times 10^{-5}}{\pi (0.010)^4} = 3259.5\text{ Pa}.$$
3. **Wall shear stress:** $\tau_w = \frac{3259.5 \times 0.010}{4 \times 2.00} = 4.074\text{ Pa}$.

## 7. Model Breakdown & Experimental Confounders

1. **Entrance-region developing boundary layer:** For short capillaries ($L \lesssim 0.06\,\mathrm{Re}_D D$), convective acceleration of the core from a flat inlet profile to a parabola adds an extra kinetic pressure drop ($\Delta p_{\text{ent}} \approx 1.1\rho\bar{V}^2$) above Hagen–Poiseuille, inflating apparent viscosity if uncorrected.
2. **Quartic radius-measurement sensitivity ($D^4$):** Because $Q \propto D^4$, a $2\%$ uncertainty or fouling film inside a micro-tube shifts inferred $\Delta p$ by $8\%$—making diameter metrology the dominant experimental error source in capillary viscometry.
3. **Subcritical transition to turbulence:** Although linear stability theory predicts Hagen–Poiseuille flow is stable to infinitesimal perturbations at all $\mathrm{Re}_D$, finite inlet disturbances trigger turbulent puffs near $\mathrm{Re}_D \approx 2000\text{–}2300$, abruptly destroying the linear $Q \propto \Delta p$ relation.
4. **Non-Newtonian shear-thinning and viscous heating:** Polymer melts and suspensions flatten the parabolic centerline into a blunt plug profile, while viscous heating lowers near-wall viscosity in high-shear bearings.

All flows and calculations here are synthetic instructional models and provide no CFD solver certification, pressure-piping approval, or clinical microfluidic/hemodynamic guidance.
