# Building-Envelope Heat, Moisture, and Ventilation Balances: Thermal Bridges, Dew Point, and ACH

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no energy-code certification, HVAC commissioning procedure, or indoor-air regulatory claim.

## 1. Series Resistance, Parallel-Path Bridging, and Dew-Point Interfaces

A framed building wall separates conditioned indoor air ($T_i$) from exterior air ($T_o$). Under steady 1D conduction through layers of thickness $L_k$ and conductivity $k_k$, series resistance sums with interior/exterior surface films ($R_{si}, R_{so}$), while framing studs spanning area fraction $f_{\text{bridge}}$ create parallel conductance paths:

$$R_{\text{path}} = R_{si} + \sum_{k=1}^{m} \frac{L_k}{k_k} + R_{so}, \qquad U_{\text{eff}} = (1 - f_{\text{bridge}}) U_{\text{cav}} + f_{\text{bridge}} U_{\text{stud}}, \qquad R_{\text{eff}} = \frac{1}{U_{\text{eff}}}.$$

Because steel conductivity ($\approx 50\text{ W/(m}\cdot\text{K)}$) exceeds mineral wool ($\approx 0.038\text{ W/(m}\cdot\text{K)}$) by $> 1300\times$, even $f_{\text{bridge}} = 0.10$ of uninsulated metal framing can double $U_{\text{eff}}$ unless continuous exterior insulation breaks the bridge. Along any 1D path, interface temperature $T_m$ at cumulative resistance $R_{i \to m}$ drops linearly:

$$T_m = T_i - \frac{R_{i \to m}}{R_{\text{path}}}(T_i - T_o), \qquad e_s(T) = 0.6108 \exp\!\left(\frac{17.27\,T}{T + 237.3}\right) \quad [\text{kPa}], \qquad e_v = \text{RH}\cdot e_s(T_i).$$

If humid indoor air reaches an internal plane where $T_m < T_{\text{dp}}$ ($e_v > e_s(T_m)$), interstitial condensation occurs unless a warm-side vapor control layer blocks diffusion or exterior insulation warms the sheathing above $T_{\text{dp}}$.

## 2. Coupled Conductive and Ventilation (ACH) Sensible Heat Balance

Steady sensible thermal demand couples envelope conduction across exterior surfaces $A_j$ with outdoor air exchange rate $\text{ACH}$ ($\text{h}^{-1}$) across interior volume $V_{\text{room}}$:

$$Q_{\text{cond}} = \left(\sum_j U_{\text{eff},j} A_j\right)(T_i - T_o), \qquad Q_{\text{vent}} = \rho_a c_{p,a}\left(\frac{\text{ACH}\cdot V_{\text{room}}}{3600}\right)(T_i - T_o),$$

where $\rho_a c_{p,a} \approx 1.20 \times 1005 = 1206\text{ J/(m}^3\cdot\text{K)}$. In tight, super-insulated enclosures, ventilation and uncontrolled infiltration often exceed wall conduction.

## 3. First-Principles Derivation: Series–Parallel Thermal Bounds, Glaser Vapor-Diffusion Profile, and Transient Ventilation Dilution Balance

### 3.1 Fourier Conduction Bounds for Thermal Bridging ($U_{\parallel}$ vs. $U_{\perp}$)

In steady 1D conduction without internal heat generation, Fourier's law $q'' = -k \frac{dT}{dx} = \text{const}$ integrates across each layer $k$ to $\Delta T_k = q'' (L_k / k_k) = q'' R_k$. Summing temperature drops across all layers and boundary convective films proves series resistance addition $R_{\text{path}} = R_{si} + \sum R_k + R_{so}$ and linear temperature division $T_m = T_i - (R_{i \to m}/R_{\text{path}})(T_i - T_o)$.

In a real 2D framed assembly with stud fraction $f$, lateral heat transfer occurs between high-$k$ studs and adjacent sheathing. Two exact variational bounds bracket true effective transmittance $U_{\text{2D}}$:
1. **Parallel-path (adiabatic-plane) bound $U_{\parallel}$:** assumes zero lateral heat flow between cavity and stud columns, summing conductances in parallel:
   $$U_{\parallel} = (1 - f) U_{\text{cav}} + f U_{\text{stud}}.$$
2. **Isothermal-plane bound $U_{\perp}$:** assumes infinite lateral conductance across every layer interface, combining cavity and stud resistances in parallel *within* the framed layer $f$ before summing series sheathing and film layers:
   $$R_{\perp} = R_{si} + R_{\text{gyp}} + \left(\frac{1 - f}{R_{\text{ins}}} + \frac{f}{R_{\text{stud,layer}}}\right)^{-1} + R_{\text{sheath}} + R_{so}, \qquad U_{\perp} = \frac{1}{R_{\perp}}.$$

