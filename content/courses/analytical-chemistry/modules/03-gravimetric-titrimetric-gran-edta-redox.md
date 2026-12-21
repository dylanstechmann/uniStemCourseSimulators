# Gravimetric and Titrimetric Equilibria: Gran Plots, Conditional EDTA Constants, and Redox End-Points

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Gravimetric Stoichiometry, Solubility Equilibria, and Coprecipitation Bias

Gravimetric analysis determines analyte mass directly from the mass of an isolated sparingly soluble precipitate of known stoichiometry, avoiding instrumental calibration curves entirely. For a precipitate $M_a L_b(s) \rightleftharpoons a\,M^{b+}(aq) + b\,L^{a-}(aq)$ with thermodynamic solubility product $K_{\text{sp}} = a_M^a a_L^b = (\gamma_M [M^{b+}])^a (\gamma_L [L^{a-}])^b$, adding a modest excess of precipitant suppresses dissolved analyte loss via the common-ion effect—provided secondary soluble complexation ($M L_n$) does not re-dissolve the solid at high ligand excess.

Two opposing systematic errors bound gravimetric accuracy: **incomplete precipitation** (negative bias when residual dissolved mass is non-negligible or excessive washing dissolves solid) and **coprecipitation** (positive bias when foreign ions are occluded inside crystal voids, adsorbed on surfaces, or substituted into mixed crystals). Because specific surface area scales inversely with crystal radius ($A_{\text{spec}} \propto 1/r$), keeping **relative supersaturation** $R_{\text{ss}} = (Q - S)/S$ small (where $Q$ is instantaneous solute concentration and $S$ is equilibrium solubility) favors ordered crystal growth over burst nucleation, producing larger, more filterable crystals with minimal surface adsorption.

## 2. Acid–Base Equilibria, Conditional EDTA Constants, and Redox Symmetry

In monoprotic and polyprotic acid–base titrations, exact mass-balance and charge-balance equations generate S-shaped pH curves whose steepest inflection shifts away from the equivalence volume $V_e$ whenever the acid is weak ($K_a C_a$ small) or dilute. For a diprotic acid $\text{H}_2\text{A}$ with stepwise dissociation constants $K_{a1}$ and $K_{a2}$, the fractional composition variables $\alpha_0, \alpha_1, \alpha_2$ depend exclusively on $[\text{H}^+]$:

$$\alpha_0 = \frac{[\text{H}^+]^2}{D}, \qquad \alpha_1 = \frac{K_{a1}[\text{H}^+]}{D}, \qquad \alpha_2 = \frac{K_{a1} K_{a2}}{D}, \qquad D = [\text{H}^+]^2 + K_{a1}[\text{H}^+] + K_{a1} K_{a2}.$$

To locate $V_e$ without differentiating noisy pH readings near the jump, **Gran plots** linearize pre-equivalence points into $V_b \cdot 10^{-\text{pH}} = K_a(V_e - V_b)$, yielding slope $-K_a$ and horizontal intercept $V_e$.

In complexometric titrations, ethylenediaminetetraacetic acid ($\text{H}_4\text{Y}$) coordinates metal ions $\text{M}^{n+}$ in a strict 1:1 stoichiometry, $\text{M}^{n+} + \text{Y}^{4-} \rightleftharpoons \text{MY}^{(n-4)+}$, governed by the absolute formation constant $K_f = [\text{MY}^{(n-4)+}] / \left([\text{M}^{n+}][\text{Y}^{4-}]\right)$. Because protonation of EDTA at buffered pH limits $[\text{Y}^{4-}] = \alpha_{\text{Y}^{4-}}(\text{pH})\,C_{\text{EDTA,un}}$ and auxiliary buffer ligands (such as $\text{NH}_3$) lower free metal to $[\text{M}^{n+}] = \alpha_{\text{M}}\,C_{\text{M,un}}$, the effective reaction strength is captured by the **conditional formation constant**:

$$K_f' = \alpha_{\text{Y}^{4-}}\,\alpha_{\text{M}}\,K_f = \frac{[\text{MY}]}{C_{\text{M,uncomplexed}}\,C_{\text{EDTA,uncomplexed}}},$$

where $\alpha_{\text{Y}^{4-}}(\text{pH}) = \frac{K_1 K_2 K_3 K_4}{[\text{H}^+]^4 + K_1[\text{H}^+]^3 + K_1 K_2[\text{H}^+]^2 + K_1 K_2 K_3[\text{H}^+] + K_1 K_2 K_3 K_4}$.

