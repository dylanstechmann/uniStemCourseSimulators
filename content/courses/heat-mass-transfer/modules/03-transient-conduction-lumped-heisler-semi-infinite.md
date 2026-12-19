# Transient Conduction: Lumped Capacitance, Spatial Eigenmodes, and Semi-Infinite Media

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational heat-treatment certification or biological tissue-burn prediction claims.

## 1. Lumped Capacitance and the Biot Number

When internal conductive resistance within a solid is much smaller than external convective resistance at its boundary, spatial temperature variations inside the solid become negligible, allowing $T(x,y,z,t) \approx T(t)$. The ratio of these two resistances defines the Biot number:

$$Bi = \frac{h L_c}{k}, \qquad L_c = \frac{V}{A_s},$$

where $V$ is body volume and $A_s$ is exposed surface area. Whenever $Bi < 0.1$, internal temperature differences remain below roughly $5\%$ of $(T(t) - T_\infty)$. Integrating the global energy balance $\rho V c_p\,dT/dt = -h A_s (T - T_\infty)$ from initial temperature $T_i$ gives exponential decay:

$$\frac{T(t) - T_\infty}{T_i - T_\infty} = \exp\left(-\frac{t}{\tau_t}\right) = \exp(-Bi\,Fo), \qquad \tau_t = \frac{\rho V c_p}{h A_s},$$

where $\tau_t$ is the thermal time constant and $Fo = \alpha t / L_c^2$ is the Fourier number (dimensionless elapsed diffusion time).

## 2. One-Dimensional Spatial Transient Conduction (First-Term Approximation)

When $Bi \ge 0.1$, spatial gradients inside the body are substantial and the 1D PDE $\partial T / \partial t = \alpha \nabla^2 T$ must be solved via separation of variables. For a plane wall of half-thickness $L$, infinite cylinder of radius $r_o$, or sphere of radius $r_o$ cooled symmetrically by $h$, the solution is an infinite orthogonal eigenseries. For Fourier numbers $Fo = \alpha t / L^2 > 0.2$ (or $\alpha t / r_o^2 > 0.2$), higher modes decay rapidly and the single-term Heisler approximation achieves better than $2\%$ accuracy:

$$\theta^*(x^*, Fo) = \frac{T(x^*, t) - T_\infty}{T_i - T_\infty} \approx C_1 \exp(-\zeta_1^2 Fo)\,f_1(\zeta_1 x^*),$$

where $f_1 = \cos(\zeta_1 x/L)$ for a plane wall, $J_0(\zeta_1 r/r_o)$ for a cylinder, and $\frac{\sin(\zeta_1 r/r_o)}{\zeta_1 r/r_o}$ for a sphere, and $\zeta_1$ satisfies the geometry-specific transcendental eigenvalue equation (e.g., $\zeta_1 \tan \zeta_1 = Bi = hL/k$ for the plane wall). Total fractional energy removed up to time $t$, $Q/Q_o$, follows directly by spatial integration of the mode.

## 3. Semi-Infinite Solid Solutions

At very early times when the thermal penetration depth $\delta_{\text{th}} \sim \sqrt{4\alpha t}$ is much smaller than the physical thickness of a body, the interior has not yet felt the far boundary and behaves as a semi-infinite domain ($x \ge 0$) at uniform initial temperature $T_i$. Applying a similarity variable $\eta = x / (2\sqrt{\alpha t})$ transforms the heat equation into an ODE:
- **Constant surface temperature $T_s$:**
  $$\frac{T(x, t) - T_s}{T_i - T_s} = \operatorname{erf}\left(\frac{x}{2\sqrt{\alpha t}}\right), \qquad q''_s(t) = \frac{k(T_s - T_i)}{\sqrt{\pi \alpha t}}.$$
- **Constant surface heat flux $q''_0$:**
  $$T(x, t) - T_i = \frac{2 q''_0 \sqrt{\alpha t / \pi}}{k}\exp\left(-\frac{x^2}{4\alpha t}\right) - \frac{q''_0 x}{k}\operatorname{erfc}\left(\frac{x}{2\sqrt{\alpha t}}\right).$$

When two thick solids at temperatures $T_A$ and $T_B$ are brought into sudden ideal contact, equating interfacial heat fluxes shows the instantaneous interface temperature $T_{\text{int}}$ sits closer to the medium with higher thermal effusivity $e = \sqrt{k \rho c_p}$:

$$T_{\text{int}} = \frac{e_A T_A + e_B T_B}{e_A + e_B}.$$

## 4. Worked Example: Lumped Sphere and Semi-Infinite Slab

Consider a synthetic metallic sphere ($D = 0.040\text{ m}$, $k = 45.0\text{ W}/(\text{m}\cdot\text{K})$, $\rho = 7800\text{ kg/m}^3$, $c_p = 460\text{ J}/(\text{kg}\cdot\text{K})$) quenched from $T_i = 600.0\text{ K}$ in fluid at $T_\infty = 300.0\text{ K}$ with $h = 150.0\text{ W}/(\text{m}^2\cdot\text{K})$:
- Characteristic length $L_c = D/6 = 0.006667\text{ m}$, giving $Bi = \frac{150.0 \times 0.006667}{45.0} = 0.02222 < 0.1$ (lumped capacitance valid).
- Thermal time constant $\tau_t = \frac{7800 \times 460 \times 0.006667}{150.0} = 159.47\text{ s}$.
- After $t = 120.0\text{ s}$, $T(120) = 300.0 + 300.0\exp(-120.0/159.47) = 441.3\text{ K}$.

Separately, for a semi-infinite ceramic block ($k = 2.00\text{ W}/(\text{m}\cdot\text{K})$, $\alpha = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$, $T_i = 300.0\text{ K}$) whose surface jumps to $T_s = 500.0\text{ K}$, at $x = 0.020\text{ m}$ and $t = 100.0\text{ s}$, $\eta = \frac{0.020}{2\sqrt{1.00 \times 10^{-6} \times 100.0}} = 1.000$, giving $T = 500.0 - 200.0\,\operatorname{erf}(1.000) = 331.5\text{ K}$.

## 5. Model Assumptions and Scope Boundaries

All transient formulas assume temperature-independent thermophysical properties, uniform initial temperature, and constant $h$ or $q''_0$. The semi-infinite idealization fails once $\sqrt{4\alpha t}$ approaches half the slab thickness. Synthetic pedagogical models only.
