# Target–Ligand Binding Thermodynamics: $K_d$, Free Energy, and Enthalpy–Entropy Compensation

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Equilibrium Dissociation Constant and Standard Binding Free Energy

Medicinal chemistry begins with a reversible bimolecular recognition equilibrium between a macromolecular target $P$ and a small-molecule ligand $L$ in aqueous buffer:

$$P + L \rightleftharpoons P\cdot L, \qquad K_d = \frac{[P][L]}{[P\cdot L]} = \frac{1}{K_a}.$$

Because $K_d$ carries concentration units (customarily molarity $\text{M}$ relative to the $c^\circ = 1\text{ M}$ standard state), the standard Gibbs free energy of binding $\Delta G^\circ_{\text{bind}}$ is governed by:

$$\Delta G^\circ_{\text{bind}} = R T \ln\!\left(\frac{K_d}{1\text{ M}}\right) = -2.302585\,R T\,\text{p}K_d,$$

where $R = 8.31446 \times 10^{-3}\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ ($1.9872 \times 10^{-3}\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$) and $\text{p}K_d = -\log_{10}(K_d/1\text{ M})$. At $T = 298.15\text{ K}$, each tenfold improvement in affinity ($\Delta\text{p}K_d = +1$) lowers $\Delta G^\circ_{\text{bind}}$ by $5.708\text{ kJ/mol}$ ($1.364\text{ kcal/mol}$); at $310.15\text{ K}$, the factor is $5.938\text{ kJ/mol}$ ($1.419\text{ kcal/mol}$).

Under mass conservation $[P]_T = [P] + [P\cdot L]$ when free ligand $[L]$ is well approximated by total ligand ($[L] \gg [P]_T$), fractional target occupancy $\theta$ follows a hyperbolic Langmuir isotherm:

$$\theta = \frac{[P\cdot L]}{[P]_T} = \frac{[L]}{[L] + K_d}.$$

Half-maximal occupancy ($\theta = 0.50$) occurs precisely when $[L] = K_d$, whereas reaching $\theta = 0.90$ requires $[L] = 9 K_d$.

## 2. Enthalpy–Entropy Decomposition and Desolvation Trade-Offs

Isothermal titration calorimetry (ITC) partitions $\Delta G^\circ_{\text{bind}}$ into enthalpic and entropic components:

$$\Delta G^\circ_{\text{bind}} = \Delta H^\circ_{\text{bind}} - T\Delta S^\circ_{\text{bind}}.$$

Favorable enthalpy ($\Delta H^\circ < 0$) arises from directional hydrogen bonds, salt bridges, halogen bonds, $\pi$–stacking, and van der Waals complementarity that exceed the enthalpic cost of stripping ordered hydration shells from both ligand and binding pocket. Favorable entropy ($T\Delta S^\circ > 0$) typically stems from releasing structured water molecules trapped on nonpolar surfaces into bulk solvent (the classical hydrophobic effect), which competes against the unfavorable loss of translational, rotational, and internal conformational degrees of freedom upon complexation.

Consequently, medicinal chemistry series often display **enthalpy–entropy compensation**: introducing a rigid nonpolar substituent improves hydrophobic burial ($T\Delta S^\circ$ rises) while losing polar contacts or distorting pocket geometry ($\Delta H^\circ$ becomes less negative), or adding an exposed polar group gains a hydrogen bond ($\Delta H^\circ$ becomes more negative) only to pay a matching desolvation and ordering penalty ($-T\Delta S^\circ$ rises). Measuring temperature dependence via the van 't Hoff relation $\frac{d\ln K_d}{d(1/T)} = \frac{\Delta H^\circ}{R}$ assumes constant $\Delta H^\circ$; curvature in van 't Hoff plots indicates a nonzero heat-capacity change $\Delta C_p^\circ$ driven by solvent reorganization.

## 3. Worked Example: Thermodynamic Decomposition and Occupancy

Suppose a synthetic kinase ligand exhibits $K_d = 10.0\text{ nM}$ ($1.00 \times 10^{-8}\text{ M}$) and ITC enthalpy $\Delta H^\circ = -48.50\text{ kJ/mol}$ at $T = 298.15\text{ K}$:

1. **Standard binding free energy:**
   $$\Delta G^\circ_{\text{bind}} = (8.31446 \times 10^{-3})(298.15)\ln(1.00 \times 10^{-8}) = 2.47896 \times (-18.4207) = -45.66\text{ kJ/mol}.$$
2. **Entropic contribution:**
   $$T\Delta S^\circ = \Delta H^\circ - \Delta G^\circ = -48.50 - (-45.66) = -2.84\text{ kJ/mol},$$
   showing an overwhelmingly enthalpy-driven complex with only a modest entropic penalty ($-T\Delta S^\circ = +2.84\text{ kJ/mol}$).
3. **Target occupancy at $[L] = 40.0\text{ nM}$:**
   $$\theta = \frac{40.0}{40.0 + 10.0} = 0.800 \quad (80.0\%).$$

## 4. Model Assumptions and Scope Boundaries

Standard binding free energies assume dilute ideal-solution activity coefficients ($\gamma \approx 1$), single-site noncooperative binding, and negligible ligand depletion ($[L]_T \gg [P]_T$). When protein concentration approaches or exceeds $K_d$, free ligand is depleted and occupancy must be computed quadratically. All parameters here are synthetic nonclinical teaching examples; therapeutic dosing, clinical efficacy, and preparative synthesis are excluded.
