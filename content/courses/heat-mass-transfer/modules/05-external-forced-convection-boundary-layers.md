# External Forced Convection and Boundary-Layer Scaling

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerodynamic certification or wind-tunnel test qualification claims.

## 1. Velocity and Thermal Boundary Layers

When a uniform stream at velocity $u_\infty$ and temperature $T_\infty$ flows over a solid body at surface temperature $T_s$, no-slip viscosity decelerates fluid near the wall across a hydrodynamic boundary layer of thickness $\delta(x)$, while thermal diffusion shapes a thermal boundary layer of thickness $\delta_t(x)$. At the wall ($y = 0$), fluid velocity vanishes, so heat enters the fluid strictly by conduction before being advected downstream:

$$q''_s = -k_f \left.\frac{\partial T}{\partial y}\right|_{y=0} = h(T_s - T_\infty) \implies Nu_x = \frac{h_x x}{k_f} = \left.\frac{\partial T^*}{\partial y^*}\right|_{y^*=0},$$

showing that the Nusselt number $Nu_x$ represents the dimensionless wall temperature gradient. The relative growth of the two boundary layers depends on the **Prandtl number** $Pr = \nu / \alpha$ (momentum diffusivity divided by thermal diffusivity): for laminar flat-plate flow, $\delta / \delta_t \approx Pr^{1/3}$. Liquid metals ($Pr \ll 1$) possess thick thermal boundary layers, whereas oils ($Pr \gg 1$) confine temperature gradients inside a thin sublayer near the wall.

## 2. Flat-Plate Correlations and Reynolds–Colburn Analogy

For steady laminar flow ($Re_x = u_\infty x / \nu < Re_{x,c} \approx 5 \times 10^5$) over an isothermal flat plate, similarity solution of the boundary-layer equations yields:

$$C_{f,x} = \frac{0.664}{Re_x^{1/2}}, \qquad Nu_x = 0.332\,Re_x^{1/2}\,Pr^{1/3} \quad (Pr \ge 0.6).$$

Integrating local $h_x$ from $x = 0$ to $L$ doubles the leading coefficient because $h_x \propto x^{-1/2}$: $\overline{Nu}_L = 2 Nu_L = 0.664\,Re_L^{1/2}\,Pr^{1/3}$. Beyond transition ($Re_L > 5 \times 10^5$), turbulent eddies enhance wall mixing, giving local $Nu_x = 0.0296\,Re_x^{4/5}\,Pr^{1/3}$ and mixed-regime average (combining laminar $0..x_c$ and turbulent $x_c..L$):

$$\overline{Nu}_L = \left(0.037\,Re_L^{4/5} - 871\right)\,Pr^{1/3},$$

consistent with the Chilton–Colburn $j_H$-factor analogy $St\,Pr^{2/3} = C_f / 2$ where $St = Nu / (Re\,Pr)$.

## 3. Flow Across Cylinders and Spheres

Bluff bodies experience adverse pressure gradients, boundary-layer separation, and wake vortex shedding, making similarity theory invalid around the rear stagnation zone. Empirically, Hilpert's power-law correlation for cross-flow over a circular cylinder of diameter $D$ writes:

$$\overline{Nu}_D = C\,Re_D^m\,Pr^{1/3},$$

with fluid properties evaluated at film temperature $T_f = (T_s + T_\infty)/2$. For a sphere of diameter $D$ in steady cross-flow ($3.5 \le Re_D \le 7.6 \times 10^4$), Whitaker's correlation accounts for free-stream and wall viscosity variation ($\mu_\infty / \mu_s$):

$$\overline{Nu}_D = 2 + \left(0.4\,Re_D^{1/2} + 0.06\,Re_D^{2/3}\right)Pr^{0.4}\left(\frac{\mu_\infty}{\mu_s}\right)^{1/4},$$

correctly recovering the pure-conduction limit $\overline{Nu}_D \to 2$ as $Re_D \to 0$ in an infinite stagnant medium.

## 4. Worked Example: Flat Plate and Cross-Flow Cylinder

Consider air at $T_\infty = 300.0\text{ K}$ ($\nu = 1.60 \times 10^{-5}\text{ m}^2/\text{s}$, $k_f = 0.0260\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.710$) flowing at $u_\infty = 12.0\text{ m/s}$ over an isothermal plate of length $L = 0.500\text{ m}$ ($T_s = 360.0\text{ K}$):
- Trailing-edge Reynolds number: $Re_L = \frac{12.0 \times 0.500}{1.60 \times 10^{-5}} = 3.75 \times 10^5 < 5 \times 10^5$ (entire plate laminar).
- Average Nusselt number: $\overline{Nu}_L = 0.664\,(3.75 \times 10^5)^{1/2}\,(0.710)^{1/3} = 362.7$.
- Average convection coefficient and heat flux: $\bar{h}_L = \frac{362.7 \times 0.0260}{0.500} = 18.86\text{ W}/(\text{m}^2\cdot\text{K})$, and $q'' = 18.86(360.0 - 300.0) = 1131.6\text{ W/m}^2$.
- Increasing plate length to $L = 1.20\text{ m}$ gives $Re_L = 9.00 \times 10^5$ (mixed regime): $\overline{Nu}_L = (0.037(9.00 \times 10^5)^{0.8} - 871)(0.710)^{1/3} = 1137.0$, lifting $\bar{h}_L = 24.64\text{ W}/(\text{m}^2\cdot\text{K})$ despite the longer plate.

## 5. Model Assumptions and Scope Boundaries

Boundary-layer correlations assume low-Mach incompressible flow, smooth surfaces, negligible buoyancy ($Gr/Re^2 \ll 1$), and zero radiative coupling. Empirical bluff-body exponents carry typical $\pm 15\%$–$25\%$ correlation uncertainty. Synthetic pedagogical models only.
