# PEM Water Electrolysis, Fuel-Cell Polarization & Hydrogen Storage Efficiency

## Learning aims

When an off-grid laboratory or renewable microgrid must bridge days or weeks of winter cloud cover rather than a single overnight diurnal cycle, storing megawatt-hours in lithium-ion packs becomes prohibitively expensive per kilowatt-hour. Electrolytic hydrogen provides a fundamentally different electrochemical pathway: proton-exchange membrane (PEM) water electrolyzers convert surplus electricity into pressurized $\mathrm{H_2}$ gas stored in inexpensive vessels, and PEM fuel cells (PEMFCs) later oxidize that hydrogen back into electricity and water. This lesson derives the thermodynamic reversible and thermoneutral water-splitting voltages, decomposes PEM electrolyzer and fuel-cell polarization curves into activation, ohmic, and mass-transport losses, computes Faradaic hydrogen production rates and specific energy consumption, and evaluates the end-to-end power-to-hydrogen-to-power round-trip efficiency penalty.

## Reversible, thermoneutral, and heating-value voltages

The overall electrochemical reaction linking water electrolysis (forward) and hydrogen-oxygen fuel cells (reverse) is

$$
\mathrm{H_2O(l)} \rightleftharpoons \mathrm{H_2(g)} + \frac{1}{2}\mathrm{O_2(g)}, \qquad n = 2.
$$

At standard conditions ($298.15\ \mathrm{K}$, $1\ \mathrm{bar}$), liquid water splitting carries $\Delta_r G^\circ = +237.13\ \mathrm{kJ/mol}$ and $\Delta_r H^\circ = +285.83\ \mathrm{kJ/mol}$ (the higher heating value, HHV, corresponding to liquid water product; vapor-water lower heating value is $\Delta_r H^\circ_{\mathrm{LHV}} = +241.82\ \mathrm{kJ/mol}$). Dividing by $2 F = 192{,}970.7\ \mathrm{C/mol}$ defines three benchmark reference voltages:

$$
E_{\mathrm{rev}}^\circ = \frac{\Delta_r G^\circ}{2 F} = 1.229\ \mathrm{V}, \qquad E_{\mathrm{LHV}}^\circ = \frac{\Delta_r H^\circ_{\mathrm{LHV}}}{2 F} = 1.253\ \mathrm{V}, \qquad E_{\mathrm{th}}^\circ = \frac{\Delta_r H^\circ_{\mathrm{HHV}}}{2 F} = 1.481\ \mathrm{V}.
$$

At typical PEM operating temperatures ($333\text{–}353\ \mathrm{K}$, $60\text{–}80\ ^\circ\mathrm{C}$), positive $\Delta_r S > 0$ for liquid water splitting lowers $E_{\mathrm{rev}}$ slightly toward $1.18\text{–}1.20\ \mathrm{V}$ while $E_{\mathrm{th}}$ stays close to $1.48\ \mathrm{V}$. Whenever an electrolyzer runs above $E_{\mathrm{th}} = 1.481\ \mathrm{V}$, excess voltage $(V_{\mathrm{elec}} - E_{\mathrm{th}}) I$ turns directly into waste heat that must be removed by circulating deionized feed water.

## Derivation: PEM polarization curves, Faradaic hydrogen yield, and round-trip efficiency

### 1. Opposing signs of overpotentials in electrolyzers versus fuel cells

Both PEM electrolyzers and PEM fuel cells sandwich a hydrated perfluorosulfonic acid proton-conducting membrane (such as Nafion, area-specific ohmic resistance $R_{\mathrm{ASR}} = \delta_{\mathrm{mem}} / \kappa_{\mathrm{mem}}$ in $\Omega\cdot\mathrm{cm^2}$) between porous catalyst layers (typically $\mathrm{IrO_2}$ for OER / $\mathrm{Pt}$ for HER in electrolyzers; $\mathrm{Pt/C}$ for HOR and sluggish ORR in fuel cells). Because current drives the two devices in opposite directions relative to equilibrium, every irreversible overpotential **adds** to the required electrolyzer voltage and **subtracts** from the delivered fuel-cell voltage:

$$
V_{\mathrm{elec}}(i) = E_{\mathrm{rev}} + \eta_{\mathrm{act}}(i) + i R_{\mathrm{ASR}} + \eta_{\mathrm{conc}}(i),
$$

$$
V_{\mathrm{FC}}(i) = E_{\mathrm{rev}} - \eta_{\mathrm{act}}(i) - i R_{\mathrm{ASR}} - \eta_{\mathrm{conc}}(i).
$$

In both devices, oxygen electrochemistry (OER on the electrolyzer anode; ORR on the fuel-cell cathode) has an exchange current density orders of magnitude lower than hydrogen electrochemistry, so activation loss follows a Tafel law $\eta_{\mathrm{act}}(i) \approx b \log_{10}(i / i_0)$. At high current density ($i \gtrsim 1.5\text{–}2.0\ \mathrm{A/cm^2}$), oxygen gas bubbles blocking porous transport layers in an electrolyzer—or liquid water flooding the gas diffusion layer in a fuel cell—trigger sharp concentration overpotential $\eta_{\mathrm{conc}}(i)$.

