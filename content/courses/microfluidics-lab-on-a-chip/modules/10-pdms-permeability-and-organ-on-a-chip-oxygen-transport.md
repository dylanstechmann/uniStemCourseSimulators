# PDMS Gas Permeability, Small-Molecule Partitioning & Organ-on-a-Chip Oxygen Transport

## Learning aims

Polydimethylsiloxane (PDMS) dominates academic BioMEMS prototyping because it is optically transparent, elastic, easy to mold at micrometer resolution, and extraordinarily permeable to oxygen and carbon dioxide. That same elastomeric permeability is a double-edged sword: while thin PDMS membranes prevent hypoxia in dense organ-on-a-chip monolayers, the open siloxane polymer network also absorbs small hydrophobic drug compounds and permits evaporative water loss that shifts osmolarity. This module derives the solution-diffusion gas flux through PDMS membranes, formulates a coupled convective-diffusive oxygen mass balance for cultured monolayers, evaluates the Damköhler number and hypoxia depletion length, and quantifies small-molecule partitioning loss and thermoplastic alternatives.

## Solution-diffusion gas transport across PDMS

Gas permeation through a dense non-porous elastomer membrane of thickness $\delta$ obeys the **solution-diffusion law** (combining Henry's law dissolution with Fick's first law diffusion):

$$
J_{\mathrm{O}_2} = \frac{P_{\mathrm{PDMS}} \, \Delta p_{\mathrm{O}_2}}{\delta},
$$

where $J_{\mathrm{O}_2}$ is the molar oxygen flux ($\mathrm{mol/(m^2\cdot s)}$ or $\mu\mathrm{mol/(m^2\cdot s)}$), $P_{\mathrm{PDMS}} = D_{\mathrm{O}_2,\mathrm{PDMS}} S_{\mathrm{O}_2,\mathrm{PDMS}}$ is the gas permeability coefficient, and $\Delta p_{\mathrm{O}_2} = p_{\mathrm{O}_2,\mathrm{ext}} - p_{\mathrm{O}_2,\mathrm{chan}}$ is the transmembrane oxygen partial-pressure difference.

In membrane science, gas permeability is often quoted in Barrer ($1\ \mathrm{Barrer} \approx 3.35 \times 10^{-16}\ \mathrm{mol/(m\cdot s\cdot Pa)}$). Room-temperature cured PDMS has $P_{\mathrm{PDMS}} \approx 600\ \mathrm{Barrer} \approx 2.0 \times 10^{-13}\ \mathrm{mol/(m\cdot s\cdot Pa)} = 0.20\ \mu\mathrm{mol/(m\cdot s\cdot MPa)}$—nearly $100\times$ higher than polystyrene and more than $500\times$ higher than cyclic olefin copolymer (COC) or impermeable glass! Because $J_{\mathrm{O}_2} \propto \delta^{-1}$, shrinking a PDMS roof or membrane from a $2\ \mathrm{mm}$ thick slab to a $200\ \mu\mathrm{m}$ membrane boosts oxygen delivery tenfold.

## Derivation: organ-on-a-chip oxygen mass balance and Damköhler number

Consider a rectangular microphysiological channel of width $w$, height $h$, and length $L$ lined along its floor (area $A_{\mathrm{cell}} = wL$) with a confluent cellular monolayer consuming oxygen at zero-order areal rate $q_{\mathrm{cell}}$ ($\mu\mathrm{mol/(m^2\cdot s)}$; equivalent to single-cell rate $V_{\max}$ times cell surface density $\rho_{\mathrm{cell}}$). Medium enters at volumetric flow rate $Q$ with dissolved oxygen concentration $c_{\mathrm{in}}$ (typically $c_{\mathrm{in}} \approx 200\ \mu\mathrm{M} = 0.20\ \mathrm{mol/m^3}$ for air-equilibrated medium at $37\ ^\circ\mathrm{C}$).

### 1. Impermeable-wall reference (glass or COC): depletion length and Damköhler number

If the channel walls are impermeable ($J_{\mathrm{PDMS}} = 0$), steady molar conservation over a differential length $dx$ balances axial convective depletion against floor uptake:

$$
Q \frac{dc}{dx} = -q_{\mathrm{cell}} w \implies c(x) = c_{\mathrm{in}} - \frac{q_{\mathrm{cell}} w}{Q}\,x.
$$

Oxygen drops to zero at the **hypoxic depletion length**

