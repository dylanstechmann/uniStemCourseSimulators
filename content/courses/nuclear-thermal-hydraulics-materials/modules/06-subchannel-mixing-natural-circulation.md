# Subchannel Enthalpy Mixing and Natural-Circulation Decay-Heat Loops

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Lateral Subchannel Transport and Passive Buoyancy Loops

Adjacent subchannels in open fuel bundles communicate laterally across inter-rod gaps of width $s_{ij} = P - D$ via two distinct transport modes:

- **Turbulent interchange mixing ($W'_{ij}$, $\text{kg/(m}\cdot\text{s)}$):** Random eddies exchange fluid equally in both directions across the gap, producing **zero net lateral mass transfer** yet transporting net enthalpy from hot to cool lanes at rate $W'_{ij}(h_i - h_j)$ per unit length.
- **Diversion cross-flow ($w_{ij}$, $\text{kg/(m}\cdot\text{s)}$):** Lateral static pressure gradients ($\Delta p_{ij} \ne 0$) from uneven boiling or spacer blockages drive **net directional mass transfer**, coupling axial mass and momentum conservation across parallel lanes.

At the primary-loop scale, when forced pumps are unavailable after shutdown, residual fission-product decay heat $\dot{Q}_{\text{dec}}$ is rejected via **single-phase natural circulation**: density differences between a heated core and an elevated heat exchanger drive continuous passive thermosyphon flow obeying analytical one-third / two-thirds scaling laws.

## 2. First-Principles Derivation

### 2.1 Subchannel Turbulent Mixing Enthalpy Exchange and Relaxation Length

Consider two identical parallel subchannels $1$ (hot) and $2$ (cool) carrying equal axial mass flow $\dot{m}_1 = \dot{m}_2 = \dot{m}$ ($w_{12} = 0$) with uniform linear heat rates $q'_1 > q'_2$ and turbulent mixing rate $W'_{12}$ (often scaled via mixing Stanton number $\beta_m = W'_{12} / (\bar{G} s_{12}) \approx 0.005\text{–}0.02$ in bare bundles and up to $0.08$ behind mixing vanes). Steady energy conservation across slice $dz$ yields:

$$\dot{m}\frac{dh_1}{dz} = q'_1 - W'_{12}(h_1 - h_2), \qquad \dot{m}\frac{dh_2}{dz} = q'_2 + W'_{12}(h_1 - h_2).$$

Adding confirms global energy conservation ($\dot{m}\frac{d(h_1+h_2)}{dz} = q'_1 + q'_2$). Subtracting yields a linear first-order ODE for the inter-subchannel enthalpy difference $\Delta h(z) \equiv h_1(z) - h_2(z)$:

$$\frac{d(\Delta h)}{dz} + \frac{2 W'_{12}}{\dot{m}}\,\Delta h = \frac{q'_1 - q'_2}{\dot{m}}.$$

Defining the asymptotic enthalpy difference $\Delta h_\infty \equiv \frac{q'_1 - q'_2}{2 W'_{12}}$ and mixing relaxation length $L_{\text{mix}} \equiv \frac{\dot{m}}{2 W'_{12}}$, integrating from $\Delta h(0) = 0$ with integrating factor $e^{z/L_{\text{mix}}}$ gives:

$$\Delta h(z) = \Delta h_\infty\left(1 - e^{-z / L_{\text{mix}}}\right) = \frac{q'_1 - q'_2}{2 W'_{12}}\left(1 - e^{-2 W'_{12} z / \dot{m}}\right).$$

