# Building Thermal Envelopes, Multilayer Conduction & Composite U-Values

## Learning aims

Every controlled indoor environment—from a high-performance residential residence to a pharmaceutical cleanroom or precision metrology laboratory—begins at its physical boundary with the exterior climate. Before selecting chillers, heat-recovery ventilators, or HEPA fan-filter units, an environmental systems engineer must quantify how rapidly sensible thermal energy crosses the opaque building shell and where interior surface temperatures might drop low enough to trigger interstitial or surface condensation. This module develops steady one-dimensional multilayer heat conduction across walls and roofs, derives series and parallel-path composite thermal transmittance ($U$-value) bounds for framed assemblies, links wall $R$-value to diminishing conductive heat-loss returns, and calculates interior surface temperatures to screen for condensation risk.

## Thermal resistance networks and boundary films

A building enclosure separates conditioned indoor air at dry-bulb temperature $T_i$ from ambient outdoor air at temperature $T_o$. Heat crosses the assembly by three sequential physical processes: combined convection and long-wave thermal radiation between the indoor room and the interior wall surface, solid conduction (and enclosed-cavity transport) through multiple material layers, and combined convection and sky/ground radiation at the exterior cladding surface.

Under steady, one-dimensional transport without internal heat generation, Fourier's law of conduction states that the conductive heat flux $q''$ ($\mathrm{W/m^2}$) through a homogeneous slab of thickness $L_j$ ($\mathrm{m}$) and thermal conductivity $k_j$ ($\mathrm{W/(m\cdot K)}$) is proportional to its temperature drop $\Delta T_j$:

$$
q'' = -k_j \frac{dT}{dx} = \frac{k_j}{L_j}\,\Delta T_j = \frac{\Delta T_j}{R_j}, \qquad R_j = \frac{L_j}{k_j}.
$$

Here $R_j$ is the layer thermal resistance in SI units of $\mathrm{m^2\cdot K/W}$ (often denoted $R_{\mathrm{SI}}$ to distinguish it cleanly from imperial $\mathrm{ft^2\cdot{}^\circ F\cdot h/Btu}$, where $1\ \mathrm{m^2\cdot K/W} = 5.678\ \mathrm{R_{IP}}$). At the interior and exterior faces, combined convective and linearized radiative exchange is represented by surface film resistances $R_{\mathrm{si}} = 1/h_i$ and $R_{\mathrm{so}} = 1/h_o$. Standard still-air indoor vertical-wall teaching conventions adopt $R_{\mathrm{si}} \approx 0.13\ \mathrm{m^2\cdot K/W}$ ($h_i \approx 7.7\ \mathrm{W/(m^2\cdot K)}$), while wind-swept outdoor winter surfaces adopt $R_{\mathrm{so}} \approx 0.04\ \mathrm{m^2\cdot K/W}$ ($h_o \approx 25\ \mathrm{W/(m^2\cdot K)}$).

Because steady one-dimensional energy conservation requires the exact same heat flux $q''$ to pass through every layer in series, the temperature differences across all films and solid layers sum algebraically:

$$
T_i - T_o = \Delta T_{\mathrm{si}} + \sum_{j=1}^{N} \Delta T_j + \Delta T_{\mathrm{so}} = q'' \left(R_{\mathrm{si}} + \sum_{j=1}^{N} \frac{L_j}{k_j} + R_{\mathrm{so}}\right) = q'' R_{\mathrm{tot}}.
$$

Defining the overall thermal transmittance (the **U-value**, in $\mathrm{W/(m^2\cdot K)}$) as $U = 1 / R_{\mathrm{tot}}$, the steady conductive heat transfer rate $\dot{Q}_{\mathrm{cond}}$ ($\mathrm{W}$) through a homogeneous envelope section of area $A$ ($\mathrm{m^2}$) is

$$
\dot{Q}_{\mathrm{cond}} = U A (T_i - T_o) = \frac{A\,\Delta T}{R_{\mathrm{tot}}}.
$$

Notice a vital geometric and economic consequence of this hyperbolic dependence: if an uninsulated base wall assembly has resistance $R_{\mathrm{base}}$ and we add continuous insulation of resistance $R_{\mathrm{ins}}$, then

$$
\dot{Q}_{\mathrm{cond}}(R_{\mathrm{ins}}) = \frac{A\,\Delta T}{R_{\mathrm{base}} + R_{\mathrm{ins}}}.
$$

