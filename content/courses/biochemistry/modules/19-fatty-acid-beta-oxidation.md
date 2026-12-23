# Fatty-acid beta-oxidation: acetyl-CoA and reducing equivalents

Long-chain fatty acids can supply acetyl-$\mathrm{CoA}$ and reduced electron carriers to mitochondrial metabolism. Before estimating energy yield, keep three steps distinct: activation of the fatty acid, transport of long-chain acyl groups into the mitochondrial matrix, and the repeated $\beta$-oxidation reactions. The resulting acetyl-$\mathrm{CoA}$ then enters the citric acid cycle, while $\mathrm{NADH}$ and $\mathrm{FADH}_2$ can donate electrons to oxidative phosphorylation. This lesson uses saturated, even-chain fatty acids for its main accounting model; unsaturated, odd-chain, and peroxisomal routes require additional steps.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate $\beta$-oxidation cycle count, acetyl-$\mathrm{CoA}$ and reducing-equivalent outputs for an even-chain saturated fatty acyl-$\mathrm{CoA}$, and account for activation cost when starting from a free fatty acid.
2. Integrate $\beta$-oxidation with the citric acid cycle and electron transport using stated $\mathrm{P/O}$ assumptions, and explain carnitine transport and its regulation.

## Get the fatty acyl chain to the matrix

A free fatty acid is first converted to fatty acyl-$\mathrm{CoA}$ by acyl-$\mathrm{CoA}$ synthetase. Because $\mathrm{ATP}$ is cleaved to $\mathrm{AMP}$ plus pyrophosphate ($\mathrm{PP_i}$), followed by exergonic pyrophosphate hydrolysis and $\mathrm{AMP} + \mathrm{ATP} \rightleftharpoons 2\,\mathrm{ADP}$ regeneration, activation costs **two $\mathrm{ATP}$ equivalents**:

$$
\begin{aligned}
\text{Synthetase:} &\quad \mathrm{RCOO}^- + \mathrm{CoA} + \mathrm{ATP} \longrightarrow \text{Acyl-}\mathrm{CoA} + \mathrm{AMP} + \mathrm{PP_i}, \\
\text{PP}_i\text{ase + adenylate kinase:} &\quad \mathrm{PP_i} + \mathrm{H_2O} \longrightarrow 2\,\mathrm{P_i}, \qquad \mathrm{AMP} + \mathrm{ATP} \rightleftharpoons 2\,\mathrm{ADP}, \\
\text{Effective activation cost:} &\quad 2\;\text{high-energy phosphate (ATP) equivalents per free fatty acid}.
\end{aligned}
$$

Long-chain acyl-$\mathrm{CoA}$ does not cross the inner mitochondrial membrane directly. The carnitine shuttle transfers its acyl group across: $\text{CPT1}$ forms acylcarnitine at the outer membrane, a translocase moves it across the inner membrane, and $\text{CPT2}$ regenerates acyl-$\mathrm{CoA}$ in the matrix while free carnitine returns to the cytosolic side. The shuttle transports the acyl group; it does not replace $\beta$-oxidation or directly make $\mathrm{ATP}$.

Malonyl-$\mathrm{CoA}$, an intermediate associated with fatty-acid synthesis, inhibits $\text{CPT1}$ in the simplified fed-state control model. This reduces entry of long-chain acyl groups while synthesis is favored. When malonyl-$\mathrm{CoA}$ falls, transport into the matrix can increase if fatty-acid supply and other conditions support it. This is one regulatory gate, not a complete model of whole-body fuel choice.

## The beta-oxidation spiral shortens the chain by two carbons

For a saturated acyl-$\mathrm{CoA}$ in the matrix, each spiral turn has four reaction types: oxidation by an $\mathrm{FAD}$-linked dehydrogenase, hydration, oxidation by an $\mathrm{NAD}^+$-linked dehydrogenase, and thiolysis. Thiolysis releases a two-carbon acetyl-$\mathrm{CoA}$ and leaves a fatty acyl-$\mathrm{CoA}$ shortened by two carbons, ready for another turn. Each turn yields one $\mathrm{FADH}_2$ and one $\mathrm{NADH}$; the final cleavage of an even chain splits the remaining four-carbon acyl-$\mathrm{CoA}$ into two acetyl-$\mathrm{CoA}$ molecules.

For a saturated even-chain fatty acyl-$\mathrm{CoA}$ with $n$ carbons (even $n \ge 4$), the general spiral stoichiometry and the palmitoyl-$\mathrm{CoA}$ ($n = 16$) case are

$$
\begin{aligned}
N_{\mathrm{turns}} &= \frac{n}{2} - 1, \qquad N_{\mathrm{AcCoA}} = \frac{n}{2}, \qquad N_{\mathrm{NADH},\beta} = N_{\mathrm{FADH}_2,\beta} = \frac{n}{2} - 1, \\
\text{Palmitoyl-}\mathrm{CoA}\;(n = 16): &\quad N_{\mathrm{turns}} = \frac{16}{2} - 1 = 7, \qquad N_{\mathrm{AcCoA}} = \frac{16}{2} = 8, \\
&\quad \mathrm{C}_{16}\text{-}\mathrm{CoA} + 7\,\mathrm{CoA} + 7\,\mathrm{FAD} + 7\,\mathrm{NAD}^+ + 7\,\mathrm{H_2O} \\
&\qquad \longrightarrow 8\,\text{Acetyl-}\mathrm{CoA} + 7\,\mathrm{FADH}_2 + 7\,\mathrm{NADH} + 7\,\mathrm{H}^+.
\end{aligned}
$$

