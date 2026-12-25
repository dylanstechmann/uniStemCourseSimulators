# Fume-Hood & Biosafety-Cabinet Exhaust Flows, Variable Air Volume & Make-Up Air Energy Penalties

## Learning aims

Laboratory buildings routinely consume $3\times$ to $5\times$ more energy per square meter than standard office buildings—not because of poor wall insulation, but because chemical fume hoods and total-exhaust biosafety cabinets continuously eject huge volumes of conditioned indoor air directly to the roof, forcing air-handling units to heat, cool, and dehumidify $100\%$ outdoor **make-up air (MUA)** around the clock. This module derives fume-hood exhaust airflow and **Variable Air Volume (VAV)** sash-turndown scaling, contrasts **Biosafety Cabinet (BSC) Class II Type A2** versus **Type B2** make-up air energy penalties, calculates seasonal heating, cooling, and fan-power budgets for once-through lab exhaust, and quantifies energy recovery via zero-cross-contamination run-around glycol coils.

## Why once-through laboratory exhaust dominates energy intensity

Unlike comfort offices or recirculating semiconductor cleanrooms that recycle $70\%$ to $90\%$ of indoor air, chemical laboratories handling volatile solvents or toxic vapors cannot recirculate fume-hood exhaust back to the supply AHU. Every cubic meter per second pulled through a fume hood or hard-ducted exhaust cabinet must be replaced simultaneously by $100\%$ outdoor make-up air (minus the tiny negative-pressure corridor transfer offset).

For a chemical fume hood with sash opening width $W_{\mathrm{sash}}$ ($\mathrm{m}$), active vertical sash height $H_{\mathrm{sash}}$ ($\mathrm{m}$), and target capture face velocity $v_{\mathrm{face}}$ ($\mathrm{m/s}$, commonly $0.40\text{ to }0.50\ \mathrm{m/s}$ in modern high-performance hoods), the steady exhaust volumetric flow rate is

$$
Q_{\mathrm{fh}} = v_{\mathrm{face}} \, W_{\mathrm{sash}} \, H_{\mathrm{sash}}.
$$

Compare two operating philosophies on a $1.50\ \mathrm{m}$ wide hood at $v_{\mathrm{face}} = 0.50\ \mathrm{m/s}$:
- **Constant Air Volume (CAV) bypass hood:** Pulls the full open-sash flow ($H_{\mathrm{sash}} = 0.45\ \mathrm{m} \implies Q_{\mathrm{fh}} = 0.3375\ \mathrm{m^3/s} = 1215\ \mathrm{m^3/h}$) continuously $8760\ \mathrm{h/yr}$ even when the researcher closes the sash!
- **Variable Air Volume (VAV) sash-tracking hood:** Modulates an exhaust air valve in proportion to sash height down to a minimum safe purge stop (e.g., $H_{\mathrm{min}} = 0.15\ \mathrm{m} \implies Q_{\mathrm{min}} = 0.1125\ \mathrm{m^3/s}$, a $3:1$ airflow turndown!). Simply closing the sash when idle slashes both make-up air conditioning load by $67\%$ and exhaust fan shaft power by up to $1 - (1/3)^3 \approx 96\%$ (subject to minimum stack-exit plume velocity limits)!

Now contrast the two most common **Biosafety Cabinet (BSC) Class II** configurations purely from an educational HVAC airflow and energy perspective (never as a biosafety selection guide!):
- **Class II Type A2 (recirculating HEPA, optional canopy thimble):** Roughly $70\%$ of internal airflow recirculates through a supply HEPA filter onto the work zone while $30\%$ passes through an exhaust HEPA filter back into the room (or into a non-pressurized canopy exhaust connection). When exhausted to the room (where volatile toxic chemicals are not used), a Type A2 cabinet imposes **zero** additional outdoor make-up air penalty (only its internal blower heat of $\sim 300\text{ to }500\ \mathrm{W}$ enters the room!).
- **Class II Type B2 (100% total-exhaust hard-ducted):** Recirculates **zero** air; $100\%$ of downflow and inflow air is pulled once-through into dedicated building exhaust ductwork (commonly $0.40\text{ to }0.55\ \mathrm{m^3/s}$ per $1.2\ \mathrm{m}$ cabinet—*more* exhaust than a full-size open fume hood!) and runs continuously whenever active, imposing an enormous year-round make-up air thermal and fan penalty! Specifying unnecessary Type B2 cabinets when protocols do not require volatile-chemical containment is one of the costliest mechanical design errors in laboratory buildings.

