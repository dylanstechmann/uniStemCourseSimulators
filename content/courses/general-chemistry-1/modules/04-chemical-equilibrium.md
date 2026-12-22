# Chemical equilibrium

## Learning objectives

By the end of this lesson, you should be able to:

1. Interpret the reaction quotient $Q$ and equilibrium constant $K$ for a reaction at a stated temperature.
2. Predict the direction of net change by comparing $Q$ with $K$.

## Equilibrium is dynamic

A reversible reaction can proceed in both directions. In a closed system at equilibrium, the forward and reverse reaction rates are equal ($r_{\mathrm{forward}} = r_{\mathrm{reverse}}$). Molecules continue reacting in both directions, but the macroscopic concentrations remain constant because neither direction has a net rate advantage. Equilibrium is not a stopped reaction, and constant concentrations do not mean reactants and products are present in equal amounts.

The equilibrium composition depends on the reaction and conditions. Some systems contain mostly products at equilibrium ($K \gg 1$); others contain mostly reactants ($K \ll 1$). The equilibrium constant $K$ describes the composition relationship at equilibrium for a particular balanced reaction and temperature $T$. Its magnitude does not tell how quickly equilibrium is reached. A very large $K$ can describe a reaction that approaches equilibrium slowly; rate requires kinetic information.

## Build the reaction quotient from the equation

For a balanced reversible reaction $a\mathrm{A} + b\mathrm{B} \rightleftharpoons c\mathrm{C} + d\mathrm{D}$, the concentration-based reaction quotient $Q_c$ places product concentrations in the numerator and reactant concentrations in the denominator, each raised to its stoichiometric coefficient:

$$
a\mathrm{A} + b\mathrm{B} \rightleftharpoons c\mathrm{C} + d\mathrm{D}, \qquad Q_c = \frac{[\mathrm{C}]^c [\mathrm{D}]^d}{[\mathrm{A}]^a [\mathrm{B}]^b}, \qquad K_c = \left. Q_c \right|_{\mathrm{eq}}.
$$

The same mass-action expression can be evaluated for a mixture before it reaches equilibrium. At equilibrium, its value is $K_c$. Thus $Q$ describes the mixture’s present composition, while $K$ is the equilibrium target at the stated temperature. They use the same expression for a given reaction, but they need not have the same numerical value at an arbitrary moment.

For gas-phase reactions, equilibrium is also written in terms of partial pressures $P_i$ to form $K_p$. Substituting the ideal-gas relation $P_i = [\mathrm{i}]\,RT$ (using unit-consistent standard states) connects $K_p$ and $K_c$ through the change in gaseous stoichiometric coefficients $\Delta n_g = (c + d) - (a + b)$:

$$
K_p = \frac{P_{\mathrm{C}}^c P_{\mathrm{D}}^d}{P_{\mathrm{A}}^a P_{\mathrm{B}}^b} = K_c (RT)^{\Delta n_g}, \qquad \Delta n_g = \sum_{\mathrm{products,gas}} \nu_i - \sum_{\mathrm{reactants,gas}} \nu_j.
$$

For $\mathrm{N}_2\mathrm{O}_4(g) \rightleftharpoons 2\,\mathrm{NO}_2(g)$, the concentration quotient (text form: Q_c = [NO₂]²/[N₂O₄]) and its algebraic scaling rules are:

$$
Q_c = \frac{[\mathrm{NO}_2]^2}{[\mathrm{N}_2\mathrm{O}_4]}, \qquad K_{\mathrm{rev}} = K^{-1}, \qquad K_{\text{scaled by } m} = K^m, \qquad K_{\mathrm{sum}} = K_1 K_2.
$$

The coefficient $2$ becomes an exponent; it does not become a multiplier outside the concentration. For a heterogeneous equilibrium, a pure solid or liquid is not included as a concentration term in the introductory expression because its activity is treated as constant ($a = 1$). Aqueous species and gases are represented using the corresponding concentration- or pressure-based form. This lesson uses the standard introductory concentration model and does not derive activity corrections for nonideal solutions.

If a reaction is reversed, its equilibrium constant is inverted ($K_{\mathrm{rev}} = 1/K$). If all coefficients are multiplied by a factor $m$, the corresponding equilibrium expression is raised to that power and $K$ becomes $K^m$. When two compatible reactions are added, their equilibrium constants multiply ($K_{\mathrm{sum}} = K_1 K_2$). Always begin with the exact balanced equation and phase labels rather than memorizing a formula without its reaction.

## Compare Q with K

At a fixed temperature, the comparison between $Q$ and $K$ indicates the direction of net change:

| Comparison | Present mixture | Predicted net change |
| --- | --- | --- |
| $Q < K$ | The product-to-reactant ratio is below its equilibrium value. | Forward, toward products, until $Q$ reaches $K$. |
| $Q > K$ | The product-to-reactant ratio is above its equilibrium value. | Reverse, toward reactants, until $Q$ reaches $K$. |
| $Q = K$ | The mixture has the equilibrium composition relationship. | No net shift; forward and reverse reactions continue at equal rates. |

For the first practice question, $Q = 0.2$ and $K = 5$. Since $0.2 < 5$ ($Q < K$), the forward direction forms products. In the second question, $Q = 0.5$ and $K = 2$; again $Q < K$, so the net change proceeds toward products. The two prompts use different numbers but the same comparison. Neither requires the reaction enthalpy to decide direction when $Q$ and $K$ at the same temperature are supplied.

