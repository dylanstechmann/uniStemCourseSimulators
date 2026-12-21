# Fed-Batch Mass Balances, Dilution Accounting, and Perfusion Cell-Retention Limits

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational manufacturing claims.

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

## 4. First-Principles Derivation: Variable-Volume Fed-Batch Balances and Perfusion Retention–Bleed Coupling

### 4.1 Variable-Volume Fed-Batch Conservation and Exact Exponential Feeding

Consider a well-mixed fed-batch vessel receiving sterile nutrient stream $F(t)$ containing limiting substrate concentration $S_{\text{in}}$ ($X_{\text{in}} = 0$, $P_{\text{in}} = 0$) with constant liquid density and negligible evaporation. Applying Reynolds transport conservation to total liquid volume $V(t)$, total viable biomass $N_v(t) = V(t) X_v(t)$, total substrate $M_S(t) = V(t) S(t)$, and total product $M_P(t) = V(t) P(t)$ gives:

$$\frac{dV}{dt} = F(t), \qquad \frac{d(V X_v)}{dt} = \mu_{\text{net}}\,V X_v, \qquad \frac{d(V S)}{dt} = F(t)\,S_{\text{in}} - q_S\,V X_v, \qquad \frac{d(V P)}{dt} = q_p\,V X_v.$$

Expanding each product derivative $\frac{d(V C)}{dt} = V\frac{dC}{dt} + C\frac{dV}{dt}$ and dividing by $V(t)$ exposes the instantaneous volumetric dilution rate $\dot{V}/V = F(t)/V(t)$ in every concentration equation:

$$\frac{dX_v}{dt} = \left(\mu_{\text{net}} - \frac{\dot{V}}{V}\right)X_v, \qquad \frac{dS}{dt} = \frac{\dot{V}}{V}\left(S_{\text{in}} - S\right) - q_S\,X_v, \qquad \frac{dP}{dt} = q_p\,X_v - \frac{\dot{V}}{V}\,P.$$

Notice that whenever a concentrated bolus or high-rate feed drives $\dot{V}/V > \mu_{\text{net}}$, volumetric cell density $X_v(t)$ declines transiently even though total viable cell mass $V X_v$ continues increasing! Integrating $\frac{d(V P)}{dt} = 10^{-3}\,q_p\,V X_v$ directly proves that intrinsic specific productivity must be extracted from **total** cell-hours rather than volumetric IVCD:

$$M_P(t_f) - M_P(t_0) = V(t_f)P(t_f) - V(t_0)P(t_0) = 10^{-3}\,\bar{q}_p \int_{t_0}^{t_f} V(t)\,X_v(t)\,dt.$$

To hold specific growth rate fixed at a sub-maximal setpoint $\mu_{\text{set}} < \mu_{\max}$ (preventing overflow lactate/acetate production), we enforce quasi-steady substrate concentration $S(t) \approx S_{\text{set}} \ll S_{\text{in}}$ ($dS/dt \approx 0$) with biomass yield $Y_{X/S}$ (neglecting maintenance $m_S \approx 0$ so $q_S = \mu_{\text{set}} / Y_{X/S}$). Because total biomass grows strictly exponentially as $V(t) X(t) = V_0 X_0\,e^{\mu_{\text{set}} t}$ regardless of volume expansion, substituting into the substrate balance $F(t)(S_{\text{in}} - S_{\text{set}}) = \frac{\mu_{\text{set}}}{Y_{X/S}} V(t) X(t)$ yields the exact exponential feeding law:

$$F(t) = \frac{\mu_{\text{set}}\,V_0\,X_0}{Y_{X/S}\,(S_{\text{in}} - S_{\text{set}})}\,e^{\mu_{\text{set}} t}, \qquad V(t) = V_0 + \frac{V_0\,X_0}{Y_{X/S}\,(S_{\text{in}} - S_{\text{set}})}\left(e^{\mu_{\text{set}} t} - 1\right).$$

When maintenance $m_S > 0$ is included, replacing $\mu_{\text{set}}/Y_{X/S}$ by $(\mu_{\text{set}}/Y_{X/S}^{\text{true}} + m_S)$ preserves zero-drift substrate control. Once oxygen transfer or heat removal hits an upper ceiling, the feed switches from exponential to constant or linear rate, forcing $\mu(t)$ to decay smoothly as $1/t$.

### 4.2 Steady-State Perfusion Cell-Retention Ratio and Bleed Dynamics

