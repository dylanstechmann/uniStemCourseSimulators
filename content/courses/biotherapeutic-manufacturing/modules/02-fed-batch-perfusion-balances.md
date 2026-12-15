# Fed-Batch Mass Balances, Dilution Accounting, and Perfusion Cell-Retention Limits

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational manufacturing claims.

## 1. Unsteady Fed-Batch Volume and Product Balances

In fed-batch operation, concentrated nutrient feeds enter at volumetric rate $F(t)$ with zero product concentration ($P_{\text{feed}} = 0$), causing liquid working volume $V(t)$ to expand:

$$\frac{dV}{dt} = F(t), \qquad \frac{d(V X_v)}{dt} = (\mu - k_d)\,V X_v, \qquad \frac{d(V P)}{dt} = q_p\,V X_v.$$

Expanding the product derivative reveals a dilution term that masks true biological output if volumetric titer $P(t)$ alone is inspected:

$$\frac{dP}{dt} = q_p\,X_v - \frac{F(t)}{V(t)}\,P(t).$$

Consequently, calculating true product mass generated between $t_0$ and $t_f$ requires tracking total mass $M_P(t) = V(t)\,P(t)$ rather than multiplying $\Delta P$ by a single fixed volume:

$$\Delta M_P = V(t_f)\,P(t_f) - V(t_0)\,P(t_0).$$

Likewise, feed-corrected IVCD integrates total viable cells $V(t) X_v(t)$ over time before dividing by a reference harvest volume when estimating true intrinsic $q_p$.

## 2. Steady-State Perfusion Mass Balances and Cell Retention

Continuous perfusion bioreactors decouple hydraulic residence time from cell residence time by routing culture through an external or internal cell-retention device (such as alternating tangential flow or tangential flow hollow fibers) with dimensionless cell retention efficiency $R \in [0, 1]$. Fresh medium enters at total dilution rate $D = F_{\text{in}}/V$, while cell-depleted harvest leaves through the permeate at dilution rate $D_p = F_p/V$ and a cell-bleed stream removes whole broth at $D_b = F_b/V$. Overall volume conservation at constant $V$ requires $D = D_p + D_b$.

Writing the steady-state ($dX_v/dt = 0$) viable cell mass balance around the reactor with negligible death ($k_d \approx 0$):

$$0 = \mu\,X_v - D_b\,X_v - (1 - R)\,D_p\,X_v \implies \mu = D_b + (1 - R)\,D_p.$$

This identity establishes two critical operating limits:
1. **Required bleed rate:** When intrinsic growth rate $\mu$ exceeds residual leakage $(1 - R)D_p$, a positive bleed $F_b = V\,[\mu - (1-R)D_p]$ prevents unbounded biomass accumulation.
2. **Washout boundary:** If $(1 - R)D_p + D_b > \mu_{\max}$, cells wash out faster than they can divide and steady state collapses. With $R = 0$ (chemostat), washout occurs at $D > \mu_{\max}$; with $R = 0.95$, permeate dilution can reach $20\times\mu_{\max}$ before leakage triggers washout.

## 3. Cell-Specific Perfusion Rate (CSPR) and Space-Time Yield

Two normalized performance metrics govern continuous media economics and bioreactor productivity:

$$\text{CSPR} = \frac{D}{X_v} \quad \left[\frac{\text{mL}}{10^6\text{ cells}\cdot\text{h}}\text{ or }\frac{\text{pL}}{\text{cell}\cdot\text{h}}\right], \qquad \text{STY} = D_p\,P_{\text{perm}} = q_p\,X_v\,\eta_{\text{sieving}}.$$

Note the unit conversion $1\text{ mL}/(10^6\text{ cells}\cdot\text{h}) = 10^3\text{ pL}/(\text{cell}\cdot\text{h})$. Achieving lower CSPR reduces medium consumption per unit mass of product, provided nutrient concentrations remain non-limiting.

## 4. Worked Example: Synthetic Perfusion Bleed and Productivity

Suppose a $300\text{ L}$ synthetic perfusion bioreactor operates at steady viable cell density $X_v = 50.0 \times 10^6\text{ cells/mL}$, permeate dilution rate $D_p = 0.050\text{ h}^{-1}$, retention efficiency $R = 0.97$, intrinsic specific growth rate $\mu = 0.020\text{ h}^{-1}$, and permeate harvest titer $P_{\text{perm}} = 1.60\text{ g/L}$:

1. **Bleed dilution and flow rate:** $D_b = 0.020 - (1 - 0.97)(0.050) = 0.020 - 0.0015 = 0.0185\text{ h}^{-1}$, giving bleed flow $F_b = 300 \times 0.0185 = 5.55\text{ L/h}$.
2. **Total dilution and CSPR:** $D = 0.050 + 0.0185 = 0.0685\text{ h}^{-1}$, so $\text{CSPR} = \frac{0.0685}{50.0} \times 10^3 = 1.370\text{ pL}/(\text{cell}\cdot\text{h})$.
3. **Space-time yield:** $\text{STY} = 0.050 \times 1.60 = 0.080\text{ g}/(\text{L}\cdot\text{h})$, producing $300 \times 0.080 = 24.0\text{ g/h}$ in the permeate stream.

## 5. Model Assumptions and Scope Boundaries

Steady-state perfusion equations assume perfect spatial mixing, constant retention efficiency $R$ without membrane fouling drift, and zero product sieving retention unless explicitly multiplied by a sieving coefficient. All parameters are synthetic teaching abstractions, not validated process recipes or regulatory production claims.