Adding the first $1\ \mathrm{m^2\cdot K/W}$ of insulation onto an uninsulated $R_{\mathrm{base}} = 1.0\ \mathrm{m^2\cdot K/W}$ wall cuts conductive heat loss in half (a $50\%$ reduction). Adding a second $2\ \mathrm{m^2\cdot K/W}$ brings total resistance from $2.0$ to $4.0\ \mathrm{m^2\cdot K/W}$ (cutting the remaining loss in half again, saving $25\%$ of the original load), and pushing from $4.0$ to $6.0\ \mathrm{m^2\cdot K/W}$ saves only $8.3\%$ of the original uninsulated load. Once opaque walls reach $R_{\mathrm{tot}} \approx 4\text{ to }6\ \mathrm{m^2\cdot K/W}$, glazing losses, thermal bridges, and air infiltration rapidly overtake center-of-wall conduction as the dominant building heat-loss pathways.

## Derivation: parallel-path composite U-value, isothermal-plane bounds, and surface temperature

Real structural walls are rarely homogeneous slabs; wood timber studs, light-gauge steel studs, or concrete pilasters interrupt the insulated cavity at regular spacing (for example, $400\ \mathrm{mm}$ or $600\ \mathrm{mm}$ on center). Because the framing material conducts heat far better than mineral wool or rigid foam ($k_{\mathrm{wood}} \approx 0.13\ \mathrm{W/(m\cdot K)}$ and $k_{\mathrm{steel}} \approx 50\ \mathrm{W/(m\cdot K)}$ versus $k_{\mathrm{ins}} \approx 0.036\text{ to }0.040\ \mathrm{W/(m\cdot K)}$), heat flows preferentially through the studs. Two classical one-dimensional approximations bound the true two-dimensional effective transmittance $U_{\mathrm{true}}$:

1. **Parallel-path lower bound ($U_{\mathrm{par}}$):** Assume lateral heat flow between the framing zone (area fraction $f_{\mathrm{stud}}$) and the insulated cavity (area fraction $1 - f_{\mathrm{stud}}$) is zero, so each path conducts strictly perpendicular to the wall face from $T_i$ to $T_o$. Computing the series resistance $R_{\mathrm{stud}}$ through the framing line and $R_{\mathrm{cav}}$ through the insulated cavity yields individual path transmittances $U_{\mathrm{stud}} = 1/R_{\mathrm{stud}}$ and $U_{\mathrm{cav}} = 1/R_{\mathrm{cav}}$. By total energy conservation across wall area $A$,

$$
\dot{Q}_{\mathrm{par}} = \dot{Q}_{\mathrm{stud}} + \dot{Q}_{\mathrm{cav}} = \left[f_{\mathrm{stud}} U_{\mathrm{stud}} + (1 - f_{\mathrm{stud}}) U_{\mathrm{cav}}\right]\,A\,\Delta T,
$$

so the area-weighted composite transmittance and effective thermal resistance are

$$
U_{\mathrm{eff}} = f_{\mathrm{stud}} U_{\mathrm{stud}} + (1 - f_{\mathrm{stud}}) U_{\mathrm{cav}} = \frac{f_{\mathrm{stud}}}{R_{\mathrm{stud}}} + \frac{1 - f_{\mathrm{stud}}}{R_{\mathrm{cav}}}, \qquad R_{\mathrm{eff}} = \frac{1}{U_{\mathrm{eff}}}.
$$

2. **Isothermal-plane upper bound ($U_{\mathrm{iso}}$):** Assume infinitely high lateral conductivity at the boundaries of the framed layer so temperatures are uniform across every plane parallel to the wall. Within the composite framing layer of thickness $L_f$, the effective parallel resistance $R_{\mathrm{layer}}$ satisfies $1/R_{\mathrm{layer}} = f_{\mathrm{stud}}/R_{f,\mathrm{stud}} + (1 - f_{\mathrm{stud}})/R_{f,\mathrm{cav}}$, which is then added in series with the continuous sheathing, gypsum, continuous exterior insulation, and surface films:

$$
R_{\mathrm{iso}} = R_{\mathrm{si}} + R_{\mathrm{cont}} + \left(\frac{f_{\mathrm{stud}} k_{\mathrm{stud}}}{L_f} + \frac{(1 - f_{\mathrm{stud}}) k_{\mathrm{ins}}}{L_f}\right)^{-1} + R_{\mathrm{so}}, \qquad U_{\mathrm{iso}} = \frac{1}{R_{\mathrm{iso}}}.
$$

