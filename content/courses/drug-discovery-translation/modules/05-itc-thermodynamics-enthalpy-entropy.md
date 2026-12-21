# Isothermal Titration Calorimetry (ITC) and Enthalpy–Entropy Thermodynamics

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Direct Thermodynamic Partitioning of Affinity

While SPR and biochemical competition assays measure association/dissociation kinetics or potency shifts, isothermal titration calorimetry (ITC) directly measures the thermal power needed to keep a sample cell isothermal with a reference cell during sequential ligand injections—requiring neither fluorescent labels nor surface immobilization. For a reversible single-site binding equilibrium $M + L \rightleftharpoons ML$ at absolute temperature $T$ (with gas constant $R = 8.31446\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$), the standard Gibbs free energy of binding $\Delta G^\circ$ links directly to the molar dissociation constant $K_D$ (referenced to the $1\text{ M}$ standard state) and partitions into enthalpic and entropic components:

$$\Delta G^\circ = R T \ln\!\left(\frac{K_D}{1\text{ M}}\right) = \Delta H^\circ - T\Delta S^\circ.$$

At standard temperature $T = 298.15\text{ K}$ ($25\,^\circ\text{C}$), $RT = 2.4790\text{ kJ/mol}$ ($0.5925\text{ kcal/mol}$), so every $10$-fold tighter $K_D$ lowers $\Delta G^\circ$ by $RT \ln(10) = 5.708\text{ kJ/mol}$ ($1.364\text{ kcal/mol}$). Integrating the differential power peak of each injection yields cumulative heat $Q(L_0)$ as a function of total ligand concentration $L_0$, macromolecule concentration $M_0$, stoichiometry $n$ (binding sites per macromolecule), active cell volume $V_0$, and binding enthalpy $\Delta H^\circ$. Fitting the differential binding isotherm $dQ/dL_0$ simultaneously resolves $n$, $\Delta H^\circ$, and $K_D$—and thereby $-T\Delta S^\circ = \Delta G^\circ - \Delta H^\circ$—in a single in-solution experiment.

## 2. First-Principles Derivation: Exact Wiseman Isotherm, Inflection Sensitivity, Displacement ITC, and Buffer Linkage

### 2.1 Mass-Balance Derivation of Cumulative Heat $Q$ and the Wiseman $c$-Value Window

Let $[M]_{\text{free}}$ be the concentration of unoccupied macromolecule binding sites, $[L]_{\text{free}}$ the free ligand concentration, and $[ML]$ the bound complex concentration inside cell volume $V_0$. Site conservation, ligand conservation, and mass-action equilibrium give three coupled equations:

$$n M_0 = [M]_{\text{free}} + [ML], \qquad L_0 = [L]_{\text{free}} + [ML], \qquad K_D = \frac{[M]_{\text{free}}\,[L]_{\text{free}}}{[ML]}.$$

Define fractional site occupancy $\theta = [ML] / (n M_0) \in [0, 1)$, the dimensionless molar ratio $X_R = L_0 / (n M_0)$, and the dimensionless **Wiseman parameter**

$$c = \frac{n\,M_0}{K_D}.$$

Substituting $[M]_{\text{free}} = n M_0 (1 - \theta)$ and $[L]_{\text{free}} = n M_0 (X_R - \theta)$ into $K_D\,[ML] = [M]_{\text{free}}\,[L]_{\text{free}}$ and dividing through by $(n M_0)^2$ produces the dimensionless quadratic equation in $\theta$:

$$\frac{\theta}{c} = (1 - \theta)(X_R - \theta) \implies \theta^2 - \left(1 + X_R + \frac{1}{c}\right)\theta + X_R = 0.$$

Because $\theta$ must remain bounded inside $[0, 1]$ (vanishing at $X_R = 0$), the physical root takes the minus sign:

$$\theta(X_R; c) = \frac{1}{2}\left[1 + X_R + \frac{1}{c} - \sqrt{\left(1 + X_R + \frac{1}{c}\right)^2 - 4 X_R}\right].$$

Since each mole of complex formed in volume $V_0$ releases or absorbs heat $\Delta H^\circ$, cumulative heat is $Q = n M_0 V_0 \Delta H^\circ\,\theta$, yielding the exact ITC cumulative-heat equation:

$$Q = \frac{n M_0 \Delta H^\circ V_0}{2}\left[1 + \frac{L_0}{n M_0} + \frac{K_D}{n M_0} - \sqrt{\left(1 + \frac{L_0}{n M_0} + \frac{K_D}{n M_0}\right)^2 - \frac{4 L_0}{n M_0}}\right].$$

