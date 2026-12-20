# Fluid Kinematics, Streamlines, Vorticity, Circulation, and Stream Functions

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CFD solver validation or aerodynamic certification claims.

## 1. Lagrangian vs. Eulerian Acceleration and Flow Visualization

Kinematics describes fluid motion without invoking forces. While the Lagrangian viewpoint tracks individual material particles $\mathbf{x}_p(t)$, fluid mechanics predominantly uses the Eulerian field description $\mathbf{u}(\mathbf{x}, t) = (u, v, w)$. Applying the multivariable chain rule along a fluid particle's trajectory gives the material derivative of any scalar or vector property, producing the total fluid acceleration:
$$\mathbf{a} = \frac{D\mathbf{u}}{Dt} = \underbrace{\frac{\partial \mathbf{u}}{\partial t}}_{\text{local}} + \underbrace{(\mathbf{u} \cdot \nabla)\mathbf{u}}_{\text{convective}}.$$
Even in a strictly steady flow ($\partial\mathbf{u}/\partial t = \mathbf{0}$), fluid parcels accelerate whenever velocity varies spatially—for example, accelerating through a converging nozzle where $a_x = u\,\partial u/\partial x > 0$.

Three curves visualize kinematics:
- **Pathline:** the actual trajectory traced over time by a single tagged fluid particle ($d\mathbf{x}/dt = \mathbf{u}(\mathbf{x}, t)$).
- **Streakline:** the instantaneous locus of all particles that previously passed through a fixed injection point.
- **Streamline:** a curve everywhere tangent to the instantaneous velocity vector ($dx/u = dy/v = dz/w$). In steady flow, streamlines, pathlines, and streaklines coincide identically; in unsteady flow, they generally diverge.

## 2. Strain Rate, Vorticity, and Circulation

Expanding velocity differences around a point splits the velocity gradient tensor $\nabla\mathbf{u}$ into a symmetric strain-rate tensor $\mathbf{S} = \frac{1}{2}(\nabla\mathbf{u} + \nabla\mathbf{u}^T)$—whose diagonal sum $\nabla\cdot\mathbf{u}$ measures volumetric dilation rate—and an antisymmetric rotation tensor associated with the vorticity vector:
$$\boldsymbol{\omega} = \nabla \times \mathbf{u} = 2\boldsymbol{\Omega}.$$
Vorticity equals twice the local solid-body angular velocity of a fluid element. A flow with $\boldsymbol{\omega} = \mathbf{0}$ everywhere is **irrotational** (potential flow).

Integrating tangential velocity around a closed contour $C$ defines circulation $\Gamma$, which by Stokes' theorem equals the vorticity flux through any spanned surface $A$:
$$\Gamma = \oint_C \mathbf{u} \cdot d\mathbf{l} = \iint_A (\nabla \times \mathbf{u}) \cdot \hat{\mathbf{n}}\, dA.$$
Two canonical axisymmetric vortices illustrate the distinction between curved streamlines and vorticity:
- **Forced (solid-body) vortex:** $v_\theta = \Omega r$ has uniform axial vorticity $\omega_z = (1/r)\,d(r v_\theta)/dr = 2\Omega \neq 0$, so $\Gamma(r) = 2\pi \Omega r^2$.
- **Free (irrotational) vortex:** $v_\theta = K / r$ for $r > 0$ has $\omega_z = 0$ everywhere away from the singular origin, yet any closed loop enclosing the origin carries constant non-zero circulation $\Gamma = 2\pi K$.

## 3. Stream Function and Velocity Potential in 2D Incompressible Flow

For planar 2D incompressible flow ($\partial u/\partial x + \partial v/\partial y = 0$), defining the stream function $\psi(x, y)$ by
$$u = \frac{\partial \psi}{\partial y}, \qquad v = -\frac{\partial \psi}{\partial x}$$
satisfies continuity identically. Along any curve $\psi = \text{const}$, $d\psi = -v\,dx + u\,dy = 0$, proving lines of constant $\psi$ are streamlines, and the volumetric flow rate per unit depth between two streamlines equals $\Delta\psi = \psi_2 - \psi_1$.