By variational energy principles for steady conduction, the true two-dimensional transmittance always sits between these bounds: $U_{\mathrm{par}} \le U_{\mathrm{true}} \le U_{\mathrm{iso}}$ (equivalently $R_{\mathrm{iso}} \le R_{\mathrm{true}} \le R_{\mathrm{par}}$). The direction follows from the two idealizations. The isothermal-plane model lets heat spread sideways into the conductive stud without resistance, so it **maximizes** heat flow ($U_{\mathrm{iso}} \ge U_{\mathrm{true}}$). The parallel-path model forbids sideways spreading, so it **minimizes** heat flow ($U_{\mathrm{par}} \le U_{\mathrm{true}}$). For wood-framed walls where $k_{\mathrm{wood}}/k_{\mathrm{ins}} \approx 3.5$, $U_{\mathrm{par}}$ and $U_{\mathrm{iso}}$ agree closely (often within $5\%$), so the parallel-path method provides a clean textbook estimate. For conductive metal studs ($k_{\mathrm{steel}}/k_{\mathrm{ins}} > 1000$), lateral conduction through gypsum and sheathing funnels heat strongly into the steel web, so engineers must use modified zone methods, exterior continuous insulation, or two-dimensional finite-element heat-transfer solvers rather than bare parallel-path averaging.

3. **Interior surface temperature ($T_{\mathrm{si}}$):** Because the same heat flux $q'' = (T_i - T_o)/R_{\mathrm{tot}}$ crosses the interior air film of resistance $R_{\mathrm{si}}$, the temperature drop across the indoor boundary film is $\Delta T_{\mathrm{si}} = q'' R_{\mathrm{si}}$. Subtracting this drop from room air temperature $T_i$ gives the interior surface temperature:

$$
T_{\mathrm{si}} = T_i - \frac{R_{\mathrm{si}}}{R_{\mathrm{tot}}}\,(T_i - T_o) = T_i - U R_{\mathrm{si}} (T_i - T_o).
$$

Along a poorly insulated framing path where $R_{\mathrm{stud}} \ll R_{\mathrm{cav}}$, the local surface temperature $T_{\mathrm{si,stud}}$ drops noticeably below the cavity center surface temperature. Whenever $T_{\mathrm{si}}$ falls below the indoor air dew-point temperature $T_{\mathrm{dp}}$ (derived in Module 4), liquid water condenses directly onto the wall, promoting mold colonization and corrupting cleanroom humidity control. Placing continuous rigid insulation outboard of the structural frame elevates $R_{\mathrm{stud}}$ dramatically, warming the entire structural frame above dew point and cutting parallel-path heat loss simultaneously.

## Fully worked example

Evaluate a synthetic timber-framed laboratory exterior wall of gross opaque area $A = 120\ \mathrm{m^2}$ separating conditioned indoor air at $T_i = 21.0\ ^\circ\mathrm{C}$ from winter outdoor air at $T_o = -4.0\ ^\circ\mathrm{C}$ ($\Delta T = 25.0\ \mathrm{K}$). The assembly consists of:
- Interior air film $R_{\mathrm{si}} = 0.13\ \mathrm{m^2\cdot K/W}$,
- Interior gypsum board: $L_1 = 0.015\ \mathrm{m}$, $k_1 = 0.25\ \mathrm{W/(m\cdot K)}$,
- Framed cavity layer ($L_2 = 0.140\ \mathrm{m}$): $85\%$ mineral-wool cavity ($k_{\mathrm{ins}} = 0.040\ \mathrm{W/(m\cdot K)}$) and $15\%$ timber studs ($f_{\mathrm{stud}} = 0.15$, $k_{\mathrm{stud}} = 0.140\ \mathrm{W/(m\cdot K)}$),
- Exterior plywood sheathing: $L_3 = 0.018\ \mathrm{m}$, $k_3 = 0.12\ \mathrm{W/(m\cdot K)}$,
- Exterior air film $R_{\mathrm{so}} = 0.04\ \mathrm{m^2\cdot K/W}$.

1. **Continuous series layers shared by both paths:**
   $$
   R_{\mathrm{shared}} = R_{\mathrm{si}} + \frac{0.015}{0.25} + \frac{0.018}{0.12} + R_{\mathrm{so}} = 0.13 + 0.06 + 0.15 + 0.04 = 0.38\ \mathrm{m^2\cdot K/W}.
   $$

