# Liquid-Handling Physics I: Air-Displacement Compressibility, Hydrostatic Head & Evaporation Drift

Most high-throughput benchtop liquid handlers aspirate microliter volumes using air-displacement pistons rather than positive-displacement plungers contacting the fluid directly. Separating the piston from the sample with disposable air-filled tips eliminates carryover cleaning, but it inserts a compressible ideal-gas spring—the **air cushion**—between the commanded piston stroke and the liquid meniscus.

## 1. Ideal-Gas Boyle Compressibility & Hydrostatic Head Deficit

Let $V_d$ denote the trapped air-cushion dead volume inside the pipette barrel, seal cavity, and upper tip headspace at ambient barometric pressure $P_0$ (typically $101325\text{ Pa}$ at sea level) and absolute temperature $T_0$. When the piston retracts by nominal target stroke $V_t$ to aspirate a liquid column of density $\rho$ to vertical height $h$ above the source reservoir meniscus, the liquid exerts a downward hydrostatic pressure $\Delta P_h = \rho g h$ (with $g = 9.80665\text{ m/s}^2$).

The air cushion therefore equilibrates at a reduced absolute pressure $P_1 = P_0 - \rho g h$. By Boyle's law at constant temperature ($P_0 V_d = P_1 (V_d + \Delta V_{\text{boyle}})$), the air cushion expands by an unwanted dead-volume extension:

$$\Delta V_{\text{boyle}} = V_d \left(\frac{P_0}{P_0 - \rho g h} - 1\right) = V_d \frac{\rho g h}{P_0 - \rho g h}$$

Because the piston retracted by total volume $V_t$ while the air cushion expanded by $\Delta V_{\text{boyle}}$, the actual aspirated liquid volume is strictly less than commanded:

$$V_{\text{asp}} = V_t - \Delta V_{\text{boyle}}, \qquad \delta_{\text{boyle}} = \frac{\Delta V_{\text{boyle}}}{V_t} \times 100\%$$

Three physical consequences follow immediately:
1. **Dead-volume amplification:** Larger air cushions $V_d$ (such as using a $1000\ \mu\text{L}$ pipette channel to aspirate $20\ \mu\text{L}$) magnify $\Delta V_{\text{boyle}}$ proportionally, driving large percentage deficits $\delta_{\text{boyle}}$ at small $V_t$.
2. **Barometric altitude sensitivity:** At high-elevation laboratories where $P_0 \approx 84000\text{ Pa}$, the denominator $P_0 - \rho g h$ shrinks, increasing under-aspiration by roughly $20\%$ relative to sea level unless calibrated locally.
3. **Dense solvents:** Aspirating dense glycerol or cesium chloride solutions ($\rho = 1260\text{–}1700\text{ kg/m}^3$) increases $\rho g h$ directly.

## 2. Thermal Air-Cushion Expansion Drift

Because air is an ideal gas ($PV = nRT$), a temperature mismatch $\Delta T = T_{\text{liq}} - T_{\text{tip}}$ between a chilled reagent reservoir ($277\text{ K}$) or heated reaction block ($310\text{ K}$) and a room-temperature pipette barrel ($298\text{ K}$) changes the cushion volume at constant pressure:

$$\Delta V_T = V_d \frac{\Delta T}{T_0}$$

Wait-time equilibration inside the tip causes premature droplet weeping (when cold air warms inside the barrel and pushes liquid out) or over-aspiration (when warm air cools after contacting chilled buffer). With $V_d = 250\ \mu\text{L}$ and $T_0 = 298\text{ K}$, a modest $\Delta T = +6.0\text{ K}$ warming shifts the gas cushion by $250 \times (6.0 / 298) = 5.03\ \mu\text{L}$—a massive bias when dispensing $25\ \mu\text{L}$ aliquots.

## 3. Evaporation Drift in Open Microplates

While aspirated aliquots or source wells sit unsealed on an automated deck, evaporative mass loss erodes volume and concentrates nonvolatile solutes. Under steady diffusion-limited film evaporation from a circular well of radius $r_w$ and open surface area $A_w = \pi r_w^2$, volumetric loss rate $\dot{V}_{\text{evap}}$ scales with vapor-pressure deficit $(1 - \text{RH}) P_{\text{sat}}(T)$, air velocity, and well aspect ratio. Over dwell time $\Delta t$, the remaining volume and shifted solute concentration are:

$$V(t) = V_0 - \dot{V}_{\text{evap}}\, t, \qquad C(t) = C_0 \frac{V_0}{V_0 - \dot{V}_{\text{evap}}\, t}$$

Evaporation is notoriously non-uniform across 96-well and 384-well plates ("edge effect"): perimeter wells experience steeper ambient vapor gradients and faster convective sweep than interior wells, causing up to $3\times$ higher $\dot{V}_{\text{evap}}$ along row A/P and columns 1/24.

## 4. Worked Numerical Example: Synthetic Air-Displacement Trace `SynthAir-02`

Consider synthetic air-displacement channel `SynthAir-02` aspirating $V_t = 80.0\ \mu\text{L}$ of aqueous buffer ($\rho = 1050\text{ kg/m}^3$) to a column height $h = 52.0\text{ mm}$ using air cushion $V_d = 240.0\ \mu\text{L}$ at $P_0 = 101325\text{ Pa}$ ($g = 9.80665\text{ m/s}^2$).

1. **Hydrostatic head pressure:**
   $$\Delta P_h = 1050 \times 9.80665 \times 0.0520 = 535.44\text{ Pa}$$
2. **Boyle dead-volume deficit:**
   $$\Delta V_{\text{boyle}} = 240.0 \times \frac{535.44}{101325 - 535.44} = 240.0 \times \frac{535.44}{100789.56} = 1.2750\ \mu\text{L}$$
3. **Actual aspirated volume and relative deficit:**
   $$V_{\text{asp}} = 80.0 - 1.2750 = 78.725\ \mu\text{L}, \qquad \delta_{\text{boyle}} = \frac{1.2750}{80.0} \times 100\% = 1.594\%$$

If the user then leaves $40.0\ \mu\text{L}$ sitting in an unsealed corner well losing $0.18\ \mu\text{L/min}$ for $20.0\text{ min}$, $3.60\ \mu\text{L}$ ($9.0\%$) evaporates, shifting solute concentration upward by $40.0 / 36.4 = 1.0989\times$ ($+9.89\%$).

## 5. Model Boundaries

This single-stage static model neglects transient meniscus oscillation, tip wall wetting films, and dynamic vapor-saturation boundary layers. It provides non-operational engineering scaling bounds rather than vendor liquid-class recipes.
