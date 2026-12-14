# Thermal Energy, Boltzmann Distributions, and Two-State Macromolecular Folding

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. The Thermal Energy Scale in Living Matter

At physiological temperatures ($T \approx 298\text{–}310\text{ K}$), biological macromolecules are not static mechanical trusses; they are immersed in a solvent bath whose molecules exchange kinetic energy continuously through collisions. The natural currency of thermal energy at the single-molecule level is $k_B T$, where Boltzmann's constant is $k_B = 1.380649 \times 10^{-23}\text{ J/K}$. At $T = 298.15\text{ K}$ ($25\,^\circ\text{C}$), one thermal energy unit equals:

$$k_B T = 4.116 \times 10^{-21}\text{ J} = 4.116\text{ pN}\cdot\text{nm} \approx 4.114\text{ pN}\cdot\text{nm}\text{ (at } 298.0\text{ K)}.$$

Multiplying by Avogadro's constant ($N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$) gives the molar thermal energy scale $RT = N_A k_B T \approx 2.478\text{ kJ/mol}$ ($\approx 0.592\text{ kcal/mol}$) at $298\text{ K}$.

Why does this single scale govern molecular biophysics? Compare typical biological interaction energies against $k_B T$:
- A single carbon–carbon covalent bond has a dissociation energy around $140\,k_B T$ ($\approx 350\text{ kJ/mol}$), so thermal fluctuations virtually never break covalent backbones spontaneously on physiological timescales.
- Hydrogen bonds, salt bridges in aqueous solution, and hydrophobic contacts typically contribute $1\text{–}8\,k_B T$ ($2.5\text{–}20\text{ kJ/mol}$) net stabilization. Because this is comparable to $k_B T$, macromolecular conformations fluctuate continually between folded, partially unfolded, and ligand-bound states.
- The dimensionless energy ratio $\beta \Delta E = \Delta E / (k_B T)$ (where $\beta = 1/(k_B T)$) determines whether a conformational barrier is thermally accessible ($\beta \Delta E \lesssim 5$) or effectively frozen without enzymatic catalysis or applied mechanical work ($\beta \Delta E \gg 20$).

## 2. Canonical Ensemble and the Boltzmann Distribution

Consider a macromolecule in thermal contact with a large aqueous reservoir at fixed temperature $T$ and volume $V$. If microstate $i$ has energy $E_i$ and degeneracy $g_i$ (the number of microscopic arrangements sharing energy $E_i$), statistical mechanics gives the equilibrium probability of observing macrostate $i$ as:

$$P_i = \frac{g_i e^{-\beta E_i}}{Z}, \qquad Z = \sum_{j} g_j e^{-\beta E_j},$$

where $Z$ is the canonical partition function. When comparing two discrete macrostates—say a folded native ensemble $F$ and an unfolded ensemble $U$—the degeneracy ratio enters through the conformational entropy difference $\Delta S = k_B \ln(g_U / g_F)$. Incorporating solvent and chain entropy into the standard Helmholtz or Gibbs free energy difference $\Delta G^\circ = G_U^\circ - G_F^\circ = \Delta H^\circ - T \Delta S^\circ$ yields the equilibrium ratio of unfolded to folded populations:

$$\frac{P_U}{P_F} = \exp\!\left(-\frac{\Delta G^\circ}{RT}\right) = K_{\text{eq}}.$$

Because $P_F + P_U = 1$ in a strict two-state approximation (neglecting stable intermediates and aggregation), the folded fraction $f_F$ and unfolded fraction $f_U$ are:

$$f_F(T) = \frac{1}{1 + e^{-\Delta G^\circ(T)/(RT)}} = \frac{1}{1 + e^{(\Delta G_{\text{fold}}^\circ)/(RT)}}, \qquad \Delta G_{\text{fold}}^\circ = G_F^\circ - G_U^\circ = -\Delta G^\circ.$$

