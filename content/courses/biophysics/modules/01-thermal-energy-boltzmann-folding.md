# Thermal Energy, Boltzmann Distributions, and Two-State Macromolecular Folding

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. The Thermal Energy Scale in Living Matter

At physiological temperatures ($T \approx 298\text{–}310\text{ K}$), biological macromolecules exchange kinetic energy continuously with solvent collisions. The natural currency of thermal energy per molecule is $k_B T$, with $k_B = 1.380649 \times 10^{-23}\text{ J/K}$. At $T = 298.15\text{ K}$ ($25\,^\circ\text{C}$):

$$k_B T = 4.116 \times 10^{-21}\text{ J} = 4.116\text{ pN}\cdot\text{nm} \approx 4.114\text{ pN}\cdot\text{nm}\text{ (at } 298.0\text{ K)}.$$

Multiplying by Avogadro's constant ($N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$) gives the molar thermal scale $RT = N_A k_B T \approx 2.478\text{ kJ/mol}$ ($\approx 0.592\text{ kcal/mol}$) at $298\text{ K}$. Comparing interaction energies against $k_B T$ sets molecular stability:
- A carbon–carbon covalent bond requires $\sim 140\,k_B T$ ($\approx 350\text{ kJ/mol}$) to dissociate, so spontaneous thermal cleavage is astronomically rare ($e^{-140} \approx 10^{-61}$).
- Hydrogen bonds, aqueous salt bridges, and hydrophobic contacts each contribute $1\text{–}8\,k_B T$ ($2.5\text{–}20\text{ kJ/mol}$), allowing reversible thermal switching between folded, unfolded, and ligand-bound macrostates.
- The dimensionless energy ratio $\beta \Delta E = \Delta E / (k_B T)$ ($\beta = 1/(k_B T)$) distinguishes thermally accessible transitions ($\beta \Delta E \lesssim 5$) from kinetically frozen states ($\beta \Delta E \gg 20$).

## 2. Canonical Ensemble and the Boltzmann Distribution

In thermal contact with an aqueous bath at fixed $T$ and $P$, a macrostate $i$ with energy $E_i$ and conformational degeneracy $g_i$ occupies probability:

$$P_i = \frac{g_i e^{-\beta E_i}}{Z}, \qquad Z = \sum_{j} g_j e^{-\beta E_j}.$$

For two discrete ensembles—folded $F$ and unfolded $U$—degeneracy enters through entropy $\Delta S = k_B \ln(g_U / g_F)$. Folding solvent and chain entropy into the standard unfolding Gibbs free energy $\Delta G^\circ = G_U^\circ - G_F^\circ = \Delta H^\circ - T \Delta S^\circ$ gives:

$$\frac{P_U}{P_F} = \exp\!\left(-\frac{\Delta G^\circ}{RT}\right) = K_{\text{eq}}, \qquad f_F(T) = \frac{1}{1 + e^{-\Delta G^\circ(T)/(RT)}} = \frac{1}{1 + e^{\Delta G_{\text{fold}}^\circ/(RT)}}.$$

When folding is favorable, $\Delta G_{\text{unfold}}^\circ = \Delta G^\circ > 0$ ($\Delta G_{\text{fold}}^\circ < 0$), so $f_F > 0.5$. At the midpoint $T_m$, $f_F = f_U = 0.5$ and $\Delta G^\circ(T_m) = 0$, giving $T_m = \Delta H^\circ / \Delta S^\circ$ when $\Delta C_p^\circ = 0$.

## 3. First-Principles Derivation: Two-State Partition Function, Gibbs–Helmholtz Curvature & Cold Denaturation

### 3.1 Canonical Partition Function and Van 't Hoff Slope
Set the folded ensemble as the free-energy reference ($G_F^\circ \equiv 0$, weight $1$). The unfolded macrostate carries weight $e^{-\Delta G^\circ(T)/(RT)}$, yielding the normalized two-state canonical partition function:

$$Z(T) = 1 + e^{-\Delta G^\circ(T)/(RT)} = 1 + K_{\text{eq}}(T).$$

State fractions and ensemble free energy follow directly: $f_F = 1/Z$, $f_U = K_{\text{eq}}/Z = 1 - f_F$, and $G_{\text{ens}} = -RT \ln Z$. Differentiating $\ln K_{\text{eq}} = -\Delta G^\circ/(RT) = -\Delta H^\circ/(RT) + \Delta S^\circ/R$ with respect to $1/T$—where $\partial \Delta H^\circ / \partial T = \Delta C_p^\circ$ and $T\,\partial \Delta S^\circ / \partial T = \Delta C_p^\circ$ cancel identically—yields the exact van 't Hoff equation and transition sharpness:

$$\frac{d \ln K_{\text{eq}}}{d(1/T)} = -\frac{\Delta H^\circ(T)}{R}, \qquad \frac{d f_U}{dT} = f_U(1 - f_U)\frac{\Delta H^\circ(T)}{RT^2} \implies \Delta H_{\text{vH}}^\circ = 4 R T_m^2 \left.\frac{df_U}{dT}\right|_{T_m}.$$

### 3.2 Gibbs–Helmholtz Heat-Capacity Curvature
Unfolding exposes buried nonpolar residues to water, creating ordered hydration shells and a positive unfolding heat-capacity change $\Delta C_p^\circ = C_{p,U}^\circ - C_{p,F}^\circ > 0$. Integrating $\left(\partial \Delta H^\circ / \partial T\right)_P = \Delta C_p^\circ$ and $\left(\partial \Delta S^\circ / \partial T\right)_P = \Delta C_p^\circ / T$ from $T_m$ (where $\Delta S_m^\circ = \Delta H_m^\circ / T_m$ because $\Delta G^\circ(T_m) = 0$) gives:

$$\Delta H^\circ(T) = \Delta H_m^\circ + \Delta C_p^\circ (T - T_m), \qquad \Delta S^\circ(T) = \frac{\Delta H_m^\circ}{T_m} + \Delta C_p^\circ \ln\!\left(\frac{T}{T_m}\right).$$

Substituting into $\Delta G^\circ(T) = \Delta H^\circ(T) - T \Delta S^\circ(T)$ yields the Gibbs–Helmholtz stability curve:

$$\Delta G^\circ(T) = \Delta H_m^\circ\!\left(1 - \frac{T}{T_m}\right) + \Delta C_p^\circ\!\left[(T - T_m) - T \ln\!\left(\frac{T}{T_m}\right)\right].$$

Differentiating twice confirms strict downward concavity for $\Delta C_p^\circ > 0$:

$$\frac{d\Delta G^\circ}{dT} = -\Delta S^\circ(T), \qquad \frac{d^2\Delta G^\circ}{dT^2} = -\frac{\Delta C_p^\circ}{T} < 0.$$

Peak thermodynamic stability occurs at $T_S$ where $\Delta S^\circ(T_S) = 0$:

$$T_S = T_m \exp\!\left(-\frac{\Delta H_m^\circ}{T_m \Delta C_p^\circ}\right), \qquad \Delta G^\circ(T_S) = \Delta H^\circ(T_S) = \Delta H_m^\circ + \Delta C_p^\circ(T_S - T_m).$$

### 3.3 Cold Denaturation Temperature Condition
Below $T_S$, $\Delta S^\circ(T) < 0$ and $\Delta H^\circ(T)$ falls below zero beneath $T_H = T_m - \Delta H_m^\circ / \Delta C_p^\circ$. Because $\Delta G^\circ(T)$ curves downward, it crosses zero again at the **cold denaturation temperature** $T_c < T_S < T_m$, satisfying the exact transcendental condition:

$$\Delta H_m^\circ\!\left(1 - \frac{T_c}{T_m}\right) + \Delta C_p^\circ\!\left[(T_c - T_m) - T_c \ln\!\left(\frac{T_c}{T_m}\right)\right] = 0, \qquad 0 < T_c < T_m.$$

Expanding $\ln(1 + u) \approx u - u^2/2$ for $u = (T - T_m)/T_m$ gives $(T - T_m) - T\ln(T/T_m) \approx -(T - T_m)^2 / (2 T_m)$, yielding the parabolic estimate $T_c \approx T_m - 2\Delta H_m^\circ / \Delta C_p^\circ$ and the sharper geometric approximation around $T_S$, $T_c \approx T_S^2 / T_m = T_m \exp\!\left(-\frac{2\Delta H_m^\circ}{T_m \Delta C_p^\circ}\right)$. Raising $\Delta C_p^\circ$ relative to $\Delta H_m^\circ / T_m$ shifts $T_c$ upward toward ambient temperatures, explaining why nonpolar-rich domains can unfold upon cooling.

## 4. Quantitative Scaling & Regime Comparison

