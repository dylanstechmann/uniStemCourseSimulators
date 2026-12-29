# Natural Convection and Phase-Change Heat Transfer

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no boiler pressure-safety certification or reactor departure-from-nucleate-boiling qualification claims.

## 1. Self-Generated Buoyant Plumes vs. Latent Phase-Change Transport

Unlike forced convection driven by an external pump or blower, **natural (free) convection** generates its own velocity field when temperature-induced density gradients interact with gravity $g$, coupling the momentum and thermal energy equations bidirectionally. Typical gas natural-convection coefficients remain modest ($h \sim 2\text{–}25\text{ W}/(\text{m}^2\cdot\text{K})$). By contrast, **boiling** and **condensation** absorb or release large latent enthalpies of vaporization ($h_{fg} \sim 2.26 \times 10^6\text{ J/kg}$ for water at $1\text{ atm}$) across thin interfacial liquid films or nucleating micro-layers, yielding coefficients $h \sim 3 \times 10^3\text{–}10^5\text{ W}/(\text{m}^2\cdot\text{K})$—three to four orders of magnitude larger.

## 2. First-Principles Derivation

### 2.1 Boussinesq Natural-Convection Coupling and $Ra^{1/4}$ vs. $Ra^{1/3}$ Scaling

Consider a vertical isothermal plate at $T_s > T_\infty$ immersed in a quiescent fluid of ambient density $\rho_\infty$. Along the vertical upward axis $x$, the far-field hydrostatic pressure gradient is $\partial p / \partial x = -\rho_\infty g$. Applying the **Boussinesq approximation**—treating density as constant $\rho_\infty$ everywhere *except* in the gravitational body force where $\rho_\infty - \rho \approx \rho_\infty \beta (T - T_\infty)$ with volumetric expansion coefficient $\beta = -\frac{1}{\rho}\left(\frac{\partial \rho}{\partial T}\right)_p$ ($\beta = 1/T$ for an ideal gas)—cancels hydrostatic pressure and couples momentum directly to temperature:

$$u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = g\beta(T - T_\infty) + \nu\frac{\partial^2 u}{\partial y^2}, \qquad u\frac{\partial T}{\partial x} + v\frac{\partial T}{\partial y} = \alpha\frac{\partial^2 T}{\partial y^2}.$$

Non-dimensionalizing by height $L$, buoyant velocity scale $u_b = \sqrt{g\beta(T_s - T_\infty)L}$, and $\Delta T = T_s - T_\infty$ introduces the **Grashof number** $Gr_L$ (buoyancy-to-viscous ratio) and **Rayleigh number** $Ra_L = Gr_L Pr$:

$$Gr_L = \frac{g \beta (T_s - T_\infty) L^3}{\nu^2}, \qquad Ra_L = Gr_L\,Pr = \frac{g \beta (T_s - T_\infty) L^3}{\nu \alpha}.$$

For laminar vertical boundary layers with $Pr \gtrsim 1$ (gases and liquids), thermal advection balances conduction across thermal layer $\delta_t$ ($u_c \Delta T / x \sim \alpha \Delta T / \delta_t^2 \implies u_c \sim \alpha x / \delta_t^2$), while buoyancy balances viscous shear across the same scale ($g\beta\Delta T \sim \nu u_c / \delta_t^2$). Eliminating $u_c$ proves the classic laminar quarter-power scaling:

$$\nu \frac{\alpha x}{\delta_t^4} \sim g\beta\Delta T \implies \left(\frac{\delta_t}{x}\right)^4 \sim \frac{\nu \alpha}{g\beta\Delta T x^3} = \frac{1}{Ra_x} \implies Nu_x = \frac{h_x x}{k_f} \sim \frac{x}{\delta_t} \sim Ra_x^{1/4}.$$

Above critical transition ($Ra_{L,c} \approx 10^9$), turbulent buoyant plumes mix vigorously near the wall, erasing dependence on global plate height $L$. Requiring $h = Nu_L k_f / L$ to scale as $L^0$ forces $Nu_L \propto L^1$; since $Ra_L \propto L^3$, turbulent natural convection must obey the one-third power law:

$$h \propto L^0 \implies Nu_L \propto Ra_L^{1/3} \qquad (Ra_L > 10^9).$$

