# Reading a metabolic perturbation: ATP, lactate, redox and oxygen consumption

A cell's energy metabolism can be disturbed in several ways that look alike from the outside. A drug that blocks the respiratory chain, a defect in glycolysis and a shortage of oxygen can each lower $\mathrm{ATP}$, and each changes lactate, oxygen use and redox state in its own way. The previous lessons gave the tools to tell them apart: stoichiometry of glycolysis and oxidative phosphorylation, the redox role of lactate, the proton-motive force and the idea that a pool size does not give a flux. This lesson uses them on one question, the one the course case poses: a mitochondrial inhibitor lowers $\mathrm{ATP}$ and raises lactate. What carbon and electron flows explain it, and what single measurement would distinguish impaired oxidative phosphorylation from a primary glycolytic defect? All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the glucose uptake and lactate output a cell needs to maintain $\mathrm{ATP}$ when oxidative phosphorylation is blocked.
2. Interpret changes in the lactate/pyruvate ratio and in tracer labeling as signals of redox state and carbon source.
3. Design a measurement that separates impaired oxidative phosphorylation from a primary glycolytic defect, and state what each result would show.

## Setting the baseline

**Synthetic culture:** the $\mathrm{ATP}$ demand is $J_{\mathrm{ATP}} = 6.4\;\mathrm{mmol/(L\cdot h)}$. In the baseline state, $f_{\mathrm{ox}} = 0.90$ ($90\%$) of the $\mathrm{ATP}$ comes from complete oxidation of glucose ($Y_{\mathrm{ox}} = 32\;\mathrm{ATP/glucose}$, $6\;\mathrm{O}_2/\text{glucose}$) and $f_{\mathrm{gly}} = 0.10$ ($10\%$) from glycolysis ending in lactate ($Y_{\mathrm{gly}} = 2\;\mathrm{ATP/glucose}$, $2\;\text{lactate/glucose}$). The baseline glucose uptake $U_0$, lactate output $J_{\mathrm{lac},0}$, and oxygen consumption $J_{\mathrm{O}_2,0}$ are

$$
\begin{aligned}
U_0 &= \frac{f_{\mathrm{ox}}\,J_{\mathrm{ATP}}}{Y_{\mathrm{ox}}} + \frac{f_{\mathrm{gly}}\,J_{\mathrm{ATP}}}{Y_{\mathrm{gly}}} = \frac{0.9 \times 6.4}{32} + \frac{0.1 \times 6.4}{2} = 0.18 + 0.32 = 0.50\;\mathrm{mmol/(L\cdot h)}, \\
J_{\mathrm{lac},0} &= 2 \times 0.32 = 0.64\;\mathrm{mmol/(L\cdot h)}, \qquad J_{\mathrm{O}_2,0} = 6 \times 0.18 = 1.08\;\mathrm{mmol/(L\cdot h)}, \\
\frac{U_{\mathrm{ox},0}}{U_0} &= \frac{0.18}{0.50} = 36\%, \qquad \frac{U_{\mathrm{gly},0}}{U_0} = \frac{0.32}{0.50} = 64\%, \qquad \frac{J_{\mathrm{lac},0}}{U_0} = \frac{0.64}{0.50} = 1.28\;\text{lactate/glucose}.
\end{aligned}
$$

Thus baseline uptake is **0.50 mmol/(L·h)**. Although $90\%$ of the $\mathrm{ATP}$ is oxidative, only $36\%$ of the glucose taken up is oxidized because glycolysis yields so little $\mathrm{ATP}$ per glucose; the other $64\%$ becomes lactate. A baseline lactate output above the glucose uptake ($1.28$ lactate per glucose here) is therefore normal in this synthetic culture and is not by itself a sign of a mitochondrial problem.

## What an inhibitor of the respiratory chain does

An inhibitor of electron transport stops electrons from leaving $\mathrm{NADH}$ at the chain. Four consequences follow, in order:

