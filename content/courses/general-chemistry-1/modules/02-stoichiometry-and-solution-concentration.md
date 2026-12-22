# Stoichiometry and solution concentration

## Learning objectives

By the end of this lesson, you should be able to:

1. Use a balanced chemical equation as a mole-ratio map before converting amounts.
2. Identify a limiting reagent, calculate theoretical product, and use molarity and dilution relationships with units.

## Equations are quantitative maps

A chemical equation represents a proposed transformation. Before using it for a calculation, balance it so that each element and the net charge are conserved. The stoichiometric coefficients then give relative amounts in moles. They do not directly compare grams, liters of gas at unspecified conditions, or solution volumes. Convert a measured quantity to moles first, apply the coefficient ratio, and then convert to the requested unit.

For the balanced equation $2\,\mathrm{H}_2 + \mathrm{O}_2 \to 2\,\mathrm{H}_2\mathrm{O}$, the coefficient ratio says that $2\ \mathrm{mol}\ \mathrm{H}_2$ react with $1\ \mathrm{mol}\ \mathrm{O}_2$ to make $2\ \mathrm{mol}\ \mathrm{H}_2\mathrm{O}$. Writing the conversion factor explicitly tracks both species and units:

$$
2\,\mathrm{H}_2 + \mathrm{O}_2 \to 2\,\mathrm{H}_2\mathrm{O}, \qquad n_{\mathrm{H}_2\mathrm{O}} = n_{\mathrm{H}_2} \times \frac{2\ \mathrm{mol}\ \mathrm{H}_2\mathrm{O}}{2\ \mathrm{mol}\ \mathrm{H}_2}, \qquad n_i = n_{i,0} + \nu_i \xi.
$$

Here $\nu_i$ is the signed stoichiometric coefficient ($\nu_i < 0$ for reactants, $\nu_i > 0$ for products) and $\xi$ is the reaction extent in moles. The units cancel and the coefficient labels tell you which direction the factor converts. Reversing it is valid only if the numerator and denominator are also reversed. A mole ratio is not a mass ratio: hydrogen ($M_{\mathrm{H}_2} = 2.016\ \mathrm{g/mol}$) and oxygen ($M_{\mathrm{O}_2} = 32.00\ \mathrm{g/mol}$) have very different molar masses.

## Find the limiting reagent

When more than one reactant amount is supplied, convert each mass $m_r$ to moles via $n_{r,0} = m_r / M_r$. For each reactant, divide its initial mole amount by its positive stoichiometric consumption coefficient $|\nu_r|$. The smallest value is the maximum reaction extent $\xi_{\max}$ allowed by conservation before any reactant would go negative:

$$
\xi_{\max} = \min_{r \in \mathrm{reactants}} \left(\frac{n_{r,0}}{|\nu_r|}\right), \qquad n_{\mathrm{product,theo}} = \nu_{\mathrm{product}}\,\xi_{\max}.
$$

The reactant achieving $\xi_{\max}$ is limiting; the others are in excess, with leftover amount $n_{r,\mathrm{excess}} = n_{r,0} - |\nu_r|\xi_{\max}$. You can also calculate the possible product independently from each reactant and select the smaller product amount. Both methods are equivalent when the equation and units are correct.

For $4.0\ \mathrm{g}\ \mathrm{H}_2$ and $32.0\ \mathrm{g}\ \mathrm{O}_2$ in the equation above, convert masses to moles and compare reaction-extent limits:

$$
\begin{aligned}
n_{\mathrm{H}_2,0} &= \frac{4.0\ \mathrm{g}}{2.016\ \mathrm{g/mol}} \approx 1.984\ \mathrm{mol}, & \frac{n_{\mathrm{H}_2,0}}{2} &\approx 0.992\ \mathrm{mol}, \\
n_{\mathrm{O}_2,0} &= \frac{32.0\ \mathrm{g}}{32.00\ \mathrm{g/mol}} = 1.000\ \mathrm{mol}, & \frac{n_{\mathrm{O}_2,0}}{1} &= 1.000\ \mathrm{mol}.
\end{aligned}
$$

Because $0.992\ \mathrm{mol} < 1.000\ \mathrm{mol}$, hydrogen is limiting in this constructed calculation ($\xi_{\max} \approx 0.992\ \mathrm{mol}$). The equation forms two moles of water per mole of extent, so the theoretical amount is $n_{\mathrm{H}_2\mathrm{O}} = 2\xi_{\max} \approx 1.984\ \mathrm{mol}$, or a theoretical mass of $1.984\ \mathrm{mol} \times 18.015\ \mathrm{g/mol} \approx 35.74\ \mathrm{g}$ (about $35.7\ \mathrm{g}$; at two significant figures, that mass would be reported as $36\ \mathrm{g}$). When an actual recovered mass $m_{\mathrm{actual}}$ is measured alongside the conservation ceiling $m_{\mathrm{theoretical}}$, percent yield compares the two:

$$
\%\text{ yield} = \frac{m_{\mathrm{actual}}}{m_{\mathrm{theoretical}}} \times 100\%.
$$

A theoretical yield is a conservation-based maximum under the stated model; it is not a prediction that an actual process recovers that mass.