Now differentiate $\theta(X_R; c)$ with respect to the molar ratio $X_R$ to obtain the normalized differential heat peak height per mole of injected ligand, $\tilde{q}(X_R) = \frac{d\theta}{dX_R}$:

$$\tilde{q}(X_R) = \frac{d\theta}{dX_R} = \frac{1}{2}\left[1 - \frac{X_R - 1 + 1/c}{\sqrt{(X_R + 1 + 1/c)^2 - 4 X_R}}\right].$$

Evaluating the initial height $\tilde{q}(0)$ and the steepness at the equivalence point $X_R = 1$ proves quantitatively why the Wiseman window $10 \le c \le 500$ (acceptable $5 \le c \le 1{,}000$) is essential:
- At $X_R = 0$, $\tilde{q}(0) = \frac{c}{1 + c}$. When $c \ll 1$ (e.g., $c = 0.50$), even the very first injection captures only $\frac{0.50}{1.50} = 33\%$ of $\Delta H^\circ$, producing a featureless hyperbolic decay where $n$, $\Delta H^\circ$, and $K_D$ become strongly collinear unless $n$ is fixed independently.
- At $X_R = 1$, $(X_R + 1 + 1/c)^2 - 4 X_R = \frac{4}{c} + \frac{1}{c^2}$, so the slope of the differential isotherm at equivalence scales as
  $$\left.\frac{d\tilde{q}}{dX_R}\right|_{X_R = 1} = -\frac{c^{3/2}}{2\,(4c + 1)^{1/2}} \approx -\frac{\sqrt{c}}{4} \quad (\text{for } c \gg 1).$$
  When $c > 1{,}000$ (tight picomolar or sub-nanomolar leads where cell concentration $M_0$ cannot be lowered below calorimetric noise floors of $\sim 5\text{ }\mu\text{M}$), the transition compresses into a sharp step function: stoichiometry $n$ and enthalpy $\Delta H^\circ$ remain accurate, but $K_D$ loses all curvature identifiability.

### 2.2 Displacement (Competition) ITC: Apparent Affinity AND Apparent Enthalpy

When direct titration hits $c > 1{,}000$, pre-incubating the macromolecule with an excess of a well-characterized weak competitive ligand $B$ (dissociation constant $K_{D,B}$, binding enthalpy $\Delta H_B^\circ$) at free concentration $[B] \gg K_{D,B}$ shifts both the apparent affinity and the measured heat of high-affinity ligand $A$. By coupled equilibria $M + A \rightleftharpoons MA$ and $M + B \rightleftharpoons MB$, total sites not bound to $A$ satisfy $[M]_{\text{free}} + [MB] = [M]_{\text{free}}\left(1 + \frac{[B]}{K_{D,B}}\right)$. Therefore the effective dissociation constant of $A$ scales linearly with competitor occupancy:

$$K_{D,\text{app}} = K_D\left(1 + \frac{[B]}{K_{D,B}}\right), \qquad c_{\text{app}} = \frac{n M_0}{K_{D,\text{app}}}.$$

Crucially, binding one mole of $A$ must simultaneously displace the fraction $f_B = \frac{[B]/K_{D,B}}{1 + [B]/K_{D,B}}$ of sites occupied by $B$. By Hess's law of enthalpy additivity, the net measured enthalpy of displacement is

$$\Delta H_{\text{app}}^\circ = \Delta H_A^\circ - \Delta H_B^\circ\left(\frac{[B]/K_{D,B}}{1 + [B]/K_{D,B}}\right).$$

Choosing competitor $B$ with a distinct (or opposite-sign) $\Delta H_B^\circ$ relative to $\Delta H_A^\circ$ prevents the displacement heat signal $\Delta H_{\text{app}}^\circ$ from canceling near zero!

### 2.3 Buffer-Protonation Linkage, Heat Capacity $\Delta C_p^\circ$, and Enthalpic Efficiency

Whenever ligand binding shifts the $\text{p}K_a$ of an ionizable active-site side chain (such as histidine or aspartate) or ligand functional group, net protons $n_{H^+}$ are exchanged between the complex and buffer molecules ($n_{H^+} > 0$ denotes proton uptake by the complex, released from buffer). Because buffer ionization itself absorbs or releases $\Delta H_{\text{ion}}$, the calorimetrically observed enthalpy is a linear superposition:

$$\Delta H_{\text{obs}} = \Delta H_{\text{bind}} + n_{H^+}\,\Delta H_{\text{ion}}.$$