For weak mixing ($z \ll L_{\text{mix}}$), $\Delta h(z) \approx \frac{q'_1 - q'_2}{\dot{m}}\,z$ (isolated pipes); for strong mixing ($z \gg L_{\text{mix}}$), $\Delta h(z)$ saturates at $\Delta h_\infty$, shedding half the power difference $(q'_1 - q'_2)/2$ continuously into the cooler lane. In real fuel bundles, mixing-vane spacer grids add decaying axial swirl onto the bare-rod turbulence floor, often modeled as $W'_{12}(z) = W'_{12,\text{bare}} + W'_{12,\text{vane}}\,e^{-(z - z_{\text{grid}})/L_{\text{swirl}}}$ with swirl decay length $L_{\text{swirl}} \approx 15\text{–}30\,D_h$. Whenever lateral pressure gradients $\Delta p_{12} \ne 0$ arise (for example, because subchannel $1$ boils earlier and develops higher two-phase pressure drop), a lateral momentum balance drives **diversion cross-flow** $w_{12}$ ($\text{kg/(m}\cdot\text{s)}$), modifying axial mass balances ($\frac{d\dot{m}_1}{dz} = -w_{12}$, $\frac{d\dot{m}_2}{dz} = +w_{12}$) and convecting donor-cell enthalpy $w_{12} h^*$ from the higher-pressure hot lane into its cooler neighbor.

### 2.2 Closed-Loop Boussinesq Natural-Circulation Momentum–Energy Coupling

Consider a closed single-phase loop containing a heated core of vertical height $H_h$ (thermal center $z_h$) and an elevated cooler of height $H_c$ (thermal center $z_c > z_h$), with thermal-center separation $\Delta z_{\text{th}} = z_c - z_h$. Integrating the steady 1D momentum balance around the closed contour ($\oint dp = 0$, zero net momentum-flux change) balances buoyancy head against total loop hydraulic drag:

$$-\oint \rho(s)\,g\,dz = \oint \left(\frac{f_i}{D_{h,i}} + \sum K_k\,\delta(s - s_k)\right)\frac{\dot{m}^2}{2\rho_0 A_i^2}\,ds.$$

Applying the **Boussinesq approximation** ($\rho(T) = \rho_0\left[1 - \beta_{\text{th}}(T - T_0)\right]$ inside gravity only) and noting $\oint \rho_0 g\,dz = 0$ yields the buoyancy driving head $\Delta p_{\text{buoy}} = \rho_0 \beta_{\text{th}} g \oint T(s)\,dz$. For uniform upward heating across the core ($T_{\text{cold}} \to T_{\text{hot}} = T_{\text{cold}} + \Delta T_{\text{nc}}$ over $[z_h - H_h/2, z_h + H_h/2]$) and uniform downward cooling across the elevated sink ($T_{\text{hot}} \to T_{\text{cold}}$ over $[z_c + H_c/2, z_c - H_c/2]$) linked by adiabatic hot-riser and cold-downcomer legs, evaluating $\oint T\,dz$ with mean loop temperature $\bar{T} = (T_{\text{hot}} + T_{\text{cold}})/2$ cancels both $H_h$ and $H_c$ identically:

$$\oint T(s)\,dz = \bar{T}\,H_h + T_{\text{hot}}\left(z_c + \frac{H_c}{2} - z_h - \frac{H_h}{2}\right) - \bar{T}\,H_c - T_{\text{cold}}\left(z_c - \frac{H_c}{2} - z_h + \frac{H_h}{2}\right) = \Delta T_{\text{nc}}\,(z_c - z_h).$$

Defining lumped loop hydraulic resistance $R_{\text{loop}} \equiv \sum_i \frac{f_i L_i / D_{h,i} + K_i}{A_i^2}$ ($\text{m}^{-4}$) and substituting steady energy conservation $\Delta T_{\text{nc}} = \dot{Q}_{\text{dec}} / (\dot{m} c_p)$ yields:

$$\rho_0 \beta_{\text{th}} g \left(\frac{\dot{Q}_{\text{dec}}}{\dot{m} c_p}\right)\Delta z_{\text{th}} = R_{\text{loop}}\,\frac{\dot{m}^2}{2\rho_0} \implies \dot{m}^3 = \frac{2 \rho_0^2 \beta_{\text{th}} g\,\dot{Q}_{\text{dec}}\,\Delta z_{\text{th}}}{c_p R_{\text{loop}}}.$$