Notice the sign convention carefully: if folding is favorable, $\Delta G_{\text{fold}}^\circ < 0$ (while $\Delta G_{\text{unfold}}^\circ = \Delta G^\circ > 0$), so $f_F > 0.5$. At the thermal midpoint temperature $T_m$, where $f_F = f_U = 0.5$, $\Delta G^\circ(T_m) = 0$, implying $T_m = \Delta H^\circ / \Delta S^\circ$ when $\Delta C_p \approx 0$.

## 3. Van 't Hoff Sensitivity and Heat Capacity Curvature

Taking the derivative of $\ln K_{\text{eq}} = -\Delta G^\circ / (RT)$ with respect to $1/T$ yields the van 't Hoff relation:

$$\frac{d \ln K_{\text{eq}}}{d(1/T)} = -\frac{\Delta H^\circ}{R}.$$

In real proteins, folding buries nonpolar side chains from water, producing a nonzero heat capacity change upon unfolding ($\Delta C_p^\circ = C_{p,U}^\circ - C_{p,F}^\circ > 0$). Integrating $\Delta C_p^\circ$ introduces curvature into $\Delta G^\circ(T)$:

$$\Delta G^\circ(T) = \Delta H_m^\circ\left(1 - \frac{T}{T_m}\right) + \Delta C_p^\circ \left[(T - T_m) - T \ln\!\left(\frac{T}{T_m}\right)\right].$$

A consequence of $\Delta C_p^\circ > 0$ is cold denaturation: $\Delta G^\circ(T)$ can pass through zero both at a high melting temperature $T_m$ and at a low temperature below $273\text{ K}$ in supercooled or cosolvent-perturbed models.

## 4. Worked Example: Synthetic Two-State Domain Folding

Consider a fictional single-domain polypeptide `SynthFold-1` modeled as a strict two-state system with constant unfolding enthalpy $\Delta H^\circ = +120.0\text{ kJ/mol}$ and unfolding entropy $\Delta S^\circ = +0.360\text{ kJ/(mol}\cdot\text{K)}$ ($\Delta C_p^\circ = 0$ over the narrow modeled window).

1. **Midpoint temperature:** $T_m = \Delta H^\circ / \Delta S^\circ = 120.0 / 0.360 = 333.33\text{ K}$ ($60.2\,^\circ\text{C}$).
2. **Free energy at $T = 310.0\text{ K}$:** $\Delta G_{\text{unfold}}^\circ = 120.0 - 310.0(0.360) = +8.40\text{ kJ/mol}$.
3. **Dimensionless stability:** $RT = 8.31446 \times 10^{-3} \times 310.0 = 2.5775\text{ kJ/mol}$, so $\Delta G_{\text{unfold}}^\circ / (RT) = 8.40 / 2.5775 = 3.259$.
4. **Folded fraction:** $f_F = \frac{1}{1 + e^{-3.259}} = \frac{1}{1 + 0.03843} = 0.9630$ (96.3% folded).

If a point mutation in the synthetic model lowers $\Delta H^\circ$ to $110.0\text{ kJ/mol}$ without changing $\Delta S^\circ$, then $\Delta G_{\text{unfold}}^\circ(310\text{ K})$ drops to $-1.60\text{ kJ/mol}$ ($T_m = 305.6\text{ K}$), flipping $f_F$ to $1 / (1 + e^{+0.6208}) = 0.3496$. A $10\text{ kJ/mol}$ shift—roughly $3.9\,RT$—reverses the dominant macrostate.

## 5. Model Assumptions and Non-Operational Boundaries

Two-state Boltzmann models assume thermodynamic equilibrium, concentration-independent unimolecular transitions (no aggregation), and negligible intermediate states. Comparing calorimetric $\Delta H_{\text{cal}}$ against van 't Hoff $\Delta H_{\text{vH}}$ tests the two-state hypothesis: $\Delta H_{\text{vH}} / \Delta H_{\text{cal}} < 1$ indicates populated intermediates, whereas ratios above 1 point to oligomerization. All parameters above are synthetic teaching inputs; this lesson provides no laboratory assay protocol, protein-engineering specification, or clinical guidance.
