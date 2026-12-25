# Thermal Circuits & Safe Operating Area (SOA): $R_{\theta JC}/R_{\theta CS}/R_{\theta SA}$ Stacks, Pulsed $Z_\theta(t)$ & Derating

## Learning aims

Nearly every power-semiconductor failure outside overvoltage avalanche is ultimately a **thermal failure**: silicon junction temperatures pushing beyond rated $T_{J,\max}$ ($423.15\ \mathrm{K}$ / $150\ ^\circ\mathrm{C}$ or $448.15\ \mathrm{K}$ / $175\ ^\circ\mathrm{C}$) accelerate wire-bond liftoff, solder fatigue, leakage runaway, and catastrophic thermal filamentation. Yet over-sizing heatsinks blindly doubles mechanical weight, enclosure volume, and BOM cost in compact robotic actuator drives and benchtop DC supplies.

Rigorous thermal engineering treats heat flow identically to electrical circuits: steady-state thermal power $P_D$ ($\mathrm{W}$) acts as current, temperature $T$ ($\mathrm{K}$) acts as voltage, thermal resistance $R_\theta$ ($\mathrm{K/W}$) acts as resistance, and silicon/copper thermal mass $C_\theta$ ($\mathrm{J/K}$) acts as capacitance. This lesson derives steady-state series thermal stacks ($R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$), heatsink sizing bounds, single-pulse transient thermal impedance $Z_\theta(t_p)$, the structural distinction between **Foster** curve-fit and physical **Cauer** thermal RC networks, case-temperature power derating curves, and the four boundary regimes of a MOSFET **Safe Operating Area (SOA)** plot—including modern **Spirito linear-mode hot-spot instability**.

## Thermal-electrical analogy: Foster curve-fits versus physical Cauer ladders

In one-dimensional steady-state heat conduction from a silicon MOSFET junction through die attach and package tab ($R_{\theta JC}$), across an electrical-insulation thermal interface pad or grease layer ($R_{\theta CS}$), and from an aluminum heatsink into ambient air by convection and radiation ($R_{\theta SA}$), thermal resistances add directly in series:

$$
R_{\theta JA} = R_{\theta JC} + R_{\theta CS} + R_{\theta SA}, \qquad T_J = T_A + P_D\,R_{\theta JA}.
$$

Every novice power engineer learns one hard lesson on the first bench prototype: an electrical insulating silicone pad placed between a TO-247 MOSFET tab and a grounded aluminum heatsink is NOT thermally transparent! Depending on thickness, clamping torque, and filler conductivity, $R_{\theta CS}$ routinely adds $0.30\text{–}1.50\ \mathrm{K/W}$—often rivaling or exceeding $R_{\theta JC}$ itself!

During short overload events—such as a $5\ \mathrm{ms}$ robotic joint stall transient or motor inrush pulse—the heat capacities $C_\theta = m c_p$ of the silicon die, copper leadframe, and heatsink absorb thermal energy before temperature gradients reach steady state. Datasheets summarize this dynamic response via the **transient thermal impedance curve** $Z_\theta(t_p)$ ($\mathrm{K/W}$), which lies strictly below steady-state $R_{\theta JC}$ for finite pulse width $t_p$. Two distinct RC network topologies represent $Z_\theta(t)$:
- **Foster network (chained parallel RC sections):** Fits datasheet transient curves mathematically as a clean sum of decaying exponentials $Z_\theta(t) = \sum_{i} R_i (1 - e^{-t / \tau_i})$. Foster models are fast and exact for terminal junction-to-case temperature prediction, **but their internal nodes do not correspond to physical material boundaries**—you cannot simply attach a heatsink Foster network onto a MOSFET Foster network without re-solving the coupled system!
- **Cauer network (grounded RC ladder):** Places every thermal capacitance $C_i$ directly from its physical layer node (silicon die, solder, copper baseplate, TIM, heatsink) to ambient thermal ground. Because Cauer nodes mirror true physical layers, Cauer models cascade seamlessly across device, TIM, and heatsink boundaries.

## Derivation: steady-state heatsink bounds, pulsed $Z_\theta(t_p)$, derating, and SOA limits

### 1. Maximum allowable heatsink thermal resistance and quadratic $T_J(I_{\mathrm{rms}})$

Given target derated junction ceiling $T_{J,\max}$ (in K; conservative designs typically derate $25\text{–}40\ \mathrm{K}$ below absolute silicon maximum $423.15\ \mathrm{K}$ to protect solder fatigue life), worst-case enclosure ambient temperature $T_A$, and steady dissipation $P_D$, solving the series thermal stack fixes the maximum permissible heatsink-to-ambient thermal resistance $R_{\theta SA,\max}$:

$$
T_J = T_A + P_D\,(R_{\theta JC} + R_{\theta CS} + R_{\theta SA}) \le T_{J,\max} \implies R_{\theta SA,\max} = \frac{T_{J,\max} - T_A}{P_D} - R_{\theta JC} - R_{\theta CS}.
$$

When a hard-switched MOSFET carries RMS current $I_{\mathrm{rms}}$ with fixed switching loss $P_{\mathrm{sw}}$ and nominal on-resistance $R_{\mathrm{on}}$, junction temperature rises **quadratically** with load current:

$$
T_J(I_{\mathrm{rms}}) = T_A + R_{\theta JA}\bigl(P_{\mathrm{sw}} + I_{\mathrm{rms}}^2\,R_{\mathrm{on}}\bigr).
$$

Doubling RMS current quadruples the conduction-loss temperature rise—and once positive temperature-coefficient $R_{DS(\text{on})}(T_J)$ feedback enters (Lesson 6 and Lesson 16), the curve bends upward even more steeply!

### 2. Single-pulse Foster transient thermal impedance $Z_\theta(t_p)$

For a single rectangular power pulse of amplitude $P_{\mathrm{pk}}$ and duration $t_p$ applied to a single-pole Foster model with steady-state resistance $R_{\theta JC}$ and thermal time constant $\tau_{\mathrm{th}} = R_{\theta JC} C_{\mathrm{th}}$, junction-to-case temperature rise at the end of the pulse is:

$$
Z_\theta(t_p) = R_{\theta JC}\left(1 - e^{-t_p / \tau_{\mathrm{th}}}\right), \qquad \Delta T_J(t_p) = P_{\mathrm{pk}}\,Z_\theta(t_p).
$$

For repetitive pulse trains with duty cycle $D_p = t_p / T_p$ where $T_p \ll \tau_{\mathrm{th}}$, average heating sets the floor while each pulse adds peak excursion, bounded classically by $Z_{\theta,\mathrm{rep}}(t_p, D_p) \approx D_p R_{\theta JC} + (1 - D_p) Z_\theta(t_p)$.

### 3. Case-temperature power derating and Safe Operating Area (SOA)

Holding case temperature fixed at $T_C$, the maximum continuous thermal power $P_{\max}(T_C)$ decreases linearly to zero as $T_C \to T_{J,\max}$:

$$
P_{\max}(T_C) = \frac{T_{J,\max} - T_C}{R_{\theta JC}}.
$$

On a log-log plot of drain current $I_D$ versus drain-to-source voltage $V_{DS}$, the **Safe Operating Area (SOA)** encloses all allowable $(V_{DS}, I_D)$ pairs across pulse duration $t_p$ inside four boundaries:
1. **Low-$V_{DS}$ $R_{DS(\text{on})}$ boundary:** $I_D \le V_{DS} / R_{DS(\text{on})}(T_{J,\max})$ (slope $+1$ on log-log axes).
2. **Maximum package current ceiling $I_{DM}$:** Horizontal ceiling fixed by bondwire fusing and metal current density.
3. **Thermal constant-power boundary ($I_D V_{DS} \le P_{\max}$):** Slope $-1$ on log-log axes:
   $$
   I_{D,\mathrm{SOA}} = \frac{P_{\max}}{V_{DS}} = \frac{T_{J,\max} - T_C}{R_{\theta JC}\,V_{DS}} \quad (\text{DC ideal thermal limit}).
   $$
4. **High-voltage breakdown ceiling $BV_{DSS}$:** Vertical right wall where avalanche breakdown begins.

Crucially, in **modern high-cell-density low-$R_{DS(\text{on})}$ trench MOSFETs** operating in linear/saturation mode (such as hot-swap soft-starters, linear regulators, or slow active-clamp transitions at high $V_{DS}$ and modest $V_{GS}$), a **fifth, steeper boundary** cuts sharply *below* the ideal constant-power line: **Spirito thermal instability**! Why? Below the MOSFET's **zero-temperature-coefficient (ZTC)** gate bias, threshold voltage $V_{th}(T_J)$ decreases with temperature ($\partial V_{th} / \partial T_J < 0$), making $\partial I_D / \partial T_J > 0$. Any slightly warmer micro-cell on the silicon die conducts *more* current, heats faster, hogs even more current from neighboring cells, and melts into a microscopic hot-spot filament long before the average die temperature ever reaches $T_{J,\max}$!

## Fully worked example

Execute five steady-state, transient, and SOA thermal audits matching Module 8:

