# Thermochemistry and state functions

## Learning objectives

By the end of this lesson, you should be able to:

1. Use a stated first-law sign convention to interpret heat flow and reaction enthalpy.
2. Calculate reaction enthalpy from standard enthalpies of formation and balanced-equation coefficients.

## Define the system before assigning a sign

Thermochemistry tracks energy changes during chemical and physical processes. First choose a system, the part being studied, and identify its surroundings. For a reacting mixture, the reaction mixture is often the system; the solution, vessel and room may be part or all of its surroundings depending on the measurement model.

This lesson uses the IUPAC chemistry sign convention ΔU = q + w:

$$
\Delta U = q + w, \qquad w = -\int_{V_1}^{V_2} P_{\mathrm{ext}}\,\mathrm{d}V = -P_{\mathrm{ext}}\Delta V \quad (\text{constant } P_{\mathrm{ext}}).
$$

Heat $q$ is positive when energy enters the system as heat. Work $w$ is positive when the surroundings do work on the system. Expansion ($\Delta V > 0$) against an external pressure $P_{\mathrm{ext}}$ is work done by the system, so it contributes negative $w$ under this convention. The first law is an energy balance: energy is conserved across the boundary even though it can move as heat or work. A sign has meaning only after the system and convention are stated.

Exothermic ($q < 0$) describes heat leaving the reacting system under the specified conditions; endothermic ($q > 0$) describes heat entering it. In an insulated calorimetry model, heat gained by the surroundings balances heat lost by the reaction ($q_{\mathrm{reaction}} + q_{\mathrm{surroundings}} = 0$). Thus q_reaction = −q_surroundings when the defined components account for the exchange. A thermometer usually reports the surroundings’ temperature change $\Delta T = T_{\mathrm{final}} - T_{\mathrm{initial}}$, not the sign of the reaction heat directly.

## Calorimetry connects temperature to heat

For a sample with mass $m$, specific heat capacity $c$, and temperature change $\Delta T$, the simple model is q = m c ΔT, combined with the isolated-boundary balance:

$$
q_{\mathrm{surroundings}} = m c \Delta T, \qquad q_{\mathrm{reaction}} = -q_{\mathrm{surroundings}} = -m c \Delta T.
$$

Here $\Delta T = T_f - T_i$ means final temperature minus initial temperature. If the solution warms ($\Delta T > 0$), its $q$ is positive; under the idealized isolated-cup assumption, the reaction released that heat and has negative $q$. If the solution cools ($\Delta T < 0$), the signs reverse.

Consider explicitly synthetic values: $m = 100.0\ \mathrm{g}$ of solution with $c = 4.184\ \mathrm{J\cdot g^{-1}\cdot{}^\circ C^{-1}}$ warms by $\Delta T = +2.50\,^\circ\mathrm{C}$:

$$
q_{\mathrm{soln}} = (100.0\ \mathrm{g})\!\left(4.184\ \frac{\mathrm{J}}{\mathrm{g\cdot{}^\circ C}}\right)\!(2.50\,^\circ\mathrm{C}) = 1{,}046\ \mathrm{J} \approx 1.05\ \mathrm{kJ}, \qquad q_{\mathrm{rxn}} = -q_{\mathrm{soln}} \approx -1.05\ \mathrm{kJ}.
$$

If heat exchange with the room is negligible and the cup absorbs negligible heat, the reaction heat is approximately $-1.05\ \mathrm{kJ}$ at the precision of the inputs. If the calorimeter itself absorbs appreciable heat, include its heat capacity $C_{\mathrm{cal}}$ so that $q_{\mathrm{surroundings}} = (m c + C_{\mathrm{cal}})\Delta T$; if the apparatus leaks heat, the simple balance is incomplete. These values illustrate unit and sign reasoning and are not measurements.

Mass and specific heat capacity must match the material whose temperature change is used. A solution’s mass is not automatically the same as the mass of solvent alone, and a coffee-cup calorimeter is not perfectly isolated. State which heat capacities and components are included rather than treating a measured temperature as a direct reaction enthalpy.

## Enthalpy is a state function

Internal energy $U$ and enthalpy $H$ are properties of a system’s state. Enthalpy is defined by $H \equiv U + PV$. At constant pressure ($P = P_{\mathrm{ext}} = \text{const.}$) with only pressure–volume work ($w = -P\Delta V$), substituting the first law $\Delta U = q_p - P\Delta V$ yields the constant-pressure heat relation q_p = ΔH:

$$
H \equiv U + PV \implies \Delta H = \Delta U + P\Delta V = (q_p - P\Delta V) + P\Delta V = q_p.
$$

This connection makes enthalpy convenient for many reactions performed near constant atmospheric pressure. A constant-volume bomb-calorimeter measurement ($\Delta V = 0 \implies w = 0$) has different boundary conditions and reports $q_V = \Delta U$ rather than $q_p = \Delta H$.