By Jensen's inequality for the convex reciprocal $1/R$, $U_{\parallel} \le U_{\text{2D}} \le U_{\perp}$ holds for every multi-layer assembly: low-conductivity wood studs lie close to $U_{\parallel}$, whereas high-conductivity steel C-studs pull $U_{\text{2D}}$ sharply upward toward $U_{\perp}$! Adding exterior continuous insulation $R_{\text{ext}}$ in series outside the stud plane reduces both bounds simultaneously.

### 3.2 Glaser Steady Vapor-Diffusion Condensation Profile

Water vapor diffuses across porous building layers obeying Fick's law in partial-pressure form, $g_v = -\delta_p \frac{dp_v}{dx}$, where $\delta_p = \delta_a / \mu$ is layer vapor permeability ($\text{kg/(m}\cdot\text{s}\cdot\text{Pa)}$), $\delta_a \approx 2.0 \times 10^{-10}\text{ kg/(m}\cdot\text{s}\cdot\text{Pa)}$ is still-air permeability, and $\mu$ is the dimensionless vapor-diffusion resistance factor. Defining layer vapor resistance $Z_k = L_k / \delta_{p,k}$ (or equivalent air thickness $s_{d,k} = \mu_k L_k$), steady dry-wall vapor flux $g_v = (p_{v,i} - p_{v,o}) / Z_{\text{tot}}$ creates a piecewise linear vapor-pressure profile at plane $m$:

$$p_{v,m} = p_{v,i} - \frac{Z_{i \to m}}{Z_{\text{tot}}}(p_{v,i} - p_{v,o}).$$

Plot $p_{v,m}$ against saturation vapor pressure $p_{\text{sat}}(T_m)$ derived from the linear thermal profile $T_m$. Wherever the dry profile crosses above $p_{\text{sat}}(T_c)$ at cold plane $c$, vapor pressure clamps locally at $p_{\text{sat}}(T_c)$, splitting the wall into an inflow zone ($i \to c$) and outflow drying zone ($c \to o$). Mass balance at plane $c$ yields the exact **Glaser condensation mass flux**:

$$g_{\text{cond}} = g_{v,\text{in}} - g_{v,\text{out}} = \frac{p_{v,i} - p_{\text{sat}}(T_c)}{Z_{i \to c}} - \frac{p_{\text{sat}}(T_c) - p_{v,o}}{Z_{c \to o}} \quad [\text{kg/(m}^2\cdot\text{s)}].$$

Minimizing $g_{\text{cond}}$ requires either raising warm-side resistance $Z_{i \to c}$ (interior vapor retarder), lowering exterior resistance $Z_{c \to o}$ (vapor-open exterior sheathing), or raising $T_c$ via exterior continuous insulation so $p_{\text{sat}}(T_c)$ stays above $p_{v,c}$.

### 3.3 Steady and Transient Well-Mixed Ventilation Dilution ($\text{ACH}$ and $\text{CO}_2$ Buildup)

Consider a well-mixed interior volume $V$ supplied with fresh outdoor air at volumetric rate $\dot{V} = \text{ACH}\cdot V$ ($\text{m}^3/\text{h}$, with $\text{ACH}$ in $\text{h}^{-1}$) carrying outdoor tracer concentration $C_{\text{out}}$ (e.g., $\text{CO}_2$ volume fraction) alongside steady indoor occupant generation rate $G$ ($\text{m}^3/\text{h}$). Species conservation obeys:

$$V \frac{dC}{dt} = G + \dot{V}(C_{\text{out}} - C) \implies \frac{dC}{dt} + \text{ACH}\cdot C = \text{ACH}\cdot C_{\text{ss}}, \qquad C_{\text{ss}} = C_{\text{out}} + \frac{G}{\dot{V}}.$$

Solving this first-order linear ODE via integrating factor $e^{\text{ACH}\cdot t}$ from initial concentration $C(0) = C_0$ yields the exact transient buildup/decay law:

$$C(t) = C_{\text{ss}} + (C_0 - C_{\text{ss}}) e^{-\text{ACH}\cdot t} = C_{\text{out}} + \frac{G}{\dot{V}}\left(1 - e^{-\text{ACH}\cdot t}\right) + (C_0 - C_{\text{out}})e^{-\text{ACH}\cdot t}.$$

The flushing time constant $\tau = 1 / \text{ACH}$ governs approach to equilibrium: after $t = 3\tau$, $95\%$ of the transient has elapsed, while steady excess $\Delta C_{\text{ss}} = G / (\text{ACH}\cdot V)$ scales inversely with outdoor airflow.

## 4. Worked Example: Stud Bridging, Glaser Plane, and Ventilation Balance

Evaluate synthetic wall `SynthEnv-9` ($A_{\text{wall}} = 120.0\text{ m}^2$, $T_i = 21.0\,^\circ\text{C}$, $\text{RH}_i = 50\%$, $T_o = -9.0\,^\circ\text{C}$, $\Delta T = 30.0\text{ K}$, $R_{si} = 0.12$, $R_{so} = 0.04\text{ m}^2\cdot\text{K/W}$): $12\text{ mm}$ gypsum ($k = 0.16$), $140\text{ mm}$ mineral wool ($k = 0.035$) bridged over $f_{\text{bridge}} = 0.15$ by timber studs ($k_{\text{stud}} = 0.14$), and $20\text{ mm}$ exterior sheathing ($k = 0.10$).

