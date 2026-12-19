# Differential Continuity, Navier-Stokes Equations, and Exact Unidirectional Solutions

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CFD solver certification or medical microfluidic claims.

## 1. Differential Continuity and Incompressible Navier–Stokes Equations

Shrinking a control volume to an infinitesimal point yields local differential conservation equations. Mass conservation is expressed by the continuity equation:
$$\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{V}) = 0.$$
For incompressible fluids ($D\rho/Dt = 0$), density drops out even in unsteady flow, leaving the divergence-free kinematic constraint $\nabla \cdot \mathbf{V} = 0$.

For a Newtonian fluid of constant density $\rho$ and constant dynamic viscosity $\mu$, substituting the linear viscous stress tensor $\boldsymbol{\sigma} = -p\mathbf{I} + 2\mu\mathbf{S}$ into Cauchy's differential momentum equation yields the **incompressible Navier–Stokes equations**:
$$\rho\left(\frac{\partial \mathbf{V}}{\partial t} + (\mathbf{V}\cdot\nabla)\mathbf{V}\right) = -\nabla p + \rho\mathbf{g} + \mu \nabla^2 \mathbf{V}.$$
The nonlinear convective acceleration $(\mathbf{V}\cdot\nabla)\mathbf{V}$ prevents general closed-form solutions, yet in steady, fully developed, unidirectional parallel flows ($\mathbf{V} = u(y)\hat{\mathbf{i}}$ or $u(r)\hat{\mathbf{x}}$), convective acceleration vanishes identically ($u\,\partial u/\partial x = 0$), turning the PDE into an exact linear ODE.

## 2. Generalized Planar Couette–Poiseuille Flow

Consider steady, fully developed laminar flow between infinite horizontal parallel plates separated by $h$ ($y \in [0, h]$), where the lower plate is fixed ($u(0) = 0$), the upper plate moves at $u(h) = U$, and a constant streamwise pressure gradient $dp/dx$ acts along $x$. Because $v = w = 0$ and $\partial/\partial x = 0$ for velocity, the $x$-momentum equation simplifies to:
$$\mu \frac{d^2 u}{dy^2} = \frac{dp}{dx}.$$
Integrating twice and enforcing no-slip boundaries gives the exact superposition of linear shear (Couette) and parabolic pressure-driven (Poiseuille) profiles:
$$u(y) = U\frac{y}{h} + \frac{1}{2\mu}\frac{dp}{dx}\left(y^2 - h y\right).$$
Integrating $u(y)$ across $0 \le y \le h$ for plate width $W$ gives the volumetric flow rate:
$$Q = W\left(\frac{U h}{2} - \frac{h^3}{12\mu}\frac{dp}{dx}\right).$$
Notice the cubic $h^3$ scaling of pressure-driven flux and the fact that when $dp/dx > 0$ (adverse pressure gradient opposing plate motion), local shear $du/dy$ can reverse sign near $y = 0$, causing backflow along the stationary wall.

## 3. Hagen–Poiseuille Flow in Circular Pipes

In cylindrical coordinates $(r, \theta, x)$ for steady, axisymmetric, fully developed laminar flow inside a horizontal tube of radius $R = D/2$ under constant pressure drop $\Delta p / L = -dp/dx > 0$, the Navier–Stokes axial equation becomes:
$$\frac{\mu}{r} \frac{d}{dr}\left(r \frac{du}{dr}\right) = -\frac{\Delta p}{L}.$$
Applying symmetry ($du/dr|_{r=0} = 0$) and wall no-slip ($u(R) = 0$) yields the parabolic Poiseuille velocity profile:
$$u(r) = u_{\max}\left(1 - \frac{r^2}{R^2}\right), \qquad u_{\max} = \frac{\Delta p R^2}{4\mu L} = 2 \bar{V}.$$
Integrating $2\pi r u(r)\,dr$ over the cross section produces the **Hagen–Poiseuille law**:
$$Q = \frac{\pi R^4 \Delta p}{8\mu L} = \frac{\pi D^4 \Delta p}{128\mu L}, \qquad \tau_w = -\mu\left.\frac{du}{dr}\right|_{r=R} = \frac{\Delta p\, D}{4 L}.$$
Because flow rate scales with $D^4$, halving pipe diameter at fixed $Q$ raises laminar pressure drop by a factor of $16$. This exact solution remains stable only while the pipe Reynolds number $Re_D = \rho \bar{V} D / \mu < 2300$.

## 4. Worked Example: Synthetic Hagen–Poiseuille Tube Pressure Drop

Consider synthetic oil ($\mu = 0.0200\text{ Pa}\cdot\text{s}$, $\rho = 880\text{ kg/m}^3$) flowing steadily at $Q = 2.00 \times 10^{-5}\text{ m}^3/\text{s}$ through a $D = 10.0\text{ mm}$, $L = 2.00\text{ m}$ horizontal tube:
1. **Mean velocity and Reynolds check:** $\bar{V} = \frac{4Q}{\pi D^2} = \frac{4 \times 2.00 \times 10^{-5}}{\pi(0.010)^2} = 0.2546\text{ m/s}$, so $Re_D = \frac{880 \times 0.2546 \times 0.010}{0.0200} = 112.0 < 2300$ (strictly laminar).
2. **Pressure drop:**
   $$\Delta p = \frac{128\mu L Q}{\pi D^4} = \frac{128 \times 0.0200 \times 2.00 \times 2.00 \times 10^{-5}}{\pi (0.010)^4} = 3259.5\text{ Pa}.$$
3. **Wall shear stress:** $\tau_w = \frac{3259.5 \times 0.010}{4 \times 2.00} = 4.074\text{ Pa}$.

## 5. Model Assumptions and Scope Boundaries

Exact unidirectional solutions require steady, laminar, isothermal, Newtonian, fully developed flow far downstream of the pipe entrance ($x > L_e \approx 0.06\,Re_D D$) and neglect viscous dissipation heating. Non-Newtonian blood or polymer rheology and turbulent eddies invalidate the linear $Q \propto \Delta p$ proportionality.