Now consider a constant-volume perfusion reactor ($V = \text{const}$, $F_{\text{in}} = F_p + F_b$, $D = D_p + D_b$) equipped with a retention device defined by cell-retention factor $R = 1 - X_{\text{perm}}/X_v$ and product sieving coefficient $S_P = P_{\text{perm}}/P \in (0, 1]$ (where $S_P < 1$ reflects partial membrane sieving decay as pores foul). Writing exact transient balances for viable cells $X_v$ and reactor product concentration $P$:

$$\frac{dX_v}{dt} = (\mu - k_d)\,X_v - D_b\,X_v - (1 - R)\,D_p\,X_v,$$

$$\frac{dP}{dt} = q_p\,X_v - D_b\,P - D_p\,S_P\,P.$$

At steady state ($dX_v/dt = 0$, $dP/dt = 0$) with net growth $\mu_{\text{net}} = \mu - k_d$:

$$\mu_{\text{net}} = D_b + (1 - R)\,D_p, \qquad P = \frac{q_p\,X_v}{D_b + S_P\,D_p}, \qquad P_{\text{perm}} = S_P\,P = \frac{S_P\,q_p\,X_v}{D_b + S_P\,D_p}.$$

Two profound structural ratios emerge from these balances:
1. **Residence-time decoupling factor:** Hydraulic residence time is $\tau_{\text{hyd}} = 1/D = 1/(D_p + D_b)$, whereas mean viable-cell residence time is $\tau_{\text{cell}} = 1/\mu_{\text{net}} = 1/[D_b + (1 - R)D_p]$. Their ratio is:
   $$\frac{\tau_{\text{cell}}}{\tau_{\text{hyd}}} = \frac{D_p + D_b}{D_b + (1 - R)\,D_p}.$$
   In an ordinary chemostat ($R = 0$, $D_b = 0$), $\tau_{\text{cell}}/\tau_{\text{hyd}} = 1$ identically and dilution cannot exceed $\mu_{\max}$. With high retention ($R \to 1$) and low bleed ratio $\phi_b = D_b / D$, $\tau_{\text{cell}}/\tau_{\text{hyd}} \approx 1/\phi_b \gg 1$, supporting $5\text{–}10\times$ higher cell densities than fed-batch.
2. **Product bleed-loss and sieving penalty:** Harvestable space-time yield in the cell-free permeate is:
   $$\text{STY}_{\text{perm}} = D_p\,P_{\text{perm}} = q_p\,X_v\left(\frac{S_P\,D_p}{D_b + S_P\,D_p}\right) = q_p\,X_v\,\eta_{\text{rec}},$$
   where $\eta_{\text{rec}} = \frac{S_P D_p}{D_b + S_P D_p}$ is the fraction of synthesized antibody actually recovered into downstream capture rather than discarded with the cell bleed!

### 4.3 Substrate-Limited Perfusion Density and Washout Stability

Coupling the steady-state cell balance to substrate consumption $D(S_{\text{in}} - S) = q_S X_v$ gives the achievable steady-state viable cell density:

$$X_v^* = \frac{D\,(S_{\text{in}} - S^*)}{q_S} = \frac{S_{\text{in}} - S^*}{\text{CSPR}_{\min}}, \qquad S^* = \frac{K_S\,[D_b + (1 - R)D_p]}{\mu_{\max} - [D_b + (1 - R)D_p]},$$

assuming Monod growth $\mu = \mu_{\max} S / (K_S + S)$ and $k_d = 0$. As effective cell washout rate $D_{\text{eff}} = D_b + (1 - R)D_p$ approaches $\mu_{\max}$, residual substrate $S^*$ diverges toward $S_{\text{in}}$ and $X_v^* \to 0$. The maximum permissible permeate dilution rate at zero bleed ($D_b = 0$) is therefore $D_{p,\max} = \frac{\mu_{\max}}{1 - R}$, amplifying chemostat washout throughput by $(1 - R)^{-1}$.

## 5. Worked Example: Synthetic Perfusion Bleed and Productivity

Suppose a $300\text{ L}$ synthetic perfusion bioreactor operates at steady viable cell density $X_v = 50.0 \times 10^6\text{ cells/mL}$, permeate dilution rate $D_p = 0.050\text{ h}^{-1}$, retention efficiency $R = 0.97$, intrinsic specific growth rate $\mu = 0.020\text{ h}^{-1}$, and permeate harvest titer $P_{\text{perm}} = 1.60\text{ g/L}$ (with $S_P = 1.00$):

