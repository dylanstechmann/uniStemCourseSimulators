# Substitution, elimination and competing pathways

## Learning objectives

1. Track electron pairs and spatial requirements in selected substitution and elimination steps.
2. Calculate competing pathway rates and product branching under stated kinetic assumptions.
3. Evaluate mechanism compatibility without treating a substrate label as a universal rule.

## Begin with the reacting bonds

Substitution replaces a leaving group with a new bond at the selected carbon. In a concerted SN2 step, a nucleophile's electron pair approaches the carbon opposite the leaving group while the carbon–leaving-group bond pair departs with that group. Bond formation and cleavage belong to one step; a free carbocation is not inserted into this particular mechanism. The [OpenStax SN2 section](https://openstax.org/books/organic-chemistry/pages/11-2-the-sn2-reaction) provides a link-only conceptual reference.

Spatial inversion follows at a tetrahedral reacting stereocenter in that elementary picture. Product R/S still needs fresh priority assignment, as the previous lesson explained. A strong nucleophile does not overcome every geometric obstacle: a tertiary center is sterically unfavorable for the usual backside approach. These model distinctions are more informative than memorizing one reagent name without specifying substrate or conditions.

In an SN1 picture, ionization moves the leaving bond pair onto the leaving group, producing a carbocation intermediate before nucleophilic capture. A planar intermediate can permit attack on either face, but an actual product ratio can be affected by ion pairs and the surrounding environment. Treat ideal equal-face capture as a stated assumption, not a guarantee of exact racemization in every real ionization reaction.

## Elimination requires a coordinated arrangement

In the selected E2 mechanism, a base pair goes toward a beta hydrogen, the C–H bond pair forms the new C=C bond and the C–leaving-group pair goes to the leaving group. These three pair movements occur together. The alpha carbon bears the leaving group; the beta carbon supplies the hydrogen. Removing a hydrogen from an unrelated position does not form the intended adjacent alkene.

The usual favorable arrangement is anti-periplanar beta hydrogen and leaving group. For a cyclohexane chair following the conventional trans-diaxial E2 pathway, both must be axial and oppositely directed. A ring flip changes axial availability but preserves each substituent's up/down identity. An equatorial leaving group cannot be treated as reactive in that chair just because a beta hydrogen exists somewhere on the ring.

Regioselectivity depends on accessible beta positions, steric factors and reaction conditions. The more substituted alkene is not guaranteed to dominate every elimination. A restricted anti arrangement can exclude an otherwise familiar product, and a bulky base can alter competition. A product prediction needs the actual substrate and conformations rather than a universal slogan.

## Two rates from one substrate

Use a synthetic fixed-environment model with substrate $\mathrm{S}$ consumed through two irreversible parallel routes (substitution and elimination) under buffered free nucleophile $[\mathrm{Nu}]$ and base $[\mathrm{B}]$:

$$
r_{\mathrm{sub}} = k_{\mathrm{sub}}[\mathrm{S}][\mathrm{Nu}] = a[\mathrm{S}], \qquad r_{\mathrm{elim}} = k_{\mathrm{elim}}[\mathrm{S}][\mathrm{B}] = b[\mathrm{S}],
$$

where $a = k_{\mathrm{sub}}[\mathrm{Nu}]$ and $b = k_{\mathrm{elim}}[\mathrm{B}]$ are effective pseudo-first-order rate constants. Stipulate $k_{\mathrm{sub}} = 0.020\ \mathrm{L/(mol\cdot s)}$, $k_{\mathrm{elim}} = 0.010\ \mathrm{L/(mol\cdot s)}$, nearly constant free $[\mathrm{Nu}] = 0.10\ \mathrm{mol/L}$ and $[\mathrm{B}] = 0.20\ \mathrm{mol/L}$, and initial $[\mathrm{S}]_0 = 0.050\ \mathrm{mol/L}$. Then $a = 0.0020\ \mathrm{s}^{-1}$, $b = 0.0020\ \mathrm{s}^{-1}$, and each initial route rate is $0.000100\ \mathrm{mol/(L\cdot s)}$.

Summing both loss channels yields the substrate mass-balance ODE, exponential decay, and half-life:

$$
\frac{d[\mathrm{S}]}{dt} = -(a + b)[\mathrm{S}] \implies [\mathrm{S}]\,(t) = [\mathrm{S}]_0 e^{-(a + b)t}, \qquad t_{1/2} = \frac{\ln 2}{a + b} = \frac{\ln 2}{0.0040\ \mathrm{s}^{-1}} \approx 173.2868\ \mathrm{s}.
$$