| Regime / Diagnostic | Governing Condition | Dominant Physical Behavior | Characteristic Energy or Thermal Signature |
| --- | --- | --- | --- |
| Thermal switching window | $\beta \Delta G^\circ \sim 1\text{–}5$ | Reversible two-state fluctuations | $k_B T \approx 4.114\text{ pN}\cdot\text{nm}$ ($RT \approx 2.48\text{ kJ/mol}$) |
| Covalent backbone regime | $\beta \Delta E \gtrsim 100$ | Effectively frozen without catalysis | $e^{-140} \approx 10^{-61}$ Boltzmann weight |
| Heat denaturation ($T > T_m$) | $T\Delta S^\circ > \Delta H^\circ > 0$ | Chain conformational entropy drives unfolding | $f_U > 0.5$; endothermic unfolding transition |
| Peak stability ($T = T_S$) | $\Delta S^\circ(T_S) = 0$ | Maximum concave-down stability | $T_S = T_m e^{-\Delta H_m^\circ / (T_m \Delta C_p^\circ)}$ |
| Cold denaturation ($T < T_c$) | $\Delta H^\circ < T\Delta S^\circ < 0$ | Exothermic hydrophobic hydration drives unfolding | $T_c < T_S < T_m$; exothermic unfolding peak |
| Two-state cooperativity test | $\Delta H_{\text{vH}}^\circ / \Delta H_{\text{cal}}^\circ \approx 1$ | Negligible intermediate population | $< 1$: intermediates; $> 1$: oligomerization |

## 5. Worked Example: Synthetic Two-State Domain Folding

Consider a fictional single-domain polypeptide `SynthFold-1` modeled as a strict two-state system with constant unfolding enthalpy $\Delta H^\circ = +120.0\text{ kJ/mol}$ and unfolding entropy $\Delta S^\circ = +0.360\text{ kJ/(mol}\cdot\text{K)}$ ($\Delta C_p^\circ = 0$ over the narrow modeled window).

1. **Midpoint temperature:** $T_m = \Delta H^\circ / \Delta S^\circ = 120.0 / 0.360 = 333.33\text{ K}$ ($60.2\,^\circ\text{C}$).
2. **Free energy at $T = 310.0\text{ K}$:** $\Delta G_{\text{unfold}}^\circ = 120.0 - 310.0(0.360) = +8.40\text{ kJ/mol}$.
3. **Dimensionless stability:** $RT = 8.31446 \times 10^{-3} \times 310.0 = 2.5775\text{ kJ/mol}$, so $\Delta G_{\text{unfold}}^\circ / (RT) = 8.40 / 2.5775 = 3.259$.
4. **Folded fraction:** $f_F = \frac{1}{1 + e^{-3.259}} = \frac{1}{1 + 0.03843} = 0.9630$ (96.3% folded).

Adding $\Delta C_p^\circ = 4.00\text{ kJ/(mol}\cdot\text{K)}$ at fixed $T_m = 333.33\text{ K}$ and $\Delta H_m^\circ = 120.0\text{ kJ/mol}$ places peak stability at $T_S = 333.33\,e^{-120/(333.33 \times 4.00)} = 304.64\text{ K}$ and lowers $\Delta G^\circ(310\text{ K})$ to $8.40 - 3.35 = 5.05\text{ kJ/mol}$. Separately, a synthetic mutation lowering $\Delta H^\circ$ to $110.0\text{ kJ/mol}$ ($\Delta C_p^\circ = 0$) shifts $\Delta G_{\text{unfold}}^\circ(310\text{ K})$ to $-1.60\text{ kJ/mol}$ ($T_m = 305.6\text{ K}$), flipping $f_F$ to $0.3496$.

## 6. Model Breakdown, Experimental Confounders, and Non-Operational Boundaries

### Model Breakdown & Experimental Confounders
- **Populated folding intermediates:** Molten-globule states add terms $Z = 1 + K_I + K_U$, broadening melting curves and pushing $\Delta H_{\text{vH}}^\circ / \Delta H_{\text{cal}}^\circ < 1$.
- **Irreversible aggregation and scan-rate hysteresis:** Concentration-dependent association of unfolded chains breaks equilibrium reversibility and shifts apparent $T_m$ upward at faster heating rates.
- **Sloped baselines and buffer ionization:** Pre-/post-transition optical baseline drift distorts fitted $\Delta H_{\text{vH}}^\circ$, while temperature-sensitive buffer $\text{p}K_a$ couples protonation enthalpy into apparent $\Delta H_{\text{cal}}^\circ$.
- **Temperature-dependent $\Delta C_p^\circ(T)$:** Above $\sim 340\text{ K}$, hydrophobic hydration heat capacity weakens, causing systematic deviations from constant-$\Delta C_p^\circ$ curvature.

All parameters above are synthetic teaching inputs; this lesson provides no laboratory assay protocol, protein-engineering specification, or clinical guidance.