1. **Oxygen consumption falls**, close to zero for the mitochondrial component, because oxygen is the final acceptor for the chain.
2. **$\mathrm{NADH}$ is no longer reoxidized in the mitochondria** and the $[\mathrm{NADH}]/[\mathrm{NAD}^+]$ ratio rises. $\mathrm{NAD}^+$ is needed by glycolysis (at the glyceraldehyde-$3$-phosphate dehydrogenase step), so glycolysis would stall unless $\mathrm{NAD}^+$ is regenerated elsewhere.
3. **Lactate dehydrogenase takes up the load**: pyruvate is reduced to lactate and $\mathrm{NAD}^+$ is regenerated. Lactate rises because it is the outlet for $\mathrm{NADH}$'s electrons.
4. **$\mathrm{ATP}$ falls, then glycolysis accelerates** to compensate. The fall in $\mathrm{ATP}$ raises $\mathrm{AMP}$, which activates phosphofructokinase (see the glycolysis lesson).

If glycolysis must supply the whole demand ($f_{\mathrm{gly}} = 1.0$), the required glucose uptake $U_1$ and lactate output $J_{\mathrm{lac},1}$ become

$$
\begin{aligned}
U_1 &= \frac{J_{\mathrm{ATP}}}{2} = \frac{6.4}{2} = 3.2\;\mathrm{mmol/(L\cdot h)} \qquad \left(\frac{U_1}{U_0} = \frac{3.2}{0.50} = 6.4\text{-fold}\right), \\
J_{\mathrm{lac},1} &= 2\,U_1 = 6.4\;\mathrm{mmol/(L\cdot h)} \qquad \left(\frac{J_{\mathrm{lac},1}}{J_{\mathrm{lac},0}} = \frac{6.4}{0.64} = 10\text{-fold},\;\frac{J_{\mathrm{lac},1}}{U_1} = 2.0\right).
\end{aligned}
$$

Whether the cell can in fact raise glucose uptake $6.4$-fold depends on transporter capacity; if it cannot, $\mathrm{ATP}$ stays low.

## Signals of redox state and carbon flow

**The lactate/pyruvate ratio.** Lactate dehydrogenase ($\mathrm{Pyruvate} + \mathrm{NADH} + \mathrm{H}^+ \rightleftharpoons \mathrm{Lactate} + \mathrm{NAD}^+$) operates near equilibrium, so at fixed cytosolic $\mathrm{pH}$ the metabolite ratio directly tracks the free cytosolic redox ratio:

$$
\begin{aligned}
\frac{[\mathrm{Lactate}]}{[\mathrm{Pyruvate}]} &= K_{\mathrm{LDH}}\,[\mathrm{H}^+]\,\frac{[\mathrm{NADH}]}{[\mathrm{NAD}^+]}, \\
\text{Baseline:} &\quad \frac{[\mathrm{Lac}]}{[\mathrm{Pyr}]} = \frac{1.0\;\mathrm{mM}}{0.10\;\mathrm{mM}} = 10, \\
\text{Inhibited:} &\quad \frac{[\mathrm{Lac}]}{[\mathrm{Pyr}]} = \frac{4.0\;\mathrm{mM}}{0.10\;\mathrm{mM}} = 40 \implies 4\text{-fold rise in }\frac{[\mathrm{NADH}]}{[\mathrm{NAD}^+]}.
\end{aligned}
$$

A rise in the lactate/pyruvate ratio therefore signals a more reduced cytosol.

**Isotope tracing.** If the medium contains $f_{\mathrm{med}} = 0.50$ ($50\%$) uniformly labeled $[\mathrm{U}\text{-}^{13}\mathrm{C}_6]\text{glucose}$, each labeled glucose yields two three-carbon $\mathrm{M}+3$ lactate molecules, and each unlabeled glucose yields unlabeled $\mathrm{M}+0$ lactate. The $\mathrm{M}+3$ fraction of lactate equals $f_{\mathrm{med}}$ times the fraction $f_{\mathrm{glc}\to\mathrm{lac}}$ of lactate derived from medium glucose:

$$
\begin{aligned}
f_{\mathrm{M}+3,\mathrm{lac}} &= f_{\mathrm{med}} \cdot f_{\mathrm{glc}\to\mathrm{lac}} \implies f_{\mathrm{glc}\to\mathrm{lac}} = \frac{f_{\mathrm{M}+3,\mathrm{lac}}}{f_{\mathrm{med}}}, \\
\text{Baseline:} &\quad f_{\mathrm{glc}\to\mathrm{lac}} = \frac{0.35}{0.50} = 0.70 \;(70\%), \\
\text{Inhibited:} &\quad f_{\mathrm{glc}\to\mathrm{lac}} = \frac{0.48}{0.50} = 0.96 \;(96\%).
\end{aligned}
$$

