# Moist-Air Psychrometrics: Vapor Pressure, Humidity Ratio, Enthalpy & Dew-Point Condensation

## Learning aims

Conditioned buildings and cleanrooms never handle pure dry air; they handle a binary ideal-gas mixture of dry air and water vapor whose latent energy often dominates summer cooling loads, winter humidification costs, electrostatic discharge (ESD) risks in microelectronics cleanrooms, and mold/corrosion hazards on chilled surfaces. This module derives the thermodynamic equations of state for moist air from Dalton's law of partial pressures, formulates saturation vapor pressure ($p_{\mathrm{sat}}$), humidity ratio ($W$), relative humidity ($\phi$), moist-air specific enthalpy ($h$), and dew-point temperature ($T_{\mathrm{dp}}$), and connects psychrometric dew point directly to the envelope surface temperature derived in Module 1 to diagnose condensation hazards.

## Dalton's law and the state of moist air

At atmospheric building pressures ($P_{\mathrm{atm}} \approx 101{,}325\ \mathrm{Pa}$ at sea level) and temperatures between $-20\ ^\circ\mathrm{C}$ and $50\ ^\circ\mathrm{C}$, both dry air ($M_a = 28.9647\ \mathrm{g/mol}$) and water vapor ($M_v = 18.0153\ \mathrm{g/mol}$) behave accurately as ideal gases. By **Dalton's law of partial pressures**, total barometric pressure equals the sum of dry-air partial pressure $p_a$ and water-vapor partial pressure $p_v$:

$$
P_{\mathrm{atm}} = p_a + p_v.
$$

At any dry-bulb temperature $T$ ($^\circ\mathrm{C}$), liquid water equilibrates with vapor at the **saturation vapor pressure** $p_{\mathrm{sat}}(T)$ ($\mathrm{Pa}$), which rises exponentially with temperature according to the Clausius-Clapeyron relation. Across the HVAC temperature range ($0\ ^\circ\mathrm{C} \le T \le 50\ ^\circ\mathrm{C}$), the Magnus-Tetens equation provides an accurate, explicitly invertible closed-form expression:

$$
p_{\mathrm{sat}}(T) = 610.94\,\exp\!\left(\frac{17.625\,T}{T + 243.04}\right)\ \mathrm{Pa}.
$$

For example, $p_{\mathrm{sat}}(20\ ^\circ\mathrm{C}) = 2338.3\ \mathrm{Pa}$, whereas at $30\ ^\circ\mathrm{C}$ it jumps to $4245.5\ \mathrm{Pa}$—nearly doubling over a $10\ \mathrm{K}$ warming! **Relative humidity** $\phi$ (expressed as a fraction $0 \le \phi \le 1$ or percentage) compares actual vapor pressure to saturation pressure at the same dry-bulb temperature:

$$
\phi = \frac{p_v}{p_{\mathrm{sat}}(T)} \implies p_v = \phi \, p_{\mathrm{sat}}(T).
$$

Because $p_{\mathrm{sat}}(T)$ climbs steeply with temperature, relative humidity is **not** conserved when air is heated or cooled without adding or removing moisture! Heating cold winter outdoor air ($0\ ^\circ\mathrm{C}$, $80\%$ RH, $p_v = 489\ \mathrm{Pa}$) up to $22\ ^\circ\mathrm{C}$ ($p_{\mathrm{sat}} = 2645\ \mathrm{Pa}$) collapses its relative humidity to $18.5\%$—creating severe static-charge buildup in electronics cleanrooms unless active humidification is added.

## Derivation: humidity ratio $W$, moist-air enthalpy $h$, and dew point $T_{\mathrm{dp}}$

### 1. Humidity ratio $W$ (mass of water per mass of dry air)

Because dry-air mass flow rate $\dot{m}_a$ ($\mathrm{kg_{da}/s}$) stays strictly conserved through heating coils, cooling-and-dehumidifying coils, and humidifiers (even while liquid condensate leaves the stream!), psychrometric mass and energy balances normalize every extensive property per kilogram of **dry air**. Taking the ideal-gas density ratio $\rho_v / \rho_a$ inside a common volume $V$ at temperature $T$:

$$
W = \frac{m_v}{m_a} = \frac{p_v V / (R_v T)}{p_a V / (R_a T)} = \frac{M_v}{M_a}\,\frac{p_v}{P_{\mathrm{atm}} - p_v} = 0.62198\,\frac{p_v}{P_{\mathrm{atm}} - p_v}.
$$

In engineering tables, $W$ is commonly reported either in $\mathrm{kg_w/kg_{da}}$ or multiplied by $1000$ in $\mathrm{g/kg}$ ($\mathrm{g_w/kg_{da}}$). Notice the barometric altitude effect embedded in $P_{\mathrm{atm}} - p_v$: at a high-altitude laboratory ($1600\ \mathrm{m}$ elevation, $P_{\mathrm{atm}} \approx 83{,}500\ \mathrm{Pa}$), the same $T$ and $\phi$ produce a $21\%$ higher humidity ratio $W$ than at sea level!

### 2. Moist-air specific enthalpy $h$ ($\mathrm{kJ/kg_{da}}$)

Taking reference enthalpy $h = 0$ for dry air and liquid water at $T = 0\ ^\circ\mathrm{C}$, the specific enthalpy of $1\ \mathrm{kg}$ of dry air plus $W\ \mathrm{kg}$ of superheated water vapor at dry-bulb temperature $T$ ($^\circ\mathrm{C}$) is

$$
h = h_a(T) + W\,h_v(T) = c_{p,a} T + W\left(h_{fg,0} + c_{p,v} T\right),
$$

with standard teaching constants $c_{p,a} = 1.006\ \mathrm{kJ/(kg\cdot K)}$, $h_{fg,0} = 2501\ \mathrm{kJ/kg}$ (latent heat of vaporization at $0\ ^\circ\mathrm{C}$), and $c_{p,v} = 1.86\ \mathrm{kJ/(kg\cdot K)}$. Inspect the relative magnitude of the two terms: raising dry-bulb temperature by $1\ \mathrm{K}$ adds roughly $1.0\ \mathrm{kJ/kg}$, whereas adding just $1\ \mathrm{g/kg}$ ($0.001\ \mathrm{kg/kg}$) of water vapor adds $2.5\ \mathrm{kJ/kg}$! Consequently, humid summer air carries enormous hidden latent enthalpy that temperature sensors alone cannot detect.

### 3. Dew-point temperature $T_{\mathrm{dp}}$ and condensation screening

If moist air at vapor pressure $p_v$ is cooled at constant total pressure and constant humidity ratio $W$ (so $p_v$ stays fixed), saturation ($\phi = 1$) occurs when $p_{\mathrm{sat}}(T_{\mathrm{dp}}) = p_v$. Inverting the Magnus-Tetens relation directly yields the closed-form **dew-point temperature** ($^\circ\mathrm{C}$):

$$
\gamma = \ln\!\left(\frac{p_v}{610.94}\right), \qquad T_{\mathrm{dp}} = \frac{243.04\,\gamma}{17.625 - \gamma}.
$$

Whenever air contacts a cold interior wall surface, window mullion, or chilled-water pipe at temperature $T_s \le T_{\mathrm{dp}}$, water vapor condenses onto the surface. Even when $T_s > T_{\mathrm{dp}}$, local relative humidity in the boundary layer next to the wall climbs to $\phi_s = p_v / p_{\mathrm{sat}}(T_s)$; building-hygrothermal rules warn that sustained $\phi_s \ge 0.80$ supports fungal growth on organic gypsum or dust layers.

## Fully worked example

Evaluate indoor air inside a synthetic cleanroom laboratory held at $T = 22.0\ ^\circ\mathrm{C}$, relative humidity $\phi = 0.50$ ($50\%$), and sea-level pressure $P_{\mathrm{atm}} = 101{,}325\ \mathrm{Pa}$, and compare it against hot humid summer outdoor air at $T_o = 32.0\ ^\circ\mathrm{C}$, $\phi_o = 0.65$.