Solving for $\dot{m}$ and $\Delta T_{\text{nc}}$ proves the exact **one-third / two-thirds natural-circulation scaling laws**:

$$\dot{m} = \left(\frac{2 \rho_0^2 \beta_{\text{th}} g\,\dot{Q}_{\text{dec}}\,\Delta z_{\text{th}}}{c_p R_{\text{loop}}}\right)^{1/3} \propto \left(\frac{\dot{Q}_{\text{dec}}\,\Delta z_{\text{th}}}{R_{\text{loop}}}\right)^{1/3}, \qquad \Delta T_{\text{nc}} = \left(\frac{\dot{Q}_{\text{dec}}^2 R_{\text{loop}}}{2 \rho_0^2 \beta_{\text{th}} g c_p^2\,\Delta z_{\text{th}}}\right)^{1/3} \propto \dot{Q}_{\text{dec}}^{2/3}.$$

Notice a vital passive-design sensitivity: keeping the hot-leg exit subcooled ($T_{\text{hot}} = T_{\text{cold}} + \Delta T_{\text{nc}} < T_{\text{sat}}(P)$) benefits from raising elevation separation $\Delta z_{\text{th}}$ or lowering loop resistance $R_{\text{loop}}$, yet because both appear inside a cube root ($\Delta T_{\text{nc}} \propto (R_{\text{loop}} / \Delta z_{\text{th}})^{1/3}$), cutting $\Delta T_{\text{nc}}$ in half requires an eightfold improvement in $\Delta z_{\text{th}} / R_{\text{loop}}$. When distributed friction $f \propto Re^{-n}$ dominates over form losses ($n = 0$), loop drag scales as $\dot{m}^{2 - n}$, generalizing the scaling exponents cleanly to $\dot{m} \propto (\dot{Q}_{\text{dec}}\,\Delta z_{\text{th}})^{1/(3 - n)}$ and $\Delta T_{\text{nc}} \propto \dot{Q}_{\text{dec}}^{(2 - n)/(3 - n)}$.

## 3. Quantitative Scaling and Regime Comparison