1. **Steady-state junction temperature stack ($T_A = 313.15\ \mathrm{K}$, $R_{\theta JC} = 0.80\ \mathrm{K/W}$, $R_{\theta CS} = 0.45\ \mathrm{K/W}$, $R_{\theta SA} = 3.75\ \mathrm{K/W}$):**
   Total thermal resistance is $R_{\theta JA} = 0.80 + 0.45 + 3.75 = 5.00\ \mathrm{K/W}$. At $P_D = 12.0\ \mathrm{W}$:
   $$
   T_J = 313.15 + (12.0)(5.00) = 373.15\ \mathrm{K}\ (100.0\ ^\circ\mathrm{C}).
   $$
   Raising dissipation to $P_D = 15.0\ \mathrm{W}$ pushes $T_J$ up to $388.15\ \mathrm{K}$ ($115.0\ ^\circ\mathrm{C}$).
   Similarly, on our Module 8 graph benchmark ($T_A = 313.0\ \mathrm{K}$, $R_{\theta JA} = 2.50\ \mathrm{K/W}$, $R_{\mathrm{on}} = 0.050\ \Omega$, $P_{\mathrm{sw}} = 2.00\ \mathrm{W}$), sweeping $I_{\mathrm{rms}} = 4.0, 8.0, 12.0\ \mathrm{A}$ yields $T_J = 320.0, 326.0, 336.0\ \mathrm{K}$.

2. **Heatsink sizing ceiling ($T_{J,\max} = 398.15\ \mathrm{K}$, $T_A = 318.15\ \mathrm{K}$, $P_D = 20.0\ \mathrm{W}$, $R_{\theta JC} = 0.60$, $R_{\theta CS} = 0.40\ \mathrm{K/W}$):**
   $$
   R_{\theta SA,\max} = \frac{398.15 - 318.15}{20.0} - 0.60 - 0.40 = 4.00 - 1.00 = 3.00\ \mathrm{K/W}.
   $$

3. **Single-pulse Foster transient heating ($R_{\theta JC} = 1.20\ \mathrm{K/W}$, $\tau_{\mathrm{th}} = 10.0\ \mathrm{ms}$, $t_p = 5.00\ \mathrm{ms}$, $P_{\mathrm{pk}} = 100.0\ \mathrm{W}$):**
   $$
   Z_\theta(5.00\ \mathrm{ms}) = 1.20\left(1 - e^{-5.00 / 10.0}\right) = 1.20(0.39347) = 0.4722\ \mathrm{K/W},
   $$
   $$
   \Delta T_J = (100.0)(0.4722) = 47.22\ \mathrm{K}.
   $$

4. **Ideal DC thermal SOA current limit ($T_C = 323.15\ \mathrm{K}$, $T_{J,\max} = 423.15\ \mathrm{K}$, $R_{\theta JC} = 1.00\ \mathrm{K/W}$, $V_{DS} = 40.0\ \mathrm{V}$):**
   $$
   P_{\max} = \frac{423.15 - 323.15}{1.00} = 100.0\ \mathrm{W} \implies I_{D,\mathrm{SOA}} = \frac{100.0}{40.0} = 2.50\ \mathrm{A}.
   $$

5. **Case-temperature derating ($T_{J,\max} = 423.15\ \mathrm{K}$, $R_{\theta JC} = 0.625\ \mathrm{K/W}$):**
   At $T_C = 298.15\ \mathrm{K}$ ($25\ ^\circ\mathrm{C}$), $P_{\max} = 125.0 / 0.625 = 200.0\ \mathrm{W}$; heating the heatsink/case to $T_C = 373.15\ \mathrm{K}$ ($100\ ^\circ\mathrm{C}$) cuts allowable power $60\%$ down to:
   $$
   P_{\max}(373.15\ \mathrm{K}) = \frac{423.15 - 373.15}{0.625} = 80.0\ \mathrm{W}.
   $$

## Regimes and model breakdown

Three engineering traps routinely defeat naive 1D thermal calculations:
- **Thermal cross-coupling on shared heatsinks:** When six inverter MOSFETs share one aluminum extrusion or PCB copper pour, each switch raises the heatsink temperature beneath all five neighbors; thermal analysis becomes a multi-port resistance matrix $\mathbf{T} = T_A \mathbf{1} + \mathbf{R}_\theta \mathbf{P}$ rather than isolated scalar stacks.
- **Natural convection orientation and enclosure trapping:** Datasheet heatsink $R_{\theta SA}$ ratings assume free vertical fin orientation in open $25\ ^\circ\mathrm{C}$ laboratory air; mounting fins horizontally inside a sealed robotic housing can easily double effective $R_{\theta SA}$ and elevate internal ambient $T_A$ by $20\text{–}30\ \mathrm{K}$.
- **Thermal cycling fatigue below $T_{J,\max}$:** Even if peak $T_J$ never crosses $383\ \mathrm{K}$, repetitive large temperature swings $\Delta T_J > 40\text{–}60\ \mathrm{K}$ during start-stop robotic actuation cycles induce thermomechanical shear fatigue in die-attach solder and aluminum wire bonds (Coffin-Manson life scaling).

All thermal stacks, Foster/Cauer models, and SOA calculations here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
