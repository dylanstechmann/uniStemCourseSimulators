# Rainwater Harvesting, Greywater Reuse & Closed-Loop Storage Reliability Budgets

## Learning aims

Closing the water loop around a research building, campus utility, or off-grid laboratory reduces external municipal extraction and sewer discharge by pairing **alternative natural inflows** (rooftop rainwater harvesting) with **internal cascading reuse** (greywater collection from hand-washing sinks, condensate drains, and clean rinse stations routed through filtration, RO/membrane treatment, and UV-C disinfection). Yet natural rainfall arrives in erratic storms separated by multi-week droughts, while closed-loop water recycling accumulates dissolved salts continuously unless a controlled **bleed (blowdown) stream** exports ionic mass. Designing a reliable closed-loop water utility therefore requires four quantitative mass-balance tools: catchment rainwater yield with first-flush diversion, greywater recycle closure fractions, steady dissolved-solids Cycles of Concentration ($\mathrm{CoC}$) in recirculating loops, and behavioral Yield-After-Spillage (YAS) storage tank reliability budgets paired with Rippl critical dry-spell sizing.

## Hydrology of rooftop catchment and closed-loop water partitioning

Every water-reuse facility balances three volumetric streams: external **municipal/groundwater makeup** ($Q_{\mathrm{makeup}}$), **captured natural rainwater** ($V_{\mathrm{rain}}$), and **internally reclaimed greywater** ($Q_{\mathrm{reused}}$) satisfying total non-potable or technical process demand ($Q_{\mathrm{dem}}$). Because rooftop surfaces collect windblown dust, pollen, bird droppings, and oxidized metal particles during dry spells, initial runoff carries the highest pollutant concentration. Rainwater harvesting systems divert an initial **first-flush depth** $h_{\mathrm{ff}}$ (typically $1.0\text{ to }2.5\ \mathrm{mm}$ of rainfall depth) away from the storage cistern before routing cleaner mid-storm runoff into storage. Accounting for evaporation, splashing, and gutter losses through a dimensionless **runoff coefficient** $C_r \in (0, 1]$ (typically $0.80\text{ to }0.92$ for smooth metal or membrane roofs, lower for gravel ballast or vegetated green roofs), single-storm captured rainwater volume over horizontal plan roof area $A_{\mathrm{roof}}$ ($\mathrm{m^2}$) for storm depth $P_{\mathrm{storm}}$ ($\mathrm{m}$) is

$$
V_{\mathrm{rain}} = C_r\,A_{\mathrm{roof}}\,\max\!\left(0,\,P_{\mathrm{storm}} - h_{\mathrm{ff}}\right).
$$

Notice the threshold behavior: light drizzles below $h_{\mathrm{ff}}$ contribute zero net water to the cistern, so multiplying annual average rainfall by $C_r A_{\mathrm{roof}}$ without subtracting cumulative first-flush events systematically overestimates true harvestable yield!

## Derivation: closed-loop reuse fraction, dissolved-solids bleed balance, and YAS storage reliability

### 1. Greywater reuse closure fraction and makeup reduction

Suppose a facility consumes total utility demand $Q_{\mathrm{dem}}$, of which a fraction $r_{\mathrm{gw}} \in [0, 1]$ is collected cleanly as recoverable greywater (excluding sanitary blackwater and hazardous chemical bench wastes!) and routed to a treatment skid operating at volumetric recovery $Y_{\mathrm{tr}}$ (for instance, an RO + UV train with $Y_{\mathrm{tr}} = 0.75$, rejecting $1 - Y_{\mathrm{tr}} = 0.25$ as brine). The reclaimed water returned to service is $Q_{\mathrm{reused}} = r_{\mathrm{gw}}\,Y_{\mathrm{tr}}\,Q_{\mathrm{dem}}$, defining the dimensionless **closed-loop reuse (closure) fraction** $R_{\mathrm{loop}}$ and residual **fresh makeup demand** $Q_{\mathrm{makeup}}$:

$$
R_{\mathrm{loop}} = \frac{Q_{\mathrm{reused}}}{Q_{\mathrm{dem}}} = r_{\mathrm{gw}}\,Y_{\mathrm{tr}}, \qquad Q_{\mathrm{makeup}} = Q_{\mathrm{dem}}\,(1 - R_{\mathrm{loop}}) = Q_{\mathrm{dem}}\,(1 - r_{\mathrm{gw}}\,Y_{\mathrm{tr}}).
$$

Look closely at the multiplicative ceiling: even with $80\%$ greywater capture and $75\%$ RO recovery, $R_{\mathrm{loop}} = 0.80 \times 0.75 = 0.60$ ($60\%$ closure), cutting fresh makeup demand by $60\%$—still requiring $40\%$ makeup from rainwater or municipal supply to replace uncollected losses and RO brine blowdown!

### 2. Steady-state dissolved-solids buildup and Cycles of Concentration ($\mathrm{CoC}$)

