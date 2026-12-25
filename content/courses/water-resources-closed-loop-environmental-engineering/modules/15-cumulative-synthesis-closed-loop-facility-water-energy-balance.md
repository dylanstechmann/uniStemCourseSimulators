# Cumulative Synthesis: Coupled Closed-Loop Facility Water-Energy-Brine Balance

## Learning aims

Closed-loop water utilities behave as tightly coupled physical-chemical networks rather than independent textbook blocks. Adjusting a single design lever—such as raising reverse-osmosis recovery $Y$ to shrink brine disposal volume, cutting coagulant dose to save chemical cost, or undersizing membrane area to trim upfront CAPEX—propagates instantaneously through carbonate scaling chemistry, boundary-layer concentration polarization, optical UV transmittance, hydraulic pressure drop, and levelized lifecycle cost. This cumulative synthesis links every transport balance of the course around rehearsal facility `R_WTR_1` (Module 15), derives coupled perturbation sensitivities across the **water-energy-brine Pareto frontier**, quantifies two realistic operational upsets (pushing recovery from $75\%$ to $85\%\text{ to }90\%$, and experiencing a pretreatment turbidity/UVT collapse), and draws a sharp boundary between what coupled algebraic modeling proves versus what requires physical pilot testing and regulated engineering commissioning.

## End-to-end coupled water, salt, optical, and energy balance

Follow one steady operating loop around a modular closed-loop laboratory water utility delivering purified utility water $Q_p$ from reclaimed greywater capture fraction $r_{\mathrm{gw}}$ supplemented by fresh makeup water $Q_{\mathrm{makeup}}$:

1. **Volumetric water closure and brine coupling:**
   $$
   Q_{\mathrm{feed}} = \frac{Q_p}{Y}, \qquad Q_{\mathrm{brine}} = Q_p\,\frac{1 - Y}{Y}, \qquad R_{\mathrm{loop}} = r_{\mathrm{gw}}\,Y, \qquad Q_{\mathrm{makeup}} = Q_p\,\frac{1 - r_{\mathrm{gw}} Y}{r_{\mathrm{gw}}\,Y}\quad (\text{or } Q_{\mathrm{dem}}(1 - r_{\mathrm{gw}} Y)).
   $$
   Look at the structural conservation identity: for fixed permeate output $Q_p$, **every cubic meter of brine avoided by pushing $Y$ higher saves both fresh makeup water AND brine disposal cost**—creating strong economic pressure to crank $Y$ upward!

2. **Pretreatment clarification & carbonate-scaling boundary:**
   $$
   v_c = \frac{Q_p}{Y\,A_{\mathrm{clar}}}, \qquad \mathrm{CF} = \frac{1}{1 - Y}, \qquad \mathrm{LSI}_{\mathrm{brine}} = (\mathrm{pH}_f - \mathrm{pH}_{s,0}) + 2\log_{10}\!\left(\frac{1}{1 - Y}\right).
   $$
   As $Y \to 1$, $\mathrm{CF}$ diverges hyperbolically and $\mathrm{LSI}_{\mathrm{brine}}$ climbs logarithmically without bound, precipitating calcite scale on tail-end RO elements unless feed pH drops or hardness is removed upstream by ion exchange!

3. **Coupled membrane polarization, hydraulic flux capacity, and rejection:**
   $$
   \mathrm{CP} = \exp\!\left(\frac{1000\,Q_p}{A_{\mathrm{mem}}\,k_m}\right), \qquad \Pi_m = \mathrm{CP}\,\Pi_f\,\frac{1 + \mathrm{CF}}{2}, \qquad J_{\mathrm{cap}} = A_w\,(\Delta P_f - \Pi_m), \qquad R_{\mathrm{obs}} = \frac{J_{\mathrm{nom}}}{J_{\mathrm{nom}} + \mathrm{CP}\,B_s}.
   $$
   Notice the nonlinear interaction when $Y$ increases at fixed feed pressure $\Delta P_f$: rising $\mathrm{CF}$ drives channel osmotic pressure $\Pi_{\mathrm{avg}}$ sharply higher, multiplied *again* by $\mathrm{CP} > 1$, squeezing net driving pressure $\Delta P_f - \Pi_m$ rapidly toward zero!

