# Air-Handling Mixing Boxes, Economizers & Sensible/Enthalpy Heat Recovery (HRV/ERV)

## Learning aims

Ventilation outdoor air is essential to dilute indoor bioeffluents, make up laboratory exhaust, and sustain positive cleanroom pressure cascades, yet conditioning $100\%$ raw outdoor air during winter freezes or summer heat waves can consume more energy than the entire opaque envelope. Modern air-handling units (AHUs) moderate ventilation energy penalties through three thermodynamic devices: **adiabatic mixing boxes** blending return and outdoor air, **air-side economizers** providing free cooling during mild weather, and **Heat or Energy Recovery Ventilators (HRV/ERV)** transferring sensible heat (and in ERVs, water vapor) between exhaust and incoming outdoor airstreams. This module derives exact mixing-box mass and energy balances, formalizes HRV sensible and ERV enthalpy effectiveness ($\varepsilon_s$, $\varepsilon_L$, $\varepsilon_h$), compares recovered thermal power against core fan pressure-drop power penalties, and diagnoses dry-bulb versus enthalpy economizer traps.

## Adiabatic mixing-box thermodynamics

In a recirculating AHU, outdoor air mass flow $\dot{m}_o$ at state $(T_o, W_o, h_o)$ mixes adiabatically with return air mass flow $\dot{m}_r$ at state $(T_r, W_r, h_r)$ to form total mixed-air flow $\dot{m}_m = \dot{m}_o + \dot{m}_r$ entering the filter bank and coils. Defining the **outdoor air mass fraction** $f_{\mathrm{OA}} = \dot{m}_o / \dot{m}_m$, steady conservation of dry air, water vapor, and total enthalpy yields exact linear mixing rules:

$$
W_m = f_{\mathrm{OA}} W_o + (1 - f_{\mathrm{OA}}) W_r, \qquad h_m = f_{\mathrm{OA}} h_o + (1 - f_{\mathrm{OA}}) h_r.
$$

Because $c_{p,m} = c_{p,a} + W c_{p,v}$ varies by less than $2\%$ across typical HVAC humidity ratios, mixed-air dry-bulb temperature follows the same weighted average closely:

$$
T_m \approx f_{\mathrm{OA}} T_o + (1 - f_{\mathrm{OA}}) T_r.
$$

Be careful in cold climates! When very cold outdoor air mixes with warm, humid return air, the straight mixing line on the psychrometric chart can bow slightly across the saturation curve, producing local fog and ice crystals inside poorly stratified mixing boxes—one reason freeze-stat sensors and well-baffled dampers are critical upstream of water coils.

## Derivation: HRV sensible effectiveness, ERV enthalpy effectiveness, and net power gain

### 1. Sensible heat-recovery effectiveness ($\varepsilon_s$)

Consider a counterflow or crossflow **Heat Recovery Ventilator (HRV)** with a solid aluminum or polymer heat-exchange core separating incoming outdoor supply air (mass flow $\dot{m}_s$, entering at $T_o$, leaving toward the building at $T_s$) from outgoing exhaust air (mass flow $\dot{m}_e$, entering at room temperature $T_r$, leaving to outdoors at $T_e$). Under steady heat-exchanger theory, effectiveness equals actual heat transfer divided by maximum thermodynamically possible heat transfer:

$$
\varepsilon_s = \frac{\dot{Q}_{\mathrm{actual}}}{\dot{Q}_{\max}} = \frac{\dot{m}_s c_{p,s} (T_s - T_o)}{C_{\min} (T_r - T_o)}, \qquad C_{\min} = \min(\dot{m}_s c_{p,s},\,\dot{m}_e c_{p,e}).
$$

In a **balanced ventilation system** ($\dot{m}_s = \dot{m}_e$ and $c_{p,s} \approx c_{p,e}$), the heat-capacity rates cancel identically, reducing sensible heat-recovery effectiveness to the fundamental rational temperature ratio:

$$
\varepsilon_s = \frac{T_s - T_o}{T_r - T_o}.
$$

