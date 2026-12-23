# Ketone-body synthesis and use: a fasting fuel connection

Ketone bodies let the liver export a water-soluble form of acetyl-$\mathrm{CoA}$-derived carbon. Their synthesis and use connect fatty-acid $\beta$-oxidation, gluconeogenesis, the citric acid cycle and mitochondrial redox. In a simplified fasting model, hepatic fatty-acid oxidation supplies acetyl-$\mathrm{CoA}$ and $\mathrm{NADH}$ while gluconeogenesis competes for carbon intermediates. Extrahepatic mitochondria use ketones through the $\mathrm{SCOT}$-dependent oxidative route. Mature hepatocytes generally lack that route, but this does not mean every liver cell or pathway is unable to handle ketone-derived carbon.

## Learning objectives

By the end of this lesson, you should be able to:

1. Identify the three ketone bodies and explain how acetyl-$\mathrm{CoA}$, mitochondrial redox and gluconeogenic demand relate to hepatic ketogenesis.
2. Trace ketone-body use in extrahepatic mitochondria and explain why liver exports rather than oxidizes the ketones it makes through canonical $\mathrm{SCOT}$-dependent ketolysis.
3. Calculate conditional $\mathrm{ATP}$-equivalent output from acetoacetate and $\mathrm{D}$-$\beta$-hydroxybutyrate under stated $\mathrm{P/O}$ and $\mathrm{SCOT}$ opportunity-cost assumptions.
4. Distinguish canonical $\mathrm{SCOT}$-dependent oxidative ketolysis from reported $\mathrm{SCOT}$-independent anabolic use in hepatocytes, and state the evidence’s species and pathway boundary.

## Make and export ketone bodies in liver mitochondria

The three commonly named ketone bodies are acetoacetate ($\mathrm{AcAc}$), $\mathrm{D}$-$\beta$-hydroxybutyrate ($\text{D-BHB}$) and acetone. In the liver mitochondrial matrix, high fatty-acid oxidation supplies acetyl-$\mathrm{CoA}$ for ketogenesis through thiolase, mitochondrial $\text{HMG-CoA}$ synthase ($\mathrm{HMGCS2}$), and $\text{HMG-CoA}$ lyase ($\mathrm{HMGCL}$):

$$
\begin{aligned}
\text{Thiolase:} &\quad 2\,\text{Acetyl-}\mathrm{CoA} \rightleftharpoons \text{Acetoacetyl-}\mathrm{CoA} + \mathrm{CoA}, \\
\text{HMGCS2:} &\quad \text{Acetoacetyl-}\mathrm{CoA} + \text{Acetyl-}\mathrm{CoA} + \mathrm{H_2O} \longrightarrow \text{HMG-CoA} + \mathrm{CoA}, \\
\text{HMGCL:} &\quad \text{HMG-CoA} \longrightarrow \mathrm{Acetoacetate} + \text{Acetyl-}\mathrm{CoA}, \\
\text{Net ketogenesis:} &\quad 2\,\text{Acetyl-}\mathrm{CoA} + \mathrm{H_2O} \longrightarrow \mathrm{Acetoacetate} + 2\,\mathrm{CoA} + \mathrm{H}^+.
\end{aligned}
$$

Acetoacetate can be reduced to $\text{D-BHB}$ by $\beta$-hydroxybutyrate dehydrogenase ($\mathrm{BDH1}$) or can decarboxylate spontaneously to acetone plus $\mathrm{CO}_2$. $\beta$-Hydroxybutyrate is not chemically a ketone, but it is grouped with the ketone bodies by its metabolic relationship to acetoacetate.

Because $\mathrm{BDH1}$ operates near equilibrium in the mitochondrial matrix, the $[\text{D-BHB}]/[\mathrm{AcAc}]$ ratio tracks the matrix $[\mathrm{NADH}]/[\mathrm{NAD}^+]$ redox ratio at fixed matrix $\mathrm{pH}$:

$$
\begin{aligned}
\mathrm{Acetoacetate} + \mathrm{NADH} + \mathrm{H}^+ &\xrightleftharpoons{\mathrm{BDH1}} \text{D-BHB} + \mathrm{NAD}^+, \\
\frac{[\text{D-BHB}]}{[\mathrm{AcAc}]} &= K_{\mathrm{BDH1}}\,[\mathrm{H}^+]_{\mathrm{matrix}}\,\frac{[\mathrm{NADH}]_{\mathrm{matrix}}}{[\mathrm{NAD}^+]_{\mathrm{matrix}}}.
\end{aligned}
$$