| Loop Hydraulic / Transport Regime | Friction Exponent $n$ | Mass-Flow Scaling $\dot{m}(\dot{Q}, \Delta z_{\text{th}})$ | Temperature-Rise Scaling $\Delta T_{\text{nc}}$ | Doubling $\dot{Q}_{\text{dec}}$ |
| --- | --- | --- | --- | --- |
| Form-loss / rough dominated | $n = 0$ | $\dot{m} \propto (\dot{Q}\,\Delta z_{\text{th}})^{1/3}$ | $\Delta T_{\text{nc}} \propto \dot{Q}^{2/3}\,\Delta z_{\text{th}}^{-1/3}$ | $\dot{m} \times 1.260$, $\Delta T \times 1.587$ |
| McAdams smooth turbulent | $n = 0.20$ | $\dot{m} \propto (\dot{Q}\,\Delta z_{\text{th}})^{0.357}$ | $\Delta T_{\text{nc}} \propto \dot{Q}^{0.643}\,\Delta z_{\text{th}}^{-0.357}$ | $\dot{m} \times 1.281$, $\Delta T \times 1.561$ |
| Blasius smooth turbulent | $n = 0.25$ | $\dot{m} \propto (\dot{Q}\,\Delta z_{\text{th}})^{4/11}$ | $\Delta T_{\text{nc}} \propto \dot{Q}^{7/11}\,\Delta z_{\text{th}}^{-4/11}$ | $\dot{m} \times 1.287$, $\Delta T \times 1.554$ |
| Laminar passive loop | $n = 1.00$ | $\dot{m} \propto (\dot{Q}\,\Delta z_{\text{th}})^{1/2}$ | $\Delta T_{\text{nc}} \propto \dot{Q}^{1/2}\,\Delta z_{\text{th}}^{-1/2}$ | $\dot{m} \times 1.414$, $\Delta T \times 1.414$ |
| Turbulent mixing ($W'_{ij}$) | Zero net lateral $\dot{m}$ | Relaxation over $L_{\text{mix}} = \dot{m}/(2 W'_{12})$ | Caps $\Delta h \le (q'_1 - q'_2)/(2 W'_{12})$ | Boosted by spacer vanes |
| Diversion cross-flow ($w_{ij}$) | Net lateral mass shift | Redistributes $\dot{m}_i(z)$ across lanes | Couples axial momentum & enthalpy | Driven by lateral $\Delta p_{ij}$ |

## 4. Worked Example: Subchannel Mixing and Natural-Circulation Loop

Consider two subchannels ($\dot{m}_1 = \dot{m}_2 = 0.300\text{ kg/s}$, $q'_1 = 36.0\text{ kW/m}$, $q'_2 = 24.0\text{ kW/m}$, $W'_{12} = 0.120\text{ kg/(m}\cdot\text{s)}$) entering step $\Delta z = 0.50\text{ m}$ at $h_1 - h_2 = 20.0\text{ kJ/kg}$:

$$\Delta h_1 = \frac{\left[36.0 - 0.120(20.0)\right]\,(0.50)}{0.300} = 56.00\text{ kJ/kg}$$

versus $60.00\text{ kJ/kg}$ unmixed. From $\Delta h(0) = 0$, $L_{\text{mix}} = 1.250\text{ m}$ and $\Delta h_\infty = 50.0\text{ kJ/kg}$, capping $\Delta h(3.60\text{ m}) = 47.2\text{ kJ/kg}$ instead of $144.0\text{ kJ/kg}$ isolated ($67\%$ peaking reduction).

Next, for a passive $10.0\text{ MW}$ decay-heat loop ($\Delta z_{\text{th}} = 8.00\text{ m}$, $R_{\text{loop}} = 2500\text{ m}^{-4}$, $\rho_0 = 780.0\text{ kg/m}^3$, $\beta_{\text{th}} = 1.40 \times 10^{-3}\text{ K}^{-1}$, $c_p = 4500\text{ J/(kg}\cdot\text{K)}$, $g = 9.81\text{ m/s}^2$):

$$\dot{m} = \left(\frac{2(780.0)^2(1.40 \times 10^{-3})(9.81)(1.00 \times 10^7)(8.00)}{(4500)(2500)}\right)^{1/3} = 49.17\text{ kg/s},$$

$$\Delta T_{\text{nc}} = \frac{1.00 \times 10^7}{49.17 \times 4500} = 45.20\text{ K}, \qquad \Delta p_{\text{buoy}} = (780.0)(1.40 \times 10^{-3})(9.81)(45.20)(8.00) = 3.874\text{ kPa}.$$

## 5. Model Breakdown and Engineering Confounders

- **Two-phase void drift:** In boiling bundles, bubbles migrate toward larger, faster interior subchannels even against concentration gradients, requiring an equilibrium void-offset term beyond gradient diffusion.
- **Riser flashing and geysering:** Lower hydrostatic pressure near the top of a tall chimney can cause subcooled core-exit liquid to flash into steam, triggering surge–collapse **geysering oscillations**.
- **Non-condensable gas binding:** Trapped hydrogen or nitrogen at inverted U-tube peaks breaks the liquid siphon, adding opposing gravitational head that can arrest circulation.
- **Laminar transition and loop asymmetry:** At very low decay powers, $Re$ drops toward laminar friction ($f \propto 1/Re$), raising loop resistance above constant-$R_{\text{loop}}$ estimates and permitting parallel-loop stagnation.

This formulation assumes constant $R_{\text{loop}}$, linear heater/cooler density profiles, and single-phase liquid throughout the loop. All parameters are synthetic teaching models without operational or licensing relevance.
