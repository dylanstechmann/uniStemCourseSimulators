# Redox Flow Batteries: Power–Energy Decoupling, Stoichiometric Pumping & Shunt Currents

## Learning aims

In enclosed lithium-ion cells, power and energy are rigidly locked together inside every jellyroll: doubling energy duration from four hours to eight hours forces an operator to buy twice as many cells, twice as many separators, and twice as much electrode area—even if peak power never changes. Redox flow batteries (RFBs) break that coupling by storing liquid electroactive electrolytes in external tanks and pumping them through a separate electrochemical reactor stack. This lesson examines the all-vanadium redox flow battery (VRFB), derives independent tank energy sizing and stack power equations, quantifies stoichiometric pumping losses against stack output, models the quadratic-to-cubic shunt-current leakage penalty in bipolar stacks, and compares RFB and Li-ion trade-offs across stationary storage durations.

## All-vanadium redox chemistry and power–energy decoupling

The most mature stationary flow chemistry uses four oxidation states of vanadium dissolved in aqueous sulfuric acid ($2\text{–}3\ \mathrm{M}\ \mathrm{H_2SO_4}$) on both sides of a proton-exchange membrane:

$$
\text{Positive (catholyte):}\quad \mathrm{VO_2^+} + 2\mathrm{H}^+ + \mathrm{e}^- \rightleftharpoons \mathrm{VO}^{2+} + \mathrm{H_2O}, \qquad E^\circ_+ = +1.00\ \mathrm{V},
$$

$$
\text{Negative (anolyte):}\quad \mathrm{V}^{3+} + \mathrm{e}^- \rightleftharpoons \mathrm{V}^{2+}, \qquad E^\circ_- = -0.26\ \mathrm{V}.
$$

Subtracting the anode potential from the cathode potential yields a standard open-circuit voltage $E^\circ = 1.26\ \mathrm{V}$ ($n = 1$), rising toward $1.40\text{–}1.50\ \mathrm{V}$ at high state of charge under concentrated proton activity. Using vanadium in both tanks solves the fatal cross-contamination problem of mixed-metal flow chemistries (such as iron-chromium): vanadium ions that diffuse across the separator still cause temporary self-discharge and capacity imbalance, yet never permanently poison the opposite electrolyte and can be periodically rebalanced chemically or electrochemically.

Architecturally, **power** scales strictly with the active membrane area $A_{\mathrm{cell}}$ and series cell count $N_{\mathrm{cell}}$ of the bipolar carbon-felt stack, whereas **energy** scales strictly with the external tank volume $V_{\mathrm{tank}}$ and dissolved vanadium molarity $c_V$:

$$
P_{\mathrm{stack}} = N_{\mathrm{cell}} \, A_{\mathrm{cell}} \, i \, \bar{V}_d, \qquad E_{\mathrm{tank}} = \frac{F \, c_V \, V_{\mathrm{tank}} \, \Delta\mathrm{SOC} \, \bar{V}_d}{3600},
$$

where $E_{\mathrm{tank}}$ is in $\mathrm{W\cdot h}$ when $V_{\mathrm{tank}}$ is the volume of **one** tank (catholyte or anolyte, in $\mathrm{L}$) and $c_V$ is in $\mathrm{mol/L}$, while total system electrolyte volume equals $2 V_{\mathrm{tank}}$. Because vanadium sulfate solubility caps $c_V$ near $1.5\text{–}2.0\ \mathrm{mol/L}$ to avoid $\mathrm{V_2O_5}$ precipitation above $313\ \mathrm{K}$, VRFB volumetric energy density sits near $20\text{–}25\ \mathrm{W\cdot h/L}$—far too heavy for vehicles, yet well suited to stationary yard installations needing $6\text{–}12\ \mathrm{hours}$ of long-duration storage and $> 15{,}000$ deep cycles with minimal solid-electrode degradation.

## Derivation: stoichiometric flow rate, pumping loss, and shunt-current scaling

### 1. Stoichiometric electrolyte flow rate and hydraulic pumping power

Inside a stack of $N_{\mathrm{cell}}$ cells connected electrically in series and hydraulically in parallel, every cell carries the full stack current $I = A_{\mathrm{cell}} i$. By Faraday's law, the minimum molar rate of active reactant ($\mathrm{VO_2^+}$ on the positive side, $\mathrm{V}^{2+}$ on the negative side) consumed across all $N_{\mathrm{cell}}$ cells during discharge is $N_{\mathrm{cell}} I / F$. Because reactant concentration at state of charge $\mathrm{SOC}$ equals $c_V \cdot \mathrm{SOC}$, starving the exit of the porous felt electrode would trigger severe concentration overpotential and side-reaction gas evolution. Operators therefore circulate electrolyte at a **stoichiometric excess factor** $\lambda > 1$ (typically $\lambda = 4\text{–}8$):

$$
\dot{V}_{\mathrm{side}} = \frac{\lambda \, N_{\mathrm{cell}} \, I}{F \, c_V \, \mathrm{SOC}_{\min}},
$$