4. **Upstream-to-downstream optical disinfection coupling:**
   $$
   E_{\mathrm{avg}} = E_0\,\frac{1 - e^{-\alpha_e b}}{\alpha_e\,b}, \qquad \alpha_e = -\ln(\mathrm{UVT}_{1\mathrm{cm}}), \qquad \mathrm{LRV} = k_{\mathrm{UV}}\,E_{\mathrm{avg}}\,\frac{3600\,V_{\mathrm{UV}}}{Q_p}.
   $$
   A pretreatment coagulation or clarifier upset that leaks humic color or colloidal turbidity downward hits **two** downstream barriers at once: fouling the RO membrane ($R_f$ growth, Module 6) and attenuating UV-C photons (Module 8)!

5. **Integrated energy and levelized cost balance:**
   $$
   \mathrm{SEC}_{\mathrm{tot}} = \frac{\Delta P_f}{3.6\,\eta_p}\left(\frac{1 - \eta_{\mathrm{ERD}}\,(1 - Y)}{Y}\right) + \mathrm{SEC}_{\mathrm{aux}}, \qquad \mathrm{LCOW} = \frac{C_{\mathrm{fixed,yr}}}{V_{\mathrm{yr}}} + \mathrm{SEC}_{\mathrm{tot}}\,p_{\mathrm{elec}} + c_{\mathrm{cart}} + q_{\mathrm{brine}}\,c_{\mathrm{brine}}.
   $$

## Derivation: coupled recovery sensitivity and the osmotic-scaling cliff

Examine what happens when an operator raises RO recovery $Y$ while maintaining fixed permeate output $Q_p$ and fixed membrane area $A_{\mathrm{mem}}$ (so $J_{\mathrm{nom}}$ and $\mathrm{CP}$ stay constant). Differentiating $\mathrm{CF} = (1 - Y)^{-1}$ and specific brine ratio $q_{\mathrm{brine}} = (1 - Y)/Y$ with respect to $Y$ reveals opposing logarithmic elasticities:

$$
\frac{d\ln \mathrm{CF}}{d\ln Y} = +\frac{Y}{1 - Y}, \qquad \frac{d\ln q_{\mathrm{brine}}}{d\ln Y} = -\frac{1}{1 - Y}.
$$

Evaluate both elasticities at $Y = 0.75$ versus $Y = 0.85$:
- At $Y = 0.75$: a $+1\%$ relative increase in $Y$ cuts brine volume by $-4.0\%$ while pushing concentration factor up $+3.0\%$—usually a favorable economic trade!
- At $Y = 0.85$: a $+1\%$ relative increase in $Y$ cuts brine volume by $-6.7\%$, yet spikes concentration factor by $+5.7\%$ and accelerates wall osmotic backpressure $\Pi_m = \mathrm{CP}\,\Pi_f\,(2 - Y)/(2(1 - Y))$ steeply upward!

To preserve constant target flux $J_{\mathrm{nom}}$ as $Y$ climbs, the high-pressure feed pump must boost transmembrane pressure to at least the minimum required hydraulic pressure $\Delta P_{f,\min}(Y)$:

$$
\Delta P_{f,\min}(Y) = \frac{J_{\mathrm{nom}}}{A_w} + \mathrm{CP}\,\Pi_f\,\frac{1 + (1 - Y)^{-1}}{2}.
$$

