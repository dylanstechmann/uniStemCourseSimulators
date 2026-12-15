# Resistive Transducers, Strain Gauges, and Wheatstone Bridges

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Piezoresistive Strain Gauges and Bridge Topologies

Metallic foil and semiconductor piezoresistive strain gauges convert axial mechanical strain $\varepsilon = \Delta L / L$ into fractional resistance change $\Delta R / R = G_F\,\varepsilon$, where the gauge factor $G_F = (1 + 2\nu) + \frac{\Delta \rho / \rho}{\varepsilon}$ combines geometric Poisson narrowing ($\approx 2.0\text{–}2.1$ for constantan foil) with piezoresistivity ($\sim 50\text{–}150$ in doped silicon). Because typical structural strains are small ($\varepsilon \sim 100\text{–}2000\ \mu\varepsilon$, producing $\Delta R/R \sim 0.02\%\text{–}0.4\%$), direct ohmmeter readout is overwhelmed by baseline resistance tolerance and thermal drift.

Placing gauges into a four-arm Wheatstone bridge excited by $V_{\text{ex}}$ converts small differential resistance shifts into a zero-centered voltage $V_{\text{out}} = V_{\text{ex}}\left(\frac{R_3}{R_3+R_4} - \frac{R_2}{R_1+R_2}\right)$. When all four arms start at nominal resistance $R$:
- **Quarter-bridge (one active gauge $R + \Delta R$):** The exact output voltage is nonlinear:
  $$V_{\text{out}} = V_{\text{ex}}\,\frac{\delta}{4 + 2\delta}, \qquad \delta = \frac{\Delta R}{R} = G_F\varepsilon.$$
  For $\delta \ll 1$, this linearizes to $V_{\text{out}} \approx \frac{1}{4} V_{\text{ex}} G_F \varepsilon$, exhibiting a fractional compression-vs-tension nonlinearity error of roughly $\delta / (2 + \delta)$.
- **Push-pull half-bridge ($R + \Delta R$ and $R - \Delta R$ on opposite bending faces):** The denominator sum $(R + \Delta R) + (R - \Delta R) = 2R$ remains constant, making $V_{\text{out}} = \frac{1}{2} V_{\text{ex}} G_F \varepsilon$ strictly linear and canceling uniform thermal resistance drift $\Delta R_T$ common to both arms.
- **Full bridge (two tensile $+\Delta R$ and two compressive $-\Delta R$ gauges):** Yields $V_{\text{out}} = V_{\text{ex}} G_F \varepsilon$, doubling half-bridge sensitivity while preserving exact linearity and first-order temperature cancellation.

## 2. Lead-Wire Resistance Errors, Three-Wire Compensation, and Self-Heating

Long cable runs introduce lead resistance $R_{\text{lead}}$ in series with a remote quarter-bridge gauge. In a two-wire hookup, $2 R_{\text{lead}}$ sits entirely inside the active bridge arm, shifting zero balance and attenuating apparent gauge factor by $R_g / (R_g + 2 R_{\text{lead}})$. A three-wire quarter-bridge routes the sense lead directly to the bridge midpoint while placing one current-carrying lead in the active arm and the matching lead in the adjacent fixed arm, canceling both balanced lead resistance and lead-wire thermal drift.

Raising $V_{\text{ex}}$ boosts signal voltage linearly ($V_{\text{out}} \propto V_{\text{ex}}$), yet resistive Joule dissipation in each balanced arm scales quadratically as $P_g = \frac{(V_{\text{ex}}/2)^2}{R_g} = \frac{V_{\text{ex}}^2}{4 R_g}$. Dividing by the substrate thermal conductance $G_{\text{th}}$ [W/K] determines self-heating temperature rise $\Delta T_{\text{sh}} = P_g / G_{\text{th}}$, which induces zero drift if the bridge arms cool unequally.

## 3. Worked Example: Synthetic Quarter-Bridge vs. Full-Bridge Comparison

Suppose a $R_g = 350\ \Omega$ gauge ($G_F = 2.00$) experiences $\varepsilon = 2500\ \mu\varepsilon$ ($\delta = 2.00 \times 0.00250 = 0.00500$) under $V_{\text{ex}} = 6.00\text{ V}$ with thermal conductance $G_{\text{th}} = 0.040\text{ W/K}$:
1. **Exact quarter-bridge output:** $V_{\text{out,1/4}} = 6.00 \times \frac{0.00500}{4 + 2(0.00500)} = 6.00 \times \frac{0.00500}{4.010} = 7.4813\text{ mV}$, slightly below the linearized prediction $7.500\text{ mV}$ ($0.25\%$ nonlinearity).
2. **Full-bridge output:** $V_{\text{out,full}} = 6.00 \times 0.00500 = 30.00\text{ mV}$ with zero structural nonlinearity.
3. **Self-heating rise:** $P_g = \frac{(3.00)^2}{350} = 0.02571\text{ W}$, producing $\Delta T_{\text{sh}} = \frac{0.02571}{0.040} = 0.6429\text{ K}$.

## 4. Model Assumptions and Scope Boundaries

Bridge equations assume matched nominal arm resistances, negligible amplifier loading ($R_{\text{in}} \gg R_g$), and uniform strain across the active grid length. Multi-axial principal stress extraction via three-element rosettes and structural certification standards are excluded from this introductory unit.