Repeating the identical titration at the same pH in two or three buffers with widely separated ionization enthalpies—for example phosphate ($\Delta H_{\text{ion}} \approx +3.6\text{ to }+5.1\text{ kJ/mol}$), HEPES ($\approx +20.4\text{ kJ/mol}$), and Tris ($\approx +47.5\text{ kJ/mol}$)—recovers $n_{H^+}$ as the slope and the intrinsic buffer-independent enthalpy $\Delta H_{\text{bind}}$ as the intercept at $\Delta H_{\text{ion}} = 0$.

Furthermore, measuring $\Delta H^\circ(T)$ across temperatures yields the binding heat-capacity change $\Delta C_p^\circ = \left(\frac{\partial \Delta H^\circ}{\partial T}\right)_P$, which governs both enthalpy and entropy temperature shifts via Kirchhoff's laws:

$$\Delta H^\circ(T) = \Delta H^\circ(T_0) + \Delta C_p^\circ\,(T - T_0), \qquad \Delta S^\circ(T) = \Delta S^\circ(T_0) + \Delta C_p^\circ \ln\!\left(\frac{T}{T_0}\right).$$

Large negative $\Delta C_p^\circ$ ($-1.0\text{ to }-3.0\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$) reflects substantial burial of apolar solvent-accessible surface area (hydrophobic desolvation), whereas enthalpic efficiency ($\text{EE} = -\Delta H^\circ / N_{\text{heavy}}$) tracks directional polar bond quality per heavy atom.

## 3. Quantitative Scaling and Regime Comparison

The table below contrasts ITC regimes across Wiseman $c$-values and thermodynamic driving signatures (at $T = 298.15\text{ K}$, $n = 1.00$, $M_0 = 20.0\text{ }\mu\text{M}$).

| ITC experimental / thermodynamic regime | $K_D$ (or $K_{D,\text{app}}$) | Wiseman $c$ | Initial peak $\tilde{q}(0) = c/(1+c)$ | $\Delta G^\circ$ ($\text{kJ/mol}$) | Parameters reliably resolved | Primary optimization / design remedy |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Weak fragment (low-$c$ hyperbolic) | $40.0\text{ }\mu\text{M}$ | $0.50$ | $0.333$ | $-25.10$ | $K_D$ only if $n$ fixed independently | Fix $n = 1$ (orthogonal NMR/X-ray) or raise $M_0$ |
| Lower-bound sigmoid | $2.00\text{ }\mu\text{M}$ | $10.0$ | $0.909$ | $-32.53$ | $n, \Delta H^\circ, K_D$ jointly | Ideal lower boundary for full 3-parameter fit |
| Optimal direct titration (worked example) | $200\text{ nM}$ | $100$ | $0.990$ | $-38.24$ | $n, \Delta H^\circ, K_D$ with high precision | Direct global fit; verify buffer protonation |
| High-$c$ tight binder (step function) | $0.50\text{ nM}$ | $40{,}000$ | $1.000$ | $-53.09$ | $n$ and $\Delta H^\circ$ only ($K_D$ degenerate) | Pre-incubate weak competitor $B$ (displacement ITC) |
| Displacement-rescued tight binder | $100.5\text{ nM}$ (app) | $199$ (app) | $0.995$ | $-53.09$ (true) | Full recovery of true $K_D$ and $\Delta H_A^\circ$ | Ensure $|\Delta H_A^\circ - f_B \Delta H_B^\circ| \ge 8\text{ kJ/mol}$ |

## 4. Worked Example: Synthetic ITC Titration and Displacement Design

A synthetic bromodomain ligand is titrated at $T = 298.15\text{ K}$ ($R = 8.31446 \times 10^{-3}\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$, so exact $RT = 2.47896\text{ kJ/mol} \approx 2.4790\text{ kJ/mol}$) with cell macromolecule concentration $M_0 = 20.0\text{ }\mu\text{M}$ and $n = 1.00$, yielding $K_D = 200\text{ nM}$ ($2.00 \times 10^{-7}\text{ M}$) and $\Delta H^\circ = -42.0\text{ kJ/mol}$:
1. **Wiseman parameter:**
   $$c = \frac{1.00 \times 20.0\text{ }\mu\text{M}}{0.200\text{ }\mu\text{M}} = 100,$$
   placed squarely inside the ideal $[10, 500]$ window (initial normalized heat fraction $\tilde{q}(0) = 100/101 = 0.990$).