Thus a measured $\mathrm{M}+3$ fraction of $0.35$ at baseline means $70\%$ of lactate came from medium glucose, and $0.48$ after the inhibitor means 96%. The tracer shows where carbon goes, not how fast it flows.

## Two explanations for low ATP and different lactate

| Observation | Respiratory chain inhibited | Primary glycolytic defect |
|---|---|---|
| Oxygen consumption | falls sharply | stays near normal or falls only a little, if other fuels supply the mitochondria |
| Lactate | rises | falls |
| Lactate/pyruvate ratio | rises | stays the same or falls |
| Glucose uptake | rises (a compensation) | falls or limited by the defect |
| Effect of an extra electron acceptor | partly relieves the redox block | little effect |

The case states that lactate rises, which already favors the first explanation. A decisive measurement is the **oxygen consumption rate**, because a respiratory-chain inhibitor must reduce it, and a defect upstream of the mitochondria need not. Other discriminating tests are the lactate/pyruvate ratio, a glucose tracer, and a **rescue**: supplying an electron acceptor that lets $\mathrm{NADH}$ be reoxidized outside the chain (for example pyruvate in the medium) partly restores the redox balance if the chain is the problem, whereas it would be expected to do little for a glycolytic defect. Use at least two independent measurements, because each is indirect: lactate can also rise from hypoxia, from a fuel switch or from changes in lactate export.

## Common mistakes

- Assuming that low $\mathrm{ATP}$ with high lactate proves the respiratory chain is the primary defect, without measuring oxygen consumption.
- Reading a rise in lactate as faster glycolysis alone, when part of it can be a redox outlet.
- Counting lactate as a waste product with no role as an $\mathrm{NADH}$ outlet.
- Forgetting that glycolysis needs $\mathrm{NAD}^+$, so a respiratory-chain block threatens glycolysis too.
- Treating a tracer fraction as a rate.
- Using one measurement to separate two hypotheses that predict the same value for it.

## Worked example

**Problem.** A second synthetic culture has an $\mathrm{ATP}$ demand of $10\;\mathrm{mmol/(L\cdot h)}$, with $80\%$ supplied by complete oxidation of glucose ($32\;\mathrm{ATP/glucose}$) and the rest ($20\%$) by glycolysis to lactate ($2\;\mathrm{ATP/glucose}$). A complete block of oxidative phosphorylation forces all $\mathrm{ATP}$ to come from glycolysis. By how much must glucose uptake rise?

**Step 1–3: baseline uptake, post-block uptake, and fold change.**

$$
\begin{aligned}
U_0 &= \frac{0.8 \times 10}{32} + \frac{0.2 \times 10}{2} = 0.250 + 1.000 = 1.250\;\mathrm{mmol/(L\cdot h)}, \\
U_1 &= \frac{10}{2} = 5.0\;\mathrm{mmol/(L\cdot h)}, \\
\text{Fold change} &= \frac{U_1}{U_0} = \frac{5.0}{1.250} = 4.0\text{-fold}.
\end{aligned}
$$

A culture that depends less on glycolysis at baseline needs a larger relative rise.

**Step 4: check.** Whether the culture can reach $5.0\;\mathrm{mmol/(L\cdot h)}$ depends on glucose transport; a smaller increase would leave $\mathrm{ATP}$ below demand.

## Ungraded case studio: ATP demand, lactate and competing explanations

Use the synthetic values in this lesson to prepare a short self-check. Nothing is submitted, collected or graded.

1. **Account for carbon and ATP.** Calculate baseline glucose uptake and lactate output from the $6.4\;\mathrm{mmol/(L\cdot h)}$ $\mathrm{ATP}$ demand and the stated $90\%$ oxidative/$10\%$ glycolytic split. Then calculate the glucose uptake and lactate output if glycolysis alone must meet that demand after oxidative phosphorylation is blocked. Include units and the assumed $\mathrm{ATP}$ yields.
2. **Interpret the signals.** Compare the baseline and post-inhibitor lactate/pyruvate ratios. Use the $50\%$-labeled medium and the $0.48$ $\mathrm{M}+3$ lactate fraction to estimate the share of lactate from medium glucose. Say why that fraction does not give a rate.
3. **Separate the explanations.** Choose one primary measurement for respiratory-chain inhibition versus a primary glycolytic defect, predict the result under each explanation, and name one confound or reason to corroborate it with another measurement.

