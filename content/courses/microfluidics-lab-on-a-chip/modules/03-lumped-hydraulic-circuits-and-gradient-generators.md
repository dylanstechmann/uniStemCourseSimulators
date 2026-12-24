# Lumped Hydraulic Circuit Equivalents, Flow-Splitting Networks & Serial Dilution Gradient Generators

## Learning aims

Because Stokes flow is linear, complex networks of interconnected microchannels obey exact analogs of Kirchhoff's circuit laws. Replacing tedious 3D Navier-Stokes simulations with lumped hydraulic resistor networks lets bioengineers design parallel assay arrays, balanced flow dividers, and stepped-concentration serial dilution gradient generators on paper before fabricating a single mold. This lesson develops series and parallel hydraulic resistance reduction, pressure-node Kirchhoff balances, ladder and Christmas-tree serial diluters, and fault diagnostics for partial channel blockages.

## The hydraulic-electrical analogy

Under steady, rigid-wall, Newtonian creeping flow ($Re \ll 1$), each prismatic microchannel segment $i$ links the pressure drop $\Delta P_i = P_{\mathrm{in},i} - P_{\mathrm{out},i}$ to its volumetric flow rate $Q_i$ through Ohm's hydraulic law $\Delta P_i = R_{h,i} Q_i$. The correspondence with DC electrical circuits is exact:

- **Pressure** $P$ ($\mathrm{Pa}$) $\leftrightarrow$ electric potential $V$ ($\mathrm{V}$).
- **Volumetric flow rate** $Q$ ($\mathrm{m^3/s}$ or $\mu\mathrm{L/min}$) $\leftrightarrow$ electric current $I$ ($\mathrm{A}$).
- **Hydraulic resistance** $R_h$ ($\mathrm{Pa\cdot s/m^3}$) $\leftrightarrow$ electrical resistance $R$ ($\Omega$).
- **Hydraulic compliance** $C_h = dV/dP$ ($\mathrm{m^3/Pa}$) $\leftrightarrow$ capacitance $C$ ($\mathrm{F}$).
- **Pressure-controlled reservoir** $\leftrightarrow$ ideal voltage source; **positive-displacement syringe pump** $\leftrightarrow$ ideal current source.

