# Alkene addition: regioselectivity and stereochemistry

Elimination in the previous block makes an alkene by removing groups from adjacent carbons. Addition uses the alkene's π bond to form two new σ bonds. The outcome depends on the mechanism: a carbocation route can favor one regioisomer and may rearrange, a cyclic halonium intermediate leads to anti addition, and hydroboration proceeds with syn, non-Markovnikov orientation. These are original paper models, not procedures for carrying out reactions.

MIT OCW [5.12 Organic Chemistry I, Spring 2005](https://ocw.mit.edu/courses/5-12-organic-chemistry-i-spring-2005/pages/calendar/) devotes calendar weeks 5–6 to alkene addition and reactions, following its introduction to alkenes in week 4. This short local unit selects a few common mechanisms and does not claim the comparator's breadth.

## Learning objectives

By the end of this lesson, you should be able to:

1. Predict the usual regiochemistry of hydrohalogenation and hydration of an unsymmetrical alkene, with the mechanistic assumption stated.
2. Distinguish carbocation, halonium-ion and hydroboration pathways by their stereochemical outcomes and rearrangement limits.
3. Check addition products with carbon, hydrogen, halogen and degree-of-unsaturation bookkeeping.

## Hydrohalogenation: regiochemistry through a carbocation

For addition of $\mathrm{HX}$ to an unsymmetrical alkene in the simple ionic model, the $\pi$ bond accepts a proton and a carbon–halogen bond forms in a later step. Protonation is favored in the direction that produces the more stable carbocation; halide then captures that intermediate. Because endergonic protonation has a late transition state (Hammond postulate), the difference in carbocation stabilities lowers the Markovnikov protonation barrier $\Delta G^\ddagger_M$ relative to the anti-Markovnikov barrier $\Delta G^\ddagger_{\mathrm{aM}}$ and governs the kinetic regioisomer ratio:

$$
\frac{[\mathrm{Markovnikov}]}{[\mathrm{anti\text{-}Markovnikov}]} = \frac{k_M}{k_{\mathrm{aM}}} = \exp\!\left(-\frac{\Delta G^\ddagger_M - \Delta G^\ddagger_{\mathrm{aM}}}{RT}\right).
$$

In the usual Markovnikov description, hydrogen bonds to the less substituted alkene carbon and X to the more substituted carbon. This is a regiochemical prediction, not a stereochemical rule.

For example, addition of HBr to 2-methylpropene is represented by formation of a tertiary carbocation followed by bromide capture, giving 2-bromo-2-methylpropane as the predicted constitutional product. The carbocation model permits rotation and can allow rearrangement when a more stable cation is accessible. It does not promise one exclusive product for every substrate or condition.

## Halogenation: anti addition through a bridged intermediate

Addition of Br₂ to a simple alkene is modeled through a three-membered bromonium ion rather than a free, planar carbocation. Bromide opens the bridged intermediate from the opposite face. The two bromine atoms therefore add anti in the ideal model. With cyclohexene, this predicts the trans relationship in 1,2-dibromocyclohexane. A free-carbocation rearrangement is not the proposed pathway here; do not transfer the HX mechanism to every alkene addition.

The bridged intermediate constrains which face the second group can approach. In an acyclic substrate, multiple conformations and faces can still produce distinct stereoisomers. State the relative stereochemistry supported by the mechanism; assign R/S only after drawing the actual product and ranking its groups.

## Hydration: two complementary routes

Acid-catalyzed hydration follows the protonation/carbocation pattern: water captures the cation, and deprotonation gives an alcohol. Its usual orientation is Markovnikov. A carbocation can rearrange, and a planar intermediate can be attacked from either face; a product's exact stereoisomer ratio does not follow from regiochemistry alone.

Hydroboration–oxidation gives a complementary result. In the addition step, B and H attach to the same face of the double bond, with boron usually at the less substituted carbon. Oxidation replaces the C–B bond by C–OH with retention at that carbon. The overall hydration is therefore syn and non-Markovnikov in the standard introductory model, with no carbocation rearrangement in the hydroboration step.

For 1-butene, acid hydration predicts mainly 2-butanol, while hydroboration–oxidation predicts 1-butanol. The outcomes differ because the pathways place the new C–O bond at different carbons. Both products have formula C₄H₁₀O; formula alone cannot identify which alcohol formed. The example illustrates connectivity and mechanism, not a measured yield.

Across a generic addition of $\mathrm{A{-}B}$ across a $\mathrm{C{=}C}$ double bond, one $\pi$ bond and one reagent $\sigma$ bond break while two new $\mathrm{C{-}A}$ and $\mathrm{C{-}B}$ $\sigma$ bonds form, giving the gas-phase bond-dissociation enthalpy estimate:

$$
\Delta H^\circ_{\mathrm{add}} \approx D(\mathrm{C{=}C}_\pi) + D(\mathrm{A{-}B}) - D(\mathrm{C{-}A}) - D(\mathrm{C{-}B}).
$$

Because two $\sigma$ bonds are typically stronger than one $\pi$ bond plus one reagent bond, simple alkene additions are usually exothermic ($\Delta H^\circ_{\mathrm{add}} < 0$), while entropy opposes combining two molecules into one ($\Delta S^\circ_{\mathrm{add}} < 0$).

## Worked example: check an addition claim

For any neutral closed-shell alkene addition, converting a $\mathrm{C{=}C}$ bond into two single bonds decreases the index of hydrogen deficiency (degree of unsaturation) by exactly one ($\Delta\mathrm{IHD} = -1$):

$$
\mathrm{IHD} = \frac{2C + 2 + N - H - X}{2}, \qquad \mathrm{C_4H_8}\ (\mathrm{IHD} = 1) + \mathrm{HBr} \longrightarrow \mathrm{C_4H_9Br}\ (\mathrm{IHD} = 0).
$$

For 1-butene, $\mathrm{C_4H_8}$, the degree of unsaturation is $(2(4) + 2 - 8)/2 = 1$, accounted for by the $\mathrm{C{=}C}$ bond. In an $\mathrm{HBr}$ addition, the $\mathrm{C{=}C}$ becomes $\mathrm{C{-}C}$ and $\mathrm{H}$ plus $\mathrm{Br}$ are added, giving $\mathrm{C_4H_9Br}$ with zero degrees of unsaturation: $(2(4) + 2 - 9 - 1)/2 = 0$. Under a $1{:}1$ stoichiometric addition model with initial reactant amounts $n_{\mathrm{alkene}}$ and $n_{\mathrm{reagent}}$, the maximum theoretical molar yield is strictly bounded by the limiting reactant:

$$
n_{\mathrm{prod},\max} = \min\!\left(n_{\mathrm{alkene}},\; n_{\mathrm{reagent}}\right).
$$

A proposed product that retains the alkene while also adding H and Br has an inconsistent bond/atom inventory for this one-step addition model.

## Common errors and limits

- Treating Markovnikov as a synonym for syn or anti; it describes which carbon receives which group.
- Using a free carbocation to explain halogenation when the standard model uses a bridged halonium ion.
- Assuming all additions avoid rearrangement or give only one stereoisomer.
- Predicting absolute configuration from a reagent label without drawing the product and assigning priorities.
- Treating synthetic product predictions as yield, purity, experimental observation or synthesis guidance.

OpenStax *Organic Chemistry* provides link-only sections on [alkene halogenation](https://openstax.org/books/organic-chemistry/pages/8-2-halogenation-of-alkenes-addition-of-x2) and [alkene hydroboration](https://openstax.org/books/organic-chemistry/pages/8-5-hydration-of-alkenes-addition-of-h2o-by-hydroboration). No source prose, figure or problem is reproduced.
