# Gluconeogenesis: bypass reactions, energy cost and reciprocal control

Gluconeogenesis makes glucose from non-carbohydrate carbon when glucose is not readily available. It shares many reversible reactions with glycolysis, but it is not glycolysis run backward: three glycolytic steps are strongly favorable in cells ($\Delta G \ll 0$) and require different bypass reactions. The pathway also consumes energy. Understanding the bypasses prevents a common bookkeeping error—treating glucose synthesis as a free reversal—and connects carbon supply to the reciprocal control introduced in the glycolysis lesson. Values here use a simplified mammalian liver context and are not a medical or nutritional recommendation.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain the three gluconeogenic bypasses and calculate the $\mathrm{ATP}$, $\mathrm{GTP}$ and $\mathrm{NADH}$ input needed to form glucose from pyruvate.
2. Interpret reciprocal regulation of glycolysis and gluconeogenesis and identify carbon sources that can or cannot support net glucose synthesis.

## Three bypasses replace the one-way steps

Most reactions between phosphoenolpyruvate ($\mathrm{PEP}$) and fructose $1,6$-bisphosphate ($\text{F1,6BP}$) operate near equilibrium ($\Delta G \approx 0$) and can run in either direction depending on mass action. Three steps cannot simply be reversed at useful cellular rates, so gluconeogenesis uses distinct exergonic bypasses:

$$
\begin{aligned}
\text{Bypass 1a (PC):} &\quad \mathrm{Pyruvate} + \mathrm{HCO}_3^- + \mathrm{ATP} \longrightarrow \mathrm{Oxaloacetate} + \mathrm{ADP} + \mathrm{P_i}, \\
\text{Bypass 1b (PEPCK):} &\quad \mathrm{Oxaloacetate} + \mathrm{GTP} \longrightarrow \mathrm{PEP} + \mathrm{GDP} + \mathrm{CO}_2, \\
\text{Bypass 2 (FBPase-1):} &\quad \text{Fructose }1,6\text{-bisphosphate} + \mathrm{H_2O} \longrightarrow \text{Fructose }6\text{-phosphate} + \mathrm{P_i}, \\
\text{Bypass 3 (G6Pase):} &\quad \text{Glucose }6\text{-phosphate} + \mathrm{H_2O} \longrightarrow \mathrm{Glucose} + \mathrm{P_i}.
\end{aligned}
$$

1. **Pyruvate kinase bypass.** Mitochondrial pyruvate carboxylase (PC) uses $\mathrm{ATP}$ and bicarbonate to convert pyruvate to oxaloacetate. Phosphoenolpyruvate carboxykinase ($\mathrm{PEPCK}$) uses $\mathrm{GTP}$ to convert oxaloacetate to $\mathrm{PEP}$ while releasing $\mathrm{CO}_2$. These two reactions replace the $\mathrm{ATP}$-producing $\mathrm{PEP}$-to-pyruvate step of glycolysis. Oxaloacetate can be transferred between compartments indirectly as malate or aspartate; it does not freely cross the inner mitochondrial membrane.
2. **Phosphofructokinase-1 bypass.** Fructose $1,6$-bisphosphatase ($\text{FBPase-1}$) hydrolyzes fructose $1,6$-bisphosphate to fructose $6$-phosphate and inorganic phosphate. This is not the reverse of ATP-driven PFK-1: it removes a phosphate rather than making $\mathrm{ATP}$.
3. **Hexokinase/glucokinase bypass.** Glucose $6$-phosphatase ($\text{G6Pase}$) hydrolyzes glucose $6$-phosphate to glucose and inorganic phosphate. This avoids reversing the strongly favorable phosphorylation of glucose. In humans, the liver and kidney are major sites of glucose production and release; most tissues use glucose $6$-phosphate locally instead of exporting free glucose.

These separate reactions prevent a direct, wasteful cycle in which $\mathrm{ATP}$ is consumed by a kinase while the same substrate is immediately dephosphorylated. The bypasses have their own regulation and are not interchangeable with the glycolytic enzymes.

## Count the energy input

Starting from two pyruvate molecules, the overall net stoichiometry of gluconeogenesis requires **$4\;\mathrm{ATP}$, $2\;\mathrm{GTP}$ and $2\;\mathrm{NADH}$**:

$$
\begin{aligned}
2\,\mathrm{Pyruvate} &+ 4\,\mathrm{ATP} + 2\,\mathrm{GTP} + 2\,\mathrm{NADH} + 2\,\mathrm{H}^+ + 4\,\mathrm{H_2O} \\
&\longrightarrow \mathrm{Glucose} + 4\,\mathrm{ADP} + 2\,\mathrm{GDP} + 6\,\mathrm{P_i} + 2\,\mathrm{NAD}^+.
\end{aligned}
$$

Breaking down the six high-energy phosphate equivalents per glucose: $2\;\mathrm{ATP}$ are spent at pyruvate carboxylase, $2\;\mathrm{GTP}$ at $\mathrm{PEPCK}$, and $2\;\mathrm{ATP}$ at phosphoglycerate kinase (converting two $3$-phosphoglycerates to $1,3$-bisphosphoglycerate), while $2\;\mathrm{NADH}$ reduce $1,3$-bisphosphoglycerate to glyceraldehyde $3$-phosphate. This is an input cost, not an $\mathrm{ATP}$ yield. When lactate is the carbon source, lactate oxidation to pyruvate ($2\,\mathrm{Lactate} + 2\,\mathrm{NAD}^+ \to 2\,\mathrm{Pyruvate} + 2\,\mathrm{NADH} + 2\,\mathrm{H}^+$) supplies cytosolic $\mathrm{NADH}$, so the redox ledger at the start differs from the pyruvate case. State the input substrate and the accounting boundary before comparing pathways.

Carbon sources enter at different points. Lactate and alanine can supply pyruvate; glycerol enters as a triose-phosphate intermediate. Many amino-acid carbon skeletons can contribute through pyruvate or cycle intermediates. In mammals, oxidation of even-chain fatty acids produces acetyl-$\mathrm{CoA}$ but no net glucose carbon: the two carbons entering the TCA cycle as acetyl-$\mathrm{CoA}$ are balanced by two $\mathrm{CO}_2$ released per turn, leaving $\Delta n_{\mathrm{OAA}} = 0$ and no net route from acetyl-$\mathrm{CoA}$ back to oxaloacetate:

$$
\text{Acetyl-}\mathrm{CoA}\;(2\mathrm{C}) + \mathrm{OAA}\;(4\mathrm{C}) \longrightarrow \mathrm{Citrate}\;(6\mathrm{C}) \longrightarrow 2\,\mathrm{CO}_2\;(2\mathrm{C}) + \mathrm{OAA}\;(4\mathrm{C}) \implies \Delta\mathrm{OAA}_{\mathrm{net}} = 0.
$$

The glycerol portion of a triacylglycerol is a distinct glucose precursor; do not treat the fatty-acid chains and glycerol backbone as the same carbon source.

## Reciprocal regulation limits futile cycling

Summing glycolysis ($\mathrm{Glucose} \to 2\,\mathrm{Pyruvate} + 2\,\mathrm{ATP}_{\mathrm{net}} + 2\,\mathrm{NADH}$) and gluconeogenesis ($2\,\mathrm{Pyruvate} + 4\,\mathrm{ATP} + 2\,\mathrm{GTP} + 2\,\mathrm{NADH} \to \mathrm{Glucose}$) shows the exact energetic penalty of running both pathways simultaneously at equal rate:

$$
\begin{aligned}
\text{Net substrate cycle:} &\quad 2\,\mathrm{ATP} + 2\,\mathrm{GTP} + 4\,\mathrm{H_2O} \longrightarrow 2\,\mathrm{ADP} + 2\,\mathrm{GDP} + 4\,\mathrm{P_i} + \text{heat}, \\
\text{At PFK-1 / FBPase-1 pair:} &\quad \mathrm{ATP} + \mathrm{H_2O} \longrightarrow \mathrm{ADP} + \mathrm{P_i} \qquad (\Delta G_{\mathrm{cycle}} \approx -51.4\;\mathrm{kJ/mol}).
\end{aligned}
$$

