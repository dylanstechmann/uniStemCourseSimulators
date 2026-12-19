# Liquid-Handling Physics I: Air-Displacement Compressibility, Hydrostatic Head & Evaporation Drift

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Most high-throughput benchtop liquid handlers aspirate microliter volumes with air-displacement pistons rather than fluid-contacting plungers. Disposable air-filled tips eliminate carryover washing, but insert a compressible ideal-gas spring—the **air cushion**—between the commanded piston stroke and the liquid meniscus.

## 1. Ideal-Gas Boyle Compressibility & Hydrostatic Head Deficit

Let $V_{\text{dead}}$ (or $V_d$) denote trapped air-cushion volume inside the barrel, seal cavity, and upper tip headspace at barometric pressure $P_0$ ($101325\text{ Pa}$ at sea level) and absolute temperature $T_0$. Aspirating liquid of density $\rho$ to vertical column height $h$ imposes downward hydrostatic head $\Delta P_h = \rho g h$ ($g = 9.80665\text{ m/s}^2$), reducing cushion pressure to $P_1 = P_0 - \rho g h$ and expanding the gas by $\Delta V_{\text{err}}$ (equivalently $\Delta V_{\text{boyle}}$):

$$\Delta V_{\text{err}} = V_{\text{dead}} \frac{\rho g h}{P_0 - \rho g h}, \qquad V_{\text{asp}} = V_t - \Delta V_{\text{err}}, \qquad \delta_{\text{boyle}} = \frac{\Delta V_{\text{err}}}{V_t} \times 100\%$$

Three immediate scalings follow: (1) oversized dead volumes $V_{\text{dead}}$ (e.g., aspirating $20\ \mu\text{L}$ on a $1000\ \mu\text{L}$ channel) magnify relative deficit $\delta_{\text{boyle}}$; (2) high-altitude labs ($P_0 \approx 84000\text{ Pa}$) shrink $P_0 - \rho g h$ and increase under-aspiration by $\sim 20\%$; and (3) dense solvents ($\rho = 1260\text{–}1700\text{ kg/m}^3$) raise $\rho g h$ proportionally.

## First-Principles Derivation

### Isothermal Ideal-Gas Air-Cushion Compression and Hydrostatic Compensation

Track the exact molar inventory of dry gas trapped between the piston face and the tip orifice. Before aspiration begins, the piston sits at its home datum and the liquid meniscus stands level with the source reservoir surface ($h = 0$), so the trapped gas occupies volume $V_{\text{dead}}$ at pressure $P_0$ and absolute temperature $T_0$:

$$n_a = \frac{P_0 V_{\text{dead}}}{R T_0}$$

Now retract the piston upward by swept cylinder volume $V_t$ so that a liquid column of volume $V_{\text{asp}}$ rises to height $h$ inside the tip (ignoring capillary Laplace pressure for a wide lumen). The new volume available to the trapped gas is $V_1 = V_{\text{dead}} + V_t - V_{\text{asp}} = V_{\text{dead}} + \Delta V_{\text{err}}$, where $\Delta V_{\text{err}} = V_t - V_{\text{asp}}$ is the aspiration deficit. At static mechanical equilibrium across the suspended column, force balance at the lower orifice yields:

$$P_1 + \rho g h = P_0 \implies P_1 = P_0 - \rho g h$$

Under slow, isothermal aspiration ($T_1 = T_0$) with constant dry-air moles $n_a$ (valid once the headspace is already vapor-saturated), the ideal-gas law imposes Boyle's invariant $P_1 V_1 = P_0 V_{\text{dead}}$:

$$(P_0 - \rho g h)\,(V_{\text{dead}} + \Delta V_{\text{err}}) = P_0 V_{\text{dead}}$$

Solving explicitly for $\Delta V_{\text{err}}$ yields the exact nonlinear compression deficit:

$$\Delta V_{\text{err}} = V_{\text{dead}} \left(\frac{P_0}{P_0 - \rho g h} - 1\right) = V_{\text{dead}} \frac{\rho g h}{P_0 - \rho g h}$$

To deliver the true target liquid volume $V_t$ rather than $V_t - \Delta V_{\text{err}}$, liquid-handling firmware applies **hydrostatic over-stroke compensation**: commanding a slightly larger piston travel $V_{\text{cmd}} = V_t + \Delta V_{\text{err}}(h(V_t))$ so the expanded air cushion absorbs $\Delta V_{\text{err}}$ while the liquid column fills cleanly to $V_t$. Notice that because $h$ itself depends on $V_{\text{asp}}$ through the conical tip geometry $h(V)$, high-accuracy firmware solves the coupled fixed-point relation iteratively or via a calibrated liquid-class slope-and-offset curve.

