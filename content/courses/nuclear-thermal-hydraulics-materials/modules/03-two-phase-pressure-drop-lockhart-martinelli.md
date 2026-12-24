# Two-Phase Pressure Drop: Homogeneous Equilibrium, Separated Flow, and Lockhart–Martinelli

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Separated-Flow Axial Momentum Components

Vapor generation along a boiling nuclear subchannel converts dense liquid into low-density steam, expanding mixture specific volume by more than an order of magnitude. Unlike incompressible single-phase flow, phase change drives continuous spatial acceleration, lightens the hydrostatic column, and multiplies wall shear stress far above single-phase liquid levels at equal mass flux $G$. Integrating the steady 1D two-phase momentum balance over a vertical constant-area channel splits total static pressure drop into three components:

$$\Delta p_{\text{tp}} = \Delta p_{\text{fric,tp}} + \Delta p_{\text{acc}} + \Delta p_{\text{grav}}.$$

Phase slip $S = v_g / v_f > 1$ alters every component asymmetrically. Lower void fraction $\alpha < \alpha_{\text{HEM}}$ leaves more dense liquid in the channel, making the separated hydrostatic density $\bar{\rho} = \alpha \rho_g + (1 - \alpha)\rho_f$ strictly heavier than the homogeneous density $\rho_m = \left[x/\rho_g + (1 - x)/\rho_f\right]^{-1}$. Meanwhile, distributing momentum flux across fast steam and slower liquid modifies spatial acceleration in a non-monotonic manner derived below.

## 2. First-Principles Derivation

### 2.1 Separated-Flow vs. Homogeneous Momentum Balance and Acceleration Drop

Apply steady linear momentum conservation to a differential two-phase vertical control volume of length $dz$, constant area $A_f$, and wetted perimeter $P_w$ containing vapor (area $\alpha A_f$, velocity $v_g$) and liquid (area $(1 - \alpha) A_f$, velocity $v_f$). Equating net pressure, wall shear, and gravity forces to axial momentum-flux outflow gives:

$$-A_f\,dp - \tau_w P_w\,dz - \left[\alpha \rho_g + (1 - \alpha)\rho_f\right] g A_f\,dz = d\!\left[\rho_g (\alpha A_f) v_g^2 + \rho_f (1 - \alpha) A_f v_f^2\right].$$

Eliminating phase velocities via continuity ($v_g = \frac{G x}{\alpha \rho_g}$, $v_f = \frac{G(1 - x)}{(1 - \alpha)\rho_f}$) simplifies the momentum-flux bracket cleanly into mass flux $G$ times the **momentum-flux specific volume** $v'(x, \alpha)$:

$$\rho_g \alpha v_g^2 + \rho_f (1 - \alpha) v_f^2 = G^2 \underbrace{\left[\frac{x^2}{\alpha \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)\rho_f}\right]}_{v'(x,\alpha)}.$$

Dividing by $A_f\,dz$ produces the separated-flow pressure gradient, and integrating the convective term from inlet to exit yields the exact **separated-flow accelerational pressure drop**:

$$\Delta p_{\text{acc}} = G^2\,\Delta\!\left[\frac{x^2}{\alpha \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)\rho_f}\right] = G^2\left\{\left[\frac{x^2}{\alpha \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)\rho_f}\right]_{\text{out}} - \left[\frac{x^2}{\alpha \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)\rho_f}\right]_{\text{in}}\right\}.$$

For saturated liquid inlet ($x_{\text{in}} = 0, \alpha_{\text{in}} = 0$), the inlet bracket reduces to $1/\rho_f$. In the **HEM limit** ($S = 1$), substituting $\alpha_{\text{HEM}} = \frac{x}{\rho_g v_m}$ and $1 - \alpha_{\text{HEM}} = \frac{1 - x}{\rho_f v_m}$ collapses $v'$ identically to the mixture specific volume $v_m$:

$$v'_{\text{HEM}} = \frac{x^2}{\left(\frac{x}{\rho_g v_m}\right)\rho_g} + \frac{(1 - x)^2}{\left(\frac{1 - x}{\rho_f v_m}\right)\rho_f} = v_m = \frac{x}{\rho_g} + \frac{1 - x}{\rho_f} \implies \Delta p_{\text{acc,HEM}} = G^2 (x_{\text{out}} - x_{\text{in}})\left(\frac{1}{\rho_g} - \frac{1}{\rho_f}\right).$$

Differentiating $v'(x, \alpha)$ with respect to $\alpha$ at fixed $x$ identifies its strict global minimum:

$$\frac{\partial v'}{\partial \alpha} = -\frac{x^2}{\alpha^2 \rho_g} + \frac{(1 - x)^2}{(1 - \alpha)^2 \rho_f} = 0 \implies S_{\min} = \left(\frac{\rho_f}{\rho_g}\right)^{1/2}.$$

Since $\partial^2 v' / \partial \alpha^2 > 0$, realistic upward separated flows ($1 < S < \sqrt{\rho_f/\rho_g}$) exhibit **lower** accelerational pressure drop than HEM. In condensation ($x_{\text{out}} < x_{\text{in}}$), deceleration reverses the sign to produce pressure recovery ($\Delta p_{\text{acc}} < 0$).

### 2.2 Lockhart–Martinelli Parameter $X_{tt}$ and Chisholm Friction Multiplier $\phi_f^2$

Lockhart and Martinelli (1949) expressed two-phase frictional pressure gradient $(-dp/dz)_{\text{tp},f}$ as multiples of single-phase gradients for liquid flowing alone at $G(1-x)$, vapor flowing alone at $G x$, or all-liquid at total $G$:

$$\phi_f^2 \equiv \frac{(dp/dz)_{\text{tp},f}}{(dp/dz)_f}, \qquad \phi_g^2 \equiv \frac{(dp/dz)_{\text{tp},f}}{(dp/dz)_g}, \qquad \phi_{f0}^2 \equiv \frac{(dp/dz)_{\text{tp},f}}{(dp/dz)_{f0}}.$$

The ratio of liquid-alone to vapor-alone friction gradients defines the squared **Martinelli parameter** $X^2$:

$$X^2 \equiv \frac{(dp/dz)_f}{(dp/dz)_g} = \frac{f_f \frac{G^2(1-x)^2}{2 D_h \rho_f}}{f_g \frac{G^2 x^2}{2 D_h \rho_g}}.$$

For turbulent liquid and turbulent vapor ($tt$ regime) following $f_k = C_t Re_k^{-n}$ with $n = 0.20$, $f_f/f_g = \left[\frac{x \mu_f}{(1-x)\mu_g}\right]^{0.20}$, proving the exact **turbulent–turbulent Martinelli parameter**:

$$X_{tt}^2 = \left(\frac{1 - x}{x}\right)^{1.8}\left(\frac{\rho_g}{\rho_f}\right)\left(\frac{\mu_f}{\mu_g}\right)^{0.20}.$$

Chisholm (1967) combined phase wall shear with an interfacial interaction term proportional to the geometric mean of single-phase gradients:

$$\left(\frac{dp}{dz}\right)_{\text{tp},f} = \left(\frac{dp}{dz}\right)_f + C\sqrt{\left(\frac{dp}{dz}\right)_f\left(\frac{dp}{dz}\right)_g} + \left(\frac{dp}{dz}\right)_g.$$

Dividing through by $(dp/dz)_f$ proves **Chisholm's two-phase friction multiplier** and its liquid-only form:

$$\phi_f^2 = 1 + \frac{C}{X} + \frac{1}{X^2}, \qquad \phi_{f0}^2 = (1 - x)^{1.8}\,\phi_f^2,$$

with $C = 20$ for $tt$ flow. Limits check cleanly: as $x \to 0$, $X_{tt} \to \infty$ and $\phi_{f0}^2 \to 1$; as $x \to 1$, $X_{tt} \to 0$ and $(dp/dz)_{\text{tp},f} \to (dp/dz)_g$.

### 2.3 Ledinegg Static Flow Excursion Criterion

At constant channel heat input $\dot{Q}$ and subcooled inlet enthalpy, lowering mass flux $G$ increases exit quality $x_{\text{out}} = x_{\text{in}} + \dot{Q}/(G A_f h_{fg})$, rapidly inflating $\phi_{f0}^2$ and $\Delta p_{\text{acc}}$. Over an intermediate flow band, total channel demand $\Delta p_{\text{ch}}(G)$ develops a negative slope $\partial \Delta p_{\text{ch}} / \partial G < 0$. Linearizing flow inertia around $\Delta p_{\text{ch}} = \Delta p_{\text{ext}}$ gives $\frac{L}{A_f}\frac{d(\delta G)}{dt} = \left(\frac{\partial \Delta p_{\text{ext}}}{\partial G} - \frac{\partial \Delta p_{\text{ch}}}{\partial G}\right)\delta G$, so static stability requires:

$$\frac{\partial \Delta p_{\text{ch}}}{\partial G} > \frac{\partial \Delta p_{\text{ext}}}{\partial G}.$$

When parallel boiling channels share a constant-$\Delta p$ plenum ($\partial \Delta p_{\text{ext}}/\partial G = 0$), any operating point on the negative-slope branch undergoes **Ledinegg excursion** to a low-flow, high-void burnout state unless stabilized by single-phase inlet throttling orifices.

## 3. Quantitative Scaling and Regime Comparison

| Phase Regime / Closure | Chisholm $C$ or Slip $S$ | Governing Relation | Behavior at $x = 0.20$ ($\rho_f/\rho_g = 20.6$) | Engineering Significance |
| --- | --- | --- | --- | --- |
| Turbulent–turbulent ($tt$) | $C = 20$ | $X_{tt}^2 = \left(\frac{1-x}{x}\right)^{1.8}\frac{\rho_g}{\rho_f}\left(\frac{\mu_f}{\mu_g}\right)^{0.20}$ | Largest interfacial shear coupling | Standard reactor boiling channel |
| Viscous liquid–turbulent vapor ($vt$) | $C = 12$ | $Re_f < 1000$, $Re_g > 2000$ | Lower wall-film turbulence | Low-flow thin-film evaporation |
| Turbulent liquid–viscous vapor ($tv$) | $C = 10$ | $Re_f > 2000$, $Re_g < 1000$ | Incipient low-quality bubbly onset | Early subcooled boiling |
| Viscous–viscous ($vv$) | $C = 5$ | $Re_f < 1000$, $Re_g < 1000$ | Minimal interfacial wave drag | Very low-flow decay cooling |
| Acceleration: HEM ($S = 1$) | $\alpha_{\text{HEM}} = 0.837$ | $\Delta p_{\text{acc}} = G^2 x (v_g - v_f)$ | Highest $\Delta p_{\text{acc}}$ for $1 \le S \le 4.53$ | Conservative upper bound |
| Acceleration: Separated ($S = 2.0$) | $\alpha = 0.720$ | $\Delta p_{\text{acc}} = G^2 \Delta v'$ | $38.0\%$ lower $\Delta p_{\text{acc}}$ than HEM | Realistic separated momentum flux |
| Acceleration: Zivi ($S = \sqrt{\rho_f/\rho_g}$) | $S = 4.53$, $\alpha = 0.531$ | Global minimum of $v'(\alpha)$ | $51.1\%$ lower $\Delta p_{\text{acc}}$ than HEM | Lower bound on $\Delta p_{\text{acc}}$ |

## 4. Worked Example: Synthetic HEM Acceleration, Separated Comparison, and Chisholm Multiplier

Consider saturated boiling from $x_{\text{in}} = 0$ to $x = 0.160$ at $G = 2000\text{ kg/(m}^2\cdot\text{s)}$ with $\rho_f = 740.0\text{ kg/m}^3$, $\rho_g = 36.0\text{ kg/m}^3$, $\mu_f = 9.00 \times 10^{-5}\text{ Pa}\cdot\text{s}$, and $\mu_g = 1.80 \times 10^{-5}\text{ Pa}\cdot\text{s}$:

1. **HEM exit density and acceleration drop:**
   $$\frac{1}{\rho_{m,\text{out}}} = \frac{0.160}{36.0} + \frac{0.840}{740.0} = 5.5796 \times 10^{-3}\text{ m}^3/\text{kg} \implies \rho_{m,\text{out}} = 179.22\text{ kg/m}^3,$$
   $$\Delta p_{\text{acc,HEM}} = (2000)^2 (0.160)\left(\frac{1}{36.0} - \frac{1}{740.0}\right) = 16.913\text{ kPa}.$$
   By contrast, separated slip $S = 1.80$ ($\alpha_{\text{out}} = 0.6851$) yields $v'_{\text{out}} = 4.0656 \times 10^{-3}\text{ m}^3/\text{kg}$ and $\Delta p_{\text{acc,sep}} = 10.857\text{ kPa}$ ($35.8\%$ lower than HEM), while raising exit hydrostatic density from $179.22$ to $\bar{\rho} = 257.7\text{ kg/m}^3$.
2. **Martinelli parameter and Chisholm multiplier ($C = 20$):**
   $$X_{tt}^2 = \left(\frac{0.840}{0.160}\right)^{1.8}\left(\frac{36.0}{740.0}\right)\left(\frac{9.00 \times 10^{-5}}{1.80 \times 10^{-5}}\right)^{0.20} = (19.839)(0.048649)(1.3797) = 1.3316,$$
   $$X_{tt} = 1.1539, \qquad \phi_f^2 = 1 + \frac{20}{1.1539} + \frac{1}{1.3316} = 19.084, \qquad \phi_{f0}^2 = (0.840)^{1.8}(19.084) = 13.94.$$
   Two-phase friction is $19.08\times$ the liquid-alone gradient at $G(1 - x)$ and $13.94\times$ the all-liquid gradient at $G$.

## 5. Model Breakdown and Engineering Confounders

- **High-pressure and mass-flux bias in fixed $C = 20$:** Fit largely to low-pressure air–water pipes, Chisholm $C = 20$ overpredicts friction at high pressurized-water pressures ($P > 10\text{ MPa}$) and high mass flux ($G > 2500\text{ kg/(m}^2\cdot\text{s)}$), motivating Friedel or Müller–Steinhagen–Heck correlations.
- **Two-phase singular spacer-grid form losses:** Sudden contractions across spacer grids disrupt phase slip and re-homogenize flow, often obeying a homogeneous multiplier $\phi_{\text{grid}}^2 \approx 1 + x(\rho_f/\rho_g - 1)$ rather than $\phi_{f0}^2$.
- **Dynamic density-wave oscillations (DWO):** Even when $\partial \Delta p_{\text{ch}} / \partial G > 0$ satisfies Ledinegg stability, transit-time phase lag between inlet flow perturbations and exit-void pressure drop can sustain oscillatory instability.
- **Subcooled wall-bubble drag and riser flashing:** Attached subcooled bubbles raise wall drag even when $x_e < 0$, while rapid depressurization induces flashing that couples pressure drop back to vapor generation.

Lockhart–Martinelli assumes steady adiabatic or slowly varying quality without spacer wakes or thermal non-equilibrium. All property sets are synthetic pedagogical models without licensing or operational relevance.
