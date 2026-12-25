# Sensible & Latent Cooling Loads, Sensible Heat Ratio (SHR) & Dehumidification Coils

## Learning aims

Controlling indoor temperature without controlling humidity produces muggy, corrosion-prone laboratories and condensation-damaged cleanrooms; conversely, dehumidifying humid outdoor air to a strict cleanroom dew point frequently forces cooling coils to overcool supply air below the required room supply temperature, triggering a wasteful **reheat energy penalty**. This module derives the steady control-volume energy and moisture balances across chilled-water cooling coils, decomposes total cooling capacity into sensible and latent components via the **Sensible Heat Ratio (SHR)**, defines the cooling-coil **Apparatus Dew Point (ADP)** and **Bypass Factor (BF)**, and quantifies condensate extraction and simultaneous cooling-plus-reheat penalties.

## Control-volume balances across a dehumidifying coil

Consider moist air entering a finned-tube cooling coil at dry-air mass flow rate $\dot{m}_a$ ($\mathrm{kg_{da}/s}$), dry-bulb temperature $T_1$, humidity ratio $W_1$, and specific enthalpy $h_1$, and leaving at $(T_2, W_2, h_2)$. Whenever the average chilled coil-surface temperature (the **Apparatus Dew Point**, $T_{\mathrm{ADP}}$) sits below the entering air's dew-point temperature $T_{\mathrm{dp},1}$, moisture condenses onto the fins and drains out of the pan at liquid condensate mass flow rate

$$
\dot{m}_w = \dot{m}_a (W_1 - W_2).
$$

Neglecting the tiny sensible enthalpy carried out by the liquid condensate stream ($h_f \approx 4.19\,T_2 \ll h_{fg}$), steady first-law conservation gives the **total cooling rate** $\dot{Q}_{\mathrm{tot}}$ ($\mathrm{kW}$, with $h$ in $\mathrm{kJ/kg_{da}}$):

$$
\dot{Q}_{\mathrm{tot}} = \dot{m}_a (h_1 - h_2).
$$

Substituting the moist-air enthalpy expression $h = c_{p,a} T + W(h_{fg,0} + c_{p,v} T)$ and grouping terms separates total cooling cleanly into **sensible cooling** (temperature drop at constant moisture) and **latent cooling** (condensation at reference temperature):

$$
\dot{Q}_s = \dot{m}_a \, c_{p,m} \, (T_1 - T_2), \qquad \dot{Q}_L = \dot{m}_a \, h_{fg} \, (W_1 - W_2), \qquad \dot{Q}_{\mathrm{tot}} \approx \dot{Q}_s + \dot{Q}_L,
$$

where the moist-air specific heat is $c_{p,m} = c_{p,a} + W_{\mathrm{avg}} c_{p,v} \approx 1.02\ \mathrm{kJ/(kg\cdot K)}$ (or $c_{p,a} = 1.006\ \mathrm{kJ/(kg\cdot K)}$ in dry-air approximations; always match the formula stated in each problem!) and $h_{fg} \approx 2501\ \mathrm{kJ/kg}$.

The dimensionless **Sensible Heat Ratio** ($\mathrm{SHR}$) measures the fraction of total cooling (or room heat gain) that is sensible:

$$
\mathrm{SHR} = \frac{\dot{Q}_s}{\dot{Q}_s + \dot{Q}_L} = \frac{\dot{Q}_s}{\dot{Q}_{\mathrm{tot}}}.
$$

A data center or dry microelectronics cleanroom filled with motors, servers, and lights operates near $\mathrm{SHR} \approx 0.90\text{ to }0.98$, whereas a humid outdoor ventilation stream or an occupied wet biology lab with open water baths can exhibit $\mathrm{SHR} \approx 0.30\text{ to }0.60$. On a psychrometric chart ($T$ horizontal, $W$ vertical), $\mathrm{SHR}$ sets the exact slope $\Delta W / \Delta T$ of the room condition line connecting room state $(T_r, W_r)$ to supply state $(T_s, W_s)$.

