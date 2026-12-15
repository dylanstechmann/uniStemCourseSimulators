# Isothermal Titration Calorimetry (ITC) and Enthalpy–Entropy Thermodynamics

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Direct Thermodynamic Partitioning of Affinity

While SPR and biochemical competition assays measure affinity or rate constants, isothermal titration calorimetry (ITC) directly measures the heat absorbed or evolved during ligand binding without chemical tags or surface immobilization. For a single-site reversible equilibrium $M + L \rightleftharpoons ML$ at absolute temperature $T$ (with $R = 8.31446\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$), the standard Gibbs free energy of binding $\Delta G^\circ$ relates to the molar dissociation constant $K_D$ (referenced to $1\text{ M}$ standard state) via

$$\Delta G^\circ = R T \ln\!\left(\frac{K_D}{1\text{ M}}\right) = \Delta H^\circ - T\Delta S^\circ.$$

At $T = 298.15\text{ K}$ ($25\,^\circ\text{C}$), $RT = 2.4790\text{ kJ/mol}$ ($0.5925\text{ kcal/mol}$), so every $10$-fold improvement in $K_D$ lowers $\Delta G^\circ$ by $RT \ln(10) = 5.708\text{ kJ/mol}$ ($1.364\text{ kcal/mol}$). Integrating the differential power peaks across injection $j$ yields cumulative heat $Q$, which depends on cell volume $V_0$, macromolecule concentration $M_0$, total ligand concentration $L_0$, stoichiometry $n$, and binding enthalpy $\Delta H^\circ$:

$$Q = \frac{n M_0 \Delta H^\circ V_0}{2}\left[1 + \frac{L_0}{n M_0} + \frac{K_D}{n M_0} - \sqrt{\left(1 + \frac{L_0}{n M_0} + \frac{K_D}{n M_0}\right)^2 - \frac{4 L_0}{n M_0}}\right].$$

Fitting the derivative $dQ/dL_0$ across the titration isotherm simultaneously resolves stoichiometry $n$, binding enthalpy $\Delta H^\circ$, and $K_D$—and therefore $-T\Delta S^\circ = \Delta G^\circ - \Delta H^\circ$—in a single experiment.

## 2. The Wiseman $c$-Value Window and Displacement ITC

Resolving all three parameters ($n$, $\Delta H^\circ$, $K_D$) accurately from the sigmoid inflection slope requires designing the Wiseman parameter $c$ inside the optimal experimental window $10 \le c \le 500$ (acceptable $5 \le c \le 1000$):

$$c = \frac{n\,M_0}{K_D}.$$

When $c < 5$ (low-affinity fragment screening, e.g., $K_D = 100\text{ }\mu\text{M}$ with protein solubility capped at $M_0 = 50\text{ }\mu\text{M}$ so $c = 0.50$), the binding isotherm is too shallow to separate $n$ from $K_D$ without fixing stoichiometry independently. Conversely, when $c > 1000$ (tight picomolar or low-nanomolar inhibitors, e.g., $K_D = 0.50\text{ nM}$ and minimum calorimetric detection requiring $M_0 = 5.0\text{ }\mu\text{M}$ so $c = 10{,}000$), titration becomes a sharp step function whose steepness cannot resolve $K_D$. In that tight-binding regime, competition (displacement) ITC pre-incubates protein with a weak competitor $B$ ($K_{D,B}$) at concentration $[B]$, yielding an apparent dissociation constant

$$K_{D,\text{app}} = K_D\left(1 + \frac{[B]}{K_{D,B}}\right),$$

which shifts the effective $c_{\text{app}} = n M_0 / K_{D,\text{app}}$ back into the measurable $[10, 500]$ window.

## 3. Enthalpy–Entropy Compensation and Enthalpic Efficiency

During lead optimization, adding hydrophobic substituents often displaces ordered water molecules, producing a favorable entropic gain ($-T\Delta S^\circ < 0$) accompanied by poorer solubility and nonspecific off-target binding. Conversely, directional hydrogen bonds strengthen $\Delta H^\circ < 0$ while freezing conformational degrees of freedom ($-T\Delta S^\circ > 0$), illustrating enthalpy–entropy compensation where $\Delta \Delta H^\circ$ and $T\Delta \Delta S^\circ$ partially cancel, leaving $\Delta G^\circ$ modestly changed. Separating enthalpic contribution via enthalpic efficiency ($\text{EE} = -\Delta H^\circ / N_{\text{heavy}}$) and monitoring heat-capacity change $\Delta C_p^\circ = \partial \Delta H^\circ / \partial T$ identifies water-network reorganization versus genuine polar complementarity.

## 4. Worked Example: Synthetic ITC Titration and Displacement Design

A synthetic bromodomain ligand is titrated at $T = 298.15\text{ K}$ ($RT = 2.4790\text{ kJ/mol}$) with cell macromolecule concentration $M_0 = 20.0\text{ }\mu\text{M}$ and $n = 1.00$, yielding $K_D = 200\text{ nM}$ ($2.00 \times 10^{-7}\text{ M}$) and $\Delta H^\circ = -42.0\text{ kJ/mol}$:
1. **Wiseman parameter:**
   $$c = \frac{1.00 \times 20.0\text{ }\mu\text{M}}{0.200\text{ }\mu\text{M}} = 100,$$
   placed squarely inside the ideal $[10, 500]$ window.
2. **Gibbs free energy and entropic term:**
   $$\Delta G^\circ = 2.4790 \times \ln(2.00 \times 10^{-7}) = 2.4790 \times (-15.4249) = -38.24\text{ kJ/mol},$$
   $$-T\Delta S^\circ = \Delta G^\circ - \Delta H^\circ = -38.24 - (-42.00) = +3.76\text{ kJ/mol}.$$
   Binding is strongly enthalpy-driven, paying a small $+3.76\text{ kJ/mol}$ entropic penalty ($\Delta S^\circ = -12.61\text{ J/(mol}\cdot\text{K)}$).
3. **Displacement window design:** If an optimized analog reaches $K_D = 0.50\text{ nM}$ ($c = 40{,}000$ at $M_0 = 20\text{ }\mu\text{M}$), adding $[B] = 200\text{ }\mu\text{M}$ of a weak competitor with $K_{D,B} = 1.00\text{ }\mu\text{M}$ scales $K_{D,\text{app}} = 0.50\,(1 + 200) = 100.5\text{ nM}$, restoring $c_{\text{app}} = 199$.

## 5. Model Assumptions and Scope Boundaries

Observed ITC heat includes buffer protonation/deprotonation heats ($\Delta H_{\text{obs}} = \Delta H_{\text{bind}} + n_{H^+} \Delta H_{\text{ion}}$), heats of dilution, and DMSO cosolvent mismatch; multiple buffers with distinct ionization enthalpies must be tested to isolate intrinsic $\Delta H_{\text{bind}}$. Calorimetric constants apply to purified in-vitro buffers and provide no direct clinical efficacy or human dosing prediction.