### 2. Faradaic hydrogen production rate and specific energy consumption

Passing total DC current $I$ ($\mathrm{A}$) through one electrolyzer cell (or $N_{\mathrm{cell}} I$ total cell-amperes across a series stack) with Faradaic current efficiency $\eta_F$ (slightly below $1$ due to trace $\mathrm{H_2}$ crossover through thin membranes) produces molar and mass rates of hydrogen ($n = 2$, $M_{\mathrm{H_2}} = 2.01588\ \mathrm{g/mol} = 2.01588 \times 10^{-3}\ \mathrm{kg/mol}$):

$$
\dot{n}_{\mathrm{H_2}} = \frac{\eta_F \, I}{2 F}, \qquad \dot{m}_{\mathrm{H_2}} = \frac{\eta_F \, I \, M_{\mathrm{H_2}}}{2 F}.
$$

Dividing cell electrical power $P_{\mathrm{elec}} = I V_{\mathrm{elec}}$ ($\mathrm{W}$) by hydrogen mass rate $\dot{m}_{\mathrm{H_2}}$ ($\mathrm{kg/s}$) and converting joules to kilowatt-hours ($1\ \mathrm{kW\cdot h} = 3.6 \times 10^6\ \mathrm{J}$) gives the **specific electrical energy consumption** $e_{\mathrm{H_2}}$ ($\mathrm{kW\cdot h/kg\ H_2}$):

$$
e_{\mathrm{H_2}} = \frac{I V_{\mathrm{elec}}}{3.6 \times 10^6 \, \dot{m}_{\mathrm{H_2}}} = \frac{2 F \, V_{\mathrm{elec}}}{3.6 \times 10^6 \, \eta_F \, M_{\mathrm{H_2}}} = \frac{26.590 \, V_{\mathrm{elec}}}{\eta_F}\ \mathrm{kW\cdot h/kg\ H_2}.
$$

Check the fundamental thermodynamic floor at $V_{\mathrm{elec}} = E_{\mathrm{th}} = 1.481\ \mathrm{V}$ and $\eta_F = 1$: $e_{\mathrm{H_2,HHV}} = 26.590 \times 1.481 = 39.38\ \mathrm{kW\cdot h/kg\ H_2}$ (matching the exact combustion HHV of hydrogen, $141.8\ \mathrm{MJ/kg}$!). Consequently, the **HHV electrolyzer efficiency** simplifies directly to a voltage-ratio formula:

$$
\eta_{\mathrm{elec,HHV}} = \eta_F \frac{E_{\mathrm{th}}}{V_{\mathrm{elec}}} = \eta_F \frac{1.481\ \mathrm{V}}{V_{\mathrm{elec}}}.
$$

Symmetrically, a PEM fuel cell operating at cell voltage $V_{\mathrm{FC}}$ with fuel utilization $\eta_u$ achieves HHV electrical efficiency $\eta_{\mathrm{FC,HHV}} = \eta_u (V_{\mathrm{FC}} / 1.481\ \mathrm{V})$ (and LHV efficiency $\eta_u V_{\mathrm{FC}} / 1.253\ \mathrm{V}$).

### 3. Power-to-hydrogen-to-power round-trip efficiency

Chaining electrolysis, mechanical compression or storage balance-of-plant efficiency $\eta_{\mathrm{comp}}$ (typically $0.88\text{–}0.93$ for $30\text{–}350\ \mathrm{bar}$ compression), and fuel-cell reconversion gives the overall **power-to-gas-to-power (P2G2P) round-trip efficiency**:

$$
\eta_{\mathrm{P2G2P}} = \eta_{\mathrm{elec,HHV}} \, \eta_{\mathrm{comp}} \, \eta_{\mathrm{FC,HHV}} = \eta_F \, \eta_u \, \eta_{\mathrm{comp}} \frac{V_{\mathrm{FC}}}{V_{\mathrm{elec}}}.
$$

Because $V_{\mathrm{elec}} \approx 1.75\text{–}1.95\ \mathrm{V}$ while $V_{\mathrm{FC}} \approx 0.65\text{–}0.75\ \mathrm{V}$, the voltage ratio $V_{\mathrm{FC}} / V_{\mathrm{elec}}$ alone caps electrical round-trip efficiency near $35\text{–}42\%$ before inverter losses—roughly half that of LFP batteries! Hydrogen storage therefore makes engineering sense only when multi-day or seasonal energy duration makes low-cost tank storage decisive or when hydrogen is consumed directly as chemical feedstock or fuel without converting back to electricity.

## Fully worked example

Evaluate a synthetic PEM electrolyzer paired with a synthetic PEM fuel cell for long-duration laboratory backup studies.