A more reduced matrix favors $\text{D-BHB}$; this is a redox-linked ratio, not a direct measurement of whole-body $\mathrm{ATP}$ production.

During fasting, fatty-acid delivery and $\beta$-oxidation can increase while the liver also makes glucose. Oxaloacetate and other intermediates participate in gluconeogenesis; depending on supply and demand, this can limit how much acetyl-$\mathrm{CoA}$ is condensed into citrate and favor ketone-body production. This is a network-level connection, not a rule that oxaloacetate always becomes depleted or that the citric acid cycle stops.

## Use ketones in extrahepatic mitochondria

In extrahepatic mitochondria, $\text{D-BHB}$ is oxidized to acetoacetate by $\mathrm{BDH1}$ (producing $1\;\mathrm{NADH}$), $\mathrm{SCOT/OXCT1}$ transfers $\mathrm{CoA}$ from succinyl-$\mathrm{CoA}$ to acetoacetate (bypassing one $\mathrm{GTP}$-forming succinyl-$\mathrm{CoA}$ synthetase step), and thiolase cleaves acetoacetyl-$\mathrm{CoA}$ into two acetyl-$\mathrm{CoA}$ molecules:

$$
\begin{aligned}
\text{BDH1 (for D-BHB):} &\quad \text{D-BHB} + \mathrm{NAD}^+ \longrightarrow \mathrm{Acetoacetate} + \mathrm{NADH} + \mathrm{H}^+, \\
\text{SCOT / OXCT1:} &\quad \mathrm{Acetoacetate} + \text{Succinyl-}\mathrm{CoA} \longrightarrow \text{Acetoacetyl-}\mathrm{CoA} + \mathrm{Succinate} \quad (-1\;\mathrm{GTP}\text{ opportunity cost}), \\
\text{Thiolase:} &\quad \text{Acetoacetyl-}\mathrm{CoA} + \mathrm{CoA} \longrightarrow 2\,\text{Acetyl-}\mathrm{CoA}.
\end{aligned}
$$

Tissues with mitochondria can oxidize ketones when transport, enzyme expression and metabolic conditions support it. Red blood cells cannot perform mitochondrial ketolysis because they lack mitochondria. These tissue distinctions describe pathway capacity; they do not say that every cell in a named tissue has identical enzyme levels or fuel use.

## Conditional ATP-equivalent accounting

A transparent estimate must state its convention. Use the course’s illustrative $\mathrm{P/O}$ values of $2.5\;\mathrm{ATP}$ per $\mathrm{NADH}$ and $1.5$ per $\mathrm{FADH}_2$, count $1\;\mathrm{GTP}$ as $1\;\mathrm{ATP}$-equivalent, assume complete oxidation of both acetyl-$\mathrm{CoA}$ molecules, and ignore transport, leak, maintenance and biosynthetic withdrawal. Two acetyl-$\mathrm{CoA}$ make $6\;\mathrm{NADH}$, $2\;\mathrm{FADH}_2$ and $2\;\mathrm{GTP}$ in two cycle turns; subtracting the $1\;\mathrm{GTP}$ bypassed at $\mathrm{SCOT}$ leaves $1$ net $\mathrm{GTP}$-equivalent:

$$
\begin{aligned}
Y_{\mathrm{ATP}}(\mathrm{AcAc}) &= 6(2.5) + 2(1.5) + (2 - 1) = 15.0 + 3.0 + 1.0 = 19.0\;\mathrm{ATP\ equiv/mol}, \\
Y_{\mathrm{ATP}}(\text{D-BHB}) &= (6 + 1)(2.5) + 2(1.5) + (2 - 1) = 17.5 + 3.0 + 1.0 = 21.5\;\mathrm{ATP\ equiv/mol}.
\end{aligned}
$$

| Starting ketone, per mole | NADH counted | FADH2 | Net GTP-equivalents | Conditional ATP-equivalents |
|---|---:|---:|---:|---:|
| Acetoacetate | 6 | 2 | 1 | 6(2.5) + 2(1.5) + 1 = **19** |
| D-BHB | 7 | 2 | 1 | 7(2.5) + 2(1.5) + 1 = **21.5** |

The extra $\mathrm{NADH}$ for $\text{D-BHB}$ comes from its oxidation to acetoacetate ($+2.5\;\mathrm{ATP}$-equivalents). Thus, under this explicitly chosen convention, $2.0\;\mathrm{mmol}$ of $\text{D-BHB}$ correspond to $43\;\mathrm{mmol\ ATP}$-equivalents if completely oxidized. This is a model estimate, not a fixed cellular yield: $\mathrm{P/O}$ ratios, proton leak, transport costs, tissue state, and diversion of acetyl-$\mathrm{CoA}$ change observed conservation. Do not interpret a blood ketone concentration or $\mathrm{BHB}/\text{acetoacetate}$ ratio as a direct $\mathrm{ATP}$ production rate.

