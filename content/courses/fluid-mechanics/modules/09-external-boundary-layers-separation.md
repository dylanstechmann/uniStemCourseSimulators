# External Boundary Layers: Blasius Laminar Solution, Von Karman Momentum Integral, and Separation

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no flight-vehicle airworthiness or CFD certification claims.

## 1. Prandtl Boundary-Layer Scaling and Integral Thicknesses

At high Reynolds numbers ($\mathrm{Re}_L = U_\infty L / \nu \gg 1$), viscous diffusion from a solid wall remains confined to a thin **boundary layer** of thickness $\delta(x) \ll x$, while the outer flow behaves nearly inviscidly and sets the edge velocity $U_e(x)$ and streamwise pressure gradient $dp/dx = -\rho U_e dU_e/dx$. Across the thin layer, wall-normal pressure variation vanishes ($\partial p/\partial y \approx 0$). Three integral thicknesses characterize boundary-layer structure:
1. **99% disturbance thickness $\delta$:** wall distance where $u(x, \delta) = 0.99\,U_e$.
2. **Displacement thickness $\delta^*$:** outward streamline shift representing the mass-flux deficit:
   $$\delta^* = \int_0^\infty \left(1 - \frac{u}{U_e}\right) dy.$$
3. **Momentum thickness $\theta$:** momentum-flux deficit governing friction drag, with shape factor $H = \delta^* / \theta$:
   $$\theta = \int_0^\infty \frac{u}{U_e}\left(1 - \frac{u}{U_e}\right) dy.$$

## 2. Blasius Flat-Plate Solution and Turbulent Correlations

For zero-pressure-gradient ($dp/dx = 0$) laminar flow over a smooth flat plate, Blasius's similarity solution gives exact analytical scalings up to transition ($\mathrm{Re}_{x,\text{crit}} \approx 5 \times 10^5$):
$$\frac{\delta}{x} = \frac{5.0}{\sqrt{\mathrm{Re}_x}}, \qquad \frac{\delta^*}{x} = \frac{1.721}{\sqrt{\mathrm{Re}_x}}, \qquad \frac{\theta}{x} = \frac{0.664}{\sqrt{\mathrm{Re}_x}}, \qquad C_{f,x} = \frac{\tau_w}{\frac{1}{2}\rho U_\infty^2} = \frac{0.664}{\sqrt{\mathrm{Re}_x}},$$
with $H = 2.59$ and plate-averaged laminar drag coefficient $C_{D,f} = 1.328 / \sqrt{\mathrm{Re}_L}$. For fully turbulent flat-plate boundary layers approximated by the $1/7$-power profile $u/U_\infty = (y/\delta)^{1/7}$, Prandtl's semi-empirical correlations give:
$$\frac{\delta}{x} = \frac{0.37}{\mathrm{Re}_x^{1/5}}, \qquad C_{f,x} = \frac{0.0592}{\mathrm{Re}_x^{1/5}}, \qquad C_{D,f} = \frac{0.074}{\mathrm{Re}_L^{1/5}}, \qquad H \approx 1.3\text{–}1.4.$$

## 3. First-Principles Derivation

### A. Prandtl Boundary-Layer Order-of-Magnitude Scaling

Start from steady, 2D incompressible continuity and Navier–Stokes equations over a surface of length $L$ with thin shear layer $\delta \ll L$:
$$\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} = 0, \qquad u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = -\frac{1}{\rho}\frac{\partial p}{\partial x} + \nu\left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right),$$
$$u\frac{\partial v}{\partial x} + v\frac{\partial v}{\partial y} = -\frac{1}{\rho}\frac{\partial p}{\partial y} + \nu\left(\frac{\partial^2 v}{\partial x^2} + \frac{\partial^2 v}{\partial y^2}\right).$$
With $x \sim L$, $y \sim \delta$, and $u \sim U_\infty$, continuity requires $v / \delta \sim U_\infty / L \implies v \sim U_\infty (\delta / L) \ll U_\infty$. In $x$-momentum, both convective terms scale as $U_\infty^2 / L$, while streamwise viscous diffusion $\nu\,\partial^2 u / \partial x^2 \sim \nu U_\infty / L^2$ is smaller than wall-normal diffusion $\nu\,\partial^2 u / \partial y^2 \sim \nu U_\infty / \delta^2$ by $(\delta/L)^2 \ll 1$ and drops out. Balancing inertia against wall-normal viscous diffusion proves Prandtl's universal laminar scaling:
$$\frac{U_\infty^2}{L} \sim \nu\frac{U_\infty}{\delta^2} \implies \frac{\delta}{L} \sim \mathrm{Re}_L^{-1/2}, \qquad \frac{\delta(x)}{x} \sim \mathrm{Re}_x^{-1/2}.$$
Substituting $v \sim U_\infty\delta/L$ and $\nu \sim U_\infty \delta^2 / L$ into $y$-momentum shows every inertial and viscous term scales at most as $U_\infty^2 \delta / L^2$, so $\frac{\partial p}{\partial y} \sim \rho U_\infty^2 \frac{\delta}{L^2}$. Integrating across $y \in [0, \delta]$ bounds the cross-layer pressure variation to $\Delta p_y / (\rho U_\infty^2) \sim (\delta/L)^2 = \mathrm{Re}_L^{-1} \ll 1$. Thus pressure is **imprinted** onto the wall directly from the outer inviscid flow: $p(x, y) \approx p_e(x)$ and $dp/dx = -\rho U_e dU_e/dx$.