Notice that this expression works seamlessly in both winter heating ($T_r > T_s > T_o$, both numerator and denominator positive) and summer cooling ($T_o > T_s > T_r$, both numerator and denominator negative, so their ratio remains positive in $[0, 1]$!). Solving for the supply air temperature leaving the core gives $T_s = T_o + \varepsilon_s (T_r - T_o)$.

### 2. Latent and total enthalpy ERV effectiveness ($\varepsilon_L$, $\varepsilon_h$)

An HRV transfers only sensible heat, leaving outdoor humidity ratio unchanged ($W_s = W_o$). In hot humid summers, where Module 4 showed that $70\%$ to $75\%$ of ventilation cooling load is latent moisture, an HRV captures only a small fraction of total energy! An **Energy Recovery Ventilator (ERV)** employs either a desiccant-coated enthalpy wheel or a vapor-permeable polymer membrane core that transfers both heat and water vapor without liquid mixing. For balanced airflow, latent and total enthalpy effectiveness mirror the sensible definition:

$$
\varepsilon_L = \frac{W_o - W_s}{W_o - W_r}, \qquad \varepsilon_h = \frac{h_o - h_s}{h_o - h_r}.
$$

The total thermal cooling or heating load saved by the ERV core is therefore

$$
\dot{Q}_{\mathrm{rec}} = \dot{m}_o |h_o - h_s| = \varepsilon_h \, \dot{m}_o \, |h_o - h_r|.
$$

### 3. Net energy balance including core fan pressure-drop penalty

Heat recovery is never thermodynamically free: pushing both supply and exhaust airstreams through tight corrugated core channels adds static pressure drop $\Delta P_{\mathrm{core}}$ on *both* sides (typically $100\text{ to }250\ \mathrm{Pa}$ per stream). The extra continuous electrical fan power required for a balanced flow $Q = \dot{m}_o / \rho$ across two streams of fan total efficiency $\eta_f$ is

$$
\Delta P_{\mathrm{fan,elec}} = \frac{2 \, Q \, \Delta P_{\mathrm{core}}}{\eta_f}.
$$

Comparing electric fan penalty against saved thermal power (accounting for chiller $\mathrm{COP}$ or heating efficiency $\eta_{\mathrm{heat}}$) yields the **net electrical/primary energy criterion**:

$$
\dot{P}_{\mathrm{net,saved}} = \frac{\dot{Q}_{\mathrm{rec}}}{\mathrm{COP}} - \frac{2 \, Q \, \Delta P_{\mathrm{core}}}{\eta_f}.
$$

During extreme winter or summer hours, $\dot{Q}_{\mathrm{rec}}/\mathrm{COP}$ dwarfs the fan penalty by $10\times$ to $30\times$; during mild spring/autumn shoulder hours when $|h_o - h_r| \approx 0$, running air through a fixed ERV core wastes continuous fan electricity unless an automatic **bypass damper** diverts flow around the core!

### 4. Air-side economizer crossover

An air-side economizer opens outdoor dampers toward $f_{\mathrm{OA}} = 1.0$ whenever outdoor air provides free cooling. A naive **dry-bulb economizer** activates whenever $T_o < T_r$, which backfires badly on a mild, muggy morning ($T_o = 21\ ^\circ\mathrm{C}$, $90\%$ RH, $h_o = 57.5\ \mathrm{kJ/kg}$) compared with indoor air ($T_r = 22\ ^\circ\mathrm{C}$, $50\%$ RH, $h_r = 43.0\ \mathrm{kJ/kg}$): bringing in cooler but wetter air *increases* total chiller load by $+14.5\ \mathrm{kJ/kg}$! An **enthalpy economizer** switches on only when $h_o < h_r$ (and $W_o$ stays below dew-point limits).

## Fully worked example

