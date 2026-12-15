# Gravimetric and Titrimetric Equilibria: Gran Plots, Conditional EDTA Constants, and Redox End-Points

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Gravimetric Stoichiometry, Solubility Equilibria, and Coprecipitation Bias

Gravimetric analysis determines analyte mass directly from the mass of an isolated sparingly soluble precipitate of known stoichiometry, avoiding instrumental calibration curves. For a precipitate $M_a L_b(s) \rightleftharpoons a\,M^{b+}(aq) + b\,L^{a-}(aq)$ with thermodynamic solubility product $K_{\text{sp}} = a_M^a a_L^b \approx [M^{b+}]^a [L^{a-}]^b$ (in dilute ionic strength approximations), adding excess precipitant reduces dissolved analyte loss via the common-ion effect, provided secondary soluble complexation ($M L_n$) does not re-dissolve the solid at high ligand excess.

Two opposing systematic errors bound gravimetric accuracy: **incomplete precipitation** (negative bias when residual dissolved mass is non-negligible or wash volume dissolves solid) and **coprecipitation** (positive bias when foreign ions are occluded, adsorbed, or form mixed crystals). Because specific surface area scales inversely with particle radius, keeping **relative supersaturation** $R_{\text{ss}} = (Q - S)/S$ small (where $Q$ is instantaneous solute concentration and $S$ is equilibrium solubility) favors particle growth over burst nucleation, producing larger, more filterable crystals with less surface adsorption.

## 2. Acid–Base Equilibria, Alpha Fractions, and Linearized Gran Plots

In monoprotic and polyprotic acid–base titrations, exact mass-balance and charge-balance equations yield nonlinear S-shaped pH curves whose inflection point shifts away from the equivalence point for weak analytes or dilute solutions. For a diprotic acid $\text{H}_2\text{A}$ with stepwise dissociation constants $K_{a1}$ and $K_{a2}$, the equilibrium ionization fractions $\alpha_0, \alpha_1, \alpha_2$ depend solely on $[\text{H}^+]$:

$$\alpha_0 = \frac{[\text{H}^+]^2}{D}, \qquad \alpha_1 = \frac{K_{a1}[\text{H}^+]}{D}, \qquad \alpha_2 = \frac{K_{a1} K_{a2}}{D}, \qquad D = [\text{H}^+]^2 + K_{a1}[\text{H}^+] + K_{a1} K_{a2}.$$

To locate the equivalence volume $V_e$ accurately without relying on subjective inflection-point derivatives, **Gran plots** linearize titration data prior to $V_e$. Consider titrating $V_a$ mL of weak monoprotic acid $\text{HA}$ (formal concentration $C_a$, dissociation constant $K_a$) with strong base of concentration $C_b$ and added volume $V_b < V_e$. Neglecting water autoionization ($[\text{H}^+], [\text{OH}^-] \ll C_a$) in the buffer region gives $[\text{HA}] \approx \frac{C_b (V_e - V_b)}{V_a + V_b}$ and $[\text{A}^-] \approx \frac{C_b V_b}{V_a + V_b}$. Substituting into $K_a = \frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]}$ yields the **Gran equation**:

$$V_b \cdot 10^{-\text{pH}} = K_a (V_e - V_b) \quad \text{(for } 0 < V_b < V_e\text{, neglecting activity corrections)}.$$

Plotting $V_b \cdot 10^{-\text{pH}}$ versus $V_b$ produces a straight line of slope $-K_a$ and horizontal intercept $V_e$, extracting both $V_e$ and $K_a$ from buffered pre-equivalence points where electrode drift is minimal. After equivalence ($V_b > V_e$), excess $\text{OH}^-$ gives $(V_a + V_b) \cdot 10^{\text{pH} - 14} \approx C_b (V_b - V_e)$, providing an independent post-equivalence linear intercept.

## 3. Complexometric EDTA Equilibria and Conditional Formation Constants

Ethylenediaminetetraacetic acid ($\text{H}_4\text{Y}$) binds metal ions $\text{M}^{n+}$ in a strict 1:1 stoichiometry, $\text{M}^{n+} + \text{Y}^{4-} \rightleftharpoons \text{MY}^{(n-4)+}$, characterized by the absolute formation constant $K_f = [\text{MY}^{(n-4)+}] / ([\text{M}^{n+}][\text{Y}^{4-}])$. Because only the fully deprotonated ligand $\text{Y}^{4-}$ is counted in $K_f$, protonation of EDTA at buffered pH reduces the fraction $\alpha_{\text{Y}^{4-}} = [\text{Y}^{4-}]/C_{\text{EDTA}}$ available for binding:

$$\alpha_{\text{Y}^{4-}}(\text{pH}) = \frac{K_1 K_2 K_3 K_4}{[\text{H}^+]^4 + K_1[\text{H}^+]^3 + K_1 K_2[\text{H}^+]^2 + K_1 K_2 K_3[\text{H}^+] + K_1 K_2 K_3 K_4}.$$

Combining $\alpha_{\text{Y}^{4-}}$ (and any auxiliary-ligand metal fraction $\alpha_{\text{M}}$ if a buffer like $\text{NH}_3$ also coordinates $\text{M}^{n+}$) yields the **conditional formation constant**:

$$K_f' = \alpha_{\text{Y}^{4-}}\,\alpha_{\text{M}}\,K_f = \frac{[\text{MY}]}{C_{\text{M,uncomplexed}}\,C_{\text{EDTA,uncomplexed}}}.$$

A sharp complexometric end-point requires $K_f' C_{\text{M,eq}} \gtrsim 10^6$; below this threshold, dissociation near $V_e$ blurs indicator color transitions.

## 4. Redox Titration Potentials and Equivalence-Point Asymmetry

For a redox titration between analyte $\text{Red}_1$ ($n_1$ electrons, formal potential $E_1^{\circ\prime}$) and titrant $\text{Ox}_2$ ($n_2$ electrons, formal potential $E_2^{\circ\prime}$), the Nernst potential at equivalence ($V = V_e$, where stoichiometric $n_1[\text{Red}_1] = n_2[\text{Ox}_2]$ and $n_1[\text{Ox}_1] = n_2[\text{Red}_2]$ holds) is the electron-weighted average:

$$E_{\text{eq}} = \frac{n_1 E_1^{\circ\prime} + n_2 E_2^{\circ\prime}}{n_1 + n_2}.$$

When $n_1 \neq n_2$ (for example, $1$-electron $\text{Fe}^{2+}$ titrated with $5$-electron $\text{MnO}_4^-$ in acid, where $\text{H}^+$ also shifts $E_{\text{eq}}$), the equivalence potential does not lie halfway between $E_1^{\circ\prime}$ and $E_2^{\circ\prime}$, making the titration curve asymmetric around $V_e$.

## 5. Worked Example: Conditional EDTA Constant and Gran Linearization

1. **Conditional EDTA stability:** Suppose synthetic divalent metal $\text{M}^{2+}$ has $\log K_f = 16.50$ ($K_f = 3.162 \times 10^{16}$), auxiliary complexation fraction $\alpha_{\text{M}} = 0.250$, and at buffered $\text{pH} = 8.00$ the unprotonated EDTA fraction is $\alpha_{\text{Y}^{4-}} = 5.40 \times 10^{-3}$. Then:
   $$K_f' = (5.40 \times 10^{-3})(0.250)(3.162 \times 10^{16}) = 4.269 \times 10^{13}, \qquad \log K_f' = 13.63.$$
   At an equivalence metal concentration of $C_{\text{M,eq}} = 5.00 \times 10^{-3}\text{ M}$, $K_f' C_{\text{M,eq}} = 2.13 \times 10^{11} \gg 10^6$, yielding negligible residual uncomplexed metal: $[\text{M}_{\text{free}}] = \sqrt{C_{\text{M,eq}} / K_f'} = 1.08 \times 10^{-8}\text{ M}$ ($\text{pM} = 7.97$).
2. **Gran plot extraction:** During titration of a synthetic weak acid, two pre-equivalence points $(V_{b1} = 5.00\text{ mL}, \text{pH}_1 = 4.30)$ and $(V_{b2} = 10.00\text{ mL}, \text{pH}_2 = 4.78)$ give $G_1 = 5.00 \times 10^{-4.30} = 2.506 \times 10^{-4}$ and $G_2 = 10.00 \times 10^{-4.78} = 1.660 \times 10^{-4}$. The linear slope is $-K_a = (1.660 - 2.506)\times 10^{-4} / (10.00 - 5.00) = -1.692 \times 10^{-5}\text{ M}$, so $K_a = 1.69 \times 10^{-5}$ ($\text{p}K_a = 4.77$), and solving $G(V_e) = 0$ yields $V_e = 10.00 + 1.660/0.1692 = 19.81\text{ mL}$.

## 6. Model Boundaries and Non-Operational Scope

Activity coefficients ($\gamma_i \neq 1$), liquid-junction potentials, carbonate contamination in strong base, and kinetic slowness in redox couples can shift real endpoints away from idealized equilibrium curves. All synthetic constants here are educational constructs with no wet-lab reagent preparation recipes or regulatory compliance scope.
