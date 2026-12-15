# External Boundary Layers: Blasius Laminar Solution, Von Karman Momentum Integral, and Separation

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no flight-vehicle airworthiness or CFD certification claims.

## 1. Prandtl Boundary-Layer Scaling and Integral Thicknesses

At high Reynolds numbers ($Re_L = U_\infty L / \nu \gg 1$), viscous diffusion from a solid wall remains confined to a thin **boundary layer** of thickness $\delta(x) \ll x$, while the outer flow behaves nearly inviscidly and sets the edge velocity $U_e(x)$ and streamwise pressure gradient $dp/dx = -\rho U_e dU_e/dx$. Balancing convective inertia $\rho U^2 / x$ against cross-stream viscous diffusion $\mu U / \delta^2$ reveals the universal laminar scaling $\delta / x \sim Re_x^{-1/2}$. Across the thin layer, wall-normal pressure variation vanishes ($\partial p/\partial y \approx 0$).

Three thickness definitions quantify boundary-layer structure:
1. **99% disturbance thickness $\delta$:** wall distance where $u(x, \delta) = 0.99\,U_e$.
2. **Displacement thickness $\delta^*$:** outward streamline shift representing the mass-flux deficit:
   $$\delta^* = \int_0^\infty \left(1 - \frac{u}{U_e}\right) dy.$$
3. **Momentum thickness $\theta$:** momentum-flux deficit governing total friction drag:
   $$\theta = \int_0^\infty \frac{u}{U_e}\left(1 - \frac{u}{U_e}\right) dy, \qquad H = \frac{\delta^*}{\theta} \text{ (shape factor)}.$$

## 2. Blasius Flat-Plate Solution and the Von Karman Momentum Integral

For zero-pressure-gradient ($dp/dx = 0$) laminar flow over a smooth flat plate, Blasius's similarity transformation $\eta = y \sqrt{U_\infty / (\nu x)}$ reduces the Prandtl PDEs to $2 f''' + f f'' = 0$, giving exact analytical scalings:
$$\frac{\delta}{x} = \frac{5.0}{\sqrt{Re_x}}, \qquad \frac{\delta^*}{x} = \frac{1.721}{\sqrt{Re_x}}, \qquad \frac{\theta}{x} = \frac{0.664}{\sqrt{Re_x}}, \qquad C_{f,x} = \frac{\tau_w}{\frac{1}{2}\rho U_\infty^2} = \frac{0.664}{\sqrt{Re_x}},$$
with shape factor $H = 2.59$ and plate-averaged drag coefficient $C_{D,f} = 1.328 / \sqrt{Re_L}$ for laminar flow up to transition ($Re_{x,\text{crit}} \approx 5 \times 10^5$).

Integrating the boundary-layer equations across $y$ produces the **Von Karman momentum integral equation**, valid for both laminar and turbulent boundary layers:
$$\frac{\tau_w}{\rho U_e^2} = \frac{C_f}{2} = \frac{d\theta}{dx} + (2 + H)\frac{\theta}{U_e}\frac{dU_e}{dx}.$$
When $dU_e/dx = 0$ (flat plate), $C_f / 2 = d\theta / dx$, so the total friction drag on a plate of length $L$ and width $W$ equals $F_D = \rho U_\infty^2 W \theta(L)$. For fully turbulent flat-plate boundary layers using the 1/7th-power velocity profile ($u/U_\infty = (y/\delta)^{1/7}$), Prandtl's semi-empirical correlations give:
$$\frac{\delta}{x} = \frac{0.37}{Re_x^{1/5}}, \qquad C_{f,x} = \frac{0.0592}{Re_x^{1/5}}, \qquad C_{D,f} = \frac{0.074}{Re_L^{1/5}}.$$

## 3. Adverse Pressure Gradients and Boundary-Layer Separation

Near the wall ($y = 0$), where $u = v = 0$, the boundary-layer momentum equation simplifies to the wall curvature identity:
$$\left.\mu \frac{\partial^2 u}{\partial y^2}\right|_{y=0} = \frac{dp}{dx}.$$
In a **favorable** pressure gradient ($dp/dx < 0$), velocity curvature is negative throughout the layer and flow remains attached. In an **adverse** pressure gradient ($dp/dx > 0$, decelerating outer flow such as on the rear half of a cylinder or stalled airfoil), $\partial^2 u/\partial y^2|_{0} > 0$ forces an inflection point inside the profile. If deceleration persists, wall shear reaches zero ($\partial u/\partial y|_{y=0} = 0$) at the **separation point**, detaching the boundary layer into a broad, low-pressure turbulent wake. Turbulent boundary layers carry higher near-wall momentum ($H \approx 1.3\text{–}1.4$ vs $2.59$ laminar) and therefore resist separation much longer than laminar layers.

## 4. Worked Example: Synthetic Laminar Flat-Plate Boundary Layer

Air ($\nu = 1.50 \times 10^{-5}\text{ m}^2/\text{s}$) flows over a smooth flat plate at $U_\infty = 6.00\text{ m/s}$. Evaluate boundary-layer thicknesses at $x = 0.500\text{ m}$:
1. **Local Reynolds number:** $Re_x = \frac{6.00 \times 0.500}{1.50 \times 10^{-5}} = 2.00 \times 10^5 < 5 \times 10^5$ (laminar regime).
2. **Thicknesses:**
   $$\delta = \frac{5.0 \times 0.500}{\sqrt{2.00 \times 10^5}} = 5.590\text{ mm}, \qquad \delta^* = \frac{1.721 \times 0.500}{\sqrt{2.00 \times 10^5}} = 1.924\text{ mm}, \qquad \theta = \frac{0.664 \times 0.500}{\sqrt{2.00 \times 10^5}} = 0.742\text{ mm}.$$
3. **Shape factor check:** $H = \delta^* / \theta = 1.924 / 0.742 = 2.59$.

## 5. Model Assumptions and Scope Boundaries

Blasius and 1/7th-power correlations assume smooth walls, zero freestream turbulence, incompressible flow, and zero pressure gradient. Near the leading edge ($Re_x < 100$) or downstream of separation, thin-layer assumptions ($\delta \ll x$, $\partial p/\partial y \approx 0$) break down and full elliptic Navier–Stokes modeling is required.