1. **Indoor cleanroom state ($22.0\ ^\circ\mathrm{C}$, $50\%$ RH):**
   - Saturation vapor pressure:
     $$
     p_{\mathrm{sat}}(22.0) = 610.94\,\exp\!\left(\frac{17.625 \times 22.0}{22.0 + 243.04}\right) = 610.94\,\exp(1.46299) = 2639.0\ \mathrm{Pa}.
     $$
   - Actual vapor pressure: $p_v = 0.50 \times 2639.0 = 1319.5\ \mathrm{Pa}$.
   - Humidity ratio:
     $$
     W_i = 0.62198 \times \frac{1319.5}{101{,}325 - 1319.5} = 0.008206\ \mathrm{kg/kg} = 8.206\ \mathrm{g/kg}.
     $$
   - Specific enthalpy:
     $$
     h_i = 1.006(22.0) + 0.008206\,[2501 + 1.86(22.0)] = 22.132 + 20.859 = 42.99\ \mathrm{kJ/kg}.
     $$
   - Dew point: $\gamma = \ln(1319.5 / 610.94) = 0.77001$, so
     $$
     T_{\mathrm{dp},i} = \frac{243.04 \times 0.77001}{17.625 - 0.77001} = 11.10\ ^\circ\mathrm{C}.
     $$
   Any uninsulated chilled-water supply pipe at $7.0\ ^\circ\mathrm{C}$ or poorly insulated window frame dropping below $11.1\ ^\circ\mathrm{C}$ in winter will sweat liquid water immediately.

2. **Outdoor summer state ($32.0\ ^\circ\mathrm{C}$, $65\%$ RH):**
   - $p_{\mathrm{sat}}(32.0) = 610.94\,\exp(564.0 / 275.04) = 4755.5\ \mathrm{Pa}$, so $p_{v,o} = 0.65 \times 4755.5 = 3091.1\ \mathrm{Pa}$.
   - Humidity ratio: $W_o = 0.62198 \times 3091.1 / (101{,}325 - 3091.1) = 19.572\ \mathrm{g/kg}$.
   - Specific enthalpy: $h_o = 1.006(32.0) + 0.019572\,[2501 + 1.86(32.0)] = 32.192 + 50.115 = 82.31\ \mathrm{kJ/kg}$.
   - Outdoor dew point: $\gamma_o = \ln(3091.1 / 610.94) = 1.6213$, giving $T_{\mathrm{dp},o} = 24.62\ ^\circ\mathrm{C}$.

3. **Enthalpy contrast for ventilation make-up air:** Cooling outdoor air from $(32\ ^\circ\mathrm{C}, 65\%\ \mathrm{RH})$ down to indoor state $(22\ ^\circ\mathrm{C}, 50\%\ \mathrm{RH})$ removes $\Delta h = 82.31 - 42.99 = 39.32\ \mathrm{kJ/kg}$ total energy—of which only $10.06\ \mathrm{kJ/kg}$ ($25.6\%$) is sensible temperature drop while $29.26\ \mathrm{kJ/kg}$ ($74.4\%$) is latent moisture removal!

## Regimes, assumptions, and accuracy boundaries

The ideal-gas Magnus-Tetens formulation breaks down or loses precision under four conditions: (i) **sub-freezing air ($T < 0\ ^\circ\mathrm{C}$)**, where saturation over solid ice has lower vapor pressure than over supercooled liquid water, requiring frost-point correlations; (ii) **non-standard barometric pressure**, where ignoring elevation or pressurized-chamber $P_{\mathrm{atm}}$ skews $W$ and $h$ directly; (iii) **supersaturated fog or entrained mist droplets**, where liquid droplets carry mass beyond $W_{\mathrm{sat}}(T)$ downstream of ultrasonic humidifiers or flooded cooling coils; and (iv) **high-precision metrology** requiring ASHRAE/Hyland-Wexler enhancement factors ($f \approx 1.004$) for real-gas non-ideality. All psychrometric examples here are synthetic instructional calculations and do not replace accredited psychrometric calibration standards or PE mechanical calculations.