## Derivation: seasonal MUA conditioning energy, run-around recovery, and synthetic cost penalty

### 1. Instantaneous and seasonal make-up air thermal loads

Conditioning once-through outdoor make-up air flow $Q_{\mathrm{MUA}}$ ($\mathrm{m^3/s}$, mass flow $\dot{m}_{\mathrm{MUA}} = \rho Q_{\mathrm{MUA}}$) imposes instantaneous winter sensible heating power and summer total enthalpy cooling power:

$$
\dot{Q}_{\mathrm{heat}} = \rho \, Q_{\mathrm{MUA}} \, c_{p,a} \, (T_i - T_o), \qquad \dot{Q}_{\mathrm{cool}} = \rho \, Q_{\mathrm{MUA}} \, (h_o - h_i).
$$

Summing across $N_b$ operating climate bins (or representative heating hours $\tau_h$ at average winter $\overline{\Delta T}_h$ and cooling hours $\tau_c$ at average summer enthalpy difference $\overline{\Delta h}_c$) gives annual thermal energy demand (in $\mathrm{kW\cdot h}$, dividing watts by $1000$):

$$
E_{\mathrm{heat}} = \frac{\rho \, c_{p,a} \, Q_{\mathrm{MUA}} \, \overline{\Delta T}_h \, \tau_h}{1000}, \qquad E_{\mathrm{cool}} = \rho \, Q_{\mathrm{MUA}} \, \overline{\Delta h}_c \, \tau_c,
$$

where $c_{p,a} = 1006\ \mathrm{J/(kg\cdot K)}$ in $E_{\mathrm{heat}}$ and $\overline{\Delta h}_c$ is in $\mathrm{kJ/kg}$ in $E_{\mathrm{cool}}$ (check units: $\mathrm{kg/s} \times \mathrm{kJ/kg} = \mathrm{kW}$, times hours $\mathrm{h}$ gives $\mathrm{kW\cdot h}$ directly!). Note also that heating degree-days $\mathrm{HDD}$ ($\mathrm{K\cdot day}$) connect identically via $\overline{\Delta T}_h \tau_h = 24\,\mathrm{HDD}$.

Dividing thermal energy by boiler/heat-pump heating efficiency $\eta_{\mathrm{heat}}$ and chiller seasonal $\mathrm{COP}_c$, and adding continuous supply-plus-exhaust fan electricity $E_{\mathrm{fan}} = \frac{Q_{\mathrm{MUA}} (\Delta P_{\mathrm{sup}} + \Delta P_{\mathrm{exh}})}{1000\,\eta_{\mathrm{fan}}}\,\tau_{\mathrm{tot}}$, yields total annual site energy consumed by a single exhaust hood!

### 2. Zero-cross-contamination run-around glycol heat recovery

Because fume-hood exhaust cannot contact outdoor supply air across a rotating wheel or membrane, laboratories use a **run-around coil loop**: a finned heat exchanger in the exhaust plenum warms (in winter) or cools (in summer) a pumped water-glycol brine loop that circulates to a separate coil inside the outdoor MUA air handler. Although its sensible effectiveness is lower ($\varepsilon_{\mathrm{RA}} \approx 0.45\text{ to }0.55$, because two separate air-to-liquid heat transfers sit in series), physical pipe separation guarantees strictly zero exhaust-to-supply air leakage. Net annual heating energy drops by the factor $(1 - \varepsilon_{\mathrm{RA}})$, partially offset by brine pump electricity and extra coil air-side pressure drop.

## Fully worked example

Quantify the annual make-up air energy penalty of one synthetic $1.50\ \mathrm{m}$ wide chemical fume hood operating at $v_{\mathrm{face}} = 0.50\ \mathrm{m/s}$, comparing CAV full-open operation ($H_{\mathrm{open}} = 0.45\ \mathrm{m}$ for $8760\ \mathrm{h/yr}$) against VAV sash management ($H_{\mathrm{open}} = 0.45\ \mathrm{m}$ for $2000\ \mathrm{h/yr}$ active use, $H_{\mathrm{closed}} = 0.15\ \mathrm{m}$ for $6760\ \mathrm{h/yr}$ idle). Use $\rho = 1.20\ \mathrm{kg/m^3}$, $c_{p,a} = 1006\ \mathrm{J/(kg\cdot K)}$, heating season $\tau_h = 4000\ \mathrm{h/yr}$ with mean $\overline{\Delta T}_h = 15.0\ \mathrm{K}$ (heating efficiency $\eta_h = 0.85$), cooling season $\tau_c = 2000\ \mathrm{h/yr}$ with mean $\overline{\Delta h}_c = 20.0\ \mathrm{kJ/kg}$ ($\mathrm{COP} = 3.5$), and combined supply-plus-exhaust fan pressure drop $\Delta P_{\mathrm{tot}} = 1200\ \mathrm{Pa}$ at $\eta_f = 0.60$.

