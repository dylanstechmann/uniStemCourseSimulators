# Equilibrium extents, activities and conventions

## Learning objectives

1. Combine reaction stoichiometry and conservation with a stipulated equilibrium constant.
2. Compare reaction quotient and equilibrium constant for the same equation and standard-state convention.
3. Distinguish concentration approximations, thermodynamic activities and kinetic information.

## Equilibrium is dynamic balance

At chemical equilibrium, forward and reverse reaction rates balance macroscopically. Concentrations do not have to be equal, and reactions do not have to stop at the molecular scale. An equilibrium constant $K$ describes the equilibrium composition relationship for a specified reaction, temperature $T$, and standard-state convention. It does not supply the time required to reach that state.

In thermodynamic form, the reaction quotient $Q$ is built from dimensionless activities $a_i$ raised to signed stoichiometric coefficients $\nu_i$. For an idealized $\mathrm{A} \rightleftharpoons \mathrm{B}$ reaction with dimensionless $K = 4$, take ideal activities $a_i = c_i / c^\circ$ with standard concentration $c^\circ = 1\ \mathrm{mol/L}$:

$$
Q = \prod_{i} a_i^{\nu_i}, \qquad K = \frac{a_{\mathrm{B}}}{a_{\mathrm{A}}} = \frac{[\mathrm{B}]/c^\circ}{[\mathrm{A}]/c^\circ} = \frac{[\mathrm{B}]}{[\mathrm{A}]} = 4.
$$

The standard concentration $c^\circ$ cancels here only because $\Delta \nu = 1 - 1 = 0$. If initial concentrations are $[\mathrm{A}]_0 = 1.0\ \mathrm{mol/L}$ and $[\mathrm{B}]_0 = 0.2\ \mathrm{mol/L}$ in a fixed volume, the initial quotient is $Q = 0.2 / 1.0 = 0.2 < K = 4$. Net forward change is favored by this model until the quotient reaches $4$.

Introducing the stoichiometric concentration extent $x$ updates the species concentrations while conserving their sum $[\mathrm{A}] + [\mathrm{B}] = 1.2\ \mathrm{mol/L}$:

$$
[\mathrm{A}]_{\mathrm{eq}} = 1.0 - x, \qquad [\mathrm{B}]_{\mathrm{eq}} = 0.2 + x, \qquad \frac{0.2 + x}{1.0 - x} = 4.
$$

Solving the linear mass-action equation yields $0.2 + x = 4.0 - 4x \implies 5x = 3.8 \implies x = 0.76\ \mathrm{mol/L}$. The equilibrium concentrations are $[\mathrm{A}]_{\mathrm{eq}} = 0.24\ \mathrm{mol/L}$ and $[\mathrm{B}]_{\mathrm{eq}} = 0.96\ \mathrm{mol/L}$. Both are nonnegative, their ratio is $0.96 / 0.24 = 4 = K$, and their sum remains $0.24 + 0.96 = 1.2\ \mathrm{mol/L}$. These checks catch an algebraic root that violates the physical amount constraints.

## Conservation and admissible roots

An equilibrium (ICE) table is a compact way to represent initial values, changes and final values. It does not replace balancing the reaction. For a reaction consuming two $\mathrm{A}$ for each $\mathrm{B}$ formed ($2\,\mathrm{A} \rightleftharpoons \mathrm{B}$), the $\mathrm{A}$ change would be $-2x$ rather than $-x$. Every species amount and any charge balance must remain consistent with the proposed chemistry.

Nonlinear equilibrium equations can have several algebraic roots, but only roots satisfying every positivity bound ($c_i(x) \ge 0$) and the stated conservation constraints describe the intended model. A small-change approximation ($|x| \ll c_{i,0}$) is justified only after checking that the neglected change is small relative to the retained quantity. Repeating a familiar approximation without that check can fail when a reactant inventory is nearly exhausted.

In the $\mathrm{A} \rightleftharpoons \mathrm{B}$ example, an assumed negligible $x$ would be clearly invalid because the actual $x = 0.76\ \mathrm{mol/L}$ is $76\%$ of the initial $[\mathrm{A}]_0 = 1.0\ \mathrm{mol/L}$. The exact linear algebra is easy here, so no such approximation is needed. More complicated systems can require numerical root finding, but a solver's output still needs conservation and domain checks.

## Equation scaling changes K

Because $Q$ and $K$ are powers of activities indexed by the written balanced equation, reversing, scaling, or adding reactions transforms $K$ algebraically:

$$
K_{\mathrm{rev}} = K^{-1} = \frac{1}{4}, \qquad K_{\text{scaled by } m} = K^{m} = 4^2 = 16 \quad (m = 2), \qquad K_{1 + 2} = K_1 K_2.
$$

