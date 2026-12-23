# The pentose phosphate pathway: NADPH, ribose and carbon exchange

Glucose $6$-phosphate sits at a branch point. It can continue through glycolysis, enter glycogen storage, or pass through the pentose phosphate pathway (PPP). The PPP supplies cytosolic $\mathrm{NADPH}$ for reductive reactions and ribose $5$-phosphate for nucleotide synthesis, while returning some carbon to glycolysis. It is not a direct $\mathrm{ATP}$-producing pathway. Following both its redox and carbon ledgers helps explain how cells match pathway flux to biosynthetic and redox demand.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate oxidative-branch $\mathrm{NADPH}$ and carbon dioxide outputs from glucose $6$-phosphate and distinguish $\mathrm{NADPH}$ production from $\mathrm{ATP}$ yield.
2. Explain how reversible nonoxidative reactions connect pentose needs to glycolytic carbon and how $\mathrm{NADP}^+$ availability relates to oxidative-branch flux.
3. Calculate a labeled-ribose fraction from a synthetic isotopomer distribution and explain why labeling alone does not quantify pathway flux.

## Oxidative branch: capture reducing power and release one carbon

In the oxidative branch, glucose $6$-phosphate dehydrogenase ($\mathrm{G6PD}$) oxidizes glucose $6$-phosphate ($\mathrm{G6P}$) and reduces $\mathrm{NADP}^+$ to $\mathrm{NADPH}$. A lactonase opens the product ring, then $6$-phosphogluconate dehydrogenase ($\mathrm{6PGD}$) performs a second oxidation and releases $\mathrm{CO}_2$, yielding ribulose $5$-phosphate ($\mathrm{Ru5P}$):

$$
\begin{aligned}
\text{G6PD:} &\quad \mathrm{G6P} + \mathrm{NADP}^+ \longrightarrow 6\text{-Phosphoglucono-}\delta\text{-lactone} + \mathrm{NADPH} + \mathrm{H}^+, \\
\text{Lactonase:} &\quad 6\text{-Phosphoglucono-}\delta\text{-lactone} + \mathrm{H_2O} \longrightarrow 6\text{-Phosphogluconate} + \mathrm{H}^+, \\
\text{6PGD:} &\quad 6\text{-Phosphogluconate} + \mathrm{NADP}^+ \longrightarrow \mathrm{Ru5P} + \mathrm{CO}_2 + \mathrm{NADPH}, \\
\text{Net oxidative pass:} &\quad \mathrm{G6P}\;(6\mathrm{C}) + 2\,\mathrm{NADP}^+ + \mathrm{H_2O} \longrightarrow \mathrm{Ru5P}\;(5\mathrm{C}) + \mathrm{CO}_2\;(1\mathrm{C}) + 2\,\mathrm{NADPH} + 2\,\mathrm{H}^+.
\end{aligned}
$$

The net bookkeeping per glucose $6$-phosphate is **2 NADPH, 1 CO2 and 1 ribulose 5-phosphate**. The six-carbon sugar becomes a five-carbon sugar plus carbon dioxide.

$\mathrm{NADPH}$ is a reducing currency for biosynthesis and cellular redox maintenance; $\mathrm{NADH}$ commonly transfers electrons toward respiratory $\mathrm{ATP}$ synthesis. They are not interchangeable labels. The oxidative PPP itself does not directly make $\mathrm{ATP}$. It diverts glucose $6$-phosphate away from glycolysis to support $\mathrm{NADPH}$ and pentose needs, and its carbon may later return to glycolytic intermediates.

$\mathrm{G6PD}$ requires $\mathrm{NADP}^+$ as a substrate. When the $[\mathrm{NADPH}]/[\mathrm{NADP}^+]$ balance indicates a high supply of reducing equivalents, product feedback and substrate availability tend to limit further oxidative flux. When $\mathrm{NADPH}$ is used and $\mathrm{NADP}^+$ becomes available, the oxidative branch can run faster if glucose $6$-phosphate is available. This is a useful control model, not a complete predictor of flux: substrate supply, enzyme amount, other reactions and compartment also matter.

## Nonoxidative branch: rearrange sugars without changing total carbon