1. **Exhaust airflow rates (open vs. closed sash):**
   - Full-open sash: $Q_{\mathrm{open}} = 0.50 \times 1.50 \times 0.45 = 0.3375\ \mathrm{m^3/s}$ ($1215\ \mathrm{m^3/h}$).
   - Closed VAV minimum: $Q_{\mathrm{closed}} = 0.50 \times 1.50 \times 0.15 = 0.1125\ \mathrm{m^3/s}$ ($405\ \mathrm{m^3/h}$).
   - Time-averaged VAV airflow across the year:
     $$
     \overline{Q}_{\mathrm{VAV}} = \frac{2000(0.3375) + 6760(0.1125)}{8760} = \frac{675.0 + 760.5}{8760} = 0.1639\ \mathrm{m^3/s}.
     $$
   Closing the sash during idle hours slashes average make-up airflow by $51.4\%$!

2. **Annual CAV thermal and fan energy (per single fume hood!):**
   - Heating thermal load: $E_{\mathrm{heat,CAV}} = 1.20(1006)(0.3375)(15.0)(4000) / 1000 = 24{,}446\ \mathrm{kW\cdot h/yr}$ (fuel input at $\eta_h = 0.85$: $28{,}760\ \mathrm{kW\cdot h/yr}$).
   - Cooling thermal load: $E_{\mathrm{cool,CAV}} = 1.20(0.3375)(20.0)(2000) = 16{,}200\ \mathrm{kW\cdot h/yr}$ (chiller electricity at $\mathrm{COP} = 3.5$: $4{,}629\ \mathrm{kW\cdot h/yr}$).
   - Continuous fan power: $P_{\mathrm{fan,CAV}} = 0.3375(1200)/0.60 = 675\ \mathrm{W}$, giving $E_{\mathrm{fan,CAV}} = 0.675 \times 8760 = 5{,}913\ \mathrm{kW\cdot h/yr}$.
   - Total annual site energy per single CAV hood: $28{,}760 + 4{,}629 + 5{,}913 = 39{,}302\ \mathrm{kW\cdot h/yr}$—roughly $3\times$ to $4\times$ the total annual electricity use of an entire residential house!

3. **Adding a run-around glycol loop ($\varepsilon_{\mathrm{RA}} = 0.50$) to the heating season:** Cuts CAV winter heating fuel input in half from $28{,}760$ to $14{,}380\ \mathrm{kW\cdot h/yr}$ (saving $14{,}380\ \mathrm{kW\cdot h/yr}$ per hood), and combining VAV sash turndown with run-around heat recovery slashes total hood energy by over $65\%$!

4. **BSC Type B2 vs. Type A2 comparison:** Replacing one unnecessary hard-ducted Type B2 BSC ($Q = 0.45\ \mathrm{m^3/s}$ continuous) with a room-exhausted HEPA Type A2 BSC eliminates $0.45/0.3375 = 1.333\times$ the entire CAV fume-hood MUA penalty—saving over $52{,}400\ \mathrm{kW\cdot h/yr}$ of site energy for a single benchtop cabinet!

## Regimes, safety guardrails, and scope boundaries

Laboratory energy reduction must never compromise operator containment: (i) **minimum roof exhaust-stack exit velocity** (typically $\ge 15\ \mathrm{m/s}$ via dilution bypass fans) must be preserved during VAV turndown so toxic fumes do not re-entrain into building outdoor-air intakes; (ii) **cross-drafts from nearby supply diffusers or walking traffic** disturb fume-hood capture at low face velocities; (iii) **minimum room air-change rates** may override sash-closed turndown when hoods double as primary room exhaust; and (iv) **biosafety cabinet selection** is governed strictly by biological risk assessment and chemical vapor usage under institutional EHS oversight. All numbers here are synthetic educational energy calculations and do not authorize chemical hygiene plans, BSL commissioning, ASHRAE 110 hood testing, or NSF/ANSI 49 BSC certification.
