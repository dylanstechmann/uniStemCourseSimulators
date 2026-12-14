# Two-Phase Pressure Drop: Homogeneous Equilibrium, Separated Flow, and Lockhart–Martinelli

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Separated-Flow Axial Momentum Components

Vapor generation along a boiling nuclear subchannel sharply reduces mixture density, accelerating the flow and increasing wall shear per unit mass flux. Integrating the steady 1D two-phase momentum equation from inlet ($x = 0$, saturated liquid) to exit quality $x$ splits the total pressure drop into friction, acceleration, and gravity:

$$\Delta p_{\text{tp}} = \Delta p_{\text{fric,tp}} + \Delta p_{\text{acc}} + \Delta p_{\text{grav}}.$$

Under **separated flow**, the void-weighted hydrostatic density is $\bar{\rho} = \alpha \rho_g + (1 - \alpha)\rho_f$, giving elevation pressure drop $\Delta p_{\text{grav}} = \int_0^L \bar{\rho}(z) g\,dz$. Because the two phases travel at different velocities, the momentum-flux specific volume is $v' = \frac{x^2}{\alpha \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)\rho_f}$, which differs from the HEM mixture specific volume $v_m = \frac{x}{\rho_g} + \frac{1 - x}{\rho_f}$ whenever slip ratio $S \ne 1$. In the HEM limit ($S = 1$), acceleration drop from saturated liquid inlet ($x_{\text{in}} = 0$) to exit quality $x$ simplifies directly to:

$$\Delta p_{\text{acc,HEM}} = G^2 \left(\frac{1}{\rho_{m,\text{out}}} - \frac{1}{\rho_f}\right) = G^2 x \left(\frac{1}{\rho_g} - \frac{1}{\rho_f}\right).$$

Notice that in condensation ($x_{\text{out}} < x_{\text{in}}$), deceleration makes $\Delta p_{\text{acc}} < 0$ (pressure recovery), whereas in boiling $\Delta p_{\text{acc}} > 0$.

## 2. Lockhart–Martinelli Multiplier and Chisholm Correlation

To model two-phase frictional pressure drop without solving interfacial shear explicitly, Lockhart and Martinelli introduced the ratio of single-phase liquid-only to vapor-only friction gradients. For **turbulent liquid and turbulent vapor** ($tt$ regime with Blasius $n = 0.20$ exponent), the Martinelli parameter $X_{tt}$ and Chisholm two-phase friction multiplier $\phi_f^2$ are:

$$X_{tt}^2 = \left(\frac{1 - x}{x}\right)^{1.8} \left(\frac{\rho_g}{\rho_f}\right) \left(\frac{\mu_f}{\mu_g}\right)^{0.20}, \qquad \phi_f^2 = 1 + \frac{C}{X_{tt}} + \frac{1}{X_{tt}^2}, \qquad \left(\frac{dp}{dz}\right)_{\text{tp},f} = \phi_f^2 \left(\frac{dp}{dz}\right)_f,$$

where $C = 20$ characterizes turbulent–turbulent flow and $(dp/dz)_f = f_f \frac{G^2(1-x)^2}{2 D_h \rho_f}$ is the friction gradient of the liquid phase flowing alone at mass flux $G(1 - x)$. When increasing steam quality causes total channel $\Delta p$ to drop faster than $G^2$ decreases at low flow—creating a negative slope $\partial \Delta p / \partial G < 0$ on the demand curve—parallel boiling channels can suffer **Ledinegg static flow excursion**.

## 3. Worked Example: Synthetic HEM Acceleration and Lockhart–Martinelli Multiplier

Consider saturated boiling from $x_{\text{in}} = 0$ to $x = 0.160$ at $G = 2000\text{ kg/(m}^2\cdot\text{s)}$ with $\rho_f = 740.0\text{ kg/m}^3$, $\rho_g = 36.0\text{ kg/m}^3$, $\mu_f = 9.00 \times 10^{-5}\text{ Pa}\cdot\text{s}$, and $\mu_g = 1.80 \times 10^{-5}\text{ Pa}\cdot\text{s}$:

1. **HEM exit density and acceleration drop:**
   $$\frac{1}{\rho_{m,\text{out}}} = \frac{0.160}{36.0} + \frac{0.840}{740.0} = 5.5796 \times 10^{-3}\text{ m}^3/\text{kg} \implies \rho_{m,\text{out}} = 179.22\text{ kg/m}^3,$$
   $$\Delta p_{\text{acc,HEM}} = (2000)^2 (0.160)\left(\frac{1}{36.0} - \frac{1}{740.0}\right) = 16.913\text{ kPa}.$$
2. **Martinelli parameter and Chisholm multiplier ($C = 20$):**
   $$X_{tt}^2 = \left(\frac{0.840}{0.160}\right)^{1.8}\left(\frac{36.0}{740.0}\right)\left(\frac{9.00 \times 10^{-5}}{1.80 \times 10^{-5}}\right)^{0.20} = (19.839)(0.048649)(1.3797) = 1.3316,$$
   $$X_{tt} = 1.1539, \qquad \phi_f^2 = 1 + \frac{20}{1.1539} + \frac{1}{1.3316} = 19.084.$$
   Thus two-phase friction is $19.08\times$ the superficial liquid-alone gradient at $G(1 - x)$.

## 4. Assumptions and Boundaries

The Lockhart–Martinelli $C = 20$ correlation assumes steady adiabatic or slowly varying quality without spacer-grid wake interactions or thermal non-equilibrium flashing. Separated momentum equations require empirical void closure ($S$ or drift-flux) to prevent numerical ill-posedness in transient solvers. All property sets are synthetic pedagogical models.
