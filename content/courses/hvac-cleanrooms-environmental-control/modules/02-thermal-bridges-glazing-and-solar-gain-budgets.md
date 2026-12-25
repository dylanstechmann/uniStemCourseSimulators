# Thermal Bridges, Fenestration SHGC & Solar Heat Gain Budgets

## Learning aims

Even when an engineer specifies deeply insulated opaque walls, measured building heating and cooling loads routinely exceed center-of-wall predictions by $20\%$ to $60\%$. Two envelope features drive this discrepancy: **geometric and structural thermal bridges** (slab edges, window perimeters, roof parapets, and steel fasteners that create two- and three-dimensional heat-flow short circuits) and **transparent fenestration** (glazing assemblies that simultaneously conduct heat across lower $R$-values and admit high-intensity short-wave solar radiation). This module derives the linear and point thermal-bridge accounting framework ($\Psi$ and $\chi$ transmittances), formulates surface condensation temperature factors ($f_{R\mathrm{si}}$), derives the solar heat gain coefficient ($\mathrm{SHGC}$) and net window energy balance, and quantifies window-to-wall ratio ($\mathrm{WWR}$) and exterior shading trade-offs.

## Linear and point thermal bridges in real envelopes

A **thermal bridge** is any localized region of the building envelope where the uniform one-dimensional heat flux assumed in Module 1 is disrupted by either a material penetration of higher conductivity (such as a concrete floor slab projecting to form an exterior balcony, or a metal curtain-wall mullion) or a geometric change in surface area (such as an exterior corner where outer heat-dissipating area exceeds inner heat-receiving area).

Because two-dimensional corner and junction heat flows cannot be captured accurately by 1D parallel-path area fractions alone, building physics decomposes the total transmission heat-transfer coefficient $H_{\mathrm{tr}}$ ($\mathrm{W/K}$) of an envelope into three additive parts:

$$
H_{\mathrm{tr}} = \sum_{j} U_j A_j + \sum_{k} \Psi_k L_k + \sum_{m} \chi_m.
$$

Here $U_j A_j$ sums the clear-field opaque walls, roofs, floors, and glazing assemblies; $\Psi_k$ ($\mathrm{W/(m\cdot K)}$) is the **linear thermal transmittance** of junction $k$ of length $L_k$ ($\mathrm{m}$), representing the *extra* heat flow per meter of junction per Kelvin beyond what the adjacent clear-field $U_j A_j$ terms already count; and $\chi_m$ ($\mathrm{W/K}$) is the **point thermal transmittance** of discrete fasteners, tie rods, or structural column penetrations.

Dividing the linear-bridge contribution by a wall's opaque area $A_{\mathrm{wall}}$ expresses its penalty as an equivalent increase in wall transmittance:

$$
U_{\mathrm{eff}} = U_0 + \frac{\sum_k \Psi_k L_k}{A_{\mathrm{wall}}}.
$$

Consider how severe an unmitigated thermal bridge can be: a well-insulated laboratory wall may achieve $U_0 = 0.22\ \mathrm{W/(m^2\cdot K)}$, yet an uninsulated concrete floor-slab edge running $L = 40\ \mathrm{m}$ across a $160\ \mathrm{m^2}$ facade with $\Psi = 0.60\ \mathrm{W/(m\cdot K)}$ adds $0.60 \times 40 / 160 = 0.15\ \mathrm{W/(m^2\cdot K)}$—degrading the entire wall assembly by $+68\%$! Installing a structural thermal break reduces $\Psi$ to $0.08\ \mathrm{W/(m\cdot K)}$, shrinking the bridge penalty to just $0.02\ \mathrm{W/(m^2\cdot K)}$.

## Derivation: cold-spot temperature factor, glazing solar gain, and net fenestration balance

### 1. Dimensionless temperature factor $f_{R\mathrm{si}}$ for condensation and mold screening

Thermal bridges pose a local durability hazard long before they dominate whole-building energy bills because heat funnels out rapidly at corners and window frames, depressing the minimum interior surface temperature $T_{\mathrm{si,min}}$. Defining the dimensionless **temperature factor**

$$
f_{R\mathrm{si}} = \frac{T_{\mathrm{si,min}} - T_o}{T_i - T_o},
$$

notice that $f_{R\mathrm{si}}$ is an intrinsic geometric-thermal property of the steady junction (independent of $T_i$ and $T_o$ as long as conductivities and film coefficients are constant). Rearranging predicts the minimum corner temperature under any design climate:

$$
T_{\mathrm{si,min}} = T_o + f_{R\mathrm{si}}\,(T_i - T_o).
$$