## What does “liver does not use ketones” mean?

Human tissue measurements reported SCOT protein in several oxidative tissues but did not detect it in liver samples, supporting the standard distinction between hepatic ketogenesis and $\mathrm{SCOT}$-dependent extrahepatic ketolysis. That evidence supports a pathway-specific claim about canonical oxidation; it does not prove that every liver cell lacks every route for ketone-carbon uptake or metabolism.

A 2025 stable-isotope study in mice and primary mouse hepatocytes reported ketone-derived carbon entering lipid synthesis, including polyunsaturated-fatty-acid elongation through an $\mathrm{AACS}$-dependent route. This is $\mathrm{SCOT}$-independent anabolic use, not evidence that hepatocytes perform the canonical SCOT-dependent oxidative route or obtain the $\mathrm{ATP}$-equivalent yield in the table from those lipids. Keep species, cell type and metabolic fate attached to the claim. The primary studies are linked only below; no paper text, figures or data are imported.

## Worked example

**Problem.** A synthetic extrahepatic mitochondrial model completely oxidizes $2.0\;\mathrm{mmol}$ $\text{D-BHB}$. Use $2.5\;\mathrm{ATP}$ per $\mathrm{NADH}$, $1.5$ per $\mathrm{FADH}_2$, one $\mathrm{GTP}$ per cycle turn, and the $\mathrm{SCOT}$ bypass of one $\mathrm{GTP}$-forming step. How many $\mathrm{mmol\ ATP}$-equivalents does the model assign?

**Step 1–3: cofactor count, per-mole yield, and scaling to $2.0\;\mathrm{mmol}$.**

$$
\begin{aligned}
\text{Cofactors per mol D-BHB:} &\quad (6_{\mathrm{TCA}} + 1_{\mathrm{BDH1}}) = 7\;\mathrm{NADH}, \quad 2\;\mathrm{FADH}_2, \quad (2_{\mathrm{TCA}} - 1_{\mathrm{SCOT}}) = 1\;\mathrm{GTP}_{\mathrm{net}}, \\
\text{Per-mol yield:} &\quad 7(2.5) + 2(1.5) + 1 = 21.5\;\mathrm{ATP\ equiv/mol}, \\
\text{Total for } 2.0\;\mathrm{mmol}: &\quad 2.0\;\mathrm{mmol} \times 21.5\;\frac{\mathrm{mmol\ ATP\ equiv}}{\mathrm{mmol\ D\text{-}BHB}} = 43\;\mathrm{mmol\ ATP\ equiv}.
\end{aligned}
$$

This answer belongs only to the model and assumptions stated in the problem.

## Common mistakes

- Treating $\beta$-hydroxybutyrate as chemically a ketone rather than a metabolically grouped ketone body.
- Assuming the liver oxidizes the ketone bodies it produces; it lacks $\mathrm{SCOT}$ for the canonical ketolysis step.
- Saying all tissues can use ketones; red blood cells lack mitochondria.
- Treating a high $\beta$-hydroxybutyrate/acetoacetate ratio as an $\mathrm{ATP}$-yield measurement rather than a redox-linked ratio.
- Forgetting that $\mathrm{SCOT}$ diverts succinyl-$\mathrm{CoA}$ from one $\mathrm{GTP}$-forming step when making a conditional $\mathrm{ATP}$-equivalent estimate.
- Claiming gluconeogenesis always shuts down the citric acid cycle or completely removes oxaloacetate.
- Confusing hepatic ketone-body synthesis with extrahepatic ketone-body utilization.

## Practice and references

The accompanying questions are open formative checks with unlimited retries; responses are not collected or graded. For pathway context, see the link-only [Reactome human ketone-body metabolism pathway](https://reactome.org/content/detail/R-HSA-74182), the [NCBI Bookshelf ketogenesis overview](https://www.ncbi.nlm.nih.gov/books/NBK493179/) and the review [Metabolic and Signaling Roles of Ketone Bodies](https://pmc.ncbi.nlm.nih.gov/articles/PMC8922216/). Primary studies include [Fukao et al. (1997), tissue distribution of ketone-utilization enzymes](https://doi.org/10.1203/00006450-199710000-00013) and [Queathem et al. (2025), ketone-derived carbon in mouse hepatic lipid synthesis](https://doi.org/10.1126/sciadv.ads0535). These links support tissue-specific pathway distinctions; no source text, figure, table or dataset is reproduced here.