### Vapor-Pressure Saturation Jump and Hydrostatic Pre-Wetting Physics

In a **dry, unprewetted disposable tip**, the initial headspace contains dry laboratory air (negligible solvent vapor). The instant aqueous or organic liquid enters the tip, solvent molecules evaporate into the trapped headspace until partial vapor pressure approaches equilibrium $P_{\text{vap}}(T_0)$ (for example, $3170\text{ Pa}$ for water at $298\text{ K}$, or $7800\text{ Pa}$ for ethanol). By Dalton's law of partial pressures, total pressure inside the headspace is $P_{\text{tot}} = P_{\text{air}} + P_{\text{vap}}$. Holding total mechanical pressure near $P_0$ while vapor enters forces the dry-air partial pressure down to $P_{\text{air}} = P_0 - P_{\text{vap}}$, expanding the gas cushion isothermally by an additional volume:

$$P_0 V_{\text{dead}} = (P_0 - P_{\text{vap}})\,(V_{\text{dead}} + \Delta V_{\text{vap}}) \implies \Delta V_{\text{vap}} = V_{\text{dead}} \frac{P_{\text{vap}}}{P_0 - P_{\text{vap}}}$$

This single mechanism explains why the **first aspiration with a fresh dry tip** systematically under-aspirates volatile buffers and drips during transit: as vapor saturates the cushion after tip withdrawal, the expanding gas pushes a hanging droplet out of the orifice. Executing 2–3 **pre-wetting cycles** (aspirating and dispensing sample back into the source reservoir before the analytical draw) saturates the headspace to $P_{\text{vap}}(T_0)$ *prior* to zeroing the piston, eliminating $\Delta V_{\text{vap}}$ from the analytical stroke and leaving only the repeatable hydrostatic term $\Delta V_{\text{err}}$.

### Coupled Thermal Expansion Drift

To quantify temperature mismatch between a cold reagent reservoir ($T_{\text{liq}} = 277\text{ K}$) or heated block ($310\text{ K}$) and a room-temperature pipette barrel ($T_0 = 298\text{ K}$), take the total logarithmic differential of the ideal-gas state equation $V = n R T / P$:

$$\frac{dV}{V_{\text{dead}}} = \frac{dT}{T_0} - \frac{dP}{P_0}$$

At constant barometric pressure ($dP = 0$), warming or cooling the trapped cushion by $\Delta T = T_{\text{final}} - T_0$ shifts its volume by:

$$\frac{\Delta V_T}{V_{\text{dead}}} = \frac{\Delta T}{T_0} \implies \Delta V_T = V_{\text{dead}} \frac{\Delta T}{T_0}$$

Comparing the two terms directly shows that a modest $\Delta T = +1.0\text{ K}$ temperature drift ($\Delta T / T_0 = 0.336\%$) equals the volumetric expansion of a $34.7\text{ mm}$ hydrostatic water column ($\rho g h / P_0 = 0.336\%$). When a warm pipette aspirates chilled $4\,^\circ\text{C}$ reagent, cooling inside the tip contracts the air cushion and draws extra fluid upward; conversely, moving chilled gas over a warm deck expands the cushion and causes weeping droplets during gantry travel.

## 2. Evaporation Drift in Open Microplates

While aspirated aliquots or source wells sit unsealed on an automated deck, evaporative mass loss erodes volume and concentrates nonvolatile solutes. Under steady 1D Fickian vapor diffusion across stagnant headspace height $L_{\text{head}}$ above a circular well of open area $A_w = \pi r_w^2$, volumetric evaporation rate obeys:

$$\dot{V}_{\text{evap}} = \frac{D_v M_w A_w}{\rho R T L_{\text{head}}} (1 - \text{RH})\, P_{\text{sat}}(T)$$

Over dwell time $t$, the remaining liquid volume and shifted solute concentration are:

$$V(t) = V_0 - \dot{V}_{\text{evap}}\, t, \qquad C(t) = C_0 \frac{V_0}{V_0 - \dot{V}_{\text{evap}}\, t}$$

Evaporation is strongly non-uniform across 96-well and 384-well plates ("edge effect"): perimeter wells experience steeper ambient vapor-pressure gradients and faster convective sweep from biosafety-cabinet airflow than interior wells, causing up to $3\times$ higher $\dot{V}_{\text{evap}}$ along rows A/P and columns 1/24.

## Quantitative Scaling & Regime Comparison

