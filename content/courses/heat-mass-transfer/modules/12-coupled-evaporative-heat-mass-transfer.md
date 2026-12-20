# Coupled Evaporative Heat and Mass Transfer

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no HVAC regulatory certification or human heat-stress clinical guidance claims.

## 1. Simultaneous Sensible–Latent Interface Transport

Whenever a liquid film, wet wick, or suspended droplet evaporates into a gas stream, thermal and species transport cannot be solved independently: evaporation consumes latent enthalpy of vaporization $h_{fg}$ ($\sim 2.45 \times 10^6\text{ J/kg}$ for water near $295\text{ K}$), cooling the interface, while the interfacial equilibrium vapor density $\rho_{v,s}(T_s)$ varies exponentially with surface temperature via the Clausius–Clapeyron relation. Because a modest vapor density difference ($\Delta \rho_v \sim 0.01\text{–}0.02\text{ kg/m}^3$) multiplied by huge $h_{fg}$ dissipates hundreds to thousands of watts per square meter, evaporative coupling dominates psychrometry, evaporative cooling pads, spray drying, and fuel-droplet vaporization.

## 2. First-Principles Derivation

### 2.1 Coupled Evaporative Interface Balance and Lewis Wet-Bulb Psychrometric Proof

Consider a steady liquid–gas interface at surface temperature $T_s$ exposed to an airstream at dry-bulb temperature $T_\infty$, bulk vapor mass density $\rho_{v,\infty}$, convective heat coefficient $h$, and convective mass coefficient $h_m$. Applying First-Law energy conservation to an infinitesimally thin control surface straddling the phase boundary balances net sensible heat arriving by convection, radiation ($q''_{\text{rad}}$), and substrate conduction ($q''_{\text{wall}}$) against latent enthalpy exported by evaporation:

$$q''_{\text{conv}} + q''_{\text{rad}} + q''_{\text{wall}} = \dot{m}''_{\text{evap}}\,h_{fg}, \qquad h(T_\infty - T_s) + q''_{\text{rad}} + q''_{\text{wall}} = h_m\left(\rho_{v,s}(T_s) - \rho_{v,\infty}\right) h_{fg}.$$

For an **adiabatic wetted surface** (an idealized shielded wet-bulb thermometer with $q''_{\text{rad}} = q''_{\text{wall}} = 0$ and steady wet-bulb temperature $T_s = T_w$), convective warming from the warmer airstream supplies $100\%$ of the latent evaporation load:

$$h(T_\infty - T_w) = h_m\left(\rho_{v,w}(T_w) - \rho_{v,\infty}\right) h_{fg} \implies T_\infty - T_w = \frac{h_{fg}}{h / h_m}\left(\rho_{v,w}(T_w) - \rho_{v,\infty}\right).$$

Substituting the Chilton–Colburn heat–mass analogy $h / h_m = \rho c_p\,Le^{2/3}$ (Module 11) eliminates the unknown flow velocity and boundary-layer geometry completely, proving the **wet-bulb psychrometric equation**:

$$T_\infty - T_w = \frac{h_{fg}}{\rho c_p\,Le^{2/3}}\left[\rho_{v,\text{sat}}(T_w) - \rho_{v,\infty}\right] \approx \frac{h_{fg}}{c_p\,Le^{2/3}}\left[\omega_{\text{sat}}(T_w) - \omega_\infty\right],$$

where $\omega = \rho_v / \rho_a$ is the humidity ratio. Compare this rate-governed convective balance against the purely thermodynamic **adiabatic saturation process** (passing air through an infinitely long insulated saturator until it exits saturated at $T_{\text{as}}$), which obeys steady enthalpy conservation $c_p(T_\infty - T_{\text{as}}) = h_{fg}\left[\omega_{\text{sat}}(T_{\text{as}}) - \omega_\infty\right]$. The two equations become identical if and only if $Le^{2/3} = 1$ (the **Lewis relation**). For air–water vapor mixtures ($Pr \approx 0.71$, $Sc \approx 0.60\text{–}0.64$, $Le = Sc / Pr \approx 0.85\text{–}0.90$), $Le^{2/3} \approx 0.90\text{–}0.93$, so convective wet-bulb depression closely tracks adiabatic saturation temperature! By contrast, for heavy organic solvent vapors diffusing in air ($Le \approx 2\text{–}4$, $Le^{2/3} > 1.5$), slower molecular mass diffusion throttles evaporative cooling relative to sensible warming, leaving $T_w$ noticeably warmer than $T_{\text{as}}$.

### 2.2 Spalding Transfer Number $B_M$ and Spherical Droplet $d^2$-Law Derivation

Now derive the complete evaporation history of a small spherical liquid droplet of instantaneous radius $R_s(t) = d(t)/2$ and liquid density $\rho_l$ vaporizing quasi-steadily into an infinite stagnant gas (constant gas density $\rho_g$ and binary diffusivity $D_{AB}$, surface vapor mass fraction $Y_{v,s}$, far-field $Y_{v,\infty}$).

