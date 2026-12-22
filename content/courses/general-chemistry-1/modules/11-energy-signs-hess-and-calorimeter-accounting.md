# Energy signs, Hess' law and calorimeter accounting

## Learning objectives

1. Apply the first law with explicit system and work sign conventions.
2. Calculate reaction heat and molar enthalpy from a stipulated calorimeter model.
3. Combine state-function changes and identify omitted energy or measurement terms.

## Choose the system first

With the chemistry sign convention, heat entering the system is positive ($q > 0$) and work done on the system is positive ($w > 0$). For pressure–volume work against a constant external pressure $P_{\mathrm{ext}}$, the first law and boundary work are:

$$
\Delta U = q + w, \qquad w = -P_{\mathrm{ext}}\Delta V.
$$

For a synthetic process with $q = +500\ \mathrm{J}$ and $w = -200\ \mathrm{J}$, the internal-energy change is $\Delta U = 500 + (-200) = +300\ \mathrm{J}$. The system gains heat but does work on its surroundings. Reversing which object is called the system changes how exchanged heat and work are labeled; it does not violate conservation.

Expansion has positive $\Delta V$ and negative work under this convention. With $P_{\mathrm{ext}} = 100\ \mathrm{kPa}$ and expansion $\Delta V = +1.5\ \mathrm{L}$, $w = -(100\ \mathrm{kPa})(1.5\ \mathrm{L}) = -150\ \mathrm{J}$ because $1\ \mathrm{kPa\cdot L} = 1\ \mathrm{J}$. The external pressure belongs in this expression, not an arbitrary endpoint internal pressure for a nonequilibrium process. Other work forms require their own terms.

Internal energy $U$ and enthalpy $H$ are state functions. Heat $q$ and work $w$ are path-dependent transfers, so neither is an amount stored in a system as “heat content.” Different paths between the same states can exchange different $q$ and $w$ while giving the same $\Delta U$. Distinguishing state change from transfer makes sign checks more reliable than memorizing that every reaction is “positive” or “negative.”

## What a calorimeter measures in a model

For a stipulated constant-pressure calorimeter with no non-pressure–volume work and negligible heat exchange with the outside, conservation across the isolated boundary ($q_{\mathrm{rxn}} + q_{\mathrm{soln}} + q_{\mathrm{cal}} = 0$) links reaction heat $q_{\mathrm{rxn}}$ and molar reaction enthalpy $\Delta H_{\mathrm{rxn}}$ (for reaction extent $\xi$) to the temperature change $\Delta T$:

$$
q_{\mathrm{rxn}} = -\left(m c + C_{\mathrm{cal}}\right)\Delta T, \qquad \Delta H_{\mathrm{rxn}} = \frac{q_{\mathrm{rxn}}}{\xi}.
$$

The solution term uses its mass $m$ and specific heat $c$; $C_{\mathrm{cal}}$ is the separate calorimeter heat capacity. A temperature increase ($\Delta T > 0$) means these surroundings gain heat and the reaction releases it ($q_{\mathrm{rxn}} < 0$).

Use synthetic values $m = 100\ \mathrm{g}$, $c = 4.00\ \mathrm{J\cdot g^{-1}\cdot K^{-1}}$, $C_{\mathrm{cal}} = 20.0\ \mathrm{J/K}$, and $\Delta T = +3.00\ \mathrm{K}$ with reaction extent $\xi = 0.0200\ \mathrm{mol}$:

$$
\begin{aligned}
C_{\mathrm{total}} &= m c + C_{\mathrm{cal}} = (100\ \mathrm{g})(4.00\ \mathrm{J\cdot g^{-1}\cdot K^{-1}}) + 20.0\ \mathrm{J/K} = 420\ \mathrm{J/K}, \\
q_{\mathrm{rxn}} &= -(420\ \mathrm{J/K})(+3.00\ \mathrm{K}) = -1{,}260\ \mathrm{J}, \\
\Delta H_{\mathrm{rxn}} &= \frac{-1{,}260\ \mathrm{J}}{0.0200\ \mathrm{mol}} = -63{,}000\ \mathrm{J/mol} = -63.0\ \mathrm{kJ/mol}.
\end{aligned}
$$

The amount $\xi$ must match the balanced reaction convention; “per mole” needs a specified entity or reaction extent.

Ignoring $C_{\mathrm{cal}}$ would give $-(400\ \mathrm{J/K})(3.00\ \mathrm{K}) = -1{,}200\ \mathrm{J}$ and underestimate the released magnitude here. Ignoring heat loss can also change the inferred magnitude, but a discrepancy alone does not identify its cause. Specific heat can differ from a pure-solvent approximation, initial temperatures can differ, and an incomplete reaction can change the amount actually converted. The numerical example is an energy-accounting model, not a procedure for mixing actual substances.

## Enthalpy and internal energy

By definition $H \equiv U + PV$. Comparing initial and final ideal-gas states at the same temperature $T$ (with condensed-phase $PV$ volume changes neglected in this simplified comparison) gives $\Delta(PV) \approx \Delta n_g R T$, where $\Delta n_g$ is the change in gaseous moles:

$$
H \equiv U + PV \implies \Delta H = \Delta U + \Delta(PV) \approx \Delta U + \Delta n_g R T.
$$

For a stipulated $\Delta U = -10.0\ \mathrm{kJ}$ and gas-amount change $\Delta n_g = +2.0\ \mathrm{mol}$ at $T = 300\ \mathrm{K}$ using $R = 8.314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$:

$$
\Delta H = -10.0\ \mathrm{kJ} + (2.0\ \mathrm{mol})\!\left(8.314 \times 10^{-3}\ \frac{\mathrm{kJ}}{\mathrm{mol\cdot K}}\right)\!(300\ \mathrm{K}) = -10.0\ \mathrm{kJ} + 4.9884\ \mathrm{kJ} = -5.0116\ \mathrm{kJ}.
$$

This relation is not a general replacement for the first law along every path. It compares state functions under the given ideal-gas and isothermal assumptions. Constant-volume heat equals $\Delta U$ only with the needed work restrictions ($w = 0$); constant-pressure heat equals $\Delta H$ under corresponding restrictions ($P = P_{\mathrm{ext}} = \text{const.}$, $PV$-only work). State the conditions before treating either measurement as a state-function change.

## Combining reactions

Hess' law uses the path independence of enthalpy. Reversing a step flips its sign, scaling every stoichiometric coefficient by $\alpha_k$ scales $\Delta H_k$ by $\alpha_k$, and adding steps adds their enthalpy changes:

$$
\Delta H_{\mathrm{overall}} = \sum_{k} \alpha_k \Delta H_k, \qquad \Delta H_{\mathrm{rxn}}^\circ = \sum_{i \in \mathrm{products}} \nu_i \Delta H_f^\circ(i) - \sum_{j \in \mathrm{reactants}} \nu_j \Delta H_f^\circ(j).
$$

For constructed steps $\mathrm{A} \to \mathrm{B}$ with $\Delta H_1 = -40\ \mathrm{kJ}$ and $\mathrm{B} \to \mathrm{C}$ with $\Delta H_2 = +15\ \mathrm{kJ}$, adding the equations cancels intermediate $\mathrm{B}$ and gives $\mathrm{A} \to \mathrm{C}$ with $\Delta H_{\mathrm{A}\to\mathrm{C}} = \Delta H_1 + \Delta H_2 = -40 + 15 = -25\ \mathrm{kJ}$.

These labels are hypothetical species and states, not actual tabulated reactions. In an application, the chemical equation, phases and reference states must be specified. A water liquid product and a water vapor product correspond to different enthalpy changes. Formation-enthalpy accounting requires coefficient-weighted product totals minus coefficient-weighted reactant totals, not an unweighted list of values.

Energy conservation does not ensure that a reaction is fast or that a negative enthalpy alone makes it spontaneous under every condition. Entropy and temperature matter for a full free-energy analysis, developed further in General Chemistry II. A calorimeter temperature rise therefore does not by itself establish reaction completeness, mechanism or biological suitability.

## Worked example

The synthetic calorimeter has solution heat capacity $100 \times 4.00 = 400\ \mathrm{J/K}$ plus $20\ \mathrm{J/K}$ from the calorimeter ($420\ \mathrm{J/K}$ total). A $+3\ \mathrm{K}$ rise gives surroundings heat $+1{,}260\ \mathrm{J}$, so reaction heat is $q_{\mathrm{rxn}} = -1{,}260\ \mathrm{J}$. Divide by $0.0200\ \mathrm{mol}$ and convert $\mathrm{J}$ to $\mathrm{kJ}$ to obtain $-63.0\ \mathrm{kJ/mol}$ of extent. Separately, add Hess steps $-40$ and $+15\ \mathrm{kJ}$ for $-25\ \mathrm{kJ}$. In the gas-state comparison, add the positive $\Delta n_g RT = +4.9884\ \mathrm{kJ}$ correction to $\Delta U = -10\ \mathrm{kJ}$ for $\Delta H = -5.0116\ \mathrm{kJ}$. These calculations use distinct assumptions even though each tracks energy.

## Common mistakes and checks

Do not use the same sign for reaction heat $q_{\mathrm{rxn}}$ and surroundings heat in an isolated exchange. Do not omit a stated calorimeter heat capacity $C_{\mathrm{cal}}$. Do not multiply a reaction without scaling its enthalpy. Match phases and reaction extent $\xi$ when interpreting molar values. Check that every term in an energy sum has the same units (for example, converting $\mathrm{J}$ to $\mathrm{kJ}$ in $\Delta n_g R T$); a temperature alone is not an energy.

## Limits of this lesson

All process values, Hess steps and calorimeter observations are synthetic. No chemical handling protocol, material enthalpy recommendation or real apparatus validation is supplied. The model omits several real heat-flow and composition effects. Practice checks selected energy balances rather than experimental reliability or written derivations. Original content has substantial AI assistance; the package remains partial, unreviewed and formative-only.