In any closed-loop water system, dissolved non-volatile salts cannot vanish; steady-state salt conservation dictates that every gram of salt entering via makeup water or process rinsing must exit via a controlled **bleed (blowdown)** stream $Q_{\mathrm{bleed}}$! Two distinct operating cases arise in laboratory and campus utilities:

- **Evaporative cooling loop (pure water evaporates at rate $Q_{\mathrm{evap}}$ carrying zero salt):** Steady volumetric balance requires $Q_{\mathrm{makeup}} = Q_{\mathrm{evap}} + Q_{\mathrm{bleed}}$. Steady dissolved-solids conservation equates entering makeup salt to exiting bleed salt ($Q_{\mathrm{makeup}} C_{\mathrm{makeup}} = Q_{\mathrm{bleed}} C_{\mathrm{loop,ss}}$), defining the dimensionless **Cycles of Concentration ($\mathrm{CoC}$)**:
  $$
  \mathrm{CoC} = \frac{C_{\mathrm{loop,ss}}}{C_{\mathrm{makeup}}} = \frac{Q_{\mathrm{makeup}}}{Q_{\mathrm{bleed}}} \implies Q_{\mathrm{bleed}} = \frac{Q_{\mathrm{evap}}}{\mathrm{CoC} - 1}, \qquad Q_{\mathrm{makeup}} = Q_{\mathrm{evap}}\,\frac{\mathrm{CoC}}{\mathrm{CoC} - 1}.
  $$
  Notice the steep diminishing returns of pushing $\mathrm{CoC}$ past $5$ to $6$: raising $\mathrm{CoC}$ from $2$ to $4$ cuts blowdown water by $67\%$ (and makeup by $33\%$), whereas pushing $\mathrm{CoC}$ from $4$ to $8$ saves only $14\%$ additional makeup while doubling calcite/silica scaling risk (Module 1)!
- **Non-evaporative recirculating rinse loop ($Q_{\mathrm{makeup}} = Q_{\mathrm{bleed}}$ with internal solute addition $\dot{M}_{\mathrm{added}}$):** Salt balance $Q_{\mathrm{makeup}} C_{\mathrm{makeup}} + \dot{M}_{\mathrm{added}} = Q_{\mathrm{bleed}} C_{\mathrm{loop,ss}}$ yields
  $$
  C_{\mathrm{loop,ss}} = C_{\mathrm{makeup}} + \frac{\dot{M}_{\mathrm{added}}}{Q_{\mathrm{bleed}}}.
  $$
  If bleed drops to zero ($Q_{\mathrm{bleed}} \to 0$), loop salinity diverges to infinity—proving why true "zero-bleed" recycling is thermodynamically impossible without a physical salt-rejection sink (RO brine, IX resin, or crystallizer)!

### 3. Behavioral storage reliability (YAS) and Rippl dry-spell sizing

To size a rainwater cistern of maximum usable volume $S_{\max}$ ($\mathrm{m^3}$) serving a sequence of period inflows $I_t$ and demands $D_t$ ($t = 1, \dots, N$), conservative water-resources modeling uses the **Yield-After-Spillage (YAS)** update rule—where water available before spillage cannot exceed tank capacity (or in simplified discrete monthly budgeting, net balance $B_t = S_{t-1} + I_t - D_t$ is clamped to $[0, S_{\max}]$):

$$
\mathrm{Deficit}_t = \max\!\left(0,\,D_t - (S_{t-1} + I_t)\right), \qquad \mathrm{Spill}_t = \max\!\left(0,\,S_{t-1} + I_t - D_t - S_{\max}\right),
$$

$$
S_t = \min\!\left(S_{\max},\,\max\!\left(0,\,S_{t-1} + I_t - D_t\right)\right).
$$

Two complementary metrics summarize tank performance: **volumetric reliability** $R_v$ (fraction of total demand supplied without backup makeup) and the **Rippl critical dry-spell storage** $S_{\mathrm{crit}}$ (minimum starting storage needed to survive the worst consecutive deficit streak without shortfall):

$$
R_v = 1 - \frac{\sum_{t=1}^{N} \mathrm{Deficit}_t}{\sum_{t=1}^{N} D_t}, \qquad S_{\mathrm{crit}} = \max_{\text{dry spells } k}\sum_{t \in \mathrm{dry}_k} (D_t - I_t).
$$

## Fully worked example