A synthetic university teaching lab supplies $Q_o = 1.50\ \mathrm{m^3/s}$ ($\dot{m}_o = 1.80\ \mathrm{kg/s}$ at $\rho = 1.20\ \mathrm{kg/m^3}$) of balanced outdoor ventilation air through a membrane ERV core with $\varepsilon_s = 0.75$, $\varepsilon_L = 0.65$, and total enthalpy effectiveness $\varepsilon_h = 0.70$. Summer outdoor air is $T_o = 34.0\ ^\circ\mathrm{C}$, $W_o = 18.0\ \mathrm{g/kg}$ ($h_o = 80.36\ \mathrm{kJ/kg}$), while room exhaust is $T_r = 22.0\ ^\circ\mathrm{C}$, $W_r = 8.0\ \mathrm{g/kg}$ ($h_r = 42.47\ \mathrm{kJ/kg}$). Each side of the ERV core adds $\Delta P_{\mathrm{core}} = 180\ \mathrm{Pa}$ at fan total efficiency $\eta_f = 0.60$, and the central chiller operates at $\mathrm{COP} = 4.0$.

1. **Supply air state exiting the ERV core:**
   $$
   T_s = 34.0 - 0.75(34.0 - 22.0) = 34.0 - 9.0 = 25.0\ ^\circ\mathrm{C},
   $$
   $$
   W_s = 18.0 - 0.65(18.0 - 8.0) = 18.0 - 6.5 = 11.5\ \mathrm{g/kg}.
   $$

2. **Recovered total cooling power versus HRV-only sensible recovery:**
   - ERV total recovery:
     $$
     \dot{Q}_{\mathrm{rec,ERV}} = 0.70 \times 1.80 \times (80.36 - 42.47) = 0.70 \times 1.80 \times 37.89 = 47.74\ \mathrm{kW}.
     $$
   - Sensible-only HRV recovery ($\varepsilon_s = 0.75$, $c_{p,a} = 1.006$): $\dot{Q}_{\mathrm{rec,HRV}} = 0.75 \times 1.80 \times 1.006 \times 12.0 = 16.30\ \mathrm{kW}$—the ERV captures nearly $3\times$ more cooling load in this humid summer design condition!

3. **Core fan electrical penalty and net electrical power savings:**
   - Extra fan electrical power (supply + exhaust cores):
     $$
     \Delta P_{\mathrm{fan,elec}} = \frac{2 \times 1.50 \times 180}{0.60} = 900\ \mathrm{W} = 0.90\ \mathrm{kW}.
     $$
   - Chiller electrical power avoided by the ERV: $47.74 / 4.0 = 11.94\ \mathrm{kW}$.
   - Net electrical power reduction: $11.94 - 0.90 = 11.04\ \mathrm{kW}$ (a $13.3:1$ electric payback ratio at peak summer load!).

4. **Adiabatic mixing box check (recirculating AHU without ERV):** If an adjacent cleanroom mixes $f_{\mathrm{OA}} = 0.20$ outdoor air ($34.0\ ^\circ\mathrm{C}$, $18.0\ \mathrm{g/kg}$) with $80\%$ return air ($22.0\ ^\circ\mathrm{C}$, $8.0\ \mathrm{g/kg}$), the mixed-air state entering the coil is $T_m = 0.20(34.0) + 0.80(22.0) = 24.4\ ^\circ\mathrm{C}$ and $W_m = 0.20(18.0) + 0.80(8.0) = 10.0\ \mathrm{g/kg}$.

## Regimes, cross-contamination limits, and engineering scope

Rotary enthalpy wheels exhibit $1\%$ to $5\%$ exhaust-air carryover (purge-sector leakage) and porous membrane cores can absorb volatile organic compounds (VOCs); consequently, **enthalpy wheels and direct air-to-air exchangers must NEVER couple hazardous chemical fume-hood or infectious biosafety exhaust directly to clean supply air!** Hazardous laboratory exhausts require strictly zero-cross-contamination **run-around glycol loops** (lower effectiveness $\varepsilon_s \approx 0.45\text{ to }0.55$, liquid-pumped between physically separated coils) or separate clean general-exhaust streams. Furthermore, sub-freezing winter operation below $-10\ ^\circ\mathrm{C}$ risks condensate frosting on the exhaust exit face, requiring preheat or defrost bypass cycles. All calculations here are synthetic educational models and do not constitute ASHRAE/PE mechanical engineering designs or biosafety heat-recovery approvals.
