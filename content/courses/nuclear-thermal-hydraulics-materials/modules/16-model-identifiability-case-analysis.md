# Case Analysis: Model Discrimination and Parameter Identifiability

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Scalar Degeneracy in Drift-Flux, Void Swelling, and Fuel Conduction

Matching a single scalar observation rarely identifies underlying mechanistic parameters uniquely:
- **Drift-flux $(C_0, V_{gj})$ degeneracy:** At one fixed total volumetric flux $j$, the Zuber–Findlay relation $\langle \alpha \rangle = \langle j_g \rangle / (C_0 j + V_{gj})$ constrains only the linear combination $C_0 j + V_{gj}$. An elevated distribution factor $C_0$ paired with small drift $V_{gj}$ can predict the exact same $\langle \alpha \rangle$ as a lower $C_0$ paired with large $V_{gj}$ at a single flow condition.
- **Void swelling $(S_0, \text{dpa}_0)$ degeneracy:** Observing one cumulative swelling value $\Delta V / V_0$ at a single dose $\text{dpa}_1 > \text{dpa}_0$ fixes only the product $S_0(\text{dpa}_1 - \text{dpa}_0)$, leaving incubation threshold $\text{dpa}_0$ and steady-state slope $S_0$ confounded.
- **Fuel conductivity $(f_p, h_g)$ degeneracy:** At a single linear heat rate $q'$, centerline temperature $T_{cl}$ depends on both gap conductance $h_g$ (which sets pellet surface $T_s$) and fuel porosity factor $f_p$ (which amplifies the exponential conductivity integral).

## 2. Orthogonal Perturbations That Break Degeneracy

To separate confounded parameter pairs mathematically:
1. **Sweep total superficial velocity $j$** across low and high flow rates: plotting $\langle j_g \rangle / \langle \alpha \rangle$ versus $j$ yields slope $C_0$ and intercept $V_{gj}$.
2. **Sample swelling at multiple cumulative doses** $(\text{dpa}_1, \text{dpa}_2)$ above incubation: slope $(\Delta S / \Delta \text{dpa})$ isolates $S_0$ and horizontal intercept yields $\text{dpa}_0$.
3. **Vary linear heat rate $q'$ and coolant temperature** independently, or inspect pellet microstructure radii to separate linear gap drop $q'/(2\pi R_f h_g)$ from exponential fuel integral scaling.

## 3. Worked Example: Synthetic Drift-Flux Model Discrimination (`DF1` vs. `DF2`)

Consider two competing Zuber–Findlay models at fixed superficial vapor fraction $j_g / j = 0.720$:
- Model `DF1`: $C_0 = 1.05$, $V_{gj} = 0.45\text{ m/s}$.
- Model `DF2`: $C_0 = 1.25$, $V_{gj} = 0.10\text{ m/s}$.

At low mixture flux $j = 1.75\text{ m/s}$ ($j_g = 1.260\text{ m/s}$), **both** models satisfy $C_0 j + V_{gj} = 2.2875\text{ m/s}$ and predict identical void fraction $\langle \alpha \rangle = 1.260 / 2.2875 = 0.55082$! However, raising total flux to $j = 4.00\text{ m/s}$ ($j_g = 2.880\text{ m/s}$):
- `DF1`: $C_0 j + V_{gj} = 4.650\text{ m/s} \implies \alpha_1 = 2.880 / 4.650 = 0.61935$.
- `DF2`: $C_0 j + V_{gj} = 5.100\text{ m/s} \implies \alpha_2 = 2.880 / 5.100 = 0.56471$.
The two models separate cleanly by $|\alpha_1 - \alpha_2| = 0.05465$ ($5.47$ percentage points in void fraction).

## 4. Assumptions and Boundaries

Mathematical parameter identifiability across synthetic curves is strictly an analytical modeling diagnostic; it does not establish physical facility calibration, NRC regulatory qualification, operational scram procedures, or human radiation protection limits.
