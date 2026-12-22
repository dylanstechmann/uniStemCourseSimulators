# Reaction extents and solution accounting

## Learning objectives

1. Balance equations and use stoichiometric extent to identify a limiting reactant.
2. Calculate theoretical yield, excess material and a measured-yield comparison.
3. Account for dissolved ions, precipitation assumptions and remaining concentrations.

## Balance atoms and charge

A balanced equation conserves each element and net electrical charge. Change coefficients, not chemical subscripts, to balance a specified reaction. For $\mathrm{N}_2 + 3\,\mathrm{H}_2 \to 2\,\mathrm{NH}_3$, each reaction event uses one nitrogen molecule and three hydrogen molecules to form two ammonia molecules. The same coefficients apply to molar amounts. The equation does not specify a laboratory synthesis method, reaction rate or equilibrium conversion.

Stoichiometric extent $\xi$ (in moles) is a common progress variable. Every species amount updates linearly while remaining nonnegative:

$$
n_i(\xi) = n_{i,0} + \nu_i \xi \ge 0 \quad \forall i \implies 0 \le \xi \le \xi_{\max} = \min_{\nu_i < 0}\!\left(\frac{n_{i,0}}{-\nu_i}\right).
$$

Here the signed stoichiometric coefficient $\nu_i$ is negative for a reactant and positive for a product. The maximum stoichiometric extent $\xi_{\max}$ is the smallest initial-reactant amount divided by its positive consumption coefficient $-\nu_i$, assuming the proposed reaction goes to that limit and no other process intervenes.

For the synthetic initial amounts $n_{\mathrm{N}_2,0} = 0.8\ \mathrm{mol}$ and $n_{\mathrm{H}_2,0} = 1.8\ \mathrm{mol}$ in $\mathrm{N}_2 + 3\,\mathrm{H}_2 \to 2\,\mathrm{NH}_3$:

$$
\xi_{\max} = \min\!\left(\frac{0.8\ \mathrm{mol}}{1},\ \frac{1.8\ \mathrm{mol}}{3}\right) = \min(0.8,\ 0.6)\ \mathrm{mol} = 0.6\ \mathrm{mol}.
$$

Hydrogen limits, giving $\xi_{\max} = 0.6\ \mathrm{mol}$, theoretical ammonia amount $n_{\mathrm{NH}_3} = 2\xi_{\max} = 1.2\ \mathrm{mol}$, and remaining excess nitrogen $n_{\mathrm{N}_2,\mathrm{rem}} = 0.8 - 0.6 = 0.2\ \mathrm{mol}$. Choosing the reactant with fewer grams or simply fewer moles can give the wrong limiting reagent because coefficients and molar masses differ.

## Yield and mass checks

Use the stipulated rounded molar masses $M_{\mathrm{N}_2} = 28.0\ \mathrm{g/mol}$, $M_{\mathrm{H}_2} = 2.0\ \mathrm{g/mol}$, and $M_{\mathrm{NH}_3} = 17.0\ \mathrm{g/mol}$ in this paper example. Conservation of mass requires the consumed reactant mass to match the theoretical product mass identically:

$$
\begin{aligned}
m_{\mathrm{NH}_3,\mathrm{theo}} &= (1.2\ \mathrm{mol})(17.0\ \mathrm{g/mol}) = 20.4\ \mathrm{g}, \\
m_{\mathrm{consumed}} &= (0.6\ \mathrm{mol})(28.0\ \mathrm{g/mol}) + (1.8\ \mathrm{mol})(2.0\ \mathrm{g/mol}) = 16.8\ \mathrm{g} + 3.6\ \mathrm{g} = 20.4\ \mathrm{g}.
\end{aligned}
$$

The unused nitrogen mass is $(0.2\ \mathrm{mol})(28.0\ \mathrm{g/mol}) = 5.6\ \mathrm{g}$. This check follows the specified simplified masses and balanced reaction.

If a synthetic reported product mass is $m_{\mathrm{actual}} = 15.3\ \mathrm{g}$, the percent yield compares actual recovery to the stoichiometric ceiling:

$$
\%\text{ yield} = \frac{m_{\mathrm{actual}}}{m_{\mathrm{theoretical}}} \times 100\% = \frac{15.3\ \mathrm{g}}{20.4\ \mathrm{g}} \times 100\% = 75\%.
$$

A lower recovered mass could reflect incomplete conversion, other reactions or recovery loss; the number alone does not distinguish them. A reported yield above $100\%$ does not prove extra matter was created. It can indicate impurities, retained solvent, incorrect composition or a calculation problem.

Stoichiometric theoretical yield is a model ceiling for the stated reactants and product. It is not a prediction of actual kinetics or equilibrium behavior. The later equilibrium lesson shows why reactants can remain even when the bookkeeping would allow more product. Keep “available according to coefficients” distinct from “actually converted in a particular process.”

## Ionic species and a hypothetical precipitate

Consider the constructed net ionic reaction $\mathrm{M}^{2+}(aq) + \mathrm{X}^{2-}(aq) \to \mathrm{MX}(s)$. It conserves both atoms and charge ($+2 + (-2) = 0$) and forms one formula unit per pair of ions. Suppose a paper mixture combines $V_1 = 100\ \mathrm{mL} = 0.100\ \mathrm{L}$ of $0.020\ \mathrm{mol/L}\ \mathrm{M}^{2+}$ with $V_2 = 150\ \mathrm{mL} = 0.150\ \mathrm{L}$ of $0.010\ \mathrm{mol/L}\ \mathrm{X}^{2-}$. Assume quantitative precipitation, additive solution volumes ($V_{\mathrm{total}} = V_1 + V_2 = 0.250\ \mathrm{L}$), and no competing equilibria:

$$
\begin{aligned}
n_{\mathrm{M}^{2+},0} &= (0.020\ \mathrm{mol/L})(0.100\ \mathrm{L}) = 0.0020\ \mathrm{mol}, \\
n_{\mathrm{X}^{2-},0} &= (0.010\ \mathrm{mol/L})(0.150\ \mathrm{L}) = 0.0015\ \mathrm{mol}, \\
\xi_{\max} &= \min(0.0020,\ 0.0015)\ \mathrm{mol} = 0.0015\ \mathrm{mol}.
\end{aligned}
$$

Thus $\mathrm{X}^{2-}$ limits, forming $0.0015\ \mathrm{mol}\ \mathrm{MX}(s)$. If the stipulated molar mass of this hypothetical solid is $200.0\ \mathrm{g/mol}$, its theoretical mass is $(0.0015\ \mathrm{mol})(200.0\ \mathrm{g/mol}) = 0.300\ \mathrm{g}$. The excess $\mathrm{M}^{2+}$ amount is $0.0020 - 0.0015 = 0.0005\ \mathrm{mol}$ in final volume $V_{\mathrm{total}} = 0.250\ \mathrm{L}$, giving the surviving concentration:

$$
[\mathrm{M}^{2+}]_{\mathrm{final}} = \frac{n_{\mathrm{M}^{2+},0} - \xi_{\max}}{V_1 + V_2} = \frac{0.0005\ \mathrm{mol}}{0.250\ \mathrm{L}} = 0.0020\ \mathrm{mol/L} = 2.0\ \mathrm{mM}.
$$

The remaining concentration uses the final mixed volume, not the original $100\ \mathrm{mL}$ alone. The symbols $\mathrm{M}$ and $\mathrm{X}$ are invented species for accounting, not a recommendation to combine actual reagents.

The spectator counterions needed for overall solution electroneutrality are omitted from the net ionic equation, but they have not disappeared from the mixture. A full ionic equation would include them on both sides before cancellation. A solid formation model also needs a solubility or equilibrium justification before being applied to a real system; “quantitative precipitation” is an explicit assumption here, not a universal property of every pair of ions.

## Dilution is not reaction

In dilution without reaction or material loss, solute amount is conserved and $C_1 V_1 = C_2 V_2$. In a reacting mixture, use mole accounting first ($n_i = n_{i,0} + \nu_i \xi$) and then divide surviving amounts by final volume $V_{\mathrm{total}}$. Applying the dilution equation to a species consumed by reaction ignores its changing amount. Conversely, a concentration decrease by volume expansion does not prove chemical consumption.

For the hypothetical precipitation example, comparing pure dilution against reaction into the same final volume $V_{\mathrm{total}} = 0.250\ \mathrm{L}$ separates volume expansion from chemical consumption:

$$
[\mathrm{M}^{2+}]_{\mathrm{dilution}} = \frac{C_1 V_1}{V_1 + V_2} = \frac{0.0020\ \mathrm{mol}}{0.250\ \mathrm{L}} = 8.0\ \mathrm{mM} \ne 2.0\ \mathrm{mM} = [\mathrm{M}^{2+}]_{\mathrm{final}}.
$$

Without reaction, $\mathrm{M}^{2+}$ would drop to $8\ \mathrm{mM}$ purely by dilution; the stated reaction consumes $0.0015\ \mathrm{mol}$ and leaves $2\ \mathrm{mM}$ instead. Both calculations use the same final volume, but different conserved or consumed amounts. That comparison makes the reaction assumption visible.

## Worked example

For $\mathrm{N}_2 + 3\,\mathrm{H}_2 \to 2\,\mathrm{NH}_3$, compare extent limits $0.8$ and $0.6\ \mathrm{mol}$, choose $\xi_{\max} = 0.6\ \mathrm{mol}$ and obtain $1.2\ \mathrm{mol}$ product plus $0.2\ \mathrm{mol}$ unused nitrogen. Convert product using the supplied $17.0\ \mathrm{g/mol}$ to get $20.4\ \mathrm{g}$, then compare synthetic recovery $15.3\ \mathrm{g}$ for $75\%$ yield. For the separate ionic example, compare $0.0020$ and $0.0015\ \mathrm{mol}$, form $0.0015\ \mathrm{mol}$ solid and divide excess $0.0005\ \mathrm{mol}$ by the combined $0.250\ \mathrm{L}$ to obtain $2\ \mathrm{mM}$. No physical experiment is implied by either calculation.

## Common mistakes and checks

Do not alter subscripts to balance an equation. Do not identify a limiting reactant without dividing by consumption coefficients ($n_{i,0}/|\nu_i|$). Do not use initial volume $V_1$ for a final-mixture concentration. Include all required spectator species when checking full charge balance. Separate theoretical yield, actual conversion and recovered product purity.

## Limits of this lesson

Amounts, yields and hypothetical precipitate properties are synthetic. Completion and additive-volume assumptions simplify the examples. No chemical handling or synthesis protocol is supplied. Practice checks selected amounts and interpretations rather than a complete experimental mass balance. Original instruction has substantial AI assistance; the package remains partial, unreviewed and formative-only.