Similarly, in redox titrations between an $n_1$-electron reductant ($\text{Red}_1$, formal potential $E_1^{\circ\prime}$) and an $n_2$-electron oxidant ($\text{Ox}_2$, formal potential $E_2^{\circ\prime}$), the equivalence potential weights each couple by its electron count rather than taking a simple midpoint whenever $n_1 \neq n_2$.

## 3. First-Principles Derivation: Exact Charge/Mass Balance, Gran Linearization, Debye–Hückel Activity, and Redox/EDTA Equivalence

### 3.1 Systematic Charge/Mass Balance, Gran Plot, and Debye–Hückel Activity Shift

Consider titrating volume $V_a$ of weak monoprotic acid $\text{HA}$ (formal concentration $C_a$, thermodynamic constant $K_a^\circ$) with strong base $\text{NaOH}$ (concentration $C_b$, added volume $V_b$). At every point, diluted formal concentrations are $C_a' = \frac{C_a V_a}{V_a + V_b}$ and $C_b' = \frac{C_b V_b}{V_a + V_b}$, and equivalence occurs at $V_e = C_a V_a / C_b$. Combining exact mass balance $C_a' = [\text{HA}] + [\text{A}^-]$ and charge balance $[\text{Na}^+] + [\text{H}^+] = [\text{A}^-] + [\text{OH}^-]$ (with $[\text{Na}^+] = C_b'$) gives:

$$[\text{A}^-] = C_b' + [\text{H}^+] - [\text{OH}^-], \qquad [\text{HA}] = C_a' - [\text{A}^-] = (C_a' - C_b') - ([\text{H}^+] - [\text{OH}^-]).$$

Substituting $[\text{A}^-]/C_a' = \alpha_1 = \frac{K_a}{[\text{H}^+] + K_a}$ yields the exact titration fraction $\phi_{\text{tit}} = V_b / V_e = C_b'/C_a'$:

$$\phi_{\text{tit}} = \frac{\alpha_1 - \dfrac{[\text{H}^+] - [\text{OH}^-]}{C_a}}{1 + \dfrac{[\text{H}^+] - [\text{OH}^-]}{C_b}}.$$

In the pre-equivalence buffer region ($0.1 V_e < V_b < 0.9 V_e$) when $|[\text{H}^+] - [\text{OH}^-]| \ll C_b', (C_a' - C_b')$, the ratio simplifies cleanly to $[\text{A}^-]/[\text{HA}] \approx V_b / (V_e - V_b)$. Now retain non-ideal ionic activity via the thermodynamic equilibrium $K_a^\circ = \frac{a_{\text{H}^+} \gamma_{\text{A}^-} [\text{A}^-]}{\gamma_{\text{HA}} [\text{HA}]}$ with $\gamma_{\text{HA}} \approx 1$ (neutral molecule) and $a_{\text{H}^+} = 10^{-\text{pH}}$ (since a calibrated glass electrode measures hydrogen **activity**, not molarity!):

$$V_b \cdot 10^{-\text{pH}} = \frac{K_a^\circ}{\gamma_{\text{A}^-}}\,(V_e - V_b).$$

Plotting $G(V_b) = V_b \cdot 10^{-\text{pH}}$ against $V_b$ remains strictly linear provided ionic strength $I = \frac{1}{2}\sum_i c_i z_i^2$ is held constant (via background inert salt), giving horizontal intercept $V_e$ and apparent slope $-K_a^\circ / \gamma_{\text{A}^-}$. After equivalence ($V_b > V_e$), excess strong base satisfies $(V_a + V_b)\cdot 10^{\text{pH} - 14} \approx \frac{C_b}{\gamma_{\text{OH}^-}}(V_b - V_e)$, providing an independent post-equivalence line.

To quantify $\gamma_i$ from first principles in aqueous electrolytes at $298.15\text{ K}$, the **extended Debye–Hückel equation** models ion-atmosphere electrostatic screening around an ion of charge $z_i$ and hydrated diameter $a_i$ (in $\text{pm}$):

$$\log_{10} \gamma_i = -\frac{A_{\text{DH}}\,z_i^2 \sqrt{I}}{1 + B_{\text{DH}}\,a_i \sqrt{I}}, \qquad A_{\text{DH}} = 0.509\text{ M}^{-1/2}, \quad B_{\text{DH}} = 3.28 \times 10^{-3}\text{ pm}^{-1}\text{M}^{-1/2}.$$

