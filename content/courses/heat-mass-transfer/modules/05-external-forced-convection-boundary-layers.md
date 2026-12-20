# External Forced Convection and Boundary-Layer Scaling

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerodynamic certification or wind-tunnel test qualification claims.

## 1. Hydrodynamic and Thermal Boundary Layers

When a uniform stream at speed $u_\infty$ and temperature $T_\infty$ flows over a solid wall at temperature $T_s$, no-slip viscosity retards fluid inside a **hydrodynamic boundary layer** of thickness $\delta(x)$, while thermal conduction and advection shape a **thermal boundary layer** of thickness $\delta_t(x)$. At the solid surface ($y = 0$), fluid velocity vanishes, so heat crosses the wall interface purely by molecular conduction before downstream fluid motion sweeps it away:

$$q''_s(x) = -k_f \left.\frac{\partial T}{\partial y}\right|_{y=0} = h_x(T_s - T_\infty) \implies Nu_x = \frac{h_x x}{k_f} = \left.\frac{\partial T^*}{\partial y^*}\right|_{y^*=0},$$

where $T^* = (T - T_s)/(T_\infty - T_s)$ and $y^* = y / x$. The **Nusselt number** $Nu_x$ is thus the dimensionless wall temperature gradient. The relative growth of momentum versus thermal layers is governed by the **Prandtl number** $Pr = \nu / \alpha = c_p \mu / k_f$: liquid metals ($Pr \ll 1$) diffuse heat far outside the viscous layer ($\delta_t \gg \delta$), gases ($Pr \approx 0.7$) have comparable layers, and viscous oils ($Pr \gg 1$) trap temperature gradients within a thin sublayer near the wall ($\delta_t \ll \delta$).

## 2. First-Principles Derivation

### 2.1 Boundary-Layer Energy Equation and $\delta/\delta_t \sim Pr^{1/3}$ Scaling

For steady, 2D, incompressible, constant-property flow over a flat plate at $Re_x = u_\infty x / \nu \gg 1$ and $Pe_x = Re_x Pr \gg 1$, boundary-layer slenderness ($\delta \ll x$, $\delta_t \ll x$) makes axial diffusion ($\partial^2/\partial x^2$) negligible relative to wall-normal diffusion ($\partial^2/\partial y^2$). Neglecting viscous dissipation (valid when Eckert number $Ec = u_\infty^2 / (c_p \Delta T) \ll 1$) and zero pressure gradient ($dp/dx = 0$) yields the coupled Prandtl boundary-layer PDEs:

$$\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} = 0, \qquad u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = \nu\frac{\partial^2 u}{\partial y^2}, \qquad u\frac{\partial T}{\partial x} + v\frac{\partial T}{\partial y} = \alpha\frac{\partial^2 T}{\partial y^2}.$$

Balancing inertial advection ($u_\infty^2 / x$) against wall-normal viscous diffusion ($\nu u_\infty / \delta^2$) in the momentum equation gives $\delta / x \sim Re_x^{-1/2}$ (exact Blasius result: $\delta_{99} / x = 5.0\,Re_x^{-1/2}$). For fluids with $Pr \gtrsim 1$ ($\delta_t \le \delta$), the velocity across the thinner thermal layer increases roughly linearly as $u \sim u_\infty (\delta_t / \delta)$. Balancing thermal advection against transverse conduction across $\delta_t$ gives:

$$u_\infty \frac{\delta_t}{\delta}\frac{\Delta T}{x} \sim \alpha \frac{\Delta T}{\delta_t^2} \implies \delta_t^3 \sim \frac{\alpha x \delta}{u_\infty} \implies \left(\frac{\delta_t}{\delta}\right)^3 \sim \frac{\alpha x}{u_\infty \delta^2} \sim \frac{\alpha}{\nu} = \frac{1}{Pr} \implies \frac{\delta}{\delta_t} \sim Pr^{1/3}.$$