Substituting $\Delta P_{f,\min}(Y)$ back into $\mathrm{SEC}_{\mathrm{RO}}$ exposes a classic **U-shaped or plateauing energy curve**: at low recovery ($Y < 0.65$), pumping huge excess feedwater wastes energy (especially without an ERD); at very high recovery ($Y > 0.85$), rising osmotic pressure forces $\Delta P_f$ sharply upward, canceling the flow-reduction savings while slamming straight into the $\mathrm{LSI}_{\mathrm{brine}} \le +1.50$ calcite scaling ceiling!

Now derive the optical sensitivity of UV-C fluence to $\mathrm{UVT}_{1\mathrm{cm}}$ degradation. For moderate optical depth $\alpha_e b$, Taylor-expanding $E_{\mathrm{avg}}/E_0 = (1 - e^{-\alpha_e b})/(\alpha_e b) \approx 1 - \frac{1}{2}\alpha_e b + \frac{1}{6}(\alpha_e b)^2$ shows that every drop in $\mathrm{UVT}_{1\mathrm{cm}}$ raises $\alpha_e = -\ln(\mathrm{UVT}_{1\mathrm{cm}})$ nonlinearly: dropping $\mathrm{UVT}$ from $0.94$ ($\alpha_e = 0.0619\ \mathrm{cm^{-1}}$) to $0.78$ ($\alpha_e = 0.2485\ \mathrm{cm^{-1}}$) multiplies optical absorbance by **$4.02\times$**!

## Fully worked example

Perform a quantitative two-perturbation coupled synthesis audit around synthetic capstone rehearsal facility **R_WTR_1** ($Q_p = 2.00\ \mathrm{m^3/h}$, $Y_0 = 0.75$, $\mathrm{CF}_0 = 4.00$, $v_{c,0} = 0.889\ \mathrm{m/h}$, $\mathrm{LSI}_{\mathrm{brine},0} = +0.804$, $J_{\mathrm{nom}} = 20.00\ \mathrm{LMH}$, $\mathrm{CP} = 1.2840$, $\Pi_{m,0} = 0.8025\ \mathrm{MPa}$, $\Delta P_{f,0} = 1.75\ \mathrm{MPa}$, $J_{\mathrm{cap},0} = 23.69\ \mathrm{LMH}$, $R_{\mathrm{obs},0} = 99.046\%$, $\mathrm{UVT}_0 = 0.94$, $F_{\mathrm{UV},0} = 433.6\ \mathrm{J/m^2}$, $q_{\mathrm{brine},0} = 0.3333\ \mathrm{m^3/m^3}$, $\mathrm{SEC}_{\mathrm{tot},0} = 1.315\ \mathrm{kW\cdot h/m^3}$, $\mathrm{LCOW}_0 = 3.297\ \mathrm{CU/m^3}$).