**Self-check:** the baseline calculation gives 0.50 mmol/(L·h) glucose uptake and $0.64\;\mathrm{mmol/(L\cdot h)}$ lactate output; glycolysis alone requires $3.2\;\mathrm{mmol/(L\cdot h)}$ of glucose and $6.4\;\mathrm{mmol/(L\cdot h)}$ of lactate ($3.2\;\mathrm{mmol/(L\cdot h)}$ glucose yields $6.4\;\mathrm{mmol/(L\cdot h)}$ lactate at $2$ lactate per glucose). The lactate/pyruvate ratio rises from $10$ to $40$, a fourfold shift toward a more reduced cytosol. The tracer result estimates 96% of lactate from medium glucose, but it is a source fraction rather than a flux. Oxygen consumption should fall sharply with respiratory-chain inhibition; it can remain closer to baseline with a primary glycolytic defect when other fuels support mitochondrial respiration. Hypoxia, fuel switching and transport changes can complicate either interpretation.

## Ungraded case studio: fed-to-fasting hepatic integration

This second synthetic case links the carbohydrate, fatty-acid, ketone-body and nitrogen pathways. The table gives arbitrary relative flux indices for two model states; the indices are not concentrations, are not calibrated rates, and do not form a mass-balanced dataset.

| Synthetic flux indicator | Fed-like state | Mobilization-like state |
|---|---:|---:|
| Hepatic glycogen breakdown | 2 | 8 |
| Hepatic gluconeogenic output | 2 | 8 |
| Adipose TAG-derived substrate delivery to liver | 1 | 7 |
| Hepatic fatty-acid oxidation | 2 | 9 |
| Hepatic ketone-body export | 1 | 8 |
| Hepatic malonyl-CoA signal | 8 | 2 |
| Urea output index | 4 | 5 |

Use the pattern to build a pathway explanation, not a quantitative balance. Address each point:

1. Identify why glycerol, lactate and glucogenic amino-acid carbon can support glucose production, while even-chain fatty-acid beta-oxidation supplies energy and acetyl-$\mathrm{CoA}$ but no net glucose carbon in humans. Odd-chain fatty acids are an exception because they yield gluconeogenic propionyl-$\mathrm{CoA}$.
2. Explain how lower malonyl-$\mathrm{CoA}$ can relieve $\text{CPT1}$ inhibition and align fatty-acid entry/oxidation with lower fatty-acid synthesis. The index pattern is consistent with that control but does not prove causality.
3. Connect acetyl-$\mathrm{CoA}$ from fatty-acid oxidation and competing oxaloacetate demand with hepatic ketone-body production. Explain why liver exports ketones for extrahepatic use rather than performing canonical ketolysis itself.
4. Explain why a modestly higher urea-output index alone does not quantify amino-acid breakdown or nitrogen balance. Name one additional measurement that would help.
5. State one limitation caused by the arbitrary indices, missing compartments or absent mass-balance constraints.

**Self-check:** the mobilization-like pattern is compatible with higher glycogen breakdown, gluconeogenic output, adipose substrate delivery, fatty-acid oxidation and ketone export, alongside a lower malonyl-$\mathrm{CoA}$ signal. Glycerol can enter hepatic gluconeogenesis through glycerol-$3$-phosphate and $\mathrm{DHAP}$; lactate and glucogenic amino acids supply other carbon. Oxidation of even-chain fatty acids provides reducing equivalents and acetyl-$\mathrm{CoA}$ but no net glucose carbon; odd-chain fatty acids can contribute propionyl-$\mathrm{CoA}$. Lower malonyl-$\mathrm{CoA}$ can release $\text{CPT1}$ inhibition, while acetyl-$\mathrm{CoA}$ and oxaloacetate availability help shape ketogenesis. The urea index is not a direct nitrogen-flux measurement, and the arbitrary values cannot establish a quantitative balance or cause.

## Limits of this lesson

All values are synthetic and idealized: complete inhibition, fixed $\mathrm{ATP}$ yields, no other fuels, and equilibrium of lactate dehydrogenase. Real cells use glutamine and fatty acids, differ in transporter capacity, and show partial inhibition. The lesson explains how to reason from measurements to a mechanism and gives no laboratory protocol.