Consequently, $h_x \sim k_f / \delta_t \sim (k_f / \delta) Pr^{1/3} \implies Nu_x \sim Re_x^{1/2} Pr^{1/3}$. In the opposite liquid-metal limit ($Pr \ll 1$, $\delta_t \gg \delta$), fluid moves near $u_\infty$ throughout most of $\delta_t$, so $u_\infty \Delta T / x \sim \alpha \Delta T / \delta_t^2 \implies \delta_t / x \sim Pe_x^{-1/2}$, yielding $\delta / \delta_t \sim Pr^{1/2}$ and $Nu_x \sim Pe_x^{1/2}$ (exact: $Nu_x = 0.565\,Re_x^{1/2} Pr^{1/2}$).

### 2.2 Pohlhausen Similarity Solution and Plate-Averaged $Nu$

Introduce the **Blasius similarity variable** $\eta = y\sqrt{u_\infty / (\nu x)}$ and stream function $\psi = \sqrt{\nu u_\infty x}\,f(\eta)$ (so $u / u_\infty = f'(\eta)$). The $x$-momentum PDE collapses to Blasius's ODE $2 f''' + f f'' = 0$ with $f(0) = f'(0) = 0$, $f'(\infty) = 1$, whose numerical solution yields wall shear curvature $f''(0) = 0.33206$ and skin-friction coefficient $C_{f,x} = \frac{\tau_{s,x}}{\frac{1}{2}\rho u_\infty^2} = \frac{2 f''(0)}{Re_x^{1/2}} = \frac{0.664}{Re_x^{1/2}}$.

For an isothermal wall ($T(x, 0) = T_s$), substituting $\theta(\eta) = (T - T_s)/(T_\infty - T_s)$ into the thermal boundary-layer PDE yields **Pohlhausen's ODE**:

$$\theta''(\eta) + \frac{Pr}{2} f(\eta)\,\theta'(\eta) = 0, \qquad \theta(0) = 0, \qquad \theta(\infty) = 1.$$

Observe from Blasius's ODE that $-\frac{1}{2}f = f''' / f''$. Substituting this exact identity into Pohlhausen's equation makes the ODE directly separable in terms of $f''(\eta)$:

$$\frac{\theta''}{\theta'} = Pr\,\frac{f'''}{f''} \implies \ln\frac{\theta'(\eta)}{\theta'(0)} = Pr\,\ln\frac{f''(\eta)}{f''(0)} \implies \theta'(\eta) = \theta'(0)\left[\frac{f''(\eta)}{f''(0)}\right]^{Pr}.$$

Integrating from $\eta = 0$ to $\infty$ with $\theta(\infty) - \theta(0) = 1$ fixes the dimensionless wall gradient exactly:

$$\theta'(0) = \left\{\int_0^\infty \left[\frac{f''(\eta)}{f''(0)}\right]^{Pr} d\eta\right\}^{-1} \approx 0.332\,Pr^{1/3} \qquad (0.6 \le Pr \le 50).$$

Evaluating $q''_s = -k_f(T_\infty - T_s)\theta'(0)\sqrt{u_\infty / (\nu x)}$ produces the canonical **Pohlhausen local Nusselt number** and its plate average over $[0, L]$ (since $\int_0^L x^{-1/2}\,dx = 2 L^{1/2}$):

$$Nu_x = 0.332\,Re_x^{1/2}\,Pr^{1/3}, \qquad \overline{Nu}_L = \frac{\bar{h}_L L}{k_f} = 2\,Nu_L = 0.664\,Re_L^{1/2}\,Pr^{1/3}.$$

### 2.3 Reynolds–Colburn Analogy and Turbulent / Mixed Flat-Plate Correlations

At $Pr = 1$, the dimensionless momentum and thermal ODEs and boundary conditions become identical, forcing $\theta(\eta) \equiv f'(\eta)$ and therefore $\theta'(0) = f''(0)$. Defining the **Stanton number** $St_x = \frac{h_x}{\rho c_p u_\infty} = \frac{Nu_x}{Re_x Pr}$, dividing $Nu_x = 0.332 Re_x^{1/2} Pr^{1/3}$ by $Re_x Pr$ yields the **Reynolds–Colburn analogy** (exact for laminar zero-pressure-gradient flow and experimentally robust in turbulent boundary layers for $0.6 \le Pr \le 60$):

$$j_H \equiv St_x\,Pr^{2/3} = \frac{C_{f,x}}{2} \implies h_x = \frac{\tau_{s,x}\,c_p}{u_\infty\,Pr^{2/3}}.$$

Beyond transition ($Re_x > Re_{x,c} \approx 5 \times 10^5$), turbulent eddies enhance wall shear according to the Prandtl $1/7$-power friction law $C_{f,x} = 0.0592\,Re_x^{-1/5}$. Inserting this into the Colburn analogy immediately yields local turbulent heat transfer:

$$Nu_x = St_x Re_x Pr = \frac{0.0592}{2} Re_x^{4/5} Pr^{1/3} = 0.0296\,Re_x^{4/5}\,Pr^{1/3}.$$

For a plate experiencing laminar flow on $[0, x_c]$ and turbulent flow on $[x_c, L]$, integrating $\bar{h}_L = \frac{1}{L}\left(\int_0^{x_c} h_{\text{lam}}\,dx + \int_{x_c}^L h_{\text{turb}}\,dx\right)$ produces the **mixed flat-plate correlation**:

$$\overline{Nu}_L = \left[0.664\,Re_{x,c}^{1/2} + 0.037\left(Re_L^{4/5} - Re_{x,c}^{4/5}\right)\right]Pr^{1/3} = \left(0.037\,Re_L^{4/5} - 871\right)Pr^{1/3} \qquad (Re_{x,c} = 5 \times 10^5).$$

For bluff bodies, adverse pressure gradients trigger boundary-layer separation and wake vortex shedding, breaking the Reynolds–Colburn analogy (form drag dominates total drag, whereas heat transfer still scales with skin friction and wake mixing). Standard empirical closures are **Hilpert's cross-flow cylinder correlation** ($\overline{Nu}_D = C\,Re_D^m\,Pr^{1/3}$ at film temperature $T_f = (T_s + T_\infty)/2$) and **Whitaker's sphere correlation**:

$$\overline{Nu}_D = 2 + \left(0.4\,Re_D^{1/2} + 0.06\,Re_D^{2/3}\right)Pr^{0.4}\left(\frac{\mu_\infty}{\mu_s}\right)^{1/4},$$

which recovers exact spherical pure conduction $\overline{Nu}_D \to 2$ as $Re_D \to 0$.

## 3. Quantitative Scaling and Regime Comparison

| External Flow Regime | Range / Geometry | Correlation for $Nu$ or $\overline{Nu}$ | Scaling of $h$ with $u_\infty, L$ | Physical Mechanism |
| --- | --- | --- | --- | --- |
| Laminar plate ($Pr \ge 0.6$) | $Re_L < 5 \times 10^5$, isothermal | $\overline{Nu}_L = 0.664\,Re_L^{1/2}\,Pr^{1/3}$ | $\bar{h}_L \propto u_\infty^{0.5} L^{-0.5}$ | Smooth boundary-layer growth ($\delta_t \propto x^{1/2}$) |
| Laminar plate (liquid metal) | $Pr \lesssim 0.05$, $Pe_x > 100$ | $Nu_x = 0.565\,Re_x^{1/2}\,Pr^{1/2}$ | $h_x \propto (u_\infty / x)^{0.5}$ | Conduction outruns thin viscous layer ($\delta_t \gg \delta$) |
| Laminar plate (uniform $q''_s$) | $Re_x < 5 \times 10^5$, $Pr \ge 0.6$ | $Nu_x = 0.453\,Re_x^{1/2}\,Pr^{1/3}$ | $36\%$ higher local $Nu_x$ vs. isothermal | Steeper near-wall temperature gradient |
| Mixed flat plate | $5 \times 10^5 < Re_L \le 10^7$ | $\overline{Nu}_L = (0.037 Re_L^{4/5} - 871)Pr^{1/3}$ | $\bar{h}_L$ rises across transition | Turbulent eddy diffusivity collapses thermal sublayer |
| Cross-flow cylinder (Hilpert) | $0.4 \le Re_D \le 4 \times 10^5$ | $\overline{Nu}_D = C\,Re_D^m\,Pr^{1/3}$ ($m \approx 0.47\text{–}0.81$) | High front stagnation $h$, dip at separation | Separation near $80^\circ$ (lam) or $140^\circ$ (turb) |
| Cross-flow sphere (Whitaker) | $3.5 \le Re_D \le 7.6 \times 10^4$ | $2 + (0.4 Re_D^{1/2} + 0.06 Re_D^{2/3})Pr^{0.4}(\mu_\infty/\mu_s)^{1/4}$ | Approaches $h = 2 k_f / D$ at $u_\infty \to 0$ | Additive conduction floor plus laminar/wake convection |

## 4. Worked Example: Flat Plate Laminar vs. Mixed Regime

Consider air at $T_\infty = 300.0\text{ K}$ ($\nu = 1.60 \times 10^{-5}\text{ m}^2/\text{s}$, $k_f = 0.0260\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.710$) flowing at $u_\infty = 12.0\text{ m/s}$ over an isothermal plate of length $L = 0.500\text{ m}$ ($T_s = 360.0\text{ K}$):
- Trailing-edge Reynolds number: $Re_L = \frac{12.0 \times 0.500}{1.60 \times 10^{-5}} = 3.75 \times 10^5 < 5 \times 10^5$ (entire plate laminar).
- Average Nusselt number: $\overline{Nu}_L = 0.664\,(3.75 \times 10^5)^{1/2}\,(0.710)^{1/3} = 362.7$.
- Average convection coefficient and heat flux: $\bar{h}_L = \frac{362.7 \times 0.0260}{0.500} = 18.86\text{ W}/(\text{m}^2\cdot\text{K})$, delivering $q'' = 18.86(360.0 - 300.0) = 1131.6\text{ W/m}^2$.
- Extending plate length to $L = 1.20\text{ m}$ yields $Re_L = 9.00 \times 10^5$ (mixed regime, transitioning at $x_c = 0.667\text{ m}$): $\overline{Nu}_L = \left[0.037(9.00 \times 10^5)^{0.8} - 871\right]\,(0.710)^{1/3} = 1137.0$, raising average $\bar{h}_L = \frac{1137.0 \times 0.0260}{1.20} = 24.64\text{ W}/(\text{m}^2\cdot\text{K})$—a $30.6\%$ increase over the shorter laminar plate despite the longer length.

## 5. Model Breakdown and Experimental Confounders

- **Free-stream turbulence and leading-edge roughness:** Elevated wind-tunnel turbulence ($Tu > 1\%$) or blunt leading edges trigger premature transition well below $Re_{x,c} = 5 \times 10^5$, shifting the mixed-regime constant $871$ sharply downward and boosting laminar stagnation-zone heat transfer by $20\text{–}40\%$.
- **Unheated starting length $\xi$:** When heating begins downstream of the aerodynamic leading edge ($x > \xi$), the thermal boundary layer starts fresh inside an already thick velocity boundary layer, elevating local $Nu_x$ by $[1 - (\xi/x)^{3/4}]^{-1/3}$ (laminar) relative to an everywhere-heated plate.
- **Pressure-gradient breakdown of Reynolds–Colburn analogy:** On curved airfoils, cylinders, or diffusers ($dp/dx \neq 0$), wall shear vanishes at flow separation ($C_{f,x} \to 0$) while turbulent wake eddies still sustain substantial $h_x$, invalidating $St_x Pr^{2/3} = C_{f,x}/2$.
- **Strong property variation and viscous dissipation:** Large $|T_s - T_\infty|$ shifts wall viscosity (especially in liquids) and density (in gases), requiring film-temperature evaluation or $(\mu_\infty / \mu_s)^n$ ratios; at high Mach speeds ($Ec \gtrsim 1$), viscous heating replaces $T_\infty$ with the adiabatic recovery temperature $T_{\text{aw}} = T_\infty + r u_\infty^2 / (2 c_p)$.
- **Buoyancy contamination ($Gr_L / Re_L^2 \gtrsim 0.1$):** At low air speeds and heated horizontal or vertical test plates, natural-convection plumes distort measured forced-convection $h_x$ unless Richardson number $Ri \ll 0.1$ is verified.

All geometries, fluid properties, and flow parameters above are synthetic pedagogical models without aerodynamic certification or wind-tunnel test qualification claims.