$$
L_{\mathrm{dep}} = \frac{Q c_{\mathrm{in}}}{q_{\mathrm{cell}} w}.
$$

The ratio of total cellular oxygen demand over length $L$ to total convective inlet oxygen supply defines a reaction-convection **Damköhler number** $Da_{\mathrm{conv}}$:

$$
Da_{\mathrm{conv}} = \frac{q_{\mathrm{cell}} w L}{Q c_{\mathrm{in}}} = \frac{L}{L_{\mathrm{dep}}}.
$$

Whenever $Da_{\mathrm{conv}} > 1$ in an impermeable glass chip, downstream cells exhaust dissolved oxygen and become hypoxic unless flow rate $Q$ is increased—which simultaneously raises wall shear stress $\tau_w = 6\mu Q/(wh^2)$! This shear-versus-oxygen conflict is one of the fundamental design tensions in organ-on-a-chip engineering.

### 2. PDMS-permeable chip: coupled supply-to-demand ratio

With a gas-permeable PDMS roof of thickness $\delta$ and driving partial-pressure drop $\Delta p_{\mathrm{O}_2}$, oxygen enters both convectively at the inlet and diffusively across the membrane area $wL$. The total aerobic supply-to-demand ratio $\Phi_{\mathrm{O}_2}$ is

$$
\Phi_{\mathrm{O}_2} = \frac{\dot{n}_{\mathrm{PDMS}} + \dot{n}_{\mathrm{conv}}}{\dot{n}_{\mathrm{demand}}} = \frac{J_{\mathrm{O}_2} w L + Q c_{\mathrm{in}}}{q_{\mathrm{cell}} w L} = \frac{P_{\mathrm{PDMS}} \Delta p_{\mathrm{O}_2}}{\delta \, q_{\mathrm{cell}}} + \frac{Q c_{\mathrm{in}}}{q_{\mathrm{cell}} w L}.
$$

Notice that the PDMS term $\frac{P_{\mathrm{PDMS}} \Delta p_{\mathrm{O}_2}}{\delta \, q_{\mathrm{cell}}}$ is **completely independent of flow rate $Q$**! Thin PDMS membranes decouple oxygen delivery from shear stress, allowing fragile low-shear monolayers to remain well-oxygenated even at slow perfusion rates.

### 3. Small-molecule partitioning and evaporative drift caveats

PDMS's nonpolar siloxane backbone absorbs lipophilic small molecules (typically drugs with octanol-water partition coefficient $\log P \gtrsim 2.5$). Under equilibrium partitioning with polymer-to-water partition coefficient $K_{\mathrm{pw}} = c_{\mathrm{PDMS}} / c_{\mathrm{aq}}$ between channel liquid volume $V_{\mathrm{liq}}$ and an accessible polymer absorption layer of volume $V_{\mathrm{poly}}$, mass conservation $c_0 V_{\mathrm{liq}} = c_{\mathrm{eq}} V_{\mathrm{liq}} + K_{\mathrm{pw}} c_{\mathrm{eq}} V_{\mathrm{poly}}$ gives the **surviving aqueous concentration fraction**:

$$
\frac{c_{\mathrm{eq}}}{c_0} = \frac{1}{1 + K_{\mathrm{pw}} \frac{V_{\mathrm{poly}}}{V_{\mathrm{liq}}}}.
$$

Because microchannels have huge $S/V$, even a shallow absorption zone ($V_{\mathrm{poly}} / V_{\mathrm{liq}} \sim 10$) with moderate $K_{\mathrm{pw}} = 5$ strips $98\%$ of a lipophilic test compound from solution ($c_{\mathrm{eq}}/c_0 = 1/51 \approx 0.020$), severely biasing apparent $\mathrm{IC}_{50}$ potency estimates in preclinical drug-screening studies! Meanwhile, water vapor diffuses out through thin PDMS walls; in a $0.25\ \mu\mathrm{L}$ channel, losing just $0.025\ \mu\mathrm{L}$ of water shifts solute osmolarity by $+11\%$ unless the incubator is fully humidified or hydrated channels surround the culture lane.

## Fully worked example