If the flow is also irrotational ($\omega_z = \partial v/\partial x - \partial u/\partial y = 0$), a scalar velocity potential $\phi(x, y)$ exists with $u = \partial\phi/\partial x$ and $v = \partial\phi/\partial y$. Combining continuity and irrotationality yields Laplace's equation for both fields: $\nabla^2\phi = 0$ and $\nabla^2\psi = 0$, with orthogonal equipotential and streamline families.

## 4. First-Principles Derivation

### A. Material Derivative and Lamb Vector Acceleration Identity

Track a material fluid particle occupying position $\mathbf{x}_p(t)$ at time $t$, moving with velocity $\frac{d\mathbf{x}_p}{dt} = \mathbf{u}(\mathbf{x}_p(t), t)$. Over an infinitesimal interval $\delta t$, the particle moves by $\delta\mathbf{x} = \mathbf{u}\,\delta t + O(\delta t^2)$. Expanding the Eulerian velocity field $\mathbf{u}(\mathbf{x}_p + \delta\mathbf{x}, t + \delta t)$ to first order gives:
$$\delta\mathbf{u} = \frac{\partial \mathbf{u}}{\partial t}\delta t + \frac{\partial \mathbf{u}}{\partial x}\delta x + \frac{\partial \mathbf{u}}{\partial y}\delta y + \frac{\partial \mathbf{u}}{\partial z}\delta z + O(\delta t^2).$$
Dividing by $\delta t$ and letting $\delta t \to 0$ yields the Eulerian material derivative operator:
$$\frac{D\mathbf{u}}{Dt} = \frac{\partial \mathbf{u}}{\partial t} + \left(u\frac{\partial}{\partial x} + v\frac{\partial}{\partial y} + w\frac{\partial}{\partial z}\right)\mathbf{u} = \frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}.$$
In index notation, the $i$-th component of convective acceleration is $u_j \partial_j u_i$. Adding and subtracting $u_j \partial_i u_j = \partial_i(\frac{1}{2}u_j u_j)$ splits convective acceleration into a kinetic-energy gradient and the **Lamb vector** $\boldsymbol{\omega} \times \mathbf{u}$:
$$u_j \partial_j u_i = \partial_i\!\left(\frac{1}{2}|\mathbf{u}|^2\right) + u_j(\partial_j u_i - \partial_i u_j) \implies (\mathbf{u}\cdot\nabla)\mathbf{u} = \nabla\!\left(\frac{1}{2}|\mathbf{u}|^2\right) + \boldsymbol{\omega} \times \mathbf{u}.$$
This exact vector identity proves why irrotational flows ($\boldsymbol{\omega} = \mathbf{0}$) integrate directly into a global Bernoulli constant across all streamlines, whereas rotational flows generate cross-streamline energy gradients proportional to $\boldsymbol{\omega} \times \mathbf{u}$.

### B. Helmholtz Strain–Rotation Decomposition of Local Fluid Motion