For an ideal 1D wall without bridges, Module 1 showed $T_{\mathrm{si}} = T_i - U R_{\mathrm{si}}(T_i - T_o)$, which gives $f_{R\mathrm{si,1D}} = 1 - U R_{\mathrm{si}}$. At a poorly detailed 2D corner or uninsulated aluminum window frame, $f_{R\mathrm{si}}$ can drop below $0.70$, depressing $T_{\mathrm{si,min}}$ far below the room air temperature. Because mold germination occurs whenever local surface relative humidity stays above $80\%$ (well *before* liquid condensation at $100\%$ RH), European and high-performance building design heuristics commonly screen junctions against a synthetic teaching criterion such as $f_{R\mathrm{si}} \ge 0.75$ (for standard indoor humidity).

### 2. Fenestration optical transmission, inward absorbed fraction, and SHGC

When incident solar irradiance $I_{\mathrm{inc}}$ ($\mathrm{W/m^2}$) strikes a window of area $A_g$, a fraction $\tau_s$ transmits directly into the room as short-wave solar radiation, a fraction $\rho_s$ reflects back outdoors, and a fraction $\alpha_s = 1 - \tau_s - \rho_s$ is absorbed within the glass panes and frame. The absorbed solar energy warms the glazing, and a fraction $N_i$ of that absorbed heat transfers inward into the conditioned room via convection and long-wave re-radiation (with $1 - N_i$ rejected outdoors). Combining direct transmission and inward-flowing absorbed heat defines the **Solar Heat Gain Coefficient** ($\mathrm{SHGC}$):

$$
\mathrm{SHGC} = \tau_s + N_i \alpha_s.
$$

With an exterior shading multiplier $F_{\mathrm{shade}} \in [0, 1]$ (where $F_{\mathrm{shade}} = 1.0$ denotes unshaded glazing and $F_{\mathrm{shade}} = 0.25$ denotes an exterior louver blocking $75\%$ of incident irradiance), the solar heat gain rate entering the room is

$$
\dot{Q}_{\mathrm{sol}} = \mathrm{SHGC} \cdot A_g \cdot I_{\mathrm{inc}} \cdot F_{\mathrm{shade}}.
$$

Crucially, **exterior shading** intercepts solar radiation *before* it reaches the glass, reducing $I_{\mathrm{inc}} F_{\mathrm{shade}}$ directly, whereas **interior blinds** absorb sunlight *inside* the glass plane, trapping much of the absorbed energy inside the room as convective sensible cooling load!

### 3. Net window heat balance and facade WWR sensitivity

Combining solar gain (always positive into the room) with conductive-convective transfer across window transmittance $U_g$ (positive into the room when $T_o > T_i$, negative heat loss when $T_o < T_i$) gives the instantaneous net heat gain through the fenestration:

$$
\dot{Q}_{\mathrm{win,net}} = \mathrm{SHGC} \cdot A_g \cdot I_{\mathrm{inc}} \cdot F_{\mathrm{shade}} + U_g A_g (T_o - T_i).
$$

On a facade of gross area $A_{\mathrm{fac}}$ with window-to-wall ratio $\mathrm{WWR} = A_g / A_{\mathrm{fac}}$, the area-averaged conductive transmittance is

$$
U_{\mathrm{fac}} = \mathrm{WWR}\,U_g + (1 - \mathrm{WWR})\,U_{\mathrm{wall}}.
$$

Because even triple-pane low-emissivity glazing ($U_g \approx 1.0\text{ to }1.4\ \mathrm{W/(m^2\cdot K)}$) conducts $4\times$ to $6\times$ more heat per square meter than a super-insulated wall ($U_{\mathrm{wall}} \approx 0.20\ \mathrm{W/(m^2\cdot K)}$), doubling WWR from $25\%$ to $50\%$ sharply increases winter conductive heat loss AND summer peak cooling demand unless exterior shading and spectrally selective low-SHGC coatings are carefully engineered.

## Fully worked example

Audit the south facade of a synthetic university laboratory suite with gross facade area $A_{\mathrm{fac}} = 200\ \mathrm{m^2}$ and $\mathrm{WWR} = 0.30$ ($A_g = 60.0\ \mathrm{m^2}$ glazing, $A_{\mathrm{wall}} = 140.0\ \mathrm{m^2}$ opaque wall). The opaque wall clear-field transmittance is $U_{\mathrm{wall}} = 0.24\ \mathrm{W/(m^2\cdot K)}$, the glazing has $U_g = 1.60\ \mathrm{W/(m^2\cdot K)}$ and $\mathrm{SHGC} = 0.42$, and structural junctions include $L_{\mathrm{slab}} = 40.0\ \mathrm{m}$ of concrete slab edge ($\Psi_{\mathrm{slab}} = 0.35\ \mathrm{W/(m\cdot K)}$), $L_{\mathrm{win}} = 80.0\ \mathrm{m}$ of window perimeter ($\Psi_{\mathrm{win}} = 0.08\ \mathrm{W/(m\cdot K)}$), and $10$ structural steel brackets ($\chi = 0.50\ \mathrm{W/K}$ each).