giving volumetric flow rate per tank in $\mathrm{L/s}$ when $c_V$ is in $\mathrm{mol/L}$ (or $\mathrm{m^3/s}$ when $c_V$ is in $\mathrm{mol/m^3}$). Pushing flow $\dot{V}_{\mathrm{side}}$ across porous carbon felt and manifold channels of pressure drop $\Delta P$ using two pumps (one per tank) of mechanical-electrical efficiency $\eta_{\mathrm{pump}}$ consumes parasitic pumping power:

$$
P_{\mathrm{pump,tot}} = \frac{2 \, \Delta P \, \dot{V}_{\mathrm{side,m^3/s}}}{\eta_{\mathrm{pump}}}.
$$

Notice the tight design trade-off: raising $\lambda$ lowers concentration overpotential and boosts cell voltage $\bar{V}_d$, yet drives up $\dot{V}_{\mathrm{side}}$ and Darcy pressure drop ($\Delta P \propto \dot{V}_{\mathrm{side}}$ in laminar felt flow), causing pumping power to grow quadratically as $P_{\mathrm{pump}} \propto \lambda^2$! Variable-speed pumps track $\mathrm{SOC}$ continuously so $\dot{V}$ increases only near low $\mathrm{SOC}$ rather than wasting parasitic energy at full charge.

### 2. Bipolar-stack manifold shunt currents

To raise stack DC voltage without expensive external busbars, flow stacks connect cells in series through conductive bipolar plates while sharing common inlet and outlet electrolyte manifolds. Because sulfuric-acid vanadium electrolyte has high ionic conductivity ($\kappa \approx 20\text{–}40\ \mathrm{S/m}$), the shared manifolds form an unintended ionic short-circuit resistor network across the stack!

Model a stack of $N_{\mathrm{cell}}$ identical cells at cell voltage $V_{\mathrm{cell}}$ connected to low-resistance main manifolds through $N_{\mathrm{cell}}$ identical narrow feed channels (ports), each having ionic resistance $R_p = L_p / (\kappa A_p)$ (for length $L_p$ and cross-sectional area $A_p$). In the port-resistance-dominated limit ($R_p \gg R_{\mathrm{manifold}}$), the manifold sits at the stack midpoint potential $\frac{1}{2}(N_{\mathrm{cell}} + 1)V_{\mathrm{cell}}$, so cell $k \in \{1, \dots, N_{\mathrm{cell}}\}$ drives a leakage current $i_{\mathrm{sh},k} = \left(k - \frac{N_{\mathrm{cell}} + 1}{2}\right) V_{\mathrm{cell}} / R_p$ through its port! Summing the Joule dissipation $i_{\mathrm{sh},k}^2 R_p$ over all $N_{\mathrm{cell}}$ cells using the exact identity $\sum_{k=1}^N \left(k - \frac{N+1}{2}\right)^2 = \frac{N(N^2 - 1)}{12}$ yields the total stack shunt-power loss (for one manifold pair of effective port resistance $R_p$):

$$
P_{\mathrm{shunt}} = \sum_{k=1}^{N_{\mathrm{cell}}} \frac{\left(k - \dfrac{N_{\mathrm{cell}} + 1}{2}\right)^2 V_{\mathrm{cell}}^2}{R_p} = \frac{N_{\mathrm{cell}}\,(N_{\mathrm{cell}}^2 - 1)\,V_{\mathrm{cell}}^2}{12\,R_p}.
$$

Look closely at the **cubic** scaling $P_{\mathrm{shunt}} \propto N_{\mathrm{cell}}^3$! Because useful stack power scales only linearly with $N_{\mathrm{cell}}$, the *fractional* shunt loss $P_{\mathrm{shunt}} / P_{\mathrm{stack}}$ grows quadratically as $N_{\mathrm{cell}}^2$. Doubling stack cell count from $40$ to $80$ cells without redesigning the hydraulic feed ports quadruples the fractional shunt penalty—and even worse, shunt currents continue draining the stack continuously during idle standby unless electrolytes are drained from the stack! Engineers suppress shunt currents by making feed ports longer and narrower to raise $R_p = L_p / (\kappa A_p)$, directly colliding with Hagen-Poiseuille pumping pressure drop $\Delta P \propto L_p / A_p^2$ and creating the classic electro-hydraulic optimization optimum of flow-battery stack engineering.

## Crossover, rebalancing, and duration economics

Net RFB system efficiency multiplies cell Coulombic efficiency (reduced by vanadium crossover and shunt leakage), cell voltaic efficiency (lowered by membrane ohmic ASR and sluggish $\mathrm{V}^{2+}/\mathrm{V}^{3+}$ kinetics), hydraulic pumping factor $(1 - P_{\mathrm{pump}}/P_{\mathrm{stack}})$, and inverter efficiency $\eta_{\mathrm{inv}}^2$:

$$
\eta_{\mathrm{sys,AC}} = \eta_C \, \eta_V \, \eta_{\mathrm{pump,net}} \, \eta_{\mathrm{inv}}^2,
$$