In liver, fructose $2,6$-bisphosphate ($\text{F2,6BP}$) coordinates this key opposing pair: it activates $\text{PFK-1}$ (favoring glycolysis) and inhibits $\text{FBPase-1}$ (opposing gluconeogenesis). A higher $\text{F2,6BP}$ concentration therefore favors use of glucose through glycolysis rather than simultaneous high flux through the opposing step. $\mathrm{AMP}$ also signals low energy availability: it activates $\text{PFK-1}$ and inhibits $\text{FBPase-1}$. In the liver isoform of the bifunctional $\text{PFK-2/FBPase-2}$ regulator, glucagon signaling lowers $\text{F2,6BP}$; the reciprocal enzyme effects then favor gluconeogenic direction. This is a tissue-specific regulatory example, not a rule that every cell responds identically.

Glycolysis and gluconeogenesis can both be active in a tissue because different cells, compartments or time periods contribute, but strong simultaneous flux through the same reversible segment would waste energy. $\text{F2,6BP}$ and $\mathrm{AMP}$ help coordinate opposing control points; substrate supply, hormones and enzyme expression add other layers. A single metabolite concentration cannot establish whole-organ glucose output or flux.

## Worked example

**Problem.** A synthetic hepatic preparation converts $2.5\;\mathrm{mol}$ of pyruvate pairs ($5.0\;\mathrm{mol}$ pyruvate) to $2.5\;\mathrm{mol}$ glucose through gluconeogenesis. How much $\mathrm{ATP}$, $\mathrm{GTP}$ and $\mathrm{NADH}$ does the stated pathway accounting require?

**Step 1 & 2: scale the per-glucose stoichiometry ($4\;\mathrm{ATP}$, $2\;\mathrm{GTP}$, $2\;\mathrm{NADH}$) by $2.5\;\mathrm{mol}$.**

$$
\begin{aligned}
n_{\mathrm{ATP}} &= 2.5\;\mathrm{mol\ glucose} \times \frac{4\;\mathrm{mol\ ATP}}{1\;\mathrm{mol\ glucose}} = 10\;\mathrm{mol\ ATP}, \\
n_{\mathrm{GTP}} &= 2.5\;\mathrm{mol\ glucose} \times \frac{2\;\mathrm{mol\ GTP}}{1\;\mathrm{mol\ glucose}} = 5\;\mathrm{mol\ GTP}, \\
n_{\mathrm{NADH}} &= 2.5\;\mathrm{mol\ glucose} \times \frac{2\;\mathrm{mol\ NADH}}{1\;\mathrm{mol\ glucose}} = 5\;\mathrm{mol\ NADH}, \\
n_{\sim\mathrm{P}} &= 10 + 5 = 15\;\mathrm{mol\ high\text{-}energy\ phosphate\ equivalents}.
\end{aligned}
$$

The six high-energy phosphate equivalents per glucose are split between $\mathrm{ATP}$ ($4$) and $\mathrm{GTP}$ ($2$); they are not six $\mathrm{ATP}$ molecules. The accounting also excludes the energy required to make the precursor pyruvate from other fuels.

## Common mistakes

- Reversing $\text{PFK-1}$ or pyruvate kinase directly instead of using the bypass reactions.
- Counting $\mathrm{PEPCK}$’s $\mathrm{GTP}$ use but omitting the $\mathrm{ATP}$ used by pyruvate carboxylase.
- Treating glucose $6$-phosphatase hydrolysis as an $\mathrm{ATP}$-producing reaction.
- Saying gluconeogenesis costs only six $\mathrm{ATP}$ molecules instead of $4\;\mathrm{ATP}$ plus $2\;\mathrm{GTP}$ and $2\;\mathrm{NADH}$ from pyruvate.
- Claiming that even-chain fatty-acid acetyl-$\mathrm{CoA}$ supplies net glucose in mammals.
- Treating a liver regulatory example as a universal response of all tissues.

## Practice and references

The accompanying items are public formative checks with unlimited retries; responses are not collected or graded. For pathway details, see the link-only [KEGG glycolysis/gluconeogenesis map](https://www.kegg.jp/entry/map00010) and [Reactome human gluconeogenesis pathway](https://reactome.org/content/detail/R-HSA-70263). The reciprocal-enzyme example is supported by the primary study [Van Schaftingen and Hers, 1981](https://pubmed.ncbi.nlm.nih.gov/6265919/). No pathway diagram or article text is reproduced here.
