# Natural Convection and Phase-Change Heat Transfer

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no boiler pressure-safety certification or reactor departure-from-nucleate-boiling qualification claims.

## 1. Buoyancy-Driven Natural Convection ($Gr$ and $Ra$)

Natural convection arises without pumps or fans when density gradients caused by temperature differences interact with gravity $g$. Under the **Boussinesq approximation** (density varies linearly with temperature solely in the buoyancy term, $\Delta \rho \approx -\rho \beta \Delta T$, where $\beta = 1/T$ for an ideal gas), the ratio of buoyancy to viscous forces defines the Grashof number $Gr_L$, and its product with $Pr$ defines the Rayleigh number $Ra_L$:

$$Gr_L = \frac{g \beta (T_s - T_\infty) L^3}{\nu^2}, \qquad Ra_L = Gr_L\,Pr = \frac{g \beta (T_s - T_\infty) L^3}{\nu \alpha}.$$

Transition to turbulence on an isothermal vertical plate occurs near $Ra_{L,c} \approx 10^9$. Across all Rayleigh numbers ($Ra_L \le 10^{12}$), the **Churchill–Chu correlation** provides smooth vertical-plate scaling:

$$\overline{Nu}_L = \left\{0.825 + \frac{0.387\,Ra_L^{1/6}}{\left[1 + (0.492/Pr)^{9/16}\right]^{8/27}}\right\}^2.$$

For laminar vertical plates ($Ra_L < 10^9$), a simpler accurate correlation is $\overline{Nu}_L = 0.68 + 0.670\,Ra_L^{1/4}\left[1 + (0.492/Pr)^{9/16}\right]^{-4/9}$. Mixed-convection importance is gauged by Richardson number $Ri = Gr_L / Re_L^2$: pure natural convection dominates when $Ri \gg 1$, forced convection dominates when $Ri \ll 0.1$.

## 2. Pool Boiling Regimes and Critical Heat Flux

When a heated submerged surface exceeds saturation temperature $T_{\text{sat}}$ by excess temperature $\Delta T_e = T_s - T_{\text{sat}}$, pool boiling traverses distinct physical regimes:
1. **Free convection boiling** ($\Delta T_e \lesssim 5\text{ K}$ for water at $1\text{ atm}$): single-phase buoyant plumes without vapor bubbles.
2. **Nucleate boiling:** vapor bubbles nucleate at wall micro-cavities, producing extreme heat fluxes via microlayer evaporation and liquid agitation, scaled by the **Rohsenow correlation** ($q''_s \propto \Delta T_e^3$).
3. **Critical Heat Flux (CHF, Zuber limit):** hydrodynamic Taylor/Helmholtz instability of escaping vapor jets starves the surface of liquid replenishment:
   $$q''_{\max} = C_{\text{CHF}}\,h_{fg}\,\rho_v^{1/2}\left[\sigma g (\rho_l - \rho_v)\right]^{1/4}, \qquad C_{\text{CHF}} \approx 0.149.$$
4. **Transition and film boiling:** beyond the **Leidenfrost point** ($q''_{\min}$), a continuous insulating vapor blanket covers the surface, causing severe wall temperature excursions in heat-flux-controlled systems.

## 3. Laminar Film Condensation (Nusselt Theory)

When saturated vapor at $T_{\text{sat}}$ contacts a cool vertical plate ($T_s < T_{\text{sat}}$) of height $L$, liquid condensate drains downward under gravity against viscosity. Balancing gravity, shear, and latent heat release across a thin laminar film ($Re_\delta < 30$) gives **Nusselt's analytical average convection coefficient**:

$$\bar{h}_L = 0.943\left[\frac{\rho_l(\rho_l - \rho_v) g h'_{fg} k_l^3}{\mu_l (T_{\text{sat}} - T_s) L}\right]^{1/4}, \qquad h'_{fg} = h_{fg} + 0.68\,c_{p,l}(T_{\text{sat}} - T_s),$$

and on a single horizontal tube of outer diameter $D$, the coefficient $0.943$ becomes $0.729$. Because condensate thickens downward, a horizontal tube or short plate outperforms a tall vertical surface of identical area.

## 4. Worked Example: Vertical Plate Natural Convection and Laminar Condensation

Consider a vertical plate ($L = 0.600\text{ m}$, $T_s = 360.0\text{ K}$) in quiescent ideal-gas air at $T_\infty = 300.0\text{ K}$ ($T_f = 330.0\text{ K}$, $\beta = 1/330.0\text{ K}^{-1}$, $\nu = 1.88 \times 10^{-5}\text{ m}^2/\text{s}$, $\alpha = 2.66 \times 10^{-5}\text{ m}^2/\text{s}$, $k_f = 0.0284\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.707$, $g = 9.81\text{ m/s}^2$):
- Rayleigh number: $Ra_L = \frac{9.81(1/330.0)(60.0)(0.600)^3}{1.88 \times 10^{-5} \times 2.66 \times 10^{-5}} = 7.702 \times 10^8 < 10^9$ (laminar).
- Laminar Churchill–Chu gives $\overline{Nu}_L = 0.68 + 0.670(7.702 \times 10^8)^{1/4}[1 + (0.492/0.707)^{9/16}]^{-4/9} = 87.22$, so $\bar{h}_L = \frac{87.22 \times 0.0284}{0.600} = 4.128\text{ W}/(\text{m}^2\cdot\text{K})$.

For a horizontal tube ($D = 0.025\text{ m}$, $T_s = 353.0\text{ K}$) condensing synthetic vapor at $T_{\text{sat}} = 373.0\text{ K}$ ($\rho_l = 965\text{ kg/m}^3$, $\rho_v = 0.60\text{ kg/m}^3$, $h'_{fg} = 2.28 \times 10^6\text{ J/kg}$, $k_l = 0.675\text{ W}/(\text{m}\cdot\text{K})$, $\mu_l = 3.15 \times 10^{-4}\text{ Pa}\cdot\text{s}$):
- $\bar{h}_D = 0.729\left[\frac{965(964.4)(9.81)(2.28 \times 10^6)(0.675)^3}{3.15 \times 10^{-4}(20.0)(0.025)}\right]^{1/4} = 11{,}698\text{ W}/(\text{m}^2\cdot\text{K})$, illustrating why phase-change coefficients exceed gas convection by orders of magnitude.

## 5. Model Assumptions and Scope Boundaries

Nusselt film condensation neglects vapor shear, film waviness, and noncondensable gas accumulation (even $1\%$ air strongly depresses condensation). Boiling CHF values assume clean horizontal upward-facing surfaces without forced subcooling. Synthetic pedagogical models only.