landing typically around $62\text{–}72\%$ AC-to-AC—notably below LFP's $82\text{–}87\%$. Yet when storage duration stretches past $6\text{–}10\ \mathrm{hours}$, adding cheap polyethylene tank volume without scaling stack membranes lowers marginal energy CAPEX dramatically while delivering non-flammable aqueous operation and decoupled electrolyte recyclability.

## Fully worked example

Analyze a synthetic stationary VRFB module with $N_{\mathrm{cell}} = 40$ series cells, active cell area $A_{\mathrm{cell}} = 1000\ \mathrm{cm^2}$, operating current density $i = 0.100\ \mathrm{A/cm^2}$ ($I = 100.0\ \mathrm{A}$), average discharge voltage $\bar{V}_d = 1.30\ \mathrm{V}$, average charge voltage $\bar{V}_c = 1.52\ \mathrm{V}$, vanadium concentration $c_V = 1.60\ \mathrm{mol/L}$, tank volume $V_{\mathrm{tank}} = 5000\ \mathrm{L}$ per side ($10{,}000\ \mathrm{L}$ total), operating SOC window $\Delta\mathrm{SOC} = 0.80$ ($10\%\text{–}90\%$, evaluated for pumping at $\mathrm{SOC}_{\min} = 0.20$), stoichiometric factor $\lambda = 5.0$, total stack-plus-felt pressure drop $\Delta P = 80{,}000\ \mathrm{Pa}$, pump efficiency $\eta_{\mathrm{pump}} = 0.70$, and effective port shunt resistance $R_p = 800\ \Omega$ per cell at $V_{\mathrm{cell}} = 1.40\ \mathrm{V}$.

1. **Stack power and tank usable energy:**
   $$
   P_{\mathrm{stack}} = 40 \times 1000 \times 0.100 \times 1.30 = 5200\ \mathrm{W} = 5.20\ \mathrm{kW}.
   $$
   $$
   E_{\mathrm{tank}} = \frac{96{,}485.33 \times 1.60 \times 5000 \times 0.80 \times 1.30}{3600} = 222{,}988\ \mathrm{W\cdot h} = 222.99\ \mathrm{kW\cdot h}.
   $$
   Discharge duration at rated stack power is $222.99 / 5.20 = 42.9\ \mathrm{h}$, with total-electrolyte volumetric energy density $222{,}988 / 10{,}000 = 22.30\ \mathrm{W\cdot h/L}$.

2. **Stoichiometric flow rate and hydraulic pumping penalty:**
   $$
   \dot{V}_{\mathrm{side}} = \frac{5.0 \times 40 \times 100.0}{96{,}485.33 \times 1.60 \times 0.20} = 0.6478\ \mathrm{L/s} = 38.87\ \mathrm{L/min}\ \text{per tank}.
   $$
   Total dual-pump electrical draw is
   $$
   P_{\mathrm{pump,tot}} = \frac{2 \times 80{,}000 \times (6.4777 \times 10^{-4})}{0.70} = 148.06\ \mathrm{W},
   $$
   consuming $148.06 / 5200 = 2.85\%$ of gross stack discharge output.

3. **Bipolar shunt-current power loss and stack-height scaling:**
   $$
   P_{\mathrm{shunt}}(40\ \text{cells}) = \frac{40(40^2 - 1)(1.40)^2}{12 \times 800} = \frac{125{,}362}{9600} = 13.06\ \mathrm{W} \ (0.25\%\ \text{of stack power}).
   $$
   If a designer naively stacks $N_{\mathrm{cell}} = 80$ cells on the exact same $800\ \Omega$ feed ports, shunt loss jumps roughly $8\times$ to $P_{\mathrm{shunt}}(80) = 80(6399)(1.40)^2 / 9600 = 104.5\ \mathrm{W}$—a four-fold increase in fractional leakage ($1.00\%$).

## Regimes and model breakdown

Our lumped tank and shunt formulas idealize three real flow-battery phenomena. First, vanadium crossover includes diffusion, electro-osmotic drag, and hydraulic convection across ion-exchange membranes, causing asymmetric volume migration between tanks and side-reaction hydrogen evolution that gradually shifts mean oxidation state below $+3.5$. Second, port-dominated shunt resistance breaks down once main-manifold segment resistance $R_m$ becomes comparable to $R_p$, requiring a full ladder-network Kirchhoff circuit solver to predict peak end-cell shunt currents and localized carbon-electrode corrosion. Third, $\mathrm{VO_2^+}$ precipitates irreversibly as solid $\mathrm{V_2O_5}$ above roughly $313\ \mathrm{K}$ while $\mathrm{V}^{2+}/\mathrm{V}^{3+}$ crystallize below $283\ \mathrm{K}$, imposing a strict thermal window despite aqueous non-flammability. All VRFB numbers in this module are synthetic-original instructional models and do not constitute chemical-plant design, sulfuric-acid handling instructions, or commercial storage system certification.