Reverse $\mathrm{A} \rightleftharpoons \mathrm{B}$ to $\mathrm{B} \rightleftharpoons \mathrm{A}$ and its constant becomes $1/4 = 0.25$. Double every coefficient to write $2\,\mathrm{A} \rightleftharpoons 2\,\mathrm{B}$ and its quotient is $(a_{\mathrm{B}}/a_{\mathrm{A}})^2$, so the constant becomes $4^2 = 16$. The physical equilibrium compositions are consistent across those descriptions, while the numerical constant depends on the exact written equation. A quoted $K$ without its reaction and convention is incomplete information.

Adding compatible reactions multiplies their equilibrium constants, just as their standard free-energy changes add ($\Delta G^\circ_{1+2} = \Delta G^\circ_1 + \Delta G^\circ_2$). This relation needs matching temperatures and standard-state definitions. It does not permit multiplying arbitrary constants from different temperatures or differently defined empirical measurements without reconciling their conventions.

For a general reaction whose stoichiometric totals differ between sides ($\Delta \nu = \sum \nu_i \ne 0$), standard-state normalization factors $c^\circ$ do not cancel:

$$
Q = \frac{\prod_{i \in \mathrm{products}} \left(\gamma_i c_i / c^\circ\right)^{\nu_i}}{\prod_{j \in \mathrm{reactants}} \left(\gamma_j c_j / c^\circ\right)^{|\nu_j|}}.
$$

Normalize every activity consistently before writing a thermodynamic quotient. A concentration-form constant can be convenient but may carry apparent units when written without standard-state normalization; it must not be silently treated as the same numerical quantity under a unit conversion.

## Activities and a nonideal illustration

In a concentration-based activity convention, write $a_i = \gamma_i c_i / c^\circ$. The dimensionless activity coefficient $\gamma_i$ represents departure from the chosen ideal reference ($\gamma_i = 1$). Suppose synthetic $\mathrm{A}$ and $\mathrm{B}$ concentrations are $c_{\mathrm{A}} = 0.5\ \mathrm{mol/L}$ and $c_{\mathrm{B}} = 1.0\ \mathrm{mol/L}$, with supplied activity coefficients $\gamma_{\mathrm{A}} = 0.8$ and $\gamma_{\mathrm{B}} = 0.6$:

$$
Q_{\mathrm{activity}} = \frac{a_{\mathrm{B}}}{a_{\mathrm{A}}} = \frac{\gamma_{\mathrm{B}} c_{\mathrm{B}}}{\gamma_{\mathrm{A}} c_{\mathrm{A}}} = \frac{(0.6)(1.0)}{(0.8)(0.5)} = 1.5 \ne 2.0 = \frac{c_{\mathrm{B}}}{c_{\mathrm{A}}}.
$$

These coefficients are stipulated for the exercise, not calculated from a real solution or an ionic-strength model.

For a pure solid or liquid in its reference state, the corresponding activity is commonly taken as $a = 1$ in the standard expression. Its amount can still affect whether that phase is present or exhausted. Omitting a pure-solid activity term is not permission to ignore whether any solid remains. Gas activities may need fugacity rather than raw pressure when nonideality matters.

Temperature can change $K$. Changing composition at a fixed temperature changes $Q$ and can move the system toward equilibrium; it does not by itself change the thermodynamic $K$ for that same reaction and convention. Adding a catalyst can change approach rates without changing that equilibrium constant. These distinctions prevent using an equilibrium calculation as a kinetics or mechanism claim.

## Worked example

Start with $[\mathrm{A}]_0 = 1.0\ \mathrm{mol/L}$ and $[\mathrm{B}]_0 = 0.2\ \mathrm{mol/L}$ under ideal activity assumptions. Use extent $x$ to preserve $[\mathrm{A}] + [\mathrm{B}] = 1.2\ \mathrm{mol/L}$, set $(0.2 + x)/(1.0 - x) = 4$ and obtain $x = 0.76\ \mathrm{mol/L}$. Check final concentrations $0.24$ and $0.96\ \mathrm{mol/L}$, their ratio $4$ and their conserved sum $1.2\ \mathrm{mol/L}$. Reverse the equation for $K = 0.25$ or double it for $K = 16$. For the separate supplied nonideal composition, apply both activity coefficients ($\gamma_{\mathrm{A}} = 0.8$, $\gamma_{\mathrm{B}} = 0.6$) and obtain $Q = 1.5$. Mixing the ideal and nonideal conventions would compare quantities from different models.

## Common mistakes and checks

Do not equate equilibrium with equal concentrations or zero microscopic reaction rates. Do not forget stoichiometric powers $\nu_i$ or standard-state normalization $c^\circ$. Reject negative-concentration roots and unverified small-change approximations. Distinguish $Q$, which changes with the current state, from $K$ for the specified conditions. A catalyst does not establish a different equilibrium composition merely by accelerating the process.

## Limits of this lesson

Species, constants and activity coefficients are synthetic. The lesson does not calculate actual activity coefficients, real gas fugacities or a complete coupled speciation system. No experimental equilibrium protocol is supplied. Practice checks selected amounts and model conventions, not kinetic behavior or proof quality. Original instruction has substantial AI assistance and uses the existing chemistry scope reference without copied text. The package remains partial, unreviewed and formative-only.
