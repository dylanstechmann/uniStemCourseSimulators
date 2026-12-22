# Molecular shape, polarity and where a molecule goes: solubility, partitioning and the energy of dissolving

Whether a molecule dissolves in water, sticks in a lipid membrane, or heats or cools a solution as it dissolves follows from its bonds and shape. Bond polarity and molecular geometry decide whether a molecule has a net dipole; intermolecular forces decide what it mixes with; an equilibrium constant summarizes how it distributes between water and an oily phase; and energy conservation measures the heat of dissolving. This lesson connects those ideas with synthetic numbers.

## Learning objectives

By the end of this lesson, you should be able to:

1. Predict whether a molecule is polar from bond polarity and geometry and relate polarity and hydrogen bonding to solubility.
2. Use a partition coefficient (an equilibrium constant) to compute how a solute distributes between octanol and water.
3. Apply energy conservation in a simple calorimeter to obtain an enthalpy of solution, and predict how temperature shifts the dissolution equilibrium.

## Polarity from bonds and shape

A bond between atoms of different electronegativity carries a bond dipole moment $\vec{\mu}_i$. Whether the molecule has a net dipole moment depends on geometry, because bond dipoles add as vectors:

$$
\vec{\mu}_{\mathrm{net}} = \sum_{i} \vec{\mu}_i, \qquad \left|\vec{\mu}_{\mathrm{net}}\right| = 2\mu_{\mathrm{bond}}\cos\!\left(\frac{\theta}{2}\right) \quad (\text{two identical bonds at angle } \theta).
$$

Carbon dioxide ($\mathrm{CO}_2$) has two polar $\mathrm{C{=}O}$ bonds, but it is linear ($\theta = 180^\circ$, $\cos 90^\circ = 0$), so the dipoles cancel ($\vec{\mu}_{\mathrm{net}} = \vec{0}$) and the molecule is nonpolar. Water ($\mathrm{H}_2\mathrm{O}$) has two polar $\mathrm{O{-}H}$ bonds in a bent shape ($\theta \approx 104.5^\circ$, $\cos 52.25^\circ \approx 0.612$), so the dipoles add and water is strongly polar. VSEPR theory predicts these shapes from the number of electron domains around the central atom: two bonding domains and two lone pairs on oxygen give a bent molecule.

Polar molecules, and especially those that can donate or accept hydrogen bonds ($\mathrm{O{-}H}$, $\mathrm{N{-}H}$ groups and lone pairs on $\mathrm{O}$ or $\mathrm{N}$), dissolve well in water. Molecules dominated by $\mathrm{C{-}H}$ bonds are nonpolar and mix with oils and the interior of lipid membranes. "Like dissolves like" is a summary of the free-energy balance between breaking and making intermolecular interactions.

## Partitioning: an equilibrium between two phases

When a solute is shaken with water and octanol (a standard model of a lipid-like phase) and allowed to settle, its equilibrium concentrations $c_o = [\mathrm{solute}]_{\mathrm{octanol}}$ and $c_w = [\mathrm{solute}]_{\mathrm{water}}$ reach a fixed dimensionless ratio:

$$
K_{\mathrm{ow}} = \frac{[\mathrm{solute}]_{\mathrm{octanol}}}{[\mathrm{solute}]_{\mathrm{water}}} = \frac{c_o}{c_w}, \qquad \log P = \log_{10} K_{\mathrm{ow}}.
$$

To find the fraction of total solute molecules remaining in the aqueous phase when phase volumes are $V_w$ and $V_o$, combine total amount conservation $n_{\mathrm{total}} = n_w + n_o = c_w V_w + c_o V_o$ with $c_o = K_{\mathrm{ow}} c_w$:

$$
f_w = \frac{n_w}{n_w + n_o} = \frac{c_w V_w}{c_w V_w + K_{\mathrm{ow}} c_w V_o} = \frac{V_w}{V_w + K_{\mathrm{ow}} V_o} = \frac{1}{1 + K_{\mathrm{ow}}(V_o / V_w)}.
$$

For a synthetic solute with $K_{\mathrm{ow}} = 100$ ($\log P = 2$), equal volumes of the two phases ($V_o = V_w$) leave a fraction $f_w = 1/(1 + 100) \approx 0.0099$ in the water. With unequal volumes, the amount (not the concentration) matters: in $V_w = 100\ \mathrm{mL}$ water and $V_o = 10\ \mathrm{mL}$ octanol, the water fraction is

$$
f_w = \frac{100}{100 + 100 \times 10} = \frac{100}{1100} \approx 0.0909.
$$

$\log P$ is used to anticipate whether a molecule can cross membranes passively, whether it will be lost into plastics or lipids in a culture, and how it will behave in extraction steps.

## Energy of dissolving: calorimetry