## Derivation: coil bypass factor, apparatus dew point, and the overcooling-reheat penalty

### 1. Idealized two-stream coil bypass model

No real finned coil brings $100\%$ of passing air all the way to saturation at the fin temperature $T_{\mathrm{ADP}}$. A classical engineering model represents the leaving air as an adiabatic mixture of a fraction $(1 - \mathrm{BF})$ that equilibrates completely at the saturated coil surface $(T_{\mathrm{ADP}}, W_{\mathrm{ADP}})$ and a **Bypass Factor** fraction $\mathrm{BF} \in (0, 1)$ that passes unchanged from inlet state $(T_1, W_1)$:

$$
T_2 = \mathrm{BF}\,T_1 + (1 - \mathrm{BF})\,T_{\mathrm{ADP}} \implies \mathrm{BF} = \frac{T_2 - T_{\mathrm{ADP}}}{T_1 - T_{\mathrm{ADP}}}.
$$

Similarly, for humidity ratio (when the entire coil surface is wet):

$$
W_2 = \mathrm{BF}\,W_1 + (1 - \mathrm{BF})\,W_{\mathrm{ADP}}.
$$

Higher coil face velocity or fewer tube rows raise $\mathrm{BF}$ (commonly $0.10\text{ to }0.25$ for $4$- to $6$-row chilled-water coils), whereas deeper $8$-row coils with lower face velocity push $\mathrm{BF}$ down toward $0.05$, permitting tighter dehumidification at higher chilled-water temperatures.

### 2. Why low-SHR rooms force simultaneous cooling and reheat

Suppose a conditioned laboratory must simultaneously remove internal sensible load $\dot{Q}_{s,\mathrm{room}}$ and internal latent load $\dot{Q}_{L,\mathrm{room}}$ at a specified supply mass flow $\dot{m}_s$. To hold room state $(T_r, W_r)$ steady, the supply air entering the room must satisfy both balances simultaneously:

$$
T_{s,\mathrm{req}} = T_r - \frac{\dot{Q}_{s,\mathrm{room}}}{\dot{m}_s c_{p,m}}, \qquad W_{s,\mathrm{req}} = W_r - \frac{\dot{Q}_{L,\mathrm{room}}}{\dot{m}_s h_{fg}}.
$$

Look closely at what happens during part-load conditions (say mild, humid rainy weather when external solar and wall heat gains vanish so $\dot{Q}_{s,\mathrm{room}}$ is small, yet outdoor ventilation humidity remains high): to condense enough water vapor so the coil exit reaches $W_{\mathrm{coil}} = W_{s,\mathrm{req}}$, the coil must chill the air down near saturation at temperature $T_{\mathrm{coil}} \approx T_{\mathrm{dp}}(W_{s,\mathrm{req}}) + 1\text{ to }2\ \mathrm{K}$ (for instance, $11.5\ ^\circ\mathrm{C}$). However, supplying $11.5\ ^\circ\mathrm{C}$ air into a lightly loaded room would overcool the room far below setpoint ($T_{s,\mathrm{req}} = 17.5\ ^\circ\mathrm{C}$)! A conventional single-path air handler therefore activates a terminal **reheat coil** to warm the already-chilled air from $T_{\mathrm{coil}}$ back up to $T_{s,\mathrm{req}}$:

$$
\dot{Q}_{\mathrm{reheat}} = \dot{m}_s \, c_{p,m} \, (T_{s,\mathrm{req}} - T_{\mathrm{coil}}).
$$

Every kilowatt of terminal reheat is paid **twice**: once as extra electricity/chiller cooling to overcool the air below $T_{s,\mathrm{req}}$, and a second time as boiler gas or electric resistance heat to warm it back up! Decoupling latent dehumidification from sensible cooling via a **Dedicated Outdoor Air System (DOAS)** with enthalpy recovery (Module 6) or desiccant dehumidification (Module 12) eliminates massive reheat waste in high-airflow laboratories.

## Fully worked example