Evaluate oxygen transport and hydrophobic compound depletion for synthetic rehearsal chip **R_CHIP_1**: $w = 200\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $L = 25\ \mathrm{mm}$ (floor area $A = wL = 5.0 \times 10^{-6}\ \mathrm{m^2}$), $Q = 5.0\ \mu\mathrm{L/min} = 8.333 \times 10^{-11}\ \mathrm{m^3/s}$, $c_{\mathrm{in}} = 200\ \mu\mathrm{M} = 0.20\ \mathrm{mol/m^3}$, PDMS permeability $P_{\mathrm{PDMS}} = 0.20\ \mu\mathrm{mol/(m\cdot s\cdot MPa)}$, roof thickness $\delta = 200\ \mu\mathrm{m} = 2.0 \times 10^{-4}\ \mathrm{m}$, $\Delta p_{\mathrm{O}_2} = 0.015\ \mathrm{MPa}$ ($15{,}000\ \mathrm{Pa}$), and cellular monolayer uptake $q_{\mathrm{cell}} = 10.0\ \mu\mathrm{mol/(m^2\cdot s)}$.

1. **Cellular demand and convective-only check:**
   $$
   \dot{n}_{\mathrm{demand}} = q_{\mathrm{cell}} A = (10.0\ \mu\mathrm{mol/(m^2\cdot s)})(5.0 \times 10^{-6}\ \mathrm{m^2}) = 5.00 \times 10^{-5}\ \mu\mathrm{mol/s} = 0.0500\ \mathrm{nmol/s}.
   $$
   Convective inflow supplies
   $$
   \dot{n}_{\mathrm{conv}} = Q c_{\mathrm{in}} = (8.333 \times 10^{-11}\ \mathrm{m^3/s})(0.20\ \mathrm{mol/m^3}) = 1.667 \times 10^{-11}\ \mathrm{mol/s} = 0.01667\ \mathrm{nmol/s}.
   $$
   In an impermeable glass chip, $Da_{\mathrm{conv}} = 0.0500 / 0.01667 = 3.00$, so oxygen would run out after just $L_{\mathrm{dep}} = L / 3 = 8.33\ \mathrm{mm}$—leaving two-thirds of the monolayer anoxic!

2. **Adding the $200\ \mu\mathrm{m}$ PDMS membrane:**
   $$
   J_{\mathrm{O}_2} = \frac{0.20 \times 0.015}{2.0 \times 10^{-4}} = 15.0\ \mu\mathrm{mol/(m^2\cdot s)}, \qquad \dot{n}_{\mathrm{PDMS}} = 15.0 \times 5.0 \times 10^{-6} = 7.50 \times 10^{-5}\ \mu\mathrm{mol/s} = 0.0750\ \mathrm{nmol/s}.
   $$
   The combined supply-to-demand ratio is
   $$
   \Phi_{\mathrm{O}_2} = \frac{0.0750 + 0.01667}{0.0500} = 1.833 \ge 1.50.
   $$
   PDMS provides $82\%$ of the oxygen budget, rescuing the monolayer without increasing shear stress.

3. **Small-molecule sorption check:** If a lipophilic candidate has $K_{\mathrm{pw}} = 4.0$ and accessible wall-to-lumen volume ratio $V_{\mathrm{poly}}/V_{\mathrm{liq}} = 6.0$, equilibrium surviving free concentration drops to $c_{\mathrm{eq}}/c_0 = 1 / (1 + 4.0 \times 6.0) = 0.040$ ($4.0\%$ remaining), illustrating why quantitative drug-exposure assays frequently migrate to low-sorption thermoplastics (COC/COP) with active oxygenators or thin fluoropolymer-coated membranes.

## Regimes and model breakdown

The lumped aerobic ratio $\Phi_{\mathrm{O}_2}$ treats cellular consumption as uniform zero-order kinetics ($q_{\mathrm{cell}} = \text{const}$) and neglects liquid-side boundary-layer resistance across channel height $h$ ($R_{\mathrm{liq}} = h / D_{\mathrm{O}_2,\mathrm{aq}}$ compared against PDMS resistance $\delta / (P_{\mathrm{PDMS}} H_{\mathrm{O}_2})$). When channels are tall ($h \gtrsim 300\ \mu\mathrm{m}$), oxygen diffuses slowly through aqueous medium and cells at the floor can become hypoxic even when roof flux is high; Michaelis-Menten oxygen uptake $q(c) = V_{\max} c / (K_m + c)$ is required near low $c$. Likewise, equilibrium sorption $c_{\mathrm{eq}}/c_0$ represents a worst-case static bound; under continuous high-flow perfusion, transient wall saturation eventually lets outlet concentration recover toward $c_0$. All models here are strictly educational and non-clinical, and do not support preclinical regulatory submissions, human toxicity prediction, or GMP organ-chip validation.