The “divide by coefficient” step is a compact comparison. It avoids guessing which mass looks smaller or simply choosing the reactant with fewer moles. If a reactant is absent, has the wrong physical state for the stipulated model, or participates in a different reaction, the supplied information may be insufficient. A limiting-reagent result is conditional on the balanced equation representing the reaction that actually occurs.

## Concentration and solution volume

Molarity, written $M$ (text form: M = n(solute) / V(solution)), is the amount of solute in moles divided by the total solution volume in liters:

$$
M = \frac{n_{\mathrm{solute}}}{V_{\mathrm{solution}}}, \qquad n_{\mathrm{solute}} = M \cdot V_{\mathrm{solution}}.
$$

The denominator is the final volume of the solution, not the volume of solvent before dissolving. Dimensional analysis makes the units visible: $(\mathrm{mol/L})(\mathrm{L}) = \mathrm{mol}$. For example, $(0.10\ \mathrm{mol/L})(0.300\ \mathrm{L}) = 0.030\ \mathrm{mol}$. Convert milliliters to liters ($1\ \mathrm{L} = 1000\ \mathrm{mL}$) before using the molarity definition unless both sides of a ratio use the same volume unit.

A dilution lowers concentration by adding solvent while the amount of dissolved solute stays fixed ($n_{\mathrm{solute},1} = n_{\mathrm{solute},2}$). Equating the solute amount before and after gives the dilution law C₁V₁ = C₂V₂:

$$
n_{\mathrm{solute},1} = n_{\mathrm{solute},2} \implies C_1 V_1 = C_2 V_2 \implies V_1 = \frac{C_2 V_2}{C_1}.
$$

This relation assumes no reaction, precipitation, transfer loss, or change in which solute is counted; it uses the final solution volume. For $V_2 = 300\ \mathrm{mL}$ of a $C_2 = 0.10\ \mathrm{M}$ target made from $C_1 = 1.5\ \mathrm{M}$ stock:

$$
V_1 = \frac{(0.10\ \mathrm{M})(300\ \mathrm{mL})}{1.5\ \mathrm{M}} = 20\ \mathrm{mL}.
$$

The $20\ \mathrm{mL}$ is the stock portion; the preparation is brought to a final volume of $300\ \mathrm{mL}$. It is not generally sound to assume that adding exactly $280\ \mathrm{mL}$ solvent produces exactly $300\ \mathrm{mL}$ solution, because volumes need not be additive.

The same concentration relation supports reaction calculations. If a known volume and molarity of a solution react, first compute dissolved moles via $n = M V$. Then use the balanced equation to convert those moles to another reactant or product amount. Keep concentration conversion and chemical stoichiometry as separate steps so the units reveal which operation is happening.

## A reliable calculation sequence

1. Write or verify the balanced equation, including physical states or charge when they affect the model.
2. Convert each supplied mass, solution volume, or particle count to moles using an appropriate conversion ($n = m/M$ or $n = MV$).
3. Use coefficient ratios $\nu_{\mathrm{target}}/\nu_{\mathrm{source}}$ in the direction needed; cancel units at each step.
4. For multiple reactants, compare amount divided by coefficient ($n_{r,0}/|\nu_r|$) or compare candidate product amounts.
5. Convert the final amount to mass, volume, or concentration only after the mole relationship is complete.
6. Check that the answer has the requested dimensions and a sensible magnitude; round only at the reporting step.

This sequence also helps diagnose errors. A mass-to-mass coefficient ratio usually signals that molar mass was skipped. A concentration calculation in which milliliters are treated as liters is off by a factor of one thousand ($10^3$). A dilution answer larger than the final volume or a stock volume inconsistent with target concentration deserves a second check. The units and conservation statements are part of the model, not decorative annotations.

## Common errors and limits

- Do not balance an equation by changing subscripts in chemical formulas; coefficients change the number of formula units.
- Do not use coefficients as ratios of grams. Convert mass to moles first.
- Do not identify the limiting reagent by selecting the smallest raw mass or mole count; compare stoichiometric amounts $n_{r,0}/|\nu_r|$.
- Do not confuse theoretical yield with actual recovered product.
- Do not substitute solvent volume for final solution volume in a molarity calculation.
- Do not apply C₁V₁ = C₂V₂ ($C_1 V_1 = C_2 V_2$) across a reaction or loss of solute without adding the missing material balance.
- Significant-figure and uncertainty rules depend on stated measurements and reporting policy; preserve guard digits during calculation and report to the precision justified by the inputs.

The examples are calculations from stated values, not laboratory instructions or a chemical-handling recommendation. Real reactions can have incomplete conversion, side reactions, measurement uncertainty and recovery losses that are absent from the ideal material-balance model.

## Further study

OpenStax, *Chemistry 2e*, provides the linked primary sections [3.3, Molarity](https://openstax.org/books/chemistry-2e/pages/3-3-molarity), [4.3, Reaction Stoichiometry](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry), and [4.4, Reaction Yields](https://openstax.org/books/chemistry-2e/pages/4-4-reaction-yields). These are link-only references; no source text, problem, figure or data set is reproduced here.
