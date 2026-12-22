# Reaction networks, selectivity and evidence

## Learning objectives

1. Calculate conversion and competing product amounts in a stipulated activated-intermediate network.
2. Distinguish branching selectivity, recovery, analytical response and stereochemical composition.
3. Evaluate product claims and the limitations of the preserved amide self-assessment case.

## Activation creates a new competition

A proposed activation step can make an acyl-transfer pathway accessible without guaranteeing the desired product. An activated intermediate may be consumed by the intended donor, water or another competing species. A balanced net equation for amide formation does not enumerate those alternatives or establish their relative rates. The intermediate's formation, consumption and any remaining starting material need separate accounting.

Use a synthetic network I→P and I→H. I is a hypothetical activated intermediate; P is the designated target and H a competing hydrolysis-equivalent product. Stipulate constant effective first-order rates a=0.040 and b=0.010 min⁻¹. Start with I₀=1.0 in arbitrary amount units and P₀=H₀=0. The labels are a paper network, not actual reagent or biological species identities.

The component balances form a closed first-order ODE system whose total inventory is conserved for all $t \ge 0$:

$$
\frac{dI}{dt} = -(a + b)I, \qquad \frac{dP}{dt} = aI, \qquad \frac{dH}{dt} = bI, \qquad \frac{d}{dt}(I + P + H) = 0 \implies I(t) + P(t) + H(t) = I_0.
$$

Their sum has zero derivative, so $I + P + H$ remains one. The initial target-formation rate is $0.040$ amount units/min and competing rate $0.010$. Constant rates here summarize a supplied environment; they do not follow from the word “activated” alone.

## Conversion and branching

Solving the coupled balances with $I(0) = I_0 = 1.0$ and $P(0) = H(0) = 0$ gives the remaining intermediate, half-life, fractional conversion $\chi(t)$, and branching fractions $\phi_P, \phi_H$:

$$
I(t) = I_0 e^{-(a+b)t}, \qquad t_{1/2} = \frac{\ln 2}{a + b}, \qquad \chi(t) = 1 - \frac{I(t)}{I_0} = 1 - e^{-(a+b)t}, \qquad \phi_P = \frac{a}{a + b}.
$$

With $a + b = 0.050\ \mathrm{min}^{-1}$, remaining intermediate is $I(t) = \exp(-0.050\,t)$ and its half-life is $\ln 2 / 0.050 \approx 13.862944\ \mathrm{min}$. At $t = 20\ \mathrm{min}$, $I \approx 0.367879$, meaning conversion is $\chi(20) \approx 0.632121$. The target branch fraction among consumed intermediate is $\phi_P = a/(a + b) = 0.8$, while the competing branch fraction is $\phi_H = b/(a + b) = 0.2$. Those fractions do not equal total conversion.

Integrating the product balances gives

$$
P(t) = \phi_P I_0 \left(1 - e^{-(a+b)t}\right) = 0.8\,(1 - I), \qquad H(t) = \phi_H I_0 \left(1 - e^{-(a+b)t}\right) = 0.2\,(1 - I).
$$

At $20\ \mathrm{min}$, $P \approx 0.505696$ and $H \approx 0.126424$. At asymptotically complete model conversion ($t \to \infty$), $P$ approaches $0.8$ rather than one, because competition persists. A target-selectivity statement of 80% is therefore compatible with a target amount below 80% of the initial inventory at a finite time.

If target product is recovered with a stipulated isolation efficiency $\eta_{\mathrm{rec}} = 0.90$ after formation, conversion, selectivity, and recovery multiply as distinct factors:

$$
P_{\mathrm{rec}}(t) = \eta_{\mathrm{rec}}\,P(t) = \eta_{\mathrm{rec}}\,\phi_P\,\chi(t)\,I_0.
$$

At $20\ \mathrm{min}$, the recovered target is $0.90\,P \approx 0.455126$. Recovery loss is another process, distinct from reaction branching. An analytical detector with an unknown response adds still another uncertainty. Reporting one number as conversion, product yield, recovery and purity would collapse several separate questions.

## Perturbations need a named constraint

Doubling a while holding b fixed increases target branching from 0.8 to 0.08/0.09≈0.888889 and accelerates intermediate disappearance. If a donor concentration perturbation also changes hydrolysis, ionization or observation response, however, the simple one-parameter comparison may not describe the actual system. State the fixed quantities and follow the full balance rather than claiming every stronger donor solves selectivity.

In a reversible network, products can feed back to the intermediate or other starting forms, so the irreversible branch formula can fail. A time-dependent effective rate also changes the product integrals. The current model is deliberately simple enough to examine mathematically; a successful fit within it does not establish that a real synthesis follows those exact pathways.

## Stereochemical composition is another axis

If $\mathrm{P}$ contains an enantiomeric pair with calibrated molar amounts $n_A$ and $n_B$, the signed enantiomeric excess $\mathrm{ee}_A$ differs from an uncalibrated area ratio whenever reporting channel gains $g_A$ and $g_B$ are unequal:

$$
\mathrm{ee}_A = \frac{n_A - n_B}{n_A + n_B}, \qquad \mathrm{ee}_{\mathrm{area}} = \frac{g_A n_A - g_B n_B}{g_A n_A + g_B n_B} \neq \mathrm{ee}_A \quad (\text{when } g_A \neq g_B).
$$

A target amount does not supply that ratio. A sample can have high conversion but low enantiomeric excess, or high excess while containing little target. Impurities can interfere with optical or chromatographic interpretation even when a net product formula is plausible.

For a supplied pair with A=7 and B=3 micromoles, signed A excess is 0.4, or 40%. The major fraction is 0.7, not 0.4. If an observation system reports gains two and one for the two separated peak channels, corrected areas 14 and 3 would instead give an uncalibrated area excess 11/17≈64.7059%. That example is a synthetic reporting model, not different intrinsic optical absorption by matched enantiomers.

The virtual lab will supply independent blanks, standards and peak identities to convert observations back into amounts. The sign of excess will refer to the supplied A/B labels and optical identities, not an inferred R/S descriptor. A calibration only establishes the stipulated linear response within this construction; it does not certify every real chromatographic method or eliminate unknown coelution.

## Return to the amide case

The preserved case asks for a plausible activation category and evidence of product identity. The network shows why such a proposal also needs competing pathways and material accounting. A new signal after activation could be intermediate, target or hydrolysis product. The assigned P/H labels in our model should not be treated as a measurement identifying those species in an actual sample.

Independent structural evidence can constrain identity, while calibrated amount observations constrain inventory. Appropriate controls can test whether activation, donor capture or background processes explain a change. These are questions for discussion rather than a wet-lab plan. The existing checklist remains self-assessment with zero course-grade points, and no independent instructor review is implied.

## Worked example

Add effective rates to obtain 0.050 min⁻¹, calculate I at 20 min and subtract from one for conversion. Normalize a by the sum for target branching and multiply that branch by converted amount for P. Recover H from the other branch and check I+P+H=1. Apply recovery only after formation if that additional assumption is supplied. Separately compare the true 7:3 enantiomer amounts with the biased 14:3 peak-channel areas.

## Common mistakes

Do not equate branching with conversion or assign an unknown signal to target merely because an activation strategy was named. Do not infer enantiomeric amounts from unequal raw reporting responses without calibration. Match every conclusion to the inventory, observation or structural evidence that supports it.

## Limits of this lesson

Network rates, recovery and peak gains are synthetic. No actual amide product, practical yield, biological effect or optimized synthesis is established. The examples provide no handling procedure or instrument method. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