1. **Cavity vs. stud resistance and $U_{\text{eff}}$:** $R_{\text{gyp}} = 0.075$, $R_{\text{ins}} = 4.000$, $R_{\text{stud,layer}} = 1.000$, $R_{\text{sheath}} = 0.200$. Thus $R_{\text{cav}} = 4.435$ ($U_{\text{cav}} = 0.2255$) and $R_{\text{stud}} = 1.435$ ($U_{\text{stud}} = 0.6969\text{ W/(m}^2\cdot\text{K)}$), giving $U_{\parallel} = 0.85(0.2255) + 0.15(0.6969) = 0.2962\text{ W/(m}^2\cdot\text{K)}$ ($+31.4\%$ above unbridged cavity; $Q_{\text{wall}} = 1066\text{ W}$). Notice the isothermal bound gives $R_{\perp} = 0.435 + (0.85/4.0 + 0.15/1.0)^{-1} = 3.194 \implies U_{\perp} = 0.3131\text{ W/(m}^2\cdot\text{K)}$.
2. **Condensation check at sheathing inner face:** $R_{i \to s} = 4.195 \implies T_s = 21.0 - (4.195/4.435)(30.0) = -7.38\,^\circ\text{C}$. Indoor vapor pressure is $e_v = 0.50 \times 2.486 = 1.243\text{ kPa}$ ($T_{\text{dp}} \approx 10.2\,^\circ\text{C} \gg -7.38\,^\circ\text{C}$), confirming condensation risk without vapor control or exterior insulation.
3. **Ventilation sensible load and $\text{CO}_2$ buildup:** For $V_{\text{room}} = 300.0\text{ m}^3$ at $\text{ACH} = 0.50\text{ h}^{-1}$, $Q_{\text{vent}} = 1206(0.50 \times 300/3600)(30.0) = 1508\text{ W}$ and flushing time constant $\tau = 2.00\text{ h}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Hygrothermal / Ventilation Regime | Controlling Parameter | Governing Scaling Law | Physical Design Lever |
| --- | --- | --- | --- |
| Wood-framed cavity wall | $k_{\text{stud}}/k_{\text{ins}} \approx 3\text{–}4$ | $U_{\text{eff}} \approx U_{\parallel} = (1-f)U_{\text{cav}} + f U_{\text{stud}}$ | Moderate $15\%\text{–}35\%$ bridging penalty |
| Steel-stud uninsulated wall | $k_{\text{steel}}/k_{\text{ins}} > 1300$ | $U_{\text{2D}} \to U_{\perp}$ (isothermal bound) | Cuts nominal cavity R-value roughly in half without exterior break |
| Cold-climate vapor diffusion | $p_{v,c} > p_{\text{sat}}(T_c)$ | $g_{\text{cond}} = (p_{v,i} - p_{\text{sat}})/Z_{i\to c} - (p_{\text{sat}} - p_{v,o})/Z_{c\to o}$ | Exterior insulation warms $T_c$; warm-side retarder raises $Z_{i\to c}$ |
| Tight envelope sensible balance | Low $U_{\text{eff}} A$, finite $\text{ACH}$ | $Q_{\text{vent}} / Q_{\text{cond}} \propto \text{ACH}\cdot V / (U_{\text{eff}} A)$ | Heat-recovery ventilation (HRV) needed once $Q_{\text{vent}} > Q_{\text{cond}}$ |
| Transient occupied room $\text{CO}_2$ | $\tau = 1/\text{ACH}$, $G / \dot{V}$ | $C(t) = C_{\text{out}} + (G/\dot{V})(1 - e^{-\text{ACH}\cdot t})$ | Higher $\text{ACH}$ lowers both steady excess and equilibration lag |

## 6. Model Breakdown & Field Confounders

1D thermal circuits, Glaser diffusion, and well-mixed $\text{CO}_2$ balances break down under four field confounders:
1. **Air-leakage moisture convection:** Moist indoor air streaming through tiny electrical-box or rim-joist cracks transports $10\text{–}100\times$ more water into cold cavities than pure Fickian vapor diffusion predicted by Glaser diagrams.
2. **2D/3D point thermal bridges and solar–longwave radiation:** Balcony slabs, shelf angles, and fastener arrays create 3D heat paths and localized cold interior condensation spots, while daytime solar absorption reverses exterior wall heat flux.
3. **Hygroscopic buffering, capillary liquid drying, and latent HVAC loads:** Wood and masonry store and wick liquid moisture dynamically (WUFI transient physics), while humid outdoor ventilation air adds latent dehumidification loads absent from sensible $Q_{\text{vent}}$.
4. **Non-operational boundaries:** All envelope and ventilation parameters (`SynthEnv-9`) are synthetic educational values conferring no energy-code permit, indoor-air certification, or HVAC commissioning authority.