2. **Gibbs free energy and entropic partitioning:**
   $$\Delta G^\circ = 2.47896 \times \ln(2.00 \times 10^{-7}) = 2.47896 \times (-15.42495) = -38.238\text{ kJ/mol} \approx -38.24\text{ kJ/mol},$$
   $$-T\Delta S^\circ = \Delta G^\circ - \Delta H^\circ = -38.238 - (-42.00) = +3.762\text{ kJ/mol} \approx +3.76\text{ kJ/mol}.$$
   Binding is strongly enthalpy-driven, paying a modest $+3.76\text{ kJ/mol}$ entropic penalty. Dividing unrounded $-3{,}762.2\text{ J/mol}$ by $298.15\text{ K}$ yields $\Delta S^\circ = -12.62\text{ J/(mol}\cdot\text{K)}$ (note that dividing the already-rounded $-3{,}760\text{ J/mol}$ yields $-12.61\text{ J/(mol}\cdot\text{K)}$, reconciling the $0.01$ rounding difference from v0.1.0).
3. **Displacement window design:** If an optimized analog reaches $K_D = 0.50\text{ nM}$ ($c = 40{,}000$ at $M_0 = 20.0\text{ }\mu\text{M}$), pre-incubating with $[B] = 200\text{ }\mu\text{M}$ of a weak competitor having $K_{D,B} = 1.00\text{ }\mu\text{M}$ ($[B]/K_{D,B} = 200$) scales apparent affinity to
   $$K_{D,\text{app}} = 0.50\,(1 + 200) = 100.5\text{ nM}, \qquad c_{\text{app}} = \frac{20{,}000\text{ nM}}{100.5\text{ nM}} = 199.0,$$
   restoring full sigmoid curvature. If the tight binder has $\Delta H_A^\circ = -48.0\text{ kJ/mol}$ and competitor $B$ has $\Delta H_B^\circ = -20.0\text{ kJ/mol}$ ($f_B = 200/201 = 0.995$), the measurable displacement enthalpy is $\Delta H_{\text{app}}^\circ = -48.0 - (-20.0)(0.995) = -28.1\text{ kJ/mol}$, ample for clean calorimetric signal-to-noise.

## 5. Model Breakdown and Experimental Confounders

1. **Statistical error correlation in enthalpy–entropy compensation plots:** Plotting $\Delta H^\circ$ against $T\Delta S^\circ$ across a congeneric chemical series often produces strikingly high $R^2 > 0.90$ even when no physical compensation exists! Why? Because $T\Delta S^\circ$ is not measured independently—it is computed as $\Delta H^\circ - \Delta G^\circ$. Any experimental error $\delta H$ in $\Delta H^\circ$ (such as inaccurate ligand concentration or unmodeled dilution heat) enters BOTH axes identically, generating an artificial slope-$1$ straight line whenever the series spans a narrow range in $\Delta G^\circ$. True thermodynamic compensation must instead be verified by comparing $\Delta H^\circ$ against $\Delta G^\circ$ directly.
2. **Buffer-ionization bias masquerading as intrinsic enthalpy:** Measuring a proton-linked binding event ($n_{H^+} = +0.5$) exclusively in Tris ($\Delta H_{\text{ion}} = +47.5\text{ kJ/mol}$) adds $+23.8\text{ kJ/mol}$ of endothermic buffer heat, making an intrinsically enthalpy-driven ligand appear artificially entropy-driven!
3. **Active macromolecule concentration error:** If $20\%$ of purified protein in the cell is misfolded or inactive, fitted stoichiometry shifts from $n = 1.00$ to $n_{\text{app}} = 0.80$; if instead syringe ligand concentration is underestimated by $20\%$ (e.g., hygroscopic salt weight or DMSO precipitation), both $n_{\text{app}}$ and $\Delta H_{\text{app}}^\circ$ scale inversely in error.
4. **Slow kinetics and DMSO mismatch heats:** When $k_{\text{off}}$ or conformational rearrangement is slower than injection spacing ($2\text{–}3\text{ min}$), thermal peaks broaden and tail into subsequent injections; even a $0.1\%$ DMSO mismatch between syringe and cell generates enormous exothermic mixing spikes that swamp low-micromolar binding heats.

## 6. Model Assumptions and Scope Boundaries

The Wiseman single-site model assumes chemically pure monovalent species, rapid equilibration within each injection interval, matched cosolvent composition, and accurately quantified active concentrations. Observed ITC heats include buffer-protonation linkage and dilution blanks unless explicitly corrected across multiple buffers. Calorimetric parameters characterize simplified purified in-vitro buffers only and provide no clinical trial, regulatory submission, prescribing, medical-advice, commercialization, or human dosing prediction.