### B. Blasius Similarity ODE and Exact Wall-Shear Formula

For zero pressure gradient ($dp/dx = 0$), the Prandtl PDEs lack a geometric length scale, inviting similarity coordinate $\eta = y\sqrt{\frac{U_\infty}{\nu x}}$ and stream function $\psi(x, y) = \sqrt{\nu U_\infty x}\,f(\eta)$. Differentiating $\psi$ satisfies continuity identically and gives:
$$u = \frac{\partial\psi}{\partial y} = U_\infty f'(\eta), \qquad v = -\frac{\partial\psi}{\partial x} = \frac{1}{2}\sqrt{\frac{\nu U_\infty}{x}}\left(\eta f' - f\right).$$
Computing $\frac{\partial u}{\partial x} = -\frac{U_\infty \eta}{2x}f''$, $\frac{\partial u}{\partial y} = U_\infty\sqrt{\frac{U_\infty}{\nu x}}f''$, and $\frac{\partial^2 u}{\partial y^2} = \frac{U_\infty^2}{\nu x}f'''$, then substituting into $u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = \nu\frac{\partial^2 u}{\partial y^2}$, cancels the $\eta f' f''$ terms and reduces the PDE to the nonlinear third-order **Blasius ODE**:
$$2 f'''(\eta) + f(\eta) f''(\eta) = 0, \qquad f(0) = 0,\quad f'(0) = 0,\quad f'(\infty) = 1.$$
Numerical shooting yields $f''(0) = 0.33206$, $f'(4.91) = 0.99$ ($\delta/x \approx 5.0/\sqrt{\mathrm{Re}_x}$), and $\lim_{\eta\to\infty}(\eta - f(\eta)) = 1.7208$. Wall shear stress follows directly from $f''(0)$:
$$\tau_w(x) = \mu\left.\frac{\partial u}{\partial y}\right|_{y=0} = \mu U_\infty\sqrt{\frac{U_\infty}{\nu x}}\,f''(0) \implies C_{f,x} = \frac{\tau_w}{\frac{1}{2}\rho U_\infty^2} = \frac{2 f''(0)}{\sqrt{\mathrm{Re}_x}} = \frac{0.6641}{\sqrt{\mathrm{Re}_x}}.$$
Averaging $C_{f,x}$ over plate length $L$ gives $C_{D,f} = \frac{1}{L}\int_0^L 0.6641\,(\frac{\nu}{U_\infty x})^{1/2}\,dx = 2 C_{f,L} = 1.328 / \sqrt{\mathrm{Re}_L}$.

### C. Von Karman Momentum Integral Equation and Separation Curvature Proof

Subtracting continuity multiplied by $u$ from the Prandtl $x$-momentum equation and substituting $-dp/dx = \rho U_e dU_e/dx$ yields:
$$\frac{\partial}{\partial x}\!\left\{u(U_e - u)\right\} + \frac{\partial}{\partial y}\!\left\{v(U_e - u)\right\} + (U_e - u)\frac{dU_e}{dx} = -\nu\frac{\partial^2 u}{\partial y^2} \quad \text{(with sign aligned to }\tau_w\text{)}.$$
Integrating from the wall ($y = 0$, where $u = v = 0$ and $\mu\partial u/\partial y = \tau_w$) to $y \to \infty$ (where $U_e - u = 0$ and $\partial u/\partial y = 0$) eliminates the $v$-flux term completely and expresses the remaining integrals directly in terms of $\theta$ and $\delta^*$:
$$\frac{d}{dx}\!\left(U_e^2 \theta\right) + \delta^* U_e \frac{dU_e}{dx} = \frac{\tau_w}{\rho}.$$
Expanding $\frac{d}{dx}(U_e^2\theta) = U_e^2\frac{d\theta}{dx} + 2 U_e\theta\frac{dU_e}{dx}$ and dividing by $U_e^2$ proves the **von Karman momentum integral equation** (exact for both laminar and turbulent thin layers):
$$\frac{\tau_w}{\rho U_e^2} = \frac{C_f}{2} = \frac{d\theta}{dx} + (2 + H)\frac{\theta}{U_e}\frac{dU_e}{dx}.$$
When $dU_e/dx = 0$, $C_{f,x}/2 = d\theta/dx$, proving total single-sided drag $F_D = \rho U_\infty^2 W \theta(L)$.