Ribulose $5$-phosphate can be isomerized to ribose $5$-phosphate ($\mathrm{R5P}$) for nucleotide synthesis or epimerized to xylulose $5$-phosphate ($\mathrm{Xu5P}$). Reversible transketolase ($\mathrm{TK}$) reactions transfer two-carbon units, and transaldolase ($\mathrm{TA}$) transfers a three-carbon unit while strictly conserving total carbon ($15\,\mathrm{C} \rightleftharpoons 15\,\mathrm{C}$):

$$
\begin{aligned}
\text{TK (1):} &\quad \mathrm{Xu5P}\;(5\mathrm{C}) + \mathrm{R5P}\;(5\mathrm{C}) \rightleftharpoons \mathrm{S7P}\;(7\mathrm{C}) + \mathrm{G3P}\;(3\mathrm{C}), \\
\text{TA:} &\quad \mathrm{S7P}\;(7\mathrm{C}) + \mathrm{G3P}\;(3\mathrm{C}) \rightleftharpoons \mathrm{E4P}\;(4\mathrm{C}) + \mathrm{F6P}\;(6\mathrm{C}), \\
\text{TK (2):} &\quad \mathrm{Xu5P}\;(5\mathrm{C}) + \mathrm{E4P}\;(4\mathrm{C}) \rightleftharpoons \mathrm{F6P}\;(6\mathrm{C}) + \mathrm{G3P}\;(3\mathrm{C}), \\
\text{Net nonoxidative:} &\quad 3\,\mathrm{Pentose\text{-}P}\;(15\mathrm{C}) \rightleftharpoons 2\,\mathrm{F6P}\;(12\mathrm{C}) + 1\,\mathrm{G3P}\;(3\mathrm{C}).
\end{aligned}
$$

In the common net accounting, **3 pentose phosphates (15 carbons) can form 2 fructose 6-phosphate plus 1 glyceraldehyde 3-phosphate (also 15 carbons)**. These products can re-enter glycolysis or related pathways.

The two branches can meet different needs. If a cell needs ribose for nucleotides more than $\mathrm{NADPH}$, glycolytic intermediates ($\mathrm{F6P}$ and $\mathrm{G3P}$) can be rearranged through the reverse nonoxidative reactions toward ribose $5$-phosphate without requiring oxidative decarboxylation for every pentose. If $\mathrm{NADPH}$ demand is high relative to ribose demand, six $\mathrm{G6P}$ can pass through the oxidative branch ($6\,\mathrm{G6P} \to 6\,\mathrm{Ru5P} + 6\,\mathrm{CO}_2 + 12\,\mathrm{NADPH}$), rearrange to $4\,\mathrm{F6P} + 2\,\mathrm{G3P}$, and—when gluconeogenic enzymes recycle $2\,\mathrm{G3P} \to 1\,\mathrm{F6P} \to \mathrm{G6P}$—yield an overall full-recycling stoichiometry:

$$
\mathrm{G6P} + 12\,\mathrm{NADP}^+ + 7\,\mathrm{H_2O} \longrightarrow 6\,\mathrm{CO}_2 + 12\,\mathrm{NADPH} + 12\,\mathrm{H}^+ + \mathrm{P_i}.
$$

That recycling can permit additional $\mathrm{NADPH}$ production, but the complete carbon and energy cost depends on the routes used to regenerate the starting hexose phosphate.

## Worked example

**Problem.** A synthetic preparation sends $6\;\mathrm{mol}$ of glucose $6$-phosphate through one pass of the oxidative branch. What amounts of $\mathrm{NADPH}$, $\mathrm{CO}_2$ and ribulose $5$-phosphate are produced?

**Step 1 & 2: scale the per-molecule oxidative ledger by $6\;\mathrm{mol}$.**

$$
\begin{aligned}
n_{\mathrm{NADPH}} &= 6\;\mathrm{mol\ G6P} \times \frac{2\;\mathrm{mol\ NADPH}}{1\;\mathrm{mol\ G6P}} = 12\;\mathrm{mol\ NADPH}, \\
n_{\mathrm{CO}_2} &= 6\;\mathrm{mol\ G6P} \times \frac{1\;\mathrm{mol\ CO}_2}{1\;\mathrm{mol\ G6P}} = 6\;\mathrm{mol\ CO}_2, \\
n_{\mathrm{Ru5P}} &= 6\;\mathrm{mol\ G6P} \times \frac{1\;\mathrm{mol\ Ru5P}}{1\;\mathrm{mol\ G6P}} = 6\;\mathrm{mol\ Ru5P}.
\end{aligned}
$$