Two conservation laws govern every network:
1. **Mass conservation at every junction (Kirchhoff's Current Law):** for incompressible flow with rigid walls,
   $$
   \sum_{k \in \text{node}} Q_k = 0.
   $$
2. **Single-valued pressure around every closed loop (Kirchhoff's Voltage Law):**
   $$
   \sum_{k \in \text{loop}} \Delta P_k = 0.
   $$

## Derivation: series/parallel reduction, flow dividers, and ladder diluters

### 1. Series and parallel resistance combinations

For $N$ channel segments connected end-to-end with no side branches, mass conservation enforces identical flow $Q$ through every segment while pressure drops add:

$$
\Delta P_{\mathrm{tot}} = \sum_{i=1}^{N} \Delta P_i = Q \sum_{i=1}^{N} R_{h,i} \implies R_{h,\mathrm{series}} = \sum_{i=1}^{N} R_{h,i}.
$$

For $N$ branches sharing common inlet pressure $P_{\mathrm{in}}$ and common outlet pressure $P_{\mathrm{out}}$, every branch experiences the same pressure drop $\Delta P$ while branch flows add:

$$
Q_{\mathrm{tot}} = \sum_{i=1}^{N} Q_i = \Delta P \sum_{i=1}^{N} \frac{1}{R_{h,i}} \implies \frac{1}{R_{h,\mathrm{parallel}}} = \sum_{i=1}^{N} \frac{1}{R_{h,i}}.
$$

For two parallel channels $R_1$ and $R_2$ fed by total flow $Q_{\mathrm{tot}}$, the **hydraulic flow divider** equations are

$$
Q_1 = Q_{\mathrm{tot}} \frac{R_2}{R_1 + R_2}, \qquad Q_2 = Q_{\mathrm{tot}} \frac{R_1}{R_1 + R_2}.
$$

Notice that flow divides *inversely* with resistance: the wider or shorter branch carries the larger flow. If a branch of height $h$ narrows accidentally by $20\%$ (to $0.8h$), its resistance jumps by $0.8^{-3} = 1.953\times$, diverting flow away from that branch into parallel neighbors.

### 2. Laminar mixing nodes and Christmas-tree serial diluters

A classic microfluidic gradient generator (Jeon-type Christmas-tree network) combines two inlet streams—buffer at concentration $c_0 = 0$ and stock reagent at concentration $c_{\max}$—through successive tiers of serpentine mixing channels connected by splitting junctions. Assuming equal volumetric flow rates in every branch of a tier and complete diffusive homogenization within each serpentine resistor, mass conservation at any merging node with incoming flow rates $Q_A, Q_B$ and concentrations $c_A, c_B$ gives the flow-weighted mixed concentration:

$$
c_{\mathrm{mix}} = \frac{Q_A c_A + Q_B c_B}{Q_A + Q_B}.
$$

In a symmetric 2-inlet branching tree, Tier 1 has 2 streams ($0, c_{\max}$). Tier 2 splits each stream equally and merges the center halves, producing 3 streams with concentrations $(0, \tfrac{1}{2}c_{\max}, c_{\max})$. Tier $k$ generates $k + 1$ equally spaced concentrations $c_j = \frac{j}{k} c_{\max}$ for $j = 0, 1, \dots, k$, provided all parallel serpentine channels within each tier are balanced to equal hydraulic resistance and exit into an identical downstream pressure manifold.

### 3. Logarithmic (geometric) ladder serial diluter

Dose-response bioassays often require geometric dilutions ($1, 1/2, 1/4, 1/8, \dots$ or $10$-fold steps) rather than linear gradients. A resistive ladder injects stock solution at $Q_s$ and diluent buffer at $Q_b$ into Stage 1, producing concentration $c_1 = c_0 \frac{Q_s}{Q_s + Q_b}$. A side tap withdraws an assay fraction $Q_{\mathrm{out}}$, while the remaining branch carries $Q_s$ forward into Stage 2 to meet another equal buffer stream $Q_b$. By matching the hydraulic resistance of each side-tap outlet channel to the equivalent downstream ladder impedance, every stage maintains the exact dilution ratio

$$
\phi = \frac{Q_s}{Q_s + Q_b}, \qquad c_n = c_0 \phi^n.
$$

If $\phi = 1/3$ (achieved when $Q_b = 2 Q_s$), four cascaded stages span concentrations $c_0/3, c_0/9, c_0/27, c_0/81$ across a compact chip footprint using only two syringe pumps.

## Fully worked example

Consider a synthetic parallel assay manifold fed by a single pressure source $\Delta P = 3000\ \mathrm{Pa}$ through a shared inlet trunk resistor $R_{\mathrm{trunk}} = 50.0\ \mathrm{Pa\cdot min/\mu L}$ feeding two parallel cell-culture branches: Branch 1 has $R_1 = 200.0\ \mathrm{Pa\cdot min/\mu L}$ and Branch 2 has $R_2 = 300.0\ \mathrm{Pa\cdot min/\mu L}$, both venting to atmospheric pressure ($P_{\mathrm{out}} = 0$).

1. **Equivalent parallel and total resistance:**
   $$
   R_{\mathrm{par}} = \frac{R_1 R_2}{R_1 + R_2} = \frac{200.0 \times 300.0}{200.0 + 300.0} = 120.0\ \mathrm{Pa\cdot min/\mu L}.
   $$
   Adding the series trunk resistor gives
   $$
   R_{\mathrm{tot}} = R_{\mathrm{trunk}} + R_{\mathrm{par}} = 50.0 + 120.0 = 170.0\ \mathrm{Pa\cdot min/\mu L}.
   $$

2. **Total flow rate, node pressure, and branch flows:**
   $$
   Q_{\mathrm{tot}} = \frac{\Delta P}{R_{\mathrm{tot}}} = \frac{3000}{170.0} = 17.647\ \mu\mathrm{L/min}.
   $$
   The junction pressure downstream of the trunk is
   $$
   P_{\mathrm{node}} = \Delta P - Q_{\mathrm{tot}} R_{\mathrm{trunk}} = 3000 - 17.647 \times 50.0 = 2117.65\ \mathrm{Pa}.
   $$
   Therefore the branch flow rates are
   $$
   Q_1 = \frac{2117.65}{200.0} = 10.588\ \mu\mathrm{L/min}, \qquad Q_2 = \frac{2117.65}{300.0} = 7.059\ \mu\mathrm{L/min}.
   $$
   Check: $Q_1 + Q_2 = 17.647\ \mu\mathrm{L/min}$ and $Q_1 / Q_2 = 300/200 = 1.500$.

3. **Blockage fault diagnostic:** Suppose a bubble partially blocks Branch 2, doubling its resistance to $R_2' = 600.0\ \mathrm{Pa\cdot min/\mu L}$ under the same fixed inlet pressure $\Delta P = 3000\ \mathrm{Pa}$. Now $R_{\mathrm{par}}' = (200 \times 600)/800 = 150.0\ \mathrm{Pa\cdot min/\mu L}$, $R_{\mathrm{tot}}' = 200.0\ \mathrm{Pa\cdot min/\mu L}$, $Q_{\mathrm{tot}}' = 15.0\ \mu\mathrm{L/min}$, and $P_{\mathrm{node}}' = 3000 - 15.0(50.0) = 2250\ \mathrm{Pa}$. Branch 1 flow *increases* from $10.59$ to $11.25\ \mu\mathrm{L/min}$ ($+6.3\%$), while Branch 2 drops from $7.06$ to $3.75\ \mu\mathrm{L/min}$ ($-46.9\%$). Designing a very low-resistance trunk ($R_{\mathrm{trunk}} \ll R_{\mathrm{par}}$) under constant-pressure drive decouples parallel channels so a clog in one lane does not perturb neighboring lanes—whereas constant-flow syringe drive forces all diverted flow into the remaining open lanes!

## Regimes and model breakdown

Lumped resistor circuits ignore minor junction losses (bend and bifurcation pressure drops), inertial jetting at $Re \gtrsim 10$, hydraulic compliance transients during startup, and concentration-dependent viscosity changes (for example, mixing viscous glycerol stocks with dilute aqueous buffer alters $R_h$ along the diluter tree, skewing the flow-splitting ratios!). In gradient generators, lumped node concentration formulas assume complete diffusive equilibration inside each mixing resistor ($L_{\mathrm{serp}} \ge L_{\mathrm{mix}}$); if flow rate is pushed too high, incomplete mixing blurs the stepped concentration profile. All network examples here are synthetic teaching models and not certified clinical fluid-delivery or GMP formulation circuits.