Integrating $\frac{d[\mathrm{P}_{\mathrm{sub}}]}{dt} = a[\mathrm{S}]\,(t)$ and $\frac{d[\mathrm{P}_{\mathrm{elim}}]}{dt} = b[\mathrm{S}]\,(t)$ from zero initial products shows that the branching fraction $\phi_{\mathrm{sub}}$ is time-independent while actual product concentrations track total conversion $[\mathrm{S}]_0 - [\mathrm{S}]\,(t)$:

$$
\phi_{\mathrm{sub}} = \frac{a}{a + b} = 0.5, \qquad [\mathrm{P}_{\mathrm{sub}}]\,(t) = \frac{a}{a + b}\left([\mathrm{S}]_0 - [\mathrm{S}]\,(t)\right) = \phi_{\mathrm{sub}}[\mathrm{S}]_0\!\left(1 - e^{-(a+b)t}\right).
$$

Equal branching here follows from the stipulated effective rates, not a universal prediction for any primary or secondary substrate. Each route forms a distinct product in this simplified network, so product sum equals substrate consumed: $[\mathrm{P}_{\mathrm{sub}}]\,(t) + [\mathrm{P}_{\mathrm{elim}}]\,(t) = [\mathrm{S}]_0 - [\mathrm{S}]\,(t)$. At complete model conversion each product reaches $0.025\ \mathrm{mol/L}$. At finite time the product amounts are $0.5([\mathrm{S}]_0 - [\mathrm{S}])$, not $0.5[\mathrm{S}]_0$ regardless of conversion. Product ratio, conversion and recovered yield are separate quantities and should not be reported interchangeably.

## What a rate law can establish

Doubling Nu while holding B and the remaining conditions fixed doubles a in this construction. It increases the substitution branching fraction and accelerates total disappearance. If the same physical species plays both roles, however, its perturbation can change both effective constants; the independent-change calculation would describe a different constraint. State what is held fixed before comparing pathways.

An empirical second-order dependence can be compatible with a concerted mechanism, but it does not uniquely prove every microscopic event. Likewise, a first-order observed decay can arise from a bimolecular process with a nearly constant excess reactant. Intermediate-sensitive evidence and stereochemical observations can add constraints. This lesson provides no laboratory procedure for obtaining them.

When two rapidly interconverting substrate conformers $\mathrm{C}_1 \rightleftharpoons \mathrm{C}_2$ ($K_{\mathrm{conf}} = [\mathrm{C}_2]/[\mathrm{C}_1]$) lead irreversibly to competing products $\mathrm{P}_1$ and $\mathrm{P}_2$ (for example, chair conformers undergoing trans-diaxial $\mathrm{E2}$ versus $\mathrm{S_N2}$), the Curtin–Hammett principle shows that the product ratio depends solely on the difference in transition-state free energies $\Delta\Delta G^\ddagger = G^\ddagger_2 - G^\ddagger_1$, not on the ground-state conformer ratio alone:

$$
\frac{[\mathrm{P}_2]}{[\mathrm{P}_1]} = \frac{k_2}{k_1} K_{\mathrm{conf}} = \exp\!\left(-\frac{G^\ddagger_2 - G^\ddagger_1}{RT}\right).
$$

Solvent affects solvation, ionization and nucleophile availability. Protonation can suppress a free donor while changing acid/base pathways. Temperature can change rate competition without simply choosing “substitution” or “elimination” as a switch. The declared constants summarize one synthetic environment and cannot be transplanted to another substrate or solvent as measured values.

## Worked example

Identify the two SN2 pair movements and the three E2 pair movements, checking that leaving and forming bonds match adjacent atoms. For the synthetic parallel network, multiply each second-order constant by its stipulated free reactant concentration to get a=b=0.0020 s⁻¹. Multiply by S₀ for the initial rates, add a+b for substrate decay and normalize a by that sum for the substitution branch. Check product sum against consumed S before interpreting selectivity.

## Common mistakes

Do not add a carbocation to a concerted SN2 step. Do not confuse a spatial inversion with an automatic descriptor swap. Check beta positions and anti access before selecting an alkene. Do not report branching fraction as conversion or ignore which free reactants were held constant.

## Limits of this lesson

Constants, concentrations and network products are synthetic. The selected mechanisms and chair rules are introductory models with restricted domains. No actual reaction, synthesis setting, reagent recommendation or handling procedure is supplied. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