Expand the velocity field around point $\mathbf{x}$ to an adjacent material point $\mathbf{x} + d\mathbf{x}$:
$$du_i = \frac{\partial u_i}{\partial x_j}\,dx_j = S_{ij}\,dx_j + \Omega_{ij}\,dx_j,$$
where the velocity-gradient tensor is decomposed uniquely into symmetric and antisymmetric parts:
$$S_{ij} = \frac{1}{2}\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right), \qquad \Omega_{ij} = \frac{1}{2}\left(\frac{\partial u_i}{\partial x_j} - \frac{\partial u_j}{\partial x_i}\right).$$
Splitting $S_{ij}$ further into its isotropic trace and traceless deviatoric tensor, $S_{ij} = \frac{1}{3}(\nabla\cdot\mathbf{u})\delta_{ij} + \tilde{S}_{ij}$, reveals Helmholtz's fundamental kinematic theorem: the instantaneous motion of any infinitesimal fluid parcel equals the superposition of (1) rigid translation $\mathbf{u}(\mathbf{x})$, (2) isotropic volumetric dilation at rate $\frac{1}{\forall}\frac{D\forall}{Dt} = S_{kk} = \nabla\cdot\mathbf{u}$, (3) volume-preserving pure strain/shear $\tilde{S}_{ij}\,dx_j$, and (4) rigid-body rotation $\Omega_{ij}\,dx_j$. Because $\Omega_{ij}$ is antisymmetric with only three independent entries ($\Omega_{12} = -\frac{1}{2}\omega_z$, $\Omega_{23} = -\frac{1}{2}\omega_x$, $\Omega_{31} = -\frac{1}{2}\omega_y$), contracting $\Omega_{ij}\,dx_j$ yields $\frac{1}{2}(\boldsymbol{\omega} \times d\mathbf{x})$, proving that local solid-body angular velocity is strictly half the vorticity ($\boldsymbol{\Omega}_{\text{ang}} = \boldsymbol{\omega}/2$).

### C. Stokes' Vorticity–Circulation Proof and the Rankine Combined Vortex

For any simply connected smooth surface $A$ bounded by closed loop $C$, Stokes' curl theorem equates circulation directly to integrated vorticity flux:
$$\Gamma = \oint_C \mathbf{u}\cdot d\mathbf{l} = \iint_A \boldsymbol{\omega}\cdot\hat{\mathbf{n}}\,dA.$$
In a real viscous vortex, the infinite centerline velocity of an ideal free vortex ($v_\theta = K/r$) is regularized by a solid-body rotational core of radius $R_c$ matching continuously onto an irrotational outer shell—the **Rankine combined vortex**:
$$v_\theta(r) = \begin{cases} \Omega r, & r \le R_c, \\ \dfrac{\Omega R_c^2}{r}, & r > R_c. \end{cases}$$
Inside the core ($r \le R_c$), $\omega_z = 2\Omega$ is constant, so $\Gamma(r) = 2\pi\Omega r^2$. Outside the core ($r > R_c$), $\omega_z = \frac{1}{r}\frac{d}{dr}(r v_\theta) = 0$; integrating $\omega_z$ over any disk of radius $r > R_c$ collects zero additional vorticity beyond $R_c$, locking circulation at the constant plateau $\Gamma(r) = 2\pi\Omega R_c^2$ for all $r \ge R_c$.

### D. Cauchy–Riemann Duality of 2D Stream Function $\psi$ and Velocity Potential $\phi$

When a planar 2D flow is simultaneously incompressible ($\nabla\cdot\mathbf{u} = 0$) and irrotational ($\omega_z = 0$), both $\psi$ and $\phi$ exist and satisfy the **Cauchy–Riemann equations**:
$$u = \frac{\partial\phi}{\partial x} = \frac{\partial\psi}{\partial y}, \qquad v = \frac{\partial\phi}{\partial y} = -\frac{\partial\psi}{\partial x}.$$
Taking the dot product of their gradients immediately proves mutual orthogonality everywhere $u^2 + v^2 > 0$:
$$\nabla\phi \cdot \nabla\psi = \frac{\partial\phi}{\partial x}\frac{\partial\psi}{\partial x} + \frac{\partial\phi}{\partial y}\frac{\partial\psi}{\partial y} = u(-v) + v(u) = 0.$$
Cross-differentiating the Cauchy–Riemann pair confirms that both functions are harmonic ($\nabla^2\phi = 0$ and $\nabla^2\psi = 0$) and assemble into an analytic complex potential $W(z) = \phi(x,y) + i\psi(x,y)$ with complex velocity $dW/dz = u - iv$, enabling linear superposition of uniform streams, sources, doublets, and vortices.

## 5. Quantitative Scaling & Regime Comparison