1. **PEM electrolyzer polarization and HHV efficiency at $i = 1.00\ \mathrm{A/cm^2}$ (matching Lab 3 row `P3`):** Given $E_{\mathrm{rev}} = 1.230\ \mathrm{V}$, Tafel slope $b = 0.070\ \mathrm{V/dec}$, exchange current density $i_0 = 1.0 \times 10^{-5}\ \mathrm{A/cm^2}$, membrane area-specific resistance $R_{\mathrm{ASR}} = 0.180\ \Omega\cdot\mathrm{cm^2}$, negligible bubble loss at $1.00\ \mathrm{A/cm^2}$, and $\eta_F = 1.00$:
   - Activation overpotential: $\eta_{\mathrm{act}} = 0.070 \log_{10}(1.00 / 1.0 \times 10^{-5}) = 0.070(5.00) = 0.3500\ \mathrm{V}$.
   - Ohmic drop: $i R_{\mathrm{ASR}} = 1.00 \times 0.180 = 0.1800\ \mathrm{V}$.
   - Cell voltage: $V_{\mathrm{elec}} = 1.230 + 0.3500 + 0.1800 = 1.7600\ \mathrm{V}$.
   - Specific electrical energy and HHV efficiency:
     $$
     e_{\mathrm{H_2}} = 26.590 \times 1.7600 = 46.80\ \mathrm{kW\cdot h/kg\ H_2}, \qquad \eta_{\mathrm{elec,HHV}} = \frac{1.481}{1.7600} = 84.15\%.
     $$

2. **Stack hydrogen mass production rate:** For a $50\text{-cell}$ stack with active area $A_{\mathrm{cell}} = 200\ \mathrm{cm^2}$ running at $i = 1.00\ \mathrm{A/cm^2}$ ($I = 200.0\ \mathrm{A}$, stack DC power $P = 50 \times 200.0 \times 1.7600 = 17.60\ \mathrm{kW}$):
   $$
   \dot{m}_{\mathrm{H_2}} = \frac{50 \times 200.0 \times 2.01588 \times 10^{-3}}{2 \times 96{,}485.33} = 1.0447 \times 10^{-4}\ \mathrm{kg/s} = 0.3761\ \mathrm{kg/h}.
   $$
   Cross-check with specific energy: $17.60\ \mathrm{kW} / 0.3761\ \mathrm{kg/h} = 46.80\ \mathrm{kW\cdot h/kg\ H_2}$—exact consistency!

3. **PEM fuel cell reconversion and round-trip efficiency:** Suppose a synthetic PEMFC runs at $i = 0.80\ \mathrm{A/cm^2}$ with $E_{\mathrm{rev}} = 1.200\ \mathrm{V}$, $\eta_{\mathrm{act}} = 0.360\ \mathrm{V}$, $R_{\mathrm{ASR}} = 0.150\ \Omega\cdot\mathrm{cm^2}$, and $\eta_{\mathrm{conc}} = 0.020\ \mathrm{V}$ ($\eta_u = 1.00$):
   $$
   V_{\mathrm{FC}} = 1.200 - 0.360 - (0.80)(0.150) - 0.020 = 0.700\ \mathrm{V}, \qquad p_{\mathrm{FC}} = 0.80 \times 0.700 = 0.560\ \mathrm{W/cm^2}.
   $$
   Its HHV efficiency is $\eta_{\mathrm{FC,HHV}} = 0.700 / 1.481 = 47.27\%$. Including compression/storage efficiency $\eta_{\mathrm{comp}} = 0.90$, overall DC-to-DC round-trip efficiency is
   $$
   \eta_{\mathrm{P2G2P}} = 0.8415 \times 0.90 \times 0.4727 = 35.80\%.
   $$
   Every $100\ \mathrm{kW\cdot h}$ of surplus solar electricity entering this synthetic hydrogen loop returns $35.8\ \mathrm{kW\cdot h}$ of DC electricity—meaning $64.2\ \mathrm{kW\cdot h}$ is rejected as low-grade heat unless captured for building space heating.

## Regimes and model breakdown

Thin proton-exchange membranes reduce ohmic $R_{\mathrm{ASR}}$ at high current density yet increase diffusive $\mathrm{H_2}$ gas permeation into the anode oxygen stream, creating a dangerous lower-turndown operating floor (typically $10\text{–}20\%$ rated current) below which $\mathrm{H_2}$-in-$\mathrm{O_2}$ concentration approaches the $4\%$ flammability threshold unless catalytic recombiners are integrated! At high current density ($> 1.5\text{–}2.0\ \mathrm{A/cm^2}$), two-phase oxygen gas bubbles blanketing the porous titanium transport layer add nonlinear mass-transport overpotential that invalidates pure Tafel-plus-ohmic extrapolations (observed directly in Virtual Lab Table 3 row `P5`). Meanwhile, PEMFC membranes lose proton conductivity sharply if relative humidity drops, yet flood if liquid water blocks cathode gas channels. All PEM models in this lesson are strictly synthetic educational constructs and do not authorize hydrogen generation, pressurized gas storage, NFPA 2 compliance, or facility electrical interconnection.