| Handling / Environmental Regime | Governing Term | Typical Relative Volume Error (at $V_t = 50\ \mu\text{L}$, $V_{\text{dead}} = 250\ \mu\text{L}$) | Dominant Physical Mechanism | Mitigation Strategy |
| --- | --- | ---: | --- | --- |
| Pre-wetted aqueous, sea level ($h = 50\text{ mm}$) | $\Delta V_{\text{err}} / V_t$ | $-2.43\%$ | Hydrostatic Boyle expansion | Firmware over-stroke compensation |
| Pre-wetted aqueous, high altitude ($P_0 = 84\text{ kPa}$) | $\rho g h / (P_0 - \rho g h)$ | $-2.93\%$ | Reduced barometric stiffness | Barometer-linked local recalibration |
| Dry unprewetted tip, aqueous ($P_{\text{vap}} = 3.17\text{ kPa}$) | $\Delta V_{\text{vap}} / V_t$ | $-16.1\%$ (uncompensated) | Headspace vapor-pressure jump | 2–3 pre-wetting aspiration cycles |
| Thermal mismatch ($\Delta T = +6\text{ K}$ warming) | $V_{\text{dead}}\Delta T / (T_0 V_t)$ | $+10.1\%$ drip/shift | Isobaric ideal-gas expansion | Equilibrate tips/reagents or minimize $V_{\text{dead}}$ |
| Positive-displacement plunger ($V_{\text{dead}} \to 0$) | $V_{\text{dead}} \approx 0$ | $< 0.1\%$ | Direct piston–liquid contact | Eliminates air spring (higher tip cost) |

## 3. Worked Numerical Example: Synthetic Air-Displacement Trace `SynthAir-02`

Consider synthetic air-displacement channel `SynthAir-02` aspirating $V_t = 80.0\ \mu\text{L}$ of aqueous buffer ($\rho = 1050\text{ kg/m}^3$) to a column height $h = 52.0\text{ mm}$ using a pre-wetted air cushion $V_{\text{dead}} = 240.0\ \mu\text{L}$ at $P_0 = 101325\text{ Pa}$ ($g = 9.80665\text{ m/s}^2$).

1. **Hydrostatic head pressure:**
   $$\Delta P_h = 1050 \times 9.80665 \times 0.0520 = 535.44\text{ Pa}$$
2. **Boyle dead-volume deficit:**
   $$\Delta V_{\text{err}} = 240.0 \times \frac{535.44}{101325 - 535.44} = 240.0 \times \frac{535.44}{100789.56} = 1.2750\ \mu\text{L}$$
3. **Actual aspirated volume and relative deficit:**
   $$V_{\text{asp}} = 80.0 - 1.2750 = 78.725\ \mu\text{L}, \qquad \delta_{\text{boyle}} = \frac{1.2750}{80.0} \times 100\% = 1.594\%$$

If the user then leaves $40.0\ \mu\text{L}$ sitting in an unsealed corner well losing $0.18\ \mu\text{L/min}$ for $20.0\text{ min}$, $3.60\ \mu\text{L}$ ($9.0\%$) evaporates, shifting solute concentration upward by $40.0 / 36.4 = 1.0989\times$ ($+9.89\%$). Likewise, skipping pre-wetting on a volatile solvent with $P_{\text{vap}} = 3170\text{ Pa}$ adds $\Delta V_{\text{vap}} = 240.0 \times (3170 / 98155) = 7.75\ \mu\text{L}$—nearly six times larger than the hydrostatic term itself.

## Model Breakdown & Hardware Confounders

This static isothermal model breaks down when fast transients or hardware defects violate equilibrium gas conservation:
- **Polytropic compression:** Rapid strokes ($\tau_{\text{stroke}} < 0.05\text{ s}$) outpace wall heat transfer ($P V^\gamma = \text{const}$, $\gamma \approx 1.40$) before relaxing isothermally over $0.2\text{–}0.5\text{ s}$.
- **Seal and collar micro-leaks:** Worn PTFE O-rings or crooked tips leak air into the partial vacuum, causing meniscus drift that grows linearly with dwell time.
- **Tip submergence offset:** Immersing the tip depth $h_{\text{sub}}$ beneath the source surface adds opposing head $\rho g h_{\text{sub}}$ until tip withdrawal imposes full column weight.
- **High-volatility solvent weeping:** Low-boiling organics (methanol, acetone, chloroform, $P_{\text{vap}} > 15\text{ kPa}$) evolve vapor continuously inside warming tips, often requiring positive-displacement syringes.
- **Hood drafts and thermal deck gradients:** Laminar-flow airflow breaks stagnant Fickian diffusion, creating sharp directional plate evaporation gradients.

All equations and parameters above are synthetic instructional models providing engineering scaling bounds only; they establish no vendor liquid-class recipes, hardware actuation procedures, or clinical protocols.