| Kinematic Flow Class | Divergence ($\nabla\cdot\mathbf{u}$) | Vorticity ($\boldsymbol{\omega}$) | Governing Potential / Function | Representative Flow Example |
| --- | --- | --- | --- | --- |
| Incompressible potential flow | $0$ | $\mathbf{0}$ | Both $\phi, \psi$ exist; $\nabla^2\phi = \nabla^2\psi = 0$ | Outer flow around smooth foil; corner stagnation |
| Incompressible rotational flow | $0$ | $\neq \mathbf{0}$ | $\psi$ exists; $\nabla^2\psi = -\omega_z$; no $\phi$ | Boundary layers, Couette/Poiseuille shear, vortex core |
| Compressible irrotational flow | $\neq 0$ | $\mathbf{0}$ | $\phi$ exists; nonlinear full-potential PDE | Subsonic/supersonic inviscid nozzle without shocks |
| Forced (solid-body) vortex | $0$ | $2\Omega\hat{\mathbf{k}}$ (uniform) | $\psi = -\frac{1}{2}\Omega r^2$; $\Gamma(r) = 2\pi\Omega r^2$ | Rotating fluid tank in steady spin-up |
| Free (irrotational) vortex | $0$ | $\mathbf{0}$ ($r > 0$) | $\phi = K\theta$, $\psi = -K\ln r$; $\Gamma = 2\pi K$ | Outer shell of Rankine vortex / bath-drain swirl |

## 6. Worked Example: Convective Acceleration and 2D Stagnation Stream Function

Consider a steady converging channel with centerline velocity $u(x) = 3.00(1 + x / 0.600)\text{ m/s}$ at $x = 0.300\text{ m}$:
1. **Local speed:** $u(0.300) = 3.00(1 + 0.500) = 4.50\text{ m/s}$.
2. **Spatial gradient and acceleration:** $\frac{\partial u}{\partial x} = \frac{3.00}{0.600} = 5.00\text{ s}^{-1}$, so
   $$a_x = u\frac{\partial u}{\partial x} = 4.50 \times 5.00 = 22.5\text{ m/s}^2.$$

Next inspect the 2D stream function $\psi(x, y) = 2.50\,x y\text{ m}^2/\text{s}$:
$$u = \frac{\partial\psi}{\partial y} = 2.50\,x, \qquad v = -\frac{\partial\psi}{\partial x} = -2.50\,y.$$
Continuity $\partial u/\partial x + \partial v/\partial y = 2.50 - 2.50 = 0$ and vorticity $\omega_z = \partial v/\partial x - \partial u/\partial y = 0$ both hold identically, with matching harmonic velocity potential $\phi(x, y) = 1.25(x^2 - y^2)$ describing inviscid planar stagnation-point corner flow.

## 7. Model Breakdown & Experimental Confounders

1. **Unsteady streakline misinterpretation:** Dye injected into an oscillating wake traces a streakline that can exhibit apparent waves or reversals even when instantaneous streamlines look smooth; equating dye streaks to streamlines is valid strictly in steady flow.
2. **Tracer slip in PIV / particle-tracking velocimetry:** Finite-density seed particles lag rapid fluid accelerations whenever the Stokes number $\mathrm{Stk} = \tau_p U / L \gtrsim 0.1$, biasing measured vorticity peaks downward inside tight vortex cores.
3. **3D vortex stretching and baroclinic generation:** Planar 2D kinematics omit the 3D vortex-stretching term $(\boldsymbol{\omega}\cdot\nabla)\mathbf{u}$ that intensifies turbulence and omit baroclinic torque $\nabla\rho \times \nabla p / \rho^2$ in stratified or compressible flows.
4. **Viscous wall vorticity:** Irrotational potential models ($\nabla^2\phi = 0$) allow slip along solid boundaries and therefore fail inside thin shear boundary layers and separated wakes.

All velocity fields and vortex models here are synthetic teaching examples and provide no CFD solver qualification, airworthiness certification, or clinical flow diagnostic claims.