In spherical symmetry with zero inert-gas flux through the liquid boundary ($n''_{\text{gas},r} = 0$), total radial vapor mass rate $\dot{m} = 4\pi r^2 n''_{v,r}$ ($\text{kg/s}$) is independent of radius $r$. Because outward vapor flux induces a radial Stefan velocity $v_r = \dot{m} / (4\pi \rho_g r^2)$, Fick's law in mass-fraction form writes:

$$\frac{\dot{m}}{4\pi r^2} = \frac{\dot{m}}{4\pi r^2} Y_v - \rho_g D_{AB}\frac{dY_v}{dr} \implies \frac{\dot{m}}{4\pi \rho_g D_{AB}}\frac{dr}{r^2} = -\frac{dY_v}{1 - Y_v}.$$

Separating variables and integrating from the droplet surface ($r = R_s$, $Y_v = Y_{v,s}$) to the far field ($r \to \infty$, $Y_v = Y_{v,\infty}$) yields the exact radial **Spalding vaporization rate**:

$$\frac{\dot{m}}{4\pi \rho_g D_{AB}}\left(\frac{1}{R_s} - 0\right) = \ln\left(\frac{1 - Y_{v,\infty}}{1 - Y_{v,s}}\right) \implies \dot{m} = 4\pi \rho_g D_{AB} R_s \ln(1 + B_M),$$

where the dimensionless **Spalding mass-transfer number** $B_M$ measures the vapor mass-fraction driving force relative to the non-vaporizing gas fraction at the droplet surface:

$$B_M \equiv \frac{Y_{v,s} - Y_{v,\infty}}{1 - Y_{v,s}}, \qquad 1 + B_M = \frac{1 - Y_{v,\infty}}{1 - Y_{v,s}}.$$

Equating outward vapor flow $\dot{m}$ to the rate of liquid droplet mass depletion $-\frac{d}{dt}\left(\frac{4}{3}\pi R_s^3 \rho_l\right) = -4\pi \rho_l R_s^2 \frac{dR_s}{dt}$ cancels $4\pi R_s$:

$$-\rho_l R_s \frac{dR_s}{dt} = \rho_g D_{AB}\ln(1 + B_M) \implies \frac{d(R_s^2)}{dt} = -\frac{2\rho_g D_{AB}}{\rho_l}\ln(1 + B_M).$$

Substituting diameter $d = 2 R_s$ ($d^2 = 4 R_s^2$) proves the celebrated **$d^2$-law of droplet evaporation**:

$$\frac{d(d^2)}{dt} = -K, \qquad K = \frac{8 \rho_g D_{AB}}{\rho_l}\ln(1 + B_M),$$

whose integration from initial diameter $d(0) = d_0$ gives linear surface-area decay and complete vaporization lifetime:

$$d^2(t) = d_0^2 - K t, \qquad t_{\text{life}} = \frac{d_0^2}{K} = \frac{\rho_l\,d_0^2}{8 \rho_g D_{AB}\ln(1 + B_M)}.$$

In the **dilute low-volatility limit** ($Y_{v,s} \ll 1$, so $B_M \ll 1$), Taylor expansion gives $\ln(1 + B_M) \approx B_M \approx Y_{v,s} - Y_{v,\infty} = (\rho_{v,s} - \rho_{v,\infty})/\rho_g$, recovering the linear diffusive $D^2$-law $K_{\text{dilute}} = 8 D_{AB}(\rho_{v,s} - \rho_{v,\infty})/\rho_l$. At elevated surface volatility ($Y_{v,s} \gtrsim 0.2$), Stefan outward flow accelerates evaporation significantly above the dilute formula (and a matching thermal Spalding number $B_T = c_{p,v}(T_\infty - T_s)/h_{fg}$ sets droplet wet-bulb temperature via $1 + B_M = (1 + B_T)^{1/Le}$ when radiative heating is absent).

## 3. Quantitative Scaling and Regime Comparison