No $\mathrm{ATP}$ is included as a direct product. The $\mathrm{NADPH}$ count describes reducing equivalents; it does not by itself reveal how much glucose carbon will later re-enter glycolysis.

## Reading a carbon-tracer pattern

Stable-isotope tracing follows labeled atoms from a supplied nutrient into measured metabolites. In mass-isotopomer notation, $\mathrm{M}+0$ contains no tracer-derived heavy-carbon increment, $\mathrm{M}+1$ contains one $^{13}\mathrm{C}$ atom above the unlabeled mass, and $\mathrm{M}+2$ contains two. These labels describe how many heavy carbons a molecule contains, not which positions carry them or how quickly the pool turns over.

**Synthetic example.** Cells receive a mixture containing $[1,2\text{-}^{13}\mathrm{C}_2]\text{glucose}$. A teaching dataset reports ribose $5$-phosphate as $\mathrm{M}+0 = 40\%$, $\mathrm{M}+1 = 45\%$ and $\mathrm{M}+2 = 15\%$:

$$
\begin{aligned}
f_{\mathrm{M}+0} + f_{\mathrm{M}+1} + f_{\mathrm{M}+2} &= 40\% + 45\% + 15\% = 100\%, \\
f_{\mathrm{labeled}} &= f_{\mathrm{M}+1} + f_{\mathrm{M}+2} = 45\% + 15\% = 60\%.
\end{aligned}
$$

The fraction with at least one labeled carbon is **$60\%$**. This arithmetic describes the measured distribution in the example; it is not an observed biological result.

The label pattern can support the claim that carbon from the labeled glucose reached ribose $5$-phosphate, but labeling alone cannot tell how much ribose came through each branch or give a PPP flux. The oxidative branch removes glucose carbon $1$ as $^{13}\mathrm{CO}_2$ (leaving one $^{13}\mathrm{C}$, tending toward $\mathrm{M}+1$ pentose), while nonoxidative transketolase and transaldolase reactions rearrange intact two-carbon units (which can produce $\mathrm{M}+2$ or other isotopomers). The resulting isotopomers depend on atom positions, substrate enrichment, unlabeled inputs, pathway exchange and sampling conditions. A quantitative flux estimate requires a suitable atom-transition/network model fitted to multiple measurements and an uncertainty analysis.

Primary studies illustrate both the potential and the limits. Lee and colleagues used $[1,2\text{-}^{13}\mathrm{C}_2]\text{glucose}$ with ribose and lactate mass-isotopomer analysis to estimate pentose-cycle and relative transketolase/transaldolase activity in their modeled experimental system. Metallo and colleagues found that tracer choice changed the precision of mammalian-cell flux estimates, with $[1,2\text{-}^{13}\mathrm{C}_2]\text{glucose}$ performing well for their tumor-cell model and analysis. Neither result makes one isotopomer percentage a universal flux marker.

## Common mistakes

- Calling $\mathrm{NADPH}$ “$\mathrm{NADH}$” or treating $\mathrm{NADPH}$ as $\mathrm{ATP}$.
- Counting three carbons lost from each glucose $6$-phosphate; only one $\mathrm{CO}_2$ leaves in the oxidative pass described here.
- Assuming every ribose $5$-phosphate molecule must come through oxidative decarboxylation.
- Forgetting that transketolase and transaldolase rearrange carbon while preserving total carbon atoms.
- Inferring pathway flux from $\mathrm{NADPH}$ concentration alone without considering $\mathrm{NADP}^+$, substrate supply, demand and other reactions.
- Treating a possible carbon-recycling route as having no energetic or pathway cost.
- Reading $\mathrm{M}+1$ or $\mathrm{M}+2$ as a direct rate or a unique branch contribution without an atom-mapping model.

## Practice and references

The accompanying items are open formative checks with unlimited retries; responses are not collected or graded. See the link-only [KEGG pentose phosphate pathway map](https://www.kegg.jp/entry/map00030), [Reactome human pentose phosphate pathway](https://reactome.org/content/detail/R-HSA-71336), [Lee et al. (1998)](https://doi.org/10.1152/ajpendo.1998.274.5.E843) and [Metallo et al. (2009)](https://doi.org/10.1016/j.jbiotec.2009.07.010). No pathway diagram, source text, figure or study data are reproduced here.