Finally, evaluating the Prandtl $x$-momentum equation directly on the stationary wall ($y = 0$, where $u = v = 0$) yields the exact **wall-curvature separation criterion**:
$$\left.\mu\frac{\partial^2 u}{\partial y^2}\right|_{y=0} = \frac{dp}{dx}.$$
In a favorable gradient ($dp/dx < 0$), $\partial^2 u/\partial y^2 < 0$ across the whole profile, keeping it convex and attached. Under an **adverse pressure gradient** ($dp/dx > 0$, decelerating outer flow), $\partial^2 u/\partial y^2|_{y=0} > 0$ whereas near the outer edge $\partial^2 u/\partial y^2 < 0$; by continuity, an inflection point ($\partial^2 u/\partial y^2 = 0$) must exist inside the boundary layer (making it inviscidly unstable by Rayleigh's theorem). Sustained deceleration drives wall shear to zero ($\left.\partial u/\partial y\right|_{y=0} = 0$)—the exact **separation point**—beyond which reverse backflow detaches the layer into a wide turbulent wake.

## 4. Quantitative Scaling & Regime Comparison

| Boundary-Layer Regime | Reynolds / Pressure Criterion | Thickness Growth ($\delta/x$) | Local Skin Friction ($C_{f,x}$) | Shape Factor ($H$) & Separation Resistance |
| --- | --- | --- | --- | --- |
| Laminar Blasius ($dp/dx = 0$) | $10^2 \ll \mathrm{Re}_x < 5 \times 10^5$ | $5.0\,\mathrm{Re}_x^{-1/2}$ | $0.664\,\mathrm{Re}_x^{-1/2}$ | $H = 2.59$; separates readily under $dp/dx > 0$ |
| Laminar favorable ($dp/dx < 0$) | Falkner–Skan $\beta_H > 0$ | Thinner than Blasius | Higher than Blasius | $H < 2.59$; strongly stabilized against separation |
| Laminar adverse ($dp/dx > 0$) | Thwaites $\lambda_\theta \to -0.090$ | Rapid thickening | Drops toward $0$ | $H \to 3.55$; imminent laminar separation |
| Turbulent $1/7$-power ($dp/dx = 0$) | $5 \times 10^5 < \mathrm{Re}_x \lesssim 10^7$ | $0.37\,\mathrm{Re}_x^{-1/5}$ | $0.0592\,\mathrm{Re}_x^{-1/5}$ | $H \approx 1.3\text{–}1.4$; resists strong $dp/dx > 0$ |
| Separated wake region | $\tau_w \le 0$ downstream of detachment | $\delta \sim O(L)$ (thick) | Negative reverse wall shear | Prandtl $\partial p/\partial y = 0$ breaks down |

## 5. Worked Example: Synthetic Laminar Flat-Plate Boundary Layer

Air ($\nu = 1.50 \times 10^{-5}\text{ m}^2/\text{s}$) flows over a smooth flat plate at $U_\infty = 6.00\text{ m/s}$. Evaluate boundary-layer thicknesses at $x = 0.500\text{ m}$:
1. **Local Reynolds number:** $\mathrm{Re}_x = \frac{6.00 \times 0.500}{1.50 \times 10^{-5}} = 2.00 \times 10^5 < 5 \times 10^5$ (laminar regime).
2. **Thicknesses:**
   $$\delta = \frac{5.0 \times 0.500}{\sqrt{2.00 \times 10^5}} = 5.590\text{ mm}, \qquad \delta^* = \frac{1.721 \times 0.500}{\sqrt{2.00 \times 10^5}} = 1.924\text{ mm}, \qquad \theta = \frac{0.664 \times 0.500}{\sqrt{2.00 \times 10^5}} = 0.742\text{ mm}.$$
3. **Shape factor check:** $H = \delta^* / \theta = 1.924 / 0.742 = 2.59$, matching exact Blasius theory.

## 6. Model Breakdown & Experimental Confounders

1. **Freestream turbulence and bypass transition:** Textbook $\mathrm{Re}_{x,\text{crit}} \approx 5 \times 10^5$ assumes quiet freestreams ($Tu < 0.1\%$); typical wind-tunnel turbulence ($Tu \approx 1\text{–}3\%$) or leading-edge roughness trips transition as early as $\mathrm{Re}_x \approx 10^5$, raising skin drag abruptly.
2. **Leading-edge singularity and displacement interaction:** As $x \to 0$, Blasius predicts $\tau_w \propto x^{-1/2} \to \infty$ and violates $\delta \ll x$ whenever $\mathrm{Re}_x \lesssim 100$; finite leading-edge thickness also creates a local stagnation pressure gradient absent from the zero-thickness plate model.
3. **Laminar separation bubbles:** On moderate-$\mathrm{Re}$ airfoils, a laminar layer may separate under $dp/dx > 0$, transition to turbulence in the detached shear layer, and reattach downstream—a nonlinear interaction missed by single-regime correlations.
4. **3D crossflow and compressibility heating:** Swept wings exhibit spanwise pressure gradients inducing crossflow instabilities, while high-Mach boundary layers experience viscous recovery heating that alters near-wall $\mu(T)$ and $\rho(T)$.

All flat-plate boundary layers here are synthetic teaching models and provide no flight-vehicle airworthiness qualification, CFD certification, or clinical aerodynamic guidance.
