# Coupled Evaporative Heat and Mass Transfer

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no HVAC regulatory certification or human heat-stress clinical guidance claims.

## 1. Coupled Surface Energy Balance with Phase Change

When a wet surface exchanges both sensible heat and latent enthalpy of vaporization with a gas stream, temperature and concentration boundary conditions become tightly coupled. At steady state on an adiabatic wetted surface (such as an ideal wet-bulb thermometer or evaporative cooling pad with negligible conduction into the liquid reservoir), sensible convection into the surface exactly supplies the latent heat consumed by evaporation:

$$q''_{\text{conv}} = h\,(T_\infty - T_w) = \dot{m}''_{\text{evap}}\,h_{fg} = h_m\,(\rho_{v,w} - \rho_{v,\infty})\,h_{fg}.$$

Substituting the Chilton–Colburn relation $h / h_m = \rho c_p\,Le^{2/3}$ yields the psychrometric wet-bulb energy equation:

$$T_\infty - T_w = \frac{h_{fg}}{\rho c_p\,Le^{2/3}}\,\left(\rho_{v,w}(T_w) - \rho_{v,\infty}\right).$$

Because $Le \approx 0.85$–$1.0$ for air–water vapor mixtures, the adiabatic saturation temperature and the convective wet-bulb temperature coincide closely (the **Lewis relation**).

## 2. Wet-Bulb Depression and Droplet Evaporation Scaling

If an external heat flux $q''_{\text{rad}}$ or wall heating $q''_{\text{wall}}$ also impinges on a wetted surface, the steady surface temperature $T_s$ satisfies:

$$q''_{\text{wall}} + q''_{\text{rad}} = h(T_s - T_\infty) + h_m M_v (c_{v,s}(T_s) - c_{v,\infty}) h_{fg}.$$

Adding evaporative cooling provides a powerful passive thermal sink: even modest vapor concentration differences $(\Delta \rho_v \sim 0.02\text{ kg/m}^3)$ multiplied by large $h_{fg} \approx 2.4 \times 10^6\text{ J/kg}$ dissipate thousands of watts per square meter. For a small evaporating spherical droplet of diameter $D$ in nearly stagnant gas ($Sh \approx 2$, $Nu \approx 2$), quasi-steady mass conservation gives the **$D^2$-law**:

$$\frac{d(D^2)}{dt} = -\frac{8\,D_{AB}\,(\rho_{v,s} - \rho_{v,\infty})}{\rho_l},$$

so droplet surface area shrinks linearly with time until complete evaporation ($t_{\text{life}} \propto D_0^2$).

## 3. Worked Example: Adiabatic Wet-Bulb Balance and Coupled Film Cooling

Consider dry air at $T_\infty = 315.0\text{ K}$ ($\rho c_p = 1150\text{ J}/(\text{m}^3\cdot\text{K})$, $Le = 0.900$, $\rho_{v,\infty} = 0.0060\text{ kg/m}^3$) blowing over an adiabatic wet wick whose steady surface temperature is measured at $T_w = 295.0\text{ K}$ ($h_{fg} = 2.45 \times 10^6\text{ J/kg}$), with $h = 40.0\text{ W}/(\text{m}^2\cdot\text{K})$:
1. Mass transfer coefficient: $h_m = \frac{40.0}{1150 \times (0.900)^{2/3}} = \frac{40.0}{1150 \times 0.93217} = 0.03731\text{ m/s}$.
2. Sensible heat flux into the wick: $q''_{\text{conv}} = 40.0(315.0 - 295.0) = 800.0\text{ W/m}^2$.
3. Required evaporation rate: $\dot{m}''_{\text{evap}} = \frac{800.0}{2.45 \times 10^6} = 3.265 \times 10^{-4}\text{ kg}/(\text{m}^2\cdot\text{s})$.
4. Implied surface vapor density: $\rho_{v,w} = 0.0060 + \frac{3.265 \times 10^{-4}}{0.03731} = 0.01475\text{ kg/m}^3$.

## 4. Model Assumptions and Scope Boundaries

Wet-bulb and $D^2$ relations assume dilute vapor mass fractions (low Stefan blowing), quasi-steady boundary layers, uniform droplet temperature, and negligible radiation onto the wick unless explicitly included. Synthetic pedagogical models only.