Starting from free palmitate adds the $2\;\mathrm{ATP}$-equivalent activation cost. The $\beta$-oxidation carriers and the acetyl-$\mathrm{CoA}$ products are separate ledgers; oxidation of the acetyl-$\mathrm{CoA}$ in the citric acid cycle makes additional carriers and $\mathrm{GTP}$.

## Estimate ATP only after stating the convention

The carriers can feed the respiratory chain, but $\mathrm{ATP}$ yield depends on coupling, transport costs and the assumed $\mathrm{P/O}$ ratios. For one explicit estimate, assume P/O = 2.5 ATP per mitochondrial NADH and 1.5 ATP per FADH2; assume each acetyl-$\mathrm{CoA}$ yields $3\;\mathrm{NADH}$, $1\;\mathrm{FADH}_2$ and $1\;\mathrm{GTP}$ in the citric acid cycle; count $1\;\mathrm{GTP}$ as $1\;\mathrm{ATP}$ equivalent; and subtract $2\;\mathrm{ATP}$ equivalents for activation from free palmitate:

$$
\begin{aligned}
\text{Total }\mathrm{NADH} &= 7_{\beta} + 8 \times 3_{\mathrm{TCA}} = 31\;\mathrm{mol}, \\
\text{Total }\mathrm{FADH}_2 &= 7_{\beta} + 8 \times 1_{\mathrm{TCA}} = 15\;\mathrm{mol}, \\
\text{Total }\mathrm{GTP} &= 8 \times 1_{\mathrm{TCA}} = 8\;\mathrm{mol}, \\
Y_{\mathrm{ATP}}(\text{palmitate}) &= (31 \times 2.5) + (15 \times 1.5) + 8 - 2 = 77.5 + 22.5 + 8 - 2 = 106\;\mathrm{mol\ ATP\ equiv/mol}.
\end{aligned}
$$

More generally, for any saturated even-chain free fatty acid $\mathrm{C}_n$ under this exact convention ($2.5\;\mathrm{ATP/NADH}$, $1.5\;\mathrm{ATP/FADH}_2$, $10\;\mathrm{ATP/AcCoA}$, $-2$ activation):

$$
Y_{\mathrm{ATP}}(\mathrm{C}_n) = \left(\frac{n}{2} - 1\right)(2.5 + 1.5) + \left(\frac{n}{2}\right)(10) - 2 = 2n - 4 + 5n - 2 = 7n - 6,
$$

which gives $7(16) - 6 =$ **106 mol ATP equivalents per mol palmitate**. This is an idealized accounting result under the stated convention, not a fixed biological yield. Different $\mathrm{P/O}$ estimates, proton leak, transport, incomplete oxidation and cellular demand change realized $\mathrm{ATP}$ capture.

## Worked example

**Problem.** How many $\beta$-oxidation turns and acetyl-$\mathrm{CoA}$ molecules come from $3\;\mathrm{mol}$ palmitoyl-$\mathrm{CoA}$?

**Step 1 & 2: per-molecule counts for $\mathrm{C}_{16}$ scaled by $3\;\mathrm{mol}$.**

$$
\begin{aligned}
\text{Per mol palmitoyl-}\mathrm{CoA}\;(n = 16): &\quad N_{\mathrm{turns}} = \frac{16}{2} - 1 = 7, \qquad N_{\mathrm{AcCoA}} = \frac{16}{2} = 8, \\
\text{For } 3\;\mathrm{mol\ palmitoyl-}\mathrm{CoA}: &\quad 3 \times 7 = 21\;\mathrm{mol\ turns}, \qquad 3 \times 8 = 24\;\mathrm{mol\ acetyl\text{-}CoA}.
\end{aligned}
$$

This starts from activated palmitoyl-$\mathrm{CoA}$, so the $2\;\mathrm{ATP}$-equivalent cost of activating free palmitate is outside this particular boundary.

## Common mistakes

- Counting one cycle per acetyl-$\mathrm{CoA}$; an even-chain saturated fatty acid yields one more acetyl-$\mathrm{CoA}$ than the number of turns.
- Forgetting that activation of a free fatty acid to acyl-$\mathrm{CoA}$ costs two $\mathrm{ATP}$ equivalents, while the carnitine shuttle itself is a transport step.
- Counting the $\beta$-oxidation $\mathrm{NADH}$ and $\mathrm{FADH}_2$ but omitting the additional carriers made when acetyl-$\mathrm{CoA}$ is oxidized in the citric acid cycle.
- Reporting an $\mathrm{ATP}$ yield without specifying $\mathrm{P/O}$ assumptions and activation boundary.
- Assuming every fatty acid follows the exact saturated even-chain calculation; unsaturation, odd-chain termination and peroxisomal oxidation change the bookkeeping.

## Practice and references

The accompanying questions are open formative checks with unlimited retries; responses are not collected or graded. See the link-only [KEGG fatty acid degradation map](https://www.kegg.jp/entry/map00071), [Reactome mitochondrial fatty-acid beta-oxidation pathway](https://reactome.org/content/detail/R-HSA-77289), and a [PubMed review of lipid metabolism](https://pubmed.ncbi.nlm.nih.gov/34470787/). No pathway diagram, source text or figure is reproduced here.