1. **Bleed dilution and flow rate:** $D_b = 0.020 - (1 - 0.97)(0.050) = 0.020 - 0.0015 = 0.0185\text{ h}^{-1}$, giving bleed flow $F_b = 300 \times 0.0185 = 5.55\text{ L/h}$.
2. **Total dilution and CSPR:** $D = 0.050 + 0.0185 = 0.0685\text{ h}^{-1}$, so $\text{CSPR} = \frac{0.0685}{50.0} \times 10^3 = 1.370\text{ pL}/(\text{cell}\cdot\text{h})$.
3. **Space-time yield and bleed recovery loss:** $\text{STY} = 0.050 \times 1.60 = 0.080\text{ g}/(\text{L}\cdot\text{h})$, producing $300 \times 0.080 = 24.0\text{ g/h}$ in the permeate stream. Hydraulic residence time is $\tau_{\text{hyd}} = 1/0.0685 = 14.60\text{ h}$ versus cell residence time $\tau_{\text{cell}} = 1/0.020 = 50.0\text{ h}$ ($3.43\times$ decoupling), while bleed discards $\frac{0.0185}{0.0685} = 27.0\%$ of total secreted product ($\eta_{\text{rec}} = 73.0\%$), implying total volumetric synthesis $0.1096\text{ g}/(\text{L}\cdot\text{h})$ ($q_p = 2.192\text{ pg}/(\text{cell}\cdot\text{h})$).

## 6. Quantitative Scaling & Regime Comparison Table

| Reactor Mode | Retention / Bleed Parameters | Cell & Product Scaling | Key Operational Trade-Off |
| --- | --- | --- | --- |
| Constant-volume batch | $F = 0$, $D = 0$ | $\Delta P = 10^{-3} q_p\,\text{IVCD}$ | Simple mass balance; low peak $X_v$ and nutrient exhaustion |
| Exponential fed-batch | $F(t) \propto e^{\mu_{\text{set}} t}$ | $V X_v = V_0 X_{v,0} e^{\mu_{\text{set}} t}$, $dP/dt = q_p X_v - (\dot{V}/V)P$ | Suppresses overflow metabolism; eventual OTR/volume ceiling |
| Ideal chemostat | $R = 0$, $D_b = 0$ | $\mu = D_p < \mu_{\max}$, $\tau_{\text{cell}} = \tau_{\text{hyd}}$ | Washout caps $D_p$ well below mammalian productivity targets |
| High-retention perfusion | $R \ge 0.95$, $D_b = \mu - (1-R)D_p$ | $D_{p,\max} = \mu_{\max}/(1-R)$, $\tau_{\text{cell}} \gg \tau_{\text{hyd}}$ | Very high STY; requires controlled bleed and continuous media supply |
| Partially fouled retention | $R \approx 1$, $S_P < 1$ | $P_{\text{reactor}} = P_{\text{perm}}/S_P$, $\eta_{\text{rec}} = \frac{S_P D_p}{D_b + S_P D_p}$ | Retained product accumulates inside reactor and is lost in bleed |
| Zero-bleed dynamic perfusion | $D_b = 0$, $R \to 1$ | $dX_v/dt \approx (\mu - k_d)X_v$ | Transiently maximizes $\eta_{\text{rec}}$ until viscosity/OTR caps $X_v$ |

## 7. Model Breakdown & Process Confounders

Well-mixed fed-batch and steady-state perfusion balances break down under four process confounders:
1. **Membrane product sieving decay ($S_P$ drift):** Over multi-week perfusion runs, protein adsorption and cellular debris gel on hollow-fiber walls, driving $S_P$ from $0.98$ down to $0.60\text{–}0.75$; product then builds up inside the bioreactor, increases bleed-stream yield loss, and prolongs residence time for aggregation or clipping.
2. **Dead-cell and debris retention ($R_d \approx R_v$):** Hollow fibers retain non-viable cells and large debris alongside viable cells, elevating broth viscosity, degrading oxygen mass transfer $k_L a$, and inflating packed cell volume unless bleed rate removes total biomass rather than viable count alone.
3. **Fed-batch feed precipitation, density shift, and mixing lag:** Highly concentrated nutrient feeds ($S_{\text{in}} > 250\text{ g/L}$) shift liquid density $\rho(t)$ slightly and create local concentration plumes near feed nozzles in large tanks where mixing time $\theta_m$ exceeds cellular uptake timescales, triggering localized lactate overflow.
4. **Non-operational scope boundaries:** All fed-batch feed schedules, perfusion bleed rates, and retention coefficients are synthetic teaching abstractions; no commercial facility recipes, sterility commissioning criteria, or regulatory production claims are made.
