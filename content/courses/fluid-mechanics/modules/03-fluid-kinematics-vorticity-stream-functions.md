# Fluid Kinematics, Streamlines, Vorticity, Circulation, and Stream Functions

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CFD solver validation or aerodynamic certification claims.

## 1. Lagrangian vs. Eulerian Acceleration and Flow Visualization

Kinematics describes fluid motion without invoking forces. While the Lagrangian viewpoint tracks individual material particles $\mathbf{x}_p(t)$, fluid mechanics predominantly uses the Eulerian field description $\mathbf{V}(\mathbf{x}, t) = (u, v, w)$. Applying the multivariable chain rule along a fluid particle's trajectory gives the material derivative of any scalar or vector property, producing the total fluid acceleration:
$$\mathbf{a} = \frac{D\mathbf{V}}{Dt} = \underbrace{\frac{\partial \mathbf{V}}{\partial t}}_{\text{local}} + \underbrace{(\mathbf{V} \cdot \nabla)\mathbf{V}}_{\text{convective}}.$$
Even in a strictly steady flow ($\partial\mathbf{V}/\partial t = \mathbf{0}$), fluid parcels accelerate whenever velocity varies spatially—for example, accelerating through a converging nozzle where $a_x = u\,\partial u/\partial x > 0$.

Three curves visualize kinematics:
- **Pathline:** the actual trajectory traced over time by a single tagged fluid particle ($d\mathbf{x}/dt = \mathbf{V}(\mathbf{x}, t)$).
- **Streakline:** the instantaneous locus of all particles that previously passed through a fixed injection point.
- **Streamline:** a curve everywhere tangent to the instantaneous velocity vector ($dx/u = dy/v = dz/w$). In steady flow, streamlines, pathlines, and streaklines coincide identically; in unsteady flow, they generally diverge.

## 2. Strain Rate, Vorticity, and Circulation

Expanding velocity differences around a point splits the velocity gradient tensor $\nabla\mathbf{V}$ into a symmetric strain-rate tensor $\mathbf{S} = \frac{1}{2}(\nabla\mathbf{V} + \nabla\mathbf{V}^T)$—whose diagonal sum $\nabla\cdot\mathbf{V}$ measures volumetric dilation rate—and an antisymmetric rotation tensor associated with the vorticity vector:
$$\boldsymbol{\omega} = \nabla \times \mathbf{V} = 2\boldsymbol{\Omega}.$$
Vorticity equals twice the local solid-body angular velocity of a fluid element. A flow with $\boldsymbol{\omega} = \mathbf{0}$ everywhere is **irrotational** (potential flow).

Integrating tangential velocity around a closed contour $C$ defines circulation $\Gamma$, which by Stokes' theorem equals the vorticity flux through any spanned surface $A$:
$$\Gamma = \oint_C \mathbf{V} \cdot d\mathbf{l} = \iint_A (\nabla \times \mathbf{V}) \cdot \hat{\mathbf{n}}\, dA.$$
Two canonical axisymmetric vortices illustrate the distinction between curved streamlines and vorticity:
- **Forced (solid-body) vortex:** $v_\theta = \Omega r$ has uniform axial vorticity $\omega_z = (1/r)\,d(r v_\theta)/dr = 2\Omega \neq 0$, so $\Gamma(r) = 2\pi \Omega r^2$.
- **Free (irrotational) vortex:** $v_\theta = K / r$ for $r > 0$ has $\omega_z = 0$ everywhere away from the singular origin, yet any closed loop enclosing the origin carries constant non-zero circulation $\Gamma = 2\pi K$.

## 3. Stream Function and Velocity Potential in 2D Incompressible Flow

For planar 2D incompressible flow ($\partial u/\partial x + \partial v/\partial y = 0$), defining the stream function $\psi(x, y)$ by
$$u = \frac{\partial \psi}{\partial y}, \qquad v = -\frac{\partial \psi}{\partial x}$$
satisfies continuity identically. Along any curve $\psi = \text{const}$, $d\psi = -v\,dx + u\,dy = 0$, proving lines of constant $\psi$ are streamlines, and the volumetric flow rate per unit depth between two streamlines equals $\Delta\psi = \psi_2 - \psi_1$.

If the flow is also irrotational ($\omega_z = \partial v/\partial x - \partial u/\partial y = 0$), a scalar velocity potential $\phi(x, y)$ exists with $u = \partial\phi/\partial x$ and $v = \partial\phi/\partial y$. Combining continuity and irrotationality yields Laplace's equation for both fields: $\nabla^2\phi = 0$ and $\nabla^2\psi = 0$, with orthogonal equipotential and streamline families.

## 4. Worked Example: Convective Acceleration and 2D Stagnation Stream Function

Consider a steady converging channel with centerline velocity $u(x) = 3.00(1 + x / 0.600)\text{ m/s}$ at $x = 0.300\text{ m}$:
1. **Local speed:** $u(0.300) = 3.00(1 + 0.500) = 4.50\text{ m/s}$.
2. **Spatial gradient and acceleration:** $\frac{\partial u}{\partial x} = \frac{3.00}{0.600} = 5.00\text{ s}^{-1}$, so
   $$a_x = u\frac{\partial u}{\partial x} = 4.50 \times 5.00 = 22.5\text{ m/s}^2.$$

Next inspect the 2D stream function $\psi(x, y) = 2.50\,x y\text{ m}^2/\text{s}$:
$$u = \frac{\partial\psi}{\partial y} = 2.50\,x, \qquad v = -\frac{\partial\psi}{\partial x} = -2.50\,y.$$
Continuity $\partial u/\partial x + \partial v/\partial y = 2.50 - 2.50 = 0$ and vorticity $\omega_z = \partial v/\partial x - \partial u/\partial y = 0$ both hold identically, describing inviscid planar stagnation-point corner flow.

## 5. Model Assumptions and Scope Boundaries

Stream-function definitions above require planar two-dimensional incompressible flow (axisymmetric flows use the Stokes stream function with an extra $1/r$ factor). Irrotational potential models neglect viscous boundary-layer vorticity near solid walls and cannot capture separation wakes. All examples are analytical synthetic fields.