Audit a synthetic closed-loop campus laboratory water utility combining a $A_{\mathrm{roof}} = 600\ \mathrm{m^2}$ metal roof ($C_r = 0.85$, first-flush $h_{\mathrm{ff}} = 2.0\ \mathrm{mm}$), a greywater reclamation loop ($Q_{\mathrm{dem}} = 40.0\ \mathrm{m^3/d}$, capture $r_{\mathrm{gw}} = 0.80$, RO treatment recovery $Y_{\mathrm{tr}} = 0.75$), an evaporative cooling tower ($Q_{\mathrm{evap}} = 7.50\ \mathrm{m^3/d}$, bleed $Q_{\mathrm{bleed}} = 2.50\ \mathrm{m^3/d}$, makeup TDS $C_{\mathrm{makeup}} = 150\ \mathrm{mg/L}$), and a $S_{\max} = 60.0\ \mathrm{m^3}$ rainwater cistern evaluated across a 4-month synthetic dry-to-wet sequence ($S_0 = 40.0\ \mathrm{m^3}$, constant monthly demand $D = 30.0\ \mathrm{m^3/mo}$, inflows $I = [10.0,\,5.0,\,95.0,\,35.0]\ \mathrm{m^3/mo}$).

1. **Single-storm harvested rainwater volume for $P_{\mathrm{storm}} = 28.0\ \mathrm{mm}$ ($0.0280\ \mathrm{m}$):**
   $$
   V_{\mathrm{rain}} = 0.85 \times 600 \times (0.0280 - 0.0020) = 510 \times 0.0260 = 13.26\ \mathrm{m^3}.
   $$

2. **Greywater closure fraction and residual makeup demand:**
   $$
   R_{\mathrm{loop}} = 0.80 \times 0.75 = 0.600 \quad (60.0\%), \qquad Q_{\mathrm{reused}} = 24.0\ \mathrm{m^3/d}, \qquad Q_{\mathrm{makeup}} = 40.0 - 24.0 = 16.0\ \mathrm{m^3/d}.
   $$

3. **Cooling-tower Cycles of Concentration and non-evaporative rinse-loop check:**
   - Cooling tower: $Q_{\mathrm{makeup}} = 7.50 + 2.50 = 10.00\ \mathrm{m^3/d}$, giving $\mathrm{CoC} = 10.00 / 2.50 = 4.00$ and steady sump salinity $C_{\mathrm{loop,ss}} = 4.00 \times 150 = 600.0\ \mathrm{mg/L}$.
   - Non-evaporative rinse loop ($Q_{\mathrm{bleed}} = 2.50\ \mathrm{m^3/d}$, $C_{\mathrm{makeup}} = 50.0\ \mathrm{mg/L}$, internal salt load $\dot{M}_{\mathrm{added}} = 1.00\ \mathrm{kg/d} = 1000\ \mathrm{g/d}$): $C_{\mathrm{loop,ss}} = 50.0 + 1000 / 2.50 = 450.0\ \mathrm{mg/L}$.

4. **Four-month storage reliability budget and Rippl dry-spell check:**
   - Month 1 ($I_1 = 10.0$): $S_0 + I_1 - D = 40.0 + 10.0 - 30.0 = 20.0\ \mathrm{m^3} \implies S_1 = 20.0$, Deficit $= 0$, Spill $= 0$.
   - Month 2 ($I_2 = 5.0$): $S_1 + I_2 - D = 20.0 + 5.0 - 30.0 = -5.0\ \mathrm{m^3} \implies S_2 = 0.0$, Deficit $= 5.0\ \mathrm{m^3}$, Spill $= 0$.
   - Month 3 ($I_3 = 95.0$): $S_2 + I_3 - D = 0 + 95.0 - 30.0 = 65.0 > 60.0 \implies S_3 = 60.0$, Deficit $= 0$, Spill $= 5.0\ \mathrm{m^3}$.
   - Month 4 ($I_4 = 35.0$): $S_3 + I_4 - D = 60.0 + 35.0 - 30.0 = 65.0 > 60.0 \implies S_4 = 60.0$, Deficit $= 0$, Spill $= 5.0\ \mathrm{m^3}$.
   - Volumetric reliability across total demand $4 \times 30.0 = 120.0\ \mathrm{m^3}$:
     $$
     R_v = 1 - \frac{5.0}{120.0} = 0.9583 \quad (95.83\%).
     $$
   - Critical two-month dry spell (Months 1–2): $S_{\mathrm{crit}} = (30.0 - 10.0) + (30.0 - 5.0) = 45.0\ \mathrm{m^3}$, proving why starting at $S_0 = 40.0\ \mathrm{m^3}$ fell $5.0\ \mathrm{m^3}$ short despite ample rain arriving in Month 3!

## Regimes, assumptions, and non-operational scope boundaries

Monthly discrete storage balances smooth out intra-month storm clustering, tending to *overestimate* reliability slightly compared with daily time-step YAS simulation; for rigorous sizing, multi-decade daily precipitation records are mandatory. Furthermore, reclaimed greywater and harvested rainwater require strict cross-connection prevention (physical air gaps, dedicated purple non-potable piping, backflow preventers) and validated disinfection barriers to prevent accidental ingestion or *Legionella* aerosol proliferation inside cooling towers! All storage budgets and reuse ratios in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching models conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