In a coffee-cup calorimeter (an insulated cup at constant pressure), heat that leaves or enters the solution comes from the dissolution itself. Energy conservation gives $q_{\mathrm{solution}} = m_{\mathrm{total}} c \Delta T$, reaction heat $q_{\mathrm{rxn}} = -q_{\mathrm{solution}}$, and molar enthalpy of solution $\Delta H_{\mathrm{soln}}$:

$$
q_{\mathrm{solution}} = m_{\mathrm{total}} c \Delta T, \qquad q_{\mathrm{rxn}} = -q_{\mathrm{solution}}, \qquad \Delta H_{\mathrm{soln}} = \frac{q_{\mathrm{rxn}}}{n_{\mathrm{solute}}}.
$$

**Synthetic run:** $5.35\ \mathrm{g}$ of ammonium chloride ($M = 53.49\ \mathrm{g/mol}$, so $n_{\mathrm{solute}} = 5.35 / 53.49 = 0.1000\ \mathrm{mol}$) dissolves in $100\ \mathrm{g}$ water. The temperature falls by $\Delta T = -3.30\,^\circ\mathrm{C}$. With $c \approx 4.18\ \mathrm{J\cdot g^{-1}\cdot{}^\circ C^{-1}}$ and total mass $m_{\mathrm{total}} = 105.35\ \mathrm{g}$:

$$
q_{\mathrm{solution}} = (105.35\ \mathrm{g})\!\left(4.18\ \frac{\mathrm{J}}{\mathrm{g\cdot{}^\circ C}}\right)\!(-3.30\,^\circ\mathrm{C}) \approx -1{,}453\ \mathrm{J}, \qquad \Delta H_{\mathrm{soln}} = \frac{+1{,}453\ \mathrm{J}}{0.1000\ \mathrm{mol}} \approx +14.5\ \mathrm{kJ/mol}.
$$

The dissolution absorbed $1{,}453\ \mathrm{J}$, so $\Delta H_{\mathrm{soln}} = +14.5\ \mathrm{kJ/mol}$: endothermic. Cold packs use this effect.

## Temperature and the dissolution equilibrium

For an endothermic process ($\Delta H_{\mathrm{soln}}^\circ > 0$), Le Châtelier's principle—and quantitatively the van 't Hoff equation—shows that raising temperature $T$ increases the dissolution equilibrium constant $K$:

$$
\frac{\mathrm{d}\ln K}{\mathrm{d}T} = \frac{\Delta H_{\mathrm{soln}}^\circ}{R T^2}, \qquad \ln\!\left(\frac{K(T_2)}{K(T_1)}\right) = -\frac{\Delta H_{\mathrm{soln}}^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \quad (\text{constant } \Delta H_{\mathrm{soln}}^\circ).
$$

Thus solubility increases with temperature for endothermic dissolutions ($\Delta H_{\mathrm{soln}}^\circ > 0$) and falls with temperature for exothermic dissolutions ($\Delta H_{\mathrm{soln}}^\circ < 0$). Gases dissolving in water are usually exothermic, which is why warm medium holds less oxygen than cold medium.

## Common mistakes

- Concluding a molecule is polar because it has polar bonds, without checking vector symmetry ($\sum_i \vec{\mu}_i$).
- Using the mass of water alone instead of the total solution mass $m_{\mathrm{total}}$ in the calorimetry (a small error here, larger for concentrated solutions).
- Getting the sign wrong: a temperature drop ($\Delta T < 0$) means the dissolution absorbed heat ($\Delta H_{\mathrm{soln}} > 0$).
- Treating $\log P$ as a percent or confusing concentration ratios $c_o / c_w$ with amount fractions $f_w$ when phase volumes differ.

## Worked example

**Problem.** A culture medium contains a synthetic compound with $\log P = 3$. If a $V_o = 10\ \mathrm{mL}$ plastic-and-lipid phase in contact with $V_w = 100\ \mathrm{mL}$ of medium behaved like octanol, what fraction of the compound would remain in the medium?

**Step 1.** Convert $\log P$ to the linear partition ratio: $K_{\mathrm{ow}} = 10^3 = 1{,}000$.

**Step 2.** Apply amount conservation across the unequal phase volumes:

$$
f_w = \frac{V_w}{V_w + K_{\mathrm{ow}} V_o} = \frac{100}{100 + 1000 \times 10} = \frac{100}{10{,}100} \approx 0.0099,
$$

about $1\%$.

**Step 3.** The model is crude, but the arithmetic warns that strongly lipophilic compounds can be depleted from medium by small lipid-rich or plastic volumes, so measured, not nominal, concentrations should be reported.

## Limits of this lesson

All values are synthetic. Octanol is only a model of membranes; ionizable molecules partition depending on $\mathrm{pH}$ (see the buffers lesson), and calorimetry here ignores heat lost to the cup.