| Evaporative Regime | Governing Parameter | Analytical Solution / Rate Law | Limiting Behavior | Physical Mechanism |
| --- | --- | --- | --- | --- |
| Air–water wet bulb | $Le \approx 0.85\text{–}0.92$ ($Le^{2/3} \approx 0.92$) | $T_\infty - T_w = \frac{h_{fg}}{\rho c_p Le^{2/3}}(\rho_{v,w} - \rho_{v,\infty})$ | $T_w \approx T_{\text{as}}$ (Lewis relation) | Balanced thermal and vapor diffusivities |
| Heavy organic vapor wick | $Le \approx 2\text{–}4$ ($Le^{2/3} > 1.5$) | Same psychrometric balance with $Le^{2/3} > 1$ | $T_w > T_{\text{as}}$ (weaker cooling) | Heat arrives faster than heavy vapor escapes |
| Radiatively loaded wick | $q''_{\text{rad}} / q''_{\text{conv}} \gtrsim 0.1$ | $h(T_\infty - T_s) + q''_{\text{rad}} = \dot{m}''_{\text{evap}} h_{fg}$ | Unshielded $T_s$ reads biased warm | Radiation shifts $T_s$ above true adiabatic $T_w$ |
| Dilute stagnant droplet | $B_M \ll 1$ ($Y_{v,s} < 0.05$), $Sh = 2$ | $d^2(t) = d_0^2 - \frac{8 D_{AB}\Delta\rho_v}{\rho_l}t$ | $t_{\text{life}} \propto d_0^2$, linear in $\Delta\rho_v$ | Pure radial Fickian diffusion |
| High-volatility droplet | $B_M \sim 0.3\text{–}5$ (near $T_{\text{boil}}$) | $K = \frac{8 \rho_g D_{AB}}{\rho_l}\ln(1 + B_M)$ | Stefan flow enhances $K$ vs. dilute | Outward vapor wind carries extra vapor |
| Convective spray droplet | $Re_d > 1$ (Ranz–Marshall) | $K_{\text{conv}} = K\left(1 + 0.3\,Re_d^{1/2} Sc^{1/3}\right)$ | Faster decay; departs from linear $d^2(t)$ | Relative slip thins droplet boundary layer |

## 4. Worked Example: Adiabatic Wet-Bulb Balance

Consider dry air at $T_\infty = 315.0\text{ K}$ ($\rho c_p = 1150\text{ J}/(\text{m}^3\cdot\text{K})$, $Le = 0.900$, $\rho_{v,\infty} = 0.0060\text{ kg/m}^3$) blowing over an adiabatic wet wick whose steady surface temperature is measured at $T_w = 295.0\text{ K}$ ($h_{fg} = 2.45 \times 10^6\text{ J/kg}$), with $h = 40.0\text{ W}/(\text{m}^2\cdot\text{K})$:
1. Mass transfer coefficient: $h_m = \frac{40.0}{1150 \times (0.900)^{2/3}} = \frac{40.0}{1150 \times 0.93217} = 0.03731\text{ m/s}$.
2. Sensible convective heat flux into the wick: $q''_{\text{conv}} = 40.0(315.0 - 295.0) = 800.0\text{ W/m}^2$.
3. Required steady evaporation mass flux: $\dot{m}''_{\text{evap}} = \frac{800.0}{2.45 \times 10^6} = 3.265 \times 10^{-4}\text{ kg}/(\text{m}^2\cdot\text{s})$.
4. Implied surface equilibrium vapor density: $\rho_{v,w} = 0.0060 + \frac{3.265 \times 10^{-4}}{0.03731} = 0.01475\text{ kg/m}^3$. Notice that if an unshielded $200\text{ W/m}^2$ radiative load strikes the wick ($25\%$ of $q''_{\text{conv}}$), steady evaporation rises and $T_w$ drifts upward above true adiabatic wet-bulb temperature, causing psychometric humidity inferences to overestimate ambient moisture.

## 5. Model Breakdown and Experimental Confounders

- **Unshielded radiation and stem conduction in psychrometers:** At low air speeds ($u_\infty < 2\text{ m/s}$), small convective $h$ lets room-wall radiation $h_{\text{rad}}(T_{\text{sur}} - T_w)$ rival $h(T_\infty - T_w)$, biasing wet-bulb readings several kelvin high unless forced aspiration ($u_\infty \ge 3\text{ m/s}$) and radiation shields are used.
- **Transient droplet heat-up period:** Real droplets injected cold below their steady wet-bulb temperature spend $10\text{–}30\%$ of their lifetime absorbing sensible heat ($\rho_l c_{p,l} V\,dT_d/dt > 0$) while thermal expansion briefly swells $d^2(t)$ before linear $d^2$-law decay begins.
- **Dense spray-cloud vapor shielding:** Inside closely spaced sprays, evaporating neighbor droplets saturate the interstitial gas ($\rho_{v,\infty}$ rises locally), suppressing $B_M$ and stretching group evaporation lifetimes orders of magnitude beyond isolated-droplet $d^2$-law predictions.
- **Variable gas properties and $1/3$-reference rule:** Across high-temperature droplet boundary layers ($T_\infty - T_s > 200\text{ K}$), $\rho_g D_{AB}$ and $c_p$ vary sharply with temperature and composition; standard correlation practice evaluates properties at the Hubbard–Sparrow $1/3$-rule reference state $T_{\text{ref}} = T_s + \frac{1}{3}(T_\infty - T_s)$ and $Y_{\text{ref}} = Y_{v,s} + \frac{1}{3}(Y_{v,\infty} - Y_{v,s})$.
- **Multicomponent distillation and crusting:** Droplets containing dissolved salts or multi-component blends deplete light volatiles first, leaving heavy fractions or solid shells that shift $Y_{v,s}(t)$ downward and terminate $d^2$-law linearity.

All psychrometric states, vapor densities, and droplet parameters above are synthetic instructional models without HVAC regulatory certification or human heat-stress clinical guidance claims.