1. **Perturbation A — Pushing RO recovery from $Y = 0.75$ to $Y = 0.85$ at fixed feed pressure $\Delta P_f = 1.75\ \mathrm{MPa}$:**
   - Brine burden drops dramatically: $q_{\mathrm{brine}}' = 0.15 / 0.85 = 0.1765\ \mathrm{m^3/m^3}$ ($-47.1\%$ brine volume!), and loop closure improves to $R_{\mathrm{loop}}' = 0.90 \times 0.85 = 0.765$ ($76.5\%$).
   - Concentration factor jumps from $4.00$ to $\mathrm{CF}' = 1 / 0.15 = 6.667$ ($+66.7\%$), lifting brine calcite scaling index to
     $$
     \mathrm{LSI}_{\mathrm{brine}}' = (6.90 - 7.30) + 2\log_{10}(6.667) = -0.400 + 1.648 = +1.248 \le +1.50
     $$
     (still below $+1.50$ at $Y = 0.85$, though pushing just $5$ percentage points further to $Y = 0.90$, $\mathrm{CF} = 10.0$, slams $\mathrm{LSI}_{\mathrm{brine}}$ to $-0.400 + 2.000 = +1.600 > +1.50$, failing the scaling screen!).
   - Meanwhile, wall osmotic backpressure surges $+53.3\%$ from $0.8025\ \mathrm{MPa}$ to
     $$
     \Pi_m' = 1.2840 \times 0.250 \times \frac{1 + 6.667}{2} = 1.2305\ \mathrm{MPa}!
     $$
   - Holding feed pressure fixed at $\Delta P_f = 1.75\ \mathrm{MPa}$ collapses membrane flux capacity far below the $20.00\ \mathrm{LMH}$ requirement:
     $$
     J_{\mathrm{cap}}' = 25.0\,(1.75 - 1.2305) = 12.99\ \mathrm{LMH} < 20.00\ \mathrm{LMH} \quad (\textbf{FAIL — membrane stalled!}).
     $$
   - To restore $J_{\mathrm{cap}} = 20.00\ \mathrm{LMH}$ at $Y = 0.85$, feed pressure must climb at least to $\Delta P_{f,\min} = 20.00/25.0 + 1.2305 = 2.031\ \mathrm{MPa}$ ($+16.0\%$ higher pump discharge pressure), raising RO pumping energy to $\mathrm{SEC}_{\mathrm{RO}}' = \frac{2.031}{3.6(0.78)}\frac{1 - 0.80(0.15)}{0.85} = 0.7443\ \mathrm{kW\cdot h/m^3}$ ($+12.0\%$ over nominal $0.6648\ \mathrm{kW\cdot h/m^3}$). Even with that higher pump power ($+0.012\ \mathrm{CU/m^3}$), cutting brine disposal charges by $0.1569 \times 1.20 = 0.188\ \mathrm{CU/m^3}$ trims total $\mathrm{LCOW}$ modestly—illustrating the exact quantitative trade-off between brine economics, pump pressure ratings, and calcite scaling cliffs!

2. **Perturbation B — Pretreatment turbidity upset dropping $\mathrm{UVT}_{1\mathrm{cm}}$ from $0.94$ to $0.78$ ($b = 2.50\ \mathrm{cm}$, $E_0 = 130.0\ \mathrm{W/m^2}$, $\tau_{\mathrm{UV}} = 3.60\ \mathrm{s}$):**
   - Optical attenuation jumps $4.02\times$ to $\alpha_e' = -\ln(0.78) = 0.24846\ \mathrm{cm^{-1}}$ ($\alpha_e' b = 0.62115$).
   - Depth-averaged irradiance drops from $120.44$ to
     $$
     E_{\mathrm{avg}}' = 130.0\,\frac{1 - e^{-0.62115}}{0.62115} = 130.0 \times 0.74485 = 96.83\ \mathrm{W/m^2} \quad (-19.6\%).
     $$
   - Delivered fluence and log inactivation drop below the teaching screen:
     $$
     F_{\mathrm{UV}}' = 96.83 \times 3.60 = 348.6\ \mathrm{J/m^2} < 400.0, \qquad \mathrm{LRV}' = 3.486 < 4.00 \quad (\textbf{FAIL — disinfection!}).
     $$

3. **Coupled daily electricity and brine inventory for nominal `R_WTR_1` ($24\ \mathrm{h}$ continuous shift):**
   - Daily purified output $48.0\ \mathrm{m^3/d}$, brine reject $16.0\ \mathrm{m^3/d}$, daily electrical consumption $48.0 \times 1.315 = 63.1\ \mathrm{kW\cdot h/d}$ (average power draw $2.63\ \mathrm{kW}$).

## What coupled algebraic synthesis establishes and its non-operational limits

This end-to-end facility balance verifies thermodynamic, mass-conservation, optical, hydraulic, and lifecycle-cost coupling simultaneously, surfacing screen-flip cliffs invisible in single-unit homework. It explicitly does *not* validate transient pump start-stop water hammer, spatial 2D membrane feed-spacer biofouling channels, biodosimetry-verified UV reactor RTDs, chemical compatibility of antiscalants with biological downstream lagoons, or statutory water-quality compliance. As a personal hobby and learning open-source STEM synthesis created with AI assistance, these synthetic models confer **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