As a separate constructed example, consider $\mathrm{A} \rightleftharpoons 2\,\mathrm{B}$ with initial concentrations $[\mathrm{A}]_0 = 1.0\ \mathrm{M}$ and $[\mathrm{B}]_0 = 0.50\ \mathrm{M}$, and equilibrium constant $K = 1$ at the same temperature. Evaluating $Q$ and setting up an Initial–Change–Equilibrium (ICE) extent $x$ gives:

$$
Q = \frac{[\mathrm{B}]_0^2}{[\mathrm{A}]_0} = \frac{(0.50)^2}{1.0} = 0.25 < 1 = K,
$$

$$
\frac{[\mathrm{B}]_{\mathrm{eq}}^2}{[\mathrm{A}]_{\mathrm{eq}}} = \frac{(0.50 + 2x)^2}{1.0 - x} = 1 \implies 4x^2 + 3x - 0.75 = 0 \implies x = \frac{-3 + \sqrt{21}}{8} \approx 0.198\ \mathrm{M}.
$$

Since $Q < K$, the forward direction is favored ($x > 0$), giving $[\mathrm{A}]_{\mathrm{eq}} = 1.0 - x \approx 0.802\ \mathrm{M}$ and $[\mathrm{B}]_{\mathrm{eq}} = 0.50 + 2x \approx 0.896\ \mathrm{M}$ (discarding the unphysical negative root because $Q < K$ requires forward progress and concentrations must stay positive). This made-up value illustrates the decision rule and ICE algebra, not a measurement. Thermodynamically rigorous equilibrium constants use activities and are dimensionless; introductory concentration expressions treat the standard-state normalization in a simplified way.

## Disturbances and the return to equilibrium

Changing a reactant or product concentration changes $Q$ immediately because the composition has changed. At the same temperature, $K$ remains fixed, so the new $Q/K$ comparison predicts which net direction moves the system toward equilibrium. For example, adding a reactant to an equilibrium mixture generally makes the product-to-reactant quotient smaller than $K$ ($Q < K$); net forward reaction then consumes some of the added reactant. Removing a product can produce the same directional result. The size of the shift depends on the system’s reaction and amounts, not on the slogan alone.

Temperature is different: changing temperature can change $K$ because the relative energetics of the forward and reverse processes change. A catalyst lowers kinetic barriers for both directions and can help equilibrium be reached sooner, but it does not change $K$ or the equilibrium composition at fixed temperature. A catalyst changes the route or rate, not the thermodynamic endpoint.

Pressure or volume changes matter for gas mixtures when they change the relevant partial pressures and the reaction has different total gas coefficients on each side ($\Delta n_g \ne 0$). If an isothermal volume change scales total gas volume by a factor $\alpha$ ($V' = \alpha V$), every gas concentration scales by $1/\alpha$, transforming $Q_c$ directly:

$$
V' = \alpha V \implies [\mathrm{i}]' = \frac{[\mathrm{i}]}{\alpha} \implies Q_c' = \alpha^{-\Delta n_g} Q_c.
$$

Compressing the mixture ($\alpha < 1$) makes $Q_c' > K_c$ when $\Delta n_g > 0$ (net shift toward fewer moles of gas) and $Q_c' < K_c$ when $\Delta n_g < 0$, while leaving $Q_c' = K_c$ unchanged when $\Delta n_g = 0$. A general “shift to fewer moles” shortcut can fail if phases or the actual quotient are overlooked. The safer procedure is to identify the new conditions, determine whether $K$ changed, calculate or compare the new $Q$, and then infer the net direction.

## A reliable reasoning sequence

1. Write the balanced reversible equation and retain phase labels.
2. Construct $Q$ with products over reactants and use coefficients as exponents; omit pure solids and liquids in the introductory expression.
3. Evaluate $Q$ from the current composition and obtain $K$ for the same reaction and temperature.
4. Compare $Q$ with $K$: $Q < K$ means net forward, $Q > K$ means net reverse, $Q = K$ means no net change.
5. Separate composition from kinetics: $Q/K$ predicts direction, not the time required to reach equilibrium.

## Common errors and limits

- Do not equate equilibrium with equal reactant and product concentrations; it means equal forward and reverse rates ($r_f = r_r$).
- Do not treat equilibrium as a static state in which molecular reactions stop.
- Do not confuse $Q$, which varies with the current mixture, with $K$, which is fixed for a given reaction at a given temperature.
- Do not reverse the $Q/K$ direction: $Q < K$ requires net product formation; $Q > K$ requires net reactant formation.
- Do not assume a catalyst changes $K$ or the final equilibrium composition.
- Do not infer a rate or a reaction enthalpy from the $Q/K$ comparison alone.
- The concentration expressions here use introductory idealized conventions and do not replace activity-based thermodynamics for nonideal mixtures.

## Further study

OpenStax, *Chemistry 2e*, provides the linked primary sections [13.1, Chemical Equilibria](https://openstax.org/books/chemistry-2e/pages/13-1-chemical-equilibria), [13.2, Equilibrium Constants](https://openstax.org/books/chemistry-2e/pages/13-2-equilibrium-constants), and [13.3, Shifting Equilibria: Le Châtelier’s Principle](https://openstax.org/books/chemistry-2e/pages/13-3-shifting-equilibria-le-chateliers-principle). These are link-only references; no source text, problem, figure or data set is reproduced here.