Blending both asymptotes across $Ra_L \le 10^{12}$ yields the **Churchill–Chu correlation**:

$$\overline{Nu}_L = \left\{0.825 + \frac{0.387\,Ra_L^{1/6}}{\left[1 + (0.492/Pr)^{9/16}\right]^{8/27}}\right\}^2,$$

while for strictly laminar vertical plates ($Ra_L < 10^9$), $\overline{Nu}_L = 0.68 + 0.670\,Ra_L^{1/4}\left[1 + (0.492/Pr)^{9/16}\right]^{-4/9}$ is slightly tighter. When external flow $u_\infty$ coexists with buoyancy, comparing buoyant kinetic energy $g\beta\Delta T L$ against inertial $u_\infty^2$ gives the **Richardson number** $Ri = Gr_L / Re_L^2$: pure natural convection dominates when $Ri \gg 1$, forced convection when $Ri \ll 0.1$.

### 2.2 Nusselt Laminar Film-Condensation Derivation

Consider saturated stagnant vapor at $T_{\text{sat}}$ condensing onto a cool vertical isothermal plate ($T_s < T_{\text{sat}}$) of height $L$, forming a smooth gravity-driven liquid film of thickness $\delta(x)$ ($y = 0$ at wall, $y = \delta$ at vapor interface). Neglecting film inertia and interfacial vapor drag ($\partial u / \partial y|_{y=\delta} = 0$) with no-slip $u(0) = 0$, the vertical momentum balance inside the condensate film is:

$$\mu_l \frac{\partial^2 u}{\partial y^2} = -(\rho_l - \rho_v)g \implies u(y) = \frac{(\rho_l - \rho_v)g}{\mu_l}\left(\delta y - \frac{y^2}{2}\right).$$

Integrating velocity across $y \in [0, \delta]$ yields the condensate mass flow rate per unit plate width $\Gamma(x)$:

$$\Gamma(x) = \int_0^\delta \rho_l u(y)\,dy = \frac{\rho_l(\rho_l - \rho_v)g\,\delta^3}{3\mu_l}.$$

Assuming linear 1D conduction across the thin film ($q''_s(x) = k_l(T_{\text{sat}} - T_s)/\delta$) balances the latent plus subcooling enthalpy release per unit condensate mass $h'_{fg} = h_{fg} + 0.68\,c_{p,l}(T_{\text{sat}} - T_s)$ (Rohsenow's modified latent heat):

$$h'_{fg}\frac{d\Gamma}{dx} = \frac{k_l(T_{\text{sat}} - T_s)}{\delta} \implies \frac{\rho_l(\rho_l - \rho_v)g h'_{fg}}{\mu_l}\,\delta^2\frac{d\delta}{dx} = \frac{k_l(T_{\text{sat}} - T_s)}{\delta}.$$

Separating variables ($\delta^3\,d\delta$) and integrating from $\delta(0) = 0$ proves the exact quarter-power film growth and inverse-quarter-power $(\Delta T)^{-1/4}$ coefficient scaling:

$$\delta(x) = \left[\frac{4 k_l \mu_l (T_{\text{sat}} - T_s) x}{\rho_l(\rho_l - \rho_v) g h'_{fg}}\right]^{1/4} \propto x^{1/4}, \qquad h_x = \frac{k_l}{\delta(x)} \propto x^{-1/4}\,(T_{\text{sat}} - T_s)^{-1/4}.$$

Averaging $h_x \propto x^{-1/4}$ over $[0, L]$ multiplies $h_L$ by $\frac{4}{3}$, yielding $\frac{4}{3}\cdot 4^{-1/4} = \frac{2\sqrt{2}}{3} \approx 0.943$ and **Nusselt's analytical vertical-plate condensation law**:

$$\bar{h}_L = \frac{4}{3}\frac{k_l}{\delta(L)} = 0.943\left[\frac{\rho_l(\rho_l - \rho_v) g h'_{fg} k_l^3}{\mu_l (T_{\text{sat}} - T_s) L}\right]^{1/4}.$$

Integrating gravity component $g\sin\theta$ around a single horizontal tube of outer diameter $D$ replaces $0.943$ with $0.729$ and $L$ with $D$. Counterintuitively, increasing $\Delta T = T_{\text{sat}} - T_s$ *lowers* $\bar{h}$ because faster condensation thickens the insulating liquid film ($\delta \propto \Delta T^{1/4}$), though total heat flux $q'' = \bar{h}\Delta T \propto \Delta T^{3/4}$ still rises.

### 2.3 Pool-Boiling Regimes and Zuber Critical Heat Flux (CHF) Scaling

When a submerged surface rises above $T_{\text{sat}}$ by excess superheat $\Delta T_e = T_s - T_{\text{sat}}$, boiling progresses from single-phase natural convection ($\Delta T_e \lesssim 5\text{ K}$) into **nucleate boiling** (bubble nucleation at wall micro-cavities, Rohsenow scaling $q''_s \propto \Delta T_e^3$), peaking at **Critical Heat Flux (CHF)** before collapsing across unstable transition boiling to the insulating **Leidenfrost** film-boiling minimum.

In **Zuber's hydrodynamic CHF model**, escaping vapor forms vertical columns spaced by the **Rayleigh–Taylor instability** wavelength of a heavy liquid over light vapor, $\lambda_d \sim \left[\sigma / \left(g(\rho_l - \rho_v)\right)\right]^{1/2}$ (where $\sigma$ is surface tension). Liquid replenishment fails when counterflowing vapor jets reach the **Kelvin–Helmholtz** interfacial breakup velocity $u_{v,\text{crit}} \sim \left[\sigma / (\rho_v \lambda_d)\right]^{1/2} \sim \left[\sigma g (\rho_l - \rho_v) / \rho_v^2\right]^{1/4}$. Multiplying by vapor latent energy flux $\rho_v h_{fg}$ and the critical jet area fraction yields the **Zuber–Kutateladze CHF law**:

$$q''_{\max} = C_{\text{CHF}}\,h_{fg}\,\rho_v^{1/2}\left[\sigma g (\rho_l - \rho_v)\right]^{1/4},$$

with theoretical $C_{\text{CHF}} = \pi / 24 \approx 0.131$ (Zuber) and $0.149$ (Lienhard–Dhir refined large horizontal flat plate).

## 3. Quantitative Scaling and Regime Comparison

| Buoyant / Phase-Change Mode | Governing Criterion | Analytical / Empirical Scaling | Dependence on $\Delta T$ and $L$ | Dominant Physical Control |
| --- | --- | --- | --- | --- |
| Laminar natural convection | $Ra_L < 10^9$ | $Nu_L \propto Ra_L^{1/4}$ | $h \propto \Delta T^{1/4} L^{-1/4}$ | Buoyancy balanced by laminar viscous drag |
| Turbulent natural convection | $Ra_L > 10^9$ | $Nu_L \propto Ra_L^{1/3}$ | $h \propto \Delta T^{1/3} L^0$ | Local wall-plume shedding independent of $L$ |
| Nucleate pool boiling | $\Delta T_{\text{ONB}} < \Delta T_e < \Delta T_{\text{CHF}}$ | Rohsenow: $q''_s \propto \Delta T_e^3$ | $h \propto \Delta T_e^2$, $L$-independent | Micro-layer evaporation & cavity nucleation |
| Pool boiling CHF (Zuber) | Hydrodynamic jet flooding | $C_{\text{CHF}} h_{fg} \rho_v^{1/2}[\sigma g(\rho_l - \rho_v)]^{1/4}$ | Independent of wall $\Delta T_e$ | Taylor/Helmholtz vapor-column instability |
| Laminar film condensation | $Re_\delta = 4\Gamma / \mu_l < 30$ | $\bar{h}_L = 0.943[\rho_l(\rho_l-\rho_v)g h'_{fg}k_l^3/(\mu_l \Delta T L)]^{1/4}$ | $\bar{h}_L \propto \Delta T^{-1/4} L^{-1/4}$ | Conduction across draining laminar liquid film |
| Wavy / turbulent condensation | $Re_\delta > 30$ (wavy), $> 1800$ (turb) | Kapitza waves boost $h$ $20\%$+; turb rises with $L$ | $\bar{h}$ increases at high $Re_\delta$ | Interfacial ripple thinning and film turbulence |

## 4. Worked Example: Vertical Plate Natural Convection and Laminar Condensation

Consider a vertical plate ($L = 0.600\text{ m}$, $T_s = 360.0\text{ K}$) in quiescent ideal-gas air at $T_\infty = 300.0\text{ K}$ ($T_f = 330.0\text{ K}$, $\beta = 1/330.0\text{ K}^{-1}$, $\nu = 1.88 \times 10^{-5}\text{ m}^2/\text{s}$, $\alpha = 2.66 \times 10^{-5}\text{ m}^2/\text{s}$, $k_f = 0.0284\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.707$, $g = 9.81\text{ m/s}^2$):
- Rayleigh number: $Ra_L = \frac{9.81(1/330.0)(60.0)(0.600)^3}{1.88 \times 10^{-5} \times 2.66 \times 10^{-5}} = 7.704 \times 10^8 < 10^9$ (upper laminar range).
- Laminar Churchill–Chu gives $\overline{Nu}_L = 0.68 + 0.670(7.704 \times 10^8)^{1/4}\left[1 + (0.492/0.707)^{9/16}\right]^{-4/9} = 86.31$, so $\bar{h}_L = \frac{86.31 \times 0.0284}{0.600} = 4.085\text{ W}/(\text{m}^2\cdot\text{K})$.

For a horizontal tube ($D = 0.025\text{ m}$, $T_s = 353.0\text{ K}$) condensing synthetic vapor at $T_{\text{sat}} = 373.0\text{ K}$ ($\rho_l = 965\text{ kg/m}^3$, $\rho_v = 0.60\text{ kg/m}^3$, $h'_{fg} = 2.28 \times 10^6\text{ J/kg}$, $k_l = 0.675\text{ W}/(\text{m}\cdot\text{K})$, $\mu_l = 3.15 \times 10^{-4}\text{ Pa}\cdot\text{s}$):
- $\bar{h}_D = 0.729\left[\frac{965(964.4)(9.81)(2.28 \times 10^6)(0.675)^3}{3.15 \times 10^{-4}(20.0)(0.025)}\right]^{1/4} = 10{,}351\text{ W}/(\text{m}^2\cdot\text{K})$—more than $2500\times$ higher than natural convection in air.

## 5. Model Breakdown and Experimental Confounders

- **Noncondensable gas poisoning in condensation:** Even $1\%$ bulk air mixed into steam accumulates at the liquid–vapor interface as vapor condenses, creating a diffusive mass-transfer barrier that depresses interfacial $T_{\text{sat}}(p_v)$ and slashes measured $h$ by $50\%$ or more below Nusselt's pure-vapor prediction.
- **Film waviness ($Re_\delta > 30$) and interfacial vapor shear:** Gravity-driven films develop capillary ripples above $Re_\delta \approx 30$ (enhancing $h$ by $\sim 20\%$ via transient film thinning), while high-velocity downward vapor flow thins the film via interfacial shear and upward vapor can flood the channel.
- **Surface wettability, hysteresis, and boiling crisis burnout:** Nucleate boiling curves depend sensitively on microscopic cavity roughness and contact angle (hydrophobic coatings shift nucleation onset lower while degrading CHF via premature vapor blanketing); under imposed heat flux $q''$, crossing $q''_{\max}$ triggers a catastrophic temperature jump directly onto the film-boiling branch.
- **Boussinesq breakdown at large $\Delta T / T_\infty$:** When $(T_s - T_\infty)/T_\infty \gtrsim 0.2$ in gases, variable density, viscosity, and conductivity distort the boundary layer, while thermal radiation to enclosure walls easily exceeds gas natural convection ($h_{\text{rad}} \gtrsim 6\text{ W}/(\text{m}^2\cdot\text{K})$ vs. $4\text{ W}/(\text{m}^2\cdot\text{K})$).
- **Tube-bundle condensate inundation:** In vertical banks of $N$ horizontal condenser tubes, liquid dripping onto lower tubes thickens downstream films, reducing bundle-average $\bar{h}_{D,N} \approx \bar{h}_{D,1} N^{-1/4}$ relative to a single tube.

All fluid properties, surface conditions, and dimensions above are synthetic teaching parameters without boiler pressure-safety certification or reactor departure-from-nucleate-boiling qualification claims.