2. **Cavity path and stud path resistances and transmittances:**
   - Insulated cavity: $R_{\mathrm{cav}} = 0.38 + 0.140 / 0.040 = 0.38 + 3.50 = 3.88\ \mathrm{m^2\cdot K/W} \implies U_{\mathrm{cav}} = 1 / 3.88 = 0.2577\ \mathrm{W/(m^2\cdot K)}$.
   - Timber stud path: $R_{\mathrm{stud}} = 0.38 + 0.140 / 0.140 = 0.38 + 1.00 = 1.38\ \mathrm{m^2\cdot K/W} \implies U_{\mathrm{stud}} = 1 / 1.38 = 0.7246\ \mathrm{W/(m^2\cdot K)}$.

3. **Parallel-path composite U-value and conductive heat loss:**
   $$
   U_{\mathrm{eff}} = 0.15(0.7246) + 0.85(0.2577) = 0.1087 + 0.2191 = 0.3278\ \mathrm{W/(m^2\cdot K)}, \qquad R_{\mathrm{eff}} = 3.051\ \mathrm{m^2\cdot K/W}.
   $$
   Notice that a $15\%$ framing fraction degrades whole-wall thermal resistance by $21.4\%$ (from $3.88$ down to $3.05\ \mathrm{m^2\cdot K/W}$)! The steady conductive heat loss through $A = 120\ \mathrm{m^2}$ at $\Delta T = 25.0\ \mathrm{K}$ is
   $$
   \dot{Q}_{\mathrm{cond}} = U_{\mathrm{eff}} A \Delta T = 0.3278 \times 120 \times 25.0 = 983.3\ \mathrm{W}.
   $$

4. **Interior surface temperatures over cavity versus stud:**
   - Over cavity center: $T_{\mathrm{si,cav}} = 21.0 - (0.13 / 3.88)(25.0) = 21.0 - 0.84 = 20.16\ ^\circ\mathrm{C}$.
   - Over timber stud: $T_{\mathrm{si,stud}} = 21.0 - (0.13 / 1.38)(25.0) = 21.0 - 2.36 = 18.64\ ^\circ\mathrm{C}$.
   Even for timber studs, the stud face runs $1.52\ \mathrm{K}$ colder than the adjacent cavity; for uninsulated steel framing, $T_{\mathrm{si,stud}}$ would plunge much further, risking condensation in a humidified cleanroom held at $50\%$ relative humidity ($T_{\mathrm{dp}} \approx 10.2\ ^\circ\mathrm{C}$) or localized dust "ghosting" driven by thermophoresis.

5. **Effect of adding $50\ \mathrm{mm}$ continuous exterior rigid foam ($k = 0.025\ \mathrm{W/(m\cdot K)}$, $R_{\mathrm{ci}} = 2.00\ \mathrm{m^2\cdot K/W}$):** Adding $2.00\ \mathrm{m^2\cdot K/W}$ to both paths gives $R_{\mathrm{cav}}' = 5.88$ and $R_{\mathrm{stud}}' = 3.38\ \mathrm{m^2\cdot K/W}$, dropping $U_{\mathrm{eff}}'$ to $0.15/3.38 + 0.85/5.88 = 0.1889\ \mathrm{W/(m^2\cdot K)}$ ($-42.4\%$ heat loss) and warming the stud interior surface to $20.04\ ^\circ\mathrm{C}$.

## Regimes, assumptions, and engineering scope

The steady 1D resistance-network model breaks down under four practical conditions: (i) **high-conductivity metallic thermal bridges** (steel studs, balcony slabs, shelf angles) where 2D/3D lateral conduction forces $U_{\mathrm{true}}$ well above $U_{\mathrm{par}}$; (ii) **moisture accumulation inside porous insulation**, which dramatically raises effective $k$ and adds latent vapor transport; (iii) **air convection bypassing fibrous batts** (wind washing or convective looping inside unsealed wall cavities); and (iv) **rapid diurnal thermal transients in heavyweight masonry or concrete envelopes**, where thermal capacitance ($\rho c_p L$) damps and phase-shifts peak cooling loads relative to steady-state $U\Delta T$. All parameters and wall assemblies in this module are synthetic educational models and do not constitute energy-code compliance calculations, moisture-hygrothermal certifications, or Professional Engineer (PE) mechanical design stamps.