1. **Total facade transmission heat-transfer coefficient $H_{\mathrm{tr}}$:**
   - Opaque wall: $U_{\mathrm{wall}} A_{\mathrm{wall}} = 0.24 \times 140.0 = 33.60\ \mathrm{W/K}$.
   - Glazing: $U_g A_g = 1.60 \times 60.0 = 96.00\ \mathrm{W/K}$.
   - Linear bridges: $\Psi_{\mathrm{slab}} L_{\mathrm{slab}} + \Psi_{\mathrm{win}} L_{\mathrm{win}} = 0.35(40.0) + 0.08(80.0) = 14.00 + 6.40 = 20.40\ \mathrm{W/K}$.
   - Point bridges: $10 \times 0.50 = 5.00\ \mathrm{W/K}$.
   $$
   H_{\mathrm{tr}} = 33.60 + 96.00 + 20.40 + 5.00 = 155.00\ \mathrm{W/K}.
   $$
   Observe the hierarchy: glazing accounts for $61.9\%$ of facade transmission loss, opaque walls only $21.7\%$, and thermal bridges $16.4\%$ ($25.40\ \mathrm{W/K}$—almost as large as the entire $140\ \mathrm{m^2}$ opaque wall!).

2. **Peak summer afternoon window heat gain** ($T_i = 22.0\ ^\circ\mathrm{C}$, $T_o = 34.0\ ^\circ\mathrm{C}$, $I_{\mathrm{inc}} = 550\ \mathrm{W/m^2}$, unshaded $F_{\mathrm{shade}} = 1.0$):
   - Solar gain: $\dot{Q}_{\mathrm{sol}} = 0.42 \times 60.0 \times 550 \times 1.0 = 13{,}860\ \mathrm{W} = 13.86\ \mathrm{kW}$.
   - Glazing conduction: $\dot{Q}_{\mathrm{cond},g} = 1.60 \times 60.0 \times (34.0 - 22.0) = 1{,}152\ \mathrm{W} = 1.152\ \mathrm{kW}$.
   - Total net window cooling load: $\dot{Q}_{\mathrm{win,net}} = 13.86 + 1.152 = 15.012\ \mathrm{kW}$.
   Solar gain exceeds conductive gain across the glass by a factor of $12.0\times$! Adding exterior horizontal louvers that cut incident solar flux to $F_{\mathrm{shade}} = 0.30$ reduces $\dot{Q}_{\mathrm{sol}}$ to $4.158\ \mathrm{kW}$ and total window load to $5.310\ \mathrm{kW}$—cutting peak facade chiller demand by $9.70\ \mathrm{kW}$ ($-64.6\%$).

3. **Winter cold-spot screening at the uninsulated slab edge** ($T_i = 21.0\ ^\circ\mathrm{C}$, $T_o = -9.0\ ^\circ\mathrm{C}$, junction temperature factor $f_{R\mathrm{si}} = 0.68$):
   $$
   T_{\mathrm{si,min}} = -9.0 + 0.68\,[21.0 - (-9.0)] = -9.0 + 20.4 = 11.4\ ^\circ\mathrm{C}.
   $$
   If the laboratory operates at $21.0\ ^\circ\mathrm{C}$ and $55\%$ RH ($T_{\mathrm{dp}} \approx 11.6\ ^\circ\mathrm{C}$), water condenses directly at the slab-edge corner! Mitigating the thermal bridge to raise $f_{R\mathrm{si}}$ to $0.82$ lifts $T_{\mathrm{si,min}}$ to $15.6\ ^\circ\mathrm{C}$, restoring a safe $4.0\ \mathrm{K}$ condensation margin.

## Regimes, assumptions, and model limitations

Steady $\Psi$-value catalogs and constant-$\mathrm{SHGC}$ algebraic budgets omit four physical realities: (i) **solar incidence-angle dependence**, because Fresnel reflection causes $\mathrm{SHGC}(\theta)$ to fall steeply at grazing angles above $60^\circ$; (ii) **radiant-to-convective lag**, since transmitted short-wave solar radiation heats interior floors and lab benches first and enters room air over several hours (the cooling-load factor effect); (iii) **internal-versus-external dimension conventions** for $\Psi$, because $\Psi_{\mathrm{ext}}$ and $\Psi_{\mathrm{int}}$ differ whenever corner geometry changes reference length; and (iv) **thermal-mass coupling** in heavyweight concrete facades. All numerical scenarios here are original synthetic teaching exercises and do not constitute ASHRAE/ISO certified thermal-bridge simulations or PE building-envelope stamps.