A synthetic laboratory cooling coil treats $\dot{m}_a = 2.00\ \mathrm{kg_{da}/s}$ of entering mixed air at $T_1 = 26.0\ ^\circ\mathrm{C}$ and $W_1 = 14.0\ \mathrm{g/kg}$ ($0.0140\ \mathrm{kg/kg}$). The coil has apparatus dew point $T_{\mathrm{ADP}} = 10.0\ ^\circ\mathrm{C}$ (where saturated humidity ratio at $101{,}325\ \mathrm{Pa}$ is $W_{\mathrm{ADP}} = 7.65\ \mathrm{g/kg}$) and bypass factor $\mathrm{BF} = 0.15$. Use $c_{p,m} = 1.02\ \mathrm{kJ/(kg\cdot K)}$ and $h_{fg} = 2501\ \mathrm{kJ/kg}$.

1. **Leaving coil temperature and humidity ratio:**
   $$
   T_2 = 0.15(26.0) + 0.85(10.0) = 3.90 + 8.50 = 12.40\ ^\circ\mathrm{C},
   $$
   $$
   W_2 = 0.15(14.0) + 0.85(7.65) = 2.10 + 6.5025 = 8.6025\ \mathrm{g/kg}.
   $$

2. **Sensible, latent, and total cooling loads and SHR:**
   $$
   \dot{Q}_s = 2.00 \times 1.02 \times (26.0 - 12.40) = 27.744\ \mathrm{kW},
   $$
   $$
   \dot{Q}_L = 2.00 \times 2501 \times (0.0140 - 0.0086025) = 26.998\ \mathrm{kW},
   $$
   $$
   \dot{Q}_{\mathrm{tot}} = 27.744 + 26.998 = 54.742\ \mathrm{kW}, \qquad \mathrm{SHR} = \frac{27.744}{54.742} = 0.5068.
   $$
   Nearly half of the chiller plant's cooling capacity is spent condensing water vapor rather than lowering air temperature!

3. **Condensate drainage rate:**
   $$
   \dot{m}_w = 2.00 \times (0.0140 - 0.0086025) = 0.010795\ \mathrm{kg/s} = 38.86\ \mathrm{kg/h} \approx 38.9\ \mathrm{L/h}.
   $$

4. **Part-load reheat penalty:** Suppose the room requires $T_{s,\mathrm{req}} = 17.40\ ^\circ\mathrm{C}$ at this same $W_2 = 8.60\ \mathrm{g/kg}$ humidity target. Reheating $2.00\ \mathrm{kg/s}$ from $12.40\ ^\circ\mathrm{C}$ up to $17.40\ ^\circ\mathrm{C}$ consumes
   $$
   \dot{Q}_{\mathrm{reheat}} = 2.00 \times 1.02 \times (17.40 - 12.40) = 10.20\ \mathrm{kW},
   $$
   meaning $18.6\%$ of the entire $54.74\ \mathrm{kW}$ cooling load was immediately cancelled by artificial reheat!

## Regimes, failure modes, and operational boundaries

The linear bypass-factor model loses accuracy when: (i) **partial wet/dry coil transitions** occur (air cools sensibly through the first rows before reaching dew point, causing the actual state path to curve rather than follow a straight line to $T_{\mathrm{ADP}}$); (ii) **chilled-water supply temperature rises** above $T_{\mathrm{dp},1}$, driving latent capacity to zero while room humidity climbs unchecked; (iii) **excessive coil face velocity** ($v_{\mathrm{face}} > 2.5\text{ to }2.8\ \mathrm{m/s}$) strips liquid condensate droplets off the fins and carries them downstream into ducts and HEPA filters, causing biological fouling and filter rupture; and (iv) **high-airflow cleanroom recirculation** uses oversized cooling coils at low $\Delta T$ where VAV fan-heat gain itself accounts for $10\%$ to $25\%$ of room sensible cooling load. All values here are original synthetic educational models and do not constitute PE chiller-plant sizing or clinical/cleanroom HVAC commissioning approval.