Because $\log_{10}\gamma_i \propto -z_i^2$, multivalent ions experience dramatic activity depression: at $I = 0.040\text{ M}$ ($\sqrt{I} = 0.200$), a monovalent ion ($z = 1$, $a_i \approx 400\text{ pm}$) has $\gamma_1 \approx 0.83$, whereas a divalent metal ($z = 2$, $a_i \approx 600\text{ pm}$) drops to $\gamma_2 \approx 0.51$—shifting apparent $K_{\text{sp}} = K_{\text{sp}}^\circ / (\gamma_M^a \gamma_L^b)$ upward by nearly $4\times$ for a $2\text{:}2$ salt!

### 3.2 Conditional EDTA Equivalence-Point Jump and Sharpness Criterion

At the equivalence point of an EDTA titration, total uncomplexed metal equals total uncomplexed EDTA: $C_{\text{M,un}} = C_{\text{EDTA,un}} \equiv [\text{M}_{\text{un}}]$. Mass balance gives $[\text{MY}] = C_{\text{M,eq}} - [\text{M}_{\text{un}}]$, where $C_{\text{M,eq}} = \frac{C_M V_M}{V_M + V_e}$. Substituting into $K_f'$:

$$K_f' = \frac{C_{\text{M,eq}} - [\text{M}_{\text{un}}]}{[\text{M}_{\text{un}}]^2} \approx \frac{C_{\text{M,eq}}}{[\text{M}_{\text{un}}]^2} \implies [\text{M}_{\text{un}}] = \sqrt{\frac{C_{\text{M,eq}}}{K_f'}}, \qquad \text{pM}_{\text{un}} = \frac{1}{2}\!\left(\log_{10} K_f' - \log_{10} C_{\text{M,eq}}\right),$$

valid whenever $K_f' C_{\text{M,eq}} \gg 1$. Just before equivalence (at $99.9\%$ titrated, $\delta = 10^{-3}$), excess metal leaves $[\text{M}_{\text{un}}]_{-} \approx 10^{-3} C_{\text{M,eq}}$, while just after equivalence ($100.1\%$ titrated), excess EDTA ($10^{-3} C_{\text{M,eq}}$) drives $[\text{M}_{\text{un}}]_{+} \approx \frac{C_{\text{M,eq}}}{K_f'\,(10^{-3} C_{\text{M,eq}})} = \frac{10^{3}}{K_f'}$. The log jump across $\pm 0.1\%$ of $V_e$ is therefore:

$$\Delta\text{pM}_{\pm 0.1\%} = \log_{10}\!\left(\frac{[\text{M}_{\text{un}}]_{-}}{[\text{M}_{\text{un}}]_{+}}\right) = \log_{10}\!\left(K_f'\,C_{\text{M,eq}}\right) - 6.$$

For a crisp visual or potentiometric end-point ($\Delta\text{pM}_{\pm 0.1\%} \ge 2$), the product must satisfy $K_f' C_{\text{M,eq}} \ge 10^8$ (with $10^6$ marking the absolute minimum floor where the $\pm 0.1\%$ jump vanishes altogether!).

### 3.3 Electron-Weighted Asymmetric Redox Equivalence Potential with Proton Coupling

Consider the redox reaction $n_2\,\text{Red}_1 + n_1\,\text{Ox}_2 + p\,\text{H}^+ \rightleftharpoons n_2\,\text{Ox}_1 + n_1\,\text{Red}_2 + \frac{p}{2}\text{H}_2\text{O}$, where $\text{Ox}_2$ consumes $p$ protons per $n_2$-electron half-reaction. At equilibrium, both half-cells share the identical solution potential $E$:

$$n_1 E = n_1 E_1^{\circ\prime} + \frac{RT}{F}\ln\frac{[\text{Ox}_1]}{[\text{Red}_1]}, \qquad n_2 E = n_2 E_2^{\circ\prime} + \frac{RT}{F}\ln\frac{[\text{Ox}_2][\text{H}^+]^p}{[\text{Red}_2]}.$$

Adding the two scaled equations combines the logarithms:

$$(n_1 + n_2)E = n_1 E_1^{\circ\prime} + n_2 E_2^{\circ\prime} + \frac{RT}{F}\ln\!\left(\frac{[\text{Ox}_1][\text{Ox}_2]}{[\text{Red}_1][\text{Red}_2]}\right) + \frac{p\,RT}{F}\ln[\text{H}^+].$$

At the exact equivalence point ($V = V_e$), reaction stoichiometry forces $n_1 [\text{Red}_1] = n_2 [\text{Ox}_2]$ and $n_1 [\text{Ox}_1] = n_2 [\text{Red}_2]$, so the product ratio equals unity ($\frac{[\text{Ox}_1][\text{Ox}_2]}{[\text{Red}_1][\text{Red}_2]} = 1$, $\ln 1 = 0$)! Dividing by $n_1 + n_2$ yields the general asymmetric equivalence potential at $298.15\text{ K}$:

$$E_{\text{eq}} = \frac{n_1 E_1^{\circ\prime} + n_2 E_2^{\circ\prime}}{n_1 + n_2} - \frac{p\,(0.05916\text{ V})}{n_1 + n_2}\,\text{pH}.$$

When $p = 0$ (or when pH is absorbed into $E_2^{\circ\prime}$), this reduces immediately to the pure electron-weighted average $(n_1 E_1^{\circ\prime} + n_2 E_2^{\circ\prime})/(n_1 + n_2)$. Notice that for $\text{Fe}^{2+}$ ($n_1 = 1$) titrated with $\text{MnO}_4^-$ ($n_2 = 5$, $p = 8$), $E_{\text{eq}}$ lies five times closer to the permanganate potential than to iron, creating strong curve asymmetry around $V_e$.

## 4. Quantitative Scaling and Regime Comparison

| Classical Method / Regime | Governing Invariant | Sharpness / Purity Condition | Ionic-Strength or pH Lever | Dominant Systematic Error |
| --- | --- | --- | --- | --- |
| Gravimetric precipitation | $K_{\text{sp}}^\circ = (\gamma_M [M])^a(\gamma_L [L])^b$ | Small $R_{\text{ss}} = (Q-S)/S$ | High $I$ lowers $\gamma_i$, raising $S$ | Surface coprecipitation vs. wash dissolution |
| Weak-acid Gran plot | $V_b \cdot 10^{-\text{pH}} = (K_a^\circ/\gamma_{\text{A}^-})(V_e - V_b)$ | $0.1 V_e < V_b < 0.9 V_e$, constant $I$ | Drift in $I$ bends slope $1/\gamma_{\text{A}^-}$ | Dissolved $\text{CO}_2$ carbonate shift in base |
| Conditional EDTA titration | $K_f' = \alpha_{\text{Y}^{4-}}(\text{pH})\,\alpha_{\text{M}}\,K_f$ | $K_f' C_{\text{M,eq}} \gtrsim 10^6\text{–}10^8$ | Raising pH boosts $\alpha_{\text{Y}^{4-}}$ until $\text{M(OH)}_n$ precipitates | Indicator metal-binding blank or hydroxide loss |
| Symmetric redox ($n_1 = n_2, p = 0$) | $E_{\text{eq}} = \frac{1}{2}(E_1^{\circ\prime} + E_2^{\circ\prime})$ | $\Delta E^{\circ\prime} \gtrsim 0.40/n\text{ V}$ | Complexation shifts formal $E^{\circ\prime}$ | Slow kinetics / indicator redox offset |
| Asymmetric redox ($n_1 \neq n_2, p > 0$) | $E_{\text{eq}} = \frac{n_1 E_1^{\circ\prime} + n_2 E_2^{\circ\prime}}{n_1 + n_2} - \frac{0.05916\,p}{n_1+n_2}\text{pH}$ | $\Delta E^{\circ\prime}$ scales with $n_1, n_2$ | $\text{pH}$ directly shifts $E_{\text{eq}}$ by $\frac{59.16\,p}{n_1+n_2}\text{ mV/pH}$ | Inflection point offset from $V_e$; side oxidation |

## 5. Worked Example: Conditional EDTA Constant, Gran Linearization, and Activity Correction

1. **Conditional EDTA stability:** Suppose synthetic divalent metal $\text{M}^{2+}$ has $\log_{10} K_f = 16.50$ ($K_f = 3.162 \times 10^{16}$), auxiliary complexation fraction $\alpha_{\text{M}} = 0.250$, and at buffered $\text{pH} = 8.00$ the unprotonated EDTA fraction is $\alpha_{\text{Y}^{4-}} = 5.40 \times 10^{-3}$. Then:
   $$K_f' = (5.40 \times 10^{-3})(0.250)(3.162 \times 10^{16}) = 4.269 \times 10^{13}, \qquad \log_{10} K_f' = 13.63.$$
   At an equivalence metal concentration of $C_{\text{M,eq}} = 5.00 \times 10^{-3}\text{ M}$, $K_f' C_{\text{M,eq}} = 2.13 \times 10^{11} \gg 10^6$, yielding residual uncomplexed metal $[\text{M}_{\text{un}}] = \sqrt{C_{\text{M,eq}} / K_f'} = 1.08 \times 10^{-8}\text{ M}$ ($\text{pM}_{\text{un}} = 7.97$) and a crisp $\pm 0.1\%$ equivalence jump of $\log_{10}(2.13 \times 10^{11}) - 6 = 5.33\text{ pM}$ units!
2. **Gran plot extraction:** During titration of a synthetic weak acid, two pre-equivalence points $(V_{b1} = 5.00\text{ mL}, \text{pH}_1 = 4.30)$ and $(V_{b2} = 10.00\text{ mL}, \text{pH}_2 = 4.78)$ give $G_1 = 5.00 \times 10^{-4.30} = 2.5059 \times 10^{-4}$ and $G_2 = 10.00 \times 10^{-4.78} = 1.6596 \times 10^{-4}$. The linear slope is $-K_a = (1.6596 - 2.5059) \times 10^{-4} / (10.00 - 5.00) = -1.6927 \times 10^{-5}\text{ M}$, so $K_a = 1.69 \times 10^{-5}$ ($\text{p}K_a = 4.77$), and solving $G(V_e) = 0$ yields $V_e = 10.00 + 1.6596 / 0.16927 = 19.80\text{ mL}$ (using rounded four-figure intermediates gives $19.81\text{ mL}$).
3. **Extended Debye–Hückel activity check:** In a $0.0100\text{ M}$ $\text{MgCl}_2$ background ($[\text{Mg}^{2+}] = 0.0100\text{ M}$, $[\text{Cl}^-] = 0.0200\text{ M}$), ionic strength is $I = \frac{1}{2}\!\left(0.0100(2)^2 + 0.0200(-1)^2\right) = 0.0300\text{ M}$ ($\sqrt{I} = 0.1732$). For a divalent analyte ion with $a_i = 600\text{ pm}$, $\log_{10}\gamma_{2+} = -\frac{0.509(4)(0.1732)}{1 + 0.00328(600)(0.1732)} = -0.2630$, so $\gamma_{2+} = 0.546$—nearly cutting free activity in half compared to molar concentration.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Ionic-strength drift and Davies/Pitzer breakdown:** The extended Debye–Hückel model loses accuracy above $I \approx 0.1\text{ M}$ where ion-pair formation and short-range specific-ion interactions require Davies or Pitzer equations. Furthermore, if ionic strength changes substantially during a titration without inert supporting electrolyte, $\gamma_{\text{A}^-}$ drifts continuously and bends the Gran plot.
2. **Carbonate contamination in strong base:** Atmospheric $\text{CO}_2$ absorbed into $\text{NaOH}$ forms $\text{CO}_3^{2-}$, which consumes two protons across different pH ranges and creates systematic discrepancy between pre-equivalence and post-equivalence Gran intercepts.
3. **Metal-hydroxide competition and indicator blank:** Raising pH increases $\alpha_{\text{Y}^{4-}}$ monotonically, but pushing pH too high causes $\text{M(OH)}_n(s)$ precipitation unless an auxiliary complexing ligand ($\alpha_{\text{M}} < 1$) holds $\text{M}^{n+}$ in solution. Excess metallochromic indicator also consumes analyte metal, producing a negative titration error if uncorrected.
4. **Slow redox kinetics and mixed potentials:** Even when $\Delta E^{\circ\prime}$ is large, multi-electron oxoanions ($\text{Cr}_2\text{O}_7^{2-}$, $\text{MnO}_4^-$) can exhibit sluggish electrode kinetics or induce air-oxidation side reactions, shifting measured electrode potentials away from thermodynamic $E_{\text{eq}}$.

### 6.2 Scope Boundaries

All equilibrium constants, activity parameters, and titration curves above are synthetic instructional models assuming dilute aqueous thermodynamics at $298.15\text{ K}$. No wet-lab reagent standardization SOPs, indicator preparation recipes, or clinical/regulatory assay procedures are supplied.