Because $U$ and $H$ are state functions, their changes depend only on initial and final states, not on the route between them. Heat $q$ and work $w$ are path-dependent transfers: two different pathways between the same states can exchange different amounts of $q$ and $w$ while giving the same $\Delta U$. Hess’s law is a practical consequence of the state-function property for reaction enthalpy:

$$
\Delta H_{\mathrm{overall}} = \sum_{k} \alpha_k \Delta H_k.
$$

If balanced equations are reversed ($\alpha_k < 0$), scaled ($|\alpha_k| \ne 1$), and added to produce a target equation, reverse the sign of the corresponding $\Delta H_k$, scale $\Delta H_k$ with every coefficient, and add the adjusted enthalpy changes.

Do not confuse the sign of $\Delta H$ with the speed of a reaction or with its spontaneity. Enthalpy change describes an energy difference under stated conditions. A negative value says the system’s enthalpy decreased; it does not say how fast the transformation occurs or whether it proceeds without other energetic and environmental considerations.

## Formation enthalpies calculate a reaction change

The standard enthalpy of formation, $\Delta H_f^\circ$, is the enthalpy change for forming one mole of a substance from its elements in their reference forms under the stated standard-state convention. An element in its standard reference form has $\Delta H_f^\circ = 0$ by definition. By Hess’s law, a balanced reaction’s standard enthalpy change (text form: ΔH_rxn° = ΣνΔH_f°(products) − ΣνΔH_f°(reactants)) is calculated as

$$
\Delta H_{\mathrm{rxn}}^\circ = \sum_{i \in \mathrm{products}} \nu_i\,\Delta H_f^\circ(i) - \sum_{j \in \mathrm{reactants}} \nu_j\,\Delta H_f^\circ(j).
$$

The stoichiometric coefficient $\nu$ weights each formation value. Keep the products-minus-reactants order visible; reversing it reverses the sign. The result corresponds to the balanced reaction as written. If every coefficient is doubled, the reaction enthalpy is doubled as well.

For the first practice calculation, the sum for products is $-620\ \mathrm{kJ/mol}$ and the sum for reactants is $-410\ \mathrm{kJ/mol}$. Subtracting gives $\Delta H_{\mathrm{rxn}}^\circ = -620 - (-410) = -210\ \mathrm{kJ/mol}$. The negative sign indicates an exothermic reaction in the stated standard-state convention.

For methane combustion as written, $\mathrm{CH}_4(g) + 2\,\mathrm{O}_2(g) \to \mathrm{CO}_2(g) + 2\,\mathrm{H}_2\mathrm{O}(l)$, use $\Delta H_f^\circ$ values of $-74.8\ \mathrm{kJ/mol}$ for $\mathrm{CH}_4$, $-393.5\ \mathrm{kJ/mol}$ for $\mathrm{CO}_2$, and $-285.8\ \mathrm{kJ/mol}$ for liquid water; $\mathrm{O}_2(g)$ in its standard reference form contributes zero:

$$
\begin{aligned}
\Delta H_{\mathrm{rxn}}^\circ &= \bigl[-393.5 + 2(-285.8)\bigr] - \bigl[-74.8 + 2(0)\bigr]\ \mathrm{kJ/mol} \\
&= (-965.1) - (-74.8)\ \mathrm{kJ/mol} = -890.3\ \mathrm{kJ/mol}.
\end{aligned}
$$

The products sum to $-965.1\ \mathrm{kJ/mol}$ of reaction and the reactants sum to $-74.8\ \mathrm{kJ/mol}$ of reaction, giving $-890.3\ \mathrm{kJ/mol}$ of reaction as written. The value is not a rate, and it does not apply unchanged to gaseous water or different reference states.

## Common errors and limits

- Do not use a heat sign without first naming the system and the sign convention ($\Delta U = q + w$).
- Do not assign the solution’s heat directly to the reaction; under the ideal isolated model their signs are opposite ($q_{\mathrm{rxn}} = -q_{\mathrm{soln}}$).
- Do not use q_p = ΔH ($q_p = \Delta H$) for any boundary condition. The relation assumes constant pressure and only pressure–volume work.
- Do not treat heat $q$ or work $w$ as state functions; only the net state change ($\Delta U$, $\Delta H$) is route-independent.
- Do not reverse products and reactants in the formation-enthalpy equation or omit stoichiometric coefficients $\nu_i$.
- Do not infer rate, safety or spontaneity from a negative reaction enthalpy alone.
- Report the requested units and preserve guard digits during arithmetic; precision depends on the supplied data and reporting policy.

The calorimetry values above are synthetic. The lesson provides calculation models, not experimental instructions or a heat-source procedure.

## Further study

OpenStax, *Chemistry 2e*, provides the linked primary sections [5.2, Calorimetry](https://openstax.org/books/chemistry-2e/pages/5-2-calorimetry) and [5.3, Enthalpy](https://openstax.org/books/chemistry-2e/pages/5-3-enthalpy). These are link-only references; no source text, problem, figure or data set is reproduced here.
